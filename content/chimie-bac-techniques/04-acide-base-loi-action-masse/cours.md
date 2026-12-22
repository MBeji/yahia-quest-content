# 🧪 Acides et bases — la loi d'action de masse

> 💡 «Une constante suffit pour dire jusqu'où un ion H⁺ acceptera de changer de main.»

Des eaux de pluie aux flacons du laboratoire, une même opération revient : un ion H⁺ passe d'une entité à une autre. Huit notions permettent de la chiffrer : le couple et la réaction acide-base, le produit ionique de l'eau, la loi d'action de masse, la force mesurée par τ_f, la constante d'acidité, la constante de basicité, le classement des acides et des bases, puis la constante d'une réaction entre deux couples. On suppose acquis le tableau d'avancement et le taux τ_f (chapitre 1), la fonction Π et la constante K (chapitre 2), les lois de modération (chapitre 3) et la relation [H₃O⁺] = 10⁻ᵖᴴ.

## 🔁 Couples et réaction acide-base

Le fluorure d'hydrogène HF et l'ammoniac NH₃ réagissent : HF + NH₃ → NH₄⁺ + F⁻. Aucun électron n'est échangé, pourtant de nouvelles entités apparaissent.
Qu'est-ce qui passe d'une entité à l'autre ?

::: definition
**Acide, base, couple, réaction acide-base** — Un monoacide de Brönsted (acide) est une entité, chargée ou non, capable de libérer un ion H⁺ ; une monobase (base) est capable d'en capter un. Un couple AH/A⁻ réunit un acide et sa base conjuguée, liés par l'équation formelle AH ⇄ H⁺ + A⁻. Une réaction acide-base est un transfert d'ion H⁺ de l'acide d'un couple vers la base d'un autre couple : elle fait intervenir deux couples.
:::

| Couple | Équation formelle |
| ------ | ----------------- |
| HF/F⁻ | HF ⇄ H⁺ + F⁻ |
| NH₄⁺/NH₃ | NH₄⁺ ⇄ H⁺ + NH₃ |
| H₃O⁺/H₂O | H₃O⁺ ⇄ H⁺ + H₂O |
| H₂O/OH⁻ | H₂O ⇄ H⁺ + OH⁻ |

Dans chaque ligne, les deux entités du couple ne diffèrent que d'un ion H⁺, charge comprise.

::: exemple Retrouver HF + NH₃ → NH₄⁺ + F⁻

1. HF devient F⁻ : il a perdu H⁺, on écrit HF ⇄ H⁺ + F⁻.
2. NH₃ devient NH₄⁺ : il a gagné H⁺, on écrit l'équation dans ce sens, NH₃ + H⁺ ⇄ NH₄⁺.
3. On additionne les deux équations : H⁺ figure des deux côtés et disparaît, car il ne fait que passer de HF à NH₃.
4. Il reste HF + NH₃ → NH₄⁺ + F⁻, qui met bien en jeu les couples HF/F⁻ et NH₄⁺/NH₃.

:::

::: piege
**Erreur : former un couple avec les deux réactifs.** On écrit « HF/NH₃ ». C'est tentant parce que les deux sont côte à côte dans l'équation, mais un couple réunit deux entités qui ne diffèrent que d'un ion H⁺ : ici HF/F⁻ et NH₄⁺/NH₃.
:::

::: verifie À toi : un ion carbonate
Dans CO₃²⁻ + HI → HCO₃⁻ + I⁻, quels sont les deux couples ?

---

HI perd H⁺ et donne I⁻ : couple HI/I⁻. CO₃²⁻ le capte et donne HCO₃⁻ : couple HCO₃⁻/CO₃²⁻.
:::

::: retenir
Réaction acide-base : transfert d'un ion H⁺ entre deux couples ; un couple réunit deux entités qui diffèrent d'un seul H⁺.
:::

## 💧 L'eau s'ionise : le produit ionique Kₑ

Quand de la vapeur d'eau se condense, le liquide ne contient d'abord que des molécules H₂O. Pourtant l'eau pure conduit très faiblement le courant.
Quels ions apparaissent, et en quelle proportion ?

::: definition
**Ionisation propre de l'eau** — H₂O + H₂O ⇄ H₃O⁺ + OH⁻, réaction acide-base des couples H₃O⁺/H₂O et H₂O/OH⁻. L'eau, solvant, n'apparaît pas dans Π = [H₃O⁺][OH⁻]. À l'équilibre, [H₃O⁺][OH⁻] = Kₑ, le produit ionique de l'eau, qui ne dépend que de la température : Kₑ = 10⁻¹⁴ à 25 °C.
:::

| θ (°C) | 0 | 25 | 40 | 60 | 80 |
| ------ | --- | --- | --- | --- | --- |
| Kₑ | 1,1·10⁻¹⁵ | 1,0·10⁻¹⁴ | 3,0·10⁻¹⁴ | 1,0·10⁻¹³ | 2,5·10⁻¹³ |

Kₑ croît avec la température : d'après la loi de modération, l'ionisation de l'eau est endothermique. Elle reste toujours très limitée.

::: exemple De la condensation à l'équilibre, à 25 °C

1. À l'instant de la condensation, [H₃O⁺] = [OH⁻] = 0, donc Π = 0, inférieure à Kₑ : l'ionisation a lieu.
2. Elle s'arrête quand Π = 10⁻¹⁴, car c'est la valeur d'équilibre.
3. Chaque acte donne un ion de chaque sorte : [H₃O⁺] = [OH⁻] = √Kₑ = 10⁻⁷ mol·L⁻¹, soit pH = 7.
4. Dans une solution de pH 12,00, [H₃O⁺] = 10⁻¹² mol·L⁻¹, donc [OH⁻] = Kₑ / [H₃O⁺] = 10⁻² mol·L⁻¹.

:::

::: piege
**Erreur : appliquer 10⁻ᵖᴴ aux ions OH⁻.** On écrit [OH⁻] = 10⁻¹² à pH 12. C'est tentant par réflexe, mais 10⁻ᵖᴴ donne [H₃O⁺] ; [OH⁻] se calcule ensuite par Kₑ, à la température de la solution.
:::

::: verifie À toi : à 60 °C
Une solution a [H₃O⁺] = 5,0·10⁻¹⁰ mol·L⁻¹ à 60 °C. Calculer [OH⁻].

---

À 60 °C, Kₑ = 1,0·10⁻¹³ : [OH⁻] = 1,0·10⁻¹³ / 5,0·10⁻¹⁰ = 2,0·10⁻⁴ mol·L⁻¹.
:::

::: retenir
[H₃O⁺][OH⁻] = Kₑ à l'équilibre ; Kₑ ne dépend que de la température (10⁻¹⁴ à 25 °C).
:::

## ⚖️ La loi d'action de masse et le sens d'évolution

On réunit des ions ammonium NH₄⁺, des ions éthanoate CH₃CO₂⁻, de l'ammoniac et de l'acide éthanoïque.
Dans quel sens le transfert de H⁺ va-t-il se faire ?

::: definition
**Loi d'action de masse** — Pour Acide₁ + Base₂ ⇄ Acide₂ + Base₁ : Π = [Acide₂][Base₁] / ([Acide₁][Base₂]), et Π = K à l'équilibre dynamique. K ne dépend que de la température ; l'eau solvant n'apparaît pas. Si Π < K, la réaction directe est spontanée ; si Π > K, c'est la réaction inverse. Les réactions acide-base sont instantanées.
:::

| K | à partir de quantités égales de réactifs | exemple |
| --- | --- | --- |
| très grande | réaction pratiquement totale | NH₃ + HI : K = 2·10¹⁹ |
| moyenne | moyennement limitée | NH₄⁺ + CH₃CO₂⁻ : K = 3·10⁻⁵ |
| extrêmement faible | extrêmement limitée | CH₃NH₃⁺ + Cl⁻ : K = 2·10⁻¹⁵ |

Le classement de ces exemples est celui du manuel : K dit jusqu'où va la réaction, jamais à quelle vitesse.

::: exemple Deux états de NH₄⁺ + CH₃CO₂⁻ ⇄ NH₃ + CH₃CO₂H (K = 3·10⁻⁵)

1. S₁ : [NH₄⁺] = 0,01 ; [CH₃CO₂⁻] = 0,2 ; [NH₃] = 0,05 ; [CH₃CO₂H] = 0,02 (mol·L⁻¹).
2. Π = (0,05 × 0,02) / (0,01 × 0,2) = 0,5. Comme Π > K, la réaction inverse se produit.
3. S₂ : [NH₄⁺] = [CH₃CO₂⁻] = 0,01 ; [NH₃] = 10⁻³ ; [CH₃CO₂H] = 10⁻⁶.
4. Π = (10⁻³ × 10⁻⁶) / (10⁻² × 10⁻²) = 10⁻⁵ < K : la réaction directe se produit.

:::

::: piege
**Erreur : juger le sens d'après les concentrations.** Dans S₂ on voit beaucoup plus de NH₃ que de CH₃CO₂H et l'on conclut au sens inverse. C'est tentant, mais seul le quotient Π, comparé à K, décide.
:::

::: verifie À toi : un produit absent
Un mélange contient NH₄⁺ et CH₃CO₂⁻ mais pas de NH₃. Quel est le sens d'évolution ?

---

[NH₃] = 0 donne Π = 0, inférieure à K même très petite : la réaction directe, la seule possible.
:::

::: retenir
Π = K à l'équilibre ; Π < K : sens direct ; Π > K : sens inverse.
:::

## 🎯 Fort ou faible : le taux d'avancement final

Deux solutions d'acides à 1,0·10⁻² mol·L⁻¹ sont plongées tour à tour sous la sonde d'un pH-mètre : il affiche 2,00 pour l'une, 3,40 pour l'autre.
Les deux acides ont-ils autant réagi avec l'eau ?

::: definition
**Fort, faible** — Un acide est fort si sa réaction avec l'eau est totale (τ_f = 1), faible si elle est limitée (τ_f < 1). Même définition pour une base et sa réaction avec l'eau, qui forme des ions OH⁻. En négligeant les ions dus à l'eau : τ_f = 10⁻ᵖᴴ / C pour un acide, τ_f = Kₑ·10ᵖᴴ / C pour une base.
:::

| solution à 1,0·10⁻² mol·L⁻¹ | pH | τ_f | conclusion |
| --- | --- | --- | --- |
| acide chlorhydrique HCl | 2,00 | 1 | acide fort |
| acide méthanoïque HCO₂H | 2,90 | 0,126 | acide faible |
| acide éthanoïque CH₃CO₂H | 3,40 | 0,04 | acide faible |
| hydroxyde de sodium | 12,00 | 1 | base forte |
| ammoniac NH₃ | 10,60 | 0,04 | base faible |

Ce sont les mesures du manuel : à concentration égale, plus τ_f est petit, plus l'acide reste sous sa forme moléculaire.

::: exemple Calculer τ_f de l'acide éthanoïque

1. La réaction est CH₃CO₂H + H₂O ⇄ CH₃CO₂⁻ + H₃O⁺.
2. L'eau est en excès : x_max = C·V.
3. Chaque unité d'avancement forme un ion H₃O⁺ : x_f = 10⁻ᵖᴴ·V.
4. τ_f = x_f / x_max = 10⁻³·⁴⁰ / 1,0·10⁻² = 4,0·10⁻² : la réaction est limitée.

:::

La dilution augmente τ_f d'un acide faible : pour le même acide éthanoïque, le manuel relève τ_f = 0,02 à 5,0·10⁻² mol·L⁻¹ (pH 3,0) et τ_f = 0,126 à 1,0·10⁻³ mol·L⁻¹ (pH 3,9).

::: piege
**Erreur : inverser le rapport.** Écrire τ_f = C / [H₃O⁺] donne 25 pour l'acide éthanoïque. C'est tentant quand on divise le grand nombre par le petit, mais τ_f = x_f / x_max ne dépasse jamais 1.
:::

::: verifie À toi : une base
Une solution de base à 2,0·10⁻³ mol·L⁻¹ a un pH de 11,30. Forte ou faible ?

---

τ_f = 10⁻¹⁴·10¹¹·³ / 2,0·10⁻³ = 2,0·10⁻³ / 2,0·10⁻³ = 1,0 : la réaction est totale, la base est forte.
:::

::: retenir
τ_f = 10⁻ᵖᴴ / C (acide) ou Kₑ·10ᵖᴴ / C (base) ; τ_f = 1 : fort ; τ_f < 1 : faible.
:::

## 📏 La constante d'acidité Kₐ

Puisque τ_f change avec la dilution, il ne permet pas de comparer deux acides pris à des concentrations différentes.
Quel nombre reste le même quelle que soit la dilution ?

::: definition
**Constante d'acidité** — On compare tous les acides à un acide de référence, H₃O⁺. Kₐ est la constante de Acide + H₂O ⇄ H₃O⁺ + Base : Kₐ = [H₃O⁺][Base] / [Acide] à l'équilibre. Elle ne dépend que de la température. On pose pKₐ = −log Kₐ, soit Kₐ = 10⁻ᵖᴷᵃ. Un acide est d'autant plus fort que Kₐ est grande, donc que pKₐ est petit.
:::

| couple | Kₐ (25 °C) | pKₐ |
| --- | --- | --- |
| HNO₂/NO₂⁻ | 5,0·10⁻⁴ | 3,30 |
| HCO₂H/HCO₂⁻ | 1,8·10⁻⁴ | 3,75 |
| CH₃CO₂H/CH₃CO₂⁻ | 1,8·10⁻⁵ | 4,75 |
| NH₄⁺/NH₃ | 5,6·10⁻¹⁰ | 9,25 |

En descendant, Kₐ diminue et pKₐ augmente : l'acide est de plus en plus faible.

::: exemple Retrouver Kₐ à partir d'un pH

1. Solution d'acide éthanoïque, C = 1,0·10⁻² mol·L⁻¹, pH 3,40 : [H₃O⁺] = 4,0·10⁻⁴ mol·L⁻¹.
2. La réaction forme autant de CH₃CO₂⁻ que de H₃O⁺ : [CH₃CO₂⁻] = 4,0·10⁻⁴ mol·L⁻¹.
3. τ_f = 0,04 : on confond [CH₃CO₂H] avec C.
4. Kₐ ≈ (4,0·10⁻⁴)² / 1,0·10⁻² = 1,6·10⁻⁵, proche de la valeur de la table.

:::

::: piege
**Erreur : lire un grand pKₐ comme un acide fort.** C'est tentant, car « grand » évoque « fort », mais pKₐ = −log Kₐ varie en sens inverse de Kₐ.
:::

::: verifie À toi : deux acides
Lequel est le plus fort, HClO (pKₐ = 7,50) ou HF (pKₐ = 3,20) ?

---

HF : son pKₐ est le plus petit, donc son Kₐ est le plus grand.
:::

::: retenir
Kₐ = [H₃O⁺][Base] / [Acide] ; acide d'autant plus fort que Kₐ est grande et pKₐ petit.
:::

## 🪞 La constante de basicité K_b

L'ion éthanoate capte un peu d'ions H⁺ à l'eau : une solution d'éthanoate de sodium est basique.
Comment chiffrer la force d'une base, et la relier à celle de son acide ?

::: definition
**Constante de basicité** — La base de référence est OH⁻. K_b est la constante de Base + H₂O ⇄ Acide + OH⁻ : K_b = [Acide][OH⁻] / [Base] à l'équilibre, et pK_b = −log K_b. Une base est d'autant plus forte que K_b est grande, donc que pK_b est petit. Pour un même couple, Kₐ·K_b = Kₑ, soit pKₐ + pK_b = pKₑ (14 à 25 °C).
:::

La somme des deux réactions d'un couple redonne l'ionisation de l'eau ; leurs fonctions Π se multiplient :

| réaction | constante |
| --- | --- |
| AH + H₂O ⇄ A⁻ + H₃O⁺ | Kₐ |
| A⁻ + H₂O ⇄ AH + OH⁻ | K_b |
| somme : 2 H₂O ⇄ H₃O⁺ + OH⁻ | Kₑ = Kₐ·K_b |

L'acide et la base du couple se simplifient dans le produit, il ne reste que [H₃O⁺][OH⁻].

::: exemple La basicité de l'ion éthanoate

1. CH₃CO₂⁻ + H₂O ⇄ CH₃CO₂H + OH⁻.
2. pK_b = 14 − pKₐ = 14 − 4,75 = 9,25.
3. K_b = 10⁻⁹·²⁵ = 5,6·10⁻¹⁰ : très peu d'ions éthanoate captent un H⁺.

:::

::: piege
**Erreur : calculer pK_b avec le pKₐ d'un autre couple.** C'est tentant quand plusieurs pKₐ sont donnés ; la somme 14 ne vaut que pour l'acide et la base d'un même couple.
:::

::: verifie À toi : l'ammoniac
pKₐ(NH₄⁺/NH₃) = 9,25. Calculer K_b de NH₃ à 25 °C.

---

pK_b = 14 − 9,25 = 4,75, donc K_b = 10⁻⁴·⁷⁵ = 1,8·10⁻⁵.
:::

::: retenir
K_b = [Acide][OH⁻] / [Base] ; Kₐ·K_b = Kₑ : plus l'acide est fort, plus sa base conjuguée est faible.
:::

## 🪜 Classer : forts, faibles, inertes

HCl réagit totalement avec l'eau, l'acide éthanoïque partiellement, le méthanol CH₃OH pratiquement pas.
Où placer les frontières entre ces trois comportements ?

::: definition
**Trois familles** — Les couples de l'eau servent de frontières. Un acide plus fort que H₃O⁺ (pKₐ < −1,74) est fort et sa base est inerte. Entre −1,74 et 15,74, l'acide et la base sont faibles. Un acide moins fort que H₂O (pKₐ > 15,74) est inerte et sa base est forte.
:::

::: figure Plus un acide est haut sur l'échelle, plus il est fort ; sa base conjuguée, en face, est d'autant plus faible
<svg viewBox="0 0 340 370"><title>Échelle verticale des pKa : acides à gauche, bases conjuguées à droite</title><rect x="60" y="40.0" width="220" height="50.9" fill="#2563eb" fill-opacity="0.12" stroke="#2563eb" stroke-width="1"/><rect x="60" y="90.9" width="220" height="169.2" fill="#0f6e56" fill-opacity="0.12" stroke="#0f6e56" stroke-width="1"/><rect x="60" y="260.1" width="220" height="79.9" fill="#64748b" fill-opacity="0.12" stroke="#64748b" stroke-width="1"/><line x1="170" y1="36" x2="170" y2="348" stroke="#0f172a" stroke-width="1.6"/><polygon points="170,356 166,346 174,346" fill="#0f172a"/><text x="176" y="366" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pKₐ</text><text x="110" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">acides</text><text x="230" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bases conjuguées</text><circle cx="170" cy="40.0" r="4" fill="#0f172a"/><text x="158" y="44.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">HCl</text><text x="182" y="44.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Cl⁻</text><circle cx="170" cy="90.9" r="4" fill="#0f172a"/><text x="158" y="94.9" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H₃O⁺</text><text x="182" y="94.9" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H₂O</text><circle cx="170" cy="153.7" r="4" fill="#0f172a"/><text x="158" y="157.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">CH₃CO₂H</text><text x="182" y="157.7" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">CH₃CO₂⁻</text><circle cx="170" cy="197.3" r="4" fill="#0f172a"/><text x="158" y="201.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NH₄⁺</text><text x="182" y="201.3" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NH₃</text><circle cx="170" cy="260.1" r="4" fill="#0f172a"/><text x="158" y="264.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H₂O</text><text x="182" y="264.1" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OH⁻</text><circle cx="170" cy="330.3" r="4" fill="#0f172a"/><text x="158" y="334.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NH₃</text><text x="182" y="334.3" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NH₂⁻</text><text x="20" y="69.2" text-anchor="start" font-size="11" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">forts</text><text x="20" y="131.1" text-anchor="start" font-size="11" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">faibles</text><text x="20" y="300.5" text-anchor="start" font-size="11" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">inertes</text><text x="322" y="69.2" text-anchor="end" font-size="11" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">inertes</text><text x="322" y="131.1" text-anchor="end" font-size="11" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">faibles</text><text x="322" y="300.5" text-anchor="end" font-size="11" font-weight="700" fill="#334155" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fortes</text><text x="322" y="94.9" text-anchor="end" font-size="10" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1,74</text><text x="322" y="264.1" text-anchor="end" font-size="10" font-weight="700" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15,74</text></svg>
:::

Les deux bornes, −1,74 et 15,74, sont les pKₐ de H₃O⁺/H₂O et de H₂O/OH⁻ ; la figure place des couples à titre d'exemples.

::: exemple D'où viennent les deux bornes ?

1. Pour ces deux couples, l'eau n'est plus seulement le solvant : on garde [H₂O] ≈ 55,5 mol·L⁻¹.
2. Pour H₃O⁺/H₂O, Kₐ = [H₃O⁺][H₂O] / [H₃O⁺] = 55,5, donc pKₐ = −1,74.
3. Pour H₂O/OH⁻, Kₐ = Kₑ / [H₂O] = 1,8·10⁻¹⁶, donc pKₐ = 15,74.
4. Par pKₐ + pK_b = 14 : la base H₂O a un pK_b de 15,74, la base OH⁻ un pK_b de −1,74.

:::

::: piege
**Erreur : « acide fort, donc base conjuguée forte ».** C'est tentant à cause du mot répété, mais Kₐ·K_b est constant : la base d'un acide fort est inerte, celle d'un acide inerte est forte.
:::

::: verifie À toi : le méthanol
pKₐ(CH₃OH/CH₃O⁻) = 15,9. Que sont CH₃OH et CH₃O⁻ ?

---

15,9 dépasse 15,74 : CH₃OH est un acide inerte et CH₃O⁻ une base forte.
:::

::: retenir
pKₐ < −1,74 : acide fort, base inerte ; entre les deux bornes : faibles ; pKₐ > 15,74 : acide inerte, base forte.
:::

## 🧮 La constante d'une réaction entre deux couples

On mélange des ions éthylammonium C₂H₅NH₃⁺ et des ions méthanoate HCO₂⁻ : C₂H₅NH₃⁺ + HCO₂⁻ ⇄ C₂H₅NH₂ + HCO₂H. Les pKₐ valent 10,8 et 3,8 (valeurs de l'exercice résolu du manuel).
Sans faire d'expérience, jusqu'où ira cette réaction ?

::: definition
**K et les Kₐ** — Pour Acide₁ + Base₂ ⇄ Acide₂ + Base₁ : K = Kₐ₁ / Kₐ₂, avec Kₐ₁ celui de l'acide écrit à gauche et Kₐ₂ celui de l'acide écrit à droite. En multipliant Π en haut et en bas par [H₃O⁺], on retrouve ce quotient. Si K > 1, Acide₁ est plus fort que Acide₂ ; si K < 1, c'est l'inverse.
:::

| somme d'équations | constantes |
| --- | --- |
| Acide₁ + H₂O ⇄ Base₁ + H₃O⁺ | Kₐ₁ |
| Base₂ + H₃O⁺ ⇄ Acide₂ + H₂O | 1 / Kₐ₂ |
| total : la réaction étudiée | K = Kₐ₁ / Kₐ₂ |

La seconde ligne est l'inverse de la réaction d'acidité du second couple.

Cas limite : quand l'eau solvant figure dans l'équation, elle n'apparaît pas dans Π, et l'on n'emploie ni 55,5 ni 1,8·10⁻¹⁶. Ainsi Base + H₃O⁺ ⇄ Acide + H₂O a pour constante 1 / Kₐ, et Acide + OH⁻ ⇄ Base + H₂O a pour constante Kₐ / Kₑ.

::: exemple Les deux systèmes de l'exercice résolu

1. K = 10⁻¹⁰·⁸ / 10⁻³·⁸ = 10⁻⁷ : la réaction directe est très limitée.
2. S₁ : [C₂H₅NH₃⁺] = [HCO₂⁻] = 0,001 et [C₂H₅NH₂] = [HCO₂H] = 0,01 mol·L⁻¹ donnent Π = 100 > K.
3. La réaction inverse se produit, presque totalement, car sa constante vaut 10⁷.
4. S₂ sans C₂H₅NH₂ : Π = 0 < K, la réaction directe a lieu, mais si peu qu'elle est difficile à déceler.

:::

::: piege
**Erreur : prendre Kₐ du produit au numérateur.** On trouve alors 10⁷ au lieu de 10⁻⁷. C'est tentant puisque Π met les produits en haut ; vérifie avec les forces : HCO₂H, le plus fort, est formé ici, donc K doit être petite.
:::

::: verifie À toi : une autre réaction
pKₐ(HNO₂) = 3,30 et pKₐ(NH₄⁺) = 9,25. Calculer K pour HNO₂ + NH₃ ⇄ NO₂⁻ + NH₄⁺.

---

K = 10^(9,25 − 3,30) = 10⁵·⁹⁵ ≈ 8,9·10⁵ : réaction pratiquement totale.
:::

::: retenir
K = Kₐ(acide à gauche) / Kₐ(acide à droite) = 10^(pKₐ droite − pKₐ gauche).
:::

> 🏆 Tu sais maintenant mesurer la force d'un acide, classer les couples et prévoir où va un transfert de H⁺. Le chapitre suivant calcule le pH des solutions.
