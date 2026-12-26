# 🧭 Produit scalaire dans l'espace — angles droits et distances en trois dimensions

> 💡 «Un mât est vertical, un câble est tendu, un capteur surplombe un toit : un seul nombre dit s'il y a un angle droit et à quelle distance on se trouve.»

Ce chapitre étend le produit scalaire du plan à l'espace, puis l'utilise pour étudier droites, plans et distances. Les vecteurs, les repères et les équations de droites et de plans des deux chapitres précédents sont supposés connus. Huit notions, chacune vérifiée sur place.

## ⚡ Le produit scalaire dans l'espace

Un poteau, un câble, une poutre : dans un hangar, deux directions qui partent d'un même point ne sont pas couchées sur une feuille.
Peut-on encore leur associer un produit scalaire ?

::: definition
u⃗ et v⃗ sont deux vecteurs de l'espace ; A, B, C sont des points tels que AB⃗ = u⃗ et AC⃗ = v⃗.
Si u⃗ = 0⃗ ou v⃗ = 0⃗, alors u⃗.v⃗ = 0. Sinon u⃗.v⃗ = AB⃗.AC⃗, calculé **dans un plan contenant A, B et C**, comme en géométrie plane.
:::

Trois points sont toujours dans un même plan. Les trois écritures du plan restent donc valables, pour A ≠ B et A ≠ C :

::: propriete
AB⃗.AC⃗ = AB × AC × cos BAC^.
Si H est le projeté orthogonal de C sur (AB) : AB⃗.AC⃗ = AB × AH si AB⃗ et AH⃗ sont de même sens, −AB × AH s'ils sont de sens contraires (0 si H = A).
:::

::: figure Le projeté de G sur (AB) est B : la diagonale [AG] (pointillés, à l'intérieur) a la même projection que [AB]
<svg viewBox="0 0 352 178"><title>Pavé droit : la diagonale AG et son projeté orthogonal B sur la droite AB</title><line x1="40.0" y1="150.0" x2="280.0" y2="150.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="150.0" x2="87.3" y2="113.1" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="40.0" y1="150.0" x2="40.0" y2="60.0" stroke="#0f172a" stroke-width="1.6"/><line x1="280.0" y1="150.0" x2="327.3" y2="113.1" stroke="#0f172a" stroke-width="1.6"/><line x1="280.0" y1="150.0" x2="280.0" y2="60.0" stroke="#0f172a" stroke-width="1.6"/><line x1="327.3" y1="113.1" x2="87.3" y2="113.1" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="327.3" y1="113.1" x2="327.3" y2="23.1" stroke="#0f172a" stroke-width="1.6"/><line x1="87.3" y1="113.1" x2="87.3" y2="23.1" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="40.0" y1="60.0" x2="280.0" y2="60.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="60.0" x2="87.3" y2="23.1" stroke="#0f172a" stroke-width="1.6"/><line x1="280.0" y1="60.0" x2="327.3" y2="23.1" stroke="#0f172a" stroke-width="1.6"/><line x1="327.3" y1="23.1" x2="87.3" y2="23.1" stroke="#0f172a" stroke-width="1.6"/><line x1="280.0" y1="150.0" x2="327.3" y2="23.1" stroke="#0f6e56" stroke-width="2.2"/><line x1="40.0" y1="150.0" x2="271.0" y2="150.0" stroke="#0f172a" stroke-width="2.6"/><path d="M280.0 150.0 L269.0 154.5 L269.0 145.5 z" fill="#0f172a"/><line x1="40.0" y1="150.0" x2="319.0" y2="26.7" stroke="#b45309" stroke-width="2.4" stroke-dasharray="5 4"/><path d="M327.3 23.1 L319.0 31.6 L315.4 23.4 z" fill="#b45309"/><polyline points="262.0,150.0 267.7,134.8 285.7,134.8" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="40.0" cy="150.0" r="3.2" fill="#0f172a"/><circle cx="280.0" cy="150.0" r="3.2" fill="#0f172a"/><circle cx="327.3" cy="113.1" r="3.2" fill="#0f172a"/><circle cx="87.3" cy="113.1" r="3.2" fill="#0f172a"/><circle cx="40.0" cy="60.0" r="3.2" fill="#0f172a"/><circle cx="280.0" cy="60.0" r="3.2" fill="#0f172a"/><circle cx="327.3" cy="23.1" r="3.2" fill="#0f172a"/><circle cx="87.3" cy="23.1" r="3.2" fill="#0f172a"/><text x="30.0" y="165.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="286.0" y="167.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="341.3" y="119.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="78.3" y="108.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="28.0" y="62.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="292.0" y="77.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="337.3" y="17.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><text x="81.3" y="14.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text></svg>
:::

::: exemple La grande diagonale d'un local
ABCDEFGH est un pavé droit avec AB = 8, AD = 4 et AE = 3.

1. (AB) est perpendiculaire au plan (BCG), qui contient (BG) : B est le projeté orthogonal de G sur (AB).
2. Donc AB⃗.AG⃗ = AB⃗.AB⃗ = 8 × 8 = 64. Les dimensions 4 et 3 n'interviennent pas.
3. CD⃗ = −AB⃗, donc CD⃗.AG⃗ = −64.

:::

::: piege
**Erreur : oublier le cosinus et écrire AB⃗.AG⃗ = AB × AG.** Elle tente parce que les deux longueurs se calculent. Ce produit n'est juste que pour deux vecteurs de même sens : ici il faut AB × AH, avec H = B.
:::

::: verifie À toi : une diagonale de face
Dans le même pavé, calculer AD⃗.AH⃗.

---

(AD) est perpendiculaire à (DH) : D est le projeté orthogonal de H sur (AD). Donc AD⃗.AH⃗ = 4 × 4 = 16.
:::

::: retenir
Trois points sont coplanaires : le produit scalaire de l'espace se calcule comme dans le plan, par le cosinus ou par le projeté.
:::

## 🧮 Règles de calcul

Un tétraèdre en tubes a ses six arêtes de 4 m. Un renfort part de A et arrive au milieu I de [CD].
Comment obtenir sa longueur sans dessiner le triangle qui le contient ?

::: propriete
Les propriétés du plan sont admises dans l'espace. Pour tous vecteurs u⃗, v⃗, w⃗ et tout réel α :
u⃗.v⃗ = v⃗.u⃗ ; u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗ ; (αu⃗).v⃗ = α(u⃗.v⃗) ;
u⃗² = u⃗.u⃗ = ‖u⃗‖², donc ‖u⃗‖ = √(u⃗²) ;
(u⃗ ± v⃗)² = u⃗² ± 2u⃗.v⃗ + v⃗² et (u⃗ + v⃗).(u⃗ − v⃗) = u⃗² − v⃗².
:::

::: methode
Pour un produit entre deux segments quelconques, décomposer chaque vecteur, par la relation de Chasles, sur des arêtes de même origine dont on connaît les longueurs et les angles.
:::

::: exemple Le renfort du tétraèdre
ABCD est régulier : chaque face est un triangle équilatéral de côté 4.

1. Deux arêtes issues de A font un angle de π/3 : AB⃗.AC⃗ = 4 × 4 × 1/2 = 8, de même pour les autres paires.
2. AI⃗ = (1/2)(AC⃗ + AD⃗), donc AB⃗.AI⃗ = (1/2)(8 + 8) = 8.
3. AI² = (1/4)(16 + 16 + 2 × 8) = 12, donc AI = 2√3.

:::

::: piege
**Erreur : écrire (u⃗ + v⃗)² = u⃗² + v⃗².** Elle tente parce qu'on additionne deux vecteurs. Sans le double produit 2u⃗.v⃗, on trouverait ici AI² = 8 au lieu de 12.
:::

::: verifie À toi : une norme
‖u⃗‖ = 2, ‖v⃗‖ = 3 et u⃗.v⃗ = −1. Calculer ‖u⃗ + v⃗‖.

---

(u⃗ + v⃗)² = 4 − 2 + 9 = 11, donc ‖u⃗ + v⃗‖ = √11.
:::

::: retenir
On développe comme avec des réels ; la norme est la racine du carré scalaire.
:::

## 📐 Orthogonalité et perpendicularité

Un poteau doit être vertical. Le maçon vérifie son équerre contre une seule ligne tracée au sol.
Cela suffit-il ?

::: definition
u⃗ et v⃗ sont **orthogonaux** (u⃗ ⊥ v⃗) si l'un est nul, ou si leurs directions sont orthogonales.
Deux droites sont **orthogonales** lorsque leurs parallèles menées par un même point sont perpendiculaires.
Une droite est **perpendiculaire à un plan** lorsqu'elle est orthogonale à toute droite de ce plan.
Deux plans sont **perpendiculaires** lorsque l'un contient une droite perpendiculaire à l'autre.
:::

::: propriete
u⃗ ⊥ v⃗ si et seulement si u⃗.v⃗ = 0.
Une droite est perpendiculaire à un plan si et seulement si elle est orthogonale à **deux droites sécantes** de ce plan.
:::

::: figure (AI) et (BI) sont perpendiculaires à (CD) en I : (CD) est perpendiculaire au plan coloré (ABI)
<svg viewBox="0 0 300 250"><title>Tétraèdre régulier ABCD : I milieu de CD, le plan ABI est coloré</title><polygon points="161.7,18.9 40.0,190.0 222.5,188.1" fill="#b45309" fill-opacity="0.12" stroke="none"/><line x1="161.7" y1="18.9" x2="40.0" y2="190.0" stroke="#0f172a" stroke-width="1.6"/><line x1="161.7" y1="18.9" x2="185.2" y2="220.1" stroke="#0f172a" stroke-width="1.6"/><line x1="161.7" y1="18.9" x2="259.8" y2="156.1" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="190.0" x2="185.2" y2="220.1" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="190.0" x2="259.8" y2="156.1" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="185.2" y1="220.1" x2="259.8" y2="156.1" stroke="#0f172a" stroke-width="1.6"/><line x1="161.7" y1="18.9" x2="222.5" y2="188.1" stroke="#b45309" stroke-width="2.2"/><line x1="40.0" y1="190.0" x2="222.5" y2="188.1" stroke="#b45309" stroke-width="2.2" stroke-dasharray="5 4"/><line x1="161.7" y1="18.9" x2="40.0" y2="190.0" stroke="#0f6e56" stroke-width="2.4"/><line x1="185.2" y1="220.1" x2="259.8" y2="156.1" stroke="#0f6e56" stroke-width="2.4"/><polyline points="229.0,182.5 222.9,165.4 216.4,171.0" fill="none" stroke="#0f172a" stroke-width="1.3"/><polyline points="229.0,182.5 210.6,182.7 204.1,188.3" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="161.7" cy="18.9" r="3.2" fill="#0f172a"/><circle cx="40.0" cy="190.0" r="3.2" fill="#0f172a"/><circle cx="185.2" cy="220.1" r="3.2" fill="#0f172a"/><circle cx="259.8" cy="156.1" r="3.2" fill="#0f172a"/><circle cx="222.5" cy="188.1" r="3.2" fill="#0f172a"/><text x="161.7" y="9.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="28.0" y="194.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="183.2" y="239.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="272.8" y="159.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="235.5" y="199.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text></svg>
:::

::: exemple Deux arêtes opposées
ABCD est le tétraèdre régulier précédent et I le milieu de [CD].

1. Les triangles ACD et BCD sont équilatéraux : (CD) est perpendiculaire à (AI) et à (BI).
2. (AI) et (BI) sont sécantes en I, donc (CD) est perpendiculaire au plan (ABI).
3. (AB) est dans ce plan : (AB) et (CD) sont orthogonales. Le calcul le confirme : AB⃗.CD⃗ = AB⃗.(AD⃗ − AC⃗) = 8 − 8 = 0.
4. Le plan (BCD) contient (CD), perpendiculaire à (ABI) : les plans (BCD) et (ABI) sont perpendiculaires.

:::

::: piege
**Erreur : conclure qu'une droite est perpendiculaire à un plan parce qu'elle est orthogonale à une seule de ses droites.** Elle tente parce qu'un angle droit se voit. Il en faut deux, et sécantes : le maçon doit tracer au sol deux lignes qui se coupent et vérifier son équerre contre chacune.
:::

::: verifie À toi : deux faces d'un pavé
Dans un pavé droit ABCDEFGH, les plans (ABF) et (BCG) sont-ils perpendiculaires ?

---

(BC) est orthogonale à (AB) et à (BF), sécantes en B : (BC) est perpendiculaire à (ABF). Le plan (BCG) la contient, donc oui.
:::

::: retenir
Orthogonalité : produit scalaire nul. Droite perpendiculaire à un plan : deux droites sécantes du plan à tester.
:::

## 🗺️ Dans un repère orthonormé

Un drone enregistre les positions de trois balises par leurs coordonnées.
Le triangle qu'elles forment a-t-il un angle droit ?

::: definition
La base (i⃗, j⃗, k⃗) est **orthonormée** lorsque i⃗.j⃗ = i⃗.k⃗ = j⃗.k⃗ = 0 et i⃗² = j⃗² = k⃗² = 1. Le repère (O, i⃗, j⃗, k⃗) est alors orthonormé.
:::

::: propriete
Dans une base orthonormée, pour u⃗(x, y, z) et v⃗(x′, y′, z′) :
u⃗.v⃗ = xx′ + yy′ + zz′ et ‖u⃗‖ = √(x² + y² + z²).
Dans un repère orthonormé : AB = √((x_B − x_A)² + (y_B − y_A)² + (z_B − z_A)²).
Pour deux vecteurs non nuls : cos (u⃗, v⃗)^ = u⃗.v⃗/(‖u⃗‖ × ‖v⃗‖).
Dans toute la suite du chapitre, le repère (O, i⃗, j⃗, k⃗) est orthonormé.
:::

::: exemple Les trois balises
A(2, 1, 0), B(4, 3, 1) et C(0, 2, 2).

1. AB⃗(2, 2, 1) et AC⃗(−2, 1, 2) : arrivée moins départ.
2. AB⃗.AC⃗ = −4 + 2 + 2 = 0 : le triangle ABC est rectangle en A.
3. AB = √(4 + 4 + 1) = 3 et AC = 3 : il est de plus isocèle.
4. Autre calcul : pour u⃗(1, 1, 0) et v⃗(0, 1, 1), cos (u⃗, v⃗)^ = 1/(√2 × √2) = 1/2, l'angle vaut π/3.

:::

::: piege
**Erreur : s'arrêter à la somme des carrés pour une longueur.** Elle tente parce que le calcul semble fini. La somme 4 + 4 + 1 = 9 est AB² ; la longueur est AB = 3.
:::

::: verifie À toi : deux directions
u⃗(4, 0, −3) et v⃗(3, 5, 4). Calculer u⃗.v⃗ et ‖u⃗‖.

---

u⃗.v⃗ = 12 + 0 − 12 = 0 et ‖u⃗‖ = √(16 + 9) = 5.
:::

::: retenir
Repère orthonormé : u⃗.v⃗ = xx′ + yy′ + zz′, et tout en découle : normes, distances, angles droits.
:::

## 🧱 Vecteur normal à un plan

Un panneau solaire est fixé en A, perpendiculairement à son support de direction n⃗.
Quels points M de l'espace sont dans le plan du panneau ?

::: definition
Un vecteur **normal** à un plan P est un vecteur non nul orthogonal à tout vecteur de P.
:::

::: propriete
Le plan d'équation ax + by + cz + d = 0, avec (a, b, c) ≠ (0, 0, 0), a pour vecteur normal n⃗(a, b, c).
Le plan passant par A de vecteur normal n⃗ est l'ensemble des points M tels que AM⃗.n⃗ = 0.
Plus généralement, pour u⃗ ≠ 0⃗ et un réel k, les points M tels que u⃗.AM⃗ = k forment un plan de vecteur normal u⃗.
Pour A ≠ B, I milieu de [AB] : MA² − MB² = 2 AB⃗.IM⃗. L'ensemble MA² − MB² = k est donc un plan de vecteur normal AB⃗ ; pour k = 0, c'est le **plan médiateur** de [AB], ensemble des points équidistants de A et de B.
:::

::: figure n⃗ est orthogonal à AM⃗ pour tout point M du plan P
<svg viewBox="0 0 330 190"><title>Plan P, point A, vecteur normal n et vecteur AM contenu dans le plan</title><polygon points="30.0,180.0 240.0,180.0 299.1,133.8 89.1,133.8" fill="#0f6e56" fill-opacity="0.12" stroke="none"/><line x1="30.0" y1="180.0" x2="240.0" y2="180.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.0" y1="180.0" x2="299.1" y2="133.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="299.1" y1="133.8" x2="89.1" y2="133.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="89.1" y1="133.8" x2="30.0" y2="180.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="128.6" y1="161.5" x2="128.6" y2="74.5" stroke="#b45309" stroke-width="2.4"/><path d="M128.6 65.5 L133.1 76.5 L124.1 76.5 z" fill="#b45309"/><line x1="128.6" y1="161.5" x2="221.5" y2="153.1" stroke="#0f172a" stroke-width="2.4"/><path d="M230.5 152.3 L219.9 157.8 L219.1 148.8 z" fill="#0f172a"/><polyline points="144.7,160.1 144.7,145.1 128.6,146.5" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="128.6" cy="161.5" r="3.2" fill="#0f172a"/><circle cx="230.5" cy="152.3" r="3.2" fill="#0f172a"/><text x="118.6" y="175.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="243.5" y="155.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="143.6" y="77.5" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text><path d="M137.6 63.5 H148.6 M145.6 60.5 L149.6 63.5 L145.6 66.5" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="229.1" y="174.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

::: exemple Le panneau, puis un ensemble de points

1. Plan passant par A(1, 2, 3) de vecteur normal n⃗(2, −1, 2) : 2(x − 1) − (y − 2) + 2(z − 3) = 0, soit 2x − y + 2z − 6 = 0.
2. A(1, 0, 2) et B(3, 4, 0) : AB⃗(2, 4, −2) et I(2, 2, 1).
3. MA² − MB² = 4 s'écrit 2 AB⃗.IM⃗ = 4, soit 4(x − 2) + 8(y − 2) − 4(z − 1) = 4, donc x + 2y − z − 6 = 0.

:::

::: piege
**Erreur : prendre n⃗(a, b, c) pour un vecteur du plan.** Elle tente parce que a, b, c se lisent dans l'équation du plan. Ce vecteur est au contraire perpendiculaire au plan.
:::

::: verifie À toi : une équation
Donner une équation du plan passant par B(0, 1, −2) de vecteur normal n⃗(1, 1, 3).

---

1 × x + 1 × (y − 1) + 3 × (z + 2) = 0, soit x + y + 3z + 5 = 0.
:::

::: retenir
ax + by + cz + d = 0 : n⃗(a, b, c) est normal. AM⃗.n⃗ = 0 donne le plan par A.
:::

## 🔀 Positions relatives avec les vecteurs normaux

Une gaine suit une droite D ; une cloison est un plan P.
La gaine traverse-t-elle la cloison à angle droit, ou la longe-t-elle ?

::: propriete
n⃗ normal à P, n′⃗ normal à P′, u⃗ vecteur directeur de D :
- D ⊥ P si et seulement si n⃗ et u⃗ sont colinéaires ;
- D // P si et seulement si n⃗.u⃗ = 0 (D peut alors être contenue dans P) ;
- P ⊥ P′ si et seulement si n⃗.n′⃗ = 0 ;
- P // P′ si et seulement si n⃗ et n′⃗ sont colinéaires (les plans peuvent être confondus).
:::

::: exemple La gaine et la cloison
P : x + 2y − 2z + 5 = 0, donc n⃗(1, 2, −2).

1. D, passant par B(1, 0, 0) et dirigée par u⃗(2, 1, 2) : n⃗.u⃗ = 2 + 2 − 4 = 0, donc D // P. B ne vérifie pas l'équation (1 + 5 ≠ 0) : D est strictement parallèle à P.
2. D′ dirigée par u′⃗(−3, −6, 6) = −3n⃗ : D′ ⊥ P.
3. Q : 2x + y + 2z − 1 = 0, de normale n′⃗(2, 1, 2) : n⃗.n′⃗ = 0, donc Q ⊥ P.

:::

::: methode
Plan perpendiculaire à deux plans sécants P et Q : chercher n⃗(a, b, c) non nul, orthogonal à un vecteur normal à P et à un vecteur normal à Q, puis écrire le plan avec le point imposé.
:::

::: exemple Une cloison perpendiculaire à deux autres
P : x + y + z − 1 = 0, Q : x + 2y + 4z − 3 = 0 et A(1, 0, 1). On cherche le plan R passant par A et perpendiculaire à P et à Q.

1. n⃗(a, b, c) vérifie a + b + c = 0 et a + 2b + 4c = 0.
2. Par soustraction, b + 3c = 0 : b = −3c, puis a = 2c.
3. Pour c = 1, n⃗(2, −3, 1), et R : 2(x − 1) − 3y + (z − 1) = 0, soit 2x − 3y + z − 3 = 0.

:::

::: piege
**Erreur : échanger les deux critères droite–plan.** Elle tente parce que « produit nul » évoque l'angle droit. Ici n⃗ est déjà à angle droit avec P : n⃗.u⃗ = 0 signifie que D est **parallèle** à P.
:::

::: verifie À toi : deux plans
P : x − y + 4z = 0 et P′ : −2x + 2y − 8z − 1 = 0. Quelle est leur position ?

---

n′⃗ = −2n⃗ : parallèles. Les points de P donnent −1 ≠ 0 dans l'équation de P′ : ils sont strictement parallèles.
:::

::: retenir
Droite–plan : colinéarité pour ⊥, produit nul pour //. Plan–plan : produit nul pour ⊥, colinéarité pour //.
:::

## 📏 Distance d'un point à un plan

Une caméra est placée en A au-dessus d'un toit plan P.
Quelle est la longueur du plus court bras qui la relie au toit ?

::: definition
La **distance de A au plan P**, notée d(A, P), est AH, où H est le projeté orthogonal de A sur P : H est dans P et (AH) est perpendiculaire à P.
:::

::: figure La perpendiculaire [AH] est plus courte que toute oblique [AM]
<svg viewBox="0 0 330 200"><title>La perpendiculaire AH au plan P est plus courte que l’oblique AM</title><polygon points="30.0,190.0 240.0,190.0 299.1,143.8 89.1,143.8" fill="#0f6e56" fill-opacity="0.12" stroke="none"/><line x1="30.0" y1="190.0" x2="240.0" y2="190.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.0" y1="190.0" x2="299.1" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="299.1" y1="143.8" x2="89.1" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="89.1" y1="143.8" x2="30.0" y2="190.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="134.6" y1="58.9" x2="134.6" y2="166.9" stroke="#b45309" stroke-width="2.6"/><line x1="134.6" y1="58.9" x2="227.6" y2="171.5" stroke="#0f172a" stroke-width="1.6"/><line x1="134.6" y1="166.9" x2="227.6" y2="171.5" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><polyline points="147.1,167.5 147.1,154.0 134.6,153.4" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="134.6" cy="58.9" r="3.2" fill="#0f172a"/><circle cx="134.6" cy="166.9" r="3.2" fill="#0f172a"/><circle cx="227.6" cy="171.5" r="3.2" fill="#0f172a"/><text x="134.6" y="49.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="123.6" y="178.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="240.6" y="177.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="55.1" y="184.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

Pour tout point M de P autre que H, le triangle AHM est rectangle en H : AM > AH.

::: propriete
P : ax + by + cz + d = 0 avec (a, b, c) ≠ (0, 0, 0), et A(x₀, y₀, z₀) :
d(A, P) = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²).
Origine : AH⃗ = αn⃗, et H est dans P, d'où α = −(ax₀ + by₀ + cz₀ + d)/(a² + b² + c²), puis AH = |α| × ‖n⃗‖.
Le **symétrique** de A par rapport à P est le point A′ tel que H soit le milieu de [AA′].
:::

::: exemple La caméra et son point de fixation
P : 2x − 2y + z + 5 = 0 et A(5, 1, 2).

1. 2 × 5 − 2 × 1 + 2 + 5 = 15 et ‖n⃗‖ = √(4 + 4 + 1) = 3 : d(A, P) = 15/3 = 5.
2. α = −15/9 = −5/3, et AH⃗ = αn⃗.
3. H = (5 − 10/3, 1 + 10/3, 2 − 5/3) = (5/3, 13/3, 1/3).

:::

::: piege
**Erreur : diviser par a² + b² + c² sans prendre la racine.** Elle tente parce que ce nombre apparaît dans α. Il donnerait ici 15/9 au lieu de 5.
:::

::: verifie À toi : de l'autre côté
Calculer d(A, P) pour A(0, 3, −1) et P : x + 2y + 2z − 10 = 0.

---

Le numérateur vaut |0 + 6 − 2 − 10| = 6, le dénominateur 3 : d(A, P) = 2. La valeur absolue efface le signe.
:::

::: retenir
d(A, P) : valeur absolue de l'équation au point, divisée par la norme du vecteur normal.
:::

## 🎯 Distance d'un point à une droite

Un hauban doit relier un point A à un rail droit D par le plus court chemin.
La formule précédente ne concerne que les plans : comment se ramener à un plan ?

::: methode
1. Écrire le plan Q passant par A et perpendiculaire à D : un vecteur directeur de D est normal à Q.
2. Chercher le point H commun à D et Q.
3. Calculer d(A, D) = AH.

Autre voie, si D est l'intersection de deux plans **perpendiculaires** P et P′ : d(A, D)² = d(A, P)² + d(A, P′)².
:::

::: figure Le plan Q contient A et coupe la droite D à angle droit en H
<svg viewBox="0 0 330 185"><title>Le plan Q passant par A et perpendiculaire à la droite D la coupe en H</title><polygon points="165.0,160.0 212.3,123.1 212.3,3.1 165.0,40.0" fill="#0f6e56" fill-opacity="0.12" stroke="none"/><line x1="165.0" y1="160.0" x2="212.3" y2="123.1" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.3" y1="123.1" x2="212.3" y2="3.1" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.3" y1="3.1" x2="165.0" y2="40.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="165.0" y1="40.0" x2="165.0" y2="160.0" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.6" y1="99.5" x2="165.2" y2="99.5" stroke="#0f172a" stroke-width="2.2"/><line x1="165.2" y1="99.5" x2="188.6" y2="99.5" stroke="#64748b" stroke-width="1.8" stroke-dasharray="5 4"/><line x1="188.6" y1="99.5" x2="308.6" y2="99.5" stroke="#0f172a" stroke-width="2.2"/><line x1="174.5" y1="53.6" x2="188.6" y2="99.5" stroke="#b45309" stroke-width="2.6"/><polyline points="202.1,99.5 199.3,90.3 185.8,90.3" fill="none" stroke="#0f172a" stroke-width="1.3"/><circle cx="174.5" cy="53.6" r="3.2" fill="#0f172a"/><circle cx="188.6" cy="99.5" r="3.2" fill="#0f172a"/><text x="187.5" y="58.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="191.6" y="116.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="304.6" y="91.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="201.0" y="34.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text></svg>
:::

::: exemple Le hauban, puis deux cloisons
D : x = 1 + 2α ; y = −1 + α ; z = 2 − 2α (α réel), et A(6, 3, 0).

1. Q : 2(x − 6) + (y − 3) − 2(z − 0) = 0, soit 2x + y − 2z − 15 = 0.
2. On reporte D dans Q : 9α − 18 = 0, donc α = 2 et H(5, 1, −2).
3. AH⃗(−1, −2, −2), donc d(A, D) = √9 = 3.
4. Si A est à 2 m d'une cloison et à √5 m d'une autre, perpendiculaire à la première, il est à √(4 + 5) = 3 m de leur arête.

:::

::: piege
**Erreur : additionner les deux distances aux plans.** Elle tente parce qu'on imagine un trajet le long des cloisons. Les deux distances sont les côtés d'un rectangle : d(A, D) en est la diagonale.
:::

::: verifie À toi : distance à un axe
Calculer la distance de A(2, 3, 6) à l'axe (O, i⃗).

---

Le plan perpendiculaire à l'axe passant par A est x = 2 : H(2, 0, 0). AH = √(9 + 36) = 3√5.
:::

::: retenir
Droite : plan perpendiculaire par A, puis le point H. Deux plans perpendiculaires : Pythagore.
:::

> 🏆 Tu sais prouver un angle droit, placer un plan et mesurer une distance dans l'espace. Prochaine étape : le produit vectoriel.
