# ⚔️ Dynamique d'un solide en translation — remonter du mouvement aux forces

> 💡 «La cinématique dit comment le mobile avance ; la dynamique dit qui le commande : la somme des forces extérieures.»

Au chapitre précédent, l'accélération a⃗ se calculait à partir des équations horaires. On cherche maintenant sa cause. Huit notions suffisent. On suppose acquis : les vecteurs et leurs projections, la cinématique rectiligne uniformément variée, le principe d'inertie et le principe des actions réciproques. Dans tout le cours, g = 9,8 m/s².

## 🧭 Le référentiel galiléen

Dans un train qui roule droit à vitesse constante, la surface de l'eau d'un verre posé sur la tablette reste horizontale. Le conducteur freine : la surface s'incline, alors qu'aucune main n'a touché le verre.
Dans quels référentiels les lois du mouvement gardent-elles leur forme simple ?

::: definition
**Référentiel galiléen** — Référentiel dans lequel le principe d'inertie (première loi de Newton) est vérifié. Tout référentiel en translation rectiligne uniforme par rapport à un référentiel galiléen est lui aussi galiléen.
:::

::: figure La surface de l'eau est horizontale en (a) ; pendant le freinage en (b), l'eau monte du côté avant du train, à droite
<svg viewBox="0 0 340 170"><title>Un verre d'eau dans un train : surface horizontale à vitesse constante, inclinée pendant le freinage</title><path d="M46 55 L46 130 L114 130 L114 55" fill="none" stroke="#0f172a" stroke-width="2.2"/><polygon points="48,92 112,92 112,128 48,128" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round"/><path d="M221 55 L221 130 L289 130 L289 55" fill="none" stroke="#0f172a" stroke-width="2.2"/><polygon points="223,106 287,78 287,128 223,128" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round"/><text x="80" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a)</text><text x="255" y="22" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b)</text><line x1="55" y1="42" x2="101" y2="42" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,42 101,45.8 101,38.2" fill="#1d4ed8"/><text x="82" y="35" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="80" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vitesse constante</text><line x1="282" y1="42" x2="237" y2="42" stroke="#c2410c" stroke-width="2.4"/><polygon points="228,42 237,38.2 237,45.8" fill="#c2410c"/><text x="255" y="35" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text><text x="255" y="150" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">freinage</text></svg>
:::

Sur la figure, les flèches v et a sont celles du train : le cas (b), où le train a une accélération, est celui où son référentiel n'est plus galiléen.

::: exemple Classer quatre référentiels

1. Copernic : il peut être considéré comme galiléen ; c'est le repère de base.
2. Héliocentrique : considéré comme galiléen pour étudier les planètes.
3. Géocentrique : considéré comme galiléen si l'expérience dure peu devant une année, par exemple pour quelques tours d'un satellite.
4. Terrestre (laboratoire) : considéré comme galiléen si l'expérience dure peu devant un jour, comme une chute de bille.

:::

::: piege
**Erreur : garder « galiléen » le référentiel d'un véhicule qui freine, accélère ou tourne.** L'erreur tente parce que le passager se sent immobile dans le véhicule. Mais un virage, même à valeur de vitesse constante, n'est pas une translation rectiligne uniforme : le référentiel lié au véhicule, ou à un manège qui tourne, n'est pas galiléen.
:::

::: propriete
**Test** — Un référentiel lié à un véhicule est galiléen si le véhicule est en translation rectiligne uniforme par rapport à la Terre (expérience courte). Cas limite : un véhicule à l'arrêt convient aussi.
:::

::: verifie À toi : un ascenseur
Un ascenseur monte en ligne droite à 1,5 m/s constants, puis ralentit avant l'étage. Son référentiel est-il galiléen dans chaque phase ?

---

À vitesse constante, il est en translation rectiligne uniforme par rapport à la Terre : galiléen. Pendant le ralentissement, sa vitesse change : il n'est plus galiléen.
:::

::: retenir
Galiléen : le principe d'inertie y est vérifié ; un véhicule n'y donne droit qu'en translation rectiligne uniforme.
:::

## ⚖️ La deuxième loi de Newton

Sur une table à coussin d'air, on enregistre un palet de 0,20 kg : x = 1,5 t² et y = 2,0 t² (en m, t en s).
Quelle est la somme des forces capable de produire ce mouvement ?

::: propriete
**Deuxième loi de Newton (relation fondamentale de la dynamique)** — Dans un référentiel galiléen, pour un corps ponctuel de masse m :

$$ ΣF⃗ = m a⃗ $$

ΣF en newtons (N), m en kg, a en m/s². Le newton est la valeur de la force qui communique à 1 kg une accélération de 1 m/s² : 1 N = 1 kg·m/s².
:::

::: figure La somme des forces a pour composantes 0,6 N selon x et 0,8 N selon y
<svg viewBox="0 0 340 200"><title>La somme des forces de 1,0 N a pour composantes 0,6 N selon x et 0,8 N selon y</title><line x1="80" y1="170" x2="291" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="300,170 291,173.8 291,166.2" fill="#0f172a"/><line x1="80" y1="170" x2="80" y2="34" stroke="#0f172a" stroke-width="1.6"/><polygon points="80,25 83.8,34 76.2,34" fill="#0f172a"/><text x="296" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="68" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="68" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="158" y1="170" x2="158" y2="66" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="80" y1="66" x2="158" y2="66" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="80" y1="170" x2="149" y2="170" stroke="#c2410c" stroke-width="2.4"/><polygon points="158,170 149,173.8 149,166.2" fill="#c2410c"/><line x1="80" y1="170" x2="80" y2="75" stroke="#c2410c" stroke-width="2.4"/><polygon points="80,66 83.8,75 76.2,75" fill="#c2410c"/><line x1="80" y1="170" x2="152.6" y2="73.2" stroke="#0f6e56" stroke-width="2.8"/><polygon points="158,66 155.6,75.5 149.6,70.9" fill="#0f6e56"/><text x="162" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6 N</text><text x="52" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,8 N</text><text x="196" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ΣF = 1,0 N</text></svg>
:::

La flèche verte ΣF⃗ a la direction et le sens de a⃗ = 3,0 i⃗ + 4,0 j⃗, et sa valeur est celle de a⃗ multipliée par 0,20.

::: exemple Du mouvement à la force

1. On dérive deux fois, car la loi demande a⃗ : a_x = 3,0 m/s² et a_y = 4,0 m/s².
2. On multiplie chaque composante par m, car la loi est vectorielle : ΣF_x = 0,20 × 3,0 = 0,60 N et ΣF_y = 0,80 N.
3. Les composantes sont perpendiculaires : ΣF = √(0,60² + 0,80²) = 1,0 N.
4. Vérification : a = √(3² + 4²) = 5,0 m/s² et m a = 0,20 × 5,0 = 1,0 N ✓.

:::

::: piege
**Erreur : additionner les valeurs, 0,60 + 0,80 = 1,4 N.** Deux nombres positifs donnent envie de les ajouter, mais les forces s'ajoutent comme des vecteurs : on additionne composante par composante, puis on prend la valeur.
:::

::: piege
**Erreur : orienter ΣF⃗ comme la vitesse.** L'intuition « on avance, donc la force pousse en avant » est fausse. ΣF⃗ a le sens de a⃗ : quand un mobile ralentit en ligne droite, ΣF⃗ est opposée à v⃗.
:::

::: methode
**Additionner des forces non perpendiculaires** — Choisir deux axes, écrire les composantes de chaque force (F cos θ et F sin θ, θ étant l'angle avec i⃗), ajouter par axe, puis calculer ΣF = √(ΣF_x² + ΣF_y²). Cas limite : θ = 90° donne une composante nulle selon i⃗.
:::

::: verifie À toi
Un mobile de 0,50 kg a pour abscisse x = 6,0 t − t² (en m). Que vaut ΣF_x, et quel est son sens à t = 1,0 s ?

---

a_x = −2,0 m/s², donc ΣF_x = 0,50 × (−2,0) = −1,0 N. À t = 1,0 s, v_x = 6,0 − 2,0 = 4,0 m/s : la somme des forces est opposée à la vitesse, le mobile ralentit.
:::

::: retenir
ΣF⃗ = m a⃗ dans un référentiel galiléen : ΣF⃗ a la direction et le sens de a⃗, pas forcément ceux de v⃗.
:::

## 🧩 Le théorème du centre d'inertie

On pousse avec F = 18 N un bloc de 4,0 kg qui entraîne devant lui un bloc de 2,0 kg, sur un plan horizontal sans frottement.
La deuxième loi vaut pour un point : comment l'appliquer à un système de plusieurs corps ?

::: definition
**Système et centre d'inertie** — Les **forces intérieures** s'exercent entre les parties du système ; les **forces extérieures** viennent de corps qui n'en font pas partie. Le **centre d'inertie** G est le barycentre des points M_i de masses m_i :

$$ m OG⃗ = Σ m_i OM_i⃗ avec m = Σ m_i $$
:::

::: figure Le contour pointillé entoure le système (S) des deux blocs ; F vient de l'extérieur et G est plus près du bloc le plus lourd
<svg viewBox="0 0 340 165"><title>Deux blocs en contact poussés par une force F, le contour pointillé délimite le système des deux blocs</title><line x1="20" y1="122" x2="320" y2="122" stroke="#94a3b8" stroke-width="1.4"/><rect x="100" y="62" width="84" height="60" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><rect x="184" y="80" width="54" height="42" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><text x="142" y="80" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,0 kg</text><text x="211" y="105" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,0 kg</text><line x1="46" y1="92" x2="91" y2="92" stroke="#c2410c" stroke-width="2.4"/><polygon points="100,92 91,95.8 91,88.2" fill="#c2410c"/><text x="66" y="83" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><rect x="92" y="50" width="158" height="82" rx="10" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="6 4"/><text x="262" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(S)</text><circle cx="165" cy="95" r="4.5" fill="#0f6e56"/><text x="165" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><line x1="260" y1="150" x2="301" y2="150" stroke="#0f172a" stroke-width="1.8"/><polygon points="310,150 301,153.8 301,146.2" fill="#0f172a"/><text x="318" y="154" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text></svg>
:::

Les forces que les blocs exercent l'un sur l'autre restent à l'intérieur du contour ; F⃗ le traverse. En projetant la définition sur i⃗ : x_G = (4,0 x_A + 2,0 x_B)/6,0, donc G est deux fois plus près du centre du bloc de 4,0 kg.

::: exemple Démontrer le théorème, puis l'appliquer

1. Pour chaque point, la deuxième loi s'écrit F⃗_i = m_i a⃗_i, où F⃗_i réunit ses forces intérieures et extérieures.
2. On additionne sur tous les points : les forces intérieures s'annulent deux à deux (actions réciproques), il reste ΣF⃗_ext = Σ m_i a⃗_i.
3. On dérive deux fois m OG⃗ = Σ m_i OM_i⃗ : m a⃗_G = Σ m_i a⃗_i. D'où ΣF⃗_ext = m a⃗_G.
4. Ici, poids et réactions du sol se compensent : a_G = 18/6,0 = 3,0 m/s².
5. Force de contact R sur le petit bloc : on le prend seul pour système, R devient extérieure, R = 2,0 × 3,0 = 6,0 N. Contrôle sur le grand : 18 − 6,0 = 4,0 × 3,0 ✓.

:::

::: piege
**Erreur : compter une force intérieure.** Écrire (18 + 6,0)/6,0 = 4,0 m/s² est faux : pour (S), le contact entre les blocs est intérieur. Il ne compte que lorsqu'on étudie un bloc seul.
:::

::: propriete
**Théorème du centre d'inertie** — Dans un référentiel galiléen, G a le mouvement d'un point de masse m soumis aux seules forces extérieures :

$$ ΣF⃗_ext = m a⃗_G $$

Valable en mécanique newtonienne, tant que les vitesses restent petites devant celle de la lumière. Cas limite : un seul point redonne la deuxième loi.
:::

::: verifie À toi : un barycentre
Trois masses : 1,0 kg en (0 ; 0), 1,0 kg en (4,0 ; 0) et 2,0 kg en (0 ; 2,0), en mètres. Où est G ?

---

On pondère par les masses : x_G = (1,0 × 4,0)/4,0 = 1,0 m et y_G = (2,0 × 2,0)/4,0 = 1,0 m.
:::

::: retenir
ΣF⃗_ext = m a⃗_G : on choisit le système, et seules ses forces extérieures comptent.
:::

## 📐 La démarche : bilan, repère, projection

Une tondeuse de 20 kg est poussée par son manche : la force F = 100 N est dirigée vers le bas, à 30° de l'horizontale. Les frottements équivalent à une force horizontale f = 40 N.
Quelle accélération obtient-on, et avec quelle force le sol la soutient-il ?

::: figure Les quatre forces sur la tondeuse ; les verticales P et RN sont tracées à une autre échelle que F et f
<svg viewBox="0 0 340 190"><title>Tondeuse poussée par une force F inclinée vers le bas : poids P, réaction RN, frottement f et force F</title><line x1="30" y1="128" x2="320" y2="128" stroke="#94a3b8" stroke-width="1.4"/><rect x="148" y="89" width="64" height="32" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><circle cx="160" cy="124" r="7" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><circle cx="200" cy="124" r="7" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><line x1="90" y1="105" x2="180" y2="105" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="102.1" y1="60" x2="172.2" y2="100.5" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="180,105 170.3,103.8 174.1,97.2" fill="#1d4ed8"/><text x="92.1" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><path d="M144 105 A36 36 0 0 1 148.8 87" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="130" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="180" y1="105" x2="153" y2="105" stroke="#c2410c" stroke-width="2.4"/><polygon points="144,105 153,101.2 153,108.8" fill="#c2410c"/><text x="140" y="121" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><line x1="180" y1="105" x2="180" y2="164.6" stroke="#0f172a" stroke-width="2.4"/><polygon points="180,173.6 176.2,164.6 183.8,164.6" fill="#0f172a"/><text x="194" y="171" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="180" y1="105" x2="180" y2="27.9" stroke="#0f6e56" stroke-width="2.4"/><polygon points="180,18.9 183.8,27.9 176.2,27.9" fill="#0f6e56"/><text x="198" y="29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R<tspan font-size="9" dy="3">N</tspan></text><circle cx="180" cy="105" r="4" fill="#0f172a"/><line x1="255" y1="30" x2="296" y2="30" stroke="#0f172a" stroke-width="1.8"/><polygon points="305,30 296,33.8 296,26.2" fill="#0f172a"/><text x="314" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="255" y1="30" x2="255" y2="14" stroke="#0f172a" stroke-width="1.8"/><polygon points="255,5 258.8,14 251.2,14" fill="#0f172a"/><text x="266" y="10" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text></svg>
:::

Seule la composante F cos α est portée par i⃗ ; la composante F sin α, vers le bas, s'ajoute au poids sur j⃗.

::: exemple La tondeuse

1. Référentiel terrestre supposé galiléen ; système : la tondeuse. Forces : P⃗, réaction normale R⃗_N, f⃗ et F⃗.
2. Théorème : P⃗ + R⃗_N + f⃗ + F⃗ = m a⃗_G, avec a⃗_G = a i⃗ puisque la tondeuse reste au sol.
3. Sur i⃗ : F cos α − f = m a, donc a = (100 × cos 30° − 40)/20 = 46,6/20 ≈ 2,3 m/s².
4. Sur j⃗ : R_N − m g − F sin α = 0, donc R_N = 196 + 50 = 246 N.

:::

::: piege
**Erreur : garder F entière sur i⃗.** (100 − 40)/20 = 3,0 m/s² traite le manche comme horizontal ; seule F cos α pousse vers l'avant.
:::

::: piege
**Erreur : écrire R_N = m g sans regarder.** Cette égalité suppose un sol horizontal, aucune accélération verticale et aucune autre force verticale. Ici le manche appuie : R_N = 246 N, et non 196 N. Dans un ascenseur d'accélération a⃗ vers le haut, R_N = m (g + a) ; vers le bas, R_N = m (g − a).
:::

::: methode
**Cinq étapes** — 1. Préciser le référentiel et le système. 2. Recenser et dessiner les forces extérieures. 3. Écrire ΣF⃗_ext = m a⃗_G. 4. Projeter sur deux axes. 5. Résoudre, puis vérifier unités et signes.
:::

::: propriete
**Force oblique vers le haut** — Une traction à α au-dessus de l'horizontale donne R_N = m g − F sin α. Cas limite : le solide reste au sol tant que R_N ⩾ 0 ; il est près de décoller quand F sin α = m g.
:::

::: verifie À toi
On tire la même tondeuse avec 100 N à 30° au-dessus de l'horizontale, f restant à 40 N. Que valent a et R_N ?

---

Sur i⃗ la composante F cos α ne change pas : a ≈ 2,3 m/s². Sur j⃗, F sin α est maintenant vers le haut : R_N = 196 − 50 = 146 N.
:::

::: retenir
On projette toutes les forces extérieures sur deux axes ; R_N se calcule, elle ne se devine pas.
:::

## ⛷️ Le plan incliné sans frottement

Un mobile autoporteur est lâché sur une table à air inclinée de 12° : il doit parcourir 1,2 m.
Combien de temps met-il ?

::: figure Le poids se projette en Px = m g sin α le long de la pente ; RN est perpendiculaire au plan
<svg viewBox="0 0 340 240"><title>Plan incliné d'angle α : le poids P a une composante Px le long de la pente, la réaction RN est perpendiculaire au plan</title><polygon points="45,75.1 280.6,185 45,185" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M242.6 185 A38 38 0 0 1 246.2 168.9" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="230.6" y="179" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="131.1,115.3 171,133.9 182,110.3 142.1,91.7" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="156.5" y1="202.8" x2="191" y2="128.9" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="156.5" y1="112.8" x2="156.5" y2="193.8" stroke="#0f172a" stroke-width="2.4"/><polygon points="156.5,202.8 152.7,193.8 160.3,193.8" fill="#0f172a"/><line x1="156.5" y1="112.8" x2="182.8" y2="125.1" stroke="#c2410c" stroke-width="2.4"/><polygon points="191,128.9 181.2,128.5 184.5,121.6" fill="#c2410c"/><line x1="156.5" y1="112.8" x2="187.2" y2="47" stroke="#0f6e56" stroke-width="2.4"/><polygon points="191,38.9 190.6,48.6 183.8,45.4" fill="#0f6e56"/><circle cx="156.5" cy="112.8" r="4" fill="#0f172a"/><text x="172" y="207" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="199" y="122.9" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P<tspan font-size="9" dy="3">x</tspan></text><text x="203" y="38.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R<tspan font-size="9" dy="3">N</tspan></text><line x1="250" y1="40" x2="278.1" y2="53.1" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="286.3,56.9 276.5,56.5 279.7,49.7" fill="#1d4ed8"/><text x="296" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="250" y1="40" x2="263.1" y2="11.9" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="266.9,3.7 266.5,13.5 259.7,10.3" fill="#1d4ed8"/><text x="272" y="12" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text></svg>
:::

Sur la figure, i⃗ descend la ligne de plus grande pente et j⃗ est perpendiculaire au plan.

::: exemple Le mobile sur la table inclinée

1. Forces extérieures : P⃗ et R⃗_N ; théorème : P⃗ + R⃗_N = m a⃗_G.
2. Sur j⃗ : le mobile ne quitte pas le plan, donc R_N = m g cos α.
3. Sur i⃗ : m g sin α = m a, donc a = g sin α = 9,8 × sin 12° ≈ 2,0 m/s².
4. Mouvement uniformément accéléré depuis le repos : d = ½ a t², donc t = √(2 × 1,2/2,04) ≈ 1,1 s.

:::

::: piege
**Erreur : écrire a = g cos α.** On obtiendrait 9,6 m/s², presque la chute libre pour une pente faible. Cas test : à α = 0° rien ne glisse, donc c'est le sinus, nul à 0°.
:::

::: propriete
**Sans frottement** — a⃗_G = (g sin α) i⃗, indépendante de la masse ; R_N = m g cos α. Cas limites : α = 0° donne a = 0 ; α = 90° donne a = g.
:::

::: verifie À toi
Sur la même table inclinée de 12°, quelle distance le mobile parcourt-il pendant les 0,50 premières secondes ?

---

L'accélération reste g sin 12° ≈ 2,04 m/s², donc d = ½ × 2,04 × 0,50² ≈ 0,25 m.
:::

::: retenir
Sans frottement : a = g sin α le long de la ligne de plus grande pente.
:::

## 🛷 Le frottement constant : monter, puis redescendre

Une caisse de 2,0 kg est lancée à 4,0 m/s vers le haut d'une rampe inclinée de 30°. Le frottement garde la valeur f = 3,0 N.
Revient-elle à son point de départ avec la même vitesse ?

::: figure En montée comme en descente, f est opposé à la vitesse v : il change de sens au demi-tour
<svg viewBox="0 0 340 180"><title>Frottement sur un solide qui monte puis redescend : f est toujours opposé à la vitesse v</title><polygon points="12,67.5 154.9,150 12,150" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M116.9 150 A38 38 0 0 1 122 131" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="104.9" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="70.5,101.2 96.4,116.2 106.4,98.9 80.5,83.9" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="88.4" y1="100.1" x2="122.2" y2="119.6" stroke="#c2410c" stroke-width="2.4"/><polygon points="130,124.1 120.3,122.9 124.1,116.3" fill="#c2410c"/><circle cx="88.4" cy="100.1" r="4" fill="#0f172a"/><text x="138.9" y="128.6" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><line x1="120" y1="81.4" x2="96.7" y2="67.9" stroke="#1d4ed8" stroke-width="2"/><polygon points="88.9,63.4 98.6,64.6 94.8,71.2" fill="#1d4ed8"/><text x="84.9" y="54.2" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="92" y="172" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(a) montée</text><polygon points="182,67.5 324.9,150 182,150" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M286.9 150 A38 38 0 0 1 292 131" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="274.9" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><polygon points="240.5,101.2 266.4,116.2 276.4,98.9 250.5,83.9" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="258.4" y1="100.1" x2="224.7" y2="80.6" stroke="#c2410c" stroke-width="2.4"/><polygon points="216.9,76.1 226.6,77.3 222.8,83.9" fill="#c2410c"/><circle cx="258.4" cy="100.1" r="4" fill="#0f172a"/><text x="210.2" y="71.6" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><line x1="258.9" y1="63.4" x2="282.2" y2="76.9" stroke="#1d4ed8" stroke-width="2"/><polygon points="290,81.4 280.3,80.2 284.1,73.6" fill="#1d4ed8"/><text x="300" y="80.2" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="262" y="172" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(b) descente</text></svg>
:::

La flèche orange f est toujours à l'opposé de la flèche bleue v.

::: exemple Aller puis retour

1. Montée, axe vers le haut : −m g sin α − f = m a, donc a = −(4,9 + 1,5) = −6,4 m/s².
2. Arrêt : 0 − 4,0² = 2 × (−6,4) × d, donc d = 1,25 m.
3. Descente, axe vers le bas : m g sin α − f = m a', donc a' = 4,9 − 1,5 = 3,4 m/s².
4. Retour : v² = 2 × 3,4 × 1,25, donc v ≈ 2,9 m/s, moins que 4,0 m/s.

:::

::: piege
**Erreur : garder le frottement dans le même sens à l'aller et au retour.** f⃗ n'a pas de sens fixé d'avance : il s'oppose au mouvement. Après le demi-tour, il pointe vers le haut de la pente.
:::

::: methode
**Phases** — Un nouveau bilan à chaque changement de sens ; un axe orienté dans le sens du mouvement ; la position et la vitesse de fin d'une phase ouvrent la suivante. Cas limite : sans frottement, les deux accélérations valent g sin α et la vitesse de retour est celle du départ.
:::

::: verifie À toi
Pour quelle valeur de f la même caisse, mise en mouvement vers le bas, descendrait-elle à vitesse constante ?

---

a' = 0 impose f = m g sin α = 2,0 × 9,8 × 0,50 = 9,8 N.
:::

::: retenir
f s'oppose au mouvement. Sur un axe dans le sens du mouvement : a = −(g sin α + f/m) en montant, a = g sin α − f/m en descendant (négatif si f > m g sin α : le solide ralentit).
:::

## 🪂 Le solide isolé ou pseudo-isolé

Un parachutiste de 90 kg, équipement compris, descend verticalement à 5,0 m/s constants.
Il se déplace : faut-il une somme des forces non nulle ?

::: definition
**Isolé, pseudo-isolé** — Un solide **isolé** ne subit aucune action extérieure ; il n'existe pas dans le champ de pesanteur. Un solide **pseudo-isolé** subit des actions qui se compensent. Dans les deux cas, ΣF⃗_ext = 0⃗.
:::

::: figure La force de l'air R et le poids P ont même longueur et des sens opposés
<svg viewBox="0 0 340 185"><title>Parachutiste à vitesse constante : la force de l'air vers le haut et le poids ont la même longueur</title><path d="M110 62 Q170 0 230 62 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="110" y1="62" x2="168" y2="105" stroke="#94a3b8" stroke-width="1.2"/><line x1="230" y1="62" x2="172" y2="105" stroke="#94a3b8" stroke-width="1.2"/><circle cx="170" cy="100" r="7" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><rect x="163" y="108" width="14" height="22" rx="4" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="170" y1="112" x2="170" y2="61" stroke="#0f6e56" stroke-width="2.4"/><polygon points="170,52 173.8,61 166.2,61" fill="#0f6e56"/><text x="188" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="170" y1="112" x2="170" y2="163" stroke="#0f172a" stroke-width="2.4"/><polygon points="170,172 166.2,163 173.8,163" fill="#0f172a"/><text x="184" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><circle cx="170" cy="112" r="4" fill="#0f172a"/><line x1="270" y1="70" x2="270" y2="111" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="270,120 266.2,111 273.8,111" fill="#1d4ed8"/><text x="284" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

La flèche v montre le mouvement ; elle ne figure pas parmi les forces.

::: exemple La descente du parachutiste

1. Le mouvement est rectiligne uniforme : a⃗_G = 0⃗.
2. Théorème : P⃗ + R⃗ = 0⃗ : le système est pseudo-isolé.
3. La force de l'air vaut donc R = m g = 90 × 9,8 = 882 N, vers le haut.

:::

::: piege
**Erreur : croire qu'il faut une force dans le sens du mouvement pour entretenir la vitesse.** « Il descend, donc P > R » : à vitesse constante, R = P. Si P dépassait R, la vitesse augmenterait.
:::

::: propriete
**Principe d'inertie** — ΣF⃗_ext = 0⃗ entraîne v⃗_G constant : repos ou mouvement rectiligne uniforme. Cas limite : un mouvement circulaire à valeur de vitesse constante n'en fait pas partie, car v⃗ change de direction.
:::

::: verifie À toi
Une bille d'acier de 5,0 g descend dans de la glycérine à 0,20 m/s constants. Que vaut la résultante des forces exercées par le liquide ?

---

a⃗_G = 0⃗, donc cette résultante compense le poids : 0,0050 × 9,8 = 0,049 N, vers le haut.
:::

::: retenir
Vitesse vectorielle constante équivaut à ΣF⃗_ext = 0⃗.
:::

## 📸 Remonter à une force à partir de mesures

Un palet de 0,40 kg glisse sur une table horizontale. On le photographie toutes les 0,10 s : les distances successives valent 19, 17, 15 et 13 cm.
Que vaut le frottement ?

::: figure Les distances entre positions successives diminuent de la même quantité, 2 cm
<svg viewBox="0 0 340 125"><title>Positions d'un palet à intervalles égaux : les distances valent 19, 17, 15 et 13 cm</title><line x1="18" y1="62" x2="322" y2="62" stroke="#94a3b8" stroke-width="1.3"/><circle cx="25" cy="62" r="5" fill="#0f6e56"/><text x="25" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M<tspan font-size="9" dy="3">0</tspan></text><circle cx="110.5" cy="62" r="5" fill="#0f6e56"/><text x="110.5" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M<tspan font-size="9" dy="3">1</tspan></text><circle cx="187" cy="62" r="5" fill="#0f6e56"/><text x="187" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M<tspan font-size="9" dy="3">2</tspan></text><circle cx="254.5" cy="62" r="5" fill="#0f6e56"/><text x="254.5" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M<tspan font-size="9" dy="3">3</tspan></text><circle cx="313" cy="62" r="5" fill="#0f6e56"/><text x="313" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M<tspan font-size="9" dy="3">4</tspan></text><line x1="25" y1="70" x2="25" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="110.5" y1="70" x2="110.5" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="25" y1="80" x2="110.5" y2="80" stroke="#c2410c" stroke-width="1.4"/><text x="67.8" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">19</text><line x1="110.5" y1="70" x2="110.5" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="187" y1="70" x2="187" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="110.5" y1="80" x2="187" y2="80" stroke="#c2410c" stroke-width="1.4"/><text x="148.8" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">17</text><line x1="187" y1="70" x2="187" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="254.5" y1="70" x2="254.5" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="187" y1="80" x2="254.5" y2="80" stroke="#c2410c" stroke-width="1.4"/><text x="220.8" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="254.5" y1="70" x2="254.5" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="313" y1="70" x2="313" y2="86" stroke="#c2410c" stroke-width="1.2"/><line x1="254.5" y1="80" x2="313" y2="80" stroke="#c2410c" stroke-width="1.4"/><text x="283.8" y="98" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">13</text><text x="170" y="118" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">distances en cm</text><line x1="140" y1="20" x2="191" y2="20" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="200,20 191,23.8 191,16.2" fill="#1d4ed8"/><text x="212" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text></svg>
:::

La différence entre deux distances voisines est constante : le mouvement est uniformément varié.

| Mesures | Relation | On en tire |
| --- | --- | --- |
| positions à intervalles τ | différence des distances successives = a τ² | a |
| graphe v² = f(x) | v² = v₀² + 2a x | pente = 2a |
| graphe x = f(t²), départ du repos à x = 0 | x = ½ a t² | pente = a/2 |

Une vitesse se mesure aussi avec un capteur : un cache de largeur e passé en une durée Δt très brève donne v ≈ e/Δt.

::: exemple Le palet

1. Différence des distances : 17 − 19 = −2 cm = −0,020 m.
2. a = −0,020/0,10² = −2,0 m/s², le signe indiquant un sens opposé à la vitesse.
3. Horizontalement, seul le frottement agit : −f = m a, donc f = 0,40 × 2,0 = 0,80 N.

:::

::: piege
**Erreur : prendre la pente d'un graphe pour a.** Pour v² = f(x), la pente vaut 2a ; pour x = f(t²), elle vaut a/2. On écrit la loi horaire avant de lire.
:::

::: methode
**Force inconnue** — 1. Tirer a des mesures. 2. Écrire le théorème projeté. 3. Isoler la force. Cas limite : si la droite v² = f(x) est horizontale, a = 0 et le solide est pseudo-isolé.
:::

::: verifie À toi
Un mobile de 0,50 kg, lancé à l'horizontale et soumis au seul frottement, vérifie v² = 9,0 − 4,0 x (SI). Quel est le frottement, et où s'arrête-t-il ?

---

La pente −4,0 vaut 2a, donc a = −2,0 m/s² et f = 0,50 × 2,0 = 1,0 N. L'arrêt a lieu quand v² = 0 : x = 2,25 m.
:::

::: retenir
Mesures → a (différence des distances = a τ², pente 2a ou pente a/2) → théorème du centre d'inertie → force.
:::

> 🏆 Tu sais passer du mouvement aux forces et des forces au mouvement. Prochaine étape : la rotation autour d'un axe fixe.
