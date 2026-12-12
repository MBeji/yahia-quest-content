# 🔌 Conductance et courbe d'étalonnage — lire une concentration sans dosage

> 💡 «Un voltmètre, un ampèremètre et une droite bien tracée : la solution avoue sa concentration sans qu'on verse une seule goutte de réactif.»

Le flacon de sérum physiologique annonce 0,9 % de chlorure de sodium en masse. Le chapitre précédent t'a appris à traduire cette étiquette en moles ; ce chapitre montre comment la **vérifier sans dosage volumétrique**, par la mesure d'une grandeur électrique : la conductance. Huit notions : la conductance G et sa mesure, ce qui la fait varier (la cellule, l'électrolyte, la concentration, la température), la courbe d'étalonnage G = f(C) et ses conditions d'utilisation, la dilution avant la mesure, puis la relation n = G · V / k. On suppose acquis : la loi d'Ohm U = R · I, et, du chapitre précédent, n = C · V, la concentration massique C_m = C · M, le pourcentage massique et la dilution (C₀ · V₀ = C · V).

## ⚡ La conductance : G = 1 / R = I / U

On plonge deux électrodes identiques dans de l'eau du robinet, puis dans du sérum physiologique, sous la même tension : l'ampèremètre indique un courant bien plus fort dans le sérum. On voudrait un nombre qui chiffre cette facilité à laisser passer le courant.
Quel nombre tirer des deux lectures U et I pour comparer les deux solutions ?

::: definition
**Conductance** — La conductance G d'une portion de solution électrolytique est l'inverse de sa résistance électrique R : G = 1 / R. Elle s'exprime en siemens (S) et R en ohms (Ω).
Une portion de solution se comporte comme un conducteur ohmique, U = R · I ; avec I en ampères et U en volts :
$$ G = 1 / R = I / U $$
:::

| Unité        | Symbole | Valeur en siemens |
| ------------ | ------- | ----------------- |
| siemens      | S       | 1 S               |
| millisiemens | mS      | 10⁻³ S            |
| microsiemens | µS      | 10⁻⁶ S            |

Le tableau relie chaque préfixe à une puissance de 10 : une intensité lue en mA, divisée par une tension en V, donne directement une conductance en mS.

::: exemple Le sérum sous 1,50 V
Valeurs d'illustration : le sérum est soumis à U = 1,50 V et l'ampèremètre indique I = 3,6 mA.

1. I = 3,6 mA = 3,6·10⁻³ A, car la relation demande des ampères.
2. G = I / U = 3,6·10⁻³ / 1,50 = 2,4·10⁻³ S = 2,4 mS, car G est l'intensité obtenue par volt appliqué.
3. R = 1 / G = 1 / 2,4·10⁻³ ≈ 417 Ω, qui retrouve R = U / I = 1,50 / 3,6·10⁻³ ≈ 417 Ω ✓.

:::

::: piege
**Erreur : calculer U / I et l'appeler conductance.** On le fait parce que U / I est le quotient familier de la loi d'Ohm. Avec les lectures de l'exemple, U / I ≈ 417 est la résistance R, en ohms. La conductance est le quotient inverse, I / U = 2,4·10⁻³ S : plus une solution conduit, plus G est grande et plus R est petite.
:::

::: propriete
**Conductance et résistance.** G = 1 / R = I / U, avec 1 S = 1 Ω⁻¹. À tension fixée, la solution la plus conductrice est celle qui laisse passer la plus grande intensité.
Cas limites : sous la même tension de 1,50 V, l'eau du robinet ne laisse passer que 0,30 mA (valeur d'illustration), soit G = 0,30·10⁻³ / 1,50 = 2,0·10⁻⁴ S = 0,20 mS = 200 µS, douze fois moins que le sérum. Et si U = 1,00 V, la valeur de G en mS est égale à celle de I en mA.
:::

::: verifie À toi : une solution peu conductrice
Sous U = 2,00 V, une portion de solution est traversée par I = 0,50 mA. Quelle est sa conductance, en mS puis en µS ?

---

On convertit d'abord l'intensité : I = 0,50·10⁻³ A. Alors G = I / U = 0,50·10⁻³ / 2,00 = 2,5·10⁻⁴ S, soit 0,25 mS ou 250 µS : c'est le quotient I / U, pas U / I.
:::

::: retenir
La conductance G = 1 / R = I / U s'exprime en siemens (1 mS = 10⁻³ S ; 1 µS = 10⁻⁶ S) : plus G est grande, mieux la solution conduit.
:::

## 🧰 Mesurer la conductance d'une solution

Au laboratoire, on ne lit pas la conductance sur un cadran : on dispose d'un générateur, d'un ampèremètre, d'un voltmètre et de deux plaques de platine, et l'on calcule G à partir de deux lectures.
Comment brancher ces appareils pour obtenir la tension aux bornes de la solution et l'intensité qui la traverse ?

::: definition
**Cellule conductimétrique** — Deux électrodes planes identiques, en platine, maintenues parallèles et à une distance fixe, constituent la cellule conductimétrique. La portion de solution comprise entre elles est celle dont on mesure la conductance.
:::

::: figure Montage de mesure : le GBF alimente la cellule (deux électrodes planes plongées dans la solution) ; l'ampèremètre A est en série, le voltmètre V est branché aux bornes de la cellule
<svg viewBox="0 0 370 260"><title>Montage de mesure de la conductance : GBF, ampèremètre en série, voltmètre aux bornes de la cellule</title><rect x="20" y="90" width="70" height="70" rx="6" fill="#0f6e56" opacity="0.12"/><rect x="20" y="90" width="70" height="70" rx="6" fill="none" stroke="#0f172a" stroke-width="2"/><text x="55" y="122" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">GBF</text><text x="55" y="148" text-anchor="middle" font-size="20" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">~</text><path d="M90 105 L133 105" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="150" cy="105" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="150" y="111" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a">A</text><path d="M167 105 L250 105 L250 135" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M250 105 L250 60 L258 60" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="275" cy="60" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="275" y="66" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a">V</text><path d="M292 60 L300 60 L300 135" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M90 145 L105 145 L105 242 L345 242 L345 120 L300 120" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="250" cy="105" r="3.5" fill="#0f172a"/><circle cx="300" cy="120" r="3.5" fill="#0f172a"/><rect x="220" y="160" width="110" height="68" fill="#0f6e56" opacity="0.25"/><path d="M220 140 L220 228 L330 228 L330 140" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M250 135 L250 215" fill="none" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/><path d="M300 135 L300 215" fill="none" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/></svg>
:::

Sur le montage, A est traversé par le même courant que la solution, donc il donne I ; V est relié aux deux électrodes, donc il donne U : le quotient I / U de ces deux lectures est la conductance G de la portion de solution.

::: exemple Une mesure sous 1,00 V
Valeurs d'illustration : 100 mL de solution de chlorure de sodium ; l'ampèremètre indique I = 0,74 mA.

1. On branche l'ampèremètre en série avec la cellule, car il doit être traversé par le courant qui traverse la solution.
2. On branche le voltmètre aux bornes de la cellule, car il doit mesurer la tension entre les deux électrodes.
3. On règle le GBF sur une tension sinusoïdale de fréquence 500 Hz, de valeur efficace U = 1,00 V, et l'on met les deux appareils sur leur calibre alternatif (ampèremètre 20 mA, voltmètre 2 V), car la tension délivrée est alternative.
4. On rince les électrodes à l'eau distillée, on les sèche délicatement au papier filtre et on les plonge complètement : I = 0,74 mA.
5. G = I / U = 0,74·10⁻³ / 1,00 = 7,4·10⁻⁴ S = 0,74 mS.

:::

::: piege
**Erreur : oublier le préfixe de l'intensité.** On le fait parce que l'ampèremètre affiche « 0,74 » sans rappeler l'unité. Écrire G = 0,74 / 1,00 = 0,74 S donne une conductance mille fois trop grande. L'intensité est en milliampères : G = 7,4·10⁻⁴ S, soit 0,74 mS.
:::

::: methode
**Mesurer la conductance d'une portion de solution.**

1. Monter le GBF, l'ampèremètre en série et la cellule ; brancher le voltmètre aux bornes de la cellule.
2. Régler le GBF en tension sinusoïdale (500 Hz) ; appareils sur le calibre alternatif ; lire des valeurs efficaces.
3. Rincer et sécher les électrodes, les plonger complètement dans la solution, lire U et I.
4. Calculer G = I / U, en S (ou en mS si I est en mA et U en V).

Cas limite : entre deux solutions, on rince toujours les électrodes à l'eau distillée, sinon les ions de la solution précédente faussent la mesure suivante.
:::

::: verifie À toi : une seconde lecture
On recommence la mesure avec une autre solution : U = 2,00 V (valeur efficace) et I = 1,30 mA. Quel appareil est en série avec la cellule, et quelle est la conductance ?

---

L'ampèremètre est en série, car il mesure l'intensité qui traverse la solution ; le voltmètre est aux bornes de la cellule. G = I / U = 1,30·10⁻³ / 2,00 = 6,5·10⁻⁴ S = 0,65 mS.
:::

::: retenir
On mesure G avec un GBF (tension sinusoïdale, 500 Hz), un ampèremètre en série et un voltmètre aux bornes de la cellule, électrodes rincées et complètement plongées : G = I / U.
:::

## 📏 La géométrie de la cellule : la constante de cellule K = d / S

Deux groupes mesurent la conductance de la même solution de chlorure de sodium, à la même température, avec deux cellules différentes : dans l'une, les électrodes sont plus écartées. Ils ne trouvent pas la même valeur.
Comment l'écartement et la taille des électrodes agissent-ils sur la conductance ?

::: definition
**Constante de cellule** — Pour une cellule à électrodes planes parallèles, on note d la distance entre les électrodes (certains ouvrages la notent l) et S l'aire immergée de chaque électrode. Le quotient d / S, noté K, est la **constante de la cellule** ; il s'exprime en m⁻¹ (ou en cm⁻¹).
$$ K = d / S $$
:::

::: figure Cellule conductimétrique : deux électrodes planes parallèles, distantes de d ; S est l'aire immergée de chaque électrode (partie foncée)
<svg viewBox="0 0 340 230"><title>Cellule conductimétrique : deux électrodes planes parallèles distantes de d, aire immergée S</title><rect x="50" y="95" width="240" height="110" fill="#0f6e56" opacity="0.12"/><path d="M50 45 L50 205 L290 205 L290 45" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M50 95 L290 95" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="5 4"/><path d="M100 40 L140 25 L140 160 L100 175 Z" fill="#94a3b8" opacity="0.35"/><path d="M100 102 L140 87 L140 160 L100 175 Z" fill="#0f6e56" opacity="0.45"/><path d="M100 40 L140 25 L140 160 L100 175 Z" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M210 40 L250 25 L250 160 L210 175 Z" fill="#94a3b8" opacity="0.35"/><path d="M210 102 L250 87 L250 160 L210 175 Z" fill="#0f6e56" opacity="0.45"/><path d="M210 40 L250 25 L250 160 L210 175 Z" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><text x="120" y="140" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><path d="M100 175 L100 198 M210 175 L210 198" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 3"/><path d="M106 192 L204 192" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round"/><path d="M113 187 L105 192 L113 197 M197 187 L205 192 L197 197" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="155" y="186" text-anchor="middle" font-size="16" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">d</text></svg>
:::

Sur la figure, d se mesure d'une électrode à l'autre et S est la partie foncée de chaque électrode, celle qui baigne dans la solution : K = d / S grandit quand on écarte les électrodes ou quand on réduit l'aire immergée. Ici, d n'a rien à voir avec la densité du chapitre précédent.

::: exemple Quatre cellules, une même solution
Valeurs d'illustration : solution de chlorure de sodium à 10 mmol·L⁻¹, à 25 °C, pour les quatre cellules.

| Cellule | d (cm) | S (cm²) | K = d / S (cm⁻¹) | G (mS) |
| ------- | ------ | ------- | ---------------- | ------ |
| 1       | 1,0    | 1,0     | 1,0              | 1,24   |
| 2       | 2,0    | 1,0     | 2,0              | 0,62   |
| 3       | 1,0    | 2,0     | 0,50             | 2,48   |
| 4       | 2,0    | 2,0     | 1,0              | 1,24   |

1. Les cellules 1 et 2 ne diffèrent que par d : quand les électrodes s'écartent, G diminue.
2. Les cellules 1 et 3 ne diffèrent que par S : quand l'aire immergée augmente, G augmente.
3. Les cellules 1 et 4 ont d et S doublés ensemble : K est le même, et G aussi, car c'est le quotient d / S qui compte.
4. En classant les quatre cellules : plus K est grande, plus G est petite.

:::

::: piege
**Erreur : faire augmenter la conductance avec le quotient d / S.** On le lit parfois, et l'on est tenté de croire que « plus K est grande, plus G est grande ». Le tableau dit l'inverse : la cellule 2 (K = 2,0 cm⁻¹) donne 0,62 mS, la cellule 3 (K = 0,50 cm⁻¹) donne 2,48 mS. Des électrodes écartées, ou peu immergées, laissent entre elles une portion de solution plus longue ou plus étroite, donc plus résistante : G diminue quand d / S augmente.
:::

::: propriete
**Influence des dimensions.** La conductance d'une portion de solution dépend de ses dimensions : elle augmente avec l'aire immergée S et diminue quand l'écartement d augmente ; elle diminue donc quand K = d / S augmente. Avec une cellule donnée, K est fixée : c'est pourquoi les électrodes sont maintenues parallèles et à distance fixe.
Cas limite : S est l'aire **immergée** ; des électrodes plongées à moitié offrent une aire deux fois plus petite et donnent une conductance plus faible. Toutes les mesures à comparer se font donc avec la même cellule et la même hauteur d'immersion.
:::

::: verifie À toi : rapprocher les électrodes
Dans une même solution, à la même température, on rapproche les électrodes d'une cellule : d passe de 1,5 cm à 1,0 cm, l'aire immergée ne change pas. La constante de cellule augmente-t-elle ou diminue-t-elle ? Et la conductance ?

---

K = d / S diminue, car d diminue et S ne change pas. La conductance varie en sens inverse de K : elle augmente.
:::

::: retenir
G augmente avec l'aire immergée S et diminue quand l'écartement d augmente : plus la constante de cellule K = d / S est grande, plus G est petite.
:::

## 🌡️ Nature de l'électrolyte, concentration et température

Avec la cellule 1 et à 25 °C, un élève trouve 1,24 mS pour une solution de chlorure de sodium NaCl et 2,50 mS pour une solution d'hydroxyde de sodium NaOH. Il conclut que la solution de soude est deux fois plus concentrée.
A-t-il le droit de conclure ainsi ?

::: exemple Un seul facteur change à la fois
Valeurs d'illustration : cellule 1 du tableau précédent ; chaque essai ne diffère de l'essai A que par une ligne.

| Essai | Électrolyte | C (mmol·L⁻¹) | Température | G (mS) |
| ----- | ----------- | ------------ | ----------- | ------ |
| A     | NaCl        | 10           | 25 °C       | 1,24   |
| B     | NaOH        | 10           | 25 °C       | 2,50   |
| C     | NaCl        | 20           | 25 °C       | 2,46   |
| D     | NaCl        | 10           | 35 °C       | 1,50   |

1. A et B ne diffèrent que par la nature de l'électrolyte : à la même concentration, G n'est pas la même.
2. A et C ne diffèrent que par la concentration : quand la concentration augmente, G augmente.
3. A et D ne diffèrent que par la température : G change (ici, elle augmente avec la température).
4. Retour à l'élève : A et B montrent qu'une solution de NaOH peut avoir deux fois la conductance d'une solution de NaCl **à la même concentration**. Sa conclusion n'est pas permise.

:::

::: piege
**Erreur : croire que la conductance ne dépend que de la concentration.** On le fait parce qu'on associe « plus d'ions » à « plus de courant ». Dans le tableau, A et B ont la même concentration, 10 mmol·L⁻¹, et pourtant G passe de 1,24 mS à 2,50 mS ; A et D ont la même solution, et G change avec la température. Comparer des concentrations par des conductances n'a de sens que pour le même électrolyte, la même cellule et la même température.
:::

::: propriete
**Ce qui fait varier G, en dehors de la cellule.** La conductance d'une portion de solution électrolytique dépend de la nature de l'électrolyte ; elle augmente avec la concentration de l'électrolyte ; elle dépend de la température.
Cas limite : deux mesures de la même solution, faites l'une à 25 °C, l'autre à 35 °C, ne donnent pas la même conductance ; on note la température de chaque mesure et l'on opère toujours à la même température.
:::

::: verifie À toi : peut-on comparer ?
Un élève mesure 0,90 mS pour une solution de chlorure de potassium avec la cellule 1, et 0,90 mS pour une solution de chlorure de sodium avec la cellule 3, à la même température. Peut-il dire que les deux solutions ont la même concentration ?

---

Non : deux facteurs changent à la fois, la nature de l'électrolyte et la cellule (K = 1,0 cm⁻¹ puis 0,50 cm⁻¹). Une égalité des conductances ne dit rien des concentrations quand tout le reste n'est pas identique.
:::

::: retenir
G dépend de la nature de l'électrolyte, de sa concentration (elle augmente avec elle) et de la température : on ne compare des concentrations que pour un même électrolyte, avec la même cellule, à la même température.
:::

## 📈 La courbe d'étalonnage G = f(C)

Un technicien doit connaître la concentration d'une solution de chlorure de sodium sans faire de dosage. Il mesure sa conductance : 0,70 mS. Seul, ce nombre ne dit rien, puisque G dépend de la cellule et de la température.
Comment transformer cette conductance en concentration ?

::: definition
**Courbe d'étalonnage** — On mesure la conductance de solutions titrées d'un **même électrolyte**, de concentrations différentes, avec les mêmes électrodes, le même écartement, le même volume de solution et à la même température. Le graphique G = f(C) obtenu est la courbe d'étalonnage.
Dans le domaine des concentrations explorées (solutions diluées), c'est une droite passant par l'origine : G est proportionnelle à C, et son coefficient directeur k donne :
$$ G = k · C $$
:::

Valeurs d'illustration de la gamme du technicien (cellule 1, 25 °C) :

| C (mmol·L⁻¹) | 2,0  | 4,0  | 6,0  | 8,0  | 10,0 |
| ------------ | ---- | ---- | ---- | ---- | ---- |
| G (mS)       | 0,25 | 0,49 | 0,76 | 1,00 | 1,24 |

::: figure Courbe d'étalonnage d'une gamme de chlorure de sodium (valeurs d'illustration) : cinq points alignés sur une droite passant par l'origine ; la conductance Gₓ reportée sur la droite donne la concentration Cₓ
<svg viewBox="0 0 370 300"><title>Courbe d'étalonnage G = f(C) d'une gamme de chlorure de sodium, lecture de Cₓ à partir de Gₓ</title><path d="M55 215 L335 215 M55 175 L335 175 M55 135 L335 135 M55 95 L335 95 M55 55 L335 55" fill="none" stroke="#94a3b8" stroke-width="0.8"/><path d="M109 255 L109 45 M163 255 L163 45 M217 255 L217 45 M271 255 L271 45 M325 255 L325 45" fill="none" stroke="#94a3b8" stroke-width="0.8"/><g font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="47" y="219" text-anchor="end">0,25</text><text x="47" y="179" text-anchor="end">0,50</text><text x="47" y="139" text-anchor="end">0,75</text><text x="47" y="99" text-anchor="end">1,00</text><text x="47" y="59" text-anchor="end">1,25</text><text x="47" y="262" text-anchor="end">0</text><text x="109" y="273" text-anchor="middle">2</text><text x="163" y="273" text-anchor="middle">4</text><text x="217" y="273" text-anchor="middle">6</text><text x="271" y="273" text-anchor="middle">8</text><text x="325" y="273" text-anchor="middle">10</text></g><path d="M55 255 L350 255 M55 255 L55 35" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/><path d="M350 250 L360 255 L350 260 Z M50 36 L55 26 L60 36 Z" fill="#0f172a"/><text x="358" y="292" text-anchor="end" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C (mmol·L⁻¹)</text><text x="66" y="22" text-anchor="start" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G (mS)</text><path d="M55 255 L325 55" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linecap="round"/><path d="M55 143 L206.2 143 L206.2 255" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="6 4"/><text x="62" y="137" text-anchor="start" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Gₓ</text><text x="211" y="247" text-anchor="start" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cₓ</text><g fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"><circle cx="109" cy="215" r="4.5"/><circle cx="163" cy="176.6" r="4.5"/><circle cx="217" cy="133.4" r="4.5"/><circle cx="271" cy="95" r="4.5"/><circle cx="325" cy="56.6" r="4.5"/></g></svg>
:::

Sur la figure, chaque point est une solution du tableau, et la pente de la droite est le coefficient k de la relation G = k · C : partir de Gₓ sur l'axe vertical, rejoindre la droite puis descendre sur l'axe horizontal, c'est calculer Cₓ = Gₓ / k.

::: exemple La gamme du technicien
Données : solution mère de chlorure de sodium à C₀ = 50 mmol·L⁻¹ ; fioles jaugées de 100,0 mL ; tableau et figure ci-dessus ; Gₓ = 0,70 mS.

1. Préparation de la gamme par dilution : pour 6,0 mmol·L⁻¹, on prélève V₀ = C · V / C₀ = 6,0 × 100,0 / 50 = 12,0 mL que l'on complète à 100,0 mL, car le soluté prélevé se conserve.
2. Les quotients G / C valent 0,125 ; 0,1225 ; 0,127 ; 0,125 ; 0,124 mS·L·mmol⁻¹ : ils sont constants aux erreurs de mesure près, donc G est proportionnelle à C dans ce domaine.
3. Sur la droite, le point (10,0 ; 1,25) donne k = 1,25 / 10,0 = 0,125 mS·L·mmol⁻¹, d'où G = 0,125 · C (G en mS, C en mmol·L⁻¹).
4. Gₓ = 0,70 mS est entre 0,25 mS et 1,24 mS ; la lecture donne Cₓ = 0,70 / 0,125 = 5,6 mmol·L⁻¹, soit 5,6·10⁻³ mol·L⁻¹.

:::

::: piege
**Erreur : lire l'axe des concentrations dans la mauvaise unité.** On le fait parce qu'on lit le nombre 5,6 sans regarder la légende de l'axe. Annoncer Cₓ = 5,6 mol·L⁻¹ donne une concentration mille fois trop grande : l'axe est gradué en mmol·L⁻¹, donc Cₓ = 5,6 mmol·L⁻¹ = 5,6·10⁻³ mol·L⁻¹. Pour la même raison, k = 0,125 mS·L·mmol⁻¹ s'écrit aussi 0,125 S·L·mol⁻¹.
:::

::: methode
**Tracer et exploiter une courbe d'étalonnage.**

1. Préparer par dilution des solutions du même électrolyte, de concentrations connues.
2. Mesurer leurs conductances dans les mêmes conditions (même cellule, même immersion, même volume, même température).
3. Tracer G = f(C), vérifier que les points sont alignés sur une droite passant par l'origine et calculer son coefficient directeur k.
4. Mesurer Gₓ dans les mêmes conditions et lire Cₓ sur la droite (ou calculer Cₓ = Gₓ / k).

Cas limite : un point légèrement à côté de la droite est une erreur de mesure ; on trace la droite passant par l'origine qui passe au plus près de tous les points, et non une ligne brisée qui les relie un à un.
:::

::: verifie À toi : une autre lecture
Avec la même droite G = 0,125 · C, une solution de chlorure de sodium mesurée dans les mêmes conditions donne G = 1,05 mS. Quelle est sa concentration, en mmol·L⁻¹ puis en mol·L⁻¹ ?

---

1,05 mS est dans la gamme (entre 0,25 et 1,24 mS), donc C = G / k = 1,05 / 0,125 = 8,4 mmol·L⁻¹, soit 8,4·10⁻³ mol·L⁻¹ : on divise la conductance par le coefficient directeur, puis on convertit.
:::

::: retenir
La courbe d'étalonnage G = f(C) d'un même électrolyte est, pour les concentrations explorées, une droite passant par l'origine : G = k · C, et Cₓ = Gₓ / k.
:::

## 🚦 Les conditions d'utilisation de la courbe

Trois élèves veulent se servir de la droite du technicien. Le premier mesure sa solution de chlorure de sodium avec une autre cellule ; le deuxième a une solution qui contient du chlorure de sodium et du chlorure de potassium ; le troisième trouve G = 2,10 mS.
Lesquels peuvent lire leur concentration sur la droite ?

::: exemple Les trois élèves
Données : droite G = 0,125 · C, tracée de 2,0 à 10,0 mmol·L⁻¹ (0,25 à 1,24 mS) avec la cellule 1, à 25 °C.

1. Premier élève : sa cellule a une autre constante K, donc la même solution n'y a pas la même conductance ; la lecture est interdite, car la droite ne vaut que pour la cellule 1.
2. Deuxième élève : sa solution contient deux électrolytes, qui conduisent tous les deux le courant ; la droite décrit le chlorure de sodium seul, donc la lecture est interdite.
3. Troisième élève : 2,10 mS est au-delà du dernier point (1,24 mS) ; prolonger la droite donnerait 2,10 / 0,125 = 16,8 mmol·L⁻¹, mais la proportionnalité n'a été vérifiée que jusqu'à 10,0 mmol·L⁻¹. Il doit diluer sa solution pour revenir dans la gamme.
4. Aucun des trois ne peut lire directement sa concentration sur la droite.

:::

::: piege
**Erreur : prolonger la droite au-delà de la gamme.** On le fait parce qu'une droite semble pouvoir se prolonger à l'infini. Or G n'est proportionnelle à C que pour les concentrations explorées : 16,8 mmol·L⁻¹ n'est pas une mesure, c'est une supposition. On dilue la solution pour que sa conductance tombe entre les deux points extrêmes, et l'on remonte ensuite à la solution d'origine.
:::

> ⚠️ Mesurer l'inconnue avec une autre cellule, ou à une autre température que la gamme, est la même faute sous une autre forme : les deux mesures ne se comparent plus, même si la conductance trouvée tombe dans la gamme.

::: propriete
**Conditions d'utilisation de la courbe d'étalonnage.** La courbe G = f(C) ne peut être utilisée que si : la solution contient un seul électrolyte, le même que la gamme ; toutes les mesures sont faites avec les mêmes appareils et dans les mêmes conditions opératoires (cellule, écartement, immersion, température) ; la concentration inconnue est comprise entre les valeurs extrêmes de la gamme.
Cas limite : une conductance **inférieure** au premier point est, elle aussi, hors de la gamme ; on ne peut pas la ramener en diluant, il faut compléter la gamme par des solutions étalons plus diluées.
:::

::: verifie À toi : sous le premier point
Une solution de chlorure de sodium, mesurée avec la cellule 1 à 25 °C, donne G = 0,15 mS. Peut-on lire sa concentration sur la droite du technicien ?

---

Non : 0,15 mS est inférieure à 0,25 mS, la conductance du premier point. La valeur 0,15 / 0,125 = 1,2 mmol·L⁻¹ serait une extrapolation ; il faut ajouter à la gamme des solutions étalons moins concentrées.
:::

::: retenir
On ne lit une concentration sur la courbe d'étalonnage que pour un seul électrolyte, le même, mesuré dans les mêmes conditions, et à l'intérieur de la gamme : jamais sur le prolongement de la droite.
:::

## 🔁 Diluer avant de mesurer, puis remonter à la solution d'origine

Le sérum physiologique annonce 0,9 % de chlorure de sodium, soit environ 150 mmol·L⁻¹, bien au-delà des 10,0 mmol·L⁻¹ du dernier point de la gamme.
Comment vérifier l'étiquette avec la droite du technicien ?

::: exemple Vérifier l'étiquette du sérum
Données : on prélève 5,0 mL de sérum, complétés à 100,0 mL ; la solution diluée donne G_d = 0,95 mS (valeur d'illustration), mesurée dans les conditions de la gamme ; G = 0,125 · C ; M(NaCl) = 58,5 g·mol⁻¹ ; on prend 1,00·10³ g·L⁻¹ pour la masse volumique du sérum.

1. Facteur de dilution : F = V / V₀ = 100,0 / 5,0 = 20, car le volume final est vingt fois le volume prélevé.
2. G_d = 0,95 mS est entre 0,25 et 1,24 mS, donc la lecture est permise : C_d = 0,95 / 0,125 = 7,6 mmol·L⁻¹.
3. Le sérum est vingt fois plus concentré que la solution mesurée : C₀ = F · C_d = 20 × 7,6 = 152 mmol·L⁻¹ = 0,152 mol·L⁻¹.
4. Concentration massique : C_m = C₀ · M = 0,152 × 58,5 ≈ 8,89 g·L⁻¹.
5. Un litre de sérum pèse m = 1 000 g et contient m_NaCl = 8,89 g de sel : le pourcentage massique vaut %NaCl = m_NaCl / m = 8,89 / 1 000 ≈ 0,0089, soit 0,89 %, en accord avec les 0,9 % de l'étiquette ✓.

:::

::: piege
**Erreur : donner la concentration de la solution diluée comme celle du sérum.** On le fait parce que la droite donne directement un nombre en mmol·L⁻¹. Avec 7,6 mmol·L⁻¹, on trouverait 7,6·10⁻³ × 58,5 ≈ 0,44 g·L⁻¹, soit environ 0,044 % : vingt fois moins que l'étiquette. La lecture décrit la solution diluée ; on multiplie par F = 20 pour revenir au sérum.
:::

::: methode
**Doser une solution trop concentrée.**

1. Estimer la concentration et choisir un facteur F qui place la solution diluée dans la gamme.
2. Diluer exactement F fois (pipette jaugée, fiole jaugée, eau distillée jusqu'au trait de jauge).
3. Mesurer G_d dans les conditions de la gamme et lire C_d.
4. Remonter à la solution d'origine : C₀ = F · C_d, puisque F = C₀ / C_d ; puis convertir si besoin (C_m = C₀ · M ; pourcentage massique %X = m_X / m, soit C_m / ρ_sln pour un litre de solution).

Cas limite : pour un sérum vers 152 mmol·L⁻¹ et une gamme de 2,0 à 10,0 mmol·L⁻¹, diluer 10 fois donne 15,2 mmol·L⁻¹, encore trop ; diluer 100 fois donne 1,52 mmol·L⁻¹, sous le premier point. Il faut F compris entre environ 15 et 76 : 20 convient.
:::

::: verifie À toi : une ampoule diluée 50 fois
Le contenu d'une ampoule de solution de chlorure de sodium est dilué 50 fois ; la solution diluée donne G_d = 0,40 mS dans les conditions de la gamme (G = 0,125 · C). Quelle est la concentration de l'ampoule ?

---

0,40 mS est dans la gamme : C_d = 0,40 / 0,125 = 3,2 mmol·L⁻¹. L'ampoule est cinquante fois plus concentrée : C₀ = 50 × 3,2 = 160 mmol·L⁻¹ = 0,160 mol·L⁻¹.
:::

::: retenir
Une solution trop concentrée se dilue F fois pour entrer dans la gamme ; on lit C_d, puis on remonte à la solution d'origine par C₀ = F · C_d.
:::

## 🧮 De la conductance à la quantité de matière : n = G · V / k

Un collègue a préparé 200,0 mL de solution de chlorure de sodium et a oublié de noter la masse de sel dissoute. Mesurée avec la cellule 1 à 25 °C, la solution donne G = 0,80 mS.
Quelle quantité, puis quelle masse de chlorure de sodium la fiole contient-elle ?

::: definition
**Quantité de matière par conductimétrie** — Pour des solutions pour lesquelles G = k · C (dans le domaine de la gamme), la concentration vaut C = G / k ; comme n = C · V, la quantité de matière dissoute dans un volume V de solution est :
$$ n = G · V / k $$
:::

::: exemple La fiole sans étiquette
Données : V = 200,0 mL ; G = 0,80 mS ; k = 0,125 mS·L·mmol⁻¹ (gamme de 0,25 à 1,24 mS) ; M(NaCl) = 58,5 g·mol⁻¹.

1. G = 0,80 mS est dans la gamme, et la mesure est faite dans ses conditions : la relation G = k · C s'applique.
2. V = 200,0 mL = 0,2000 L, car k contient des litres.
3. n = G · V / k = 0,80 × 0,2000 / 0,125 = 1,28 mmol = 1,28·10⁻³ mol, car mS divisés par mS·L·mmol⁻¹, multipliés par des litres, donnent des mmol.
4. m = n · M = 1,28·10⁻³ × 58,5 ≈ 7,49·10⁻² g, soit environ 75 mg de sel.

:::

::: piege
**Erreur : garder le volume en millilitres.** On le fait parce que la fiole est graduée en mL. Écrire n = 0,80 × 200,0 / 0,125 = 1 280 mmol, soit 1,28 mol, attribue à la fiole environ 75 g de sel au lieu de 75 mg. Le coefficient k est exprimé par litre : V = 0,2000 L et n = 1,28·10⁻³ mol.
:::

::: propriete
**Quantité de matière à partir d'une conductance.** n = G · V / k, avec des unités cohérentes : G en mS, V en L et k en mS·L·mmol⁻¹ donnent n en mmol ; G en S, V en L et k en S·L·mol⁻¹ donnent n en mol.
Cas limites : le coefficient k (minuscule) n'est pas la constante de cellule K = d / S (majuscule) : k dépend de la cellule, mais aussi de l'électrolyte et de la température, puisque G en dépend. Une gamme de chlorure de potassium tracée avec la même cellule donnerait un autre k.
:::

::: verifie À toi : un bécher de 50 mL
Un bécher contient 50,0 mL de solution de chlorure de sodium qui, mesurée dans les conditions de la gamme (k = 0,125 mS·L·mmol⁻¹), donne G = 1,10 mS. Quelle quantité de chlorure de sodium contient-il ?

---

1,10 mS est dans la gamme ; avec V = 0,0500 L, n = G · V / k = 1,10 × 0,0500 / 0,125 = 0,44 mmol, soit 4,4·10⁻⁴ mol : le volume est converti en litres avant le calcul.
:::

::: retenir
Pour des solutions où G = k · C, la quantité de matière dissoute dans un volume V est n = G · V / k, avec des unités cohérentes (V en litres) ; k dépend de la cellule, de l'électrolyte et de la température.
:::

> 🏆 Tu sais maintenant mesurer une conductance, maîtriser ce qui la fait varier, tracer une courbe d'étalonnage et t'en servir pour vérifier une étiquette, sans dosage. Le thème suivant ouvre l'électrochimie : la pile Daniell, où une réaction chimique produit elle-même le courant.
