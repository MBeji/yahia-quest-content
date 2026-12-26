# 🧭 Produit scalaire dans le plan — un nombre pour lire angles et longueurs

> 💡 «Deux vecteurs entrent, un nombre sort, et ce nombre parle d'angle droit et de distances.»

Effort d'un treuil, portée d'une grue, position d'un capteur : ces questions mêlent des longueurs et des angles. Le produit scalaire les réunit dans un seul calcul. Huit notions, chacune vérifiée sur place.

## ⚡ Définir le produit scalaire

On tire un chariot de A à B, sur 15 m, avec une force F⃗ de 80 N inclinée de π/3 sur le déplacement.
Le travail vaut W = F × AB × cos (π/3). Quel nombre ce calcul associe-t-il aux deux vecteurs F⃗ et AB⃗ ?

::: definition
Le **produit scalaire** de deux vecteurs u⃗ et v⃗ du plan est le réel noté u⃗.v⃗ :
u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos (u⃗, v⃗)^ si u⃗ ≠ 0⃗ et v⃗ ≠ 0⃗ ; u⃗.v⃗ = 0 si l'un des deux est nul.
‖u⃗‖ est la **norme** de u⃗. Pour A ≠ B et A ≠ C : AB⃗.AC⃗ = AB × AC × cos BAC^.
:::

::: figure La force fait un angle de 60° avec le déplacement AB⃗ : le travail est le nombre F⃗.AB⃗
<svg viewBox="0 0 340 175"><title>Une force inclinée à 60 degrés sur un chariot qui avance de A à B</title><line x1="30" y1="152" x2="320" y2="152" stroke="#94a3b8" stroke-width="2"/><rect x="62" y="124" width="56" height="22" rx="3" fill="#e2e8f0"/><line x1="90" y1="140" x2="290" y2="140" stroke="#0f172a" stroke-width="2.4"/><path d="M290 140 L280.0 144.0 L280.0 136.0 z" fill="#0f172a"/><line x1="90" y1="140" x2="145.0" y2="44.7" stroke="#d97706" stroke-width="2.4"/><path d="M145.0 44.7 L143.5 55.4 L136.5 51.4 z" fill="#d97706"/><polyline points="124.0,140.0 124.0,139.1 124.0,138.2 123.9,137.3 123.8,136.4 123.7,135.6 123.6,134.7 123.4,133.8 123.3,132.9 123.1,132.1 122.8,131.2 122.6,130.3 122.3,129.5 122.0,128.7 121.7,127.8 121.4,127.0 121.1,126.2 120.7,125.4 120.3,124.6 119.9,123.8 119.4,123.0 119.0,122.2 118.5,121.5 118.0,120.7 117.5,120.0 117.0,119.3 116.4,118.6 115.9,117.9 115.3,117.2 114.7,116.6 114.0,116.0 113.4,115.3 112.8,114.7 112.1,114.1 111.4,113.6 110.7,113.0 110.0,112.5 109.3,112.0 108.5,111.5 107.8,111.0 107.0,110.6" fill="none" stroke="#0f6e56" stroke-width="2.2"/><circle cx="90" cy="140" r="3.8" fill="#0f172a"/><circle cx="290" cy="140" r="3.8" fill="#0f172a"/><text x="78" y="120" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="304" y="145" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="161.0" y="60.7" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><path d="M155.0 46.7 H166.0 M163.0 43.7 L167.0 46.7 L163.0 49.7" fill="none" stroke="#d97706" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="137" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text></svg>
:::

::: exemple Le travail sur le chariot

1. ‖F⃗‖ = 80 et ‖AB⃗‖ = 15 : ce sont les deux normes.
2. cos (π/3) = 1/2, donc F⃗.AB⃗ = 80 × 15 × 1/2 = 600 : le travail vaut 600 J.
3. Une retenue de 80 N à 2π/3 du déplacement donne 80 × 15 × (−1/2) = −600 J : elle s'oppose au mouvement.

:::

::: piege
**Erreur : prendre l'angle d'un triangle quand les vecteurs n'ont pas la même origine.** ABC est équilatéral de côté 4. Écrire AB⃗.CA⃗ = 4 × 4 × cos (π/3) tente, car A est dans les deux noms. Mais CA⃗ est l'opposé de AC⃗ : l'angle de AB⃗ et CA⃗ mesure 2π/3, et AB⃗.CA⃗ = −8.
:::

::: propriete
Pour u⃗ et v⃗ non nuls, u⃗.v⃗ a le signe de cos (u⃗, v⃗)^ : positif si l'angle géométrique est aigu, nul s'il est droit, négatif s'il est obtus.
Le sens de rotation ne compte pas, car cos (−θ) = cos θ.
:::

::: verifie À toi : un angle obtus
‖u⃗‖ = 6, ‖v⃗‖ = 5 et (u⃗, v⃗)^ = 3π/4. Calculer u⃗.v⃗.

---

u⃗.v⃗ = 6 × 5 × (−√2/2) = −15√2. Le résultat est négatif, car l'angle est obtus.
:::

::: retenir
u⃗.v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos (u⃗, v⃗)^ : c'est un réel, et non un vecteur.
:::

## 📏 Le projeté orthogonal

Un wagonnet roule sur un rail (AB). Un câble tire vers un point C situé hors du rail.
Quelle partie de AC⃗ compte pour le mouvement le long du rail ?

::: propriete
A ≠ B, et H est le **projeté orthogonal** de C sur (AB). Alors AB⃗.AC⃗ = AB⃗.AH⃗, donc :
AB⃗.AC⃗ = AB × AH si AB⃗ et AH⃗ sont de même sens ;
AB⃗.AC⃗ = −AB × AH s'ils sont de sens contraires.
Cas limite : si H = A, alors AB⃗.AC⃗ = 0.
:::

::: figure H est du côté de B dans le dessin de gauche, du côté opposé dans celui de droite
<svg viewBox="0 0 400 185"><title>Projeté orthogonal H de C : du côté de B à gauche, du côté opposé à droite</title><line x1="15" y1="150" x2="150" y2="150" stroke="#94a3b8" stroke-width="1.5"/><line x1="30" y1="150" x2="130" y2="150" stroke="#0f172a" stroke-width="2.4"/><path d="M130 150 L120.0 154.0 L120.0 146.0 z" fill="#0f172a"/><line x1="30" y1="150" x2="100" y2="50" stroke="#d97706" stroke-width="2.4"/><path d="M100 50 L97.5 60.5 L91.0 55.9 z" fill="#d97706"/><line x1="100" y1="50" x2="100" y2="150" stroke="#0f6e56" stroke-width="2" stroke-dasharray="6 4"/><polyline points="91,150 91,141 100,141" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="30" cy="150" r="3.8" fill="#0f172a"/><circle cx="100" cy="150" r="3.8" fill="#0f6e56"/><circle cx="130" cy="150" r="3.8" fill="#0f172a"/><circle cx="100" cy="50" r="3.8" fill="#d97706"/><text x="30" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="130" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="100" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="100" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><line x1="200" y1="150" x2="390" y2="150" stroke="#94a3b8" stroke-width="1.5"/><line x1="270" y1="150" x2="370" y2="150" stroke="#0f172a" stroke-width="2.4"/><path d="M370 150 L360.0 154.0 L360.0 146.0 z" fill="#0f172a"/><line x1="270" y1="150" x2="215" y2="50" stroke="#d97706" stroke-width="2.4"/><path d="M215 50 L223.3 56.8 L216.3 60.7 z" fill="#d97706"/><line x1="215" y1="50" x2="215" y2="150" stroke="#0f6e56" stroke-width="2" stroke-dasharray="6 4"/><polyline points="224,150 224,141 215,141" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="270" cy="150" r="3.8" fill="#0f172a"/><circle cx="215" cy="150" r="3.8" fill="#0f6e56"/><circle cx="370" cy="150" r="3.8" fill="#0f172a"/><circle cx="215" cy="50" r="3.8" fill="#d97706"/><text x="270" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="370" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="215" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="215" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text></svg>
:::

::: exemple Deux positions du point C

1. AB = 6, AH = 4, H sur la demi-droite [AB) : AB⃗.AC⃗ = 6 × 4 = 24.
2. Mêmes longueurs, mais A entre H et B : les sens sont contraires, AB⃗.AC⃗ = −24.
3. La hauteur CH n'intervient pas : déplacer C sur la perpendiculaire (CH) ne change rien.

:::

::: piege
**Erreur : écrire AB⃗.AC⃗ = AB × AC sans le cosinus.** Elle tente parce que les deux longueurs sont sur le dessin. Ce produit n'est juste que si C est sur la demi-droite [AB) ; en général il faut AH, la longueur de la projection.
:::

::: verifie À toi : dans un rectangle
ABCD est un rectangle avec AB = 7 et AD = 3. Calculer CD⃗.AC⃗.

---

CD⃗ = −AB⃗. Le projeté de C sur (AB) est B, donc AB⃗.AC⃗ = 7 × 7 = 49 et CD⃗.AC⃗ = −49.
:::

::: retenir
Projeter un vecteur sur la direction de l'autre, puis multiplier les longueurs avec le signe du sens.
:::

## 🧮 Règles de calcul et orthogonalité

Deux câbles exercent sur un crochet les forces u⃗ et v⃗. L'effort total est u⃗ + v⃗.
Comment obtenir sa norme sans dessiner le parallélogramme des forces ?

::: definition
Le **carré scalaire** de u⃗ est u⃗² = u⃗.u⃗. On a u⃗² = ‖u⃗‖², donc ‖u⃗‖ = √(u⃗²).
u⃗ et v⃗ sont **orthogonaux** si et seulement si u⃗.v⃗ = 0 (le vecteur nul est orthogonal à tout vecteur).
:::

::: propriete
Pour tous vecteurs u⃗, v⃗, w⃗ et tout réel α :
- u⃗.v⃗ = v⃗.u⃗ ;
- u⃗.(v⃗ + w⃗) = u⃗.v⃗ + u⃗.w⃗ (propriété admise) ;
- (αu⃗).v⃗ = u⃗.(αv⃗) = α(u⃗.v⃗).

On en déduit : (u⃗ + v⃗)² = u⃗² + 2u⃗.v⃗ + v⃗², (u⃗ − v⃗)² = u⃗² − 2u⃗.v⃗ + v⃗² et (u⃗ + v⃗).(u⃗ − v⃗) = u⃗² − v⃗².
:::

::: exemple Développer comme en algèbre
On sait que ‖u⃗‖ = 5, ‖v⃗‖ = 4 et u⃗.v⃗ = 10.

1. (u⃗ + v⃗)² = 25 + 2 × 10 + 16 = 61, donc ‖u⃗ + v⃗‖ = √61.
2. (2u⃗ − v⃗).(u⃗ + 3v⃗) = 2u⃗² + 5u⃗.v⃗ − 3v⃗² = 50 + 50 − 48 = 52.
3. tu⃗ + v⃗ est orthogonal à u⃗ quand 25t + 10 = 0, soit t = −2/5.

:::

::: piege
**Erreur : écrire (u⃗ + v⃗)² = u⃗² + v⃗².** Elle tente parce qu'on additionne deux forces. Le double produit 2u⃗.v⃗ manque : l'égalité n'est vraie que si u⃗ et v⃗ sont orthogonaux.
:::

::: verifie À toi : l'angle droit
‖u⃗‖ = 2, ‖v⃗‖ = 3 et ‖u⃗ + v⃗‖² = 13. Les vecteurs sont-ils orthogonaux ?

---

13 = 4 + 2u⃗.v⃗ + 9, donc u⃗.v⃗ = 0 : oui, ils sont orthogonaux.
:::

::: retenir
On développe comme avec des réels, et u⃗² vaut ‖u⃗‖². Orthogonaux : produit scalaire nul.
:::

## 📐 Le troisième côté d'un triangle

Une grue a un mât AB de 7 m et une flèche AC de 15 m, qui fait 60° avec le mât. Un câble relie B à C.
Quelle longueur de câble faut-il, sans angle droit dans le triangle ?

::: propriete
Dans un triangle ABC, on pose a = BC, b = AC, c = AB et Â = BAC^. Alors :
a² = b² + c² − 2bc cos Â.
On a aussi b² = a² + c² − 2ac cos B̂ et c² = a² + b² − 2ab cos Ĉ.
:::

::: figure Le mât de 7 m et la flèche de 15 m enferment l'angle de 60° : le câble [BC] mesure 13 m
<svg viewBox="0 0 320 250"><title>Grue : mât AB de 7 m, flèche AC de 15 m faisant 60 degrés avec le mât, câble BC</title><line x1="10" y1="225" x2="310" y2="225" stroke="#94a3b8" stroke-width="2"/><line x1="50" y1="225" x2="50" y2="106" stroke="#0f172a" stroke-width="4"/><line x1="50" y1="225" x2="270.8" y2="97.5" stroke="#d97706" stroke-width="4"/><line x1="50" y1="106" x2="270.8" y2="97.5" stroke="#0f6e56" stroke-width="2"/><polyline points="81.2,207.0 80.2,205.4 79.1,203.8 78.0,202.3 76.8,200.9 75.5,199.5 74.1,198.2 72.7,197.0 71.2,195.9 69.6,194.8 68.0,193.8 66.3,192.9 64.6,192.1 62.9,191.4 61.1,190.8 59.3,190.2 57.5,189.8 55.6,189.4 53.8,189.2 51.9,189.0 50.0,189.0" fill="none" stroke="#0f172a" stroke-width="2.2"/><circle cx="50" cy="225" r="3.8" fill="#0f172a"/><circle cx="50" cy="106" r="3.8" fill="#0f172a"/><circle cx="270.8" cy="97.5" r="3.8" fill="#0f172a"/><text x="36" y="242" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="36" y="104" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="284.8" y="101.5" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="28" y="172" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7 m</text><text x="176" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15 m</text><text x="162" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">13 m</text><text x="86" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60°</text></svg>
:::

::: exemple La longueur du câble, puis le chemin inverse

1. BC⃗ = AC⃗ − AB⃗, donc BC² = AC² − 2AB⃗.AC⃗ + AB² : c'est l'origine de la formule.
2. BC² = 225 + 49 − 2 × 15 × 7 × 1/2 = 169 : le câble mesure 13 m.
3. Inversement, pour a = 7, b = 5, c = 3 : cos Â = (25 + 9 − 49)/(2 × 5 × 3) = −1/2, donc Â = 2π/3.

:::

::: piege
**Erreur : perdre le signe du cosinus d'un angle obtus.** Avec Â = 2π/3, cos Â = −1/2 : le terme −2bc cos Â devient **+ bc**, et le côté a est plus long que dans un triangle rectangle.
:::

::: methode
AB⃗.AC⃗ se calcule aussi avec les trois côtés : AB⃗.AC⃗ = (AB² + AC² − BC²)/2.
Cas limite : si Â = π/2, cos Â = 0 et la formule redonne le théorème de Pythagore.
:::

::: verifie À toi : avec les côtés
AB = 4, AC = 5 et BC = 6. Calculer AB⃗.AC⃗.

---

AB⃗.AC⃗ = (16 + 25 − 36)/2 = 5/2.
:::

::: retenir
a² = b² + c² − 2bc cos Â : deux côtés et l'angle compris donnent le troisième.
:::

## 🗺️ Dans un repère orthonormé

Un bras de robot repère ses pièces par des coordonnées, sans rapporteur.
Comment obtenir un angle à partir des seules coordonnées de deux vecteurs ?

::: definition
La base (i⃗, j⃗) est **orthonormée** si et seulement si i⃗.j⃗ = 0 et i⃗² = j⃗² = 1. Un repère (O, i⃗, j⃗) de base orthonormée est orthonormé.
:::

::: propriete
Dans une base orthonormée, pour u⃗(x ; y) et v⃗(x′ ; y′) :
u⃗.v⃗ = xx′ + yy′ et ‖u⃗‖ = √(x² + y²). D'où AB = √((x_B − x_A)² + (y_B − y_A)²).
Les coordonnées s'obtiennent aussi par produit scalaire : x = u⃗.i⃗ et y = u⃗.j⃗.
Si u⃗ et v⃗ sont non nuls et la base directe : sin (u⃗, v⃗)^ = dét(u⃗, v⃗)/(‖u⃗‖ × ‖v⃗‖), avec dét(u⃗, v⃗) = xy′ − yx′.
:::

::: figure Les vecteurs de coordonnées (√3 ; 1) et (1 ; √3) sont lus dans le repère ; l'angle de u⃗ vers v⃗ reste à calculer
<svg viewBox="0 0 250 225"><title>Deux vecteurs de même origine O dans un repère orthonormé</title><line x1="15" y1="190" x2="235" y2="190" stroke="#94a3b8" stroke-width="1.5"/><line x1="50" y1="215" x2="50" y2="30" stroke="#94a3b8" stroke-width="1.5"/><line x1="171.2" y1="120" x2="171.2" y2="190" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="120" y1="68.8" x2="50" y2="68.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="120" y1="186" x2="120" y2="194" stroke="#0f172a" stroke-width="1.6"/><line x1="46" y1="120" x2="54" y2="120" stroke="#0f172a" stroke-width="1.6"/><line x1="50" y1="190" x2="171.2" y2="120" stroke="#d97706" stroke-width="2.4"/><path d="M171.2 120 L164.5 128.5 L160.5 121.5 z" fill="#d97706"/><line x1="50" y1="190" x2="120" y2="68.8" stroke="#0f6e56" stroke-width="2.4"/><path d="M120 68.8 L118.5 79.5 L111.5 75.5 z" fill="#0f6e56"/><polyline points="91.6,166.0 90.7,164.6 89.8,163.2 88.8,161.8 87.8,160.4 86.8,159.1 85.7,157.9 84.5,156.7 83.3,155.5 82.1,154.3 80.9,153.2 79.6,152.2 78.2,151.2 76.8,150.2 75.4,149.3 74.0,148.4" fill="none" stroke="#0f172a" stroke-width="2"/><circle cx="50" cy="190" r="3.8" fill="#0f172a"/><text x="37" y="206" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="120" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="37" y="125" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="171.2" y="208" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">√3</text><text x="33" y="73.8" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">√3</text><text x="97" y="147" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">?</text><text x="188" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M182 108 H193 M190 105 L194 108 L190 111" fill="none" stroke="#d97706" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="136" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><path d="M130 52 H141 M138 49 L142 52 L138 55" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

::: exemple Un angle, puis une nouvelle base
On prend u⃗(√3 ; 1) et v⃗(1 ; √3) dans un repère orthonormé direct.

1. u⃗.v⃗ = √3 + √3 = 2√3 et ‖u⃗‖ = ‖v⃗‖ = 2, donc cos (u⃗, v⃗)^ = √3/2.
2. dét(u⃗, v⃗) = 3 − 1 = 2, donc sin (u⃗, v⃗)^ = 1/2. La mesure principale est π/6.
3. e₁⃗(0,8 ; 0,6) et e₂⃗(−0,6 ; 0,8) forment une base orthonormée. Pour w⃗(10 ; 5) : w⃗.e₁⃗ = 11 et w⃗.e₂⃗ = −2, les coordonnées de w⃗ dans (e₁⃗, e₂⃗).

:::

::: piege
**Erreur : croiser les coordonnées, en écrivant u⃗.v⃗ = xy′ + yx′.** Elle tente parce que le déterminant croise, lui. Le produit scalaire multiplie abscisse par abscisse et ordonnée par ordonnée.
:::

::: verifie À toi : deux calculs
u⃗(5 ; −2) et v⃗(1 ; 4) dans une base orthonormée. Calculer u⃗.v⃗ et ‖u⃗‖.

---

u⃗.v⃗ = 5 × 1 + (−2) × 4 = −3 et ‖u⃗‖ = √(25 + 4) = √29.
:::

::: retenir
Base orthonormée : u⃗.v⃗ = xx′ + yy′. Le cosinus vient du produit scalaire, le sinus du déterminant.
:::

## 🚧 Vecteur normal et ligne de niveau u⃗.OM⃗ = k

Un capteur placé en O calcule u⃗.OM⃗ pour chaque pièce M du tapis, avec u⃗(2 ; 1) fixe.
Quelles positions de M donnent la même valeur 10 ?

::: definition
Pour f définie sur le plan, la **ligne de niveau** k de f est l'ensemble des points M tels que f(M) = k.
Un **vecteur normal** à une droite D est un vecteur non nul orthogonal à la direction de D.
:::

::: propriete
u⃗ ≠ 0⃗ et OA⃗ = u⃗. La ligne de niveau k de M ↦ u⃗.OM⃗ est la droite perpendiculaire à (OA) en H, avec OH = |k|/‖u⃗‖.
H est sur [OA) si k ≥ 0, et sur la demi-droite opposée si k < 0.
En repère orthonormé, la droite ax + by + c = 0, avec (a ; b) ≠ (0 ; 0), admet n⃗(a ; b) pour vecteur normal.
:::

::: figure Tous les points M de D ont le même projeté H sur (OA), donc la même valeur de OA⃗.OM⃗ = 10
<svg viewBox="0 0 300 260"><title>La ligne de niveau est la droite perpendiculaire à (OA) en H</title><line x1="32.0" y1="230" x2="266" y2="230" stroke="#94a3b8" stroke-width="1.5"/><line x1="50" y1="244.4" x2="50" y2="28.4" stroke="#94a3b8" stroke-width="1.5"/><line x1="50" y1="230" x2="194" y2="158" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="136.4" y1="42.8" x2="237.2" y2="244.4" stroke="#0f6e56" stroke-width="2.6"/><line x1="50" y1="230" x2="122" y2="194" stroke="#d97706" stroke-width="2.4"/><path d="M122 194 L114.8 202.0 L111.3 194.9 z" fill="#d97706"/><line x1="50" y1="230" x2="158" y2="86" stroke="#0f172a" stroke-width="1.6"/><polyline points="186.0,162.0 181.9,154.0 190.0,150.0" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="50" cy="230" r="3.8" fill="#0f172a"/><circle cx="194" cy="158" r="3.8" fill="#0f6e56"/><circle cx="158" cy="86" r="3.8" fill="#0f172a"/><circle cx="122" cy="194" r="3.8" fill="#d97706"/><text x="36" y="246" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="128" y="214" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="211" y="160" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="172" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="233.2" y="208.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

::: exemple Droite, distance, hauteur

1. Sur le tapis, ‖u⃗‖ = √5 et k = 10 : OH = 10/√5 = 2√5. Comme 10 > 0, H est sur [OA) ; toutes les pièces cherchées sont sur la perpendiculaire à (OA) en H.
2. Droite passant par A(1 ; 3) de vecteur normal n⃗(2 ; −1) : AM⃗.n⃗ = 0, soit 2(x − 1) − (y − 3) = 0, donc 2x − y + 1 = 0.
3. Distance de B(4 ; −1) à cette droite : pour M sur la droite, BM⃗.n⃗ = 2(x − 4) − (y + 1) = −1 − 9 = −10. Avec H le projeté de B : BH × √5 = 10, donc BH = 2√5.
4. Dans ABC avec A(2 ; 5), B(0 ; 1) et C(6 ; 3), la hauteur issue de A vérifie AM⃗.BC⃗ = 0, soit 6(x − 2) + 2(y − 5) = 0, donc 3x + y − 11 = 0.

:::

::: piege
**Erreur : prendre (a ; b) pour un vecteur directeur de ax + by + c = 0.** Elle tente parce que a et b sont lus en premier. (a ; b) est normal ; un vecteur directeur est (−b ; a).
:::

::: methode
Deux droites sont perpendiculaires si et seulement si leurs vecteurs normaux sont orthogonaux.
Pour y = ax + b et y = a′x + b′, cela donne aa′ = −1. Cas limite : la droite x = c n'a pas de telle équation, on revient aux vecteurs normaux.
:::

::: verifie À toi : perpendiculaires ?
3x + 5y − 2 = 0 et 10x − 6y + 1 = 0 sont-elles perpendiculaires ?

---

Vecteurs normaux (3 ; 5) et (10 ; −6) : 30 − 30 = 0. Oui.
:::

::: retenir
Pour u⃗ ≠ 0⃗, u⃗.OM⃗ = k décrit une droite de vecteur normal u⃗.
:::

## ⭕ La ligne de niveau MA⃗.MB⃗ = k

Deux bornes A et B sont distantes de 6 m. Un robot M mesure le nombre MA⃗.MB⃗ et doit le garder égal à 16.
Quelle trajectoire suit-il ?

::: propriete
A ≠ B, O est le milieu de [AB] et AB = 2a. Pour tout M : MA⃗.MB⃗ = MO² − a².
La ligne de niveau k est donc l'ensemble des M tels que OM² = a² + k :
- si k < −a², elle est vide ;
- si k = −a², c'est le seul point O ;
- si k > −a², c'est le cercle de centre O et de rayon √(a² + k).

Pour k = 0 : l'ensemble des M tels que MA⃗.MB⃗ = 0 est le **cercle de diamètre [AB]**.
:::

::: figure La trajectoire MA⃗.MB⃗ = 16 est le cercle de centre O et de rayon 5, avec OA = OB = 3
<svg viewBox="0 0 300 250"><title>Cercle de centre O et de rayon 5 ; A et B à la distance 3 de O</title><circle cx="150" cy="125" r="105" fill="none" stroke="#0f6e56" stroke-width="2.4"/><line x1="24" y1="125" x2="276" y2="125" stroke="#94a3b8" stroke-width="1.5"/><line x1="87" y1="125" x2="213" y2="41" stroke="#0f172a" stroke-width="1.8"/><line x1="213" y1="125" x2="213" y2="41" stroke="#0f172a" stroke-width="1.8"/><line x1="150" y1="125" x2="213" y2="41" stroke="#d97706" stroke-width="2.4"/><circle cx="150" cy="125" r="3.8" fill="#0f172a"/><circle cx="87" cy="125" r="3.8" fill="#0f172a"/><circle cx="213" cy="125" r="3.8" fill="#0f172a"/><circle cx="213" cy="41" r="3.8" fill="#d97706"/><text x="150" y="144" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="87" y="144" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="213" y="144" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="225" y="35" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="176" y="86" text-anchor="middle" font-size="13" font-weight="700" fill="#d97706" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text></svg>
:::

::: exemple La trajectoire du robot, puis une équation

1. MA⃗ = MO⃗ + OA⃗ et MB⃗ = MO⃗ − OA⃗, donc MA⃗.MB⃗ = MO² − OA² = MO² − 9.
2. MO² − 9 = 16 donne MO = 5 : le robot suit le cercle de centre O et de rayon 5 m.
3. Pour A(−1 ; 2) et B(5 ; 4), le cercle de diamètre [AB] vérifie (x + 1)(x − 5) + (y − 2)(y − 4) = 0, soit x² + y² − 4x − 6y + 3 = 0.

:::

::: piege
**Erreur : donner √k pour rayon.** Elle tente parce que k est le seul nombre de l'équation. Le rayon est √(a² + k) : ici 5, et non 4.
:::

::: verifie À toi : cas limites
AB = 10. Décrire les ensembles MA⃗.MB⃗ = −25, puis MA⃗.MB⃗ = −30.

---

a = 5. Pour k = −25 = −a², on obtient le seul milieu O. Pour k = −30 < −a², l'ensemble est vide.
:::

::: retenir
MA⃗.MB⃗ = MO² − a² : on obtient un cercle de centre le milieu de [AB], un point ou le vide.
:::

## 🎯 Sommes de carrés et rapport MA/MB

Un récepteur M est deux fois plus loin de l'émetteur A que de l'émetteur B, avec AB = 3.
Où peut-il se trouver ?

::: propriete
Quand on connaît une relation entre MA² et MB², on écrit MA² = MA⃗².
- **Différence** : I milieu de [AB], MA² − MB² = 2 AB⃗.IM⃗ : la ligne de niveau est une droite.
- **Somme pondérée** : si α + β ≠ 0 et G barycentre de (A, α) et (B, β), alors αMA² + βMB² = (α + β)MG² + αGA² + βGB².

Pour αMA² + βMB² = m, on isole MG² = (m − αGA² − βGB²)/(α + β). Si ce nombre est strictement positif, c'est un cercle de centre G ; s'il est nul, le seul point G ; s'il est strictement négatif, l'ensemble est vide.
:::

::: methode
Pour MA/MB = k, avec k > 0, k ≠ 1 et M ≠ B :
1. écrire MA² − k²MB² = 0 ;
2. choisir un repère orthonormé commode, ou un barycentre ;
3. reconnaître le cercle obtenu.

Cas limite : pour k = 1, MA = MB donne la médiatrice de [AB].
:::

::: figure L'ensemble MA = 2 MB est le cercle de centre Ω et de rayon 2 ; A est loin, B est à l'intérieur
<svg viewBox="0 0 300 225"><title>Les points tels que MA = 2 MB forment un cercle qui entoure B</title><line x1="18.0" y1="120" x2="290.0" y2="120" stroke="#94a3b8" stroke-width="1.5"/><circle cx="190" cy="120" r="80" fill="none" stroke="#0f6e56" stroke-width="2.4"/><line x1="30" y1="120" x2="190" y2="40" stroke="#0f172a" stroke-width="1.8"/><line x1="150" y1="120" x2="190" y2="40" stroke="#d97706" stroke-width="1.8"/><circle cx="30" cy="120" r="3.8" fill="#0f172a"/><circle cx="150" cy="120" r="3.8" fill="#0f172a"/><circle cx="190" cy="120" r="3.8" fill="#0f6e56"/><circle cx="190" cy="40" r="3.8" fill="#0f172a"/><text x="30" y="140" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="146" y="140" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="196" y="140" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ω</text><text x="190" y="31" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

::: exemple Le récepteur, puis une somme

1. MA = 2MB équivaut à MA² = 4MB². Dans le repère où A(0 ; 0) et B(3 ; 0) : x² + y² = 4((x − 3)² + y²).
2. On réduit : x² + y² − 8x + 12 = 0, soit (x − 4)² + y² = 4 : cercle de centre Ω(4 ; 0) et de rayon 2.
3. AB = 6 et MA² + 2MB² = 36 : G barycentre de (A, 1) et (B, 2) donne GA = 4 et GB = 2. Alors 3MG² + 16 + 8 = 36, donc MG = 2 : cercle de centre G et de rayon 2.
4. Avec 18 au lieu de 36, 3MG² = 18 − 24 = −6 : impossible, l'ensemble est vide.

:::

::: piege
**Erreur : traduire MA = 2MB par MA² = 2MB².** Elle tente parce qu'on élève les longueurs au carré et qu'on laisse le nombre. Le coefficient est élevé au carré aussi : MA² = 4MB².
:::

::: verifie À toi : une différence
AB = 4 et I est le milieu de [AB]. Décrire l'ensemble MA² − MB² = 8.

---

2 AB⃗.IM⃗ = 8, donc AB⃗.IM⃗ = 4 = 4 × 1. C'est la droite perpendiculaire à (AB) au point H de [IB] tel que IH = 1.
:::

::: retenir
Une relation entre MA et MB se traite avec MA⃗² et MB⃗² : droite pour une différence, cercle, point ou vide pour une somme pondérée.
:::

> 🏆 Tu sais lire un angle droit, une longueur et un lieu dans un seul nombre. Prochaine étape : les nombres complexes.
