# 🎯 Fonction dérivée — la pente devient une fonction

> 💡 «Une pente en chaque point : voilà toute la courbe racontée.»

Au chapitre précédent, tu calculais le nombre dérivé f′(a) en un réel a choisi. Ici, a devient la variable : f′ est une fonction, et son signe dit où f monte et où elle descend. Huit notions, dans l'ordre du manuel.

## 🚀 La fonction dérivée

Une balle lancée vers le haut est à la hauteur h(t) = 30t − 5t² mètres après t secondes.
Quelle est sa vitesse à t = 1, puis à t = 4, puis à t = 4,5 ? Faut-il calculer trois limites ?

::: definition
Soit f une fonction définie et dérivable sur un intervalle ouvert I. La **fonction dérivée** de f, notée **f′**, associe à tout réel x de I le nombre dérivé f′(x) de f en x.
:::

::: figure La tangente à la courbe de h est horizontale à l'instant t = 3, là où la droite de h′ coupe l'axe
<svg viewBox="0 0 340 320">
<title>En haut la courbe de h(t) = 30t − 5t² et sa tangente horizontale au point d’abscisse 3 ; en bas la droite h′(t) = 30 − 10t, qui coupe l’axe en 3</title>
<line x1="30.0" y1="157.3" x2="326.0" y2="157.3" stroke="#0f172a" stroke-width="1.4"/>
<line x1="53.7" y1="176.0" x2="53.7" y2="8.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="326.0,157.3 318.0,153.3 318.0,161.3" fill="#0f172a"/>
<polygon points="53.7,8.0 49.7,16.0 57.7,16.0" fill="#0f172a"/>
<text x="323.0" y="150.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text>
<text x="64.7" y="17.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h</text>
<text x="44.7" y="171.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="53.7,157.3 55.7,153.2 57.6,149.2 59.6,145.2 61.6,141.3 63.5,137.5 65.5,133.7 67.5,130.0 69.5,126.4 71.4,122.8 73.4,119.3 75.4,115.9 77.4,112.5 79.3,109.2 81.3,106.0 83.3,102.9 85.3,99.8 87.2,96.8 89.2,93.9 91.2,91.0 93.1,88.2 95.1,85.5 97.1,82.8 99.1,80.2 101.0,77.7 103.0,75.2 105.0,72.8 107.0,70.5 108.9,68.3 110.9,66.1 112.9,64.0 114.9,62.0 116.8,60.0 118.8,58.1 120.8,56.3 122.7,54.5 124.7,52.8 126.7,51.2 128.7,49.6 130.6,48.1 132.6,46.7 134.6,45.4 136.6,44.1 138.5,42.9 140.5,41.7 142.5,40.7 144.5,39.7 146.4,38.7 148.4,37.9 150.4,37.1 152.3,36.3 154.3,35.7 156.3,35.1 158.3,34.6 160.2,34.1 162.2,33.8 164.2,33.4 166.2,33.2 168.1,33.0 170.1,32.9 172.1,32.9 174.1,32.9 176.0,33.0 178.0,33.2 180.0,33.4 181.9,33.8 183.9,34.1 185.9,34.6 187.9,35.1 189.8,35.7 191.8,36.3 193.8,37.1 195.8,37.9 197.7,38.7 199.7,39.7 201.7,40.7 203.7,41.7 205.6,42.9 207.6,44.1 209.6,45.4 211.5,46.7 213.5,48.1 215.5,49.6 217.5,51.2 219.4,52.8 221.4,54.5 223.4,56.3 225.4,58.1 227.3,60.0 229.3,62.0 231.3,64.0 233.3,66.1 235.2,68.3 237.2,70.5 239.2,72.8 241.1,75.2 243.1,77.7 245.1,80.2 247.1,82.8 249.0,85.5 251.0,88.2 253.0,91.0 255.0,93.9 256.9,96.8 258.9,99.8 260.9,102.9 262.9,106.0 264.8,109.2 266.8,112.5 268.8,115.9 270.7,119.3 272.7,122.8 274.7,126.4 276.7,130.0 278.6,133.7 280.6,137.5 282.6,141.3 284.6,145.2 286.5,149.2 288.5,153.2 290.5,157.3" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="107.0" y1="32.9" x2="237.2" y2="32.9" stroke="#b45309" stroke-width="2"/>
<circle cx="172.1" cy="32.9" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="172.1" y1="157.3" x2="172.1" y2="32.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="53.7" y1="32.9" x2="107.0" y2="32.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="172.1" y1="154.3" x2="172.1" y2="160.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="172.1" y="173.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="290.5" y1="154.3" x2="290.5" y2="160.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="290.5" y="173.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="50.7" y1="32.9" x2="56.7" y2="32.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="46.7" y="36.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">45</text>
<text x="255.0" y="64.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">courbe de h</text>
<line x1="30.0" y1="252.5" x2="326.0" y2="252.5" stroke="#0f172a" stroke-width="1.4"/>
<line x1="53.7" y1="310.0" x2="53.7" y2="190.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="326.0,252.5 318.0,248.5 318.0,256.5" fill="#0f172a"/>
<polygon points="53.7,190.0 49.7,198.0 57.7,198.0" fill="#0f172a"/>
<text x="323.0" y="245.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text>
<text x="64.7" y="199.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">h′</text>
<text x="44.7" y="266.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="53.7,202.5 55.7,203.3 57.6,204.2 59.6,205.0 61.6,205.8 63.5,206.7 65.5,207.5 67.5,208.3 69.5,209.2 71.4,210.0 73.4,210.8 75.4,211.7 77.4,212.5 79.3,213.3 81.3,214.2 83.3,215.0 85.3,215.8 87.2,216.7 89.2,217.5 91.2,218.3 93.1,219.2 95.1,220.0 97.1,220.8 99.1,221.7 101.0,222.5 103.0,223.3 105.0,224.2 107.0,225.0 108.9,225.8 110.9,226.7 112.9,227.5 114.9,228.3 116.8,229.2 118.8,230.0 120.8,230.8 122.7,231.7 124.7,232.5 126.7,233.3 128.7,234.2 130.6,235.0 132.6,235.8 134.6,236.7 136.6,237.5 138.5,238.3 140.5,239.2 142.5,240.0 144.5,240.8 146.4,241.7 148.4,242.5 150.4,243.3 152.3,244.2 154.3,245.0 156.3,245.8 158.3,246.7 160.2,247.5 162.2,248.3 164.2,249.2 166.2,250.0 168.1,250.8 170.1,251.7 172.1,252.5 174.1,253.3 176.0,254.2 178.0,255.0 180.0,255.8 181.9,256.7 183.9,257.5 185.9,258.3 187.9,259.2 189.8,260.0 191.8,260.8 193.8,261.7 195.8,262.5 197.7,263.3 199.7,264.2 201.7,265.0 203.7,265.8 205.6,266.7 207.6,267.5 209.6,268.3 211.5,269.2 213.5,270.0 215.5,270.8 217.5,271.7 219.4,272.5 221.4,273.3 223.4,274.2 225.4,275.0 227.3,275.8 229.3,276.7 231.3,277.5 233.3,278.3 235.2,279.2 237.2,280.0 239.2,280.8 241.1,281.7 243.1,282.5 245.1,283.3 247.1,284.2 249.0,285.0 251.0,285.8 253.0,286.7 255.0,287.5 256.9,288.3 258.9,289.2 260.9,290.0 262.9,290.8 264.8,291.7 266.8,292.5 268.8,293.3 270.7,294.2 272.7,295.0 274.7,295.8 276.7,296.7 278.6,297.5 280.6,298.3 282.6,299.2 284.6,300.0 286.5,300.8 288.5,301.7 290.5,302.5" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="172.1" cy="252.5" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<line x1="172.1" y1="249.5" x2="172.1" y2="255.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="180.1" y="269.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="290.5" y1="249.5" x2="290.5" y2="255.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="290.5" y="245.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text>
<line x1="50.7" y1="202.5" x2="56.7" y2="202.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="46.7" y="206.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text>
<line x1="50.7" y1="302.5" x2="56.7" y2="302.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="46.7" y="306.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−30</text>
<text x="205.0" y="290.0" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">courbe de h′</text>
</svg>
:::

La hauteur de la droite bleue en t est la pente de la courbe verte en t : positive quand la balle monte, négative quand elle retombe.

::: exemple La vitesse de la balle à tout instant

1. h est un polynôme : en chaque réel t, son nombre dérivé est 30 − 5 × 2t (résultat sur les polynômes).
2. La fonction dérivée est donc h′(t) = 30 − 10t : c'est la **vitesse instantanée** à l'instant t.
3. h′(1) = 20, h′(4) = −10 et h′(4,5) = −15 (en m/s) : une seule formule, trois vitesses.

:::

Si f est définie sur [a ; b], dérivable sur ]a ; b[, à droite en a et à gauche en b, on prend pour f′(a) et f′(b) ces nombres dérivés d'un seul côté : f′ est alors définie sur [a ; b].

::: exemple Aux bornes : f(x) = x² − 4x sur [0 ; 5]

1. Sur ]0 ; 5[, f′(x) = 2x − 4, car f est un polynôme.
2. En 0 à droite, le nombre dérivé vaut −4 ; en 5 à gauche, il vaut 6.
3. La formule f′(x) = 2x − 4 convient donc sur tout [0 ; 5].

:::

::: piege
**Erreur : remplacer t par sa valeur, puis dériver.** Pour la vitesse à t = 4, on calcule h(4) = 40, et la dérivée du nombre 40 donne « 0 m/s ». L'ordre est tentant car il est court. Il faut dériver d'abord, remplacer ensuite : h′(4) = −10 m/s.
:::

::: verifie À toi : un mobile
Un mobile a pour abscisse x(t) = t³ − 3t sur [0 ; +∞[. À quel instant sa vitesse vaut-elle 24 ?

---

x′(t) = 3t² − 3 = 24 donne t² = 9, soit t = 3 puisque t ≥ 0.
:::

::: retenir
f′ donne en chaque x la pente de la courbe ; on dérive d'abord, on remplace ensuite.
:::

## 🧮 Opérations sur les fonctions dérivées

Les côtés d'un rectangle mesurent 2x + 1 et x² + 3. Son aire est A(x) = (2x + 1)(x² + 3).
Comment la dériver sans revenir au quotient ?

::: propriete
Soit u et v dérivables sur un intervalle I, α et β deux réels, k un entier.

| fonction | dérivée | condition |
|---|---|---|
| αu + βv | αu′ + βv′ | — |
| uv | u′v + v′u | — |
| uᵏ | k u′ uᵏ⁻¹ | k ≥ 2 |
| 1/u | −u′/u² | u ne s'annule pas sur I |
| 1/uᵏ | −k u′/uᵏ⁺¹ | k ≥ 1, u ne s'annule pas sur I |
| v/u | (v′u − vu′)/u² | u ne s'annule pas sur I |

En particulier, toute fonction polynôme est dérivable sur ℝ.
:::

::: exemple L'aire du rectangle

1. On pose u(x) = 2x + 1 et v(x) = x² + 3 : u′(x) = 2 et v′(x) = 2x.
2. A est un produit : A′(x) = u′v + v′u = 2(x² + 3) + 2x(2x + 1).
3. On réduit : A′(x) = 6x² + 2x + 6.

:::

::: exemple Un quotient : q(x) = (3x − 1)/(x² + 1)

1. Le dénominateur x² + 1 ne s'annule pas : q est dérivable sur ℝ.
2. q′(x) = (3(x² + 1) − 2x(3x − 1))/(x² + 1)² : on dérive d'abord le haut.
3. On réduit : q′(x) = (−3x² + 2x + 3)/(x² + 1)².

:::

::: exemple Une puissance au dénominateur

1. p(x) = 1/(x² + 4)³ : ici u(x) = x² + 4 et k = 3.
2. p′(x) = −3 × 2x/(x² + 4)⁴ = −6x/(x² + 4)⁴.

:::

On peut dériver f′ à son tour : sa dérivée se note **f″**. Pour f(x) = 1/(x − 3), x ≠ 3, on trouve f′(x) = −1/(x − 3)², puis f″(x) = 2/(x − 3)³.

::: piege
**Erreur : écrire (uv)′ = u′v′.** La somme se dérive terme à terme, et l'on croit que le produit aussi. Pour l'aire, u′v′ = 4x au lieu de 6x² + 2x + 6. De même, dans v/u, inverser les deux termes du numérateur change le signe de la dérivée.
:::

::: verifie À toi : une puissance
Dériver f(x) = (x² − 1)⁴ sur ℝ.

---

u(x) = x² − 1, u′(x) = 2x et k = 4 : f′(x) = 4 × 2x × (x² − 1)³ = 8x(x² − 1)³.
:::

::: retenir
Produit : u′v + v′u. Quotient v/u : (v′u − vu′)/u². Puissance : k u′ uᵏ⁻¹.
:::

## 🌱 Dérivées de √f, de f(αx + β), et parité

Un point M parcourt l'axe des abscisses. Sa distance au point P(0 ; 4) est d(x) = √(x² + 16).
Comment varie-t-elle quand x augmente d'un tout petit peu ?

::: propriete
Soit f une fonction dérivable et **strictement positive** sur un intervalle I. Alors √f est dérivable sur I et (√f)′ = f′/(2√f).
:::

::: exemple La distance au point P

1. x² + 16 est un polynôme, strictement positif sur ℝ.
2. d′(x) = 2x/(2√(x² + 16)) = x/√(x² + 16).
3. En x = 3 : d′(3) = 3/5.

:::

::: propriete
(Théorème admis.) Soit f dérivable sur un intervalle I, α et β deux réels. La fonction g : x ↦ f(αx + β) est dérivable en tout réel x tel que αx + β appartient à I, et g′(x) = α f′(αx + β).
:::

::: exemple Sans connaître la formule de f

1. On sait que f est dérivable sur ℝ avec f′(x) = 1/(x² + 1), et g(x) = f(3x − 2).
2. Ici α = 3 et β = −2 : g′(x) = 3 f′(3x − 2).
3. On remplace x par 3x − 2 dans f′ : g′(x) = 3/((3x − 2)² + 1).

:::

Avec α = −1 et β = 0, ce théorème relie les parités de f et de f′. Si f est paire et dérivable sur ]−c ; c[ (c > 0), on a f(−x) = f(x) ; en dérivant, −f′(−x) = f′(x) : **f′ est impaire**. De même, si f est impaire et dérivable, **f′ est paire**.

::: figure La fonction carré est paire : aux abscisses −1 et 1, les pentes −2 et 2 sont opposées
<svg viewBox="0 0 340 230">
<title>Courbe de x ↦ x² et ses tangentes aux points d’abscisses −1 et 1, de pentes opposées −2 et 2</title>
<line x1="20.0" y1="168.4" x2="320.0" y2="168.4" stroke="#0f172a" stroke-width="1.4"/>
<line x1="170.0" y1="220.0" x2="170.0" y2="10.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="320.0,168.4 312.0,164.4 312.0,172.4" fill="#0f172a"/>
<polygon points="170.0,10.0 166.0,18.0 174.0,18.0" fill="#0f172a"/>
<text x="317.0" y="161.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="181.0" y="19.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="161.0" y="182.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="48.8,16.5 50.9,21.6 52.9,26.5 54.9,31.3 56.9,36.1 58.9,40.8 61.0,45.4 63.0,49.9 65.0,54.3 67.0,58.7 69.0,62.9 71.1,67.1 73.1,71.2 75.1,75.2 77.1,79.1 79.1,83.0 81.2,86.7 83.2,90.4 85.2,94.0 87.2,97.5 89.2,100.9 91.2,104.2 93.3,107.5 95.3,110.6 97.3,113.7 99.3,116.7 101.3,119.6 103.4,122.4 105.4,125.2 107.4,127.8 109.4,130.4 111.4,132.9 113.5,135.3 115.5,137.6 117.5,139.9 119.5,142.0 121.5,144.1 123.6,146.1 125.6,147.9 127.6,149.8 129.6,151.5 131.6,153.1 133.7,154.7 135.7,156.2 137.7,157.6 139.7,158.9 141.7,160.1 143.8,161.2 145.8,162.3 147.8,163.3 149.8,164.1 151.8,164.9 153.8,165.7 155.9,166.3 157.9,166.8 159.9,167.3 161.9,167.7 163.9,168.0 166.0,168.2 168.0,168.3 170.0,168.4 172.0,168.3 174.0,168.2 176.1,168.0 178.1,167.7 180.1,167.3 182.1,166.8 184.1,166.3 186.2,165.7 188.2,164.9 190.2,164.1 192.2,163.3 194.2,162.3 196.2,161.2 198.3,160.1 200.3,158.9 202.3,157.6 204.3,156.2 206.3,154.7 208.4,153.1 210.4,151.5 212.4,149.8 214.4,147.9 216.4,146.1 218.5,144.1 220.5,142.0 222.5,139.9 224.5,137.6 226.5,135.3 228.6,132.9 230.6,130.4 232.6,127.8 234.6,125.2 236.6,122.4 238.7,119.6 240.7,116.7 242.7,113.7 244.7,110.6 246.7,107.5 248.8,104.2 250.8,100.9 252.8,97.5 254.8,94.0 256.8,90.4 258.8,86.7 260.9,83.0 262.9,79.1 264.9,75.2 266.9,71.2 268.9,67.1 271.0,62.9 273.0,58.7 275.0,54.3 277.0,49.9 279.0,45.4 281.1,40.8 283.1,36.1 285.1,31.3 287.1,26.5 289.1,21.6 291.2,16.5" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="71.9" y1="85.7" x2="152.7" y2="182.1" stroke="#b45309" stroke-width="2"/>
<line x1="187.3" y1="182.1" x2="268.1" y2="85.7" stroke="#b45309" stroke-width="2"/>
<circle cx="112.3" cy="133.9" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="227.7" cy="133.9" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="112.3" y1="168.4" x2="112.3" y2="133.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="227.7" y1="168.4" x2="227.7" y2="133.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="112.3" y1="165.4" x2="112.3" y2="171.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="112.3" y="184.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="227.7" y1="165.4" x2="227.7" y2="171.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="227.7" y="184.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="102.3" y="137.9" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente −2</text>
<text x="237.7" y="137.9" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pente 2</text>
</svg>
:::

Les deux tangentes orange sont symétriques par rapport à l'axe des ordonnées, d'où f′(−1) = −f′(1).

::: piege
**Erreur : écrire g′(x) = f′(3x − 2).** On dérive f et l'on recopie l'intérieur, ce qui paraît suffire. Il manque le facteur α = 3, coefficient de x. Même oubli avec la racine si l'on écrit 1/(2√(x² + 16)) sans le 2x.
:::

::: verifie À toi : une racine
Dériver x ↦ √(4x² + 5) sur ℝ.

---

4x² + 5 est strictement positif et sa dérivée est 8x : la dérivée cherchée vaut 8x/(2√(4x² + 5)) = 4x/√(4x² + 5).
:::

::: retenir
(√f)′ = f′/(2√f) si f > 0 ; la dérivée de f(αx + β) est αf′(αx + β).
:::

## 📈 Signe de f′ et sens de variation

La balle monte tant que sa vitesse h′(t) est positive.
Est-ce vrai pour toute fonction ?

::: propriete
(Théorème admis.) Soit f une fonction dérivable sur un **intervalle** I.

- f est constante sur I si, et seulement si, f′(x) = 0 pour tout x de I.
- f est croissante sur I si, et seulement si, f′(x) ≥ 0 pour tout x de I.
- f est décroissante sur I si, et seulement si, f′(x) ≤ 0 pour tout x de I.
:::

::: figure Là où la courbe bleue de f′ passe sous l'axe, entre −1 et 3, la courbe verte de f descend
<svg viewBox="0 0 340 324">
<title>En haut la courbe de f, qui monte, descend entre −1 et 3, puis monte ; en bas la courbe de f′, positive, négative entre −1 et 3, puis positive</title>
<line x1="20.0" y1="48.0" x2="326.0" y2="48.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="138.2" y1="158.0" x2="138.2" y2="8.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="326.0,48.0 318.0,44.0 318.0,52.0" fill="#0f172a"/>
<polygon points="138.2,8.0 134.2,16.0 142.2,16.0" fill="#0f172a"/>
<text x="323.0" y="41.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="149.2" y="17.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="148.2" y="43.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="37.4,126.4 39.6,119.3 41.9,112.5 44.2,106.0 46.4,99.8 48.7,94.0 50.9,88.4 53.2,83.2 55.5,78.2 57.7,73.5 60.0,69.1 62.2,65.0 64.5,61.1 66.8,57.5 69.0,54.2 71.3,51.1 73.5,48.2 75.8,45.6 78.1,43.3 80.3,41.2 82.6,39.3 84.9,37.6 87.1,36.1 89.4,34.8 91.6,33.8 93.9,32.9 96.2,32.2 98.4,31.8 100.7,31.5 102.9,31.3 105.2,31.4 107.5,31.6 109.7,32.0 112.0,32.5 114.2,33.2 116.5,34.0 118.8,34.9 121.0,36.0 123.3,37.2 125.5,38.5 127.8,40.0 130.1,41.5 132.3,43.2 134.6,45.0 136.8,46.8 139.1,48.8 141.4,50.8 143.6,52.9 145.9,55.0 148.1,57.3 150.4,59.6 152.7,61.9 154.9,64.3 157.2,66.8 159.4,69.3 161.7,71.8 164.0,74.3 166.2,76.9 168.5,79.5 170.7,82.1 173.0,84.7 175.3,87.3 177.5,89.9 179.8,92.4 182.0,95.0 184.3,97.6 186.6,100.1 188.8,102.6 191.1,105.0 193.3,107.4 195.6,109.8 197.9,112.0 200.1,114.3 202.4,116.5 204.6,118.6 206.9,120.6 209.2,122.5 211.4,124.4 213.7,126.1 215.9,127.8 218.2,129.3 220.5,130.8 222.7,132.1 225.0,133.3 227.2,134.4 229.5,135.4 231.8,136.2 234.0,136.8 236.3,137.4 238.5,137.7 240.8,138.0 243.1,138.0 245.3,137.9 247.6,137.6 249.8,137.1 252.1,136.4 254.4,135.6 256.6,134.5 258.9,133.2 261.1,131.8 263.4,130.1 265.7,128.2 267.9,126.0 270.2,123.7 272.4,121.1 274.7,118.2 277.0,115.2 279.2,111.8 281.5,108.2 283.8,104.4 286.0,100.2 288.3,95.8 290.5,91.2 292.8,86.2 295.1,80.9 297.3,75.4 299.6,69.5 301.8,63.3 304.1,56.9 306.4,50.1 308.6,42.9" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="103.5" cy="31.3" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="242.5" cy="138.0" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="103.5" y1="48.0" x2="103.5" y2="31.3" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="242.5" y1="48.0" x2="242.5" y2="138.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="103.5" y1="45.0" x2="103.5" y2="51.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="103.5" y="64.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="242.5" y1="45.0" x2="242.5" y2="51.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="242.5" y="40.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="280.2" y="61.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f</text>
<line x1="20.0" y1="260.0" x2="326.0" y2="260.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="138.2" y1="316.0" x2="138.2" y2="176.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="326.0,260.0 318.0,256.0 318.0,264.0" fill="#0f172a"/>
<polygon points="138.2,176.0 134.2,184.0 142.2,184.0" fill="#0f172a"/>
<text x="323.0" y="253.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="149.2" y="185.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="129.2" y="274.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="68.7,213.3 70.4,216.1 72.2,218.8 73.9,221.5 75.6,224.2 77.4,226.8 79.1,229.3 80.9,231.8 82.6,234.2 84.3,236.6 86.1,239.0 87.8,241.3 89.5,243.6 91.3,245.8 93.0,248.0 94.8,250.1 96.5,252.2 98.2,254.2 100.0,256.2 101.7,258.1 103.5,260.0 105.2,261.8 106.9,263.6 108.7,265.4 110.4,267.1 112.1,268.8 113.9,270.4 115.6,271.9 117.4,273.4 119.1,274.9 120.8,276.3 122.6,277.7 124.3,279.0 126.1,280.3 127.8,281.6 129.5,282.8 131.3,283.9 133.0,285.0 134.8,286.0 136.5,287.0 138.2,288.0 140.0,288.9 141.7,289.8 143.4,290.6 145.2,291.4 146.9,292.1 148.7,292.8 150.4,293.4 152.1,294.0 153.9,294.5 155.6,295.0 157.4,295.4 159.1,295.8 160.8,296.2 162.6,296.5 164.3,296.8 166.0,297.0 167.8,297.1 169.5,297.2 171.3,297.3 173.0,297.3 174.7,297.3 176.5,297.2 178.2,297.1 180.0,297.0 181.7,296.8 183.4,296.5 185.2,296.2 186.9,295.8 188.6,295.4 190.4,295.0 192.1,294.5 193.9,294.0 195.6,293.4 197.3,292.8 199.1,292.1 200.8,291.4 202.6,290.6 204.3,289.8 206.0,288.9 207.8,288.0 209.5,287.0 211.2,286.0 213.0,285.0 214.7,283.9 216.5,282.8 218.2,281.6 219.9,280.3 221.7,279.0 223.4,277.7 225.2,276.3 226.9,274.9 228.6,273.4 230.4,271.9 232.1,270.4 233.9,268.8 235.6,267.1 237.3,265.4 239.1,263.6 240.8,261.8 242.5,260.0 244.3,258.1 246.0,256.2 247.8,254.2 249.5,252.2 251.2,250.1 253.0,248.0 254.7,245.8 256.5,243.6 258.2,241.3 259.9,239.0 261.7,236.6 263.4,234.2 265.1,231.8 266.9,229.3 268.6,226.8 270.4,224.2 272.1,221.5 273.8,218.8 275.6,216.1 277.3,213.3" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="103.5" cy="260.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="242.5" cy="260.0" r="3.8" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2"/>
<line x1="103.5" y1="257.0" x2="103.5" y2="263.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="93.5" y="276.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<line x1="242.5" y1="257.0" x2="242.5" y2="263.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="251.5" y="276.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<text x="293.3" y="213.3" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_f′</text>
<text x="56.7" y="222.7" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text>
<text x="189.0" y="278.7" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text>
<text x="280.9" y="241.3" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text>
</svg>
:::

On lit le **signe** de f′ (au-dessus ou au-dessous de l'axe) pour connaître les **variations** de f.

::: exemple f(x) = x³/3 − x² − 3x

1. f′(x) = x² − 2x − 3 = (x + 1)(x − 3), de racines −1 et 3.
2. Un trinôme a le signe du coefficient de x², ici positif, à l'extérieur de ses racines.
3. f est croissante sur ]−∞ ; −1], décroissante sur [−1 ; 3], croissante sur [3 ; +∞[.

:::

Conséquence : si u′ = v′ sur un intervalle, alors (u − v)′ = 0 et u − v est **constante** sur cet intervalle.

::: exemple Un intervalle à la fois : w(x) = (x + 2)/(x − 1)

1. w′(x) = (1 × (x − 1) − (x + 2) × 1)/(x − 1)² = −3/(x − 1)² < 0.
2. w est décroissante sur ]−∞ ; 1[ et décroissante sur ]1 ; +∞[.
3. Elle n'est pas décroissante sur leur réunion : w(0) = −2 et w(2) = 4, alors que 0 < 2.

:::

::: piege
**Erreur : lire la courbe de f′ comme celle de f.** La courbe bleue descend jusqu'à x = 1, et l'on conclut que f descend jusqu'en 1 puis remonte. Or f descend tant que f′ est négative, donc jusqu'en 3. Le signe de f′ ne dit rien non plus du signe de f.
:::

::: verifie À toi : une dérivée qui s'annule
Quel est le sens de variation de x ↦ (1 − x)³ sur ℝ ?

---

La dérivée vaut −3(1 − x)², négative ou nulle pour tout x : la fonction est décroissante sur ℝ, même si sa dérivée s'annule en 1.
:::

::: retenir
Sur un intervalle : f′ ≥ 0 équivaut à f croissante, f′ ≤ 0 à f décroissante, f′ = 0 à f constante.
:::

## ⛰️ Extremum local

Une route monte puis redescend : au sommet, la pente est nulle.
Mais toute pente nulle est-elle un sommet ou un creux ?

::: definition
Soit f définie sur un intervalle I et a un réel de I. f admet un **maximum local** en a s'il existe un intervalle ouvert J contenant a, inclus dans I, tel que f(x) ≤ f(a) pour tout x de J. Avec f(x) ≥ f(a), c'est un **minimum local**. Les deux s'appellent des **extrema locaux**.
:::

::: propriete
Soit f dérivable sur un intervalle I et a un réel de I.

- (Admis.) Si f admet un extremum local en a, alors f′(a) = 0.
- Si ]a − c ; a + c[ est inclus dans I (avec c > 0) et si f′ s'annule en a **en changeant de signe**, alors f admet un extremum local en a.
:::

::: exemple f(x) = −x³ + 3x + 1

1. f′(x) = −3x² + 3 = 3(1 − x)(1 + x) s'annule en −1 et en 1.
2. f′ est négative avant −1, positive entre −1 et 1 : minimum local f(−1) = −1.
3. f′ redevient négative après 1 : maximum local f(1) = 3.

:::

« Local » compte : f(−3) = 19 dépasse le maximum local 3.

::: figure Deux tangentes horizontales, en 0 et en 3 : la courbe ne fait un creux qu'en 3
<svg viewBox="0 0 340 240">
<title>Courbe de g(x) = x⁴ − 4x³ : deux tangentes horizontales, aux abscisses 0 et 3 ; seul le point d’abscisse 3 est un creux</title>
<line x1="20.0" y1="83.3" x2="320.0" y2="83.3" stroke="#0f172a" stroke-width="1.4"/>
<line x1="105.1" y1="230.0" x2="105.1" y2="10.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="320.0,83.3 312.0,79.3 312.0,87.3" fill="#0f172a"/>
<polygon points="105.1,10.0 101.1,18.0 109.1,18.0" fill="#0f172a"/>
<text x="317.0" y="76.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="116.1" y="19.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="96.1" y="78.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="49.1,36.3 51.1,41.6 53.2,46.5 55.2,51.0 57.2,55.0 59.3,58.7 61.3,62.0 63.3,65.0 65.4,67.7 67.4,70.1 69.4,72.3 71.5,74.1 73.5,75.8 75.5,77.2 77.6,78.4 79.6,79.5 81.6,80.4 83.7,81.1 85.7,81.7 87.7,82.2 89.8,82.5 91.8,82.8 93.8,83.0 95.9,83.2 97.9,83.3 99.9,83.3 102.0,83.3 104.0,83.3 106.0,83.3 108.1,83.3 110.1,83.4 112.1,83.4 114.2,83.5 116.2,83.6 118.2,83.8 120.3,84.0 122.3,84.3 124.3,84.6 126.4,85.1 128.4,85.6 130.4,86.2 132.5,86.9 134.5,87.7 136.5,88.6 138.6,89.6 140.6,90.7 142.6,91.9 144.7,93.2 146.7,94.7 148.8,96.2 150.8,97.9 152.8,99.6 154.9,101.5 156.9,103.5 158.9,105.6 161.0,107.8 163.0,110.2 165.0,112.6 167.1,115.1 169.1,117.8 171.1,120.5 173.2,123.3 175.2,126.2 177.2,129.1 179.3,132.2 181.3,135.3 183.3,138.4 185.4,141.6 187.4,144.9 189.4,148.2 191.5,151.5 193.5,154.8 195.5,158.1 197.6,161.5 199.6,164.8 201.6,168.1 203.7,171.3 205.7,174.5 207.7,177.6 209.8,180.7 211.8,183.6 213.8,186.5 215.9,189.3 217.9,191.9 219.9,194.3 222.0,196.6 224.0,198.7 226.0,200.7 228.1,202.4 230.1,203.8 232.1,205.1 234.2,206.0 236.2,206.7 238.2,207.0 240.3,207.1 242.3,206.7 244.3,206.0 246.4,205.0 248.4,203.5 250.4,201.5 252.5,199.1 254.5,196.2 256.5,192.9 258.6,188.9 260.6,184.5 262.6,179.4 264.7,173.8 266.7,167.5 268.7,160.5 270.8,152.9 272.8,144.6 274.8,135.5 276.9,125.6 278.9,115.0 280.9,103.5 283.0,91.1 285.0,77.9 287.0,63.7 289.1,48.6 291.1,32.5 293.1,15.4" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="69.3" y1="83.3" x2="140.9" y2="83.3" stroke="#b45309" stroke-width="2"/>
<line x1="199.1" y1="207.1" x2="279.7" y2="207.1" stroke="#b45309" stroke-width="2"/>
<circle cx="105.1" cy="83.3" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="239.4" cy="207.1" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="239.4" y1="83.3" x2="239.4" y2="207.1" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="105.1" y1="207.1" x2="199.1" y2="207.1" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="239.4" y1="80.3" x2="239.4" y2="86.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="239.4" y="75.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text>
<line x1="102.1" y1="207.1" x2="108.1" y2="207.1" stroke="#0f172a" stroke-width="1.4"/>
<text x="98.1" y="211.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−27</text>
<text x="311.1" y="23.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C_g</text>
</svg>
:::

::: piege
**Erreur : « f′(a) = 0, donc f admet un extremum en a ».** Pour g(x) = x⁴ − 4x³, g′(x) = 4x²(x − 3) s'annule en 0 et en 3. En 0, g′ reste négative des deux côtés : pas d'extremum. En 3 elle change de signe : minimum g(3) = −27.
:::

::: verifie À toi : la pointe
La fonction x ↦ |x − 2| admet un minimum en 2. Sa dérivée s'annule-t-elle en 2 ?

---

Non : elle n'est pas dérivable en 2 (pente −1 à gauche, 1 à droite). Le théorème « extremum ⟹ f′(a) = 0 » demande que f soit dérivable ; il ne s'applique pas ici.
:::

::: retenir
Extremum local d'une fonction dérivable sur un intervalle ouvert : f′ s'y annule ; l'annulation avec changement de signe suffit.
:::

## 🗺️ Tableau de variation et équation f(x) = m

Combien l'équation 2x³ − 3x² − 12x + 5 = 0 a-t-elle de solutions ?
Aucune formule connue de toi ne les donne.

::: definition
Le **tableau de variation** rassemble les bornes et les valeurs de x où f′ s'annule, le signe de f′, les variations de f, ses extrema et ses limites aux bornes.
:::

::: exemple Construire le tableau de f(x) = 2x³ − 3x² − 12x + 5

1. f′(x) = 6x² − 6x − 12 = 6(x + 1)(x − 2) : positive, puis négative, puis positive.
2. f(−1) = 12 et f(2) = −15.
3. En ±∞, f se comporte comme 2x³ : la limite est −∞ en −∞ et +∞ en +∞.

:::

::: figure Le tableau de f : une montée, une descente, une montée
<svg viewBox="0 0 340 150">
<title>Tableau de variation de f(x) = 2x³ − 3x² − 12x + 5 : f monte de −∞ à 12, descend jusqu’à −15, puis monte vers +∞</title>
<line x1="6.0" y1="6.0" x2="334.0" y2="6.0" stroke="#0f172a" stroke-width="1.2"/>
<line x1="6.0" y1="34.0" x2="334.0" y2="34.0" stroke="#0f172a" stroke-width="1.2"/>
<line x1="6.0" y1="62.0" x2="334.0" y2="62.0" stroke="#0f172a" stroke-width="1.2"/>
<line x1="6.0" y1="144.0" x2="334.0" y2="144.0" stroke="#0f172a" stroke-width="1.2"/>
<line x1="6.0" y1="6.0" x2="6.0" y2="144.0" stroke="#0f172a" stroke-width="1.2"/>
<line x1="334.0" y1="6.0" x2="334.0" y2="144.0" stroke="#0f172a" stroke-width="1.2"/>
<line x1="52.0" y1="6.0" x2="52.0" y2="144.0" stroke="#0f172a" stroke-width="1.2"/>
<text x="29.0" y="25.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="74.0" y="25.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−∞</text>
<text x="152.7" y="25.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text>
<text x="231.3" y="25.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<text x="310.0" y="25.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+∞</text>
<text x="29.0" y="53.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f′(x)</text>
<text x="113.3" y="53.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text>
<text x="192.0" y="53.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text>
<text x="270.7" y="53.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text>
<text x="152.7" y="53.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<text x="231.3" y="53.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<text x="29.0" y="107.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text>
<text x="74.0" y="137.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−∞</text>
<text x="152.7" y="80.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text>
<text x="231.3" y="137.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−15</text>
<text x="310.0" y="80.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+∞</text>
<line x1="91.0" y1="132.0" x2="135.7" y2="75.0" stroke="#0f6e56" stroke-width="1.8"/>
<polygon points="135.7,75.0 133.3,83.7 127.8,79.4" fill="#0f6e56"/>
<line x1="169.7" y1="75.0" x2="214.3" y2="132.0" stroke="#0f6e56" stroke-width="1.8"/>
<polygon points="214.3,132.0 206.5,127.6 212.0,123.3" fill="#0f6e56"/>
<line x1="248.3" y1="132.0" x2="293.0" y2="75.0" stroke="#0f6e56" stroke-width="1.8"/>
<polygon points="293.0,75.0 290.6,83.7 285.1,79.4" fill="#0f6e56"/>
</svg>
:::

::: propriete
Sur un intervalle où f est croissante sans être constante sur aucun intervalle qu'il contient (ou décroissante de même), deux réels différents ont des images différentes : f(x) = m y a **au plus une** solution. La continuité donne « au moins une » quand m est entre les valeurs prises. Les trois branches de ce tableau sont dans ce cas : f′ ne s'annule qu'en −1 et en 2, elle n'est donc nulle sur aucun intervalle [c ; d] avec c < d.
:::

::: figure La droite horizontale y = −5 coupe la courbe une fois sur chaque branche
<svg viewBox="0 0 340 240">
<title>La droite d’équation y = −5, comprise entre les hauteurs −15 et 12, coupe la courbe de f en trois points</title>
<line x1="20.0" y1="115.2" x2="320.0" y2="115.2" stroke="#0f172a" stroke-width="1.4"/>
<line x1="148.6" y1="230.0" x2="148.6" y2="10.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="320.0,115.2 312.0,111.2 312.0,119.2" fill="#0f172a"/>
<polygon points="148.6,10.0 144.6,18.0 152.6,18.0" fill="#0f172a"/>
<text x="317.0" y="108.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="159.6" y="19.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text>
<text x="139.6" y="129.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="45.7,168.4 47.9,159.8 50.0,151.6 52.1,143.8 54.3,136.3 56.4,129.3 58.6,122.6 60.7,116.4 62.9,110.4 65.0,104.9 67.1,99.7 69.3,94.8 71.4,90.3 73.6,86.1 75.7,82.2 77.9,78.6 80.0,75.4 82.1,72.4 84.3,69.8 86.4,67.4 88.6,65.3 90.7,63.5 92.9,62.0 95.0,60.7 97.1,59.6 99.3,58.8 101.4,58.3 103.6,57.9 105.7,57.8 107.9,57.9 110.0,58.2 112.1,58.8 114.3,59.5 116.4,60.4 118.6,61.4 120.7,62.7 122.9,64.1 125.0,65.7 127.1,67.4 129.3,69.3 131.4,71.3 133.6,73.4 135.7,75.6 137.9,78.0 140.0,80.5 142.1,83.1 144.3,85.7 146.4,88.5 148.6,91.3 150.7,94.2 152.9,97.2 155.0,100.2 157.1,103.3 159.3,106.4 161.4,109.6 163.6,112.7 165.7,115.9 167.9,119.2 170.0,122.4 172.1,125.6 174.3,128.8 176.4,132.0 178.6,135.2 180.7,138.4 182.9,141.5 185.0,144.6 187.1,147.6 189.3,150.6 191.4,153.5 193.6,156.3 195.7,159.1 197.9,161.7 200.0,164.3 202.1,166.8 204.3,169.1 206.4,171.4 208.6,173.5 210.7,175.5 212.9,177.4 215.0,179.1 217.1,180.7 219.3,182.1 221.4,183.3 223.6,184.4 225.7,185.3 227.9,186.0 230.0,186.5 232.1,186.9 234.3,187.0 236.4,186.8 238.6,186.5 240.7,186.0 242.9,185.2 245.0,184.1 247.1,182.8 249.3,181.3 251.4,179.5 253.6,177.4 255.7,175.0 257.9,172.3 260.0,169.4 262.1,166.1 264.3,162.6 266.4,158.7 268.6,154.5 270.7,150.0 272.9,145.1 275.0,139.9 277.1,134.3 279.3,128.4 281.4,122.1 283.6,115.5 285.7,108.4 287.9,101.0 290.0,93.2 292.1,85.0 294.3,76.3 296.4,67.3 298.6,57.8 300.7,47.9 302.9,37.6" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="24.3" y1="139.1" x2="315.7" y2="139.1" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/>
<text x="315.7" y="154.1" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = −5</text>
<circle cx="53.5" cy="139.1" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="2"/>
<circle cx="181.2" cy="139.1" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="2"/>
<circle cx="275.3" cy="139.1" r="3.8" fill="#b45309" stroke="#b45309" stroke-width="2"/>
<circle cx="105.7" cy="57.8" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<circle cx="234.3" cy="187.0" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="145.6" y1="57.8" x2="151.6" y2="57.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="156.6" y="61.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text>
<line x1="145.6" y1="187.0" x2="151.6" y2="187.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="141.6" y="191.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−15</text>
<line x1="148.6" y1="57.8" x2="105.7" y2="57.8" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="148.6" y1="187.0" x2="234.3" y2="187.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
</svg>
:::

::: exemple Discuter suivant le réel m, puis encadrer

1. Si m < −15 ou m > 12, une seule branche atteint m : une solution.
2. Si m = −15 ou m = 12 : deux solutions. Si −15 < m < 12 : trois solutions.
3. Pour m = 0, trois solutions. Celle de [−1 ; 2] est entre 0,3 et 0,4, car f(0,3) = 1,184 et f(0,4) = −0,152.

:::

::: piege
**Erreur : compter une solution par flèche.** Pour m = 20, les trois flèches font penser à trois solutions. Or la première monte jusqu'à 12, la deuxième descend de 12 à −15 : seule la troisième atteint 20. Compare m aux valeurs au bout de chaque flèche.
:::

::: verifie À toi : au sommet
Combien l'équation f(x) = 12 a-t-elle de solutions ?

---

12 est atteint en −1 (bout des deux premières flèches, une seule solution) et une fois sur la troisième, qui monte de −15 à +∞ : deux solutions.
:::

::: retenir
Pour f(x) = m : sur chaque flèche, regarder si m est entre les deux valeurs du bout. Une valeur commune à deux flèches ne compte qu'une fois.
:::

## ⚖️ Démontrer une inégalité

La concentration d'un médicament, t heures après la prise, est C(t) = 4t/(t² + 4), en mg/L.
Peut-elle dépasser 1 mg/L ?

::: propriete
Méthode : pour montrer u(x) ≥ v(x) sur un intervalle I, étudier la différence d = u − v, dresser ses variations et vérifier que son minimum est positif ou nul. Pour u(x) ≤ M, chercher le maximum de u.
:::

::: exemple La concentration

1. C′(t) = (4(t² + 4) − 8t²)/(t² + 4)² = 4(2 − t)(2 + t)/(t² + 4)².
2. Sur [0 ; +∞[, C′ a le signe de 2 − t : C croît sur [0 ; 2], puis décroît.
3. Le maximum est C(2) = 1 : donc C(t) ≤ 1 pour tout t ≥ 0.

:::

::: figure La courbe touche la droite y = 1 à t = 2 et ne la dépasse pas
<svg viewBox="0 0 340 180">
<title>Courbe de C(t) = 4t/(t² + 4) : elle touche la droite y = 1 au point d’abscisse 2 et reste en dessous partout ailleurs</title>
<line x1="20.0" y1="148.9" x2="326.0" y2="148.9" stroke="#0f172a" stroke-width="1.4"/>
<line x1="41.5" y1="170.0" x2="41.5" y2="10.0" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="326.0,148.9 318.0,144.9 318.0,152.9" fill="#0f172a"/>
<polygon points="41.5,10.0 37.5,18.0 45.5,18.0" fill="#0f172a"/>
<text x="323.0" y="141.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text>
<text x="52.5" y="19.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text>
<text x="32.5" y="162.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text>
<polyline points="41.5,148.9 43.7,141.0 45.9,133.1 48.2,125.3 50.4,117.8 52.7,110.7 54.9,103.8 57.1,97.4 59.4,91.4 61.6,85.9 63.8,80.9 66.1,76.3 68.3,72.3 70.6,68.7 72.8,65.5 75.0,62.8 77.3,60.5 79.5,58.5 81.7,56.9 84.0,55.7 86.2,54.7 88.4,54.0 90.7,53.5 92.9,53.2 95.2,53.1 97.4,53.2 99.6,53.4 101.9,53.8 104.1,54.2 106.3,54.8 108.6,55.5 110.8,56.2 113.1,56.9 115.3,57.8 117.5,58.6 119.8,59.6 122.0,60.5 124.2,61.4 126.5,62.4 128.7,63.4 130.9,64.4 133.2,65.4 135.4,66.4 137.7,67.4 139.9,68.4 142.1,69.4 144.4,70.3 146.6,71.3 148.8,72.3 151.1,73.2 153.3,74.2 155.6,75.1 157.8,76.0 160.0,76.9 162.3,77.8 164.5,78.7 166.7,79.5 169.0,80.4 171.2,81.2 173.4,82.0 175.7,82.8 177.9,83.6 180.2,84.4 182.4,85.2 184.6,85.9 186.9,86.7 189.1,87.4 191.3,88.1 193.6,88.8 195.8,89.5 198.1,90.1 200.3,90.8 202.5,91.4 204.8,92.1 207.0,92.7 209.2,93.3 211.5,93.9 213.7,94.5 215.9,95.1 218.2,95.6 220.4,96.2 222.7,96.7 224.9,97.3 227.1,97.8 229.4,98.3 231.6,98.8 233.8,99.3 236.1,99.8 238.3,100.3 240.6,100.8 242.8,101.2 245.0,101.7 247.3,102.1 249.5,102.6 251.7,103.0 254.0,103.4 256.2,103.8 258.4,104.2 260.7,104.7 262.9,105.0 265.2,105.4 267.4,105.8 269.6,106.2 271.9,106.6 274.1,106.9 276.3,107.3 278.6,107.7 280.8,108.0 283.1,108.3 285.3,108.7 287.5,109.0 289.8,109.3 292.0,109.7 294.2,110.0 296.5,110.3 298.7,110.6 300.9,110.9 303.2,111.2 305.4,111.5 307.7,111.8 309.9,112.1" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
<line x1="41.5" y1="53.1" x2="315.3" y2="53.1" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/>
<circle cx="95.2" cy="53.1" r="3.8" fill="#0f172a" stroke="#0f172a" stroke-width="2"/>
<line x1="95.2" y1="148.9" x2="95.2" y2="53.1" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="95.2" y1="145.9" x2="95.2" y2="151.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="95.2" y="164.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text>
<line x1="256.2" y1="145.9" x2="256.2" y2="151.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="256.2" y="164.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text>
<line x1="38.5" y1="53.1" x2="44.5" y2="53.1" stroke="#0f172a" stroke-width="1.4"/>
<text x="34.5" y="57.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text>
<text x="315.3" y="45.1" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 1</text>
<text x="202.5" y="81.4" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">courbe de C</text>
</svg>
:::

::: exemple Montrer que x³ + 5 ≥ 3x² + 1 pour x ≥ 0

1. d(x) = x³ − 3x² + 4 et d′(x) = 3x(x − 2).
2. d décroît sur [0 ; 2] et croît sur [2 ; +∞[ : son minimum est d(2) = 0.
3. Donc d(x) ≥ 0, c'est-à-dire x³ + 5 ≥ 3x² + 1.

:::

::: piege
**Erreur : juger d'après les bornes.** Sur [0 ; 3], on lit d(0) = 4 et d(3) = 4, et l'on conclut d(x) ≥ 4. Or d(2) = 0 : entre les bornes, la fonction est descendue. Seules les variations donnent le minimum.
:::

::: verifie À toi : une parabole
Montrer que x² − 2x + 3 ≥ 2 pour tout réel x.

---

d(x) = x² − 2x + 1 a pour dérivée 2x − 2 : d décroît puis croît, son minimum est d(1) = 0. Donc d(x) ≥ 0.
:::

::: retenir
Une inégalité se ramène au signe d'une différence, donné par son minimum (ou son maximum).
:::

## 📦 Problèmes d'optimisation

On découpe un carré de côté x aux quatre coins d'une feuille carrée de 12 cm, puis on relève les bords. Pour quel x la boîte a-t-elle le plus grand volume ?

::: figure Le fond de la boîte a pour côté 12 − 2x et sa hauteur est x
<svg viewBox="0 0 340 240">
<title>Feuille carrée de 12 cm de côté dont on découpe quatre carrés de côté x aux coins ; le fond de la boîte est un carré de côté 12 − 2x</title>
<rect x="70" y="18" width="200" height="200" fill="#e8f3ef" stroke="#0f172a" stroke-width="1.6"/>
<rect x="70.0" y="18.0" width="33.3" height="33.3" fill="#ffffff" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="236.7" y="18.0" width="33.3" height="33.3" fill="#ffffff" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="70.0" y="184.7" width="33.3" height="33.3" fill="#ffffff" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="236.7" y="184.7" width="33.3" height="33.3" fill="#ffffff" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3"/>
<rect x="103.3" y="51.3" width="133.3" height="133.3" fill="none" stroke="#0f6e56" stroke-width="2.2"/>
<text x="86.7" y="15.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="170.0" y="122.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fond</text>
<text x="170.0" y="69.3" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12 − 2x</text>
<text x="56.0" y="38.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text>
<text x="170.0" y="236.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12 cm</text>
</svg>
:::

::: propriete
Méthode : choisir la variable et dire dans quel intervalle elle vit ; exprimer la grandeur en fonction d'elle ; dériver et dresser le tableau ; répondre à la question posée, avec l'unité.
:::

::: exemple La boîte

1. Il faut 0 < x < 6, pour que le côté 12 − 2x reste positif.
2. V(x) = x(12 − 2x)² = 4x³ − 48x² + 144x.
3. V′(x) = 12x² − 96x + 144 = 12(x − 2)(x − 6) : positive avant 2, négative après.
4. Le volume est maximal pour x = 2 cm et vaut V(2) = 128 cm³.

:::

::: exemple La balle du début

1. Sur [0 ; 6], h(t) = 30t − 5t² a pour dérivée 30 − 10t.
2. h′ change de signe en 3 : la hauteur maximale est h(3) = 45 m.

:::

::: piege
**Erreur : répondre par la variable au lieu de la grandeur.** À la question « quel est le volume maximal ? », répondre « 2 » est tentant, car c'est la racine de V′. Or 2 cm est le côté découpé ; le volume est 128 cm³. Écarte aussi les racines hors de l'intervalle : ici x = 6 donne une boîte vide.
:::

::: verifie À toi : deux nombres
Deux nombres ont pour somme 14. Quelle est la plus grande valeur de leur produit ?

---

Avec x et 14 − x, p(x) = x(14 − x) et p′(x) = 14 − 2x : p croît puis décroît, maximum en 7. La plus grande valeur est p(7) = 49.
:::

::: retenir
Variable, intervalle, fonction, dérivée, tableau, puis une réponse à la question posée.
:::

> 🏆 Tu sais maintenant faire parler une courbe sans la tracer : au chapitre suivant, tu la dessineras.
