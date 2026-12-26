# 📐 Équations de droites et de plans — placer les points par le calcul

> 💡 «Une droite tient dans un paramètre, un plan dans une équation : le calcul suit alors le dessin.»

Tu connais les vecteurs de l'espace, les repères, le déterminant de trois vecteurs et le produit scalaire. Ici, on traduit les droites et les plans en égalités sur les coordonnées (x ; y ; z), puis on s'en sert pour étudier leurs positions. Huit notions.

Dans les cinq premières, (O, i⃗, j⃗, k⃗) est un repère **cartésien** quelconque. Dans les trois dernières, il est **orthonormé**.

## 📍 Représentation paramétrique d'une droite

Un câble tendu part du point A(2 ; 0 ; −1) et passe par B(4 ; −1 ; 2).
Comment écrire les coordonnées de tous les points de la droite (AB) ?

Un point M est sur la droite passant par A, de vecteur directeur u⃗ ≠ 0⃗, quand AM⃗ = αu⃗ avec α réel. En coordonnées, on obtient le théorème suivant.

::: propriete
Soit A(x₀ ; y₀ ; z₀) et u⃗(a ; b ; c) avec (a ; b ; c) ≠ (0 ; 0 ; 0). La droite 𝒟(A, u⃗) est l'ensemble des points M(x ; y ; z) tels que

x = x₀ + αa ; y = y₀ + αb ; z = z₀ + αc, avec α ∈ ℝ.

Ce système est une **représentation paramétrique** de la droite.
:::

On lit donc un point dans les termes constants et un vecteur directeur dans les coefficients de α.

::: figure Chaque valeur du paramètre α donne un point de la droite
<svg viewBox="0 0 360 215">
<title>Droite passant par A, de vecteur directeur u : points de paramètres −1, 0, 1 et 2</title>
<line x1="-4.7" y1="195.4" x2="323.3" y2="70.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="115.0" y1="150.0" x2="203.6" y2="116.3" stroke="#b45309" stroke-width="2.4"/>
<polygon points="203.6,116.3 195.7,123.8 192.8,115.9" fill="#b45309"/>
<circle cx="26.4" cy="183.7" r="3.2" fill="#0f172a"/>
<text x="34.4" y="203.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α = −1</text>
<circle cx="115.0" cy="150.0" r="3.2" fill="#0f172a"/>
<text x="123.0" y="170.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α = 0</text>
<circle cx="203.6" cy="116.3" r="3.2" fill="#0f172a"/>
<text x="211.6" y="136.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α = 1</text>
<circle cx="292.3" cy="82.7" r="3.2" fill="#0f172a"/>
<text x="300.3" y="102.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α = 2</text>
<text x="111.0" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<text x="153.3" y="124.2" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text>
</svg>
:::

Si α est limité, on n'obtient qu'une partie de la droite. Avec u⃗ = AB⃗ : α ∈ [0 ; 1] donne le segment [AB] ; α ≥ 0 donne la demi-droite [AB), d'origine A passant par B.

::: exemple Le câble

1. AB⃗(2 ; −1 ; 3) donne : x = 2 + 2α ; y = −α ; z = −1 + 3α.
2. C(8 ; −3 ; 8) : x = 8 impose α = 3, puis y = −3 ✓ et z = 8 ✓. C est sur la droite.
3. D(6 ; −2 ; 4) : x = 6 impose α = 2, puis y = −2 ✓, mais z = 5 ≠ 4. D n'y est pas.

:::

Une droite a une infinité de représentations : on peut changer le point de départ, ou prendre un vecteur colinéaire à u⃗. Ainsi x = 4 − 4t ; y = −1 + 2t ; z = 2 − 6t (t ∈ ℝ) décrit aussi la droite du câble : il passe par B et son vecteur (−4 ; 2 ; −6) vaut −2u⃗.

::: piege
**Erreur : vérifier l'appartenance sur une ou deux coordonnées.** Le même α doit convenir aux trois égalités : pour D, les deux premières sont vraies et la troisième fausse.
:::

::: verifie À toi : lire une représentation
x = 5 − α ; y = 3 ; z = 2α. Donne un point et un vecteur directeur.

---

Point (5 ; 3 ; 0) et vecteur (−1 ; 0 ; 2) : y ne contient pas α, sa composante est 0.
:::

::: retenir
M ∈ 𝒟(A, u⃗) quand un même réel α donne x, y et z : x = x₀ + αa, y = y₀ + αb, z = z₀ + αc, avec (a ; b ; c) ≠ (0 ; 0 ; 0).
:::

## 🗺️ Représentation paramétrique d'un plan

Une voile est tendue à partir du point A, le long de deux cordages de directions différentes.
Combien de réels faut-il pour repérer un point de la voile ?

::: propriete
Soit A(x₀ ; y₀ ; z₀) et deux vecteurs **non colinéaires** u⃗(a ; b ; c) et v⃗(a′ ; b′ ; c′). Le plan 𝒫(A, u⃗, v⃗) est l'ensemble des points M(x ; y ; z) tels que

x = x₀ + αa + βa′ ; y = y₀ + αb + βb′ ; z = z₀ + αc + βc′, avec α et β réels.
:::

::: figure Deux paramètres : on avance de αu puis de βv
<svg viewBox="0 0 340 215">
<title>Plan passant par A, dirigé par u et v : le point M vérifie AM = 2u + 1,5v</title>
<polygon points="36.0,185.4 238.8,162.0 331.4,38.6 128.6,62.0" fill="#0f6e56" fill-opacity="0.12"/>
<line x1="36.0" y1="185.4" x2="238.8" y2="162.0" stroke="#64748b" stroke-width="1.3"/>
<line x1="238.8" y1="162.0" x2="331.4" y2="38.6" stroke="#64748b" stroke-width="1.3"/>
<line x1="331.4" y1="38.6" x2="128.6" y2="62.0" stroke="#64748b" stroke-width="1.3"/>
<line x1="128.6" y1="62.0" x2="36.0" y2="185.4" stroke="#64748b" stroke-width="1.3"/>
<line x1="203.6" y1="151.4" x2="264.0" y2="70.9" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="128.8" y1="86.5" x2="264.0" y2="70.9" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="136.0" y1="159.2" x2="203.6" y2="151.4" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="108.7" y1="113.3" x2="128.8" y2="86.5" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="68.4" y1="167.0" x2="136.0" y2="159.2" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="68.4" y1="167.0" x2="108.7" y2="113.3" stroke="#b45309" stroke-width="2.4"/>
<polygon points="136.0,159.2 126.5,164.5 125.6,156.2" fill="#1d4ed8"/>
<polygon points="108.7,113.3 106.1,123.8 99.3,118.8" fill="#b45309"/>
<circle cx="68.4" cy="167.0" r="3.2" fill="#0f172a"/>
<text x="59.4" y="181.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="264.0" cy="70.9" r="3.2" fill="#0f172a"/>
<text x="276.0" y="65.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="102.2" y="179.1" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text>
<text x="77.5" y="140.2" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text>
</svg>
:::

Il faut donc deux paramètres. Pour le plan (ABC), avec A, B, C non alignés, on prend u⃗ = AB⃗ et v⃗ = AC⃗. Pour le plan qui contient une droite 𝒟(A, u⃗) et un point T hors de cette droite, on prend u⃗ et AT⃗.

::: exemple Un point dans le plan, un autre non
A(1 ; 0 ; 2), u⃗(2 ; 1 ; 0) et v⃗(0 ; 1 ; −1), non colinéaires.

1. Le plan : x = 1 + 2α ; y = α + β ; z = 2 − β.
2. L(5 ; 3 ; 1) : x donne α = 2, y donne β = 1, et z = 2 − 1 = 1 ✓. L est dans le plan.
3. M(3 ; 0 ; 1) : α = 1 et β = −1, mais z = 3 ≠ 1. M n'y est pas.

:::

::: piege
**Erreur : voir un plan dès qu'il y a deux paramètres.** x = α + β ; y = 2α + 2β ; z = 0 ne dépend que de la somme α + β : ses deux vecteurs sont colinéaires et l'ensemble est une droite.
:::

::: verifie À toi : passer par trois points
A(0 ; 1 ; 1), B(2 ; 1 ; 0), C(1 ; 3 ; 1). Écris une représentation paramétrique de (ABC).

---

AB⃗(2 ; 0 ; −1) et AC⃗(1 ; 2 ; 0) ne sont pas colinéaires : x = 2α + β ; y = 1 + 2β ; z = 1 − α.
:::

::: retenir
Un plan demande un point, deux vecteurs non colinéaires et deux paramètres réels.
:::

## 🧮 Équation cartésienne d'un plan

La représentation paramétrique fabrique des points, mais pour tester un point il faut résoudre un système.
Existe-t-il une seule égalité en x, y, z qui fasse le tri ?

M est dans 𝒫(A, u⃗, v⃗) quand la famille {AM⃗, u⃗, v⃗} est liée, c'est-à-dire **dét(AM⃗, u⃗, v⃗) = 0**. En développant, on trouve une égalité du premier degré.

::: propriete
- Tout plan a une équation ax + by + cz + d = 0 avec (a ; b ; c) ≠ (0 ; 0 ; 0), appelée **équation cartésienne**.
- Réciproquement, si (a ; b ; c) ≠ (0 ; 0 ; 0), l'ensemble des points vérifiant ax + by + cz + d = 0 est un plan.
:::

::: exemple Du déterminant à l'équation
Reprenons A(1 ; 0 ; 2), u⃗(2 ; 1 ; 0), v⃗(0 ; 1 ; −1), avec AM⃗(x − 1 ; y ; z − 2) en première colonne.

1. (x − 1) × (1 × (−1) − 0 × 1) = −x + 1.
2. Avec le signe moins : −y × (2 × (−1) − 0 × 0) = 2y.
3. (z − 2) × (2 × 1 − 1 × 0) = 2z − 4.
4. La somme est nulle : −x + 2y + 2z − 3 = 0, soit x − 2y − 2z + 3 = 0.

:::

Une équation multipliée par un réel non nul décrit le même plan. Pour dessiner un plan, on peut chercher où il coupe les axes.

::: figure Le plan 2x + 3y + 4z − 12 = 0 : deux coordonnées nulles donnent chaque point d'axe
<svg viewBox="0 0 340 215">
<title>Le plan 2x + 3y + 4z − 12 = 0 coupe les axes en P(6 ; 0 ; 0), Q(0 ; 4 ; 0) et R(0 ; 0 ; 3)</title>
<polygon points="278.0,180.0 108.2,131.1 50.0,66.0" fill="#0f6e56" fill-opacity="0.16"/>
<line x1="278.0" y1="180.0" x2="108.2" y2="131.1" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="108.2" y1="131.1" x2="50.0" y2="66.0" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="50.0" y1="66.0" x2="278.0" y2="180.0" stroke="#0f6e56" stroke-width="2.2"/>
<line x1="50.0" y1="180.0" x2="278.0" y2="180.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="50.0" y1="180.0" x2="108.2" y2="131.1" stroke="#0f172a" stroke-width="1.7"/>
<line x1="50.0" y1="180.0" x2="50.0" y2="66.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="278.0" y1="180.0" x2="316.0" y2="180.0" stroke="#64748b" stroke-width="1.3"/>
<line x1="108.2" y1="131.1" x2="122.8" y2="118.9" stroke="#64748b" stroke-width="1.3"/>
<line x1="50.0" y1="66.0" x2="50.0" y2="31.8" stroke="#64748b" stroke-width="1.3"/>
<circle cx="50.0" cy="180.0" r="3.2" fill="#0f172a"/>
<text x="40.0" y="194.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text>
<circle cx="278.0" cy="180.0" r="3.2" fill="#0f172a"/>
<text x="278.0" y="198.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text>
<circle cx="108.2" cy="131.1" r="3.2" fill="#0f172a"/>
<text x="104.2" y="121.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text>
<circle cx="50.0" cy="66.0" r="3.2" fill="#0f172a"/>
<text x="38.0" y="70.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text>
<text x="326.0" y="184.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="132.8" y="116.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="50.0" y="26.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text>
</svg>
:::

Et pour les directions : un vecteur **non nul** (α ; β ; γ) dirige le plan quand aα + bβ + cγ = 0 (la constante d disparaît dans la différence de deux points du plan).

::: piege
**Erreur : oublier d, ou la trouver avec le mauvais signe.** Le point connu doit vérifier l'équation : pour 2x − y + z + d = 0 passant par (1 ; 0 ; 1), on a 3 + d = 0, donc d = −3 et non 3.
:::

::: verifie À toi : un plan particulier
Donne une équation du plan passant par A(4 ; −1 ; 5), dirigé par i⃗ et j⃗.

---

Les points du plan ont la même cote que A : z − 5 = 0.
:::

::: retenir
Plan ↔ ax + by + cz + d = 0 avec (a ; b ; c) ≠ (0 ; 0 ; 0). On l'obtient par dét(AM⃗, u⃗, v⃗) = 0.
:::

## 🚦 Positions relatives de droites et plans

Dans une salle, l'arête d'un mur et celle du plafond d'en face ne se rencontrent pas.
Sont-elles parallèles pour autant ?

**Une droite et un plan.** On remplace x, y, z de la droite dans l'équation du plan : il reste kα + m = 0.

| Cas | Position |
|---|---|
| k ≠ 0 | la droite coupe le plan en un point |
| k = 0 et m ≠ 0 | elle est strictement parallèle au plan |
| k = 0 et m = 0 | elle est incluse dans le plan |

**Deux droites** 𝒟(A, u⃗) et 𝒟′(B, v⃗) :

- u⃗ et v⃗ colinéaires : parallèles ; confondues si B est sur 𝒟, strictement parallèles sinon ;
- sinon, dét(AB⃗, u⃗, v⃗) = 0 : sécantes (coplanaires) ;
- sinon, dét(AB⃗, u⃗, v⃗) ≠ 0 : **non coplanaires** : aucun plan ne les contient toutes les deux.

::: figure Cube : (AB) et (EF) sont parallèles ; (AB) et (CG) ne sont ni parallèles ni sécantes
<svg viewBox="0 0 280 220">
<title>Cube ABCDEFGH : la droite (AB), la droite (EF) et la droite (CG)</title>
<line x1="40.0" y1="195.0" x2="170.0" y2="195.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="170.0" y1="195.0" x2="219.8" y2="153.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="219.8" y1="153.2" x2="89.8" y2="153.2" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="89.8" y1="153.2" x2="40.0" y2="195.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="40.0" y1="65.0" x2="170.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="170.0" y1="65.0" x2="219.8" y2="23.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="219.8" y1="23.2" x2="89.8" y2="23.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="89.8" y1="23.2" x2="40.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="40.0" y1="195.0" x2="40.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="170.0" y1="195.0" x2="170.0" y2="65.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="219.8" y1="153.2" x2="219.8" y2="23.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="89.8" y1="153.2" x2="89.8" y2="23.2" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="40.0" y1="195.0" x2="170.0" y2="195.0" stroke="#1d4ed8" stroke-width="3"/>
<line x1="40.0" y1="65.0" x2="170.0" y2="65.0" stroke="#0f6e56" stroke-width="3"/>
<line x1="219.8" y1="153.2" x2="219.8" y2="23.2" stroke="#b45309" stroke-width="3"/>
<circle cx="40.0" cy="195.0" r="3.2" fill="#0f172a"/>
<text x="30.0" y="209.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="170.0" cy="195.0" r="3.2" fill="#0f172a"/>
<text x="174.0" y="212.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="219.8" cy="153.2" r="3.2" fill="#0f172a"/>
<text x="232.8" y="158.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="89.8" cy="153.2" r="3.2" fill="#0f172a"/>
<text x="79.8" y="148.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="40.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="29.0" y="66.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="170.0" cy="65.0" r="3.2" fill="#0f172a"/>
<text x="160.0" y="59.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="219.8" cy="23.2" r="3.2" fill="#0f172a"/>
<text x="231.8" y="20.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="89.8" cy="23.2" r="3.2" fill="#0f172a"/>
<text x="85.8" y="14.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
</svg>
:::

Le plan qui contient 𝒟(A, u⃗) et qui est parallèle à 𝒟′(B, v⃗), lorsque u⃗ et v⃗ ne sont pas colinéaires, est 𝒫(A, u⃗, v⃗).

::: exemple Une droite, trois plans
𝒟 : x = 3 + α ; y = 1 − α ; z = α.

1. Avec x − y + z − 8 = 0 : 3α − 6 = 0, α = 2 : un point commun, (5 ; −1 ; 2).
2. Avec 2x + y − z − 3 = 0 : 4 = 0, impossible : strictement parallèle.
3. Avec x + 2y + z − 5 = 0 : 0 = 0 : 𝒟 est incluse dans le plan.

:::

Pour chercher le point commun à deux droites, on donne un **nom différent** à chaque paramètre, on résout deux équations, puis on contrôle la troisième.

::: exemple Deux droites sécantes
𝒟 : x = 1 + α ; y = 2 − α ; z = α et 𝒟′ : x = t ; y = −1 + t ; z = 3 − t.

1. (1 ; −1 ; 1) et (1 ; 1 ; −1) ne sont pas colinéaires.
2. 1 + α = t et 2 − α = −1 + t donnent α = 1 et t = 2.
3. Cotes : α = 1 et 3 − t = 1 ✓. Elles sont sécantes en (2 ; 1 ; 1).

:::

::: piege
**Erreur : « non parallèles, donc sécantes ».** Vrai dans le plan, pas dans l'espace : deux droites peuvent être non coplanaires.
:::

::: verifie À toi : sécantes ou non ?
𝒟 : x = α ; y = 0 ; z = 0. 𝒟′ : x = 1 ; y = t ; z = 1 (α, t réels).

---

Les directions (1 ; 0 ; 0) et (0 ; 1 ; 0) ne sont pas colinéaires, et z vaut 0 sur 𝒟, 1 sur 𝒟′ : aucun point commun. Elles sont non coplanaires.
:::

::: retenir
Droite et plan : on substitue. Deux droites : directeurs colinéaires (parallèles) ; sinon dét(AB⃗, u⃗, v⃗) nul (sécantes) ou non nul (non coplanaires).
:::

## ✂️ Intersection de deux plans

Deux pans d'un toit se rejoignent suivant une arête.
Comment la décrire à partir des équations des deux pans ?

::: propriete
Soit 𝒫 : ax + by + cz + d = 0 et 𝒬 : a′x + b′y + c′z + d′ = 0, deux plans. L'ensemble {ax + by + cz + d = 0 ; a′x + b′y + c′z + d′ = 0} est une droite si, et seulement si, les triplets (a ; b ; c) et (a′ ; b′ ; c′) **ne sont pas proportionnels**.

S'ils le sont, les plans sont confondus ou strictement parallèles.
:::

::: figure Deux plans sécants se coupent suivant une droite
<svg viewBox="0 0 340 230">
<title>Deux plans sécants P et Q et leur droite commune D</title>
<polygon points="30.0,150.0 238.0,150.0 297.8,99.9 89.8,99.9" fill="#1d4ed8" fill-opacity="0.13"/>
<polygon points="59.9,197.7 267.9,197.7 267.9,41.7 59.9,41.7" fill="#b45309" fill-opacity="0.16"/>
<line x1="30.0" y1="150.0" x2="238.0" y2="150.0" stroke="#1d4ed8" stroke-width="1.7"/>
<line x1="238.0" y1="150.0" x2="297.8" y2="99.9" stroke="#1d4ed8" stroke-width="1.7"/>
<line x1="297.8" y1="99.9" x2="267.6" y2="99.9" stroke="#1d4ed8" stroke-width="1.7"/>
<line x1="267.6" y1="99.9" x2="89.8" y2="99.9" stroke="#1d4ed8" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="89.8" y1="99.9" x2="59.9" y2="124.9" stroke="#1d4ed8" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="59.9" y1="124.9" x2="30.0" y2="150.0" stroke="#1d4ed8" stroke-width="1.7"/>
<line x1="59.9" y1="197.7" x2="267.9" y2="197.7" stroke="#b45309" stroke-width="1.7"/>
<line x1="267.9" y1="197.7" x2="267.9" y2="41.7" stroke="#b45309" stroke-width="1.7"/>
<line x1="267.9" y1="41.7" x2="59.9" y2="41.7" stroke="#b45309" stroke-width="1.7"/>
<line x1="59.9" y1="41.7" x2="59.9" y2="125.2" stroke="#b45309" stroke-width="1.7"/>
<line x1="59.9" y1="125.2" x2="59.9" y2="150.2" stroke="#b45309" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="59.9" y1="150.2" x2="59.9" y2="197.7" stroke="#b45309" stroke-width="1.7"/>
<line x1="59.9" y1="124.9" x2="267.9" y2="124.9" stroke="#0f172a" stroke-width="2.8"/>
<text x="217.2" y="144.0" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text>
<text x="79.5" y="58.7" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text>
<text x="281.9" y="128.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
</svg>
:::

On passe au paramétrique en prenant une coordonnée comme paramètre, puis en exprimant les deux autres.

::: exemple L'arête du toit
{x + y + z − 4 = 0 ; x − y + 3z − 2 = 0}. Les triplets (1 ; 1 ; 1) et (1 ; −1 ; 3) ne sont pas proportionnels.

1. En additionnant : 2x + 4z − 6 = 0, donc x = 3 − 2z.
2. Puis y = 4 − x − z = 1 + z.
3. Avec z = α : x = 3 − 2α ; y = 1 + α ; z = α.
4. Contrôle avec la seconde : 3 − 2α − 1 − α + 3α − 2 = 0 ✓.

:::

::: piege
**Erreur : croire que deux équations donnent toujours une droite.** {x + y + z = 1 ; 2x + 2y + 2z = 7} n'a aucun point : les plans sont strictement parallèles.
:::

::: verifie À toi : une droite à paramétrer
{x = 1 ; y − 2z = 0}.

---

x = 1 ; y = 2α ; z = α.
:::

::: retenir
Deux équations définissent une droite quand les triplets des coefficients de x, y, z ne sont pas proportionnels.
:::

## 🚩 Vecteur normal et équation cartésienne

Le repère devient orthonormé. Un panneau solaire est fixé sur un bras de direction connue, perpendiculaire à sa surface.
Comment en tirer l'équation du plan du panneau ?

::: propriete
- Soit n⃗ non nul : l'ensemble des points M tels que AM⃗ · n⃗ = 0 est le plan passant par A, de vecteur normal n⃗.
- Dans un repère **orthonormé**, si 𝒫 a pour équation ax + by + cz + d = 0, alors n⃗(a ; b ; c) est normal à 𝒫.
:::

::: figure M est dans le plan quand AM est orthogonal à n
<svg viewBox="0 0 340 190">
<title>Plan passant par A de vecteur normal n : le vecteur AM est orthogonal à n</title>
<polygon points="40.0,160.0 264.0,160.0 319.8,113.2 95.8,113.2" fill="#0f6e56" fill-opacity="0.12"/>
<line x1="40.0" y1="160.0" x2="264.0" y2="160.0" stroke="#64748b" stroke-width="1.3"/>
<line x1="264.0" y1="160.0" x2="319.8" y2="113.2" stroke="#64748b" stroke-width="1.3"/>
<line x1="319.8" y1="113.2" x2="95.8" y2="113.2" stroke="#64748b" stroke-width="1.3"/>
<line x1="95.8" y1="113.2" x2="40.0" y2="160.0" stroke="#64748b" stroke-width="1.3"/>
<line x1="140.7" y1="136.6" x2="249.7" y2="143.8" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="140.7" y1="136.6" x2="140.7" y2="47.0" stroke="#b45309" stroke-width="2.4"/>
<line x1="156.0" y1="137.6" x2="156.0" y2="120.8" stroke="#0f172a" stroke-width="1.2"/>
<line x1="156.0" y1="120.8" x2="140.7" y2="119.8" stroke="#0f172a" stroke-width="1.2"/>
<polygon points="249.7,143.8 239.4,147.3 240.0,139.0" fill="#1d4ed8"/>
<polygon points="140.7,47.0 144.9,57.0 136.5,57.0" fill="#b45309"/>
<circle cx="140.7" cy="136.6" r="3.2" fill="#0f172a"/>
<text x="131.7" y="150.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="249.7" cy="143.8" r="3.2" fill="#0f172a"/>
<text x="259.7" y="155.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
<text x="128.7" y="55.0" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text>
</svg>
:::

Ainsi, avec n⃗(a ; b ; c), l'équation s'écrit a(x − x₀) + b(y − y₀) + c(z − z₀) = 0. Si l'on connaît trois points A, B, C non alignés, on cherche n⃗ orthogonal à AB⃗ et à AC⃗ : deux équations, puis on choisit une composante.

::: exemple Deux façons de trouver une équation

1. Plan passant par A(2 ; −1 ; 1), de vecteur normal n⃗(3 ; 1 ; −2) : 3(x − 2) + (y + 1) − 2(z − 1) = 0, soit 3x + y − 2z − 3 = 0.
2. Plan (ABC), A(1 ; 0 ; 1), B(2 ; 1 ; 1), C(0 ; 2 ; 2). On a AB⃗(1 ; 1 ; 0) et AC⃗(−1 ; 2 ; 1).
3. n⃗(a ; b ; c) vérifie a + b = 0 et −a + 2b + c = 0 : avec a = 1, b = −1 et c = 3.
4. (x − 1) − y + 3(z − 1) = 0, soit x − y + 3z − 4 = 0.

:::

::: piege
**Erreur : lire un vecteur normal dans un repère quelconque.** Le triplet (a ; b ; c) n'est garanti normal que si le repère est orthonormé. Et un vecteur normal ne dirige pas le plan : il lui est orthogonal.
:::

::: verifie À toi : un plan par l'origine
Repère orthonormé : plan passant par O, de vecteur normal (0 ; 2 ; −1).

---

2y − z = 0.
:::

::: retenir
Repère orthonormé : ax + by + cz + d = 0 a pour vecteur normal (a ; b ; c) ; par A, a(x − x₀) + b(y − y₀) + c(z − z₀) = 0.
:::

## 🏛️ Plans parallèles, plans perpendiculaires, plan médiateur

Les étages d'un immeuble sont parallèles entre eux et les cloisons sont perpendiculaires au plancher.
Que disent les équations de ces positions ?

Le repère est orthonormé ; n⃗ et n′⃗ sont des vecteurs normaux à 𝒫 et 𝒬. Le plan médiateur de [AB] est l'ensemble des points M tels que MA = MB (chapitre 16).

| Position | Condition |
|---|---|
| 𝒫 et 𝒬 parallèles (éventuellement confondus) | n⃗ et n′⃗ colinéaires |
| 𝒫 et 𝒬 perpendiculaires | n⃗ · n′⃗ = 0 |
| plan médiateur de [AB], A ≠ B | passe par le milieu de [AB], normal à AB⃗ |

::: exemple Les trois situations

1. Le plan parallèle à 2x − 3y + z − 7 = 0 passant par (1 ; 1 ; 1) a une équation 2x − 3y + z + d = 0, avec d = 0.
2. x + 2y − z + 1 = 0 et 3x − y + z = 0 sont perpendiculaires : 3 − 2 − 1 = 0.
3. A(3 ; −1 ; 2), B(−1 ; 3 ; 4) : le milieu est (1 ; 1 ; 3) et AB⃗(−4 ; 4 ; 2) = 2 × (−2 ; 2 ; 1). Le plan médiateur est −2x + 2y + z − 3 = 0.

:::

Par un point passe **une infinité** de plans perpendiculaires à un plan donné, mais un seul plan parallèle.

::: piege
**Erreur : confondre les deux conditions.** Des normales colinéaires donnent des plans parallèles ; le produit scalaire nul donne des plans perpendiculaires.
:::

::: verifie À toi : quelle position ?
x − y + 4 = 0 et x + y − 1 = 0, repère orthonormé.

---

(1 ; −1 ; 0) · (1 ; 1 ; 0) = 0 : les plans sont perpendiculaires.
:::

::: retenir
Parallèles : normales colinéaires. Perpendiculaires : n⃗ · n′⃗ = 0. Médiateur : par le milieu, de normale AB⃗.
:::

## 🎯 Perpendiculaire à un plan, projeté orthogonal et distance

Un ballon est tenu au-dessus d'une pente plane.
Quelle est la plus petite longueur de corde qui le relierait au sol ?

La droite passant par A et perpendiculaire à 𝒫 est dirigée par un vecteur normal n⃗ de 𝒫. Elle perce 𝒫 en H, le **projeté orthogonal** de A sur 𝒫. La longueur AH est la **distance de A au plan** : pour tout autre point K de 𝒫, AK > AH. Le **symétrique** de A par rapport à 𝒫 est le point A′ tel que H soit le milieu de [AA′].

::: figure Le triangle AHK est rectangle en H
<svg viewBox="0 0 340 200">
<title>A, son projeté orthogonal H sur le plan P et un autre point K de P : AH est plus court que AK</title>
<polygon points="40.0,172.0 275.2,172.0 331.0,125.2 95.8,125.2" fill="#0f6e56" fill-opacity="0.12"/>
<line x1="40.0" y1="172.0" x2="275.2" y2="172.0" stroke="#64748b" stroke-width="1.3"/>
<line x1="275.2" y1="172.0" x2="331.0" y2="125.2" stroke="#64748b" stroke-width="1.3"/>
<line x1="331.0" y1="125.2" x2="95.8" y2="125.2" stroke="#64748b" stroke-width="1.3"/>
<line x1="95.8" y1="125.2" x2="40.0" y2="172.0" stroke="#64748b" stroke-width="1.3"/>
<line x1="149.7" y1="44.0" x2="149.7" y2="150.4" stroke="#b45309" stroke-width="2.6"/>
<line x1="149.7" y1="44.0" x2="245.4" y2="159.4" stroke="#1d4ed8" stroke-width="2"/>
<line x1="149.7" y1="150.4" x2="245.4" y2="159.4" stroke="#64748b" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="164.3" y1="151.8" x2="164.3" y2="135.0" stroke="#0f172a" stroke-width="1.2"/>
<line x1="164.3" y1="135.0" x2="149.7" y2="133.6" stroke="#0f172a" stroke-width="1.2"/>
<circle cx="149.7" cy="44.0" r="3.2" fill="#0f172a"/>
<text x="138.7" y="44.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="149.7" cy="150.4" r="3.2" fill="#0f172a"/>
<text x="137.7" y="158.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<circle cx="245.4" cy="159.4" r="3.2" fill="#0f172a"/>
<text x="256.4" y="169.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text>
<text x="59.6" y="165.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text>
</svg>
:::

La méthode : écrire la droite (AH), remplacer dans l'équation du plan pour trouver t, puis H et AH = |t| × ‖n⃗‖.

Pour un point A et une droite 𝒟 : le plan passant par A et perpendiculaire à 𝒟 (son vecteur normal est un directeur de 𝒟) coupe 𝒟 en H. AH est la **distance de A à la droite**.

::: exemple Distance d'un point à un plan
𝒫 : x + 2y − 2z + 4 = 0 et A(4 ; 3 ; −2), repère orthonormé.

1. (AH) : x = 4 + t ; y = 3 + 2t ; z = −2 − 2t.
2. Dans 𝒫 : (4 + t) + 2(3 + 2t) − 2(−2 − 2t) + 4 = 18 + 9t = 0, donc t = −2.
3. H(2 ; −1 ; 2), et AH = |−2| × ‖n⃗‖ = 2 × 3 = 6.

:::

::: exemple Distance d'un point à une droite
𝒟 : x = 1 + t ; y = 2t ; z = −1 + t, et A(4 ; 0 ; 2).

1. Plan passant par A, normal à (1 ; 2 ; 1) : x + 2y + z − 6 = 0.
2. Dans ce plan : (1 + t) + 4t + (−1 + t) − 6 = 0, donc t = 1 et H(2 ; 2 ; 0).
3. AH = √(4 + 4 + 4) = 2√3.

:::

::: piege
**Erreur : prendre le paramètre pour la distance.** La distance est AH, donc |t| × ‖n⃗‖. Ci-dessus, |t| = 2 alors que AH = 6.
:::

::: verifie À toi : une distance simple
Repère orthonormé : distance de A(2 ; 7 ; −1) au plan z = 3.

---

H(2 ; 7 ; 3), donc AH = 4.
:::

::: retenir
H : intersection de 𝒫 et de la perpendiculaire passant par A ; la distance de A à 𝒫 est AH = |t| × ‖n⃗‖. Pour une droite, H est dans le plan perpendiculaire passant par A.
:::
