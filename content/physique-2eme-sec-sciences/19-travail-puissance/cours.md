# 🏋️ Travail et puissance — mesurer le transfert d'énergie

> 💡 « Un bœuf met une demi-journée à remplir un réservoir, une électropompe une heure. Ont-ils fait le même travail ? Lequel est le plus puissant ? »

Ce chapitre donne enfin des **calculs** au transfert d'énergie par une force : quand une force travaille-t-elle, combien, avec quel signe, à quelle vitesse, et que change une machine simple. Huit notions, dans cet ordre.

## 💪 Quand une force travaille-t-elle ?

Tu tiens un sac lourd à bout de bras, sans bouger, pendant deux minutes. Tu es épuisé.
As-tu fourni un travail au sac ?

::: definition
**Travail mécanique** — une force **travaille** lorsqu'elle **déplace son point d'application**. Le travail, noté **W**, est un **mode de transfert de l'énergie** entre deux systèmes. Son unité est le **joule (J)** : 1 kJ = 10³ J, 1 mJ = 10⁻³ J.
:::

Il faut **deux** choses à la fois : une force **et** un déplacement de son point d'application. Le sens courant du mot « travail » (effort, fatigue) ne suffit pas : un haltérophile immobile sous sa barre se fatigue, mais n'effectue **aucun travail mécanique** sur elle.

Quand on puise de l'eau avec un seau et une corde, la main transfère de l'énergie : le muscle est un **convertisseur** d'énergie chimique en énergie mécanique. Le transfert par travail est **ordonné**, alors que le transfert par chaleur est **désordonné**.

::: exemple Trois gestes devant une voiture en panne
1. On pousse de côté, sur le flanc, et la voiture ne bouge pas : il y a une force, pas de déplacement. **Pas de travail.**
2. On pousse à l'arrière et elle avance de 3 m : force et déplacement du point d'application. **La force travaille.**
3. La voiture, lancée, roule seule quelques mètres : la main ne la touche plus. Cette force n'existe plus, elle **ne travaille pas**.
:::

::: piege
**Erreur : « j'ai forcé, donc j'ai travaillé ».** La fatigue vient de tes muscles. Si le point d'application ne se déplace pas, le travail de la force sur l'objet est **nul**.
:::

::: verifie À toi : le mur et la valise
Un élève pousse un mur de toutes ses forces. Un autre soulève sa valise de 40 cm. Lequel exerce une force qui travaille sur l'objet ?

---

Le second : le point d'application se déplace. Le mur ne bouge pas, la poussée du premier ne travaille pas sur lui.
:::

::: retenir
Travailler, c'est déplacer son point d'application ; le travail transfère de l'énergie, en joules.
:::

## ➡️ Force dans la direction du déplacement, force perpendiculaire

Une caisse avance tout droit.
Une force vers l'avant et une force vers le haut font-elles la même chose ?

::: definition
**Force parallèle au déplacement** (même sens) — pour une force **constante** dont le point d'application va en ligne droite de A à B, dans sa propre direction : **W(F⃗)_A→B = ‖F⃗‖ × ‖AB⃗‖**, avec ‖F⃗‖ en N, ‖AB⃗‖ en m et W en J.
**Force perpendiculaire** — une force constamment perpendiculaire à la trajectoire de son point d'application ne transfère aucune énergie : **son travail est nul**.
:::

Ainsi la réaction d'un support fixe et **sans frottement**, perpendiculaire à ce support, ne travaille pas ; le poids d'un chariot sur des rails **horizontaux** non plus.

::: exemple Pousser une caisse (valeurs d'illustration)
1. On pousse vers l'avant avec ‖F⃗‖ = 150 N, sur ‖AB⃗‖ = 4,0 m, sur un sol horizontal.
2. La poussée a la direction et le sens du déplacement : W = 150 × 4,0 = **600 J**.
3. Le poids est vertical, le déplacement horizontal : il est perpendiculaire à AB⃗, son travail est nul.
4. Ordre de grandeur : quelques centaines de joules pour pousser une caisse sur quelques mètres, c'est vraisemblable.
:::

::: piege
**Erreur : multiplier n'importe quelle force par le déplacement.** Le produit ‖F⃗‖ × ‖AB⃗‖ n'est le travail que si la force est dans la direction et le sens du déplacement.
:::

::: verifie À toi : le chariot sur les rails
Un chariot parcourt 10 m sur des rails horizontaux, tiré vers l'avant par 80 N (valeurs d'illustration). Quel travail fait cette traction ? Et le poids ?

---

Traction : 80 × 10 = 800 J. Poids : vertical, perpendiculaire au déplacement, travail nul.
:::

::: retenir
Même direction et même sens : W = ‖F⃗‖ × ‖AB⃗‖. Perpendiculaire : W = 0.
:::

## 📐 Force de direction quelconque : le cosinus

Un tracteur tire un wagon avec un câble de biais par rapport aux rails.
Toute la force du câble sert-elle à avancer ?

On décompose F⃗ en deux forces : F⃗₁, dans la direction du déplacement, et F⃗₂, perpendiculaire. F⃗₂ ne travaille pas. Seule F⃗₁ travaille, et ‖F⃗₁‖ = ‖F⃗‖ × cos α.

::: figure Wagon vu de dessus : seule la composante F⃗₁, le long des rails, travaille
<svg viewBox="0 0 330 190"><title>Wagon vu de dessus : force oblique décomposée en deux composantes</title><path d="M15 140 L315 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M15 164 L315 164" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="55" y="128" width="110" height="48" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><path d="M204.3 49.3 L204.3 120" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M204.3 49.3 L120 49.3" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M120 120 L198.3 120" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M204.3 120 L196.3 123.6 L196.3 116.4 Z" fill="#0f6e56"/><path d="M120 120 L120 55.3" fill="none" stroke="#1d4ed8" stroke-width="2"/><path d="M120 49.3 L123.6 57.3 L116.4 57.3 Z" fill="#1d4ed8"/><path d="M120 120 L199.7 53.2" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M204.3 49.3 L200.5 57.2 L195.8 51.7 Z" fill="#b91c1c"/><path d="M150 120 A30 30 0 0 0 143 100.7" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="163" y="111" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α</text><circle cx="120" cy="120" r="3.2" fill="#0f172a"/><text x="216.3" y="47.3" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M211.8 35.3 L218.8 35.3" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M221.8 35.3 L216.8 32.7 L216.8 37.9 Z" fill="#b91c1c"/><text x="216.3" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₁</text><path d="M207.8 112 L222.8 112" fill="none" stroke="#0f6e56" stroke-width="1.2"/><path d="M225.8 112 L220.8 109.4 L220.8 114.6 Z" fill="#0f6e56"/><text x="104" y="55.3" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F₂</text><path d="M95.5 43.3 L110.5 43.3" fill="none" stroke="#1d4ed8" stroke-width="1.2"/><path d="M113.5 43.3 L108.5 40.7 L108.5 45.9 Z" fill="#1d4ed8"/><path d="M225 78 L304 78" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M310 78 L302 81.6 L302 74.4 Z" fill="#0f172a"/><text x="267" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB</text><path d="M258.5 58 L273.5 58" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M276.5 58 L271.5 55.4 L271.5 60.6 Z" fill="#0f172a"/></svg>
:::

::: propriete
**Travail d'une force constante, trajet rectiligne** — **W(F⃗)_A→B = ‖F⃗‖ × ‖AB⃗‖ × cos α**, où α est l'angle entre le vecteur déplacement AB⃗ et la force F⃗, noté α = (AB⃗, F⃗).
:::

Quelques valeurs utiles : cos 0° = 1 ; cos 20° ≈ 0,94 ; cos 60° = 0,50 ; cos 90° = 0.

::: exemple Le tracteur et son wagon
1. Le câble exerce ‖F⃗‖ = 3 500 N, à 20° de la direction du mouvement, sur ‖AB⃗‖ = 250 m.
2. α = (AB⃗, F⃗) = 20°, cos 20° ≈ 0,94.
3. W = 3 500 × 250 × cos 20° ≈ 822 000 J ≈ **8,2 × 10⁵ J**.
4. Un peu moins que 3 500 × 250 = 875 000 J : avec ce biais, une petite partie de la force ne travaille pas, c'est cohérent.
:::

::: piege
**Erreur : prendre un autre angle.** α est l'angle entre la force et le **déplacement**. Si l'énoncé donne l'angle avec la verticale, il faut d'abord en déduire l'angle avec AB⃗.
:::

::: verifie À toi : la valise à roulettes
Une poignée inclinée de 60° par rapport au sol horizontal est tirée avec 40 N sur 30 m (valeurs d'illustration). Quel travail ?

---

α = 60° : W = 40 × 30 × 0,50 = 600 J.
:::

::: retenir
W = ‖F⃗‖ × ‖AB⃗‖ × cos (AB⃗, F⃗).
:::

## ⚖️ Travail moteur, résistant, nul

La même formule donne parfois un nombre négatif.
Que signifie un travail négatif ?

::: figure Selon l'angle α entre AB⃗ et F⃗, la force aide, ne fait rien ou freine
<svg viewBox="0 0 360 198"><title>Force motrice, force sans travail, force résistante</title><rect x="33" y="100" width="44" height="22" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><path d="M55 134 L101 134" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M107 134 L99 137.6 L99 130.4 Z" fill="#0f172a"/><path d="M55 100 L95 100" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><path d="M55 100 L87.1 61.7" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M91 57.1 L88.6 65.5 L83.1 60.9 Z" fill="#0f6e56"/><path d="M73 100 A18 18 0 0 0 66.6 86.2" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="81" y="90" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α</text><circle cx="55" cy="100" r="3.2" fill="#0f172a"/><text x="103" y="61.1" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M98.5 49.1 L105.5 49.1" fill="none" stroke="#0f6e56" stroke-width="1.2"/><path d="M108.5 49.1 L103.5 46.5 L103.5 51.7 Z" fill="#0f6e56"/><text x="63" y="174" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α aigu</text><text x="63" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">W &gt; 0</text><text x="81" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB</text><path d="M72.5 140 L87.5 140" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M90.5 140 L85.5 137.4 L85.5 142.6 Z" fill="#0f172a"/><rect x="151" y="100" width="44" height="22" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><path d="M173 134 L219 134" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M225 134 L217 137.6 L217 130.4 Z" fill="#0f172a"/><path d="M173 100 L213 100" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><path d="M173 100 L173 50" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M173 44 L176.6 52 L169.4 52 Z" fill="#0f172a"/><path d="M191 100 A18 18 0 0 0 173 82" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="197" y="88" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α</text><circle cx="173" cy="100" r="3.2" fill="#0f172a"/><text x="185" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M180.5 36 L187.5 36" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M190.5 36 L185.5 33.4 L185.5 38.6 Z" fill="#0f172a"/><text x="181" y="174" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α droit</text><text x="181" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">W = 0</text><text x="199" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB</text><path d="M190.5 140 L205.5 140" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M208.5 140 L203.5 137.4 L203.5 142.6 Z" fill="#0f172a"/><rect x="276" y="100" width="44" height="22" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><path d="M298 134 L344 134" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M350 134 L342 137.6 L342 130.4 Z" fill="#0f172a"/><path d="M298 100 L338 100" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><path d="M298 100 L265.9 61.7" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M262 57.1 L269.9 60.9 L264.4 65.5 Z" fill="#b91c1c"/><path d="M316 100 A18 18 0 0 0 286.4 86.2" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="316" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α</text><circle cx="298" cy="100" r="3.2" fill="#0f172a"/><text x="250" y="61.1" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M245.5 49.1 L252.5 49.1" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M255.5 49.1 L250.5 46.5 L250.5 51.7 Z" fill="#b91c1c"/><text x="306" y="174" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">α obtus</text><text x="306" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">W &lt; 0</text><text x="324" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB</text><path d="M315.5 140 L330.5 140" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M333.5 140 L328.5 137.4 L328.5 142.6 Z" fill="#0f172a"/></svg>
:::

| Angle α = (AB⃗, F⃗) | cos α | La force est | Le travail est |
|---|---|---|---|
| aigu (α < 90°) | > 0 | motrice | **moteur**, positif |
| droit (α = 90°) | 0 | ni motrice ni résistante | **nul** |
| obtus (α > 90°) | < 0 | résistante | **résistant**, négatif |

Le travail est une **grandeur scalaire algébrique** : un nombre avec un signe, pas un vecteur. Pour une force opposée au déplacement, α = 180° et cos α = −1.

Quand **plusieurs** forces agissent sur un système, c'est la **somme de leurs travaux** qui compte pour la variation d'énergie. Exemple important : un solide en translation rectiligne **à vitesse constante** subit des forces qui se compensent (principe d'inertie). Tous ses points font le même déplacement AB⃗ : la somme de leurs travaux est le travail d'une force totale nulle, elle est donc **nulle**.

::: exemple Une charge montée à vitesse constante (valeurs d'illustration)
1. Un câble monte tout droit une charge de poids 500 N sur 6,0 m, à vitesse constante.
2. La tension du câble compense le poids : ‖T⃗‖ = 500 N, vers le haut.
3. Tension : α = 0°, W = 500 × 6,0 = **+3 000 J**, travail moteur.
4. Poids : α = 180°, W = 500 × 6,0 × (−1) = **−3 000 J**, travail résistant.
5. Somme : 0 J. Ce que le câble apporte, le poids le « retient » sous forme d'énergie potentielle du système {charge, Terre}.
:::

::: piege
**Erreur : donner toujours un travail positif.** Une force qui s'oppose au déplacement transfère de l'énergie dans l'autre sens : son travail est **négatif**.
:::

::: verifie À toi : le vent contraire
Un cycliste avance ; le vent exerce sur lui une force de 15 N, opposée au mouvement, sur 100 m (valeurs d'illustration). Travail du vent ?

---

α = 180° : W = 15 × 100 × (−1) = −1 500 J, travail résistant.
:::

::: retenir
α aigu : moteur (+) ; α droit : nul ; α obtus : résistant (−). Les travaux de plusieurs forces s'ajoutent avec leurs signes.
:::

## 🏔️ Le travail du poids

Un skieur part du haut d'une piste et arrive en bas par une trace qui zigzague.
Le travail de son poids dépend-il de tous ces virages ?

On découpe le chemin de A à B en une suite de **très petites portions**, presque droites. On calcule le travail sur chacune, puis on additionne. Sur chaque portion, seule compte la variation d'altitude. Sur un axe vertical z′z **orienté vers le bas**, dans le sens du poids, on obtient un résultat très simple.

::: propriete
**Travail du poids** — **W(P⃗)_A→B = ‖P⃗‖ × (z_B − z_A)**, avec z repéré sur un axe vertical orienté vers le bas. Il **ne dépend pas du chemin suivi** : seulement de la différence d'altitude entre le départ et l'arrivée.
- **Descente** : z_B > z_A, travail **moteur** (positif).
- **Montée** : z_B < z_A, travail **résistant** (négatif).
:::

::: figure Le poids travaille selon le dénivelé z_B − z_A, quelle que soit la courbe
<svg viewBox="0 0 352 240"><title>Poids d'un corps qui va de A à B sur un chemin courbe, axe vertical orienté vers le bas</title><path d="M35 25 L35 219" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M35 225 L31.4 217 L38.6 217 Z" fill="#0f172a"/><text x="35" y="16" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">z′</text><text x="47" y="224" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">z</text><path d="M35 50 L75 50" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M35 160 L255 160" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="29" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">z_A</text><text x="29" y="164" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">z_B</text><path d="M75 50 C160 45 150 165 255 160" fill="none" stroke="#1d4ed8" stroke-width="2.2"/><circle cx="75" cy="50" r="3.2" fill="#0f172a"/><circle cx="255" cy="160" r="3.2" fill="#0f172a"/><text x="75" y="41" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="268" y="156" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><circle cx="157.5" cy="105" r="7" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><path d="M157.5 105 L157.5 147" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M157.5 153 L153.9 145 L161.1 145 Z" fill="#b91c1c"/><text x="143.5" y="147" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><path d="M139 135 L146 135" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M149 135 L144 132.4 L144 137.6 Z" fill="#b91c1c"/><path d="M285 50 L285 154" fill="none" stroke="#0f6e56" stroke-width="1.8"/><path d="M285 160 L281.4 152 L288.6 152 Z" fill="#0f6e56"/><path d="M75 50 L291 50" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M255 160 L291 160" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="292" y="109" text-anchor="start" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">z_B − z_A</text></svg>
:::

En pratique : W = ‖P⃗‖ × h à la descente et −‖P⃗‖ × h à la montée, h étant la différence d'altitude entre A et B. Et ‖P⃗‖ = m × ‖g⃗‖.

Sur un **plan incliné** d'un angle β avec l'horizontale, on retrouve ce résultat : l'angle (AB⃗, P⃗) vaut 90° − β à la descente, donc cos (AB⃗, P⃗) = sin β, et AB × sin β est justement la hauteur descendue.

::: exemple Le rocher de l'avalanche
1. Un rocher de 1 tonne (1 000 kg) s'arrête 800 m plus bas qu'il n'est parti ; ‖g⃗‖ = 10 N·kg⁻¹.
2. ‖P⃗‖ = 1 000 × 10 = 10 000 N.
3. Descente : W(P⃗) = 10 000 × 800 = **8 × 10⁶ J**, travail moteur.
4. La trajectoire exacte du rocher n'a pas à être connue.
:::

::: piege
**Erreur : prendre la longueur de la piste à la place du dénivelé.** Une piste de 600 m qui descend de 90 m (valeurs d'illustration) : on calcule avec **90 m**.
:::

::: verifie À toi : l'escalier
Une fille de poids 450 N monte un escalier et gagne 3,0 m d'altitude (valeurs d'illustration). Travail de son poids ?

---

Montée : W = −450 × 3,0 = −1 350 J, travail résistant.
:::

::: retenir
W(P⃗) = ‖P⃗‖ × (z_B − z_A) : moteur à la descente, résistant à la montée, indépendant du chemin.
:::

## 🛤️ Chemin quelconque et frottements

Trois amis vont de A à B par trois sentiers différents. Le vent les pousse avec la même force.
Font-ils travailler cette force de la même façon ?

::: propriete
**Force constante, chemin quelconque** — **W(F⃗)_A→B = ‖F⃗‖ × ‖AB⃗‖ × cos (AB⃗, F⃗)**, où AB⃗ est le **vecteur déplacement**, du départ à l'arrivée. La longueur du sentier n'intervient pas.
:::

::: figure La même force constante, trois chemins : seul le vecteur AB⃗ compte
<svg viewBox="0 0 340 220"><title>Trois chemins de A à B avec la même force F constante</title><path d="M50 150 Q110 0 270 70" fill="none" stroke="#1d4ed8" stroke-width="2"/><path d="M50 150 Q230 200 270 70" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M50 150 L264.4 72.1" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M270 70 L263.7 76.1 L261.3 69.4 Z" fill="#0f172a"/><path d="M124.2 59.6 L156.2 71.2" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M161.8 73.2 L153.1 73.9 L155.6 67.1 Z" fill="#b91c1c"/><path d="M205.7 150.6 L237.6 162.2" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M243.2 164.2 L234.5 164.9 L237 158.1 Z" fill="#b91c1c"/><path d="M160 110 L191.9 121.6" fill="none" stroke="#b91c1c" stroke-width="2"/><path d="M197.6 123.7 L188.8 124.3 L191.3 117.6 Z" fill="#b91c1c"/><text x="172.2" y="73.6" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M167.8 61.6 L174.8 61.6" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M177.8 61.6 L172.8 59 L172.8 64.2 Z" fill="#b91c1c"/><circle cx="50" cy="150" r="3.6" fill="#0f172a"/><circle cx="270" cy="70" r="3.6" fill="#0f172a"/><text x="38" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="282" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="128" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB</text><path d="M119.5 126 L134.5 126" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M137.5 126 L132.5 123.4 L132.5 128.6 Z" fill="#0f172a"/></svg>
:::

Sur un chemin courbe, les **frottements** ne sont pas une force constante : leur direction change avec le mouvement. On retient surtout leur **signe**. Quand un solide glisse sur un support horizontal **fixe**, la réaction R⃗ est inclinée vers l'arrière d'un angle θ_m par rapport à la verticale. Alors (AB⃗, R⃗) = 90° + θ_m, angle obtus : **le travail de R⃗ est résistant**. De même, le frottement de l'air ou de l'eau **au repos** sur un corps qui les traverse effectue un travail négatif.

::: figure Solide qui glisse : la réaction R⃗, inclinée vers l'arrière, fait un angle obtus avec AB⃗
<svg viewBox="0 0 330 180"><title>Solide qui glisse vers la droite : la réaction du support est inclinée vers l'arrière</title><path d="M20 140 L310 140" fill="none" stroke="#0f172a" stroke-width="2"/><rect x="125" y="100" width="90" height="40" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5"/><path d="M170 140 L170 30" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><path d="M170 140 L130.3 54.8" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M127.7 49.4 L134.4 55.1 L127.9 58.1 Z" fill="#b91c1c"/><path d="M170 78 A62 62 0 0 0 143.8 83.8" fill="none" stroke="#0f172a" stroke-width="1.3"/><text x="154" y="69" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">θ_m</text><circle cx="170" cy="140" r="3.2" fill="#0f172a"/><text x="113.7" y="53.4" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><path d="M109.2 41.4 L116.2 41.4" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M119.2 41.4 L114.2 38.8 L114.2 44 Z" fill="#b91c1c"/><path d="M225 82 L289 82" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M295 82 L287 85.6 L287 78.4 Z" fill="#0f172a"/><text x="260" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB</text><path d="M251.5 90 L266.5 90" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M269.5 90 L264.5 87.4 L264.5 92.6 Z" fill="#0f172a"/><text x="165" y="163" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">support fixe</text></svg>
:::

Attention : un support **mobile** peut au contraire **entraîner** un objet. Sur un tapis roulant qui monte, le frottement du tapis sur la valise est dirigé dans le sens du mouvement et l'empêche de glisser vers le bas : il est alors **moteur**.

::: exemple La caisse freinée (valeurs d'illustration)
1. Une caisse glisse sur un sol fixe en ligne droite sur 6,0 m ; le frottement, de valeur constante 30 N, est opposé au mouvement.
2. Sa direction : α = 180°, cos α = −1.
3. W = 30 × 6,0 × (−1) = **−180 J**, travail résistant : la caisse cède de l'énergie, le sol et la caisse s'échauffent.
:::

::: piege
**Erreur : « le frottement est toujours résistant ».** Cela vaut pour le **glissement sur un support fixe** (ou un fluide au repos). Un tapis qui entraîne un objet lui fournit un travail moteur.
:::

::: verifie À toi : la luge qui glisse
Une luge glisse sur la neige d'une piste. Le travail du frottement de la neige est-il positif ou négatif ?

---

Négatif : la piste est un support fixe, le frottement s'oppose au glissement.
:::

::: retenir
Force constante : seul AB⃗ compte. Glissement sur support fixe : travail des frottements négatif.
:::

## ⏱️ La puissance mécanique

Pour remplir le même réservoir, il faut 2 jours à la main, une demi-journée avec un animal, 1 heure avec une électropompe.
Qu'est-ce qui change, puisque l'eau montée est la même ?

Le travail est le même : la même eau, à la même hauteur. C'est la **rapidité** du transfert qui change.

::: definition
**Puissance moyenne** — le débit moyen d'un transfert d'énergie par travail : **𝒫 = W / Δt**, avec W en J, Δt en s et 𝒫 en **watt (W)**. On a aussi W = 𝒫 × Δt.
**Puissance d'une force** — pour une force constante et un mouvement rectiligne de vitesse moyenne V = ‖AB⃗‖ / Δt : **𝒫 = ‖F⃗‖ × V × cos α**, avec V en m·s⁻¹ et α = (AB⃗, F⃗).
:::

Attention à la lettre W : elle désigne le **travail** (grandeur) et aussi le **watt** (unité). Le symbole 𝒫, en écriture cursive, est la puissance ; P⃗ reste le poids.

Ordres de grandeur du manuel : moteur Diesel d'un poids lourd, 300 kW ; navire de guerre, 60 000 kW. Un moteur à essence va de quelques kW (petit moteur) à des dizaines de kW (voiture).

::: exemple La pompe
1. Une pompe monte 120 litres d'eau par minute à 20 m au-dessus du niveau de l'eau ; ‖g⃗‖ = 10 N·kg⁻¹, 1 L d'eau a une masse de 1 kg.
2. En une heure : m = 120 × 60 = 7 200 kg, ‖P⃗‖ = 72 000 N.
3. Travail à fournir : W = 72 000 × 20 = 1,44 × 10⁶ J.
4. Δt = 3 600 s : 𝒫 = 1,44 × 10⁶ / 3 600 = **400 W**, sans compter les pertes.
:::

::: piege
**Erreur : oublier de convertir.** 𝒫 = W / Δt donne des watts seulement avec des **joules** et des **secondes**. Une durée en minutes se multiplie par 60.
:::

::: verifie À toi : le remorqueur
Un câble tire un bateau avec 2 000 N, dans la direction du mouvement, à 3,0 m·s⁻¹ (valeurs d'illustration). Puissance de cette force ?

---

α = 0° : 𝒫 = 2 000 × 3,0 × 1 = 6 000 W = 6 kW.
:::

::: retenir
𝒫 = W / Δt ; pour une force constante, 𝒫 = ‖F⃗‖ × V × cos α.
:::

## ⚙️ Machines simples et rendement

Un treuil permet de monter un seau lourd avec une main peu chargée.
Obtient-on alors de l'énergie gratuitement ?

Le levier, la poulie et le treuil **transmettent les forces** en modifiant leurs caractéristiques. Étudions le treuil. La main agit sur une manivelle de rayon R et la corde de la charge s'enroule sur un tambour de rayon r. On monte très lentement : le treuil est en équilibre à chaque instant, et les moments se compensent : ‖T⃗‖ × r = ‖F⃗‖ × R, avec ‖T⃗‖ la tension du câble de la charge.

::: figure Treuil vu dans l'axe : F⃗ agit au grand rayon R, la charge pend au petit rayon r
<svg viewBox="0 0 330 235"><title>Treuil vu dans l'axe : la main tire au rayon R, la charge pend au rayon r</title><circle cx="150" cy="90" r="75" fill="#eff6ff" stroke="#0f172a" stroke-width="1.5"/><circle cx="150" cy="90" r="30" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><circle cx="150" cy="90" r="4" fill="#0f172a"/><text x="150" y="81" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Δ</text><path d="M150 90 L225 90" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="202" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><path d="M150 90 L120 90" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="135" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">r</text><path d="M120 90 L120 175" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="103" y="175" width="34" height="28" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="120" y="224" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">charge</text><path d="M120 175 L120 136" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M120 130 L123.6 138 L116.4 138 Z" fill="#0f6e56"/><text x="135" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">T</text><path d="M130.5 140 L137.5 140" fill="none" stroke="#0f6e56" stroke-width="1.2"/><path d="M140.5 140 L135.5 137.4 L135.5 142.6 Z" fill="#0f6e56"/><path d="M225 90 L225 154" fill="none" stroke="#b91c1c" stroke-width="2.4"/><path d="M225 160 L221.4 152 L228.6 152 Z" fill="#b91c1c"/><text x="241" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M236.5 128 L243.5 128" fill="none" stroke="#b91c1c" stroke-width="1.2"/><path d="M246.5 128 L241.5 125.4 L241.5 130.6 Z" fill="#b91c1c"/><circle cx="225" cy="90" r="3.2" fill="#0f172a"/><text x="235" y="188" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">main</text></svg>
:::

Quand le treuil tourne d'un angle θ (en radians), la main parcourt R × θ et la charge monte de r × θ. Donc W(F⃗) = ‖F⃗‖ × R × θ et W(T⃗) = ‖T⃗‖ × r × θ : les deux travaux sont **égaux**. La machine change la force, pas le travail.

::: definition
**Machine simple** — système qui permet de transférer une quantité d'énergie par travail.
**Rendement** — **ρ = W_restitué / W_reçu**. Machine idéale : ρ = 1. Machine réelle : **ρ < 1**, car des pertes existent (frottements sur l'axe, rigidité et masse des câbles ; pour un levier, barre qui fléchit ou appui qui s'écrase).
:::

Le rendement, un nombre sans unité, se note aussi en pourcentage. Ici ρ désigne le rendement, pas la résistivité du chapitre sur les conducteurs.

::: exemple Un treuil réel (valeurs d'illustration)
1. r = 5,0 cm, R = 20 cm, charge de 200 N. Sans pertes : ‖F⃗‖ = 200 × 5,0 / 20 = 50 N.
2. On mesure en réalité 62,5 N à la main.
3. La charge monte de 1,0 m : W_restitué = 200 × 1,0 = 200 J.
4. La main parcourt 4 fois plus, soit 4,0 m : W_reçu = 62,5 × 4,0 = 250 J.
5. ρ = 200 / 250 = **0,80**, soit 80 %. Les 50 J manquants sont partis en frottements.
:::

::: piege
**Erreur : croire qu'on gagne du travail parce qu'on gagne de la force.** Une force divisée par 4 s'exerce sur une distance multipliée par 4. Un rendement supérieur à 1 est impossible.
:::

::: verifie À toi : le levier
Un levier reçoit 90 J et en restitue 81 J (valeurs d'illustration). Rendement ? Est-il idéal ?

---

ρ = 81 / 90 = 0,90 : machine réelle, puisque ρ < 1.
:::

::: retenir
ρ = W_restitué / W_reçu ≤ 1 : une machine simple modifie la force, jamais en créant du travail.
:::
