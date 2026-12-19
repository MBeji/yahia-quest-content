# ⚗️ Dissolution et précipitation des électrolytes — jusqu'où l'eau dissout, quand le solide revient

> 💡 «L'eau ne dissout pas sans limite, et des ions qui se rencontrent peuvent redevenir solides : savoir prévoir l'un et l'autre, c'est comprendre les eaux naturelles comme les dépôts dans les conduites.»

Les eaux de montagne du sud tunisien contiennent des ions, arrachés aux roches qu'elles traversent ; dans les conduites d'eau, un dépôt solide finit par se former. Huit notions expliquent ces deux mouvements opposés : la solution saturée et la solubilité, la masse qu'on peut dissoudre, la nature du soluté et du solvant, l'effet de la température, la réaction de précipitation, le rôle des concentrations, le rôle des ions, et les calculs d'une précipitation complète. On suppose acquis la concentration molaire C = n / V, la relation n = m / M, l'équation de dissociation d'un électrolyte avec [ion] = k × C, et la distinction entre électrolyte fort et électrolyte faible.

## 🧂 La solution saturée et la solubilité

Dans un tube contenant 10 cm³ d'eau, on introduit 2 g de chlorure de sodium : en agitant, tout se dissout. On continue à ajouter du sel peu à peu ; vers 3,7 g, du solide reste au fond malgré l'agitation.
Peut-on dissoudre n'importe quelle quantité de sel dans un volume d'eau donné, et comment chiffrer la limite ?

::: definition
**Solution saturée et solubilité** — La dissolution d'un électrolyte est limitée. Quand l'électrolyte ne se dissout plus, la solution est dite **saturée**.
La **solubilité** s d'un soluté, à une température donnée, est sa concentration dans la solution saturée : s = C_sat. Elle s'exprime en mol·L⁻¹ ou en g·L⁻¹.
:::

::: figure À gauche, tout le solide s'est dissous : la solution n'est pas saturée. À droite, du solide reste au fond : la solution est saturée et sa concentration vaut s
<svg viewBox="0 0 340 235"><title>Deux tubes à essais : l'un sans dépôt, l'autre avec du solide non dissous au fond</title>
<path d="M80 70 V180 Q80 205 105 205 Q130 205 130 180 V70 Z" fill="#e0f2fe" stroke="none"/>
<path d="M80 30 V180 Q80 205 105 205 Q130 205 130 180 V30" stroke="#0f172a" stroke-width="2" fill="none"/>
<path d="M210 70 V180 Q210 205 235 205 Q260 205 260 180 V70 Z" fill="#e0f2fe" stroke="none"/>
<path d="M211 184 Q214 203 235 204 Q256 203 259 184 Z" fill="#cbd5e1" stroke="#475569" stroke-width="1.2"/>
<g fill="#ffffff" stroke="#475569" stroke-width="1"><circle cx="222" cy="190" r="2.5"/><circle cx="234" cy="194" r="2.5"/><circle cx="246" cy="189" r="2.5"/><circle cx="228" cy="199" r="2"/><circle cx="242" cy="198" r="2"/></g>
<path d="M210 30 V180 Q210 205 235 205 Q260 205 260 180 V30" stroke="#0f172a" stroke-width="2" fill="none"/>
<path d="M262 193 L292 175" stroke="#475569" stroke-width="1.2" fill="none"/>
<text x="296" y="172" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">solide</text>
<text x="105" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">non saturée</text>
<text x="235" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">saturée</text>
<text x="105" y="228" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C &lt; s</text>
<text x="235" y="228" text-anchor="middle" font-size="15" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C = s</text>
</svg>
:::

Sur la figure, le solide au fond du tube de droite est le signe visible de la saturation : tant qu'il en reste, la concentration C de la solution est égale à la solubilité s.

::: exemple Le sel de cuisine dans 10 cm³ d'eau
Observation : 3,7 g de chlorure de sodium saturent 10 cm³ d'eau à la température ambiante ; M(NaCl) = 58,5 g·mol⁻¹.

1. Le volume se convertit en litres : 10 cm³ = 0,010 L, car la solubilité se rapporte à un litre.
2. s = 3,7 / 0,010 = 370 g·L⁻¹, car la solubilité est la concentration de la solution saturée.
3. En mol·L⁻¹ : s = 370 / 58,5 ≈ 6,3 mol·L⁻¹, car une mole de NaCl pèse 58,5 g.
4. Les 2 g du début, dans 0,010 L, donnaient C = 200 g·L⁻¹ : C < s, la solution n'était pas saturée et pouvait encore dissoudre du sel.

:::

::: piege
**Erreur : croire qu'une solution saturée est forcément concentrée.** L'idée tente, car la solution de sel du tube, à 370 g·L⁻¹, l'est beaucoup. Mais « saturée » compare C à s, pas à une valeur fixe : la solubilité de l'iodure de plomb PbI₂ n'est que de 1,3·10⁻³ mol·L⁻¹, si bien que sa solution saturée est très diluée, tandis qu'une solution de NaCl à 1 mol·L⁻¹ est concentrée sans être saturée.
:::

::: propriete
**Comparer C à s.** À une température donnée, si C < s la solution est non saturée : elle peut encore dissoudre du soluté ; si C = s elle est saturée. On passe d'une unité à l'autre par la masse molaire :
$$ s (g·L⁻¹) = s (mol·L⁻¹) × M $$
Cas limite : une solution saturée ne contient pas forcément de solide au fond. Si l'on dissout exactement la masse qui sature, tout se dissout et C = s.
:::

::: verifie À toi : l'hydroxyde de baryum
À 20 °C, 4,5 g d'hydroxyde de baryum Ba(OH)₂ suffisent à saturer 100 mL d'eau ; M(Ba(OH)₂) = 171 g·mol⁻¹. Calcule s en g·L⁻¹ puis en mol·L⁻¹. Une solution de Ba(OH)₂ à 0,10 mol·L⁻¹ est-elle saturée à 20 °C ?

---

100 mL = 0,100 L, donc s = 4,5 / 0,100 = 45 g·L⁻¹, puis s = 45 / 171 ≈ 0,26 mol·L⁻¹ en divisant par la masse molaire. Comme 0,10 mol·L⁻¹ < 0,26 mol·L⁻¹, C < s : cette solution n'est pas saturée.
:::

::: retenir
La solubilité s est la concentration de la solution saturée (s = C_sat), en mol·L⁻¹ ou en g·L⁻¹ ; C < s : non saturée, C = s : saturée.
:::

## ⚖️ Tout dissoudre ou pas : masse maximale et masse restante

La solubilité de l'iodure de plomb PbI₂ est s = 1,3·10⁻³ mol·L⁻¹ à 25 °C. On verse 0,3 g de PbI₂ dans 0,8 L d'eau pure et on agite longuement ; puis on ajoute encore 1 g de PbI₂ et on agite de nouveau.
Le solide se dissout-il entièrement à chaque fois, et que valent alors les concentrations des ions ?

::: definition
**Masse maximale dissoute** — À une température donnée, la masse maximale de soluté qu'on peut dissoudre dans un volume V est :
$$ m_max = s × V $$
avec s en g·L⁻¹ et V en L. Une masse introduite supérieure à m_max ne se dissout pas en entier.
:::

::: figure Toute masse placée dans la zone verte se dissout ; au-delà de 0,48 g, l'excès reste solide au fond de 0,8 L de solution
<svg viewBox="0 0 340 175"><title>Échelle des masses de PbI₂ introduites dans 0,8 L d'eau, de 0 à 1,4 g</title>
<rect x="30" y="70" width="96" height="20" fill="#0f6e56" opacity="0.25"/>
<rect x="126" y="70" width="184" height="20" fill="#e2e8f0"/>
<path d="M30 80 H310" stroke="#0f172a" stroke-width="2" fill="none"/>
<g stroke="#0f172a" stroke-width="2"><path d="M30 64 V96"/><path d="M90 64 V96"/><path d="M126 60 V100"/><path d="M290 64 V96"/></g>
<text x="126" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">m_max = 0,48 g</text>
<g font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="30" y="112" text-anchor="middle">0</text>
<text x="90" y="112" text-anchor="middle">0,3 g</text>
<text x="290" y="112" text-anchor="middle">1,3 g</text>
<text x="90" y="128" text-anchor="middle">(S)</text>
<text x="290" y="128" text-anchor="middle">(S')</text>
</g>
<path d="M126 138 V146 H290 V138" stroke="#475569" stroke-width="1.5" fill="none"/>
<text x="208" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,82 g restent solides</text>
</svg>
:::

Sur l'échelle, 0,3 g tombe dans la zone verte : la solution (S) n'est pas saturée. 1,3 g la dépasse : la solution (S') est saturée, et l'écart 1,3 − 0,48 est la masse non dissoute.

::: exemple L'iodure de plomb, en deux temps
Données : s = 1,3·10⁻³ mol·L⁻¹ ; M(Pb) = 207 g·mol⁻¹ ; M(I) = 127 g·mol⁻¹ ; V = 0,8 L.

1. M(PbI₂) = 207 + 2 × 127 = 461 g·mol⁻¹, donc s = 1,3·10⁻³ × 461 ≈ 0,60 g·L⁻¹ : la relation m_max = s × V demande s en g·L⁻¹.
2. m_max = 0,60 × 0,8 = 0,48 g : c'est la masse qui sature 0,8 L.
3. 0,3 g < 0,48 g : tout se dissout, (S) est non saturée, et C = m / (M × V) = 0,3 / (461 × 0,8) ≈ 0,81·10⁻³ mol·L⁻¹.
4. PbI₂(sd) → Pb²⁺ + 2 I⁻ : chaque PbI₂ dissous donne un ion Pb²⁺ et deux ions I⁻, donc [Pb²⁺] = C ≈ 0,81·10⁻³ mol·L⁻¹ et [I⁻] = 2C ≈ 1,63·10⁻³ mol·L⁻¹.
5. Après l'ajout, 1,3 g > 0,48 g : (S') est saturée, 1,3 − 0,48 = 0,82 g restent solides, et C' = s, donc [Pb²⁺] = 1,3·10⁻³ mol·L⁻¹ et [I⁻] = 2s = 2,6·10⁻³ mol·L⁻¹.

:::

::: piege
**Erreur : calculer la concentration de (S') avec toute la masse introduite.** On a 1,3 g en main, alors on écrit C' = 1,3 / (461 × 0,8) ≈ 3,5·10⁻³ mol·L⁻¹. Mais cette valeur dépasse la solubilité, et 0,82 g sont restés au fond : seule la masse dissoute compte, et en présence de solide la concentration vaut s.
:::

::: methode
**Savoir si un soluté se dissout en entier.**

1. Exprimer la solubilité en g·L⁻¹ (s × M si elle est donnée en mol·L⁻¹).
2. Calculer m_max = s × V, avec V en litres.
3. Si la masse introduite est inférieure à m_max, tout se dissout et C = m / (M × V) ; sinon la solution est saturée, C = s, et la masse non dissoute vaut m − m_max.
4. Écrire l'équation de dissociation pour passer de C aux concentrations des ions.

Cas limite : si la masse introduite est exactement m_max, tout se dissout et la solution est juste saturée, sans solide au fond.
:::

> 🗡️ Une solution peut dépasser un moment la saturation : on la dit sursaturée, et le soluté en excès finit par précipiter. C'est ce qui arrive à des urines trop concentrées, dont certains solutés, comme l'oxalate de calcium, cristallisent dans le rein en calculs (la lithiase urinaire) ; boire beaucoup dilue les urines.

::: verifie À toi : moins d'eau, autant de sel
Dans 0,5 L d'eau à 25 °C, on introduit 0,45 g de PbI₂ (s = 0,60 g·L⁻¹). Quelle masse reste non dissoute, et que vaut [Pb²⁺] dans la solution ?

---

m_max = 0,60 × 0,5 = 0,30 g. Comme 0,45 g > 0,30 g, la solution est saturée et 0,45 − 0,30 = 0,15 g restent solides. En présence de solide, C = s = 1,3·10⁻³ mol·L⁻¹, et PbI₂ donne un seul ion Pb²⁺ : [Pb²⁺] = 1,3·10⁻³ mol·L⁻¹.
:::

::: retenir
On peut dissoudre au plus m_max = s × V (s en g·L⁻¹) ; au-delà, l'excès reste solide, la solution est saturée et sa concentration vaut s.
:::

## 🧪 Très soluble, peu soluble : la nature du soluté et du solvant

Trois tubes A, B et C contiennent chacun 10 mL d'eau à la température ambiante. On y ajoute peu à peu, en agitant, du nitrate de potassium KNO₃, du bichromate de potassium K₂Cr₂O₇ et du chlorure de sodium NaCl : la saturation arrive vers 3,2 g, 0,5 g et 3,7 g.
Tous les électrolytes se dissolvent-ils autant, et un électrolyte fort est-il forcément très soluble ?

::: definition
**Électrolyte très soluble, peu soluble** — Dans les mêmes conditions, les électrolytes sont plus ou moins solubles dans l'eau : certains sont **très solubles**, d'autres **peu solubles**. Si la solubilité est très faible, l'électrolyte est dit **très peu soluble**.
:::

| Soluté (température ambiante)   | Masse qui sature 10 mL d'eau | Solubilité, environ |
| ------------------------------- | ---------------------------- | ------------------- |
| Nitrate de potassium KNO₃       | 3,2 g                        | 320 g·L⁻¹           |
| Bichromate de potassium K₂Cr₂O₇ | 0,5 g                        | 50 g·L⁻¹            |
| Chlorure de sodium NaCl         | 3,7 g                        | 370 g·L⁻¹           |

Dans le tableau, la solubilité est la masse de la deuxième colonne multipliée par 100, car 10 mL font un centième de litre.

::: exemple Classer, puis séparer solubilité et force
Données : le tableau ci-dessus ; le chlorure de sodium se dissout beaucoup moins dans l'alcool que dans l'eau.

1. À la température ambiante, NaCl (370 g·L⁻¹) est plus soluble que KNO₃ (320 g·L⁻¹), lui-même bien plus soluble que K₂Cr₂O₇ (50 g·L⁻¹) : la solubilité dépend de la nature du soluté.
2. Le même NaCl se dissout beaucoup moins dans l'alcool : la solubilité dépend aussi de la nature du solvant.
3. L'hydroxyde de calcium est un électrolyte fort : ce qui s'en dissout est totalement dissocié, Ca(OH)₂ → Ca²⁺ + 2 OH⁻. Pourtant il en dissout peu : l'eau de chaux est une solution peu concentrée.
4. L'ammoniac NH₃ est au contraire un électrolyte faible, peu ionisé, et pourtant très soluble dans l'eau.

:::

::: piege
**Erreur : croire qu'un électrolyte fort est forcément très soluble, ou qu'un électrolyte faible est forcément peu soluble.** On rapproche les deux mots, car tous deux semblent dire « beaucoup d'ions ». Mais la solubilité répond à la question « combien s'en dissout-il ? », la force à la question « ce qui est dissous est-il totalement dissocié ? » : Ca(OH)₂ est fort et peu soluble, NH₃ faible et très soluble.
:::

::: propriete
**Ce dont dépend la solubilité.** À une température donnée, la solubilité d'un électrolyte dépend de sa nature et de la nature du solvant ; elle ne se déduit pas de sa force.
Cas limite : « peu soluble » ne veut pas dire « insoluble ». L'eau de chaux est bien une solution de Ca(OH)₂, seulement peu concentrée.
:::

::: verifie À toi : un électrolyte X
Un électrolyte X est totalement dissocié dans l'eau, mais 0,05 g suffisent à saturer 100 mL d'eau. Est-il fort ou faible ? Très soluble ou peu soluble ?

---

Totalement dissocié, X est un électrolyte fort. Sa solubilité vaut 0,05 / 0,100 = 0,5 g·L⁻¹, très inférieure à celles du tableau : il est peu soluble. Les deux réponses sont indépendantes, comme pour Ca(OH)₂.
:::

::: retenir
La solubilité dépend de la nature du soluté et de celle du solvant ; elle est distincte de la force : un électrolyte fort peut être peu soluble, un électrolyte faible très soluble.
:::

## 🌡️ La solubilité varie avec la température

Un tube contient une solution saturée de nitrate de potassium, avec un peu de solide au fond. On le chauffe : les cristaux disparaissent ; on le refroidit : ils réapparaissent. Avec de l'eau de chaux saturée, en présence d'un peu de Ca(OH)₂ solide, chauffer fait au contraire troubler davantage la solution.
La solubilité dépend-elle de la température, et toujours dans le même sens ?

::: definition
**Courbe de solubilité** — La solubilité d'un électrolyte est fonction de la température. La courbe de solubilité représente s en fonction de la température θ : on y lit la solubilité à chaque température.
:::

::: figure Courbe de solubilité de l'hydroxyde de baryum Ba(OH)₂ : elle monte, et la ligne pointillée lit s = 60 g·L⁻¹ à 30 °C
<svg viewBox="0 0 340 262"><title>Solubilité de Ba(OH)₂ en fonction de la température, de 10 °C à 60 °C</title>
<g stroke="#e2e8f0" stroke-width="1"><path d="M50 175 H320"/><path d="M50 125 H320"/><path d="M50 75 H320"/><path d="M50 25 H320"/></g>
<path d="M50 225 H325" stroke="#0f172a" stroke-width="2" fill="none"/>
<path d="M50 225 V18" stroke="#0f172a" stroke-width="2" fill="none"/>
<path d="M50 165 H185 V225" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="5 4" fill="none"/>
<polyline points="95,190 140,180 185,165 230,145 275,115 320,45" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linejoin="round"/>
<g fill="#0f6e56"><circle cx="95" cy="190" r="3.5"/><circle cx="140" cy="180" r="3.5"/><circle cx="185" cy="165" r="3.5"/><circle cx="230" cy="145" r="3.5"/><circle cx="275" cy="115" r="3.5"/><circle cx="320" cy="45" r="3.5"/></g>
<g stroke="#0f172a" stroke-width="1.5"><path d="M95 225 V230"/><path d="M140 225 V230"/><path d="M185 225 V230"/><path d="M230 225 V230"/><path d="M275 225 V230"/><path d="M320 225 V230"/></g>
<g font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="50" y="243" text-anchor="middle">0</text>
<text x="95" y="243" text-anchor="middle">10</text>
<text x="140" y="243" text-anchor="middle">20</text>
<text x="185" y="243" text-anchor="middle">30</text>
<text x="230" y="243" text-anchor="middle">40</text>
<text x="275" y="243" text-anchor="middle">50</text>
<text x="320" y="243" text-anchor="middle">60</text>
<text x="44" y="229" text-anchor="end">0</text>
<text x="44" y="179" text-anchor="end">50</text>
<text x="44" y="129" text-anchor="end">100</text>
<text x="44" y="79" text-anchor="end">150</text>
<text x="44" y="29" text-anchor="end">200</text>
<text x="324" y="258" text-anchor="end">θ (°C)</text>
<text x="56" y="14" text-anchor="start">s (g·L⁻¹)</text>
</g>
</svg>
:::

Les points de la courbe sont ceux du tableau mesuré : 35 ; 45 ; 60 ; 80 ; 110 et 180 g·L⁻¹ de 10 °C à 60 °C. La courbe monte : la solubilité de Ba(OH)₂ augmente avec la température.

::: exemple 24 g d'hydroxyde de baryum dans 0,4 L
On introduit 24 g de Ba(OH)₂ dans de l'eau pour obtenir 0,4 L de solution, et l'on fait varier la température.

1. Si tout se dissolvait, la concentration vaudrait 24 / 0,4 = 60 g·L⁻¹ : c'est cette valeur qu'on compare à s.
2. À 20 °C, s = 45 g·L⁻¹ < 60 g·L⁻¹ : tout ne se dissout pas ; m_max = 45 × 0,4 = 18 g, et 24 − 18 = 6 g restent solides.
3. En chauffant, s augmente ; la courbe atteint 60 g·L⁻¹ à 30 °C : à partir de 30 °C, tout le solide est dissous.
4. Si l'on refroidit ensuite jusqu'à 10 °C, s = 35 g·L⁻¹ : m_max = 35 × 0,4 = 14 g, et 24 − 14 = 10 g de solide se redéposent.

:::

::: piege
**Erreur : croire que chauffer augmente toujours la solubilité.** On le croit parce que c'est le cas du nitrate de potassium, du bichromate de potassium et de Ba(OH)₂. Mais la solubilité de l'hydroxyde de calcium diminue quand la température augmente : chauffer une eau de chaux saturée y fait apparaître du solide au lieu d'en dissoudre.
:::

::: propriete
**Le sens de variation se lit sur la courbe.** Pour la plupart des électrolytes, la solubilité augmente quand la température augmente (KNO₃, K₂Cr₂O₇, Ba(OH)₂) ; pour d'autres, comme Ca(OH)₂, elle diminue. Chauffer une solution saturée dissout le solide restant si s augmente, en fait apparaître si s diminue.
Cas limite : entre deux points mesurés, on lit s sur la courbe. À 25 °C, la solubilité de Ba(OH)₂ est d'environ 52 g·L⁻¹, entre 45 et 60.
:::

::: verifie À toi : 30 g dans 0,5 L
Avec la courbe de Ba(OH)₂, comment varie sa solubilité ? On dissout 30 g de Ba(OH)₂ pour obtenir 0,5 L de solution à 40 °C : tout se dissout-il ?

---

La courbe monte, la solubilité de Ba(OH)₂ augmente avec la température. 30 g dans 0,5 L correspondent à 30 / 0,5 = 60 g·L⁻¹, et à 40 °C s = 80 g·L⁻¹ : comme 60 < 80, tout se dissout et la solution n'est pas saturée.
:::

::: retenir
La solubilité varie avec la température : elle augmente pour la plupart des électrolytes, diminue pour d'autres comme Ca(OH)₂ ; la courbe de solubilité donne s à chaque température.
:::

## ⬇️ La réaction de précipitation et son équation

Dans les régions où l'eau est riche en ions calcium, un dépôt solide finit par boucher les conduites. Au laboratoire, on verse 1 cm³ de nitrate de plomb Pb(NO₃)₂ à 0,5 mol·L⁻¹ dans 1 cm³ de chlorure de sodium NaCl à 1 mol·L⁻¹ : un solide blanc apparaît aussitôt.
D'où vient ce solide, et comment écrire ce qui s'est passé ?

::: definition
**Réaction de précipitation** — L'apparition d'un solide, appelé **précipité**, à partir des ions en solution est une réaction de précipitation. Dans l'équation, le précipité est suivi de (sd).
:::

| Avant le mélange      | Après le mélange                 |
| --------------------- | -------------------------------- |
| tube A : Pb²⁺ et NO₃⁻ | solide blanc PbCl₂(sd) au fond   |
| tube B : Na⁺ et Cl⁻   | Na⁺ et NO₃⁻ toujours en solution |

Dans le tableau, Pb²⁺ et Cl⁻ ont disparu de la solution pour former le solide ; Na⁺ et NO₃⁻ figurent avant et après, sans changement.

::: exemple Le chlorure de plomb, de l'équation complète à l'équation simplifiée
Données : les deux solutions du tube A et du tube B ; le précipité blanc est le chlorure de plomb PbCl₂.

1. Les ions apportés : Pb(NO₃)₂ → Pb²⁺ + 2 NO₃⁻ et NaCl → Na⁺ + Cl⁻, car ces électrolytes sont dissociés dans l'eau.
2. PbCl₂ associe un ion Pb²⁺ et deux ions Cl⁻ : sa charge totale est +2 − 2 = 0, comme celle de tout solide ionique.
3. Équation complète : Pb²⁺ + 2 NO₃⁻ + 2 Na⁺ + 2 Cl⁻ → PbCl₂(sd) + 2 Na⁺ + 2 NO₃⁻.
4. Les ions Na⁺ et NO₃⁻ figurent des deux côtés, inchangés : ils ne participent pas réellement à la réaction. On les retire : Pb²⁺ + 2 Cl⁻ → PbCl₂(sd).
5. Vérification : 1 Pb et 2 Cl de chaque côté, charge totale nulle de chaque côté (+2 − 2 = 0).

:::

::: piege
**Erreur : laisser dans l'équation simplifiée des ions qui ne participent pas.** On écrit Pb²⁺ + 2 NO₃⁻ + 2 Cl⁻ → PbCl₂(sd) + 2 NO₃⁻, parce que les ions nitrate étaient bien dans le tube. Mais ils se retrouvent tels quels après la réaction : ils ne sont pas des réactifs, et l'équation simplifiée ne garde que Pb²⁺ et Cl⁻. Ils ne forment pas non plus de précipité « nitrate de sodium » : Na⁺ et NO₃⁻ restent en solution.
:::

::: methode
**Écrire l'équation simplifiée d'une précipitation.**

1. Lister les ions apportés par chaque solution.
2. Identifier le précipité et sa formule, électriquement neutre.
3. N'écrire que les ions qui forment le précipité, avec les coefficients qui donnent sa formule.
4. Vérifier la conservation de chaque élément et des charges.

Cas limite : le coefficient peut porter sur l'anion et valoir 3. Avec les ions fer (III), le précipité rouille d'hydroxyde de fer (III) s'écrit Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd), et la charge totale vaut +3 − 3 = 0 à gauche.
:::

> 🗡️ Dans une eau dure, riche en ions calcium Ca²⁺, magnésium Mg²⁺ et hydrogénocarbonate HCO₃⁻, ces derniers donnent des ions carbonate CO₃²⁻ : 2 HCO₃⁻ → CO₃²⁻ + H₂O + CO₂. Les ions carbonate forment avec Ca²⁺ ou Mg²⁺ des précipités très peu solubles, qui obturent peu à peu les canalisations : c'est le tartre.

::: verifie À toi : le sulfate de plomb
On verse une solution de nitrate de plomb Pb(NO₃)₂ dans une solution de sulfate de sodium Na₂SO₄ : un précipité blanc de sulfate de plomb PbSO₄ apparaît. Écris l'équation complète, puis l'équation simplifiée.

---

Les ions apportés sont Pb²⁺ et 2 NO₃⁻ d'une part, 2 Na⁺ et SO₄²⁻ d'autre part : Pb²⁺ + 2 NO₃⁻ + 2 Na⁺ + SO₄²⁻ → PbSO₄(sd) + 2 Na⁺ + 2 NO₃⁻. Na⁺ et NO₃⁻ ne participent pas, on les retire : Pb²⁺ + SO₄²⁻ → PbSO₄(sd), avec une charge totale nulle de chaque côté.
:::

::: retenir
Une précipitation forme un solide à partir d'ions en solution ; son équation simplifiée ne garde que les ions qui forment le précipité, par exemple Pb²⁺ + 2 Cl⁻ → PbCl₂(sd).
:::

## 💧 Une affaire de concentrations

On refait l'expérience du chlorure de plomb avec 1 cm³ de chacune des deux solutions, mais en diluant chacune environ cinquante fois avant de les mélanger. Cette fois, aucun précipité n'apparaît.
Pourtant les quantités d'ions Pb²⁺ et Cl⁻ n'ont pas changé : qu'est-ce qui a changé ?

::: propriete
**Influence des concentrations** — L'apparition d'un précipité ne dépend pas des quantités de matière des réactifs, mais de leurs concentrations dans le mélange.
:::

| Grandeur          | Expérience 1    | Expérience 2 (dilution × 50) |
| ----------------- | --------------- | ---------------------------- |
| n(Pb²⁺) mélangé   | 5·10⁻⁴ mol      | 5·10⁻⁴ mol                   |
| n(Cl⁻) mélangé    | 1·10⁻³ mol      | 1·10⁻³ mol                   |
| Volume du mélange | 2 cm³           | environ 100 cm³              |
| Observation       | précipité blanc | aucun précipité              |

Dans le tableau, les deux premières lignes sont identiques ; seule la troisième change, et avec elle les concentrations.

::: exemple Mêmes quantités, concentrations cinquante fois plus faibles
Données : 1 cm³ de Pb(NO₃)₂ à 0,5 mol·L⁻¹ et 1 cm³ de NaCl à 1 mol·L⁻¹, purs ou dilués cinquante fois.

1. n(Pb²⁺) = 0,5 × 1·10⁻³ = 5·10⁻⁴ mol dans les deux expériences, car diluer ajoute de l'eau, pas des ions.
2. Dans le mélange de l'expérience 1 (2 cm³), [Pb²⁺] = 5·10⁻⁴ / 2·10⁻³ = 0,25 mol·L⁻¹ et [Cl⁻] = 0,5 mol·L⁻¹.
3. Dans l'expérience 2, le mélange occupe environ 100 cm³ : [Pb²⁺] ≈ 5·10⁻³ mol·L⁻¹ et [Cl⁻] ≈ 1·10⁻² mol·L⁻¹, cinquante fois moins.
4. Le précipité apparaît dans le premier mélange et pas dans le second : avec les mêmes quantités, ce sont les concentrations qui ont décidé.

:::

::: piege
**Erreur : prévoir le même précipité parce qu'on mélange les mêmes quantités d'ions.** L'idée tente, car l'équation Pb²⁺ + 2 Cl⁻ → PbCl₂(sd) parle de moles. Mais elle dit dans quelles proportions les ions réagissent, pas si le solide apparaît : dans le mélange dilué, les ions sont trop dispersés et la solution reste limpide.
:::

::: propriete
**Ce que décident les concentrations, et ce que décident les quantités.** Des solutions assez concentrées peuvent donner un précipité ; les mêmes solutions, assez diluées, n'en donnent pas.
Ce qui est « assez dilué » dépend du précipité : la dilution par cinquante, qui empêche ici l'apparition de PbCl₂, ne suffit pas pour tous les précipités.
Cas limite : une fois le précipité apparu, sa masse, elle, se calcule à partir des quantités de matière d'ions, comme le montre la dernière notion.
:::

::: verifie À toi : dix fois plus de chaque solution
Un élève verse 10 cm³ de la solution de nitrate de plomb à 0,5 mol·L⁻¹ dans 10 cm³ de la solution de chlorure de sodium à 1 mol·L⁻¹. Le précipité apparaît-il ? Y en a-t-il plus que dans l'expérience 1 ?

---

Mélanger des volumes égaux des mêmes solutions donne les mêmes concentrations que dans l'expérience 1, [Pb²⁺] = 0,25 mol·L⁻¹ et [Cl⁻] = 0,5 mol·L⁻¹ : le précipité apparaît. Les quantités d'ions sont dix fois plus grandes, donc il se forme dix fois plus de précipité.
:::

::: retenir
L'apparition d'un précipité dépend des concentrations des ions dans le mélange, et non des quantités de matière ; la masse de précipité, elle, dépend des quantités.
:::

## 🔀 Une affaire d'ions : la nature des réactifs

On verse une solution de nitrate d'argent AgNO₃ dans un tube de chlorure de sodium NaCl et dans un tube de chlorure de potassium KCl : un précipité blanc, qui noircit à la lumière, apparaît dans les deux. Une solution de nitrate de potassium KNO₃ versée dans NaCl ou dans du sulfate de zinc ZnSO₄ ne donne rien.
Deux composés différents donnent le même précipité, un troisième aucun : qui réagit vraiment ?

::: propriete
**Les ions sont les réactifs** — Dans la précipitation des électrolytes, ce sont les ions qui jouent le rôle de réactifs, et non les composés qui les apportent. La précipitation dépend donc de la nature des ions mis en présence.
:::

| Ions mis en présence | Précipité et équation simplifiée | Couleur                     |
| -------------------- | -------------------------------- | --------------------------- |
| Ag⁺ et Cl⁻           | Ag⁺ + Cl⁻ → AgCl(sd)             | blanc, noircit à la lumière |
| Pb²⁺ et Cl⁻          | Pb²⁺ + 2 Cl⁻ → PbCl₂(sd)         | blanc                       |
| Pb²⁺ et SO₄²⁻        | Pb²⁺ + SO₄²⁻ → PbSO₄(sd)         | blanc                       |
| Cu²⁺ et OH⁻          | Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd)       | bleu                        |
| Fe²⁺ et OH⁻          | Fe²⁺ + 2 OH⁻ → Fe(OH)₂(sd)       | vert                        |
| Fe³⁺ et OH⁻          | Fe³⁺ + 3 OH⁻ → Fe(OH)₃(sd)       | rouille                     |

Chaque ligne du tableau associe un cation et un anion : c'est ce couple d'ions, quel que soit le composé qui l'apporte, qui donne le précipité.

::: exemple Le chlorure d'argent, dans deux tubes différents
Données : AgNO₃ versé dans NaCl et dans KCl ; KNO₃ versé dans NaCl.

1. Les ions apportés : AgNO₃ → Ag⁺ + NO₃⁻ ; NaCl → Na⁺ + Cl⁻ ; KCl → K⁺ + Cl⁻.
2. L'ion présent dans les deux tubes est Cl⁻ ; avec Ag⁺, il forme le chlorure d'argent : Ag⁺ + Cl⁻ → AgCl(sd), la même équation dans les deux tubes.
3. Na⁺, K⁺ et NO₃⁻ restent en solution : ils ne participent pas, ce qui explique que le cation du chlorure ne change rien.
4. Avec KNO₃ versé dans NaCl, les ions K⁺, NO₃⁻, Na⁺ et Cl⁻ ne forment aucun des couples du tableau : on obtient un simple mélange d'ions, sans précipité.

:::

::: piege
**Erreur : attribuer le précipité au composé plutôt qu'à ses ions.** On écrit que « le chlorure de sodium réagit avec le nitrate d'argent », puis l'on s'attend à ce que le chlorure de potassium, composé différent, se comporte autrement. Mais c'est l'ion Cl⁻, présent dans les deux solutions, qui réagit avec Ag⁺ : les deux tubes donnent le même AgCl.
:::

::: propriete
**Prévoir un précipité.** On liste les ions de chaque solution et l'on cherche un couple cation-anion qui forme un précipité ; s'il n'y en a aucun, le mélange reste limpide.
Cas limite : deux composés différents qui apportent le même ion réactif se comportent de la même façon. Le sulfate de cuivre (II) CuSO₄ et le chlorure de cuivre (II) CuCl₂ donnent tous deux le précipité bleu Cu(OH)₂ avec l'hydroxyde de potassium KOH.
:::

::: verifie À toi : deux mélanges avec le sulfate de sodium
Prévois ce qu'on observe en versant dans une solution de sulfate de sodium Na₂SO₄ : (1) une solution de nitrate de potassium KNO₃ ; (2) une solution de nitrate de plomb Pb(NO₃)₂.

---

(1) Les ions Na⁺, SO₄²⁻, K⁺ et NO₃⁻ ne forment aucun couple qui précipite : rien n'apparaît. (2) Pb²⁺ et SO₄²⁻ forment un couple du tableau : un précipité blanc de sulfate de plomb apparaît, Pb²⁺ + SO₄²⁻ → PbSO₄(sd), et Na⁺, NO₃⁻ restent en solution.
:::

::: retenir
Ce sont les ions qui réagissent, pas les composés : un précipité apparaît quand un couple d'ions qui précipite est mis en présence, quel que soit le composé qui apporte chaque ion.
:::

## 🧮 Précipiter complètement un ion : quantités, masses et volumes

On prépare 100 cm³ d'une solution (S) de chlorure de cuivre (II) CuCl₂ et on la partage en deux moitiés de 50 cm³. Dans la première, une solution d'hydroxyde de sodium précipite tous les ions Cu²⁺ : le précipité lavé et séché pèse 0,975 g. Dans la seconde, le nitrate d'argent précipite tous les ions Cl⁻ : 2,87 g de AgCl.
Que valent les concentrations des ions dans (S), et quel volume de soude à 0,1 mol·L⁻¹ faut-il au minimum ?

::: definition
**Quantités de matière et précipitation complète** — Précipiter complètement un ion, c'est le faire passer en entier dans le précipité. L'équation simplifiée fixe alors le rapport des quantités : dans Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd), 1 mol de Cu²⁺ réagit avec 2 mol de OH⁻ et donne 1 mol de précipité.
:::

| Espèce                    | Cu²⁺      | OH⁻       | Cu(OH)₂(sd) |
| ------------------------- | --------- | --------- | ----------- |
| Proportions de l'équation | 1 mol     | 2 mol     | 1 mol       |
| Première moitié de (S)    | 0,010 mol | 0,020 mol | 0,010 mol   |

La ligne « Proportions » reprend les coefficients de l'équation ; la ligne suivante les applique à la première moitié de (S).

::: exemple Du précipité pesé aux concentrations et au volume
Données : M(Cu) = 63,5 ; M(O) = 16 ; M(H) = 1 ; M(Ag) = 108 ; M(Cl) = 35,5 g·mol⁻¹.

1. M(Cu(OH)₂) = 63,5 + 2 × (16 + 1) = 97,5 g·mol⁻¹, donc n = 0,975 / 97,5 = 0,010 mol de précipité.
2. Une mole de précipité contient une mole de Cu²⁺ : n(Cu²⁺) = 0,010 mol dans 0,050 L, soit [Cu²⁺] = 0,010 / 0,050 = 0,20 mol·L⁻¹.
3. Il faut 2 mol de OH⁻ par mole de Cu²⁺ : n(OH⁻) = 2 × 0,010 = 0,020 mol, d'où V = n / C = 0,020 / 0,1 = 0,20 L, soit 200 cm³ au minimum.
4. M(AgCl) = 108 + 35,5 = 143,5 g·mol⁻¹, donc n(Cl⁻) = 2,87 / 143,5 = 0,020 mol dans 0,050 L : [Cl⁻] = 0,40 mol·L⁻¹.
5. Vérification de la neutralité électrique : les charges positives 2 × 0,20 = 0,40 mol·L⁻¹ compensent les charges négatives 0,40 mol·L⁻¹.

:::

::: piege
**Erreur : oublier le coefficient 2 de l'ion hydroxyde.** On pose n(OH⁻) = n(Cu²⁺) = 0,010 mol, et l'on trouve 100 cm³ de soude. Mais l'équation Cu²⁺ + 2 OH⁻ → Cu(OH)₂(sd) consomme deux ions OH⁻ par ion Cu²⁺ : avec 100 cm³, la moitié seulement des ions cuivre aurait précipité.
:::

::: methode
**Calculer avec une précipitation complète.**

1. Écrire l'équation simplifiée de la précipitation.
2. Calculer la quantité de matière connue : n = m / M pour un précipité pesé, n = C × V pour une solution.
3. En déduire l'autre quantité par les coefficients de l'équation.
4. Conclure : C = n / V, V = n / C ou m = n × M.

Cas limite : le volume calculé est un minimum. Si l'on verse davantage de soude, les ions OH⁻ en plus restent en solution et la masse de précipité ne change plus, car il n'y a plus d'ions Cu²⁺ à précipiter.
:::

::: verifie À toi : le chlorure d'argent
Une solution de nitrate d'argent contient 0,1 mol d'ions Ag⁺ par litre. On veut précipiter tous les ions Ag⁺ de 100 cm³ de cette solution avec une solution de chlorure de sodium à 0,2 mol·L⁻¹. Quel volume de cette solution faut-il, et quelle masse de AgCl obtient-on (M(AgCl) = 143,5 g·mol⁻¹) ?

---

n(Ag⁺) = 0,1 × 0,100 = 0,010 mol. L'équation Ag⁺ + Cl⁻ → AgCl(sd) est mole pour mole : il faut 0,010 mol de Cl⁻, soit V = 0,010 / 0,2 = 0,050 L = 50 cm³. Il se forme 0,010 mol de AgCl, soit m = 0,010 × 143,5 = 1,435 g.
:::

::: retenir
Pour précipiter complètement un ion, on passe par les quantités de matière et les coefficients de l'équation : Cu²⁺ + 2 OH⁻ demande deux fois plus d'ions OH⁻ que d'ions Cu²⁺.
:::

> 🏆 Tu sais désormais dire si une solution est saturée, calculer ce qui se dissout et ce qui reste, prévoir l'effet du solvant et de la température, écrire une précipitation et prévoir quand elle a lieu. Au chapitre suivant, ces précipités deviendront des outils : ils serviront à reconnaître les ions d'une solution.
