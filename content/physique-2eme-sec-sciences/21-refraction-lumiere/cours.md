# 🌈 La réfraction de la lumière — du verre d’eau aux fibres optiques

> 💡 «En plein été, au loin, la route semble couverte d’eau. On s’approche : elle est sèche. D’où vient ce reflet qui n’a pas d’eau ?»

La lumière qui passe d’un milieu transparent à un autre change de chemin. Tu vas apprendre à **prévoir** ce chemin par le calcul, à savoir quand la lumière **ne peut plus sortir**, puis à expliquer la fibre optique, les couleurs du prisme et le mirage. Huit notions : le phénomène, les lois de Descartes, la réfringence, l’angle limite, la réflexion totale, ses applications, la dispersion et le mirage.

Ici, sauf dans la fibre optique, une surface de séparation a toujours **l’air d’un côté**. Tu sais déjà que la lumière se propage en ligne droite dans un milieu transparent homogène, et que les angles se mesurent depuis la normale.

## 🥄 Quand la lumière change de milieu

Tu plonges une règle en biais dans une cuve d’eau : elle paraît brisée à la surface. La règle est pourtant intacte.
Qu’est-ce qui a changé de direction ?

C’est la lumière. Un pinceau qui arrive sur l’eau se partage : une partie est **réfléchie** dans l’air, une partie **entre** dans l’eau en changeant de direction.

::: definition
**Réfraction** — Passage de la lumière d’un milieu transparent à un autre avec, en général, un brusque changement de direction. La surface qui les sépare est une **surface réfringente**, appelée aussi **dioptre**. L’**angle de réfraction i₂** est l’angle entre le rayon réfracté et la normale au point d’incidence.
:::

On note **i₁** l’angle d’incidence, **r** l’angle de réflexion (r = i₁) et **i₂** l’angle de réfraction. Sous **incidence normale** (i₁ = 0°), la lumière entre **sans déviation**. La réfraction s’accompagne toujours de la réflexion d’une partie de la lumière.

::: figure Au point I, le pinceau se partage : un rayon réfléchi dans l’air, un rayon réfracté dans l’eau qui ne suit pas le prolongement en pointillé
<svg viewBox="0 0 340 236"><title>Rayon incident, rayon réfléchi et rayon réfracté à la surface de l’eau</title><rect x="20" y="120" width="300" height="108" fill="#dbeafe" stroke="none" stroke-width="1"/><path d="M20 120 L320 120" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M170 12 L170 228" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="6 4"/><path d="M89.6 52.5 L170 120" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M137.6 92.8 L127.4 89.5 L132.5 83.4 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 120 L250.4 52.5" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M218.1 79.7 L213 89.2 L207.8 83 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 120 L227.6 201.7" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M204.6 169 L195.5 163.2 L202.1 158.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 120 L246.6 184.3" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 4"/><path d="M140.9 95.6 A38 38 0 0 1 170 82" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M170 90 A30 30 0 0 1 193 100.7" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M170 164 A44 44 0 0 0 195.3 156" fill="none" stroke="#0f6e56" stroke-width="1.4"/><circle cx="170" cy="120" r="3" fill="#0f172a"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="81.6" y="52.5" text-anchor="middle" font-size="13" fill="#0f172a">S</text><text x="148" y="72.9" text-anchor="middle" font-size="13" fill="#0f6e56">i₁</text><text x="188.6" y="80.1" text-anchor="middle" font-size="13" fill="#0f6e56">r</text><text x="188.1" y="177.2" text-anchor="middle" font-size="13" fill="#0f6e56">i₂</text><text x="258.4" y="52.5" text-anchor="middle" font-size="13" fill="#0f172a">R</text><text x="239.6" y="201.7" text-anchor="middle" font-size="13" fill="#0f172a">R′</text><text x="182" y="20" text-anchor="middle" font-size="12" fill="#0f172a">N</text><text x="184" y="226" text-anchor="middle" font-size="12" fill="#0f172a">N′</text><text x="158" y="135" text-anchor="middle" font-size="13" fill="#0f172a">I</text><text x="42" y="110" text-anchor="middle" font-size="12" fill="#0f172a">air</text><text x="42" y="140" text-anchor="middle" font-size="12" fill="#0f172a">eau</text></g></svg>
:::

Un objet sous l’eau envoie vers toi des rayons qui **s’écartent de la normale** en sortant. Ton œil les prolonge en ligne droite : il voit l’objet **plus haut** qu’il n’est. C’est pour cela qu’une pièce au fond d’un verre semble remonter.

::: exemple La pièce cachée au fond du bol
On place une pièce au fond d’un bol opaque, puis on recule la tête juste assez pour ne plus la voir. On verse de l’eau sans bouger.
1. Sans eau, le rayon qui part de la pièce et rase le bord passe au-dessus de l’œil.
2. Avec l’eau, ce rayon s’écarte de la normale en sortant : il se rabat vers l’œil.
3. La pièce réapparaît, et elle paraît moins profonde qu’elle n’est.
:::

::: piege
**Erreur : mesurer les angles depuis la surface.** Un rayon qui fait 30° avec l’eau n’a pas un angle d’incidence de 30° : la normale est perpendiculaire à la surface, donc i₁ = 90° − 30° = 60°.
:::

::: verifie À toi : le rayon vertical
Un laser tombe verticalement sur un bloc de plexiglas posé à plat. Que valent i₁ et i₂ ?

---

i₁ = 0° et i₂ = 0° : sous incidence normale, le rayon n’est pas dévié. Une partie de la lumière est seulement réfléchie sur elle-même.
:::

::: retenir
Changement de milieu : en général, changement de direction. i₁, r et i₂ partent de la normale.
:::

## 📐 Les lois de Descartes relatives à la réfraction

Pour trouver la loi, on envoie un pinceau au **centre** de la face plane d’un demi-cylindre de plexiglas posé sur un disque gradué. Dans le plexiglas, le rayon suit un **rayon du disque** : il atteint la face courbe sous incidence normale et sort sans être dévié. On lit donc directement i₂.

| i₁ (°), air | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
|---|---|---|---|---|---|---|---|---|---|
| i₂ (°), plexiglas | 0 | 7 | 13,5 | 20 | 26 | 31,5 | 36 | 40 | 42 |

i₁ et i₂ varient dans le même sens, mais ils **ne sont pas proportionnels** (10° donne 7°, 80° ne donne pas 56°) ; ils le sont à peu près pour les petits angles, jusqu’à 15° environ. En revanche, les **sinus** le sont.

::: figure Les neuf mesures tombent sur une droite qui passe par l’origine, de pente proche de 1,47
<svg viewBox="0 0 345 235"><title>sin i₁ en fonction de sin i₂ pour le plexiglas : une droite passant par l’origine</title><path d="M50 210 L330 210" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M50 210 L50 12" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M87.1 210 L87.1 214" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M124.3 210 L124.3 214" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M161.4 210 L161.4 214" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M198.6 210 L198.6 214" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M235.7 210 L235.7 214" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M272.9 210 L272.9 214" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M310 210 L310 214" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M46 172 L50 172" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M46 134 L50 134" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M46 96 L50 96" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M46 58 L50 58" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M46 20 L50 20" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M50 210 L306.3 17.3" fill="none" stroke="#0f6e56" stroke-width="1.8"/><circle cx="50" cy="210" r="3.2" fill="#b91c1c"/><circle cx="95.3" cy="177" r="3.2" fill="#b91c1c"/><circle cx="136.7" cy="145" r="3.2" fill="#b91c1c"/><circle cx="177" cy="115" r="3.2" fill="#b91c1c"/><circle cx="212.8" cy="87.9" r="3.2" fill="#b91c1c"/><circle cx="244.1" cy="64.5" r="3.2" fill="#b91c1c"/><circle cx="268.3" cy="45.5" r="3.2" fill="#b91c1c"/><circle cx="288.7" cy="31.5" r="3.2" fill="#b91c1c"/><circle cx="298.5" cy="22.9" r="3.2" fill="#b91c1c"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="87.1" y="226" text-anchor="middle" font-size="10" fill="#0f172a">0,1</text><text x="124.3" y="226" text-anchor="middle" font-size="10" fill="#0f172a">0,2</text><text x="161.4" y="226" text-anchor="middle" font-size="10" fill="#0f172a">0,3</text><text x="198.6" y="226" text-anchor="middle" font-size="10" fill="#0f172a">0,4</text><text x="235.7" y="226" text-anchor="middle" font-size="10" fill="#0f172a">0,5</text><text x="272.9" y="226" text-anchor="middle" font-size="10" fill="#0f172a">0,6</text><text x="310" y="226" text-anchor="middle" font-size="10" fill="#0f172a">0,7</text><text x="40" y="176" text-anchor="end" font-size="10" fill="#0f172a">0,2</text><text x="40" y="138" text-anchor="end" font-size="10" fill="#0f172a">0,4</text><text x="40" y="100" text-anchor="end" font-size="10" fill="#0f172a">0,6</text><text x="40" y="62" text-anchor="end" font-size="10" fill="#0f172a">0,8</text><text x="40" y="24" text-anchor="end" font-size="10" fill="#0f172a">1,0</text><text x="62" y="18" text-anchor="start" font-size="12" fill="#0f172a">sin i₁</text><text x="330" y="200" text-anchor="end" font-size="12" fill="#0f172a">sin i₂</text><text x="40" y="225" text-anchor="middle" font-size="10" fill="#0f172a">0</text></g></svg>
:::

::: definition
**Première loi** — Le rayon réfracté est dans le **plan d’incidence** (le plan du rayon incident et de la normale). **Deuxième loi** — Pour deux milieux transparents donnés, homogènes et isotropes, **sin i₁ = n · sin i₂**. La constante **n**, sans unité, est l’**indice de réfraction relatif** du second milieu par rapport au premier.
:::

Voici les indices **par rapport à l’air** :

| Milieu | n | Milieu | n |
|---|---|---|---|
| Eau | 1,33 | Verre ordinaire | 1,52 |
| Acétone | 1,36 | Quartz | 1,55 |
| Plexiglas | 1,47 | Verre flint lourd | 1,73 |
| Benzène | 1,50 | Diamant | 2,42 |

Dans les exemples, les indices viennent de ce tableau ; les angles d’incidence sont des valeurs d’illustration.

::: exemple De l’air dans l’eau
Un pinceau arrive de l’air sur l’eau avec i₁ = 45°.
1. sin i₂ = sin i₁ / n = 0,707 / 1,33 = 0,532.
2. i₂ = 32,1°.
3. Contrôle : i₂ est plus petit que i₁, le rayon s’est rapproché de la normale.
:::

::: piege
**Erreur : écrire i₁ = n · i₂.** La proportionnalité porte sur les sinus. Pour i₁ = 80° dans le plexiglas, i₁ / 1,47 donne 54°, alors qu’on mesure 42°.
:::

::: verifie À toi : le quartz
Un rayon passe de l’air dans le quartz avec i₁ = 25°. Calcule i₂.

---

sin i₂ = sin 25° / 1,55 = 0,423 / 1,55 = 0,273, donc i₂ ≈ 15,8°.
:::

::: retenir
sin i₁ = n · sin i₂, avec i₁ dans le premier milieu et i₂ dans le second.
:::

## ↔️ Sens inverse et réfringence

Sous l’eau, une lampe étanche envoie un pinceau vers la surface : il passe cette fois de l’eau à l’air.
De quel côté va-t-il se briser, et avec quel indice le calculer ?

On reprend le demi-cylindre et on le retourne : la lumière entre par la face courbe et l’incidence se fait **dans le plexiglas**. Les couples d’angles sont ceux du tableau, **échangés** : 26° dans le plexiglas donne 40° dans l’air. C’est le **retour inverse** de la lumière.

::: definition
**Sens inverse** — Si l’indice est n dans un sens, il vaut **1/n** dans l’autre.
**Réfringence** — Si n > 1, le second milieu est **plus réfringent** : i₂ < i₁, le rayon **se rapproche** de la normale. Si n < 1, il est **moins réfringent** : i₂ > i₁, le rayon **s’écarte** de la normale.
:::

Du plexiglas vers l’air, l’indice relatif vaut 1/1,47 ≈ 0,68. En pratique, pour une sortie dans l’air : **sin i₂ = 1,47 · sin i₁**.

::: figure De l’air vers le verre le rayon se rapproche de la normale, du verre vers l’air il s’en écarte
<svg viewBox="0 0 350 212"><title>Le rayon se rapproche de la normale vers un milieu plus réfringent et s’en écarte vers un milieu moins réfringent</title><rect x="5" y="100" width="160" height="90" fill="#e0f2fe" stroke="none" stroke-width="1"/><path d="M5 100 L165 100" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M85 14 L85 188" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="6 4"/><path d="M19.9 45.4 L85 100" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M59.5 78.6 L49.3 75.3 L54.4 69.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M85 100 L127.8 173.4" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M111.1 144.7 L102.6 138.1 L109.5 134 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M85 100 L150.1 154.6" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 4"/><path d="M62 80.7 A30 30 0 0 1 85 70" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M85 136 A36 36 0 0 0 103.1 131.1" fill="none" stroke="#0f6e56" stroke-width="1.4"/><rect x="185" y="10" width="160" height="90" fill="#e0f2fe" stroke="none" stroke-width="1"/><path d="M185 100 L345 100" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M265 14 L265 188" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="6 4"/><path d="M222.5 26.4 L265 100" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M248.4 71.2 L239.9 64.5 L246.8 60.5 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M265 100 L329.6 155.2" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M304.3 133.6 L294.1 130.2 L299.3 124.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M265 100 L307.5 173.6" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 4"/><path d="M250 74 A30 30 0 0 1 265 70" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M265 136 A36 36 0 0 0 292.4 123.4" fill="none" stroke="#0f6e56" stroke-width="1.4"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="66.4" y="60.1" text-anchor="middle" font-size="12" fill="#0f6e56">i₁</text><text x="98.1" y="148.3" text-anchor="middle" font-size="12" fill="#0f6e56">i₂</text><text x="25" y="92" text-anchor="middle" font-size="12" fill="#0f172a">air</text><text x="25" y="116" text-anchor="middle" font-size="12" fill="#0f172a">verre</text><text x="85" y="204" text-anchor="middle" font-size="11" fill="#0f172a">n &gt; 1 : se rapproche</text><text x="253.6" y="57.5" text-anchor="middle" font-size="12" fill="#0f6e56">i₁</text><text x="277" y="151" text-anchor="middle" font-size="12" fill="#0f6e56">i₂</text><text x="205" y="92" text-anchor="middle" font-size="12" fill="#0f172a">verre</text><text x="205" y="116" text-anchor="middle" font-size="12" fill="#0f172a">air</text><text x="265" y="204" text-anchor="middle" font-size="11" fill="#0f172a">n &lt; 1 : s’écarte</text></g></svg>
:::

::: exemple Sortir du verre
Un rayon se trouve dans le verre ordinaire (1,52) et atteint la surface verre-air avec i₁ = 30°.
1. L’indice de l’air par rapport au verre est 1/1,52.
2. sin 30° = (1/1,52) · sin i₂, donc sin i₂ = 1,52 × 0,500 = 0,760.
3. i₂ = 49,5° : plus grand que 30°, le rayon s’écarte bien de la normale.
:::

::: piege
**Erreur : garder sin i₂ = sin i₁ / n en sortant du verre.** On divise en entrant par habitude. En sortant, l’angle dans l’air est le plus grand : on **multiplie** le sinus par n.
:::

::: verifie À toi : le diamant
Que vaut l’indice de l’air par rapport au diamant ? L’air est-il plus ou moins réfringent que le diamant ?

---

1/2,42 ≈ 0,41. Il est inférieur à 1 : l’air est moins réfringent que le diamant.
:::

::: retenir
Vers le milieu plus réfringent, le rayon se rapproche de la normale ; vers le moins réfringent, il s’en écarte.
:::

## 🔺 L’angle limite

Dans l’air, tu inclines le pinceau de plus en plus, jusqu’à i₁ = 90° : il **rase** la surface.
Jusqu’où peut aller le rayon réfracté dans le milieu ?

Comme sin i₁ ne dépasse pas 1, sin i₂ ne dépasse pas 1/n.

::: definition
**Angle limite i_ℓ** — Plus grand angle de réfraction possible quand la lumière vient de l’air (on dit aussi angle critique). **sin i_ℓ = 1/n**, où n est l’indice (supérieur à 1) du milieu par rapport à l’air.
:::

Tous les rayons venant de l’air sont donc réfractés à l’intérieur d’un **cône** de demi-angle i_ℓ, d’axe la normale. Près de l’incidence rasante, le faisceau réfracté devient très faible : presque toute la lumière est réfléchie.

::: figure L’incidence rasante donne le rayon réfracté extrême, au bord du cône
<svg viewBox="0 0 340 224"><title>Tous les rayons venant de l’air sont réfractés dans un cône de demi-angle i_ℓ</title><rect x="20" y="110" width="300" height="110" fill="#e0f2fe" stroke="none" stroke-width="1"/><path d="M20 110 L320 110" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M170 12 L170 218" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="6 4"/><path d="M170 110 L238 183.3 L102 183.3 Z" fill="#0f6e56" stroke="none" stroke-width="1.5" opacity="0.12"/><path d="M120 23.4 L170 110" fill="none" stroke="#b91c1c" stroke-width="1.6"/><path d="M150 75.4 L141.5 68.7 L148.5 64.7 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 110 L204 204" fill="none" stroke="#b91c1c" stroke-width="1.6"/><path d="M190.4 166.4 L183.2 158.4 L190.8 155.7 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M83.4 60 L170 110" fill="none" stroke="#b91c1c" stroke-width="1.6"/><path d="M135.4 90 L124.7 88.5 L128.7 81.5 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 110 L228.9 190.8" fill="none" stroke="#b91c1c" stroke-width="1.6"/><path d="M205.3 158.5 L196.2 152.8 L202.7 148 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M30 108 L170 110" fill="none" stroke="#d97706" stroke-width="2"/><path d="M91 108.9 L80.9 112.7 L81.1 104.7 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M170 110 L238 183.3" fill="none" stroke="#d97706" stroke-width="2"/><path d="M224.4 168.6 L214.7 164 L220.6 158.6 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M170 166 A56 56 0 0 1 131.9 151" fill="none" stroke="#0f6e56" stroke-width="1.4"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="143.7" y="177" text-anchor="middle" font-size="13" fill="#0f6e56">i_ℓ</text><text x="60" y="100" text-anchor="middle" font-size="11" fill="#d97706">rasant</text><text x="290" y="100" text-anchor="middle" font-size="12" fill="#0f172a">air</text><text x="290" y="132" text-anchor="middle" font-size="12" fill="#0f172a">plexiglas</text></g></svg>
:::

::: exemple L’angle limite du plexiglas
1. Incidence rasante : i₁ = 90°, donc sin i₁ = 1.
2. sin i_ℓ = 1/1,47 = 0,680.
3. i_ℓ = 42,9°, en accord avec le tableau : à 80° on lisait déjà 42°.
:::

::: piege
**Erreur : écrire sin i_ℓ = n.** Un sinus ne dépasse pas 1, or ici n > 1. C’est **1/n** qu’il faut écrire.
:::

::: verifie À toi : le diamant
Calcule l’angle limite du diamant dans l’air.

---

sin i_ℓ = 1/2,42 = 0,413, donc i_ℓ ≈ 24,4°. Plus l’indice est grand, plus l’angle limite est petit.
:::

::: retenir
sin i_ℓ = 1/n : eau 48,8°, plexiglas 42,9°, verre ordinaire 41,1°.
:::

## 🪞 La réflexion totale

Le pinceau est maintenant **dans le plexiglas** et se dirige vers l’air. On augmente i₁. Le rayon dans l’air s’écarte, puis rase la surface quand i₁ = i_ℓ.
Et au-delà ?

La relation donnerait un sinus supérieur à 1 : **il n’y a plus de rayon réfracté**. La lumière ne pénètre plus dans l’air ; le faisceau réfléchi, faible jusque-là, devient brusquement très lumineux dans le plexiglas ; il est symétrique de l’incident par rapport à la normale.

::: definition
**Réflexion totale** — Toute la lumière est réfléchie par la surface de séparation. Il faut **les deux** conditions : le milieu d’incidence est **plus réfringent** que l’autre, **et** i₁ > i_ℓ.
:::

::: figure Trois incidences dans le plexiglas : le rayon 1 sort, le 2 rase la surface, le 3 est totalement réfléchi (réflexions partielles non dessinées)
<svg viewBox="0 0 340 250"><title>Plexiglas vers air : réfracté pour 1, rasant pour 2, réflexion totale pour 3</title><rect x="20" y="130" width="300" height="110" fill="#e0f2fe" stroke="none" stroke-width="1"/><path d="M20 130 L320 130" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M170 18 L170 238" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="6 4"/><path d="M125.6 225.2 L170 130" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M143.3 187.3 L142.7 198.1 L135.4 194.7 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M170 130 L235.2 47.7" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M209 80.8 L205.9 91.1 L199.6 86.2 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M98.6 207 L170 130" fill="none" stroke="#d97706" stroke-width="1.8"/><path d="M127 176.4 L123.1 186.4 L117.2 181 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M170 130 L318 128" fill="none" stroke="#d97706" stroke-width="1.8"/><path d="M286 128.4 L276.1 132.6 L275.9 124.6 Z" fill="#d97706" stroke="#d97706" stroke-width="0.5"/><path d="M70.4 187.5 L170 130" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M104.6 167.8 L98 176.2 L94 169.3 Z" fill="#0f6e56" stroke="#0f6e56" stroke-width="0.5"/><path d="M170 130 L269.6 187.5" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M249 175.6 L238.4 174.1 L242.4 167.2 Z" fill="#0f6e56" stroke="#0f6e56" stroke-width="0.5"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="122.2" y="236.4" text-anchor="middle" font-size="13" fill="#b91c1c">1</text><text x="89.1" y="216.8" text-anchor="middle" font-size="13" fill="#d97706">2</text><text x="57.7" y="194.5" text-anchor="middle" font-size="13" fill="#0f6e56">3</text><text x="241.4" y="39.9" text-anchor="middle" font-size="13" fill="#b91c1c">1′</text><text x="308" y="120" text-anchor="middle" font-size="13" fill="#d97706">2′</text><text x="280" y="193.5" text-anchor="middle" font-size="13" fill="#0f6e56">3′</text><text x="40" y="118" text-anchor="middle" font-size="12" fill="#0f172a">air</text><text x="292" y="152" text-anchor="middle" font-size="12" fill="#0f172a">plexiglas</text></g></svg>
:::

::: exemple Décider pour un rayon dans l’eau
Un pinceau est dans l’eau et atteint la surface eau-air avec i₁ = 65°.
1. L’eau est plus réfringente que l’air : la première condition est remplie.
2. sin i_ℓ = 1/1,33 = 0,752, donc i_ℓ = 48,8°.
3. 65° > 48,8° : réflexion totale. Le rayon reste dans l’eau avec r = 65°.
:::

::: piege
**Erreur : annoncer une réflexion totale depuis l’air.** Un rayon très incliné qui arrive de l’air sur du verre entre toujours en partie : il n’y a de réflexion totale qu’en allant **vers le milieu moins réfringent**.
:::

::: verifie À toi : dans le plexiglas
Un rayon dans le plexiglas atteint la surface avec i₁ = 35°. Que devient-il ?

---

35° < 42,9° : il sort dans l’air, avec sin i₂ = 1,47 × sin 35° = 0,843, soit i₂ ≈ 57,5°. Une petite partie est réfléchie.
:::

::: retenir
Du plus réfringent vers le moins réfringent, et i₁ > i_ℓ : réflexion totale.
:::

## 🔦 Prismes à réflexion totale et fibres optiques

Une **équerre optique** est un prisme de verre dont la section est un triangle rectangle à deux angles de 45°. Un faisceau normal à une petite face entre sans déviation, touche la grande face sous 45°, dépasse l’angle limite du verre (environ 41° à 42°) et repart **à angle droit**. En entrant par la grande face, il subit **deux** réflexions totales et revient **en sens inverse**.

::: figure Une réflexion totale tourne le faisceau de 90°, deux le renvoient d’où il vient
<svg viewBox="0 0 350 224"><title>Prisme à 45° : un faisceau est renvoyé à angle droit, ou en sens inverse</title><path d="M50 50 L50 150 L150 150 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><path d="M10 85 L50 85" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M37 85 L27 89 L27 81 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M50 85 L85 85" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M85 85 L85 195" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M85 172.5 L81 162.5 L89 162.5 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M59 111 L111 59" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="5 4"/><path d="M71 85 A14 14 0 0 0 75.1 94.9" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M230 30 L230 170 L300 100 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><path d="M190 70 L230 70" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M217 70 L207 74 L207 66 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M230 70 L270 70" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M270 70 L270 130" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M270 108 L266 98 L274 98 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M270 130 L230 130" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M230 130 L190 130" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M203 130 L213 126 L213 134 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="60" y="99" text-anchor="middle" font-size="10" fill="#0f6e56">45°</text><text x="95" y="215" text-anchor="middle" font-size="11" fill="#0f172a">entrée par une petite face</text><text x="268" y="215" text-anchor="middle" font-size="11" fill="#0f172a">entrée par la base</text></g></svg>
:::

Un **guide de lumière** est un milieu plus réfringent que l’air, solide ou liquide, où la lumière avance par réflexions totales successives : une baguette de verre coudée, ou le jet d’eau d’une **fontaine lumineuse**, qui ne s’éclaire qu’à son extrémité, là où il se brise en gouttes.

Une **fibre optique** a un **cœur** (indice n₁) entouré d’une **gaine** moins réfringente (n₂ < n₁), sous une enveloppe protectrice opaque. La lumière zigzague dans le cœur et se réfléchit totalement à la limite cœur-gaine. On s’en sert pour explorer les organes en médecine et pour les télécommunications, avec une lumière invisible (infrarouge).

::: figure La lumière reste dans le cœur en se réfléchissant à la limite avec la gaine
<svg viewBox="0 0 350 162"><title>Zigzag de la lumière dans le cœur d’une fibre optique</title><rect x="20" y="30" width="310" height="100" fill="#f1f5f9" stroke="none" stroke-width="1"/><rect x="20" y="50" width="310" height="60" fill="#e0f2fe" stroke="none" stroke-width="1"/><path d="M20 50 L330 50" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M20 110 L330 110" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M20 30 L330 30" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M20 130 L330 130" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M20 80 L76.4 50" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M52.6 62.7 L45.7 70.9 L41.9 63.8 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M76.4 50 L189.3 110" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M137.3 82.3 L126.6 81.2 L130.3 74.1 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M189.3 110 L302.1 50" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M250.1 77.7 L243.2 85.9 L239.4 78.8 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M302.1 50 L330 64.8" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M320.5 59.8 L309.8 58.6 L313.5 51.5 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="76.4" y="44" text-anchor="middle" font-size="12" fill="#0f172a">I</text><text x="189.3" y="125" text-anchor="middle" font-size="12" fill="#0f172a">J</text><text x="302.1" y="44" text-anchor="middle" font-size="12" fill="#0f172a">K</text><text x="175" y="44" text-anchor="middle" font-size="11" fill="#0f172a">gaine (n₂)</text><text x="75" y="124" text-anchor="middle" font-size="11" fill="#0f172a">gaine (n₂)</text><text x="55" y="100" text-anchor="middle" font-size="11" fill="#0f172a">cœur (n₁)</text><text x="175" y="152" text-anchor="middle" font-size="11" fill="#0f172a">n₂ &lt; n₁ : réflexions totales en I, J, K</text></g></svg>
:::

::: exemple La baguette de verre coudée
On éclaire l’extrémité A sous incidence normale.
1. La lumière entre en A sans déviation.
2. Elle rencontre la paroi verre-air très inclinée, avec un angle supérieur à i_ℓ : réflexion totale.
3. Elle est canalisée jusqu’à l’extrémité B, qu’elle atteint presque normalement : elle sort.
:::

::: piege
**Erreur : croire que l’enveloppe opaque joue le miroir.** Elle protège. La lumière n’arrive pas jusqu’à elle : elle est réfléchie à la limite **cœur-gaine**.
:::

::: verifie À toi : cœur et gaine
Pourquoi ne fabrique-t-on pas une fibre dont la gaine serait plus réfringente que le cœur ?

---

La lumière irait alors d’un milieu vers un milieu plus réfringent : pas de réflexion totale, elle passerait dans la gaine.
:::

::: retenir
Guide et fibre : des réflexions totales successives, du milieu le plus réfringent vers le moins réfringent.
:::

## 🌈 La dispersion par un prisme

Tu fais passer un faisceau blanc à travers un prisme : sur l’écran apparaît une bande du rouge au violet.
D’où sortent ces couleurs ?

Le prisme réfracte la lumière **deux fois** (à l’entrée, air-verre, puis à la sortie, verre-air). Avec des filtres, la tache rouge, la jaune et la bleue ne tombent pas au même endroit : à même incidence, leurs déviations diffèrent, donc **l’indice change avec la couleur**. (Le flint de ce tableau n’est pas le flint lourd du premier.)

| Indice par rapport à l’air | Rouge | Jaune | Violet |
|---|---|---|---|
| Verre crown | 1,504 | 1,507 | 1,521 |
| Verre flint | 1,612 | 1,621 | 1,671 |

::: definition
**Dispersion** — Le prisme sépare les couleurs contenues dans la lumière blanche et donne le **spectre de la lumière blanche**. Elle est due à la réfraction : à chaque couleur correspond un indice.
:::

L’indice croît du rouge au violet : le **violet est le plus dévié**, le rouge le moins.

::: figure Le faisceau blanc sort du prisme étalé en couleurs (écarts volontairement exagérés)
<svg viewBox="0 0 370 200"><title>Le prisme sépare la lumière blanche : le violet est le plus dévié, le rouge le moins</title><path d="M130 25 L65 150 L195 150 Z" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.6"/><path d="M29.6 108.5 L99.6 83.5" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M65.8 95.6 L57.7 102.7 L55 95.2 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M99.6 83.5 L158.9 80.5" fill="none" stroke="#dc2626" stroke-width="1.8"/><path d="M158.9 80.5 L320 107.9" fill="none" stroke="#dc2626" stroke-width="1.8"/><path d="M99.6 83.5 L159.8 82.3" fill="none" stroke="#ca8a04" stroke-width="1.8"/><path d="M159.8 82.3 L320 126" fill="none" stroke="#ca8a04" stroke-width="1.8"/><path d="M99.6 83.5 L160.7 84.1" fill="none" stroke="#7c3aed" stroke-width="1.8"/><path d="M160.7 84.1 L320 149" fill="none" stroke="#7c3aed" stroke-width="1.8"/><path d="M320 40 L320 192" fill="none" stroke="#0f172a" stroke-width="3"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="8" y="76" text-anchor="start" font-size="11" fill="#0f172a">lumière blanche</text><text x="326" y="111.9" text-anchor="start" font-size="11" fill="#dc2626">rouge</text><text x="326" y="130" text-anchor="start" font-size="11" fill="#ca8a04">jaune</text><text x="326" y="153" text-anchor="start" font-size="11" fill="#7c3aed">violet</text><text x="318" y="32" text-anchor="middle" font-size="11" fill="#0f172a">écran</text></g></svg>
:::

L’**arc-en-ciel** s’explique de même dans les gouttes d’eau : réfraction à l’entrée, une réflexion au fond de la goutte, réfraction à la sortie.

::: exemple Comparer deux prismes
Même forme, même faisceau blanc : l’un en crown, l’autre en flint.
1. Entre rouge et violet, l’indice du crown varie de 1,521 − 1,504 = 0,017.
2. Celui du flint varie de 1,671 − 1,612 = 0,059, plus de trois fois plus.
3. Le flint étale davantage le spectre : il disperse plus.
:::

::: piege
**Erreur : croire que le prisme colore la lumière.** Une lumière d’une seule couleur simple sort de la même couleur, déviée. Le prisme ne fait que **séparer**.
:::

::: verifie À toi : le jaune
Dans un prisme de flint, où se place le jaune par rapport au rouge et au violet ?

---

Entre les deux : son indice (1,621) est compris entre 1,612 et 1,671, plus près du rouge.
:::

::: retenir
Une couleur, un indice. Rouge le moins dévié, violet le plus dévié.
:::

## 🏜️ Indice, densité et mirage

Dans une cuve, on laisse du sucre se dissoudre au fond sans remuer. Un faisceau horizontal n’y va **pas en ligne droite** : il se courbe vers le fond.

Pour un milieu transparent de nature donnée, **l’indice varie dans le même sens que sa densité**. Au fond, l’eau est plus sucrée, plus dense, plus réfringente. La lumière se courbe **vers le côté le plus réfringent**.

::: definition
**Mirage** — Près d’un sol très chaud, l’air est moins dense, donc **moins réfringent** que les couches froides du dessus. Les rayons venant du ciel s’y courbent vers le haut, comme dans une réflexion totale.
:::

L’œil prolonge en ligne droite le rayon qu’il reçoit : il voit le ciel **sous le sol**, comme dans une eau qui n’existe pas.

::: figure L’œil reçoit le rayon direct et le rayon courbé, qui semble venir de M′ sous le sol (courbure exagérée)
<svg viewBox="0 0 350 268"><title>Mirage : un rayon venant du ciel se courbe vers le haut près du sol chaud et semble venir de sous le sol</title><rect x="10" y="170" width="330" height="90" fill="#fde68a" stroke="none" stroke-width="1"/><path d="M10 170 L340 170" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M310 80 L40 110" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M175 95 L183.5 90 L184.4 98 Z" fill="#0f172a" stroke="#0f172a" stroke-width="0.5"/><path d="M310 80 L195 137.5 Q145 162.5 95 137.5 L40 110" fill="none" stroke="#b91c1c" stroke-width="2.2"/><path d="M248 111 L254.3 103.4 L257.8 110.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M62 121 L71.8 121.4 L68.3 128.6 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="0.5"/><path d="M95 137.5 L310 245" fill="none" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="310" cy="80" r="4" fill="#0f172a"/><circle cx="310" cy="245" r="4" fill="#b91c1c"/><circle cx="40" cy="110" r="5" fill="#0f172a"/><circle cx="145" cy="150" r="2.5" fill="#b91c1c"/><g font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="28" y="104" text-anchor="middle" font-size="13" fill="#0f172a">O</text><text x="322" y="77" text-anchor="middle" font-size="13" fill="#0f172a">M</text><text x="326" y="250" text-anchor="middle" font-size="13" fill="#0f172a">M′</text><text x="145" y="144" text-anchor="middle" font-size="12" fill="#0f172a">R</text><text x="100" y="50" text-anchor="middle" font-size="11" fill="#0f172a">air froid, plus réfringent</text><text x="262" y="160" text-anchor="middle" font-size="11" fill="#0f172a">air très chaud</text><text x="75" y="200" text-anchor="middle" font-size="11" fill="#0f172a">sol très chaud</text></g></svg>
:::

::: exemple Lire le chemin du rayon courbé
1. Parti du point M vers le sol, le rayon traverse des couches de moins en moins réfringentes : il s’écarte de plus en plus de la normale (la verticale).
2. Il devient presque horizontal, puis repart vers le haut.
3. En O, il arrive en montant : l’œil le prolonge vers le bas et place M′ sous le sol.
:::

::: piege
**Erreur : croire qu’il y a vraiment de l’eau sur la route.** La « flaque » est une image du ciel formée par la courbure des rayons dans l’air chaud.
:::

::: verifie À toi : deux images
Sur la figure du mirage, combien de rayons issus de M atteignent l’œil, et que voit l’observateur ?

---

Deux : le rayon direct montre M à sa place, le rayon courbé le montre en M′. L’observateur voit l’objet et, dessous, son image renversée comme dans un plan d’eau.
:::

::: retenir
Air chaud : moins dense, moins réfringent. Le rayon se courbe vers le côté le plus réfringent.
:::

## ➡️ Et maintenant

Tu sais prévoir la marche d’un rayon, décider entre réfraction et réflexion totale, et expliquer le spectre et le mirage. Au chapitre suivant, on quitte la lumière pour la **gravitation universelle**.
