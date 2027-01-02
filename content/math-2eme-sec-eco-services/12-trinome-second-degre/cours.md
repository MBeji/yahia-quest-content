# 🏰 Le trinôme du second degré : la forteresse aux deux portes

> 💡 « Deux portes, une porte ou aucune : avant d'entrer, interroge le gardien Δ. »

## 🔧 Trinôme du second degré et forme canonique

Une pâtisserie vend x centaines de gâteaux par mois. Son bénéfice, en centaines de DT, est B(x) = −2x² + 16x − 14 (valeurs d'illustration).
Sous cette forme, on ne voit ni le plus grand bénéfice, ni les quantités à éviter. Peut-on écrire B(x) autrement, pour les voir ?

::: definition
Soit a, b et c trois réels, avec a ≠ 0. L'expression ax² + bx + c s'appelle **trinôme du second degré**.

On pose Δ = b² − 4ac (on lit « delta »). Alors, pour tout réel x :

ax² + bx + c = a[(x + b/(2a))² − Δ/(4a²)]

Cette écriture s'appelle la **forme canonique** du trinôme. La variable x n'y apparaît plus qu'une fois.
:::

::: exemple Le bénéfice de la pâtisserie

1. a = −2, b = 16 et c = −14 : on recopie chaque coefficient avec son signe.
2. Δ = 16² − 4 × (−2) × (−14) = 256 − 112 = 144.
3. b/(2a) = 16/(−4) = −4 et Δ/(4a²) = 144/16 = 9, donc B(x) = −2[(x − 4)² − 9].
4. On développe pour contrôler : −2[x² − 8x + 16 − 9] = −2x² + 16x − 14.
5. On lit : B(x) = −2(x − 4)² + 18. Comme −2(x − 4)² ≤ 0, le bénéfice ne dépasse jamais 18, et il vaut 18 pour x = 4.

:::

::: piege Perdre le signe de a dans b/(2a)
**Erreur : « b/(2a) = 16/4 = 4, donc B(x) = −2[(x + 4)² − 9] ».** Cela tente car on calcule 2 × 2 = 4 sans regarder le signe. Ici 2a = −4, donc b/(2a) = −4. Un essai avec x = 1 le montre : l'écriture fausse donne −2 × 16 = −32, alors que B(1) = 0. L'essai avec x = 0 ne montre rien, car les deux écritures donnent −14.
:::

::: methode Écrire une forme canonique

1. Relever a, b et c avec leurs signes.
2. Calculer Δ, puis b/(2a) et Δ/(4a²).
3. Remplacer dans a[(x + b/(2a))² − Δ/(4a²)], puis développer pour contrôler.

Avec Δ négatif : pour 2x² + 3x + 5, Δ = 9 − 40 = −31 et la forme canonique est 2[(x + 3/4)² + 31/16], car retrancher un nombre négatif revient à ajouter son opposé.

Cas limites : si b = 0, le carré est simplement x² ; si Δ = 0, il ne reste que le carré. Ainsi 3x² − 12x + 12 = 3(x − 2)².
:::

::: verifie À toi : un trinôme avec a = 1
Écris la forme canonique de g(x) = x² + 6x + 4.

---

Δ = 36 − 16 = 20, b/(2a) = 3 et Δ/(4a²) = 20/4 = 5. Donc g(x) = (x + 3)² − 5. Contrôle : x² + 6x + 9 − 5 = x² + 6x + 4.
:::

::: retenir
ax² + bx + c = a[(x + b/(2a))² − Δ/(4a²)], avec a ≠ 0 et Δ = b² − 4ac.
:::

## 🏔️ La parabole d'équation y = ax² + bx + c

La pâtisserie veut maintenant dessiner la courbe de B(x) = −2x² + 16x − 14.
Où placer le sommet, et dans quel sens tourner la courbe, sans calculer des dizaines de points ?

::: figure Le bénéfice de la pâtisserie : la courbe monte jusqu'au sommet S(4 ; 18), puis descend
<svg viewBox="0 0 320 250"><title>Parabole d&#x27;équation y = −2x² + 16x − 14, de sommet (4 ; 18)</title><line x1="16" y1="139" x2="304" y2="139" stroke="#0f172a" stroke-width="1.6"/><line x1="39.5" y1="234" x2="39.5" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,139 297,135.5 297,142.5" fill="#0f172a"/><polygon points="39.5,16 36,23 43,23" fill="#0f172a"/><line x1="98.3" y1="136" x2="98.3" y2="142" stroke="#0f172a" stroke-width="1.3"/><text x="98.3" y="153" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="215.8" y1="136" x2="215.8" y2="142" stroke="#0f172a" stroke-width="1.3"/><text x="215.8" y="153" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="274.6" y1="136" x2="274.6" y2="142" stroke="#0f172a" stroke-width="1.3"/><text x="274.6" y="153" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="36.5" y1="194.9" x2="42.5" y2="194.9" stroke="#0f172a" stroke-width="1.3"/><text x="33.5" y="198.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−10</text><line x1="36.5" y1="83.1" x2="42.5" y2="83.1" stroke="#0f172a" stroke-width="1.3"/><text x="33.5" y="87.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="300" y="132" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="47.5" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="157.1" y1="228.4" x2="157.1" y2="27.2" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="39.5" y1="38.4" x2="157.1" y2="38.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="39.5,217.2 42.4,208.4 45.4,199.8 48.3,191.4 51.3,183.2 54.2,175.3 57.1,167.6 60.1,160.1 63,152.8 66,145.8 68.9,139 71.8,132.4 74.8,126 77.7,119.9 80.7,113.9 83.6,108.2 86.5,102.8 89.5,97.5 92.4,92.5 95.3,87.7 98.3,83.1 101.2,78.7 104.2,74.6 107.1,70.7 110,67 113,63.5 115.9,60.3 118.9,57.3 121.8,54.5 124.7,51.9 127.7,49.5 130.6,47.4 133.6,45.5 136.5,43.8 139.4,42.4 142.4,41.2 145.3,40.1 148.2,39.4 151.2,38.8 154.1,38.5 157.1,38.4 160,38.5 162.9,38.8 165.9,39.4 168.8,40.1 171.8,41.2 174.7,42.4 177.6,43.8 180.6,45.5 183.5,47.4 186.4,49.5 189.4,51.9 192.3,54.5 195.3,57.3 198.2,60.3 201.1,63.5 204.1,67 207,70.7 210,74.6 212.9,78.7 215.8,83.1 218.8,87.7 221.7,92.5 224.7,97.5 227.6,102.8 230.5,108.2 233.5,113.9 236.4,119.9 239.3,126 242.3,132.4 245.2,139 248.2,145.8 251.1,152.8 254,160.1 257,167.6 259.9,175.3 262.9,183.2 265.8,191.4 268.7,199.8 271.7,208.4 274.6,217.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="157.1" cy="38.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="165.1" y="32.4" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><circle cx="68.9" cy="139" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="59.9" y="131" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><circle cx="245.2" cy="139" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="254.2" y="131" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><circle cx="39.5" cy="217.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="274.6" cy="217.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="32.5" y="42.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">18</text><text x="32.5" y="221.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−14</text><text x="163.1" y="198.9" text-anchor="start" font-size="11" font-weight="700" fill="#475569" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">axe x = 4</text></svg>
:::

Le 4 et le 18 de la forme canonique −2(x − 4)² + 18 sont les coordonnées du sommet S.

::: exemple Étudier la fonction B

1. L'axe est la droite d'équation x = −b/(2a) = −16/(−4) = 4.
2. Le sommet est sur l'axe et sur la courbe : B(4) = −32 + 64 − 14 = 18, donc S(4 ; 18).
3. a = −2 est négatif : la parabole est tournée vers le bas. B est strictement croissante sur ]−∞ ; 4] et strictement décroissante sur [4 ; +∞[.
4. B(0) = −14 donne le point (0 ; −14). Son symétrique par rapport à l'axe est (8 ; −14), car 4 est au milieu de 0 et 8.

:::

::: propriete
Dans un repère orthogonal, la courbe de la fonction f : x ↦ ax² + bx + c (a ≠ 0) est une **parabole** :

- son axe est la droite d'équation x = −b/(2a) ;
- son sommet est S(−b/(2a) ; f(−b/(2a))).

On dit que c'est la parabole d'équation y = ax² + bx + c. Elle est tournée vers le haut si a > 0, vers le bas si a < 0.

C'est la parabole d'équation y = ax², translatée : la forme canonique le montre. Deux repères utiles : la courbe coupe l'axe des ordonnées en (0 ; c), et deux points de même ordonnée sont symétriques par rapport à l'axe.
:::

::: piege Lire le sommet dans ax² + bx + c
**Erreur : « y = x² − 6x + 5 a pour sommet (6 ; 5) ».** Cela tente car les nombres 6 et 5 sont écrits. Mais 5 est l'ordonnée du point d'abscisse 0. L'axe est x = 6/2 = 3, et l'ordonnée du sommet se calcule : 9 − 18 + 5 = −4. Le sommet est (3 ; −4).
:::

::: exemple Retrouver une expression sur un dessin
Une parabole a pour sommet S(−2 ; 9) et coupe l'axe des ordonnées en (0 ; 1). On cherche f(x) = ax² + bx + c.

1. f(0) = 1, donc c = 1.
2. L'axe est x = −2, donc −b/(2a) = −2 et b = 4a.
3. f(−2) = 4a − 2b + c = 4a − 8a + 1 = −4a + 1. C'est l'ordonnée 9 de S, donc a = −2 et b = −8.
4. f(x) = −2x² − 8x + 1. Le signe convient : S est le point le plus haut, a doit être négatif.

:::

::: verifie À toi : sommet et sens de variation
h(x) = 3x² + 12x − 1. Donne l'axe, le sommet et le sens de variation de h.

---

−b/(2a) = −12/6 = −2 : l'axe est la droite x = −2. h(−2) = 12 − 24 − 1 = −13, donc S(−2 ; −13). Comme a = 3 est positif, h est strictement décroissante sur ]−∞ ; −2] et strictement croissante sur [−2 ; +∞[.
:::

::: retenir
Axe x = −b/(2a) ; l'ordonnée du sommet est l'image de −b/(2a) ; le signe de a donne le sens de la parabole.
:::

## 📈 Lire sur le graphique : parabole, droite et axe

Un atelier fabrique x centaines de bougies. Son coût est C(x) = 0,5x² − x + 6 et sa recette R(x) = 3x, en centaines de DT (valeurs d'illustration).
Sur un même dessin, comment voir les productions qui rapportent de l'argent ?

::: figure Le coût est une parabole, la recette une droite : elles se coupent en deux points
<svg viewBox="0 0 320 250"><title>Parabole du coût et droite de la recette, sécantes en (2 ; 6) et (6 ; 18)</title><line x1="16" y1="214.8" x2="304" y2="214.8" stroke="#0f172a" stroke-width="1.6"/><line x1="34.8" y1="234" x2="34.8" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,214.8 297,211.3 297,218.3" fill="#0f172a"/><polygon points="34.8,16 31.3,23 38.3,23" fill="#0f172a"/><line x1="66.1" y1="211.8" x2="66.1" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="66.1" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="97.4" y1="211.8" x2="97.4" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="97.4" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="128.7" y1="211.8" x2="128.7" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="128.7" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="160" y1="211.8" x2="160" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="160" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="191.3" y1="211.8" x2="191.3" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="191.3" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="222.6" y1="211.8" x2="222.6" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="222.6" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="253.9" y1="211.8" x2="253.9" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="253.9" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="285.2" y1="211.8" x2="285.2" y2="217.8" stroke="#0f172a" stroke-width="1.3"/><text x="285.2" y="228.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="31.8" y1="176.3" x2="37.8" y2="176.3" stroke="#0f172a" stroke-width="1.3"/><text x="28.8" y="180.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="31.8" y1="137.8" x2="37.8" y2="137.8" stroke="#0f172a" stroke-width="1.3"/><text x="28.8" y="141.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="31.8" y1="99.4" x2="37.8" y2="99.4" stroke="#0f172a" stroke-width="1.3"/><text x="28.8" y="103.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">18</text><line x1="31.8" y1="60.9" x2="37.8" y2="60.9" stroke="#0f172a" stroke-width="1.3"/><text x="28.8" y="64.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">24</text><text x="300" y="207.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="42.8" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="97.4" y1="214.8" x2="97.4" y2="176.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="222.6" y1="214.8" x2="222.6" y2="99.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="34.8" y1="176.3" x2="97.4" y2="176.3" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="34.8" y1="99.4" x2="222.6" y2="99.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="34.8,214.8 38.1,212.7 41.4,210.7 44.6,208.7 47.9,206.7 51.2,204.7 54.5,202.6 57.8,200.6 61.1,198.6 64.4,196.6 67.7,194.6 70.9,192.5 74.2,190.5 77.5,188.5 80.8,186.5 84.1,184.5 87.4,182.4 90.7,180.4 93.9,178.4 97.2,176.4 100.5,174.4 103.8,172.4 107.1,170.3 110.4,168.3 113.7,166.3 117,164.3 120.2,162.3 123.5,160.2 126.8,158.2 130.1,156.2 133.4,154.2 136.7,152.2 140,150.1 143.3,148.1 146.5,146.1 149.8,144.1 153.1,142.1 156.4,140 159.7,138 163,136 166.3,134 169.5,132 172.8,129.9 176.1,127.9 179.4,125.9 182.7,123.9 186,121.9 189.3,119.8 192.6,117.8 195.8,115.8 199.1,113.8 202.4,111.8 205.7,109.7 209,107.7 212.3,105.7 215.6,103.7 218.9,101.7 222.1,99.6 225.4,97.6 228.7,95.6 232,93.6 235.3,91.6 238.6,89.5 241.9,87.5 245.1,85.5 248.4,83.5 251.7,81.5 255,79.4 258.3,77.4 261.6,75.4 264.9,73.4 268.2,71.4 271.4,69.3 274.7,67.3 278,65.3 281.3,63.3 284.6,61.3 287.9,59.2 291.2,57.2 294.5,55.2 297.7,53.2" fill="none" stroke="#b45309" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="34.8,176.3 37.9,176.9 41,177.4 44.2,177.9 47.3,178.3 50.4,178.7 53.6,179 56.7,179.2 59.8,179.4 63,179.5 66.1,179.5 69.2,179.5 72.3,179.4 75.5,179.2 78.6,179 81.7,178.7 84.9,178.3 88,177.9 91.1,177.4 94.3,176.9 97.4,176.3 100.5,175.6 103.7,174.9 106.8,174.1 109.9,173.2 113,172.3 116.2,171.3 119.3,170.2 122.4,169.1 125.6,167.9 128.7,166.7 131.8,165.4 135,164 138.1,162.5 141.2,161 144.3,159.5 147.5,157.8 150.6,156.1 153.7,154.4 156.9,152.5 160,150.6 163.1,148.7 166.3,146.7 169.4,144.6 172.5,142.4 175.7,140.2 178.8,138 181.9,135.6 185,133.2 188.2,130.7 191.3,128.2 194.4,125.6 197.6,122.9 200.7,120.2 203.8,117.4 207,114.6 210.1,111.7 213.2,108.7 216.3,105.6 219.5,102.5 222.6,99.4 225.7,96.1 228.9,92.8 232,89.4 235.1,86 238.3,82.5 241.4,79 244.5,75.3 247.7,71.7 250.8,67.9 253.9,64.1 257,60.2 260.2,56.3 263.3,52.3 266.4,48.2 269.6,44.1 272.7,39.9 275.8,35.6 279,31.3 282.1,26.9 285.2,22.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="97.4" cy="176.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="222.6" cy="99.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="268.1" y="28.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">coût C</text><text x="269.6" y="116.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">recette R</text></svg>
:::

::: exemple Coût et recette

1. Les points communs ont pour abscisses 2 et 6. Contrôle par le calcul : C(2) = 6 = R(2) et C(6) = 18 = R(6).
2. Entre 2 et 6, la parabole est **au-dessous** de la droite : C(x) < R(x), l'atelier fait un bénéfice.
3. Avant 2 et après 6, elle est au-dessus : C(x) > R(x), c'est une perte.
4. Une courbe coupe ou touche une droite là où les deux formules sont égales : 2 et 6 sont donc les solutions de 0,5x² − x + 6 = 3x.

:::

::: figure La partie tracée sous l'axe des abscisses correspond aux valeurs négatives
<svg viewBox="0 0 310 230"><title>Parabole d&#x27;équation y = x² − 6x + 5, sous l&#x27;axe entre 1 et 5</title><line x1="16" y1="131.5" x2="294" y2="131.5" stroke="#0f172a" stroke-width="1.6"/><line x1="49.1" y1="214" x2="49.1" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="294,131.5 287,128 287,135" fill="#0f172a"/><polygon points="49.1,16 45.6,23 52.6,23" fill="#0f172a"/><line x1="115.3" y1="128.5" x2="115.3" y2="134.5" stroke="#0f172a" stroke-width="1.3"/><text x="115.3" y="145.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="148.4" y1="128.5" x2="148.4" y2="134.5" stroke="#0f172a" stroke-width="1.3"/><text x="148.4" y="145.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="181.5" y1="128.5" x2="181.5" y2="134.5" stroke="#0f172a" stroke-width="1.3"/><text x="181.5" y="145.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="247.7" y1="128.5" x2="247.7" y2="134.5" stroke="#0f172a" stroke-width="1.3"/><text x="247.7" y="145.5" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="46.1" y1="197.5" x2="52.1" y2="197.5" stroke="#0f172a" stroke-width="1.3"/><text x="43.1" y="201.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="46.1" y1="164.5" x2="52.1" y2="164.5" stroke="#0f172a" stroke-width="1.3"/><text x="43.1" y="168.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="46.1" y1="98.5" x2="52.1" y2="98.5" stroke="#0f172a" stroke-width="1.3"/><text x="43.1" y="102.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="46.1" y1="65.5" x2="52.1" y2="65.5" stroke="#0f172a" stroke-width="1.3"/><text x="43.1" y="69.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="290" y="124.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="57.1" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="39.2,17.8 41.6,25.7 44,33.4 46.4,41 48.9,48.3 51.3,55.5 53.7,62.5 56.2,69.4 58.6,76 61,82.5 63.4,88.8 65.9,94.9 68.3,100.9 70.7,106.6 73.1,112.2 75.6,117.6 78,122.9 80.4,127.9 82.9,132.8 85.3,137.5 87.7,142 90.1,146.4 92.6,150.6 95,154.6 97.4,158.4 99.8,162 102.3,165.5 104.7,168.8 107.1,171.9 109.5,174.8 112,177.5 114.4,180.1 116.8,182.5 119.3,184.7 121.7,186.8 124.1,188.6 126.5,190.3 129,191.8 131.4,193.2 133.8,194.3 136.2,195.3 138.7,196.1 141.1,196.7 143.5,197.1 146,197.4 148.4,197.5 150.8,197.4 153.2,197.1 155.7,196.7 158.1,196.1 160.5,195.3 162.9,194.3 165.4,193.2 167.8,191.8 170.2,190.3 172.7,188.6 175.1,186.8 177.5,184.7 179.9,182.5 182.4,180.1 184.8,177.5 187.2,174.8 189.6,171.9 192.1,168.8 194.5,165.5 196.9,162 199.3,158.4 201.8,154.6 204.2,150.6 206.6,146.4 209.1,142 211.5,137.5 213.9,132.8 216.3,127.9 218.8,122.9 221.2,117.6 223.6,112.2 226,106.6 228.5,100.9 230.9,94.9 233.3,88.8 235.8,82.5 238.2,76 240.6,69.4 243,62.5 245.5,55.5 247.9,48.3 250.3,41 252.7,33.4 255.2,25.7 257.6,17.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><polyline points="82.2,131.5 84.4,135.8 86.6,140 88.8,144 91,147.9 93.2,151.7 95.4,155.3 97.6,158.7 99.8,162 102,165.2 104.3,168.2 106.5,171 108.7,173.7 110.9,176.3 113.1,178.7 115.3,181 117.5,183.1 119.7,185.1 121.9,186.9 124.1,188.6 126.3,190.2 128.5,191.6 130.7,192.8 132.9,193.9 135.1,194.9 137.3,195.7 139.6,196.3 141.8,196.8 144,197.2 146.2,197.4 148.4,197.5 150.6,197.4 152.8,197.2 155,196.8 157.2,196.3 159.4,195.7 161.6,194.9 163.8,193.9 166,192.8 168.2,191.6 170.4,190.2 172.7,188.6 174.9,186.9 177.1,185.1 179.3,183.1 181.5,181 183.7,178.7 185.9,176.3 188.1,173.7 190.3,171 192.5,168.2 194.7,165.2 196.9,162 199.1,158.7 201.3,155.3 203.5,151.7 205.7,147.9 208,144 210.2,140 212.4,135.8 214.6,131.5" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="82.2" cy="131.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="76.2" y="145.5" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><circle cx="214.6" cy="131.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="220.6" y="145.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><circle cx="148.4" cy="197.5" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/></svg>
:::

::: exemple La droite peut être l'axe des abscisses
La parabole ci-dessus a pour équation y = x² − 6x + 5.

1. x² − 6x + 5 = 0 : points situés sur l'axe, S₁ = {1 ; 5}.
2. x² − 6x + 5 < 0 : points au-dessous de l'axe, S₂ = ]1 ; 5[.
3. x² − 6x + 5 ≥ 0 : points sur l'axe ou au-dessus, S₃ = ]−∞ ; 1] ∪ [5 ; +∞[.

:::

::: piege Répondre avec les ordonnées
**Erreur : « C(x) = R(x) pour 6 et 18 ».** Cela tente car les points communs sont (2 ; 6) et (6 ; 18), et l'on recopie les hauteurs. 6 et 18 sont des montants en centaines de DT. On cherche x : ce sont les abscisses, 2 et 6.
:::

::: methode Étudier la position d'une parabole et d'une droite

1. Tracer les deux courbes dans le même repère et lire les abscisses des points communs.
2. Contrôler ces abscisses dans les deux formules. Si elles ne tombent pas juste, on donne un encadrement.
3. Dire, entre ces abscisses et en dehors, quelle courbe est au-dessus.

Cas limites : une parabole et une droite peuvent n'avoir aucun point commun. L'équation n'a alors aucune solution, et la même courbe reste toujours au-dessus. Elles peuvent aussi en avoir un seul.
:::

::: verifie À toi : encadrer une solution
On trace la parabole d'équation y = x² et la droite d'équation y = x + 3. Quelle équation leurs points communs résolvent-ils ? Encadre par deux entiers consécutifs la solution positive.

---

En un point commun, x² = x + 3, donc x² − x − 3 = 0. Pour x = 2, la parabole est à 4 et la droite à 5 : la parabole est au-dessous. Pour x = 3, elle est à 9 et la droite à 6 : elle est passée au-dessus. La solution positive est donc entre 2 et 3.
:::

::: retenir
Points communs : on lit les abscisses. Au-dessus : f(x) > g(x). Au-dessous : f(x) < g(x).
:::

## 🔑 Équation du second degré : discriminant et racines

Imprimer q affiches coûte C(q) = 0,2q² + 6q + 80 DT. Une association a exactement 280 DT.
Combien d'affiches peut-elle faire imprimer ? Un graphique ne donnerait qu'une valeur approchée : on veut un calcul exact.

::: definition
L'équation ax² + bx + c = 0, avec a ≠ 0, s'appelle une **équation du second degré**.

Le réel Δ = b² − 4ac s'appelle le **discriminant** du trinôme P(x) = ax² + bx + c. Les solutions de P(x) = 0 s'appellent les **racines** de P(x).
:::

::: exemple Les affiches de l'association

1. On met tout dans un seul membre : 0,2q² + 6q + 80 = 280 devient 0,2q² + 6q − 200 = 0.
2. Δ = 6² − 4 × 0,2 × (−200) = 36 + 160 = 196, et √196 = 14.
3. x′ = (−6 − 14)/0,4 = −50 et x″ = (−6 + 14)/0,4 = 20, car on divise par 2a = 0,4.
4. q compte des affiches : −50 est rejeté. L'association fait imprimer **20 affiches**. Contrôle : C(20) = 80 + 120 + 80 = 280.

:::

::: piege Perdre un signe dans −4ac
**Erreur : « Δ = 36 − 160 = −124, donc aucune solution ».** Cela tente car la formule contient un signe moins. Mais c = −200 est négatif : −4 × 0,2 × (−200) = +160. Quand a et c sont de signes contraires, −4ac est positif, et donc Δ aussi.
:::

::: propriete
La forme canonique donne l'équation (x + b/(2a))² = Δ/(4a²). Un carré n'est jamais négatif, donc tout dépend du signe de Δ :

- si **Δ < 0**, l'équation n'a aucune solution dans ℝ ;
- si **Δ = 0**, elle a une seule solution, −b/(2a) ;
- si **Δ > 0**, elle a deux solutions, x′ = (−b − √Δ)/(2a) et x″ = (−b + √Δ)/(2a).

:::

::: exemple Quatre équations sans contexte

1. −3x² + 5x = −2 s'écrit −3x² + 5x + 2 = 0. Δ = 25 + 24 = 49, x′ = (−5 − 7)/(−6) = 2 et x″ = (−5 + 7)/(−6) = −1/3. Comme a < 0, x′ est ici la plus grande.
2. 4x² − 20x + 25 = 0 : Δ = 400 − 400 = 0, une seule solution, 20/8 = 5/2.
3. 2x² − 3x + 4 = 0 : Δ = 9 − 32 = −23, aucune solution.
4. x² − 6x + 7 = 0 : Δ = 8 et √8 = 2√2, donc x′ = 3 − √2 et x″ = 3 + √2.

:::

Cas particulier : quand c = 0, on peut factoriser sans calculer Δ. 3x² − 15x = 3x(x − 5) est nul pour x = 0 **ou** x = 5. Diviser par x ferait perdre la solution 0.

::: verifie À toi : une somme d'entiers
On rappelle que 1 + 2 + 3 + … + n = n(n + 1)/2. Pour quel entier n cette somme vaut-elle 300 ?

---

n(n + 1)/2 = 300 donne n² + n − 600 = 0. Δ = 1 + 2 400 = 2 401 = 49². Les racines sont (−1 − 49)/2 = −25 et (−1 + 49)/2 = 24. n est un entier naturel, donc n = 24.
:::

::: retenir
On écrit l'équation sous la forme ax² + bx + c = 0, puis Δ décide : aucune, une ou deux solutions.
:::

## 🧩 Factoriser ; somme et produit des racines

Pour la pâtisserie, B(x) = −2x² + 16x − 14. Le comptable remarque que B(1) = −2 + 16 − 14 = 0.
Peut-il trouver l'autre racine sans calculer Δ ?

::: exemple L'autre racine de B(x)

1. 1 est une racine, car B(1) = 0.
2. Si un trinôme a deux racines x′ et x″, leur produit vaut c/a : ici (−14)/(−2) = 7. Donc 1 × x″ = 7 et x″ = 7.
3. On contrôle avec la somme, qui vaut −b/a = −16/(−2) = 8 : on a bien 1 + 7 = 8.
4. On peut écrire B(x) = −2(x − 1)(x − 7). Pour x = 0, on trouve −2 × (−1) × (−7) = −14 : c'est bien c.

:::

::: propriete
Soit P(x) = ax² + bx + c, avec a ≠ 0.

Si Δ > 0, P(x) a deux racines x′ et x″ et se **factorise** : P(x) = a(x − x′)(x − x″). De plus :

x′ + x″ = −b/a

x′ × x″ = c/a

Cas limites : si Δ = 0, P(x) = a(x + b/(2a))² ; si Δ < 0, P(x) n'a pas de racine et ne se factorise pas ainsi.
:::

On le voit en développant : a(x − x′)(x − x″) = ax² − a(x′ + x″)x + ax′x″. On compare avec ax² + bx + c.

::: piege Oublier le facteur a
**Erreur : « les racines sont 1 et 7, donc B(x) = (x − 1)(x − 7) ».** Cela tente car ce produit s'annule aux bons endroits. Mais il commence par x², et non par −2x² : il donne 7 pour x = 0, au lieu de −14. Le coefficient a reste devant.
:::

::: methode Utiliser une racine évidente

1. Essayer x = 1, puis x = −1 : P(1) = a + b + c et P(−1) = a − b + c sont rapides à calculer.
2. Si l'un des deux est nul, trouver l'autre racine avec le produit c/a.
3. Contrôler avec la somme −b/a.

Exemple : P(x) = 3x² + 8x + 5. P(−1) = 3 − 8 + 5 = 0, donc −1 est une racine. Le produit vaut 5/3, donc l'autre racine est −5/3. Ainsi P(x) = 3(x + 1)(x + 5/3).
:::

::: verifie À toi : une racine est donnée
4 est une racine de 2x² − 7x − 4. Trouve l'autre racine, puis factorise.

---

Le produit des racines vaut −4/2 = −2, donc l'autre est −2/4 = −1/2. La somme confirme : 4 − 1/2 = 7/2 = −b/a. D'où 2x² − 7x − 4 = 2(x − 4)(x + 1/2). Le signe change dans la parenthèse : x − (−1/2) = x + 1/2.
:::

::: retenir
P(x) = a(x − x′)(x − x″), avec x′ + x″ = −b/a et x′ × x″ = c/a.
:::

## 🚦 Signe d'un trinôme du second degré

La pâtisserie a deux racines, 1 et 7 : pour 100 et pour 700 gâteaux, le bénéfice est nul.
Où est-il positif ? Et un trinôme sans racine, quel signe a-t-il ?

::: exemple Le signe de B(x) = −2(x − 1)(x − 7)

1. On étudie chaque facteur, comme pour le signe d'un produit :

| x              | −∞  |     | 1   |     | 7   |     | +∞  |
| -------------- | --- | --- | --- | --- | --- | --- | --- |
| x − 1          |     | −   | 0   | +   |     | +   |     |
| x − 7          |     | −   |     | −   | 0   | +   |     |
| (x − 1)(x − 7) |     | +   | 0   | −   | 0   | +   |     |
| B(x)           |     | −   | 0   | +   | 0   | −   |     |

2. La dernière ligne change tous les signes, car on multiplie par a = −2.
3. Entre les racines, B(x) a le signe de −a : il est positif. À l'extérieur, il a le signe de a : négatif.
4. La pâtisserie gagne de l'argent si elle vend entre 100 et 700 gâteaux, ces deux valeurs exclues.

:::

::: figure En haut a > 0, en bas a < 0 : la parabole coupe l'axe, le touche ou l'évite, selon le signe de Δ
<svg viewBox="0 0 330 248"><title>Six paraboles : position par rapport à l’axe des abscisses selon les signes de a et de Δ</title><text x="55.0" y="14.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Δ &gt; 0</text><line x1="8.0" y1="72" x2="102.0" y2="72" stroke="#0f172a" stroke-width="1.6"/><polyline points="21.0,26.4 22.7,32.6 24.4,38.5 26.1,44.1 27.8,49.3 29.5,54.2 31.2,58.8 32.9,63.1 34.6,67.1 36.3,70.8 38.0,74.1 39.7,77.1 41.4,79.8 43.1,82.2 44.8,84.3 46.5,86.0 48.2,87.5 49.9,88.6 51.6,89.4 53.3,89.8 55.0,90.0 56.7,89.8 58.4,89.4 60.1,88.6 61.8,87.5 63.5,86.0 65.2,84.3 66.9,82.2 68.6,79.8 70.3,77.1 72.0,74.1 73.7,70.8 75.4,67.1 77.1,63.1 78.8,58.8 80.5,54.2 82.2,49.3 83.9,44.1 85.6,38.5 87.3,32.6 89.0,26.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="36.9" cy="72" r="3.6" fill="#0f172a"/><circle cx="73.1" cy="72" r="3.6" fill="#0f172a"/><text x="55.0" y="65.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8">−</text><text x="14.0" y="64.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56">+</text><text x="96.0" y="64.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56">+</text><line x1="8.0" y1="184" x2="102.0" y2="184" stroke="#0f172a" stroke-width="1.6"/><polyline points="21.0,229.6 22.7,223.4 24.4,217.5 26.1,211.9 27.8,206.7 29.5,201.8 31.2,197.2 32.9,192.9 34.6,188.9 36.3,185.2 38.0,181.9 39.7,178.9 41.4,176.2 43.1,173.8 44.8,171.7 46.5,170.0 48.2,168.5 49.9,167.4 51.6,166.6 53.3,166.2 55.0,166.0 56.7,166.2 58.4,166.6 60.1,167.4 61.8,168.5 63.5,170.0 65.2,171.7 66.9,173.8 68.6,176.2 70.3,178.9 72.0,181.9 73.7,185.2 75.4,188.9 77.1,192.9 78.8,197.2 80.5,201.8 82.2,206.7 83.9,211.9 85.6,217.5 87.3,223.4 89.0,229.6" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="36.9" cy="184" r="3.6" fill="#0f172a"/><circle cx="73.1" cy="184" r="3.6" fill="#0f172a"/><text x="55.0" y="200.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56">+</text><text x="14.0" y="202.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8">−</text><text x="96.0" y="202.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8">−</text><text x="165.0" y="14.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Δ = 0</text><line x1="118.0" y1="84" x2="212.0" y2="84" stroke="#0f172a" stroke-width="1.6"/><polyline points="131.0,20.4 132.7,26.6 134.4,32.5 136.1,38.1 137.8,43.3 139.5,48.2 141.2,52.8 142.9,57.1 144.6,61.1 146.3,64.8 148.0,68.1 149.7,71.1 151.4,73.8 153.1,76.2 154.8,78.3 156.5,80.0 158.2,81.5 159.9,82.6 161.6,83.4 163.3,83.8 165.0,84.0 166.7,83.8 168.4,83.4 170.1,82.6 171.8,81.5 173.5,80.0 175.2,78.3 176.9,76.2 178.6,73.8 180.3,71.1 182.0,68.1 183.7,64.8 185.4,61.1 187.1,57.1 188.8,52.8 190.5,48.2 192.2,43.3 193.9,38.1 195.6,32.5 197.3,26.6 199.0,20.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="165.0" cy="84" r="3.6" fill="#0f172a"/><text x="124.0" y="76.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56">+</text><text x="206.0" y="76.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56">+</text><line x1="118.0" y1="172" x2="212.0" y2="172" stroke="#0f172a" stroke-width="1.6"/><polyline points="131.0,235.6 132.7,229.4 134.4,223.5 136.1,217.9 137.8,212.7 139.5,207.8 141.2,203.2 142.9,198.9 144.6,194.9 146.3,191.2 148.0,187.9 149.7,184.9 151.4,182.2 153.1,179.8 154.8,177.7 156.5,176.0 158.2,174.5 159.9,173.4 161.6,172.6 163.3,172.2 165.0,172.0 166.7,172.2 168.4,172.6 170.1,173.4 171.8,174.5 173.5,176.0 175.2,177.7 176.9,179.8 178.6,182.2 180.3,184.9 182.0,187.9 183.7,191.2 185.4,194.9 187.1,198.9 188.8,203.2 190.5,207.8 192.2,212.7 193.9,217.9 195.6,223.5 197.3,229.4 199.0,235.6" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="165.0" cy="172" r="3.6" fill="#0f172a"/><text x="124.0" y="190.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8">−</text><text x="206.0" y="190.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8">−</text><text x="275.0" y="14.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Δ &lt; 0</text><line x1="228.0" y1="92" x2="322.0" y2="92" stroke="#0f172a" stroke-width="1.6"/><polyline points="246.0,29.7 247.4,34.3 248.9,38.5 250.3,42.6 251.8,46.4 253.2,50.0 254.7,53.3 256.1,56.5 257.6,59.3 259.1,62.0 260.5,64.4 261.9,66.6 263.4,68.6 264.9,70.3 266.3,71.8 267.8,73.1 269.2,74.1 270.6,75.0 272.1,75.5 273.6,75.9 275.0,76.0 276.4,75.9 277.9,75.5 279.4,75.0 280.8,74.1 282.2,73.1 283.7,71.8 285.1,70.3 286.6,68.6 288.1,66.6 289.5,64.4 290.9,62.0 292.4,59.3 293.9,56.5 295.3,53.3 296.8,50.0 298.2,46.4 299.6,42.6 301.1,38.5 302.6,34.3 304.0,29.7" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><text x="275.0" y="60.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56">+</text><line x1="228.0" y1="160" x2="322.0" y2="160" stroke="#0f172a" stroke-width="1.6"/><polyline points="246.0,222.3 247.4,217.7 248.9,213.5 250.3,209.4 251.8,205.6 253.2,202.0 254.7,198.7 256.1,195.5 257.6,192.7 259.1,190.0 260.5,187.6 261.9,185.4 263.4,183.4 264.9,181.7 266.3,180.2 267.8,178.9 269.2,177.9 270.6,177.0 272.1,176.5 273.6,176.1 275.0,176.0 276.4,176.1 277.9,176.5 279.4,177.0 280.8,177.9 282.2,178.9 283.7,180.2 285.1,181.7 286.6,183.4 288.1,185.4 289.5,187.6 290.9,190.0 292.4,192.7 293.9,195.5 295.3,198.7 296.8,202.0 298.2,205.6 299.6,209.4 301.1,213.5 302.6,217.7 304.0,222.3" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><text x="275.0" y="204.0" text-anchor="middle" font-size="15" font-weight="700" fill="#1d4ed8">−</text><line x1="110.0" y1="6" x2="110.0" y2="244" stroke="#94a3b8" stroke-width="1"/><line x1="220.0" y1="6" x2="220.0" y2="244" stroke="#94a3b8" stroke-width="1"/><line x1="6" y1="124" x2="324" y2="124" stroke="#94a3b8" stroke-width="1"/></svg>
:::

::: propriete
Soit P(x) = ax² + bx + c, avec a ≠ 0.

- Si **Δ < 0** : pour tout réel x, P(x) ≠ 0, et P(x) et a sont de même signe.
- Si **Δ = 0** : l'unique racine est −b/(2a) ; pour tout autre réel x, P(x) et a sont de même signe.
- Si **Δ > 0** : P(x) a le signe de (−a) entre les racines et le signe de a à l'extérieur des racines.

:::

::: piege Confondre le signe de Δ et celui du trinôme
**Erreur : « Δ = −23, donc 2x² − 3x + 4 est négatif ».** Cela tente car on lit un nombre négatif. Mais Δ dit seulement s'il y a des racines. Ici il n'y en a pas : le trinôme garde partout le signe de a = 2, il est toujours positif. Pour x = 0, il vaut 4.
:::

::: exemple Deux autres cas

1. −x² + 10x − 25 : Δ = 100 − 100 = 0, racine 5. Comme a = −1, le trinôme est strictement négatif pour tout x ≠ 5, et nul pour x = 5.
2. 3x² + 5x − 2 : Δ = 49, racines −2 et 1/3. Comme a = 3, il est négatif sur ]−2 ; 1/3[, positif sur ]−∞ ; −2[ et sur ]1/3 ; +∞[.

:::

::: verifie À toi : du signe à l'inéquation
Donne le signe de −x² + 3x + 10, puis les réels x tels que −x² + 3x + 10 ≥ 0.

---

Δ = 9 + 40 = 49. Les racines sont (−3 − 7)/(−2) = 5 et (−3 + 7)/(−2) = −2. Comme a = −1, le trinôme est positif entre les racines et négatif à l'extérieur. L'égalité est permise, donc on garde −2 et 5 : S = [−2 ; 5].
:::

::: retenir
Entre deux racines : signe de −a. Partout ailleurs, sauf aux racines où il est nul : signe de a.
:::

## 🏆 Optimiser : bénéfice maximal, coût minimal, aire maximale

Un artisan fabrique et vend n lampes par semaine. Le coût total est C(n) = 0,5n² + 4n + 30 DT et chaque lampe se vend 28 DT.
Combien de lampes doit-il fabriquer pour gagner le plus possible ?

::: exemple Les lampes : un bénéfice maximal

1. Recette : R(n) = 28n. Bénéfice : B(n) = R(n) − C(n) = 28n − (0,5n² + 4n + 30) = −0,5n² + 24n − 30. Les parenthèses changent le signe de tous les termes du coût.
2. a = −0,5 est négatif : la parabole est tournée vers le bas, son sommet est le point le plus haut.
3. −b/(2a) = −24/(−1) = 24, et B(24) = −288 + 576 − 30 = 258.
4. L'artisan doit vendre **24 lampes** ; son bénéfice maximal est **258 DT**.

:::

::: piege Confondre « pour combien » et « combien »
**Erreur : « le bénéfice maximal est 24 ».** Cela tente car −b/(2a) est le premier résultat trouvé. Mais 24 est un nombre de lampes, l'abscisse du sommet. Le bénéfice est son ordonnée, B(24) = 258 DT.
:::

::: exemple Un enclos de périmètre 80 m : une aire maximale

1. Si x est une dimension, l'autre est 40 − x, car la somme de deux côtés qui se suivent est la moitié du périmètre.
2. L'aire est A(x) = x(40 − x) = −x² + 40x, pour x ∈ ]0 ; 40[.
3. Le sommet a pour abscisse −40/(−2) = 20, et A(20) = 400. L'aire maximale est 400 m², pour un carré de 20 m de côté.

:::

::: methode Chercher la meilleure valeur

1. Choisir l'inconnue et dire quelles valeurs elle peut prendre.
2. Écrire la quantité à optimiser sous la forme ax² + bx + c.
3. Regarder le signe de a : plus grande valeur au sommet si a < 0, plus petite valeur au sommet si a > 0.
4. Calculer −b/(2a), puis son image, et répondre avec l'unité.

Cas limites : si le sommet n'est pas permis, on utilise le sens de variation.

- **Entiers.** Pour C(n) = 2n² − 18n + 60, −b/(2a) = 4,5. Les entiers les plus proches, 4 et 5, sont symétriques par rapport à l'axe : C(4) = C(5) = 20 est le coût minimal.
- **Capacité limitée.** Si l'artisan ne peut pas dépasser 15 lampes, B est strictement croissante sur [0 ; 15] : le mieux est 15 lampes, et B(15) = 217,5 DT.

:::

::: verifie À toi : un coût minimal
Produire q litres de savon coûte C(q) = 0,1q² − 3q + 50 DT, pour q ∈ [0 ; 40]. Pour quelle quantité le coût est-il minimal, et que vaut-il ?

---

a = 0,1 est positif : le sommet est le point le plus bas. −b/(2a) = 3/0,2 = 15, et 15 est dans [0 ; 40]. C(15) = 22,5 − 45 + 50 = 27,5. Le coût minimal est 27,500 DT, pour 15 litres.
:::

::: retenir
La meilleure valeur est au sommet : −b/(2a) dit « pour combien », son image dit « combien ».
:::

## ⚖️ Équilibre du marché et points morts

Quand le prix p d'un casque audio monte, les fabricants en proposent plus, mais les clients en demandent moins. L'offre est de p²/4 casques et la demande de 160 − 3p casques, avec p en DT.
À quel prix tous les casques proposés trouvent-ils un acheteur ?

::: definition
L'**offre** est le nombre d'unités que les fabricants mettent sur le marché à un prix p. La **demande** est le nombre d'unités que les consommateurs veulent acheter à ce prix.

Il y a **équilibre du marché** quand l'offre et la demande sont égales.

Les **points morts** (ou seuils de rentabilité) d'une production sont les quantités pour lesquelles le bénéfice est nul.
:::

::: figure L'offre monte, la demande descend : elles sont égales au point (20 ; 100)
<svg viewBox="0 0 320 240"><title>Courbes de l&#x27;offre et de la demande, sécantes en (20 ; 100)</title><line x1="16" y1="209.4" x2="304" y2="209.4" stroke="#0f172a" stroke-width="1.6"/><line x1="29.1" y1="224" x2="29.1" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="304,209.4 297,205.9 297,212.9" fill="#0f172a"/><polygon points="29.1,16 25.6,23 32.6,23" fill="#0f172a"/><line x1="94.5" y1="206.4" x2="94.5" y2="212.4" stroke="#0f172a" stroke-width="1.3"/><text x="94.5" y="223.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="160" y1="206.4" x2="160" y2="212.4" stroke="#0f172a" stroke-width="1.3"/><text x="160" y="223.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="225.5" y1="206.4" x2="225.5" y2="212.4" stroke="#0f172a" stroke-width="1.3"/><text x="225.5" y="223.4" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="26.1" y1="157.1" x2="32.1" y2="157.1" stroke="#0f172a" stroke-width="1.3"/><text x="23.1" y="161.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><line x1="26.1" y1="104.8" x2="32.1" y2="104.8" stroke="#0f172a" stroke-width="1.3"/><text x="23.1" y="108.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="26.1" y1="52.6" x2="32.1" y2="52.6" stroke="#0f172a" stroke-width="1.3"/><text x="23.1" y="56.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">150</text><text x="300" y="202.4" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="37.1" y="24" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="160" y1="209.4" x2="160" y2="104.8" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="29.1" y1="104.8" x2="160" y2="104.8" stroke="#475569" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="29.1,42.1 32.4,43.7 35.6,45.3 38.9,46.8 42.2,48.4 45.5,50 48.7,51.5 52,53.1 55.3,54.7 58.5,56.2 61.8,57.8 65.1,59.4 68.4,60.9 71.6,62.5 74.9,64.1 78.2,65.6 81.5,67.2 84.7,68.8 88,70.4 91.3,71.9 94.5,73.5 97.8,75.1 101.1,76.6 104.4,78.2 107.6,79.8 110.9,81.3 114.2,82.9 117.5,84.5 120.7,86 124,87.6 127.3,89.2 130.5,90.7 133.8,92.3 137.1,93.9 140.4,95.4 143.6,97 146.9,98.6 150.2,100.1 153.5,101.7 156.7,103.3 160,104.8 163.3,106.4 166.5,108 169.8,109.5 173.1,111.1 176.4,112.7 179.6,114.3 182.9,115.8 186.2,117.4 189.5,119 192.7,120.5 196,122.1 199.3,123.7 202.5,125.2 205.8,126.8 209.1,128.4 212.4,129.9 215.6,131.5 218.9,133.1 222.2,134.6 225.5,136.2 228.7,137.8 232,139.3 235.3,140.9 238.5,142.5 241.8,144 245.1,145.6 248.4,147.2 251.6,148.7 254.9,150.3 258.2,151.9 261.5,153.4 264.7,155 268,156.6 271.3,158.2 274.5,159.7 277.8,161.3 281.1,162.9 284.4,164.4 287.6,166 290.9,167.6" fill="none" stroke="#b45309" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="29.1,209.4 31.3,209.3 33.4,209.3 35.6,209.1 37.7,208.9 39.9,208.7 42.1,208.3 44.2,208 46.4,207.5 48.5,207.1 50.7,206.5 52.9,205.9 55,205.3 57.2,204.6 59.3,203.8 61.5,203 63.7,202.1 65.8,201.1 68,200.1 70.1,199.1 72.3,198 74.5,196.8 76.6,195.6 78.8,194.3 80.9,193 83.1,191.6 85.3,190.1 87.4,188.6 89.6,187.1 91.7,185.4 93.9,183.8 96.1,182 98.2,180.2 100.4,178.4 102.5,176.5 104.7,174.5 106.9,172.5 109,170.4 111.2,168.3 113.3,166.1 115.5,163.8 117.7,161.5 119.8,159.2 122,156.8 124.1,154.3 126.3,151.7 128.5,149.2 130.6,146.5 132.8,143.8 134.9,141 137.1,138.2 139.3,135.4 141.4,132.4 143.6,129.4 145.7,126.4 147.9,123.3 150.1,120.1 152.2,116.9 154.4,113.6 156.5,110.3 158.7,106.9 160.9,103.5 163,100 165.2,96.4 167.3,92.8 169.5,89.1 171.7,85.4 173.8,81.6 176,77.8 178.1,73.9 180.3,69.9 182.5,65.9 184.6,61.8 186.8,57.7 188.9,53.5 191.1,49.3 193.3,45 195.4,40.6 197.6,36.2 199.7,31.8 201.9,27.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><circle cx="160" cy="104.8" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="186" y="44" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">offre</text><text x="258.2" y="123.7" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">demande</text></svg>
:::

::: exemple Le prix d'équilibre des casques

1. Offre = demande : p²/4 = 160 − 3p. On multiplie par 4 : p² + 12p − 640 = 0.
2. Δ = 144 + 2 560 = 2 704 = 52². Les racines sont (−12 − 52)/2 = −32 et (−12 + 52)/2 = 20.
3. Un prix n'est pas négatif : le prix d'équilibre est **20 DT**. La quantité est 160 − 60 = **100 casques** ; l'offre donne bien 400/4 = 100.

:::

::: exemple Les points morts d'un atelier de sacs
Le coût de q sacs est C(q) = 0,5q² + 10q + 150 DT et chaque sac se vend 30 DT.

1. B(q) = 30q − C(q) = −0,5q² + 20q − 150.
2. Δ = 400 − 300 = 100, donc x′ = (−20 − 10)/(−1) = 30 et x″ = (−20 + 10)/(−1) = 10. Les points morts sont **10 et 30 sacs**.
3. a < 0 : B(q) est positif entre les racines. Comme q est entier, l'atelier fait un bénéfice de **11 à 29 sacs**.

:::

::: piege Compter un point mort comme un bénéfice
**Erreur : « l'atelier gagne de l'argent de 10 à 30 sacs ».** Cela tente car on recopie les deux racines. Mais B(10) = B(30) = 0 : à un point mort, on ne gagne rien et on ne perd rien. Pour un bénéfice, l'inégalité est stricte.
:::

::: methode Étudier une production

1. Écrire B(q) = recette − coût et chercher les racines de B(q).
2. Garder seulement les valeurs possibles : positives, entières si on compte des objets, sous la capacité de l'atelier.
3. Donner le signe de B(q), puis répondre en mots : bénéfice, perte, point mort.

Cas limite : si chaque sac se vendait 20 DT, B(q) = −0,5q² + 10q − 150 aurait Δ = −200. Pas de point mort : B(q) a partout le signe de a, et l'atelier perd de l'argent pour toute quantité.
:::

::: verifie À toi : combien de productions rentables ?
Le coût de q coussins est C(q) = q² + 5q + 48 DT ; un coussin se vend 21 DT. Pour quelles quantités y a-t-il un bénéfice ?

---

B(q) = −q² + 16q − 48, Δ = 256 − 192 = 64, et les points morts sont 4 et 12. Comme a < 0, B(q) est positif entre les racines, et q est entier : de 5 à 11 coussins. À 4 et à 12 coussins, le bénéfice est nul.
:::

::: retenir
Équilibre : offre = demande. Points morts : racines du bénéfice. Entre eux, le bénéfice a le signe de −a.
:::

> 🏆 « Δ ouvre les portes, a donne le signe, le sommet donne le meilleur choix : la forteresse est à toi. »
