# 🧊 Vecteurs de l'espace

> 💡 « Trois directions bien choisies suffisent pour atteindre n'importe quel point de l'espace. »

Tu connais les vecteurs du plan. Tu vas maintenant les faire sortir de la feuille : les règles de calcul restent les mêmes, mais un plan ne suffit plus pour tout contenir. On note ℰ l'ensemble des points de l'espace et 𝒲 l'ensemble des vecteurs de l'espace.

## 🧭 Les vecteurs de l'espace

Un drone parcourt l'arête du bas d'une pièce cubique, un autre l'arête du plafond située juste au-dessus, dans le même sens.
Ont-ils effectué le même déplacement ?

::: definition
Si les segments [AC] et [BD] ont le même milieu, les bipoints (A, B) et (D, C) représentent un même **vecteur** : on écrit AB⃗ = DC⃗.

Les bipoints (M, M) représentent le **vecteur nul** 0⃗. La **norme** de u⃗, notée ‖u⃗‖, est la longueur AB, où A et B sont tels que u⃗ = AB⃗.
:::

::: propriete
- Si A, B et C ne sont pas alignés : AB⃗ = DC⃗, si et seulement si, ABCD est un parallélogramme.
- O étant un point, pour tout vecteur u⃗ de 𝒲, il existe un **unique** point M tel que OM⃗ = u⃗.
:::

::: figure Dans le cube ABCDEFGH, les arêtes colorées portent un même vecteur : AB⃗ = DC⃗ = EF⃗ = HG⃗
<svg viewBox="0 0 270 205"><title>Cube ABCDEFGH : les vecteurs AB, DC, EF et HG sont colorés</title><line x1="42" y1="178" x2="172" y2="178" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="172" y1="178" x2="234" y2="136" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="234" y1="136" x2="104" y2="136" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="104" y1="136" x2="42" y2="178" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="42" y1="66" x2="172" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="172" y1="66" x2="234" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="234" y1="24" x2="104" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="104" y1="24" x2="42" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="42" y1="178" x2="42" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="172" y1="178" x2="172" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="234" y1="136" x2="234" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="104" y1="136" x2="104" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="42" y1="178" x2="162.0" y2="178.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="172,178 162.0,182.5 162.0,173.5" fill="#b45309"/><line x1="104" y1="136" x2="224.0" y2="136.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="234,136 224.0,140.5 224.0,131.5" fill="#b45309"/><line x1="42" y1="66" x2="162.0" y2="66.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="172,66 162.0,70.5 162.0,61.5" fill="#b45309"/><line x1="104" y1="24" x2="224.0" y2="24.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="234,24 224.0,28.5 224.0,19.5" fill="#b45309"/><circle cx="42" cy="178" r="3.2" fill="#0f172a"/><circle cx="172" cy="178" r="3.2" fill="#0f172a"/><circle cx="234" cy="136" r="3.2" fill="#0f172a"/><circle cx="104" cy="136" r="3.2" fill="#0f172a"/><circle cx="42" cy="66" r="3.2" fill="#0f172a"/><circle cx="172" cy="66" r="3.2" fill="#0f172a"/><circle cx="234" cy="24" r="3.2" fill="#0f172a"/><circle cx="104" cy="24" r="3.2" fill="#0f172a"/><text x="31" y="190" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="177" y="193" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="247" y="140" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="93" y="133" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><text x="30" y="66" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text><text x="183" y="79" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="246" y="21" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="95" y="17" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H</text></svg>
:::

::: exemple Deux arêtes opposées d'un cube

Dans un cube ABCDEFGH (ABCD en bas ; E, F, G, H au-dessus de A, B, C, D), montrer que AE⃗ = CG⃗ puis comparer AC⃗ et EG⃗.

1. Les arêtes [AE] et [CG] sont parallèles, de même longueur et de même sens : ACGE est un parallélogramme.
2. Ses côtés opposés donnent AE⃗ = CG⃗, et aussi AC⃗ = EG⃗.
3. La face ABCD et la face EFGH ont donc la même diagonale vectorielle.

:::

> ⚠️ Piège classique : conclure AB⃗ = CD⃗ parce que AB = CD. Deux vecteurs de même norme peuvent avoir des directions différentes : dans un cube, toutes les arêtes ont la même longueur.

::: retenir
AB⃗ = DC⃗ signifie que [AC] et [BD] ont le même milieu. La longueur seule ne suffit pas.
:::

::: verifie À toi : retrouver les vecteurs égaux
Dans le cube ABCDEFGH (E, F, G, H au-dessus de A, B, C, D), cite trois vecteurs égaux à AD⃗ portés par des arêtes.

---

BC⃗, FG⃗ et EH⃗.
:::

## ➕ Additionner des vecteurs

Un ascenseur monte de trois étages, puis un chariot avance dans le couloir.
Quel déplacement unique remplace les deux ?

::: definition
Soit O, A, B des points tels que u⃗ = OA⃗ et v⃗ = OB⃗. Soit C le point tel que [OC] et [AB] aient le même milieu. La **somme** u⃗ + v⃗ est le vecteur OC⃗.
:::

::: propriete
- **Relation de Chasles** : pour tous points A, B, C, AB⃗ + BC⃗ = AC⃗.
- Si A, B, C ne sont pas alignés : ABCD est un parallélogramme, si et seulement si, AB⃗ + AD⃗ = AC⃗.
- u⃗ + v⃗ = v⃗ + u⃗, u⃗ + 0⃗ = u⃗ et (u⃗ + v⃗) + w⃗ = u⃗ + (v⃗ + w⃗).
- Tout vecteur u⃗ a un unique **opposé** −u⃗, tel que u⃗ + (−u⃗) = 0⃗. L'opposé de AB⃗ est BA⃗.
:::

::: figure Dans le cube, le chemin A → B → C → G a la même somme que le trajet direct AG⃗ (en pointillés)
<svg viewBox="0 0 270 205"><title>Cube ABCDEFGH : le chemin de A à G par B puis C, et le vecteur AG</title><line x1="42" y1="178" x2="172" y2="178" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="172" y1="178" x2="234" y2="136" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="234" y1="136" x2="104" y2="136" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="104" y1="136" x2="42" y2="178" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="42" y1="66" x2="172" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="172" y1="66" x2="234" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="234" y1="24" x2="104" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="104" y1="24" x2="42" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="42" y1="178" x2="42" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="172" y1="178" x2="172" y2="66" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="234" y1="136" x2="234" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="104" y1="136" x2="104" y2="24" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="42" y1="178" x2="162.0" y2="178.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="172,178 162.0,182.5 162.0,173.5" fill="#b45309"/><line x1="172" y1="178" x2="225.7" y2="141.6" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="234,136 228.2,145.3 223.2,137.9" fill="#b45309"/><line x1="234" y1="136" x2="234.0" y2="34.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="234,24 238.5,34.0 229.5,34.0" fill="#b45309"/><line x1="42" y1="178" x2="226.2" y2="30.3" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="5 4"/><polygon points="234,24 229.0,33.8 223.4,26.7" fill="#0f6e56"/><circle cx="42" cy="178" r="3.2" fill="#0f172a"/><circle cx="172" cy="178" r="3.2" fill="#0f172a"/><circle cx="234" cy="136" r="3.2" fill="#0f172a"/><circle cx="104" cy="136" r="3.2" fill="#0f172a"/><circle cx="42" cy="66" r="3.2" fill="#0f172a"/><circle cx="172" cy="66" r="3.2" fill="#0f172a"/><circle cx="234" cy="24" r="3.2" fill="#0f172a"/><circle cx="104" cy="24" r="3.2" fill="#0f172a"/><text x="31" y="190" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="177" y="193" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="247" y="140" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="93" y="133" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><text x="30" y="66" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text><text x="183" y="79" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="246" y="21" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="95" y="17" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H</text></svg>
:::

::: exemple Réduire avec des points non reliés

ABCD est un tétraèdre. Réduire s⃗ = AC⃗ − BC⃗ + BD⃗.

1. On remplace −BC⃗ par son égal CB⃗ : s⃗ = AC⃗ + CB⃗ + BD⃗.
2. Chasles deux fois : AC⃗ + CB⃗ = AB⃗, puis AB⃗ + BD⃗ = AD⃗.
3. Donc s⃗ = AD⃗.

:::

> ⚠️ Piège classique : enchaîner AB⃗ + CB⃗ comme un Chasles. Les lettres doivent se suivre : transforme d'abord les vecteurs en égaux ou en opposés.

::: retenir
AB⃗ + BC⃗ = AC⃗ et BA⃗ = −AB⃗. Dans un parallélépipède, AB⃗ + AD⃗ + AE⃗ = AG⃗ (diagonale).
:::

::: verifie À toi : un détour
ABCD est un tétraèdre. Réduire BC⃗ + DB⃗ + AD⃗.

---

On range : AD⃗ + DB⃗ + BC⃗ = AC⃗.
:::

## ✖️ Multiplier par un réel

Trois cordes tendues depuis le sommet d'une tente tétraédrique se rejoignent au-dessus du centre du sol.
Comment exprimer ce « centre » avec des vecteurs ?

::: definition
Soit u⃗ = OA⃗ non nul et α un réel. Le vecteur αu⃗ est OM⃗, où M est le point de la droite (OA) d'**abscisse α** dans le repère (O, A). On pose aussi α0⃗ = 0⃗.
:::

::: propriete
- Pour A ≠ B : AM⃗ = αAB⃗, si et seulement si, A, M, B sont alignés et M a pour abscisse α dans le repère (A, B).
- (α + β)u⃗ = αu⃗ + βu⃗, α(βu⃗) = (αβ)u⃗ et α(u⃗ + v⃗) = αu⃗ + αv⃗.
- 1u⃗ = u⃗, (−1)u⃗ = −u⃗ et (−α)u⃗ = −(αu⃗).
- αu⃗ = 0⃗, si et seulement si, α = 0 ou u⃗ = 0⃗.
:::

Le **centre de gravité** G d'un triangle ABC vérifie GA⃗ + GB⃗ + GC⃗ = 0⃗. Il est sur la médiane issue de A, aux deux tiers à partir de A.

::: figure Une face ABC d'un tétraèdre : G sur la médiane (AI), avec AG⃗ = (2/3)AI⃗
<svg viewBox="0 0 270 205"><title>Tétraèdre ABCD : G centre de gravité de la face ABC, sur la médiane AI</title><line x1="120" y1="22" x2="30" y2="150" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="120" y1="22" x2="150" y2="188" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="120" y1="22" x2="238" y2="128" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="30" y1="150" x2="150" y2="188" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="150" y1="188" x2="238" y2="128" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/><line x1="30" y1="150" x2="238" y2="128" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="120" y1="22" x2="90.0" y2="169.0" stroke="#0f6e56" stroke-width="2.2" stroke-linecap="round"/><circle cx="90.0" cy="169.0" r="3.2" fill="#0f6e56"/><circle cx="100.0" cy="120.0" r="3.2" fill="#b45309"/><text x="86.0" y="186.0" font-size="14" font-weight="700" text-anchor="middle" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><text x="88.0" y="124.0" font-size="14" font-weight="700" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><circle cx="120" cy="22" r="3.2" fill="#0f172a"/><circle cx="30" cy="150" r="3.2" fill="#0f172a"/><circle cx="150" cy="188" r="3.2" fill="#0f172a"/><circle cx="238" cy="128" r="3.2" fill="#0f172a"/><text x="120" y="15" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="19" y="156" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="150" y="204" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="250" y="133" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text></svg>
:::

::: exemple Le vecteur DG⃗ pour la face ABC

ABCD est un tétraèdre et G le centre de gravité de ABC. Exprimer DG⃗.

1. Par Chasles : DA⃗ = DG⃗ + GA⃗, DB⃗ = DG⃗ + GB⃗ et DC⃗ = DG⃗ + GC⃗.
2. On additionne : DA⃗ + DB⃗ + DC⃗ = 3DG⃗ + (GA⃗ + GB⃗ + GC⃗).
3. La parenthèse est nulle. Donc DG⃗ = (1/3)(DA⃗ + DB⃗ + DC⃗).

:::

> ⚠️ Piège classique : placer G au milieu de la médiane. G est aux deux tiers à partir du sommet, au tiers à partir du milieu du côté.

::: retenir
G centre de gravité de ABC : pour tout point M, MA⃗ + MB⃗ + MC⃗ = 3MG⃗.
:::

::: verifie À toi : réduire une expression
Réduire 4(u⃗ − v⃗) − 2(u⃗ − 3v⃗).

---

4u⃗ − 4v⃗ − 2u⃗ + 6v⃗ = 2u⃗ + 2v⃗.
:::

## 📏 Colinéarité et droites

Une tyrolienne part d'un pylône A et suit toujours la même direction u⃗.
Quels points de l'espace peut-elle atteindre ?

::: definition
Deux vecteurs sont **colinéaires** si l'un est le produit de l'autre par un réel.
:::

::: propriete
Soit A un point et u⃗ un vecteur **non nul**. L'ensemble des points M tels que AM⃗ et u⃗ soient colinéaires est la droite **𝒟(A, u⃗)** ; (A, u⃗) est un **repère cartésien** de cette droite, et M ∈ 𝒟(A, u⃗), si et seulement si, il existe un unique réel α tel que AM⃗ = αu⃗.

u⃗ et v⃗ étant non nuls, 𝒟(A, u⃗) est parallèle à 𝒟(B, v⃗), si et seulement si, u⃗ et v⃗ sont colinéaires.
:::

Deux droites parallèles sont soit **strictement parallèles**, soit **confondues** : elles sont confondues quand B appartient à 𝒟(A, u⃗).

::: exemple La droite des milieux dans un tétraèdre

ABCD est un tétraèdre, I le milieu de [AB] et J le milieu de [AD]. Montrer que (IJ) est parallèle à (BD).

1. IJ⃗ = IA⃗ + AJ⃗ = (1/2)BA⃗ + (1/2)AD⃗ = (1/2)BD⃗.
2. IJ⃗ et BD⃗ sont colinéaires : les droites (IJ) et (BD) sont parallèles.
3. Elles sont strictement parallèles, car I n'est pas sur (BD).

:::

> ⚠️ Piège classique : dire « vecteurs colinéaires, donc droites strictement parallèles ». Elles peuvent être confondues : teste si un point de l'une est sur l'autre.

::: retenir
Parallèles : vecteurs directeurs colinéaires. Confondues : en plus, elles ont un point commun.
:::

::: verifie À toi : des points alignés
Trois points vérifient PR⃗ = −3PQ⃗, avec P ≠ Q. Où est R ?

---

R est sur (PQ), d'abscisse −3 dans le repère (P, Q) : de l'autre côté de P par rapport à Q.
:::

## 🪟 Combinaisons linéaires et plans

Sur le sol d'un hangar, deux rails non parallèles permettent d'atteindre tout point du plan.
Que faut-il pour les décrire par des nombres ?

::: definition
w⃗ est une **combinaison linéaire** de u⃗ et v⃗ s'il existe deux réels α et β tels que w⃗ = αu⃗ + βv⃗. Si l'un des trois vecteurs est combinaison linéaire des deux autres, la famille {u⃗, v⃗, w⃗} est **liée** (vecteurs linéairement dépendants). Sinon elle est **libre**.
:::

::: propriete
- Soit u⃗ et v⃗ **non colinéaires**. Les points M tels que AM⃗ soit combinaison linéaire de u⃗ et v⃗ forment le plan **𝒫(A, u⃗, v⃗)** ; (A, u⃗, v⃗) est un **repère cartésien** de ce plan, et M y appartient, si et seulement si, AM⃗ = xu⃗ + yv⃗ avec un unique couple (x, y).
- O, A, B, C sont coplanaires, si et seulement si, {OA⃗, OB⃗, OC⃗} est liée.
:::

::: figure Le point M du plan de repère (A, u⃗, v⃗) : AM⃗ = 2u⃗ + 1,5v⃗
<svg viewBox="0 0 330 200"><title>Dans le plan de repère A, u, v, le point M vérifie AM = 2u + 1,5v</title><polygon points="12,180 262,180 318,40 68,40" fill="#0f6e56" opacity="0.10"/><polygon points="12,180 262,180 318,40 68,40" fill="none" stroke="#0f6e56" stroke-width="1.4"/><line x1="200" y1="150" x2="254.0" y2="87.0" stroke="#64748b" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="114.0" y1="87.0" x2="254.0" y2="87.0" stroke="#64748b" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="130" y1="150" x2="200" y2="150" stroke="#64748b" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="96" y1="108" x2="114.0" y2="87.0" stroke="#64748b" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="60" y1="150" x2="244.5" y2="90.1" stroke="#0f6e56" stroke-width="2.6" stroke-linecap="round"/><polygon points="254.0,87.0 245.9,94.4 243.1,85.8" fill="#0f6e56"/><line x1="60" y1="150" x2="120.0" y2="150.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="130,150 120.0,154.5 120.0,145.5" fill="#b45309"/><line x1="60" y1="150" x2="89.5" y2="115.6" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="96,108 92.9,118.5 86.1,112.7" fill="#b45309"/><circle cx="60" cy="150" r="3.2" fill="#0f172a"/><circle cx="254.0" cy="87.0" r="3.2" fill="#0f172a"/><text x="49" y="156" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="130" y="169" font-size="14" font-weight="700" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u</text><line x1="126.2" y1="156" x2="133.8" y2="156" stroke="#b45309" stroke-width="1.2" stroke-linecap="round"/><polygon points="135.8,156 130.8,153.4 130.8,158.6" fill="#b45309"/><text x="83" y="108" font-size="14" font-weight="700" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v</text><line x1="79.2" y1="95" x2="86.8" y2="95" stroke="#b45309" stroke-width="1.2" stroke-linecap="round"/><polygon points="88.8,95 83.8,92.4 83.8,97.6" fill="#b45309"/><text x="267.0" y="85.0" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><text x="204" y="169" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2u</text><line x1="196.4" y1="156" x2="211.6" y2="156" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><polygon points="213.6,156 208.6,153.4 208.6,158.6" fill="#0f172a"/><text x="92.0" y="87.0" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,5v</text><line x1="76.8" y1="74.0" x2="107.2" y2="74.0" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round"/><polygon points="109.2,74.0 104.2,71.4 104.2,76.6" fill="#0f172a"/></svg>
:::

::: exemple Trois vecteurs dans un parallélépipède

ABCDEFGH est un parallélépipède (E, F, G, H au-dessus de A, B, C, D). La famille {AF⃗, EH⃗, AG⃗} est-elle liée ?

1. FG⃗ = EH⃗ : les arêtes [FG] et [EH] sont parallèles, de même sens et de même longueur.
2. Par Chasles, AG⃗ = AF⃗ + FG⃗ = AF⃗ + EH⃗.
3. AG⃗ est combinaison linéaire des deux autres : la famille est liée. Les points A, F, G et D sont coplanaires, car AD⃗ = EH⃗.

:::

> ⚠️ Piège classique : croire qu'une famille est libre parce que ses vecteurs sont deux à deux non colinéaires. u⃗, v⃗ et u⃗ + v⃗ sont deux à deux non colinéaires si u⃗ et v⃗ le sont, mais la famille est liée.

::: retenir
Plan : un point et deux vecteurs non colinéaires. Quatre points coplanaires : les trois vecteurs issus de l'un d'eux sont liés.
:::

::: verifie À toi : un point et un plan
ABCD est un tétraèdre et AM⃗ = 3AB⃗ − 2AC⃗. Le point M est-il dans le plan (ABC) ?

---

Oui : AM⃗ est combinaison linéaire de AB⃗ et AC⃗, qui sont non colinéaires.
:::

## 🧱 Droites et plans parallèles

Un câble est tendu dans un entrepôt, parallèlement au toit.
Comment le prouver sans mesurer d'angle ?

::: propriete
Soit u⃗, v⃗, w⃗ non nuls, avec v⃗ et w⃗ non colinéaires. La droite 𝒟(A, u⃗) est parallèle au plan 𝒫(B, v⃗, w⃗), si et seulement si, {u⃗, v⃗, w⃗} est liée.
:::

::: propriete
Soit u⃗, v⃗ non colinéaires et u'⃗, v'⃗ non colinéaires. Les plans 𝒫(A, u⃗, v⃗) et 𝒫'(B, u'⃗, v'⃗) sont parallèles, si et seulement si, {u⃗, v⃗, u'⃗} **et** {u⃗, v⃗, v'⃗} sont liées.
:::

Ici « parallèle » comprend le cas où la droite est contenue dans le plan, et le cas des plans confondus.

::: exemple Les plans (ACF) et (DEG) d'un parallélépipède

ABCDEFGH est un parallélépipède (E, F, G, H au-dessus de A, B, C, D).

1. Le plan (DEG) a pour vecteurs directeurs DE⃗ et EG⃗.
2. EG⃗ = AC⃗ : il est directeur du plan (ACF).
3. DE⃗ = DA⃗ + AE⃗ = CB⃗ + BF⃗ = CF⃗ = AF⃗ − AC⃗ : il est combinaison linéaire de AC⃗ et AF⃗.
4. Les deux familles sont liées : (ACF) et (DEG) sont parallèles.

:::

> ⚠️ Piège classique : vérifier un seul des deux vecteurs. Deux plans qui partagent une direction peuvent être sécants : il faut tester u'⃗ **et** v'⃗.

::: retenir
Droite et plan : une famille liée à tester. Deux plans : deux familles à tester.
:::

::: verifie À toi : une arête et une face
Dans un parallélépipède ABCDEFGH (E, F, G, H au-dessus de A, B, C, D), la droite (BG) est-elle parallèle au plan (ADE) ?

---

Oui : BG⃗ = AH⃗ = AD⃗ + AE⃗, donc {BG⃗, AD⃗, AE⃗} est liée.
:::

## 🗺️ Bases, repères et coordonnées

Pour placer un capteur dans un entrepôt, il faut trois nombres.
Que mesurent-ils exactement ?

::: definition
Le triplet (i⃗, j⃗, k⃗) est une **base** de 𝒲 si la famille {i⃗, j⃗, k⃗} n'est pas liée. (O, i⃗, j⃗, k⃗) est alors un **repère cartésien** de ℰ. Pour quatre points, (AB⃗, AC⃗, AD⃗) est une base, si et seulement si, A, B, C, D ne sont pas coplanaires.
:::

::: propriete
- Tout vecteur u⃗ s'écrit d'une seule façon xi⃗ + yj⃗ + zk⃗ : (x ; y ; z) sont ses **composantes**.
- Tout point M vérifie OM⃗ = xi⃗ + yj⃗ + zk⃗ pour un seul triplet : ses **coordonnées**, abscisse x, ordonnée y, cote z.
- Les composantes de αu⃗ + βv⃗ sont (αa + βa' ; αb + βb' ; αc + βc'), avec u⃗(a ; b ; c) et v⃗(a' ; b' ; c').
- MN⃗ a pour composantes (x' − x ; y' − y ; z' − z) et le milieu de [MN] a pour coordonnées ((x + x')/2 ; (y + y')/2 ; (z + z')/2).
:::

::: figure Dans le repère (O, i⃗, j⃗, k⃗), le point M(3 ; 4 ; 3) : on avance de 3 selon i⃗, de 4 selon j⃗, puis on monte de 3 selon k⃗
<svg viewBox="0 0 320 215"><title>Repère O, i, j, k : le point M de coordonnées 3, 4 et 3</title><line x1="100" y1="130" x2="19.9" y2="191.9" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="12,198 17.2,188.3 22.7,195.4" fill="#0f172a"/><line x1="100" y1="130" x2="280.0" y2="130.0" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="290,130 280.0,134.5 280.0,125.5" fill="#0f172a"/><line x1="100" y1="130" x2="100.0" y2="17.6" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="100,7.6 104.5,17.6 95.5,17.6" fill="#0f172a"/><line x1="34" y1="181" x2="186" y2="181" stroke="#64748b" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="252" y1="130" x2="186" y2="181" stroke="#64748b" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="186" y1="181" x2="186" y2="79" stroke="#64748b" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="100" y1="28" x2="186" y2="79" stroke="#64748b" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="100" y1="130" x2="186" y2="181" stroke="#64748b" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><line x1="100" y1="130" x2="85.9" y2="140.9" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="78,147 83.2,137.3 88.7,144.4" fill="#b45309"/><line x1="100" y1="130" x2="128.0" y2="130.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="138,130 128.0,134.5 128.0,125.5" fill="#b45309"/><line x1="100" y1="130" x2="100.0" y2="106.0" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/><polygon points="100,96 104.5,106.0 95.5,106.0" fill="#b45309"/><circle cx="100" cy="130" r="3.2" fill="#0f172a"/><circle cx="186" cy="79" r="3.2" fill="#0f6e56"/><text x="91" y="126" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="199" y="79" font-size="14" font-weight="700" text-anchor="middle" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><text x="67" y="149" font-size="14" font-weight="700" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i</text><line x1="63.2" y1="136" x2="70.8" y2="136" stroke="#b45309" stroke-width="1.2" stroke-linecap="round"/><polygon points="72.8,136 67.8,133.4 67.8,138.6" fill="#b45309"/><text x="140" y="123" font-size="14" font-weight="700" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">j</text><line x1="136.2" y1="110" x2="143.8" y2="110" stroke="#b45309" stroke-width="1.2" stroke-linecap="round"/><polygon points="145.8,110 140.8,107.4 140.8,112.6" fill="#b45309"/><text x="89" y="102" font-size="14" font-weight="700" text-anchor="middle" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">k</text><line x1="85.2" y1="89" x2="92.8" y2="89" stroke="#b45309" stroke-width="1.2" stroke-linecap="round"/><polygon points="94.8,89 89.8,86.4 89.8,91.6" fill="#b45309"/><text x="30" y="175" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="252" y="122" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="90" y="32" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text></svg>
:::

::: exemple Deux vecteurs sont-ils colinéaires ?

Dans un repère, A(2 ; 0 ; −3), B(4 ; 6 ; 1) et C(5 ; 9 ; 3). Les points A, B, C sont-ils alignés ?

1. AB⃗(2 ; 6 ; 4) et AC⃗(3 ; 9 ; 6).
2. On cherche α tel que AC⃗ = αAB⃗ : la première composante donne α = 3/2.
3. On vérifie les deux autres : (3/2) × 6 = 9 et (3/2) × 4 = 6.
4. AC⃗ = (3/2)AB⃗ : les points sont alignés.

:::

> ⚠️ Piège classique : s'arrêter après deux composantes. Le même réel doit convenir aux **trois**.

::: retenir
Composantes de MN⃗ : extrémité moins origine. Milieu : demi-somme des coordonnées.
:::

::: verifie À toi : le milieu
Dans un repère, M(5 ; −2 ; 7) et N(1 ; 4 ; −3). Coordonnées du milieu de [MN] ?

---

((5 + 1)/2 ; (−2 + 4)/2 ; (7 − 3)/2) = (3 ; 1 ; 2).
:::

## 🔢 Le déterminant de trois vecteurs

Résoudre un système pour savoir si trois vecteurs sont liés est long.
Un seul nombre peut répondre.

::: definition
Dans une base ℬ, soit u⃗(a ; b ; c), v⃗(a' ; b' ; c') et w⃗(a'' ; b'' ; c''). Le **déterminant** det_ℬ(u⃗, v⃗, w⃗) s'écrit entre barres, avec une colonne par vecteur : ses trois lignes sont « a a' a'' », « b b' b'' » et « c c' c'' ».

Il vaut a(b'c'' − c'b'') − b(a'c'' − c'a'') + c(a'b'' − b'a'').
:::

::: propriete
Théorème **admis** : (u⃗, v⃗, w⃗) est une base de 𝒲, si et seulement si, son déterminant dans une base quelconque est différent de 0.
:::

Quatre points A, B, C, D sont donc coplanaires, si et seulement si, det_ℬ(AB⃗, AC⃗, AD⃗) = 0.

::: exemple Calculer et conclure

u⃗(2 ; 1 ; 0), v⃗(1 ; 0 ; 3) et w⃗(0 ; 2 ; 1).

1. Première colonne : a = 2, b = 1, c = 0.
2. a(b'c'' − c'b'') = 2 × (0 × 1 − 3 × 2) = −12.
3. −b(a'c'' − c'a'') = −1 × (1 × 1 − 3 × 0) = −1. Le dernier terme est nul car c = 0.
4. Le déterminant vaut −13, différent de 0 : (u⃗, v⃗, w⃗) est une base.

:::

> ⚠️ Piège classique : oublier le signe « − » devant le deuxième terme du développement.

::: retenir
Déterminant non nul : base (famille libre). Déterminant nul : famille liée.
:::

::: verifie À toi : liée ou libre
u⃗(1 ; 2 ; 3), v⃗(0 ; 1 ; 4), w⃗(2 ; 5 ; 10). Calcule det(u⃗, v⃗, w⃗).

---

1 × (1 × 10 − 4 × 5) − 2 × (0 × 10 − 4 × 2) + 3 × (0 × 5 − 1 × 2) = −10 + 16 − 6 = 0 : la famille est liée (w⃗ = 2u⃗ + v⃗).
:::

---

> 🏆 Bravo : tu sais passer d'une figure de l'espace aux vecteurs, puis des vecteurs aux nombres.
