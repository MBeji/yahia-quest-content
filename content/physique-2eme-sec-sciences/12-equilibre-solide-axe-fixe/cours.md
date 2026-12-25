# 🔧 Solide mobile autour d'un axe fixe — pourquoi une longue clé aide ?

> 💡 «Une porte pèse lourd, et pourtant un doigt suffit à l'ouvrir. Poussée près des gonds, elle résiste. La même main, la même porte : qu'est-ce qui change ?»

Un solide **assujetti à tourner autour d'un axe fixe** (porte, volant, roue, levier) ne peut que tourner. Ce chapitre apprend à **mesurer l'effet de rotation** d'une force, puis à écrire une **condition d'équilibre**. On suppose connus la force et ses caractéristiques, le poids P⃗ (de valeur m‖g⃗‖, appliqué au centre d'inertie G) et le bilan des forces extérieures à un système.

## 🚪 L'axe de rotation et l'effet d'une force

Observe la porte : le trou de la serrure décrit un arc de cercle, les gonds restent sur place.
Toutes les forces exercées sur cette porte la font-elles tourner ?

::: definition
**Axe de rotation (Δ)** — La droite autour de laquelle tournent tous les points du solide. Les centres des cercles décrits par ces points sont alignés sur elle. Ici, l'axe est fixe par rapport à un repère terrestre.
:::

::: figure F⃗₁ vise l'axe et F⃗₂ s'applique sur l'axe : la porte ne tourne pas. F⃗₃ ne coupe pas l'axe : la porte tourne
<svg viewBox="0 0 340 180"><title>Trois forces sur une porte vue de dessus</title><path d="M60 110 L260 110" fill="none" stroke="#a16207" stroke-width="7"/><circle cx="60" cy="110" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="110" r="2" fill="#0f172a"/><text x="44" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Δ</text><circle cx="260" cy="110" r="3.2" fill="#0f172a"/><text x="260" y="130" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M260 110 L201 110" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M194 110 L202 106.4 L202 113.6 Z" fill="#1d4ed8"/><path d="M219 91.5 L226.1 91.5" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M230 91.5 L225.1 93.7 L225.1 89.3 Z" fill="#1d4ed8"/><text x="224" y="104" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₁</text><path d="M60 110 L60 57" fill="none" stroke="#64748b" stroke-width="2.2"/><path d="M60 50 L63.6 58 L56.4 58 Z" fill="#64748b"/><path d="M73 53.5 L80 53.5" fill="none" stroke="#64748b" stroke-width="1.2"/><path d="M84 53.5 L79 55.7 L79 51.3 Z" fill="#64748b"/><text x="78" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₂</text><path d="M260 110 L260 57" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M260 50 L263.6 58 L256.4 58 Z" fill="#b91c1c"/><path d="M275 57.5 L282.1 57.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M286 57.5 L281.1 59.7 L281.1 55.3 Z" fill="#b91c1c"/><text x="280" y="70" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₃</text><path d="M178.8 93.3 A120 120 0 0 0 167.9 57.4" fill="none" stroke="#0f6e56" stroke-width="1.8"/><path d="M165.2 52 L171.5 55.6 L164.3 59.1 Z" fill="#0f6e56"/><text x="196" y="43" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">la porte tourne</text><text x="170" y="170" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">porte vue de dessus ; l’axe Δ est vu de bout</text></svg>
:::

Trois règles découlent de l'expérience.
- Une force dont la droite d'action est **parallèle** à l'axe a un effet de rotation **nul**.
- Une force dont la droite d'action **coupe** l'axe a un effet de rotation **nul**.
- Une force quelconque se décompose : seule sa composante **orthogonale à l'axe**, notée F⃗⊥, peut faire tourner le solide.

On ne considère donc ensuite que des forces **orthogonales à l'axe**. Pour obtenir un même effet de rotation, la force nécessaire est d'autant plus faible qu'elle agit **loin de l'axe**.

::: exemple Décomposer une force sur une porte
L'axe de la porte est vertical. Valeurs d'illustration : une force de 20 N, contenue dans un plan vertical perpendiculaire au battant, fait 30° avec la verticale.
1. Partie verticale, parallèle à l'axe : 20 × cos 30° ≈ 17 N. Elle tend à soulever la porte, sans la faire tourner.
2. Partie horizontale, orthogonale à l'axe : 20 × sin 30° = 10 N.
3. Conclusion : seuls ces 10 N produisent la rotation.
:::

::: piege
**Erreur : croire qu'une grande force fait forcément tourner.** Plus on tire fort, plus on s'attend à un effet. Mais une poussée dirigée vers les gonds, même de 500 N, ne fait pas tourner la porte : sa droite d'action coupe l'axe.
:::

::: verifie À toi : la porte d'armoire
Tu soulèves verticalement la poignée d'une porte d'armoire à axe vertical. La porte tourne-t-elle ?

---

Non : la force est parallèle à l'axe, son effet de rotation est nul.
:::

::: retenir
Force parallèle à l'axe ou coupant l'axe : aucune rotation. Seule la composante orthogonale compte.
:::

## 📏 Le moment d'une force par rapport à un axe

Devant un écrou bloqué, tu choisis la clé la plus longue.
Comment chiffrer l'effet de rotation, qui dépend de la force **et** de la distance ?

::: definition
**Bras de levier d** — La distance, au sens géométrique, entre l'axe (Δ) et la **droite d'action** de la force : la longueur de la perpendiculaire menée de l'axe à cette droite.
:::

::: definition
**Moment d'une force** — Grandeur notée ℳ_Δ(F⃗), de valeur ‖F⃗‖·d, en newton-mètre (N·m), avec ‖F⃗‖ en N et d en m.
:::

::: figure Le bras de levier d = OH est perpendiculaire à la droite d'action (pointillés) ; il est plus court que OA
<svg viewBox="0 0 340 222"><title>Bras de levier d'une force oblique</title><path d="M84 201.6 L337.9 55" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M60 100 L260 100" fill="none" stroke="#0f172a" stroke-width="5"/><path d="M60 100 L110 186.6" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M117.8 182.1 L113.3 174.3 L105.5 178.8" fill="none" stroke="#0f172a" stroke-width="1.2"/><circle cx="60" cy="100" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="100" r="2" fill="#0f172a"/><circle cx="260" cy="100" r="3.2" fill="#0f172a"/><path d="M260 100 L323.2 63.5" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M329.3 60 L324.2 67.1 L320.6 60.9 Z" fill="#b91c1c"/><text x="46" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="266" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="106" y="205.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H</text><text x="73" y="155.3" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d</text><path d="M326.3 39.5 L333.3 39.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M337.3 39.5 L332.3 41.7 L332.3 37.3 Z" fill="#b91c1c"/><text x="331.3" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="175" y="88" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">OA = 0,50 m</text><text x="296" y="95" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">30°</text><path d="M260 100 L312 100" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/><text x="250" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F = 40 N</text></svg>
:::

L'expérience sur une plaque à trous le confirme : pour un même effet de rotation, le produit ‖F⃗‖·d reste **constant**, alors que ‖F⃗‖ change avec la direction et le point d'application.

On choisit ensuite, arbitrairement, un **sens positif** de rotation :
- moment **positif** si la force tend à faire tourner dans ce sens ;
- moment **négatif** si elle tend à faire tourner en sens contraire.

Le moment est donc une **grandeur algébrique** : ℳ_Δ(F⃗) = ±‖F⃗‖·d. Les effets de plusieurs forces s'ajoutent algébriquement.

::: figure Sens + choisi : F⃗ tend à tourner dans le sens +, F⃗′ en sens contraire ; ici leurs moments se compensent
<svg viewBox="0 0 340 160"><title>Signe du moment de deux forces</title><path d="M30 80 L310 80" fill="none" stroke="#0f172a" stroke-width="6"/><circle cx="170" cy="80" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="170" cy="80" r="2" fill="#0f172a"/><text x="170" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><path d="M110 80 L110 113" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M110 120 L106.4 112 L113.6 112 Z" fill="#b91c1c"/><path d="M87 107.5 L94 107.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M98 107.5 L93 109.7 L93 105.3 Z" fill="#b91c1c"/><text x="92" y="120" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M290 80 L290 93" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M290 100 L286.4 92 L293.6 92 Z" fill="#1d4ed8"/><path d="M303 93.5 L310.1 93.5" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M314 93.5 L309.1 95.7 L309.1 91.3 Z" fill="#1d4ed8"/><text x="308" y="106" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F′</text><path d="M201.2 62 A36 36 0 0 0 138.8 62" fill="none" stroke="#0f6e56" stroke-width="1.8"/><path d="M135.8 67.2 L135.4 60 L142.3 64 Z" fill="#0f6e56"/><text x="170" y="36" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sens +</text><text x="62" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">moment positif</text><text x="280" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">moment négatif</text><path d="M110 136 L170 136" fill="none" stroke="#64748b" stroke-width="1"/><text x="140" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d</text><path d="M170 136 L290 136" fill="none" stroke="#64748b" stroke-width="1"/><path d="M110 132 L110 140 M170 132 L170 140 M290 132 L290 140" fill="none" stroke="#64748b" stroke-width="1"/><text x="230" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d′ = 2 d</text></svg>
:::

::: exemple Calculer un moment avec son signe
Données de la figure du bras de levier : ‖F⃗‖ = 40 N, OA = 0,50 m, angle de 30° entre F⃗ et la droite (OA). Sens + : sens inverse des aiguilles d'une montre.
1. Le triangle OHA est rectangle en H : d = OA × sin 30° = 0,50 × 0,50 = 0,25 m.
2. ‖F⃗‖·d = 40 × 0,25 = 10 N·m.
3. F⃗ tire le bout A vers le haut, à droite de O : elle tend à tourner dans le sens +.
4. Conclusion : ℳ_Δ(F⃗) = +10 N·m.
:::

::: piege
**Erreur : prendre pour bras de levier la distance de l'axe au point d'application.** OA se lit directement sur le dessin, d'où la tentation. Ici 40 × 0,50 = 20 N·m est faux : il faut la distance à la **droite d'action**, OH = 0,25 m.
:::

::: verifie À toi : le sens négatif
Une force de 25 N, de bras de levier 12 cm, tend à faire tourner dans le sens des aiguilles d'une montre ; le sens + est le sens contraire. Que vaut son moment ?

---

ℳ_Δ(F⃗) = −25 × 0,12 = −3,0 N·m.
:::

::: retenir
ℳ_Δ(F⃗) = ±‖F⃗‖·d, en N·m ; d est la distance de l'axe à la droite d'action.
:::

## 🔄 Le couple de forces

Pour tourner un guidon ou un tire-bouchon, tu agis avec deux mains en sens opposés.
Quel est l'effet de ces deux forces réunies ?

::: definition
**Couple 𝒞 = {F⃗, F⃗′}** — Système de deux forces parallèles, de même intensité, de sens contraires et de droites d'action **distinctes**. Leur somme vectorielle est nulle ; le plan des deux droites d'action est le **plan du couple**.
:::

::: figure Les deux forces d'un couple : sens contraires, même intensité, droites d'action écartées de d
<svg viewBox="0 0 340 212"><title>Couple de deux forces et position de l'axe</title><path d="M70 95 L270 95" fill="none" stroke="#0f172a" stroke-width="6"/><circle cx="140" cy="95" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="140" cy="95" r="2" fill="#0f172a"/><text x="140" y="117" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><circle cx="70" cy="95" r="3.2" fill="#0f172a"/><circle cx="270" cy="95" r="3.2" fill="#0f172a"/><path d="M70 95 L70 148" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M70 155 L66.4 147 L73.6 147 Z" fill="#b91c1c"/><path d="M45 136.5 L52 136.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M56 136.5 L51 138.7 L51 134.3 Z" fill="#b91c1c"/><text x="50" y="149" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₁</text><text x="58" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M270 95 L270 42" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M270 35 L273.6 43 L266.4 43 Z" fill="#b91c1c"/><path d="M285 36.5 L292.1 36.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M296 36.5 L291.1 38.7 L291.1 34.3 Z" fill="#b91c1c"/><text x="290" y="49" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₂</text><text x="282" y="113" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M70 168 L140 168" fill="none" stroke="#64748b" stroke-width="1"/><path d="M140 168 L270 168" fill="none" stroke="#64748b" stroke-width="1"/><path d="M70 163 L70 173" fill="none" stroke="#64748b" stroke-width="1"/><path d="M140 163 L140 173" fill="none" stroke="#64748b" stroke-width="1"/><path d="M270 163 L270 173" fill="none" stroke="#64748b" stroke-width="1"/><text x="105" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">14 cm</text><text x="205" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">26 cm</text><path d="M164.5 74.4 A32 32 0 0 0 115.5 74.4" fill="none" stroke="#0f6e56" stroke-width="1.8"/><path d="M111.6 79 L112.4 71.9 L118.6 77 Z" fill="#0f6e56"/><text x="140" y="53" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sens +</text><text x="170" y="202" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₁ = F₂ = 15 N ; d = AB = 40 cm</text></svg>
:::

On étudie les couples dont le plan est perpendiculaire à l'axe. Le moment d'un couple vaut **ℳ(𝒞) = ±‖F⃗‖·d**, où d est la distance entre les **deux droites d'action**. Il est **indépendant de la position de l'axe** : on dit « le moment du couple ».

::: exemple Vérifier l'indépendance vis-à-vis de l'axe
Figure précédente : ‖F⃗₁‖ = ‖F⃗₂‖ = 15 N, AB = 40 cm, OA = 14 cm, sens + indiqué.
1. F⃗₁ : ℳ = +15 × 0,14 = +2,1 N·m.
2. F⃗₂ : ℳ = +15 × 0,26 = +3,9 N·m.
3. Somme : +6,0 N·m.
4. Avec la distance entre les droites d'action : 15 × 0,40 = 6,0 N·m. Même résultat pour toute autre position de O, y compris au-delà de A ou de B.
:::

Une **seule** force F⃗ appliquée à un solide retenu par un axe n'est jamais isolée : l'axe exerce une réaction F⃗′ = −F⃗. Le système {F⃗, F⃗′} est le **couple associé** à F⃗, et ℳ_Δ(F⃗) est le moment de ce couple.

Sur un solide **libre** (un glaçon sur une table), une force unique dont la droite d'action passe par G le translate sans le tourner ; sinon, elle le fait en général tourner tout en déplaçant G.

::: piege
**Erreur : appeler couple deux forces directement opposées.** Elles sont bien de sens contraires et de même intensité, d'où la confusion. Mais sur la même droite d'action, d = 0 et le moment est nul : il faut des droites **distinctes**.
:::

::: verifie À toi : retrouver la force
Un tire-bouchon reçoit un couple de moment 1,2 N·m, avec deux forces dont les droites d'action sont écartées de 8,0 cm. Quelle est l'intensité de chacune ?

---

‖F⃗‖ = ℳ / d = 1,2 / 0,080 = 15 N.
:::

::: retenir
Couple : deux forces parallèles, opposées, de même intensité, droites distinctes. ℳ(𝒞) = ±‖F⃗‖·d, quel que soit l'axe.
:::

## ⚖️ Le théorème des moments

Sur une plaque mobile autour d'un axe, tu accroches trois dynamomètres et la plaque reste immobile.
Quelle relation lie alors les trois forces ?

::: propriete
**Théorème des moments** — Si un solide mobile autour d'un axe Δ fixe est en équilibre, la somme algébrique des moments, par rapport à Δ, de **toutes** les forces appliquées est nulle : ∑ℳ_Δ(F⃗ᵢ) = 0.
:::

::: figure Disque en équilibre : deux forces tendent à le tourner dans le sens +, une dans l'autre sens
<svg viewBox="0 0 340 258"><title>Disque en équilibre sous trois forces et la réaction de l'axe</title><circle cx="160" cy="125" r="108" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.5"/><circle cx="160" cy="125" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="160" cy="125" r="2" fill="#0f172a"/><circle cx="100" cy="125" r="3.2" fill="#0f172a"/><path d="M100 125 L100 178" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M100 185 L96.4 177 L103.6 177 Z" fill="#b91c1c"/><circle cx="160" cy="95" r="3.2" fill="#0f172a"/><path d="M160 95 L127 95" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M120 95 L128 91.4 L128 98.6 Z" fill="#0f6e56"/><circle cx="256" cy="125" r="3.2" fill="#0f172a"/><path d="M256 125 L256 168" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M256 175 L252.4 167 L259.6 167 Z" fill="#1d4ed8"/><path d="M79 164.5 L86 164.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M90 164.5 L85 166.7 L85 162.3 Z" fill="#b91c1c"/><text x="84" y="177" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₁</text><path d="M107 76.5 L114 76.5" fill="none" stroke="#0f6e56" stroke-width="1.2"/><path d="M118 76.5 L113 78.7 L113 74.3 Z" fill="#0f6e56"/><text x="112" y="89" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₂</text><path d="M269 156.5 L276.1 156.5" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M280 156.5 L275.1 158.7 L275.1 154.3 Z" fill="#1d4ed8"/><text x="274" y="169" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₃</text><path d="M100 116 L152 116" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/><text x="124" y="143" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10 cm</text><text x="184" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5 cm</text><path d="M169 125 L169 95" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/><text x="208" y="143" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">16 cm</text><path d="M168 130 L256 130" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/><path d="M191 80.8 A54 54 0 0 0 129 80.8" fill="none" stroke="#0f6e56" stroke-width="1.8"/><path d="M124.1 84.2 L126.7 77.5 L131.3 84 Z" fill="#0f6e56"/><text x="160" y="65" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sens +</text><text x="160" y="250" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₁ = 6,0 N ; F₂ = 4,0 N ; F₃ = ?</text></svg>
:::

Sans frottement, la réaction R⃗ de l'axe n'apparaît pas dans la somme : sa droite d'action coupe l'axe, donc ℳ_Δ(R⃗) = 0. La somme des moments définit un **moment résultant** ; un système de forces orthogonales à l'axe équivaut à un couple de ce moment.

::: exemple Trouver l'intensité d'une force
Valeurs d'illustration (figure ci-dessus) : ‖F⃗₁‖ = 6,0 N à 10 cm de l'axe, ‖F⃗₂‖ = 4,0 N à 5,0 cm, F⃗₃ à 16 cm, sens + indiqué.
1. F⃗₁ et F⃗₂ tendent à tourner dans le sens + : +6,0 × 0,10 et +4,0 × 0,050.
2. F⃗₃ tend à tourner dans l'autre sens : −‖F⃗₃‖ × 0,16.
3. Équilibre : 0,60 + 0,20 − 0,16 × ‖F⃗₃‖ = 0.
4. ‖F⃗₃‖ = 0,80 / 0,16 = 5,0 N.
:::

Cette condition est **nécessaire** pour la non-rotation, mais **pas suffisante**. Un solide déjà en rotation, quand la somme devient nulle, garde une vitesse de rotation **constante** (principe d'inertie). Au repos, avec une somme nulle, il reste au repos. Ainsi, pour un moteur qui tourne régulièrement, le moment du **couple moteur** égale celui du **couple résistant** (frottements).

::: piege
**Erreur : déduire « il est immobile » de « la somme des moments est nulle ».** Au repos, c'est vrai, d'où la confusion. Mais une roue lancée qui tourne régulièrement vérifie aussi ∑ℳ_Δ = 0.
:::

::: verifie À toi : le déséquilibre
Sur un disque au repos, la somme des moments vaut +0,20 N·m. Reste-t-il au repos ?

---

Non : l'équilibre exige une somme nulle. Il se met à tourner dans le sens +.
:::

::: retenir
Équilibre ⇒ ∑ℳ_Δ = 0 (condition nécessaire, pas suffisante) ; la réaction de l'axe a un moment nul.
:::

## 🪢 La réaction de l'axe

Une tige est pendue par un bout à un clou. Un fil horizontal l'écarte de la verticale et la maintient.
Quelle force le clou exerce-t-il ?

::: methode
**Deux conditions à l'équilibre**
1. Faire le bilan des forces extérieures.
2. Écrire ∑ℳ_Δ = 0 par rapport à l'axe : R⃗ disparaît, on obtient une force inconnue.
3. Écrire ∑F⃗ = 0⃗ et projeter sur deux axes : on obtient R⃗.
:::

::: figure Tige inclinée : poids P⃗ en G, force F⃗ en B, réaction R⃗ en A ; les trois droites d'action se coupent au même point
<svg viewBox="0 0 340 335"><title>Tige écartée par une force horizontale : les trois forces</title><path d="M100 90 L100 305" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M100 90 L150 263.2" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 4"/><path d="M100 263.2 L150 263.2" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 4"/><path d="M150 90 L150 263.2" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 4"/><path d="M100 90 L150 90" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 4"/><path d="M150 263.2 L200 263.2" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="3 4"/><text x="162" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H</text><text x="86" y="267" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H′</text><path d="M100 90 L200 263.2" fill="none" stroke="#a16207" stroke-width="6"/><circle cx="100" cy="90" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="100" cy="90" r="2" fill="#0f172a"/><circle cx="150" cy="176.6" r="3.2" fill="#0f172a"/><circle cx="200" cy="263.2" r="3.2" fill="#0f172a"/><path d="M150 176.6 L150 244.6" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M150 251.6 L146.4 243.6 L153.6 243.6 Z" fill="#b91c1c"/><path d="M163 216.1 L170.1 216.1" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M174 216.1 L169.1 218.3 L169.1 213.9 Z" fill="#b91c1c"/><text x="168" y="228.6" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><path d="M200 263.2 L214.7 263.2" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M221.7 263.2 L213.7 266.8 L213.7 259.6 Z" fill="#1d4ed8"/><path d="M230.7 256.7 L237.7 256.7" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M241.7 256.7 L236.7 258.9 L236.7 254.5 Z" fill="#1d4ed8"/><text x="235.7" y="269.2" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M100 90 L80.3 21.7" fill="none" stroke="#0f6e56" stroke-width="2.2"/><path d="M78.3 15 L84 21.7 L77.1 23.7 Z" fill="#0f6e56"/><path d="M57.3 24.5 L64.4 24.5" fill="none" stroke="#0f6e56" stroke-width="1.2"/><path d="M68.3 24.5 L63.4 26.7 L63.4 22.3 Z" fill="#0f6e56"/><text x="62.3" y="37" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="114" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="204" y="283.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="164" y="174.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><path d="M100 140 A50 50 0 0 0 125 133.3" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="117" y="158" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α</text><text x="170" y="325" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α = 30° ; les trois forces sont à la même échelle</text></svg>
:::

::: exemple Tige homogène écartée de 30°
Tige AB de masse m = 2,5 kg, de longueur ℓ, mobile autour d'un clou horizontal en A ; F⃗ est horizontale en B ; α = 30° ; ‖g⃗‖ = 10 N·kg⁻¹ ; sens + trigonométrique.
1. P⃗ agit au milieu : son bras de levier est AH = 0,5 ℓ sin α. F⃗ agit en B : son bras est AH′ = ℓ cos α. ℳ_Δ(R⃗) = 0.
2. −‖P⃗‖ × 0,5 ℓ sin α + ‖F⃗‖ × ℓ cos α = 0, donc ‖F⃗‖ = 0,5 m ‖g⃗‖ tan α ≈ 7,2 N.
3. Repère (A, i⃗, j⃗), x vers la droite, y vers le haut : R_x = −‖F⃗‖ et R_y = m‖g⃗‖ = 25 N.
4. ‖R⃗‖ = √(7,2² + 25²) ≈ 26 N.
5. La réaction fait avec la verticale l'angle θ tel que tan θ = 7,2 / 25, soit θ ≈ 16°.
:::

::: piege
**Erreur : supposer que la réaction de l'axe équilibre seulement le poids.** Elle est verticale pour une tige pendue sans rien d'autre, d'où l'habitude. Dès qu'une force horizontale agit, R⃗ a aussi une composante horizontale.
:::

::: verifie À toi : la tige au repos vertical
Si le fil est détaché et la tige pend verticalement, que valent F⃗ et R⃗ ?

---

F⃗ = 0⃗ et R⃗ est verticale vers le haut, de valeur 25 N : elle équilibre P⃗.
:::

::: retenir
Les moments donnent la force cherchée ; ∑F⃗ = 0⃗ donne la réaction de l'axe.
:::

## 🏋️ Le levier

« Donnez-moi un point d'appui et je soulèverai le monde », disait Archimède.
Comment une petite force peut-elle en vaincre une grande ?

::: definition
**Levier** — Solide allongé mobile autour d'un axe fixe qui lui est perpendiculaire en un point appelé **point d'appui** O. La force que tu exerces est la **force motrice** F⃗ ; celle à vaincre est la **résistance** R⃗.
:::

::: figure Trois leviers, selon la place du point d'appui ; les forces et les longueurs sont à l'échelle
<svg viewBox="0 0 340 392"><title>Les trois types de leviers</title><path d="M60 45 L220 45" fill="none" stroke="#0f172a" stroke-width="5"/><path d="M100 48 L91 64 L109 64 Z" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><path d="M60 45 L60 98" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M60 105 L56.4 97 L63.6 97 Z" fill="#b91c1c"/><path d="M39 88.5 L46 88.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M50 88.5 L45 90.7 L45 86.3 Z" fill="#b91c1c"/><text x="44" y="101" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><path d="M220 45 L220 58" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M220 65 L216.4 57 L223.6 57 Z" fill="#1d4ed8"/><path d="M231 54.5 L238.1 54.5" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M242 54.5 L237.1 56.7 L237.1 52.3 Z" fill="#1d4ed8"/><text x="236" y="67" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="100" y="77" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="170" y="18" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">inter-appui : OB = 40 cm, OA = 120 cm</text><text x="60" y="37" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="220" y="37" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M60 165 L220 165" fill="none" stroke="#0f172a" stroke-width="5"/><path d="M60 168 L51 184 L69 184 Z" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><path d="M100 165 L100 218" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M100 225 L96.4 217 L103.6 217 Z" fill="#b91c1c"/><path d="M111 208.5 L118 208.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M122 208.5 L117 210.7 L117 206.3 Z" fill="#b91c1c"/><text x="116" y="221" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><path d="M220 165 L220 155.8" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M220 150 L223 156.8 L217 156.8 Z" fill="#1d4ed8"/><path d="M233 145.5 L240.1 145.5" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M244 145.5 L239.1 147.7 L239.1 143.3 Z" fill="#1d4ed8"/><text x="238" y="158" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="60" y="197" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="170" y="130" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">inter-résistant : OB = 40 cm, OA = 160 cm</text><text x="100" y="157" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="220" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M60 305 L210 305" fill="none" stroke="#0f172a" stroke-width="5"/><path d="M60 308 L51 324 L69 324 Z" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><path d="M110 305 L110 373" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M110 380 L106.4 372 L113.6 372 Z" fill="#1d4ed8"/><path d="M121 361.5 L128.1 361.5" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M132 361.5 L127 363.7 L127 359.3 Z" fill="#1d4ed8"/><text x="126" y="374" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M210 305 L210 287" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M210 280 L213.6 288 L206.4 288 Z" fill="#b91c1c"/><path d="M221 277.5 L228.1 277.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M232 277.5 L227.1 279.7 L227.1 275.3 Z" fill="#b91c1c"/><text x="226" y="290" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="60" y="338" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="170" y="250" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">inter-moteur : OA = 50 cm, OB = 150 cm</text><text x="110" y="297" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="210" y="322" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text></svg>
:::

Dans un mouvement très lent, le levier est à chaque instant en équilibre. Avec F⃗ et R⃗ perpendiculaires au levier : ‖F⃗‖ × OA = ‖R⃗‖ × OB, où A est le point d'application de F⃗ et B celui de R⃗.

| Type | Position | Conséquence |
| --- | --- | --- |
| inter-appui | O entre B et A | F < R si OA > OB, F > R si OA < OB |
| inter-résistant | B entre O et A | F < R toujours |
| inter-moteur | A entre O et B | F > R toujours, mais la charge se déplace plus que la main |

::: exemple Le pied-de-biche
Valeurs d'illustration : OB = 5,0 cm jusqu'au clou, OA = 40 cm jusqu'à la main, la résistance du clou vaut 400 N.
1. L'appui O est entre B et A : levier inter-appui.
2. ‖F⃗‖ = (OB / OA) × ‖R⃗‖ = (5,0 / 40) × 400.
3. ‖F⃗‖ = 50 N : huit fois moins que la résistance.
:::

Plus le rapport OB/OA est petit, plus la force motrice est faible. L'appui, lui, doit exercer sur le levier une réaction R⃗′ telle que F⃗ + R⃗ + R⃗′ = 0⃗ : trop mou, il s'écrase.

::: piege
**Erreur : croire que tout levier fait gagner de la force.** Les leviers les plus connus (pied-de-biche) le font, d'où l'idée. Dans un levier inter-moteur, comme une pédale où le pied appuie entre l'axe et la charge, la force motrice est **plus grande** que la résistance.
:::

::: verifie À toi : le casse-noix
La noix est entre la charnière et la main. Quel type de levier est-ce ?

---

Inter-résistant : la résistance est entre l'appui (charnière) et la force motrice.
:::

::: retenir
‖F⃗‖·OA = ‖R⃗‖·OB. Trois types : inter-appui, inter-résistant, inter-moteur.
:::

## 🛠️ La poulie simple et le treuil

Un maçon tire sur une corde qui passe sur une roue fixée en haut, puis utilise une manivelle.
Que gagne-t-il dans chaque cas ?

::: definition
**Poulie simple** — Disque à gorge mobile autour d'un axe perpendiculaire à son plan, fixé sur un support ou retenu par une chape.
**Treuil** — Cylindre de rayon r sur lequel s'enroule un câble, actionné par une manivelle de longueur L.
:::

Pour la poulie, en mouvement lent, F⃗ et P⃗ ont le même bras de levier, le rayon : **‖F⃗‖ = ‖P⃗‖**. Elle ne réduit pas la force, elle en change la **direction**.

::: figure Treuil : la charge tire à la distance r de l'axe, la main à la distance L
<svg viewBox="0 0 340 298"><title>Treuil à manivelle en équilibre</title><circle cx="190" cy="70" r="30" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><path d="M190 70 L40 70" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="190" cy="70" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="190" cy="70" r="2" fill="#0f172a"/><path d="M220 70 L220 128" fill="none" stroke="#a16207" stroke-width="2"/><rect x="202" y="128" width="36" height="28" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.4"/><path d="M220 142 L220 255" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M220 262 L216.4 254 L223.6 254 Z" fill="#b91c1c"/><path d="M233 237.5 L240.1 237.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M244 237.5 L239.1 239.7 L239.1 235.3 Z" fill="#b91c1c"/><text x="238" y="250" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><path d="M40 70 L40 87" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><path d="M40 94 L36.4 86 L43.6 86 Z" fill="#1d4ed8"/><path d="M19 81.5 L26.1 81.5" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M30 81.5 L25.1 83.7 L25.1 79.3 Z" fill="#1d4ed8"/><text x="24" y="94" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="115" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">L = 50 cm</text><path d="M190 70 L190 40" fill="none" stroke="#0f6e56" stroke-width="2"/><text x="228" y="40" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">r = 10 cm</text><text x="170" y="290" text-anchor="middle" font-size="11" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">‖P‖ = 300 N, ‖F‖ = 60 N</text></svg>
:::

Pour le treuil : ‖F⃗‖ × L = m‖g⃗‖ × r, d'où **‖F⃗‖ = m‖g⃗‖ × (r / L)**. Si L > r, la force motrice est plus petite que le poids de la charge. Exemples : grues, ascenseurs.

::: exemple Monter un seau de ciment
Valeurs d'illustration : m = 30 kg, ‖g⃗‖ = 10 N·kg⁻¹, r = 10 cm, L = 50 cm.
1. Poids : 30 × 10 = 300 N.
2. ‖F⃗‖ = 300 × 0,10 / 0,50 = 60 N.
3. On tire cinq fois moins fort qu'à bras nu.
:::

::: piege
**Erreur : inverser r et L.** Les deux longueurs sont côte à côte sur le schéma. Le résultat 300 × 50 / 10 = 1 500 N est aberrant : la machine doit soulager, donc c'est le petit rayon r qu'on met au numérateur.
:::

::: verifie À toi : la poulie
Avec une poulie simple, quelle force tient immobile une charge de 12 kg, avec ‖g⃗‖ = 10 N·kg⁻¹ ?

---

‖F⃗‖ = ‖P⃗‖ = 120 N.
:::

::: retenir
Poulie : ‖F⃗‖ = ‖P⃗‖. Treuil : ‖F⃗‖·L = m‖g⃗‖·r.
:::

## ⚗️ La balance Roberval et la double pesée

Une balance à deux plateaux égaux permet de comparer un objet à des masses marquées.
Peut-on peser juste avec une balance imparfaite ?

::: definition
**Balance Roberval** — Balance à bras égaux, plateaux au-dessus d'un **fléau** ; un **contre-fléau** forme avec lui un parallélogramme articulé qui garde les plateaux horizontaux. Les poids s'appliquent sur les couteaux G et D, l'axe est l'arête du couteau central C.
:::

::: figure Balance Roberval à l'équilibre, avec CG = CD
<svg viewBox="0 0 340 190"><title>La balance Roberval</title><path d="M80 90 L260 90" fill="none" stroke="#0f172a" stroke-width="5"/><path d="M80 140 L260 140" fill="none" stroke="#0f172a" stroke-width="3"/><path d="M80 50 L80 140" fill="none" stroke="#0f172a" stroke-width="3"/><path d="M35 50 L125 50" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="80" cy="90" r="3.2" fill="#0f172a"/><circle cx="80" cy="140" r="3.2" fill="#0f172a"/><path d="M260 50 L260 140" fill="none" stroke="#0f172a" stroke-width="3"/><path d="M215 50 L305 50" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="260" cy="90" r="3.2" fill="#0f172a"/><circle cx="260" cy="140" r="3.2" fill="#0f172a"/><path d="M170 90 L170 175" fill="none" stroke="#64748b" stroke-width="6"/><circle cx="170" cy="90" r="4" fill="#b91c1c"/><circle cx="170" cy="140" r="3.2" fill="#0f172a"/><path d="M120 175 L220 175" fill="none" stroke="#0f172a" stroke-width="4"/><rect x="58" y="20" width="44" height="28" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.4"/><text x="80" y="39" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><rect x="238" y="20" width="44" height="28" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><text x="260" y="39" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">m</text><text x="66" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="170" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="274" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><text x="125" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fléau</text><text x="221" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">contre-fléau</text></svg>
:::

**Simple pesée** : corps de masse M sur le plateau G, masses marquées m sur D. L'équilibre donne M‖g⃗‖ × CG = m‖g⃗‖ × CD. Si CD = CG, alors M = m. Mais l'égalité exacte des bras est impossible à obtenir en usine.

**Double pesée de Borda** : on garde une tare de masse M sur D, et on pèse deux fois **sur le même plateau G**.
1. Équilibre avec des masses marquées m₁ sur G.
2. On pose le corps de masse X sur G et on remplace une partie des masses : il reste m₂ sur G, et l'équilibre revient.

Le corps et m₂ équilibrent la même tare que m₁ : X = m₁ − m₂. Les longueurs des bras ne figurent plus dans le résultat.

::: exemple Une double pesée
Valeurs d'illustration : m₁ = 250 g avec la tare seule à droite, puis m₂ = 88 g avec l'objet à gauche.
1. (1) 250 ‖g⃗‖ × CG = M‖g⃗‖ × CD.
2. (2) (88 + X) ‖g⃗‖ × CG = M‖g⃗‖ × CD.
3. (2) − (1) : 88 + X − 250 = 0, soit X = 162 g.
:::

La double pesée corrige le **défaut de construction** (bras inégaux), mais pas une erreur sur la valeur des masses marquées, qui entre dans m₁ − m₂.

::: piege
**Erreur : croire qu'une balance à bras inégaux pèse toujours faux.** C'est vrai en simple pesée, d'où la généralisation. En double pesée, le même bras sert aux deux équilibres et le défaut disparaît.
:::

::: verifie À toi : des bras égaux
Sur une balance parfaite (CG = CD), un colis est équilibré par 340 g. Quelle est sa masse ?

---

M = m = 340 g.
:::

::: retenir
Simple pesée : M·CG = m·CD. Double pesée : X = m₁ − m₂, sans défaut de construction.
:::

> 🏆 Quête réussie : tu sais chiffrer l'effet de rotation d'une force, équilibrer un solide mobile autour d'un axe et expliquer le levier, la poulie, le treuil et la balance.
