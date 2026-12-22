# 🔭 Instruments d'optique — de l'œil à la lunette astronomique

> 💡 «Une lentille donne une image ; deux lentilles bien placées rapprochent le ciel.»

Les lentilles minces du chapitre précédent servent ici à deux instruments : l'œil, qui doit toujours former l'image au même endroit, et la lunette, qui agrandit l'angle sous lequel on voit un astre. Huit notions : l'œil réduit et l'accommodation, les limites de la vision, la myopie et l'hypermétropie, la lunette afocale, son grossissement, le cercle oculaire, la mise au point, puis la lunette de Galilée et le télescope.

On garde la relation de conjugaison 1/OA′ − 1/OA = 1/OF′ = C, avec des distances algébriques comptées positivement dans le sens de la lumière. La vergence C, en dioptries (δ), est algébrique ; les distances focales f, f₁, f₂ sont des longueurs positives.

## 👁️ L'œil réduit et l'accommodation

Tu quittes des yeux ton cahier pour regarder une montagne : les deux sont nets, l'un après l'autre.
Comment un œil, dont la rétine ne se déplace pas, fait-il pour s'adapter à la distance ?

::: definition
**Œil réduit** — La **cornée**, l'humeur aqueuse, le **cristallin** et le corps vitré font converger la lumière ; l'**iris** règle la quantité qui entre par la **pupille** ; la **rétine** la reçoit et le **nerf optique** transmet le signal. On modélise l'ensemble par une lentille convergente de distance focale variable, un diaphragme (l'iris) et un écran (la rétine) à distance fixe ℓ de la lentille.

**Accommodation** — Faculté de l'œil de modifier sa vergence : le muscle du corps ciliaire change la courbure du cristallin.
:::

::: figure La rétine reste à la même place : pour le point proche, la lentille est plus bombée
<svg viewBox="0 0 340 205"><title>Œil réduit : en haut un faisceau parallèle, en bas un point proche A ; la rétine est à la même distance de la lentille dans les deux cas</title><line x1="10" y1="55" x2="330" y2="55" stroke="#94a3b8" stroke-width="1.2"/><path d="M120 23 Q132 55 120 87 Q108 55 120 23 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><line x1="250" y1="19" x2="250" y2="91" stroke="#b91c1c" stroke-width="5"/><line x1="30" y1="33" x2="120" y2="33" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="78.5,33 71.5,29.9 71.5,36.1" fill="#1d4ed8"/><line x1="120" y1="33" x2="250" y2="55" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="188.5,44.6 182.1,40.3 181,46.5" fill="#1d4ed8"/><line x1="30" y1="77" x2="120" y2="77" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="78.5,77 71.5,73.8 71.5,80.2" fill="#1d4ed8"/><line x1="120" y1="77" x2="250" y2="55" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="188.5,65.4 181,63.5 182.1,69.7" fill="#1d4ed8"/><text x="272" y="59" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text><text x="170" y="25" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A à l’infini</text><line x1="10" y1="160" x2="330" y2="160" stroke="#94a3b8" stroke-width="1.2"/><path d="M120 128 Q146 160 120 192 Q94 160 120 128 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><line x1="250" y1="124" x2="250" y2="196" stroke="#b91c1c" stroke-width="5"/><line x1="30" y1="160" x2="120" y2="138" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="78.4,148.2 70.9,146.8 72.3,152.9" fill="#1d4ed8"/><line x1="120" y1="138" x2="250" y2="160" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="188.5,149.6 182.1,145.3 181,151.5" fill="#1d4ed8"/><line x1="30" y1="160" x2="120" y2="182" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="78.4,171.8 72.3,167.1 70.9,173.2" fill="#1d4ed8"/><line x1="120" y1="182" x2="250" y2="160" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="188.5,170.4 181,168.5 182.1,174.7" fill="#1d4ed8"/><circle cx="30" cy="160" r="4" fill="#0f6e56"/><text x="30" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="272" y="164" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">rétine</text><text x="170" y="130" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A proche</text></svg>
:::

L'image est toujours sur la rétine : OA′ = ℓ. Pour un objet à la distance d, OA = −d, donc C = 1/ℓ + 1/d. Sur la figure, bomber la lentille revient à augmenter C.

::: exemple Un livre à 50 cm (rétine à ℓ = 17 mm)

1. Objet très éloigné : 1/d = 0, donc C = 1/0,017 = 58,8 δ. L'œil est au repos.
2. Livre à d = 0,50 m : C = 58,8 + 1/0,50 = 60,8 δ, car l'image doit rester sur la rétine.
3. Accommodation fournie : 60,8 − 58,8 = 2,0 δ, soit exactement 1/d.
4. Distance focale : 1/60,8 = 0,0164 m, soit 16,4 mm : elle a diminué.

:::

::: piege
**Erreur : croire que la rétine avance ou recule, comme le capteur d'un appareil photo.** La distance ℓ ne change pas. Seule la vergence de la lentille varie ; l'iris, lui, ne fait que doser la lumière.
:::

::: propriete
**Vergence de l'œil** — C = 1/ℓ + 1/d, avec ℓ et d en mètres. Objet à l'infini : C = 1/ℓ. Plus l'objet est proche, plus C est grande.
:::

::: verifie
Un œil (ℓ = 17 mm) regarde une affiche à 2,0 m. Quelle est sa vergence ?

---

Il accommode de 1/2,0 = 0,50 δ : C = 58,8 + 0,50 = 59,3 δ.
:::

::: retenir
Œil réduit : lentille de vergence variable et rétine fixe ; C = 1/ℓ + 1/d.
:::

## 📏 P.P, P.R et presbytie

À douze ans on lit un texte collé au nez ; à cinquante ans, on tend le bras.
Comment mesurer la zone où un œil voit net ?

::: definition
**Limites de la vision** — Le **punctum remotum** (P.R) est le point le plus éloigné vu net, sans accommoder. Le **punctum proximum** (P.P) est le point le plus proche vu net, avec l'accommodation maximale. Œil normal : P.R à l'infini, P.P à environ 25 cm.

**Presbytie** — Avec l'âge le cristallin perd sa souplesse : le P.P s'éloigne.
:::

::: exemple Deux yeux dont le P.R est à l'infini

1. Un adolescent a son P.P à 16 cm. Au P.P, l'accommodation vaut 1/0,16 = 6,25 δ : c'est son maximum.
2. Un presbyte a son P.P à 1,0 m : son maximum n'est plus que de 1,0 δ.
3. Pour lire à 40 cm il faudrait 1/0,40 = 2,5 δ.
4. Un verre convergent apporte ce qui manque, car les vergences accolées s'ajoutent : 2,5 − 1,0 = +1,5 δ.

:::

::: piege
**Erreur : prendre la presbytie pour une hypermétropie.** Les deux font appel à un verre convergent. Mais l'hypermétrope a un œil trop court, alors que le presbyte a un cristallin devenu rigide : il ne manque de vergence que de près.
:::

::: propriete
**Amplitude d'accommodation** — C'est l'écart entre les vergences au P.P et au P.R. Avec des distances en mètres devant l'œil, elle vaut 1/PP − 1/PR ; si le P.R est à l'infini, 1/PR = 0. Un verre accolé déplace le P.R et le P.P, sans changer l'amplitude.
:::

::: verifie
Une personne au P.R infini a son P.P à 50 cm. Quel verre lui faut-il pour lire à 25 cm ?

---

Besoin : 4,0 δ ; disponible : 2,0 δ. Le verre apporte la différence, +2,0 δ.
:::

::: retenir
P.R : loin, au repos ; P.P : près, accommodation maximale ; presbytie : le P.P s'éloigne.
:::

## 👓 Myopie, hypermétropie et correction

Un élève ne lit pas le tableau du fond ; son voisin le lit, mais ses yeux fatiguent.
Où se forme, chez eux, l'image d'un objet très éloigné ?

::: figure Sans verre, au repos : l'image d'un objet très éloigné est devant la rétine (myope) ou derrière elle (hypermétrope)
<svg viewBox="0 0 340 192"><title>Deux yeux au repos visant un objet très éloigné : le point de convergence A prime est devant la rétine pour le myope, derrière elle pour l’hypermétrope</title><line x1="10" y1="52" x2="332" y2="52" stroke="#94a3b8" stroke-width="1.2"/><line x1="110" y1="18" x2="110" y2="86" stroke="#0f172a" stroke-width="2.4"/><polygon points="110,14 105,23 115,23" fill="#0f172a"/><polygon points="110,90 105,81 115,81" fill="#0f172a"/><line x1="245" y1="16" x2="245" y2="88" stroke="#b91c1c" stroke-width="5"/><line x1="22" y1="28" x2="110" y2="28" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="69.5,28 62.5,24.9 62.5,31.1" fill="#1d4ed8"/><line x1="110" y1="28" x2="245" y2="60.4" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="174.2,43.4 168.1,38.7 166.6,44.8" fill="#1d4ed8"/><line x1="22" y1="76" x2="110" y2="76" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="69.5,76 62.5,72.8 62.5,79.2" fill="#1d4ed8"/><line x1="110" y1="76" x2="245" y2="43.6" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="174.2,60.6 166.6,59.2 168.1,65.3" fill="#1d4ed8"/><circle cx="210" cy="52" r="3.5" fill="#1d4ed8"/><text x="210" y="43" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A′</text><text x="30" y="21" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">myope</text><line x1="10" y1="150" x2="332" y2="150" stroke="#94a3b8" stroke-width="1.2"/><line x1="110" y1="116" x2="110" y2="184" stroke="#0f172a" stroke-width="2.4"/><polygon points="110,112 105,121 115,121" fill="#0f172a"/><polygon points="110,188 105,179 115,179" fill="#0f172a"/><line x1="245" y1="114" x2="245" y2="186" stroke="#b91c1c" stroke-width="5"/><line x1="22" y1="126" x2="110" y2="126" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="69.5,126 62.5,122.8 62.5,129.2" fill="#1d4ed8"/><line x1="110" y1="126" x2="245" y2="144.5" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="181,135.7 174.5,131.7 173.6,137.9" fill="#1d4ed8"/><line x1="245" y1="144.5" x2="285" y2="150" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="22" y1="174" x2="110" y2="174" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="69.5,174 62.5,170.8 62.5,177.2" fill="#1d4ed8"/><line x1="110" y1="174" x2="245" y2="155.5" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="181,164.3 173.6,162.1 174.5,168.3" fill="#1d4ed8"/><line x1="245" y1="155.5" x2="285" y2="150" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="285" cy="150" r="3.5" fill="#1d4ed8"/><text x="285" y="141" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A′</text><text x="12" y="119" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">hypermétrope</text></svg>
:::

::: definition
**Myopie** — Œil trop convergent (souvent trop long) : l'image d'un objet à l'infini se forme devant la rétine. Le P.R est à distance finie. On corrige avec un verre **divergent**.

**Hypermétropie** — Œil pas assez convergent (souvent trop court) : l'image se forme derrière la rétine. Le P.R est **virtuel**, derrière l'œil. On corrige avec un verre **convergent**.
:::

Le verre, supposé accolé à l'œil, doit envoyer un objet à l'infini vers le P.R : son foyer image est au P.R. Donc C₀ = 1/OA(PR), négative pour le myope, positive pour l'hypermétrope.

::: exemple Un myope : P.R à 40 cm, P.P à 12 cm

1. OA(PR) = −0,40 m, donc C₀ = 1/(−0,40) = −2,5 δ : verre divergent.
2. Avec le verre, le P.R est à l'infini.
3. Au P.P, l'ensemble œil et verre perd 2,5 δ : 1/PP devient 1/0,12 − 2,5 = 5,83 m⁻¹.
4. Le nouveau P.P est à 1/5,83 = 0,17 m : il s'est éloigné de 5 cm.

:::

::: exemple Un hypermétrope : P.R virtuel à 50 cm

1. Le point est derrière l'œil : OA(PR) = +0,50 m, donc C₀ = +2,0 δ.
2. Sans verre, cet œil peut voir une étoile nette, mais il doit déjà accommoder de 2,0 δ pour le faire.

:::

::: piege
**Erreur : oublier le signe de la position du P.R.** Un P.R à 40 cm devant l'œil donne −2,5 δ, pas +2,5 δ : un verre convergent aggraverait la myopie.
:::

::: propriete
**Verre correcteur accolé** — C₀ = 1/OA(PR), avec OA(PR) négatif si le P.R est devant l'œil, positif s'il est derrière. Cas limite : P.R à l'infini, C₀ = 0, aucun verre pour voir au loin.
:::

::: verifie
Le P.R virtuel d'un œil est à 80 cm derrière lui. Quel verre de contact choisir ?

---

OA(PR) = +0,80 m, donc C₀ = +1,25 δ : verre convergent, l'œil est hypermétrope.
:::

::: retenir
Myope : P.R fini, C₀ < 0 ; hypermétrope : P.R virtuel, C₀ > 0 ; C₀ = 1/OA(PR).
:::

## 🔭 La lunette astronomique afocale

Une loupe faible tenue loin devant une loupe forte, à la bonne distance, fait paraître un clocher bien plus près.
Que doit faire chacune d'elles ?

::: definition
**Lunette astronomique** — Un **objectif** L₁, convergent, de grande distance focale f₁, et un **oculaire** L₂, convergent, de courte distance focale f₂. Elle est **afocale** quand le foyer image F′₁ de l'objectif coïncide avec le foyer objet F₂ de l'oculaire.
:::

::: figure Lunette afocale : le faisceau venu d'un point B très éloigné converge en B₁ et ressort en faisceau parallèle
<svg viewBox="0 0 420 160"><title>Lunette afocale : un faisceau parallèle incliné traverse l’objectif, converge en B1 dans le plan focal commun, puis ressort de l’oculaire en un faisceau parallèle plus incliné</title><line x1="10" y1="80" x2="412" y2="80" stroke="#94a3b8" stroke-width="1.2"/><line x1="60" y1="38" x2="60" y2="122" stroke="#0f172a" stroke-width="2.4"/><polygon points="60,34 55,43 65,43" fill="#0f172a"/><polygon points="60,126 55,117 65,117" fill="#0f172a"/><line x1="300" y1="28" x2="300" y2="132" stroke="#0f172a" stroke-width="2.4"/><polygon points="300,24 295,33 305,33" fill="#0f172a"/><polygon points="300,136 295,127 305,127" fill="#0f172a"/><text x="60" y="29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₁</text><text x="300" y="19" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₂</text><line x1="15" y1="44" x2="60" y2="50" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="38.7,47.2 32.2,43.1 31.4,49.4" fill="#1d4ed8"/><line x1="60" y1="50" x2="300" y2="122" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="147.4,76.2 141.6,71.2 139.7,77.2" fill="#1d4ed8"/><line x1="300" y1="122" x2="365" y2="96" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="342.2,105.1 334.6,104.8 336.9,110.6" fill="#1d4ed8"/><line x1="15" y1="74" x2="60" y2="80" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="38.7,77.2 32.2,73.1 31.4,79.4" fill="#1d4ed8"/><line x1="60" y1="80" x2="300" y2="112" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="147.5,91.7 140.9,87.6 140.1,93.9" fill="#1d4ed8"/><line x1="300" y1="112" x2="365" y2="86" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="342.2,95.1 334.6,94.8 336.9,100.6" fill="#1d4ed8"/><line x1="15" y1="104" x2="60" y2="110" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="38.7,107.2 32.2,103.1 31.4,109.4" fill="#1d4ed8"/><line x1="60" y1="110" x2="300" y2="102" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="147.5,107.1 140.4,104.2 140.6,110.5" fill="#1d4ed8"/><line x1="300" y1="102" x2="365" y2="76" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="342.2,85.1 334.6,84.8 336.9,90.6" fill="#1d4ed8"/><line x1="240" y1="80" x2="240" y2="104" stroke="#0f6e56" stroke-width="3"/><polygon points="240,107 236,99 244,99" fill="#0f6e56"/><circle cx="240" cy="80" r="2.8" fill="#0f172a"/><text x="235" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F′₁ = F₂</text><text x="230" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><text x="50" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₁</text><text x="312" y="74" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text></svg>
:::

L'objet AB est à l'infini, A sur l'axe. L'objectif en donne une image A₁B₁ réelle et renversée dans son plan focal image : un papier calque placé là la montre. A₁B₁ est dans le plan focal objet de l'oculaire, qui la renvoie à l'infini : un œil normal l'observe sans accommoder.

::: exemple Tracer la marche (f₁ = 75 cm, f₂ = 2,5 cm)

1. La distance entre les lentilles vaut O₁O₂ = f₁ + f₂ = 77,5 cm, puisque les deux foyers coïncident.
2. Le rayon venu de B par O₁ n'est pas dévié : il coupe le plan focal en B₁.
3. Tous les rayons venus de B passent ensuite par B₁.
4. Après L₂, ils sont tous parallèles à la droite B₁O₂, rayon non dévié.

:::

::: piege
**Erreur : faire ressortir le faisceau parallèlement à l'axe.** Les rayons sortants sont parallèles entre eux. Ils ne sont parallèles à l'axe que si le point visé est lui-même sur l'axe.
:::

::: propriete
**Lunette afocale** — Objet à l'infini, image intermédiaire au foyer commun, image définitive à l'infini, renversée. Longueur : O₁O₂ = f₁ + f₂.
:::

::: verifie
Objectif de +2,0 δ et oculaire de +25 δ : quelle longueur sépare les lentilles en réglage afocal ?

---

f₁ = 1/2,0 = 50 cm et f₂ = 1/25 = 4,0 cm, donc O₁O₂ = 54 cm.
:::

::: retenir
Lunette afocale : F′₁ = F₂, A₁B₁ au foyer commun, faisceaux sortants parallèles.
:::

## 🔍 Diamètre apparent et grossissement

Tenu à bout de bras, un petit pois suffit à cacher la Lune.
Qu'est-ce que l'œil compare : des longueurs ou des angles ?

::: definition
**Diamètre apparent** — Angle sous lequel un objet est vu. Pour un objet AB perpendiculaire à l'axe, à la distance d grande devant AB : θ ≈ AB/d, en radians. Pour observer un petit objet à l'œil nu, on prend d = D_pp = 0,25 m.

**Grossissement** — G = θ′/θ, où θ est le diamètre apparent à l'œil nu et θ′ celui de l'image vue dans l'instrument.
:::

::: figure La même image A₁B₁ est vue de O₁ sous θ et de O₂, plus proche, sous un angle θ′ plus grand
<svg viewBox="0 0 420 180"><title>Lunette afocale : l’image A1B1 au foyer commun est vue de O1 sous l’angle thêta et de O2 sous l’angle thêta prime, plus grand</title><line x1="10" y1="70" x2="412" y2="70" stroke="#94a3b8" stroke-width="1.2"/><line x1="60" y1="30" x2="60" y2="110" stroke="#0f172a" stroke-width="2.4"/><polygon points="60,26 55,35 65,35" fill="#0f172a"/><polygon points="60,114 55,105 65,105" fill="#0f172a"/><line x1="300" y1="18" x2="300" y2="132" stroke="#0f172a" stroke-width="2.4"/><polygon points="300,14 295,23 305,23" fill="#0f172a"/><polygon points="300,136 295,127 305,127" fill="#0f172a"/><text x="60" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₁</text><text x="300" y="10" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₂</text><line x1="15" y1="61" x2="60" y2="70" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="41.4,66.3 34.0,68.0 35.2,61.9" fill="#1d4ed8"/><line x1="60" y1="70" x2="300" y2="118" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="188.4,95.7 181.0,97.4 182.2,91.3" fill="#1d4ed8"/><line x1="300" y1="118" x2="372" y2="74.8" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="343.0,92.2 338.6,98.5 335.4,93.1" fill="#1d4ed8"/><line x1="240" y1="106" x2="350" y2="40" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="240" y1="70" x2="240" y2="103" stroke="#0f6e56" stroke-width="3"/><polygon points="240,106 236,98 244,98" fill="#0f6e56"/><path d="M130 70 A70 70 0 0 1 128.6 83.7" fill="none" stroke="#c2410c" stroke-width="1.8"/><path d="M264 70 A36 36 0 0 0 269.1 88.5" fill="none" stroke="#c2410c" stroke-width="1.8"/><text x="140" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><text x="255" y="85" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ′</text><circle cx="240" cy="70" r="2.8" fill="#0f172a"/><text x="232" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁ = F′₁ = F₂</text><text x="230" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><text x="50" y="86" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₁</text><text x="314" y="85" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text><line x1="60" y1="152" x2="240" y2="152" stroke="#0f172a" stroke-width="1.2"/><line x1="240" y1="152" x2="300" y2="152" stroke="#0f172a" stroke-width="1.2"/><line x1="60" y1="147" x2="60" y2="157" stroke="#0f172a" stroke-width="1.2"/><line x1="240" y1="147" x2="240" y2="157" stroke="#0f172a" stroke-width="1.2"/><line x1="300" y1="147" x2="300" y2="157" stroke="#0f172a" stroke-width="1.2"/><text x="150" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f₁</text><text x="270" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f₂</text></svg>
:::

Sur la figure, A₁B₁ est vu de O₁ sous l'angle θ et de O₂ sous l'angle θ′. Les triangles rectangles O₁A₁B₁ et O₂A₁B₁ donnent tan θ = A₁B₁/f₁ et tan θ′ = A₁B₁/f₂. Pour des angles petits, tan θ ≈ θ, d'où :

$$ G = θ′/θ = f₁/f₂ $$

::: exemple f₁ = 90 cm, f₂ = 1,5 cm, θ = 0,010 rad

1. L'image intermédiaire mesure A₁B₁ = f₁ θ = 90 × 0,010 = 0,90 cm.
2. À travers l'oculaire, θ′ = A₁B₁/f₂ = 0,90/1,5 = 0,60 rad.
3. G = θ′/θ = 60, et f₁/f₂ = 90/1,5 = 60 : les deux voies s'accordent.
4. 0,60 rad n'est plus très petit : la valeur de θ′ est alors approchée.

:::

::: piege
**Erreur : écrire G = f₂/f₁.** Le résultat serait inférieur à 1 : la lunette rapetisserait. La grande distance focale est celle de l'objectif, et elle est au numérateur.
:::

::: verifie
f₁ = 1,2 m et f₂ = 3,0 cm : quel grossissement ?

---

Dans la même unité : G = 120/3,0 = 40, sans unité.
:::

::: retenir
θ ≈ AB/d ; lunette afocale : G = θ′/θ = f₁/f₂.
:::

## 🎯 Le cercle oculaire

Si l'œil est trop loin de l'oculaire, une partie de la lumière passe à côté de la pupille.
Où la placer pour recevoir tout ce que l'objectif a capté ?

::: definition
**Cercle oculaire** — Image du bord circulaire de l'objectif donnée par l'oculaire. Toute la lumière entrée par l'objectif, venue des points observés, le traverse.
:::

::: figure En vert le faisceau du point sur l'axe, en bleu celui d'un point hors de l'axe : ils traversent tous deux le disque de centre C
<svg viewBox="0 0 420 162"><title>Cercle oculaire : le faisceau parallèle à l’axe et le faisceau incliné qui emplissent l’objectif se recoupent tous deux sur un petit disque de centre C, après l’oculaire</title><line x1="10" y1="80" x2="412" y2="80" stroke="#94a3b8" stroke-width="1.2"/><line x1="60" y1="38" x2="60" y2="122" stroke="#0f172a" stroke-width="2.4"/><polygon points="60,34 55,43 65,43" fill="#0f172a"/><polygon points="60,126 55,117 65,117" fill="#0f172a"/><line x1="300" y1="28" x2="300" y2="132" stroke="#0f172a" stroke-width="2.4"/><polygon points="300,24 295,33 305,33" fill="#0f172a"/><polygon points="300,136 295,127 305,127" fill="#0f172a"/><text x="60" y="29" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₁</text><text x="300" y="19" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₂</text><line x1="15" y1="50" x2="60" y2="50" stroke="#0f6e56" stroke-width="1.6"/><polygon points="41,50 34,46.9 34,53.1" fill="#0f6e56"/><line x1="60" y1="50" x2="300" y2="90" stroke="#0f6e56" stroke-width="1.6"/><polygon points="135.5,62.6 129.1,58.3 128,64.5" fill="#0f6e56"/><line x1="300" y1="90" x2="405" y2="90" stroke="#0f6e56" stroke-width="1.6"/><polygon points="387.5,90 380.5,86.8 380.5,93.2" fill="#0f6e56"/><line x1="15" y1="44" x2="60" y2="50" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="50,48.7 43.4,44.6 42.6,50.9" fill="#1d4ed8"/><line x1="60" y1="50" x2="300" y2="122" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="171.4,83.4 165.6,78.4 163.7,84.4" fill="#1d4ed8"/><line x1="300" y1="122" x2="405" y2="80" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="395.6,83.7 388,83.4 390.3,89.3" fill="#1d4ed8"/><line x1="15" y1="110" x2="60" y2="110" stroke="#0f6e56" stroke-width="1.6"/><polygon points="41,110 34,106.8 34,113.2" fill="#0f6e56"/><line x1="60" y1="110" x2="300" y2="70" stroke="#0f6e56" stroke-width="1.6"/><polygon points="135.5,97.4 128,95.5 129.1,101.7" fill="#0f6e56"/><line x1="300" y1="70" x2="405" y2="70" stroke="#0f6e56" stroke-width="1.6"/><polygon points="387.5,70 380.5,66.8 380.5,73.2" fill="#0f6e56"/><line x1="15" y1="104" x2="60" y2="110" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="50,108.7 43.4,104.6 42.6,110.9" fill="#1d4ed8"/><line x1="60" y1="110" x2="300" y2="102" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="171.5,106.3 164.4,103.4 164.6,109.7" fill="#1d4ed8"/><line x1="300" y1="102" x2="405" y2="60" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="395.6,63.7 388,63.4 390.3,69.3" fill="#1d4ed8"/><line x1="380" y1="70" x2="380" y2="90" stroke="#c2410c" stroke-width="4"/><text x="380" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="60" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">objectif</text><text x="365" y="132" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cercle oculaire</text></svg>
:::

Le centre C du cercle est l'image de O₁. On note Φ le diamètre de l'objectif et Φ_c celui du cercle. Les rayons verts dessinent deux triangles semblables de sommet F₂ : Φ_c/Φ = f₂/f₁. Les triangles de sommet O₂ donnent ensuite O₂C/O₁O₂ = Φ_c/Φ.

::: exemple f₁ = 75 cm, f₂ = 2,5 cm, Φ = 60 mm

1. C est l'image de O₁ : 1/O₂C = 1/f₂ + 1/O₂O₁, avec O₂O₁ = −77,5 cm.
2. 1/O₂C = 0,400 − 0,0129 = 0,3871 cm⁻¹, donc d_c = 2,58 cm.
3. Le grandissement de l'oculaire vaut en valeur absolue 2,58/77,5 = 1/30, soit f₂/f₁.
4. Φ_c = 60/30 = 2,0 mm : plus petit que la pupille, tout le faisceau peut entrer.

:::

::: piege
**Erreur : placer le cercle oculaire au foyer F′₂.** F′₂ est l'image d'un point à l'infini ; or l'objectif est à une distance finie de l'oculaire. C est un peu au-delà de F′₂.
:::

::: propriete
**Cercle oculaire en réglage afocal**

$$ Φ_c = (f₂/f₁) Φ $$

$$ O₂C = d_c = (f₂/f₁)(f₁ + f₂) $$
:::

::: verifie
Φ = 100 mm, G = 50, f₂ = 2,0 cm : diamètre du cercle oculaire et distance à l'oculaire ?

---

Φ_c = Φ/G = 2,0 mm ; d_c = (1/50)(100 + 2,0) = 2,04 cm.
:::

::: retenir
Cercle oculaire : image de l'objectif par l'oculaire ; Φ_c = Φ/G ; on y place l'œil.
:::

## 🔧 La mise au point : lunette non afocale

Un astronome passe la lunette à son ami : celui-ci tourne aussitôt la molette.
Que déplace-t-il, et pourquoi ?

La molette avance ou recule l'oculaire par rapport à l'objectif. L'image intermédiaire reste au foyer F′₁ ; c'est sa position par rapport à l'oculaire qui change.

::: figure A₁B₁ entre F₂ et O₂ : l'image définitive est virtuelle, à distance finie, du côté de l'objectif
<svg viewBox="0 0 380 180"><title>Oculaire avec l’image intermédiaire A1B1 entre le foyer objet et le centre : les rayons émergents, prolongés en pointillés, se coupent en B prime, image virtuelle agrandie</title><line x1="10" y1="68" x2="372" y2="68" stroke="#94a3b8" stroke-width="1.2"/><line x1="250" y1="20" x2="250" y2="116" stroke="#0f172a" stroke-width="2.4"/><polygon points="250,16 245,25 255,25" fill="#0f172a"/><polygon points="250,120 245,111 255,111" fill="#0f172a"/><text x="250" y="11" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₂</text><circle cx="190" cy="68" r="2.8" fill="#0f172a"/><text x="190" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₂</text><circle cx="310" cy="68" r="2.8" fill="#0f172a"/><text x="310" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F′₂</text><line x1="205" y1="68" x2="205" y2="88" stroke="#0f6e56" stroke-width="3"/><polygon points="205,91 201,83 209,83" fill="#0f6e56"/><text x="213" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁</text><text x="222" y="113" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><line x1="70" y1="68" x2="70" y2="148" stroke="#c2410c" stroke-width="3"/><polygon points="70,151 66,143 74,143" fill="#c2410c"/><text x="70" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A′</text><text x="70" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B′</text><line x1="70" y1="148" x2="205" y2="88" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="205" y1="88" x2="250" y2="68" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="230.7,76.6 223,76.5 225.6,82.3" fill="#1d4ed8"/><line x1="250" y1="68" x2="340" y2="28" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="298.2,46.6 290.5,46.5 293.1,52.3" fill="#1d4ed8"/><line x1="205" y1="88" x2="250" y2="88" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="231,88 224,84.8 224,91.2" fill="#1d4ed8"/><line x1="250" y1="88" x2="340" y2="58" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="298.3,71.9 290.7,71.1 292.7,77.1" fill="#1d4ed8"/><line x1="70" y1="148" x2="250" y2="88" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/></svg>
:::

::: exemple Image à 30 cm devant l'oculaire (f₁ = 75 cm, f₂ = 3,0 cm)

1. A′ est virtuelle : O₂A′ = −30 cm.
2. 1/O₂A₁ = 1/O₂A′ − 1/f₂ = −1/30 − 1/3,0 = −11/30 cm⁻¹.
3. O₂A₁ = −2,73 cm : A₁ est entre F₂ et O₂.
4. O₁O₂ = 75 + 2,73 = 77,73 cm, au lieu de 78 cm en afocal : l'oculaire s'est rapproché de 2,7 mm.

:::

::: piege
**Erreur : garder O₁O₂ = f₁ + f₂ pour tout observateur.** Cette longueur ne vaut que si l'image définitive est à l'infini.
:::

::: methode
1. Choisir la position de l'image définitive A′, là où l'observateur veut la voir ; elle doit être entre son P.P et son P.R.
2. L'œil étant supposé contre l'oculaire, écrire 1/O₂A′ − 1/O₂A₁ = 1/f₂ avec O₂A′ négatif pour une image devant l'oculaire.
3. En déduire O₂A₁, puis O₁O₂ = f₁ + |O₂A₁|.
:::

::: verifie
Un observateur veut une image à 25 cm avec un oculaire de f₂ = 5,0 cm. De combien rapproche-t-il l'oculaire depuis le réglage afocal ?

---

1/O₂A₁ = −1/25 − 1/5,0 = −0,24 cm⁻¹, donc |O₂A₁| = 4,17 cm : il le rapproche de 8,3 mm.
:::

::: retenir
Mise au point : l'oculaire place l'image définitive entre le P.P et le P.R de l'observateur.
:::

## 🌍 Lunette de Galilée et télescope

À travers une lunette astronomique, un bateau apparaît la coque en haut.
Comment obtenir une image droite, ou capter plus de lumière ?

::: definition
**Lunette de Galilée** — Objectif convergent et oculaire **divergent**. En réglage afocal, F′₁ et F₂ coïncident au-delà de l'oculaire : A₁B₁ est un objet virtuel pour L₂. L'image définitive est **droite**.

**Télescope** — Son objectif est un **miroir concave** ; un petit miroir renvoie la lumière vers l'oculaire. Sa grande ouverture convient aux astres peu lumineux.
:::

::: figure Lunette de Galilée : les rayons sont interceptés avant de se croiser en B₁ et ressortent inclinés dans le même sens qu'à l'entrée
<svg viewBox="0 0 320 142"><title>Lunette de Galilée afocale : les rayons qui allaient converger en B1 sont interceptés par un oculaire divergent et ressortent parallèles, inclinés dans le même sens qu’à l’entrée</title><line x1="10" y1="60" x2="312" y2="60" stroke="#94a3b8" stroke-width="1.2"/><line x1="40" y1="20" x2="40" y2="100" stroke="#0f172a" stroke-width="2.4"/><polygon points="40,16 35,25 45,25" fill="#0f172a"/><polygon points="40,104 35,95 45,95" fill="#0f172a"/><line x1="160" y1="18" x2="160" y2="102" stroke="#0f172a" stroke-width="2.4"/><polygon points="155,14 160,23 165,14" fill="#0f172a"/><polygon points="155,106 160,97 165,106" fill="#0f172a"/><text x="40" y="11" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₁</text><text x="160" y="9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L₂</text><line x1="8" y1="25.7" x2="40" y2="30" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="29.1,28.5 22.5,24.5 21.7,30.7" fill="#1d4ed8"/><line x1="40" y1="30" x2="160" y2="66" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="103.4,49 97.6,44 95.7,50" fill="#1d4ed8"/><line x1="160" y1="66" x2="220" y2="84" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="160" y1="66" x2="245" y2="100" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="227,92.8 221.7,87.3 219.3,93.1" fill="#1d4ed8"/><line x1="8" y1="55.7" x2="40" y2="60" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="29.1,58.5 22.5,54.5 21.7,60.7" fill="#1d4ed8"/><line x1="40" y1="60" x2="160" y2="76" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="103.5,68.5 96.9,64.4 96.1,70.7" fill="#1d4ed8"/><line x1="160" y1="76" x2="220" y2="84" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="160" y1="76" x2="245" y2="110" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="227,102.8 221.7,97.3 219.3,103.1" fill="#1d4ed8"/><line x1="8" y1="85.7" x2="40" y2="90" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="29.1,88.5 22.5,84.5 21.7,90.7" fill="#1d4ed8"/><line x1="40" y1="90" x2="160" y2="86" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="103.5,87.9 96.4,85 96.6,91.3" fill="#1d4ed8"/><line x1="160" y1="86" x2="220" y2="84" stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="5 4"/><line x1="160" y1="86" x2="245" y2="120" stroke="#1d4ed8" stroke-width="1.6"/><polygon points="227,112.8 221.7,107.3 219.3,113.1" fill="#1d4ed8"/><circle cx="220" cy="60" r="2.8" fill="#0f172a"/><text x="232" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F′₁ = F₂</text><line x1="220" y1="60" x2="220" y2="84" stroke="#0f6e56" stroke-width="2.4" stroke-dasharray="5 4"/><text x="232" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text></svg>
:::

::: exemple Pourquoi l'image est droite

1. L'objectif ferait converger en B₁, sous l'axe, les rayons venus d'un point B situé au-dessus de l'axe.
2. L'oculaire les intercepte avant. Le foyer objet F₂ d'une lentille divergente est après elle : on l'amène en F′₁, donc B₁ est dans le plan focal objet.
3. Les rayons sortent alors parallèles entre eux, dans la direction O₂B₁, celle du rayon non dévié.
4. Ils descendent, comme à l'entrée : l'œil voit B du même côté qu'à l'œil nu, l'image est droite.

:::

::: piege
**Erreur : additionner les distances focales, comme dans la lunette astronomique.** Ce serait placer l'oculaire après F′₁. Dans la lunette de Galilée, il est avant F′₁, comme le montre la figure.
:::

::: verifie
On veut photographier une galaxie à peine visible. Vaut-il mieux une petite lunette ou un télescope à large miroir ?

---

Le télescope : son miroir de grand diamètre recueille plus de lumière venue de l'astre.
:::

::: retenir
Galilée : oculaire divergent placé avant F′₁, image droite ; télescope : objectif à miroir concave.
:::

> 🏆 Tu sais corriger un œil et régler une lunette : le ciel est à toi.
