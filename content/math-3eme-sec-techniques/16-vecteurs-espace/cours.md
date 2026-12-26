# 🧭 Vecteurs de l'espace — repérer et relier en trois dimensions

> 💡 «Trois nombres suffisent à placer un point dans un atelier : encore faut-il savoir dans quelle base.»

Pont roulant, câbles d'un mât, tête d'une imprimante 3D : ces objets se déplacent ou tirent hors d'un plan. Ce chapitre étend les vecteurs du plan à l'espace, puis les calcule avec trois coordonnées. Huit notions, chacune vérifiée sur place.

## 🚚 Égalité et somme de vecteurs

Un pont roulant déplace une charge de A à B, puis de B à C, puis la monte de C à C′, dans un hangar en forme de parallélépipède ABCDA′B′C′D′.
Quel déplacement unique remplace ces trois mouvements ?

::: definition
Comme dans le plan, un couple (A, B) de points de l'espace définit un vecteur AB⃗.
**AB⃗ = CD⃗** signifie que [AD] et [BC] ont même milieu. Si A, B, C et D ne sont pas alignés, cela signifie que ABDC est un parallélogramme. AA⃗ = BB⃗ = 0⃗.
L'ensemble des vecteurs de l'espace est noté **𝒲** ; l'espace est noté **ℰ**. Pour un point A et un vecteur u⃗ donnés, un seul point M vérifie AM⃗ = u⃗.
:::

::: figure La chaîne AB⃗, BC⃗, CC′⃗ (traits pleins) arrive au même point que la diagonale AC′⃗ (pointillés)
<svg viewBox="0 0 300 215"><title>Parallélépipède : les flèches AB, BC puis CC′ mènent au même point que la diagonale AC′</title><line x1="40" y1="190" x2="190" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="190" x2="255" y2="142" stroke="#0f172a" stroke-width="1.6"/><line x1="255" y1="142" x2="105" y2="142" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="105" y1="142" x2="40" y2="190" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="40" y1="65" x2="190" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="65" x2="255" y2="17" stroke="#0f172a" stroke-width="1.6"/><line x1="255" y1="17" x2="105" y2="17" stroke="#0f172a" stroke-width="1.6"/><line x1="105" y1="17" x2="40" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="190" x2="40" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="190" x2="190" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="255" y1="142" x2="255" y2="17" stroke="#0f172a" stroke-width="1.6"/><line x1="105" y1="142" x2="105" y2="17" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="40" y1="190" x2="182" y2="190" stroke="#b45309" stroke-width="2.4"/><path d="M190 190 L179 185.5 L179 194.5 z" fill="#b45309"/><line x1="190" y1="190" x2="248.6" y2="146.8" stroke="#b45309" stroke-width="2.4"/><path d="M255 142 L243.5 144.9 L248.8 152.2 z" fill="#b45309"/><line x1="255" y1="142" x2="255" y2="25" stroke="#b45309" stroke-width="2.4"/><path d="M255 17 L250.5 28 L259.5 28 z" fill="#b45309"/><line x1="40" y1="190" x2="248.8" y2="22" stroke="#0f6e56" stroke-width="2.4" stroke-dasharray="5 4"/><path d="M255 17 L243.6 20.4 L249.3 27.4 z" fill="#0f6e56"/><circle cx="40" cy="190" r="3.2" fill="#0f172a"/><circle cx="190" cy="190" r="3.2" fill="#0f172a"/><circle cx="255" cy="142" r="3.2" fill="#0f172a"/><circle cx="105" cy="142" r="3.2" fill="#0f172a"/><circle cx="40" cy="65" r="3.2" fill="#0f172a"/><circle cx="190" cy="65" r="3.2" fill="#0f172a"/><circle cx="255" cy="17" r="3.2" fill="#0f172a"/><circle cx="105" cy="17" r="3.2" fill="#0f172a"/><text x="30" y="204" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="198" y="205" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="267" y="148" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="96" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="28" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A′</text><text x="201" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B′</text><text x="267" y="14" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C′</text><text x="98" y="10" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D′</text></svg>
:::

L'addition dans 𝒲 a les mêmes propriétés que dans le plan : elle est commutative, associative, et u⃗ + 0⃗ = u⃗, u⃗ + (−u⃗) = 0⃗.

::: propriete
**Relation de Chasles** : pour tous points A, B, C de ℰ, AB⃗ + BC⃗ = AC⃗.
:::

::: exemple La diagonale du hangar

1. BC⃗ = AD⃗ et CC′⃗ = AA′⃗, car les arêtes parallèles d'un parallélépipède portent des vecteurs égaux.
2. AB⃗ + BC⃗ = AC⃗ puis AC⃗ + CC′⃗ = AC′⃗, par Chasles : le point d'arrivée de l'un est l'origine du suivant.
3. Donc AB⃗ + AD⃗ + AA′⃗ = AC′⃗.

:::

::: piege
**Erreur : lire AB⃗ = CD⃗ comme « ABCD est un parallélogramme ».** Elle tente parce qu'on suit l'ordre des lettres. L'ordre correct est ABDC : on va de A à B, puis de B à D, de D à C.
:::

::: verifie À toi : une somme sans figure
E, F et G sont trois points. Simplifier EF⃗ − GF⃗ + GE⃗.

---

−GF⃗ = FG⃗. Donc la somme vaut EF⃗ + FG⃗ + GE⃗, et Chasles deux fois donne EE⃗ = 0⃗ : on est revenu au départ.
:::

::: retenir
AB⃗ = CD⃗ si [AD] et [BC] ont même milieu ; Chasles : AB⃗ + BC⃗ = AC⃗.
:::

## 📏 Produit par un réel, colinéarité, alignement

Un chariot roule sur un rail droit qui passe par A et B. Il est en C quand AC⃗ = (1/2)AB⃗ ; s'il recule au-delà de A, il est en D avec AD⃗ = (−1)AB⃗.
Comment multiplier un vecteur de l'espace par un nombre ?

::: definition
Pour α réel : si u⃗ = 0⃗, alors αu⃗ = 0⃗. Si u⃗ = AB⃗ ≠ 0⃗, alors αu⃗ = AC⃗ où C est le point de la droite (AB) d'abscisse α dans le repère (A, B).
u⃗ et v⃗ sont **colinéaires** s'il existe un réel α tel que v⃗ = αu⃗ ou u⃗ = αv⃗.
:::

::: propriete
Comme dans le plan : α(u⃗ + v⃗) = αu⃗ + αv⃗ ; (α + β)u⃗ = αu⃗ + βu⃗ ; α(βu⃗) = (αβ)u⃗ ; αu⃗ = 0⃗ si et seulement si α = 0 ou u⃗ = 0⃗.
Trois points A, B, C sont **alignés** si et seulement si AB⃗ et AC⃗ sont colinéaires. Si AB⃗ et CD⃗ sont colinéaires (A ≠ B, C ≠ D), les droites (AB) et (CD) sont parallèles (ou confondues).
:::

::: figure Sur les arêtes issues de A, I et J sont aux cinq huitièmes : la flèche IJ⃗ a la direction de BC⃗
<svg viewBox="0 0 300 225"><title>Tétraèdre ABCD avec I aux cinq huitièmes de [AB] et J aux cinq huitièmes de [AC] : (IJ) est parallèle à (BC)</title><line x1="150" y1="28" x2="36" y2="160" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="28" x2="178" y2="204" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="28" x2="268" y2="140" stroke="#0f172a" stroke-width="1.6"/><line x1="36" y1="160" x2="178" y2="204" stroke="#0f172a" stroke-width="1.6"/><line x1="178" y1="204" x2="268" y2="140" stroke="#0f172a" stroke-width="1.6"/><line x1="36" y1="160" x2="268" y2="140" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="78.8" y1="110.5" x2="159.9" y2="135.6" stroke="#b45309" stroke-width="2.4"/><path d="M167.5 138.0 L158.3 130.4 L155.7 139.0 z" fill="#b45309"/><line x1="36" y1="160" x2="170.4" y2="201.6" stroke="#0f6e56" stroke-width="2.4"/><path d="M178 204 L168.8 196.4 L166.2 205 z" fill="#0f6e56"/><circle cx="150" cy="28" r="3.2" fill="#0f172a"/><circle cx="36" cy="160" r="3.2" fill="#0f172a"/><circle cx="178" cy="204" r="3.2" fill="#0f172a"/><circle cx="268" cy="140" r="3.2" fill="#0f172a"/><circle cx="78.8" cy="110.5" r="3.2" fill="#0f172a"/><circle cx="167.5" cy="138.0" r="3.2" fill="#0f172a"/><text x="150" y="20" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="24" y="164" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="180" y="221" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="282" y="144" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="65.8" y="112.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="180.5" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text></svg>
:::

::: exemple Deux points sur les arêtes d'un tétraèdre

ABCD est un tétraèdre, AI⃗ = (5/8)AB⃗ et AJ⃗ = (5/8)AC⃗.
1. IJ⃗ = IA⃗ + AJ⃗, par Chasles : on passe par le sommet commun A.
2. IJ⃗ = −(5/8)AB⃗ + (5/8)AC⃗ = (5/8)(AC⃗ − AB⃗), par distribution.
3. AC⃗ − AB⃗ = BC⃗, donc IJ⃗ = (5/8)BC⃗ : (IJ) est parallèle à (BC).

:::

::: piege
**Erreur : traduire AM⃗ = 5MB⃗ par AM⃗ = 5AB⃗.** Elle tente parce que le nombre 5 reste. Or AB⃗ = AM⃗ + MB⃗ = 6MB⃗ : AM⃗ vaut 5 parts sur 6, donc AM⃗ = (5/6)AB⃗.
:::

::: verifie À toi : un point extérieur
N vérifie AN⃗ = −2NB⃗. Exprimer AN⃗ en fonction de AB⃗.

---

NB⃗ = AB⃗ − AN⃗, donc AN⃗ = −2AB⃗ + 2AN⃗. On isole : AN⃗ = 2AB⃗. N est au-delà de B.
:::

::: retenir
αu⃗ garde la direction de u⃗ ; alignement et parallélisme se prouvent par la colinéarité.
:::

## 🕸️ Vecteurs coplanaires

Trois câbles partent du sommet d'un mât vers trois ancrages.
Les trois directions tiennent-elles dans un même plan, ou remplissent-elles l'espace ?

::: definition
Soit A, B, C, D tels que AB⃗ = u⃗, AC⃗ = v⃗ et AD⃗ = w⃗. Les vecteurs u⃗, v⃗, w⃗ sont **coplanaires** si et seulement si les points A, B, C, D sont coplanaires.
:::

::: propriete
u⃗, v⃗ et w⃗ sont coplanaires si et seulement s'il existe deux réels α et β tels que w⃗ = αu⃗ + βv⃗, ou v⃗ = αu⃗ + βw⃗, ou u⃗ = αv⃗ + βw⃗.
Si u⃗ et v⃗ ne sont pas colinéaires, il suffit de chercher w⃗ = αu⃗ + βv⃗.
:::

::: figure AB⃗, AD⃗ et AC⃗ sont dans la face colorée ; AA′⃗ en sort. Pointillés : ce que le solide cache
<svg viewBox="0 0 300 215"><title>Parallélépipède : AB, AD et AC restent sur la face ABCD colorée, AA′ en sort</title><path d="M40 190 L190 190 L255 142 L105 142 Z" fill="#0f6e56" fill-opacity="0.16" stroke="none"/><line x1="40" y1="190" x2="190" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="190" x2="255" y2="142" stroke="#0f172a" stroke-width="1.6"/><line x1="255" y1="142" x2="105" y2="142" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="105" y1="142" x2="40" y2="190" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="40" y1="65" x2="190" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="65" x2="255" y2="17" stroke="#0f172a" stroke-width="1.6"/><line x1="255" y1="17" x2="105" y2="17" stroke="#0f172a" stroke-width="1.6"/><line x1="105" y1="17" x2="40" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="190" x2="40" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="190" x2="190" y2="65" stroke="#0f172a" stroke-width="1.6"/><line x1="255" y1="142" x2="255" y2="17" stroke="#0f172a" stroke-width="1.6"/><line x1="105" y1="142" x2="105" y2="17" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="40" y1="190" x2="182" y2="190" stroke="#b45309" stroke-width="2.4"/><path d="M190 190 L179 185.5 L179 194.5 z" fill="#b45309"/><line x1="40" y1="190" x2="98.6" y2="146.8" stroke="#b45309" stroke-width="2.4" stroke-dasharray="6 4"/><path d="M105 142 L93.5 144.9 L98.8 152.2 z" fill="#b45309"/><line x1="40" y1="190" x2="247.2" y2="143.7" stroke="#b45309" stroke-width="2.4" stroke-dasharray="6 4"/><path d="M255 142 L243.3 140 L245.2 148.8 z" fill="#b45309"/><line x1="40" y1="190" x2="40" y2="73" stroke="#0f6e56" stroke-width="2.4"/><path d="M40 65 L35.5 76 L44.5 76 z" fill="#0f6e56"/><circle cx="40" cy="190" r="3.2" fill="#0f172a"/><circle cx="190" cy="190" r="3.2" fill="#0f172a"/><circle cx="255" cy="142" r="3.2" fill="#0f172a"/><circle cx="105" cy="142" r="3.2" fill="#0f172a"/><circle cx="40" cy="65" r="3.2" fill="#0f172a"/><circle cx="190" cy="65" r="3.2" fill="#0f172a"/><circle cx="255" cy="17" r="3.2" fill="#0f172a"/><circle cx="105" cy="17" r="3.2" fill="#0f172a"/><text x="30" y="204" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="198" y="205" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="267" y="148" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="96" y="136" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="28" y="65" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A′</text><text x="201" y="78" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B′</text><text x="267" y="14" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C′</text><text x="98" y="10" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D′</text></svg>
:::

::: exemple Une combinaison cachée

u⃗ = a⃗ + b⃗, v⃗ = b⃗ + c⃗ et w⃗ = a⃗ − c⃗.
1. On calcule u⃗ − v⃗ = a⃗ − c⃗, car les deux b⃗ s'annulent.
2. Donc w⃗ = 1u⃗ − 1v⃗ : α = 1 et β = −1 conviennent.
3. u⃗, v⃗ et w⃗ sont coplanaires, quels que soient a⃗, b⃗, c⃗.

:::

::: piege
**Erreur : croire que trois vecteurs coplanaires doivent en contenir deux colinéaires.** Sur la figure, AB⃗, AD⃗ et AC⃗ sont coplanaires, et aucun couple n'est colinéaire. Deux colinéaires suffisent pour conclure à la coplanarité, mais ce n'est pas nécessaire.
:::

::: verifie À toi : écrire la combinaison
u⃗ = a⃗ − 2b⃗, v⃗ = 3a⃗ + b⃗ et w⃗ = 4a⃗ − b⃗. Sont-ils coplanaires ?

---

u⃗ + v⃗ = 4a⃗ − b⃗ = w⃗. La combinaison existe (α = β = 1), donc ils sont coplanaires.
:::

::: retenir
Coplanaires : l'un des trois s'écrit comme combinaison des deux autres.
:::

## 📐 Base de 𝒲 et repère cartésien

La tête d'une imprimante 3D avance de 2 dans une direction, de 3 dans une autre, puis monte de 2.
Trois nombres suffisent-ils à désigner n'importe quelle position ?

::: definition
Trois vecteurs non coplanaires (i⃗, j⃗, k⃗) forment une **base** de 𝒲. Avec un point O, (O, i⃗, j⃗, k⃗) est un **repère cartésien** de ℰ.
**Théorème** : pour tout u⃗ de 𝒲 il existe un unique triplet (x, y, z) tel que u⃗ = xi⃗ + yj⃗ + zk⃗. De même, pour tout point M, OM⃗ = xi⃗ + yj⃗ + zk⃗.
x est l'**abscisse**, y l'**ordonnée**, z la **cote** ; on note u⃗(x, y, z) et M(x, y, z).
:::

::: figure M(2, 3, 2) : P est le pied de M dans le plan (O, i⃗, j⃗), puis on monte de 2 suivant k⃗
<svg viewBox="0 0 280 215"><title>Repère de l'espace : de O, avancer de 2 suivant i, de 3 suivant j puis monter de 2 suivant k mène au point M</title><line x1="95" y1="150" x2="41.5" y2="203.5" stroke="#64748b" stroke-width="1.2"/><line x1="95" y1="150" x2="239" y2="150" stroke="#64748b" stroke-width="1.2"/><line x1="95" y1="150" x2="95" y2="42" stroke="#64748b" stroke-width="1.2"/><line x1="59.4" y1="185.6" x2="167.4" y2="185.6" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="203" y1="150" x2="167.4" y2="185.6" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="167.4" y1="185.6" x2="167.4" y2="113.6" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="95" y1="150" x2="167.4" y2="185.6" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="95" y1="78" x2="167.4" y2="113.6" stroke="#64748b" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="95" y1="150" x2="82.8" y2="162.2" stroke="#0f6e56" stroke-width="3"/><path d="M77.2 167.8 L88.1 163.2 L81.8 156.9 z" fill="#0f6e56"/><line x1="95" y1="150" x2="123" y2="150" stroke="#0f6e56" stroke-width="3"/><path d="M131 150 L120 145.5 L120 154.5 z" fill="#0f6e56"/><line x1="95" y1="150" x2="95" y2="122" stroke="#0f6e56" stroke-width="3"/><path d="M95 114 L90.5 125 L99.5 125 z" fill="#0f6e56"/><line x1="95" y1="150" x2="160.2" y2="117.2" stroke="#b45309" stroke-width="2.4"/><path d="M167.4 113.6 L155.5 114.6 L159.6 122.6 z" fill="#b45309"/><circle cx="95" cy="150" r="3.2" fill="#0f172a"/><circle cx="167.4" cy="113.6" r="3.2" fill="#0f172a"/><circle cx="167.4" cy="185.6" r="3.2" fill="#0f172a"/><circle cx="59.4" cy="185.6" r="3.2" fill="#0f172a"/><circle cx="203" cy="150" r="3.2" fill="#0f172a"/><circle cx="95" cy="78" r="3.2" fill="#0f172a"/><text x="67.2" y="171.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><path d="M61.2 157.8 H72.2 M69.2 154.8 L73.2 157.8 L69.2 160.8" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="131" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text><path d="M125 156 H136 M133 153 L137 156 L133 159" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="82" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">k</text><path d="M76 108 H87 M84 105 L88 108 L84 111" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="83" y="147" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="179.4" y="109.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="179.4" y="195.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="49.4" y="191.6" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="207" y="143" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="84" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text></svg>
:::

Le point P(2, 3, 0) du dessin a une cote nulle. Les plans de coordonnées sont donnés par : z = 0 pour (O, i⃗, j⃗), x = 0 pour (O, j⃗, k⃗), y = 0 pour (O, i⃗, k⃗).

::: exemple Coordonnées dans un parallélépipède

Repère (A, AB⃗, AD⃗, AA′⃗), I milieu de [CC′].
1. AI⃗ = AB⃗ + BC⃗ + CI⃗ = AB⃗ + AD⃗ + (1/2)AA′⃗, car BC⃗ = AD⃗ et CI⃗ = (1/2)CC′⃗.
2. Donc I(1, 1, 1/2) : les coefficients dans la base sont les coordonnées.
3. BD′⃗ = BA⃗ + AD⃗ + DD′⃗ = −AB⃗ + AD⃗ + AA′⃗, donc BD′⃗(−1, 1, 1).

:::

::: piege
**Erreur : prendre pour base trois vecteurs deux à deux non colinéaires.** Elle tente parce que dans le plan deux vecteurs non colinéaires suffisent. Dans l'espace, AB⃗, AD⃗, AC⃗ sont deux à deux non colinéaires mais coplanaires : ils ne forment pas une base.
:::

::: verifie À toi : retrouver un point
Dans le repère (A, AB⃗, AD⃗, AA′⃗), quel point a pour coordonnées (0, 1/2, 1) ?

---

AM⃗ = (1/2)AD⃗ + AA′⃗ : à partir de A′, on avance de la moitié de [A′D′]. C'est le milieu de [A′D′].
:::

::: retenir
Base : trois vecteurs non coplanaires ; dans une base, chaque vecteur a un unique triplet de coordonnées.
:::

## 🧮 Calculer avec les coordonnées

Deux capteurs sont placés en A(2, −1, 4) et B(6, 3, −2) dans un atelier.
Où poser un relais au milieu, et quel est le vecteur qui va de A à B ?

::: propriete
Dans un repère (O, i⃗, j⃗, k⃗), pour u⃗(x, y, z), v⃗(x′, y′, z′), M(x, y, z), M′(x′, y′, z′) :
- u⃗ + v⃗(x + x′, y + y′, z + z′) et αu⃗(αx, αy, αz) ;
- MM′⃗(x′ − x, y′ − y, z′ − z) : **arrivée moins départ** ;
- le milieu de [MM′] est I((x + x′)/2, (y + y′)/2, (z + z′)/2).
:::

::: exemple Le relais des deux capteurs

1. AB⃗ = (6 − 2, 3 − (−1), −2 − 4) = (4, 4, −6) : arrivée moins départ.
2. I = ((2 + 6)/2, (−1 + 3)/2, (4 − 2)/2) = (4, 1, 1) : la moyenne des deux positions.
3. Avec u⃗(1, 2, 0) et v⃗(−1, 1, 3) : 2u⃗ − v⃗ = (2 + 1, 4 − 1, 0 − 3) = (3, 3, −3).

:::

Le **centre de gravité** G d'un triangle ABC vérifie GA⃗ + GB⃗ + GC⃗ = 0⃗ ; ses coordonnées sont les moyennes de celles des sommets. Celui d'un tétraèdre ABCD vérifie GA⃗ + GB⃗ + GC⃗ + GD⃗ = 0⃗ : on fait la moyenne des quatre sommets.
De même, si I est le milieu de [AB], alors IA⃗ + IB⃗ = 0⃗ et, pour tout point M, MA⃗ + MB⃗ = 2MI⃗.

::: exemple Le centre de gravité d'un tétraèdre
S(1, 0, 2), T(3, 4, 0), U(−1, 2, 5) et V(5, −2, 1).

1. Quatre sommets : on divise chaque somme par 4, et non par 3.
2. G((1 + 3 − 1 + 5)/4, (0 + 4 + 2 − 2)/4, (2 + 0 + 5 + 1)/4) = (2, 1, 2).
3. Contrôle : GS⃗(−1, −1, 0), GT⃗(1, 3, −2), GU⃗(−3, 1, 3), GV⃗(3, −3, −1) ont bien pour somme 0⃗.

:::

::: piege
**Erreur : écrire AB⃗ avec les sommes xA + xB.** Elle tente parce que la formule du milieu additionne. AB⃗ est une différence : arrivée moins départ.
:::

::: verifie À toi : le centre de gravité
A(3, 0, 1), B(−1, 4, 2), C(4, 2, 3). Coordonnées de G.

---

On fait la moyenne : ((3 − 1 + 4)/3, (0 + 4 + 2)/3, (1 + 2 + 3)/3) = (2, 2, 2).
:::

::: retenir
AB⃗ : arrivée moins départ ; milieu et centre de gravité : moyennes.
:::

## 🔗 Condition analytique de colinéarité

Deux barres d'une charpente ont pour directions u⃗(4, 6, −2) et v⃗(−6, −9, 3).
Comment savoir, par le calcul, si elles sont parallèles ?

::: propriete
Dans une base, u⃗(a, b, c) et v⃗(a′, b′, c′) sont colinéaires si et seulement si les **trois** déterminants extraits sont nuls :
ab′ − a′b = 0, ac′ − a′c = 0, bc′ − b′c = 0.
Si a′, b′, c′ sont tous non nuls, cela revient à a/a′ = b/b′ = c/c′.
:::

::: exemple Les deux barres

1. 4 × (−9) − (−6) × 6 = −36 + 36 = 0 : premier déterminant (abscisse, ordonnée).
2. 4 × 3 − (−6) × (−2) = 12 − 12 = 0 : deuxième (abscisse, cote).
3. 6 × 3 − (−9) × (−2) = 18 − 18 = 0 : troisième (ordonnée, cote).
4. Les trois sont nuls : u⃗ et v⃗ sont colinéaires, ici u⃗ = −(2/3)v⃗.

:::

::: piege
**Erreur : conclure dès qu'un seul déterminant est nul.** Avec u⃗(4, 6, −2) et w⃗(−6, −9, 5) : 4 × (−9) − (−6) × 6 = 0, mais 4 × 5 − (−6) × (−2) = 8. Ils ne sont pas colinéaires.
:::

::: verifie À toi : trois points
A(1, 1, 1), B(3, −1, 5), C(0, 2, −1). Sont-ils alignés ?

---

AB⃗(2, −2, 4) et AC⃗(−1, 1, −2) : 2 × 1 − (−1) × (−2) = 0, 2 × (−2) − (−1) × 4 = 0, (−2) × (−2) − 1 × 4 = 0. Les trois sont nuls : oui.
:::

::: retenir
Colinéarité : trois déterminants extraits nuls, jamais un seul.
:::

## 🧊 Déterminant d'ordre 3 et coplanarité

Un panneau solaire est fixé en A(0, 1, 3), B(1, 3, 2), C(3, 1, 4) et D(−1, 5, 0).
Les quatre fixations sont-elles dans un même plan ?

::: definition
Le **déterminant** de u⃗(x, y, z), v⃗(x′, y′, z′), w⃗(x″, y″, z″) dans la base (i⃗, j⃗, k⃗) est
$$ D = xy′z″ + yz′x″ + zx′y″ − (x″y′z + y″z′x + z″x′y) $$
On écrit un vecteur par colonne, et la **règle de Sarrus** donne le calcul.
:::

::: figure Traits pleins : les trois produits précédés de + ; pointillés : les trois produits précédés de −
<svg viewBox="0 0 270 185"><title>Règle de Sarrus : les deux premières lignes sont recopiées ; trois diagonales pleines comptent avec le signe plus, trois diagonales pointillées avec le signe moins</title><line x1="35" y1="114" x2="205" y2="114" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="60" y1="26" x2="180" y2="90" stroke="#0f6e56" stroke-width="2"/><line x1="60" y1="58" x2="180" y2="130" stroke="#0f6e56" stroke-width="2"/><line x1="60" y1="90" x2="180" y2="162" stroke="#0f6e56" stroke-width="2"/><line x1="180" y1="26" x2="60" y2="90" stroke="#b45309" stroke-width="2" stroke-dasharray="5 4"/><line x1="180" y1="58" x2="60" y2="130" stroke="#b45309" stroke-width="2" stroke-dasharray="5 4"/><line x1="180" y1="90" x2="60" y2="162" stroke="#b45309" stroke-width="2" stroke-dasharray="5 4"/><text x="60" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="120" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x′</text><text x="180" y="30" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x″</text><text x="60" y="62" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="120" y="62" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y′</text><text x="180" y="62" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y″</text><text x="60" y="94" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z</text><text x="120" y="94" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z′</text><text x="180" y="94" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z″</text><text x="60" y="134" text-anchor="middle" font-size="15" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="120" y="134" text-anchor="middle" font-size="15" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x′</text><text x="180" y="134" text-anchor="middle" font-size="15" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x″</text><text x="60" y="166" text-anchor="middle" font-size="15" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="120" y="166" text-anchor="middle" font-size="15" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y′</text><text x="180" y="166" text-anchor="middle" font-size="15" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y″</text><text x="235" y="88" text-anchor="middle" font-size="20" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="235" y="128" text-anchor="middle" font-size="22" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text></svg>
:::

::: propriete
(Théorème admis) u⃗, v⃗, w⃗ sont coplanaires si et seulement si leur déterminant est nul. S'il n'est pas nul, ils forment une base.
:::

::: exemple Les quatre fixations

1. AB⃗(1, 2, −1), AC⃗(3, 0, 1), AD⃗(−1, 4, −3) : coplanarité des points = coplanarité de ces vecteurs.
2. Signe + : 1×0×(−3) + 2×1×(−1) + (−1)×3×4 = −14.
3. Signe − : (−1)×0×(−1) + 4×1×1 + (−3)×3×2 = −14.
4. D = −14 − (−14) = 0 : les quatre points sont coplanaires.

:::

Une droite (MN) est parallèle au plan (PQR), ou contenue dans ce plan, quand MN⃗, PQ⃗, PR⃗ sont coplanaires.

::: figure Dans le cube, (IJ) ne coupe pas le plan coloré ACC′A′ : I milieu de [AB], J milieu de [B′C′]
<svg viewBox="0 0 300 224"><title>Cube avec le plan ACC′A′ coloré ; la droite (IJ) joint le milieu de [AB] au milieu de [B′C′] sans toucher ce plan</title><path d="M45 202 L243 152 L243 22 L45 72 Z" fill="#0f6e56" fill-opacity="0.16" stroke="none"/><line x1="45" y1="202" x2="175" y2="202" stroke="#0f172a" stroke-width="1.6"/><line x1="175" y1="202" x2="243" y2="152" stroke="#0f172a" stroke-width="1.6"/><line x1="243" y1="152" x2="113" y2="152" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="113" y1="152" x2="45" y2="202" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="45" y1="72" x2="175" y2="72" stroke="#0f172a" stroke-width="1.6"/><line x1="175" y1="72" x2="243" y2="22" stroke="#0f172a" stroke-width="1.6"/><line x1="243" y1="22" x2="113" y2="22" stroke="#0f172a" stroke-width="1.6"/><line x1="113" y1="22" x2="45" y2="72" stroke="#0f172a" stroke-width="1.6"/><line x1="45" y1="202" x2="45" y2="72" stroke="#0f172a" stroke-width="1.6"/><line x1="175" y1="202" x2="175" y2="72" stroke="#0f172a" stroke-width="1.6"/><line x1="243" y1="152" x2="243" y2="22" stroke="#0f172a" stroke-width="1.6"/><line x1="113" y1="152" x2="113" y2="22" stroke="#64748b" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="45" y1="202" x2="243" y2="152" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4"/><line x1="45" y1="202" x2="45" y2="72" stroke="#0f6e56" stroke-width="2"/><line x1="45" y1="72" x2="243" y2="22" stroke="#0f6e56" stroke-width="2"/><line x1="243" y1="152" x2="243" y2="22" stroke="#0f6e56" stroke-width="2"/><line x1="110" y1="202" x2="209" y2="47" stroke="#b45309" stroke-width="2.6" stroke-dasharray="5 4"/><circle cx="45" cy="202" r="3.2" fill="#0f172a"/><circle cx="175" cy="202" r="3.2" fill="#0f172a"/><circle cx="243" cy="152" r="3.2" fill="#0f172a"/><circle cx="113" cy="152" r="3.2" fill="#0f172a"/><circle cx="45" cy="72" r="3.2" fill="#0f172a"/><circle cx="175" cy="72" r="3.2" fill="#0f172a"/><circle cx="243" cy="22" r="3.2" fill="#0f172a"/><circle cx="113" cy="22" r="3.2" fill="#0f172a"/><text x="35" y="216" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="183" y="217" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="255" y="158" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="104" y="146" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="33" y="72" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A′</text><text x="186" y="85" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B′</text><text x="255" y="19" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C′</text><text x="106" y="15" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D′</text><circle cx="110" cy="202" r="3.2" fill="#b45309"/><circle cx="209" cy="47" r="3.2" fill="#b45309"/><text x="110" y="218" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="213" y="39" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text></svg>
:::

::: exemple Une droite parallèle à un plan

Repère (A, AB⃗, AD⃗, AA′⃗) : I(1/2, 0, 0), J(1, 1/2, 1).
1. IJ⃗(1/2, 1/2, 1), AC⃗(1, 1, 0), AA′⃗(0, 0, 1).
2. IJ⃗ = (1/2)AC⃗ + AA′⃗ : ces trois vecteurs sont coplanaires.
3. I n'est pas dans le plan (ACC′), car son abscisse diffère de son ordonnée : (IJ) lui est strictement parallèle.

:::

::: piege
**Erreur : additionner les six produits.** Elle tente parce qu'on recopie les six diagonales. Les trois pointillées se soustraient.
:::

::: verifie À toi : base ou non ?
Calculer D pour e₁⃗(1, 0, 1), e₂⃗(0, 1, 1), e₃⃗(1, 1, 0). Forment-ils une base ?

---

Signe + : 1×1×0 + 0×1×1 + 1×0×1 = 0. Signe − : 1×1×1 + 1×1×1 + 0×0×0 = 2. D = −2 ≠ 0 : oui.
:::

::: retenir
D = 0 : coplanaires ; D ≠ 0 : base. Les diagonales pointillées se soustraient.
:::

## 🔄 Changer de base ou de repère

Un bras de robot lit les positions dans son propre repère, d'origine A et d'axes obliques.
Comment passer des coordonnées de l'atelier à celles du bras ?

::: methode
1. Vérifier que (e₁⃗, e₂⃗, e₃⃗) est une base (déterminant non nul).
2. Pour un vecteur u⃗ : écrire u⃗ = Xe₁⃗ + Ye₂⃗ + Ze₃⃗ et résoudre le système en X, Y, Z.
3. Pour un point M dans le repère (A, e₁⃗, e₂⃗, e₃⃗) : résoudre la même équation avec u⃗ = AM⃗, c'est-à-dire **après avoir retiré l'origine A**.
:::

::: exemple Le repère du bras

e₁⃗(1, 1, 0), e₂⃗(0, 1, 1), e₃⃗(1, 0, 1), A(1, −2, 0), M(4, 3, 4).
1. D = 2 ≠ 0 : (e₁⃗, e₂⃗, e₃⃗) est une base.
2. AM⃗ = (3, 5, 4) : on part de la nouvelle origine.
3. Le système est X + Z = 3, X + Y = 5, Y + Z = 4.
4. En additionnant, X + Y + Z = 6, donc Y = 3, Z = 1, X = 2 : M(2, 3, 1) dans le nouveau repère.

:::

Avec les axes inchangés, (A, i⃗, j⃗, k⃗), on retire seulement A : X = x − xA, Y = y − yA, Z = z − zA.

::: piege
**Erreur : utiliser les anciennes coordonnées comme coefficients.** Écrire 3e₁⃗ + 5e₂⃗ + 4e₃⃗ calcule un autre vecteur. Les nouvelles coordonnées sont les inconnues X, Y, Z.
:::

::: verifie À toi : nouvelle origine
A(2, 5, −1), M(7, 1, 0). Coordonnées de M dans (A, i⃗, j⃗, k⃗).

---

On retire l'origine A : (7 − 2, 1 − 5, 0 − (−1)) = (5, −4, 1).
:::

::: retenir
Nouvelle base : résoudre un système ; nouveau repère : retirer d'abord l'origine.
:::

> 🏆 Tu sais repérer un point, tester un alignement et une coplanarité par le calcul. Prochaine étape : les droites et les plans de l'espace.
