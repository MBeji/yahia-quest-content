# 🧭 Vecteurs de l'espace — trois directions au lieu de deux

> 💡 «Dans le plan, deux vecteurs bien choisis suffisent à tout repérer ; dans l'espace, il en faut un troisième.»

Tu connais les vecteurs du plan : égalité, somme, produit par un réel, composantes. Ils gardent les mêmes règles dans l'espace. La nouveauté : des points qui ne sont pas tous dans un même plan. Huit notions. On note ℰ l'ensemble des points de l'espace.

Dans tout le chapitre, ABCDEFGH est un parallélépipède : ses faces sont des parallélogrammes, et AE⃗ = BF⃗ = CG⃗ = DH⃗. Sur les figures, les segments cachés sont en pointillés.

## 📦 Vecteurs de l'espace

Un monte-charge part de A et monte jusqu'à E. Un second part de C et monte jusqu'à G, de la même hauteur. Les points de départ diffèrent.
Que partagent les deux déplacements ?

::: definition
Les bipoints (A, B) et (D, C) représentent **un même vecteur**, noté AB⃗ ou DC⃗, lorsque les segments [AC] et [BD] ont le même milieu. Les bipoints (M, M) représentent le **vecteur nul** 0⃗.

La **norme** de u⃗ = AB⃗ est la longueur ‖u⃗‖ = AB.
:::

Si A, B et C ne sont pas alignés, AB⃗ = DC⃗ équivaut à : ABCD est un parallélogramme. Et pour tout point O et tout vecteur u⃗, il existe un unique point M tel que OM⃗ = u⃗.

::: figure Quatre flèches de même direction, de même sens et de même longueur : un seul et même vecteur
<svg viewBox="0 0 300 230">
<title>Parallélépipède ABCDEFGH et ses quatre arêtes AE, BF, CG, DH orientées vers le haut</title>
<line x1="34.0" y1="205.0" x2="196.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="249.8" y2="159.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="159.9" x2="87.8" y2="159.9" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="87.8" y1="159.9" x2="34.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="80.8" x2="196.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="80.8" x2="249.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="35.7" x2="87.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="87.8" y1="35.7" x2="34.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="34.0" y1="205.0" x2="34.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="196.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="159.9" x2="249.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="87.8" y1="159.9" x2="87.8" y2="35.7" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="205.0" x2="34.0" y2="80.8" stroke="#0f6e56" stroke-width="2.4"/>
<line x1="196.0" y1="205.0" x2="196.0" y2="80.8" stroke="#0f6e56" stroke-width="2.4"/>
<line x1="249.8" y1="159.9" x2="249.8" y2="35.7" stroke="#0f6e56" stroke-width="2.4"/>
<line x1="87.8" y1="159.9" x2="87.8" y2="35.7" stroke="#0f6e56" stroke-width="2.4" stroke-dasharray="5 4"/>
<polygon points="34.0,80.8 38.2,90.8 29.8,90.8" fill="#0f6e56"/>
<polygon points="196.0,80.8 200.2,90.8 191.8,90.8" fill="#0f6e56"/>
<polygon points="249.8,35.7 254.0,45.7 245.6,45.7" fill="#0f6e56"/>
<polygon points="87.8,35.7 92.0,45.7 83.6,45.7" fill="#0f6e56"/>
<circle cx="34.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="25.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="196.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="201.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="249.8" cy="159.9" r="3.2" fill="#0f172a"/>
<text x="262.8" y="164.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="87.8" cy="159.9" r="3.2" fill="#0f172a"/>
<text x="77.8" y="154.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="34.0" cy="80.8" r="3.2" fill="#0f172a"/>
<text x="23.0" y="81.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="196.0" cy="80.8" r="3.2" fill="#0f172a"/>
<text x="187.0" y="73.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="249.8" cy="35.7" r="3.2" fill="#0f172a"/>
<text x="261.8" y="32.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="87.8" cy="35.7" r="3.2" fill="#0f172a"/>
<text x="83.8" y="26.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
</svg>
:::

::: exemple Les quatre arêtes « parallèles » à [AB]

1. ABCD est un parallélogramme, donc AB⃗ = DC⃗.
2. ABFE est un parallélogramme, donc AB⃗ = EF⃗.
3. DCGH aussi, donc DC⃗ = HG⃗.
4. Ainsi AB⃗ = DC⃗ = EF⃗ = HG⃗, alors que les quatre arêtes ne sont pas dans un même plan.

:::

::: piege
**Erreur : conclure à l'égalité à partir des longueurs.** Dans un cube, AB = AD, mais AB⃗ ≠ AD⃗ : les directions diffèrent. L'égalité AB⃗ = DC⃗ demande aussi l'ordre des lettres : on lit ABCD, et non ABDC.
:::

::: verifie À toi : retrouver le point
Quel sommet M du parallélépipède vérifie EM⃗ = BC⃗ ?

---

ADHE est un parallélogramme et BC⃗ = AD⃗ = EH⃗ : le point M est H.
:::

::: retenir
AB⃗ = DC⃗ ⇔ [AC] et [BD] ont le même milieu ; si A, B, C ne sont pas alignés, cela veut dire que ABCD est un parallélogramme. ‖AB⃗‖ = AB.
:::

## ➕ Additionner et opposer

On va de A à B, puis de B à C, puis on monte jusqu'à G.
Quel déplacement unique résume les trois ?

::: propriete
- **Relation de Chasles** : pour tous points A, B, C de l'espace, AB⃗ + BC⃗ = AC⃗.
- **Parallélogramme** : si A, B, C ne sont pas alignés, ABCD est un parallélogramme si, et seulement si, AB⃗ + AD⃗ = AC⃗.
- u⃗ + v⃗ = v⃗ + u⃗, (u⃗ + v⃗) + w⃗ = u⃗ + (v⃗ + w⃗) et u⃗ + 0⃗ = u⃗.
- Tout vecteur u⃗ a un unique **opposé** −u⃗, tel que u⃗ + (−u⃗) = 0⃗. L'opposé de AB⃗ est BA⃗. On pose u⃗ − v⃗ = u⃗ + (−v⃗).
:::

::: figure En bleu, les trois étapes ; en orange, leur somme AG⃗, qui traverse le solide
<svg viewBox="0 0 320 230">
<title>Parallélépipède : chemin de A à B, puis à C, puis à G, et le vecteur AG</title>
<line x1="34.0" y1="205.0" x2="196.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="262.2" y2="149.5" stroke="#0f172a" stroke-width="1.7"/>
<line x1="262.2" y1="149.5" x2="100.2" y2="149.5" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="100.2" y1="149.5" x2="34.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="102.4" x2="196.0" y2="102.4" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="102.4" x2="262.2" y2="46.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="262.2" y1="46.9" x2="100.2" y2="46.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="100.2" y1="46.9" x2="34.0" y2="102.4" stroke="#0f172a" stroke-width="1.7"/>
<line x1="34.0" y1="205.0" x2="34.0" y2="102.4" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="196.0" y2="102.4" stroke="#0f172a" stroke-width="1.7"/>
<line x1="262.2" y1="149.5" x2="262.2" y2="46.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="100.2" y1="149.5" x2="100.2" y2="46.9" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="205.0" x2="196.0" y2="205.0" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="196.0" y1="205.0" x2="262.2" y2="149.5" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="262.2" y1="149.5" x2="262.2" y2="46.9" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="34.0" y1="205.0" x2="262.2" y2="46.9" stroke="#b45309" stroke-width="2.4" stroke-dasharray="5 4"/>
<polygon points="196.0,205.0 186.0,209.2 186.0,200.8" fill="#1d4ed8"/>
<polygon points="262.2,149.5 257.2,159.1 251.8,152.7" fill="#1d4ed8"/>
<polygon points="262.2,46.9 266.4,56.9 258.0,56.9" fill="#1d4ed8"/>
<polygon points="262.2,46.9 256.4,56.0 251.6,49.1" fill="#b45309"/>
<circle cx="34.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="25.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="196.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="201.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="262.2" cy="149.5" r="3.2" fill="#0f172a"/>
<text x="275.2" y="154.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="100.2" cy="149.5" r="3.2" fill="#0f172a"/>
<text x="90.2" y="144.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="34.0" cy="102.4" r="3.2" fill="#0f172a"/>
<text x="23.0" y="103.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="196.0" cy="102.4" r="3.2" fill="#0f172a"/>
<text x="208" y="118" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="262.2" cy="46.9" r="3.2" fill="#0f172a"/>
<text x="274.2" y="43.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="100.2" cy="46.9" r="3.2" fill="#0f172a"/>
<text x="96.2" y="37.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
</svg>
:::

::: exemple La diagonale du parallélépipède

Simplifions AB⃗ + AD⃗ + AE⃗.

1. ABCD est un parallélogramme : AB⃗ + AD⃗ = AC⃗.
2. AE⃗ = CG⃗, donc AC⃗ + AE⃗ = AC⃗ + CG⃗.
3. Par Chasles, AC⃗ + CG⃗ = AG⃗. Ainsi AB⃗ + AD⃗ + AE⃗ = AG⃗.

:::

::: piege
**Erreur : lire AB⃗ − AD⃗ comme BD⃗.** AB⃗ − AD⃗ = AB⃗ + DA⃗ = DA⃗ + AB⃗ = DB⃗. C'est le vecteur qui va de la seconde extrémité vers la première.
:::

::: verifie À toi : une somme dispersée
Simplifie FE⃗ + AD⃗ + BF⃗.

---

FE⃗ = BA⃗ et BF⃗ = DH⃗. La somme est BA⃗ + AD⃗ + DH⃗ = BH⃗.
:::

::: retenir
Chasles : AB⃗ + BC⃗ = AC⃗. Opposé : −AB⃗ = BA⃗. Différence d'origine commune : AB⃗ − AD⃗ = DB⃗.
:::

## ✖️ Multiplier par un réel

Sur la droite (AB), on veut le point situé trois fois plus loin de A que B, mais de l'autre côté.
Comment l'écrire avec AB⃗ ?

::: definition
Soit u⃗ = OA⃗ un vecteur non nul et α un réel. **αu⃗** est le vecteur OM⃗, où M est le point de la droite (OA) d'abscisse α dans le repère (O, A). On pose α0⃗ = 0⃗.

Ainsi, pour A ≠ B : AM⃗ = αAB⃗ équivaut à dire que M est sur (AB), avec l'abscisse α dans le repère (A, B).
:::

Le point cherché vérifie AM⃗ = −3AB⃗.

::: propriete
Pour tous vecteurs u⃗, v⃗ et tous réels α, β :
- (α + β)u⃗ = αu⃗ + βu⃗ ; α(βu⃗) = (αβ)u⃗ ; α(u⃗ + v⃗) = αu⃗ + αv⃗ ;
- 1u⃗ = u⃗ ; (−α)u⃗ = −(αu⃗) ;
- αu⃗ = 0⃗ si, et seulement si, α = 0 ou u⃗ = 0⃗ ;
- ‖αu⃗‖ = |α| × ‖u⃗‖.
:::

La dernière règle vient de la définition : α est l'abscisse de M, donc OM = |α| × OA.

**Centre de gravité.** Soit ABC un triangle, J le milieu de [BC] et G son centre de gravité. Alors AG⃗ = (2/3)AJ⃗, GA⃗ + GB⃗ + GC⃗ = 0⃗, et pour tout point M de l'espace MA⃗ + MB⃗ + MC⃗ = 3MG⃗.

::: figure G est aux deux tiers de la médiane [BI] du triangle BCD ; en orange, le vecteur AG⃗
<svg viewBox="0 -8 300 253">
<title>Tétraèdre ABCD : I milieu de CD, G centre de gravité du triangle BCD</title>
<line x1="141.4" y1="16.9" x2="36.0" y2="175.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="141.4" y1="16.9" x2="127.3" y2="212.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="141.4" y1="16.9" x2="284.0" y2="175.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="36.0" y1="175.0" x2="127.3" y2="212.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="127.3" y1="212.9" x2="284.0" y2="175.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="36.0" y1="175.0" x2="284.0" y2="175.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="36.0" y1="175.0" x2="205.6" y2="193.9" stroke="#1d4ed8" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="141.4" y1="16.9" x2="149.1" y2="187.6" stroke="#b45309" stroke-width="2.4" stroke-dasharray="5 4"/>
<polygon points="149.1,187.6 144.5,177.8 152.8,177.4" fill="#b45309"/>
<circle cx="141.4" cy="16.9" r="3.2" fill="#0f172a"/>
<text x="141.4" y="7.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="36.0" cy="175.0" r="3.2" fill="#0f172a"/>
<text x="25.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="127.3" cy="212.9" r="3.2" fill="#0f172a"/>
<text x="127.3" y="230.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="284.0" cy="175.0" r="3.2" fill="#0f172a"/>
<text x="295.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="205.6" cy="193.9" r="3.2" fill="#1d4ed8"/>
<text x="214.6" y="208.9" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<circle cx="149.1" cy="187.6" r="3.2" fill="#b45309"/>
<text x="152.1" y="204.6" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
</svg>
:::

::: exemple Trois arêtes et un centre de gravité

ABCD est un tétraèdre et G le centre de gravité de BCD. Réduisons AB⃗ + AC⃗ + AD⃗.

1. La relation MB⃗ + MC⃗ + MD⃗ = 3MG⃗ vaut pour tout point M, même hors du plan (BCD).
2. Pour M = A : AB⃗ + AC⃗ + AD⃗ = 3AG⃗.

:::

::: piege
**Erreur : sortir le signe de la norme.** ‖−4u⃗‖ = 4‖u⃗‖ : une norme n'est jamais négative. De même, 2(u⃗ + v⃗) = 2u⃗ + 2v⃗ : le coefficient porte sur les deux vecteurs.
:::

::: verifie À toi : réduire
Simplifie 3(u⃗ − 2v⃗) − (u⃗ − 5v⃗).

---

3u⃗ − 6v⃗ − u⃗ + 5v⃗ = 2u⃗ − v⃗.
:::

::: retenir
AM⃗ = αAB⃗ (A ≠ B) : M est sur (AB), d'abscisse α. ‖αu⃗‖ = |α| × ‖u⃗‖. G centre de gravité de ABC : MA⃗ + MB⃗ + MC⃗ = 3MG⃗.
:::

## 📏 Colinéarité, droites et alignement

Trois balises A, K, L ont été posées dans un hangar.
Comment savoir, sans règle ni visée, si elles sont alignées ?

::: definition
Deux vecteurs sont **colinéaires** si l'un est le produit de l'autre par un réel.

Pour u⃗ ≠ 0⃗, l'ensemble des points M tels que AM⃗ et u⃗ soient colinéaires est la droite **𝒟(A, u⃗)**, passant par A et de vecteur directeur u⃗. Le couple (A, u⃗) est un **repère cartésien** de la droite : M ∈ 𝒟(A, u⃗) si, et seulement si, il existe un unique réel α tel que AM⃗ = αu⃗.
:::

::: propriete
- Pour u⃗ et v⃗ non nuls : 𝒟(A, u⃗) est parallèle à 𝒟(B, v⃗) si, et seulement si, u⃗ et v⃗ sont colinéaires.
- Les points A, B, C sont alignés si, et seulement si, AB⃗ et AC⃗ sont colinéaires.
:::

::: figure Le point L, défini par ses trois composantes le long des arêtes, tombe sur la droite (AK)
<svg viewBox="0 0 380 250">
<title>Parallélépipède : K centre de la face BCGF et L tel que AL = 2 AK</title>
<line x1="22.0" y1="228.0" x2="160.0" y2="228.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="160.0" y1="228.0" x2="205.8" y2="189.6" stroke="#0f172a" stroke-width="1.7"/>
<line x1="205.8" y1="189.6" x2="67.8" y2="189.6" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="67.8" y1="189.6" x2="22.0" y2="228.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="22.0" y1="122.2" x2="160.0" y2="122.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="160.0" y1="122.2" x2="205.8" y2="83.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="205.8" y1="83.8" x2="67.8" y2="83.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="67.8" y1="83.8" x2="22.0" y2="122.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="22.0" y1="228.0" x2="22.0" y2="122.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="160.0" y1="228.0" x2="160.0" y2="122.2" stroke="#0f172a" stroke-width="1.7"/>
<line x1="205.8" y1="189.6" x2="205.8" y2="83.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="67.8" y1="189.6" x2="67.8" y2="83.8" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="22.0" y1="228.0" x2="182.9" y2="155.9" stroke="#b45309" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="182.9" y1="155.9" x2="343.8" y2="83.8" stroke="#b45309" stroke-width="2.2"/>
<circle cx="22.0" cy="228.0" r="3.2" fill="#0f172a"/>
<text x="13.0" y="243.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="160.0" cy="228.0" r="3.2" fill="#0f172a"/>
<text x="165.0" y="245.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="205.8" cy="189.6" r="3.2" fill="#0f172a"/>
<text x="218.8" y="194.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="67.8" cy="189.6" r="3.2" fill="#0f172a"/>
<text x="57.8" y="184.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="22.0" cy="122.2" r="3.2" fill="#0f172a"/>
<text x="11.0" y="123.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="160.0" cy="122.2" r="3.2" fill="#0f172a"/>
<text x="151.0" y="115.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="205.8" cy="83.8" r="3.2" fill="#0f172a"/>
<text x="217.8" y="80.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="67.8" cy="83.8" r="3.2" fill="#0f172a"/>
<text x="63.8" y="74.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<circle cx="182.9" cy="155.9" r="3.2" fill="#b45309"/>
<text x="180.9" y="172.9" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text>
<circle cx="343.8" cy="83.8" r="3.2" fill="#b45309"/>
<text x="354.8" y="79.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text>
</svg>
:::

::: exemple Prouver un alignement

K est le centre de la face BCGF et AL⃗ = 2AB⃗ + AD⃗ + AE⃗. Montrons que A, K, L sont alignés.

1. K est le milieu de [BG], donc AK⃗ = AB⃗ + (1/2)BG⃗.
2. BG⃗ = BC⃗ + CG⃗ = AD⃗ + AE⃗, donc AK⃗ = AB⃗ + (1/2)AD⃗ + (1/2)AE⃗.
3. Ainsi AL⃗ = 2AK⃗ : les vecteurs sont colinéaires, et A, K, L sont alignés.

:::

::: piege
**Erreur : croire que « parallèles » veut dire « sans point commun ».** Dans ce chapitre, deux droites confondues sont parallèles. Des directeurs colinéaires donnent des droites parallèles ; pour qu'elles soient **strictement** parallèles, il faut en plus un point de l'une hors de l'autre.
:::

::: verifie À toi : deux milieux
M est le milieu de [AB] et N celui de [CD]. Les droites (MN) et (EH) sont-elles parallèles ?

---

ABCD est un parallélogramme : MN⃗ = AD⃗. Or EH⃗ = AD⃗, donc MN⃗ = EH⃗ et les droites sont parallèles (strictement : M n'est pas sur (EH)).
:::

::: retenir
Colinéaires : l'un est un multiple de l'autre. A, B, C alignés ⇔ AB⃗ et AC⃗ colinéaires. Directeurs colinéaires ⇔ droites parallèles, éventuellement confondues.
:::

## 🧩 Combinaisons linéaires et plans

Avec deux directions non colinéaires, on atteint tous les points d'un sol plat.
Une troisième direction permet-elle toujours d'en sortir ?

::: definition
w⃗ est une **combinaison linéaire** de u⃗ et v⃗ s'il existe deux réels α, β tels que w⃗ = αu⃗ + βv⃗. La famille {u⃗, v⃗, w⃗} est **liée** (les vecteurs sont linéairement dépendants) lorsque l'un des trois est combinaison linéaire des deux autres.
:::

::: propriete
- Si u⃗ et v⃗ ne sont pas colinéaires, l'ensemble des points M tels que AM⃗ soit combinaison linéaire de u⃗ et v⃗ est un plan, noté **𝒫(A, u⃗, v⃗)**. M appartient à ce plan si, et seulement si, il existe un unique couple (x ; y) tel que AM⃗ = xu⃗ + yv⃗.
- Quatre points O, A, B, C sont coplanaires si, et seulement si, la famille {OA⃗, OB⃗, OC⃗} est liée.
:::

::: figure La section du solide par le plan (ACI) : [IJ] est parallèle à [AC], et J est dans ce plan
<svg viewBox="0 0 300 230">
<title>Parallélépipède coupé par le plan passant par A, C et I : la section est le trapèze ACJI</title>
<polygon points="34.0,205.0 249.8,159.9 222.9,58.2 115.0,80.8" fill="#0f6e56" fill-opacity="0.14"/>
<line x1="34.0" y1="205.0" x2="196.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="249.8" y2="159.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="159.9" x2="87.8" y2="159.9" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="87.8" y1="159.9" x2="34.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="80.8" x2="196.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="80.8" x2="249.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="35.7" x2="87.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="87.8" y1="35.7" x2="34.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="34.0" y1="205.0" x2="34.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="196.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="159.9" x2="249.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="87.8" y1="159.9" x2="87.8" y2="35.7" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="205.0" x2="249.8" y2="159.9" stroke="#0f6e56" stroke-width="2.4" stroke-dasharray="5 4"/>
<line x1="115.0" y1="80.8" x2="222.9" y2="58.2" stroke="#0f6e56" stroke-width="2.4"/>
<line x1="34.0" y1="205.0" x2="115.0" y2="80.8" stroke="#0f6e56" stroke-width="2.4"/>
<line x1="249.8" y1="159.9" x2="222.9" y2="58.2" stroke="#0f6e56" stroke-width="2.4"/>
<circle cx="34.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="25.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="196.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="201.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="249.8" cy="159.9" r="3.2" fill="#0f172a"/>
<text x="262.8" y="164.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="87.8" cy="159.9" r="3.2" fill="#0f172a"/>
<text x="77.8" y="154.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="34.0" cy="80.8" r="3.2" fill="#0f172a"/>
<text x="23.0" y="81.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="249.8" cy="35.7" r="3.2" fill="#0f172a"/>
<text x="261.8" y="32.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="87.8" cy="35.7" r="3.2" fill="#0f172a"/>
<text x="83.8" y="26.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<circle cx="196.0" cy="80.8" r="3.2" fill="#0f172a"/>
<text x="184.0" y="96.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="115.0" cy="80.8" r="3.2" fill="#0f6e56"/>
<text x="112.0" y="72.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text>
<circle cx="222.9" cy="58.2" r="3.2" fill="#0f6e56"/>
<text x="235.9" y="65.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text>
</svg>
:::

::: exemple Une section du parallélépipède

I est le milieu de [EF] et J celui de [FG]. Le plan (ACI) passe-t-il par J ?

1. Dans le triangle EFG, IJ⃗ = (1/2)EG⃗. Or EG⃗ = AC⃗.
2. Donc AJ⃗ = AI⃗ + IJ⃗ = AI⃗ + (1/2)AC⃗ : AJ⃗ est combinaison linéaire de AI⃗ et AC⃗.
3. J appartient au plan (ACI). La section du solide par ce plan est le trapèze ACJI, car (IJ) ∥ (AC).

:::

::: piege
**Erreur : croire qu'une famille liée contient deux vecteurs colinéaires.** Si u⃗ et v⃗ ne sont pas colinéaires, la famille {u⃗, v⃗, u⃗ − v⃗} est liée, et pourtant aucune de ses paires n'est colinéaire.
:::

::: verifie À toi : liée ou non ?
La famille {AB⃗, AD⃗, EG⃗} est-elle liée ?

---

Oui : EG⃗ = AC⃗ = AB⃗ + AD⃗.
:::

::: retenir
u⃗, v⃗ non colinéaires : M ∈ 𝒫(A, u⃗, v⃗) ⇔ il existe x, y tels que AM⃗ = xu⃗ + yv⃗. Quatre points O, A, B, C coplanaires ⇔ {OA⃗, OB⃗, OC⃗} liée.
:::

## 🪟 Parallélisme avec un plan

Une poutre et un plancher ne se touchent pas sur le dessin.
Comment prouver qu'ils sont vraiment parallèles ?

::: propriete
Soit v⃗ et w⃗ non colinéaires et u⃗ non nul. La droite 𝒟(A, u⃗) est **parallèle au plan** 𝒫(B, v⃗, w⃗) si, et seulement si, {u⃗, v⃗, w⃗} est liée. (La droite peut être contenue dans le plan.)
:::

::: propriete
Soit u⃗ et v⃗ non colinéaires, u′⃗ et v′⃗ non colinéaires. Les plans 𝒫(A, u⃗, v⃗) et 𝒫(B, u′⃗, v′⃗) sont **parallèles** si, et seulement si, les deux familles {u⃗, v⃗, u′⃗} et {u⃗, v⃗, v′⃗} sont liées. (Ils peuvent être confondus.)
:::

::: figure En orange, PQ⃗ ; en bleu, les deux directions BC⃗ et AD⃗ qui suffisent à l'écrire
<svg viewBox="0 -8 300 253">
<title>Tétraèdre ABCD : P sur AB au quart à partir de A, Q sur DC au quart à partir de D</title>
<line x1="141.4" y1="16.9" x2="36.0" y2="175.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="141.4" y1="16.9" x2="127.3" y2="212.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="141.4" y1="16.9" x2="284.0" y2="175.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="36.0" y1="175.0" x2="127.3" y2="212.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="127.3" y1="212.9" x2="284.0" y2="175.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="36.0" y1="175.0" x2="284.0" y2="175.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="36.0" y1="175.0" x2="127.3" y2="212.9" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="141.4" y1="16.9" x2="284.0" y2="175.0" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="115.0" y1="56.4" x2="244.8" y2="184.5" stroke="#b45309" stroke-width="2.4" stroke-dasharray="5 4"/>
<polygon points="127.3,212.9 116.5,212.9 119.7,205.2" fill="#1d4ed8"/>
<polygon points="284.0,175.0 274.2,170.4 280.4,164.8" fill="#1d4ed8"/>
<polygon points="244.8,184.5 234.7,180.5 240.6,174.5" fill="#b45309"/>
<circle cx="141.4" cy="16.9" r="3.2" fill="#0f172a"/>
<text x="141.4" y="7.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="36.0" cy="175.0" r="3.2" fill="#0f172a"/>
<text x="25.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="127.3" cy="212.9" r="3.2" fill="#0f172a"/>
<text x="127.3" y="230.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="284.0" cy="175.0" r="3.2" fill="#0f172a"/>
<text x="295.0" y="180.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="115.0" cy="56.4" r="3.2" fill="#b45309"/>
<text x="105.0" y="56.4" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text>
<circle cx="244.8" cy="184.5" r="3.2" fill="#b45309"/>
<text x="251.8" y="200.5" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q</text>
</svg>
:::

::: exemple Une droite parallèle à un plan, dans un tétraèdre

Dans le tétraèdre ABCD, AP⃗ = (1/4)AB⃗ et DQ⃗ = (1/4)DC⃗. Soit R un point. Montrons que (PQ) est parallèle au plan 𝒫(R, BC⃗, AD⃗).

1. Par Chasles, PQ⃗ = PA⃗ + AD⃗ + DQ⃗ = −(1/4)AB⃗ + AD⃗ + (1/4)DC⃗.
2. DC⃗ = AC⃗ − AD⃗, donc PQ⃗ = (1/4)(AC⃗ − AB⃗) + (3/4)AD⃗ = (1/4)BC⃗ + (3/4)AD⃗.
3. (BC) et (AD) ne sont pas parallèles : les deux vecteurs dirigent un plan. PQ⃗ en est une combinaison, donc (PQ) est parallèle à 𝒫(R, BC⃗, AD⃗).

:::

::: exemple Deux plans

Dans le tétraèdre ABCD, AI⃗ = (1/3)AB⃗, AJ⃗ = (1/3)AC⃗ et AK⃗ = (1/3)AD⃗. Alors IJ⃗ = (1/3)BC⃗ et IK⃗ = (1/3)BD⃗ : les familles {BC⃗, BD⃗, IJ⃗} et {BC⃗, BD⃗, IK⃗} sont liées, donc (IJK) est parallèle à (BCD).

:::

::: piege
**Erreur : ne vérifier qu'un des deux vecteurs.** Pour des plans, une seule famille liée ne suffit pas : les plans (ABC) et (ABE) ont en commun la direction AB⃗ et sont pourtant sécants.
:::

::: verifie À toi : une diagonale
La droite (EG) est-elle parallèle au plan (ABC) ?

---

Oui : EG⃗ = AB⃗ + AD⃗, donc {EG⃗, AB⃗, AD⃗} est liée. E n'est pas dans le plan (ABC) : le parallélisme est strict.
:::

::: retenir
u⃗ ≠ 0⃗, v⃗ et w⃗ non colinéaires : 𝒟(A, u⃗) ∥ 𝒫(B, v⃗, w⃗) ⇔ {u⃗, v⃗, w⃗} liée. Deux plans : il faut deux familles liées.
:::

## 📍 Bases, repères et coordonnées

Pour guider un drone, « deux pas à droite, un pas devant » ne suffit pas : il faut aussi la hauteur.
Comment transformer chaque point en trois nombres ?

::: definition
(i⃗, j⃗, k⃗) est une **base** des vecteurs de l'espace si la famille {i⃗, j⃗, k⃗} n'est pas liée ; on dit aussi qu'elle est **libre**. (O, i⃗, j⃗, k⃗) est alors un **repère cartésien** de l'espace.
:::

::: propriete
- Tout vecteur s'écrit d'une seule façon u⃗ = xi⃗ + yj⃗ + zk⃗ : (x ; y ; z) sont ses **composantes**.
- Les **coordonnées** de M sont les composantes de OM⃗ : M(x ; y ; z), avec x l'abscisse, y l'ordonnée, z la cote.
- Les composantes de αu⃗ + βv⃗, avec u⃗(a ; b ; c) et v⃗(a′ ; b′ ; c′), sont (αa + βa′ ; αb + βb′ ; αc + βc′).
- AB⃗ a pour composantes (x_B − x_A ; y_B − y_A ; z_B − z_A).
- Le milieu de [AB] a pour coordonnées ((x_A + x_B)/2 ; (y_A + y_B)/2 ; (z_A + z_B)/2).
:::

Les points A, B, C, D ne sont pas coplanaires si, et seulement si, (AB⃗, AC⃗, AD⃗) est une base.

::: figure Dans le repère (A, AB⃗, AD⃗, AE⃗), chaque sommet a des coordonnées formées de 0 et de 1
<svg viewBox="0 0 300 230">
<title>Repère d'origine A porté par les arêtes AB, AD, AE ; K milieu de CG et M centre de la face EFGH</title>
<line x1="34.0" y1="205.0" x2="196.0" y2="205.0" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="249.8" y2="159.9" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="159.9" x2="87.8" y2="159.9" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="87.8" y1="159.9" x2="34.0" y2="205.0" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="80.8" x2="196.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="80.8" x2="249.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="35.7" x2="87.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="87.8" y1="35.7" x2="34.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="34.0" y1="205.0" x2="34.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="196.0" y1="205.0" x2="196.0" y2="80.8" stroke="#0f172a" stroke-width="1.7"/>
<line x1="249.8" y1="159.9" x2="249.8" y2="35.7" stroke="#0f172a" stroke-width="1.7"/>
<line x1="87.8" y1="159.9" x2="87.8" y2="35.7" stroke="#0f172a" stroke-width="1.7" stroke-dasharray="5 4"/>
<line x1="34.0" y1="205.0" x2="196.0" y2="205.0" stroke="#0f6e56" stroke-width="2.4"/>
<line x1="34.0" y1="205.0" x2="87.8" y2="159.9" stroke="#0f6e56" stroke-width="2.4" stroke-dasharray="5 4"/>
<line x1="34.0" y1="205.0" x2="34.0" y2="80.8" stroke="#0f6e56" stroke-width="2.4"/>
<polygon points="196.0,205.0 186.0,209.2 186.0,200.8" fill="#0f6e56"/>
<polygon points="87.8,159.9 82.8,169.5 77.4,163.1" fill="#0f6e56"/>
<polygon points="34.0,80.8 38.2,90.8 29.8,90.8" fill="#0f6e56"/>
<circle cx="34.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="25.0" y="220.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text>
<circle cx="196.0" cy="205.0" r="3.2" fill="#0f172a"/>
<text x="201.0" y="222.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text>
<circle cx="249.8" cy="159.9" r="3.2" fill="#0f172a"/>
<text x="262.8" y="164.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<circle cx="87.8" cy="159.9" r="3.2" fill="#0f172a"/>
<text x="77.8" y="154.9" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text>
<circle cx="34.0" cy="80.8" r="3.2" fill="#0f172a"/>
<text x="23.0" y="81.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text>
<circle cx="196.0" cy="80.8" r="3.2" fill="#0f172a"/>
<text x="187.0" y="73.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text>
<circle cx="249.8" cy="35.7" r="3.2" fill="#0f172a"/>
<text x="261.8" y="32.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text>
<circle cx="87.8" cy="35.7" r="3.2" fill="#0f172a"/>
<text x="83.8" y="26.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text>
<circle cx="249.8" cy="97.8" r="3.2" fill="#b45309"/>
<text x="261.8" y="101.8" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text>
<circle cx="141.9" cy="58.2" r="3.2" fill="#b45309"/>
<text x="141.9" y="50.2" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text>
</svg>
:::

::: exemple Lire des coordonnées

On travaille dans le repère (A, AB⃗, AD⃗, AE⃗). K est le milieu de [CG] et M le centre de la face EFGH.

1. AG⃗ = AB⃗ + AD⃗ + AE⃗ : G(1 ; 1 ; 1). De même C(1 ; 1 ; 0).
2. K, milieu de [CG] : K(1 ; 1 ; 0,5).
3. M, milieu de [EG] avec E(0 ; 0 ; 1) : M(0,5 ; 0,5 ; 1).
4. KM⃗ a pour composantes (0,5 − 1 ; 0,5 − 1 ; 1 − 0,5), soit (−0,5 ; −0,5 ; 0,5).

:::

::: piege
**Erreur : soustraire dans le mauvais ordre.** Les composantes de AB⃗ sont celles de B moins celles de A. L'ordre inverse donne BA⃗.
:::

::: verifie À toi : vecteur et milieu
Dans un repère, A(3 ; −1 ; 2) et B(−1 ; 5 ; 0). Calcule les composantes de AB⃗ et les coordonnées du milieu de [AB].

---

AB⃗(−4 ; 6 ; −2) ; milieu (1 ; 2 ; 1).
:::

::: retenir
Base : trois vecteurs formant une famille libre. AB⃗ = « B moins A » ; milieu = demi-somme des coordonnées.
:::

## 🧮 Le déterminant de trois vecteurs

Trois vecteurs sont donnés par leurs composantes.
Peut-on savoir, par un seul calcul, s'ils forment une base ?

::: definition
Dans une base ℬ, soit u⃗(a ; b ; c), v⃗(a′ ; b′ ; c′), w⃗(a″ ; b″ ; c″). Le **déterminant** det_ℬ(u⃗, v⃗, w⃗) s'écrit avec un vecteur par colonne :

| u⃗ | v⃗ | w⃗ |
|---|---|---|
| a | a′ | a″ |
| b | b′ | b″ |
| c | c′ | c″ |

On le développe selon la première colonne : a(b′c″ − c′b″) − b(a′c″ − c′a″) + c(a′b″ − b′a″).
:::

::: propriete
On admet que trois vecteurs forment une base si, et seulement si, leur déterminant dans une base quelconque est différent de 0.
:::

On en déduit : det = 0 équivaut à « famille liée ». Cela teste quatre points coplanaires (avec AB⃗, AC⃗, AD⃗) et le parallélisme d'une droite et d'un plan (avec leurs directeurs).

::: exemple Un calcul complet

u⃗(2 ; 1 ; −1), v⃗(0 ; 3 ; 1), w⃗(1 ; −1 ; 2) sont-ils une base ?

1. Premier terme : 2 × (3 × 2 − 1 × (−1)) = 2 × 7 = 14.
2. Deuxième terme, avec le signe moins : −1 × (0 × 2 − 1 × 1) = 1.
3. Troisième terme : (−1) × (0 × (−1) − 3 × 1) = 3.
4. det = 14 + 1 + 3 = 18 ≠ 0 : (u⃗, v⃗, w⃗) est une base.

:::

::: piege
**Erreur : oublier le signe moins du deuxième terme.** Le développement alterne : +a, puis −b, puis +c. Sans ce « moins », on obtiendrait ci-dessus 16 au lieu de 18.
:::

::: verifie À toi : quatre points
Dans un repère, A(0 ; 0 ; 1), B(1 ; 2 ; 1), C(3 ; 1 ; 1), D(2 ; 2 ; 4). Sont-ils coplanaires ?

---

AB⃗(1 ; 2 ; 0), AC⃗(3 ; 1 ; 0), AD⃗(2 ; 2 ; 3). det = 1 × (3 − 0) − 2 × (9 − 0) + 0 = −15 ≠ 0 : ils ne sont pas coplanaires.
:::

::: retenir
det = a(b′c″ − c′b″) − b(a′c″ − c′a″) + c(a′b″ − b′a″). det ≠ 0 ⇔ base ; det = 0 ⇔ famille liée.
:::
