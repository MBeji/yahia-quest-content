# 🛠 Dynamique de translation — relier les forces au mouvement

> 💡 «Un jeu vidéo qui simule une chute ou un freinage calcule, image après image, une somme de forces puis une accélération : c'est la loi de ce chapitre.»

Les chapitres précédents décrivaient le mouvement : position, vitesse, accélération, lois horaires. La **dynamique** cherche sa cause, les forces. Huit notions suffisent : la relation fondamentale de la dynamique, les repères galiléens, le centre d'inertie, la démarche de résolution, le plan incliné, les solides reliés par un fil, le solide pseudo-isolé et la mesure d'un frottement. Prérequis : projeter un vecteur avec sinus et cosinus, et les lois v = a t + v₀, x = ½ a t² + v₀ t + x₀, v² − v₀² = 2a (x − x₀).

## ⚖️ La relation fondamentale de la dynamique

Un drone de 1,5 kg décolle à la verticale : ses hélices le poussent vers le haut avec 18 N, la Terre l'attire vers le bas.
Comment trouver son accélération à partir de ces deux forces ?

::: definition
**Deuxième loi de Newton, ou relation fondamentale de la dynamique (RFD)** — Dans un repère galiléen (défini à la section suivante), un point matériel de masse m soumis à une force F⃗ (la somme des forces, s'il y en a plusieurs) a une accélération a⃗ telle que :

$$ F⃗ = m a⃗ $$

F en newtons (N), m en kilogrammes (kg), a en m·s⁻².
:::

a⃗ a la direction et le sens de F⃗, et sa valeur est proportionnelle à celle de F⃗ : elle vaut F/m.

::: figure Poussée F et poids P du drone, à la même échelle : F est plus longue que P, l'accélération a (échelle différente) est vers le haut
<svg viewBox="0 0 340 215"><title>Drone soumis à la poussée F de 18 N vers le haut et au poids P de 14,7 N vers le bas ; accélération vers le haut</title><rect x="122" y="105" width="56" height="20" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="108" y1="101" x2="136" y2="101" stroke="#0f172a" stroke-width="3"/><line x1="164" y1="101" x2="192" y2="101" stroke="#0f172a" stroke-width="3"/><line x1="150" y1="115" x2="150" y2="33" stroke="#0f6e56" stroke-width="2.4"/><polygon points="150,25 153.4,33 146.6,33" fill="#0f6e56"/><line x1="150" y1="115" x2="150" y2="180.5" stroke="#0f172a" stroke-width="2.4"/><polygon points="150,188.5 146.6,180.5 153.4,180.5" fill="#0f172a"/><circle cx="150" cy="115" r="4.5" fill="#0f172a"/><text x="160" y="37" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F = 18 N</text><text x="160" y="188.5" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P = 14,7 N</text><line x1="245" y1="140" x2="245" y2="104" stroke="#c2410c" stroke-width="2.4"/><polygon points="245,96 248.4,104 241.6,104" fill="#c2410c"/><text x="255" y="120" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a</text></svg>
:::

::: exemple Le décollage du drone

Données : m = 1,5 kg, poussée F = 18 N, g = 9,8 N/kg, air négligé autour du corps du drone.

1. Le poids vaut P = m g = 1,5 × 9,8 = 14,7 N, vertical vers le bas.
2. On oriente l'axe vers le haut : la somme des forces vaut F − P = 18 − 14,7 = 3,3 N.
3. On isole a = 3,3/1,5 = 2,2 m·s⁻², vers le haut.

:::

**Cas particulier, la chute libre** : la seule force est le poids P⃗ = m g⃗. La RFD donne m a⃗ = m g⃗, donc a⃗ = g⃗ pour toute masse. g s'exprime en N/kg (champ de pesanteur) ou en m·s⁻² (accélération de pesanteur).

::: piege
**Erreur : croire que a⃗ a toujours le sens de la vitesse.** Un drone qui monte en ralentissant a une vitesse vers le haut et une accélération vers le bas : c'est la somme des forces qui fixe a⃗, pas le mouvement.
:::

::: verifie À toi : poussée réduite
La poussée du même drone tombe à 12 N. Donne la valeur et le sens de son accélération.

---

Axe vers le haut : 12 − 14,7 = −2,7 N, donc a = −2,7/1,5 = −1,8 m·s⁻² : 1,8 m·s⁻² vers le bas.
:::

::: retenir
F⃗ = m a⃗ : a⃗ a le sens de la somme des forces ; en chute libre, a⃗ = g⃗.
:::

## 🌍 Les repères galiléens

Une tasse posée sur la tablette d'un train reste en place tant que le train roule droit à allure constante ; au freinage, elle glisse sans que rien ne la pousse.
Dans quels repères la RFD est-elle vraie ?

::: definition
**Repère galiléen** — Un repère en translation rectiligne et uniforme par rapport au repère de Copernic est galiléen. Le repère de Copernic, galiléen, a son origine au centre d'inertie du système solaire et ses axes dirigés vers des étoiles « fixes ».
:::

La RFD n'est rigoureusement valable que dans un repère galiléen. D'un repère galiléen à un autre, les vitesses d'un point diffèrent d'un vecteur constant, dont la dérivée est nulle : l'accélération du point est donc la même dans les deux.

::: figure Deux repères aux axes de directions fixes : Copernic et géocentrique
<svg viewBox="0 0 340 195"><title>Deux repères aux axes parallèles : celui de Copernic, centré près du Soleil, et le repère géocentrique, centré sur la Terre</title><path d="M 92 45 Q 219.6 37.9 270 112" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="75" cy="120" r="11" fill="#f59e0b" stroke="#0f172a" stroke-width="1.8"/><circle cx="240" cy="80" r="8" fill="#1d4ed8" stroke="#0f172a" stroke-width="1.8"/><line x1="75" y1="120" x2="123" y2="120" stroke="#0f172a" stroke-width="1.8"/><polygon points="130,120 123,123.4 123,116.6" fill="#0f172a"/><line x1="75" y1="120" x2="75" y2="72" stroke="#0f172a" stroke-width="1.8"/><polygon points="75,65 78.4,72 71.6,72" fill="#0f172a"/><line x1="75" y1="120" x2="47.9" y2="147.1" stroke="#0f172a" stroke-width="1.8"/><polygon points="43,152 45.5,144.6 50.4,149.5" fill="#0f172a"/><line x1="240" y1="80" x2="288" y2="80" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="295,80 288,83.4 288,76.6" fill="#1d4ed8"/><line x1="240" y1="80" x2="240" y2="32" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="240,25 243.4,32 236.6,32" fill="#1d4ed8"/><line x1="240" y1="80" x2="212.9" y2="107.1" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="208,112 210.5,104.6 215.4,109.5" fill="#1d4ed8"/><text x="75" y="172" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Copernic : origine au centre</text><text x="75" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">du système solaire</text><text x="252" y="135" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">géocentrique : origine</text><text x="252" y="149" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">au centre de la Terre</text><text x="172" y="28" text-anchor="middle" font-size="10" font-weight="600" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">trajectoire de la Terre</text></svg>
:::

| Repère       | Origine et axes                                          | On l'utilise pour                  |
| ------------ | -------------------------------------------------------- | ---------------------------------- |
| de Copernic  | centre du système solaire, axes vers des étoiles         | les planètes                       |
| géocentrique | centre de la Terre, mêmes directions d'axes que Copernic | la Lune, les satellites            |
| terrestre    | lié au sol                                               | les mouvements à la surface        |

Le géocentrique se comporte pratiquement comme un repère galiléen sur une durée assez courte ; le terrestre l'est avec une bonne approximation pour les expériences usuelles.

::: exemple La tasse dans le train

1. Train à vitesse constante en ligne droite : son repère est en translation rectiligne uniforme par rapport au sol ; la RFD y reste vérifiée.
2. La tasse y est au repos : le poids et la réaction de la tablette se compensent.
3. Au freinage, la tasse accélère dans le repère du train sans qu'une force s'ajoute : ce repère n'est plus galiléen.

:::

::: piege
**Erreur : croire qu'un repère galiléen doit être immobile.** Un repère qui avance en ligne droite à vitesse constante convient aussi ; un repère qui accélère, freine ou tourne ne convient pas.
:::

::: verifie À toi : l'ascenseur
Le repère lié à un ascenseur qui monte à vitesse constante peut-il être considéré comme galiléen ?

---

Oui : il est en translation rectiligne uniforme par rapport au repère terrestre.
:::

::: retenir
Galiléen : translation rectiligne uniforme par rapport à Copernic ; on choisit Copernic, géocentrique ou terrestre selon le mouvement étudié.
:::

## 🎯 Le centre d'inertie et son théorème

On lance en l'air une tige portant deux boules inégales : elle tournoie, et pourtant un de ses points suit une courbe très simple.
Quel est ce point, et quelle loi suit-il ?

::: definition
**Système et centre d'inertie** — Un système matériel est un ensemble de points matériels, déformable ou non. Son centre d'inertie G (ou centre de masse) est le barycentre des centres Gᵢ de ses parties, affectés de leurs masses mᵢ :

$$ OG⃗ = Σ mᵢ OGᵢ⃗ / Σ mᵢ $$
:::

En dérivant : v⃗_G = Σ mᵢ v⃗ᵢ / Σ mᵢ et a⃗_G = Σ mᵢ a⃗ᵢ / Σ mᵢ. Pour deux parties, m₁ GG₁⃗ + m₂ GG₂⃗ = 0⃗. Un corps homogène a son centre d'inertie en son centre géométrique.

::: figure G est plus près de la boule la plus lourde
<svg viewBox="0 0 340 160"><title>Deux boules reliées par une tige : le centre d'inertie G est aux deux tiers de G1G2 à partir de la boule légère</title><line x1="60" y1="80" x2="270" y2="80" stroke="#0f172a" stroke-width="4"/><circle cx="60" cy="80" r="14" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="270" cy="80" r="20" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="80" r="3" fill="#0f172a"/><circle cx="270" cy="80" r="3" fill="#0f172a"/><circle cx="200" cy="80" r="5" fill="#c2410c"/><text x="60" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200 g</text><text x="270" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400 g</text><text x="60" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G1</text><text x="270" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G2</text><text x="200" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G</text><line x1="60" y1="128" x2="200" y2="128" stroke="#1d4ed8" stroke-width="1.6"/><line x1="60" y1="122" x2="60" y2="134" stroke="#1d4ed8" stroke-width="1.6"/><line x1="200" y1="122" x2="200" y2="134" stroke="#1d4ed8" stroke-width="1.6"/><text x="130" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">G1G = 40 cm</text><line x1="200" y1="128" x2="270" y2="128" stroke="#94a3b8" stroke-width="1.6"/><line x1="270" y1="122" x2="270" y2="134" stroke="#94a3b8" stroke-width="1.6"/><text x="235" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20 cm</text></svg>
:::

::: propriete
**Théorème du centre d'inertie** — Dans un repère galiléen, la somme des forces **extérieures** à un système (exercées par des corps qui n'en font pas partie) vaut sa masse totale M multipliée par l'accélération de G :

$$ ΣF⃗_ext = M a⃗_G $$

Si le solide est en translation, tous ses points ont la même vitesse et la même accélération, celles de G.
:::

::: exemple Placer G, puis prévoir son mouvement

Boules de masses m₁ = 200 g et m₂ = 400 g, avec G₁G₂ = 60 cm (tige de masse négligeable).

1. G est sur le segment G₁G₂ et vérifie m₁ G₁G = m₂ GG₂.
2. Avec l'origine en G₁ : G₁G = m₂ × G₁G₂/(m₁ + m₂) = 400 × 60/600 = 40 cm.
3. Il reste 20 cm jusqu'à G₂ : G est du côté lourd.
4. On lance l'ensemble, air négligé. Système : les deux boules et la tige. Seule force extérieure : le poids M g⃗ ; les forces entre la tige et les boules sont intérieures, elles ne comptent pas.
5. M a⃗_G = M g⃗, donc a⃗_G = g⃗ : G se déplace comme un point en chute libre, même si la tige tournoie.

:::

::: piege
**Erreur : placer G au milieu de G₁G₂.** Ce n'est vrai que si les deux masses sont égales.
:::

::: verifie À toi : deux palets
Deux palets de 0,10 kg et 0,30 kg filent dans le même sens à 2,0 m·s⁻¹ et 6,0 m·s⁻¹. Quelle est la vitesse de G ?

---

v_G = (0,10 × 2,0 + 0,30 × 6,0)/0,40 = 5,0 m·s⁻¹, plus proche de celle du palet lourd.
:::

::: retenir
G est le barycentre des masses, et ΣF⃗_ext = M a⃗_G ; les forces intérieures ne comptent pas.
:::

## 🧩 La démarche de résolution

Tu tires une valise à roulettes par sa poignée inclinée : la traction ne suit pas la direction du déplacement.
Comment ne rien oublier et projeter juste ?

La réaction R⃗ d'un support a deux composantes : la **normale** R⃗_n, perpendiculaire au support, et la **tangentielle**, le frottement f⃗, opposé à la vitesse quand le solide glisse. Certains énoncés donnent leur rapport, par exemple f = 0,2 R_n.

::: figure Les forces sur la valise (les forces verticales et les autres ne sont pas à la même échelle)
<svg viewBox="0 0 340 225"><title>Forces sur la valise : poids P, réaction normale Rn, frottement f et traction F inclinée de 40 degrés</title><line x1="30" y1="215" x2="310" y2="215" stroke="#94a3b8" stroke-width="1.2"/><line x1="211.3" y1="63.6" x2="211.3" y2="115" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="150" y1="115" x2="211.3" y2="115" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="150" y1="115" x2="150" y2="195" stroke="#0f172a" stroke-width="2.4"/><polygon points="150,203 146.6,195 153.4,195" fill="#0f172a"/><line x1="150" y1="115" x2="150" y2="51" stroke="#0f6e56" stroke-width="2.4"/><polygon points="150,43 153.4,51 146.6,51" fill="#0f6e56"/><line x1="150" y1="115" x2="126" y2="115" stroke="#c2410c" stroke-width="2.4"/><polygon points="118,115 126,111.6 126,118.4" fill="#c2410c"/><line x1="150" y1="115" x2="205.2" y2="68.7" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="211.3,63.6 207.3,71.3 203,66.1" fill="#1d4ed8"/><path d="M 178 115 A 28 28 0 0 0 171.4 97" fill="none" stroke="#0f172a" stroke-width="1.4"/><circle cx="150" cy="115" r="4.5" fill="#0f172a"/><text x="188" y="107" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40°</text><text x="160" y="203" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="142" y="53" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Rn</text><text x="110" y="119" text-anchor="end" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><text x="219.3" y="63.6" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><line x1="245" y1="175" x2="292" y2="175" stroke="#0f172a" stroke-width="2.4"/><polygon points="300,175 292,178.4 292,171.6" fill="#0f172a"/><text x="272" y="167" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">mouvement</text></svg>
:::

::: exemple La valise

Données : m = 18 kg, F = 50 N à 40° au-dessus de l'horizontale, f = 20 N, g = 9,8 N/kg ; cos 40° = 0,766 ; sin 40° = 0,643.

1. Repère terrestre ; système : la valise ; axe x vers l'avant, axe y vers le haut.
2. Forces : P⃗, R⃗_n, f⃗, F⃗.
3. Sur x : F cos 40° − f = m a, donc a = (38,3 − 20)/18 ≈ 1,0 m·s⁻².
4. Sur y, sans mouvement vertical : R_n + F sin 40° − m g = 0, donc R_n = 176,4 − 32,2 ≈ 144 N.

:::

Une force inclinée **vers le haut** soulage le support (R_n = m g − F sin α) ; inclinée **vers le bas**, elle le charge davantage (R_n = m g + F sin α), ici sur un support horizontal.

::: piege
**Erreur : écrire R_n = m g sans regarder.** La valise appuie avec 144 N et non 176 N, car la poignée la soulève en partie.
:::

::: methode Résoudre un problème de dynamique

1. Choisir le repère d'étude et préciser le système.
2. Faire le schéma et représenter toutes les forces extérieures.
3. Écrire ΣF⃗_ext = m a⃗_G.
4. Projeter sur des axes annoncés, l'un selon le mouvement.
5. Résoudre et vérifier l'unité.

:::

::: verifie À toi : poignée horizontale
La même valise est tirée par F = 50 N horizontale, avec le même frottement. Trouve a et R_n.

---

a = (50 − 20)/18 ≈ 1,7 m·s⁻² ; R_n = m g ≈ 176 N.
:::

::: retenir
Système, forces, RFD, projection ; R_n se calcule, elle ne se devine pas.
:::

## 🛝 Le plan incliné, lisse ou rugueux

Une caisse lâchée sur une rampe de chargement accélère, mais moins vite que si elle tombait.
De quoi dépend son accélération ?

::: figure Solide qui descend : axe i le long de la pente vers le bas, axe j perpendiculaire au plan (le frottement est dessiné agrandi)
<svg viewBox="0 0 340 230"><title>Solide sur un plan incliné de 30 degrés : poids P vertical, réaction normale Rn, frottement f vers le haut de la pente</title><polygon points="40,50 273.8,185 40,185" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><text x="231.8" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30°</text><polygon points="120.5,96.5 158.6,118.5 176.6,87.3 138.5,65.3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="148.6" y1="91.9" x2="148.6" y2="172.1" stroke="#0f172a" stroke-width="2.4"/><polygon points="148.6,180.1 145.2,172.1 152,172.1" fill="#0f172a"/><line x1="148.6" y1="91.9" x2="182.8" y2="32.6" stroke="#0f6e56" stroke-width="2.4"/><polygon points="186.8,25.7 185.8,34.3 179.9,30.9" fill="#0f6e56"/><line x1="148.6" y1="91.9" x2="126.3" y2="79" stroke="#c2410c" stroke-width="2.4"/><polygon points="119.4,75 128,76.1 124.6,82" fill="#c2410c"/><circle cx="148.6" cy="91.9" r="4" fill="#0f172a"/><text x="158.6" y="180.1" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="196.8" y="29.7" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Rn</text><text x="113.1" y="74.9" text-anchor="end" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text><line x1="250" y1="60" x2="278.6" y2="76.5" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="284.6,80 276.9,79.4 280.3,73.6" fill="#1d4ed8"/><line x1="250" y1="60" x2="266.5" y2="31.4" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="270,25.4 269.4,33.1 263.6,29.7" fill="#1d4ed8"/><text x="294.6" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="280" y="25.4" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text></svg>
:::

Sur i⃗, le poids a pour composante m g sin α ; sur j⃗, −m g cos α. La perpendiculaire donne R_n = m g cos α quand seuls le poids et la réaction ont une composante sur j⃗.

::: exemple La caisse sur la rampe

Données : m = 3,0 kg, α = 30°, f = 4,5 N, g = 9,8 N/kg.

1. Forces : P⃗, R⃗_n, f⃗ (vers le haut de la pente puisque la caisse descend).
2. Sur i⃗ : m g sin 30° − f = m a, donc a = 4,9 − 1,5 = 3,4 m·s⁻².
3. Sur j⃗ : R_n = 3,0 × 9,8 × cos 30° ≈ 25 N.
4. a est constante : le mouvement est rectiligne uniformément varié.

:::

::: piege
**Erreur : échanger sinus et cosinus.** Teste α = 0° : rien ne doit entraîner le solide le long du plan, donc la composante motrice contient sin α.
:::

::: propriete
**Accélération d'un solide qui descend** — Plan parfaitement lisse : a = g sin α. Plan rugueux, avec un frottement f supposé constant :

$$ a = g sin α − f/m $$

Parti du repos, le solide ne peut glisser que si f < m g sin α ; sinon il reste immobile et le frottement compense m g sin α. Lancé vers le **haut** de la pente, il a f⃗ dirigé vers le bas : la valeur de sa décélération est g sin α + f/m.
:::

::: verifie À toi : pente douce
m = 1,0 kg, α = 15° (sin 15° = 0,259), f = 1,0 N, g = 9,8 N/kg, départ du repos. Y a-t-il glissement ? Avec quelle accélération ?

---

m g sin α ≈ 2,5 N dépasse f : oui, et a = 2,54 − 1,0 ≈ 1,5 m·s⁻².
:::

::: retenir
Lisse : a = g sin α. Rugueux : a = g sin α − f/m à la descente, et R_n = m g cos α.
:::

## 🪢 Deux solides reliés par un fil

Un chariot posé sur une table est entraîné par un solide suspendu à un fil passant sur une poulie.
Comment traiter deux mouvements à la fois ?

::: definition
**Fil et poulie idéaux** — Un fil **inextensible** impose aux deux solides la même valeur de l'accélération. Si le fil et la poulie ont des masses négligeables (et la poulie tourne sans frottement), la **tension** a la même valeur aux deux extrémités : T = T₁.
:::

::: figure Forces utiles sur la direction du mouvement : T sur S, T1 et P1 sur S1
<svg viewBox="0 0 340 215"><title>Solide sur une table relié par un fil passant sur une poulie à un solide suspendu</title><line x1="20" y1="100" x2="235" y2="100" stroke="#0f172a" stroke-width="2.5"/><line x1="222" y1="100" x2="222" y2="205" stroke="#94a3b8" stroke-width="2"/><rect x="70" y="64" width="70" height="36" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="140" y1="82" x2="240" y2="82" stroke="#0f172a" stroke-width="1.6"/><circle cx="240" cy="94" r="12" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="240" cy="94" r="2.5" fill="#0f172a"/><line x1="229" y1="97" x2="240" y2="94" stroke="#0f172a" stroke-width="2"/><line x1="252" y1="94" x2="252" y2="140" stroke="#0f172a" stroke-width="1.6"/><rect x="236" y="140" width="32" height="32" rx="3" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><text x="105" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S (1,2 kg)</text><text x="276" y="162" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S1 (0,30 kg)</text><line x1="140" y1="82" x2="172" y2="82" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="180,82 172,85.4 172,78.6" fill="#1d4ed8"/><text x="166" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><line x1="252" y1="140" x2="252" y2="108" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="252,100 255.4,108 248.6,108" fill="#1d4ed8"/><text x="262" y="116" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T1</text><line x1="252" y1="156" x2="252" y2="198" stroke="#0f172a" stroke-width="2.4"/><polygon points="252,206 248.6,198 255.4,198" fill="#0f172a"/><text x="262" y="204" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P1</text><circle cx="252" cy="156" r="3.5" fill="#0f172a"/></svg>
:::

::: exemple Table sans frottement

Données : S de masse m = 1,2 kg, S1 de masse m₁ = 0,30 kg, g = 9,8 N/kg.

1. On étudie S seul, axe dans le sens de son mouvement : T = m a (le poids et la réaction se compensent).
2. On étudie S1 seul, axe vers le bas : m₁ g − T = m₁ a.
3. On ajoute les deux équations : m₁ g = (m + m₁) a, donc a = 0,30 × 9,8/1,5 ≈ 2,0 m·s⁻².
4. T = 1,2 × 1,96 ≈ 2,4 N, moins que le poids de S1 (2,9 N).

:::

Avec un frottement f sur S, la première équation devient T − f = m a.

::: piege
**Erreur : écrire T = m₁ g.** Cette égalité n'est vraie que si S1 n'accélère pas ; ici il accélère vers le bas, donc T < m₁ g.
:::

::: verifie À toi : autres masses
m = 0,90 kg sur la table lisse, m₁ = 0,10 kg suspendue, g = 9,8 N/kg. Calcule a puis T.

---

a = 0,98/1,0 = 0,98 m·s⁻² ; T = 0,90 × 0,98 ≈ 0,88 N.
:::

::: retenir
Un système par solide, un axe dans le sens du mouvement de chacun, même a et même T, puis on ajoute les équations.
:::

## 🧊 Solide isolé ou pseudo-isolé

Un parachutiste descend depuis un moment à vitesse constante, malgré son poids.
Que dit la RFD quand la vitesse ne change plus ?

::: definition
**Isolé, pseudo-isolé** — Un système **isolé** n'est soumis à aucune force extérieure. Un système **pseudo-isolé** est soumis à des forces extérieures dont la somme est nulle.
:::

::: figure Deux forces opposées de même valeur
<svg viewBox="0 0 340 215"><title>Parachutiste à vitesse constante : la résistance de l'air R compense le poids P</title><path d="M 110 55 Q 170 0 230 55 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><line x1="110" y1="55" x2="170" y2="120" stroke="#94a3b8" stroke-width="1.4"/><line x1="230" y1="55" x2="170" y2="120" stroke="#94a3b8" stroke-width="1.4"/><line x1="170" y1="120" x2="170" y2="53" stroke="#0f6e56" stroke-width="2.4"/><polygon points="170,45 173.4,53 166.6,53" fill="#0f6e56"/><line x1="170" y1="120" x2="170" y2="187" stroke="#0f172a" stroke-width="2.4"/><polygon points="170,195 166.6,187 173.4,187" fill="#0f172a"/><circle cx="170" cy="120" r="6" fill="#0f172a"/><text x="180" y="66" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="180" y="192" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><line x1="262" y1="90" x2="262" y2="132" stroke="#c2410c" stroke-width="2.4"/><polygon points="262,140 258.6,132 265.4,132" fill="#c2410c"/><text x="276" y="118" text-anchor="start" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v constante</text></svg>
:::

::: exemple La résistance de l'air

Parachutiste et équipement : 80 kg, descente verticale à vitesse constante, g = 9,8 N/kg.

1. v⃗ est constant, donc a⃗_G = 0⃗ : le système est pseudo-isolé.
2. P⃗ + R⃗ = 0⃗, où R⃗ est la résistance de l'air.
3. R = m g = 80 × 9,8 = 784 N, vers le haut.

:::

::: piege
**Erreur : croire qu'une valeur de vitesse constante suffit.** Sur un rond-point parcouru à allure constante, v⃗ change de direction : a⃗ n'est pas nulle et la somme des forces non plus.
:::

::: propriete
**Principe d'inertie** — Dans un repère galiléen, si à tout instant la somme des forces est nulle, le centre d'inertie est immobile ou en mouvement rectiligne uniforme. Réciproquement, un tel mouvement de G signifie que la somme des forces extérieures est nulle.
:::

::: verifie À toi : le palet
Un palet glisse en ligne droite à 1,2 m·s⁻¹ sur une table à coussin d'air horizontale, sans frottement. Que vaut la somme des forces ?

---

Le mouvement est rectiligne uniforme : la somme est nulle (poids et réaction opposés), le palet est pseudo-isolé.
:::

::: retenir
ΣF⃗_ext = 0⃗ : G reste au repos ou en mouvement rectiligne uniforme.
:::

## 📈 Mesurer une accélération et un frottement

Au laboratoire, deux capteurs reliés à un chronomètre donnent la date à laquelle un chariot, lâché sans vitesse initiale, atteint chaque position.
Comment en tirer la force de frottement ?

Parti de l'origine sans vitesse, avec a constante : x = ½ a t². Le graphe de x en fonction de t² est alors une droite passant par l'origine, de pente k = a/2.

::: figure Mesures sur un banc incliné de 10°
<svg viewBox="0 0 340 210"><title>x en fonction de t² : cinq points alignés sur une droite passant par l'origine</title><line x1="55" y1="170" x2="311" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="318,170 311,173.4 311,166.6" fill="#0f172a"/><line x1="55" y1="170" x2="55" y2="25" stroke="#0f172a" stroke-width="1.6"/><polygon points="55,18 58.4,25 51.6,25" fill="#0f172a"/><text x="316" y="202" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t² (s²)</text><text x="61" y="14" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (m)</text><line x1="55" y1="170" x2="55" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="55" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="103" y1="170" x2="103" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="103" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,20</text><line x1="151" y1="170" x2="151" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="151" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,40</text><line x1="199" y1="170" x2="199" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="199" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,60</text><line x1="247" y1="170" x2="247" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="247" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,80</text><line x1="295" y1="170" x2="295" y2="175" stroke="#0f172a" stroke-width="1.4"/><text x="295" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,0</text><line x1="50" y1="142" x2="55" y2="142" stroke="#0f172a" stroke-width="1.4"/><text x="46" y="146" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,14</text><line x1="50" y1="114" x2="55" y2="114" stroke="#0f172a" stroke-width="1.4"/><text x="46" y="118" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,28</text><line x1="50" y1="86" x2="55" y2="86" stroke="#0f172a" stroke-width="1.4"/><text x="46" y="90" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,42</text><line x1="50" y1="58" x2="55" y2="58" stroke="#0f172a" stroke-width="1.4"/><text x="46" y="62" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,56</text><line x1="50" y1="30" x2="55" y2="30" stroke="#0f172a" stroke-width="1.4"/><text x="46" y="34" text-anchor="end" font-size="10" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,70</text><line x1="55" y1="170" x2="295" y2="30" stroke="#0f6e56" stroke-width="2.2"/><circle cx="103" cy="142" r="3.8" fill="#1d4ed8"/><circle cx="151" cy="114" r="3.8" fill="#1d4ed8"/><circle cx="199" cy="86" r="3.8" fill="#1d4ed8"/><circle cx="247" cy="58" r="3.8" fill="#1d4ed8"/><circle cx="295" cy="30" r="3.8" fill="#1d4ed8"/></svg>
:::

::: exemple Exploiter la droite

Données : m = 0,50 kg, α = 10° (sin 10° = 0,174), g = 9,8 N/kg.

1. La droite passe par l'origine et par (1,0 s² ; 0,70 m) : k = 0,70 m·s⁻².
2. a = 2k = 1,4 m·s⁻².
3. g sin α ≈ 1,7 m·s⁻² est plus grand que a : il y a un frottement.
4. Sur l'axe de la pente, m g sin α − f = m a, donc f = 0,50 × (1,71 − 1,4) ≈ 0,15 N.

:::

::: piege
**Erreur : prendre la pente pour l'accélération.** Ici a vaut le double de la pente : 1,4 et non 0,70 m·s⁻².
:::

::: methode Trouver f sur un banc incliné

1. Calculer t² pour chaque position et tracer x = f(t²).
2. Lire la pente k de la droite, puis a = 2k.
3. Comparer à g sin α, l'accélération sans frottement.
4. Calculer f = m (g sin α − a).

:::

::: verifie À toi : un essai sur banc horizontal
Lancé sur un banc horizontal, un chariot de 0,40 kg a une décélération mesurée de 0,30 m·s⁻². Que vaut f ?

---

Sur l'axe du mouvement, seul f agit : f = m × 0,30 = 0,12 N.
:::

::: retenir
x = f(t²), pente a/2 ; puis f = m (g sin α − a).
:::
