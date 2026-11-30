# 🧲 Mouvement dans un champ magnétique uniforme — de la déviation d'un faisceau d'électrons au spectrographe de masse

> 💡 «Un champ magnétique ne donne jamais de vitesse à une particule : il ne fait que la courber. Savoir lire cette courbure, c'est savoir peser un ion.»

Dans l'ampoule d'un tube de Crookes, un faisceau d'électrons s'incurve dès qu'on approche un aimant ; dans un spectrographe de masse, des ions de masses différentes se séparent sur une plaque. Huit notions te mènent de l'expérience à l'instrument : la déviation d'un faisceau par un champ, la direction et le sens de la force de Lorentz, sa valeur, le mouvement plan et uniforme, le rayon du cercle, la période, la déviation et la déflexion, puis le spectrographe de masse. On suppose acquis : le champ magnétique et la règle des trois doigts (chapitres 2 et 3), la deuxième loi de Newton (chapitre 7), la tension accélératrice (chapitre précédent) et le fait que les particules ont une charge et une masse.

## 🔵 Un champ magnétique dévie un faisceau d'électrons

Une ampoule de verre contient de la vapeur de mercure très raréfiée. Un canon à électrons y envoie un faisceau : en heurtant les atomes du gaz, les électrons le font briller en bleu, et la trajectoire se voit à l'œil. L'ampoule, qu'on peut faire tourner, est placée entre deux bobines qui créent un champ magnétique uniforme. On change la direction de la vitesse initiale v⃗₀ par rapport à B⃗, puis la valeur du champ.
Selon la direction de v⃗₀, que devient le faisceau ?

::: definition
**Bobines de Helmholtz** — Ce sont deux bobines circulaires de même rayon R, de même axe, placées à la distance R l'une de l'autre et traversées par des courants continus de même sens et de même intensité I. Entre elles, elles produisent un **champ magnétique uniforme** B⃗, dont la valeur est proportionnelle à I.
:::

::: figure À gauche, la vitesse v₀ du faisceau (flèche bleue) est parallèle aux lignes de champ (flèches vertes) et le faisceau reste rectiligne ; à droite, le champ est entrant (⊗), la vitesse v₀ lui est perpendiculaire et le faisceau décrit un cercle
<svg viewBox="0 0 340 196"><title>À gauche, faisceau parallèle aux lignes de champ et rectiligne ; à droite, champ entrant et faisceau circulaire</title><rect x="8" y="22" width="152" height="150" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><rect x="180" y="22" width="152" height="150" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="22" y1="45" x2="139" y2="45" stroke="#0f6e56" stroke-width="1.8"/><polygon points="146,45 139,48.5 139,41.5" fill="#0f6e56"/><line x1="22" y1="70" x2="139" y2="70" stroke="#0f6e56" stroke-width="1.8"/><polygon points="146,70 139,73.5 139,66.5" fill="#0f6e56"/><line x1="22" y1="120" x2="139" y2="120" stroke="#0f6e56" stroke-width="1.8"/><polygon points="146,120 139,123.5 139,116.5" fill="#0f6e56"/><line x1="22" y1="145" x2="139" y2="145" stroke="#0f6e56" stroke-width="1.8"/><polygon points="146,145 139,148.5 139,141.5" fill="#0f6e56"/><text x="30" y="40" text-anchor="start" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="18" y1="95" x2="136" y2="95" stroke="#2563eb" stroke-width="3.2"/><polygon points="146,95 136,100 136,90" fill="#2563eb"/><text x="84" y="88" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><text x="84" y="188" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀ ∥ B : faisceau rectiligne</text><circle cx="196" cy="44" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="40.1" x2="199.8" y2="47.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="47.9" x2="199.8" y2="40.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="220" cy="44" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="40.1" x2="223.8" y2="47.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="47.9" x2="223.8" y2="40.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="244" cy="44" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="40.1" x2="247.8" y2="47.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="47.9" x2="247.8" y2="40.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268" cy="44" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="40.1" x2="271.9" y2="47.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="47.9" x2="271.9" y2="40.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="292" cy="44" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="40.1" x2="295.9" y2="47.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="47.9" x2="295.9" y2="40.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="44" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="40.1" x2="319.9" y2="47.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="47.9" x2="319.9" y2="40.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="68" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="64.2" x2="199.8" y2="71.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="71.8" x2="199.8" y2="64.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="220" cy="68" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="64.2" x2="223.8" y2="71.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="71.8" x2="223.8" y2="64.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="244" cy="68" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="64.2" x2="247.8" y2="71.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="71.8" x2="247.8" y2="64.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268" cy="68" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="64.2" x2="271.9" y2="71.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="71.8" x2="271.9" y2="64.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="292" cy="68" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="64.2" x2="295.9" y2="71.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="71.8" x2="295.9" y2="64.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="68" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="64.2" x2="319.9" y2="71.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="71.8" x2="319.9" y2="64.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="88.2" x2="199.8" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="95.8" x2="199.8" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="220" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="88.2" x2="223.8" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="95.8" x2="223.8" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="244" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="88.2" x2="247.8" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="95.8" x2="247.8" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="88.2" x2="271.9" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="95.8" x2="271.9" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="292" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="88.2" x2="295.9" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="95.8" x2="295.9" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="88.2" x2="319.9" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="95.8" x2="319.9" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="116" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="112.2" x2="199.8" y2="119.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="119.8" x2="199.8" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="220" cy="116" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="112.2" x2="223.8" y2="119.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="119.8" x2="223.8" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="244" cy="116" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="112.2" x2="247.8" y2="119.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="119.8" x2="247.8" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268" cy="116" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="112.2" x2="271.9" y2="119.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="119.8" x2="271.9" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="292" cy="116" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="112.2" x2="295.9" y2="119.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="119.8" x2="295.9" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="116" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="112.2" x2="319.9" y2="119.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="119.8" x2="319.9" y2="112.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="136.2" x2="199.8" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="192.2" y1="143.8" x2="199.8" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="220" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="136.2" x2="223.8" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="216.2" y1="143.8" x2="223.8" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="244" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="136.2" x2="247.8" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="240.2" y1="143.8" x2="247.8" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="136.2" x2="271.9" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="264.1" y1="143.8" x2="271.9" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="292" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="136.2" x2="295.9" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="288.1" y1="143.8" x2="295.9" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="136.2" x2="319.9" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="312.1" y1="143.8" x2="319.9" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="256" cy="100" r="40" fill="none" stroke="#b45309" stroke-width="2.6"/><line x1="222" y1="60" x2="254" y2="60" stroke="#2563eb" stroke-width="3.2"/><polygon points="264,60 254,65 254,55" fill="#2563eb"/><text x="242" y="52" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><text x="256" y="188" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀ ⟂ B : faisceau circulaire</text><text x="196" y="38" text-anchor="start" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, les flèches vertes et les symboles ⊗ montrent B⃗ ; la flèche bleue montre v⃗₀, et la courbe orange la trajectoire observée.

::: exemple Lire les observations de l'ampoule

Valeurs d'illustration : on garde le même faisceau d'électrons, seules la direction de v⃗₀ et l'intensité I du courant changent.

1. On oriente v⃗₀ parallèlement à B⃗ : la trajectoire reste une droite. Le champ n'a alors aucun effet sur le faisceau.
2. On oriente v⃗₀ perpendiculairement à B⃗ : la trajectoire s'incurve, tout en restant dans un plan perpendiculaire à B⃗.
3. On augmente I, donc B (proportionnel à I) : la courbure grandit. Avec un champ assez intense, la trajectoire se referme en un cercle.
4. On incline v⃗₀ d'un angle aigu θ sur B⃗ : le faisceau s'enroule autour des lignes de champ, c'est une hélice circulaire. Ce cas n'est qu'observé : la suite du chapitre étudie seulement v⃗₀ perpendiculaire à B⃗.
5. Conclusion : le champ dévie les électrons quand leur vitesse n'est pas parallèle à B⃗.

:::

::: piege
**Erreur : croire qu'un champ magnétique dévie un faisceau quelle que soit la direction de sa vitesse.** L'erreur tente parce qu'un champ « agit » sur tout ce qui passe. Or, au pas 1, le faisceau parallèle à B⃗ ne dévie pas : seule une vitesse non parallèle au champ est déviée.
:::

::: propriete
**Condition de déviation** — Un champ magnétique uniforme dévie une particule chargée en mouvement lorsque sa vitesse n'est pas parallèle à B⃗. Cas limite : si v⃗₀ est parallèle à B⃗, la trajectoire est rectiligne et le faisceau n'est pas dévié.
:::

::: verifie À toi : l'ampoule qu'on tourne
On tourne l'ampoule pour mettre le faisceau d'abord parallèle aux lignes de champ, puis perpendiculaire. Que voit-on dans chaque position ?

---

Parallèle à B⃗ : le faisceau reste rectiligne, car le champ n'agit pas. Perpendiculaire à B⃗ : il s'incurve dans un plan perpendiculaire à B⃗, et devient un cercle si le champ est assez intense. La déviation dépend donc de la direction de v⃗₀ par rapport à B⃗.
:::

::: retenir
Un champ magnétique uniforme dévie un faisceau de particules chargées dont la vitesse n'est pas parallèle à B⃗ ; si v⃗₀ est parallèle à B⃗, le faisceau reste rectiligne.
:::

## 🖐️ La force de Lorentz : direction et sens

Quand le faisceau s'incurve, la direction de sa vitesse change : une force agit donc sur les électrons. Ni la pesanteur, ni un contact n'y suffisent ; la force vient du champ magnétique et ne s'exerce que sur une particule chargée en mouvement.
Dans quelle direction et dans quel sens cette force s'exerce-t-elle ?

::: definition
**Force de Lorentz** — La force magnétique F⃗m qu'un champ magnétique B⃗ exerce sur une particule de charge q animée de la vitesse v⃗ s'appelle **force de Lorentz**. Sa **direction** est perpendiculaire au plan formé par v⃗ et B⃗. Son **sens** est donné par la règle des trois doigts de la main droite, pouce, index et majeur étant orthogonaux deux à deux : le pouce suit le vecteur q v⃗, c'est-à-dire le sens de v⃗ si q > 0 et le sens contraire si q < 0 ; l'index suit B⃗ ; le majeur donne F⃗m.
:::

::: figure Dans un champ sortant (⊙), avec la vitesse v vers la droite, la force F est vers le bas pour une charge positive (q > 0) et vers le haut pour une charge négative (q < 0)
<svg viewBox="0 0 340 196"><title>Dans un champ sortant, une charge positive qui va vers la droite est poussée vers le bas, une charge négative vers le haut</title><rect x="10" y="22" width="152" height="150" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="26" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="26" cy="40" r="2.2" fill="#0f6e56"/><circle cx="50" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="50" cy="40" r="2.2" fill="#0f6e56"/><circle cx="74" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="74" cy="40" r="2.2" fill="#0f6e56"/><circle cx="98" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="98" cy="40" r="2.2" fill="#0f6e56"/><circle cx="122" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="122" cy="40" r="2.2" fill="#0f6e56"/><circle cx="146" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="40" r="2.2" fill="#0f6e56"/><circle cx="26" cy="64" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="26" cy="64" r="2.2" fill="#0f6e56"/><circle cx="146" cy="64" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="64" r="2.2" fill="#0f6e56"/><circle cx="26" cy="88" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="26" cy="88" r="2.2" fill="#0f6e56"/><circle cx="146" cy="88" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="88" r="2.2" fill="#0f6e56"/><circle cx="26" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="26" cy="112" r="2.2" fill="#0f6e56"/><circle cx="146" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="112" r="2.2" fill="#0f6e56"/><circle cx="26" cy="136" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="26" cy="136" r="2.2" fill="#0f6e56"/><circle cx="146" cy="136" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="136" r="2.2" fill="#0f6e56"/><circle cx="26" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="26" cy="160" r="2.2" fill="#0f6e56"/><circle cx="50" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="50" cy="160" r="2.2" fill="#0f6e56"/><circle cx="74" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="74" cy="160" r="2.2" fill="#0f6e56"/><circle cx="98" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="98" cy="160" r="2.2" fill="#0f6e56"/><circle cx="122" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="122" cy="160" r="2.2" fill="#0f6e56"/><circle cx="146" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="146" cy="160" r="2.2" fill="#0f6e56"/><line x1="86" y1="100" x2="128" y2="100" stroke="#2563eb" stroke-width="3.2"/><polygon points="138,100 128,105 128,95" fill="#2563eb"/><text x="120" y="91" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="86" y1="100" x2="86" y2="136" stroke="#b91c1c" stroke-width="3.4"/><polygon points="86,146 81,136 91,136" fill="#b91c1c"/><text x="100" y="138" text-anchor="start" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="86" cy="100" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="86" y="188" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q > 0</text><rect x="180" y="22" width="152" height="150" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="196" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="40" r="2.2" fill="#0f6e56"/><circle cx="220" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="220" cy="40" r="2.2" fill="#0f6e56"/><circle cx="244" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="244" cy="40" r="2.2" fill="#0f6e56"/><circle cx="268" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268" cy="40" r="2.2" fill="#0f6e56"/><circle cx="292" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="292" cy="40" r="2.2" fill="#0f6e56"/><circle cx="316" cy="40" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="40" r="2.2" fill="#0f6e56"/><circle cx="196" cy="64" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="64" r="2.2" fill="#0f6e56"/><circle cx="316" cy="64" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="64" r="2.2" fill="#0f6e56"/><circle cx="196" cy="88" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="88" r="2.2" fill="#0f6e56"/><circle cx="316" cy="88" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="88" r="2.2" fill="#0f6e56"/><circle cx="196" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="112" r="2.2" fill="#0f6e56"/><circle cx="316" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="112" r="2.2" fill="#0f6e56"/><circle cx="196" cy="136" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="136" r="2.2" fill="#0f6e56"/><circle cx="316" cy="136" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="136" r="2.2" fill="#0f6e56"/><circle cx="196" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="196" cy="160" r="2.2" fill="#0f6e56"/><circle cx="220" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="220" cy="160" r="2.2" fill="#0f6e56"/><circle cx="244" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="244" cy="160" r="2.2" fill="#0f6e56"/><circle cx="268" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="268" cy="160" r="2.2" fill="#0f6e56"/><circle cx="292" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="292" cy="160" r="2.2" fill="#0f6e56"/><circle cx="316" cy="160" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="316" cy="160" r="2.2" fill="#0f6e56"/><line x1="256" y1="100" x2="298" y2="100" stroke="#2563eb" stroke-width="3.2"/><polygon points="308,100 298,105 298,95" fill="#2563eb"/><text x="290" y="91" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="256" y1="100" x2="256" y2="64" stroke="#b91c1c" stroke-width="3.4"/><polygon points="256,54 261,64 251,64" fill="#b91c1c"/><text x="270" y="66" text-anchor="start" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="256" cy="100" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="256" y="188" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q < 0</text><text x="14" y="17" text-anchor="start" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, v⃗ est le même dans les deux cas : seul le signe de q change, et la force change de sens avec lui.

::: exemple Appliquer la règle à un proton et à un électron

Valeurs d'illustration : le champ B⃗ sort de la page (⊙) et la vitesse v⃗ est horizontale, vers la droite.

1. Proton (q > 0) : le pouce suit v⃗, vers la droite.
2. L'index suit B⃗, vers le lecteur (le champ sort de la page).
3. Le majeur donne F⃗m : vers le bas. La force est perpendiculaire à v⃗ et à B⃗.
4. Électron (q < 0) : le pouce suit q v⃗, donc vers la gauche, sens contraire à v⃗. L'index ne change pas ; le majeur indique alors le haut.
5. Contrôle : dans les deux cas, F⃗m est perpendiculaire à v⃗ et à B⃗, et les deux forces sont de sens contraires ✓.

:::

::: piege
**Erreur : placer le pouce selon v⃗ pour une charge négative.** L'erreur tente parce que la règle semble « se faire avec la vitesse ». Or le pouce suit q v⃗ : pour un électron, il pointe à l'opposé de v⃗, comme au pas 4. Avec le pouce selon v⃗, on trouverait la force d'un proton, de sens contraire à la bonne.
:::

::: propriete
**Caractéristiques de F⃗m** — F⃗m est perpendiculaire à v⃗ et à B⃗, donc à chaque instant perpendiculaire à la trajectoire. Son sens se trouve avec q v⃗, B⃗ et la main droite. Cas limite : si q change de signe, v⃗ et B⃗ restant les mêmes, F⃗m change de sens.
:::

::: verifie À toi : un proton dans un champ entrant
Le champ B⃗ est entrant (⊗) et la vitesse v⃗ d'un proton est dirigée vers le haut de la page. Quel est le sens de F⃗m ?

---

Le proton a q > 0 : le pouce suit v⃗, vers le haut. L'index suit B⃗, qui s'éloigne du lecteur. Le majeur, donc F⃗m, pointe vers la gauche. Contrôle : F⃗m est perpendiculaire à v⃗ et à B⃗ ✓.
:::

::: retenir
F⃗m est perpendiculaire à v⃗ et à B⃗ ; la main droite donne son sens avec le pouce sur q v⃗, l'index sur B⃗ et le majeur sur F⃗m.
:::

## 📏 La valeur de la force de Lorentz

La direction et le sens sont connus. Reste à savoir si la force est grande : un électron de vitesse 2,0·10⁵ m/s traverse un champ de 0,10 T perpendiculaire à sa vitesse (valeurs d'illustration).
Cette force est-elle assez grande pour faire dévier la particule, et le poids de l'électron peut-il être négligé devant elle ?

::: definition
**Valeur de la force de Lorentz** — Pour une particule de charge q animée de la vitesse v⃗ dans un champ B⃗, avec θ l'angle non orienté entre v⃗ et B⃗ :

$$ ‖F⃗m‖ = |q| · ‖v⃗‖ · ‖B⃗‖ · sinθ $$

|q| se mesure en coulomb (C), ‖v⃗‖ en m/s, ‖B⃗‖ en tesla (T) et ‖F⃗m‖ en newton (N).
:::

::: figure Dans le plan de la page, la vitesse v et le champ B font l'angle θ ; la force F est perpendiculaire à ce plan et sort de la page (⊙) pour une charge positive
<svg viewBox="0 0 300 190"><title>Vitesse, champ, angle theta entre eux, et force perpendiculaire au plan de la page, sortante</title><line x1="70" y1="150" x2="230" y2="150" stroke="#2563eb" stroke-width="3.2"/><polygon points="240,150 230,155 230,145" fill="#2563eb"/><text x="240" y="170" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="70" y1="150" x2="140.3" y2="49.6" stroke="#0f6e56" stroke-width="3.2"/><polygon points="146.1,41.4 144.4,52.4 136.2,46.7" fill="#0f6e56"/><text x="158.1" y="35.4" text-anchor="middle" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><path d="M114 150 A44 44 0 0 0 95.2 114" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="130" y="136" text-anchor="middle" fill="#0f172a" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><circle cx="70" cy="150" r="9" fill="#ffffff" stroke="#b91c1c" stroke-width="1.6"/><circle cx="70" cy="150" r="2.2" fill="#b91c1c"/><text x="54" y="172" text-anchor="middle" fill="#b91c1c" font-size="15" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Sur la figure, θ est l'angle marqué entre v et B : c'est lui qui apparaît dans sin θ de la formule.

::: exemple Force sur un électron et sur une particule α

Valeurs d'illustration : v⃗ ⟂ B⃗, ‖v⃗‖ = 2,0·10⁵ m/s, ‖B⃗‖ = 0,10 T ; e = 1,6·10⁻¹⁹ C, masse de l'électron 9,1·10⁻³¹ kg, masse de la particule α (noyau d'hélium, q = 2e) 6,65·10⁻²⁷ kg, g = 9,8 m/s².

1. Angle droit : θ = 90°, donc sin θ = 1 ; la formule se réduit à |q| v B.
2. Électron : ‖F⃗m‖ = 1,6·10⁻¹⁹ × 2,0·10⁵ × 0,10 = 3,2·10⁻¹⁵ N.
3. Particule α : sa charge est 2e = 3,2·10⁻¹⁹ C, donc ‖F⃗m‖ = 3,2·10⁻¹⁹ × 2,0·10⁵ × 0,10 = 6,4·10⁻¹⁵ N.
4. Poids de l'électron : P = m g = 9,1·10⁻³¹ × 9,8 = 8,9·10⁻³⁰ N, et P / F = 8,9·10⁻³⁰ / 3,2·10⁻¹⁵ = 2,8·10⁻¹⁵. Ce rapport est très inférieur à 1 : le poids est négligeable.
5. Même contrôle pour la particule α : P = 6,65·10⁻²⁷ × 9,8 = 6,5·10⁻²⁶ N, et P / F = 1,0·10⁻¹¹, lui aussi très inférieur à 1 ✓.

:::

::: piege
**Erreur : croire que la force est maximale quand v⃗ est parallèle à B⃗.** L'erreur tente parce qu'on associe « parallèle » à « plus d'effet ». Or c'est sin θ qui intervient : pour θ = 0°, sin θ = 0 et la force est nulle ; elle est maximale pour θ = 90°, comme au pas 1.
:::

::: propriete
**Cas particuliers** — Pour v⃗ parallèle à B⃗ (θ = 0°), sin θ = 0 et F⃗m = 0⃗ : la vitesse et la trajectoire rectiligne ne changent pas. Pour v⃗ perpendiculaire à B⃗, la force est maximale et vaut |q| v B. Cas limite : si v⃗ = 0⃗, F⃗m = 0⃗ : un champ magnétique n'agit pas sur une particule chargée au repos.
:::

::: verifie À toi : un angle de 30°
Le même électron (2,0·10⁵ m/s) traverse le même champ de 0,10 T, mais sa vitesse fait 30° avec B⃗. Quelle est la valeur de la force ?

---

La formule garde le facteur sin θ : sin 30° = 0,5. Donc ‖F⃗m‖ = 1,6·10⁻¹⁹ × 2,0·10⁵ × 0,10 × 0,5 = 1,6·10⁻¹⁵ N, la moitié de la valeur à 90°.
:::

::: retenir
‖F⃗m‖ = |q| v B sin θ : nulle si v⃗ est parallèle à B⃗ ou nulle, maximale et égale à |q| v B si v⃗ ⟂ B⃗ ; le poids de la particule est négligeable, ce qu'on vérifie par le rapport P / F.
:::

## ⭕ Un mouvement plan, à vitesse de valeur constante

Un électron de masse m et de charge −e entre en O avec une vitesse v⃗₀ perpendiculaire à un champ B⃗ uniforme. On étudie le mouvement dans le référentiel du laboratoire, supposé galiléen, en négligeant le poids (rapport P / F de l'ordre de 10⁻¹⁵ à la notion précédente).
Que donne la deuxième loi de Newton : dans quel plan l'électron se déplace-t-il, et sa vitesse varie-t-elle ?

::: definition
**Accélération dans le repère de Frenet** — En un point de la trajectoire, on utilise le repère (M, T⃗, N⃗) : T⃗ est tangent à la trajectoire, N⃗ lui est perpendiculaire et dirigé vers le centre de courbure. L'accélération s'écrit :

$$ a⃗ = (dv/dt) T⃗ + (v² / ρ) N⃗ $$

où ρ est le rayon de courbure. La composante dv/dt, selon T⃗, fait varier la valeur de la vitesse ; la composante v² / ρ, selon N⃗, ne fait que tourner la vitesse.
:::

::: figure Arc de trajectoire d'un électron dans un champ entrant (⊗) : en trois points, la vitesse v est tangente à la trajectoire et la force F est dirigée vers le centre C, donc perpendiculaire à v
<svg viewBox="0 0 340 200"><title>Arc de trajectoire d'un électron dans un champ entrant : en trois points, la force est dirigée vers le centre C et perpendiculaire à la vitesse</title><rect x="20" y="24" width="300" height="160" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="48" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="44.1" y1="42.1" x2="51.9" y2="49.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="44.1" y1="49.9" x2="51.9" y2="42.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="80" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="76.2" y1="42.1" x2="83.8" y2="49.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="76.2" y1="49.9" x2="83.8" y2="42.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="112" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="108.2" y1="42.1" x2="115.8" y2="49.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="108.2" y1="49.9" x2="115.8" y2="42.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="240" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="236.2" y1="42.1" x2="243.8" y2="49.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="236.2" y1="49.9" x2="243.8" y2="42.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="272" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="268.1" y1="42.1" x2="275.9" y2="49.9" stroke="#0f6e56" stroke-width="1.6"/><line x1="268.1" y1="49.9" x2="275.9" y2="42.1" stroke="#0f6e56" stroke-width="1.6"/><circle cx="48" cy="78" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="44.1" y1="74.2" x2="51.9" y2="81.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="44.1" y1="81.8" x2="51.9" y2="74.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="272" cy="78" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="268.1" y1="74.2" x2="275.9" y2="81.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="268.1" y1="81.8" x2="275.9" y2="74.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="112" cy="110" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="108.2" y1="106.2" x2="115.8" y2="113.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="108.2" y1="113.8" x2="115.8" y2="106.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="144" cy="142" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.2" y1="138.2" x2="147.8" y2="145.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.2" y1="145.8" x2="147.8" y2="138.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="176" cy="142" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="172.2" y1="138.2" x2="179.8" y2="145.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="172.2" y1="145.8" x2="179.8" y2="138.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="208" cy="142" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="204.2" y1="138.2" x2="211.8" y2="145.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="204.2" y1="145.8" x2="211.8" y2="138.2" stroke="#0f6e56" stroke-width="1.6"/><path d="M74.7 115 A110 110 0 0 1 265.3 115" fill="none" stroke="#b45309" stroke-width="2.6"/><line x1="92.2" y1="92.2" x2="115.6" y2="68.9" stroke="#2563eb" stroke-width="3"/><polygon points="121.9,62.5 118.7,72.1 112.4,65.7" fill="#2563eb"/><line x1="92.2" y1="92.2" x2="112.7" y2="112.7" stroke="#b91c1c" stroke-width="3"/><polygon points="119.1,119.1 109.5,115.9 115.9,109.5" fill="#b91c1c"/><circle cx="92.2" cy="92.2" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="131.9" y="56.5" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="131.1" y="125.1" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="92.2" y="82.2" text-anchor="middle" fill="#0f172a" font-size="1" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"></text><line x1="170" y1="60" x2="203" y2="60" stroke="#2563eb" stroke-width="3"/><polygon points="212,60 203,64.5 203,55.5" fill="#2563eb"/><line x1="170" y1="60" x2="170" y2="89" stroke="#b91c1c" stroke-width="3"/><polygon points="170,98 165.5,89 174.5,89" fill="#b91c1c"/><circle cx="170" cy="60" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="222" y="54" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="182" y="104" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="170" y="50" text-anchor="middle" fill="#0f172a" font-size="1" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"></text><line x1="247.8" y1="92.2" x2="271.1" y2="115.6" stroke="#2563eb" stroke-width="3"/><polygon points="277.5,121.9 267.9,118.7 274.3,112.4" fill="#2563eb"/><line x1="247.8" y1="92.2" x2="227.3" y2="112.7" stroke="#b91c1c" stroke-width="3"/><polygon points="220.9,119.1 224.1,109.5 230.5,115.9" fill="#b91c1c"/><circle cx="247.8" cy="92.2" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="287.5" y="115.9" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="208.9" y="125.1" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="247.8" y="82.2" text-anchor="middle" fill="#0f172a" font-size="1" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"></text><circle cx="170" cy="170" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="184" y="174" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="34" y="40" text-anchor="start" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, F est perpendiculaire à v en chacun des trois points : dans le repère de Frenet, elle est portée par N⃗ et n'a aucune composante selon T⃗.

::: exemple Appliquer la deuxième loi de Newton à l'électron

Valeurs d'illustration : ‖v⃗₀‖ = 2,0·10⁵ m/s et ‖B⃗‖ = 0,10 T, comme à la notion précédente.

1. Seule F⃗m agit, car le poids est négligeable : m a⃗ = F⃗m.
2. On prend un axe (O, k⃗) parallèle à B⃗. F⃗m est perpendiculaire à B⃗, donc sa projection sur cet axe est nulle : a_z = dv_z/dt = 0. Comme v⃗₀ ⟂ B⃗, v_z = 0 à t = 0, donc v_z reste nul et z reste constant : le mouvement se fait dans le plan perpendiculaire à B⃗.
3. F⃗m est perpendiculaire à v⃗ à chaque instant, donc a⃗ l'est aussi : sa composante selon T⃗ est nulle. Ainsi dv/dt = 0 et v = v₀ : le mouvement est uniforme.
4. Valeur de l'accélération : a = F / m = 3,2·10⁻¹⁵ / 9,1·10⁻³¹ = 3,5·10¹⁵ m/s². Elle garde cette valeur, mais sa direction tourne avec N⃗.

:::

::: piege
**Erreur : croire que la force de Lorentz accélère la particule, au sens où sa vitesse augmente.** L'erreur tente parce qu'une force produit « de l'accélération ». Or, au pas 3, l'accélération n'a qu'une composante normale : elle tourne le vecteur vitesse sans changer sa valeur.
:::

::: propriete
**Plan et vitesse constante** — Pour v⃗₀ ⟂ B⃗, le mouvement d'une particule chargée dans un champ uniforme est plan, dans le plan perpendiculaire à B⃗, et la valeur de sa vitesse reste égale à v₀. La force de Lorentz change la direction de la vitesse, jamais sa valeur. Cas limite : si v⃗₀ est parallèle à B⃗, la force est nulle et le mouvement est rectiligne uniforme.
:::

::: verifie À toi : une vitesse qui augmente ?
Un électron de vitesse 2,0·10⁵ m/s entre dans le champ avec v⃗₀ ⟂ B⃗. Sa vitesse peut-elle valoir 3,0·10⁵ m/s plus loin dans le champ ?

---

Non. F⃗m est perpendiculaire à v⃗ à chaque instant : la composante de l'accélération selon T⃗ est nulle, donc dv/dt = 0. La vitesse garde la valeur 2,0·10⁵ m/s, seule sa direction change.
:::

::: retenir
Pour v⃗₀ ⟂ B⃗, le mouvement est plan, dans un plan perpendiculaire à B⃗, et uniforme : la force de Lorentz tourne la vitesse sans en changer la valeur.
:::

## 🔄 Un mouvement circulaire uniforme : le rayon

La valeur de la vitesse est constante, donc ‖F⃗m‖ = |q| v₀ B l'est aussi ; et F⃗m reste perpendiculaire à v⃗, du même côté de la trajectoire. Une force de valeur fixe, toujours dirigée vers le même côté, ne peut pas laisser la particule aller tout droit.
Quelle est la forme de la trajectoire, et quel est son rayon ?

::: definition
**Mouvement circulaire uniforme** — C'est un mouvement dont la trajectoire est un cercle de rayon R et dont la valeur de la vitesse est constante. Son accélération est alors purement normale :

$$ a = v² / R $$

et le vecteur accélération pointe vers le centre du cercle.
:::

::: figure Deux électrons partent de O avec des vitesses v₀ (cercle orange) et 2v₀ (cercle bleu) dans un champ entrant (⊗) : les deux cercles sont tangents en O et le cercle bleu a un rayon deux fois plus grand
<svg viewBox="0 0 340 236"><title>Deux électrons lancés de O avec des vitesses v0 et 2 v0 dans un champ entrant décrivent deux cercles tangents en O, de rayons R et 2R</title><rect x="14" y="14" width="312" height="214" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="36" cy="34" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="30.5" x2="39.5" y2="37.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="37.5" x2="39.5" y2="30.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="72" cy="34" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="30.5" x2="75.5" y2="37.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="37.5" x2="75.5" y2="30.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="180" cy="34" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="30.5" x2="183.5" y2="37.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="37.5" x2="183.5" y2="30.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="216" cy="34" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.5" y1="30.5" x2="219.5" y2="37.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.5" y1="37.5" x2="219.5" y2="30.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="252" cy="34" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="30.5" x2="255.5" y2="37.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="37.5" x2="255.5" y2="30.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="288" cy="34" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="30.5" x2="291.5" y2="37.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="37.5" x2="291.5" y2="30.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="36" cy="70" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="66.5" x2="39.5" y2="73.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="73.5" x2="39.5" y2="66.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="108" cy="70" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="66.5" x2="111.5" y2="73.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="73.5" x2="111.5" y2="66.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="144" cy="70" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="66.5" x2="147.5" y2="73.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="73.5" x2="147.5" y2="66.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="216" cy="70" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.5" y1="66.5" x2="219.5" y2="73.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.5" y1="73.5" x2="219.5" y2="66.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="252" cy="70" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="66.5" x2="255.5" y2="73.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="73.5" x2="255.5" y2="66.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="288" cy="70" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="66.5" x2="291.5" y2="73.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="73.5" x2="291.5" y2="66.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="36" cy="106" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="102.5" x2="39.5" y2="109.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="109.5" x2="39.5" y2="102.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="72" cy="106" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="102.5" x2="75.5" y2="109.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="109.5" x2="75.5" y2="102.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="180" cy="106" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="102.5" x2="183.5" y2="109.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="109.5" x2="183.5" y2="102.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="252" cy="106" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="102.5" x2="255.5" y2="109.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="109.5" x2="255.5" y2="102.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="288" cy="106" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="102.5" x2="291.5" y2="109.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="109.5" x2="291.5" y2="102.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="36" cy="142" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="138.5" x2="39.5" y2="145.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="145.5" x2="39.5" y2="138.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="72" cy="142" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="138.5" x2="75.5" y2="145.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="145.5" x2="75.5" y2="138.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="108" cy="142" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="138.5" x2="111.5" y2="145.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="145.5" x2="111.5" y2="138.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="144" cy="142" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="138.5" x2="147.5" y2="145.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="145.5" x2="147.5" y2="138.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="180" cy="142" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="138.5" x2="183.5" y2="145.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="145.5" x2="183.5" y2="138.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="252" cy="142" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="138.5" x2="255.5" y2="145.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="145.5" x2="255.5" y2="138.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="288" cy="142" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="138.5" x2="291.5" y2="145.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="145.5" x2="291.5" y2="138.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="36" cy="178" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="174.5" x2="39.5" y2="181.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="181.5" x2="39.5" y2="174.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="108" cy="178" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="174.5" x2="111.5" y2="181.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="181.5" x2="111.5" y2="174.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="144" cy="178" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="174.5" x2="147.5" y2="181.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="181.5" x2="147.5" y2="174.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="216" cy="178" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.5" y1="174.5" x2="219.5" y2="181.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="212.5" y1="181.5" x2="219.5" y2="174.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="252" cy="178" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="174.5" x2="255.5" y2="181.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="248.5" y1="181.5" x2="255.5" y2="174.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="288" cy="178" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="174.5" x2="291.5" y2="181.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="284.5" y1="181.5" x2="291.5" y2="174.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="36" cy="214" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="210.5" x2="39.5" y2="217.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="32.5" y1="217.5" x2="39.5" y2="210.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="72" cy="214" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="210.5" x2="75.5" y2="217.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="68.5" y1="217.5" x2="75.5" y2="210.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="108" cy="214" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="210.5" x2="111.5" y2="217.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="104.5" y1="217.5" x2="111.5" y2="210.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="144" cy="214" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="210.5" x2="147.5" y2="217.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="140.5" y1="217.5" x2="147.5" y2="210.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="180" cy="214" r="5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="210.5" x2="183.5" y2="217.5" stroke="#0f6e56" stroke-width="1.6"/><line x1="176.5" y1="217.5" x2="183.5" y2="210.5" stroke="#0f6e56" stroke-width="1.6"/><circle cx="130" cy="76" r="40" fill="none" stroke="#b45309" stroke-width="2.8"/><circle cx="130" cy="116" r="80" fill="none" stroke="#2563eb" stroke-width="2.8"/><line x1="90" y1="36" x2="125" y2="36" stroke="#0f172a" stroke-width="3"/><polygon points="134,36 125,40.5 125,31.5" fill="#0f172a"/><text x="100" y="28" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><circle cx="130" cy="36" r="4.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="142" y="28" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="130" y1="76" x2="170" y2="76" stroke="#b45309" stroke-width="1.8" stroke-dasharray="4 3"/><text x="150" y="70" text-anchor="middle" fill="#b45309" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="130" y1="116" x2="210" y2="116" stroke="#2563eb" stroke-width="1.8" stroke-dasharray="4 3"/><text x="174" y="110" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2R</text><text x="222" y="196" text-anchor="start" fill="#b45309" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">orange : v₀</text><text x="222" y="216" text-anchor="start" fill="#2563eb" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bleu : 2v₀</text><text x="24" y="30" text-anchor="start" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

Sur la figure, R et 2R sont les rayons tracés en pointillés : à champ fixé, une vitesse double donne un cercle de rayon double.

::: exemple Rayon du cercle décrit par un faisceau d'électrons

Valeurs d'illustration : ‖v⃗₀‖ = 3,0·10⁶ m/s, ‖B⃗‖ = 1,0·10⁻³ T, v⃗₀ ⟂ B⃗ ; e = 1,6·10⁻¹⁹ C, m = 9,1·10⁻³¹ kg.

1. Le mouvement est uniforme, donc l'accélération est normale : a = v₀² / R.
2. Deuxième loi de Newton : |q| v₀ B = m v₀² / R, car F = |q| v₀ B et sin θ = 1.
3. On isole R : R = m v₀ / (|q| B). Ce rayon est constant, donc la trajectoire est un cercle.
4. Application numérique : R = 9,1·10⁻³¹ × 3,0·10⁶ / (1,6·10⁻¹⁹ × 1,0·10⁻³) = 1,7·10⁻² m, soit 1,7 cm.
5. Contrôle : F = 1,6·10⁻¹⁹ × 3,0·10⁶ × 1,0·10⁻³ = 4,8·10⁻¹⁶ N, d'où a = F / m = 5,3·10¹⁴ m/s², et v₀² / R = 9,0·10¹² / 1,7·10⁻² = 5,3·10¹⁴ m/s² ✓.

:::

::: piege
**Erreur : croire que le rayon augmente avec la valeur du champ.** L'erreur tente parce qu'un champ plus fort « agit plus » et semble tout éloigner. Or B est au dénominateur de R : plus le champ est intense, plus la force courbe la trajectoire et plus le cercle est petit.
:::

::: propriete
**Rayon de la trajectoire** — Une particule de masse m et de charge q, entrant avec v⃗₀ ⟂ B⃗ dans un champ uniforme, décrit un mouvement circulaire uniforme dans le plan perpendiculaire à B⃗, de rayon :

$$ R = m ‖v⃗₀‖ / (|q| ‖B⃗‖) $$

R est proportionnel à m et à v₀, inversement proportionnel à |q| et à B. Cas limite : pour v⃗₀ parallèle à B⃗, la force est nulle et il n'y a pas de cercle.
:::

::: verifie À toi : un champ doublé
Les mêmes électrons (3,0·10⁶ m/s) traversent un champ de 2,0·10⁻³ T, perpendiculaire à leur vitesse. Quel est le rayon du cercle ?

---

R = m v₀ / (|q| B) et B est maintenant doublé : R est divisé par 2. Calcul : R = 9,1·10⁻³¹ × 3,0·10⁶ / (1,6·10⁻¹⁹ × 2,0·10⁻³) = 8,5·10⁻³ m, soit 0,85 cm, la moitié de 1,7 cm ✓.
:::

::: retenir
Pour v⃗₀ ⟂ B⃗, la trajectoire est un cercle parcouru à vitesse constante, de rayon R = m v₀ / (|q| B) : un champ plus fort ou une vitesse plus faible donne un cercle plus petit.
:::

## ⏱️ La période de révolution

Deux protons décrivent des cercles dans le même champ uniforme, l'un deux fois plus vite que l'autre. Le plus rapide a le plus grand cercle, mais il a aussi plus de chemin à parcourir : valeurs d'illustration, un proton à 15 000 m/s dans un champ de 4,0·10⁻⁵ T.
Quel est le temps mis pour faire un tour, et dépend-il de la vitesse ?

::: definition
**Période de révolution** — C'est la durée T d'un tour complet. À vitesse constante, c'est la longueur du cercle divisée par la valeur de la vitesse :

$$ T = 2πR / v₀ $$

La période se mesure en secondes (s).
:::

| v₀ (m/s) | R = m v₀ / (e B) (m) | T = 2π R / v₀ (s) |
| -------- | -------------------- | ----------------- |
| 7,5·10³  | 1,96                 | 1,64·10⁻³         |
| 1,5·10⁴  | 3,91                 | 1,64·10⁻³         |
| 3,0·10⁴  | 7,83                 | 1,64·10⁻³         |

Valeurs d'illustration : proton de masse 1,67·10⁻²⁷ kg dans un champ de 4,0·10⁻⁵ T. Dans le tableau, quand v₀ double, R double, et T ne change pas.

::: exemple Période d'un proton dans un champ de 4,0·10⁻⁵ T

Valeurs d'illustration : proton, m = 1,67·10⁻²⁷ kg, q = e = 1,6·10⁻¹⁹ C, ‖B⃗‖ = 4,0·10⁻⁵ T, v⃗ ⟂ B⃗.

1. Un tour est le périmètre du cercle parcouru à vitesse constante : T = 2πR / v₀.
2. On remplace R par m v₀ / (|q| B) : T = 2π m / (|q| B). La vitesse v₀ a disparu.
3. Application numérique : T = 2π × 1,67·10⁻²⁷ / (1,6·10⁻¹⁹ × 4,0·10⁻⁵) = 1,6·10⁻³ s.
4. Contrôle avec v₀ = 15 000 m/s : R = 3,9 m, et 2π × 3,9 / 15 000 = 1,6·10⁻³ s ✓.

:::

::: piege
**Erreur : croire que la période dépend de la vitesse, un proton plus rapide tournant « plus vite ».** L'erreur tente parce qu'il va plus vite sur son cercle. Or son cercle est aussi plus grand, dans la même proportion : au pas 2, v₀ s'élimine et T ne dépend que de m, |q| et B.
:::

::: propriete
**Période** — T = 2π m / (|q| B) ne dépend ni de la vitesse ni du rayon : deux particules identiques, même lancées à des vitesses différentes, font un tour en la même durée. Cas limite : si B diminue, T augmente.
:::

::: verifie À toi : une vitesse multipliée par 4
Le même proton est lancé à 60 000 m/s dans le même champ (4,0·10⁻⁵ T), perpendiculairement à B⃗. Que valent R et T ?

---

R est proportionnel à v₀ : R = 4 × 3,91 = 15,7 m. T = 2π m / (|q| B) ne dépend pas de v₀ : elle reste égale à 1,6·10⁻³ s. Contrôle : 2π × 15,7 / 60 000 = 1,6·10⁻³ s ✓.
:::

::: retenir
La période T = 2π m / (|q| B) est indépendante de la vitesse : un proton qui va quatre fois plus vite décrit un cercle quatre fois plus grand dans le même temps.
:::

## 📺 Déviation et déflexion magnétiques

Dans le tube d'un ancien téléviseur, un faisceau d'électrons traverse une région courte où des bobines créent un champ magnétique, puis arrive plus loin sur l'écran. Sans champ, le faisceau frappe un point O′ ; avec le champ, il frappe un autre point I.
De quel angle le faisceau est-il dévié, et à quelle distance de O′ arrive-t-il ?

::: definition
**Déviation et déflexion magnétiques** — Dans une région de longueur ℓ où règne B⃗ ⟂ v⃗₀, le faisceau décrit un arc de cercle OA de rayon R, puis, hors du champ, une droite à la vitesse constante v₀. La **déviation** est l'angle α entre les vecteurs vitesse v⃗_A et v⃗₀. La **déflexion** magnétique est la distance Y = O′I entre le point d'impact I et le point d'impact O′ sans champ, sur un écran placé à la distance D du point J où la droite de sortie coupe l'axe OO′.
:::

::: figure Un faisceau d'électrons traverse sur la longueur ℓ une région de champ sortant (⊙) : arc OA de centre C, puis droite AI qui coupe l'axe en J ; l'écran est à la distance D de J et la déflexion Y est la distance O′I
<svg viewBox="0 0 340 236"><title>Faisceau dévié dans une région de champ sortant de longueur l : arc OA de centre C, sortie en A, droite qui coupe l'axe en J, écran à la distance D de J, impact I et déflexion Y</title><rect x="45" y="50" width="75" height="150" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="63" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="63" cy="66" r="2.2" fill="#0f6e56"/><circle cx="91" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="91" cy="66" r="2.2" fill="#0f6e56"/><circle cx="63" cy="94" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="63" cy="94" r="2.2" fill="#0f6e56"/><circle cx="91" cy="94" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="91" cy="94" r="2.2" fill="#0f6e56"/><circle cx="63" cy="122" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="63" cy="122" r="2.2" fill="#0f6e56"/><circle cx="91" cy="122" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="91" cy="122" r="2.2" fill="#0f6e56"/><circle cx="63" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="63" cy="150" r="2.2" fill="#0f6e56"/><circle cx="91" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="91" cy="150" r="2.2" fill="#0f6e56"/><line x1="20" y1="185" x2="224.3" y2="185" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="6 4"/><path d="M45 185 A130 130 0 0 0 120 161.2" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="86.3" y1="185" x2="120" y2="161.2" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="120" y1="161.2" x2="216.3" y2="93.2" stroke="#b45309" stroke-width="2.8"/><line x1="20" y1="185" x2="48" y2="185" stroke="#2563eb" stroke-width="3"/><polygon points="57,185 48,189.5 48,180.5" fill="#2563eb"/><text x="37" y="176" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="216.3" y1="60" x2="216.3" y2="200" stroke="#0f172a" stroke-width="4"/><line x1="230.3" y1="185" x2="230.3" y2="93.2" stroke="#b91c1c" stroke-width="2"/><line x1="224.3" y1="185" x2="236.3" y2="185" stroke="#b91c1c" stroke-width="2"/><line x1="224.3" y1="93.2" x2="236.3" y2="93.2" stroke="#b91c1c" stroke-width="2"/><text x="240.3" y="144.1" text-anchor="start" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Y</text><line x1="86.3" y1="203" x2="216.3" y2="203" stroke="#0f6e56" stroke-width="1.8"/><line x1="86.3" y1="197" x2="86.3" y2="209" stroke="#0f6e56" stroke-width="1.8"/><line x1="216.3" y1="197" x2="216.3" y2="209" stroke="#0f6e56" stroke-width="1.8"/><text x="151.3" y="219" text-anchor="middle" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><line x1="45" y1="227" x2="120" y2="227" stroke="#b45309" stroke-width="0"/><circle cx="45" cy="185" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="33" y="201" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="120" cy="161.2" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="116" y="151.2" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="86.3" cy="185" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="88.3" y="177" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text><circle cx="216.3" cy="93.2" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="202.3" y="85.2" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="216.3" cy="185" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="200.3" y="177" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O′</text><circle cx="45" cy="55" r="3.5" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="33" y="59" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><line x1="45" y1="55" x2="120" y2="161.2" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="3 3"/><text x="136.3" y="179" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="45" y1="44" x2="120" y2="44" stroke="#b45309" stroke-width="1.8"/><line x1="45" y1="38" x2="45" y2="50" stroke="#b45309" stroke-width="1.8"/><line x1="120" y1="38" x2="120" y2="50" stroke="#b45309" stroke-width="1.8"/><text x="82.5" y="36" text-anchor="middle" fill="#b45309" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text></svg>
:::

Sur la figure, l'angle OCA est égal à α (côtés perpendiculaires deux à deux) ; avec ℓ faible devant R, l'arc OA est proche de ℓ, d'où α = ℓ / R, et dans le triangle JO′I, tan α = Y / D. Pour α < 10°, on remplace tan α par α en radians. La figure exagère α pour rester lisible.

::: exemple Déviation et déflexion d'un faisceau d'électrons

Valeurs d'illustration : ‖v⃗₀‖ = 2,0·10⁷ m/s, ‖B⃗‖ = 2,0·10⁻⁴ T, ℓ = 5,0 cm, D = 30 cm ; e = 1,6·10⁻¹⁹ C, m = 9,1·10⁻³¹ kg.

1. Rayon de l'arc : R = m v₀ / (e B) = 9,1·10⁻³¹ × 2,0·10⁷ / (1,6·10⁻¹⁹ × 2,0·10⁻⁴) = 0,57 m. On a bien ℓ = 0,050 m faible devant R.
2. Déviation : α = ℓ / R = 0,050 / 0,57 = 0,088 rad, soit environ 5,0°, ce qui est inférieur à 10° : l'approximation tan α ≈ α est permise.
3. Déflexion : Y = D tan α ≈ D α = 0,30 × 0,088 = 2,6·10⁻² m, soit 2,6 cm.
4. Contrôle par la formule directe : Y = e ℓ D B / (m v₀) = 1,6·10⁻¹⁹ × 0,050 × 0,30 × 2,0·10⁻⁴ / (9,1·10⁻³¹ × 2,0·10⁷) = 2,6·10⁻² m ✓.

:::

::: piege
**Erreur : croire que la déflexion augmente quand la vitesse des électrons augmente.** L'erreur tente parce qu'un faisceau plus rapide semble plus « énergique ». Or v₀ est au dénominateur de Y : un faisceau plus rapide reste moins longtemps sous l'effet du champ et est moins dévié.
:::

::: propriete
**Déviation et déflexion** — Pour ℓ faible devant R et α < 10° :

$$ α = e ℓ ‖B⃗‖ / (m ‖v⃗₀‖) $$

$$ Y = e ℓ D ‖B⃗‖ / (m ‖v⃗₀‖) $$

La déflexion est proportionnelle à ‖B⃗‖, donc à l'intensité du courant dans les bobines de déflexion. Cas limite : si B = 0, il n'y a pas de force, Y = 0 et l'impact est en O′.
:::

::: verifie À toi : un courant divisé par 2
Dans l'exemple, on divise par 2 l'intensité du courant des bobines de déflexion, sans changer le reste. Que devient la déflexion ?

---

B est proportionnel à l'intensité du courant : il est divisé par 2. Y est proportionnelle à B, donc divisée par 2 : Y = 2,6 / 2 = 1,3 cm. Cette fois α = 2,5° reste inférieur à 10° ✓.
:::

::: retenir
α = e ℓ B / (m v₀) et Y = e ℓ D B / (m v₀) pour les petits angles : la déflexion est proportionnelle à l'intensité du courant des bobines et diminue quand la vitesse augmente.
:::

## ⚖️ Le spectrographe de masse

Le lithium naturel contient deux isotopes, dont les noyaux ne diffèrent que d'un neutron. Aucune balance ne peut peser un seul ion, et pourtant on veut connaître leurs masses et en déduire leurs nombres de masse.
Comment trier des ions de même charge et de masses différentes ?

::: definition
**Spectrographe de masse** — C'est un appareil qui sépare des ions de même charge et de masses différentes. Il comprend une **chambre d'ionisation**, où les ions naissent avec une vitesse presque nulle, une **chambre d'accélération**, où un champ électrique uniforme les accélère sous une tension U, une **chambre de déviation**, où un champ magnétique uniforme leur impose un demi-cercle, et un **dispositif de détection** (plaque photographique par exemple). Pour un ion de charge q > 0 et de masse m :

$$ v = √(2 q U / m) $$

$$ R = (1 / ‖B⃗‖) √(2 U m / q) $$
:::

::: figure Ions positifs accélérés de (P₁) vers (P₂) par le champ E, puis décrivant des demi-cercles de rayons R₁ et R₂ dans un champ sortant (⊙) ; les ions de rayon R₁ et R₂ arrivent en M₁ et M₂ sur la plaque, à 2R₁ et 2R₂ de O₂
<svg viewBox="0 0 340 250"><title>Spectrographe de masse : ions positifs accélérés entre les plaques P1 et P2, puis deux demi-cercles de rayons R1 et R2 dans un champ sortant, jusqu'aux taches M1 et M2 sur la plaque photographique</title><line x1="60" y1="34" x2="60" y2="64" stroke="#0f172a" stroke-width="5"/><line x1="60" y1="76" x2="60" y2="106" stroke="#0f172a" stroke-width="5"/><line x1="125" y1="34" x2="125" y2="64" stroke="#0f172a" stroke-width="5"/><line x1="125" y1="76" x2="125" y2="202" stroke="#0f172a" stroke-width="5"/><text x="60" y="26" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁)</text><text x="125" y="26" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂)</text><text x="52" y="94" text-anchor="end" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₁</text><text x="135" y="60" text-anchor="start" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text><line x1="14" y1="70" x2="45" y2="70" stroke="#2563eb" stroke-width="2.6"/><polygon points="54,70 45,74.5 45,65.5" fill="#2563eb"/><text x="30" y="60" text-anchor="middle" fill="#2563eb" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ions</text><line x1="68" y1="52" x2="109" y2="52" stroke="#0f6e56" stroke-width="2.2"/><polygon points="117,52 109,56 109,48" fill="#0f6e56"/><text x="92.5" y="44" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><rect x="131" y="46" width="200" height="194" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="193" cy="76" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="193" cy="76" r="2.2" fill="#0f6e56"/><circle cx="227" cy="76" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="227" cy="76" r="2.2" fill="#0f6e56"/><circle cx="261" cy="76" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="261" cy="76" r="2.2" fill="#0f6e56"/><circle cx="295" cy="76" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="295" cy="76" r="2.2" fill="#0f6e56"/><circle cx="227" cy="110" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="227" cy="110" r="2.2" fill="#0f6e56"/><circle cx="261" cy="110" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="261" cy="110" r="2.2" fill="#0f6e56"/><circle cx="295" cy="110" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="295" cy="110" r="2.2" fill="#0f6e56"/><circle cx="227" cy="144" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="227" cy="144" r="2.2" fill="#0f6e56"/><circle cx="261" cy="144" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="261" cy="144" r="2.2" fill="#0f6e56"/><circle cx="295" cy="144" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="295" cy="144" r="2.2" fill="#0f6e56"/><circle cx="193" cy="178" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="193" cy="178" r="2.2" fill="#0f6e56"/><circle cx="227" cy="178" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="227" cy="178" r="2.2" fill="#0f6e56"/><circle cx="261" cy="178" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="261" cy="178" r="2.2" fill="#0f6e56"/><circle cx="295" cy="178" r="5.2" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="295" cy="178" r="2.2" fill="#0f6e56"/><path d="M125 70 A40 40 0 0 1 125 150" fill="none" stroke="#b45309" stroke-width="2.8"/><path d="M125 70 A58 58 0 0 1 125 186" fill="none" stroke="#2563eb" stroke-width="2.8"/><line x1="99" y1="70" x2="124" y2="70" stroke="#2563eb" stroke-width="2.6"/><polygon points="133,70 124,74.5 124,65.5" fill="#2563eb"/><line x1="125" y1="110" x2="165" y2="110" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 3"/><text x="149" y="105" text-anchor="middle" fill="#b45309" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R₁</text><line x1="125" y1="128" x2="183" y2="128" stroke="#2563eb" stroke-width="1.6" stroke-dasharray="4 3"/><text x="164" y="144" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R₂</text><circle cx="125" cy="150" r="4.5" fill="#b45309" stroke="#0f172a" stroke-width="1"/><text x="113" y="155" text-anchor="end" fill="#b45309" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₁</text><circle cx="125" cy="186" r="4.5" fill="#2563eb" stroke="#0f172a" stroke-width="1"/><text x="113" y="191" text-anchor="end" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₂</text><text x="147" y="64" text-anchor="start" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="113" y="220" text-anchor="end" fill="#0f172a" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">plaque</text></svg>
:::

Sur la figure, les ions positifs entrent vers la droite dans un champ sortant et sont déviés vers le bas ; l'ion de rayon R₂, plus grand que R₁, arrive plus loin de O₂ en M₂.

::: exemple Peser deux isotopes du lithium

Valeurs d'illustration : ions de charge e = 1,6·10⁻¹⁹ C, U = 1000 V, ‖B⃗‖ = 0,12 T ; deux taches à 18,6 cm et 20,0 cm de O₂ après un demi-cercle ; masse d'un nucléon 1,67·10⁻²⁷ kg.

1. Après un demi-cercle, la tache est à un diamètre de O₂ : 2R = 18,6 cm et 2R = 20,0 cm, donc R₁ = 9,3 cm et R₂ = 10,0 cm.
2. Théorème de l'énergie cinétique entre O₁ et O₂, départ sans vitesse : ½ m v² = e U, donc v = √(2 e U / m).
3. On remplace v dans R = m v / (e B) : R = (1 / B) √(2 m U / e), d'où m = e B² R² / (2 U).
4. Premier isotope : m₁ = 1,6·10⁻¹⁹ × 0,12² × 0,093² / (2 × 1000) = 9,96·10⁻²⁷ kg. Second isotope : m₂ = 1,6·10⁻¹⁹ × 0,12² × 0,100² / (2 × 1000) = 1,15·10⁻²⁶ kg.
5. Nombre de masse A = m / (1,67·10⁻²⁷) : A₁ = 5,96, soit 6 ; A₂ = 6,90, soit 7. Ce sont ⁶Li et ⁷Li ✓.

:::

::: piege
**Erreur : prendre la distance entre la tache et O₂ pour le rayon.** L'erreur tente parce qu'on lit directement cette distance sur la plaque. Or l'ion a décrit un demi-cercle : la distance est un diamètre. Avec R = 18,6 cm au pas 4, on trouverait m₁ = 3,98·10⁻²⁶ kg, soit A = 24, absurde pour le lithium.
:::

::: propriete
**Tri des ions** — À q, U et B fixés, R est proportionnel à √m : l'ion le plus lourd décrit le plus grand rayon et arrive le plus loin de O₂. Cas limite : R ne dépend que de la charge massique |q| / m (ou de son inverse m / |q|) ; deux ions de même |q| / m, par exemple C⁺ et Mg²⁺ de masses 20,04·10⁻²⁷ et 40,08·10⁻²⁷ kg, décrivent la même trajectoire et ne sont pas séparés.
:::

::: verifie À toi : un ion quatre fois plus lourd
Dans le même appareil, un ion de même charge e mais de masse quatre fois plus grande que celle du second isotope (R₂ = 10,0 cm) est accéléré sous la même tension. À quelle distance de O₂ se forme sa tache ?

---

R est proportionnel à √m : avec une masse quatre fois plus grande, R est multiplié par √4 = 2, soit 20,0 cm. La tache est à un diamètre de O₂ : 2 × 20,0 = 40,0 cm.
:::

::: retenir
Un spectrographe de masse accélère puis dévie des ions de même charge : R = (1 / B) √(2 U m / q) est proportionnel à √m, et la tache se forme à 2R de l'entrée, ce qui permet de peser des ions et d'identifier des isotopes.
:::

> 🏆 Tu sais maintenant prévoir la force qu'un champ magnétique exerce sur une charge, le cercle qu'elle décrit et la tache qu'elle laisse sur une plaque. Le chapitre suivant change de domaine : après les interactions et les mouvements, place à l'optique, avec les lentilles minces.
