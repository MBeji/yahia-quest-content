# 🌊 Ondes mécaniques progressives — l'énergie voyage, la matière reste

> 💡 « Une vague traverse l'océan d'un bord à l'autre, mais chaque goutte d'eau, elle, ne fait que monter et descendre. »

Jusqu'ici, les oscillateurs vibraient sur place. Ici la vibration se met à voyager : une secousse, imposée en un point d'une corde, d'un ressort, de l'eau ou de l'air, gagne ses voisins et traverse le milieu. Huit notions te mènent de la secousse unique à l'onde entretenue : l'ébranlement, sa nature transversale ou longitudinale, sa célérité, la double périodicité, l'équation horaire d'un point, le déphasage, l'aspect de la corde à un instant donné et le stroboscope. On suppose acquis la période, la fréquence et la pulsation d'une grandeur sinusoïdale : N = 1/T et T = 2π/ω.

## 🌊 L'ébranlement : de l'énergie qui voyage, pas de la matière

Tu laisses tomber un caillou dans une nappe d'eau calme. Une ride circulaire s'élargit autour du point d'impact S, et un bouchon de liège flotte à 60 cm de S.
Quand la ride arrive, le bouchon bouge : est-il emporté jusqu'au bord, et qu'est-ce qui voyage alors ?

::: definition
**Ébranlement** — Un **ébranlement** est une déformation de courte durée imposée localement à un **milieu élastique**, c'est-à-dire un milieu qui reprend de lui-même sa forme initiale après une déformation brève. Il se transmet de proche en proche : chaque point du milieu reproduit le mouvement de son voisin, avec un léger retard.
:::

::: figure La même ride aux dates t₁ < t₂ < t₃ : le cercle s'élargit autour de S pendant que le bouchon M monte et descend sur place ; le trait de plus en plus fin traduit l'affaiblissement de la ride (illustration, sans échelle)
<svg viewBox="0 0 340 216"><title>Rides circulaires créées par une goutte tombée en S aux dates t₁, t₂ et t₃, et bouchon de liège M qui oscille verticalement</title><circle cx="170" cy="108" r="26" fill="none" stroke="#0f6e56" stroke-width="3.2"/><circle cx="170" cy="108" r="52" fill="none" stroke="#0f6e56" stroke-width="2.4"/><circle cx="170" cy="108" r="78" fill="none" stroke="#0f6e56" stroke-width="1.7"/><circle cx="170" cy="108" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><rect x="216" y="104" width="12" height="8" fill="#d97706" stroke="#0f172a" stroke-width="1.6"/><line x1="236" y1="110" x2="236" y2="84" stroke="#0f172a" stroke-width="1.8"/><polygon points="236,84 239.5,91 232.5,91" fill="#0f172a"/><line x1="236" y1="86" x2="236" y2="112" stroke="#0f172a" stroke-width="1.8"/><polygon points="236,112 232.5,105 239.5,105" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="160" y="126" text-anchor="middle" fill="#0f172a" font-size="14">S</text><text x="220" y="132" text-anchor="middle" fill="#d97706" font-size="14">M</text><text x="135.8" y="87.8" text-anchor="middle" fill="#0f6e56" font-size="12">t₁</text><text x="117.6" y="69.6" text-anchor="middle" fill="#0f6e56" font-size="12">t₂</text><text x="99.4" y="51.4" text-anchor="middle" fill="#0f6e56" font-size="12">t₃</text></g></svg>
:::

Sur la figure, S est le point d'impact, les cercles verts sont la même ride aux dates t₁ < t₂ < t₃, et M est le bouchon, qui oscille sur place.

::: exemple Lire la ride et le bouchon (bouchon M à 60 cm du point d'impact S)

1. Le bouchon monte, descend, puis retrouve sa place : aucune matière n'a suivi la ride. Si l'eau avançait avec la ride, le bouchon serait emporté.
2. Tous les points d'une même ride sont atteints au même instant, et la ride est un cercle de centre S : l'ébranlement se propage dans toutes les directions de la surface. Un point de la surface se repère par deux coordonnées (x, y) : le milieu est **bidimensionnel**.
3. Le bouchon, d'abord immobile, se met à bouger avec un retard sur le point d'impact : il a reçu de l'énergie, transmise par l'eau de proche en proche depuis S.
4. De t₁ à t₃ le cercle s'élargit, mais la même énergie se répartit sur un cercle de plus en plus long : chaque portion de ride en reçoit moins et la ride s'affaiblit. C'est la **dilution de l'énergie**.
5. Si l'on frappe l'eau avec une réglette verticale au lieu d'une pointe, les rides deviennent rectilignes : elles sont parallèles à la réglette et avancent perpendiculairement à elle. Le milieu reste bidimensionnel.

:::

::: piege
**Erreur : croire que la ride emporte l'eau et le bouchon vers le bord.** Le bouchon de l'étape 1 revient à sa place. L'erreur tente parce qu'on voit « avancer » quelque chose. Mais ce qui avance est une déformation, pas de l'eau : la propagation transporte de l'énergie sans transporter de matière.
:::

::: propriete
**Ce qui reste vrai** — Un ébranlement se propage dans un milieu matériel élastique : unidimensionnel (corde, ressort : x), bidimensionnel (surface d'un liquide : x, y) ou tridimensionnel (air : x, y, z). La propagation transmet de l'énergie d'un point du milieu vers d'autres. Elle nécessite un support : un poste de radio placé sous une cloche dont on retire l'air devient inaudible alors qu'il fonctionne toujours, car dans le vide il n'y a rien pour transmettre la vibration des molécules d'air. Cas limite : le son d'une source ponctuelle s'étend en sphère, et, comme la ride, il s'affaiblit en s'éloignant par dilution de l'énergie.
:::

::: verifie À toi : une mare
Une feuille morte flotte à 3 m de l'endroit où tombe une pierre dans une mare. Que fait la feuille au passage de la ride, de quelle dimension est le milieu, et pourquoi la ride faiblit-elle en s'éloignant ?

---

La feuille monte et descend sur place, sans suivre la ride : seule l'énergie se transmet. La surface de l'eau est un milieu bidimensionnel (deux coordonnées x et y). La ride faiblit parce que la même énergie se répartit sur un cercle de plus en plus long : c'est la dilution de l'énergie.
:::

::: retenir
Un ébranlement est une déformation brève qui se propage dans un milieu élastique ; la propagation transporte de l'énergie sans transporter de matière, et elle nécessite un support : une onde mécanique ne se propage pas dans le vide.
:::

## ↔️ Transversale ou longitudinale : la direction du mouvement des points

Pose une longue corde élastique sur une table et donne une brève secousse de côté à son extrémité O : une bosse part vers l'autre bout. Avec un ressort à spires non jointives, comprime quelques spires et lâche-les : une zone comprimée avance.
Dans les deux cas quelque chose avance ; mais comment bougent les points du milieu, par rapport à la direction dans laquelle cela avance ?

::: definition
**Ébranlement transversal, ébranlement longitudinal** — Un ébranlement est **transversal** si la déformation des points du milieu est perpendiculaire à la direction de propagation ; il est **longitudinal** si elle lui est parallèle. Une onde a la nature des ébranlements qui la composent.
:::

::: figure Corde : le point P monte et descend pendant que la bosse avance vers la droite ; ressort : le point Q va et vient le long de l'axe pendant que la zone comprimée avance
<svg viewBox="0 0 340 216"><title>Corde : le point P se déplace perpendiculairement à la propagation ; ressort : le point Q se déplace le long de la propagation</title><polyline points="24,66 26,66 28,66 30,66 32,66 34,66 36,66 38,66 40,66 42,66 44,66 46,66 48,66 50,66 52,66 54,66 56,66 58,66 60,66 62,66 64,66 66,66 68,66 70,66 72,66 74,66 76,66 78,66 80,66 82,66 84,66 86,66 88,66 90,66 92,66 94,66 96,66 98,66 100,65.99 102,65.99 104,65.98 106,65.98 108,65.96 110,65.94 112,65.91 114,65.87 116,65.81 118,65.73 120,65.61 122,65.45 124,65.24 126,64.96 128,64.6 130,64.13 132,63.55 134,62.84 136,61.97 138,60.93 140,59.71 142,58.31 144,56.72 146,54.96 148,53.05 150,51.02 152,48.91 154,46.76 156,44.65 158,42.64 160,40.78 162,39.15 164,37.82 166,36.82 168,36.21 170,36 172,36.21 174,36.82 176,37.82 178,39.15 180,40.78 182,42.64 184,44.65 186,46.76 188,48.91 190,51.02 192,53.05 194,54.96 196,56.72 198,58.31 200,59.71 202,60.93 204,61.97 206,62.84 208,63.55 210,64.13 212,64.6 214,64.96 216,65.24 218,65.45 220,65.61 222,65.73 224,65.81 226,65.87 228,65.91 230,65.94 232,65.96 234,65.98 236,65.98 238,65.99 240,65.99 242,66 244,66 246,66 248,66 250,66 252,66 254,66 256,66 258,66 260,66 262,66 264,66 266,66 268,66 270,66 272,66 274,66 276,66 278,66 280,66 282,66 284,66 286,66 288,66 290,66 292,66 294,66 296,66 298,66 300,66 302,66 304,66 306,66 308,66 310,66 312,66 314,66 316,66" fill="none" stroke="#0f172a" stroke-width="2.6"/><circle cx="170" cy="36" r="4.5" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/><line x1="192" y1="36" x2="192" y2="14" stroke="#d97706" stroke-width="2.4"/><polygon points="192,14 196,22 188,22" fill="#d97706"/><line x1="192" y1="14" x2="192" y2="36" stroke="#d97706" stroke-width="2.4"/><polygon points="192,36 188,28 196,28" fill="#d97706"/><line x1="232" y1="28" x2="300" y2="28" stroke="#0f6e56" stroke-width="2.6"/><polygon points="300,28 291,32.5 291,23.5" fill="#0f6e56"/><line x1="24" y1="160" x2="320" y2="160" stroke="#64748b" stroke-width="1.6"/><line x1="28" y1="140" x2="28" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="40" y1="140" x2="40" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="52" y1="140" x2="52" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="64" y1="140" x2="64" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="76" y1="140" x2="76" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="88" y1="140" x2="88" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="100" y1="140" x2="100" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="112" y1="140" x2="112" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="124" y1="140" x2="124" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="136" y1="140" x2="136" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="140" y1="140" x2="140" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="146" y1="140" x2="146" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="152" y1="140" x2="152" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="158" y1="140" x2="158" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="164" y1="140" x2="164" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="170" y1="140" x2="170" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="176" y1="140" x2="176" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="182" y1="140" x2="182" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="188" y1="140" x2="188" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="194" y1="140" x2="194" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="200" y1="140" x2="200" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="202" y1="140" x2="202" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="214" y1="140" x2="214" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="226" y1="140" x2="226" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="238" y1="140" x2="238" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="250" y1="140" x2="250" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="262" y1="140" x2="262" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="274" y1="140" x2="274" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="286" y1="140" x2="286" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="298" y1="140" x2="298" y2="180" stroke="#0f172a" stroke-width="2.2"/><line x1="310" y1="140" x2="310" y2="180" stroke="#0f172a" stroke-width="2.2"/><circle cx="171" cy="160" r="4.5" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/><line x1="160" y1="128" x2="190" y2="128" stroke="#d97706" stroke-width="2.4"/><polygon points="190,128 182,132 182,124" fill="#d97706"/><line x1="190" y1="128" x2="160" y2="128" stroke="#d97706" stroke-width="2.4"/><polygon points="160,128 168,124 168,132" fill="#d97706"/><line x1="232" y1="200" x2="300" y2="200" stroke="#0f6e56" stroke-width="2.6"/><polygon points="300,200 291,204.5 291,195.5" fill="#0f6e56"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="60" y="30" text-anchor="middle" fill="#0f172a" font-size="13">corde</text><text x="264" y="20" text-anchor="middle" fill="#0f6e56" font-size="12">propagation</text><text x="226" y="44" text-anchor="start" fill="#d97706" font-size="12">point P</text><text x="60" y="120" text-anchor="middle" fill="#0f172a" font-size="13">ressort</text><text x="264" y="192" text-anchor="middle" fill="#0f6e56" font-size="12">propagation</text><text x="175" y="118" text-anchor="middle" fill="#d97706" font-size="12">point Q</text></g></svg>
:::

Sur la figure, la flèche verte donne le sens de propagation et la flèche orange le déplacement d'un point du milieu : perpendiculaire à la propagation pour P, parallèle pour Q.

::: exemple Classer l'onde d'un ressort suspendu (extrémité haute reliée à un vibreur)

Un ressort à spires non jointives pend verticalement, sa partie basse plongée dans l'eau pour absorber l'onde. Son extrémité haute est secouée verticalement par un vibreur. Sous stroboscope on voit des zones alternativement comprimées et dilatées qui descendent le long du ressort.

1. La propagation se fait le long du ressort, vers le bas : sa direction est verticale.
2. Le vibreur pousse et tire l'extrémité de haut en bas : les spires se rapprochent puis s'éloignent selon la verticale, d'où les zones comprimées et dilatées.
3. Les deux directions sont parallèles : l'onde est **longitudinale**. Pour la corde de la figure, le point P bouge perpendiculairement à la propagation : l'onde est transversale.

:::

::: piege
**Erreur : conclure qu'une onde est transversale parce que sa courbe est une sinusoïde.** L'oscilloscope donne une sinusoïde aussi pour un son, qui est pourtant longitudinal. L'erreur tente parce qu'une courbe qui « monte et descend » ressemble à une corde qui ondule. Mais une courbe représente une grandeur en fonction du temps ou de l'abscisse : la nature de l'onde se lit sur le mouvement des points du milieu, comparé à la propagation (étapes 1 à 3).
:::

| Onde | Mouvement des points du milieu | Nature |
| --- | --- | --- |
| Corde tendue, secousse perpendiculaire | perpendiculaire à la propagation | transversale |
| Ressort comprimé le long de son axe | le long de l'axe, comme la propagation | longitudinale |
| Surface de l'eau (ride) | le bouchon monte et descend | transversale |
| Son dans l'air | les molécules d'air vont et viennent selon la propagation | longitudinale |

::: propriete
**Ce qui reste vrai** — La nature d'une onde se décide sur la direction du mouvement des points par rapport à la propagation, quel que soit le milieu : le tableau ci-dessus le montre pour quatre cas. Cas limite : un ressort peut porter les deux natures, selon qu'on le comprime le long de son axe ou qu'on le secoue de côté ; le nom du milieu ne suffit donc pas à conclure.
:::

::: verifie À toi : un coup de marteau sur une barre
On frappe l'extrémité d'une longue barre d'acier avec un marteau, dans la direction de l'axe de la barre. Une compression avance le long de la barre. Quelle est la nature de l'ébranlement ?

---

Les points de la barre se déplacent un peu le long de l'axe, dans la direction même dans laquelle la compression avance : l'ébranlement est longitudinal. Le matériau, acier plutôt que ressort, ne change pas la règle : seule compte la direction du mouvement des points.
:::

::: retenir
Transversale : mouvement des points perpendiculaire à la propagation ; longitudinale : parallèle. La nature se lit sur le mouvement des points, pas sur l'allure de la courbe.
:::

## ⚡ La célérité : à quelle vitesse voyage l'énergie ?

Sur une « échelle de perroquet » (un fil de torsion vertical qui porte des barreaux horizontaux), on tourne le barreau du haut d'un petit angle α et on le lâche : la torsion descend de barreau en barreau. Deux capteurs, placés devant deux barreaux distants de d et reliés à un mesureur de vitesse, donnent la vitesse v de la torsion.
À quelle vitesse la torsion descend-elle, et de quoi cette vitesse dépend-elle : de la distance, de l'amplitude de la torsion, du milieu lui-même ?

::: definition
**Célérité** — La **célérité** v d'un ébranlement est sa vitesse de propagation, c'est-à-dire la vitesse à laquelle l'énergie se transmet (pas celle d'un morceau de matière). Entre deux capteurs distants de d, la torsion met la durée Δt, et

$$ v = d / Δt $$

en m/s lorsque d est en m et Δt en s.
:::

Voici les mesures du manuel avec l'échelle ordinaire (d en m, v en m/s) :

| d (m) | 0,23 | 0,30 | 0,40 | 0,54 |
| --- | --- | --- | --- | --- |
| v (m/s) | 0,48 | 0,49 | 0,48 | 0,49 |

En tournant le barreau d'un angle α′ plus grand que α, on retrouve pratiquement les mêmes valeurs. Avec les masselottes des barreaux déplacées symétriquement par rapport à l'axe, ce qui modifie l'inertie du milieu :

| d (m) | 0,23 | 0,30 | 0,40 | 0,54 |
| --- | --- | --- | --- | --- |
| v (m/s) | 0,28 | 0,29 | 0,28 | 0,28 |

Dans le premier tableau, la vitesse reste à peu près la même quelle que soit la distance parcourue ; dans le second, elle est plus petite.

::: exemple Exploiter les mesures de l'échelle

1. Échelle ordinaire : v vaut 0,48 ou 0,49 m/s pour d = 0,23, 0,30, 0,40 et 0,54 m. Les valeurs ne dépendent pas de la distance parcourue : la célérité est constante dans ce milieu homogène.
2. Avec l'angle α′ plus grand que α, les valeurs sont pratiquement les mêmes : la célérité ne dépend pas de l'amplitude de l'ébranlement.
3. Avec les masselottes déplacées, v vaut environ 0,28 m/s, plus faible que 0,48 m/s : une plus grande inertie du milieu donne une plus faible célérité.
4. Pour d = 0,54 m, la durée de passage est Δt = d/v = 0,54/0,49 ≈ 1,10 s avec l'échelle ordinaire, et 0,54/0,28 ≈ 1,93 s avec les masselottes déplacées.

:::

::: piege
**Erreur : confondre la célérité avec la vitesse des points du milieu.** Un barreau oscille : sa vitesse change, s'annule à chaque extrémité de son mouvement, change de signe. L'erreur tente parce que les deux s'expriment en m/s. Mais la célérité est la même en tout point de ce milieu homogène et à chaque instant (étape 1), fixée par le milieu : c'est la vitesse de propagation de l'énergie.
:::

Le déplacement d'un mobile et la propagation d'un ébranlement se distinguent aussi par leurs caractères :

| Déplacement d'un mobile | Propagation d'un ébranlement |
| --- | --- |
| Il se fait selon une trajectoire bien précise | Il se fait, à partir d'une source, dans toutes les directions possibles |
| Il correspond à un transport de matière | Il correspond à un transport d'énergie, sans transport de matière |
| Il est freiné par les frottements du milieu | Il peut être amorti, mais cet amortissement porte davantage sur l'amplitude que sur la célérité |
| Il dépend des conditions initiales (vitesse et accélération initiales) | Il se fait avec une célérité qui dépend des propriétés du milieu |

| Ébranlement | Célérité (m/s, ordre de grandeur) |
| --- | --- |
| à la surface de l'eau | 0,3 |
| le long d'une échelle de perroquet | 1 |
| le long d'une corde | 10 |
| son dans l'air à 20 °C | 342 |
| son dans l'eau à 20 °C | 1500 |
| son dans l'acier | 5000 |
| ébranlement sismique | 8000 |

::: propriete
**Ce qui reste vrai** — La célérité dépend de la nature du milieu et de ses propriétés : le long d'une corde, elle augmente avec la tension et diminue quand l'inertie augmente ; pour le son, elle augmente quand le milieu est plus difficile à comprimer, donc plus grande dans les liquides que dans les gaz, et le plus souvent plus grande encore dans les solides. Elle ne dépend ni de l'amplitude, ni de l'énergie fournie par la source. Cas limite : l'amortissement diminue l'amplitude de l'ébranlement plus que sa célérité.
:::

::: verifie À toi : une corde plus tendue
Un ébranlement parcourt 6,0 m d'une corde en 0,40 s. On tend davantage la corde et on recommence : il met 0,30 s. Calculer les deux célérités et conclure.

---

Avant : v = 6,0/0,40 = 15 m/s. Après : v = 6,0/0,30 = 20 m/s. La célérité augmente avec la tension de la corde : elle dépend des propriétés du milieu.
:::

::: retenir
v = d/Δt est fixée par le milieu (nature, tension, inertie, compressibilité), pas par l'amplitude ni par l'énergie de la source.
:::

## ⏱️ La double périodicité : T dans le temps, λ dans l'espace

Un vibreur de fréquence N = 50 Hz secoue l'extrémité d'une longue corde ; l'autre bout est entouré de coton qui absorbe l'onde, si bien que la corde se comporte comme un milieu sans fin. En lumière ordinaire, on ne voit qu'une bande floue. Une photo prise à un instant donné montre pourtant des bosses identiques tous les 16 cm.
Pourquoi ce motif se répète-t-il tous les 16 cm, et qu'est-ce qui fixe cet écart ?

::: definition
**Onde progressive et double périodicité** — Une **onde** est la succession d'ébranlements identiques que la source entretient dans un milieu. Dans un milieu ouvert, c'est-à-dire illimité ou limité par une matière absorbante (coton, feutre) qui supprime tout retour de l'onde, elle s'éloigne de la source : elle est **progressive**. Elle est périodique dans le temps, avec la période T de la source (N = 1/T), et périodique dans l'espace, avec la **longueur d'onde** λ, distance parcourue par l'onde pendant une période :

$$ λ = v · T = v / N $$
:::

::: figure Un point de la corde au cours du temps (période T = 20 ms) et la corde entière à un instant donné (période λ = 16 cm) : deux sinusoïdes de même forme, l'une dans le temps, l'autre dans l'espace (valeurs de l'exemple : N = 50 Hz, v = 8,0 m/s)
<svg viewBox="0 0 340 198"><title>Double périodicité : période temporelle T de 20 ms pour un point de la corde, période spatiale λ de 16 cm pour la corde entière à un instant donné</title><line x1="30" y1="106" x2="160" y2="106" stroke="#0f172a" stroke-width="1.6"/><polygon points="168,106 160,110 160,102" fill="#0f172a"/><line x1="36" y1="166" x2="36" y2="66" stroke="#0f172a" stroke-width="1.6"/><polygon points="36,58 40,66 32,66" fill="#0f172a"/><polyline points="36,106 37,100.49 38,95.06 39,89.8 40,84.8 41,80.14 42,75.88 43,72.1 44,68.85 45,66.19 46,64.15 47,62.78 48,62.09 49,62.09 50,62.78 51,64.15 52,66.19 53,68.85 54,72.1 55,75.88 56,80.14 57,84.8 58,89.8 59,95.06 60,100.49 61,106 62,111.51 63,116.94 64,122.2 65,127.2 66,131.86 67,136.12 68,139.9 69,143.15 70,145.81 71,147.85 72,149.22 73,149.91 74,149.91 75,149.22 76,147.85 77,145.81 78,143.15 79,139.9 80,136.12 81,131.86 82,127.2 83,122.2 84,116.94 85,111.51 86,106 87,100.49 88,95.06 89,89.8 90,84.8 91,80.14 92,75.88 93,72.1 94,68.85 95,66.19 96,64.15 97,62.78 98,62.09 99,62.09 100,62.78 101,64.15 102,66.19 103,68.85 104,72.1 105,75.88 106,80.14 107,84.8 108,89.8 109,95.06 110,100.49 111,106 112,111.51 113,116.94 114,122.2 115,127.2 116,131.86 117,136.12 118,139.9 119,143.15 120,145.81 121,147.85 122,149.22 123,149.91 124,149.91 125,149.22 126,147.85 127,145.81 128,143.15 129,139.9 130,136.12 131,131.86 132,127.2 133,122.2 134,116.94 135,111.51 136,106" fill="none" stroke="#0f172a" stroke-width="2.4"/><line x1="43" y1="46" x2="79" y2="46" stroke="#0f6e56" stroke-width="2.2"/><polygon points="36,46 43,42.5 43,49.5" fill="#0f6e56"/><polygon points="86,46 79,49.5 79,42.5" fill="#0f6e56"/><line x1="86" y1="40" x2="86" y2="112" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="36" y1="40" x2="36" y2="60" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="190" y1="106" x2="320" y2="106" stroke="#0f172a" stroke-width="1.6"/><polygon points="328,106 320,110 320,102" fill="#0f172a"/><line x1="196" y1="166" x2="196" y2="66" stroke="#0f172a" stroke-width="1.6"/><polygon points="196,58 200,66 192,66" fill="#0f172a"/><polyline points="196,106 197,100.49 198,95.06 199,89.8 200,84.8 201,80.14 202,75.88 203,72.1 204,68.85 205,66.19 206,64.15 207,62.78 208,62.09 209,62.09 210,62.78 211,64.15 212,66.19 213,68.85 214,72.1 215,75.88 216,80.14 217,84.8 218,89.8 219,95.06 220,100.49 221,106 222,111.51 223,116.94 224,122.2 225,127.2 226,131.86 227,136.12 228,139.9 229,143.15 230,145.81 231,147.85 232,149.22 233,149.91 234,149.91 235,149.22 236,147.85 237,145.81 238,143.15 239,139.9 240,136.12 241,131.86 242,127.2 243,122.2 244,116.94 245,111.51 246,106 247,100.49 248,95.06 249,89.8 250,84.8 251,80.14 252,75.88 253,72.1 254,68.85 255,66.19 256,64.15 257,62.78 258,62.09 259,62.09 260,62.78 261,64.15 262,66.19 263,68.85 264,72.1 265,75.88 266,80.14 267,84.8 268,89.8 269,95.06 270,100.49 271,106 272,111.51 273,116.94 274,122.2 275,127.2 276,131.86 277,136.12 278,139.9 279,143.15 280,145.81 281,147.85 282,149.22 283,149.91 284,149.91 285,149.22 286,147.85 287,145.81 288,143.15 289,139.9 290,136.12 291,131.86 292,127.2 293,122.2 294,116.94 295,111.51 296,106" fill="none" stroke="#0f172a" stroke-width="2.4"/><line x1="203" y1="46" x2="239" y2="46" stroke="#0f6e56" stroke-width="2.2"/><polygon points="196,46 203,42.5 203,49.5" fill="#0f6e56"/><polygon points="246,46 239,49.5 239,42.5" fill="#0f6e56"/><line x1="246" y1="40" x2="246" y2="112" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="196" y1="40" x2="196" y2="60" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="61" y="40" text-anchor="middle" fill="#0f6e56" font-size="12">T = 20 ms</text><text x="36" y="121" text-anchor="middle" fill="#0f172a" font-size="11">0</text><text x="86" y="121" text-anchor="middle" fill="#0f172a" font-size="11">20</text><text x="136" y="121" text-anchor="middle" fill="#0f172a" font-size="11">40</text><text x="164" y="99" text-anchor="end" fill="#0f172a" font-size="11">t (ms)</text><text x="96" y="190" text-anchor="middle" fill="#0f172a" font-size="11">un point, au cours du temps</text><text x="221" y="40" text-anchor="middle" fill="#0f6e56" font-size="12">λ = 16 cm</text><text x="196" y="121" text-anchor="middle" fill="#0f172a" font-size="11">0</text><text x="246" y="121" text-anchor="middle" fill="#0f172a" font-size="11">16</text><text x="296" y="121" text-anchor="middle" fill="#0f172a" font-size="11">32</text><text x="324" y="99" text-anchor="end" fill="#0f172a" font-size="11">x (cm)</text><text x="260" y="190" text-anchor="middle" fill="#0f172a" font-size="11">la corde, à un instant donné</text></g></svg>
:::

Sur la figure, les deux courbes ont la même forme : celle de gauche donne l'élongation d'un seul point au cours du temps (période T), celle de droite l'élongation de tous les points au même instant (période λ).

::: exemple De la fréquence du vibreur à la longueur d'onde (corde, N = 50 Hz)

1. T = 1/N = 1/50 = 0,020 s = 20 ms : c'est la période du vibreur, donc de chaque point de la corde.
2. Sur cette corde, v = 8,0 m/s (fixée par le milieu). λ = v·T = 8,0 × 0,020 = 0,16 m = 16 cm, l'écart relevé sur la photo : en une période, l'onde avance de 16 cm et retrouve le même état.
3. On règle le vibreur sur N = 80 Hz, sur la même corde. La célérité ne change pas (le milieu est le même) : λ = v/N = 8,0/80 = 0,10 m = 10 cm, et T = 12,5 ms.
4. Un haut-parleur émet un son de 680 Hz dans l'air (v = 340 m/s) : λ = 340/680 = 0,50 m.

:::

::: piege
**Erreur : croire que la fréquence ou la période change quand l'onde passe dans un autre milieu.** Le même haut-parleur de l'étape 4, étanche, est plongé dans l'eau (v = 1500 m/s). L'erreur tente parce que « tout change avec le milieu ». Mais la source impose N et T, qui restent égales à 680 Hz et à 1/680 ≈ 1,47 ms ; seule la célérité change, donc la longueur d'onde : 0,50 m dans l'air, 1500/680 ≈ 2,2 m dans l'eau.
:::

::: propriete
**Ce qui reste vrai** — T (et N) ne dépendent que de la source, v ne dépend que du milieu, et λ = v·T dépend des deux. À la surface de l'eau, une pointe vibrante crée des rides circulaires : la célérité est la même dans toutes les directions, les points situés à la même distance r de S vibrent en phase avec la même amplitude, et les cercles de points en phase sont séparés de λ. Cas limite : si l'on double N sur la même corde, λ est divisée par deux, puisque v ne bouge pas ; si l'on change de milieu à N fixée, λ varie dans le même rapport que v.
:::

::: verifie À toi : des rides sur une cuve
Sur une cuve à ondes, un vibreur de 40 Hz crée des rides ; deux crêtes consécutives sont distantes de 3,0 mm. Calculer T, λ et la célérité v.

---

T = 1/N = 1/40 = 0,025 s = 25 ms. Deux crêtes consécutives sont séparées d'une longueur d'onde : λ = 3,0 mm = 3,0 × 10⁻³ m. Alors v = λ·N = 3,0 × 10⁻³ × 40 = 0,12 m/s.
:::

::: retenir
λ = v·T = v/N : la source fixe T, le milieu fixe v, et la longueur d'onde dépend des deux.
:::

## 📈 L'équation horaire d'un point : la copie retardée de la source

Reprenons la corde du vibreur (N = 50 Hz ; v = 8,0 m/s), absorbée par du coton à son extrémité. La source S démarre à t = 0 en montant : yS(t) = a sin ωt, avec a = 4,0 mm. Un point M se trouve à x = 0,36 m de S.
À quel instant M commence-t-il à bouger, et comment bouge-t-il ensuite ?

::: definition
**Équation horaire de M** — Sans amortissement, M répète le mouvement de S avec le retard θ = x/v : yM(t) = yS(t − θ) pour t ≥ θ, et yM(t) = 0 avant. Avec ω = 2π/T et λ = v·T :

$$ yM(t) = a sin ω(t − θ) = a sin(ωt − 2πx/λ) , t ≥ θ $$
:::

::: figure Diagrammes de mouvement de S (noir) et du point M à x = 0,36 m (vert) : M reste au repos jusqu'à 45 ms puis répète S avec un retard θ = 45 ms (a = 4,0 mm, T = 20 ms)
<svg viewBox="0 0 340 190"><title>Diagrammes de mouvement de la source S en noir et du point M en vert : la courbe de M est celle de S décalée de θ = 45 ms, avec M immobile avant cette date</title><line x1="30" y1="96" x2="326" y2="96" stroke="#0f172a" stroke-width="1.6"/><polygon points="334,96 326,100 326,92" fill="#0f172a"/><line x1="36" y1="158" x2="36" y2="32" stroke="#0f172a" stroke-width="1.6"/><polygon points="36,24 40,32 32,32" fill="#0f172a"/><polyline points="36,96 37.33,89.74 38.65,83.64 39.98,77.84 41.3,72.49 42.62,67.72 43.95,63.64 45.27,60.36 46.6,57.96 47.92,56.49 49.25,56 50.58,56.49 51.9,57.96 53.22,60.36 54.55,63.64 55.88,67.72 57.2,72.49 58.52,77.84 59.85,83.64 61.17,89.74 62.5,96 63.83,102.26 65.15,108.36 66.47,114.16 67.8,119.51 69.12,124.28 70.45,128.36 71.78,131.64 73.1,134.04 74.42,135.51 75.75,136 77.07,135.51 78.4,134.04 79.72,131.64 81.05,128.36 82.38,124.28 83.7,119.51 85.03,114.16 86.35,108.36 87.67,102.26 89,96 90.32,89.74 91.65,83.64 92.97,77.84 94.3,72.49 95.62,67.72 96.95,63.64 98.28,60.36 99.6,57.96 100.92,56.49 102.25,56 103.58,56.49 104.9,57.96 106.22,60.36 107.55,63.64 108.88,67.72 110.2,72.49 111.52,77.84 112.85,83.64 114.17,89.74 115.5,96 116.83,102.26 118.15,108.36 119.47,114.16 120.8,119.51 122.12,124.28 123.45,128.36 124.77,131.64 126.1,134.04 127.42,135.51 128.75,136 130.07,135.51 131.4,134.04 132.72,131.64 134.05,128.36 135.38,124.28 136.7,119.51 138.02,114.16 139.35,108.36 140.68,102.26 142,96 143.32,89.74 144.65,83.64 145.97,77.84 147.3,72.49 148.62,67.72 149.95,63.64 151.27,60.36 152.6,57.96 153.93,56.49 155.25,56 156.57,56.49 157.9,57.96 159.22,60.36 160.55,63.64 161.88,67.72 163.2,72.49 164.53,77.84 165.85,83.64 167.17,89.74 168.5,96 169.82,102.26 171.15,108.36 172.47,114.16 173.8,119.51 175.12,124.28 176.45,128.36 177.78,131.64 179.1,134.04 180.42,135.51 181.75,136 183.07,135.51 184.4,134.04 185.72,131.64 187.05,128.36 188.38,124.28 189.7,119.51 191.03,114.16 192.35,108.36 193.67,102.26 195,96 196.32,89.74 197.65,83.64 198.97,77.84 200.3,72.49 201.62,67.72 202.95,63.64 204.28,60.36 205.6,57.96 206.92,56.49 208.25,56 209.57,56.49 210.9,57.96 212.22,60.36 213.55,63.64 214.88,67.72 216.2,72.49 217.53,77.84 218.85,83.64 220.17,89.74 221.5,96 222.82,102.26 224.15,108.36 225.47,114.16 226.8,119.51 228.12,124.28 229.45,128.36 230.78,131.64 232.1,134.04 233.42,135.51 234.75,136 236.07,135.51 237.4,134.04 238.72,131.64 240.05,128.36 241.38,124.28 242.7,119.51 244.03,114.16 245.35,108.36 246.67,102.26 248,96 249.32,89.74 250.65,83.64 251.97,77.84 253.3,72.49 254.62,67.72 255.95,63.64 257.27,60.36 258.6,57.96 259.92,56.49 261.25,56 262.57,56.49 263.9,57.96 265.23,60.36 266.55,63.64 267.88,67.72 269.2,72.49 270.52,77.84 271.85,83.64 273.17,89.74 274.5,96 275.82,102.26 277.15,108.36 278.48,114.16 279.8,119.51 281.12,124.28 282.45,128.36 283.77,131.64 285.1,134.04 286.42,135.51 287.75,136 289.07,135.51 290.4,134.04 291.73,131.64 293.05,128.36 294.38,124.28 295.7,119.51 297.02,114.16 298.35,108.36 299.68,102.26 301,96 302.32,89.74 303.65,83.64 304.97,77.84 306.3,72.49 307.62,67.72 308.95,63.64 310.27,60.36 311.6,57.96 312.93,56.49 314.25,56 315.57,56.49 316.9,57.96 318.22,60.36 319.55,63.64 320.88,67.72 322.2,72.49 323.52,77.84 324.85,83.64 326.18,89.74 327.5,96" fill="none" stroke="#0f172a" stroke-width="2"/><line x1="36" y1="96" x2="155.25" y2="96" stroke="#0f6e56" stroke-width="3"/><polyline points="155.25,96 156.48,90.19 157.71,84.5 158.94,79.05 160.17,73.96 161.4,69.35 162.63,65.29 163.86,61.89 165.09,59.22 166.32,57.32 167.55,56.25 168.78,56.02 170.01,56.64 171.24,58.1 172.47,60.36 173.71,63.38 174.94,67.09 176.17,71.41 177.4,76.26 178.63,81.53 179.86,87.1 181.09,92.86 182.32,98.69 183.55,104.46 184.78,110.05 186.01,115.35 187.24,120.23 188.47,124.6 189.7,128.36 190.93,131.43 192.16,133.76 193.39,135.27 194.62,135.96 195.85,135.8 197.08,134.79 198.31,132.96 199.54,130.34 200.77,126.99 202,122.99 203.23,118.41 204.46,113.36 205.69,107.93 206.92,102.26 208.16,96.45 209.39,90.63 210.62,84.93 211.85,79.46 213.08,74.34 214.31,69.68 215.54,65.58 216.77,62.13 218,59.4 219.23,57.44 220.46,56.3 221.69,56.01 222.92,56.57 224.15,57.96 225.38,60.16 226.61,63.12 227.84,66.78 229.07,71.06 230.3,75.87 231.53,81.11 232.76,86.66 233.99,92.41 235.22,98.24 236.45,104.02 237.68,109.63 238.91,114.95 240.14,119.87 241.38,124.28 242.61,128.09 243.84,131.22 245.07,133.6 246.3,135.19 247.53,135.94 248.76,135.84 249.99,134.89 251.22,133.12 252.45,130.57 253.68,127.27 254.91,123.32 256.14,118.78 257.37,113.76 258.6,108.36 259.83,102.7 261.06,96.9 262.29,91.08 263.52,85.36 264.75,79.87 265.98,74.72 267.21,70.02 268.44,65.88 269.67,62.37 270.9,59.58 272.13,57.56 273.36,56.36 274.59,56 275.82,56.49 277.06,57.82 278.29,59.96 279.52,62.87 280.75,66.48 281.98,70.71 283.21,75.48 284.44,80.69 285.67,86.23 286.9,91.97 288.13,97.79 289.36,103.58 290.59,109.21 291.82,114.56 293.05,119.51 294.28,123.97 295.51,127.82 296.74,131.01 297.97,133.45 299.2,135.09 300.43,135.91 301.66,135.88 302.89,135 304.12,133.29 305.35,130.79 306.58,127.55 307.81,123.64 309.04,119.15 310.27,114.16 311.51,108.79 312.74,103.14 313.97,97.35 315.2,91.52 316.43,85.79 317.66,80.28 318.89,75.1 320.12,70.36 321.35,66.17 322.58,62.62 323.81,59.77 325.04,57.69 326.27,56.42 327.5,56" fill="none" stroke="#0f6e56" stroke-width="2.6"/><line x1="43" y1="152" x2="148.25" y2="152" stroke="#0f6e56" stroke-width="2.2"/><polygon points="36,152 43,148.5 43,155.5" fill="#0f6e56"/><polygon points="155.25,152 148.25,155.5 148.25,148.5" fill="#0f6e56"/><line x1="155.25" y1="104" x2="155.25" y2="158" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="89" y1="92" x2="89" y2="100" stroke="#0f172a" stroke-width="1.4"/><line x1="142" y1="92" x2="142" y2="100" stroke="#0f172a" stroke-width="1.4"/><line x1="195" y1="92" x2="195" y2="100" stroke="#0f172a" stroke-width="1.4"/><line x1="248" y1="92" x2="248" y2="100" stroke="#0f172a" stroke-width="1.4"/><line x1="301" y1="92" x2="301" y2="100" stroke="#0f172a" stroke-width="1.4"/><line x1="32" y1="56" x2="40" y2="56" stroke="#0f172a" stroke-width="1.4"/><line x1="32" y1="136" x2="40" y2="136" stroke="#0f172a" stroke-width="1.4"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="95.62" y="148" text-anchor="middle" fill="#0f6e56" font-size="12">θ = 45 ms</text><text x="89" y="88" text-anchor="middle" fill="#0f172a" font-size="11">20</text><text x="142" y="88" text-anchor="middle" fill="#0f172a" font-size="11">40</text><text x="195" y="88" text-anchor="middle" fill="#0f172a" font-size="11">60</text><text x="248" y="88" text-anchor="middle" fill="#0f172a" font-size="11">80</text><text x="301" y="88" text-anchor="middle" fill="#0f172a" font-size="11">100</text><text x="28" y="60" text-anchor="end" fill="#0f172a" font-size="11">+4</text><text x="28" y="140" text-anchor="end" fill="#0f172a" font-size="11">−4</text><text x="330" y="110" text-anchor="end" fill="#0f172a" font-size="11">t (ms)</text><text x="4" y="14" text-anchor="start" fill="#0f172a" font-size="11">y (mm)</text><text x="301" y="50" text-anchor="middle" fill="#0f172a" font-size="13">S</text><text x="306.3" y="152" text-anchor="middle" fill="#0f6e56" font-size="13">M</text></g></svg>
:::

Sur la figure, la courbe verte de M est la courbe noire de S décalée de θ vers la droite, et reste à zéro avant cette date. Une courbe de ce genre s'enregistre par la méthode d'analyse optique : l'ombre d'un point de la corde est renvoyée par un miroir qui tourne à vitesse constante, et elle prend sur l'écran la forme d'une sinusoïde, le diagramme du mouvement de ce point.

::: exemple Écrire et lire l'équation horaire de M (x = 0,36 m)

1. θ = x/v = 0,36/8,0 = 0,045 s = 45 ms. Jusqu'à cette date, le front n'est pas arrivé : yM = 0.
2. T = 20 ms, donc ω = 2π/T = 100π rad/s (≈ 314 rad/s) et λ = v·T = 0,16 m.
3. Pour t ≥ θ : yM(t) = a sin ω(t − θ) = 4,0 × 10⁻³ sin[100π(t − 0,045)].
4. On développe : 100π × 0,045 = 4,5π, donc yM = 4,0 × 10⁻³ sin(100πt − 4,5π). Le sinus a pour période 2π : yM = 4,0 × 10⁻³ sin(100πt − π/2). Contrôle : 2πx/λ = 2π × 2,25 = 4,5π ✓.
5. Sur le diagramme, M retarde sur S de θ = 45 ms = 2,25 T : M vibre comme S en quadrature retard.

:::

::: piege
**Erreur : écrire yM(t) = a sin(ωt + 2πx/λ), avec un signe plus.** L'erreur tente parce qu'on « ajoute la distance parcourue ». Mais M copie S avec du retard : sa phase est plus petite. Test à t = 50 ms, cinq millisecondes après l'arrivée de l'onde : la formule juste donne sin(100π × 0,050 − π/2) = sin(4,5π) = 1, M est à son maximum, comme S cinq millisecondes après son départ ; avec le signe plus, on trouverait sin(100π × 0,050 + π/2) = sin(5,5π) = −1, absurde.
:::

::: propriete
**Ce qui reste vrai** — Sans amortissement, M a la même amplitude et la même période que S ; seule sa phase initiale dépend de x : φM = φS − 2πx/λ. Si la phase initiale de S n'est pas nulle, yM(t) = a sin(ωt + φS − 2πx/λ). Cas limite : l'équation n'est valable que pour t ≥ θ. Pour M de l'exemple à t = 0, elle donnerait 4,0 × 10⁻³ × sin(−π/2) = −4,0 mm, alors que M est encore au repos : avant θ, l'élongation est nulle.
:::

::: verifie À toi : un point plus éloigné
Même corde, point M′ à x = 0,24 m de la source. Donner θ, l'équation horaire de M′ et comparer son mouvement à celui de S.

---

θ = 0,24/8,0 = 0,030 s = 30 ms = 1,5 T. 2πx/λ = 2π × 1,5 = 3π : yM′(t) = 4,0 × 10⁻³ sin(100πt − 3π) = 4,0 × 10⁻³ sin(100πt + π) pour t ≥ 30 ms. M′ vibre en opposition de phase avec S (x = 3λ/2), à partir de 30 ms.
:::

::: retenir
yM(t) = a sin ω(t − x/v) = a sin(ωt − 2πx/λ) pour t ≥ x/v, et yM = 0 avant l'arrivée de l'onde.
:::

## 📡 Le déphasage : en phase, en opposition, en quadrature

Un haut-parleur, alimenté par un GBF, émet un son pur de fréquence N = 2000 Hz. Un microphone, placé sur l'axe à la distance d, est relié à la voie Y₂ d'un oscilloscope bicourbe ; la voie Y₁ reçoit la tension du haut-parleur. En éloignant le microphone, la courbe C₂ glisse par rapport à C₁ : tantôt les deux sont en phase, tantôt elles sont en miroir.
À quelles distances ces cas se produisent-ils, et que lit-on d'autre sur l'écran ?

::: definition
**Déphasage** — Le déphasage de M par rapport à la source S est Δφ = φM − φS, soit

$$ Δφ = − 2πx/λ = − 2πθ/T $$

Les vibrations de M et de S sont **en phase** si Δφ = 0 modulo 2π, **en opposition de phase** si Δφ = π modulo 2π, **en quadrature** si Δφ = ±π/2 modulo 2π (retard de phase pour −π/2, avance de phase pour +π/2).
:::

::: figure Oscillogramme bicourbe pour N = 2000 Hz et d = 0,3825 m (base de temps 0,1 ms/div) : C₂ est décalée de θ′ par rapport à C₁ ; les amplitudes sont des valeurs d'illustration
<svg viewBox="0 0 308 214"><title>Oscillogramme bicourbe : la courbe C₂ du microphone, d'amplitude plus petite, est décalée de θ′ = 1,25 division par rapport à la courbe C₁ du haut-parleur, avec une période de 5 divisions</title><rect x="24" y="14" width="260" height="156" fill="none" stroke="#0f172a" stroke-width="2"/><line x1="50" y1="14" x2="50" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="76" y1="14" x2="76" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="102" y1="14" x2="102" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="128" y1="14" x2="128" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="154" y1="14" x2="154" y2="170" stroke="#e2e8f0" stroke-width="1.6"/><line x1="180" y1="14" x2="180" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="206" y1="14" x2="206" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="232" y1="14" x2="232" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="258" y1="14" x2="258" y2="170" stroke="#e2e8f0" stroke-width="1"/><line x1="24" y1="40" x2="284" y2="40" stroke="#e2e8f0" stroke-width="1"/><line x1="24" y1="66" x2="284" y2="66" stroke="#e2e8f0" stroke-width="1"/><line x1="24" y1="92" x2="284" y2="92" stroke="#e2e8f0" stroke-width="1.6"/><line x1="24" y1="118" x2="284" y2="118" stroke="#e2e8f0" stroke-width="1"/><line x1="24" y1="144" x2="284" y2="144" stroke="#e2e8f0" stroke-width="1"/><polyline points="24,92 25.3,88.73 26.6,85.48 27.9,82.26 29.2,79.07 30.5,75.93 31.8,72.86 33.1,69.86 34.4,66.95 35.7,64.14 37,61.44 38.3,58.85 39.6,56.4 40.9,54.09 42.2,51.93 43.5,49.93 44.8,48.09 46.1,46.43 47.4,44.95 48.7,43.65 50,42.55 51.3,41.63 52.6,40.92 53.9,40.41 55.2,40.1 56.5,40 57.8,40.1 59.1,40.41 60.4,40.92 61.7,41.63 63,42.55 64.3,43.65 65.6,44.95 66.9,46.43 68.2,48.09 69.5,49.93 70.8,51.93 72.1,54.09 73.4,56.4 74.7,58.85 76,61.44 77.3,64.14 78.6,66.95 79.9,69.86 81.2,72.86 82.5,75.93 83.8,79.07 85.1,82.26 86.4,85.48 87.7,88.73 89,92 90.3,95.27 91.6,98.52 92.9,101.74 94.2,104.93 95.5,108.07 96.8,111.14 98.1,114.14 99.4,117.05 100.7,119.86 102,122.56 103.3,125.15 104.6,127.6 105.9,129.91 107.2,132.07 108.5,134.07 109.8,135.91 111.1,137.57 112.4,139.05 113.7,140.35 115,141.45 116.3,142.37 117.6,143.08 118.9,143.59 120.2,143.9 121.5,144 122.8,143.9 124.1,143.59 125.4,143.08 126.7,142.37 128,141.45 129.3,140.35 130.6,139.05 131.9,137.57 133.2,135.91 134.5,134.07 135.8,132.07 137.1,129.91 138.4,127.6 139.7,125.15 141,122.56 142.3,119.86 143.6,117.05 144.9,114.14 146.2,111.14 147.5,108.07 148.8,104.93 150.1,101.74 151.4,98.52 152.7,95.27 154,92 155.3,88.73 156.6,85.48 157.9,82.26 159.2,79.07 160.5,75.93 161.8,72.86 163.1,69.86 164.4,66.95 165.7,64.14 167,61.44 168.3,58.85 169.6,56.4 170.9,54.09 172.2,51.93 173.5,49.93 174.8,48.09 176.1,46.43 177.4,44.95 178.7,43.65 180,42.55 181.3,41.63 182.6,40.92 183.9,40.41 185.2,40.1 186.5,40 187.8,40.1 189.1,40.41 190.4,40.92 191.7,41.63 193,42.55 194.3,43.65 195.6,44.95 196.9,46.43 198.2,48.09 199.5,49.93 200.8,51.93 202.1,54.09 203.4,56.4 204.7,58.85 206,61.44 207.3,64.14 208.6,66.95 209.9,69.86 211.2,72.86 212.5,75.93 213.8,79.07 215.1,82.26 216.4,85.48 217.7,88.73 219,92 220.3,95.27 221.6,98.52 222.9,101.74 224.2,104.93 225.5,108.07 226.8,111.14 228.1,114.14 229.4,117.05 230.7,119.86 232,122.56 233.3,125.15 234.6,127.6 235.9,129.91 237.2,132.07 238.5,134.07 239.8,135.91 241.1,137.57 242.4,139.05 243.7,140.35 245,141.45 246.3,142.37 247.6,143.08 248.9,143.59 250.2,143.9 251.5,144 252.8,143.9 254.1,143.59 255.4,143.08 256.7,142.37 258,141.45 259.3,140.35 260.6,139.05 261.9,137.57 263.2,135.91 264.5,134.07 265.8,132.07 267.1,129.91 268.4,127.6 269.7,125.15 271,122.56 272.3,119.86 273.6,117.05 274.9,114.14 276.2,111.14 277.5,108.07 278.8,104.93 280.1,101.74 281.4,98.52 282.7,95.27 284,92" fill="none" stroke="#0f172a" stroke-width="2.4"/><polyline points="24,123.2 25.3,123.14 26.6,122.95 27.9,122.65 29.2,122.22 30.5,121.67 31.8,121.01 33.1,120.23 34.4,119.34 35.7,118.34 37,117.24 38.3,116.04 39.6,114.74 40.9,113.36 42.2,111.89 43.5,110.34 44.8,108.72 46.1,107.03 47.4,105.28 48.7,103.49 50,101.64 51.3,99.76 52.6,97.85 53.9,95.91 55.2,93.96 56.5,92 57.8,90.04 59.1,88.09 60.4,86.15 61.7,84.24 63,82.36 64.3,80.51 65.6,78.72 66.9,76.97 68.2,75.28 69.5,73.66 70.8,72.11 72.1,70.64 73.4,69.26 74.7,67.96 76,66.76 77.3,65.66 78.6,64.66 79.9,63.77 81.2,62.99 82.5,62.33 83.8,61.78 85.1,61.35 86.4,61.05 87.7,60.86 89,60.8 90.3,60.86 91.6,61.05 92.9,61.35 94.2,61.78 95.5,62.33 96.8,62.99 98.1,63.77 99.4,64.66 100.7,65.66 102,66.76 103.3,67.96 104.6,69.26 105.9,70.64 107.2,72.11 108.5,73.66 109.8,75.28 111.1,76.97 112.4,78.72 113.7,80.51 115,82.36 116.3,84.24 117.6,86.15 118.9,88.09 120.2,90.04 121.5,92 122.8,93.96 124.1,95.91 125.4,97.85 126.7,99.76 128,101.64 129.3,103.49 130.6,105.28 131.9,107.03 133.2,108.72 134.5,110.34 135.8,111.89 137.1,113.36 138.4,114.74 139.7,116.04 141,117.24 142.3,118.34 143.6,119.34 144.9,120.23 146.2,121.01 147.5,121.67 148.8,122.22 150.1,122.65 151.4,122.95 152.7,123.14 154,123.2 155.3,123.14 156.6,122.95 157.9,122.65 159.2,122.22 160.5,121.67 161.8,121.01 163.1,120.23 164.4,119.34 165.7,118.34 167,117.24 168.3,116.04 169.6,114.74 170.9,113.36 172.2,111.89 173.5,110.34 174.8,108.72 176.1,107.03 177.4,105.28 178.7,103.49 180,101.64 181.3,99.76 182.6,97.85 183.9,95.91 185.2,93.96 186.5,92 187.8,90.04 189.1,88.09 190.4,86.15 191.7,84.24 193,82.36 194.3,80.51 195.6,78.72 196.9,76.97 198.2,75.28 199.5,73.66 200.8,72.11 202.1,70.64 203.4,69.26 204.7,67.96 206,66.76 207.3,65.66 208.6,64.66 209.9,63.77 211.2,62.99 212.5,62.33 213.8,61.78 215.1,61.35 216.4,61.05 217.7,60.86 219,60.8 220.3,60.86 221.6,61.05 222.9,61.35 224.2,61.78 225.5,62.33 226.8,62.99 228.1,63.77 229.4,64.66 230.7,65.66 232,66.76 233.3,67.96 234.6,69.26 235.9,70.64 237.2,72.11 238.5,73.66 239.8,75.28 241.1,76.97 242.4,78.72 243.7,80.51 245,82.36 246.3,84.24 247.6,86.15 248.9,88.09 250.2,90.04 251.5,92 252.8,93.96 254.1,95.91 255.4,97.85 256.7,99.76 258,101.64 259.3,103.49 260.6,105.28 261.9,107.03 263.2,108.72 264.5,110.34 265.8,111.89 267.1,113.36 268.4,114.74 269.7,116.04 271,117.24 272.3,118.34 273.6,119.34 274.9,120.23 276.2,121.01 277.5,121.67 278.8,122.22 280.1,122.65 281.4,122.95 282.7,123.14 284,123.2" fill="none" stroke="#0f6e56" stroke-width="2.4"/><line x1="24" y1="22" x2="24" y2="96" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="56.5" y1="22" x2="56.5" y2="96" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="31" y1="186" x2="49.5" y2="186" stroke="#0f6e56" stroke-width="2"/><polygon points="24,186 31,182.5 31,189.5" fill="#0f6e56"/><polygon points="56.5,186 49.5,189.5 49.5,182.5" fill="#0f6e56"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="48.25" y="200" text-anchor="middle" fill="#0f6e56" font-size="12">θ′</text><text x="280" y="26" text-anchor="end" fill="#0f172a" font-size="12">C₁</text><text x="280" y="40" text-anchor="end" fill="#0f6e56" font-size="12">C₂</text></g></svg>
:::

Sur l'écran, C₁ (noire) est la tension du haut-parleur, C₂ (verte) celle du microphone, et θ′ est le décalage lu entre deux passages montants par zéro, de C₁ puis de C₂. Une durée se lit en multipliant le nombre de divisions par la base de temps.

::: exemple Le microphone à d = 0,3825 m du haut-parleur (v = 340 m/s)

1. T = 1/N = 0,50 ms et λ = v/N = 340/2000 = 0,17 m. Avec 0,1 ms/div, T occupe 5 divisions de l'écran.
2. d/λ = 0,3825/0,17 = 2,25, donc Δφ = −2π × 2,25 = −4,5π. On retranche 4π : Δφ = −π/2, la vibration du microphone est en quadrature retard sur celle du haut-parleur.
3. Le retard réel du son est θ = d/v = 0,3825/340 = 1,125 ms, soit 2,25 T.
4. L'écran ne montre que le reste modulo T : θ′ = θ − 2T = 0,125 ms = 1,25 division, ce qui retrouve la figure. Alors Δt = n·T + θ′ avec n = 2 : 1,125 = 1,00 + 0,125 ✓.

:::

::: piege
**Erreur : prendre le décalage lu sur l'écran pour le temps de propagation.** Ici θ′ = 0,125 ms (étape 4) alors que le son a mis 1,125 ms. L'erreur tente parce que c'est le seul décalage qu'on voit. Mais l'écran répète les courbes à chaque période : le décalage visible est le reste modulo T. Avec θ′, on trouverait v = d/θ′ = 0,3825/0,000125 = 3060 m/s, neuf fois trop pour de l'air.
:::

| Vibration de M par rapport à S | Δφ (modulo 2π) | Position x de M |
| --- | --- | --- |
| en phase | 0 | x = kλ |
| en opposition de phase | π | x = (2k + 1)λ/2 |
| en quadrature retard | −π/2 | x = (4k + 1)λ/4 |
| en quadrature avance | +π/2 | x = (4k + 3)λ/4 |

::: propriete
**Ce qui reste vrai** — Avec k entier naturel, les positions du tableau sont celles des points effectivement atteints : leur nombre est limité par la longueur de la corde (x ≤ ℓ) ou par le front de l'onde. Pour comparer deux points M₁ et M₂ (x₂ > x₁), on remplace x par x₂ − x₁ : Δφ = φ₂ − φ₁ = −2π(x₂ − x₁)/λ ; ils sont en quadrature quand x₂ − x₁ est un multiple impair de λ/4, la plus petite distance étant λ/4. Deux positions successives du microphone où les courbes sont en phase (elles passent par zéro en même temps, dans le même sens) sont distantes d'une longueur d'onde ; on en tire v = λ·N. L'amplitude de C₂ est plus petite que celle de C₁ : le son est une onde sphérique, et la dilution de l'énergie l'affaiblit avec la distance. Cas limite : la première quadrature avance est à 3λ/4, car à λ/4 la vibration est déjà en retard et non en avance.
:::

::: verifie À toi : mesurer la célérité du son
Un haut-parleur émet à N = 1600 Hz. Les courbes C₁ et C₂ sont en phase (elles passent par zéro en même temps, dans le même sens) pour des positions successives du microphone à 5,00 cm puis 26,25 cm. Calculer λ puis v, et donner la position, entre ces deux-là, où les courbes sont en miroir.

---

Deux positions successives en phase sont séparées de λ : λ = 26,25 − 5,00 = 21,25 cm, donc v = λ·N = 0,2125 × 1600 = 340 m/s. Les courbes sont en miroir (opposition de phase) à une demi-longueur d'onde de la première position : 5,00 + 10,625 ≈ 15,6 cm.
:::

::: retenir
Δφ = −2πx/λ = −2πθ/T : en phase pour x = kλ, en opposition pour x = (2k + 1)λ/2, en quadrature retard pour x = (4k + 1)λ/4 ; l'écran ne montre que θ modulo T.
:::

## 📸 L'aspect de la corde à un instant donné : la sinusoïde des espaces et son front

Toujours la corde du vibreur (N = 50 Hz ; v = 8,0 m/s ; a = 4,0 mm), la source ayant démarré à t = 0 en montant. À l'instant t₁ = 70 ms on la photographie devant une règle graduée : elle ne vibre que sur une partie de sa longueur.
Où s'arrête l'onde, et quelle forme a la corde ?

::: definition
**Aspect de la corde et front d'onde** — À un instant t, la corde est une sinusoïde de la variable x, de période λ : yt(x) = a sin(ωt − 2πx/λ), tant que x ≤ xf. Au-delà du **front d'onde**, d'abscisse xf = v·t = n·λ avec n = t/T, la corde est encore au repos.
:::

::: figure Aspect de la corde à t₁ = 70 ms : sinusoïde de période λ = 16 cm entre la source S et le front d'onde xf = 56 cm, corde au repos au-delà
<svg viewBox="0 0 340 202"><title>Aspect de la corde à t₁ = 70 ms : sinusoïde d'amplitude 4 mm et de période 16 cm entre la source S et le front d'onde situé à 56 cm, corde au repos au-delà</title><line x1="24" y1="92" x2="328" y2="92" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,92 328,96 328,88" fill="#0f172a"/><line x1="30" y1="162" x2="30" y2="22" stroke="#0f172a" stroke-width="1.6"/><polygon points="30,14 34,22 26,22" fill="#0f172a"/><polyline points="30,92 31.29,87.17 32.58,82.4 33.86,77.75 35.15,73.27 36.44,69.01 37.73,65.03 39.02,61.38 40.3,58.1 41.59,55.22 42.88,52.8 44.17,50.84 45.46,49.38 46.74,48.44 48.03,48.02 49.32,48.14 50.61,48.78 51.9,49.95 53.18,51.62 54.47,53.78 55.76,56.4 57.05,59.46 58.34,62.9 59.62,66.7 60.91,70.8 62.2,75.16 63.49,79.72 64.78,84.44 66.06,89.24 67.35,94.07 68.64,98.88 69.93,103.61 71.22,108.2 72.5,112.59 73.79,116.73 75.08,120.58 76.37,124.07 77.66,127.19 78.94,129.87 80.23,132.1 81.52,133.85 82.81,135.09 84.1,135.8 85.38,135.99 86.67,135.65 87.96,134.78 89.25,133.4 90.54,131.51 91.82,129.15 93.11,126.34 94.4,123.11 95.69,119.51 96.98,115.58 98.26,111.36 99.55,106.9 100.84,102.27 102.13,97.51 103.42,92.69 104.7,87.86 105.99,83.08 107.28,78.4 108.57,73.89 109.86,69.6 111.14,65.58 112.43,61.88 113.72,58.54 115.01,55.61 116.3,53.11 117.58,51.09 118.87,49.56 120.16,48.54 121.45,48.05 122.74,48.09 124.02,48.66 125.31,49.75 126.6,51.35 127.89,53.44 129.18,56 130.46,59 131.75,62.39 133.04,66.14 134.33,70.2 135.62,74.53 136.9,79.06 138.19,83.76 139.48,88.55 140.77,93.38 142.06,98.2 143.34,102.94 144.63,107.55 145.92,111.98 147.21,116.16 148.5,120.05 149.78,123.6 151.07,126.77 152.36,129.52 153.65,131.81 154.94,133.63 156.22,134.94 157.51,135.73 158.8,136 160.09,135.73 161.38,134.94 162.66,133.63 163.95,131.81 165.24,129.52 166.53,126.77 167.82,123.6 169.1,120.05 170.39,116.16 171.68,111.98 172.97,107.55 174.26,102.94 175.54,98.2 176.83,93.38 178.12,88.55 179.41,83.76 180.7,79.06 181.98,74.53 183.27,70.2 184.56,66.14 185.85,62.39 187.14,59 188.42,56 189.71,53.44 191,51.35 192.29,49.75 193.58,48.66 194.86,48.09 196.15,48.05 197.44,48.54 198.73,49.56 200.02,51.09 201.3,53.11 202.59,55.61 203.88,58.54 205.17,61.88 206.46,65.58 207.74,69.6 209.03,73.89 210.32,78.4 211.61,83.08 212.9,87.86 214.18,92.69 215.47,97.51 216.76,102.27 218.05,106.9 219.34,111.36 220.62,115.58 221.91,119.51 223.2,123.11 224.49,126.34 225.78,129.15 227.06,131.51 228.35,133.4 229.64,134.78 230.93,135.65 232.22,135.99 233.5,135.8 234.79,135.09 236.08,133.85 237.37,132.1 238.66,129.87 239.94,127.19 241.23,124.07 242.52,120.58 243.81,116.73 245.1,112.59 246.38,108.2 247.67,103.61 248.96,98.88 250.25,94.07 251.54,89.24 252.82,84.44 254.11,79.72 255.4,75.16 256.69,70.8 257.98,66.7 259.26,62.9 260.55,59.46 261.84,56.4 263.13,53.78 264.42,51.62 265.7,49.95 266.99,48.78 268.28,48.14 269.57,48.02 270.86,48.44 272.14,49.38 273.43,50.84 274.72,52.8 276.01,55.22 277.3,58.1 278.58,61.38 279.87,65.03 281.16,69.01 282.45,73.27 283.74,77.75 285.02,82.4 286.31,87.17 287.6,92" fill="none" stroke="#0f172a" stroke-width="2.6"/><line x1="287.6" y1="92" x2="324.4" y2="92" stroke="#0f172a" stroke-width="2.6"/><line x1="37" y1="146" x2="96.6" y2="146" stroke="#0f6e56" stroke-width="2.2"/><polygon points="30,146 37,142.5 37,149.5" fill="#0f6e56"/><polygon points="103.6,146 96.6,149.5 96.6,142.5" fill="#0f6e56"/><line x1="103.6" y1="98" x2="103.6" y2="152" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="30" y1="98" x2="30" y2="152" stroke="#64748b" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="287.6" y1="34" x2="287.6" y2="102" stroke="#d97706" stroke-width="1.8" stroke-dasharray="4 3"/><line x1="103.6" y1="88" x2="103.6" y2="96" stroke="#0f172a" stroke-width="1.4"/><line x1="177.2" y1="88" x2="177.2" y2="96" stroke="#0f172a" stroke-width="1.4"/><line x1="250.8" y1="88" x2="250.8" y2="96" stroke="#0f172a" stroke-width="1.4"/><line x1="324.4" y1="88" x2="324.4" y2="96" stroke="#0f172a" stroke-width="1.4"/><line x1="26" y1="48" x2="34" y2="48" stroke="#0f172a" stroke-width="1.4"/><line x1="26" y1="136" x2="34" y2="136" stroke="#0f172a" stroke-width="1.4"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="66.8" y="142" text-anchor="middle" fill="#0f6e56" font-size="12">λ = 16 cm</text><text x="287.6" y="30" text-anchor="middle" fill="#d97706" font-size="12">front d'onde</text><text x="103.6" y="110" text-anchor="middle" fill="#0f172a" font-size="11">16</text><text x="177.2" y="110" text-anchor="middle" fill="#0f172a" font-size="11">32</text><text x="250.8" y="110" text-anchor="middle" fill="#0f172a" font-size="11">48</text><text x="324.4" y="110" text-anchor="middle" fill="#0f172a" font-size="11">64</text><text x="22" y="52" text-anchor="end" fill="#0f172a" font-size="11">+4</text><text x="22" y="140" text-anchor="end" fill="#0f172a" font-size="11">−4</text><text x="334" y="84" text-anchor="end" fill="#0f172a" font-size="11">x (cm)</text><text x="4" y="10" text-anchor="start" fill="#0f172a" font-size="11">y (mm)</text><text x="20" y="108" text-anchor="end" fill="#0f172a" font-size="13">S</text></g></svg>
:::

Sur la figure, la sinusoïde a pour période λ entre S et le front xf, et la corde est plate au-delà : ce graphe est celui de y en fonction de x, pas de y en fonction de t.

::: exemple Tracer l'aspect de la corde à t₁ = 70 ms

1. T = 20 ms, donc n = t₁/T = 70/20 = 3,5 et xf = v·t₁ = 8,0 × 0,070 = 0,56 m = 3,5 λ, avec λ = 0,16 m. Pour x > xf, la corde est au repos.
2. ωt₁ = 100π × 0,070 = 7π, soit π modulo 2π. Pour x ≤ xf : y = a sin(π − 2πx/λ) = a sin(2πx/λ).
3. Contrôle : en x = 0, y = 0, et la source est bien à l'équilibre à cet instant (yS = a sin 7π = 0) ; en x = xf, y = a sin(7π) = 0, le front est au repos ✓.
4. Méthode rapide : on dessine la sinusoïde de période λ en partant du front, juste derrière lequel la corde est au-dessus de l'axe puisque la source a démarré en montant.
5. À t₂ = 85 ms, l'onde a avancé de v(t₂ − t₁) = 8,0 × 0,015 = 0,12 m = 0,75 λ : xf2 = 0,68 m, et toute la sinusoïde est décalée de 0,12 m vers la droite.

:::

::: piege
**Erreur : lire 16 cm entre deux crêtes de cet aspect et en faire une période T de 0,16 s.** L'erreur tente parce que la courbe a la même forme que le diagramme de mouvement d'un point. Mais l'abscisse est ici une position : la distance entre deux crêtes est la longueur d'onde λ (étape 1 : λ = 0,16 m, alors que T = 20 ms).
:::

::: methode
**Monter ou descendre ?** — Pour savoir si un point de la corde monte ou descend à l'instant de la photo, on décale la courbe de quelques millimètres vers la droite : le point prend la valeur qu'avait son voisin de gauche, plus proche de la source. Si ce voisin est plus haut, le point monte ; s'il est plus bas, il descend ; au sommet d'une crête ou au fond d'un creux, le point est un instant immobile. Sur la figure, le point d'abscisse 2 cm (y = a sin(π/4) ≈ 2,8 mm) a un voisin de gauche plus bas : il descend ; le point d'abscisse 4 cm, au sommet de la première crête, est un instant immobile.
:::

::: propriete
**Ce qui reste vrai** — Tant que xf < ℓ, une partie de la corde est au repos ; dès que xf dépasse la longueur de la corde, toute la corde vibre et l'aspect est une sinusoïde complète de période λ. Si la source part avec une phase initiale φS, l'aspect devient y(x) = a sin(ωt + φS − 2πx/λ). Cas limite : à t < T, l'onde n'a pas encore parcouru une longueur d'onde, et la corde n'est ébranlée que sur un arc de sinusoïde.
:::

::: verifie À toi : un autre instant
Même corde, à t = 55 ms. Calculer xf puis donner y en fonction de x pour x ≤ xf.

---

n = 55/20 = 2,75, donc xf = v·t = 8,0 × 0,055 = 0,44 m = 2,75 λ. ωt = 100π × 0,055 = 5,5π, soit 1,5π modulo 2π : y = a sin(1,5π − 2πx/λ) = −a cos(2πx/λ) pour x ≤ 0,44 m ; au-delà la corde est au repos. Contrôle : en x = xf, −cos(5,5π) = 0 ✓.
:::

::: retenir
À l'instant t, y(x) = a sin(ωt − 2πx/λ) jusqu'au front xf = v·t = n·λ, corde au repos au-delà ; la période de cette courbe est λ, pas T.
:::

## 🔦 Le stroboscope : figer ou ralentir une onde

La corde du vibreur (N = 50 Hz) vibre trop vite pour l'œil, qui garde une impression lumineuse pendant environ 0,1 s : on ne voit qu'une bande floue. Un stroboscope envoie des éclairs brefs, à intervalles réguliers Te, au lieu d'une lumière continue.
Comment régler Te pour figer la corde, ou pour la voir au ralenti ?

::: definition
**Stroboscopie** — Un stroboscope émet des éclairs de période Te, de fréquence Ne = 1/Te. On observe une **immobilité apparente** lorsque Te = kT, avec k entier non nul, c'est-à-dire Ne = N/k. Si Te est légèrement supérieure à kT, l'onde semble avancer lentement dans le sens réel ; si Te est légèrement inférieure à kT, elle semble avancer lentement en sens inverse.
:::

::: figure Un point qui oscille à 50 Hz (courbe grise) éclairé à 45 Hz (points orange) : d'un éclair au suivant, le point a fait un tour et un neuvième de tour, d'où un mouvement apparent lent
<svg viewBox="0 0 340 196"><title>Stroboscope à 45 Hz éclairant un point qui oscille à 50 Hz : les points orange des éclairs 0 à 4 avancent chacun d'un neuvième de tour dans le cycle</title><line x1="30" y1="88" x2="326" y2="88" stroke="#0f172a" stroke-width="1.6"/><polygon points="334,88 326,92 326,84" fill="#0f172a"/><line x1="36" y1="150" x2="36" y2="22" stroke="#0f172a" stroke-width="1.6"/><polygon points="36,14 40,22 32,22" fill="#0f172a"/><polyline points="36,88 36.95,83.63 37.9,79.3 38.85,75.06 39.8,70.95 40.75,67.01 41.7,63.27 42.65,59.78 43.6,56.56 44.55,53.66 45.5,51.1 46.45,48.9 47.4,47.09 48.35,45.68 49.3,44.7 50.25,44.14 51.2,44.01 52.15,44.32 53.1,45.06 54.05,46.23 55,47.8 55.95,49.78 56.9,52.13 57.85,54.84 58.8,57.88 59.75,61.21 60.7,64.81 61.65,68.64 62.6,72.66 63.55,76.83 64.5,81.12 65.45,85.47 66.4,89.84 67.35,94.2 68.3,98.5 69.25,102.69 70.2,106.73 71.15,110.6 72.1,114.23 73.05,117.61 74,120.7 74.95,123.46 75.9,125.87 76.85,127.91 77.8,129.55 78.75,130.78 79.7,131.59 80.65,131.97 81.6,131.91 82.55,131.42 83.5,130.5 84.45,129.16 85.4,127.41 86.35,125.27 87.3,122.77 88.25,119.92 89.2,116.75 90.15,113.3 91.1,109.6 92.05,105.69 93,101.6 93.95,97.37 94.9,93.06 95.85,88.69 96.8,84.32 97.75,79.98 98.7,75.72 99.65,71.59 100.6,67.61 101.55,63.84 102.5,60.31 103.45,57.05 104.4,54.1 105.35,51.48 106.3,49.22 107.25,47.35 108.2,45.88 109.15,44.82 110.1,44.2 111.05,44 112,44.24 112.95,44.91 113.9,46.01 114.85,47.53 115.8,49.44 116.75,51.74 117.7,54.39 118.65,57.38 119.6,60.67 120.55,64.23 121.5,68.02 122.45,72.02 123.4,76.17 124.35,80.44 125.3,84.78 126.25,89.15 127.2,93.51 128.15,97.82 129.1,102.03 130.05,106.11 131,110 131.95,113.68 132.9,117.1 133.85,120.23 134.8,123.05 135.75,125.52 136.7,127.61 137.65,129.32 138.6,130.62 139.55,131.49 140.5,131.94 141.45,131.95 142.4,131.53 143.35,130.67 144.3,129.4 145.25,127.71 146.2,125.64 147.15,123.19 148.1,120.39 149.05,117.27 150,113.86 150.95,110.2 151.9,106.32 152.85,102.25 153.8,98.05 154.75,93.74 155.7,89.38 156.65,85.01 157.6,80.66 158.55,76.39 159.5,72.23 160.45,68.23 161.4,64.42 162.35,60.85 163.3,57.55 164.25,54.54 165.2,51.87 166.15,49.55 167.1,47.62 168.05,46.08 169,44.96 169.95,44.27 170.9,44 171.85,44.17 172.8,44.78 173.75,45.81 174.7,47.26 175.65,49.11 176.6,51.35 177.55,53.95 178.5,56.89 179.45,60.13 180.4,63.65 181.35,67.41 182.3,71.38 183.25,75.5 184.2,79.76 185.15,84.09 186.1,88.46 187.05,92.83 188,97.15 188.95,101.38 189.9,105.47 190.85,109.4 191.8,113.11 192.75,116.58 193.7,119.76 194.65,122.63 195.6,125.15 196.55,127.31 197.5,129.08 198.45,130.44 199.4,131.38 200.35,131.9 201.3,131.98 202.25,131.62 203.2,130.84 204.15,129.63 205.1,128.01 206.05,125.99 207,123.6 207.95,120.85 208.9,117.78 209.85,114.42 210.8,110.79 211.75,106.94 212.7,102.9 213.65,98.72 214.6,94.43 215.55,90.07 216.5,85.7 217.45,81.34 218.4,77.06 219.35,72.88 220.3,68.85 221.25,65.01 222.2,61.4 223.15,58.05 224.1,55 225.05,52.27 226,49.89 226.95,47.9 227.9,46.3 228.85,45.11 229.8,44.35 230.75,44.02 231.7,44.12 232.65,44.66 233.6,45.62 234.55,47.01 235.5,48.8 236.45,50.97 237.4,53.52 238.35,56.4 239.3,59.6 240.25,63.08 241.2,66.8 242.15,70.74 243.1,74.84 244.05,79.08 245,83.4 245.95,87.77 246.9,92.14 247.85,96.47 248.8,100.72 249.75,104.84 250.7,108.79 251.65,112.54 252.6,116.05 253.55,119.28 254.5,122.19 255.45,124.78 256.4,126.99 257.35,128.82 258.3,130.25 259.25,131.26 260.2,131.85 261.15,131.99 262.1,131.71 263.05,130.99 264,129.85 264.95,128.29 265.9,126.33 266.85,124 267.8,121.31 268.75,118.29 269.7,114.97 270.65,111.38 271.6,107.56 272.55,103.55 273.5,99.39 274.45,95.11 275.4,90.76 276.35,86.39 277.3,82.03 278.25,77.73 279.2,73.53 280.15,69.47 281.1,65.6 282.05,61.95 283,58.56 283.95,55.46 284.9,52.68 285.85,50.25 286.8,48.19 287.75,46.52 288.7,45.27 289.65,44.44 290.6,44.04 291.55,44.07 292.5,44.54 293.45,45.44 294.4,46.76 295.35,48.49 296.3,50.6 297.25,53.09 298.2,55.93 299.15,59.08 300.1,62.51 301.05,66.2 302,70.1 302.95,74.18 303.9,78.4 304.85,82.71 305.8,87.08 306.75,91.45 307.7,95.79 308.65,100.05 309.6,104.2 310.55,108.18 311.5,111.96 312.45,115.51 313.4,118.79 314.35,121.76 315.3,124.39 316.25,126.67 317.2,128.56 318.15,130.05 319.1,131.13 320.05,131.78 321,132" fill="none" stroke="#94a3b8" stroke-width="2"/><line x1="36" y1="150" x2="36" y2="88" stroke="#d97706" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="36" cy="88" r="5" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/><line x1="102.67" y1="150" x2="102.67" y2="59.72" stroke="#d97706" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="102.67" cy="59.72" r="5" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/><line x1="169.33" y1="150" x2="169.33" y2="44.67" stroke="#d97706" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="169.33" cy="44.67" r="5" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/><line x1="236" y1="150" x2="236" y2="49.89" stroke="#d97706" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="236" cy="49.89" r="5" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/><line x1="302.67" y1="150" x2="302.67" y2="72.95" stroke="#d97706" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="302.67" cy="72.95" r="5" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"><text x="36" y="164" text-anchor="middle" fill="#d97706" font-size="12">0</text><text x="102.67" y="164" text-anchor="middle" fill="#d97706" font-size="12">1</text><text x="169.33" y="164" text-anchor="middle" fill="#d97706" font-size="12">2</text><text x="236" y="164" text-anchor="middle" fill="#d97706" font-size="12">3</text><text x="302.67" y="164" text-anchor="middle" fill="#d97706" font-size="12">4</text><text x="330" y="80" text-anchor="end" fill="#0f172a" font-size="11">t</text><text x="4" y="10" text-anchor="start" fill="#0f172a" font-size="11">y</text><text x="178.5" y="184" text-anchor="middle" fill="#d97706" font-size="11">numéro de l'éclair</text></g></svg>
:::

Sur la figure, la courbe grise est le mouvement réel d'un point, et les points orange numérotés de 0 à 4 sont ce que l'œil retient : d'un éclair au suivant, le point a fait un tour et un neuvième de tour, d'où une succession lente.

::: exemple Régler le stroboscope sur la corde de N = 50 Hz (T = 20 ms)

1. Ne = 50 Hz : Te = 20 ms = T (k = 1). Entre deux éclairs, chaque point a fait une oscillation exacte et est dans le même état : la corde paraît figée, et on peut mesurer λ avec une règle.
2. Ne = 25 Hz : Te = 40 ms = 2T (k = 2). Deux oscillations exactes entre deux éclairs : la corde paraît encore figée.
3. Ne = 45 Hz : Te = 22,2 ms, un peu plus que T. Entre deux éclairs le point a fait une oscillation et un peu plus : on le revoit un peu plus loin dans son cycle, et l'onde paraît avancer lentement dans le sens réel.
4. Ne = 55 Hz : Te = 18,2 ms, un peu moins que T. On revoit le point un peu avant la fin de son cycle : l'onde paraît avancer lentement en sens inverse.
5. Sur un ressort qui porte une onde longitudinale, un éclairage à Ne = N fige les zones comprimées et dilatées, régulièrement espacées : la distance entre les centres de deux zones comprimées consécutives est λ.

:::

::: piege
**Erreur : croire qu'un stroboscope un peu plus rapide que la source fait avancer l'onde dans le sens réel**, parce que « plus d'éclairs, plus d'avance ». Pour Ne = 55 Hz (étape 4), Te est plus petite que T, et l'onde paraît reculer. L'erreur tente parce qu'on compare les fréquences. Ce qui décide du sens est la comparaison de Te avec kT : un éclair qui arrive trop tôt montre le point en retard dans son cycle.
:::

::: propriete
**Ce qui reste vrai** — L'immobilité se produit pour Ne = N/k (k = 1, 2, 3…). Pour que le stroboscope serve, l'œil doit séparer les éclairs de l'image précédente : au-dessous de 10 Hz, deux éclairs sont séparés de plus de 0,1 s et l'œil voit des images distinctes, d'où l'usage au-delà de 10 Hz. Cas limite : plus Te est proche de kT, plus le ralenti est lent ; à Te = kT exactement, il devient immobilité.
:::

::: verifie À toi : un vibreur de 60 Hz
Un vibreur oscille à N = 60 Hz ; le stroboscope est réglé sur Ne = 61 Hz. Quelle est l'apparence de l'onde ?

---

T = 1/60 = 16,7 ms et Te = 1/61 = 16,4 ms. Te est un peu inférieure à T (k = 1) : l'onde paraît avancer lentement en sens inverse du sens réel.
:::

::: retenir
Immobilité si Te = kT (Ne = N/k) ; ralenti dans le sens réel si Te est un peu plus grande que kT, en sens inverse si elle est un peu plus petite.
:::

> 🏆 Quête franchie, héros ! Tu sais distinguer l'énergie qui voyage de la matière qui reste, classer une onde transversale ou longitudinale, calculer une célérité et une longueur d'onde, écrire l'équation horaire d'un point, lire un déphasage et un oscillogramme, tracer l'aspect d'une corde avec son front et régler un stroboscope.
