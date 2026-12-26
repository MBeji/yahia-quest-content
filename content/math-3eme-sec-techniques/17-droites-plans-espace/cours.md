# 📐 Droites et plans de l'espace — les tenir avec des équations

> 💡 «Un point et une direction font une droite ; un point et deux directions font un plan.»

Tête de découpe d'une machine, panneau solaire sur sa charpente, câble tendu jusqu'au sol : pour les placer au millimètre, on les décrit par des nombres. Dans tout le chapitre, l'espace est muni d'un repère cartésien (O, i⃗, j⃗, k⃗). Huit notions, chacune vérifiée sur place.

## 🧭 Représentation paramétrique d'une droite

La tête d'une machine de découpe part de A(2, 5, 1). À chaque seconde, elle se déplace du vecteur u⃗(3, −2, 4), toujours dans le même sens.
Comment écrire les coordonnées de tous les points de sa trajectoire ?

::: definition
Soit A un point et u⃗ un vecteur non nul. L'ensemble des points M tels que AM⃗ = α.u⃗, avec α ∈ ℝ, est la droite notée **D(A, u⃗)** ; u⃗ est un **vecteur directeur** de cette droite.
Avec A(x₀, y₀, z₀) et u⃗(a, b, c), une **représentation paramétrique** de D(A, u⃗) est :
$$ x = x₀ + αa ;  y = y₀ + αb ;  z = z₀ + αc  (α ∈ ℝ) $$
:::

::: figure La droite D passe par A et par B, avec AB⃗ = u⃗(3, −2, 4) ; le pavé montre les trois composantes du déplacement
<svg viewBox="0 0 340 300"><title>La droite D passant par A, de vecteur directeur u égal au vecteur AB, avec le pavé des composantes</title><path d="M143.8 217.7 L93.0 268.5" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M143.8 217.7 L239.7 217.7" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M143.8 217.7 L143.8 26.0" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M143.8 26.0 L93.0 76.8" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M143.8 26.0 L239.7 26.0" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M239.7 217.7 L188.8 268.5" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M239.7 217.7 L239.7 26.0" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M239.7 26.0 L188.8 76.8" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M93.0 268.5 L188.8 268.5" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M93.0 268.5 L93.0 76.8" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M93.0 76.8 L188.8 76.8" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M188.8 268.5 L188.8 76.8" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round"/><path d="M298.3 274.0 L41.7 27.5" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><path d="M239.7 217.7 L93.0 76.8" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linecap="round"/><path d="M93.0 76.8 L102.3 80.6 L97.1 85.9 Z" fill="#0f6e56"/><circle cx="239.7" cy="217.7" r="4" fill="#0f172a"/><circle cx="93.0" cy="76.8" r="4" fill="#0f172a"/><text x="252.7" y="231.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="79.0" y="74.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="128.0" y="140.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M122.0 126.0 H133.0 M130.0 123.0 L134.0 126.0 L130.0 129.0" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="55.7" y="31.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

Sur la figure, B est la position au bout d'une seconde : passer de A à B, c'est ajouter u⃗ une fois.

::: exemple La trajectoire de la tête de découpe

1. A(2, 5, 1) et u⃗(3, −2, 4) donnent x = 2 + 3α ; y = 5 − 2α ; z = 1 + 4α.
2. Au bout de 2 secondes, α = 2 : la tête est en (8, 1, 9).
3. C(−4, 9, −7) est-il sur D ? La première équation donne α = −2 ; alors y = 9 et z = −7 : oui.
4. F(−4, 9, 7) : la même valeur α = −2 donne z = −7, et non 7 : F n'est pas sur D. **Une seule valeur** de α doit convenir aux trois équations.
5. Pour la droite (BC) avec B(1, 0, 4) et C(1, 3, −2), on prend BC⃗(0, 3, −6) : x = 1 ; y = 3α ; z = 4 − 6α.

:::

::: piege
**Erreur : lire le vecteur directeur dans les constantes.** Dans x = 7 − α ; y = 4α ; z = 5, les nombres 7, 0 et 5 sautent aux yeux. Ce sont pourtant les coordonnées d'un **point** (celui de α = 0). Le vecteur directeur est formé des coefficients de α : (−1, 4, 0).
:::

::: propriete
Une droite a une infinité de représentations paramétriques : on peut prendre un autre de ses points, ou remplacer u⃗ par un vecteur colinéaire non nul.
Cas limite : si une composante de u⃗ est nulle, la coordonnée correspondante est constante sur toute la droite.
:::

::: verifie À toi : la droite (EF)
E(3, −1, 2) et F(5, 2, 2). Écrire une représentation paramétrique de (EF), puis dire si G(9, 8, 2) est sur (EF).

---

EF⃗(2, 3, 0), donc x = 3 + 2α ; y = −1 + 3α ; z = 2. Pour G, x donne α = 3, puis y = 8 et z = 2 : G est sur (EF).
:::

::: retenir
Droite : un point dans les constantes, un vecteur directeur dans les coefficients de α, et la même valeur de α pour les trois coordonnées.
:::

## 🪟 Représentation cartésienne d'une droite

Dans un atelier, deux cloisons planes se coupent suivant une arête. Cette arête est une droite.
Peut-on la décrire sans paramètre, avec les seules équations des deux cloisons ?

::: definition
Une **représentation cartésienne** d'une droite est un système de **deux** équations du premier degré en x, y, z, celles de deux plans sécants (les équations de plans sont étudiées plus loin). La droite est l'ensemble des points qui vérifient les deux.
:::

::: figure Le plan x = 2 et le plan z = 3 se coupent suivant la droite D des points (2, y, 3)
<svg viewBox="0 0 340 270"><title>Les plans x = 2 et z = 3 se coupent suivant la droite D</title><path d="M93.5 80.8 L22.0 152.2 L246.5 152.2 L318.0 80.8 Z" fill="#0f6e56" fill-opacity="0.14" stroke="none"/><path d="M61.7 247.3 L286.2 247.3 L286.2 22.7 L61.7 22.7 Z" fill="#b45309" fill-opacity="0.14" stroke="none"/><path d="M61.7 247.3 L286.2 247.3" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M286.2 247.3 L286.2 22.7" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M286.2 22.7 L61.7 22.7" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M61.7 22.7 L61.7 112.5" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M61.7 112.5 L61.7 152.2" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M61.7 152.2 L61.7 247.3" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M93.5 80.8 L61.8 112.5" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M61.8 112.5 L22.0 152.2" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M22.0 152.2 L246.5 152.2" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M246.5 152.2 L318.0 80.8" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M318.0 80.8 L286.2 80.8" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M286.2 80.8 L93.5 80.8" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M61.7 112.5 L286.2 112.5" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round"/><text x="299.2" y="116.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="280.2" y="15.7" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x = 2</text><text x="262.5" y="160.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">z = 3</text></svg>
:::

Sur la figure, un point de D vérifie à la fois x = 2 et z = 3 ; y reste libre.

::: exemple Éliminer le paramètre
D : x = 1 + 2α ; y = 4 − α ; z = −2 + 3α.

1. On isole α dans la première équation : α = (x − 1)/2.
2. On reporte dans y : y = 4 − (x − 1)/2, soit x + 2y − 9 = 0.
3. On reporte dans z : z = −2 + 3(x − 1)/2, soit 3x − 2z − 7 = 0.
4. D a pour représentation cartésienne x + 2y − 9 = 0 et 3x − 2z − 7 = 0.

:::

::: exemple Retrouver un paramètre
D : x + y − 2z − 1 = 0 et x − y + 4z − 5 = 0.

1. On pose z = α, et il reste x + y = 1 + 2α et x − y = 5 − 4α.
2. La somme donne x = 3 − α, la différence donne y = −2 + 3α.
3. D : x = 3 − α ; y = −2 + 3α ; z = α. Elle passe par (3, −2, 0) et a pour vecteur directeur (−1, 3, 1).

:::

::: piege
**Erreur : ne garder qu'une des deux équations.** x + 2y − 9 = 0 a suffi pour calculer y, d'où la tentation. Mais seule, elle décrit un plan : (9, 0, 0) la vérifie sans être sur D, car 3×9 − 2×0 − 7 = 20 ≠ 0.
:::

::: propriete
De la forme paramétrique à la forme cartésienne : on élimine α. Dans l'autre sens : on prend une inconnue comme paramètre et on résout le système pour les deux autres.
Cas limite : si les deux triplets de coefficients de x, y, z sont proportionnels, le système ne définit pas une droite : il est impossible, ou il définit un plan.
:::

::: verifie À toi : une coordonnée bloquée
Donner une représentation paramétrique de D : y − 4 = 0 et x + 2z − 6 = 0.

---

On pose z = α : x = 6 − 2α ; y = 4 ; z = α.
:::

::: retenir
Deux équations de plans sécants pour une droite ; un point doit vérifier les deux.
:::

## 🔀 Positions relatives de deux droites

Deux conduites traversent un local technique. Vues de face, elles semblent se croiser.
Se touchent-elles vraiment, sont-elles parallèles, ou passent-elles l'une au-dessus de l'autre ?

::: definition
Deux droites sont **parallèles** si leurs vecteurs directeurs sont colinéaires : elles sont alors confondues ou strictement parallèles. Sinon, elles sont **sécantes** (un point commun) ou **non coplanaires** (aucun plan ne les contient).
:::

::: figure Dans le cube, (HG) est parallèle à (AB), (BF) la coupe en B, et (EH) n'est pas coplanaire avec (AB)
<svg viewBox="0 0 320 270"><title>Cube ABCDEFGH avec les droites (AB), (HG), (BF) et (EH) mises en évidence</title><path d="M59.0 236.0 L208.2 236.0" fill="none" stroke="#0f172a" stroke-width="3.6" stroke-linecap="round"/><path d="M208.2 236.0 L261.0 183.2" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round"/><path d="M261.0 183.2 L111.8 183.2" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M111.8 183.2 L59.0 236.0" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M59.0 86.8 L208.2 86.8" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round"/><path d="M208.2 86.8 L261.0 34.0" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round"/><path d="M261.0 34.0 L111.8 34.0" fill="none" stroke="#0f6e56" stroke-width="3.6" stroke-linecap="round"/><path d="M111.8 34.0 L59.0 86.8" fill="none" stroke="#7c3aed" stroke-width="3.6" stroke-linecap="round"/><path d="M59.0 236.0 L59.0 86.8" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round"/><path d="M208.2 236.0 L208.2 86.8" fill="none" stroke="#b45309" stroke-width="3.6" stroke-linecap="round"/><path d="M261.0 183.2 L261.0 34.0" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round"/><path d="M111.8 183.2 L111.8 34.0" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="5 4"/><circle cx="59.0" cy="236.0" r="3" fill="#0f172a"/><text x="48.0" y="250.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="208.2" cy="236.0" r="3" fill="#0f172a"/><text x="217.2" y="252.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><circle cx="261.0" cy="183.2" r="3" fill="#0f172a"/><text x="273.0" y="191.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="111.8" cy="183.2" r="3" fill="#0f172a"/><text x="101.8" y="178.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><circle cx="59.0" cy="86.8" r="3" fill="#0f172a"/><text x="46.0" y="86.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="208.2" cy="86.8" r="3" fill="#0f172a"/><text x="219.2" y="82.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="261.0" cy="34.0" r="3" fill="#0f172a"/><text x="271.0" y="28.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><circle cx="111.8" cy="34.0" r="3" fill="#0f172a"/><text x="103.8" y="26.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text></svg>
:::

Sur la figure, (EH) et (AB) n'ont pas la même direction, et pourtant elles ne se rencontrent pas.

::: exemple Les deux conduites
D : x = 2 + α ; y = 1 − 2α ; z = 3 + α et D′ : x = 1 + β ; y = −6 + β ; z = 11 − 2β.

1. u⃗(1, −2, 1) et v⃗(1, 1, −2) ne sont pas colinéaires : les droites ne sont pas parallèles.
2. On cherche un point commun avec **deux paramètres distincts** : 2 + α = 1 + β et 1 − 2α = −6 + β donnent α = 2 et β = 3.
3. Troisième équation : 3 + 2 = 5 et 11 − 6 = 5. Les droites sont sécantes en I(4, −3, 5).
4. Si D′ a z = 10 − 2β, la troisième équation devient 5 = 4 : D et D′ sont non coplanaires. On le confirme avec A(2, 1, 3) sur D et B(1, −6, 10) sur D′ : le déterminant de AB⃗(−1, −7, 7), u⃗, v⃗ vaut −3, et non 0.

:::

::: exemple Deux droites de même direction
D comme ci-dessus, E(0, 5, 1) et w⃗(−2, 4, −2).

1. w⃗ = −2u⃗ : D(E, w⃗) est parallèle à D.
2. E est sur D (α = −2 donne (0, 5, 1)) : les deux droites sont confondues.
3. En passant par (0, 5, 2), qui n'est pas sur D, elle serait strictement parallèle à D.

:::

::: piege
**Erreur : déclarer les droites sécantes dès que deux équations ont donné α et β.** Deux équations pour deux inconnues semblent suffire. Avec z = 10 − 2β, on trouve pourtant α = 2 et β = 3, alors que les droites ne se touchent pas. La troisième équation décide.
:::

::: methode
1. Tester la colinéarité des vecteurs directeurs.
2. Colinéaires : chercher si un point de l'une est sur l'autre.
3. Sinon, avec u⃗, v⃗ directeurs, A sur D et B sur D′ : si le déterminant de AB⃗, u⃗, v⃗ est nul, les droites sont sécantes ; s'il ne l'est pas, elles sont non coplanaires.
4. Pour le point commun, résoudre avec α et β, puis vérifier la troisième équation.

Cas limite : des vecteurs directeurs colinéaires annulent toujours ce déterminant ; d'où l'ordre des étapes.
:::

::: verifie À toi : deux écritures différentes
D : x = α ; y = 2 + α ; z = 1 − α et D′ : x − y + 2 = 0 et x + z − 4 = 0. Quelle est leur position ?

---

On reporte D dans D′ : α − 2 − α + 2 = 0 toujours, mais α + 1 − α − 4 = −3 ≠ 0 : aucun point commun. D′ est dirigée par (1, 1, −1), comme D : elles sont strictement parallèles.
:::

::: retenir
Colinéarité d'abord, point commun ensuite ; non parallèles ne veut pas dire sécantes.
:::

## 🧱 Représentation paramétrique d'un plan

Un panneau solaire est fixé en trois points A(2, 0, 1), B(3, 2, 1) et C(2, 1, 4).
Comment repérer n'importe quel point du plan qui porte ce panneau ?

::: definition
Soit u⃗ et v⃗ deux vecteurs **non colinéaires** et A un point. L'ensemble des points M tels que AM⃗, u⃗ et v⃗ sont coplanaires est le plan **P(A, u⃗, v⃗)**. M est dans ce plan quand AM⃗ = α.u⃗ + β.v⃗, avec (α, β) ∈ ℝ². Avec u⃗(a, b, c) et v⃗(a′, b′, c′) :
$$ x = x₀ + αa + βa′ ;  y = y₀ + αb + βb′ ;  z = z₀ + αc + βc′ $$
:::

::: figure On atteint M depuis A en avançant de 2 fois u⃗ puis d'une fois v⃗ : α = 2 et β = 1
<svg viewBox="0 0 340 230"><title>Le point M du plan, obtenu depuis A par deux fois le vecteur u puis une fois le vecteur v</title><path d="M63.0 66.7 L324.0 66.7 L277.0 163.3 L16.0 163.3 Z" fill="#0f6e56" fill-opacity="0.1" stroke="none"/><path d="M63.0 66.7 L324.0 66.7" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M324.0 66.7 L277.0 163.3" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M277.0 163.3 L16.0 163.3" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M16.0 163.3 L63.0 66.7" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M240.0 86.0 L221.2 124.7" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M72.1 124.7 L221.2 124.7" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M165.4 86.0 L240.0 86.0" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M90.9 86.0 L165.4 86.0" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linecap="round"/><path d="M165.4 86.0 L156.1 89.7 L156.1 82.3 Z" fill="#b45309"/><path d="M90.9 86.0 L72.1 124.7" fill="none" stroke="#7c3aed" stroke-width="2.4" stroke-linecap="round"/><path d="M72.1 124.7 L72.8 114.7 L79.5 118.0 Z" fill="#7c3aed"/><circle cx="90.9" cy="86.0" r="4" fill="#0f172a"/><circle cx="221.2" cy="124.7" r="4" fill="#0f172a"/><text x="78.9" y="82.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="235.2" y="130.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="131.9" y="79.0" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M125.9 65.0 H136.9 M133.9 62.0 L137.9 65.0 L133.9 68.0" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="66.6" y="115.2" text-anchor="middle" font-size="13" font-weight="700" fill="#7c3aed" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M60.6 101.2 H71.6 M68.6 98.2 L72.6 101.2 L68.6 104.2" fill="none" stroke="#7c3aed" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

Sur la figure, les deux paramètres jouent le rôle de coordonnées dans le plan.

::: exemple Le plan du panneau

1. AB⃗(1, 2, 0) et AC⃗(0, 1, 3) ne sont pas colinéaires : A, B, C définissent un plan.
2. P(A, AB⃗, AC⃗) : x = 2 + α ; y = 2α + β ; z = 1 + 3β.
3. D(4, 5, 4) : x donne α = 2, y donne β = 1, et z = 4 : D est sur le panneau.
4. E(4, 5, 7) : mêmes α et β, mais z = 4 ≠ 7 : E est hors du plan.

:::

::: piege
**Erreur : croire que deux paramètres donnent toujours un plan.** Avec u⃗(1, −2, 3) et v⃗(−2, 4, −6), on écrit sans peine x = 1 + α − 2β, et ainsi de suite. Mais v⃗ = −2u⃗ : AM⃗ = (α − 2β).u⃗, on ne parcourt qu'une droite.
:::

::: propriete
Un plan est déterminé par trois points non alignés, par une droite et un point extérieur, ou par deux droites sécantes ou strictement parallèles. Dans chaque cas, on en tire un point et deux vecteurs non colinéaires.
Cas limite : trois points alignés ne déterminent pas un plan.
:::

::: verifie À toi : avec deux directions
Écrire le plan passant par E(1, 0, −2) de vecteurs directeurs u⃗(2, 1, 0) et v⃗(0, 0, 1). F(5, 2, 9) y est-il ?

---

x = 1 + 2α ; y = α ; z = −2 + β. F convient avec α = 2 et β = 11.
:::

::: retenir
Plan : un point, deux vecteurs non colinéaires, deux paramètres.
:::

## 🧮 Équation cartésienne d'un plan

Contrôler qu'un point est sur le panneau solaire oblige à chercher α et β.
Existe-t-il une seule égalité en x, y, z qui fasse ce contrôle d'un coup ?

::: propriete
Tout plan a une équation cartésienne ax + by + cz + d = 0 avec (a, b, c) ≠ (0, 0, 0). Réciproquement, une telle équation est toujours celle d'un plan.
M est dans P(A, u⃗, v⃗) si et seulement si le déterminant de AM⃗, u⃗, v⃗ est nul.
:::

::: exemple L'équation du panneau
A(2, 0, 1), u⃗(1, 2, 0) et v⃗(0, 1, 3).

1. AM⃗(x − 2, y, z − 1).
2. On regroupe les six produits de la règle de Sarrus suivant x − 2, y et z − 1 ; le terme du milieu prend un signe moins. Le déterminant de AM⃗, u⃗, v⃗ vaut (x − 2)(2×3 − 1×0) − y(1×3 − 0×0) + (z − 1)(1×1 − 0×2).
3. Cela donne 6(x − 2) − 3y + (z − 1), d'où P : 6x − 3y + z − 13 = 0.
4. Contrôle avec B(3, 2, 1) : 18 − 6 + 1 − 13 = 0.
5. Retour aux paramètres : z = 13 − 6x + 3y, donc x = α ; y = β ; z = 13 − 6α + 3β.

:::

::: exemple Le plan des deux conduites
Les conduites D et D′ étudiées plus haut se coupent en I(4, −3, 5), avec u⃗(1, −2, 1) et v⃗(1, 1, −2).

1. Le plan qui les contient passe par I et a pour vecteurs directeurs u⃗ et v⃗, non colinéaires.
2. IM⃗(x − 4, y + 3, z − 5) : le déterminant de IM⃗, u⃗, v⃗ vaut 3(x − 4) + 3(y + 3) + 3(z − 5).
3. On divise par 3 : x + y + z − 6 = 0.
4. Contrôle avec (2, 1, 3), un point de D : 2 + 1 + 3 − 6 = 0.

:::

::: piege
**Erreur : lire x + 2y − 4 = 0 comme une droite.** Dans le plan, c'était bien l'équation d'une droite. Dans l'espace, z n'apparaît pas, donc z est libre : (2, 1, 0) et (2, 1, 50) conviennent. C'est un plan.
:::

::: methode
Choisir un point et deux vecteurs non colinéaires : AB⃗ et AC⃗ pour trois points ; le vecteur directeur d'une droite que le plan contient, ou à laquelle il est parallèle. Si le plan contient une droite et un point hors d'elle, le second vecteur va d'un point de la droite à ce point. Écrire ensuite que le déterminant est nul.
Cas limites : z = 4 est le plan de cote 4 ; x = −1 est le plan d'abscisse −1.
:::

::: verifie À toi : une équation
Trouver une équation du plan passant par E(1, 1, 0) de vecteurs directeurs (1, 0, 2) et (0, 1, −1).

---

Le déterminant vaut (x − 1)(0 − 2) − (y − 1)(−1 − 0) + z(1 − 0), soit −2x + y + z + 1 = 0.
:::

::: retenir
Déterminant nul de AM⃗, u⃗, v⃗ : on obtient ax + by + cz + d = 0.
:::

## ➡️ Vecteurs d'un plan

On veut fixer une gaine électrique droite le long d'une paroi plane P : 3x + 2y − z − 4 = 0.
Quelles directions restent parallèles à la paroi ?

::: definition
u⃗ est un **vecteur de P** s'il admet un représentant dans P. Un **vecteur directeur** de P est un vecteur de P non nul, qu'on associe à un second non colinéaire.
:::

::: figure Le vecteur u⃗ est un vecteur de P ; le vecteur w⃗ sort du plan
<svg viewBox="0 0 340 210"><title>Un vecteur u couché dans le plan P et un vecteur w qui sort de P</title><path d="M76.0 122.1 L18.0 180.0 L264.0 180.0 L322.0 122.1 Z" fill="#0f6e56" fill-opacity="0.14" stroke="none"/><path d="M76.0 122.1 L18.0 180.0" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M18.0 180.0 L264.0 180.0" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M264.0 180.0 L322.0 122.1" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M322.0 122.1 L76.0 122.1" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M72.5 158.3 L160.8 143.8" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linecap="round"/><path d="M160.8 143.8 L152.2 149.0 L151.0 141.6 Z" fill="#b45309"/><path d="M194.6 151.1 L246.0 30.0" fill="none" stroke="#7c3aed" stroke-width="2.4" stroke-linecap="round"/><path d="M246.0 30.0 L245.8 40.0 L239.0 37.1 Z" fill="#7c3aed"/><path d="M246.0 30.0 L246.0 136.6" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/><circle cx="194.6" cy="151.1" r="3" fill="#0f172a"/><text x="118.7" y="143.1" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M112.7 129.1 H123.7 M120.7 126.1 L124.7 129.1 L120.7 132.1" fill="none" stroke="#b45309" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="207.3" y="90.5" text-anchor="middle" font-size="13" font-weight="700" fill="#7c3aed" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">w</text><path d="M201.3 76.5 H212.3 M209.3 73.5 L213.3 76.5 L209.3 79.5" fill="none" stroke="#7c3aed" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="250.0" y="174.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

Sur la figure, u⃗ se couche dans le plan, ce que w⃗ ne fait pas.

::: propriete
Soit P : ax + by + cz + d = 0. Le vecteur u⃗(p, q, r) est un vecteur de P si et seulement si ap + bq + cr = 0.
Une droite D est parallèle à P si et seulement si un vecteur directeur de D est un vecteur de P.
:::

::: exemple Deux directions pour la gaine

1. u⃗(1, −1, 1) : 3×1 + 2×(−1) − 1 = 0, c'est un vecteur de P.
2. w⃗(1, 1, 1) : 3 + 2 − 1 = 4 ≠ 0, la gaine s'écarterait de la paroi.
3. Deux vecteurs directeurs : (1, 0, 3) et (0, 1, 2), trouvés en annulant tour à tour q puis p.

:::

::: piege
**Erreur : prendre (a, b, c) pour un vecteur du plan.** Le triplet (3, 2, −1) est le premier qu'on lit dans l'équation. Mais 3×3 + 2×2 + (−1)×(−1) = 14 ≠ 0 : ce n'est pas un vecteur de P.
:::

::: verifie À toi : deux vecteurs directeurs
Donner deux vecteurs directeurs de Q : x − 2y + z + 3 = 0.

---

Par exemple (2, 1, 0) et (−1, 0, 1) : 2 − 2 + 0 = 0 et −1 − 0 + 1 = 0, et ils ne sont pas colinéaires.
:::

::: retenir
Vecteur de P : ap + bq + cr = 0, sans le terme d.
:::

## 🎯 Positions relatives d'une droite et d'un plan

Un foret suit la droite D : x = 1 + α ; y = 2 − α ; z = 3 + 2α, devant une tôle plane.
La perce-t-il, la longe-t-il, ou est-il posé dessus ?

::: definition
Une droite et un plan sont **sécants** s'ils ont un seul point commun. Sinon ils sont **parallèles** : la droite est **incluse** dans le plan, ou **strictement parallèle** au plan (aucun point commun).
:::

::: figure La droite D traverse le plan P en un point I ; sa partie située sous le plan est en pointillés
<svg viewBox="0 0 340 270"><title>La droite D traverse le plan P au point I ; la partie située sous le plan est en pointillés</title><path d="M76.0 109.7 L18.0 167.7 L264.0 167.7 L322.0 109.7 Z" fill="#0f6e56" fill-opacity="0.16" stroke="none"/><path d="M76.0 109.7 L18.0 167.7" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M18.0 167.7 L264.0 167.7" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M264.0 167.7 L322.0 109.7" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M322.0 109.7 L76.0 109.7" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-linecap="round"/><path d="M223.6 58.0 L170.0 138.7" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><path d="M170.0 138.7 L150.8 167.6" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M150.8 167.6 L121.3 212.0" fill="none" stroke="#0f172a" stroke-width="2.4" stroke-linecap="round"/><circle cx="170.0" cy="138.7" r="5" fill="#b45309"/><text x="185.0" y="144.7" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="236.6" y="64.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="250.0" y="161.7" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text></svg>
:::

Sur la figure, I est le seul point commun.

::: exemple Le foret perce la tôle
P : 2x + y + z − 10 = 0.

1. u⃗(1, −1, 2) : 2 − 1 + 2 = 3 ≠ 0, donc D n'est pas parallèle à P.
2. On reporte D dans P : 2(1 + α) + (2 − α) + (3 + 2α) − 10 = 0, soit 3α − 3 = 0.
3. α = 1 : le point percé est I(2, 1, 5).

:::

::: exemple Deux tôles parallèles au foret

1. Q : x + 3y + z − 4 = 0 : 1 − 3 + 2 = 0, donc D est parallèle à Q.
2. A(1, 2, 3) est sur D : 1 + 6 + 3 − 4 = 6 ≠ 0. D est strictement parallèle à Q.
3. R : x + 3y + z − 10 = 0 : cette fois A vérifie l'équation, D est incluse dans R.

:::

::: piege
**Erreur : conclure « incluse » ou « sans point commun » dès que u⃗ est un vecteur du plan.** La figure qu'on imagine n'est qu'une des deux possibles. Il faut encore tester un point de D dans l'équation du plan.
:::

::: methode
Tester u⃗ dans le plan. S'il n'est pas un vecteur de P : un point d'intersection, obtenu en reportant D dans l'équation. S'il l'est : D est incluse dans P si un point de D y est, strictement parallèle sinon.
Cas limite : si le plan est donné par des paramètres, on écrit d'abord son équation.
:::

::: verifie À toi : droite et plan
Position de D : x = 4 − α ; y = 1 + α ; z = 2α et de P : x + 3y − z − 7 = 0 ?

---

(−1, 1, 2) donne −1 + 3 − 2 = 0, et (4, 1, 0) donne 4 + 3 − 0 − 7 = 0 : D est incluse dans P.
:::

::: retenir
Vecteur d'abord, point ensuite : sécante, strictement parallèle ou incluse.
:::

## 📚 Positions relatives de deux plans

Deux tôles d'un capot ont pour équations P : x + 2y − z + 1 = 0 et Q : 2x − y + 3z − 3 = 0.
Se rejoignent-elles, et suivant quelle ligne ?

::: definition
Deux plans sont **sécants** si leur intersection est une droite ; il existe alors un vecteur de l'un qui n'est pas un vecteur de l'autre. Sinon ils sont **parallèles** : confondus, ou strictement parallèles (aucun point commun).
:::

::: propriete
Soit P : ax + by + cz + d = 0 et P′ : a′x + b′y + c′z + d′ = 0, avec a′b′c′ ≠ 0. P et P′ sont parallèles si et seulement si a/a′ = b/b′ = c/c′. Si k est ce quotient, ils sont confondus quand d = kd′, et strictement parallèles sinon.
Si l'un de a′, b′, c′ est nul, on écrit que (a, b, c) et (a′, b′, c′) sont proportionnels, sans diviser par zéro.
Pour des plans sécants dont l'un est donné par des paramètres, on reporte x, y, z dans l'équation de l'autre : la relation obtenue entre α et β ne laisse qu'un paramètre, celui de la droite commune.
:::

::: exemple La ligne de jonction du capot

1. 1/2 et 2/(−1) sont différents : les plans sont sécants.
2. On pose z = α : x + 2y = α − 1 et 2x − y = 3 − 3α.
3. On trouve x = 1 − α et y = α − 1 : la jonction est x = 1 − α ; y = α − 1 ; z = α.

:::

::: exemple Un plan donné par des paramètres
P : x = α ; y = 1 + β ; z = α + β et Q : 2x + y − z − 3 = 0.

1. On reporte P dans Q : 2α + (1 + β) − (α + β) − 3 = 0, soit α = 2.
2. Ici la relation fixe α, et β reste libre : P et Q sont sécants suivant la droite x = 2 ; y = 1 + β ; z = 2 + β.
3. Contrôle avec (2, 1, 2), le point de β = 0 : 4 + 1 − 2 − 3 = 0.

:::

::: figure Les plans d'une même famille peuvent tous contenir une droite D
<svg viewBox="0 0 340 240"><title>Trois plans d'une même famille contiennent tous la droite D</title><path d="M62.0 167.1 L291.9 167.1 L318.0 52.9 L88.1 52.9 Z" fill="#7c3aed" fill-opacity="0.13" stroke="none"/><path d="M62.0 167.1 L291.9 167.1 L278.0 72.9 L48.1 72.9 Z" fill="#b45309" fill-opacity="0.13" stroke="none"/><path d="M62.0 167.1 L291.9 167.1 L251.9 187.1 L22.0 187.1 Z" fill="#0f6e56" fill-opacity="0.13" stroke="none"/><path d="M291.9 167.1 L251.9 187.1" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M251.9 187.1 L22.0 187.1" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M22.0 187.1 L62.0 167.1" fill="none" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><path d="M291.9 167.1 L278.0 72.9" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M278.0 72.9 L48.1 72.9" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M48.1 72.9 L62.0 167.1" fill="none" stroke="#b45309" stroke-width="1.6" stroke-linecap="round"/><path d="M291.9 167.1 L318.0 52.9" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-linecap="round"/><path d="M318.0 52.9 L88.1 52.9" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-linecap="round"/><path d="M88.1 52.9 L83.6 72.9" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-linecap="round"/><path d="M83.6 72.9 L62.0 167.1" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M62.0 167.1 L291.9 167.1" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round"/><text x="304.9" y="175.1" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

Sur la figure, on fait tourner un plan autour de D.

::: exemple Une famille de plans
Pour tout réel m, Pₘ : x + my − z + 2m − 3 = 0.

1. Le coefficient de x vaut 1 : chaque Pₘ est bien un plan.
2. On regroupe : (x − z − 3) + m(y + 2) = 0.
3. La droite x − z − 3 = 0 et y + 2 = 0 vérifie cette égalité pour tout m : elle est dans tous les plans Pₘ.

:::

::: piege
**Erreur : conclure « confondus » dès que (a, b, c) sont proportionnels.** 4x − 2y + 2z + 1 = 0 ressemble au double de 2x − y + z + 1 = 0. Mais le double serait 4x − 2y + 2z + 2 = 0 : les deux plans sont strictement parallèles.
:::

::: verifie À toi : la jonction avec un plan horizontal
Représentation paramétrique de l'intersection de 3x + y − z + 1 = 0 et z = 2.

---

z = 2 donne 3x + y − 1 = 0 : x = α ; y = 1 − 3α ; z = 2.
:::

::: retenir
Coefficients de x, y, z proportionnels : parallèles, et d décide ; sinon, sécants suivant une droite.
:::

> 🏆 Les huit notions sont en place : tu passes d'une figure à des paramètres, des paramètres à une équation, et tu tranches les positions par le calcul.
