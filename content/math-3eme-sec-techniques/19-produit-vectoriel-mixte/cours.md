# ✖️ Produit vectoriel et produit mixte — orienter, puis mesurer aires et volumes

> 💡 «Une clé qui serre ou desserre selon le sens : dans l'espace, le sens se calcule.»

Serrer un boulon, dresser un support perpendiculaire à une tôle, calculer la capacité d'une trémie oblique : il faut un vecteur perpendiculaire à deux autres, et un nombre qui donne un volume. Les vecteurs, le déterminant, les équations de plans et le produit scalaire des trois chapitres précédents sont supposés connus. Huit notions, chacune vérifiée sur place.

## 🧭 Orienter l'espace

Deux ateliers décrivent le même robot avec les mêmes axes verticaux et « vers l'avant », mais l'un compte le troisième axe vers la droite, l'autre vers la gauche.
Comment distinguer sans ambiguïté ces deux repères ?

::: definition
**Règle de l'observateur** : on imagine un observateur les pieds en O, le corps dans le sens de k⃗, regardant i⃗.
Le repère (O, i⃗, j⃗, k⃗) est **direct** s'il voit j⃗ à sa gauche, **indirect** s'il le voit à sa droite. On dit de même que la base (i⃗, j⃗, k⃗) est directe ou indirecte.
L'espace ℰ est **orienté** lorsqu'il est muni d'un repère direct.
:::

::: figure À gauche un repère direct ; à droite un repère indirect, où j⃗ est passé de l'autre côté ; i⃗ vient vers toi
<svg viewBox="0 0 340 176"><title>Deux repères : à gauche le repère direct, à droite le repère indirect, où le vecteur j est de l'autre côté</title><line x1="65" y1="108" x2="34.9" y2="130.9" stroke="#0f6e56" stroke-width="2.4"/><path d="M28.5 135.8 L34.6 125.5 L40 132.7 z" fill="#0f6e56"/><line x1="65" y1="108" x2="119" y2="108" stroke="#b45309" stroke-width="2.4"/><path d="M127 108 L116 112.5 L116 103.5 z" fill="#b45309"/><line x1="65" y1="108" x2="65" y2="38.5" stroke="#0f172a" stroke-width="2.4"/><path d="M65 30.5 L69.5 41.5 L60.5 41.5 z" fill="#0f172a"/><circle cx="65" cy="108" r="3.2" fill="#0f172a"/><text x="17.5" y="143.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><path d="M11.5 129.8 H22.5 M19.5 126.8 L23.5 129.8 L19.5 132.8" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="137" y="113" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><path d="M131 99 H142 M139 96 L143 99 L139 102" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="78" y="40.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">k</text><path d="M72 26.5 H83 M80 23.5 L84 26.5 L80 29.5" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="54" y="105" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="65" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">direct</text><line x1="285" y1="108" x2="254.9" y2="130.9" stroke="#0f6e56" stroke-width="2.4"/><path d="M248.5 135.8 L254.6 125.5 L260 132.7 z" fill="#0f6e56"/><line x1="285" y1="108" x2="231" y2="108" stroke="#b45309" stroke-width="2.4"/><path d="M223 108 L234 103.5 L234 112.5 z" fill="#b45309"/><line x1="285" y1="108" x2="285" y2="38.5" stroke="#0f172a" stroke-width="2.4"/><path d="M285 30.5 L289.5 41.5 L280.5 41.5 z" fill="#0f172a"/><circle cx="285" cy="108" r="3.2" fill="#0f172a"/><text x="237.5" y="143.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><path d="M231.5 129.8 H242.5 M239.5 126.8 L243.5 129.8 L239.5 132.8" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="213" y="113" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><path d="M207 99 H218 M215 96 L219 99 L215 102" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="298" y="40.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">k</text><path d="M292 26.5 H303 M300 23.5 L304 26.5 L300 29.5" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="296" y="105" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="285" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">indirect</text></svg>
:::

::: propriete
Échanger deux vecteurs d'une base renverse son orientation. Remplacer un vecteur par son opposé la renverse aussi.
Deux renversements de suite rétablissent l'orientation de départ.
:::

::: exemple Lire une base sans observateur
(i⃗, j⃗, k⃗) est directe. Que dire de (j⃗, i⃗, −k⃗) ?

1. On échange i⃗ et j⃗ : (j⃗, i⃗, k⃗) est indirecte.
2. On remplace k⃗ par −k⃗ : second renversement.
3. (j⃗, i⃗, −k⃗) est directe.

:::

::: piege
**Erreur : croire qu'une base change seulement de nom quand on permute ses vecteurs.** Elle tente parce que l'ensemble des trois vecteurs est le même. L'ordre compte : (j⃗, i⃗, k⃗) est indirecte.
:::

::: verifie À toi : compter les renversements
(i⃗, j⃗, k⃗) est directe. Quelle est l'orientation de (k⃗, −i⃗, j⃗) ?

---

De (i⃗, j⃗, k⃗) à (k⃗, i⃗, j⃗) il faut deux échanges, puis on change le signe de i⃗ : trois renversements, la base est indirecte.
:::

::: retenir
Un échange ou un signe changé : l'orientation s'inverse.
:::

## 🔧 Définir le produit vectoriel

Un mécanicien tire sur une clé : la force F⃗ s'applique en A, au bout du manche [OA]. Le boulon placé en O tourne autour d'un axe perpendiculaire à OA⃗ et à F⃗.
Quel vecteur décrit à la fois cet axe, le sens de rotation et l'intensité de l'effort ?

::: definition
Dans l'espace orienté, soit u⃗ = AB⃗ et v⃗ = AC⃗. Le **produit vectoriel** u⃗ ∧ v⃗ est le vecteur défini par :
si u⃗ et v⃗ sont colinéaires, u⃗ ∧ v⃗ = 0⃗ ;
sinon, u⃗ ∧ v⃗ est l'unique vecteur orthogonal à u⃗ et à v⃗, tel que (u⃗, v⃗, u⃗ ∧ v⃗) soit une base directe et que ‖u⃗ ∧ v⃗‖ = ‖u⃗‖ × ‖v⃗‖ × sin BAC^.
:::

::: figure u⃗ ∧ v⃗ est perpendiculaire au plan de u⃗ et v⃗, du côté qui rend la base directe
<svg viewBox="0 0 230 190"><title>Le produit vectoriel de u et v est perpendiculaire au plan du parallélogramme construit sur u et v</title><path d="M70 135 L25.7 168.7 L149.7 168.7 L194 135 Z" fill="#0f6e56" fill-opacity="0.16" stroke="none"/><line x1="25.7" y1="168.7" x2="149.7" y2="168.7" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="194" y1="135" x2="149.7" y2="168.7" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="70" y1="135" x2="32.1" y2="163.9" stroke="#0f6e56" stroke-width="2.4"/><path d="M25.7 168.7 L31.8 158.5 L37.2 165.6 z" fill="#0f6e56"/><line x1="70" y1="135" x2="186" y2="135" stroke="#0f6e56" stroke-width="2.4"/><path d="M194 135 L183 139.5 L183 130.5 z" fill="#0f6e56"/><line x1="70" y1="135" x2="70" y2="50" stroke="#b45309" stroke-width="2.4"/><path d="M70 42 L74.5 53 L65.5 53 z" fill="#b45309"/><line x1="64.3" y1="139.4" x2="64.3" y2="125.7" stroke="#0f172a" stroke-width="1.2"/><line x1="64.3" y1="125.7" x2="70" y2="121.4" stroke="#0f172a" stroke-width="1.2"/><line x1="83.6" y1="135" x2="83.6" y2="121.4" stroke="#0f172a" stroke-width="1.2"/><line x1="83.6" y1="121.4" x2="70" y2="121.4" stroke="#0f172a" stroke-width="1.2"/><circle cx="70" cy="135" r="3.2" fill="#0f172a"/><text x="55" y="131" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="13.7" y="178.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M7.7 164.7 H18.7 M15.7 161.7 L19.7 164.7 L15.7 167.7" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="205" y="141" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M199 127 H210 M207 124 L211 127 L207 130" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="86" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="99" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">∧</text><text x="112" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M81 40 H90 M87 37 L91 40 L87 43" fill="none" stroke="#b45309" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M107 40 H116 M113 37 L117 40 L113 43" fill="none" stroke="#b45309" stroke-width="1.4" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

::: propriete
u⃗ ∧ v⃗ = 0⃗ si et seulement si u⃗ et v⃗ sont colinéaires.
Si u⃗ et v⃗ sont orthogonaux et unitaires, (u⃗, v⃗, u⃗ ∧ v⃗) est une base orthonormée directe.
:::

Le **moment** en O d'une force F⃗ appliquée en A est le vecteur OA⃗ ∧ F⃗ ; sa norme s'exprime en N·m.

::: exemple Le moment sur la clé
OA = 0,25 m, F = 80 N et l'angle entre OA⃗ et F⃗ mesure 2π/3.

1. On utilise la norme : ‖OA⃗ ∧ F⃗‖ = OA × F × sin(2π/3).
2. sin(2π/3) = √3/2.
3. La norme vaut 0,25 × 80 × √3/2 = 10√3 N·m.
:::

::: exemple Deux arêtes d'un cube
ABCDEFGH est un cube d'arête 1, muni du repère orthonormé direct (A, AB⃗, AD⃗, AE⃗).

1. AB⃗ et AD⃗ sont orthogonaux et unitaires : AB⃗ ∧ AD⃗ a pour norme 1.
2. Il est orthogonal à la face ABCD, et (AB⃗, AD⃗, AE⃗) est directe.
3. Donc AB⃗ ∧ AD⃗ = AE⃗.

:::

::: piege
**Erreur : prendre cos à la place de sin, comme pour le produit scalaire.** Elle tente parce que les deux produits utilisent les mêmes longueurs. Le cosinus donne le produit scalaire, le sinus la norme du produit vectoriel : ici cos(2π/3) donnerait même un nombre négatif.
:::

::: verifie À toi : un autre couple d'arêtes
Dans le même cube, donner AE⃗ ∧ AB⃗.

---

AE⃗ et AB⃗ sont orthogonaux et unitaires : le résultat a pour norme 1 et pour direction (AD). La base (AE⃗, AB⃗, AD⃗) est directe, donc AE⃗ ∧ AB⃗ = AD⃗.
:::

::: retenir
u⃗ ∧ v⃗ : orthogonal aux deux, base directe, norme avec le sinus.
:::

## ➗ Calculer avec ∧

Un bureau d'études connaît w⃗ = u⃗ ∧ v⃗ et doit évaluer le moment d'efforts combinés comme 3u⃗ + v⃗ et u⃗ + 4v⃗.
Faut-il reprendre toute la géométrie ?

::: propriete
(Propriétés admises) Pour tous vecteurs et tout réel a :
u⃗ ∧ v⃗ = −(v⃗ ∧ u⃗) ; u⃗ ∧ (av⃗) = (au⃗) ∧ v⃗ = a(u⃗ ∧ v⃗) ;
u⃗ ∧ (v₁⃗ + v₂⃗) = u⃗ ∧ v₁⃗ + u⃗ ∧ v₂⃗ ; (u₁⃗ + u₂⃗) ∧ v⃗ = u₁⃗ ∧ v⃗ + u₂⃗ ∧ v⃗.
:::

::: exemple Développer
On pose w⃗ = u⃗ ∧ v⃗ et on calcule (3u⃗ + v⃗) ∧ (u⃗ + 4v⃗).

1. On développe en gardant l'ordre : 3u⃗ ∧ u⃗ + 12u⃗ ∧ v⃗ + v⃗ ∧ u⃗ + 4v⃗ ∧ v⃗.
2. u⃗ ∧ u⃗ = v⃗ ∧ v⃗ = 0⃗, et v⃗ ∧ u⃗ = −w⃗.
3. Le résultat est 12w⃗ − w⃗ = 11w⃗.

:::

::: piege
**Erreur : appliquer (a + b)(a − b) = a² − b².** Elle tente par habitude. L'ordre des facteurs compte : (u⃗ + v⃗) ∧ (u⃗ − v⃗) = −u⃗ ∧ v⃗ + v⃗ ∧ u⃗ = −2u⃗ ∧ v⃗, et non 0⃗.
:::

::: verifie À toi : deux facteurs
Exprimer (2u⃗ − v⃗) ∧ (2u⃗ + v⃗) en fonction de w⃗ = u⃗ ∧ v⃗.

---

2u⃗ ∧ v⃗ − 2v⃗ ∧ u⃗ = 2w⃗ + 2w⃗ = 4w⃗.
:::

::: retenir
On distribue comme avec des réels, mais on ne permute jamais deux facteurs sans changer le signe.
:::

## 🧮 Coordonnées du produit vectoriel

Une tôle porte deux bords de directions u⃗(2, 1, −1) et v⃗(1, 3, 2). Il faut percer perpendiculairement.
Comment obtenir la direction du foret sans résoudre de système ?

::: propriete
Dans une base orthonormée directe, pour u⃗(x, y, z) et v⃗(x′, y′, z′) :
$$ u⃗ ∧ v⃗ (yz′ − zy′ ; zx′ − xz′ ; xy′ − yx′) $$
:::

Dans toute la suite du chapitre, les coordonnées sont données dans un repère orthonormé **direct** (O, i⃗, j⃗, k⃗) : dans un repère orthonormé indirect, ces trois formules donneraient l'opposé de u⃗ ∧ v⃗.

::: methode
On écrit x, y, z, x, y sur une colonne et x′, y′, z′, x′, y′ à côté. On ignore la première ligne, puis on fait trois produits en croix successifs : lignes (y, z), (z, x), (x, y).
:::

::: exemple La direction du foret
u⃗(2, 1, −1) et v⃗(1, 3, 2).

1. Abscisse : 1 × 2 − (−1) × 3 = 5.
2. Ordonnée : (−1) × 1 − 2 × 2 = −5.
3. Cote : 2 × 3 − 1 × 1 = 5.
4. u⃗ ∧ v⃗(5, −5, 5). Contrôle : avec u⃗, 10 − 5 − 5 = 0 ; avec v⃗, 5 − 15 + 10 = 0.

:::

Le produit vectoriel n'est pas associatif : (i⃗ ∧ i⃗) ∧ j⃗ = 0⃗, alors que i⃗ ∧ (i⃗ ∧ j⃗) = i⃗ ∧ k⃗ = −j⃗.

::: piege
**Erreur : écrire la deuxième coordonnée xz′ − zx′.** Elle tente parce que les deux autres commencent par la lettre qui vient en premier. La bonne est zx′ − xz′ : on tourne y, z, x.
:::

::: verifie À toi : un calcul
Calculer u⃗ ∧ v⃗ pour u⃗(0, 2, 1) et v⃗(4, −1, 0).

---

(2 × 0 − 1 × (−1), 1 × 4 − 0 × 0, 0 × (−1) − 2 × 4) = (1, 4, −8).
:::

::: retenir
(yz′ − zy′ ; zx′ − xz′ ; xy′ − yx′), puis contrôle : le résultat est orthogonal à u⃗ et à v⃗.
:::

## 📐 Aires, alignement et distances

Une plaque triangulaire ABC doit être découpée. On connaît ses sommets, pas ses hauteurs.
Comment obtenir son aire ?

::: propriete
Soit ABDC le parallélogramme construit sur AB⃗ et AC⃗. Son aire est ‖AB⃗ ∧ AC⃗‖, et celle du triangle ABC en est la moitié.
A, B et C sont alignés si et seulement si AB⃗ ∧ AC⃗ = 0⃗.
:::

::: figure Base AB, hauteur h = AC × sin BAC^ : l'aire du parallélogramme est AB × h
<svg viewBox="0 0 290 175"><title>Parallélogramme ABDC de base AB et de hauteur h, partagé par la diagonale BC en deux triangles de même aire</title><path d="M30 150 L210 150 L90 46.1 Z" fill="#b45309" fill-opacity="0.16" stroke="none"/><line x1="30" y1="150" x2="210" y2="150" stroke="#0f172a" stroke-width="1.6"/><line x1="210" y1="150" x2="270" y2="46.1" stroke="#0f172a" stroke-width="1.6"/><line x1="270" y1="46.1" x2="90" y2="46.1" stroke="#0f172a" stroke-width="1.6"/><line x1="90" y1="46.1" x2="30" y2="150" stroke="#0f172a" stroke-width="1.6"/><line x1="210" y1="150" x2="90" y2="46.1" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="90" y1="46.1" x2="90" y2="150" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 4"/><line x1="90" y1="140" x2="100" y2="140" stroke="#0f172a" stroke-width="1.2"/><line x1="100" y1="140" x2="100" y2="150" stroke="#0f172a" stroke-width="1.2"/><circle cx="30" cy="150" r="3.2" fill="#0f172a"/><circle cx="210" cy="150" r="3.2" fill="#0f172a"/><circle cx="90" cy="46.1" r="3.2" fill="#0f172a"/><circle cx="270" cy="46.1" r="3.2" fill="#0f172a"/><circle cx="90" cy="150" r="3.2" fill="#0f172a"/><text x="20" y="164" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="216" y="166" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="82" y="39.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="280" y="42.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="90" y="167" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="103" y="110" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h</text></svg>
:::

::: exemple La plaque
A(0, 1, −1), B(2, 4, 5) et C(6, 3, −4), repère orthonormé direct.

1. AB⃗(2, 3, 6) et AC⃗(6, 2, −3).
2. AB⃗ ∧ AC⃗(−21, 42, −14), de norme 7 × √(9 + 36 + 4) = 49.
3. Aire du triangle ABC : 49/2.

:::

::: exemple Deux rails parallèles
D passe par A(1, 1, 0) et D′ par B(4, 1, 0), tous deux dirigés par u⃗(1, 2, 2). Quelle est leur distance d ?

1. Le parallélogramme construit sur AB⃗ et u⃗ a pour base ‖u⃗‖ et pour hauteur d.
2. AB⃗(3, 0, 0), donc AB⃗ ∧ u⃗ = (0, −6, 6), de norme 6√2.
3. ‖u⃗‖ = 3, donc d = 6√2/3 = 2√2.

:::

::: piege
**Erreur : donner ‖AB⃗ ∧ AC⃗‖ pour l'aire du triangle.** Elle tente parce que c'est le nombre qu'on vient de calculer. Il mesure le parallélogramme : le triangle en est la moitié.
:::

::: verifie À toi : alignés ?
A(1, 2, 0), B(3, 1, 1), C(7, −1, 3).

---

AB⃗(2, −1, 1) et AC⃗(6, −3, 3) = 3AB⃗ : AB⃗ ∧ AC⃗ = 0⃗, les trois points sont alignés.
:::

::: retenir
Parallélogramme : la norme. Triangle : la moitié. Hauteur du parallélogramme : son aire divisée par la base.
:::

## 🗺️ Plan et côté d'un plan

Un capteur laser balaie le plan qui passe par A et contient les directions u⃗ et v⃗.
Comment savoir si un point M est balayé, ou de quel côté il se trouve ?

::: propriete
u⃗ et v⃗ non colinéaires, P le plan passant par A qu'ils dirigent, N le point tel que AN⃗ = u⃗ ∧ v⃗.
M ∈ P si et seulement si (u⃗ ∧ v⃗).AM⃗ = 0.
Si ce réel est positif, M est du même côté de P que N ; s'il est négatif, de l'autre côté.
:::

::: figure AN⃗ = u⃗ ∧ v⃗ et H est le projeté de M sur (AN) : ici H est du côté de N, donc (u⃗ ∧ v⃗).AM⃗ = AN × AH est positif
<svg viewBox="0 0 340 190"><title>Plan P passant par A, dirigé par u et v ; N est au-dessus de P avec AN égal à u vectoriel v, et M se projette en H sur la droite (AN), du côté de N</title><path d="M108.8 97.4 L9.8 173.9 L226.8 173.9 L325.8 97.4 Z" fill="#0f6e56" fill-opacity="0.12" stroke="#64748b" stroke-width="1.3"/><line x1="125" y1="128" x2="89.5" y2="155.4" stroke="#0f6e56" stroke-width="2.4"/><path d="M83.2 160.3 L89.2 150.0 L94.7 157.1 z" fill="#0f6e56"/><line x1="125" y1="128" x2="185.2" y2="128.0" stroke="#0f6e56" stroke-width="2.4"/><path d="M193.2 128 L182.2 132.5 L182.2 123.5 z" fill="#0f6e56"/><line x1="125" y1="128" x2="125.0" y2="31.0" stroke="#b45309" stroke-width="2.4"/><path d="M125 23.0 L129.5 34.0 L120.5 34.0 z" fill="#b45309"/><line x1="125" y1="62.0" x2="251.6" y2="55.2" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="125" y1="128" x2="251.6" y2="55.2" stroke="#0f172a" stroke-width="1.6"/><line x1="125" y1="72.2" x2="136.3" y2="71.6" stroke="#0f172a" stroke-width="1.2"/><line x1="136.3" y1="71.6" x2="136.3" y2="61.4" stroke="#0f172a" stroke-width="1.2"/><circle cx="125" cy="128" r="3.2" fill="#0f172a"/><circle cx="251.6" cy="55.2" r="3.2" fill="#0f172a"/><circle cx="125" cy="62.0" r="3.2" fill="#0f172a"/><circle cx="125" cy="23.0" r="3.2" fill="#b45309"/><text x="113" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="112" y="29.0" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="112" y="67.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="264.6" y="60.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="69.2" y="164.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M63.2 150.3 H74.2 M71.2 147.3 L75.2 150.3 L71.2 153.3" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="206.2" y="134" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M200.2 120 H211.2 M208.2 117 L212.2 120 L208.2 123" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="214.8" y="166.9" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

::: exemple Le plan du laser
A(2, 0, 1), u⃗(1, 1, 0), v⃗(0, 2, 1).

1. u⃗ ∧ v⃗(1, −1, 2), qui est normal à P.
2. M(x, y, z) ∈ P signifie (x − 2) − y + 2(z − 1) = 0.
3. P : x − y + 2z − 4 = 0.
4. Pour B(2, 1, 3), (u⃗ ∧ v⃗).AB⃗ = 0 − 1 + 4 = 3 > 0 : B est du côté de N.

:::

::: piege
**Erreur : remplacer AM⃗ par OM⃗.** Elle tente parce que les coordonnées de M se lisent directement. On obtiendrait le plan parallèle passant par O : il faut retirer les coordonnées de A.
:::

::: verifie À toi : un plan par trois points
E(0, 1, 0), F(1, 1, 2), G(2, 0, 0). Équation du plan (EFG).

---

EF⃗(1, 0, 2), EG⃗(2, −1, 0), EF⃗ ∧ EG⃗(2, 4, −1). On écrit 2x + 4(y − 1) − z = 0, soit 2x + 4y − z − 4 = 0.
:::

::: retenir
Le vecteur u⃗ ∧ v⃗ est normal au plan ; le signe de (u⃗ ∧ v⃗).AM⃗ donne le côté.
:::

## 🎲 Le produit mixte

Trois tubes partent d'un même raccord. Tiennent-ils dans un même plan ?
Peut-on le savoir avec un seul nombre ?

::: definition
Le **produit mixte** de u⃗, v⃗, w⃗, pris dans cet ordre, est le réel m = (u⃗ ∧ v⃗).w⃗.
:::

::: propriete
Dans une base orthonormée directe, m est le déterminant de u⃗, v⃗, w⃗ (un vecteur par colonne).
u⃗, v⃗ et w⃗ sont coplanaires si et seulement si m = 0.
:::

::: exemple Deux calculs, un même nombre
u⃗(1, 2, 0), v⃗(0, 1, 4), w⃗(2, 0, 1).

1. u⃗ ∧ v⃗(8, −4, 1).
2. m = 8 × 2 + (−4) × 0 + 1 × 1 = 17.
3. La règle de Sarrus sur le déterminant donne aussi 17 : les trois vecteurs ne sont pas coplanaires.

:::

::: piege
**Erreur : lire m = 0 comme « deux des trois vecteurs sont colinéaires ».** Elle tente parce que m = 0 dans ce cas. Mais trois vecteurs peuvent être coplanaires sans qu'aucun couple soit colinéaire : par exemple u⃗, v⃗ et u⃗ + v⃗.
:::

::: verifie À toi : coplanaires ?
u⃗(1, 0, 1), v⃗(2, 1, 0), w⃗(4, 1, 2).

---

u⃗ ∧ v⃗(−1, 2, 1) et m = −4 + 2 + 2 = 0 : oui.
:::

::: retenir
(u⃗ ∧ v⃗).w⃗ est un réel : nul exactement quand les trois vecteurs sont coplanaires.
:::

## 📦 Volumes et perpendiculaire commune

Une trémie a la forme d'un parallélépipède oblique construit sur trois arêtes issues de A.
Combien de matière contient-elle ?

::: propriete
Le volume du parallélépipède construit sur AB⃗, AD⃗, AE⃗ est V = |(AB⃗ ∧ AD⃗).AE⃗|.
Le volume du tétraèdre ABDE est V/6.
:::

::: figure La base a pour aire ‖AB⃗ ∧ AD⃗‖ et h est la hauteur : V = aire de la base × h
<svg viewBox="0 0 300 256"><title>Parallélépipède ABCDEFGH construit sur AB, AD et AE, avec en pointillés la hauteur h abaissée de E sur la base ABCD</title><path d="M95 185 L44.6 223.4 L107.8 236.2 L158.2 197.8 Z" fill="#0f6e56" fill-opacity="0.16" stroke="none"/><line x1="95" y1="185" x2="44.6" y2="223.4" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="95" y1="185" x2="158.2" y2="197.8" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="95" y1="185" x2="118.2" y2="37.8" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="118.2" y1="37.8" x2="67.8" y2="76.2" stroke="#0f172a" stroke-width="1.6"/><line x1="118.2" y1="37.8" x2="181.4" y2="50.6" stroke="#0f172a" stroke-width="1.6"/><line x1="158.2" y1="197.8" x2="107.8" y2="236.2" stroke="#0f172a" stroke-width="1.6"/><line x1="158.2" y1="197.8" x2="181.4" y2="50.6" stroke="#0f172a" stroke-width="1.6"/><line x1="181.4" y1="50.6" x2="131" y2="89" stroke="#0f172a" stroke-width="1.6"/><line x1="44.6" y1="223.4" x2="107.8" y2="236.2" stroke="#0f172a" stroke-width="1.6"/><line x1="44.6" y1="223.4" x2="67.8" y2="76.2" stroke="#0f172a" stroke-width="1.6"/><line x1="67.8" y1="76.2" x2="131" y2="89" stroke="#0f172a" stroke-width="1.6"/><line x1="107.8" y1="236.2" x2="131" y2="89" stroke="#0f172a" stroke-width="1.6"/><line x1="118.2" y1="37.8" x2="118.2" y2="197.8" stroke="#b45309" stroke-width="2.2" stroke-dasharray="5 4"/><circle cx="118.2" cy="197.8" r="3.2" fill="#b45309"/><circle cx="95" cy="185" r="3.2" fill="#0f172a"/><text x="85" y="181" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="44.6" cy="223.4" r="3.2" fill="#0f172a"/><text x="36.6" y="237.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="107.8" cy="236.2" r="3.2" fill="#0f172a"/><text x="117.8" y="249.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="158.2" cy="197.8" r="3.2" fill="#0f172a"/><text x="170.2" y="197.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><circle cx="118.2" cy="37.8" r="3.2" fill="#0f172a"/><text x="112.2" y="29.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="67.8" cy="76.2" r="3.2" fill="#0f172a"/><text x="55.8" y="80.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="131" cy="89" r="3.2" fill="#0f172a"/><text x="141" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><circle cx="181.4" cy="50.6" r="3.2" fill="#0f172a"/><text x="189.4" y="42.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="128" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h</text></svg>
:::

::: exemple La trémie
Repère orthonormé direct, unité le mètre : AB⃗(3, 0, 0), AD⃗(1, 2, 0), AE⃗(1, 1, 4).

1. AB⃗ ∧ AD⃗(0, 0, 6) et m = 6 × 4 = 24 : V = 24 m³.
2. La base a pour aire 6, donc h = 24/6 = 4 m.
3. Le tétraèdre ABDE a pour volume 24/6 = 4 m³.

:::

Deux droites non coplanaires D(A, u⃗) et D′(A′, u′⃗) ont une **perpendiculaire commune** (HH′), avec H ∈ D et H′ ∈ D′. La longueur HH′ se lit comme une hauteur : celle du parallélépipède construit sur u⃗, u′⃗ et AA′⃗, dont la base est portée par u⃗ et u′⃗.

::: exemple Deux tiges
D passe par A(0, 0, 0), dirigée par u⃗(1, 0, 0) ; D′ passe par A′(1, 2, 3), dirigée par u′⃗(0, 1, 1).

1. u⃗ ∧ u′⃗(0, −1, 1), de norme √2.
2. (u⃗ ∧ u′⃗).AA′⃗ = −2 + 3 = 1.
3. HH′ = volume/aire de la base = |1|/√2 = √2/2.

:::

::: piege
**Erreur : donner le volume du parallélépipède quand on demande le tétraèdre.** Elle tente parce que le calcul du produit mixte est le même. Le tétraèdre n'en occupe que le sixième.
:::

::: verifie À toi : un tétraèdre
O(0, 0, 0), A(2, 1, 0), B(0, 3, 1), C(1, 0, 2). Volume de OABC.

---

OA⃗ ∧ OB⃗(1, −2, 6) et m = 1 + 0 + 12 = 13 : V = 13/6.
:::

::: retenir
Parallélépipède : |m|. Tétraèdre : |m|/6. Hauteur du parallélépipède : son volume divisé par l'aire de la base.
:::

> 🏆 Tu sais orienter l'espace, calculer un produit vectoriel et en tirer aires, plans et volumes. Le programme de géométrie de l'année est bouclé.
