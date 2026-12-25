# 🌊 Le courant alternatif — des tensions qui ne tiennent pas en place

> 💡 «La trace monte, descend, recommence : tout l'art est de lui faire dire sa durée, sa hauteur et ce qu'elle vaut vraiment.»

Une pile donne toujours la même tension. Une génératrice de bicyclette, elle, donne une tension qui change sans arrêt. Ce chapitre apprend à lire ces tensions à l'oscilloscope, à les caractériser par quelques nombres et à comprendre le courant qu'elles créent, en huit notions. On suppose acquis l'intensité, la tension, la loi d'Ohm d'un conducteur ohmique, l'association de résistors, la puissance et l'énergie électriques.

## 📺 Tension constante et tension variable

On branche une pile plate sur un oscilloscope, entre les bornes d'entrée **A** et **M** (M porte le symbole de masse). Le spot, qui balaie l'écran, dessine un trait.
Que dit la position de ce trait, et que se passe-t-il si la tension change au cours du temps ?

::: definition
**Tension variable** — On appelle tension variable toute tension dont la valeur ne reste pas constante au cours du temps. Elle est symbolisée par une lettre minuscule : **u(t)** ou u.
:::

Dans les trois essais, la trace est horizontale. Rien n'est branché : elle est sur l'axe central, U_AM = 0. Pôle + sur A et pôle − sur M : elle monte, U_AM est positive. En inversant les branchements, elle descend du même nombre de divisions, U_AM est négative.

::: figure La hauteur de la trace donne la valeur, le côté de l'axe donne le signe
<svg viewBox="0 0 340 130"><title>Trois écrans : trace sur l'axe, trace trois divisions au-dessus, trace trois divisions au-dessous</title><rect x="8" y="8" width="100" height="80" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><path d="M18 8 V88 M28 8 V88 M38 8 V88 M48 8 V88 M58 8 V88 M68 8 V88 M78 8 V88 M88 8 V88 M98 8 V88 M8 18 H108 M8 28 H108 M8 38 H108 M8 48 H108 M8 58 H108 M8 68 H108 M8 78 H108" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M8 48 H108 M58 8 V88" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M8 48 L8.7 48 L9.3 48 L10 48 L10.7 48 L11.3 48 L12 48 L12.7 48 L13.3 48 L14 48 L14.7 48 L15.3 48 L16 48 L16.7 48 L17.3 48 L18 48 L18.7 48 L19.3 48 L20 48 L20.7 48 L21.3 48 L22 48 L22.7 48 L23.3 48 L24 48 L24.7 48 L25.3 48 L26 48 L26.7 48 L27.3 48 L28 48 L28.7 48 L29.3 48 L30 48 L30.7 48 L31.3 48 L32 48 L32.7 48 L33.3 48 L34 48 L34.7 48 L35.3 48 L36 48 L36.7 48 L37.3 48 L38 48 L38.7 48 L39.3 48 L40 48 L40.7 48 L41.3 48 L42 48 L42.7 48 L43.3 48 L44 48 L44.7 48 L45.3 48 L46 48 L46.7 48 L47.3 48 L48 48 L48.7 48 L49.3 48 L50 48 L50.7 48 L51.3 48 L52 48 L52.7 48 L53.3 48 L54 48 L54.7 48 L55.3 48 L56 48 L56.7 48 L57.3 48 L58 48 L58.7 48 L59.3 48 L60 48 L60.7 48 L61.3 48 L62 48 L62.7 48 L63.3 48 L64 48 L64.7 48 L65.3 48 L66 48 L66.7 48 L67.3 48 L68 48 L68.7 48 L69.3 48 L70 48 L70.7 48 L71.3 48 L72 48 L72.7 48 L73.3 48 L74 48 L74.7 48 L75.3 48 L76 48 L76.7 48 L77.3 48 L78 48 L78.7 48 L79.3 48 L80 48 L80.7 48 L81.3 48 L82 48 L82.7 48 L83.3 48 L84 48 L84.7 48 L85.3 48 L86 48 L86.7 48 L87.3 48 L88 48 L88.7 48 L89.3 48 L90 48 L90.7 48 L91.3 48 L92 48 L92.7 48 L93.3 48 L94 48 L94.7 48 L95.3 48 L96 48 L96.7 48 L97.3 48 L98 48 L98.7 48 L99.3 48 L100 48 L100.7 48 L101.3 48 L102 48 L102.7 48 L103.3 48 L104 48 L104.7 48 L105.3 48 L106 48 L106.7 48 L107.3 48 L108 48" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><rect x="120" y="8" width="100" height="80" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><path d="M130 8 V88 M140 8 V88 M150 8 V88 M160 8 V88 M170 8 V88 M180 8 V88 M190 8 V88 M200 8 V88 M210 8 V88 M120 18 H220 M120 28 H220 M120 38 H220 M120 48 H220 M120 58 H220 M120 68 H220 M120 78 H220" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M120 48 H220 M170 8 V88" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M120 18 L120.7 18 L121.3 18 L122 18 L122.7 18 L123.3 18 L124 18 L124.7 18 L125.3 18 L126 18 L126.7 18 L127.3 18 L128 18 L128.7 18 L129.3 18 L130 18 L130.7 18 L131.3 18 L132 18 L132.7 18 L133.3 18 L134 18 L134.7 18 L135.3 18 L136 18 L136.7 18 L137.3 18 L138 18 L138.7 18 L139.3 18 L140 18 L140.7 18 L141.3 18 L142 18 L142.7 18 L143.3 18 L144 18 L144.7 18 L145.3 18 L146 18 L146.7 18 L147.3 18 L148 18 L148.7 18 L149.3 18 L150 18 L150.7 18 L151.3 18 L152 18 L152.7 18 L153.3 18 L154 18 L154.7 18 L155.3 18 L156 18 L156.7 18 L157.3 18 L158 18 L158.7 18 L159.3 18 L160 18 L160.7 18 L161.3 18 L162 18 L162.7 18 L163.3 18 L164 18 L164.7 18 L165.3 18 L166 18 L166.7 18 L167.3 18 L168 18 L168.7 18 L169.3 18 L170 18 L170.7 18 L171.3 18 L172 18 L172.7 18 L173.3 18 L174 18 L174.7 18 L175.3 18 L176 18 L176.7 18 L177.3 18 L178 18 L178.7 18 L179.3 18 L180 18 L180.7 18 L181.3 18 L182 18 L182.7 18 L183.3 18 L184 18 L184.7 18 L185.3 18 L186 18 L186.7 18 L187.3 18 L188 18 L188.7 18 L189.3 18 L190 18 L190.7 18 L191.3 18 L192 18 L192.7 18 L193.3 18 L194 18 L194.7 18 L195.3 18 L196 18 L196.7 18 L197.3 18 L198 18 L198.7 18 L199.3 18 L200 18 L200.7 18 L201.3 18 L202 18 L202.7 18 L203.3 18 L204 18 L204.7 18 L205.3 18 L206 18 L206.7 18 L207.3 18 L208 18 L208.7 18 L209.3 18 L210 18 L210.7 18 L211.3 18 L212 18 L212.7 18 L213.3 18 L214 18 L214.7 18 L215.3 18 L216 18 L216.7 18 L217.3 18 L218 18 L218.7 18 L219.3 18 L220 18" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><rect x="232" y="8" width="100" height="80" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><path d="M242 8 V88 M252 8 V88 M262 8 V88 M272 8 V88 M282 8 V88 M292 8 V88 M302 8 V88 M312 8 V88 M322 8 V88 M232 18 H332 M232 28 H332 M232 38 H332 M232 48 H332 M232 58 H332 M232 68 H332 M232 78 H332" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M232 48 H332 M282 8 V88" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M232 78 L232.7 78 L233.3 78 L234 78 L234.7 78 L235.3 78 L236 78 L236.7 78 L237.3 78 L238 78 L238.7 78 L239.3 78 L240 78 L240.7 78 L241.3 78 L242 78 L242.7 78 L243.3 78 L244 78 L244.7 78 L245.3 78 L246 78 L246.7 78 L247.3 78 L248 78 L248.7 78 L249.3 78 L250 78 L250.7 78 L251.3 78 L252 78 L252.7 78 L253.3 78 L254 78 L254.7 78 L255.3 78 L256 78 L256.7 78 L257.3 78 L258 78 L258.7 78 L259.3 78 L260 78 L260.7 78 L261.3 78 L262 78 L262.7 78 L263.3 78 L264 78 L264.7 78 L265.3 78 L266 78 L266.7 78 L267.3 78 L268 78 L268.7 78 L269.3 78 L270 78 L270.7 78 L271.3 78 L272 78 L272.7 78 L273.3 78 L274 78 L274.7 78 L275.3 78 L276 78 L276.7 78 L277.3 78 L278 78 L278.7 78 L279.3 78 L280 78 L280.7 78 L281.3 78 L282 78 L282.7 78 L283.3 78 L284 78 L284.7 78 L285.3 78 L286 78 L286.7 78 L287.3 78 L288 78 L288.7 78 L289.3 78 L290 78 L290.7 78 L291.3 78 L292 78 L292.7 78 L293.3 78 L294 78 L294.7 78 L295.3 78 L296 78 L296.7 78 L297.3 78 L298 78 L298.7 78 L299.3 78 L300 78 L300.7 78 L301.3 78 L302 78 L302.7 78 L303.3 78 L304 78 L304.7 78 L305.3 78 L306 78 L306.7 78 L307.3 78 L308 78 L308.7 78 L309.3 78 L310 78 L310.7 78 L311.3 78 L312 78 L312.7 78 L313.3 78 L314 78 L314.7 78 L315.3 78 L316 78 L316.7 78 L317.3 78 L318 78 L318.7 78 L319.3 78 L320 78 L320.7 78 L321.3 78 L322 78 L322.7 78 L323.3 78 L324 78 L324.7 78 L325.3 78 L326 78 L326.7 78 L327.3 78 L328 78 L328.7 78 L329.3 78 L330 78 L330.7 78 L331.3 78 L332 78" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="58" y="106">rien de branché</text><text x="170" y="106">pôle + sur A</text><text x="282" y="106">pôle + sur M</text><text x="58" y="122">U = 0</text><text x="170" y="122">U &gt; 0</text><text x="282" y="122">U &lt; 0</text></g></svg>
:::

Fabriquons maintenant une tension qui change. Deux piles plates en série alimentent un fil résistant PN ; le point milieu O des piles est relié à M. Une sonde reliée à A touche le fil en un point C que l'on fait glisser.

::: figure La sonde C prélève sur le fil une tension u_CO qui dépend de sa position
<svg viewBox="0 0 340 200"><title>Montage à sonde coulissante : deux piles en série, fil résistant PN, sonde en C reliée à la borne A, point milieu O relié à la borne M</title><path d="M50 40 H110 M50 40 V62 M50 70 V128 M50 136 V165 H110" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M34 62 H66 M34 128 H66" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M42 70 H58 M42 136 H58" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="50" cy="100" r="3" fill="#0f172a"/><path d="M110 40 L140 40 H190 V55 M110 165 H190 V150" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="110" cy="40" r="3" fill="#0f172a"/><circle cx="140" cy="40" r="3" fill="#0f172a"/><rect x="183" y="55" width="14" height="95" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M250 82 L199 82" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M199 82 L207 78 L207 86 Z" fill="#0f6e56"/><path d="M250 82 H270" fill="none" stroke="#0f6e56" stroke-width="2"/><rect x="270" y="65" width="55" height="70" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M270 118 H235 V188 H20 V100 H50" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="270" cy="82" r="3" fill="#0f172a"/><circle cx="270" cy="118" r="3" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="125" y="30">K</text><text x="171" y="60">P</text><text x="171" y="152">N</text><text x="216" y="73">C</text><text x="283" y="86">A</text><text x="283" y="122">M</text><text x="63" y="97">O</text><text x="298" y="154">oscilloscope</text><text x="80" y="66">+</text><text x="80" y="132">+</text></g></svg>
:::

::: exemple Faire varier la tension à la main
1. Sonde en P : le voltmètre lit u_CO = +4,5 V, la trace est au-dessus de l'axe.
2. Sonde en N : u_CO = −4,5 V, la trace est au-dessous.
3. Sonde promenée rapidement entre P et N, avec un balayage lent : la trace ondule. Chaque point donne la valeur de la tension à un instant t : u_CO est une tension variable.
:::

::: piege
**Erreur : croire qu'une tension est variable seulement si elle change de signe.** Une trace qui monte et descend tout en restant au-dessus de l'axe est celle d'une tension variable : sa **valeur** change.
:::

::: propriete
**Trace horizontale, tension constante.** Une tension constante donne un trait horizontal, même s'il n'est pas sur l'axe ; toute trace qui n'est pas un trait horizontal est celle d'une tension variable.
:::

::: verifie À toi : lire une trace (valeurs d'illustration)
La sensibilité verticale est 1,5 V par division et la trace est un trait à 2 divisions au-dessous de l'axe. Que vaut U_AM ?

---

U_AM = −2 × 1,5 = −3,0 V : la trace est sous l'axe, la tension est négative.
:::

::: retenir
Une tension constante a la même valeur à tout instant ; une tension variable u(t) change de valeur.
:::

## ⏱️ La tension périodique et sa période

Un générateur de basses fréquences (**GBF**) propose des signaux en créneaux (carrés), triangulaires ou sinusoïdaux. Sur l'écran, le même motif revient sans cesse.
Au bout de combien de temps le signal se retrouve-t-il identique à lui-même ?

::: definition
**Tension périodique** — tension variable qui reprend les mêmes valeurs à intervalles de temps réguliers.
**Période T** — la plus petite durée au bout de laquelle la tension se reproduit identique à elle-même. Elle se mesure en seconde (s).
:::

::: figure Trois formes de tensions périodiques : la période T sépare deux passages identiques
<svg viewBox="0 0 420 225"><title>Trois tensions périodiques : en créneaux, triangulaire et sinusoïdale, la période T étant repérée sur chacune</title><path d="M30 38 L340 38" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M340 38 L332 42 L332 34 Z" fill="#0f172a"/><path d="M30 16 L90 16 L90 60 L150 60 L150 16 L210 16 L210 60 L270 60 L270 16 L330 16" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M30 7 V13 M150 7 V13" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M30 10 L150 10" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M150 10 L142 14 L142 6 Z" fill="#0f172a"/><path d="M30 10 L38 6 L38 14 Z" fill="#0f172a"/><path d="M30 116 L340 116" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M340 116 L332 120 L332 112 Z" fill="#0f172a"/><path d="M30 116 L31.9 114.6 L33.8 113.2 L35.6 111.9 L37.5 110.5 L39.4 109.1 L41.2 107.8 L43.1 106.4 L45 105 L46.9 103.6 L48.8 102.2 L50.6 100.9 L52.5 99.5 L54.4 98.1 L56.2 96.8 L58.1 95.4 L60 94 L61.9 95.4 L63.8 96.8 L65.6 98.1 L67.5 99.5 L69.4 100.9 L71.2 102.2 L73.1 103.6 L75 105 L76.9 106.4 L78.8 107.8 L80.6 109.1 L82.5 110.5 L84.4 111.9 L86.2 113.2 L88.1 114.6 L90 116 L91.9 117.4 L93.8 118.8 L95.6 120.1 L97.5 121.5 L99.4 122.9 L101.2 124.2 L103.1 125.6 L105 127 L106.9 128.4 L108.8 129.8 L110.6 131.1 L112.5 132.5 L114.4 133.9 L116.2 135.2 L118.1 136.6 L120 138 L121.9 136.6 L123.8 135.2 L125.6 133.9 L127.5 132.5 L129.4 131.1 L131.2 129.8 L133.1 128.4 L135 127 L136.9 125.6 L138.8 124.2 L140.6 122.9 L142.5 121.5 L144.4 120.1 L146.2 118.8 L148.1 117.4 L150 116 L151.9 114.6 L153.8 113.2 L155.6 111.9 L157.5 110.5 L159.4 109.1 L161.2 107.8 L163.1 106.4 L165 105 L166.9 103.6 L168.8 102.2 L170.6 100.9 L172.5 99.5 L174.4 98.1 L176.2 96.8 L178.1 95.4 L180 94 L181.9 95.4 L183.8 96.8 L185.6 98.1 L187.5 99.5 L189.4 100.9 L191.2 102.2 L193.1 103.6 L195 105 L196.9 106.4 L198.8 107.8 L200.6 109.1 L202.5 110.5 L204.4 111.9 L206.2 113.2 L208.1 114.6 L210 116 L211.9 117.4 L213.8 118.8 L215.6 120.1 L217.5 121.5 L219.4 122.9 L221.2 124.2 L223.1 125.6 L225 127 L226.9 128.4 L228.8 129.8 L230.6 131.1 L232.5 132.5 L234.4 133.9 L236.2 135.2 L238.1 136.6 L240 138 L241.9 136.6 L243.8 135.2 L245.6 133.9 L247.5 132.5 L249.4 131.1 L251.2 129.8 L253.1 128.4 L255 127 L256.9 125.6 L258.8 124.2 L260.6 122.9 L262.5 121.5 L264.4 120.1 L266.2 118.8 L268.1 117.4 L270 116 L271.9 114.6 L273.8 113.2 L275.6 111.9 L277.5 110.5 L279.4 109.1 L281.2 107.8 L283.1 106.4 L285 105 L286.9 103.6 L288.8 102.2 L290.6 100.9 L292.5 99.5 L294.4 98.1 L296.2 96.8 L298.1 95.4 L300 94 L301.9 95.4 L303.8 96.8 L305.6 98.1 L307.5 99.5 L309.4 100.9 L311.2 102.2 L313.1 103.6 L315 105 L316.9 106.4 L318.8 107.8 L320.6 109.1 L322.5 110.5 L324.4 111.9 L326.2 113.2 L328.1 114.6 L330 116" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M60 85 V91 M180 85 V91" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M60 88 L180 88" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M180 88 L172 92 L172 84 Z" fill="#0f172a"/><path d="M60 88 L68 84 L68 92 Z" fill="#0f172a"/><path d="M30 194 L340 194" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M340 194 L332 198 L332 190 Z" fill="#0f172a"/><path d="M30 194 L31.9 191.8 L33.8 189.7 L35.6 187.6 L37.5 185.6 L39.4 183.6 L41.2 181.8 L43.1 180 L45 178.4 L46.9 177 L48.8 175.7 L50.6 174.6 L52.5 173.7 L54.4 172.9 L56.2 172.4 L58.1 172.1 L60 172 L61.9 172.1 L63.8 172.4 L65.6 172.9 L67.5 173.7 L69.4 174.6 L71.2 175.7 L73.1 177 L75 178.4 L76.9 180 L78.8 181.8 L80.6 183.6 L82.5 185.6 L84.4 187.6 L86.2 189.7 L88.1 191.8 L90 194 L91.9 196.2 L93.8 198.3 L95.6 200.4 L97.5 202.4 L99.4 204.4 L101.2 206.2 L103.1 208 L105 209.6 L106.9 211 L108.8 212.3 L110.6 213.4 L112.5 214.3 L114.4 215.1 L116.2 215.6 L118.1 215.9 L120 216 L121.9 215.9 L123.8 215.6 L125.6 215.1 L127.5 214.3 L129.4 213.4 L131.2 212.3 L133.1 211 L135 209.6 L136.9 208 L138.8 206.2 L140.6 204.4 L142.5 202.4 L144.4 200.4 L146.2 198.3 L148.1 196.2 L150 194 L151.9 191.8 L153.8 189.7 L155.6 187.6 L157.5 185.6 L159.4 183.6 L161.2 181.8 L163.1 180 L165 178.4 L166.9 177 L168.8 175.7 L170.6 174.6 L172.5 173.7 L174.4 172.9 L176.2 172.4 L178.1 172.1 L180 172 L181.9 172.1 L183.8 172.4 L185.6 172.9 L187.5 173.7 L189.4 174.6 L191.2 175.7 L193.1 177 L195 178.4 L196.9 180 L198.8 181.8 L200.6 183.6 L202.5 185.6 L204.4 187.6 L206.2 189.7 L208.1 191.8 L210 194 L211.9 196.2 L213.8 198.3 L215.6 200.4 L217.5 202.4 L219.4 204.4 L221.2 206.2 L223.1 208 L225 209.6 L226.9 211 L228.8 212.3 L230.6 213.4 L232.5 214.3 L234.4 215.1 L236.2 215.6 L238.1 215.9 L240 216 L241.9 215.9 L243.8 215.6 L245.6 215.1 L247.5 214.3 L249.4 213.4 L251.2 212.3 L253.1 211 L255 209.6 L256.9 208 L258.8 206.2 L260.6 204.4 L262.5 202.4 L264.4 200.4 L266.2 198.3 L268.1 196.2 L270 194 L271.9 191.8 L273.8 189.7 L275.6 187.6 L277.5 185.6 L279.4 183.6 L281.2 181.8 L283.1 180 L285 178.4 L286.9 177 L288.8 175.7 L290.6 174.6 L292.5 173.7 L294.4 172.9 L296.2 172.4 L298.1 172.1 L300 172 L301.9 172.1 L303.8 172.4 L305.6 172.9 L307.5 173.7 L309.4 174.6 L311.2 175.7 L313.1 177 L315 178.4 L316.9 180 L318.8 181.8 L320.6 183.6 L322.5 185.6 L324.4 187.6 L326.2 189.7 L328.1 191.8 L330 194" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M60 163 V169 M180 163 V169" fill="none" stroke="#0f172a" stroke-width="1"/><path d="M60 166 L180 166" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M180 166 L172 170 L172 162 Z" fill="#0f172a"/><path d="M60 166 L68 162 L68 170 Z" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="90" y="7">T</text><text x="380" y="42">en créneaux</text><text x="120" y="85">T</text><text x="380" y="120">triangulaire</text><text x="120" y="163">T</text><text x="380" y="198">sinusoïdale</text></g></svg>
:::

Sur l'écran, l'échelle horizontale est fixée par la **base de temps** (s, ms ou µs par division) : **T = nombre de divisions × base de temps**. On compte les divisions entre deux passages consécutifs de la trace par la même valeur **et dans le même sens** : deux maximums, deux minimums, ou deux passages par zéro en montant.

::: exemple Mesurer une période
1. Un signal sinusoïdal s'étale sur 4 divisions entre deux maximums.
2. La base de temps est 5 ms par division.
3. T = 4 × 5 = 20 ms, soit 0,020 s.
:::

::: piege
**Erreur : arrêter le compte au premier retour sur l'axe.** Entre un passage par zéro et le suivant, la trace repasse par la même valeur mais en sens contraire : une partie seulement du motif s'est écoulée.
:::

::: methode
**Pour plus de précision**, mesurer la durée t de n périodes, puis diviser : **T = t / n**.
:::

::: verifie À toi : plusieurs périodes (valeurs d'illustration)
Cinq périodes occupent 8 divisions, avec une base de temps de 10 ms par division. Que vaut T ?

---

t = 8 × 10 = 80 ms pour 5 périodes, donc T = 80 / 5 = 16 ms.
:::

::: retenir
Période T : plus petite durée de répétition ; T = divisions × base de temps.
:::

## 🔁 La fréquence

Sur un GBF, quand la période mesurée est 0,01 s, le bouton de réglage indique 100.
Que compte ce nombre 100 ?

::: definition
**Fréquence N** — nombre de périodes accomplies pendant une seconde. Son unité est le **hertz (Hz)** : un hertz est la fréquence d'un phénomène périodique dont la période est une seconde.
:::

En une seconde, N périodes de durée T se suivent : N × T = 1, d'où

**N = 1 / T** (N en Hz, T en s)

Les multiples sont 1 kHz = 10³ Hz, 1 MHz = 10⁶ Hz et 1 GHz = 10⁹ Hz. Il n'existe pas de sous-multiple du hertz : on écrit 0,05 Hz, ou mieux T = 20 s.

::: exemple De la trace à la fréquence
1. Un signal en créneaux a une période de 6 divisions, à 20 µs par division.
2. T = 6 × 20 = 120 µs = 1,20 × 10⁻⁴ s.
3. N = 1 / T = 1 / (1,20 × 10⁻⁴) ≈ 8 300 Hz, soit 8,3 kHz.
4. Vraisemblance : une période très courte donne bien une fréquence élevée.
:::

::: piege
**Erreur : calculer 1 / T sans convertir T en secondes.** 1 / 120 ne donne pas la fréquence en hertz. Convertir d'abord : 1 ms = 10⁻³ s, 1 µs = 10⁻⁶ s.
:::

::: propriete
**Sens de variation.** Plus la période est courte, plus la fréquence est élevée. Pour compter les périodes pendant une durée Δt, on multiplie : nombre = N × Δt.
:::

::: verifie À toi : retrouver la période
Une tension a une fréquence de 2,5 kHz. Que vaut sa période, en milliseconde ?

---

N = 2 500 Hz, donc T = 1 / N = 1 / 2 500 = 4,0 × 10⁻⁴ s = 0,40 ms.
:::

::: retenir
N = 1 / T : le hertz compte les périodes par seconde.
:::

## 📏 L'amplitude

Deux tensions peuvent avoir la même période et des traces de hauteurs très différentes.
Comment chiffrer la « hauteur » d'un signal ?

::: definition
**Amplitude Um** — valeur maximale des valeurs absolues de la tension. Elle s'écrit avec une lettre majuscule et se mesure en volt (V).
:::

L'échelle verticale est fixée par la **sensibilité verticale** (volts par division). On compte les divisions depuis l'axe central (ligne du zéro) jusqu'au point le plus éloigné : **Um = nombre de divisions × sensibilité verticale**.

::: figure Quand le signal n'est pas symétrique, l'amplitude est la plus grande des deux distances à l'axe
<svg viewBox="0 0 340 208"><title>Oscillogramme non symétrique : maximum à 3,2 divisions au-dessus de l'axe, minimum à 1,5 division au-dessous</title><rect x="30" y="8" width="240" height="192" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><path d="M54 8 V200 M78 8 V200 M102 8 V200 M126 8 V200 M150 8 V200 M174 8 V200 M198 8 V200 M222 8 V200 M246 8 V200 M30 32 H270 M30 56 H270 M30 80 H270 M30 104 H270 M30 128 H270 M30 152 H270 M30 176 H270" fill="none" stroke="#94a3b8" stroke-width="0.6"/><path d="M30 104 H270 M150 8 V200" fill="none" stroke="#0f172a" stroke-width="0.9"/><path d="M29.6 104 H270" fill="none" stroke="#0f172a" stroke-width="5" stroke-dasharray="0.8 4"/><path d="M150 7.6 V200" fill="none" stroke="#0f172a" stroke-width="5" stroke-dasharray="0.8 4"/><path d="M30 27.2 L31.6 28.4 L33.2 32.1 L34.8 38 L36.4 45.9 L38 55.4 L39.6 66.2 L41.2 77.7 L42.8 89.5 L44.4 101 L46 111.8 L47.6 121.3 L49.2 129.2 L50.8 135.1 L52.4 138.8 L54 140 L55.6 138.8 L57.2 135.1 L58.8 129.2 L60.4 121.3 L62 111.8 L63.6 101 L65.2 89.5 L66.8 77.7 L68.4 66.2 L70 55.4 L71.6 45.9 L73.2 38 L74.8 32.1 L76.4 28.4 L78 27.2 L79.6 28.4 L81.2 32.1 L82.8 38 L84.4 45.9 L86 55.4 L87.6 66.2 L89.2 77.7 L90.8 89.5 L92.4 101 L94 111.8 L95.6 121.3 L97.2 129.2 L98.8 135.1 L100.4 138.8 L102 140 L103.6 138.8 L105.2 135.1 L106.8 129.2 L108.4 121.3 L110 111.8 L111.6 101 L113.2 89.5 L114.8 77.7 L116.4 66.2 L118 55.4 L119.6 45.9 L121.2 38 L122.8 32.1 L124.4 28.4 L126 27.2 L127.6 28.4 L129.2 32.1 L130.8 38 L132.4 45.9 L134 55.4 L135.6 66.2 L137.2 77.7 L138.8 89.5 L140.4 101 L142 111.8 L143.6 121.3 L145.2 129.2 L146.8 135.1 L148.4 138.8 L150 140 L151.6 138.8 L153.2 135.1 L154.8 129.2 L156.4 121.3 L158 111.8 L159.6 101 L161.2 89.5 L162.8 77.7 L164.4 66.2 L166 55.4 L167.6 45.9 L169.2 38 L170.8 32.1 L172.4 28.4 L174 27.2 L175.6 28.4 L177.2 32.1 L178.8 38 L180.4 45.9 L182 55.4 L183.6 66.2 L185.2 77.7 L186.8 89.5 L188.4 101 L190 111.8 L191.6 121.3 L193.2 129.2 L194.8 135.1 L196.4 138.8 L198 140 L199.6 138.8 L201.2 135.1 L202.8 129.2 L204.4 121.3 L206 111.8 L207.6 101 L209.2 89.5 L210.8 77.7 L212.4 66.2 L214 55.4 L215.6 45.9 L217.2 38 L218.8 32.1 L220.4 28.4 L222 27.2 L223.6 28.4 L225.2 32.1 L226.8 38 L228.4 45.9 L230 55.4 L231.6 66.2 L233.2 77.7 L234.8 89.5 L236.4 101 L238 111.8 L239.6 121.3 L241.2 129.2 L242.8 135.1 L244.4 138.8 L246 140 L247.6 138.8 L249.2 135.1 L250.8 129.2 L252.4 121.3 L254 111.8 L255.6 101 L257.2 89.5 L258.8 77.7 L260.4 66.2 L262 55.4 L263.6 45.9 L265.2 38 L266.8 32.1 L268.4 28.4 L270 27.2" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><path d="M30 27.2 H270 M30 140 H270" fill="none" stroke="#0f172a" stroke-width="1" stroke-dasharray="5 4"/><path d="M284 104 L284 27.2" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M284 27.2 L288 35.2 L280 35.2 Z" fill="#0f172a"/><path d="M284 104 L284 140" fill="none" stroke="#94a3b8" stroke-width="1.8"/><path d="M284 140 L280 132 L288 132 Z" fill="#94a3b8"/><path d="M270 104 H290" fill="none" stroke="#0f172a" stroke-width="1"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="311" y="62">Um</text><text x="311" y="76">3,2 div</text><text x="311" y="126">1,5 div</text></g></svg>
:::

::: exemple Deux lectures (valeurs d'illustration)
1. Une sinusoïde monte de 2,4 divisions au-dessus de l'axe, à 5 V par division : Um = 2,4 × 5 = 12 V.
2. Le signal de la figure monte à 3,2 divisions et descend à 1,5 division, à 1 V par division.
3. Les valeurs absolues sont 3,2 V et 1,5 V : Um = 3,2 V.
:::

::: piege
**Erreur : mesurer du creux au sommet.** Cela donne la hauteur totale, le double de Um pour un signal symétrique. On part toujours de la ligne du zéro.
:::

::: propriete
**Réglage et signal.** Changer la sensibilité ou la base de temps change le dessin à l'écran, pas la tension : Um et T restent les mêmes.
:::

::: verifie À toi : un signal dissymétrique (valeurs d'illustration)
Une trace monte à 1 division au-dessus de l'axe et descend à 2,5 divisions au-dessous, à 2 V par division. Que vaut Um ?

---

La plus grande distance à l'axe est 2,5 divisions : Um = 2,5 × 2 = 5,0 V.
:::

::: retenir
Um : plus grande valeur absolue de la tension, lue depuis la ligne du zéro.
:::

## ↕️ La tension alternative et la sinusoïde

Certaines tensions périodiques passent alternativement au-dessus et au-dessous de l'axe.
Suffit-il de changer de signe pour être « alternative » ?

::: definition
**Alternance** — variations d'une tension périodique entre deux passages consécutifs par zéro. Une période comporte une alternance positive et une alternance négative.
**Tension alternative** — tension périodique dont l'aire délimitée par la courbe u(t) et l'axe des temps est la même à chaque alternance.
:::

::: figure Comparer les aires : égales à gauche (tension alternative), différentes à droite
<svg viewBox="0 0 340 170"><title>Comparaison des aires : à gauche deux aires égales, à droite deux aires différentes</title><rect x="14" y="46" width="22" height="44" fill="#0f6e56" opacity="0.25"/><rect x="36" y="90" width="44" height="22" fill="#0f6e56" opacity="0.12"/><rect x="80" y="46" width="22" height="44" fill="#0f6e56" opacity="0.25"/><rect x="102" y="90" width="44" height="22" fill="#0f6e56" opacity="0.12"/><path d="M14 20 V130 M36 20 V130 M58 20 V130 M80 20 V130 M102 20 V130 M124 20 V130 M146 20 V130 M14 112 H146 M14 68 H146 M14 46 H146 M14 24 H146" fill="none" stroke="#94a3b8" stroke-width="0.5"/><path d="M14 90 L14 46 L36 46 L36 112 L80 112 L80 46 L102 46 L102 112 L146 112 L146 90" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M14 90 L156 90" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M156 90 L148 94 L148 86 Z" fill="#0f172a"/><rect x="186" y="24" width="44" height="66" fill="#0f6e56" opacity="0.25"/><rect x="230" y="90" width="44" height="22" fill="#0f6e56" opacity="0.12"/><path d="M186 20 V130 M208 20 V130 M230 20 V130 M252 20 V130 M274 20 V130 M186 112 H274 M186 68 H274 M186 46 H274 M186 24 H274" fill="none" stroke="#94a3b8" stroke-width="0.5"/><path d="M186 90 L186 24 L230 24 L230 112 L274 112 L274 90" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M186 90 L284 90" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M284 90 L276 94 L276 86 Z" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="80" y="147">aires : 2 et 2</text><text x="80" y="163">alternative</text><text x="230" y="147">aires : 6 et 2</text><text x="230" y="163">non alternative</text></g></svg>
:::

La **tension sinusoïdale** est une tension alternative, symétrique, caractérisée par Um et par N (ou T) :

**u(t) = Um × sin θ**, avec θ qui croît proportionnellement au temps et augmente de 360° (2π rad) à chaque période : θ = 360° × t / T, quand la tension est nulle et croissante à t = 0.

::: figure La sinusoïde sur une période, avec l'angle θ aux instants remarquables
<svg viewBox="0 0 340 224"><title>Une période de la tension sinusoïdale : maximum au quart, zéro au milieu, minimum aux trois quarts</title><path d="M44 100 L330 100" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M330 100 L322 104 L322 96 Z" fill="#0f172a"/><path d="M44 185 L44 16" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M44 16 L48 24 L40 24 Z" fill="#0f172a"/><path d="M44 38 H314 M44 162 H314" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/><path d="M44 100 L46.2 96.8 L48.5 93.5 L50.8 90.3 L53 87.1 L55.2 84 L57.5 80.8 L59.8 77.8 L62 74.8 L64.2 71.9 L66.5 69 L68.8 66.2 L71 63.6 L73.2 61 L75.5 58.5 L77.8 56.2 L80 53.9 L82.2 51.8 L84.5 49.8 L86.8 48 L89 46.3 L91.2 44.8 L93.5 43.4 L95.8 42.1 L98 41 L100.2 40.1 L102.5 39.4 L104.8 38.8 L107 38.3 L109.2 38.1 L111.5 38 L113.8 38.1 L116 38.3 L118.2 38.8 L120.5 39.4 L122.8 40.1 L125 41 L127.2 42.1 L129.5 43.4 L131.8 44.8 L134 46.3 L136.2 48 L138.5 49.8 L140.8 51.8 L143 53.9 L145.2 56.2 L147.5 58.5 L149.8 61 L152 63.6 L154.2 66.2 L156.5 69 L158.8 71.9 L161 74.8 L163.2 77.8 L165.5 80.8 L167.8 84 L170 87.1 L172.2 90.3 L174.5 93.5 L176.8 96.8 L179 100 L181.2 103.2 L183.5 106.5 L185.8 109.7 L188 112.9 L190.2 116 L192.5 119.2 L194.8 122.2 L197 125.2 L199.2 128.1 L201.5 131 L203.8 133.8 L206 136.4 L208.2 139 L210.5 141.5 L212.8 143.8 L215 146.1 L217.2 148.2 L219.5 150.2 L221.8 152 L224 153.7 L226.2 155.2 L228.5 156.6 L230.8 157.9 L233 159 L235.2 159.9 L237.5 160.6 L239.8 161.2 L242 161.7 L244.2 161.9 L246.5 162 L248.8 161.9 L251 161.7 L253.2 161.2 L255.5 160.6 L257.8 159.9 L260 159 L262.2 157.9 L264.5 156.6 L266.8 155.2 L269 153.7 L271.2 152 L273.5 150.2 L275.8 148.2 L278 146.1 L280.2 143.8 L282.5 141.5 L284.8 139 L287 136.4 L289.2 133.8 L291.5 131 L293.8 128.1 L296 125.2 L298.2 122.2 L300.5 119.2 L302.8 116 L305 112.9 L307.2 109.7 L309.5 106.5 L311.8 103.2 L314 100" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M111.5 96 V104" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M111.5 180 V188" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M179 96 V104" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M179 180 V188" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M246.5 96 V104" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M246.5 180 V188" fill="none" stroke="#94a3b8" stroke-width="1"/><path d="M314 96 V104" fill="none" stroke="#0f172a" stroke-width="1.2"/><path d="M314 180 V188" fill="none" stroke="#94a3b8" stroke-width="1"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="24" y="42">Um</text><text x="22" y="166">−Um</text><text x="58" y="20">u</text><text x="328" y="92">t</text><text x="111.5" y="201">T/4</text><text x="111.5" y="216">θ = 90°</text><text x="179" y="201">T/2</text><text x="179" y="216">θ = 180°</text><text x="246.5" y="201">3T/4</text><text x="246.5" y="216">θ = 270°</text><text x="314" y="201">T</text><text x="314" y="216">θ = 360°</text></g></svg>
:::

::: exemple Aires et sinusoïde
1. Aires en carreaux : palier +2 pendant 1 division, puis −1 pendant 2 divisions : 2 et 2, la tension est alternative, bien que les paliers n'aient pas la même forme.
2. Palier +3 pendant 2 divisions, puis −1 pendant 2 divisions : 6 et 2, la tension n'est pas alternative.
3. Sinusoïde Um = 10 V, T = 10 s, à t = 2 s : θ = 360 × 2 / 10 = 72°, u = 10 × sin 72° ≈ 9,5 V.
:::

::: piege
**Erreur : appeler « alternative » toute tension variable ou périodique.** Une tension toujours positive n'a pas d'alternance négative. **Autre erreur :** croire que toute alternative est sinusoïdale : des créneaux ou un triangle peuvent l'être aussi.
:::

::: propriete
**La symétrie suffit, sans être nécessaire.** Deux alternances de même forme ont des aires égales. Deux alternances de formes différentes peuvent aussi avoir des aires égales : on compare les aires, ni les hauteurs ni les durées seules.
:::

::: verifie À toi : alternative ou non ? (valeurs d'illustration)
Une tension vaut +4 V pendant 1 ms, puis −2 V pendant 2 ms, et recommence.

---

Aires : 4 × 1 = 4 et 2 × 2 = 4 (en V·ms). Elles sont égales : la tension est alternative.
:::

::: retenir
Alternative : aires égales pour les deux alternances ; sinusoïdale : u = Um × sin θ.
:::

## 🎚️ La tension efficace

Sur la sortie alternative « 6 V » d'un générateur de laboratoire, à 50 Hz, le voltmètre lit environ 6 V, mais l'oscilloscope montre une amplitude de 8,5 V environ.
Lequel des deux se trompe ? Aucun : ils ne mesurent pas la même chose.

::: definition
**Tension efficace U** — la valeur efficace d'une tension alternative est égale à la valeur de la tension continue qui produirait la même puissance Joule dans un même conducteur ohmique. Pour une tension sinusoïdale, un voltmètre réglé sur alternatif (**ACV**) mesure U, en volt ; pour une autre forme, il faut un voltmètre conçu pour cela, dit « efficace vrai ».
:::

Pour une tension **sinusoïdale**, le rapport Um / U est constant, très proche de 1,41 :

**Um = U × √2**, ou **U = Um / √2**

::: figure La valeur efficace U est plus petite que l'amplitude Um
<svg viewBox="0 0 360 196"><title>Tension sinusoïdale d'amplitude Um et, en tirets, la valeur efficace U à environ 71 % de Um</title><path d="M44 105 L310 105" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M310 105 L302 109 L302 101 Z" fill="#0f172a"/><path d="M44 190 L44 16" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M44 16 L48 24 L40 24 Z" fill="#0f172a"/><path d="M44 105 L46.1 97.7 L48.2 90.4 L50.2 83.4 L52.3 76.5 L54.4 70 L56.5 63.9 L58.6 58.2 L60.7 53 L62.8 48.4 L64.8 44.4 L66.9 41.1 L69 38.4 L71.1 36.5 L73.2 35.4 L75.2 35 L77.3 35.4 L79.4 36.5 L81.5 38.4 L83.6 41.1 L85.7 44.4 L87.8 48.4 L89.8 53 L91.9 58.2 L94 63.9 L96.1 70 L98.2 76.5 L100.2 83.4 L102.3 90.4 L104.4 97.7 L106.5 105 L108.6 112.3 L110.7 119.6 L112.8 126.6 L114.8 133.5 L116.9 140 L119 146.1 L121.1 151.8 L123.2 157 L125.2 161.6 L127.3 165.6 L129.4 168.9 L131.5 171.6 L133.6 173.5 L135.7 174.6 L137.8 175 L139.8 174.6 L141.9 173.5 L144 171.6 L146.1 168.9 L148.2 165.6 L150.2 161.6 L152.3 157 L154.4 151.8 L156.5 146.1 L158.6 140 L160.7 133.5 L162.8 126.6 L164.8 119.6 L166.9 112.3 L169 105 L171.1 97.7 L173.2 90.4 L175.2 83.4 L177.3 76.5 L179.4 70 L181.5 63.9 L183.6 58.2 L185.7 53 L187.8 48.4 L189.8 44.4 L191.9 41.1 L194 38.4 L196.1 36.5 L198.2 35.4 L200.2 35 L202.3 35.4 L204.4 36.5 L206.5 38.4 L208.6 41.1 L210.7 44.4 L212.8 48.4 L214.8 53 L216.9 58.2 L219 63.9 L221.1 70 L223.2 76.5 L225.2 83.4 L227.3 90.4 L229.4 97.7 L231.5 105 L233.6 112.3 L235.7 119.6 L237.8 126.6 L239.8 133.5 L241.9 140 L244 146.1 L246.1 151.8 L248.2 157 L250.2 161.6 L252.3 165.6 L254.4 168.9 L256.5 171.6 L258.6 173.5 L260.7 174.6 L262.8 175 L264.8 174.6 L266.9 173.5 L269 171.6 L271.1 168.9 L273.2 165.6 L275.2 161.6 L277.3 157 L279.4 151.8 L281.5 146.1 L283.6 140 L285.7 133.5 L287.8 126.6 L289.8 119.6 L291.9 112.3 L294 105" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M44 35 H294" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M44 55.5 H294" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="9 4"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="22" y="36">Um</text><text x="22" y="59.5">U</text><text x="58" y="20">u</text><text x="316" y="97">t</text><text x="325" y="59.5">0,71 Um</text></g></svg>
:::

Une lampe « 6 V » alimentée par une tension sinusoïdale de U = 6 V, à 50 Hz, brille normalement (amplitude ≈ 8,46 V). Avec 6 V **continus**, un détecteur de lumière placé à la même distance donne la même indication : même température du filament, même puissance Joule.

::: exemple Retrouver le voltmètre
1. L'oscilloscope donne Um = 8,5 V pour une sinusoïde.
2. U = Um / √2 = 8,5 / 1,414 ≈ 6,0 V.
3. C'est bien l'indication du multimètre en ACV.
:::

::: piege
**Erreur : appliquer √2 à un signal quelconque.** Le rapport Um / U vaut √2 pour la seule sinusoïde : il vaut **1** pour une tension en créneaux et **√3** (environ 1,73) pour une tension triangulaire. Il n'est jamais inférieur à 1.
:::

::: propriete
**Ordre des grandeurs.** U ne dépasse jamais Um. En continu (voltmètre sur **DCV**), la notion d'amplitude n'a pas d'utilité : la tension garde une seule valeur.
:::

::: verifie À toi : l'amplitude cachée (valeurs d'illustration)
Un voltmètre indique 10 V pour une tension sinusoïdale. Que vaut Um ?

---

Um = U × √2 = 10 × 1,414 ≈ 14,1 V.
:::

::: retenir
Sinusoïde : Um = U√2 ; U est la tension continue équivalente pour l'effet Joule.
:::

## 🧲 Produire une tension alternative

Sur une bicyclette, une petite génératrice posée contre la roue allume le phare. Démontée, elle montre un aimant et une bobine.
Comment un aimant qui tourne peut-il donner une tension ?

::: definition
**Alternateur** — machine qui fournit une tension alternative : quand un aimant est mis en rotation à proximité d'une bobine, une tension alternative apparaît aux bornes de la bobine.
:::

::: figure Aimant tournant devant une bobine : l'oscilloscope montre une tension alternative
<svg viewBox="0 0 340 176"><title>Un aimant tourne devant une bobine dont les bornes sont reliées à un oscilloscope</title><circle cx="70" cy="95" r="46" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><rect x="28" y="83" width="42" height="24" fill="#0f6e56" opacity="0.25" stroke="#0f172a" stroke-width="1.6"/><rect x="70" y="83" width="42" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="70" cy="95" r="4" fill="#0f172a"/><path d="M45 46 Q70 32 100 47" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M100 47 L91.1 47 L94.6 39.8 Z" fill="#0f172a"/><ellipse cx="145" cy="95" rx="6" ry="26" fill="none" stroke="#0f172a" stroke-width="1.6"/><ellipse cx="154" cy="95" rx="6" ry="26" fill="none" stroke="#0f172a" stroke-width="1.6"/><ellipse cx="163" cy="95" rx="6" ry="26" fill="none" stroke="#0f172a" stroke-width="1.6"/><ellipse cx="172" cy="95" rx="6" ry="26" fill="none" stroke="#0f172a" stroke-width="1.6"/><ellipse cx="181" cy="95" rx="6" ry="26" fill="none" stroke="#0f172a" stroke-width="1.6"/><ellipse cx="190" cy="95" rx="6" ry="26" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M145 69 V30 H250 V75 H262 M190 121 V150 H250 V115 H262" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="262" y="60" width="66" height="70" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M270 95 L270.5 92.7 L271 90.5 L271.5 88.4 L272 86.3 L272.5 84.4 L273 82.7 L273.5 81.1 L274 79.8 L274.5 78.7 L275 77.9 L275.5 77.3 L276 77 L276.5 77 L277 77.3 L277.5 77.9 L278 78.7 L278.5 79.8 L279 81.1 L279.5 82.7 L280 84.4 L280.5 86.3 L281 88.4 L281.5 90.5 L282 92.7 L282.5 95 L283 97.3 L283.5 99.5 L284 101.6 L284.5 103.7 L285 105.6 L285.5 107.3 L286 108.9 L286.5 110.2 L287 111.3 L287.5 112.1 L288 112.7 L288.5 113 L289 113 L289.5 112.7 L290 112.1 L290.5 111.3 L291 110.2 L291.5 108.9 L292 107.3 L292.5 105.6 L293 103.7 L293.5 101.6 L294 99.5 L294.5 97.3 L295 95 L295.5 92.7 L296 90.5 L296.5 88.4 L297 86.3 L297.5 84.4 L298 82.7 L298.5 81.1 L299 79.8 L299.5 78.7 L300 77.9 L300.5 77.3 L301 77 L301.5 77 L302 77.3 L302.5 77.9 L303 78.7 L303.5 79.8 L304 81.1 L304.5 82.7 L305 84.4 L305.5 86.3 L306 88.4 L306.5 90.5 L307 92.7 L307.5 95 L308 97.3 L308.5 99.5 L309 101.6 L309.5 103.7 L310 105.6 L310.5 107.3 L311 108.9 L311.5 110.2 L312 111.3 L312.5 112.1 L313 112.7 L313.5 113 L314 113 L314.5 112.7 L315 112.1 L315.5 111.3 L316 110.2 L316.5 108.9 L317 107.3 L317.5 105.6 L318 103.7 L318.5 101.6 L319 99.5 L319.5 97.3 L320 95" fill="none" stroke="#0f6e56" stroke-width="2"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="49" y="99">N</text><text x="91" y="99">S</text><text x="70" y="168">aimant tournant</text><text x="170" y="168">bobine</text><text x="295" y="148">oscilloscope</text></g></svg>
:::

La fréquence et l'amplitude de la tension dépendent de la vitesse de rotation. La génératrice de bicyclette est un alternateur ; sa tension est alternative mais **pas sinusoïdale**. Les gros alternateurs (voiture, centrales) remplacent l'aimant permanent par des **électro-aimants** : des bobines à noyau de fer parcourues par un courant continu, qui en fait des aimants. Leur ensemble mobile est le **rotor** ; l'ensemble des bobines fixes, où apparaît la tension alternative, est le **stator**. Le symbole de l'alternateur est un cercle marqué G et ~. Un GBF, lui, n'a aucune pièce mobile : des circuits électroniques produisent sa tension.

::: exemple Observer l'effet de la vitesse (valeurs d'illustration)
1. L'aimant tourne lentement : un motif s'étale sur 4 divisions à 10 ms par division, T = 40 ms et N = 25 Hz.
2. L'aimant tourne plus vite : le motif se resserre, sa période diminue, donc la fréquence augmente.
3. Les crêtes montent aussi : l'amplitude augmente avec la vitesse.
:::

::: piege
**Erreur : croire que seule la fréquence change avec la vitesse.** L'amplitude dépend aussi de la vitesse de rotation.
:::

::: propriete
**Rôles interchangeables.** On peut aussi faire tourner la bobine devant un aimant fixe ; il faut alors résoudre le problème des contacts mobiles. Les bobines du rotor d'un gros alternateur, elles, reçoivent un courant continu.
:::

::: verifie À toi : nommer les parties d'un gros alternateur
Quelle partie porte les électro-aimants mobiles, et dans laquelle recueille-t-on la tension alternative ?

---

Les électro-aimants forment le rotor ; la tension alternative apparaît dans les bobines fixes du stator.
:::

::: retenir
Aimant (ou électro-aimant) qui tourne devant des bobines : tension alternative ; rotor mobile, stator fixe.
:::

## ⚡ Le courant alternatif

On alimente en série un ampèremètre à zéro central, un résistor R et deux diodes électroluminescentes (**LED**) montées en parallèle et **tête-bêche** (en sens opposés). Une LED ne s'allume que pour un courant dans son sens passant.
Que fait le courant quand la tension est alternative ?

::: definition
**Courant alternatif** — courant qui circule dans le circuit tantôt dans un sens, tantôt dans l'autre. Les porteurs de charge ont un mouvement d'**oscillation** autour d'une position moyenne : ils vont et viennent « sur place ».
**Intensité efficace I** — valeur de l'intensité continue qui produirait la même puissance Joule dans un même conducteur ohmique. Elle se mesure en ampère (A), avec un ampèremètre pour courant alternatif (**ACA**).
:::

::: figure Les deux LED tête-bêche laissent passer le courant chacune dans un sens
<svg viewBox="0 0 370 190"><title>Circuit en alternatif : GBF, ampèremètre, résistor R, puis deux LED en parallèle et tête-bêche</title><path d="M40 74 V40 H95 M125 40 H175 M235 40 H290 V70 M290 150 V180 H40 V106" fill="none" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="90" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M31 90 Q35.5 82 40 90 T49 90" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="110" cy="40" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="175" y="29" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M260 70 H320 M260 150 H320 M290 70 H260 M260 70 V150 M320 70 V150" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M251 100 H269 L260 116 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><path d="M251 116 H269" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M311 118 H329 L320 102 Z" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><path d="M311 102 H329" fill="none" stroke="#0f172a" stroke-width="2.4"/><path d="M243 104 L230 95" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M230 95 L238.9 96.3 L234.3 102.8 Z" fill="#0f6e56"/><path d="M243 116 L230 107" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M230 107 L238.9 108.3 L234.3 114.8 Z" fill="#0f6e56"/><path d="M334 104 L347 95" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M347 95 L342.7 102.8 L338.1 96.3 Z" fill="#0f6e56"/><path d="M334 116 L347 107" fill="none" stroke="#0f6e56" stroke-width="1.4"/><path d="M347 107 L342.7 114.8 L338.1 108.3 Z" fill="#0f6e56"/><circle cx="290" cy="70" r="3" fill="#0f172a"/><circle cx="290" cy="150" r="3" fill="#0f172a"/><g font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="40" y="126">GBF</text><text x="110" y="45">A</text><text x="205" y="70">R</text><text x="236" y="140">LED 1</text><text x="344" y="140">LED 2</text></g></svg>
:::

Avec un GBF à quelques hertz, les LED s'allument à tour de rôle, à chaque alternance, et l'aiguille oscille entre Im et −Im (Im : amplitude de l'intensité). Au-delà de 15 à 20 Hz, les deux semblent allumées en continu. L'ampèremètre réglé sur continu (**ADC**) reste alors immobile sur 0 ; réglé sur ACA, il indique l'intensité efficace, positive.

À chaque instant, la loi d'Ohm d'un conducteur ohmique est vérifiée : **u(t) = R × i(t)**, donc Um = R × Im. Avec les valeurs efficaces : **U = R × I**, quelle que soit la fréquence. Pour une intensité sinusoïdale, **Im = I × √2**. Comme cette loi est vraie à chaque instant, les résistances de conducteurs ohmiques associés se groupent comme en continu (en série, R = R₁ + R₂). La puissance dégagée par effet Joule est **𝒫 = U × I** (valeurs efficaces), d'où aussi 𝒫 = R × I² = U² / R. L'énergie pendant une durée Δt reste E = 𝒫 × Δt.

::: exemple Un résistor sous tension sinusoïdale (valeurs d'illustration)
R = 100 Ω, U = 6,0 V efficaces.
1. I = U / R = 6,0 / 100 = 0,060 A.
2. Im = I × √2 ≈ 0,085 A : l'intensité varie entre −85 mA et +85 mA.
3. 𝒫 = U × I = 6,0 × 0,060 = 0,36 W.
:::

::: piege
**Erreur : calculer la puissance avec les maximums.** Um × Im donne le double de 𝒫 pour une sinusoïde. On utilise U et I, les valeurs efficaces.
:::

::: propriete
**Notation.** Les grandeurs efficaces s'écrivent en majuscules, U et I, comme en continu ; les valeurs à l'instant t en minuscules, u et i.
:::

::: verifie À toi : d'un maximum à une tension (valeurs d'illustration)
Une intensité sinusoïdale d'amplitude 0,28 A traverse un résistor de 50 Ω. Que valent I et U ?

---

I = 0,28 / 1,414 ≈ 0,20 A, puis U = R × I = 50 × 0,20 ≈ 10 V.
:::

::: retenir
Courant alternatif : porteurs qui oscillent ; pour un résistor, U = R × I et 𝒫 = U × I avec les valeurs efficaces.
:::

> 🏆 Tu sais lire une tension sur un écran, distinguer amplitude et valeur efficace, et calculer avec un courant qui change de sens.
