# 🎈 Quantité de matière et gaz parfaits — compter les moles d'un gaz

> 💡 «Un gaz ne se pèse pas facilement, mais il pousse : sa pression, son volume et sa température trahissent le nombre de ses moles.»

Une canette vide bouchée, oubliée au soleil, se met à bomber. Rien n'est entré ni sorti. Que s'est-il passé, et peut-on en tirer le nombre de moles qu'elle renferme ? Huit notions y mènent : la pression, trois lois, leur réunion, l'équation d'état, le volume molaire et la mesure au laboratoire. On suppose acquis : la mole et les masses molaires.

## 🧱 La pression d'un gaz

Un ballon de baudruche presque vide, noué, est placé sous une cloche. On pompe l'air de la cloche : le ballon gonfle sans qu'on y ajoute rien.
Qu'est-ce qui le pousse ?

::: definition
**Pression d'un gaz** — Un gaz exerce des forces sur toute paroi en contact avec lui ; la pression P les rapporte à la surface. L'unité du Système international est le pascal (Pa) ; on emploie aussi le bar et l'atmosphère :
$$ 1 bar = 10⁵ Pa ; 1 atm = 1,013 × 10⁵ Pa $$
:::

Dans le ballon, l'air pousse vers l'extérieur ; dans la cloche, l'air restant pousse vers l'intérieur. Quand ce second appui faiblit, le ballon s'agrandit.

On mesure une pression avec un **manomètre**. Un manomètre **absolu** donne la pression réelle du gaz. Un manomètre **relatif** donne l'écart entre cette pression et celle de l'air extérieur.

::: figure Les deux enceintes sont dans le même état : compare les deux affichages, leur différence est la pression de l'air du dehors (valeurs d’illustration)
<svg viewBox="0 0 520 220"><title>Deux manomètres reliés à deux enceintes identiques : absolu 4,0 bar, relatif 3,0 bar</title><rect x="25" y="50" width="85" height="100" fill="#e8f5f1" stroke="#0f172a" stroke-width="2"/><circle cx="45" cy="80" r="3" fill="#0f6e56"/><circle cx="70" cy="65" r="3" fill="#0f6e56"/><circle cx="92" cy="95" r="3" fill="#0f6e56"/><circle cx="55" cy="110" r="3" fill="#0f6e56"/><circle cx="85" cy="120" r="3" fill="#0f6e56"/><circle cx="40" cy="130" r="3" fill="#0f6e56"/><circle cx="72" cy="135" r="3" fill="#0f6e56"/><path d="M110 100 L170 100" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="215" cy="100" r="45" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="215" y="97" text-anchor="middle" font-size="15" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4,0 bar</text><text x="215" y="118" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">absolu</text><rect x="270" y="50" width="85" height="100" fill="#e8f5f1" stroke="#0f172a" stroke-width="2"/><circle cx="290" cy="80" r="3" fill="#0f6e56"/><circle cx="315" cy="65" r="3" fill="#0f6e56"/><circle cx="337" cy="95" r="3" fill="#0f6e56"/><circle cx="300" cy="110" r="3" fill="#0f6e56"/><circle cx="330" cy="120" r="3" fill="#0f6e56"/><circle cx="285" cy="130" r="3" fill="#0f6e56"/><circle cx="317" cy="135" r="3" fill="#0f6e56"/><path d="M355 100 L415 100" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="460" cy="100" r="45" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="460" y="97" text-anchor="middle" font-size="15" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3,0 bar</text><text x="460" y="118" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">relatif</text><text x="67" y="175" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">enceinte</text><text x="312" y="175" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">enceinte</text><text x="260" y="205" text-anchor="middle" font-size="14" font-weight="600" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Dehors : air à environ 1,0 bar</text><path d="M265 40 L265 185" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 4"/></svg>
:::

::: exemple La pression réelle dans une cuve
Données d'illustration : un manomètre relatif relié à une cuve d'air indique 2,5 bar ; l'air extérieur est à 1,013 bar.

1. L'appareil est relatif : il donne l'écart avec l'extérieur.
2. P = 2,5 + 1,013 = 3,513 bar, car la pression réelle ajoute celle du dehors.
3. En pascals : P ≈ 3,5 × 10⁵ Pa.

:::

::: methode
**Obtenir la pression d'un gaz à introduire dans un calcul.**

1. Identifier le manomètre : absolu ou relatif.
2. S'il est relatif, ajouter la pression extérieure.
3. Convertir en pascals.

Cas limite : avec un manomètre absolu, l'étape 2 disparaît.
:::

::: piege
**Erreur : prendre l'affichage d'un manomètre relatif pour la pression du gaz.** Une roue « à 2,0 bar » au manomètre relatif contient de l'air à environ 3,0 bar. Un relatif qui affiche 0 ne signifie pas qu'il n'y a plus de gaz.
:::

::: verifie À toi : une cuve en dépression
Un manomètre absolu relié à une cuve indique 0,30 bar, l'air extérieur étant à 1,013 bar. Qu'indiquerait un manomètre relatif ?

---

Le relatif donne l'écart : 0,30 − 1,013 = −0,71 bar environ. Le signe moins traduit une pression inférieure à celle du dehors.
:::

::: retenir
P en pascals ; un manomètre relatif affiche l'écart avec l'air extérieur, un absolu la pression réelle.
:::

## 🪗 La loi de Boyle-Mariotte

On bouche une seringue pleine d'air puis on pousse le piston lentement, dans une pièce à température stable.
Comment la pression répond-elle au volume ?

::: definition
**Variables d'état et loi de Boyle-Mariotte** — La pression P, le volume V, la température et la quantité de matière n sont des grandeurs liées : les variables d'état du gaz. À température constante et pour une quantité de matière donnée :
$$ P × V = constante $$
La constante dépend de n et de la température.
:::

::: figure Quatre relevés d'illustration sur la même seringue à température constante : chaque fois que V est divisé, P est multipliée d'autant
<svg viewBox="0 0 360 295"><title>Courbe de la pression en fonction du volume : quatre points sur une courbe décroissante</title><path d="M60 180 L330 180" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="184" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><path d="M60 110 L330 110" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="114" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><path d="M60 40 L330 40" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="52" y="44" text-anchor="end" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><path d="M140.0 250 L140.0 30" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="140.0" y="268" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">20</text><path d="M220.0 250 L220.0 30" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="220.0" y="268" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">40</text><path d="M300.0 250 L300.0 30" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="300.0" y="268" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">60</text><path d="M60 250 L340 250" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M60 250 L60 25" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M136.0 28.9 L140.0 40.0 L144.0 50.0 L148.0 59.1 L152.0 67.4 L156.0 75.0 L160.0 82.0 L164.0 88.5 L168.0 94.4 L172.0 100.0 L176.0 105.2 L180.0 110.0 L184.0 114.5 L188.0 118.8 L192.0 122.7 L196.0 126.5 L200.0 130.0 L204.0 133.3 L208.0 136.5 L212.0 139.5 L216.0 142.3 L220.0 145.0 L224.0 147.6 L228.0 150.0 L232.0 152.3 L236.0 154.5 L240.0 156.7 L244.0 158.7 L248.0 160.6 L252.0 162.5 L256.0 164.3 L260.0 166.0 L264.0 167.6 L268.0 169.2 L272.0 170.8 L276.0 172.2 L280.0 173.6 L284.0 175.0 L288.0 176.3 L292.0 177.6 L296.0 178.8 L300.0 180.0 L304.0 181.1 L308.0 182.3 L312.0 183.3 L316.0 184.4 L320.0 185.4" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="300.0" cy="180.0" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="220.0" cy="145.0" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="180.0" cy="110.0" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="140.0" cy="40.0" r="4.5" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><text x="68" y="20" text-anchor="start" font-size="14" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P (10⁵ Pa)</text><text x="340" y="285" text-anchor="end" font-size="14" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V (mL)</text></svg>
:::

::: exemple Quatre positions du piston
Relevés d'illustration : V = 60 mL, 40 mL, 30 mL et 20 mL ; P = 1,0 ; 1,5 ; 2,0 et 3,0 (en 10⁵ Pa).

1. La seringue est bouchée (n constante) et la température ne change pas.
2. P × V donne 60 dans les quatre cas, en 10⁵ Pa·mL : le produit est constant.
3. Pour V = 25 mL : P = 60 / 25 = 2,4, soit 2,4 × 10⁵ Pa.

:::

::: methode
**Utiliser la loi de Boyle-Mariotte.**

1. Vérifier que n et la température sont les mêmes dans les deux états.
2. Écrire P₁ × V₁ = P₂ × V₂ avec les mêmes unités de chaque côté.
3. Isoler l'inconnue.

Cas limite : la loi est d'autant mieux suivie par un gaz réel que sa pression est faible.
:::

::: piege
**Erreur : faire varier P dans le même sens que V.** Diviser le volume par 2 ne divise pas la pression par 2 : il la multiplie par 2. Le produit reste, le quotient change.
:::

::: verifie À toi : la bulle qui remonte
Une bulle d'air de 2,0 cm³ part d'un fond où P = 3,0 × 10⁵ Pa et arrive en surface où P = 1,0 × 10⁵ Pa, à température supposée constante. Quel est son volume final ?

---

n et la température constantes : V₂ = 3,0 × 10⁵ × 2,0 / (1,0 × 10⁵) = 6,0 cm³.
:::

::: retenir
À n et température constantes, P × V ne change pas.
:::

## 🌡️ La loi de Charles et la température absolue

Un ballon de verre fermé, muni d'un thermomètre et d'un manomètre, chauffe au bain-marie : la pression monte.
Suit-elle la température Celsius en proportion ?

::: definition
**Température absolue** — Elle s'exprime en kelvins (K) : T(K) = θ(°C) + 273,15, arrondi à θ + 273 dans les calculs courants. **Loi de Charles** : à volume et quantité de matière constants, la pression est proportionnelle à T :
$$ P = k × T $$
k dépend de n et du volume.
:::

::: figure Volume et quantité constants : les points (valeurs d'illustration, de 0 à 100 °C) sont alignés ; prolonge la droite en pointillés, elle annule P vers −273 °C
<svg viewBox="0 0 400 280"><title>Droite de la pression en fonction de la température Celsius, prolongée en pointillés jusqu’à −273</title><path d="M40.0 165.0 L360.0 165.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="36.0" y="169.0" text-anchor="end" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><path d="M40.0 100.0 L360.0 100.0" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="36.0" y="104.0" text-anchor="end" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><path d="M120.0 230 L120.0 45" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="120.0" y="248" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−200</text><path d="M200.0 230 L200.0 45" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="200.0" y="248" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−100</text><path d="M360.0 230 L360.0 45" fill="none" stroke="#94a3b8" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/><text x="360.0" y="248" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">100</text><path d="M40.0 230 L376.0 230" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M280.0 230 L280.0 30" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M61.5 230 L280.0 100.0" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 5"/><path d="M280.0 100.0 L360.0 52.4" fill="none" stroke="#0f6e56" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="280.0" cy="100.0" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="300.0" cy="88.1" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="320.0" cy="76.2" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="340.0" cy="64.3" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><circle cx="360.0" cy="52.4" r="4" fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"/><text x="61.48000000000002" y="266" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−273</text><text x="286.0" y="118.0" text-anchor="start" font-size="14" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P₀</text><text x="288.0" y="32" text-anchor="start" font-size="14" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P (10⁵ Pa)</text><text x="376.0" y="266" text-anchor="end" font-size="14" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">θ (°C)</text></svg>
:::

La droite ne passe pas par l'origine des °C : P = a × θ + b, avec b = P₀ (pression à 0 °C) et a ≈ P₀/273. D'où P = (P₀/273) × (θ + 273). La valeur 0 K, soit −273,15 °C, est le **zéro absolu** : une pression ne peut pas être négative. C'est une extrapolation, un gaz réel se liquéfie avant.

::: exemple Le ballon au bain-marie
Données d'illustration : P₁ = 1,00 × 10⁵ Pa à 27 °C ; on chauffe à 87 °C ; le volume du verre est supposé fixe.

1. T₁ = 27 + 273 = 300 K et T₂ = 87 + 273 = 360 K.
2. V et n sont constants, donc P₂ / T₂ = P₁ / T₁.
3. P₂ = 1,00 × 10⁵ × 360 / 300 = 1,20 × 10⁵ Pa.

:::

::: methode
**Utiliser la loi de Charles.**

1. Passer chaque température en kelvins.
2. Vérifier que V et n sont constants, puis écrire P₁/T₁ = P₂/T₂.
3. Isoler l'inconnue ; revenir en °C si on le demande.

Cas limite : la loi ne vaut plus quand le gaz commence à se liquéfier.
:::

::: piege
**Erreur : faire la proportion avec les degrés Celsius.** Ici 87/27 ≈ 3,2 annoncerait 3,2 × 10⁵ Pa au lieu de 1,20 × 10⁵ Pa. À 0 °C la pression n'est pas nulle.
:::

::: verifie À toi : les coefficients de la droite
Un flacon rigide contient un gaz qui exerce P₀ = 8,19 × 10⁴ Pa à 0 °C. Écris P en fonction de θ (prendre 273).

---

a = P₀/273 = 8,19 × 10⁴ / 273 = 300 Pa·°C⁻¹ et b = P₀. Donc P = 300 × θ + 8,19 × 10⁴ (P en Pa, θ en °C).
:::

::: retenir
À V et n constants, P = k × T avec T en kelvins ; 0 K est le zéro absolu.
:::

## 🔥 La loi de Gay-Lussac

Une goutte d'eau colorée emprisonne l'air d'un ballon dans un tube ouvert. On réchauffe l'eau autour du ballon : la goutte avance puis s'arrête.
Que dit son arrêt ?

::: definition
**Loi de Gay-Lussac** — Pour une quantité de matière donnée et à pression constante, le volume d'un gaz est proportionnel à sa température absolue :
$$ V = k' × T $$
k' dépend de n et de la pression.
:::

Certains livres échangent les noms de Charles et de Gay-Lussac : regarde toujours quelle grandeur est constante.

::: figure La goutte sépare l'air du ballon de l'air libre : quand elle s'immobilise, les deux ont la même pression
<svg viewBox="0 0 420 220"><title>Ballon d’air plongé dans l’eau, prolongé par un tube ouvert contenant un index liquide</title><rect x="20" y="110" width="190" height="100" fill="#e6f0fb" stroke="#0f172a" stroke-width="2"/><circle cx="115" cy="160" r="35" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="115" y="165" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">air</text><path d="M108 126 L108 60 L400 60" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M122 126 L122 74 L400 74" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><rect x="230" y="61" width="14" height="12" fill="#0f6e56" stroke="#0f172a" stroke-width="2"/><rect x="310" y="61" width="14" height="12" fill="none" stroke="#0f6e56" stroke-width="2" stroke-dasharray="3 3"/><path d="M252 45 L300 45" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M292 40 L301 45 L292 50" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="237" y="95" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">index à froid</text><text x="330" y="115" text-anchor="middle" font-size="12" font-weight="600" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">index à chaud</text><path d="M325 102 L318 78" fill="none" stroke="#0f6e56" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/><text x="165" y="200" text-anchor="middle" font-size="13" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">eau</text><text x="395" y="45" text-anchor="end" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ouvert à l’air</text></svg>
:::

La goutte avance parce que l'air chauffé tend d'abord à pousser plus fort. Elle s'arrête quand la pression intérieure est revenue à celle de l'air extérieur : seul le volume a changé.

::: exemple De combien avance la goutte ?
Données d'illustration : 150 cm³ d'air à 20 °C ; on passe à 50 °C ; la section du tube est 0,50 cm².

1. P et n sont constants ; T₁ = 293 K et T₂ = 323 K.
2. V₂ = 150 × 323 / 293 ≈ 165,4 cm³.
3. L'air a gagné 15,4 cm³, soit une avance de 15,4 / 0,50 ≈ 31 cm.

:::

::: methode
**Utiliser la loi de Gay-Lussac.**

1. Vérifier que P et n sont constants, et passer en kelvins.
2. Écrire V₁/T₁ = V₂/T₂.
3. Isoler l'inconnue, puis répondre à la question (volume, variation, déplacement).

Cas limite : comme les deux autres, la loi vaut pour un gaz peu comprimé, loin de se liquéfier ; on néglige ici la dilatation du verre.
:::

::: piege
**Erreur : croire que la pression de l'air enfermé reste plus grande après l'arrêt.** La goutte mobile s'ajuste : tant que l'extrémité est ouverte, la pression finale est celle de l'atmosphère.
:::

::: verifie À toi : vers le froid
À pression constante, un gaz occupe 120 mL à 300 K. Quel volume occupe-t-il à 0 °C (273 K) ?

---

V = 120 × 273 / 300 ≈ 109 mL : refroidir diminue le volume, en proportion de T et non de θ.
:::

::: retenir
À P et n constants, V / T ne change pas, T en kelvins.
:::

## 🔗 Des trois lois à une seule

Un ballon-sonde part du sol et monte : la pression tombe et il fait plus froid.
Aucune des trois lois seule ne prévoit son volume. Comment faire ?

On imagine un état intermédiaire. Du départ (P₁, V₁, T₁), on fait d'abord varier la pression jusqu'à P₂ à T₁ constante : Boyle-Mariotte donne un volume V₃. Puis on fait varier la température jusqu'à T₂ à P₂ constante : Gay-Lussac mène à V₂. En éliminant V₃, il reste :

::: definition
**Transformation d'une quantité fixe de gaz** — Entre deux états quelconques d'une même quantité de matière :
$$ P₁ × V₁ / T₁ = P₂ × V₂ / T₂ $$
La valeur commune P × V / T est proportionnelle à n.
:::

::: exemple Le ballon-sonde
Données d'illustration : au sol P₁ = 1,0 × 10⁵ Pa, V₁ = 2,0 m³, T₁ = 290 K ; en altitude P₂ = 2,0 × 10⁴ Pa, T₂ = 220 K ; enveloppe souple et fermée.

1. n est constante ; P, V et T changent : on utilise la relation complète.
2. V₂ = V₁ × (P₁ / P₂) × (T₂ / T₁).
3. V₂ = 2,0 × 5,0 × 220 / 290 ≈ 7,6 m³.

:::

::: methode
**Passer d'un état à un autre.**

1. Repérer ce qui est constant ; si seul n l'est, garder la relation complète.
2. Isoler l'inconnue.
3. Calculer, avec T en kelvins et les mêmes unités des deux côtés.

Cas limite : si T ne change pas, on retrouve Boyle-Mariotte ; si V ne change pas, Charles.
:::

::: piege
**Erreur : appliquer une loi alors que sa grandeur « constante » a changé.** Avec Boyle-Mariotte seule, le ballon-sonde occuperait 10 m³ : on aurait oublié qu'il s'est refroidi.
:::

::: verifie À toi : un piston qu'on tasse et qu'on chauffe
On divise par 2 le volume d'un gaz enfermé, et sa température passe de 300 K à 450 K. Par combien sa pression est-elle multipliée ?

---

P₂ / P₁ = (V₁ / V₂) × (T₂ / T₁) = 2 × 1,5 = 3.
:::

::: retenir
Quantité fixe de gaz : P × V / T garde la même valeur.
:::

## 📐 L'équation d'état des gaz parfaits

Une bouteille rigide de dioxygène porte un manomètre.
Combien de moles de gaz contient-elle, sans l'ouvrir ?

::: definition
**Équation d'état** — L'expérience montre que P × V / T est proportionnelle à n, avec un coefficient commun à tous les gaz, la constante R = 8,31 J·mol⁻¹·K⁻¹ :
$$ P × V = n × R × T $$
P en Pa, V en m³, T en K, n en mol.
:::

Un gaz qui suit exactement cette relation est dit **parfait**. C'est un modèle : un gaz réel s'en rapproche d'autant mieux que sa pression est faible. L'air à la pression atmosphérique et à température ambiante convient. La relation ne dépend pas de la nature du gaz, même pour un mélange, dont la quantité est la somme n = n₁ + n₂ + …

::: exemple La bouteille de dioxygène
Données d'illustration : V = 10 L ; manomètre absolu : 5,0 × 10⁵ Pa ; 20 °C ; M(O₂) = 32 g·mol⁻¹.

1. V = 10 × 10⁻³ m³ et T = 293 K.
2. n = P × V / (R × T) = 5,0 × 10⁵ × 1,0 × 10⁻² / (8,31 × 293) ≈ 2,05 mol.
3. m = n × M ≈ 2,05 × 32 ≈ 66 g.

:::

::: methode
**Appliquer l'équation d'état.**

1. Écrire P en Pa, V en m³ (1 L = 10⁻³ m³ ; 1 mL = 10⁻⁶ m³) et T en K.
2. Isoler la grandeur cherchée : n, P, V ou T.
3. Calculer, puis passer à la masse si nécessaire.

Cas limite : à forte pression, la valeur obtenue n'est qu'approchée.
:::

::: piege
**Erreur : entrer les litres tels quels avec les pascals.** V = 10 au lieu de 0,010 donnerait plus de 2 000 mol dans une petite bouteille : un résultat mille fois trop grand.
:::

::: verifie À toi : quelle température ?
Dans un récipient de 10 L, 0,50 mol de gaz exercent 1,25 × 10⁵ Pa. Quelle est la température, en °C ?

---

T = P × V / (n × R) = 1,25 × 10⁵ × 1,0 × 10⁻² / (0,50 × 8,31) ≈ 301 K, soit environ 28 °C.
:::

::: retenir
P × V = n × R × T, en Pa, m³ et K, pour un gaz à pression modérée.
:::

## 📦 Le volume molaire

Au chapitre précédent, on a pris 22,4 L·mol⁻¹ à 0 °C et environ 24 L·mol⁻¹ à 25 °C.
D'où viennent ces deux nombres ?

::: definition
**Volume molaire** — C'est le volume d'une mole de gaz, V_M = V / n. L'équation d'état donne :
$$ V_M = R × T / P $$
Il dépend de T et de P, pas de la nature du gaz parfait.
:::

| θ (°C) | P (Pa) | V_M (L·mol⁻¹) |
| --- | --- | --- |
| 0 | 1,013 × 10⁵ | 22,4 |
| 20 | 1,013 × 10⁵ | 24,0 |
| 25 | 1,013 × 10⁵ | 24,5 |
| 100 | 1,013 × 10⁵ | 30,6 |

Tableau calculé avec T = θ + 273,15 ; avec 273, on lit 24,4 à 25 °C, ce qui convient aussi.

**La règle :** 24,0 L·mol⁻¹ est la valeur à 20 °C sous la pression atmosphérique normale, 1,013 × 10⁵ Pa. À d'autres conditions, on calcule V_M, sauf si l'énoncé donne sa valeur. Le 24 employé à 25 °C au chapitre précédent n'était qu'une valeur approchée.

::: exemple Un gaz sortant d'une étuve
Conditions : 100 °C et 1,013 × 10⁵ Pa.

1. T = 373 K.
2. V_M = 8,31 × 373 / (1,013 × 10⁵) ≈ 3,06 × 10⁻² m³·mol⁻¹.
3. Soit 30,6 L·mol⁻¹ : un quart de plus qu'à 25 °C.

:::

::: methode
**Calculer V_M dans des conditions données.**

1. Mettre T en kelvins et P en pascals.
2. Calculer R × T / P, en m³·mol⁻¹.
3. Multiplier par 1 000 pour obtenir des L·mol⁻¹.

Cas limite : un liquide ou un solide n'a pas ce volume molaire.
:::

::: piege
**Erreur : reprendre 24 L·mol⁻¹ quelles que soient les conditions.** À 100 °C sous 1,013 × 10⁵ Pa, un volume de 3,06 L contient 0,100 mol, et non 0,128 mol.
:::

::: verifie À toi : sans reprendre R
À 0 °C sous 1,013 × 10⁵ Pa, V_M = 22,4 L·mol⁻¹. Que vaut-il à 273 °C sous la même pression ?

---

T passe de 273 K à 546 K : elle double. À P constante, V_M est proportionnel à T, donc V_M = 44,8 L·mol⁻¹.
:::

::: retenir
V_M = R × T / P : une température et une pression fixent le volume d'une mole de gaz.
:::

## 🧪 Déterminer une quantité de matière par la pression

De la craie mise dans l'acide chlorhydrique dégage un gaz qui trouble l'eau de chaux : du dioxyde de carbone.
Comment le compter en moles ?

::: definition
**Principe** — On enferme le gaz dans un volume connu, on relève sa pression et sa température, puis :
$$ n = P × V / (R × T) $$
:::

La réaction est CaCO₃ (sd) + 2 H₃O⁺ → Ca²⁺ + CO₂ (g) + 3 H₂O. On remplit entièrement la seringue du gaz, on la retire et on la raccorde au manomètre ; pendant ce transfert, le gaz s'est mis à la pression atmosphérique du jour, que l'appareil affiche.

::: figure La seringue fixe le volume, le manomètre lit la pression, la température de la salle se relève à part, au thermomètre (non dessiné)
<svg viewBox="0 0 360 225"><title>Seringue graduée remplie de dioxyde de carbone, raccordée par un tube à un manomètre numérique</title><rect x="40" y="70" width="170" height="50" fill="none" stroke="#0f172a" stroke-width="2"/><rect x="40" y="72" width="120" height="46" fill="#e8f5f1" stroke="none" stroke-width="2"/><rect x="150" y="72" width="10" height="46" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/><path d="M160 95 L260 95" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M260 78 L260 112" fill="none" stroke="#0f172a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M40 95 L15 95" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M15 95 L15 160 L260 160 L260 150" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><rect x="230" y="150" width="110" height="45" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="285" y="178" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,013 × 10⁵ Pa</text><text x="95" y="100" text-anchor="middle" font-size="14" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">CO₂</text><text x="125" y="60" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">seringue (V lu sur le corps)</text><text x="285" y="213" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">manomètre absolu</text><path d="M65 120 L65 126" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M90 120 L90 126" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M115 120 L115 126" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M140 120 L140 126" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M165 120 L165 126" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
:::

::: exemple Une seringue de dioxyde de carbone
Relevés d'illustration : V = 50 mL ; P = 1,013 × 10⁵ Pa ; θ = 22 °C.

1. V = 50 × 10⁻⁶ m³ et T = 295 K.
2. n = 1,013 × 10⁵ × 50 × 10⁻⁶ / (8,31 × 295) ≈ 2,07 × 10⁻³ mol.
3. Masse correspondante : 2,07 × 10⁻³ × 44 ≈ 9,1 × 10⁻² g.

:::

::: methode
**Mesurer n pour un gaz produit.**

1. Recueillir le gaz dans un volume connu et relever P et θ.
2. Convertir V en m³ et θ en K, puis calculer n.
3. Passer à la grandeur demandée : masse, ou masse molaire M = m / n.

Cas limite : la seringue ne contient que le gaz recueilli à l'instant, pas tout le gaz produit.
:::

::: piege
**Erreur : convertir les millilitres avec 10⁻³.** 1 mL vaut 10⁻⁶ m³. Avec 50 × 10⁻³ m³, la seringue contiendrait 2 mol, soit environ 90 g de gaz dans 50 mL.
:::

::: verifie À toi : de l'air dans la seringue
Au début, on a oublié de vider l'air de la seringue avant d'aspirer le gaz. Que représente alors le n calculé ?

---

La somme n(air) + n(CO₂) : l'équation d'état compte toutes les moles gazeuses présentes. On surestime le dioxyde de carbone.
:::

::: retenir
Volume connu, pression et température relevées : n = P × V / (R × T).
:::

> 🏆 La canette qui bombe a trouvé son explication : à volume presque fixe, chauffer fait monter la pression, et la relation P × V = n × R × T compte les moles sans rien ouvrir.
