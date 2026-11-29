# 🌍 L'interaction gravitationnelle — de la loi de Newton aux marées

> 💡 «La pomme qui tombe et la Lune qui tourne obéissent à la même loi : comprendre l'une, c'est savoir lire l'autre.»

Le Soleil retient Jupiter, la Terre retient la Lune, et une pomme tombe à tes pieds : trois scènes, une seule interaction, la gravitation. Huit notions te mènent de la loi de Newton jusqu'aux marées : la loi de gravitation universelle, les corps à symétrie sphérique, la comparaison avec la loi de Coulomb, la mesure de G par Cavendish, la satellisation, le champ de gravitation, le champ de pesanteur, puis les marées et les petits corps du système solaire. Tu auras besoin de la troisième loi de Newton, de la loi de Coulomb du chapitre sur l'interaction électrique, et des vecteurs.

## 🍎 La loi de gravitation universelle

Le Soleil retient Jupiter sur son orbite sans aucun contact : les deux astres sont très massifs et très éloignés l'un de l'autre.
Quelle force le Soleil exerce-t-il sur Jupiter, quelle force Jupiter exerce-t-il sur le Soleil, et de quoi leur valeur dépend-elle ?

::: definition
**Loi de gravitation universelle** — Deux corps ponctuels (A) et (B), de masses m(A) et m(B), distants de r, s'attirent. Les deux forces d'interaction sont **opposées**, F⃗(A/B) = −F⃗(B/A), et de **même valeur** :

$$ F = ‖F⃗(A/B)‖ = ‖F⃗(B/A)‖ = G·m(A)·m(B) / r² $$

La constante de gravitation universelle vaut G = 6,67·10⁻¹¹ N·m²·kg⁻² : avec m en kg et r en m, F s'exprime en newtons.
:::

::: figure Deux corps ponctuels A et B distants de r : les forces F(B/A) et F(A/B) sont opposées et de même longueur, et le vecteur unitaire u va de A vers B
<svg viewBox="0 0 340 150"><title>Deux corps ponctuels A et B distants de r, les deux forces d'attraction et le vecteur unitaire u dirigé de A vers B</title><line x1="70" y1="80" x2="70" y2="40" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="3 3"/><line x1="70" y1="40" x2="103" y2="40" stroke="#0f172a" stroke-width="2.2"/><polygon points="112,40 103,44 103,36" fill="#0f172a"/><text x="92" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><line x1="70" y1="92" x2="70" y2="135" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="270" y1="92" x2="270" y2="135" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="78" y1="125" x2="262" y2="125" stroke="#0f172a" stroke-width="1.4"/><polygon points="70,125 80,121 80,129" fill="#0f172a"/><polygon points="270,125 260,121 260,129" fill="#0f172a"/><text x="170" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text><line x1="79" y1="80" x2="141" y2="80" stroke="#c2410c" stroke-width="2.4"/><polygon points="150,80 141,84 141,76" fill="#c2410c"/><line x1="261" y1="80" x2="199" y2="80" stroke="#c2410c" stroke-width="2.4"/><polygon points="190,80 199,76 199,84" fill="#c2410c"/><text x="114" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(B/A)</text><text x="226" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text><circle cx="70" cy="80" r="8" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><circle cx="270" cy="80" r="8" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="270" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, F⃗(B/A) est appliquée en A et dirigée vers B, F⃗(A/B) est appliquée en B et dirigée vers A : ce sont les deux forces de la définition, portées par la droite (AB). Le vecteur unitaire u⃗, dirigé de A vers B, permet d'écrire F⃗(A/B) = −G·(m(A)·m(B) / r²)·u⃗ : le signe − dit que la force exercée sur B est dirigée vers A, c'est-à-dire que l'interaction est attractive.

::: exemple Calculer la force entre le Soleil et Jupiter

Valeurs données par le manuel : m(S) = 2·10³⁰ kg, m(J) = 2·10²⁷ kg, distance Soleil-Jupiter d = 8·10⁸ km. On les traite comme deux corps ponctuels (le cas des astres sphériques est expliqué à la notion suivante).

1. On convertit la distance : r = 8·10⁸ km = 8·10¹¹ m, car G s'exprime avec des mètres et des kilogrammes.
2. La valeur commune des deux forces est F = G·m(S)·m(J) / r², puisque la loi donne la même valeur dans les deux sens.
3. F = 6,67·10⁻¹¹ × 2·10³⁰ × 2·10²⁷ / (8·10¹¹)² = 2,67·10⁴⁷ / 6,4·10²³ = 4,2·10²³ N.
4. Avec u⃗ dirigé du Soleil vers Jupiter, F⃗(S/J) = −G·(m(S)·m(J) / r²)·u⃗ s'oppose à u⃗ : la force sur Jupiter est dirigée vers le Soleil. Par la troisième loi de Newton, F⃗(J/S) = −F⃗(S/J) a le sens de u⃗ : la force sur le Soleil est dirigée vers Jupiter.
5. Vérification de l'ordre de grandeur : G est minuscule, mais les masses des astres sont énormes, d'où une force de 10²³ N.

:::

::: piege
**Erreur : croire que le corps le plus massif exerce la plus grande force.** L'erreur tente parce que le Soleil est mille fois plus massif que Jupiter, donc « il doit tirer plus fort ». Or la formule est symétrique en m(A) et m(B) : F⃗(J/S) a exactement la valeur de F⃗(S/J), soit 4,2·10²³ N. Les deux forces sont égales ; ce qui diffère, c'est leur effet sur chaque astre (notion 6).
:::

::: propriete
**Dépendances de F** — F est proportionnelle à m(A) et à m(B), et inversement proportionnelle à r² : si l'on double r, F est divisée par 4 ; si l'on double une masse, F est doublée. Cas limite : à distance donnée, une masse très petite donne une force très petite, mais l'interaction reste attractive, quelle que soit la valeur des masses.
:::

::: verifie À toi : deux corps ponctuels
Deux corps ponctuels de masses 2,0 kg et 3,0 kg sont distants de 0,50 m. Calcule la valeur commune des deux forces, puis dis ce qu'elle devient si l'on double la distance.

---

Les unités sont déjà celles du système international. F = G·m(A)·m(B) / r² = 6,67·10⁻¹¹ × 2,0 × 3,0 / (0,50)² = 4,0·10⁻¹⁰ / 0,25 = 1,6·10⁻⁹ N. Si r double, r² est multiplié par 4 : la valeur devient 1,6·10⁻⁹ / 4 = 4,0·10⁻¹⁰ N.
:::

::: retenir
Deux corps ponctuels s'attirent par deux forces opposées de même valeur F = G·m(A)·m(B) / r², avec G = 6,67·10⁻¹¹ N·m²·kg⁻² ; F varie en 1/r².
:::

## 🌕 Les corps à répartition de masse à symétrie sphérique

Deux boules de pétanque posées l'une contre l'autre se touchent : la distance entre elles est nulle, et la formule de Newton donnerait une force infinie.
Quelle distance faut-il donc mettre dans la formule quand les corps ne sont pas des points ?

::: definition
**Répartition de masse à symétrie sphérique** — Un corps a une répartition de masse à symétrie sphérique, de centre O, si la masse volumique en un point ne dépend que de la distance de ce point à O : la matière est répartie en couches sphériques autour de O. Le cas le plus simple est la sphère homogène.
:::

::: propriete
**Remplacement par un point** — Un corps à répartition de masse à symétrie sphérique, de masse M et de centre O, peut être remplacé par un corps ponctuel de même masse placé en O. La loi de Newton s'applique donc à de tels corps, en prenant pour r la distance entre leurs **centres**.
:::

::: figure La Terre T et la Lune L, à symétrie sphérique : les forces F(L/T) et F(T/L) sont appliquées aux centres, distants de r (schéma hors échelle)
<svg viewBox="0 0 340 190"><title>La Terre et la Lune, corps à symétrie sphérique : les forces F(L/T) et F(T/L) s'appliquent aux centres T et L, distants de r</title><circle cx="80" cy="95" r="55" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><circle cx="280" cy="95" r="18" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><line x1="80" y1="95" x2="280" y2="95" stroke="#0f172a" stroke-width="1.1" stroke-dasharray="4 4"/><line x1="88" y1="95" x2="151" y2="95" stroke="#c2410c" stroke-width="2.4"/><polygon points="160,95 151,99 151,91" fill="#c2410c"/><line x1="272" y1="95" x2="209" y2="95" stroke="#c2410c" stroke-width="2.4"/><polygon points="200,95 209,91 209,99" fill="#c2410c"/><text x="122" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(L/T)</text><text x="236" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(T/L)</text><circle cx="80" cy="95" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="280" cy="95" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="66" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="280" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><line x1="80" y1="152" x2="80" y2="172" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="280" y1="116" x2="280" y2="172" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="88" y1="168" x2="272" y2="168" stroke="#0f172a" stroke-width="1.4"/><polygon points="80,168 90,164 90,172" fill="#0f172a"/><polygon points="280,168 270,164 270,172" fill="#0f172a"/><text x="180" y="162" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text></svg>
:::

Sur la figure, les deux forces F⃗(L/T) et F⃗(T/L) sont appliquées aux centres T et L, et r est la distance entre ces deux centres, pas la distance entre les surfaces. Le Soleil, les planètes et les grands satellites (comme la Lune) sont à symétrie sphérique ; ce n'est pas le cas des comètes, des astéroïdes ni des petits satellites irréguliers.

::: exemple Calculer la force entre deux boules de pétanque au contact

Valeurs d'illustration : deux boules identiques, de masse m = 0,812 kg et de rayon 4,5 cm, en contact.

1. Chaque boule est une sphère homogène : on la remplace par un point placé à son centre.
2. Au contact, la distance entre les centres vaut r = 2 × 4,5 cm = 9,0 cm = 0,090 m, car les centres sont séparés par un rayon de chaque boule ; on convertit en mètres.
3. Les masses sont égales : F = G·m² / r² = 6,67·10⁻¹¹ × (0,812)² / (0,090)².
4. F = 6,67·10⁻¹¹ × 0,659 / 8,1·10⁻³ = 5,4·10⁻⁹ N.
5. Vérification de l'ordre de grandeur : le poids d'une boule est voisin de 8 N, plus d'un milliard de fois la force d'attraction : on ne sent rien.

:::

::: piege
**Erreur : mesurer la distance entre les surfaces des corps.** L'erreur tente parce que, dans la vie courante, on mesure « l'écart » entre deux objets. Ici, deux boules au contact auraient r = 0, ce qui est absurde. La bonne distance va d'un centre à l'autre : r = 9,0 cm.
:::

::: verifie À toi : la Terre et la Lune
Valeurs d'illustration : m(T) = 6,0·10²⁴ kg, m(L) = 7,4·10²² kg, distance entre les centres r = 3,8·10⁵ km. Quelle est la valeur commune des forces d'interaction ?

---

On convertit r = 3,8·10⁵ km = 3,8·10⁸ m (centre à centre, les deux astres étant sphériques). F = G·m(T)·m(L) / r² = 6,67·10⁻¹¹ × 6,0·10²⁴ × 7,4·10²² / (3,8·10⁸)² = 2,96·10³⁷ / 1,44·10¹⁷ = 2,1·10²⁰ N, la même valeur dans les deux sens.
:::

::: retenir
Un corps à symétrie sphérique agit comme un point de même masse placé en son centre : r est la distance entre les centres.
:::

## ⚖️ Gravitation et Coulomb : deux lois jumelles

Dans l'atome d'hydrogène, un électron tourne autour d'un proton. Chacune de ces particules a une masse et une charge : elles interagissent donc de deux façons à la fois.
Les deux interactions sont-elles comparables, ou l'une l'emporte-t-elle largement sur l'autre ?

::: propriete
**Ressemblances et différences** — Les forces de Newton et de Coulomb sont toutes deux **centrales** (portées par la droite qui joint les deux corps) et **inversement proportionnelles au carré de la distance**. Elles diffèrent par la source de l'interaction : une masse pour la gravitation, une charge pour la force électrique.
:::

|        | Gravitation         | Coulomb                                                  |
| ------ | ------------------- | -------------------------------------------------------- |
| valeur | G·m·m′ / r²         | K·(valeurs absolues des charges) / r²                    |
| source | une masse, positive | une charge, positive ou négative                         |
| sens   | attractif           | attractif (signes contraires) ou répulsif (mêmes signes) |

Dans le tableau, la ligne « source » explique la ligne « sens » : une masse est positive, donc la gravitation attire ; une charge peut avoir les deux signes, donc la force électrique attire ou repousse. Un même objet, de masse m et de charge q, subit les deux interactions en même temps.

::: exemple Comparer les forces dans l'atome d'hydrogène

Valeurs du manuel : m(e) = 9,1·10⁻³¹ kg, m(p) = 1,67·10⁻²⁷ kg, |q| = 1,6·10⁻¹⁹ C pour chaque particule, r = 5,3·10⁻¹¹ m ; K = 9·10⁹ N·m²·C⁻².

1. Force gravitationnelle : F(g) = G·m(e)·m(p) / r² = 6,67·10⁻¹¹ × 9,1·10⁻³¹ × 1,67·10⁻²⁷ / (5,3·10⁻¹¹)² = 1,01·10⁻⁶⁷ / 2,81·10⁻²¹ = 3,6·10⁻⁴⁷ N.
2. Force électrique : F(é) = K·|q|² / r² = 9·10⁹ × (1,6·10⁻¹⁹)² / (5,3·10⁻¹¹)² = 2,30·10⁻²⁸ / 2,81·10⁻²¹ = 8,2·10⁻⁸ N, avec la loi de Coulomb du chapitre précédent.
3. On compare par un quotient, car il n'a pas d'unité : F(g) / F(é) = 3,6·10⁻⁴⁷ / 8,2·10⁻⁸ = 4,4·10⁻⁴⁰.
4. Vérification : les exposants donnent −47 − (−8) = −39 pour 3,6 / 8,2 ≈ 0,44, soit bien 4,4·10⁻⁴⁰.
5. Conclusion : entre un électron et un proton, la force de gravitation est totalement négligeable devant la force électrique.

:::

::: piege
**Erreur : croire que la gravitation peut repousser, comme la force électrique.** L'erreur tente parce que les deux lois se ressemblent. Mais la source de la gravitation est une masse, qui est positive : deux objets, même non chargés, s'attirent. Le signe − de la forme vectorielle n'est pas celui d'une charge, il exprime l'attraction.
:::

::: propriete
**Quelle interaction domine ?** — Entre particules chargées, la force électrique l'emporte largement sur la gravitation. À l'échelle des astres, globalement neutres, les attractions et les répulsions électriques se compensent : la gravitation gouverne alors le mouvement. Cas particulier : le rapport F(g) / F(é) ne dépend pas de r, car les deux forces varient en 1/r².
:::

::: verifie À toi : on écarte les particules
On double la distance entre l'électron et le proton. Le rapport F(g) / F(é) change-t-il ? Quelle est sa valeur ?

---

Les deux forces varient en 1/r² : quand r double, chacune est divisée par 4, et le quotient est inchangé, car le facteur 1/r² se simplifie. Le rapport reste égal à 4,4·10⁻⁴⁰.
:::

::: retenir
Gravitation et Coulomb sont centrales et en 1/r² ; la gravitation est seulement attractive, et elle est négligeable devant la force électrique entre particules chargées.
:::

## 🔬 L'expérience de Cavendish : mesurer G

Entre deux boules de pétanque, la force vaut quelques 10⁻⁹ N : aucun dynamomètre ordinaire ne la détecte. En 1798, Cavendish a pourtant mesuré G avec un fil très souple qui se tord sous l'effet de forces minuscules.
Comment relier l'angle de torsion de ce fil à la constante G ?

::: definition
**Pendule de torsion** — Une tige de masse négligeable et de longueur 2ℓ porte, à chaque extrémité, une petite sphère de platine de masse m. Elle est suspendue en son milieu à un fil de torsion de constante de torsion C, qui définit l'axe de rotation (Δ). Tordu d'un angle α (en radians), le fil exerce un couple dont le moment par rapport à (Δ) est ℳ₁ = −C·α, avec C en N·m·rad⁻¹.
:::

::: figure Balance de Cavendish vue de dessus : sous l'attraction des sphères de plomb P₁ et Q₁, la tige tourne de A₀B₀ à A₁B₁ d'un angle α (angle exagéré)
<svg viewBox="0 0 340 270"><title>Pendule de torsion de Cavendish vu de dessus : la tige passe de A₀B₀ à A₁B₁ en tournant de l'angle α autour du fil (Δ) sous l'attraction des sphères de plomb P₁ et Q₁ ; d est la distance de P₁ à la tige</title><circle cx="170" cy="140" r="90" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/><line x1="80" y1="140" x2="260" y2="140" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><line x1="85.4" y1="170.8" x2="254.6" y2="109.2" stroke="#0f172a" stroke-width="3"/><path d="M110 140 A60 60 0 0 0 113.6 160.5" fill="none" stroke="#0f6e56" stroke-width="2"/><text x="96.9" y="154.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="85.4" y1="170.8" x2="101.8" y2="215.9" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="3 3"/><line x1="254.6" y1="109.2" x2="238.2" y2="64.1" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="3 3"/><circle cx="101.8" cy="215.9" r="15" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/><circle cx="238.2" cy="64.1" r="15" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/><circle cx="85.4" cy="170.8" r="8" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><circle cx="254.6" cy="109.2" r="8" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="140" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="186" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(Δ)</text><text x="68" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₀</text><text x="274" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₀</text><text x="67.4" y="176.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁</text><text x="272.6" y="111.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><text x="79.8" y="229.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P₁</text><text x="260.2" y="56.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q₁</text><text x="107.6" y="197.3" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text></svg>
:::

Sur la figure, la tige part de la position A₀B₀ et tourne de l'angle α jusqu'à la position d'équilibre A₁B₁, sous l'attraction des sphères de plomb de masse M, centrées en P₁ et Q₁ ; d est la distance de P₁ à la tige dans sa position A₁B₁. Les forces d'attraction sur les deux sphères de platine forment un couple de moment ℳ₂ = G·(m·M / d²)·2ℓ : chaque force vaut G·m·M / d², et le couple vaut cette force multipliée par 2ℓ.

::: exemple Calculer G à partir de la torsion

Valeurs d'illustration : C = 1,6·10⁻⁷ N·m·rad⁻¹, α = 1,0·10⁻³ rad, d = 5,0 cm, 2ℓ = 0,20 m, m = 20 g, M = 1,50 kg.

1. Le système (tige et deux sphères de platine) est en équilibre : la somme des moments par rapport à (Δ) est nulle, ℳ₁ + ℳ₂ = 0.
2. Les poids des sphères sont parallèles à l'axe (Δ) : leur moment par rapport à cet axe est nul, ils ne font pas tourner la tige. On néglige aussi l'action d'une sphère de plomb sur la sphère de platine de l'autre extrémité.
3. L'égalité −C·α + G·(m·M / d²)·2ℓ = 0 donne G = C·α·d² / (2ℓ·m·M).
4. On convertit : d = 0,050 m et m = 0,020 kg. G = 1,6·10⁻⁷ × 1,0·10⁻³ × (0,050)² / (0,20 × 0,020 × 1,50) = 4,0·10⁻¹³ / 6,0·10⁻³ = 6,7·10⁻¹¹ N·m²·kg⁻².
5. Vérification : le résultat est la valeur de G du cours, et l'unité N·m·rad⁻¹ × rad × m² / (m·kg²) donne bien N·m²·kg⁻².

:::

::: piege
**Erreur : écrire ℳ₂ = F·ℓ, comme s'il n'y avait qu'une seule force.** L'erreur tente parce que le bras de levier de chaque force est ℓ. Mais les deux forces tournent la tige dans le même sens : leur effet total est F·ℓ + F·ℓ = F·2ℓ. Avec ℓ au lieu de 2ℓ, on trouverait un G deux fois trop grand.
:::

::: propriete
**Mesure de G** — À l'équilibre, G = C·α·d² / (2ℓ·m·M) : en mesurant α et d, on obtient G. L'angle α est proportionnel à M. Cas limite : sans sphères de plomb (M = 0), α = 0 et la tige reste en A₀B₀.
:::

::: verifie À toi : des sphères de plomb plus lourdes
Dans l'expérience de l'exemple, on remplace les sphères de plomb de 1,50 kg par des sphères de 3,00 kg, sans rien changer d'autre. Quelle torsion α obtient-on à l'équilibre ?

---

À l'équilibre, C·α = G·m·M·2ℓ / d² : α est proportionnel à M, car C, G, m, ℓ et d sont inchangés. M est multiplié par 2, donc α = 2 × 1,0·10⁻³ = 2,0·10⁻³ rad.
:::

::: retenir
Un fil de torsion équilibre le couple gravitationnel : −C·α + G·(m·M / d²)·2ℓ = 0, d'où G = C·α·d² / (2ℓ·m·M).
:::

## 🛰️ La satellisation : pourquoi la Lune ne tombe pas

La Terre attire la Lune, et pourtant la Lune ne tombe pas sur la Terre : elle tourne autour d'elle.
Comment une force attractive peut-elle maintenir un corps sur une orbite au lieu de le faire tomber ?

::: propriete
**Inertie et attraction** — D'après le principe d'inertie, un corps qui ne subit aucune force garderait un mouvement rectiligne uniforme. La force attractive de la Terre dévie à chaque instant la trajectoire de la Lune de cette droite : la combinaison des deux effets donne un mouvement circulaire autour de la Terre. C'est la **satellisation**.
:::

::: figure Le canon de Newton : le boulet tiré avec v₁ ou v₂ retombe sur le sol, celui tiré avec v₃ entoure la Terre T (schéma hors échelle)
<svg viewBox="0 0 340 290"><title>Le canon de Newton : tiré au sommet d'une montagne, le boulet retombe plus loin quand sa vitesse initiale augmente (v₁ puis v₂) ; pour v₃ la trajectoire entoure la Terre</title><circle cx="170" cy="168" r="88" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="168" r="112" fill="none" stroke="#0f6e56" stroke-width="2" stroke-dasharray="2 0"/><polygon points="148,83 192,83 170,56" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/><path d="M170 56 Q210 56 205.8 87.6" fill="none" stroke="#c2410c" stroke-width="2.2"/><path d="M170 56 Q265 56 250.4 132.2" fill="none" stroke="#2563eb" stroke-width="2.2"/><circle cx="170" cy="56" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="170" y="173" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><line x1="10" y1="238" x2="38" y2="238" stroke="#c2410c" stroke-width="3"/><text x="52" y="242" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₁</text><line x1="10" y1="258" x2="38" y2="258" stroke="#2563eb" stroke-width="3"/><text x="52" y="262" text-anchor="middle" font-size="12" font-weight="700" fill="#2563eb" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₂</text><line x1="10" y1="278" x2="38" y2="278" stroke="#0f6e56" stroke-width="3"/><text x="52" y="282" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₃</text></svg>
:::

Sur la figure, un canon est placé au sommet d'une montagne et tire un boulet parallèlement au sol, avec les vitesses v₁, v₂ et v₃. Plus la vitesse initiale est grande, plus le boulet retombe loin ; avec v₃, le sol « s'éloigne » sous le boulet autant qu'il tombe, et la trajectoire entoure la Terre.

::: exemple Exploiter le canon de Newton

Les vitesses sont rangées v₁ < v₂ < v₃, et le boulet est soumis seulement à l'attraction de la Terre.

1. Avec v₁, la trajectoire est une courbe qui rencontre vite le sol : l'attraction domine et le boulet retombe près de la montagne.
2. Avec v₂, plus grande, l'inertie emmène le boulet plus loin avant que l'attraction ne le ramène au sol : la trajectoire est la même sorte de courbe, mais plus longue.
3. Avec v₃, la Terre étant ronde, le sol s'éloigne du boulet à mesure que celui-ci avance : le boulet ne rencontre plus le sol et il est satellisé.
4. La Lune est dans le cas de v₃ : sa vitesse lui permet de décrire un cercle autour de la Terre.
5. Si la vitesse ne convient pas à la satellisation, le corps retombe sur le sol (vitesse trop faible) ou est éjecté dans l'espace et se sépare de la Terre (vitesse trop grande) : la satellisation exige des conditions précises de vitesse.

:::

::: piege
**Erreur : croire que la Lune ne tombe pas parce que l'attraction de la Terre est compensée.** L'erreur tente parce que, dans un équilibre, les forces s'annulent. Mais la Lune n'est pas en équilibre : la force de la Terre agit sur elle à chaque instant et courbe sa trajectoire. La force exercée par la Lune sur la Terre s'applique à un autre corps, elle ne peut pas annuler celle qui s'exerce sur la Lune.
:::

::: propriete
**Trois situations** — Sans force, le mouvement serait une droite parcourue à vitesse constante. Avec la force attractive et une vitesse suffisante, le corps est satellisé. Cas limite : sans vitesse initiale, le corps tomberait en ligne droite vers le centre de la Terre.
:::

::: verifie À toi : l'attraction disparaît
Si la force exercée par la Terre sur la Lune disparaissait brusquement, quelle serait la trajectoire de la Lune ? Quel principe l'explique ?

---

Sans force, plus rien ne dévie la Lune : d'après le principe d'inertie, elle continuerait en ligne droite à vitesse constante, tangentiellement à son ancienne orbite. C'est l'attraction qui incurve la trajectoire et la maintient autour de la Terre.
:::

::: retenir
Un satellite garde la tendance à aller en ligne droite (principe d'inertie), mais l'attraction courbe sa trajectoire : le bilan est un mouvement circulaire autour du corps attracteur.
:::

## 🧭 Le champ de gravitation et ses lignes de champ

Au sol, la Terre attire une pomme de masse 0,10 kg avec une force de 0,98 N, et une pomme de masse 0,20 kg avec une force de 1,96 N. Les forces diffèrent, mais le rapport force sur masse reste le même : 9,8 N·kg⁻¹.
Cette grandeur ne dépend que du lieu : comment la définir, et comment la calculer en tout point ?

::: definition
**Champ de gravitation** — En un point de l'espace, le vecteur champ de gravitation 𝒢⃗ est le quotient de la force gravitationnelle F⃗ subie par un corps ponctuel placé en ce point par la masse m de ce corps :

$$ 𝒢⃗ = F⃗ / m $$

Sa valeur ‖𝒢⃗‖ = ‖F⃗‖ / m s'exprime en N·kg⁻¹, avec F en N et m en kg.
:::

::: propriete
**Champ créé par un corps ponctuel ou sphérique** — Un corps de masse M à symétrie sphérique, de rayon R, crée en un point B d'altitude h le champ 𝒢⃗(h) = −G·(M / (R + h)²)·u⃗, où u⃗ est dirigé du centre du corps vers B. Sa valeur est :

$$ ‖𝒢⃗(h)‖ = G·M / (R + h)² = ‖𝒢⃗(0)‖·R² / (R + h)² $$

Le champ est dirigé vers le centre du corps : il est **centripète**. Il ne dépend ni de la masse du corps placé en B, ni de sa nature.
:::

::: figure Champ de gravitation de la Terre : lignes de champ radiales dirigées vers le centre O, vecteur 𝒢₁ en B₁ (altitude h) et vecteur 𝒢₂ en B₂
<svg viewBox="0 0 340 300"><title>Champ de gravitation de la Terre : les lignes de champ sont des droites passant par le centre O ; en B1 et B2 les vecteurs 𝒢₁ et 𝒢₂ sont dirigés vers O ; h est l'altitude de B₁</title><circle cx="170" cy="150" r="60" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><line x1="294.7" y1="98.3" x2="228.2" y2="125.9" stroke="#94a3b8" stroke-width="1.4"/><polygon points="253.1,115.6 262.7,107.3 265.8,114.7" fill="#64748b"/><line x1="221.7" y1="25.3" x2="194.1" y2="91.8" stroke="#94a3b8" stroke-width="1.4"/><polygon points="204.4,66.9 205.3,54.2 212.7,57.3" fill="#64748b"/><line x1="118.3" y1="25.3" x2="145.9" y2="91.8" stroke="#94a3b8" stroke-width="1.4"/><polygon points="135.6,66.9 127.3,57.3 134.7,54.2" fill="#64748b"/><line x1="45.3" y1="98.3" x2="111.8" y2="125.9" stroke="#94a3b8" stroke-width="1.4"/><polygon points="86.9,115.6 74.2,114.7 77.3,107.3" fill="#64748b"/><line x1="45.3" y1="201.7" x2="111.8" y2="174.1" stroke="#94a3b8" stroke-width="1.4"/><polygon points="86.9,184.4 77.3,192.7 74.2,185.3" fill="#64748b"/><line x1="118.3" y1="274.7" x2="145.9" y2="208.2" stroke="#94a3b8" stroke-width="1.4"/><polygon points="135.6,233.1 134.7,245.8 127.3,242.7" fill="#64748b"/><line x1="221.7" y1="274.7" x2="194.1" y2="208.2" stroke="#94a3b8" stroke-width="1.4"/><polygon points="204.4,233.1 212.7,242.7 205.3,245.8" fill="#64748b"/><line x1="294.7" y1="201.7" x2="228.2" y2="174.1" stroke="#94a3b8" stroke-width="1.4"/><polygon points="253.1,184.4 265.8,185.3 262.7,192.7" fill="#64748b"/><circle cx="170" cy="150" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="158" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="170" y1="150" x2="110" y2="150" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="3 3"/><text x="140" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="170" y1="53" x2="170" y2="75" stroke="#c2410c" stroke-width="2.6"/><polygon points="170,84 165.9,75 174.1,75" fill="#c2410c"/><line x1="267" y1="150" x2="245" y2="150" stroke="#c2410c" stroke-width="2.6"/><polygon points="236,150 245,145.9 245,154.1" fill="#c2410c"/><circle cx="170" cy="50" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="270" cy="150" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="196" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><text x="274" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₂</text><text x="154" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">𝒢₁</text><text x="248" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">𝒢₂</text><line x1="170" y1="90" x2="196" y2="90" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="170" y1="50" x2="196" y2="50" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/><line x1="190" y1="89" x2="190" y2="51" stroke="#0f172a" stroke-width="1.3"/><polygon points="190,50 187,58 193,58" fill="#0f172a"/><polygon points="190,90 187,82 193,82" fill="#0f172a"/><text x="206" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h</text></svg>
:::

Sur la figure, les lignes de champ, tangentes à 𝒢⃗ en chaque point, sont des droites qui passent par le centre O de la Terre et sont orientées vers O ; les vecteurs 𝒢⃗₁ et 𝒢⃗₂ en B₁ et B₂ sont portés par ces lignes. La distance de B₁ à O vaut R + h, et non h.

::: exemple Le champ de la Terre au sol et à 32 km d'altitude

Valeurs du manuel : G = 6,67·10⁻¹¹ N·m²·kg⁻², M(T) = 6,0·10²⁴ kg, R = 6390 km.

1. Au sol, h = 0 : ‖𝒢⃗(0)‖ = G·M(T) / R², avec R = 6,39·10⁶ m, car la formule exige des mètres.
2. ‖𝒢⃗(0)‖ = 6,67·10⁻¹¹ × 6,0·10²⁴ / (6,39·10⁶)² = 4,0·10¹⁴ / 4,08·10¹³ = 9,8 N·kg⁻¹, la valeur du rapport F / m de la pomme.
3. À h = 32 km, la distance au centre vaut R + h = 6 390 + 32 = 6 422 km = 6,422·10⁶ m, car on ajoute l'altitude au rayon.
4. ‖𝒢⃗(32 km)‖ = 6,67·10⁻¹¹ × 6,0·10²⁴ / (6,422·10⁶)² = 9,704 N·kg⁻¹.
5. Variation relative : (9,8 − 9,704) / 9,8 = 0,98 %, soit environ 1 % : sur quelques dizaines de kilomètres, le champ varie très peu.

:::

::: piege
**Erreur : croire que la Terre « ressent » la pomme comme la pomme ressent la Terre, parce que les deux forces sont égales.** L'erreur tente parce que la loi de Newton donne la même valeur dans les deux sens. Mais le mouvement de chaque corps est fixé par le champ créé par l'autre : le champ créé par une pomme de 0,10 kg au centre de la Terre vaut G·m / R² = 1,63·10⁻²⁵ N·kg⁻¹, soit 6·10²⁵ fois moins que le champ de la Terre sur la pomme. La Terre, très massive, ne bouge pas de façon visible.
:::

::: propriete
**Champ et masse du corps attracteur** — Le champ en un point dépend seulement de M, de R et de h. Plus on s'éloigne, plus il diminue (en 1/(R + h)²). Comparer les champs créés par deux corps revient à comparer leurs masses : c'est pourquoi la Terre tourne autour du Soleil et non l'inverse. Cas limite : à h = 0, ‖𝒢⃗(0)‖ = G·M / R².
:::

::: propriete
**Superposition des champs** — Quand deux corps créent chacun un champ en un même point, le champ résultant est la somme vectorielle 𝒢⃗ = 𝒢⃗₁ + 𝒢⃗₂, comme pour les champs électriques du chapitre sur l'interaction électrique. Entre deux astres, sur le segment qui joint leurs centres, les deux champs ont des sens contraires : ils se compensent (𝒢⃗ = 0⃗) là où leurs valeurs sont égales.
:::

::: exemple Le point où les champs de la Terre et de la Lune se compensent

Données du manuel : m(T) = 81·m(L), distance des centres D = 3,8·10⁵ km. On cherche le point M du segment Terre-Lune où le champ total est nul.

1. Sur le segment, le champ de la Terre est dirigé vers la Terre et celui de la Lune vers la Lune : leurs sens sont contraires, donc le champ total est nul quand les valeurs sont égales.
2. On note d la distance de M au centre de la Terre : G·m(T) / d² = G·m(L) / (D − d)², car chaque astre est à symétrie sphérique et agit comme un point placé en son centre.
3. G se simplifie, et m(T) = 81·m(L) donne 81 / d² = 1 / (D − d)², soit (D − d)² = d² / 81.
4. On prend la racine carrée (toutes les distances sont positives) : D − d = d / 9, donc d = 0,9·D.
5. d = 0,9 × 3,8·10⁵ = 3,42·10⁵ km, à 0,38·10⁵ km seulement du centre de la Lune.
6. Vérification : le point est bien plus près de l'astre le moins massif, comme il se doit pour égaliser les deux champs.

:::

::: verifie À toi : compenser deux champs
Deux astres sphériques de masses M₁ = 4,0·10²² kg et M₂ = 1,0·10²⁴ kg ont leurs centres distants de D = 6,0·10⁵ km. À quelle distance du centre de l'astre de masse M₁, sur le segment qui joint les centres, le champ total est-il nul ?

---

Les champs sont opposés et se compensent si G·M₁ / x² = G·M₂ / (D − x)². Ici M₂ / M₁ = 25, donc (D − x)² = 25·x², soit D − x = 5·x et x = D / 6 = 1,0·10⁵ km. Le point est plus près de l'astre le moins massif.
:::

::: verifie À toi : à une altitude égale au rayon
À l'altitude h = R de la Terre, quelle est la valeur du champ de gravitation, sachant que ‖𝒢⃗(0)‖ = 9,8 N·kg⁻¹ ?

---

À h = R, la distance au centre vaut R + h = 2R. ‖𝒢⃗‖ = ‖𝒢⃗(0)‖·R² / (2R)² = 9,8 / 4 = 2,45 N·kg⁻¹ : la distance au centre double, donc le champ est divisé par 4, et non par 2.
:::

::: retenir
𝒢⃗ = F⃗ / m est centripète, indépendant de la masse du corps placé en B, et ‖𝒢⃗(h)‖ = G·M / (R + h)² ; ses lignes de champ sont des droites passant par le centre ; les champs de deux corps s'ajoutent vectoriellement.
:::

## 🌐 Le champ de pesanteur

Un homme de 80 kg monte sur une balance à ressort graduée en newtons, puis voyage de Tunis vers l'équateur et vers le pôle. L'objet reste le même, mais l'indication change légèrement.
Quel champ décrit le poids, comment est-il relié au champ de gravitation, et comment varie-t-il d'un lieu à l'autre ?

::: definition
**Champ de pesanteur** — Le vecteur champ de pesanteur g⃗ en un point d'altitude h est le quotient du poids P⃗ d'un corps placé en ce point par la masse m de ce corps :

$$ g⃗ = P⃗ / m $$

Sa valeur s'exprime en N·kg⁻¹ ; le poids s'exprime en newtons, la masse en kilogrammes.
:::

::: propriete
**Pesanteur et gravitation** — Si l'on néglige la rotation de la Terre, le poids P⃗ = m·g⃗ est assimilé à la force de gravitation F⃗ = m·𝒢⃗ exercée par la Terre : g⃗ = 𝒢⃗, d'où au sol ‖g⃗₀‖ = G·M(T) / R(T)² ≈ 9,8 N·kg⁻¹ et, à l'altitude h, ‖g⃗‖ = ‖g⃗₀‖·R(T)² / (R(T) + h)².
:::

::: figure Latitude λ du point A, en coupe de la Terre : angle entre le rayon OA et le plan de l'équateur
<svg viewBox="0 0 260 230"><title>Latitude λ du point A : angle entre le rayon OA de la Terre et le plan de l'équateur (trait pointillé), vu en coupe ; N et S sont les pôles</title><circle cx="120" cy="110" r="80" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><line x1="26" y1="110" x2="214" y2="110" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="6 3"/><line x1="120" y1="16" x2="120" y2="204" stroke="#0f172a" stroke-width="1.2"/><line x1="120" y1="110" x2="184.7" y2="63" stroke="#0f6e56" stroke-width="2.2"/><path d="M156 110 A36 36 0 0 0 149.1 88.8" fill="none" stroke="#0f6e56" stroke-width="2"/><text x="168" y="102" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">λ</text><circle cx="184.7" cy="63" r="4.5" fill="#c2410c" stroke="#0f172a" stroke-width="1"/><text x="196.7" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="120" cy="110" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="108" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="126" y="12" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="126" y="218" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

Sur la figure, la latitude λ du point A est l'angle entre le rayon OA de la Terre et le plan de l'équateur. Le champ de pesanteur au niveau de la mer varie un peu avec λ :

| lieu     | latitude λ | ‖g⃗₀‖ en N·kg⁻¹ |
| -------- | ---------- | --------------- |
| équateur | 0°         | 9,78            |
| Tunis    | 36°        | 9,80            |
| pôles    | 90°        | 9,83            |

D'après le tableau, ‖g⃗₀‖ augmente quand on passe de l'équateur aux pôles.

::: exemple Le poids d'un homme de 80 kg selon le lieu

Données : masse m = 80 kg ; les valeurs de ‖g⃗₀‖ sont celles du tableau.

1. À Tunis, P = m·‖g⃗₀‖ = 80 × 9,80 = 784 N, car le poids est le produit de la masse par le champ de pesanteur.
2. À l'équateur, P = 80 × 9,78 = 782,4 N.
3. Aux pôles, P = 80 × 9,83 = 786,4 N : l'écart entre l'équateur et les pôles est de 4,0 N, soit environ 0,5 %.
4. La masse n'a pas changé : m vaut 80 kg partout, seul le poids dépend du lieu.
5. Vérification : le poids est de l'ordre de 10 × 80 = 800 N, cohérent avec 784 N.

:::

::: piege
**Erreur : confondre masse et poids.** L'erreur tente parce que la balance de la vie courante donne des « kilos » pour les deux. Mais la masse (en kg) est la même partout ; le poids (en N) est P = m·g, une force qui change avec le champ de pesanteur. À l'équateur, l'homme pèse 782,4 N, et sa masse est toujours 80 kg.
:::

::: propriete
**Un champ presque uniforme** — Près du sol, sur un domaine restreint, le champ de pesanteur est supposé **uniforme** : même direction (verticale), même sens (vers le bas) et même valeur ‖g⃗₀‖. Deux points dont les champs font 1° entre eux sont distants d'environ 111 km à la surface. Cas limite : à très grande altitude, g⃗ n'est plus égal à g⃗₀ : à h = R, il est divisé par 4.
:::

::: figure Champ de pesanteur uniforme au voisinage du sol : les vecteurs g₀ sont parallèles, verticaux et de même longueur
<svg viewBox="0 0 340 190"><title>Champ de pesanteur uniforme près du sol : cinq vecteurs g₀ verticaux, vers le bas, de même longueur</title><rect x="20" y="130" width="300" height="40" fill="#fde68a" stroke="#0f172a" stroke-width="1.6"/><line x1="60" y1="40" x2="60" y2="113" stroke="#c2410c" stroke-width="2.6"/><polygon points="60,122 56,113 64,113" fill="#c2410c"/><text x="82" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g₀</text><line x1="115" y1="40" x2="115" y2="113" stroke="#c2410c" stroke-width="2.6"/><polygon points="115,122 111,113 119,113" fill="#c2410c"/><text x="137" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g₀</text><line x1="170" y1="40" x2="170" y2="113" stroke="#c2410c" stroke-width="2.6"/><polygon points="170,122 165.9,113 174.1,113" fill="#c2410c"/><text x="192" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g₀</text><line x1="225" y1="40" x2="225" y2="113" stroke="#c2410c" stroke-width="2.6"/><polygon points="225,122 220.9,113 229.1,113" fill="#c2410c"/><text x="247" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g₀</text><line x1="280" y1="40" x2="280" y2="113" stroke="#c2410c" stroke-width="2.6"/><polygon points="280,122 275.9,113 284.1,113" fill="#c2410c"/><text x="302" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">g₀</text><line x1="40" y1="34" x2="300" y2="34" stroke="#0f172a" stroke-width="1" stroke-dasharray="3 3"/></svg>
:::

Sur la figure, les cinq vecteurs g⃗₀ sont parallèles, verticaux, dirigés vers le bas et de même longueur : c'est la représentation d'un champ uniforme.

::: verifie À toi : l'altitude change le poids
Un astronaute de masse 70 kg monte à une altitude égale au rayon de la Terre (‖g⃗₀‖ = 9,8 N·kg⁻¹). Quels sont sa masse et son poids à cette altitude ?

---

Sa masse reste 70 kg, car elle ne dépend pas du lieu. À h = R, ‖g⃗‖ = 9,8 / 4 = 2,45 N·kg⁻¹, et son poids vaut P = m·‖g⃗‖ = 70 × 2,45 = 171,5 N, soit environ 1,7·10² N.
:::

::: retenir
g⃗ = P⃗ / m ; en négligeant la rotation de la Terre, g⃗ = 𝒢⃗ avec ‖g⃗₀‖ ≈ 9,8 N·kg⁻¹ ; le champ de pesanteur varie avec la latitude et l'altitude, mais il est uniforme sur un domaine restreint.
:::

## 🌊 Marées, astéroïdes et comètes

Sur une plage de Kerkennah, le niveau de la mer monte puis descend au même endroit : c'est la marée. Pour modéliser le phénomène, on remplit d'eau un ballon de baudruche que l'on ferme par une ficelle, puis on tire un coup sec sur la ficelle : le ballon se déforme du côté où l'on tire, mais aussi du côté opposé.
Quels astres provoquent la marée, et quand est-elle la plus forte ?

::: definition
**Marée** — Les marées sont des oscillations du niveau de la mer, qui monte et descend alternativement en un même lieu. Elles résultent des attractions exercées par la **Lune** et par le **Soleil** sur la Terre, et surtout sur les eaux des océans, qui baignent dans leurs champs gravitationnels.
:::

::: figure Marées : en haut, Terre T, Lune L et Soleil S alignés (vives eaux) ; en bas, triangle rectangle en T (mortes eaux) ; schéma hors échelle
<svg viewBox="0 0 340 265"><title>Marées : en haut les trois astres alignés avec la Lune entre la Terre et le Soleil (vives eaux) ; en bas la Lune, la Terre et le Soleil forment un triangle rectangle en T (mortes eaux) ; schéma hors échelle</title><text x="10" y="18" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vives eaux</text><ellipse cx="70" cy="70" rx="40" ry="26" fill="#93c5fd" stroke="#0f172a" stroke-width="1.2"/><circle cx="70" cy="70" r="17" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.6"/><circle cx="170" cy="70" r="7" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><circle cx="290" cy="70" r="22" fill="#fde047" stroke="#0f172a" stroke-width="1.6"/><line x1="110" y1="70" x2="160" y2="70" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/><line x1="178" y1="70" x2="266" y2="70" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/><text x="70" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="170" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="290" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="10" y1="126" x2="330" y2="126" stroke="#cbd5e1" stroke-width="1"/><text x="10" y="146" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mortes eaux</text><ellipse cx="70" cy="215" rx="26" ry="31" fill="#93c5fd" stroke="#0f172a" stroke-width="1.2"/><circle cx="70" cy="215" r="17" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.6"/><circle cx="70" cy="160" r="7" fill="#e5e7eb" stroke="#0f172a" stroke-width="1.6"/><circle cx="290" cy="215" r="22" fill="#fde047" stroke="#0f172a" stroke-width="1.6"/><line x1="70" y1="167" x2="70" y2="198" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/><line x1="100" y1="215" x2="266" y2="215" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 4"/><path d="M82 215 L82 203 L70 203" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="56" y="251" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="86" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><text x="290" y="251" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

Sur la figure, la Terre T est entourée d'une couche d'eau déformée selon la direction des astres, la Lune L est la petite sphère grise et le Soleil S la grande sphère jaune. En haut, les trois astres sont alignés ; en bas, la Lune, la Terre et le Soleil forment un triangle rectangle en T.

::: exemple Reconnaître le type de marée

On lit la configuration des trois astres, puis on en déduit le type.

1. Lune alignée entre la Terre et le Soleil : les attractions de la Lune et du Soleil s'exercent sur la même droite, la couche d'eau est très allongée, c'est une marée de **vives eaux**.
2. Terre alignée entre la Lune et le Soleil : l'alignement des trois astres est encore sur une seule droite, c'est aussi une marée de vives eaux.
3. Lune, Terre et Soleil formant un triangle rectangle en T : les deux attractions sont à angle droit, la déformation de l'eau est moins marquée, c'est une marée de **mortes eaux**.
4. Pour le ballon, le soulèvement de l'eau n'a pas lieu seulement du côté tiré : le liquide forme un renflement aussi du côté opposé, comme l'eau des océans de chaque côté de la Terre.

:::

::: piege
**Erreur : attribuer les marées à la Lune seule.** L'erreur tente parce que la Lune est l'astre le plus proche. Mais le Soleil attire aussi les eaux des océans : c'est la position des deux astres l'un par rapport à l'autre qui distingue les vives eaux des mortes eaux.
:::

::: propriete
**Petits corps du système solaire** — Les astéroïdes et les comètes décrivent des orbites autour du Soleil sous l'effet de sa force gravitationnelle. On mesure leurs distances au Soleil en unités astronomiques : 1 UA = distance Terre-Soleil = 1,496·10⁸ km.
:::

| famille             | où                                           | description                                                 |
| ------------------- | -------------------------------------------- | ----------------------------------------------------------- |
| ceinture principale | entre Mars et Jupiter, de 2 à 4 UA du Soleil | astéroïdes, restes de roches qui n'ont pas formé de planète |
| ceinture de Kuiper  | au-delà de Neptune, d'environ 30 à 50 UA     | corps glacés                                                |
| nuage d'Oort        | à des dizaines de milliers d'UA (au moins 20 000 UA) | réservoir de comètes, corps glacés                  |

Dans le tableau, chaque famille est repérée par sa distance au Soleil en UA ; pour la convertir en kilomètres, on multiplie par 1,496·10⁸ km.

::: verifie À toi : convertir des unités astronomiques
À quelle distance du Soleil, en kilomètres, se trouve le bord intérieur de la ceinture principale, à 2 UA ?

---

1 UA = 1,496·10⁸ km, donc 2 UA = 2 × 1,496·10⁸ = 2,99·10⁸ km. On multiplie le nombre d'UA par la valeur de l'unité.
:::

::: retenir
Les marées viennent des attractions de la Lune et du Soleil sur les océans (vives eaux : astres alignés ; mortes eaux : triangle rectangle) ; astéroïdes et comètes tournent autour du Soleil, à des distances mesurées en UA.
:::

> 🏆 Tu sais maintenant calculer une force de gravitation, comparer Newton et Coulomb, mesurer G, expliquer la satellisation, utiliser les champs de gravitation et de pesanteur et lire les marées : tu es prêt à étudier l'interaction qui tient les noyaux ensemble.
