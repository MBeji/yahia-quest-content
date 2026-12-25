# ⚡ Puissance et énergie électrique : ce que consomme un appareil

> 💡 «Une plaque de réchaud et un fer à souder reçoivent la même tension du secteur. Pourtant l'un chauffe bien plus que l'autre : la puissance fait la différence.»

Sur une plaque chauffante, un radiateur ou une lampe, le fabricant inscrit des nombres suivis de V, A ou W. Ce chapitre apprend à les lire, à calculer la puissance et l'énergie mises en jeu, à comprendre le compteur de la maison et à protéger un circuit. Sept notions s'enchaînent : les conditions nominales, la puissance, le wattmètre, l'énergie, le compteur, l'effet Joule et le fusible.

## 🔆 Les conditions nominales d'un appareil

Sur le culot d'une lampe, on lit **6 V-5 W**. On l'alimente successivement sous 3 V, 6 V puis 8 V en courant continu, et on relève l'intensité à chaque essai.
La lampe reçoit-elle toujours les 5 W inscrits sur son culot ?

::: definition
**Conditions nominales** — Ce sont les conditions de fonctionnement prévues par le fabricant. La tension à appliquer est la **tension nominale** Uₙ, et la puissance alors reçue est la **puissance nominale**.
:::

::: figure La même lampe 6 V-5 W : éclat pâle sous 3 V, normal sous 6 V, très vif sous 8 V
<svg viewBox="0 0 360 196"><title>Une même lampe 6 V-5 W sous trois tensions</title>
<circle cx="65" cy="62" r="22" fill="#facc15" opacity="0.25"/>
<circle cx="65" cy="62" r="22" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M49.4 46.4 L80.6 77.6 M80.6 46.4 L49.4 77.6" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="180" cy="62" r="22" fill="#facc15" opacity="0.65"/>
<circle cx="180" cy="62" r="22" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M164.4 46.4 L195.6 77.6 M195.6 46.4 L164.4 77.6" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M208.0 62.0 L218.0 62.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M199.8 81.8 L206.9 88.9" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M180.0 90.0 L180.0 100.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M160.2 81.8 L153.1 88.9" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M152.0 62.0 L142.0 62.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M160.2 42.2 L153.1 35.1" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M180.0 34.0 L180.0 24.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M199.8 42.2 L206.9 35.1" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="295" cy="62" r="22" fill="#facc15" opacity="1"/>
<circle cx="295" cy="62" r="22" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M279.4 46.4 L310.6 77.6 M310.6 46.4 L279.4 77.6" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M323.0 62.0 L341.0 62.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M319.2 76.0 L334.8 85.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M309.0 86.2 L318.0 101.8" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M295.0 90.0 L295.0 108.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M281.0 86.2 L272.0 101.8" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M270.8 76.0 L255.2 85.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M267.0 62.0 L249.0 62.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M270.8 48.0 L255.2 39.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M281.0 37.8 L272.0 22.2" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M295.0 34.0 L295.0 16.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M309.0 37.8 L318.0 22.2" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M319.2 48.0 L334.8 39.0" fill="none" stroke="#b45309" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="65" y="128" text-anchor="middle" fill="#0f172a" font-size="13">U = 3 V</text>
<text x="65" y="146" text-anchor="middle" fill="#0f172a" font-size="13">I = 0,35 A</text>
<text x="65" y="164" text-anchor="middle" fill="#0f172a" font-size="13">U·I = 1,05 W</text>
<text x="65" y="188" text-anchor="middle" fill="#0f6e56" font-size="13">sous-tension</text>
<text x="180" y="128" text-anchor="middle" fill="#0f172a" font-size="13">U = 6 V</text>
<text x="180" y="146" text-anchor="middle" fill="#0f172a" font-size="13">I = 0,83 A</text>
<text x="180" y="164" text-anchor="middle" fill="#0f172a" font-size="13">U·I ≈ 5 W</text>
<text x="180" y="188" text-anchor="middle" fill="#0f6e56" font-size="13">nominale</text>
<text x="295" y="128" text-anchor="middle" fill="#0f172a" font-size="13">U = 8 V</text>
<text x="295" y="146" text-anchor="middle" fill="#0f172a" font-size="13">I = 1 A</text>
<text x="295" y="164" text-anchor="middle" fill="#0f172a" font-size="13">U·I = 8 W</text>
<text x="295" y="188" text-anchor="middle" fill="#0f6e56" font-size="13">surtension</text>
</g>
</svg>
:::

Sur la figure, le produit U·I inscrit sous chaque lampe ne vaut environ 5 W que sous la tension nominale de 6 V.

| Tension U | Intensité I | Produit U·I | Éclat | Situation |
| --------- | ----------- | ----------- | ----- | --------- |
| 3 V | 0,35 A | 1,05 W | pâle | sous-tension |
| 6 V | 0,83 A | environ 5 W | normal | conditions nominales |
| 8 V | 1 A | 8 W | vif | surtension |

::: exemple Comparer les trois essais à l'indication du fabricant
1. À 6 V : U·I = 6 × 0,83 = 4,98 W, soit environ 5 W. On retrouve la puissance inscrite, car la lampe est sous sa tension nominale.
2. À 3 V : U·I = 3 × 0,35 = 1,05 W. La tension est inférieure à Uₙ, donc la lampe reçoit moins que sa puissance nominale.
3. À 8 V : U·I = 8 × 1 = 8 W. La tension est supérieure à Uₙ, donc la lampe reçoit plus que sa puissance nominale.

:::

::: piege
**Erreur : « la lampe porte 5 W, elle reçoit donc toujours 5 W ».** L'inscription tente, parce qu'elle est gravée sur la lampe et ne change pas. Elle ne décrit pourtant qu'un fonctionnement : celui sous la tension nominale. Sous 3 V, la même lampe ne reçoit que 1,05 W.
:::

::: propriete
**Sous-tension et surtension.** Si U est inférieure à Uₙ, l'appareil est en **sous-tension** : la puissance reçue est inférieure à la puissance nominale (la lampe est pâle, le moteur tourne plus lentement). Si U est supérieure à Uₙ, il est en **surtension** : la puissance reçue est plus grande (la lampe est très vive, le moteur tourne plus vite) et sa durée de vie est écourtée.
Cas limite : le fabricant donne parfois une tension maximale U_max, à ne jamais dépasser ; il lui correspond une puissance maximale 𝒫_max.
:::

::: verifie À toi : une lampe de voiture
Valeurs d'illustration : une lampe de feu arrière marquée 12 V-15 W est branchée sur une batterie de 6 V. Dans quelle situation se trouve-t-elle, et son éclat est-il normal ?

---

La tension appliquée, 6 V, est inférieure à la tension nominale de 12 V : la lampe est en sous-tension. Elle reçoit moins de 15 W, donc son éclat est pâle.

:::

::: retenir
Un appareil ne reçoit sa puissance nominale que sous sa tension nominale : en dessous il reçoit moins, au-dessus il reçoit plus.
:::

## ⚡ La puissance électrique reçue

Un fer à souder porte sur son élément chauffant l'indication **220 V-60 W**. On veut connaître le courant qu'il appelle lorsqu'il fonctionne normalement.
Comment relier la puissance à la tension et à l'intensité ?

::: definition
**Puissance électrique** — En courant continu, la puissance électrique reçue par un appareil alimenté sous une tension U et traversé par un courant d'intensité I est le produit :

**𝒫 = U·I**

𝒫 s'exprime en watt (W), U en volt (V) et I en ampère (A).
:::

La puissance est proportionnelle à la tension et proportionnelle à l'intensité. Le tableau ci-dessous donne les multiples et sous-multiples utiles.

| Unité | Symbole | Valeur en watt |
| ----- | ------- | -------------- |
| mégawatt | MW | 10⁶ W |
| kilowatt | kW | 10³ W |
| milliwatt | mW | 10⁻³ W |
| microwatt | µW | 10⁻⁶ W |

::: exemple Le courant nominal du fer à souder
Données : Uₙ = 220 V et 𝒫 = 60 W.

1. On écrit la relation 𝒫 = U·I, car elle lie les trois grandeurs de l'énoncé.
2. On isole l'inconnue : I = 𝒫 / U, puisque c'est l'intensité que l'on cherche.
3. On calcule : I = 60 / 220 ≈ 0,273 A.
4. On vérifie l'ordre de grandeur : 220 V × 0,273 A ≈ 60 W. Un fer de petite puissance appelle bien un courant faible.

:::

Pour les appareils qui portent seulement une intensité et une tension de service, le même produit donne la puissance nominale : on la calcule au lieu de la lire.

::: piege
**Erreur : multiplier ou diviser à l'envers.** Écrire I = 𝒫 × U ou 𝒫 = U / I tente quand on manipule trois lettres de mémoire. Repartir toujours de 𝒫 = U·I, puis isoler : I = 𝒫 / U et U = 𝒫 / I. Un contrôle rapide consiste à recalculer U·I avec le résultat.
:::

::: propriete
**Validité de 𝒫 = U·I.** La relation est valable en courant continu quel que soit l'appareil (éclairage, chauffage, moteur). Avec le courant du secteur, elle reste exacte pour les appareils de chauffage et les lampes à incandescence.
Cas limite : pour les moteurs et les transformateurs alimentés par le secteur, elle devient approximative ; la puissance réellement consommée reste proche de U·I, et c'est pourquoi on exprime parfois ce produit en **voltampère** (VA).
:::

::: verifie À toi : une diode électroluminescente
Une diode LED fonctionne sous 1,8 V et laisse passer 20 mA. Quelle puissance reçoit-elle, en watt puis en milliwatt ?

---

On convertit d'abord l'intensité : 20 mA = 0,020 A. Puis 𝒫 = U·I = 1,8 × 0,020 = 0,036 W, soit 36 mW. Sans la conversion, on trouverait 36 W, mille fois trop.

:::

::: retenir
En courant continu, 𝒫 = U·I, avec 𝒫 en watt, U en volt et I en ampère.
:::

## 🧭 Mesurer la puissance avec un wattmètre

Pour vérifier la puissance d'une lampe de 12 V-18 W, il faut en principe deux mesures, la tension et l'intensité, puis une multiplication.
Existe-t-il un appareil qui affiche directement la puissance ?

::: definition
**Wattmètre** — C'est l'appareil qui mesure directement la puissance consommée par un récepteur. Il mesure la tension et l'intensité, effectue leur produit et affiche le résultat sur un cadran gradué en watt.
:::

::: figure Le wattmètre W : ses bornes I sont sur le fil qui mène à la lampe L, ses bornes U (en bleu) sont reliées de part et d'autre de la lampe ; G est le générateur
<svg viewBox="0 0 360 222"><title>Branchement d'un wattmètre sur une lampe</title>
<path d="M40 104 V60 H125" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M215 60 H310 V114" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M310 146 V200 H40 V136" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="125" y="40" width="90" height="60" rx="6" fill="#ecfdf5" stroke="#0f172a" stroke-width="2"/>
<circle cx="170" cy="70" r="18" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M150 100 V200" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M190 100 V126 H260 V60" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="40" cy="120" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<circle cx="310" cy="130" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><path d="M298.7 118.7 L321.3 141.3 M321.3 118.7 L298.7 141.3" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="125" cy="60" r="3.5" fill="#0f172a"/>
<circle cx="215" cy="60" r="3.5" fill="#0f172a"/>
<circle cx="150" cy="100" r="3.5" fill="#0f172a"/>
<circle cx="190" cy="100" r="3.5" fill="#0f172a"/>
<circle cx="150" cy="200" r="3.5" fill="#0f172a"/>
<circle cx="260" cy="60" r="3.5" fill="#0f172a"/>
<g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="170" y="75" text-anchor="middle" fill="#0f172a" font-size="15">W</text>
<text x="40" y="125" text-anchor="middle" fill="#0f172a" font-size="13">G</text>
<text x="113" y="50" text-anchor="middle" fill="#0f172a" font-size="13">I</text>
<text x="227" y="50" text-anchor="middle" fill="#0f172a" font-size="13">I</text>
<text x="138" y="117" text-anchor="middle" fill="#1d4ed8" font-size="13">U</text>
<text x="204" y="117" text-anchor="middle" fill="#1d4ed8" font-size="13">U</text>
<text x="338" y="135" text-anchor="middle" fill="#0f172a" font-size="13">L</text>
</g>
</svg>
:::

Sur la figure, le courant de la lampe traverse le wattmètre par les deux bornes I (branchement en série), tandis que les deux bornes U prennent la tension entre les bornes de la lampe (branchement en dérivation).

::: exemple Contrôler la lampe 12 V-18 W
Valeurs d'illustration relevées sous la tension nominale : U = 12,0 V, I = 1,49 A, et le wattmètre indique 17,9 W.

1. On calcule le produit des deux lectures : U·I = 12,0 × 1,49 = 17,88 W.
2. On compare à l'affichage : 17,9 W et 17,88 W s'accordent à la précision des appareils, car le wattmètre effectue lui-même ce produit.
3. On compare à l'indication du fabricant : 17,9 W est très proche de 18 W, puisque la lampe est sous sa tension nominale.
4. On retrouve l'intensité nominale attendue : Iₙ = 18 / 12 = 1,5 A.

:::

::: piege
**Erreur : brancher le wattmètre comme un appareil à deux bornes.** On pense au voltmètre et on met le wattmètre entier en dérivation, ou à l'ampèremètre et on le met entier en série. Le wattmètre a **quatre** bornes : deux pour l'intensité, à mettre en série avec le récepteur, et deux pour la tension, à mettre en dérivation à ses bornes.
:::

::: methode
**Brancher un wattmètre.** Repérer d'abord les bornes d'intensité et les bornes de tension, choisir des calibres supérieurs aux valeurs attendues, ouvrir le circuit pour insérer l'entrée intensité en série, puis relier l'entrée tension aux deux bornes du récepteur. Faire vérifier le montage avant de fermer le circuit.
Cas limite : la puissance lue est celle du récepteur placé entre les bornes de tension, pas celle de tout le montage.
:::

::: verifie À toi : la lampe 24 V-55 W
On place cette lampe sous 24 V et on la mesure au wattmètre. Quelle indication approximative attends-tu, et quelle intensité traverse la lampe ?

---

Sous sa tension nominale, la lampe reçoit sa puissance nominale : le wattmètre doit indiquer environ 55 W. Comme 𝒫 = U·I, l'intensité vaut I = 55 / 24 ≈ 2,29 A.

:::

::: retenir
Le wattmètre mesure directement la puissance : entrée intensité en série, entrée tension en dérivation.
:::

## 🔋 L'énergie électrique consommée

Deux lampes, l'une de 100 W, l'autre de 200 W, restent allumées pendant plusieurs heures. La ligne de la STEG joue le rôle du générateur et fournit l'énergie qu'elles consomment.
De quoi dépend cette énergie, et comment la calculer ?

::: definition
**Énergie électrique** — L'énergie Eₑ consommée par une portion de circuit est proportionnelle à la durée Δt de fonctionnement ; la constante de proportionnalité est la puissance 𝒫 mise en jeu :

**Eₑ = 𝒫·Δt = U·I·Δt**

:::

::: figure Deux droites passant par l'origine : à durée égale, la lampe de 200 W consomme deux fois plus que celle de 100 W
<svg viewBox="0 0 340 250"><title>Énergie consommée en fonction de la durée pour deux lampes</title>
<path d="M119.0 208 V38.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M184.0 208 V38.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M249.0 208 V38.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M314.0 208 V38.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M54 165.5 H314.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M54 123.0 H314.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M54 80.5 H314.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M54 38.0 H314.0" fill="none" stroke="#cbd5e1" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M54 24.0 V208 H328.0" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M54 16.0 L50 26.0 L58 26.0 Z M336.0 208 L326.0 204 L326.0 212 Z" fill="#0f172a"/>
<path d="M54 208 L314.0 38.0" fill="none" stroke="#c2410c" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="119.0" cy="165.5" r="3" fill="#c2410c"/>
<circle cx="184.0" cy="123.0" r="3" fill="#c2410c"/>
<circle cx="249.0" cy="80.5" r="3" fill="#c2410c"/>
<circle cx="314.0" cy="38.0" r="3" fill="#c2410c"/>
<path d="M54 208 L314.0 123.0" fill="none" stroke="#1d4ed8" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="119.0" cy="186.8" r="3" fill="#1d4ed8"/>
<circle cx="184.0" cy="165.5" r="3" fill="#1d4ed8"/>
<circle cx="249.0" cy="144.2" r="3" fill="#1d4ed8"/>
<circle cx="314.0" cy="123.0" r="3" fill="#1d4ed8"/>
<g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="54.0" y="225" text-anchor="middle" fill="#0f172a" font-size="12">0</text>
<text x="119.0" y="225" text-anchor="middle" fill="#0f172a" font-size="12">1</text>
<text x="184.0" y="225" text-anchor="middle" fill="#0f172a" font-size="12">2</text>
<text x="249.0" y="225" text-anchor="middle" fill="#0f172a" font-size="12">3</text>
<text x="314.0" y="225" text-anchor="middle" fill="#0f172a" font-size="12">4</text>
<text x="46" y="169.5" text-anchor="end" fill="#0f172a" font-size="12">200</text>
<text x="46" y="127.0" text-anchor="end" fill="#0f172a" font-size="12">400</text>
<text x="46" y="84.5" text-anchor="end" fill="#0f172a" font-size="12">600</text>
<text x="46" y="42.0" text-anchor="end" fill="#0f172a" font-size="12">800</text>
<text x="64" y="20.0" text-anchor="start" fill="#0f172a" font-size="13">Eₑ (Wh)</text>
<text x="314.0" y="242" text-anchor="end" fill="#0f172a" font-size="13">Δt (h)</text>
<text x="223.0" y="72.0" text-anchor="middle" fill="#c2410c" font-size="13">200 W</text>
<text x="275.0" y="154.9" text-anchor="middle" fill="#1d4ed8" font-size="13">100 W</text>
</g>
</svg>
:::

Sur la figure, chaque droite a pour coefficient directeur la puissance de la lampe : la droite la plus pentue est celle de la puissance la plus grande.

| Grandeurs choisies | Unité obtenue pour Eₑ |
| ------------------ | --------------------- |
| 𝒫 en W, Δt en s | joule (J) |
| 𝒫 en W, Δt en h | wattheure (Wh) |
| U en V, I en A, Δt en s | joule (J) |

Le joule est l'unité légale d'énergie du Système International. Un wattheure vaut 1 W pendant 3600 s, soit **1 Wh = 3600 J**, et 1 kWh = 1000 Wh = 3,6·10⁶ J. On peut aussi écrire 𝒫 = Eₑ / Δt : la puissance est un débit d'énergie entre le générateur et le récepteur, et **1 watt = 1 joule par seconde**.

::: exemple Le four électrique
Données : plaque 220 V-1500 W ; le four reste allumé 32 minutes. Au tarif du manuel, la STEG facture le kWh 116 millimes, toutes taxes comprises.

1. En joules, la durée se met en secondes : Δt = 32 × 60 = 1920 s, car le watt est un joule par seconde.
2. Eₑ = 𝒫·Δt = 1500 × 1920 = 2 880 000 J, soit 2,88·10⁶ J.
3. En kWh, on prend 𝒫 = 1,5 kW et Δt = 32/60 h : Eₑ = 1,5 × 32/60 = 0,8 kWh. Contrôle : 0,8 × 3,6·10⁶ = 2,88·10⁶ J.
4. Le coût d'une heure de cuisson vient de l'énergie d'une heure : 1,5 kW × 1 h = 1,5 kWh, soit 1,5 × 116 = 174 millimes.

:::

::: piege
**Erreur : confondre puissance et énergie.** On dit volontiers que l'appareil « le plus puissant consomme le plus ». La puissance (en watt) dit à quel rythme l'énergie est consommée ; l'énergie (en J ou en Wh) dépend aussi de la durée. Un appareil peu puissant qui fonctionne longtemps peut consommer davantage qu'un appareil puissant utilisé quelques minutes.
:::

::: propriete
**Choisir les unités.** La relation Eₑ = 𝒫·Δt impose des unités cohérentes : avec des watts, des secondes donnent des joules et des heures donnent des wattheures.
Cas limite : un appareil en **veille** consomme encore ; une durée très longue rend sa consommation loin d'être négligeable, et il vaut mieux l'éteindre.
:::

::: verifie À toi : le distillateur
Un distillateur de 2,5 kW met environ 9 minutes à porter son eau à l'ébullition. Calcule l'énergie consommée en joules puis en wattheures.

---

Δt = 9 × 60 = 540 s, donc Eₑ = 2500 × 540 = 1 350 000 J, soit 1,35·10⁶ J. En wattheures, Eₑ = 2500 × 9/60 = 375 Wh. Les deux résultats concordent : 375 × 3600 = 1 350 000.

:::

::: retenir
Eₑ = 𝒫·Δt = U·I·Δt, avec 1 Wh = 3600 J et 1 kWh = 1000 Wh.
:::

## 🔢 Le compteur domestique et la facture

Un compteur à disque porte l'inscription **c = 2 Wh/tr** sous son disque d'aluminium. Quand on allume une lampe, le disque se met à tourner ; avec deux lampes, il tourne plus vite.
Comment lire sur ce disque l'énergie consommée ?

::: definition
**Constante du compteur** — La constante c (parfois notée k) est l'énergie consommée lorsque le disque fait un tour complet. Pour n tours :

**Eₑ = n·c**

:::

::: figure La ligne 220 V traverse le compteur puis le disjoncteur avant d'alimenter les appareils, branchés en dérivation
<svg viewBox="0 0 350 215"><title>Ligne, compteur, disjoncteur et appareils en dérivation</title>
<path d="M10 60 H60" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M10 150 H60" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="60" y="35" width="90" height="140" rx="6" fill="#f1f5f9" stroke="#0f172a" stroke-width="2"/>
<rect x="73" y="48" width="64" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
<ellipse cx="105" cy="105" rx="34" ry="11" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.5"/>
<rect x="124" y="108" width="9" height="6" fill="#dc2626"/>
<path d="M150 60 H180" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M150 150 H180" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="180" y="40" width="40" height="130" rx="4" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M220 60 H320 V89" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M220 150 H320 V121" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M260 60 V89" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M260 121 V150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="260" cy="60" r="3.5" fill="#0f172a"/>
<circle cx="260" cy="150" r="3.5" fill="#0f172a"/>
<circle cx="260" cy="105" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><path d="M248.7 93.7 L271.3 116.3 M271.3 93.7 L248.7 116.3" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="320" cy="105" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><path d="M308.7 93.7 L331.3 116.3 M331.3 93.7 L308.7 116.3" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="30" y="48" text-anchor="middle" fill="#0f172a" font-size="13">220 V</text>
<text x="105" y="65" text-anchor="middle" fill="#0f172a" font-size="12">0 7 8 6 4</text>
<text x="105" y="135" text-anchor="middle" fill="#0f172a" font-size="13">kWh</text>
<text x="105" y="160" text-anchor="middle" fill="#0f172a" font-size="11">c = 2 Wh/tr</text>
<text x="105" y="197" text-anchor="middle" fill="#0f172a" font-size="13">compteur</text>
<text x="200" y="197" text-anchor="middle" fill="#0f172a" font-size="13">disjoncteur</text>
<text x="290" y="197" text-anchor="middle" fill="#0f172a" font-size="13">appareils</text>
</g>
</svg>
:::

Sur la figure, tout le courant des appareils traverse le compteur : son disque, repéré par une marque rouge, tourne d'autant plus vite que la puissance demandée est grande, et son totaliseur affiche l'énergie en kilowattheures.

::: exemple Retrouver la puissance d'une lampe
Valeurs d'illustration : une lampe seule allumée, le disque fait 25 tours en 30 minutes, avec c = 2 Wh/tr.

1. On compte l'énergie : Eₑ = n·c = 25 × 2 = 50 Wh, car chaque tour vaut 2 Wh.
2. On met la durée en heures : Δt = 30 min = 0,5 h, pour rester cohérent avec les wattheures.
3. On en déduit la puissance : 𝒫 = Eₑ / Δt = 50 / 0,5 = 100 W.
4. On vérifie : une lampe de 100 W allumée une demi-heure consomme bien 50 Wh.

:::

La STEG établit la facture à partir des **index**, c'est-à-dire des nombres lus au totaliseur. La consommation est la différence entre le nouvel index et l'ancien : sur une facture de 2004, 7864 − 7128 = 736 kWh. Le montant de la consommation, calculé avec des prix par tranches, s'ajoute à des frais fixes et à des taxes.

::: piege
**Erreur : prendre le dernier index pour la consommation.** L'index affiché au totaliseur ne repart pas de zéro : il augmente toujours. Le nombre 7864 n'est pas l'énergie consommée pendant la période ; il faut lui retrancher l'ancien index 7128.
:::

::: methode
**Exploiter un compteur.** Avec le disque : compter les tours n, multiplier par c, puis diviser par la durée en heures pour obtenir la puissance. Avec les index : soustraire l'ancien au nouveau pour obtenir l'énergie en kWh, puis multiplier par le prix du kWh.
Cas limite : si tous les appareils sont débranchés, le disque est à l'arrêt ; la consommation n'augmente alors plus.
:::

::: verifie À toi : cinq tours en trois minutes
Valeurs d'illustration : un compteur de constante c = 2 Wh/tr fait 5 tours en 3 minutes avec un seul appareil allumé. Quelle est la puissance de cet appareil ?

---

Eₑ = 5 × 2 = 10 Wh et Δt = 3 min = 0,05 h. Donc 𝒫 = 10 / 0,05 = 200 W.

:::

::: retenir
Au compteur, Eₑ = n·c ; sur la facture, la consommation est le nouvel index moins l'ancien.
:::

## 🔥 L'effet Joule et les deux familles de récepteurs

Après quelques minutes de marche, le carter d'un moteur électrique est chaud, alors que son rôle est de produire un mouvement.
D'où vient cette chaleur, et que devient le reste de l'énergie reçue ?

::: definition
**Effet Joule** — On appelle effet Joule la transformation de l'énergie électrique en chaleur dans les conducteurs. Il accompagne le passage du courant dans tout conducteur.
:::

::: figure Le radiateur transforme l'énergie reçue en chaleur ; le moteur en donne surtout sous forme de mouvement, avec une perte en chaleur
<svg viewBox="0 0 360 212"><title>Chaînes d'énergie d'un radiateur et d'un moteur</title>
<rect x="115" y="30" width="100" height="44" rx="8" fill="#fef3c7" stroke="#0f172a" stroke-width="2"/>
<rect x="115" y="130" width="100" height="44" rx="8" fill="#dbeafe" stroke="#0f172a" stroke-width="2"/>
<path d="M20 52 L107.0 52.0" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M115 52 L104.0 57.0 L104.0 47.0 Z" fill="#0f172a"/>
<path d="M215 52 L302.0 52.0" fill="none" stroke="#c2410c" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M310 52 L299.0 57.0 L299.0 47.0 Z" fill="#c2410c"/>
<path d="M20 152 L107.0 152.0" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M115 152 L104.0 157.0 L104.0 147.0 Z" fill="#0f172a"/>
<path d="M215 142 L302.3 118.1" fill="none" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M310 116 L300.7 123.7 L298.1 114.1 Z" fill="#1d4ed8"/>
<path d="M215 162 L302.3 185.9" fill="none" stroke="#c2410c" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M310 188 L298.1 189.9 L300.7 180.3 Z" fill="#c2410c"/>
<g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="165" y="20" text-anchor="middle" fill="#0f6e56" font-size="13">récepteur passif</text>
<text x="165" y="57" text-anchor="middle" fill="#0f172a" font-size="13">radiateur</text>
<text x="64" y="42" text-anchor="middle" fill="#0f172a" font-size="12">électrique</text>
<text x="268" y="42" text-anchor="middle" fill="#c2410c" font-size="12">chaleur</text>
<text x="165" y="120" text-anchor="middle" fill="#0f6e56" font-size="13">récepteur actif</text>
<text x="165" y="157" text-anchor="middle" fill="#0f172a" font-size="13">moteur</text>
<text x="64" y="142" text-anchor="middle" fill="#0f172a" font-size="12">électrique</text>
<text x="316" y="108" text-anchor="middle" fill="#1d4ed8" font-size="12">mouvement</text>
<text x="316" y="204" text-anchor="middle" fill="#c2410c" font-size="12">chaleur</text>
</g>
</svg>
:::

Sur la figure, chaque flèche sortante représente une forme d'énergie produite : une seule pour le radiateur, deux pour le moteur, dont la chaleur due à l'effet Joule.

| Appareil | Formes d'énergie produites | Famille |
| -------- | -------------------------- | ------- |
| radiateur, fer à repasser, fer à souder | chaleur | récepteur passif |
| lampe à incandescence | lumière et chaleur | récepteur passif |
| moteur, perceuse | mouvement et chaleur | récepteur actif |
| sèche-cheveux | chaleur et mouvement de l'air | récepteur actif |
| électrolyseur, batterie en charge | énergie chimique et chaleur | récepteur actif |

::: exemple Classer une perceuse et un fer à repasser
1. On liste ce que produit la perceuse : un mouvement de rotation, et de la chaleur dans ses bobinages.
2. On conclut : comme une partie de l'énergie devient de l'énergie mécanique, une forme autre que la chaleur ou la lumière, la perceuse est un récepteur actif.
3. On liste ce que produit le fer à repasser : uniquement de la chaleur, par effet Joule.
4. On conclut : toute l'énergie reçue devient chaleur, le fer est un récepteur passif.

:::

L'effet Joule est recherché dans les appareils de chauffage. Ailleurs il est gênant : la lampe à filament de tungstène, porté à 2500 °C, chauffe fortement l'air ; dans un moteur, il faut des ailettes et un ventilateur pour éviter la fusion des bobinages ; les transistors de puissance et les microprocesseurs ont des radiateurs métalliques.

::: piege
**Erreur : croire qu'un récepteur actif ne chauffe pas.** Le mot « actif » fait penser que toute l'énergie part en mouvement. Or l'effet Joule se produit dans tout conducteur parcouru par un courant : le moteur chauffe aussi. Ce qui le distingue d'un récepteur passif, c'est qu'il fournit en plus une autre forme d'énergie, mécanique ou chimique.
:::

::: propriete
**Récepteurs passifs et actifs.** Un récepteur **passif** transforme l'énergie électrique reçue en chaleur (et, pour une lampe, en lumière). Un récepteur **actif** en transforme une partie ou la totalité en une forme d'énergie autre que la chaleur ou la lumière.
Cas limite : la lampe à incandescence donne chaleur et lumière, et se range parmi les récepteurs passifs.
:::

::: verifie À toi : ventilateur et radiateur
Dans quelle famille ranges-tu un ventilateur et un radiateur électrique ? Justifie à partir des formes d'énergie produites.

---

Le ventilateur met l'air en mouvement : il produit de l'énergie mécanique, en plus d'une chaleur par effet Joule ; c'est un récepteur actif. Le radiateur transforme l'énergie reçue en chaleur ; c'est un récepteur passif.

:::

::: retenir
L'effet Joule transforme l'énergie électrique en chaleur ; un récepteur actif fournit en plus une autre forme d'énergie que la chaleur ou la lumière.
:::

## 🛡️ Le fusible, protection du circuit

Une prise ordinaire ne doit pas laisser passer un courant trop fort. Il faut un composant qui interrompe le circuit tout seul si l'intensité devient trop grande.
Comment utiliser l'effet Joule pour protéger un appareil ?

::: definition
**Fusible** — Un fusible contient un fil conducteur calibré qui fond, par effet Joule, quand l'intensité qui le traverse dépasse une valeur connue à l'avance, appelée **calibre**. Le circuit est alors coupé.
:::

::: figure Une prise protégée : le fusible est en série entre l'un des conducteurs de la ligne et une borne de la prise
<svg viewBox="0 0 350 205"><title>Fusible placé en série dans une prise</title>
<path d="M20 60 H100" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M160 60 H250 V85" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="100" y="48" width="60" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<path d="M100 60 H160" fill="none" stroke="#c2410c" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M20 170 H250 V145" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="220" y="78" width="60" height="74" rx="10" fill="none" stroke="#475569" stroke-width="2" stroke-dasharray="5 4"/>
<circle cx="250" cy="92" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<circle cx="250" cy="138" r="7" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<circle cx="20" cy="60" r="3.5" fill="#0f172a"/>
<circle cx="20" cy="170" r="3.5" fill="#0f172a"/>
<g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="46" y="118" text-anchor="middle" fill="#0f172a" font-size="13">ligne 220 V</text>
<text x="130" y="36" text-anchor="middle" fill="#0f172a" font-size="13">fusible</text>
<text x="315" y="120" text-anchor="middle" fill="#0f172a" font-size="13">prise</text>
</g>
</svg>
:::

Sur la figure, tout le courant qui sort de la prise passe d'abord par le fusible, dont le symbole est un rectangle traversé par le fil. Les calibres varient avec l'usage : 10 A pour une prise ordinaire, 250 mA pour un appareil électronique ; on trouve aussi des fusibles miniatures sous verre et des fusibles de voiture.

::: exemple Choisir le fusible d'un radiateur
Valeurs d'illustration : radiateur 2000 W sous 220 V ; fusibles disponibles de 5 A, 10 A et 16 A.

1. On calcule l'intensité normale : I = 𝒫 / U = 2000 / 220 ≈ 9,09 A.
2. On écarte 5 A : le fil fondrait dès la mise en marche, car 9,09 A dépasse 5 A.
3. On retient 10 A : parmi les calibres disponibles, c'est le plus petit qui dépasse l'intensité normale.
4. On écarte 16 A : le fusible laisserait passer, sans couper, un courant bien plus fort que l'intensité normale ; la protection serait moins bonne.

:::

::: piege
**Erreur : placer le fusible en dérivation.** En dérivation, le courant de l'appareil ne passe pas par le fusible : sa fusion ne protégerait pas l'appareil, qui resterait alimenté. Pire, relier ainsi les deux conducteurs de la ligne par un simple fil créerait un court-circuit. Le fusible se place **en série** dans le circuit à protéger.
:::

::: propriete
**Rôle du fusible.** Placé en série, le fusible coupe le circuit quand l'intensité dépasse son calibre. Pour le choisir, on prend en général, parmi les calibres disponibles, le plus petit qui dépasse l'intensité normale. Si l'énoncé fixe une marge (par exemple « pas plus de 30 % au-dessus »), c'est elle qui décide.
Cas limite : un fusible fondu (dit « grillé ») ne se répare pas en remettant n'importe quel fil ; on le remplace par un fusible de même calibre.
:::

::: verifie À toi : une petite bouilloire
Valeurs d'illustration : une bouilloire de 880 W fonctionne sous 220 V. Les fusibles disponibles ont pour calibres 1 A, 5 A et 16 A. Lequel choisis-tu ?

---

L'intensité normale vaut I = 880 / 220 = 4 A. Le calibre 1 A fondrait en fonctionnement normal ; 16 A protégerait mal. On choisit 5 A, le plus petit calibre qui dépasse 4 A.

:::

::: retenir
Le fusible, placé en série, fond par effet Joule et coupe le circuit quand l'intensité dépasse son calibre.
:::

> 🏆 Tu sais maintenant lire une plaque d'appareil, calculer sa puissance et son énergie, lire un compteur et protéger un circuit.
