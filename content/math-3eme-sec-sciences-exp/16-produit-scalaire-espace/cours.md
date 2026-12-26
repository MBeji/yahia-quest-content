# 🧊 Produit scalaire dans l'espace — angles, orthogonalité et distances

> 💡 «Un calcul remplace l'équerre, même là où le dessin trompe l'œil.»

Tu connais le produit scalaire dans le plan et les vecteurs de l'espace. Les deux se rejoignent ici : on calcule des angles et des longueurs dans un solide, et on prouve que des droites ou des plans sont perpendiculaires. Huit notions.

Dans tout le chapitre, un **cube** ABCDEFGH (ou un pavé droit, un parallélépipède) a pour faces ABCD et EFGH, avec AE⃗ = BF⃗ = CG⃗ = DH⃗. Sur les figures, les segments cachés sont en pointillés.

## 🔺 Définir le produit scalaire dans l'espace

On construit la charpente d'un tétraèdre régulier : six barres de même longueur, soit quatre faces équilatérales.
Les barres partent dans des directions qui ne tiennent pas toutes dans un même plan : comment mesurer « l'angle » de deux vecteurs de l'espace ?

::: definition
Soit u⃗ et v⃗ deux vecteurs non nuls, O un point, A et B les points tels que OA⃗ = u⃗ et OB⃗ = v⃗, et α la mesure en radians de l'angle géométrique AÔB. Le **produit scalaire** de u⃗ par v⃗ est le réel

u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos α.

Si l'un des deux vecteurs est nul, u⃗ · v⃗ = 0.
:::

Les trois points O, A, B tiennent toujours dans un plan : on y retrouve le produit scalaire du plan. Le résultat ne dépend pas du point O choisi.

::: propriete
- u⃗ · u⃗ = ‖u⃗‖², et ‖u⃗‖ = 0 si, et seulement si, u⃗ = 0⃗.
- Un vecteur de norme 1 est dit **unitaire**. Si u⃗ est non nul, (1/‖u⃗‖)u⃗ est unitaire.
- Si A et B sont distincts de O : OA⃗ · OB⃗ = OA × OB × cos AÔB.
:::

::: figure Tétraèdre régulier ABCD : les vecteurs AB et AC partent de A et font un angle de 60°
<svg viewBox="0 0 300 212">
<title>Tétraèdre régulier ABCD avec les vecteurs AB et AC et leur angle de 60 degrés en A</title>
<line x1="247.5" y1="181.2" x2="196.1" y2="142.2" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="247.5" y1="181.2" x2="164.5" y2="20.1" stroke="#0f172a" stroke-width="1.7"/>
<line x1="164.5" y1="20.1" x2="50.0" y2="190.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.1" y1="142.2" x2="164.5" y2="20.1" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="50.0" y1="190.0" x2="247.5" y2="181.2" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="50.0" y1="190.0" x2="196.1" y2="142.2" stroke="#b45309" stroke-width="2.4" stroke-dasharray="5 4"/>
<polygon points="247.5,181.2 237.7,185.6 237.3,177.6" fill="#1d4ed8"/>
<polygon points="196.1,142.2 187.8,149.1 185.4,141.5" fill="#b45309"/>
<polyline points="93.4,188.1 94.1,187.3 94.6,186.6 95.0,185.9 95.1,185.3 95.0,184.6 94.7,184.0 94.3,183.4 93.6,182.8 92.8,182.3 91.8,181.7 90.6,181.3 89.2,180.8 87.7,180.4 86.0,180.1 84.1,179.8 82.1,179.5" fill="none" stroke="#0f172a" stroke-width="1.8"/>
<text x="107.0" y="183.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text>
<circle cx="50.0" cy="190.0" r="3.2" fill="#0f172a"/>
<text x="40.0" y="204.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="247.5" cy="181.2" r="3.2" fill="#0f172a"/>
<text x="258.5" y="193.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="196.1" cy="142.2" r="3.2" fill="#0f172a"/>
<text x="209.1" y="142.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="164.5" cy="20.1" r="3.2" fill="#0f172a"/>
<text x="164.5" y="11.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
</svg>
:::

::: exemple Un tétraèdre régulier d'arête 4, puis un cube

1. AB⃗ · AC⃗ = 4 × 4 × cos 60° = 8.
2. AB⃗ · AB⃗ = 16, et (1/4)AB⃗ est un vecteur unitaire.
3. Dans un cube ABCDEFGH d'arête 3, on cherche AE⃗ · GB⃗. On a GC⃗ = −AE⃗, et l'angle CĜB vaut 45°. L'angle de AE⃗ et GB⃗ vaut donc 180° − 45° = 135°, et AE⃗ · GB⃗ = 3 × 3√2 × (−√2/2) = −9.

:::

::: piege
**Erreur : lire l'angle sans regarder les origines.** L'angle CĜB vaut 45°, mais c'est celui de GC⃗ et GB⃗. L'angle de AE⃗ et GB⃗ vaut 135° : le produit est −9, et non 9.
:::

::: verifie À toi : deux arêtes d'un tétraèdre
ABCD est un tétraèdre régulier d'arête 6. Calcule CA⃗ · AD⃗.

---

CA⃗ = −AC⃗, et AC⃗ · AD⃗ = 6 × 6 × 0,5 = 18. Donc CA⃗ · AD⃗ = −18.
:::

::: retenir
u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos α, avec α pris à la même origine (0 si un vecteur est nul).
:::

## ➗ Les règles de calcul

Une boîte penchée a des arêtes AB = 3, AD = 2 et AE = 4, et les trois angles en A valent 60°.
Comment obtenir la longueur de sa grande diagonale [AG] sans la mesurer ?

::: propriete
Les règles du plan restent valables dans l'espace. Pour tous vecteurs u⃗, v⃗, w⃗ et tous réels α, β :

- u⃗ · v⃗ = v⃗ · u⃗ ;
- (αu⃗) · (βv⃗) = αβ (u⃗ · v⃗) ;
- u⃗ · (v⃗ + w⃗) = u⃗ · v⃗ + u⃗ · w⃗ ;
- ‖u⃗ + v⃗‖² = ‖u⃗‖² + ‖v⃗‖² + 2 u⃗ · v⃗ ;
- ‖u⃗ − v⃗‖² = ‖u⃗‖² + ‖v⃗‖² − 2 u⃗ · v⃗.
:::

On développe comme un produit ordinaire. Pour trois vecteurs, il y a trois carrés et trois doubles produits.

::: exemple La diagonale de la boîte penchée

1. AB⃗ · AD⃗ = 3 × 2 × 0,5 = 3 ; AB⃗ · AE⃗ = 3 × 4 × 0,5 = 6 ; AD⃗ · AE⃗ = 2 × 4 × 0,5 = 4.
2. AG⃗ = AB⃗ + AD⃗ + AE⃗.
3. AG² = 9 + 4 + 16 + 2 × (3 + 6 + 4) = 55, donc AG = √55.

:::

::: piege
**Erreur : ajouter les normes ou leurs carrés seuls.** AG n'est pas 3 + 2 + 4 = 9. Et AG² = 9 + 4 + 16 oublie les doubles produits : cette somme ne convient que si les trois arêtes sont deux à deux perpendiculaires.
:::

::: verifie À toi : développer
‖v⃗‖ = 2, u⃗ · v⃗ = 2, u⃗ · w⃗ = −3 et v⃗ · w⃗ = 1. Calcule (u⃗ + v⃗) · (v⃗ − 2w⃗).

---

(u⃗ + v⃗) · (v⃗ − 2w⃗) = u⃗ · v⃗ − 2 u⃗ · w⃗ + ‖v⃗‖² − 2 v⃗ · w⃗ = 2 + 6 + 4 − 2 = 10.
:::

::: retenir
Le produit scalaire se développe comme un produit ; ‖u⃗ ± v⃗‖² = ‖u⃗‖² + ‖v⃗‖² ± 2 u⃗ · v⃗.
:::

## 📏 Les inégalités de Cauchy-Schwarz et de Minkowski

Un drone parcourt 300 m en ligne droite, puis 400 m dans une autre direction de l'espace.
À quelle distance maximale de son départ peut-il se trouver ?

::: propriete
Pour tous vecteurs u⃗ et v⃗ :

- |u⃗ · v⃗| ≤ ‖u⃗‖ × ‖v⃗‖ (**inégalité de Cauchy-Schwarz**), avec égalité si, et seulement si, u⃗ et v⃗ sont colinéaires ;
- ‖u⃗ + v⃗‖ ≤ ‖u⃗‖ + ‖v⃗‖ (**inégalité de Minkowski**), avec égalité si, et seulement si, u⃗ et v⃗ sont colinéaires de même sens, ou l'un des deux est nul.
:::

Le drone est au plus à 300 + 400 = 700 m de son départ, quand il garde la même direction et le même sens.

::: figure Le chemin direct u + v n’est pas plus long que le détour u puis v
<svg viewBox="0 0 340 150">
<title>Triangle formé par les vecteurs u, v et leur somme</title>
<line x1="30" y1="120" x2="190" y2="120" stroke="#1d4ed8" stroke-width="2.4"/>
<polygon points="190,120 180,116 180,124" fill="#1d4ed8"/>
<line x1="190" y1="120" x2="290" y2="40" stroke="#b45309" stroke-width="2.4"/>
<polygon points="290,40 279.7,43.1 284.7,49.4" fill="#b45309"/>
<line x1="30" y1="120" x2="290" y2="40" stroke="#0f6e56" stroke-width="2.4"/>
<polygon points="290,40 279.3,39.1 281.6,46.8" fill="#0f6e56"/>
<text x="110" y="139" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">u</text>
<text x="256" y="95" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">v</text>
<text x="140" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56">u + v</text>
</svg>
:::

La seconde découle de la première : ‖u⃗ + v⃗‖² = ‖u⃗‖² + ‖v⃗‖² + 2 u⃗ · v⃗ ne dépasse pas (‖u⃗‖ + ‖v⃗‖)².

::: exemple Encadrer une norme
‖u⃗‖ = 5 et ‖v⃗‖ = 3.

1. Cauchy-Schwarz : −15 ≤ u⃗ · v⃗ ≤ 15.
2. ‖u⃗ + v⃗‖² = 34 + 2 u⃗ · v⃗, donc 4 ≤ ‖u⃗ + v⃗‖² ≤ 64.
3. Ainsi 2 ≤ ‖u⃗ + v⃗‖ ≤ 8.

:::

::: piege
**Erreur : oublier le sens dans le cas d'égalité.** « u⃗ et v⃗ colinéaires, donc ‖u⃗ + v⃗‖ = 8 » est faux pour des sens contraires : alors u⃗ · v⃗ = −15 et ‖u⃗ + v⃗‖ = 2. De même, u⃗ · v⃗ vaut −‖u⃗‖ × ‖v⃗‖ dans ce cas.
:::

::: verifie À toi : possible ou non ?
‖u⃗‖ = 2 et ‖v⃗‖ = 7. Peut-on avoir ‖u⃗ + v⃗‖ = 4 ?

---

‖u⃗ + v⃗‖² = 53 + 2 u⃗ · v⃗, avec −14 ≤ u⃗ · v⃗ ≤ 14 : ce carré est entre 25 et 81. La norme est entre 5 et 9, donc 4 est impossible.
:::

::: retenir
|u⃗ · v⃗| ≤ ‖u⃗‖ ‖v⃗‖ et ‖u⃗ + v⃗‖ ≤ ‖u⃗‖ + ‖v⃗‖. Les cas d'égalité demandent des vecteurs colinéaires ; Minkowski exige en plus le même sens (ou un vecteur nul).
:::

## ⟂ Orthogonalité et projeté orthogonal

Dans ta salle, une arête du plafond et une arête verticale du mur d'en face ne se rencontrent jamais.
Peut-on quand même dire qu'elles sont « à angle droit » ?

::: definition
Deux vecteurs sont **orthogonaux** lorsque u⃗ · v⃗ = 0 ; on note u⃗ ⊥ v⃗.

Pour u⃗ et v⃗ non nuls, les droites 𝒟(A, u⃗) et 𝒟′(B, v⃗) sont **orthogonales** si, et seulement si, u⃗ · v⃗ = 0. Elles ne sont pas forcément sécantes.
:::

::: propriete
Soit O, A, B trois points de l'espace, avec A ≠ O, et H le projeté orthogonal de B sur la droite (OA). Alors OA⃗ · OB⃗ = OA⃗ · OH⃗.

Si H est le projeté orthogonal de B sur 𝒟(A, u⃗), alors AH⃗ = t u⃗ avec t = (AB⃗ · u⃗)/‖u⃗‖², car AB⃗ · u⃗ = AH⃗ · u⃗ = t‖u⃗‖².
:::

::: figure Dans le cube, (BG) est à angle droit avec (AB) : B est le projeté orthogonal de G sur (AB)
<svg viewBox="0 0 300 230">
<title>Cube ABCDEFGH : le projeté orthogonal de G sur la droite AB est le point B</title>
<line x1="45.0" y1="205.0" x2="185.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="251.7" y2="166.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="111.7" y1="166.5" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="45.0" y1="65.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="65.0" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="26.5" x2="111.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="45.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="45.0" y1="65.0" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="185.0" y1="205.0" x2="251.7" y2="26.5" stroke="#b45309" stroke-width="2.2"/>
<line x1="45.0" y1="205.0" x2="251.7" y2="26.5" stroke="#1d4ed8" stroke-width="2.4" stroke-dasharray="5 4"/>
<line x1="45.0" y1="205.0" x2="185.0" y2="205.0" stroke="#0f6e56" stroke-width="2.4"/>
<circle cx="45.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="35.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="185.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="191.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="251.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="264.7" y="171.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="111.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="101.7" y="161.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="45.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="33.0" y="67.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="185.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="176.0" y="58.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="251.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="263.7" y="23.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="111.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="106.7" y="17.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<polygon points="251.7,26.5 246.7,36.1 241.5,30.0" fill="#1d4ed8"/>
<polygon points="185.0,205.0 175.0,209.0 175.0,201.0" fill="#0f6e56"/>
<polyline points="169.6,205.0 174.8,191.1 190.2,191.1" fill="none" stroke="#0f172a" stroke-width="1.3"/>
</svg>
:::

::: exemple Deux arêtes opposées d'un tétraèdre régulier
ABCD est régulier, d'arête 4.

1. CD⃗ = AD⃗ − AC⃗.
2. AB⃗ · CD⃗ = AB⃗ · AD⃗ − AB⃗ · AC⃗ = 8 − 8 = 0.
3. Les droites (AB) et (CD) sont orthogonales, sans être sécantes.

:::

::: exemple Projeter dans un cube d'arête a
(AB) est perpendiculaire au plan (BCG), donc à (BG) : le projeté de G sur (AB) est B. Alors AB⃗ · AG⃗ = AB⃗ · AB⃗ = a².
:::

::: piege
**Erreur : « deux vecteurs orthogonaux à un même troisième sont colinéaires ».** C'est vrai dans le plan, pas dans l'espace. Dans un cube, AB⃗ et AD⃗ sont tous deux orthogonaux à AE⃗, et ils ne sont pas colinéaires.
:::

::: verifie À toi : dans un cube d'arête 3
Calcule AB⃗ · AF⃗ et AB⃗ · AH⃗.

---

Le projeté de F sur (AB) est B : AB⃗ · AF⃗ = 9. Le projeté de H sur (AB) est A : AB⃗ · AH⃗ = 0.
:::

::: retenir
u⃗ · v⃗ = 0 : vecteurs orthogonaux (et droites orthogonales s'ils sont des vecteurs directeurs). OA⃗ · OB⃗ = OA⃗ · OH⃗, avec H projeté de B sur (OA).
:::

## 🚩 Vecteur normal à un plan

Un mât est planté sur une esplanade. Une équerre le dit perpendiculaire à une ligne tracée au sol.
Cela suffit-il pour affirmer qu'il est droit ?

::: definition
Soit A un point de l'espace. Un vecteur non nul n⃗ est **normal** au plan 𝒫 lorsque la droite 𝒟(A, n⃗) est orthogonale à 𝒫.
:::

::: propriete
- n⃗ (non nul) est normal au plan 𝒫(O, u⃗, v⃗) si, et seulement si, n⃗ · u⃗ = 0 et n⃗ · v⃗ = 0.
- Par un point A passe un unique plan de vecteur normal n⃗.
- Deux vecteurs non nuls sont normaux à un même plan si, et seulement si, ils sont colinéaires.
- Si n⃗ est normal à 𝒫 et u⃗ (non nul) vérifie u⃗ · n⃗ = 0, la droite 𝒟(A, u⃗) est parallèle à 𝒫 ; elle est contenue dans 𝒫 lorsque A est dans 𝒫.
:::

::: figure Le vecteur AG est orthogonal à deux directions du plan (BDE), en vert
<svg viewBox="0 0 300 230">
<title>Cube ABCDEFGH, triangle BDE et diagonale AG</title>
<polygon points="185.0,205.0 111.7,166.5 45.0,65.0" fill="#0f6e56" fill-opacity="0.2" stroke="none"/>
<line x1="45.0" y1="205.0" x2="185.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="251.7" y2="166.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="111.7" y1="166.5" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="45.0" y1="65.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="65.0" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="26.5" x2="111.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="45.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="45.0" y1="65.0" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="185.0" y1="205.0" x2="111.7" y2="166.5" stroke="#0f6e56" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="111.7" y1="166.5" x2="45.0" y2="65.0" stroke="#0f6e56" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="185.0" y1="205.0" x2="45.0" y2="65.0" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="45.0" y1="205.0" x2="251.7" y2="26.5" stroke="#b45309" stroke-width="2.4" stroke-dasharray="5 4"/>
<circle cx="45.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="35.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="185.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="191.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="251.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="264.7" y="171.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="111.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="101.7" y="161.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="45.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="33.0" y="67.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="185.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="176.0" y="58.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="251.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="263.7" y="23.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="111.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="106.7" y="17.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<polygon points="251.7,26.5 246.7,36.1 241.5,30.0" fill="#b45309"/>
</svg>
:::

Il faut **deux** directions non colinéaires du plan : ce sont elles qui le dirigent.

::: exemple La grande diagonale d'un cube d'arête a
Les vecteurs BD⃗ = AD⃗ − AB⃗ et BE⃗ = AE⃗ − AB⃗ dirigent (BDE), et AG⃗ = AB⃗ + AD⃗ + AE⃗. Les arêtes issues de A sont deux à deux orthogonales.

1. AG⃗ · BD⃗ = AD² − AB² = 0.
2. AG⃗ · BE⃗ = AE² − AB² = 0.
3. AG⃗ est normal au plan (BDE).

:::

::: piege
**Erreur : se contenter d'une direction.** Dans ce cube, AE⃗ · BD⃗ = 0, et pourtant AE⃗ n'est pas normal à (BDE), car AE⃗ · BE⃗ = a², qui n'est pas nul.
:::

::: verifie À toi : une face
Dans un cube, AB⃗ est-il normal au plan (BCG) ?

---

BC⃗ et BF⃗ dirigent ce plan, et AB⃗ · BC⃗ = 0, AB⃗ · BF⃗ = 0 : oui.
:::

::: retenir
n⃗ non nul est normal à 𝒫 quand il est orthogonal à deux vecteurs non colinéaires du plan.
:::

## 🚪 Plans perpendiculaires

Une porte tourne autour de gonds verticaux.
Dans toutes ses positions, elle reste perpendiculaire au sol : comment le prouver avec des vecteurs ?

::: propriete
Soit n⃗ et n′⃗ des vecteurs normaux aux plans 𝒫 et 𝒫′. Les plans sont **perpendiculaires** si, et seulement si, n⃗ · n′⃗ = 0.

En particulier, si 𝒫 contient une droite orthogonale à 𝒫′, alors 𝒫 et 𝒫′ sont perpendiculaires.
:::

La porte contient l'axe des gonds, vertical donc orthogonal au sol : elle lui est perpendiculaire dans toutes ses positions.

::: figure Cube : les plans ABGH (bleu) et CDEF (orange) se coupent suivant la droite qui joint les centres des faces ADHE et BCGF
<svg viewBox="0 0 300 230">
<title>Cube ABCDEFGH coupé par les deux plans diagonaux ABGH et CDEF</title>
<polygon points="251.7,166.5 111.7,166.5 45.0,65.0 185.0,65.0" fill="#b45309" fill-opacity="0.2" stroke="none"/>
<polygon points="45.0,205.0 185.0,205.0 251.7,26.5 111.7,26.5" fill="#1d4ed8" fill-opacity="0.2" stroke="none"/>
<line x1="45.0" y1="205.0" x2="185.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="251.7" y2="166.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="111.7" y1="166.5" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="45.0" y1="65.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="65.0" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="26.5" x2="111.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="45.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="45.0" y1="65.0" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="45.0" y1="205.0" x2="111.7" y2="26.5" stroke="#1d4ed8" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="111.7" y1="26.5" x2="251.7" y2="26.5" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="251.7" y1="26.5" x2="185.0" y2="205.0" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="45.0" y1="205.0" x2="185.0" y2="205.0" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="111.7" y1="166.5" x2="45.0" y2="65.0" stroke="#b45309" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="45.0" y1="65.0" x2="185.0" y2="65.0" stroke="#b45309" stroke-width="2.2"/>
<line x1="185.0" y1="65.0" x2="251.7" y2="166.5" stroke="#b45309" stroke-width="2.2"/>
<line x1="251.7" y1="166.5" x2="111.7" y2="166.5" stroke="#b45309" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="78.3" y1="115.8" x2="218.3" y2="115.8" stroke="#0f172a" stroke-width="2" stroke-dasharray="5 4"/>
<circle cx="45.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="35.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="185.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="191.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="251.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="264.7" y="171.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="111.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="101.7" y="161.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="45.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="33.0" y="67.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="185.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="176.0" y="58.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="251.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="263.7" y="23.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="111.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="106.7" y="17.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
</svg>
:::

::: exemple Deux plans diagonaux d'un cube d'arête a

1. DE⃗ = AE⃗ − AD⃗ vérifie DE⃗ · AB⃗ = 0 et DE⃗ · AH⃗ = AE² − AD² = 0 : DE⃗ est normal à (ABG).
2. AH⃗ = AD⃗ + AE⃗ vérifie AH⃗ · CD⃗ = 0 et AH⃗ · DE⃗ = 0 : AH⃗ est normal à (CDE).
3. DE⃗ · AH⃗ = 0 : les plans (ABG) et (CDE) sont perpendiculaires.

:::

::: piege
**Erreur : croire que toute droite de l'un est orthogonale à toute droite de l'autre.** (AB) est dans (ABG), (EF) est dans (CDE), et ces deux droites sont parallèles.
:::

::: verifie À toi : deux faces
Les plans (ABF) et (ADH) d'un cube sont-ils perpendiculaires ?

---

AD⃗ est normal à (ABF) et AB⃗ à (ADH). Comme AD⃗ · AB⃗ = 0, les deux plans sont perpendiculaires.
:::

::: retenir
Plans perpendiculaires : leurs vecteurs normaux sont orthogonaux. Il suffit que l'un contienne une droite orthogonale à l'autre.
:::

## 🧮 Repère orthonormé et expression analytique

Dans un pavé droit de dimensions 2, 3 et 6, une araignée tend un fil d'un coin au coin opposé.
Peut-on trouver sa longueur avec les seules coordonnées ?

::: definition
Une base (i⃗, j⃗, k⃗) est **orthogonale** lorsque ses vecteurs sont deux à deux orthogonaux, et **orthonormée** lorsqu'ils sont de plus unitaires. Le repère (O, i⃗, j⃗, k⃗) est dit de même orthogonal ou orthonormé.
:::

::: propriete
Dans un repère **orthonormé**, avec u⃗(x ; y ; z), v⃗(x′ ; y′ ; z′), M(x ; y ; z) et M′(x′ ; y′ ; z′) :

- u⃗ · v⃗ = xx′ + yy′ + zz′ ;
- ‖u⃗‖ = √(x² + y² + z²) ;
- MM′ = √((x′ − x)² + (y′ − y)² + (z′ − z)²).
:::

::: figure Pavé droit avec la base orthonormée (i, j, k) portée par les arêtes issues de A
<svg viewBox="0 0 300 270">
<title>Pavé de dimensions 2, 3 et 6 dans un repère orthonormé, avec la diagonale AG</title>
<line x1="105.0" y1="232.0" x2="165.0" y2="232.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="165.0" y1="232.0" x2="207.9" y2="207.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="207.9" y1="207.2" x2="147.9" y2="207.2" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="147.9" y1="207.2" x2="105.0" y2="232.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="105.0" y1="52.0" x2="165.0" y2="52.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="165.0" y1="52.0" x2="207.9" y2="27.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="207.9" y1="27.2" x2="147.9" y2="27.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="147.9" y1="27.2" x2="105.0" y2="52.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="165.0" y1="232.0" x2="165.0" y2="52.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="105.0" y1="52.0" x2="105.0" y2="232.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="207.9" y1="207.2" x2="207.9" y2="27.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="147.9" y1="27.2" x2="147.9" y2="207.2" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="105.0" y1="232.0" x2="207.9" y2="27.2" stroke="#b45309" stroke-width="2.4" stroke-dasharray="5 4"/>
<line x1="105.0" y1="232.0" x2="135.0" y2="232.0" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="105.0" y1="232.0" x2="119.3" y2="223.8" stroke="#1d4ed8" stroke-width="2.4" stroke-dasharray="5 4"/>
<line x1="105.0" y1="232.0" x2="105.0" y2="202.0" stroke="#1d4ed8" stroke-width="2.4"/>
<polygon points="207.9,27.2 207.0,37.9 199.8,34.3" fill="#b45309"/>
<polygon points="135.0,232.0 125.0,236.0 125.0,228.0" fill="#1d4ed8"/>
<polygon points="119.3,223.8 116.0,228.0 114.0,224.6" fill="#1d4ed8"/>
<polygon points="105.0,202.0 109.0,212.0 101.0,212.0" fill="#1d4ed8"/>
<circle cx="105.0" cy="232.0" r="3.2" fill="#0f172a"/>
<text x="95.0" y="246.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="207.9" cy="27.2" r="3.2" fill="#0f172a"/>
<text x="218.9" y="24.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<text x="129.0" y="247.0" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text>
<text x="123.3" y="216.8" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text>
<text x="94.0" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">k</text>
<text x="139.0" y="263.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB = 2</text>
<text x="208.4" y="229.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AD = 3</text>
<text x="73.0" y="146.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AE = 6</text>
</svg>
:::

Ces formules viennent du développement : les carrés i⃗ · i⃗ valent 1 et les produits croisés sont nuls. Pour le pavé, AG⃗(2 ; 3 ; 6) donne AG = √49 = 7.

::: exemple Un triangle dans l'espace
A(1 ; 2 ; −1), B(3 ; 3 ; 1) et C(0 ; 4 ; −1).

1. AB⃗(2 ; 1 ; 2) et AC⃗(−1 ; 2 ; 0).
2. AB⃗ · AC⃗ = −2 + 2 + 0 = 0 : le triangle est rectangle en A.
3. AB = 3, AC = √5 et BC = √14.

:::

::: exemple Construire une base orthonormée
i⃗(0 ; 0,6 ; 0,8) est unitaire et v⃗(0 ; 5 ; 0).

1. On cherche λ tel que v⃗ + λi⃗ soit orthogonal à i⃗ : i⃗ · v⃗ + λ = 0. Comme i⃗ · v⃗ = 3, λ = −3.
2. v⃗ − 3i⃗ a pour composantes (0 ; 3,2 ; −2,4) et pour norme 4.
3. j⃗(0 ; 0,8 ; −0,6) est unitaire et orthogonal à i⃗ ; avec k⃗(1 ; 0 ; 0), la base (i⃗, j⃗, k⃗) est orthonormée.

:::

::: exemple Le pied d'une perpendiculaire
Dans un repère orthonormé, A(0 ; 1 ; 2), u⃗(2 ; 1 ; −2), B(4 ; 4 ; 3). AB⃗(4 ; 3 ; 1) donne t = 9/9 = 1, donc H(2 ; 2 ; 0). La longueur BH vaut √17.
:::

::: piege
**Erreur : appliquer xx′ + yy′ + zz′ dans n'importe quelle base.** Soit i⃗ et j⃗ unitaires formant un angle de 60°. Alors ‖i⃗ + j⃗‖² = 1 + 1 + 2 × 0,5 = 3, et non 1² + 1² = 2.
:::

::: verifie À toi : norme et orthogonalité
Dans une base orthonormée, u⃗(3 ; −2 ; 6) et w⃗(2 ; 0 ; −1). Donne un vecteur unitaire de même sens que u⃗, puis dis si u⃗ ⊥ w⃗.

---

‖u⃗‖ = √49 = 7, d'où le vecteur (3/7 ; −2/7 ; 6/7). u⃗ · w⃗ = 6 + 0 − 6 = 0 : oui.
:::

::: retenir
En base orthonormée : u⃗ · v⃗ = xx′ + yy′ + zz′ et ‖u⃗‖ = √(x² + y² + z²).
:::

## 🛠️ Appliquer : angles, plan médiateur, aires et volumes

Au centre d'un cube, on tend deux fils vers deux sommets voisins.
Quel angle font-ils : 90°, comme on le croirait, ou autre chose ?

::: propriete
- Pour u⃗ et v⃗ non nuls, le cosinus de leur angle vaut (u⃗ · v⃗)/(‖u⃗‖ × ‖v⃗‖).
- Pour A ≠ B, l'ensemble des points M tels que MA = MB est le **plan médiateur** de [AB] : il passe par le milieu de [AB] et AB⃗ en est un vecteur normal.
- Si G est le barycentre de (A, a) et (B, b), avec a + b ≠ 0, alors aMA⃗ + bMB⃗ = (a + b)MG⃗.
- Volume d'une pyramide : (aire de la base × hauteur)/3, la hauteur étant portée par un vecteur normal à la base.
:::

Le plan médiateur vient de MA² − MB² = (MA⃗ − MB⃗) · (MA⃗ + MB⃗) = 2 BA⃗ · MI⃗, où I est le milieu de [AB].

::: exemple L'angle au centre d'un cube
Cube d'arête 1, repère (A, AB⃗, AD⃗, AE⃗), centre O(0,5 ; 0,5 ; 0,5).

1. OA⃗(−0,5 ; −0,5 ; −0,5) et OB⃗(0,5 ; −0,5 ; −0,5).
2. OA⃗ · OB⃗ = 0,25 et OA² = OB² = 0,75.
3. cos AÔB = 0,25/0,75 = 1/3 : l'angle mesure environ 70,5°.

:::

::: exemple Un ensemble de points
A, B, C, D sont les sommets d'un tétraèdre, I et J les milieux de [AB] et [CD]. La condition ‖MA⃗ + MB⃗‖ = ‖MC⃗ + MD⃗‖ s'écrit 2MI = 2MJ : c'est le plan médiateur de [IJ] (I et J sont distincts).
:::

::: figure L’octaèdre IJKLMN a pour sommets les centres des six faces du cube
<svg viewBox="0 0 300 230">
<title>Cube ABCDEFGH et l’octaèdre IJKLMN dont les sommets sont les centres des faces</title>
<line x1="45.0" y1="205.0" x2="185.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="251.7" y2="166.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="111.7" y1="166.5" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="45.0" y1="65.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="65.0" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="26.5" x2="111.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="45.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="185.0" y1="205.0" x2="185.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="45.0" y1="65.0" x2="45.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="251.7" y1="166.5" x2="251.7" y2="26.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="111.7" y1="26.5" x2="111.7" y2="166.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="148.3" y1="185.8" x2="115.0" y2="135.0" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="115.0" y1="135.0" x2="218.3" y2="115.8" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="218.3" y1="115.8" x2="148.3" y2="185.8" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="218.3" y1="115.8" x2="181.7" y2="96.5" stroke="#0f6e56" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="181.7" y1="96.5" x2="148.3" y2="185.8" stroke="#0f6e56" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="181.7" y1="96.5" x2="78.3" y2="115.8" stroke="#0f6e56" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="78.3" y1="115.8" x2="148.3" y2="185.8" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="78.3" y1="115.8" x2="115.0" y2="135.0" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="148.3" y1="45.8" x2="115.0" y2="135.0" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="218.3" y1="115.8" x2="148.3" y2="45.8" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="181.7" y1="96.5" x2="148.3" y2="45.8" stroke="#0f6e56" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="78.3" y1="115.8" x2="148.3" y2="45.8" stroke="#0f6e56" stroke-width="2.2"/>
<circle cx="45.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="35.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="185.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="191.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="251.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="264.7" y="171.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="111.7" cy="166.5" r="3.2" fill="#0f172a"/>
<text x="101.7" y="161.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="45.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="33.0" y="67.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="185.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="176.0" y="58.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="251.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="263.7" y="23.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="111.7" cy="26.5" r="3.2" fill="#0f172a"/>
<text x="106.7" y="17.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<circle cx="148.3" cy="185.8" r="3.2" fill="#0f6e56"/>
<text x="150.3" y="201.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<circle cx="148.3" cy="45.8" r="3.2" fill="#0f6e56"/>
<text x="148.3" y="38.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text>
<circle cx="115.0" cy="135.0" r="3.2" fill="#0f6e56"/>
<text x="127.0" y="130.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text>
<circle cx="218.3" cy="115.8" r="3.2" fill="#0f6e56"/>
<text x="230.3" y="119.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text>
<circle cx="181.7" cy="96.5" r="3.2" fill="#0f6e56"/>
<text x="168.0" y="114.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<circle cx="78.3" cy="115.8" r="3.2" fill="#0f6e56"/>
<text x="67.3" y="119.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text>
</svg>
:::

::: exemple Le volume de cet octaèdre, cube d'arête 6

1. KLMN est un carré horizontal : KL⃗(3 ; 3 ; 0) = NM⃗ et LM⃗(−3 ; 3 ; 0) sont orthogonaux et de même norme 3√2. Son aire vaut 18.
2. (IJ) est verticale, donc normale à ce carré : chaque pyramide a pour hauteur 3.
3. Volume : 2 × (18 × 3)/3 = 36.

:::

::: piege
**Erreur : oublier la somme des coefficients.** Avec G barycentre de (A, 3) et (B, 1), ‖3MA⃗ + MB⃗‖ vaut 4MG, et non MG.
:::

::: verifie À toi : un angle
Dans une base orthonormée, u⃗(1 ; 1 ; 0) et v⃗(0 ; 1 ; 1). Quel est leur angle ?

---

u⃗ · v⃗ = 1 et ‖u⃗‖ = ‖v⃗‖ = √2, donc le cosinus vaut 1/2 : l'angle mesure π/3.
:::

::: retenir
Angle : cosinus = produit scalaire divisé par le produit des normes (vecteurs non nuls). MA = MB (A ≠ B) : plan médiateur de [AB]. Barycentre (a + b ≠ 0) : aMA⃗ + bMB⃗ = (a + b)MG⃗.
:::
