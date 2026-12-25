# 📐 Produit scalaire dans le plan — deux vecteurs, un réel

> 💡 «Deux longueurs et un angle donnent un nombre ; ce nombre dit si l'angle est droit.»

Tu connais les vecteurs, leurs composantes et le cosinus. Ici, on associe à deux vecteurs un réel, qui sert à mesurer des angles, des longueurs et à décrire des ensembles de points. Huit notions.

## 🛷 Définir le produit scalaire

On tire une luge sur 5 m avec une force de 6 unités, par une corde qui fait 60° avec le sol. Seule la partie de la force dirigée le long du sol fait avancer : 6 × cos 60° = 3.
Comment combiner en un seul nombre les deux longueurs et l'angle : 5 × 3 = 15 ?

::: definition
Soit u⃗ et v⃗ deux vecteurs, O un point, A et B les points tels que u⃗ = OA⃗ et v⃗ = OB⃗. Le **produit scalaire** de u⃗ et v⃗ est le réel noté u⃗ · v⃗ :

- u⃗ · v⃗ = OA × OB × cos AÔB, si u⃗ et v⃗ sont non nuls ;
- u⃗ · v⃗ = 0, si u⃗ ou v⃗ est nul.

Il ne dépend pas du point O choisi. La **norme** ‖u⃗‖ est la longueur OA.
:::

::: figure Le point H, pied de la perpendiculaire, montre la part de [OB] dirigée le long de (OA) : OH = 3
<svg viewBox="0 0 300 235">
<title>Vecteurs OA et OB de longueurs 5 et 6 formant un angle de 60 degrés</title>
<line x1="156.0" y1="38.7" x2="156" y2="205" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4"/>
<polyline points="156.0,196.0 165.0,196.0 165.0,205.0" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<line x1="60" y1="205" x2="220" y2="205" stroke="#0f172a" stroke-width="2"/>
<polygon points="220,205 211.8,201.3 211.8,208.7" fill="#0f172a"/>
<line x1="60" y1="205" x2="156.0" y2="38.7" stroke="#1d4ed8" stroke-width="2"/>
<polygon points="156.0,38.7 148.7,44.0 155.1,47.7" fill="#1d4ed8"/>
<path d="M84.0 205.0 A24 24 0 0 0 72.0 184.2" fill="none" stroke="#b45309" stroke-width="1.8"/>
<circle cx="60" cy="205" r="3.6" fill="#0f172a"/>
<circle cx="156" cy="205" r="3.6" fill="#0f172a"/>
<text x="48" y="211" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<text x="232" y="210" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="156.0" y="29.7" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="156" y="223" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<text x="96.0" y="121.8" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<text x="191.2" y="197" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<text x="98" y="194" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text>
</svg>
:::

L'angle AÔB est pris entre les deux vecteurs placés à la même origine O.

::: exemple La luge, puis un triangle équilatéral

1. OA⃗ · OB⃗ = 5 × 6 × cos 60° = 5 × 6 × 0,5 = 15.
2. ABC est équilatéral de côté 6 : AB⃗ · AC⃗ = 6 × 6 × cos 60° = 18, car les deux vecteurs partent de A.
3. Pour AB⃗ · BC⃗, on place à l'origine B le point E tel que BE⃗ = AB⃗ : E prolonge (AB) au-delà de B. L'angle EB̂C vaut 180° − 60° = 120°, donc AB⃗ · BC⃗ = 6 × 6 × (−0,5) = −18.

:::

::: piege
**Erreur : prendre l'angle du triangle sans regarder les origines.** L'angle AB̂C vaut 60° et l'on est tenté d'écrire AB⃗ · BC⃗ = 18. Or AB̂C est l'angle de BA⃗ et BC⃗. Comme AB⃗ = −BA⃗, l'angle entre AB⃗ et BC⃗ est 120° et le produit vaut −18.
:::

**Conséquence.** Pour tout vecteur u⃗, u⃗ · u⃗ = ‖u⃗‖². Et pour u⃗, v⃗ non nuls, le signe de u⃗ · v⃗ est celui du cosinus : positif si l'angle est aigu, nul s'il est droit, négatif s'il est obtus.

::: verifie À toi : un carré
ABCD est un carré de côté 4. Calcule AB⃗ · AC⃗, puis AB⃗ · CA⃗.

---

AC = 4√2 et l'angle vaut 45° : AB⃗ · AC⃗ = 4 × 4√2 × (√2/2) = 16. CA⃗ est l'opposé de AC⃗, l'angle avec AB⃗ vaut 135° : AB⃗ · CA⃗ = −16.
:::

::: retenir
u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos de l'angle pris à la même origine (0 si un vecteur est nul) ; u⃗ · u⃗ = ‖u⃗‖².
:::

## ➗ Les règles de calcul

Un parallélogramme OACB a pour côtés OA = 5 et OB = 3, avec AÔB = 60°. Ici OA⃗ · OB⃗ = 7,5.
Peut-on en tirer les longueurs des diagonales OC et AB ?

::: propriete
Pour tous vecteurs u⃗, v⃗, w⃗ et tous réels α, β :

- u⃗ · v⃗ = v⃗ · u⃗ ;
- (αu⃗) · (βv⃗) = αβ (u⃗ · v⃗) ;
- u⃗ · (v⃗ + w⃗) = u⃗ · v⃗ + u⃗ · w⃗ ;
- ‖u⃗ + v⃗‖² = ‖u⃗‖² + ‖v⃗‖² + 2 u⃗ · v⃗ et ‖u⃗ − v⃗‖² = ‖u⃗‖² + ‖v⃗‖² − 2 u⃗ · v⃗ ;
- ‖u⃗ + v⃗‖² + ‖u⃗ − v⃗‖² = 2(‖u⃗‖² + ‖v⃗‖²) (**règle du parallélogramme**).
:::

::: figure Les diagonales portent la somme et la différence : OC⃗ = u⃗ + v⃗ et BA⃗ = u⃗ − v⃗, avec u⃗ = OA⃗ et v⃗ = OB⃗
<svg viewBox="0 0 340 195">
<title>Parallélogramme OACB : côtés 5 et 3, angle de 60 degrés en O, diagonales OC et AB</title>
<polygon points="50,165 250,165 310.0,61.1 110.0,61.1" fill="#0f6e56" fill-opacity="0.1" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="50" y1="165" x2="310.0" y2="61.1" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="250" y1="165" x2="110.0" y2="61.1" stroke="#b45309" stroke-width="2.2"/>
<path d="M72.0 165.0 A22 22 0 0 0 61.0 145.9" fill="none" stroke="#0f172a" stroke-width="1.8"/>
<circle cx="50" cy="165" r="3.6" fill="#0f172a"/>
<text x="38" y="173" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<circle cx="250" cy="165" r="3.6" fill="#0f172a"/>
<text x="258" y="181" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="110.0" cy="61.1" r="3.6" fill="#0f172a"/>
<text x="102.0" y="54.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="310.0" cy="61.1" r="3.6" fill="#0f172a"/>
<text x="320.0" y="56.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<text x="150.0" y="183" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<text x="68.0" y="113.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="89" y="137" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text>
</svg>
:::

On développe ‖u⃗ + v⃗‖² = (u⃗ + v⃗) · (u⃗ + v⃗) comme un produit ordinaire.

::: exemple Les deux diagonales

1. u⃗ · v⃗ = 5 × 3 × 0,5 = 7,5.
2. OC² = ‖u⃗ + v⃗‖² = 25 + 9 + 15 = 49, donc OC = 7.
3. AB² = ‖u⃗ − v⃗‖² = 25 + 9 − 15 = 19, donc AB = √19.
4. Contrôle : 49 + 19 = 68 = 2 × (25 + 9).

:::

::: exemple Développer sans figure
On sait que ‖u⃗‖ = 2, ‖v⃗‖ = 5 et u⃗ · v⃗ = −3. Alors (2u⃗ + v⃗) · (u⃗ − v⃗) = 2‖u⃗‖² − u⃗ · v⃗ − ‖v⃗‖² = 8 + 3 − 25 = −14.
:::

::: piege
**Erreur : ajouter les normes.** On voit u⃗ + v⃗ et l'on écrit ‖u⃗ + v⃗‖ = ‖u⃗‖ + ‖v⃗‖ = 8. Or la diagonale mesure 7 : il faut passer par le carré, qui contient le double produit 2 u⃗ · v⃗.
:::

**Dans un triangle OAB.** Comme AB⃗ = OB⃗ − OA⃗, on obtient AB² = OA² + OB² − 2 OA × OB × cos AÔB. Cas particulier : si AÔB est droit, on retrouve Pythagore.

::: verifie À toi : le troisième côté
Dans le triangle OAB, OA = 4, OB = 5 et AÔB = 120°. Calcule AB.

---

cos 120° = −0,5, donc AB² = 16 + 25 − 2 × 4 × 5 × (−0,5) = 61 et AB = √61.
:::

::: retenir
Le produit scalaire se développe comme un produit ; ‖u⃗ ± v⃗‖² = ‖u⃗‖² + ‖v⃗‖² ± 2 u⃗ · v⃗.
:::

## ⟂ Vecteurs orthogonaux

Dans un rectangle ABCD avec AB = 4 et AD = 2, on place E sur [AB] tel que AE = 1.
Les segments [DE] et [AC] se coupent-ils à angle droit ?

::: definition
Deux vecteurs sont **orthogonaux** si leur produit scalaire est nul ; on note u⃗ ⊥ v⃗.

Deux droites sont perpendiculaires si, et seulement si, le produit scalaire de leurs vecteurs directeurs est nul.
:::

::: figure L'équerre au croisement de [DE] et [AC] : c'est ce que le calcul doit prouver
<svg viewBox="0 0 340 215">
<title>Rectangle ABCD de côtés 4 et 2, point E de AB avec AE égal à 1 : DE et AC sont perpendiculaires</title>
<polygon points="38,180 302,180 302,48 38,48" fill="#0f6e56" fill-opacity="0.1" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="38" y1="180" x2="302" y2="48" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="38" y1="48" x2="104" y2="180" stroke="#b45309" stroke-width="2.2"/>
<polyline points="98.8,149.6 94.8,141.5 86.8,145.6" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<circle cx="38" cy="180" r="3.6" fill="#0f172a"/>
<text x="28" y="194" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="302" cy="180" r="3.6" fill="#0f172a"/>
<text x="312" y="194" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="302" cy="48" r="3.6" fill="#0f172a"/>
<text x="312" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="38" cy="48" r="3.6" fill="#0f172a"/>
<text x="28" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="104" cy="180" r="3.6" fill="#0f172a"/>
<text x="104" y="198" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<text x="203.0" y="198" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB = 4</text>
<text x="314" y="118" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
</svg>
:::

On décompose les deux vecteurs sur AB⃗ et AD⃗, dont le produit scalaire est nul.

::: exemple Prouver que (DE) ⟂ (AC)

1. AC⃗ = AB⃗ + AD⃗, et AE = AB/4 donne DE⃗ = DA⃗ + AE⃗ = (1/4)AB⃗ − AD⃗.
2. DE⃗ · AC⃗ = (1/4)AB² − AB⃗ · AD⃗ + (1/4)AD⃗ · AB⃗ − AD².
3. Les termes croisés sont nuls : il reste (1/4) × 16 − 4 = 0.
4. Les droites (DE) et (AC) sont perpendiculaires.

:::

::: piege
**Erreur : traiter ⊥ comme une égalité.** De u⃗ · v⃗ = 0, on ne tire pas que l'un des vecteurs est nul : ici DE⃗ et AC⃗ sont non nuls. De même, u⃗ ⊥ w⃗ et v⃗ ⊥ w⃗ ne donnent pas u⃗ ⊥ v⃗ : avec u⃗ = v⃗ non nul, u⃗ · v⃗ = ‖u⃗‖², qui n'est pas nul.
:::

Cas limite : le vecteur nul est orthogonal à tout vecteur.

::: verifie À toi : un triangle à 60°
AB = 3, AC = 2 et BÂC = 60°. Les vecteurs AB⃗ et AB⃗ − 3AC⃗ sont-ils orthogonaux ?

---

AB⃗ · AC⃗ = 3 × 2 × 0,5 = 3. Donc AB⃗ · (AB⃗ − 3AC⃗) = 9 − 3 × 3 = 0 : oui.
:::

::: retenir
Orthogonaux : produit scalaire nul. Pour des droites, on teste leurs vecteurs directeurs.
:::

## 🔦 Produit scalaire et projection orthogonale

Éclairé exactement à la verticale, un bâton incliné laisse au sol une ombre : la projection du bâton sur le sol.
Le produit scalaire avec un vecteur du sol dépend-il d'autre chose que de cette ombre ?

::: propriete
Soit u⃗ = OA⃗ et v⃗ = OB⃗ non nuls, et H le projeté orthogonal de B sur la droite (OA). Alors OA⃗ · OB⃗ = OA⃗ · OH⃗. Donc :

- OA⃗ · OB⃗ = OA × OH si OH⃗ et OA⃗ sont de même sens ;
- OA⃗ · OB⃗ = −OA × OH s'ils sont de sens contraires ;
- OA⃗ · OB⃗ = 0 si H = O.

Plus généralement, si H et K sont les projetés de B et C sur (OA), alors OA⃗ · BC⃗ = OA⃗ · HK⃗.
:::

::: figure H tombe du côté de A : produit positif. K tombe de l'autre côté de O : OA⃗ · OC⃗ est négatif
<svg viewBox="0 0 340 200">
<title>Deux points B et C projetés en H et K sur la droite OA, H du côté de A et K du côté opposé</title>
<line x1="14.0" y1="170" x2="326.0" y2="170" stroke="#94a3b8" stroke-width="1.3"/>
<line x1="230.0" y1="50" x2="230.0" y2="170" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4"/>
<line x1="50" y1="82.0" x2="50" y2="170" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4"/>
<polyline points="230.0,161.0 239.0,161.0 239.0,170.0" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<polyline points="50.0,161.0 59.0,161.0 59.0,170.0" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<line x1="130" y1="170" x2="290" y2="170" stroke="#0f172a" stroke-width="2.4"/>
<polygon points="290,170 281.8,166.3 281.8,173.7" fill="#0f172a"/>
<line x1="130" y1="170" x2="230.0" y2="50" stroke="#1d4ed8" stroke-width="2"/>
<polygon points="230.0,50 221.9,54.0 227.6,58.7" fill="#1d4ed8"/>
<line x1="130" y1="170" x2="50" y2="82.0" stroke="#b45309" stroke-width="2"/>
<polygon points="50,82.0 52.8,90.5 58.2,85.6" fill="#b45309"/>
<circle cx="130" cy="170" r="3.6" fill="#0f172a"/>
<text x="130" y="188" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<circle cx="290" cy="170" r="3.6" fill="#0f172a"/>
<text x="290" y="188" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="230.0" cy="170" r="3.6" fill="#1d4ed8"/>
<text x="230.0" y="188" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<circle cx="50" cy="170" r="3.6" fill="#b45309"/>
<text x="50" y="188" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text>
<circle cx="230.0" cy="50" r="3.6" fill="#1d4ed8"/>
<text x="242.0" y="47" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="50" cy="82.0" r="3.6" fill="#b45309"/>
<text x="38" y="79.0" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
</svg>
:::

On remplace le point par son projeté, puis on regarde le sens.

::: exemple Deux côtés opposés

1. AB = 6 et le projeté H de M sur (AB) est sur [AB] avec AH = 2 : AB⃗ · AM⃗ = 6 × 2 = 12.
2. Le projeté H′ de N est à 1,5 de A, du côté opposé à B : AB⃗ · AN⃗ = −6 × 1,5 = −9.
3. La distance de M à (AB) n'intervient pas.

:::

::: exemple Une projection écrite avec un produit scalaire
OA = 1, et à tout point M on associe M′ tel que OM′⃗ = (OM⃗ · OA⃗) OA⃗. Le projeté H de M sur (OA) vérifie OH⃗ = t OA⃗, et OM⃗ · OA⃗ = OH⃗ · OA⃗ = t. Donc OM′⃗ = OH⃗ : M′ = H, et l'application est la projection orthogonale sur (OA).
:::

::: piege
**Erreur : écrire AB⃗ · AM⃗ = AB × AM.** AM est la longueur oblique, pas celle de la projection. Il faut AB × AH, avec le signe moins si H est du côté opposé à B.
:::

::: verifie À toi : un carré
ABCD est un carré de côté 6 et I le milieu de [CD]. Calcule AB⃗ · AI⃗ et BA⃗ · AI⃗.

---

Le projeté de I sur (AB) est le milieu de [AB], à 3 de A du côté de B : AB⃗ · AI⃗ = 6 × 3 = 18, et BA⃗ · AI⃗ = −18.
:::

::: retenir
OA⃗ · OB⃗ = OA⃗ · OH⃗, avec H projeté de B sur (OA) ; signe + du côté de A, signe − de l'autre ; 0 si H = O.
:::

## 📏 Colinéarité et inégalité de Cauchy-Schwarz

Un vecteur u⃗ est fixé, et un vecteur v⃗ de norme fixée tourne autour de O.
Jusqu'où le produit scalaire u⃗ · v⃗ peut-il monter, ou descendre ?

::: propriete
Pour tous vecteurs u⃗ et v⃗ : |u⃗ · v⃗| ≤ ‖u⃗‖ × ‖v⃗‖ (**inégalité de Cauchy-Schwarz**).

Il y a égalité, |u⃗ · v⃗| = ‖u⃗‖ × ‖v⃗‖, si, et seulement si, u⃗ et v⃗ sont colinéaires.
:::

::: figure Quand B parcourt le demi-cercle, son projeté H reste entre P et Q : OH ne dépasse pas la norme de v⃗
<svg viewBox="0 0 340 205">
<title>Demi-cercle de rayon la norme de v : le projeté H de B reste entre les points P et Q</title>
<path d="M26 165 A144 144 0 0 1 314 165" fill="none" stroke="#0f6e56" stroke-width="1.8" stroke-dasharray="6 4"/>
<line x1="11.6" y1="165" x2="328.4" y2="165" stroke="#94a3b8" stroke-width="1.3"/>
<line x1="242.0" y1="40.3" x2="242.0" y2="165" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 4"/>
<polyline points="242.0,156.0 251.0,156.0 251.0,165.0" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<line x1="170" y1="165" x2="263.6" y2="165" stroke="#0f172a" stroke-width="2.6"/>
<polygon points="263.6,165 255.4,161.3 255.4,168.7" fill="#0f172a"/>
<line x1="170" y1="165" x2="242.0" y2="40.3" stroke="#1d4ed8" stroke-width="2"/>
<polygon points="242.0,40.3 234.7,45.6 241.1,49.3" fill="#1d4ed8"/>
<circle cx="170" cy="165" r="3.6" fill="#0f172a"/>
<text x="170" y="183" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<circle cx="242.0" cy="165" r="3.6" fill="#0f172a"/>
<text x="242.0" y="183" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<circle cx="26" cy="165" r="3.6" fill="#0f172a"/>
<text x="26" y="183" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text>
<circle cx="314" cy="165" r="3.6" fill="#0f172a"/>
<text x="314" y="183" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text>
<circle cx="242.0" cy="40.3" r="3.6" fill="#1d4ed8"/>
<text x="251.0" y="32.3" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<text x="212.0" y="158" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text>
<path d="M207.5 147.0 L216.5 147.0 M213.5 144.5 L216.5 147.0 L213.5 149.5" fill="none" stroke="#0f172a" stroke-width="1.2"/>
<text x="192.4" y="106.8" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text>
<path d="M187.9 95.8 L196.9 95.8 M193.9 93.3 L196.9 95.8 L193.9 98.3" fill="none" stroke="#1d4ed8" stroke-width="1.2"/>
</svg>
:::

La raison : |cos AÔB| ≤ 1, avec égalité quand O, A et B sont alignés.

::: exemple Normes 4 et 7

1. ‖u⃗‖ = 4 et ‖v⃗‖ = 7 : u⃗ · v⃗ est dans [−28 ; 28].
2. La valeur 30 est donc impossible.
3. u⃗ · v⃗ = −28 : les vecteurs sont colinéaires et de sens contraires, donc v⃗ = −(7/4)u⃗.

:::

::: piege
**Erreur : lire l'égalité sans la valeur absolue.** « Colinéaires, donc u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ » est faux pour des sens contraires : on obtient alors −‖u⃗‖ × ‖v⃗‖. C'est la valeur absolue qui vaut le produit des normes dans les deux cas.
:::

Pour u⃗, v⃗ non nuls : u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ signifie même sens, et u⃗ · v⃗ = −‖u⃗‖ × ‖v⃗‖ signifie sens contraires.

::: verifie À toi : retrouver le vecteur
‖u⃗‖ = 2, ‖v⃗‖ = 9 et u⃗ · v⃗ = 18. Exprime v⃗ à l'aide de u⃗.

---

18 = 2 × 9 : les vecteurs sont colinéaires et de même sens, donc v⃗ = (9/2)u⃗.
:::

::: retenir
−‖u⃗‖ ‖v⃗‖ ≤ u⃗ · v⃗ ≤ ‖u⃗‖ ‖v⃗‖ ; une borne est atteinte exactement quand les vecteurs sont colinéaires.
:::

## 🧮 Expression analytique dans une base orthonormée

On donne A(1 ; 1), B(5 ; 3) et C(2 ; 4) dans un repère orthonormé.
Peut-on obtenir l'angle BÂC sans rapporteur ?

::: propriete
Soit (i⃗, j⃗) une base **orthonormée**, u⃗ de composantes (x ; y) et v⃗ de composantes (x′ ; y′). Alors :

u⃗ · v⃗ = xx′ + yy′ et ‖u⃗‖ = √(x² + y²).

Si u⃗ et v⃗ sont non nuls, le cosinus de leur angle vaut (u⃗ · v⃗)/(‖u⃗‖ × ‖v⃗‖).
:::

::: figure L'angle en A est compris entre AB⃗ (4 ; 2) et AC⃗ (1 ; 3)
<svg viewBox="0 0 300 240">
<title>Repère orthonormé avec A(1 ; 1), B(5 ; 3) et C(2 ; 4)</title>
<line x1="45" y1="215" x2="45" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="85" y1="215" x2="85" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="125" y1="215" x2="125" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="165" y1="215" x2="165" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="205" y1="215" x2="205" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="245" y1="215" x2="245" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="285" y1="215" x2="285" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="45" y1="215" x2="285" y2="215" stroke="#e2e8f0" stroke-width="1"/>
<line x1="45" y1="175" x2="285" y2="175" stroke="#e2e8f0" stroke-width="1"/>
<line x1="45" y1="135" x2="285" y2="135" stroke="#e2e8f0" stroke-width="1"/>
<line x1="45" y1="95" x2="285" y2="95" stroke="#e2e8f0" stroke-width="1"/>
<line x1="45" y1="55" x2="285" y2="55" stroke="#e2e8f0" stroke-width="1"/>
<line x1="45" y1="15" x2="285" y2="15" stroke="#e2e8f0" stroke-width="1"/>
<line x1="45" y1="215" x2="293.0" y2="215" stroke="#0f172a" stroke-width="1.3"/>
<polygon points="293.0,215 284.8,211.3 284.8,218.7" fill="#0f172a"/>
<line x1="45" y1="215" x2="45" y2="7.0" stroke="#0f172a" stroke-width="1.3"/>
<polygon points="45,7.0 41.3,15.2 48.7,15.2" fill="#0f172a"/>
<line x1="85" y1="175" x2="245" y2="95" stroke="#1d4ed8" stroke-width="2"/>
<polygon points="245,95 236.0,95.4 239.3,102.0" fill="#1d4ed8"/>
<line x1="85" y1="175" x2="125" y2="55" stroke="#b45309" stroke-width="2"/>
<polygon points="125,55 118.9,61.6 125.9,64.0" fill="#b45309"/>
<path d="M108.3 163.4 A26 26 0 0 0 93.2 150.3" fill="none" stroke="#0f172a" stroke-width="1.8"/>
<text x="85" y="231" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="125" y="231" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<text x="165" y="231" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="205" y="231" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<text x="245" y="231" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text>
<text x="35" y="179" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="35" y="139" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<text x="35" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="35" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text>
<text x="36" y="230" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<circle cx="85" cy="175" r="3.6" fill="#0f172a"/>
<text x="75" y="172" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="245" cy="95" r="3.6" fill="#0f172a"/>
<text x="256" y="92" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="125" cy="55" r="3.6" fill="#0f172a"/>
<text x="125" y="46" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
</svg>
:::

La formule vient du développement de (xi⃗ + yj⃗) · (x′i⃗ + y′j⃗), avec i⃗ · i⃗ = j⃗ · j⃗ = 1 et i⃗ · j⃗ = 0.

::: exemple L'angle en A

1. AB⃗ (4 ; 2) et AC⃗ (1 ; 3), donc AB⃗ · AC⃗ = 4 × 1 + 2 × 3 = 10.
2. AB = √20 et AC = √10.
3. cos BÂC = 10/(√20 × √10) = 10/√200 = √2/2.
4. BÂC = π/4 radians.

:::

::: exemple Un paramètre
u⃗ (m ; 3) et v⃗ (m − 4 ; 1) sont orthogonaux quand m(m − 4) + 3 = 0, soit (m − 1)(m − 3) = 0 : m = 1 ou m = 3.
:::

::: piege
**Erreur : croiser les composantes.** xy′ + yx′ ressemble à la formule mais mesure autre chose : ici 4 × 3 + 2 × 1 = 14 au lieu de 10. On multiplie abscisse avec abscisse, ordonnée avec ordonnée. Et la base doit être orthonormée.
:::

::: verifie À toi : un triangle
A(2 ; −1), B(5 ; 0) et C(1 ; 2). Quelle est la nature du triangle ABC en A ?

---

AB⃗ (3 ; 1) et AC⃗ (−1 ; 3) : AB⃗ · AC⃗ = −3 + 3 = 0. Le triangle est rectangle en A, et isocèle car AB = AC = √10.
:::

::: retenir
Base orthonormée : u⃗ · v⃗ = xx′ + yy′, ‖u⃗‖ = √(x² + y²).
:::

## 🔺 Médiane et autres configurations d'un triangle

Un triangle a pour côtés AB = 7, AC = 9 et BC = 8.
Quelle est la longueur de la médiane [AI], sans construire la figure ?

::: propriete
Soit I le milieu de [BC] et H le pied de la hauteur issue de A (**théorème de la médiane**) :

- AB⃗ · AC⃗ = AI² − BC²/4 ;
- AB² + AC² = 2AI² + BC²/2 ;
- AB² − AC² = 2 BC⃗ · IH⃗.
:::

::: figure La médiane [AI] vise le milieu ; la hauteur [AH] tombe à angle droit, ailleurs sur [BC]
<svg viewBox="0 0 340 265">
<title>Triangle ABC avec AB = 7, AC = 9, BC = 8, la médiane AI et la hauteur AH</title>
<polygon points="115,33.8 55,235 295,235" fill="#0f6e56" fill-opacity="0.1" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="115" y1="33.8" x2="175" y2="235" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="115" y1="33.8" x2="115" y2="235" stroke="#b45309" stroke-width="2" stroke-dasharray="6 4"/>
<polyline points="115.0,226.0 106.0,226.0 106.0,235.0" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<circle cx="115" cy="33.8" r="3.6" fill="#0f172a"/>
<text x="115" y="24.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="55" cy="235" r="3.6" fill="#0f172a"/>
<text x="44" y="241" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="295" cy="235" r="3.6" fill="#0f172a"/>
<text x="306" y="241" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="175" cy="235" r="3.6" fill="#1d4ed8"/>
<text x="175" y="253" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<circle cx="115" cy="235" r="3.6" fill="#b45309"/>
<text x="115" y="253" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<text x="73" y="134.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text>
<text x="217" y="134.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text>
<text x="235" y="253" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8 = BC</text>
</svg>
:::

On écrit AB⃗ = AI⃗ − (1/2)BC⃗ et AC⃗ = AI⃗ + (1/2)BC⃗, puis on développe.

::: exemple La médiane et le pied de la hauteur

1. 49 + 81 = 2AI² + 64/2, donc 2AI² = 98 et AI = 7.
2. AB⃗ · AC⃗ = 49 − 16 = 33.
3. 49 − 81 = 2 BC⃗ · IH⃗ donne BC⃗ · IH⃗ = −16 : IH⃗ est de sens contraire à BC⃗ et IH = 16/8 = 2.

:::

::: piege
**Erreur : garder BC² entier.** La relation porte BC²/2, et le produit AB⃗ · AC⃗ porte BC²/4 : le carré du demi-côté. Écrire AB² + AC² = 2AI² + BC² donnerait ici AI² = 33.
:::

**Les hauteurs.** Pour quatre points quelconques, HA⃗ · BC⃗ + HB⃗ · CA⃗ + HC⃗ · AB⃗ = 0. Si H est l'intersection des hauteurs issues de A et de B, les deux premiers termes sont nuls, donc le troisième aussi : les trois hauteurs sont concourantes.

**La droite d'Euler.** Soit O le centre du cercle circonscrit, de rayon r, G le centre de gravité et H le point tel que OH⃗ = OA⃗ + OB⃗ + OC⃗. Alors AH⃗ · BC⃗ = (OB⃗ + OC⃗) · (OC⃗ − OB⃗) = r² − r² = 0, et de même BH⃗ · AC⃗ = 0 : H est l'orthocentre. Comme OH⃗ = 3OG⃗, les points O, G et H sont alignés.

**Le cercle d'Euler.** Soit I le milieu de [OH], U celui de [AH] et A′ celui de [BC]. Alors IU⃗ = (1/2)OA⃗ et IA′⃗ = −(1/2)OA⃗ : U et A′ sont sur le cercle de centre I et de rayon r/2. On montre de même qu'il passe par les milieux des trois côtés, les pieds des trois hauteurs et les milieux de [AH], [BH] et [CH].

**La règle du sinus.** Avec a = BC, b = AC et c = AB, la hauteur vaut AH = c sin B̂ = b sin Ĉ. Il en résulte a/sin Â = b/sin B̂ = c/sin Ĉ.

::: verifie À toi : une autre médiane
AB = 4, AC = 6, BC = 8 et I milieu de [BC]. Calcule AI.

---

16 + 36 = 2AI² + 32, donc AI² = 10 et AI = √10.
:::

::: retenir
Médiane : AB² + AC² = 2AI² + BC²/2 ; les trois hauteurs sont concourantes ; a/sin Â = b/sin B̂ = c/sin Ĉ.
:::

## 🗺️ Les lignes de niveau

Sur un plan, AB = 6. On cherche tous les points M tels que MA² + MB² = 50.
Quelle forme dessinent-ils ?

::: propriete
A et B sont distincts, I est le milieu de [AB] et k un réel. Une **ligne de niveau** est l'ensemble des points M où une expression vaut k.

- AM⃗ · AB⃗ = k : la droite perpendiculaire à (AB) au point H de (AB) tel que AH⃗ · AB⃗ = k.
- MA² − MB² = k : comme MA² − MB² = 2 IM⃗ · AB⃗, la perpendiculaire à (AB) au point H tel que IH⃗ · AB⃗ = k/2.
- MA⃗ · MB⃗ = k : comme MA⃗ · MB⃗ = IM² − AB²/4, on a IM² = k + AB²/4.
- MA² + MB² = k : comme MA² + MB² = 2IM² + AB²/2, on a IM² = k/2 − AB²/4.

Dans les deux derniers cas, si le nombre obtenu pour IM² est strictement positif, c'est un cercle de centre I ; s'il est nul, le point I ; s'il est strictement négatif, l'ensemble vide.
:::

::: figure Le cercle (C) réunit les points où MA² + MB² = 50 ; la droite (D), ceux où MA² − MB² = 24
<svg viewBox="0 0 340 250">
<title>Segment AB de longueur 6, cercle de centre I et de rayon 4, droite perpendiculaire à AB en H avec IH = 2</title>
<circle cx="170" cy="125" r="104" fill="none" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="40" y1="125" x2="310.4" y2="125" stroke="#94a3b8" stroke-width="1.3"/>
<line x1="222" y1="242.0" x2="222" y2="8.0" stroke="#b45309" stroke-width="2.2"/>
<polyline points="222.0,116.0 231.0,116.0 231.0,125.0" fill="none" stroke="#0f172a" stroke-width="1.3"/>
<line x1="92" y1="125" x2="248" y2="125" stroke="#0f172a" stroke-width="2.4"/>
<circle cx="92" cy="125" r="3.6" fill="#0f172a"/>
<text x="88" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="248" cy="125" r="3.6" fill="#0f172a"/>
<text x="252" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="170" cy="125" r="3.6" fill="#0f172a"/>
<text x="170" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<circle cx="222" cy="125" r="3.6" fill="#0f172a"/>
<text x="212" y="118" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<text x="84.2" y="44.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text>
<text x="237" y="15.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(D)</text>
</svg>
:::

On ramène chaque expression au milieu I.

::: exemple Un cercle et une droite, avec AB = 6

1. MA² + MB² = 50 : 2IM² + 18 = 50, donc IM² = 16 : cercle de centre I et de rayon 4.
2. MA² − MB² = 24 : 2 IM⃗ · AB⃗ = 24, donc IH⃗ · AB⃗ = 12.
3. IH⃗ est de même sens que AB⃗ et IH = 12/6 = 2 : la droite perpendiculaire à (AB) en H.

:::

**Rapport de distances.** Soit λ > 0 avec λ ≠ 1, G barycentre de (A, 1), (B, −λ) et G′ barycentre de (A, 1), (B, λ). On factorise : MA² − λ²MB² = (MA⃗ − λMB⃗) · (MA⃗ + λMB⃗) = (1 − λ)MG⃗ · (1 + λ)MG′⃗ = (1 − λ²) MG⃗ · MG′⃗.

Donc MA = λMB équivaut à MG⃗ · MG′⃗ = 0 : le cercle de diamètre [GG′]. Pour MA² − λ²MB² = k, on a MG⃗ · MG′⃗ = k/(1 − λ²), et on conclut comme pour MA⃗ · MB⃗ = k, avec le milieu de [GG′].

Rappel : le barycentre G de (A, α), (B, β), avec α + β ≠ 0, vérifie AG⃗ = (β/(α + β))AB⃗.

::: figure Pour AB = 6 et MA = 2MB, le cercle de diamètre [G′G], de centre W
<svg viewBox="0 0 340 250">
<title>Cercle de diamètre G′G : ses points M vérifient MA = 2 MB</title>
<circle cx="216" cy="125" r="88" fill="none" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="22.4" y1="125" x2="326" y2="125" stroke="#94a3b8" stroke-width="1.3"/>
<line x1="185.9" y1="42.3" x2="40" y2="125" stroke="#1d4ed8" stroke-width="1.8"/>
<line x1="185.9" y1="42.3" x2="172" y2="125" stroke="#b45309" stroke-width="1.8"/>
<circle cx="40" cy="125" r="3.6" fill="#0f172a"/>
<text x="40" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="172" cy="125" r="3.6" fill="#0f172a"/>
<text x="172" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="128" cy="125" r="3.6" fill="#0f172a"/>
<text x="117" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G′</text>
<circle cx="304" cy="125" r="3.6" fill="#0f172a"/>
<text x="315" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="216" cy="125" r="3.6" fill="#0f172a"/>
<text x="216" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">W</text>
<circle cx="185.9" cy="42.3" r="3.6" fill="#0f172a"/>
<text x="185.9" y="33.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
</svg>
:::

::: exemple MA = 2MB avec AB = 6

1. G barycentre de (A, 1), (B, −2) : AG⃗ = 2AB⃗, donc AG = 12.
2. G′ barycentre de (A, 1), (B, 2) : AG′⃗ = (2/3)AB⃗, donc AG′ = 4.
3. Les points M forment le cercle de diamètre [G′G] : centre à 8 de A, rayon 4.

:::

::: piege
**Erreur : lire le rayon dans IM².** De IM² = 16, on ne tire pas un rayon 16, mais 4. Et avant de prendre la racine, on regarde le signe : avec IM² négatif, il n'y a aucun point.
:::

::: verifie À toi : un produit négatif
AB = 8. Quel est l'ensemble des points M tels que MA⃗ · MB⃗ = −12 ?

---

IM² = −12 + 64/4 = 4 : le cercle de centre I et de rayon 2.
:::

::: retenir
AM⃗ · AB⃗ et MA² − MB² donnent des droites perpendiculaires à (AB) ; MA⃗ · MB⃗ et MA² + MB² donnent un cercle de centre I, le point I ou le vide.
:::
