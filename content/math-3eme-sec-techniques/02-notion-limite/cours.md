# ⚔️ Notion de limite — jusqu'où va f(x) ?

> 💡 «Quand tu ne peux pas aller jusqu'au bout, regarde de quoi tu t'approches : c'est tout l'art des limites.»

Que devient f(x) lorsque x devient très grand, ou s'approche d'un nombre x₀ ? Ce chapitre répond de façon intuitive : avec des tableaux de valeurs, des courbes, puis des règles de calcul que l'on admet.

## 🚀 Limite infinie à l'infini

Une plaque carrée d'aire x cm² a pour côté √x cm. On agrandit l'aire sans fin.
Le côté restera-t-il toujours sous un plafond, par exemple 100 cm ?

::: definition
Lorsque f(x) finit par dépasser tout nombre positif fixé à l'avance, pourvu que x soit assez grand, on dit que f(x) **tend vers +∞** lorsque x tend vers +∞.
On écrit : lim x→+∞ f(x) = +∞.
:::

::: figure La courbe de x ↦ √x finit par passer au-dessus de chaque plafond : au-dessus de 2 après x = 4, de 3 après x = 9, de 4 après x = 16
<svg viewBox="0 0 340 215"><path d="M40.0 190.0 L334.0 190.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M334.0 190.0 l-7 -4 l0 8 z" fill="#0f172a"/><path d="M40.0 196.6 L40.0 15.1" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M40.0 15.1 l-4 7 l8 0 z" fill="#0f172a"/><text x="331.0" y="181.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="52.0" y="23.1" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M40.0 124.0 L320.0 124.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M96.0 124.0 L96.0 190.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="31.0" y="128.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="96.0" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><circle cx="96.0" cy="124.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M40.0 91.0 L320.0 91.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M166.0 91.0 L166.0 190.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="31.0" y="95.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="166.0" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">9</text><circle cx="166.0" cy="91.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M40.0 58.0 L320.0 58.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M264.0 58.0 L264.0 190.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="31.0" y="62.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="264.0" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">16</text><circle cx="264.0" cy="58.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M40.0 190.0 L40.0 189.7 L40.0 189.3 L40.0 189.0 L40.0 188.7 L40.0 188.3 L40.1 188.0 L40.1 187.7 L40.1 187.4 L40.1 187.0 L40.1 186.7 L40.2 186.4 L40.2 186.0 L40.2 185.7 L40.3 185.4 L40.3 185.1 L40.4 184.7 L40.4 184.4 L40.5 184.1 L40.5 183.7 L40.6 183.4 L40.6 183.1 L40.7 182.7 L40.7 182.4 L40.8 182.1 L40.9 181.8 L40.9 181.4 L41.0 181.1 L41.1 180.8 L41.2 180.4 L41.3 180.1 L41.3 179.8 L41.4 179.4 L41.5 179.1 L41.6 178.8 L41.7 178.4 L41.8 178.1 L41.9 177.8 L42.0 177.5 L42.1 177.1 L42.2 176.8 L42.4 176.5 L42.5 176.1 L42.6 175.8 L42.7 175.5 L42.8 175.2 L43.0 174.8 L43.1 174.5 L43.2 174.2 L43.4 173.8 L43.5 173.5 L43.6 173.2 L43.8 172.8 L43.9 172.5 L44.1 172.2 L44.2 171.8 L44.4 171.5 L44.5 171.2 L44.7 170.9 L44.9 170.5 L45.0 170.2 L45.2 169.9 L45.4 169.5 L45.6 169.2 L45.7 168.9 L45.9 168.6 L46.1 168.2 L46.3 167.9 L46.5 167.6 L46.7 167.2 L46.9 166.9 L47.1 166.6 L47.3 166.2 L47.5 165.9 L47.7 165.6 L47.9 165.2 L48.1 164.9 L48.3 164.6 L48.5 164.3 L48.7 163.9 L49.0 163.6 L49.2 163.3 L49.4 162.9 L49.6 162.6 L49.9 162.3 L50.1 161.9 L50.4 161.6 L50.6 161.3 L50.8 161.0 L51.1 160.6 L51.3 160.3 L51.6 160.0 L51.8 159.6 L52.1 159.3 L52.4 159.0 L52.6 158.7 L52.9 158.3 L53.2 158.0 L53.4 157.7 L53.7 157.3 L54.0 157.0 L54.3 156.7 L54.6 156.3 L54.9 156.0 L55.1 155.7 L55.4 155.3 L55.7 155.0 L56.0 154.7 L56.3 154.4 L56.6 154.0 L56.9 153.7 L57.2 153.4 L57.6 153.0 L57.9 152.7 L58.2 152.4 L58.5 152.1 L58.8 151.7 L59.2 151.4 L59.5 151.1 L59.8 150.7 L60.2 150.4 L60.5 150.1 L60.8 149.7 L61.2 149.4 L61.5 149.1 L61.9 148.8 L62.2 148.4 L62.6 148.1 L62.9 147.8 L63.3 147.4 L63.7 147.1 L64.0 146.8 L64.4 146.4 L64.8 146.1 L65.1 145.8 L65.5 145.4 L65.9 145.1 L66.3 144.8 L66.7 144.5 L67.0 144.1 L67.4 143.8 L67.8 143.5 L68.2 143.1 L68.6 142.8 L69.0 142.5 L69.4 142.2 L69.8 141.8 L70.3 141.5 L70.7 141.2 L71.1 140.8 L71.5 140.5 L71.9 140.2 L72.3 139.8 L72.8 139.5 L73.2 139.2 L73.6 138.8 L74.1 138.5 L74.5 138.2 L74.9 137.9 L75.4 137.5 L75.8 137.2 L76.3 136.9 L76.7 136.5 L77.2 136.2 L77.7 135.9 L78.1 135.6 L78.6 135.2 L79.0 134.9 L79.5 134.6 L80.0 134.2 L80.5 133.9 L80.9 133.6 L81.4 133.2 L81.9 132.9 L82.4 132.6 L82.9 132.2 L83.4 131.9 L83.9 131.6 L84.4 131.3 L84.9 130.9 L85.4 130.6 L85.9 130.3 L86.4 129.9 L86.9 129.6 L87.4 129.3 L87.9 128.9 L88.4 128.6 L89.0 128.3 L89.5 128.0 L90.0 127.6 L90.5 127.3 L91.1 127.0 L91.6 126.6 L92.1 126.3 L92.7 126.0 L93.2 125.7 L93.8 125.3 L94.3 125.0 L94.9 124.7 L95.4 124.3 L96.0 124.0 L96.6 123.7 L97.1 123.3 L97.7 123.0 L98.3 122.7 L98.8 122.4 L99.4 122.0 L100.0 121.7 L100.6 121.4 L101.2 121.0 L101.7 120.7 L102.3 120.4 L102.9 120.0 L103.5 119.7 L104.1 119.4 L104.7 119.0 L105.3 118.7 L105.9 118.4 L106.5 118.1 L107.1 117.7 L107.8 117.4 L108.4 117.1 L109.0 116.7 L109.6 116.4 L110.2 116.1 L110.9 115.8 L111.5 115.4 L112.1 115.1 L112.8 114.8 L113.4 114.4 L114.1 114.1 L114.7 113.8 L115.4 113.4 L116.0 113.1 L116.7 112.8 L117.3 112.5 L118.0 112.1 L118.6 111.8 L119.3 111.5 L120.0 111.1 L120.6 110.8 L121.3 110.5 L122.0 110.1 L122.7 109.8 L123.4 109.5 L124.0 109.1 L124.7 108.8 L125.4 108.5 L126.1 108.2 L126.8 107.8 L127.5 107.5 L128.2 107.2 L128.9 106.8 L129.6 106.5 L130.3 106.2 L131.0 105.9 L131.8 105.5 L132.5 105.2 L133.2 104.9 L133.9 104.5 L134.6 104.2 L135.4 103.9 L136.1 103.5 L136.8 103.2 L137.6 102.9 L138.3 102.5 L139.1 102.2 L139.8 101.9 L140.6 101.6 L141.3 101.2 L142.1 100.9 L142.8 100.6 L143.6 100.2 L144.3 99.9 L145.1 99.6 L145.9 99.2 L146.6 98.9 L147.4 98.6 L148.2 98.3 L149.0 97.9 L149.8 97.6 L150.5 97.3 L151.3 96.9 L152.1 96.6 L152.9 96.3 L153.7 96.0 L154.5 95.6 L155.3 95.3 L156.1 95.0 L156.9 94.6 L157.7 94.3 L158.6 94.0 L159.4 93.6 L160.2 93.3 L161.0 93.0 L161.8 92.6 L162.7 92.3 L163.5 92.0 L164.3 91.7 L165.2 91.3 L166.0 91.0 L166.8 90.7 L167.7 90.3 L168.5 90.0 L169.4 89.7 L170.2 89.4 L171.1 89.0 L171.9 88.7 L172.8 88.4 L173.7 88.0 L174.5 87.7 L175.4 87.4 L176.3 87.0 L177.2 86.7 L178.0 86.4 L178.9 86.0 L179.8 85.7 L180.7 85.4 L181.6 85.1 L182.5 84.7 L183.4 84.4 L184.3 84.1 L185.2 83.7 L186.1 83.4 L187.0 83.1 L187.9 82.8 L188.8 82.4 L189.7 82.1 L190.6 81.8 L191.5 81.4 L192.5 81.1 L193.4 80.8 L194.3 80.4 L195.2 80.1 L196.2 79.8 L197.1 79.5 L198.1 79.1 L199.0 78.8 L199.9 78.5 L200.9 78.1 L201.8 77.8 L202.8 77.5 L203.7 77.1 L204.7 76.8 L205.7 76.5 L206.6 76.1 L207.6 75.8 L208.6 75.5 L209.5 75.2 L210.5 74.8 L211.5 74.5 L212.5 74.2 L213.5 73.8 L214.5 73.5 L215.4 73.2 L216.4 72.9 L217.4 72.5 L218.4 72.2 L219.4 71.9 L220.4 71.5 L221.4 71.2 L222.4 70.9 L223.5 70.5 L224.5 70.2 L225.5 69.9 L226.5 69.5 L227.5 69.2 L228.6 68.9 L229.6 68.6 L230.6 68.2 L231.7 67.9 L232.7 67.6 L233.7 67.2 L234.8 66.9 L235.8 66.6 L236.9 66.2 L237.9 65.9 L239.0 65.6 L240.0 65.3 L241.1 64.9 L242.2 64.6 L243.2 64.3 L244.3 63.9 L245.4 63.6 L246.4 63.3 L247.5 63.0 L248.6 62.6 L249.7 62.3 L250.8 62.0 L251.8 61.6 L252.9 61.3 L254.0 61.0 L255.1 60.6 L256.2 60.3 L257.3 60.0 L258.4 59.7 L259.5 59.3 L260.7 59.0 L261.8 58.7 L262.9 58.3 L264.0 58.0 L265.1 57.7 L266.2 57.3 L267.4 57.0 L268.5 56.7 L269.6 56.3 L270.8 56.0 L271.9 55.7 L273.0 55.4 L274.2 55.0 L275.3 54.7 L276.5 54.4 L277.6 54.0 L278.8 53.7 L280.0 53.4 L281.1 53.0 L282.3 52.7 L283.4 52.4 L284.6 52.1 L285.8 51.7 L287.0 51.4 L288.1 51.1 L289.3 50.7 L290.5 50.4 L291.7 50.1 L292.9 49.8 L294.1 49.4 L295.3 49.1 L296.5 48.8 L297.7 48.4 L298.9 48.1 L300.1 47.8 L301.3 47.4 L302.5 47.1 L303.7 46.8 L304.9 46.5 L306.1 46.1 L307.4 45.8 L308.6 45.5 L309.8 45.1 L311.0 44.8 L312.3 44.5 L313.5 44.1 L314.7 43.8 L316.0 43.5 L317.2 43.2 L318.5 42.8 L319.7 42.5" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="320.0" y="32.4" text-anchor="end" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = √x</text></svg>
:::

Chaque droite en pointillé est un « nombre fixé à l'avance » ; l'abscisse marquée dit à partir de quand il est dépassé.

::: exemple Le côté de la plaque
1. On veut √x > 100 : on choisit un plafond à dépasser.
2. √x > 100 équivaut à x > 10 000, car deux nombres positifs sont rangés comme leurs carrés.
3. On peut recommencer avec n'importe quel plafond A > 0 : √x > A dès que x > A². Donc lim x→+∞ √x = +∞.

De même, x² > 1 000 000 dès que x > 1 000 : lim x→+∞ x² = +∞.
:::

::: piege Croire que x³ tend vers +∞ « puisqu'on va à l'infini »
On écrit lim x→−∞ x³ = +∞. Cela tente parce qu'on voit le symbole ∞. Mais (−10)³ = −1 000 : pour x négatif, x³ reste négatif, et la limite est −∞.
:::

::: propriete
Pour tout entier n ≥ 1 : lim x→+∞ xⁿ = +∞, et lim x→+∞ √x = +∞.
En −∞ : lim x→−∞ xⁿ = +∞ si n est pair, et −∞ si n est impair.
Dire que lim f(x) = −∞ signifie que lim (−f(x)) = +∞. Ainsi lim x→+∞ (−x²) = −∞.
:::

::: verifie
Que vaut lim x→−∞ (−x⁴) ?

---

L'exposant 4 est pair : x⁴ tend vers +∞ en −∞. Son opposé −x⁴ tend donc vers −∞.
:::

::: retenir
En +∞, les puissances xⁿ et √x tendent vers +∞ ; en −∞, c'est la parité de n qui donne le signe de la limite de xⁿ.
:::

## 🎯 Limite finie à l'infini

Deux résistances sont en parallèle : R₁ = 6 Ω est fixe, l'autre vaut x Ω. La résistance équivalente est R(x) = 6x/(x + 6).
On augmente x sans fin : R(x) grandit-elle aussi sans fin ?

::: definition
Lorsque |f(x) − ℓ| devient plus petit que tout réel strictement positif fixé à l'avance, pourvu que x soit assez grand, on écrit lim x→+∞ f(x) = ℓ.
En −∞, la définition est la même avec x négatif et assez grand en valeur absolue.
:::

::: figure La courbe de R monte mais reste sous la droite d'équation y = 6, dont elle s'approche de plus en plus
<svg viewBox="0 0 340 210"><path d="M40.0 185.0 L329.8 185.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M329.8 185.0 l-7 -4 l0 8 z" fill="#0f172a"/><path d="M40.0 192.2 L40.0 9.8" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M40.0 9.8 l-4 7 l8 0 z" fill="#0f172a"/><text x="326.8" y="176.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="52.0" y="17.8" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M40.0 41.0 L316.0 41.0" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="6 4"/><text x="31.0" y="45.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="104.4" y="33.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y = 6</text><path d="M67.6 113.0 L67.6 185.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M67.6 113.0 L40.0 113.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="67.6" y="201.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="31.0" y="117.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><circle cx="67.6" cy="113.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M178.0 65.0 L178.0 185.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M178.0 65.0 L40.0 65.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="178.0" y="201.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="31.0" y="69.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><circle cx="178.0" cy="65.0" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M40.0 185.0 L41.1 179.2 L42.3 173.9 L43.5 169.0 L44.6 164.4 L45.8 160.2 L46.9 156.2 L48.0 152.5 L49.2 149.0 L50.4 145.7 L51.5 142.6 L52.6 139.7 L53.8 137.0 L55.0 134.4 L56.1 131.9 L57.2 129.6 L58.4 127.4 L59.5 125.3 L60.7 123.3 L61.8 121.4 L63.0 119.5 L64.2 117.8 L65.3 116.1 L66.5 114.5 L67.6 113.0 L68.8 111.5 L69.9 110.1 L71.0 108.8 L72.2 107.5 L73.3 106.2 L74.5 105.0 L75.7 103.8 L76.8 102.7 L77.9 101.6 L79.1 100.6 L80.2 99.6 L81.4 98.6 L82.5 97.7 L83.7 96.7 L84.8 95.9 L86.0 95.0 L87.2 94.2 L88.3 93.4 L89.4 92.6 L90.6 91.8 L91.8 91.1 L92.9 90.4 L94.0 89.7 L95.2 89.0 L96.3 88.3 L97.5 87.7 L98.7 87.1 L99.8 86.5 L100.9 85.9 L102.1 85.3 L103.2 84.7 L104.4 84.2 L105.5 83.7 L106.7 83.1 L107.8 82.6 L109.0 82.1 L110.1 81.7 L111.3 81.2 L112.4 80.7 L113.6 80.3 L114.8 79.8 L115.9 79.4 L117.0 79.0 L118.2 78.6 L119.3 78.2 L120.5 77.8 L121.6 77.4 L122.8 77.0 L123.9 76.6 L125.1 76.3 L126.2 75.9 L127.4 75.6 L128.6 75.2 L129.7 74.9 L130.8 74.6 L132.0 74.2 L133.1 73.9 L134.3 73.6 L135.4 73.3 L136.6 73.0 L137.8 72.7 L138.9 72.4 L140.1 72.1 L141.2 71.9 L142.3 71.6 L143.5 71.3 L144.6 71.1 L145.8 70.8 L146.9 70.5 L148.1 70.3 L149.2 70.0 L150.4 69.8 L151.6 69.6 L152.7 69.3 L153.8 69.1 L155.0 68.9 L156.1 68.6 L157.3 68.4 L158.4 68.2 L159.6 68.0 L160.8 67.8 L161.9 67.6 L163.1 67.4 L164.2 67.2 L165.3 67.0 L166.5 66.8 L167.6 66.6 L168.8 66.4 L169.9 66.2 L171.1 66.0 L172.2 65.9 L173.4 65.7 L174.5 65.5 L175.7 65.3 L176.8 65.2 L178.0 65.0 L179.1 64.8 L180.3 64.7 L181.4 64.5 L182.6 64.4 L183.8 64.2 L184.9 64.0 L186.0 63.9 L187.2 63.7 L188.3 63.6 L189.5 63.4 L190.6 63.3 L191.8 63.2 L192.9 63.0 L194.1 62.9 L195.2 62.7 L196.4 62.6 L197.5 62.5 L198.7 62.3 L199.8 62.2 L201.0 62.1 L202.1 61.9 L203.3 61.8 L204.4 61.7 L205.6 61.6 L206.8 61.4 L207.9 61.3 L209.0 61.2 L210.2 61.1 L211.3 61.0 L212.5 60.9 L213.6 60.7 L214.8 60.6 L215.9 60.5 L217.1 60.4 L218.2 60.3 L219.4 60.2 L220.5 60.1 L221.7 60.0 L222.8 59.9 L224.0 59.8 L225.1 59.7 L226.3 59.6 L227.4 59.5 L228.6 59.4 L229.7 59.3 L230.9 59.2 L232.0 59.1 L233.2 59.0 L234.3 58.9 L235.5 58.8 L236.6 58.7 L237.8 58.6 L238.9 58.5 L240.1 58.5 L241.2 58.4 L242.4 58.3 L243.5 58.2 L244.7 58.1 L245.8 58.0 L247.0 57.9 L248.1 57.9 L249.3 57.8 L250.4 57.7 L251.6 57.6 L252.7 57.5 L253.9 57.5 L255.0 57.4 L256.2 57.3 L257.4 57.2 L258.5 57.1 L259.6 57.1 L260.8 57.0 L261.9 56.9 L263.1 56.9 L264.2 56.8 L265.4 56.7 L266.5 56.6 L267.7 56.6 L268.9 56.5 L270.0 56.4 L271.1 56.4 L272.3 56.3 L273.4 56.2 L274.6 56.2 L275.8 56.1 L276.9 56.0 L278.0 56.0 L279.2 55.9 L280.4 55.8 L281.5 55.8 L282.6 55.7 L283.8 55.6 L284.9 55.6 L286.1 55.5 L287.2 55.5 L288.4 55.4 L289.5 55.3 L290.7 55.3 L291.9 55.2 L293.0 55.2 L294.1 55.1 L295.3 55.0 L296.4 55.0 L297.6 54.9 L298.8 54.9 L299.9 54.8 L301.0 54.8 L302.2 54.7 L303.3 54.7 L304.5 54.6 L305.6 54.6 L306.8 54.5 L307.9 54.4 L309.1 54.4 L310.2 54.3 L311.4 54.3 L312.5 54.2 L313.7 54.2 L314.8 54.1 L316.0 54.1" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><text x="260.8" y="77.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text></svg>
:::

L'écart vertical entre la courbe et la droite est |R(x) − 6| : c'est lui qui devient aussi petit que l'on veut.

::: exemple La résistance équivalente
1. R(6) = 3, R(30) = 5, R(594) = 5,94 : les valeurs semblent s'approcher de 6.
2. Pour x > 0, |R(x) − 6| = 36/(x + 6) : on mesure l'écart avec 6.
3. Cet écart est inférieur à 0,01 dès que x + 6 > 3 600, soit x > 3 594. On peut faire de même avec tout écart : lim x→+∞ R(x) = 6.

Comme R(x) − 6 = −36/(x + 6) est négatif, la résistance équivalente reste toujours inférieure à celle de la branche fixe.
:::

::: propriete
Pour un réel a et un entier n ≥ 1, a/xⁿ tend vers 0 en +∞ et en −∞. En +∞, a/√x tend aussi vers 0.
lim f(x) = ℓ équivaut à lim (f(x) − ℓ) = 0. Cas simple : une fonction constante égale à k a pour limite k.
:::

::: piege Garder le mauvais nombre
Pour f(x) = (5x + 3)/x, on répond 3 « car c'est le nombre tout seul ». Or f(x) = 5 + 3/x : c'est 3/x qui disparaît, et la limite en +∞ comme en −∞ est 5.
:::

::: verifie
Quelle est la limite en −∞ de h(x) = (2x − 7)/x ?

---

h(x) = 2 − 7/x. Le terme 7/x tend vers 0, donc h(x) − 2 tend vers 0 : la limite est 2.
:::

::: retenir
f(x) tend vers ℓ quand l'écart f(x) − ℓ tend vers 0 ; les quotients a/xⁿ, eux, tendent vers 0 aux deux infinis.
:::

## 🧮 Opérations sur les limites

On connaît les limites de x² et de 1/x. Mais un calcul les mélange : f(x) = (1/x − 3) × x².
Faut-il refaire un tableau de valeurs à chaque fois ?

::: propriete
On admet les règles suivantes, lorsque x tend vers +∞ ou vers −∞. Le signe **?** désigne une **forme indéterminée** : la règle ne permet pas de conclure.
:::

| lim f(x) | lim g(x) | lim (f + g) | lim (f × g) | lim (f/g) |
| --- | --- | --- | --- | --- |
| ℓ | ℓ' | ℓ + ℓ' | ℓ × ℓ' | ℓ/ℓ' si ℓ' ≠ 0 |
| +∞ | +∞ | +∞ | +∞ | ? |
| −∞ | −∞ | −∞ | +∞ | ? |
| +∞ | −∞ | ? | −∞ | ? |
| ℓ | +∞ ou −∞ | comme lim g | infini si ℓ ≠ 0 | 0 |

Quand f(x) tend vers ℓ ≠ 0 et g(x) vers l'infini, le signe du produit suit la règle des signes. Si ℓ = 0, le produit 0 × ∞ est indéterminé.

::: exemple Le calcul de f(x) = (1/x − 3) × x² en +∞
1. 1/x tend vers 0, donc 1/x − 3 tend vers −3 : limite d'une somme.
2. x² tend vers +∞ : limite de référence.
3. Le produit d'une limite négative par +∞ donne −∞ : règle des signes. Donc lim x→+∞ f(x) = −∞.

Autre cas : 5/(x² + 1) tend vers 0 en +∞, car le numérateur est constant et le dénominateur tend vers +∞.
:::

::: piege Oublier le signe de ℓ
On voit +∞ et l'on écrit que f(x) = (1/x − 3) × x² tend vers +∞. Cela tente parce que l'infini « l'emporte ». Il l'emporte pour la taille, mais le facteur proche de −3 impose son signe : −∞.
:::

::: verifie
Calculer la limite en −∞ de x³ + x − 2.

---

x³ tend vers −∞ (exposant impair) et x − 2 tend vers −∞. La somme de deux limites égales à −∞ vaut −∞.
:::

::: retenir
Somme, produit et quotient des limites donnent le résultat tant qu'on ne tombe pas sur un « ? » ; il reste alors à transformer l'écriture.
:::

## 🔓 Lever une indétermination à l'infini

Soit P(x) = x³ − 100x². On a P(10) = −9 000, mais P(1 000) = 900 000 000.
Deux termes grandissent en sens contraires : lequel gagne à la fin ?

::: definition
On rencontre quatre **formes indéterminées**, notées ∞ − ∞, 0 × ∞, ∞/∞ et 0/0. **Lever** l'indétermination, c'est changer l'écriture de f(x) pour que les règles s'appliquent.
:::

::: exemple Qui gagne dans P(x) ?
1. x³ tend vers +∞ et −100x² vers −∞ : forme ∞ − ∞, on ne peut pas conclure.
2. P(x) = x³(1 − 100/x), pour x ≠ 0 : on sort le terme de plus haut degré.
3. 1 − 100/x tend vers 1, et x³ vers +∞ : lim x→+∞ P(x) = +∞.

Avec un quotient : (4x² − x)/(2x² + 7) = (4 − 1/x)/(2 + 7/x²), qui tend vers 4/2 = 2.
:::

::: methode
Pour un polynôme ou un quotient de polynômes en +∞ ou en −∞ :
1. mettre en facteur, en haut comme en bas, le terme de plus haut degré ;
2. simplifier les puissances de x ;
3. appliquer les règles, car les termes du type a/xⁿ tendent vers 0.

Pour une différence de racines en +∞, on peut multiplier et diviser par la **quantité conjuguée** (la somme des deux racines).
:::

::: piege Écrire ∞ − ∞ = 0 ou ∞/∞ = 1
On répond 2 − 2 = 0 « car les infinis s'annulent ». Mais x³ − 100x² dépasse 900 millions en x = 1 000 : l'infini n'est pas un nombre que l'on soustrait ou que l'on simplifie.
:::

::: exemple Une différence de racines : √(x + 3) − √(x + 1) en +∞
1. Les deux racines tendent vers +∞, car √(x + 1) > A dès que x > A² : forme ∞ − ∞.
2. On multiplie et on divise par √(x + 3) + √(x + 1) : le numérateur devient (x + 3) − (x + 1) = 2.
3. Il reste 2/(√(x + 3) + √(x + 1)) : le dénominateur tend vers +∞, donc la limite est 0.
:::

::: verifie
Calculer la limite en +∞ de (3x + 1)/(x² − 5).

---

On a (3x + 1)/(x² − 5) = (1/x) × (3 + 1/x)/(1 − 5/x²). Le premier facteur tend vers 0 et le second vers 3 : la limite est 0.
:::

::: retenir
À l'infini, on factorise le terme de plus haut degré avant de conclure : une forme indéterminée n'est pas une réponse.
:::

## 📍 Limite en un réel x₀

En mécanique, l'étude du pendule remplace sin x par x quand l'angle x, en radians, est petit.
La fonction f(x) = sin x / x n'existe pas en 0 : de quoi s'approche-t-elle pourtant ?

::: definition
Lorsque f(x) prend des valeurs aussi proches que l'on veut de ℓ, pourvu que x soit assez proche de x₀ (avec x ≠ x₀), on écrit lim x→x₀ f(x) = ℓ.
:::

::: figure La courbe de sin x / x passe près du point d'ordonnée 1, marqué par un cercle vide car f n'est pas définie en 0
<svg viewBox="0 0 340 200"><path d="M10.4 150.0 L333.4 150.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M333.4 150.0 l-7 -4 l0 8 z" fill="#0f172a"/><path d="M170.0 185.0 L170.0 15.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M170.0 15.0 l-4 7 l8 0 z" fill="#0f172a"/><text x="330.4" y="141.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="182.0" y="23.0" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M18.0 50.0 L322.0 50.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="160.0" y="44.0" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><path d="M50.6 146.0 L50.6 154.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="50.6" y="168.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−π</text><path d="M289.4 146.0 L289.4 154.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="289.4" y="168.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">π</text><path d="M18.0 168.9 L19.2 168.5 L20.5 168.1 L21.7 167.7 L22.9 167.2 L24.1 166.7 L25.4 166.2 L26.6 165.7 L27.8 165.1 L29.1 164.5 L30.3 163.9 L31.5 163.2 L32.7 162.5 L34.0 161.9 L35.2 161.1 L36.4 160.4 L37.7 159.6 L38.9 158.8 L40.1 158.0 L41.3 157.1 L42.6 156.3 L43.8 155.4 L45.0 154.5 L46.3 153.5 L47.5 152.6 L48.7 151.6 L49.9 150.6 L51.2 149.5 L52.4 148.5 L53.6 147.4 L54.9 146.3 L56.1 145.2 L57.3 144.1 L58.5 142.9 L59.8 141.8 L61.0 140.6 L62.2 139.4 L63.5 138.2 L64.7 136.9 L65.9 135.7 L67.1 134.4 L68.4 133.2 L69.6 131.9 L70.8 130.6 L72.1 129.3 L73.3 127.9 L74.5 126.6 L75.7 125.2 L77.0 123.9 L78.2 122.5 L79.4 121.1 L80.7 119.8 L81.9 118.4 L83.1 117.0 L84.3 115.6 L85.6 114.2 L86.8 112.8 L88.0 111.4 L89.3 110.0 L90.5 108.6 L91.7 107.2 L92.9 105.7 L94.2 104.3 L95.4 102.9 L96.6 101.5 L97.9 100.1 L99.1 98.7 L100.3 97.3 L101.5 96.0 L102.8 94.6 L104.0 93.2 L105.2 91.8 L106.5 90.5 L107.7 89.2 L108.9 87.8 L110.1 86.5 L111.4 85.2 L112.6 83.9 L113.8 82.6 L115.1 81.4 L116.3 80.1 L117.5 78.9 L118.8 77.7 L120.0 76.5 L121.2 75.3 L122.4 74.1 L123.7 73.0 L124.9 71.9 L126.1 70.8 L127.4 69.7 L128.6 68.7 L129.8 67.6 L131.0 66.6 L132.3 65.6 L133.5 64.7 L134.7 63.8 L136.0 62.9 L137.2 62.0 L138.4 61.1 L139.6 60.3 L140.9 59.5 L142.1 58.7 L143.3 58.0 L144.6 57.3 L145.8 56.6 L147.0 56.0 L148.2 55.4 L149.5 54.8 L150.7 54.2 L151.9 53.7 L153.2 53.2 L154.4 52.8 L155.6 52.4 L156.8 52.0 L158.1 51.6 L159.3 51.3 L160.5 51.0 L161.8 50.8 L163.0 50.6 L164.2 50.4 L165.4 50.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M174.6 50.2 L175.8 50.4 L177.0 50.6 L178.2 50.8 L179.5 51.0 L180.7 51.3 L181.9 51.6 L183.2 52.0 L184.4 52.4 L185.6 52.8 L186.8 53.2 L188.1 53.7 L189.3 54.2 L190.5 54.8 L191.8 55.4 L193.0 56.0 L194.2 56.6 L195.4 57.3 L196.7 58.0 L197.9 58.7 L199.1 59.5 L200.4 60.3 L201.6 61.1 L202.8 62.0 L204.0 62.9 L205.3 63.8 L206.5 64.7 L207.7 65.6 L209.0 66.6 L210.2 67.6 L211.4 68.7 L212.6 69.7 L213.9 70.8 L215.1 71.9 L216.3 73.0 L217.6 74.1 L218.8 75.3 L220.0 76.5 L221.2 77.7 L222.5 78.9 L223.7 80.1 L224.9 81.4 L226.2 82.6 L227.4 83.9 L228.6 85.2 L229.8 86.5 L231.1 87.8 L232.3 89.2 L233.5 90.5 L234.8 91.8 L236.0 93.2 L237.2 94.6 L238.5 96.0 L239.7 97.3 L240.9 98.7 L242.1 100.1 L243.4 101.5 L244.6 102.9 L245.8 104.3 L247.1 105.7 L248.3 107.2 L249.5 108.6 L250.7 110.0 L252.0 111.4 L253.2 112.8 L254.4 114.2 L255.7 115.6 L256.9 117.0 L258.1 118.4 L259.3 119.8 L260.6 121.1 L261.8 122.5 L263.0 123.9 L264.3 125.2 L265.5 126.6 L266.7 127.9 L267.9 129.3 L269.2 130.6 L270.4 131.9 L271.6 133.2 L272.9 134.4 L274.1 135.7 L275.3 136.9 L276.5 138.2 L277.8 139.4 L279.0 140.6 L280.2 141.8 L281.5 142.9 L282.7 144.1 L283.9 145.2 L285.1 146.3 L286.4 147.4 L287.6 148.5 L288.8 149.5 L290.1 150.6 L291.3 151.6 L292.5 152.6 L293.7 153.5 L295.0 154.5 L296.2 155.4 L297.4 156.3 L298.7 157.1 L299.9 158.0 L301.1 158.8 L302.3 159.6 L303.6 160.4 L304.8 161.1 L306.0 161.9 L307.3 162.5 L308.5 163.2 L309.7 163.9 L310.9 164.5 L312.2 165.1 L313.4 165.7 L314.6 166.2 L315.9 166.7 L317.1 167.2 L318.3 167.7 L319.5 168.1 L320.8 168.5 L322.0 168.9" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="170.0" cy="50.0" r="4.5" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><text x="242.2" y="90.2" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">f</text></svg>
:::

La hauteur du cercle vide est la limite : les points voisins de la courbe s'en approchent.

| x (radians) | −0,1 | −0,01 | 0,01 | 0,1 |
| --- | --- | --- | --- | --- |
| sin x / x | 0,998 33 | 0,999 98 | 0,999 98 | 0,998 33 |

::: propriete
On admet que, si x tend vers x₀ :
- ax + b tend vers ax₀ + b ;
- √(ax + b) tend vers √(ax₀ + b), lorsque ax₀ + b > 0 ;
- sin x / x tend vers 1 lorsque x tend vers 0.

Les limites finies en x₀ s'additionnent, se multiplient, et se divisent si celle du dénominateur n'est pas 0.
:::

::: exemple Une limite en 0 avec sin x / x
1. Soit g(x) = (2x + 1) × sin x / x.
2. 2x + 1 tend vers 1 : règle pour ax + b.
3. sin x / x tend vers 1 : limite de référence. Le produit tend vers 1 × 1 = 1.

De même, √(3x + 10)/(x + 2) tend vers 4/4 = 1 en 2.
:::

::: piege Confondre « pas de valeur » et « pas de limite »
On écrit : « f(0) n'existe pas, donc f n'a pas de limite en 0 ». La limite regarde les x voisins de 0, jamais la valeur en 0 elle-même : ici elle vaut 1.
:::

::: verifie
Calculer la limite en 3 de (x − 1) × √(2x + 3).

---

x − 1 tend vers 2 et √(2x + 3) vers √9 = 3, car 2 × 3 + 3 > 0. Le produit tend vers 2 × 3 = 6.
:::

::: retenir
La limite en x₀ décrit ce qui se passe près de x₀ : pour les fonctions de référence, on la lit par les règles admises.
:::

## ↔️ Limite à droite, limite à gauche

Un capteur relève une tension u(t), en volts : u(t) = 2t pour t < 3, puis un relais bascule et u(t) = 2 pour t ≥ 3.
Juste avant et juste après 3 secondes, lit-on la même chose ?

::: definition
La **limite à droite** en x₀ se lit avec x > x₀ : elle se note lim x→x₀⁺ f(x). La **limite à gauche** se lit avec x < x₀ : lim x→x₀⁻ f(x).
:::

::: figure La tension arrive vers 6 par la gauche de t = 3 (cercle vide), puis repart de 2 (point plein) : la courbe saute
<svg viewBox="0 0 340 205"><path d="M40.0 180.0 L328.0 180.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M328.0 180.0 l-7 -4 l0 8 z" fill="#0f172a"/><path d="M40.0 186.9 L40.0 14.4" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M40.0 14.4 l-4 7 l8 0 z" fill="#0f172a"/><text x="325.0" y="171.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="52.0" y="22.4" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><path d="M184.0 42.0 L184.0 180.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M184.0 42.0 L40.0 42.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M184.0 134.0 L40.0 134.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M40.0 180.0 L184.0 42.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><path d="M184.0 134.0 L308.8 134.0" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="184.0" cy="42.0" r="4.5" fill="#ffffff" stroke="#0f6e56" stroke-width="2"/><circle cx="184.0" cy="134.0" r="4.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="2"/><text x="184.0" y="196.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="31.0" y="46.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="31.0" y="138.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text></svg>
:::

Ainsi lim t→3⁻ u(t) = 6 et lim t→3⁺ u(t) = 2 : chaque côté se calcule avec sa propre formule.

::: propriete
On admet que, pour une fonction définie de part et d'autre de x₀ : f a une limite ℓ en x₀ si et seulement si les limites à droite et à gauche existent et valent toutes les deux ℓ.
Ici 6 ≠ 2 : u n'a pas de limite en 3.
:::

::: exemple Avec une valeur absolue : f(x) = (x² + 5|x|)/x
1. Pour x > 0, |x| = x, donc f(x) = x + 5 : la limite à droite en 0 est 5.
2. Pour x < 0, |x| = −x, donc f(x) = x − 5 : la limite à gauche en 0 est −5.
3. Les deux limites diffèrent : f n'a pas de limite en 0.
:::

::: piege Conclure avec un seul côté
On calcule seulement la formule de t ≥ 3 et l'on écrit lim t→3 u(t) = 2. Cela tente parce que u(3) = 2. Il manque le côté gauche, qui donne 6.
:::

::: verifie
g(x) = x² + 1 si x < 1, et g(x) = 3x − 1 si x ≥ 1. A-t-elle une limite en 1 ?

---

À gauche : x² + 1 tend vers 2. À droite : 3x − 1 tend vers 2. Les deux côtés coïncident : la limite en 1 est 2.
:::

::: retenir
Quand la formule change en x₀, on calcule les deux côtés ; la limite existe seulement s'ils sont égaux.
:::

## 💥 Limite infinie en un réel

Une source de 12 V alimente une résistance de R ohms : l'intensité vaut I(R) = 12/R ampères.
Que devient l'intensité quand R s'approche de 0, comme dans un court-circuit ?

::: figure La courbe de I monte sans plafond quand R s'approche de 0 par la droite : I(2) = 6, I(1) = 12, I(0,5) = 24
<svg viewBox="0 0 340 215"><path d="M45.0 190.0 L326.4 190.0" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M326.4 190.0 l-7 -4 l0 8 z" fill="#0f172a"/><path d="M45.0 196.6 L45.0 8.5" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M45.0 8.5 l-4 7 l8 0 z" fill="#0f172a"/><text x="323.4" y="181.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="57.0" y="16.5" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><path d="M66.0 31.6 L66.0 190.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M66.0 31.6 L45.0 31.6" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="66.0" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,5</text><text x="37.0" y="35.6" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">24</text><circle cx="66.0" cy="31.6" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M87.0 110.8 L87.0 190.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M87.0 110.8 L45.0 110.8" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="87.0" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="37.0" y="114.8" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><circle cx="87.0" cy="110.8" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M129.0 150.4 L129.0 190.0" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><path d="M129.0 150.4 L45.0 150.4" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="3 3"/><text x="129.0" y="206.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="37.0" y="154.4" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><circle cx="129.0" cy="150.4" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="2"/><path d="M64.3 17.8 L64.7 20.8 L65.0 23.8 L65.4 26.7 L65.7 29.5 L66.1 32.3 L66.5 35.0 L66.8 37.7 L67.2 40.4 L67.6 43.0 L68.0 45.5 L68.4 48.1 L68.8 50.5 L69.3 53.0 L69.7 55.3 L70.1 57.7 L70.6 60.0 L71.0 62.2 L71.5 64.5 L72.0 66.7 L72.4 68.8 L72.9 70.9 L73.4 73.0 L73.9 75.0 L74.4 77.0 L75.0 79.0 L75.5 80.9 L76.0 82.8 L76.6 84.7 L77.1 86.5 L77.7 88.3 L78.3 90.1 L78.9 91.8 L79.5 93.5 L80.1 95.2 L80.7 96.9 L81.3 98.5 L82.0 100.1 L82.6 101.6 L83.3 103.2 L84.0 104.7 L84.7 106.2 L85.4 107.6 L86.1 109.1 L86.8 110.5 L87.6 111.8 L88.3 113.2 L89.1 114.5 L89.9 115.9 L90.7 117.1 L91.5 118.4 L92.3 119.7 L93.1 120.9 L94.0 122.1 L94.8 123.3 L95.7 124.4 L96.6 125.6 L97.5 126.7 L98.5 127.8 L99.4 128.9 L100.4 129.9 L101.4 131.0 L102.4 132.0 L103.4 133.0 L104.4 134.0 L105.5 135.0 L106.5 135.9 L107.6 136.9 L108.7 137.8 L109.9 138.7 L111.0 139.6 L112.2 140.5 L113.4 141.3 L114.6 142.2 L115.8 143.0 L117.1 143.8 L118.3 144.6 L119.6 145.4 L121.0 146.2 L122.3 147.0 L123.7 147.7 L125.1 148.5 L126.5 149.2 L127.9 149.9 L129.4 150.6 L130.9 151.3 L132.4 151.9 L134.0 152.6 L135.5 153.3 L137.1 153.9 L138.8 154.5 L140.4 155.1 L142.1 155.7 L143.8 156.3 L145.6 156.9 L147.4 157.5 L149.2 158.1 L151.0 158.6 L152.9 159.2 L154.8 159.7 L156.8 160.2 L158.7 160.8 L160.8 161.3 L162.8 161.8 L164.9 162.3 L167.0 162.7 L169.2 163.2 L171.4 163.7 L173.6 164.1 L175.9 164.6 L178.2 165.0 L180.6 165.5 L183.0 165.9 L185.4 166.3 L187.9 166.7 L190.4 167.1 L193.0 167.5 L195.6 167.9 L198.3 168.3 L201.0 168.7 L203.8 169.0 L206.6 169.4 L209.4 169.8 L212.3 170.1 L215.3 170.5 L218.3 170.8 L221.4 171.1 L224.5 171.5 L227.7 171.8 L230.9 172.1 L234.2 172.4 L237.6 172.7 L241.0 173.0 L244.5 173.3 L248.0 173.6 L251.6 173.9 L255.2 174.2 L259.0 174.5 L262.7 174.7 L266.6 175.0 L270.5 175.3 L274.5 175.5 L278.6 175.8 L282.7 176.0 L286.9 176.3 L291.2 176.5 L295.6 176.7 L300.0 177.0 L304.5 177.2 L309.1 177.4 L313.8 177.6" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

La courbe longe l'axe vertical en s'élevant : c'est le sens de lim R→0⁺ 12/R = +∞.

::: propriete
Limites de référence : lim x→0⁺ 1/x = +∞ ; lim x→0⁻ 1/x = −∞ ; lim x→0 1/x² = +∞ ; lim x→0⁺ 1/√x = +∞.
:::

Plus généralement, si f(x) tend vers ℓ ≠ 0 et g(x) vers 0, on admet :

| ℓ | signe de g(x) près de x₀ | lim f(x)/g(x) |
| --- | --- | --- |
| ℓ > 0 | g(x) > 0, noté 0⁺ | +∞ |
| ℓ > 0 | g(x) < 0, noté 0⁻ | −∞ |
| ℓ < 0 | g(x) > 0, noté 0⁺ | −∞ |
| ℓ < 0 | g(x) < 0, noté 0⁻ | +∞ |

::: exemple Les deux côtés de h(x) = (x + 1)/(x − 3) en 3
1. x + 1 tend vers 4, qui est positif.
2. À droite, x > 3 donc x − 3 tend vers 0⁺ : lim x→3⁺ h(x) = +∞.
3. À gauche, x < 3 donc x − 3 tend vers 0⁻ : lim x→3⁻ h(x) = −∞.

Si le signe du dénominateur est moins évident, on dresse son tableau de signes.
:::

Conséquence : si un quotient a une limite finie alors que son dénominateur tend vers 0, son numérateur tend aussi vers 0.

::: piege Ignorer le signe du dénominateur
On écrit « 4/0 = +∞ » sans préciser le côté. Or en 2,999, x − 3 = −0,001 et h(x) est très négatif. Le signe de 0 se lit d'abord, la limite ensuite.
:::

::: verifie
Calculer la limite en 1 de −2/(x − 1)².

---

Le numérateur vaut −2 < 0 et (x − 1)² tend vers 0 en restant positif, des deux côtés : la limite est −∞.
:::

::: retenir
Un quotient « ℓ sur 0 » avec ℓ ≠ 0 tend vers +∞ ou −∞ de chaque côté où le dénominateur garde son signe ; si les deux côtés diffèrent, il n'y a pas de limite en x₀.
:::

## 🔧 Lever une forme 0/0

Un mobile parcourt d(t) = 5t² mètres en t secondes. Entre 2 s et t, sa vitesse moyenne est v(t) = (5t² − 20)/(t − 2).
En t = 2 on lit 0/0 : quelle vitesse approche-t-on ?

::: exemple La vitesse à l'instant 2 s
1. 5t² − 20 = 5(t − 2)(t + 2) : on fait apparaître t − 2.
2. Pour t ≠ 2, v(t) = 5(t + 2) : on peut simplifier.
3. lim t→2 v(t) = 5 × 4 = 20 : la vitesse approchée est 20 m/s.
:::

::: exemple Avec une racine : (√(x + 1) − 3)/(x − 8) en 8
1. On multiplie en haut et en bas par √(x + 1) + 3 : le numérateur devient (x + 1) − 9.
2. Pour x ≠ 8, le quotient vaut (x − 8)/((x − 8)(√(x + 1) + 3)) = 1/(√(x + 1) + 3).
3. √(x + 1) tend vers 3 : la limite est 1/6.
:::

::: propriete
Deux limites de trigonométrie, obtenues en levant 0/0, sont à retenir : lim x→0 (1 − cos x)/x² = 1/2 et lim x→0 (1 − cos x)/x = 0.
La première vient de (1 − cos x)/x² = (sin x/x)² × 1/(1 + cos x), qui tend vers 1 × 1/2, car cos x est proche de 1 près de 0 ; la seconde en multipliant la première par x.
:::

::: methode
Face à 0/0 en x₀ :
1. avec des polynômes, factoriser et simplifier par x − x₀ ;
2. avec une différence comportant une racine, multiplier en haut et en bas par la **quantité conjuguée** (la même somme au lieu de la différence) ;
3. recalculer la limite sur la nouvelle écriture.
:::

::: piege Répondre 0 ou 1 devant 0/0
On écrit « 0/0 = 0 », ou bien « 0/0 = 1 ». Or v(t) s'approche de 20 : la forme 0/0 ne dit rien sur le résultat.
:::

::: verifie
Calculer la limite en −5 de (x² − 25)/(x + 5).

---

x² − 25 = (x − 5)(x + 5). Pour x ≠ −5, le quotient vaut x − 5, qui tend vers −10.
:::

::: retenir
Une forme 0/0 se lève en faisant apparaître le facteur x − x₀, par factorisation ou par quantité conjuguée.
:::
