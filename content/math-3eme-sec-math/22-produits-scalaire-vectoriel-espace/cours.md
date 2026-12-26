# 🧭 Produit scalaire et produit vectoriel dans l'espace

> 💡 « Ce qui est affirmé sans preuve peut être nié sans preuve. » (Euclide)

Dans le plan, le produit scalaire te donnait des longueurs et des angles droits. Dans l'espace, il reste. Un second produit s'ajoute : son résultat est un **vecteur**. Ici, les angles sont **géométriques**, entre 0 et π, sauf si l'on dit « orienté ». On note 𝒲 l'ensemble des vecteurs de l'espace.

## ✳️ Le produit scalaire dans l'espace

Dans un cube, l'arête [AB] et la diagonale [AG] partent du même sommet.
Que vaut « le produit » de ces deux vecteurs ?

::: definition
Soit u⃗ et v⃗ deux vecteurs et α l'angle géométrique de deux représentants de même origine. Le **produit scalaire** u⃗.v⃗ est le réel :

- u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos α, si u⃗ et v⃗ sont non nuls ;
- u⃗.v⃗ = 0, si l'un des deux est nul.
:::

On en déduit u⃗.u⃗ = ‖u⃗‖². Un vecteur de norme 1 est dit **unitaire**. Si u⃗ est non nul, le vecteur (1/‖u⃗‖) u⃗ est unitaire.

::: propriete
O, A, B sont trois points avec O ≠ A, et H est le projeté orthogonal de B sur (OA). Alors **OA⃗.OB⃗ = OA⃗.OH⃗**.
:::

::: figure B est le projeté orthogonal de G sur la droite (AB), car (BG) est dans une face perpendiculaire à (AB)
<svg viewBox="0 0 260 210"><title>Cube ABCDEFGH avec la diagonale AG, l'arête AB et le segment BG perpendiculaire à AB</title><line x1="45.0" y1="175.0" x2="165.0" y2="175.0" stroke="#0f172a" stroke-width="2"/><line x1="165.0" y1="175.0" x2="219.0" y2="139.0" stroke="#0f172a" stroke-width="2"/><line x1="219.0" y1="139.0" x2="219.0" y2="19.0" stroke="#0f172a" stroke-width="2"/><line x1="219.0" y1="19.0" x2="99.0" y2="19.0" stroke="#0f172a" stroke-width="2"/><line x1="99.0" y1="19.0" x2="45.0" y2="55.0" stroke="#0f172a" stroke-width="2"/><line x1="45.0" y1="55.0" x2="45.0" y2="175.0" stroke="#0f172a" stroke-width="2"/><line x1="45.0" y1="55.0" x2="165.0" y2="55.0" stroke="#0f172a" stroke-width="2"/><line x1="165.0" y1="55.0" x2="165.0" y2="175.0" stroke="#0f172a" stroke-width="2"/><line x1="165.0" y1="55.0" x2="219.0" y2="19.0" stroke="#0f172a" stroke-width="2"/><line x1="45.0" y1="175.0" x2="99.0" y2="139.0" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="99.0" y1="139.0" x2="219.0" y2="139.0" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="99.0" y1="139.0" x2="99.0" y2="19.0" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="45.0" y1="175.0" x2="213.8" y2="23.7" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 4"/><polygon points="219.0,19.0 214.6,29.0 208.6,22.3" fill="#0f6e56"/><line x1="165.0" y1="175.0" x2="219.0" y2="19.0" stroke="#0f6e56" stroke-width="1.5"/><line x1="45.0" y1="175.0" x2="158.0" y2="175.0" stroke="#0f6e56" stroke-width="3"/><polygon points="165.0,175.0 155.0,179.5 155.0,170.5" fill="#0f6e56"/><circle cx="45.0" cy="175.0" r="3" fill="#0f172a"/><text x="35.0" y="187.0" font-size="13" fill="#0f172a" text-anchor="middle">A</text><circle cx="165.0" cy="175.0" r="3" fill="#0f172a"/><text x="173.0" y="189.0" font-size="13" fill="#0f172a" text-anchor="middle">B</text><circle cx="219.0" cy="139.0" r="3" fill="#0f172a"/><text x="232.0" y="145.0" font-size="13" fill="#0f172a" text-anchor="middle">C</text><circle cx="99.0" cy="139.0" r="3" fill="#0f172a"/><text x="90.0" y="134.0" font-size="13" fill="#0f172a" text-anchor="middle">D</text><circle cx="45.0" cy="55.0" r="3" fill="#0f172a"/><text x="34.0" y="55.0" font-size="13" fill="#0f172a" text-anchor="middle">E</text><circle cx="165.0" cy="55.0" r="3" fill="#0f172a"/><text x="162.0" y="48.0" font-size="13" fill="#0f172a" text-anchor="middle">F</text><circle cx="219.0" cy="19.0" r="3" fill="#0f172a"/><text x="229.0" y="15.0" font-size="13" fill="#0f172a" text-anchor="middle">G</text><circle cx="99.0" cy="19.0" r="3" fill="#0f172a"/><text x="95.0" y="12.0" font-size="13" fill="#0f172a" text-anchor="middle">H</text></svg>
:::

::: exemple Dans un cube d'arête 3

1. Le projeté orthogonal de G sur (AB) est B.
2. Donc AB⃗.AG⃗ = AB⃗.AB⃗ = 9.
3. De même, le projeté de G sur (AE) est E : AE⃗.AG⃗ = 9.

:::

> ⚠️ Piège classique : multiplier les deux longueurs et oublier le cosinus. Ici AB × AG = 9√3, alors que AB⃗.AG⃗ = 9.

::: retenir
u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos α. On peut remplacer un point par son projeté orthogonal sur la droite de l'autre vecteur.
:::

::: verifie À toi : un angle obtus
AB = 5, AC = 2 et l'angle BÂC vaut 2π/3. Calculer AB⃗.AC⃗.

---

5 × 2 × (−1/2) = −5.
:::

## 🔧 Calculer : propriétés et inégalités

On connaît les normes de u⃗ et v⃗ et le réel u⃗.v⃗.
Quelle est alors la norme de u⃗ + 2v⃗ ?

::: propriete
Pour tous vecteurs u⃗, v⃗, w⃗ et tous réels α et β (**admis**) :

- u⃗.v⃗ = v⃗.u⃗ ;
- u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗ ;
- (αu⃗).(βv⃗) = αβ (u⃗.v⃗).
:::

::: propriete
Pour tous vecteurs u⃗ et v⃗ :

- |u⃗.v⃗| ≤ ‖u⃗‖ × ‖v⃗‖ (**Cauchy-Schwarz**), avec égalité si et seulement si u⃗ et v⃗ sont colinéaires ;
- ‖u⃗ + v⃗‖ ≤ ‖u⃗‖ + ‖v⃗‖ (**Minkowski**).
:::

Preuve de la seconde : ‖u⃗ + v⃗‖² = ‖u⃗‖² + 2u⃗.v⃗ + ‖v⃗‖². Comme u⃗.v⃗ ≤ ‖u⃗‖ × ‖v⃗‖, ce carré est au plus (‖u⃗‖ + ‖v⃗‖)². Il y a **égalité** quand u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ : u⃗ et v⃗ sont colinéaires de même sens, ou l'un est nul.

::: exemple La norme d'une combinaison

1. ‖u⃗‖ = 2, ‖v⃗‖ = 3 et u⃗.v⃗ = −4.
2. ‖u⃗ + 2v⃗‖² = ‖u⃗‖² + 4 u⃗.v⃗ + 4‖v⃗‖².
3. Cela donne 4 − 16 + 36 = 24, donc ‖u⃗ + 2v⃗‖ = 2√6.

:::

> ⚠️ Piège classique : écrire ‖u⃗ + v⃗‖ = ‖u⃗‖ + ‖v⃗‖ pour tous vecteurs. En général on a seulement ≤.

::: retenir
On développe comme avec des réels. u⃗.v⃗ est compris entre −‖u⃗‖ × ‖v⃗‖ et ‖u⃗‖ × ‖v⃗‖.
:::

::: verifie À toi : possible ou non ?
‖u⃗‖ = 4 et ‖v⃗‖ = 1. Peut-on avoir ‖u⃗ + v⃗‖ = 6 ?

---

Non : d'après Minkowski, ‖u⃗ + v⃗‖ ≤ 4 + 1 = 5.
:::

## ⟂ Orthogonalité et vecteur normal

Un poteau est planté bien droit dans une cour.
Combien de directions du sol faut-il tester pour le prouver ?

::: definition
u⃗ et v⃗ sont **orthogonaux** si u⃗.v⃗ = 0 ; on note u⃗ ⊥ v⃗. Un vecteur non nul n⃗ est **normal** au plan P si une droite de vecteur directeur n⃗ est orthogonale à P.
:::

::: propriete
- Deux droites de vecteurs directeurs u⃗ et v⃗ sont orthogonales si et seulement si u⃗.v⃗ = 0.
- Il existe un unique plan passant par un point A et de vecteur normal n⃗ donné.
- P a pour vecteurs directeurs u⃗ et v⃗ (non colinéaires) : n⃗ non nul est normal à P si et seulement si n⃗.u⃗ = 0 et n⃗.v⃗ = 0.
- Deux vecteurs non nuls sont normaux à un même plan si et seulement s'ils sont colinéaires.
- Deux plans sont **perpendiculaires** si et seulement si leurs vecteurs normaux sont orthogonaux.
:::

::: figure Le vecteur n⃗ est orthogonal à deux vecteurs non colinéaires du plan P : il est normal à P
<svg viewBox="0 0 280 185"><title>Plan P contenant les vecteurs u et v d'origine O, et vecteur n perpendiculaire à u et à v</title><polygon points="40.0,160.0 200.0,160.0 254.0,124.0 94.0,124.0" fill="#0f6e56" fill-opacity="0.14"/><line x1="40.0" y1="160.0" x2="200.0" y2="160.0" stroke="#0f172a" stroke-width="1.5"/><line x1="200.0" y1="160.0" x2="254.0" y2="124.0" stroke="#0f172a" stroke-width="1.5"/><line x1="254.0" y1="124.0" x2="94.0" y2="124.0" stroke="#0f172a" stroke-width="1.5"/><line x1="94.0" y1="124.0" x2="40.0" y2="160.0" stroke="#0f172a" stroke-width="1.5"/><line x1="127.4" y1="144.4" x2="184.4" y2="144.4" stroke="#0f172a" stroke-width="2"/><polygon points="191.4,144.4 181.4,148.9 181.4,139.9" fill="#0f172a"/><line x1="127.4" y1="144.4" x2="148.6" y2="130.3" stroke="#0f172a" stroke-width="2"/><polygon points="154.4,126.4 148.6,135.7 143.6,128.2" fill="#0f172a"/><line x1="127.4" y1="144.4" x2="127.4" y2="55.4" stroke="#0f6e56" stroke-width="2.5"/><polygon points="127.4,48.4 131.9,58.4 122.9,58.4" fill="#0f6e56"/><circle cx="127.4" cy="144.4" r="3" fill="#0f172a"/><text x="118.4" y="158.4" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="195.4" y="164.4" font-size="14" fill="#0f172a" text-anchor="middle">u</text><path d="M 190.4 152.4 L 200.4 152.4 M 197.4 149.9 L 200.4 152.4 L 197.4 154.9" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="166.4" y="128.4" font-size="14" fill="#0f172a" text-anchor="middle">v</text><path d="M 161.4 116.4 L 171.4 116.4 M 168.4 113.9 L 171.4 116.4 L 168.4 118.9" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="115.4" y="58.4" font-size="14" fill="#0f6e56" text-anchor="middle">n</text><path d="M 110.4 46.4 L 120.4 46.4 M 117.4 43.9 L 120.4 46.4 L 117.4 48.9" fill="none" stroke="#0f6e56" stroke-width="1.2"/><text x="60.0" y="154.0" font-size="13" fill="#0f172a" text-anchor="middle">P</text><polyline points="127.4,132.4 139.4,132.4 139.4,144.4" fill="none" stroke="#0f172a" stroke-width="1.2"/></svg>
:::

::: exemple Un critère avec des longueurs
A, B, C, D sont quatre points de l'espace. Quand (AB) et (CD) sont-elles orthogonales ?

1. CA² − CB² = (CA⃗ − CB⃗).(CA⃗ + CB⃗) = BA⃗.(CA⃗ + CB⃗).
2. De même, DA² − DB² = BA⃗.(DA⃗ + DB⃗).
3. Or (CA⃗ + CB⃗) − (DA⃗ + DB⃗) = 2 CD⃗. La différence des deux résultats vaut 2 BA⃗.CD⃗.
4. Pour A ≠ B et C ≠ D : (AB) ⊥ (CD) si et seulement si CA² − CB² = DA² − DB².

:::

> ⚠️ Piège classique : se contenter de n⃗.u⃗ = 0 pour un seul vecteur du plan. Il en faut deux, non colinéaires.

::: retenir
Droites orthogonales : vecteurs directeurs orthogonaux. Plans perpendiculaires : vecteurs normaux orthogonaux. Elles n'ont pas besoin de se couper pour être orthogonales.
:::

::: verifie À toi : dans un cube
ABCDEFGH est un cube. Les droites (EG) et (BD) sont-elles orthogonales ?

---

EG⃗ = AC⃗ = AB⃗ + AD⃗ et BD⃗ = AD⃗ − AB⃗. Leur produit scalaire vaut AD² − AB² = 0 : oui.
:::

## 🧮 Base et repère orthonormés

Trois nombres repèrent un vecteur.
Comment en tirer sa longueur ?

::: definition
La base (i⃗, j⃗, k⃗) est **orthogonale** si ses vecteurs sont orthogonaux deux à deux, et **orthonormée** si, en plus, ils sont unitaires. Le repère (O, i⃗, j⃗, k⃗) est orthogonal ou orthonormé comme sa base.
:::

::: propriete
Dans un repère **orthonormé**, avec u⃗(x, y, z), v⃗(x', y', z'), M(x, y, z) et M'(x', y', z') :

- u⃗.v⃗ = xx' + yy' + zz' ;
- ‖u⃗‖ = √(x² + y² + z²) ;
- MM' = √((x' − x)² + (y' − y)² + (z' − z)²).
:::

En particulier, les composantes de u⃗ sont u⃗.i⃗, u⃗.j⃗ et u⃗.k⃗.

::: exemple Un vecteur unitaire sur une droite

1. A(1, 0, 2) et B(3, 2, 1) : AB⃗(2, 2, −1).
2. AB = √(4 + 4 + 1) = 3.
3. Le vecteur (1/3) AB⃗ a pour composantes (2/3, 2/3, −1/3) : il est unitaire.

:::

> ⚠️ Piège classique : appliquer xx' + yy' + zz' dans un repère quelconque. La formule demande une base orthonormée.

::: retenir
En base orthonormée : u⃗.v⃗ = xx' + yy' + zz' et ‖u⃗‖² = x² + y² + z².
:::

::: verifie À toi : un angle droit ?
En base orthonormée, u⃗(2, −1, 2) et v⃗(1, 4, 1) sont-ils orthogonaux ?

---

u⃗.v⃗ = 2 − 4 + 2 = 0 : oui.
:::

## 🔄 Orienter l'espace

Une vis peut tourner à droite ou à gauche.
Comment choisir un sens dans l'espace ?

On pose i⃗ = OI⃗, j⃗ = OJ⃗ et k⃗ = OK⃗. L'**observateur d'Ampère** est debout le long de (OK), les pieds en O, et regarde vers I.

::: definition
La base (i⃗, j⃗, k⃗) est **directe** si J est à la gauche de l'observateur d'Ampère, et **indirecte** si J est à sa droite. Orienter l'espace, c'est choisir une base directe.
:::

On **admet** que l'orientation ne dépend pas de l'origine O. Permuter deux vecteurs d'une base change son orientation. Remplacer un vecteur par son opposé la change aussi.

::: figure À gauche la base est directe ; échanger i⃗ et j⃗ donne à droite une base indirecte
<svg viewBox="0 0 330 210"><title>Deux bases : à gauche i vers l'avant, j à droite, k en haut ; à droite i et j sont échangés</title><line x1="70.0" y1="110.0" x2="32.6" y2="134.9" stroke="#0f172a" stroke-width="2.5"/><polygon points="26.8,138.8 32.6,129.5 37.6,137.0" fill="#0f172a"/><line x1="70.0" y1="110.0" x2="141.0" y2="110.0" stroke="#0f6e56" stroke-width="2.5"/><polygon points="148.0,110.0 138.0,114.5 138.0,105.5" fill="#0f6e56"/><line x1="70.0" y1="110.0" x2="70.0" y2="39.0" stroke="#0f172a" stroke-width="2.5"/><polygon points="70.0,32.0 74.5,42.0 65.5,42.0" fill="#0f172a"/><text x="18.8" y="154.8" font-size="14" fill="#0f172a" text-anchor="middle">i</text><path d="M 13.8 142.8 L 23.8 142.8 M 20.8 140.3 L 23.8 142.8 L 20.8 145.3" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="158.0" y="117.0" font-size="14" fill="#0f6e56" text-anchor="middle">j</text><path d="M 153.0 105.0 L 163.0 105.0 M 160.0 102.5 L 163.0 105.0 L 160.0 107.5" fill="none" stroke="#0f6e56" stroke-width="1.2"/><text x="70.0" y="27.0" font-size="14" fill="#0f172a" text-anchor="middle">k</text><path d="M 65.0 15.0 L 75.0 15.0 M 72.0 12.5 L 75.0 15.0 L 72.0 17.5" fill="none" stroke="#0f172a" stroke-width="1.2"/><circle cx="70.0" cy="110.0" r="3" fill="#0f172a"/><text x="60.0" y="108.0" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="80" y="190" font-size="13" fill="#0f172a" text-anchor="middle">base directe</text><line x1="230.0" y1="110.0" x2="192.6" y2="134.9" stroke="#0f6e56" stroke-width="2.5"/><polygon points="186.8,138.8 192.6,129.5 197.6,137.0" fill="#0f6e56"/><line x1="230.0" y1="110.0" x2="301.0" y2="110.0" stroke="#0f172a" stroke-width="2.5"/><polygon points="308.0,110.0 298.0,114.5 298.0,105.5" fill="#0f172a"/><line x1="230.0" y1="110.0" x2="230.0" y2="39.0" stroke="#0f172a" stroke-width="2.5"/><polygon points="230.0,32.0 234.5,42.0 225.5,42.0" fill="#0f172a"/><text x="178.8" y="154.8" font-size="14" fill="#0f6e56" text-anchor="middle">j</text><path d="M 173.8 142.8 L 183.8 142.8 M 180.8 140.3 L 183.8 142.8 L 180.8 145.3" fill="none" stroke="#0f6e56" stroke-width="1.2"/><text x="318.0" y="117.0" font-size="14" fill="#0f172a" text-anchor="middle">i</text><path d="M 313.0 105.0 L 323.0 105.0 M 320.0 102.5 L 323.0 105.0 L 320.0 107.5" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="230.0" y="27.0" font-size="14" fill="#0f172a" text-anchor="middle">k</text><path d="M 225.0 15.0 L 235.0 15.0 M 232.0 12.5 L 235.0 15.0 L 232.0 17.5" fill="none" stroke="#0f172a" stroke-width="1.2"/><circle cx="230.0" cy="110.0" r="3" fill="#0f172a"/><text x="220.0" y="108.0" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="240" y="190" font-size="13" fill="#0f172a" text-anchor="middle">base indirecte</text></svg>
:::

Un vecteur normal k⃗ oriente un plan P : la base (i⃗, j⃗) de P est directe si (i⃗, j⃗, k⃗) l'est dans l'espace. Pour toute base (i⃗, j⃗) de P et tout réel d > 0, il existe un unique vecteur k⃗ tel que ‖k⃗‖ = d, k⃗ ⊥ i⃗, k⃗ ⊥ j⃗ et (i⃗, j⃗, k⃗) directe (**admis**).

::: exemple Compter les changements
La base (i⃗, j⃗, k⃗) est directe. Que dire de (−j⃗, i⃗, k⃗) ?

1. Échanger i⃗ et j⃗ donne (j⃗, i⃗, k⃗) : indirecte.
2. Remplacer ensuite j⃗ par −j⃗ change encore le sens.
3. (−j⃗, i⃗, k⃗) est donc directe.

:::

> ⚠️ Piège classique : croire que l'ordre des vecteurs ne compte pas dans une base. Un seul échange change le sens.

::: retenir
Un échange de deux vecteurs ou un changement de signe inverse l'orientation. Deux changements la rétablissent.
:::

::: verifie À toi : deux échanges
(i⃗, j⃗, k⃗) est directe. Et (k⃗, i⃗, j⃗) ?

---

Échanger i⃗ et k⃗ donne (k⃗, j⃗, i⃗), puis échanger j⃗ et i⃗ donne (k⃗, i⃗, j⃗). Deux changements : la base est directe.
:::

## ✖️ Le produit vectoriel

Une clé tourne un écrou : l'effet a une intensité, mais aussi un axe.
Quel produit de deux vecteurs donne un vecteur ?

::: definition
L'espace est orienté. Le **produit vectoriel** u⃗ ∧ v⃗ est le vecteur défini ainsi :

- si u⃗ et v⃗ sont colinéaires, u⃗ ∧ v⃗ = 0⃗ ;
- sinon : u⃗ ∧ v⃗ est orthogonal à u⃗ et à v⃗, la base (u⃗, v⃗, u⃗ ∧ v⃗) est directe, et ‖u⃗ ∧ v⃗‖ = ‖u⃗‖ × ‖v⃗‖ × sin α.
:::

::: figure u⃗ ∧ v⃗ est perpendiculaire au parallélogramme porté par u⃗ et v⃗
<svg viewBox="0 0 285 175"><title>Les vecteurs u et v d'origine O, le parallélogramme qu'ils portent, et u vectoriel v perpendiculaire à leur plan, vers le haut</title><polygon points="70.0,150.0 190.0,150.0 265.0,120.0 145.0,120.0" fill="#0f6e56" fill-opacity="0.14"/><line x1="190.0" y1="150.0" x2="265.0" y2="120.0" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="145.0" y1="120.0" x2="265.0" y2="120.0" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="70.0" y1="150.0" x2="183.0" y2="150.0" stroke="#0f172a" stroke-width="2"/><polygon points="190.0,150.0 180.0,154.5 180.0,145.5" fill="#0f172a"/><line x1="70.0" y1="150.0" x2="138.5" y2="122.6" stroke="#0f172a" stroke-width="2"/><polygon points="145.0,120.0 137.4,127.9 134.0,119.5" fill="#0f172a"/><line x1="70.0" y1="150.0" x2="70.0" y2="57.0" stroke="#0f6e56" stroke-width="2.5"/><polygon points="70.0,50.0 74.5,60.0 65.5,60.0" fill="#0f6e56"/><circle cx="70.0" cy="150.0" r="3" fill="#0f172a"/><text x="61.0" y="164.0" font-size="13" fill="#0f172a" text-anchor="middle">O</text><text x="196.0" y="168.0" font-size="14" fill="#0f172a" text-anchor="middle">u</text><path d="M 191.0 156.0 L 201.0 156.0 M 198.0 153.5 L 201.0 156.0 L 198.0 158.5" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="141.0" y="112.0" font-size="14" fill="#0f172a" text-anchor="middle">v</text><path d="M 136.0 100.0 L 146.0 100.0 M 143.0 97.5 L 146.0 100.0 L 143.0 102.5" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="84.0" y="60.0" font-size="14" fill="#0f6e56" text-anchor="middle">u</text><path d="M 79.0 48.0 L 89.0 48.0 M 86.0 45.5 L 89.0 48.0 L 86.0 50.5" fill="none" stroke="#0f6e56" stroke-width="1.2"/><text x="98.0" y="60.0" font-size="14" fill="#0f6e56" text-anchor="middle">∧</text><text x="112.0" y="60.0" font-size="14" fill="#0f6e56" text-anchor="middle">v</text><path d="M 107.0 48.0 L 117.0 48.0 M 114.0 45.5 L 117.0 48.0 L 114.0 50.5" fill="none" stroke="#0f6e56" stroke-width="1.2"/></svg>
:::

::: propriete
Pour tous vecteurs u⃗, v⃗, w⃗ et tous réels a et b :

- u⃗ ∧ v⃗ = 0⃗ si et seulement si u⃗ et v⃗ sont colinéaires ; en particulier u⃗ ∧ u⃗ = 0⃗ ;
- u⃗ ∧ v⃗ = −(v⃗ ∧ u⃗) ;
- (au⃗) ∧ (bv⃗) = ab (u⃗ ∧ v⃗) et u⃗ ∧ (v⃗ + w⃗) = u⃗ ∧ v⃗ + u⃗ ∧ w⃗ (**admis**).
:::

Comme sin²α + cos²α = 1, on a aussi ‖u⃗ ∧ v⃗‖² + (u⃗.v⃗)² = ‖u⃗‖² × ‖v⃗‖².

Dans un plan orienté par un vecteur normal unitaire k⃗, pour A, B, C distincts : AB⃗ ∧ AC⃗ = AB × AC × sin θ × k⃗, où θ est l'angle **orienté** de (AB⃗, AC⃗).

::: exemple Un triangle équilatéral orienté
ABC est équilatéral de côté 4, dans un plan orienté par k⃗ unitaire, avec (AB⃗, AC⃗) = π/3.

1. AB⃗ ∧ AC⃗ = 4 × 4 × sin(π/3) k⃗ = 8√3 k⃗.
2. AC⃗ ∧ AB⃗ = −8√3 k⃗.

:::

> ⚠️ Piège classique : écrire u⃗ ∧ v⃗ = v⃗ ∧ u⃗. Changer l'ordre change le signe.

::: retenir
u⃗ ∧ v⃗ : orthogonal aux deux, sens donné par la base directe, norme ‖u⃗‖ × ‖v⃗‖ × sin α. Attention : (u⃗ ∧ v⃗) ∧ w⃗ n'est pas en général égal à u⃗ ∧ (v⃗ ∧ w⃗).
:::

::: verifie À toi : sortir les réels
u⃗ ∧ v⃗ = w⃗. Exprimer (3v⃗) ∧ (2u⃗).

---

(3v⃗) ∧ (2u⃗) = 6 (v⃗ ∧ u⃗) = −6 w⃗.
:::

## 🧾 L'expression analytique

Sans figure, avec seulement des composantes,
comment calculer u⃗ ∧ v⃗ ?

Dans une base orthonormée **directe** : i⃗ ∧ j⃗ = k⃗, j⃗ ∧ k⃗ = i⃗ et k⃗ ∧ i⃗ = j⃗.

::: propriete
Dans une base orthonormée directe, avec u⃗(a, b, c) et v⃗(a', b', c') :

**u⃗ ∧ v⃗ = (bc' − cb') i⃗ + (ca' − ac') j⃗ + (ab' − ba') k⃗**.
:::

On l'obtient en développant (a i⃗ + b j⃗ + c k⃗) ∧ (a' i⃗ + b' j⃗ + c' k⃗) avec les trois égalités ci-dessus.

::: exemple Calculer et contrôler

1. u⃗(1, 3, −1) et v⃗(2, 0, 4).
2. Première composante : 3 × 4 − (−1) × 0 = 12.
3. Deuxième : (−1) × 2 − 1 × 4 = −6. Troisième : 1 × 0 − 3 × 2 = −6.
4. u⃗ ∧ v⃗ a pour composantes (12, −6, −6). Contrôle : u⃗.(u⃗ ∧ v⃗) = 12 − 18 + 6 = 0.

:::

> ⚠️ Piège classique : écrire ac' − ca' pour la deuxième composante. C'est ca' − ac'.

::: retenir
Contrôle ton résultat : il doit être orthogonal à u⃗ et à v⃗.
:::

::: verifie À toi : un calcul
En base orthonormée directe, calculer u⃗ ∧ v⃗ pour u⃗(0, 1, 2) et v⃗(3, 0, 1).

---

(1 × 1 − 2 × 0, 2 × 3 − 0 × 1, 0 × 0 − 1 × 3) = (1, 6, −3).
:::

## 📐 Aires, volumes et distances

Trois points dans l'espace forment un triangle penché.
Comment obtenir son aire sans tracer de hauteur ?

::: propriete
L'espace est orienté.

- Aire du parallélogramme ABCD : ‖AB⃗ ∧ AD⃗‖.
- Aire du triangle ABC : (1/2) ‖AB⃗ ∧ AC⃗‖.
- Volume du tétraèdre ABCD : (1/6) |(BC⃗ ∧ BD⃗).BA⃗|.
- Distance d'un point A à la droite passant par B de vecteur directeur u⃗ : AH = ‖AB⃗ ∧ u⃗‖ / ‖u⃗‖.
:::

::: figure Le volume est le tiers de l'aire de la base BCD multipliée par la hauteur AH
<svg viewBox="0 0 290 200"><title>Tétraèdre ABCD posé sur sa face BCD, avec la hauteur AH tombant sur le plan de cette face</title><polygon points="40.0,180.0 232.0,180.0 229.6,136.8" fill="#0f6e56" fill-opacity="0.14"/><line x1="40.0" y1="180.0" x2="232.0" y2="180.0" stroke="#0f172a" stroke-width="2"/><line x1="232.0" y1="180.0" x2="229.6" y2="136.8" stroke="#0f172a" stroke-width="2"/><line x1="152.3" y1="18.7" x2="40.0" y2="180.0" stroke="#0f172a" stroke-width="2"/><line x1="152.3" y1="18.7" x2="232.0" y2="180.0" stroke="#0f172a" stroke-width="2"/><line x1="152.3" y1="18.7" x2="229.6" y2="136.8" stroke="#0f172a" stroke-width="2"/><line x1="40.0" y1="180.0" x2="229.6" y2="136.8" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="152.3" y1="18.7" x2="152.3" y2="162.7" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 4"/><circle cx="152.3" cy="162.7" r="3" fill="#0f6e56"/><circle cx="152.3" cy="18.7" r="3" fill="#0f172a"/><text x="152.3" y="10.7" font-size="13" fill="#0f172a" text-anchor="middle">A</text><circle cx="40.0" cy="180.0" r="3" fill="#0f172a"/><text x="30.0" y="190.0" font-size="13" fill="#0f172a" text-anchor="middle">B</text><circle cx="232.0" cy="180.0" r="3" fill="#0f172a"/><text x="242.0" y="192.0" font-size="13" fill="#0f172a" text-anchor="middle">C</text><circle cx="229.6" cy="136.8" r="3" fill="#0f172a"/><text x="241.6" y="138.8" font-size="13" fill="#0f172a" text-anchor="middle">D</text><circle cx="152.3" cy="162.7" r="3" fill="#0f6e56"/><text x="141.3" y="166.7" font-size="13" fill="#0f6e56" text-anchor="middle">H</text></svg>
:::

On peut prendre n'importe quel sommet face à n'importe quelle base : avec D et ABC, V = (1/6) |(AB⃗ ∧ AC⃗).AD⃗|.

**Preuve du volume.** H est le projeté orthogonal de A sur (BCD). Le vecteur n⃗ = BC⃗ ∧ BD⃗ est normal à ce plan. Comme BH⃗ ⊥ n⃗, on a n⃗.BA⃗ = n⃗.HA⃗, et HA⃗ est colinéaire à n⃗. Donc |n⃗.BA⃗| = ‖n⃗‖ × HA. Or V = (1/3) × (‖n⃗‖/2) × HA.

**Preuve de la distance.** Ici H est le projeté de A sur la droite. HB⃗ est colinéaire à u⃗, donc AB⃗ ∧ u⃗ = AH⃗ ∧ u⃗. Comme AH⃗ ⊥ u⃗, la norme vaut AH × ‖u⃗‖.

::: exemple Un triangle, un tétraèdre, une distance
Repère orthonormé direct, A(0, 1, 0), B(2, 1, 1), C(1, 3, 0) et D(0, 0, 2).

1. AB⃗(2, 0, 1), AC⃗(1, 2, 0) et AB⃗ ∧ AC⃗ a pour composantes (−2, 1, 4).
2. L'aire de ABC vaut √21/2.
3. On prend D comme sommet et ABC comme base : AD⃗(0, −1, 2) et (AB⃗ ∧ AC⃗).AD⃗ = 7. Le volume vaut 7/6.
4. AD⃗ ∧ AB⃗ a pour composantes (−1, 4, 2). La distance de D à (AB) est √21/√5 = √105/5.

:::

> ⚠️ Piège classique : oublier le facteur 1/2 du triangle ou le facteur 1/6 du tétraèdre. ‖AB⃗ ∧ AC⃗‖ seul est l'aire d'un parallélogramme.

::: retenir
Aire : norme d'un produit vectoriel. Volume : un produit vectoriel, puis un produit scalaire, divisé par 6. Distance à une droite : on divise par ‖u⃗‖.
:::

::: verifie À toi : un coin de cube
O(0, 0, 0), P(3, 0, 0), Q(0, 2, 0) et R(0, 0, 5) dans un repère orthonormé direct. Quel est le volume de OPQR ?

---

OP⃗ ∧ OQ⃗ a pour composantes (0, 0, 6), et son produit scalaire avec OR⃗ vaut 30. Le volume est 30/6 = 5.
:::
