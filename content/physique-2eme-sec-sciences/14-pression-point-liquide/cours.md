# 🌊 Pression en un point d'un liquide — ce que l'eau fait aux parois

> 💡 «Un bathyscaphe descend sous la mer avec une coque et des hublots étonnamment épais. Jusqu'à quelle profondeur tiendront-ils ?»

Tu connais déjà la pression exercée par un solide sur son support : p = F/s, en **pascal** (1 Pa = 1 N·m⁻²). Ici, c'est un **liquide au repos** qui appuie. Huit notions : les forces pressantes, la pression en un point, ce dont elle dépend, le principe fondamental de l'hydrostatique, la surface libre, les vases communicants, le théorème de Pascal et la presse hydraulique.

## 💧 Les forces pressantes

Tu remplis un ballon de baudruche avec de l'eau : sa paroi se gonfle de tous les côtés.
Tu y perces de petits trous. Dans quelle direction l'eau jaillit-elle ?

::: propriete
**Forces pressantes** — Un liquide au repos exerce sur toute surface en contact avec lui des forces pressantes **normales** (perpendiculaires) à la surface en chaque point, et orientées **du liquide vers l'extérieur**.
:::

::: figure Chaque flèche est perpendiculaire à la paroi qu'elle touche et sort du liquide : vers le bas au fond, vers le côté sur les parois
<svg viewBox="0 0 360 240"><title>Forces pressantes sur les parois</title><path d="M70 60 L70 190 L220 190 L280 60 Z" fill="#d1e7e0" stroke="none" stroke-width="0"/><path d="M70 30 L70 190 L220 190 L293.8 30" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M70 60 L280 60" fill="none" stroke="#1d4ed8" stroke-width="1.6"/><path d="M70 100 L53 100" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M44 100 L53 95.7 L53 104.3 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M70 150 L41 150" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M32 150 L41 145.7 L41 154.3 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M110 190 L110 227" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M110 236 L105.7 227 L114.3 227 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M180 190 L180 227" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M180 236 L175.7 227 L184.3 227 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M238 151 L264.3 163.2" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M272.5 166.9 L262.5 167.1 L266.1 159.2 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M262 99 L277.4 106.1" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M285.6 109.9 L275.6 110 L279.2 102.2 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="150" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">surface libre</text><text x="150" y="130" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">liquide au repos</text></svg>
:::

Sur la figure, la paroi de droite est inclinée : la force y est inclinée elle aussi, puisqu'elle reste perpendiculaire à cette paroi. Les flèches s'allongent vers le bas : la troisième notion dira pourquoi.

::: exemple Le ballon percé, puis le disque
1. Ballon intact : la paroi se déforme dans toutes les directions, donc l'eau pousse partout sur elle.
2. Trous fins percés dans le flanc, le fond, en haut : de chaque trou l'eau part **perpendiculairement** à la paroi.
3. Même résultat avec une bouteille en plastique, qui ne se déforme pas : la paroi percée subissait bien une force pressante.
4. Un disque de verre tenu par une ficelle contre la base d'un long tube est enfoncé dans l'eau, puis on lâche la ficelle : le disque **reste collé**, car l'eau le pousse vers l'intérieur du tube, c'est-à-dire du liquide vers l'extérieur du liquide.
:::

::: piege
**Erreur : dessiner toutes les forces vers le bas.** « L'eau pèse, donc elle appuie vers le bas. » La tentation vient du poids. Un liquide appuie aussi de côté et même vers le haut : la direction est toujours **celle de la normale à la paroi**, et le sens sort du liquide.
:::

::: verifie À toi : le couvercle
Une boîte fermée est remplie d'eau à ras bord, le liquide touche le couvercle horizontal. Direction et sens de la force pressante sur le couvercle ?

---

Verticale (normale au couvercle), vers le haut : du liquide vers l'extérieur. Si le couvercle est mal fixé, il peut se soulever.
:::

::: retenir
Un liquide au repos pousse chaque surface perpendiculairement à elle, du liquide vers l'extérieur.
:::

## 🎯 La pression en un point

La force pressante sur une petite membrane dépend-elle de la façon dont on la tourne dans le liquide ?

Pour le savoir, on emploie une **capsule manométrique** : une petite boîte fermée par une membrane de caoutchouc mince et tendue, reliée par un tube à un **manomètre**, un tube en U contenant un liquide coloré. Une force sur la membrane fait apparaître une **dénivellation** d entre les deux branches.

::: figure La force sur la membrane pousse l'air du tube : les deux niveaux du manomètre se décalent d'une hauteur d
<svg viewBox="0 0 340 245"><title>Capsule manométrique reliée à un tube en U</title><rect x="30" y="110" width="60" height="22" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><path d="M30 110 L90 110" fill="none" stroke="#0f6e56" stroke-width="3.2"/><path d="M60 132 L60 205 L170 205 L170 90" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M185 100 L185 180 A23 23 0 0 0 231 180 L231 100 L231 40" fill="none" stroke="#0f6e56" stroke-width="0"/><path d="M185 110 L185 180 A23 23 0 0 0 231 180 L231 80" fill="none" stroke="#60a5fa" stroke-width="10"/><path d="M178 40 L178 180 A30 30 0 0 0 238 180 L238 40" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M192 40 L192 180 A16 16 0 0 0 224 180 L224 40" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M170 90 L170 30 L185 30 L185 40" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M176 40 L194 40" fill="none" stroke="#0f172a" stroke-width="4"/><path d="M150 110 L262 110" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><path d="M196 80 L262 80" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><path d="M255 95 L255 103" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M255 110 L251.6 103 L258.4 103 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M255 95 L255 87" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M255 80 L258.4 87 L251.6 87 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><text x="270" y="99" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d</text><path d="M60 60 L60 99" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M60 108 L55.7 99 L64.3 99 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="76" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M71 53 L78 53" fill="none" stroke="#b91c1c" stroke-width="1.3"/><path d="M83 53 L78 55.4 L78 50.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="96" y="124" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">membrane</text><text x="60" y="225" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">capsule</text><text x="208" y="232" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">manomètre</text></svg>
:::

La dénivellation suit la **pression** sur la membrane : à force égale, une pièce plus petite donne une dénivellation plus grande. La capsule est donc un capteur de pression, et le manomètre peut être étalonné.

::: definition
**Pression hydrostatique** — En un point M d'un liquide au repos existe une pression p, **la même dans toutes les directions**. La force pressante sur un petit élément de surface s placé en M est normale à s, et sa valeur est **‖F⃗‖ = p·s** (‖F⃗‖ en N, p en Pa, s en m²).
:::

La capsule donne une pression **moyenne** autour de son centre : un diamètre plus petit est plus précis mais moins sensible.

::: exemple Un petit hublot d'aquarium (valeurs d'illustration)
La pression au centre d'un élément de paroi de 5,0 cm² vaut 1,2·10⁵ Pa.
1. Convertir : 5,0 cm² = 5,0·10⁻⁴ m², car 1 cm² = 10⁻⁴ m².
2. Appliquer : ‖F⃗‖ = p·s = 1,2·10⁵ × 5,0·10⁻⁴ = 60 N.
3. Ordre de grandeur : environ le poids d'une masse de 6 kg, sur la surface d'un timbre ou presque.
:::

::: piege
**Erreur : garder les cm².** « ‖F⃗‖ = 1,2·10⁵ × 5 = 600 000 N » : le résultat est dix mille fois trop grand. La relation demande des **m²** quand p est en Pa.
:::

::: verifie À toi : capsule retournée
Le centre de la capsule reste au même point, la membrane passe de « vers le haut » à « sur le côté ». La dénivellation change-t-elle ?

---

Non : la pression en un point est la même dans toutes les directions ; seule la direction de la force pressante change.
:::

::: retenir
En un point, une seule pression, quelle que soit l'orientation ; sur un élément de surface, ‖F⃗‖ = p·s.
:::

## 📏 Profondeur et masse volumique

On enfonce la capsule de plus en plus bas, puis on la plonge dans de l'eau salée. Que fait la dénivellation ?

::: figure La même capsule dans la même eau : plus bas, la dénivellation est plus grande (valeurs d'illustration)
<svg viewBox="0 0 340 235"><title>La même capsule à deux profondeurs</title><rect x="60" y="50" width="220" height="170" fill="#d1e7e0"/><path d="M60 25 L60 220 L280 220 L280 25" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M60 50 L280 50" fill="none" stroke="#1d4ed8" stroke-width="1.6"/><path d="M115 25 L115 93" fill="none" stroke="#0f172a" stroke-width="1.4"/><rect x="101" y="93" width="28" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><circle cx="115" cy="100" r="3" fill="#0f6e56"/><path d="M141 75 L141 93" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M141 100 L137.6 93 L144.4 93 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M141 75 L141 57" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M141 50 L144.4 57 L137.6 57 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><text x="93" y="104" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M₁</text><path d="M215 25 L215 163" fill="none" stroke="#0f172a" stroke-width="1.4"/><rect x="201" y="163" width="28" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6"/><circle cx="215" cy="170" r="3" fill="#0f6e56"/><path d="M241 110 L241 163" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M241 170 L237.6 163 L244.4 163 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M241 110 L241 57" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M241 50 L244.4 57 L237.6 57 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><text x="193" y="174" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M₂</text><text x="148" y="80" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">h₁</text><text x="248" y="115" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">h₂</text><text x="115" y="135" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d₁ = 2 cm</text><text x="215" y="205" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d₂ = 5 cm</text></svg>
:::

::: propriete
**Résultats expérimentaux** — Dans un liquide homogène et au repos : la pression est **la même en tout point d'un même plan horizontal** ; elle **augmente avec la profondeur** ; à une profondeur donnée, elle est d'autant plus grande que la **masse volumique** ρ (en kg·m⁻³) est grande.
:::

::: exemple Quatre essais avec la capsule (valeurs d'illustration)
1. Eau du robinet, centre à 10 cm sous la surface : d = 2 cm.
2. Même eau, centre à 25 cm : d = 5 cm. La profondeur est plus grande, la pression aussi.
3. Eau salée (ρ plus grande), centre à 25 cm : d > 5 cm. Une seule chose a changé par rapport à l'essai 2 : le liquide.
4. Capsule déplacée horizontalement à 25 cm dans la même eau : d reste 5 cm.
:::

La dénivellation est nulle quand la capsule affleure la surface : elle mesure en réalité **l'écart avec la pression de l'air**, nous y revenons plus bas.

::: piege
**Erreur : croire que la quantité de liquide compte.** « Une piscine immense presse plus qu'un tube étroit. » La tentation vient du poids total du liquide. La pression dépend de la **profondeur** et du **liquide**, pas de la forme ni de la largeur du récipient.
:::

::: verifie À toi : même plan
Deux points d'une cuve d'eau au repos sont éloignés de 80 cm, mais à 15 cm sous la surface tous les deux (valeurs d'illustration). Comparer leurs pressions.

---

Elles sont égales : les deux points sont dans le même plan horizontal ; la distance horizontale ne compte pas.
:::

::: retenir
Même plan horizontal, même pression ; plus profond ou plus dense, pression plus grande.
:::

## ⚖️ Le principe fondamental de l'hydrostatique

Un plongeur descend de 1 m à 3 m sous la surface : ses oreilles le lui signalent.
Entre deux points A et B d'un même liquide, de combien la pression diffère-t-elle exactement ?

::: propriete
**Principe fondamental de l'hydrostatique** — La différence de pression entre deux points A et B d'un liquide homogène au repos (A plus profond que B) est **p_A − p_B = ρ·‖g⃗‖·h**, où h est la distance entre les **plans horizontaux** passant par A et par B.
:::

::: figure h est mesurée verticalement, entre les deux plans horizontaux, et non le long du segment AB
<svg viewBox="0 0 340 235"><title>h est la distance verticale entre les plans de A et de B</title><rect x="40" y="40" width="260" height="180" fill="#d1e7e0"/><path d="M40 20 L40 220 L300 220 L300 20" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M40 40 L300 40" fill="none" stroke="#1d4ed8" stroke-width="1.6"/><path d="M60 180 L285 180" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><path d="M60 90 L285 90" fill="none" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><circle cx="95" cy="180" r="3" fill="#0f172a"/><circle cx="215" cy="90" r="3" fill="#0f172a"/><text x="95" y="198" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="215" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M265 135 L265 173" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M265 180 L261.6 173 L268.4 173 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M265 135 L265 97" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M265 90 L268.4 97 L261.6 97 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><text x="278" y="139" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">h</text><path d="M95 180 L215 90" fill="none" stroke="#64748b" stroke-width="1.2"/><text x="130" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB ≠ h</text></svg>
:::

Unités : ρ en kg·m⁻³, ‖g⃗‖ en N·kg⁻¹, h en m, pressions en Pa. Le produit ρ·‖g⃗‖ est le **poids volumique** du liquide, en N·m⁻³ ; multiplié par h, il donne des N·m⁻², donc bien une pression.

::: exemple Dix centimètres de mercure (masse volumique 13,6·10³ kg·m⁻³, ‖g⃗‖ = 10 N·kg⁻¹)
1. Entre le fond et la surface d'un flacon de mercure de 10 cm : h = 0,10 m.
2. p_A − p_B = 13,6·10³ × 10 × 0,10 = 13 600 Pa.
3. Hauteur d'eau (ρ = 1 000 kg·m⁻³) donnant la même différence : h' = 13 600 / (1 000 × 10) = 1,36 m.
4. Le mercure, 13,6 fois plus dense, donne la même différence pour une hauteur 13,6 fois plus faible.
:::

::: piege
**Erreur : prendre la longueur AB pour h.** Si A et B sont en biais, on lit souvent la distance AB sur la figure. Seule la **différence d'altitude** entre les deux plans horizontaux entre dans la relation.
:::

::: verifie À toi : deux capteurs
Dans l'eau (ρ = 1 000 kg·m⁻³, ‖g⃗‖ = 10 N·kg⁻¹), B est 20 cm plus haut que A et 60 cm à sa droite. Calcule p_A − p_B.

---

h = 0,20 m seulement : p_A − p_B = 1 000 × 10 × 0,20 = 2 000 Pa. Les 60 cm horizontaux n'interviennent pas (valeurs d'illustration).
:::

::: retenir
p_A − p_B = ρ·‖g⃗‖·h, avec A le point le plus profond et h la distance verticale.
:::

## 🌤️ La surface libre et la pression atmosphérique

À la surface de l'eau, la capsule n'indique aucune dénivellation. La pression y est-elle nulle ?

Non. Débranche la capsule et aspire l'air qu'elle contient avec une seringue : la membrane se creuse vers l'intérieur. L'air ambiant exerce bien une pression, la **pression atmosphérique** p_atm ; la membrane restait plane parce que l'air avait la même pression des deux côtés.

::: propriete
**Surface libre** — La surface libre d'un liquide homogène au repos est **plane et horizontale**, et en chacun de ses points la pression est celle de l'air (ou du gaz) qui la surmonte : p_atm à l'air libre.
:::

En effet, A et B sur la surface libre ont la même pression, donc ρ·‖g⃗‖·h = 0 et h = 0. En prenant B à la surface, on obtient la pression à la profondeur h :

**p = p_atm + ρ·‖g⃗‖·h**

::: figure Dans l'eau, la pression part de p_atm à la surface et croît en ligne droite avec la profondeur (‖g⃗‖ = 10 N·kg⁻¹, p_atm = 10⁵ Pa)
<svg viewBox="0 0 340 245"><title>Pression dans l'eau en fonction de la profondeur</title><path d="M70 156 L310 156" fill="none" stroke="#e2e8f0" stroke-width="1"/><text x="62" y="160" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,4</text><path d="M70 112 L310 112" fill="none" stroke="#e2e8f0" stroke-width="1"/><text x="62" y="116" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,8</text><path d="M70 68 L310 68" fill="none" stroke="#e2e8f0" stroke-width="1"/><text x="62" y="72" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,2</text><path d="M70 24 L310 24" fill="none" stroke="#e2e8f0" stroke-width="1"/><text x="62" y="28" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,6</text><path d="M70 200 L70 205" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="70" y="219" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><path d="M130 200 L130 205" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="130" y="219" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M190 200 L190 205" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="190" y="219" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M250 200 L250 205" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="250" y="219" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M310 200 L310 205" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="310" y="219" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><path d="M70 200 L321 200" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M330 200 L321 204.3 L321 195.7 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M70 200 L70 21" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M70 12 L74.3 21 L65.7 21 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M70 90 L310 46" fill="none" stroke="#0f6e56" stroke-width="2.8"/><circle cx="70" cy="90" r="3.5" fill="#0f6e56"/><circle cx="310" cy="46" r="3.5" fill="#0f6e56"/><text x="62" y="204" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="78" y="16" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">p (10⁵ Pa)</text><text x="200" y="237" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">profondeur (m)</text><text x="84" y="108" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">p_atm</text></svg>
:::

La droite ne passe pas par zéro : à la profondeur 0, la pression vaut déjà p_atm ; chaque mètre d'eau ajoute ensuite la même quantité.

::: exemple Le fond d'un réservoir ouvert de 4 m d'eau (‖g⃗‖ = 10 N·kg⁻¹, p_atm = 10⁵ Pa)
1. Augmentation due à l'eau : ρ·‖g⃗‖·h = 1 000 × 10 × 4 = 4·10⁴ Pa.
2. Pression au fond : p = 10⁵ + 4·10⁴ = 1,4·10⁵ Pa.
3. Force pressante de l'eau sur une plaque carrée de 2 cm de côté posée au fond : s = 4·10⁻⁴ m², ‖F⃗‖ = 1,4·10⁵ × 4·10⁻⁴ = 56 N.
4. Plus le point est bas, plus la paroi est poussée : c'est pourquoi le mur d'un barrage est plus épais à sa base.
:::

::: piege
**Erreur : oublier p_atm.** On annonce « 4·10⁴ Pa » comme pression au fond. C'est seulement l'**augmentation** depuis la surface. La pression au fond est p_atm plus cette augmentation. Lis bien la question : pression, ou différence de pression ?
:::

::: verifie À toi : le double de l'air
Avec p_atm = 10⁵ Pa, à quelle profondeur d'eau la pression vaut-elle 2·10⁵ Pa ? (‖g⃗‖ = 10 N·kg⁻¹, valeurs d'illustration)

---

L'eau doit ajouter 10⁵ Pa : h = 10⁵ / (1 000 × 10) = 10 m.
:::

::: retenir
Surface libre plane, horizontale, à p_atm ; à la profondeur h, p = p_atm + ρ·‖g⃗‖·h.
:::

## 🫗 Les vases communicants

Des vases de formes différentes sont reliés à la base. Jusqu'où l'eau monte-t-elle dans chacun ?

::: figure Étroit, large, sinueux ou renflé : au repos, toutes les surfaces libres sont dans le même plan horizontal
<svg viewBox="0 0 350 205"><title>Vases communicants de formes différentes</title><rect x="30" y="170" width="233" height="20" fill="#d1e7e0"/><rect x="30" y="80" width="30" height="90" fill="#d1e7e0"/><rect x="90" y="80" width="45" height="90" fill="#d1e7e0"/><path d="M165 80 L185 80 L170 120 L190 170 L170 170 L150 120 Z" fill="#d1e7e0" stroke="none" stroke-width="0"/><path d="M234 80 L272 80 C300 110 295 140 263 170 L243 170 C211 140 206 110 234 80 Z" fill="#d1e7e0" stroke="none" stroke-width="0"/><path d="M30 30 L30 190 L263 190 L263 170 C295 140 300 110 272 80 L272 30" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M60 30 L60 170 L90 170 L90 30" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M135 30 L135 170 L170 170 L150 120 L165 80 L165 30" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M185 30 L185 80 L170 120 L190 170 L243 170 C211 140 206 110 234 80 L234 30" fill="none" stroke="#0f172a" stroke-width="2.2"/><path d="M18 80 L302 80" fill="none" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="5 3"/><text x="308" y="84" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">même</text><text x="308" y="98" text-anchor="start" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">plan</text></svg>
:::

::: propriete
**Vases communicants** — Pour un même liquide au repos, si l'on passe d'un vase à l'autre sans sortir du liquide et si les surfaces libres sont au contact de la **même atmosphère** (ou du même gaz), elles sont au **même niveau**.
:::

Dans les tubes très fins, des phénomènes de capillarité faussent ce résultat. Applications :
- **indicateur de niveau** : un tube de verre relié à un réservoir opaque fait « voir » son niveau ;
- **siphon** : un tube relie deux vases, et l'écoulement du haut vers le bas cesse quand les niveaux sont égaux ;
- **distribution d'eau** : le château d'eau est placé haut ; les robinets doivent être **sous** le niveau de l'eau du réservoir.

::: exemple Deux cylindres sur une table
Deux cylindres verticaux de sections 25 cm² et 50 cm² sont reliés à la base par un raccord négligeable. On y verse 3 L d'eau.
1. Même niveau : les deux hauteurs d'eau valent h.
2. Volumes : 25·h + 50·h = 3 000 cm³.
3. h = 3 000 / 75 = 40 cm.
4. Volumes : 25 × 40 = 1 000 cm³ = 1 L et 50 × 40 = 2 000 cm³ = 2 L. Le niveau est commun, les volumes ne le sont pas.
:::

::: piege
**Erreur : partager le volume en parts égales.** « 3 L dans deux vases, donc 1,5 L chacun. » C'est le **niveau** qui est le même ; le vase le plus large contient davantage.
:::

::: verifie À toi : le robinet muet
Le réservoir d'une maison, ouvert à l'air et sans pompe, a son niveau à 6 m du sol. L'eau coule-t-elle d'un robinet placé à 8 m ?

---

Non : le robinet est au-dessus du niveau du réservoir. Sans pompe ni gaz comprimé, l'eau ne monte pas plus haut que la surface libre du réservoir (données d'illustration).
:::

::: retenir
Même liquide, même atmosphère : même niveau, quelle que soit la forme des vases.
:::

## 📨 Le théorème de Pascal

Un récipient fermé par un piston est plein de liquide. Tu poses une masse sur le piston : la pression change-t-elle seulement sous le piston ?

::: figure La masse posée ou la force appliquée augmente la pression en B ; la même augmentation se retrouve en A, plus bas
<svg viewBox="0 0 340 225"><title>La variation de pression se transmet de B à A</title><rect x="80" y="70" width="170" height="140" fill="#d1e7e0"/><path d="M80 35 L80 210 L250 210 L250 35" fill="none" stroke="#0f172a" stroke-width="2.4"/><rect x="82" y="58" width="166" height="12" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><circle cx="130" cy="100" r="3" fill="#0f172a"/><circle cx="200" cy="175" r="3" fill="#0f172a"/><text x="116" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="186" y="179" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><path d="M165 12 L165 48" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M165 57 L160.7 48 L169.3 48 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="182" y="36" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M177 23 L184 23" fill="none" stroke="#b91c1c" stroke-width="1.3"/><path d="M189 23 L184 25.4 L184 20.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="130" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">p_B + Δp</text><text x="200" y="197" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">p_A + Δp</text><text x="256" y="68" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">piston</text></svg>
:::

Raisonnement : A est à la distance verticale h sous B. Avant la masse, p_A − p_B = ρ·‖g⃗‖·h. Un liquide est pratiquement **incompressible** : ρ ne change pas quand on appuie. Après, p'_A − p'_B = ρ·‖g⃗‖·h encore. Si p'_B = p_B + Δp, alors p'_A = p_A + Δp.

::: propriete
**Théorème de Pascal** — Toute variation de pression en un point d'un liquide en équilibre est **intégralement transmise** à tout point de ce liquide.
:::

::: exemple Un piston sur l'eau d'un tube (‖g⃗‖ = 10 N·kg⁻¹)
Un tube vertical de section 100 cm² contient 2 L d'eau, fermé par un piston de 1 kg.
1. Hauteur d'eau : 2 000 / 100 = 20 cm.
2. Le piston appuie avec 1 × 10 = 10 N sur 0,010 m² : Δp = 10 / 0,010 = 1 000 Pa.
3. Cette augmentation de 1 000 Pa est la même sous le piston, au milieu de l'eau et au fond.
4. Si l'on charge ensuite le piston d'une masse, la nouvelle variation s'ajoute, à l'identique, en tout point.
:::

Le théorème n'est pas valable en toute rigueur pour les **gaz**, qui sont compressibles ; dans une enceinte de petites dimensions, comme une pompe à vélo, la variation se transmet tout de même à tous les points.

::: piege
**Erreur : faire faiblir la variation avec la profondeur.** « Plus on est loin du piston, moins on la sent. » La tentation vient du bon sens sur les chocs. Dans un liquide au repos, **la même Δp** s'ajoute partout ; seule la pression de départ différait d'un point à l'autre.
:::

::: verifie À toi : deux points
Au départ, p_A = 1,05·10⁵ Pa et p_B = 1,02·10⁵ Pa. On augmente p_B de 4 000 Pa. Que devient p_A ?

---

p_A augmente aussi de 4 000 Pa : p_A = 1,09·10⁵ Pa (valeurs d'illustration). La différence p_A − p_B est inchangée.
:::

::: retenir
La variation Δp, et non la pression elle-même, se transmet intégralement.
:::

## 🏗️ La presse hydraulique

Pascal imaginait un homme poussant un petit piston qui égalerait la force de cent hommes. Comment est-ce possible ?

Deux cylindres reliés, pleins d'huile, sont fermés par un petit piston A de section s et un grand piston B de section S.

::: figure La même variation de pression agit sur une petite et sur une grande section : la force obtenue en B est beaucoup plus grande
<svg viewBox="0 0 340 220"><title>Presse hydraulique : petit et grand piston</title><path d="M50 80 L50 190 L300 190 L300 80 L190 80 L190 160 L80 160 L80 80 Z" fill="#d1e7e0" stroke="none" stroke-width="0"/><path d="M50 45 L50 190 L300 190 L300 45" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M80 45 L80 160 L190 160 L190 45" fill="none" stroke="#0f172a" stroke-width="2.4"/><rect x="52" y="72" width="26" height="10" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><rect x="192" y="72" width="106" height="10" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><path d="M65 28 L65 62" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M65 71 L60.7 62 L69.3 62 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M245 72 L245 20" fill="none" stroke="#b91c1c" stroke-width="3.2"/><path d="M245 8 L250.8 20 L239.2 20 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="38" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M33 33 L40 33" fill="none" stroke="#b91c1c" stroke-width="1.3"/><path d="M45 33 L40 35.4 L40 30.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="48" y="48" text-anchor="middle" font-size="10" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="268" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M263 21 L270 21" fill="none" stroke="#b91c1c" stroke-width="1.3"/><path d="M275 21 L270 23.4 L270 18.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><text x="278" y="36" text-anchor="middle" font-size="10" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="65" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">s</text><text x="245" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><text x="65" y="210" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">piston A</text><text x="245" y="210" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">piston B</text></svg>
:::

::: propriete
**Presse hydraulique** — La variation de pression Δp = ‖F⃗_A‖/s se transmet à B, donc **‖F⃗_B‖ / S = ‖F⃗_A‖ / s**. Le liquide étant incompressible, le volume chassé par A est reçu par B : **d_A·s = d_B·S**, où d_A et d_B sont les déplacements des pistons.
:::

La force est multipliée par S/s, le déplacement divisé par le même nombre. Pour monter la charge de beaucoup, on répète les coups de petit piston, avec deux soupapes et un réservoir d'huile.

Le **vérin** des engins de travaux publics utilise ce principe : un piston-tige coulisse dans un cylindre rempli d'huile sous pression, et la force dépend de la **section du piston**. Un vérin **à double effet** reçoit l'huile d'un côté ou de l'autre du piston : il pousse ou il tire.

::: exemple Soulever une tonne (‖g⃗‖ = 10 N·kg⁻¹)
Sections : S = 250 cm², s = 10 cm². Un levier de 1 m, articulé à un bout, actionne le petit piston placé à 10 cm de l'axe.
1. Charge : ‖F⃗_B‖ = 1 000 × 10 = 10 000 N.
2. Force sur le petit piston : ‖F⃗_A‖ = 10 000 × 10 / 250 = 400 N.
3. Levier : la force de la main agit à 1 m de l'axe, dix fois plus loin que le piston : 40 N suffisent.
4. Pour monter la charge de 1 cm : d_A = 1 × 250 / 10 = 25 cm de petit piston.
:::

::: piege
**Erreur : croire que la presse « fabrique » de l'énergie, ou transmet la force telle quelle.** Elle transmet la **pression** : la force gagne en valeur ce que le déplacement perd.
:::

::: verifie À toi : de combien monte B ?
s = 5,0 cm², S = 100 cm². Le piston A descend de 10 cm. De combien monte le piston B ?

---

Même volume : 10 × 5,0 = d_B × 100, donc d_B = 0,50 cm, vingt fois moins (valeurs d'illustration).
:::

::: retenir
Presse : ‖F⃗_B‖ = ‖F⃗_A‖ × S/s ; le déplacement est divisé par le même rapport.
:::

> 🏆 Tu sais maintenant lire la pression dans un liquide, la calculer à toute profondeur et comprendre pourquoi un petit piston peut soulever une voiture.
