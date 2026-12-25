# 🗺️ La carte topographique — lire le relief sur une feuille plane

> 💡 «Une feuille est plate, une montagne ne l'est pas. Quelques lignes bien choisies suffisent pourtant à faire tenir l'une sur l'autre.»

Les géologues qui cherchent les ressources du sous-sol se servent de cartes. La première est la carte topographique : elle dit où l'on est, à quelle distance, à quelle altitude et sur quelle pente. Tu vas apprendre à la lire, puis à en tirer la coupe d'un relief. Huit notions : la carte, l'échelle, la courbe de niveau, l'équidistance, la lecture d'une altitude, la pente, les formes du relief et le profil.

## 🧭 La carte topographique et l'orientation

Un randonneur veut savoir, avant de partir, où se trouvent la colline, l'oued, la route et le village, les uns par rapport aux autres. Une phrase serait trop longue, une photo cacherait les hauteurs.
Quel document réunit tout cela sur une seule feuille ?

::: definition
**Carte topographique** — représentation d'un relief sur un plan, à échelle réduite (du grec topos, lieu, et graphein, dessiner). Elle donne des informations **naturelles** (formes du relief, cours d'eau, végétation) et **artificielles** (routes, voies ferrées, habitations).
**Orientation** — on repère le nord, puis on situe un lieu par les **points cardinaux** : N, E, S, O, et entre eux NE, SE, SO, NO.
:::

::: figure Carte d'illustration : une colline, un oued, une route, un village et un bois ; la flèche indique le nord
<svg viewBox="0 0 340 240"><title>Carte topographique d'illustration : colline, oued, route, village et bois</title><rect x="4" y="4" width="332" height="232" fill="#fefce8" stroke="#0f172a" stroke-width="1.5"/><path d="M236 26 C262 16 300 24 306 48 C310 72 278 84 256 74 C232 66 220 34 236 26 Z" fill="#86efac" stroke="#166534" stroke-width="1"/><path d="M30 84 C30 47.5 69.4 18 118 18 C166.6 18 206 47.5 206 84 C206 124.9 166.6 158 118 158 C69.4 158 30 124.9 30 84 Z" fill="none" stroke="#92400e" stroke-width="2.6" stroke-linejoin="round"/><path d="M52 84 C52 56.9 80.7 35 116 35 C151.3 35 180 56.9 180 84 C180 113.3 151.3 137 116 137 C80.7 137 52 113.3 52 84 Z" fill="none" stroke="#92400e" stroke-width="1.3" stroke-linejoin="round"/><path d="M72 84 C72 65.8 90.8 51 114 51 C137.2 51 156 65.8 156 84 C156 103.3 137.2 119 114 119 C90.8 119 72 103.3 72 84 Z" fill="none" stroke="#92400e" stroke-width="1.3" stroke-linejoin="round"/><path d="M91 84 C91 74.1 100.8 66 113 66 C125.2 66 135 74.1 135 84 C135 93.9 125.2 102 113 102 C100.8 102 91 93.9 91 84 Z" fill="none" stroke="#92400e" stroke-width="1.3" stroke-linejoin="round"/><path d="M113 92 L118 101 L108 101 Z" fill="#0f172a"/><text x="113" y="113" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">117</text><path d="M330 98 C296 108 272 100 252 130 C234 156 240 186 214 232" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-dasharray="7 5"/><line x1="4" y1="196" x2="336" y2="182" stroke="#0f172a" stroke-width="4.5" stroke-linecap="round"/><line x1="4" y1="196" x2="336" y2="182" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/><rect x="274" y="150" width="9" height="8" fill="#0f172a"/><rect x="289" y="153" width="9" height="8" fill="#0f172a"/><rect x="281" y="164" width="9" height="8" fill="#0f172a"/><rect x="298" y="166" width="9" height="8" fill="#0f172a"/><rect x="268" y="163" width="9" height="8" fill="#0f172a"/><line x1="24" y1="40" x2="24" y2="18" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M24 12 L19 22 L29 22 Z" fill="#0f172a"/><text x="24" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="30" y="88" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><text x="113" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">route</text><text x="286" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">village</text><text x="270" y="52" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bois</text><text x="266" y="218" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">oued</text><text x="324" y="230" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1/25 000</text></svg>
:::
Chaque élément du terrain a son signe : la colline par des courbes brunes, l'oued par des tirets bleus, la route par un double trait, les maisons par de petits carrés noirs.

::: exemple Situer et classer les éléments de la carte d'illustration

1. Repérer le nord : la flèche N pointe vers le haut, donc l'est est à droite et l'ouest à gauche. Sans ce repère, on ne peut nommer aucune direction.
2. Orienter le village : il est à droite et plus bas que la colline, donc au sud-est d'elle.
3. Classer les informations : colline, oued et bois sont naturels ; route et village sont artificiels, parce que l'homme les a réalisés.

:::

::: piege
**Erreur : prendre la carte topographique pour une photographie ou pour une carte du sous-sol.** La carte est un dessin réduit et codé : ses signes se lisent avec la légende. Elle montre la surface, pas les roches en profondeur.
:::

::: verifie À toi : une direction
Sur une carte dont le nord est en haut, une ferme est placée en haut et à gauche d'un puits. Dans quelle direction est la ferme par rapport au puits ?

---

En haut, c'est vers le nord ; à gauche, c'est vers l'ouest. La ferme est donc au nord-ouest (NO) du puits.
:::

::: retenir
La carte topographique représente un relief sur un plan, à échelle réduite, avec des informations naturelles et artificielles ; on s'y oriente à partir du nord.
:::

## 📏 L'échelle de la carte

Sur une carte, 8 cm séparent deux villages (valeurs d'illustration). Personne ne fait 8 cm à pied pour aller de l'un à l'autre : la carte a tout rétréci.
Comment retrouver la distance sur le terrain ?

::: definition
**Échelle** — rapport entre la distance mesurée sur la carte (d) et la distance réelle correspondante sur le terrain (D). On l'écrit sous forme de fraction :

$$ e = d / D = 1 / X $$

d et D s'expriment dans la même unité. X est le dénominateur de l'échelle.
:::

::: figure Au 1/25 000, chaque centimètre de la carte correspond à 250 m sur le terrain
<svg viewBox="0 0 340 110"><title>Barre d'échelle au 1/25 000 : 1 cm de la carte pour 250 m sur le terrain</title><rect x="50" y="44" width="60" height="14" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><rect x="110" y="44" width="60" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><rect x="170" y="44" width="60" height="14" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><rect x="230" y="44" width="60" height="14" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><line x1="50" y1="36" x2="50" y2="44" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="50" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0 cm</text><text x="50" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="110" y1="36" x2="110" y2="44" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="110" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 cm</text><text x="110" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">250 m</text><line x1="170" y1="36" x2="170" y2="44" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="170" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2 cm</text><text x="170" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">500 m</text><line x1="230" y1="36" x2="230" y2="44" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="230" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3 cm</text><text x="230" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">750 m</text><line x1="290" y1="36" x2="290" y2="44" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="290" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4 cm</text><text x="290" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1 km</text><text x="22" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">carte</text><text x="22" y="76" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">terrain</text><text x="170" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">échelle 1/25 000</text></svg>
:::
La barre traduit la fraction : 1 cm sur la carte vaut 25 000 cm sur le terrain, soit 250 m.

::: exemple Les deux villages, au 1/25 000

1. Multiplier par le dénominateur, car le terrain est X fois plus grand : D = 8 × 25 000 = 200 000 cm.
2. Passer en mètres en divisant par 100 : 200 000 cm = 2 000 m.
3. Passer en kilomètres en divisant par 1 000 : 2 000 m = 2 km.

:::

::: exemple Dans l'autre sens, puis retrouver l'échelle

1. Distance sur la carte au 1/50 000 d'un trajet de 3 km : convertir d'abord, 3 km = 300 000 cm, puis diviser par X : 300 000 / 50 000 = 6 cm.
2. Échelle d'une carte où 5 cm valent 1 km : convertir 1 km = 100 000 cm, puis simplifier 5 / 100 000 = 1 / 20 000.

:::

::: piege
**Erreur : sauter une conversion ou diviser au lieu de multiplier.** 8 × 25 000 donne des **centimètres** : écrire « 200 000 m » multiplie la distance par 100. Et diviser 8 par 25 000 donnerait une distance plus petite que sur la carte, alors que le terrain est plus grand.
:::

::: methode
Distance réelle : D = d × X. Distance sur la carte : d = D / X. Travaille en centimètres : pour D, convertis le résultat à la fin ; pour d, convertis D au début. 100 cm = 1 m et 100 000 cm = 1 km.
:::

::: verifie À toi : une carte au 1/100 000
Deux points sont séparés de 7 cm. Quelle distance les sépare sur le terrain ?

---

D = 7 × 100 000 = 700 000 cm, car le terrain est 100 000 fois plus grand. 700 000 cm = 7 000 m = 7 km.
:::

::: retenir
e = d / D = 1 / X : distance réelle = distance sur la carte × dénominateur, puis on convertit les centimètres en mètres ou en kilomètres.
:::

## 〰️ La courbe de niveau

Imagine une colline entourée d'eau. L'eau monte de 10 m : le bord de l'eau dessine une ligne tout autour. Elle monte encore de 10 m : une nouvelle ligne, plus petite.
Que représentent ces lignes, vues de dessus ?

::: definition
**Courbe de niveau** — ligne reliant tous les points situés à la **même altitude**. L'altitude se compte à partir du niveau de la mer (niveau zéro).
:::

::: figure Des plans horizontaux équidistants coupent le relief ; chaque contour, vu de dessus, est une courbe de niveau (dessin d'illustration)
<svg viewBox="0 0 350 310"><title>Des plans horizontaux équidistants coupent un relief ; leurs contours projetés donnent les courbes de niveau</title><path d="M40 150 L80 120 L120 90 L160 60 L185 45 L210 60 L240 90 L270 120 L300 150 Z" fill="#fde68a" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><text x="326" y="154" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56">0 m</text><line x1="24" y1="120" x2="304" y2="120" stroke="#0f6e56" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="6 4"/><text x="326" y="124" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56">10 m</text><line x1="24" y1="90" x2="304" y2="90" stroke="#0f6e56" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="6 4"/><text x="326" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56">20 m</text><line x1="24" y1="60" x2="304" y2="60" stroke="#0f6e56" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="6 4"/><text x="326" y="64" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56">30 m</text><line x1="40" y1="150" x2="40" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="300" y1="150" x2="300" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="80" y1="120" x2="80" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="270" y1="120" x2="270" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="120" y1="90" x2="120" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="240" y1="90" x2="240" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="160" y1="60" x2="160" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="210" y1="60" x2="210" y2="235" stroke="#94a3b8" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/><path d="M40 235 C40 204.6 98.2 180 170 180 C241.8 180 300 204.6 300 235 C300 265.4 241.8 290 170 290 C98.2 290 40 265.4 40 235 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M80 235 C80 211.8 122.5 193 175 193 C227.5 193 270 211.8 270 235 C270 258.2 227.5 277 175 277 C122.5 277 80 258.2 80 235 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M120 235 C120 219 146.9 206 180 206 C213.1 206 240 219 240 235 C240 251 213.1 264 180 264 C146.9 264 120 251 120 235 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M160 235 C160 227.3 171.2 221 185 221 C198.8 221 210 227.3 210 235 C210 242.7 198.8 249 185 249 C171.2 249 160 242.7 160 235 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="40" y="239" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="80" y="239" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="120" y="239" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="160" y="239" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="40" y="24" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vue de côté</text><text x="30" y="300" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vue de dessus (la carte)</text></svg>
:::
Chaque trait vertical en pointillés relie un point du relief à sa place sur la carte : la courbe 20 rassemble les points situés à 20 m.

::: exemple Refaire le principe avec la pomme de terre

1. Couper une demi-pomme de terre en tranches horizontales de même épaisseur, parce que chaque coupe doit rester à une altitude unique.
2. Poser la première tranche sur une feuille et tracer le contour de sa base : c'est la courbe d'altitude 0.
3. Retirer cette tranche et tracer le contour de la base suivante à l'intérieur : c'est la courbe située une épaisseur plus haut.
4. Continuer jusqu'au sommet : les courbes emboîtées donnent le relief sur un plan.

:::

::: piege
**Erreur : lire une courbe de niveau comme un chemin qui monte.** Une courbe de niveau ne monte ni ne descend : la suivre, c'est rester à la même altitude. Pour monter, il faut passer d'une courbe à une autre.
:::

::: verifie À toi : deux marcheurs
Sami suit la courbe 120 ; Rim va de la courbe 120 à la courbe 150. Qui change d'altitude, et de combien ?

---

Une courbe relie des points de même altitude : Sami reste à 120 m. Rim change de courbe : elle gagne 150 − 120 = 30 m.
:::

::: retenir
Une courbe de niveau relie les points de même altitude ; c'est la projection sur la carte de l'intersection du relief avec un plan horizontal.
:::

## 📐 L'équidistance, les courbes maîtresses et les courbes normales

Sur une carte, seules quelques courbes portent un chiffre : ici 100 et 150, en traits gras, avec plusieurs traits fins entre elles.
Quelle altitude représente chacun des traits fins ?

::: definition
**Équidistance** — différence d'altitude entre deux courbes de niveau consécutives.
**Courbes maîtresses** — traits plus gras. **Courbes normales** — traits fins, entre deux courbes maîtresses.
:::

::: figure Entre les maîtresses 100 et 150, quatre courbes normales (carte d'illustration ; le triangle marque un point coté)
<svg viewBox="0 0 340 230"><title>Courbes maîtresses 100 et 150 en traits gras, quatre courbes normales entre elles, point coté 167 au sommet</title><path d="M20 115 C20 59.8 84.9 15 165 15 C245.1 15 310 59.8 310 115 C310 170.2 245.1 215 165 215 C84.9 215 20 170.2 20 115 Z" fill="none" stroke="#92400e" stroke-width="2.8" stroke-linejoin="round"/><path d="M44 115 C44 67.5 98.2 29 165 29 C231.8 29 286 67.5 286 115 C286 162.5 231.8 201 165 201 C98.2 201 44 162.5 44 115 Z" fill="none" stroke="#92400e" stroke-width="1.2" stroke-linejoin="round"/><path d="M68 115 C68 75.2 111.4 43 165 43 C218.6 43 262 75.2 262 115 C262 154.8 218.6 187 165 187 C111.4 187 68 154.8 68 115 Z" fill="none" stroke="#92400e" stroke-width="1.2" stroke-linejoin="round"/><path d="M92 115 C92 83 124.7 57 165 57 C205.3 57 238 83 238 115 C238 147 205.3 173 165 173 C124.7 173 92 147 92 115 Z" fill="none" stroke="#92400e" stroke-width="1.2" stroke-linejoin="round"/><path d="M116 115 C116 90.7 137.9 71 165 71 C192.1 71 214 90.7 214 115 C214 139.3 192.1 159 165 159 C137.9 159 116 139.3 116 115 Z" fill="none" stroke="#92400e" stroke-width="1.2" stroke-linejoin="round"/><path d="M140 115 C140 98.4 153.4 85 170 85 C186.6 85 200 98.4 200 115 C200 131.6 186.6 145 170 145 C153.4 145 140 131.6 140 115 Z" fill="none" stroke="#92400e" stroke-width="2.8" stroke-linejoin="round"/><path d="M156 115 C156 106.2 163.2 99 172 99 C180.8 99 188 106.2 188 115 C188 123.8 180.8 131 172 131 C163.2 131 156 123.8 156 115 Z" fill="none" stroke="#92400e" stroke-width="1.2" stroke-linejoin="round"/><path d="M172 102 L177 111 L167 111 Z" fill="#0f172a"/><text x="172" y="122" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">167</text><text x="20" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><text x="140" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">150</text></svg>
:::
Les quatre traits fins placés entre les deux maîtresses représentent, de l'extérieur vers l'intérieur, les altitudes 110, 120, 130 et 140 m.

::: exemple Trouver l'équidistance de cette carte

1. Calculer l'écart entre les deux maîtresses chiffrées : 150 − 100 = 50 m.
2. Compter les **intervalles**, pas les traits : quatre courbes normales découpent l'écart en 5 intervalles.
3. Diviser l'écart par le nombre d'intervalles : 50 / 5 = 10 m, c'est l'équidistance.

:::

::: piege
**Erreur : diviser par le nombre de courbes normales.** 50 / 4 = 12,5 m tente parce qu'on voit quatre traits. Or quatre traits placés entre deux bornes font cinq pas d'altitude.
:::

::: propriete
L'équidistance est la même pour toute la carte. Selon les cartes, elle vaut 5, 10 ou 20 m entre courbes normales ; les maîtresses sont séparées de 25, 50 ou 100 m. C'est une différence d'altitude, pas une distance mesurée à plat.
:::

::: verifie À toi : une autre carte
Entre les maîtresses 200 et 300, on voit quatre courbes normales. Quelle est l'équidistance ?

---

L'écart est 300 − 200 = 100 m, partagé en 5 intervalles : 100 / 5 = 20 m.
:::

::: retenir
L'équidistance est la différence d'altitude entre deux courbes consécutives ; on la trouve en divisant l'écart entre deux courbes chiffrées par le nombre d'intervalles.
:::

## 📍 Lire l'altitude d'un point

Trois amis montrent chacun un point de la carte : A, B et C. Aucun ne porte de chiffre.
Que peut-on dire de leur altitude ?

::: definition
**Point coté** — point marqué d'un nombre qui donne l'altitude précise d'un lieu particulier, par exemple un sommet ou une cuvette.
:::

::: figure Deux collines, équidistance 10 m : A est sur une courbe, B entre deux courbes, C dans la dernière courbe (carte d'illustration)
<svg viewBox="0 0 340 210"><title>Deux collines : points A sur une courbe, B entre deux courbes, C à l'intérieur de la dernière courbe, point coté 67</title><path d="M14 110 C14 60.3 57 20 110 20 C163 20 206 60.3 206 110 C206 159.7 163 200 110 200 C57 200 14 159.7 14 110 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M50 110 C50 74.7 77.8 46 112 46 C146.2 46 174 74.7 174 110 C174 145.3 146.2 174 112 174 C77.8 174 50 145.3 50 110 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M86 110 C86 90.1 98.5 74 114 74 C129.5 74 142 90.1 142 110 C142 129.9 129.5 146 114 146 C98.5 146 86 129.9 86 110 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="14" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="50" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><text x="86" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><path d="M224 110 C224 75.8 246.8 48 275 48 C303.2 48 326 75.8 326 110 C326 144.2 303.2 172 275 172 C246.8 172 224 144.2 224 110 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M250 110 C250 91.2 261.2 76 275 76 C288.8 76 300 91.2 300 110 C300 128.8 288.8 144 275 144 C261.2 144 250 128.8 250 110 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="224" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><text x="250" y="114" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><path d="M114 103 L119 112 L109 112 Z" fill="#0f172a"/><text x="114" y="126" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">67</text><circle cx="112" cy="46" r="3.2" fill="#0f172a"/><text x="112" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="192" cy="110" r="3.2" fill="#0f172a"/><text x="192" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="275" cy="110" r="3.2" fill="#0f172a"/><text x="275" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text></svg>
:::
La position d'un point par rapport aux courbes décide de ce qu'on peut affirmer.

::: exemple Lire A, B et C

1. A est **sur** la courbe 50 : par définition de la courbe, son altitude est 50 m.
2. B est **entre** les courbes 40 et 50 : la carte ne fixe pas de valeur, on écrit un encadrement, entre 40 et 50 m.
3. C est à l'intérieur de la courbe 50 la plus haute, sans point coté : sur ce sommet, C est entre 50 et 60 m, sinon une courbe 60 serait tracée.
4. Le triangle marqué 67 est un point coté : son altitude est exactement 67 m.

:::

::: piege
**Erreur : donner à B l'altitude de la courbe la plus proche.** « B vaut 40 m » tente parce que 40 est un nombre écrit sur la carte. Mais 40 m est l'altitude des points de la courbe seulement ; B en est à l'écart.
:::

::: methode
Point sur une courbe : la valeur de la courbe. Point entre deux courbes : un encadrement par ces deux valeurs. Point coté : la valeur écrite. Au sommet, sans point coté : entre la dernière courbe et cette courbe augmentée de l'équidistance.
:::

::: verifie À toi : équidistance 20 m
Un point se trouve entre les courbes 300 et 320 ; un autre est sur la courbe 340. Quelles altitudes ?

---

Le premier est entre deux courbes : on l'encadre, entre 300 et 320 m. Le second est sur une courbe : il est à 340 m exactement.
:::

::: retenir
Sur une courbe ou à un point coté, l'altitude est connue ; entre deux courbes, on ne peut que l'encadrer.
:::

## ⛰️ L'écartement des courbes et la pente

On peut atteindre un même sommet par l'ouest ou par l'est, en partant de la même altitude. L'un des deux trajets coupe le souffle, l'autre se fait en bavardant.
Comment le voir sur la carte avant de partir ?

::: figure La même colline : courbes serrées du côté ouest, espacées du côté est (carte d'illustration)
<svg viewBox="0 0 340 228"><title>Même colline : courbes serrées à l'ouest, espacées à l'est</title><path d="M40 108 C40 57.2 80.3 16 130 16 C229.4 16 310 57.2 310 108 C310 158.8 229.4 200 130 200 C80.3 200 40 158.8 40 108 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="310" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><path d="M60 108 C60 69.3 91.3 38 130 38 C201.8 38 260 69.3 260 108 C260 146.7 201.8 178 130 178 C91.3 178 60 146.7 60 108 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="260" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">120</text><path d="M80 108 C80 81.5 102.4 60 130 60 C174.2 60 210 81.5 210 108 C210 134.5 174.2 156 130 156 C102.4 156 80 134.5 80 108 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="210" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">140</text><path d="M100 108 C100 93.6 113.4 82 130 82 C146.6 82 160 93.6 160 108 C160 122.4 146.6 134 130 134 C113.4 134 100 122.4 100 108 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="160" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">160</text><path d="M130 101 L135 110 L125 110 Z" fill="#0f172a"/><text x="130" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">172</text><text x="36" y="220" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ouest : courbes serrées</text><text x="322" y="220" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Est : courbes espacées</text></svg>
:::
Des deux côtés on franchit les mêmes courbes, donc la même hauteur ; seule la longueur disponible pour la franchir change.

::: exemple Comparer les deux versants

1. Compter la hauteur gravie : de la courbe 100 au sommet 172, soit 72 m des deux côtés.
2. Comparer les écartements : à l'ouest les courbes sont rapprochées, à l'est elles sont éloignées.
3. Conclure : à l'ouest, les 72 m sont gravis sur une courte distance, la pente est forte ; à l'est, sur une longue distance, la pente est faible.

:::

::: piege
**Erreur : lire des courbes serrées comme un terrain presque plat.** Beaucoup de traits dans peu de place veut dire beaucoup de dénivelé sur une petite distance : c'est l'inverse d'une plaine.
:::

::: propriete
Plus la pente est forte, plus les courbes de niveau sont rapprochées, et inversement. La comparaison vaut pour une même échelle et une même équidistance.
:::

::: verifie À toi : deux sentiers
Sur une même carte, le long du sentier 1 les courbes sont séparées de 2 mm, le long du sentier 2 de 9 mm. Lequel est le plus raide ?

---

Le sentier 1 : ses courbes sont plus rapprochées, donc la même différence d'altitude est franchie sur une distance plus courte.
:::

::: retenir
Courbes rapprochées : pente forte ; courbes espacées : pente faible.
:::

## 🏞️ Reconnaître un sommet, une cuvette et une vallée

Des courbes fermées emboîtées peuvent entourer le haut d'une colline, mais aussi le fond d'un creux. Le dessin des traits est le même.
Comment les distinguer ?

::: figure Sommet, cuvette et vallée : ce sont les valeurs des courbes qui tranchent ; les tirets sont un cours d'eau
<svg viewBox="0 0 340 150"><title>Trois formes du relief : sommet, cuvette et vallée avec leurs altitudes</title><path d="M12 70 C12 43.5 33.5 22 60 22 C86.5 22 108 43.5 108 70 C108 96.5 86.5 118 60 118 C33.5 118 12 96.5 12 70 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M28 70 C28 52.3 42.3 38 60 38 C77.7 38 92 52.3 92 70 C92 87.7 77.7 102 60 102 C42.3 102 28 87.7 28 70 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M44 70 C44 61.2 51.2 54 60 54 C68.8 54 76 61.2 76 70 C76 78.8 68.8 86 60 86 C51.2 86 44 78.8 44 70 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="12" y="74" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><text x="28" y="74" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="44" y="74" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">70</text><path d="M122 70 C122 43.5 143.5 22 170 22 C196.5 22 218 43.5 218 70 C218 96.5 196.5 118 170 118 C143.5 118 122 96.5 122 70 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M138 70 C138 52.3 152.3 38 170 38 C187.7 38 202 52.3 202 70 C202 87.7 187.7 102 170 102 C152.3 102 138 87.7 138 70 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><path d="M154 70 C154 61.2 161.2 54 170 54 C178.8 54 186 61.2 186 70 C186 78.8 178.8 86 170 86 C161.2 86 154 78.8 154 70 Z" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="122" y="74" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">70</text><text x="138" y="74" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><text x="154" y="74" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><path d="M234 118 Q262 114 285 88 Q308 114 336 118" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="236" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">50</text><path d="M234 84 Q262 80 285 54 Q308 80 336 84" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="236" y="80" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><path d="M234 50 Q262 46 285 20 Q308 46 336 50" fill="none" stroke="#92400e" stroke-width="1.5" stroke-linejoin="round"/><text x="236" y="46" text-anchor="middle" font-size="10" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">70</text><path d="M285 14 L285 122" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-dasharray="7 5"/><text x="60" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sommet</text><text x="170" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cuvette</text><text x="285" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vallée</text></svg>
:::
À gauche les valeurs augmentent vers le centre, au milieu elles diminuent, à droite les courbes forment des V là où passe l'eau.

::: exemple Lire les trois dessins

1. Sommet : en allant vers le centre on lit 50, 60, 70. On monte, donc le centre est un sommet.
2. Cuvette : vers le centre on lit 70, 60, 50. On descend, donc le centre est un creux fermé.
3. Vallée : les courbes font des V le long de l'oued, la pointe tournée vers les altitudes élevées. L'eau coule dans le creux, de 70 vers 50.

:::

::: piege
**Erreur : voir un sommet dans toute série de courbes fermées.** La forme des traits ne suffit pas : il faut lire au moins deux valeurs, ou un point coté, pour savoir si l'on monte ou si l'on descend.
:::

::: methode
Lis deux valeurs, de l'extérieur vers le centre. Altitudes croissantes : sommet. Altitudes décroissantes : cuvette. Courbes pliées en V au passage d'un cours d'eau : vallée.
:::

::: verifie À toi : un centre à identifier
La grande courbe fermée porte 130, la courbe intérieure porte 110. Qu'entourent-elles ?

---

En allant vers le centre on passe de 130 à 110 m : on descend. C'est une cuvette.
:::

::: retenir
Le sens de variation des altitudes distingue le sommet de la cuvette ; une vallée se reconnaît aux courbes en V le long d'un cours d'eau.
:::

## ✂️ Le profil topographique

La carte montre la colline vue de dessus. Un ingénieur veut la voir de côté, comme si on l'avait tranchée entre deux points A et B.
Comment passer des courbes à cette silhouette ?

::: definition
**Profil topographique** — représentation graphique d'une coupe verticale d'un relief, le long d'un **trait de coupe** AB. La distance est portée en abscisse, l'altitude en ordonnée.
:::

::: figure En haut le trait de coupe AB sur la carte, en bas le profil : chaque intersection descend jusqu'à son altitude (dessin d'illustration) ; les échelles restent à écrire sous le profil
<svg viewBox="0 0 350 315"><title>Trait de coupe AB sur la carte et profil topographique obtenu juste en dessous</title><path d="M40 80 C40 42.4 84.8 12 140 12 C239.4 12 320 42.4 320 80 C320 117.6 239.4 148 140 148 C84.8 148 40 117.6 40 80 Z" fill="none" stroke="#92400e" stroke-width="1.4" stroke-linejoin="round"/><path d="M70 80 C70 51.3 101.3 28 140 28 C211.8 28 270 51.3 270 80 C270 108.7 211.8 132 140 132 C101.3 132 70 108.7 70 80 Z" fill="none" stroke="#92400e" stroke-width="1.4" stroke-linejoin="round"/><path d="M90 80 C90 60.1 112.4 44 140 44 C184.2 44 220 60.1 220 80 C220 99.9 184.2 116 140 116 C112.4 116 90 99.9 90 80 Z" fill="none" stroke="#92400e" stroke-width="1.4" stroke-linejoin="round"/><path d="M110 80 C110 69 123.4 60 140 60 C156.6 60 170 69 170 80 C170 91 156.6 100 140 100 C123.4 100 110 91 110 80 Z" fill="none" stroke="#92400e" stroke-width="1.4" stroke-linejoin="round"/><path d="M135 74 L140 83 L130 83 Z" fill="#0f172a"/><line x1="40" y1="80" x2="320" y2="80" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><text x="28" y="84" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="332" y="84" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="135" y="72" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">172</text><text x="40" y="95" text-anchor="middle" font-size="9" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><text x="70" y="95" text-anchor="middle" font-size="9" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">120</text><text x="90" y="95" text-anchor="middle" font-size="9" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">140</text><text x="110" y="95" text-anchor="middle" font-size="9" font-weight="700" fill="#92400e" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">160</text><line x1="40" y1="80" x2="40" y2="290" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="70" y1="80" x2="70" y2="266" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="90" y1="80" x2="90" y2="242" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="110" y1="80" x2="110" y2="218" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="135" y1="80" x2="135" y2="203.6" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="170" y1="80" x2="170" y2="218" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="220" y1="80" x2="220" y2="242" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="270" y1="80" x2="270" y2="266" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="320" y1="80" x2="320" y2="290" stroke="#94a3b8" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/><line x1="34" y1="290" x2="40" y2="290" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="30" y="294" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="34" y1="266" x2="40" y2="266" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="30" y="270" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">120</text><line x1="34" y1="242" x2="40" y2="242" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="30" y="246" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">140</text><line x1="34" y1="218" x2="40" y2="218" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="30" y="222" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">160</text><line x1="34" y1="194" x2="40" y2="194" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><text x="30" y="198" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">180</text><line x1="40" y1="290" x2="334" y2="290" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><line x1="40" y1="290" x2="40" y2="184.4" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polyline points="40,290 70,266 90,242 110,218 135,203.6 170,218 220,242 270,266 320,290" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linejoin="round"/><circle cx="40" cy="290" r="2.6" fill="#0f6e56"/><circle cx="70" cy="266" r="2.6" fill="#0f6e56"/><circle cx="90" cy="242" r="2.6" fill="#0f6e56"/><circle cx="110" cy="218" r="2.6" fill="#0f6e56"/><circle cx="135" cy="203.6" r="2.6" fill="#0f6e56"/><circle cx="170" cy="218" r="2.6" fill="#0f6e56"/><circle cx="220" cy="242" r="2.6" fill="#0f6e56"/><circle cx="270" cy="266" r="2.6" fill="#0f6e56"/><circle cx="320" cy="290" r="2.6" fill="#0f6e56"/><text x="46" y="184.4" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">altitude (m)</text><text x="240" y="306" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">distance</text><text x="40" y="306" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A (O)</text><text x="150" y="306" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">profil AB</text><text x="320" y="306" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B (E)</text></svg>
:::
Chaque point du profil vient d'une intersection : sa place horizontale est copiée de la carte, sa hauteur est la valeur de la courbe.

::: exemple Construire le profil AB

1. Appliquer le bord d'un papier millimétré contre AB et marquer chaque intersection avec une courbe : on garde ainsi les distances de la carte.
2. Noter à côté de chaque marque son altitude : 100, 120, 140, 160, puis le point coté 172, et de nouveau 160, 140, 120, 100.
3. Tracer les deux axes et choisir une **échelle des hauteurs**, par exemple 1 cm pour 20 m. L'**échelle des longueurs** reste celle de la carte : au 1/25 000, 1 cm pour 250 m.
4. Reporter chaque point à sa distance et à son altitude, puis relier à main levée : la montée est raide depuis A, la descente vers B est plus douce.

:::

::: piege
**Erreur : placer les points à intervalles réguliers.** C'est plus rapide, mais les distances entre courbes disparaissent : les deux versants semblent alors avoir la même pente. Chaque point garde la distance lue sur AB.
:::

::: methode
Tracer et légender les axes, choisir l'échelle des altitudes, reporter les points, les relier à main levée. Terminer par un titre, l'orientation (ici O vers E), les échelles utilisées et les localités importantes.
:::

::: verifie À toi : un point à reporter
Le trait AB coupe la courbe 140 à 3 cm de A. Avec 1 cm pour 20 m en hauteur et un axe qui commence à 100 m, où place-t-on le point ?

---

En abscisse à 3 cm de A, comme sur la carte. En ordonnée, (140 − 100) / 20 = 2 cm au-dessus du début de l'axe.
:::

::: retenir
Le profil est une coupe verticale le long de AB : distances reportées depuis la carte, altitudes lues sur les courbes, échelles et orientation indiquées.
:::

> 🏆 Chapitre franchi : tu lis une distance, une altitude et une pente, et tu sais trancher une colline sur le papier. Prochaine étape : les couches de roches qu'elle cache.
