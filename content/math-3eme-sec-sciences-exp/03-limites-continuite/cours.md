# 🎯 Limites et continuité — viser une valeur sans la toucher

> 💡 «Regarde où va f(x), pas seulement où elle est.»

Au chapitre précédent, f(a) existait et la courbe passait par là. Ici, le point d’abscisse a peut manquer, ou être mal placé. La **limite** dit la hauteur que la courbe vise. Huit notions, dans l’ordre du manuel.

## 🔭 Limite finie en un réel

La fonction f(x) = (2x² − 2)/(x − 1) n’existe pas en x = 1.
Pourtant f(0,9) = 3,8, f(0,99) = 3,98 et f(1,01) = 4,02. Vers quelle valeur vont ces nombres ?

::: definition
Soit f définie sur un intervalle ouvert I, sauf peut-être en un réel a de I. On dit que f(x) **tend vers le réel L lorsque x tend vers a** si, pour tout β > 0, il existe α > 0 tel que si x appartient à I et 0 < |x − a| < α, alors |f(x) − L| < β. On écrit lim x→a f(x) = L, ou lim a f = L.
:::

::: figure Quand x reste dans la bande verte, sans valoir 1, la courbe reste dans la bande bleue autour de 4
<svg viewBox="0 0 340 240">
<title>La droite y = 2x + 2 privée du point d’abscisse 1, avec une bande autour de 1 et une bande autour de 4</title>
<rect x="119.3" y="28.0" width="101.4" height="184.0" fill="#dcfce7"/>
<rect x="28.0" y="79.9" width="284.0" height="47.2" fill="#dbeafe"/>
<line x1="14" y1="197.8" x2="328" y2="197.8" stroke="#0f172a" stroke-width="1.4"/>
<line x1="68.6" y1="228" x2="68.6" y2="12" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="328,197.8 320,193.8 320,201.8" fill="#0f172a"/>
<polygon points="68.6,12 64.6,20 72.6,20" fill="#0f172a"/>
<text x="326.0" y="190.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">x</text>
<text x="79.6" y="20.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">y</text>
<text x="59.6" y="211.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0</text>
<line x1="119.3" y1="194.8" x2="119.3" y2="200.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="119.3" y="213.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0,5</text>
<line x1="170.0" y1="194.8" x2="170.0" y2="200.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="170.0" y="213.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text>
<line x1="220.7" y1="194.8" x2="220.7" y2="200.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="220.7" y="213.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1,5</text>
<line x1="65.6" y1="127.1" x2="71.6" y2="127.1" stroke="#0f172a" stroke-width="1.4"/>
<text x="60.6" y="131.1" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">3</text>
<line x1="65.6" y1="103.5" x2="71.6" y2="103.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="60.6" y="107.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">4</text>
<line x1="65.6" y1="79.9" x2="71.6" y2="79.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="60.6" y="83.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">5</text>
<path d="M28.0 169.5 L32.7 167.3 L37.5 165.1 L42.2 162.9 L46.9 160.7 L51.7 158.5 L56.4 156.3 L61.1 154.1 L65.9 151.9 L70.6 149.7 L75.3 147.5 L80.1 145.3 L84.8 143.1 L89.5 140.9 L94.3 138.7 L99.0 136.5 L103.7 134.3 L108.5 132.1 L113.2 129.9 L117.9 127.7 L122.7 125.5 L127.4 123.3 L132.1 121.1 L136.9 118.9 L141.6 116.7 L146.3 114.5 L151.1 112.3 L155.8 110.1 L160.5 107.9 L165.3 105.7 L170.0 103.5 L174.7 101.3 L179.5 99.1 L184.2 96.9 L188.9 94.7 L193.7 92.5 L198.4 90.3 L203.1 88.1 L207.9 85.9 L212.6 83.7 L217.3 81.5 L222.1 79.3 L226.8 77.1 L231.5 74.9 L236.3 72.7 L241.0 70.5 L245.7 68.3 L250.5 66.1 L255.2 63.9 L259.9 61.7 L264.7 59.5 L269.4 57.3 L274.1 55.0 L278.9 52.8 L283.6 50.6 L288.3 48.4 L293.1 46.2 L297.8 44.0 L302.5 41.8 L307.3 39.6 L312.0 37.4" fill="none" stroke="#0f6e56" stroke-width="2.6"/>
<line x1="170.0" y1="197.8" x2="170.0" y2="103.5" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="68.6" y1="103.5" x2="170.0" y2="103.5" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<circle cx="170.0" cy="103.5" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.2"/>
<text x="293.6" y="59.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">C</text>
</svg>
:::

La condition 0 < |x − a| écarte x = a : la valeur en a, si elle existe, ne compte pas.

::: exemple Prouver que la limite en 1 vaut 4

1. Pour x ≠ 1, f(x) = 2(x − 1)(x + 1)/(x − 1) = 2x + 2 : on peut simplifier car x − 1 n’est pas nul.
2. |f(x) − 4| = |2x − 2| = 2 × |x − 1| : on fait apparaître l’écart sur x.
3. Pour β donné, 2 × |x − 1| < β dès que |x − 1| < β/2 : α = β/2 convient, donc la limite est 4.

:::

::: piege
**Erreur : « f n’est pas définie en 1, donc f n’a pas de limite en 1 ».** L’erreur tente, car on ne peut pas calculer f(1). Or la définition n’utilise que les x différents de 1 : ici la limite existe et vaut 4.
:::

::: propriete
(Théorème admis.) Si f admet une limite en a, cette limite est **unique**.
:::

::: verifie À toi : la précision demandée
Ici α = β/2 convient. Quel α choisir pour obtenir |f(x) − 4| < 0,01 ?

---

On veut 2 × |x − 1| < 0,01, donc |x − 1| < 0,005, avec x ≠ 1. α = 0,005 convient.
:::

::: retenir
lim a f = L : f(x) est aussi proche de L qu’on veut dès que x, différent de a, est assez proche de a.
:::

## 🔗 Limite et continuité en a

Faut-il refaire le travail sur β et α pour g(x) = x² − 4x + 7 en 3,
alors qu’on sait que g est continue ?

::: propriete
Soit f définie sur un intervalle ouvert I et a un réel de I. f est **continue en a** si et seulement si lim x→a f(x) = f(a).
:::

::: exemple Lire la limite dans la valeur

1. g est un polynôme : elle est continue en 3, on peut donc utiliser le théorème.
2. La limite cherchée est g(3) : c’est le sens « continue ⟹ limite égale à la valeur ».
3. g(3) = 9 − 12 + 7 = 4, donc lim x→3 g(x) = 4.

:::

::: piege
**Erreur : prendre la valeur en a pour la limite sans vérifier la continuité.** Soit h(x) = x + 1 si x ≠ 2, et h(2) = 5. Répondre « 5 » tente car h(2) est donné. Près de 2, h(x) est proche de 3 : lim x→2 h(x) = 3.
:::

::: figure Le trou est à la hauteur 3, la limite ; le point plein est à la hauteur 5, la valeur h(2)
<svg viewBox="0 0 340 240">
<title>La droite y = x + 1 trouée en abscisse 2 et un point isolé d’ordonnée 5</title>
<line x1="14" y1="196.2" x2="328" y2="196.2" stroke="#0f172a" stroke-width="1.4"/>
<line x1="65.0" y1="228" x2="65.0" y2="12" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="328,196.2 320,192.2 320,200.2" fill="#0f172a"/>
<polygon points="65.0,12 61.0,20 69.0,20" fill="#0f172a"/>
<text x="326.0" y="189.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">x</text>
<text x="76.0" y="20.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">y</text>
<text x="56.0" y="210.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0</text>
<line x1="188.5" y1="193.2" x2="188.5" y2="199.2" stroke="#0f172a" stroke-width="1.4"/>
<text x="188.5" y="212.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2</text>
<line x1="62.0" y1="117.4" x2="68.0" y2="117.4" stroke="#0f172a" stroke-width="1.4"/>
<text x="57.0" y="121.4" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">3</text>
<line x1="62.0" y1="64.8" x2="68.0" y2="64.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="57.0" y="68.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">5</text>
<path d="M28.0 185.7 L32.7 183.7 L37.5 181.7 L42.2 179.7 L46.9 177.7 L51.7 175.6 L56.4 173.6 L61.1 171.6 L65.9 169.6 L70.6 167.6 L75.3 165.6 L80.1 163.5 L84.8 161.5 L89.5 159.5 L94.3 157.5 L99.0 155.5 L103.7 153.5 L108.5 151.5 L113.2 149.4 L117.9 147.4 L122.7 145.4 L127.4 143.4 L132.1 141.4 L136.9 139.4 L141.6 137.3 L146.3 135.3 L151.1 133.3 L155.8 131.3 L160.5 129.3 L165.3 127.3 L170.0 125.3 L174.7 123.2 L179.5 121.2 L184.2 119.2 L188.9 117.2 L193.7 115.2 L198.4 113.2 L203.1 111.2 L207.9 109.1 L212.6 107.1 L217.3 105.1 L222.1 103.1 L226.8 101.1 L231.5 99.1 L236.3 97.0 L241.0 95.0 L245.7 93.0 L250.5 91.0 L255.2 89.0 L259.9 87.0 L264.7 85.0 L269.4 82.9 L274.1 80.9 L278.9 78.9 L283.6 76.9 L288.3 74.9 L293.1 72.9 L297.8 70.8 L302.5 68.8 L307.3 66.8 L312.0 64.8" fill="none" stroke="#0f6e56" stroke-width="2.6"/>
<line x1="188.5" y1="196.2" x2="188.5" y2="64.8" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="65.0" y1="117.4" x2="188.5" y2="117.4" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="65.0" y1="64.8" x2="188.5" y2="64.8" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<circle cx="188.5" cy="117.4" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.2"/>
<circle cx="188.5" cy="64.8" r="4" fill="#0f6e56" stroke="#0f6e56" stroke-width="2.2"/>
</svg>
:::

::: methode
La fonction est-elle continue en a (polynôme, rationnelle définie en a, racine ou valeur absolue permises) ? Si oui, la limite est f(a). Sinon, il faut une autre voie.
:::

::: verifie À toi : une fonction avec racine
Calcule lim x→2 de √(3x² + 4).

---

3x² + 4 est un polynôme positif : sa racine est continue en 2. La limite est donc la valeur : √16 = 4.
:::

::: retenir
f continue en a ⟺ lim a f = f(a).
:::

## 🧮 Calculer par une fonction égale sauf en a

En x = 2, le quotient (x² + x − 6)/(x − 2) donne « 0 sur 0 » : on ne peut rien lire.
Comment trouver sa limite ?

::: propriete
Soit f définie sur I, sauf peut-être en a, et g définie sur I. Si g est **continue en a** et si f(x) = g(x) pour tout x ≠ a, alors lim x→a f(x) = g(a).
:::

::: exemple Factoriser par x − a

1. x² + x − 6 = (x − 2)(x + 3) : le numérateur s’annule en 2, il contient le facteur x − 2.
2. Pour x ≠ 2, le quotient vaut x + 3 : c’est la fonction g.
3. g est continue en 2, donc la limite vaut g(2) = 5.

:::

::: exemple Multiplier par le conjugué

1. Pour q(x) = (√(x + 3) − 2)/(x − 1), on multiplie haut et bas par √(x + 3) + 2, le **conjugué** de √(x + 3) − 2 (même écriture, signe du milieu changé) : la racine du haut disparaît.
2. Le numérateur devient x + 3 − 4 = x − 1 ; pour x ≠ 1, q(x) = 1/(√(x + 3) + 2).
3. Cette fonction est continue en 1 : la limite vaut 1/4.

:::

::: piege
**Erreur : conclure dès qu’on lit « 0 sur 0 ».** Répondre 0 ou 1 tente, à cause du 0 en haut ou des deux zéros. Ce signe dit seulement qu’il faut transformer l’écriture : ici la limite vaut 5.
:::

::: methode
Factorise par x − a, ou multiplie par le conjugué ; remplace √((x − a)²) par |x − a|. Simplifie pour x ≠ a, puis prends la valeur en a. Cas limite : s’il reste une valeur absolue dont le contenu change de signe en a, étudie chaque côté.
:::

::: verifie À toi : une différence de carrés
Calcule la limite en 5 de (x² − 25)/(x − 5).

---

Pour x ≠ 5, le quotient vaut x + 5, fonction continue en 5 : la limite est 10.
:::

::: retenir
On remplace f par g, continue en a et égale à f ailleurs : la limite est g(a).
:::

## 🩹 Prolongement par continuité

La courbe de f(x) = (x³ − x²)/(x − 1) est une parabole à laquelle manque un point.
Quelle valeur donner en 1 pour boucher le trou ?

::: propriete
Soit f définie sur I sauf en a, admettant une limite L en a. La fonction F définie par F(x) = f(x) si x ≠ a et F(a) = L est continue en a. C’est le **prolongement par continuité** en a de f ; on dit que f est **prolongeable par continuité** en a.
:::

::: figure Il manque un seul point, A(1 ; 1) : F est la courbe obtenue en le remettant
<svg viewBox="0 0 340 240">
<title>La parabole y = x² privée de son point d’abscisse 1</title>
<line x1="14" y1="193.6" x2="328" y2="193.6" stroke="#0f172a" stroke-width="1.4"/>
<line x1="157.1" y1="228" x2="157.1" y2="12" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="328,193.6 320,189.6 320,197.6" fill="#0f172a"/>
<polygon points="157.1,12 153.1,20 161.1,20" fill="#0f172a"/>
<text x="326.0" y="186.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">x</text>
<text x="168.1" y="20.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">y</text>
<text x="148.1" y="207.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0</text>
<line x1="221.6" y1="190.6" x2="221.6" y2="196.6" stroke="#0f172a" stroke-width="1.4"/>
<text x="221.6" y="209.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text>
<line x1="154.1" y1="162.9" x2="160.1" y2="162.9" stroke="#0f172a" stroke-width="1.4"/>
<text x="149.1" y="166.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text>
<path d="M28.0 70.9 L32.6 79.6 L37.3 87.9 L41.9 95.9 L46.5 103.6 L51.1 111.0 L55.8 118.0 L60.4 124.8 L65.0 131.2 L69.6 137.3 L74.3 143.1 L78.9 148.6 L83.5 153.7 L88.1 158.6 L92.8 163.1 L97.4 167.4 L102.0 171.3 L106.6 174.9 L111.3 178.1 L115.9 181.1 L120.5 183.8 L125.1 186.1 L129.8 188.1 L134.4 189.8 L139.0 191.2 L143.6 192.3 L148.3 193.0 L152.9 193.5 L157.5 193.6 L162.1 193.4 L166.8 192.9 L171.4 192.1 L176.0 191.0 L180.7 189.5 L185.3 187.8 L189.9 185.7 L194.5 183.3 L199.2 180.6 L203.8 177.6 L208.4 174.2 L213.0 170.6 L217.7 166.6 L222.3 162.3 L226.9 157.7 L231.5 152.8 L236.2 147.6 L240.8 142.0 L245.4 136.2 L250.0 130.0 L254.7 123.5 L259.3 116.7 L263.9 109.6 L268.5 102.2 L273.2 94.4 L277.8 86.4 L282.4 78.0 L287.0 69.3 L291.7 60.3 L296.3 51.0 L300.9 41.3 L305.5 31.4" fill="none" stroke="#0f6e56" stroke-width="2.6"/>
<line x1="221.6" y1="193.6" x2="221.6" y2="162.9" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="157.1" y1="162.9" x2="221.6" y2="162.9" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<circle cx="221.6" cy="162.9" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.2"/>
<text x="233.6" y="170.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">A</text>
</svg>
:::

::: exemple Construire F

1. Pour x ≠ 1, f(x) = x²(x − 1)/(x − 1) = x² : on factorise pour simplifier.
2. lim x→1 f(x) = 1, car x ↦ x² est continue en 1.
3. On pose F(1) = 1 et F(x) = f(x) sinon, c’est-à-dire F(x) = x² pour tout réel x.

:::

::: piege
**Erreur : croire que tout trou se bouche.** x ↦ |x|/x n’est pas définie en 0 et vaut 1 à droite, −1 à gauche. Sans limite en 0, aucune valeur ne donne une fonction continue.
:::

::: methode
Calcule d’abord la limite L en a. Si elle existe, pose F(a) = L. Si f n’a pas de limite en a, il n’y a pas de prolongement.
:::

::: verifie À toi : boucher un trou
Prolonge x ↦ (x² + 2x)/x en 0.

---

Pour x ≠ 0, l’expression vaut x + 2 ; sa limite en 0 est 2. On pose F(0) = 2, donc F(x) = x + 2 sur ℝ.
:::

::: retenir
f prolongeable en a ⟺ f a une limite finie L en a ; alors F(a) = L.
:::

## ➕ Opérations sur les limites finies

Près de a, f(x) est proche de 5 et g(x) proche de −1.
De quoi le produit et le quotient sont-ils proches ?

::: propriete
Si lim a f = L et lim a g = L′, alors lim a (f + g) = L + L′, lim a (kf) = kL pour tout réel k, lim a (fg) = LL′ et lim a |f| = |L|. Si L ≠ 0, lim a 1/f = 1/L. Si L′ ≠ 0, lim a f/g = L/L′.
:::

::: exemple Avec L = 5 et L′ = −1

1. Le produit : lim a (fg) = 5 × (−1) = −5, car les deux limites existent.
2. La somme avec coefficient : lim a (f + 3g) = 5 + 3 × (−1) = 2.
3. Le quotient : L′ = −1 n’est pas nul, donc lim a f/g = 5/(−1) = −5.

:::

::: piege
**Erreur : appliquer le quotient quand L′ = 0.** Pour (x² − x)/x en 0, les deux limites sont nulles et « 0/0 » n’a pas de sens. Simplifie d’abord : x − 1, de limite −1.
:::

::: methode
Vérifie que chaque morceau a une limite finie, puis que le dénominateur n’a pas pour limite 0. Calcule morceau par morceau.
:::

::: verifie À toi : valeur absolue et inverse
Si lim a f = −4, que valent lim a |f| et lim a 1/f ?

---

lim a |f| = |−4| = 4. Comme −4 ≠ 0, lim a 1/f = 1/(−4) = −1/4.
:::

::: retenir
Les limites finies s’ajoutent et se multiplient ; pour un quotient, la limite du bas doit être non nulle.
:::

## ⚖️ Limite et ordre : signe et racine

Si f(x) reste positive près de 3, sa limite peut-elle être négative ?
Et que devient √f(x) ?

::: propriete
Soit f définie sur I, sauf peut-être en a, de limite L en a. Si f(x) est positif pour tout x ≠ a, alors L ≥ 0, et lim a √f = √L. Si f(x) est négatif pour tout x ≠ a, alors L ≤ 0.
:::

::: exemple Limite d’une racine

1. Sur I = ]0 ; 6[, pour x ≠ 3, f(x) = (x² + x − 12)/(x − 3) = x + 4 : on simplifie par x − 3.
2. f est positive sur I et lim x→3 f(x) = 7 : les deux conditions du théorème sont réunies.
3. Donc lim x→3 √f(x) = √7.

:::

::: piege
**Erreur : « f(x) > 0, donc L > 0 ».** La fonction x ↦ (x − 2)² est strictement positive pour x ≠ 2, mais sa limite en 2 est 0. L’inégalité devient large : L ≥ 0.
:::

::: methode
Pour √f : vérifie que f est positive autour de a, calcule L, puis prends √L.
:::

::: verifie À toi : le signe d’une limite
Une fonction négative pour tout x ≠ 1 peut-elle avoir pour limite 2 en 1 ?

---

Non : si f(x) est négatif pour tout x ≠ 1, sa limite L vérifie L ≤ 0. Or 2 est positif.
:::

::: retenir
f positive autour de a, de limite L en a : L ≥ 0 et lim a √f = √L.
:::

## ↔️ Limite à droite, limite à gauche

La fonction k vaut x + 1 avant 2 et x + 2 après 2.
Vers quoi tend-elle en 2 ? La réponse dépend-elle du côté ?

::: definition
f admet pour **limite L à droite en a** si, pour tout β > 0, il existe α > 0 tel que si x ∈ I et 0 < x − a < α, alors |f(x) − L| < β. On écrit lim x→a⁺ f(x) = L. **À gauche** : même phrase avec 0 < a − x < α, notée lim x→a⁻ f(x) = L.
:::

::: figure En arrivant par la gauche on vise la hauteur 3 ; par la droite, la hauteur 4
<svg viewBox="0 0 340 240">
<title>Deux demi-droites trouées en abscisse 2, aux hauteurs 3 et 4</title>
<line x1="14" y1="197.5" x2="328" y2="197.5" stroke="#0f172a" stroke-width="1.4"/>
<line x1="62.1" y1="228" x2="62.1" y2="12" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="328,197.5 320,193.5 320,201.5" fill="#0f172a"/>
<polygon points="62.1,12 58.1,20 66.1,20" fill="#0f172a"/>
<text x="326.0" y="190.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">x</text>
<text x="73.1" y="20.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">y</text>
<text x="53.1" y="211.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0</text>
<line x1="175.7" y1="194.5" x2="175.7" y2="200.5" stroke="#0f172a" stroke-width="1.4"/>
<text x="175.7" y="213.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2</text>
<line x1="59.1" y1="124.8" x2="65.1" y2="124.8" stroke="#0f172a" stroke-width="1.4"/>
<text x="54.1" y="128.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">3</text>
<line x1="59.1" y1="100.6" x2="65.1" y2="100.6" stroke="#0f172a" stroke-width="1.4"/>
<text x="54.1" y="104.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">4</text>
<path d="M28.0 187.8 L30.5 186.7 L32.9 185.7 L35.4 184.6 L37.8 183.6 L40.3 182.5 L42.8 181.5 L45.2 180.4 L47.7 179.4 L50.2 178.3 L52.6 177.3 L55.1 176.2 L57.5 175.2 L60.0 174.2 L62.5 173.1 L64.9 172.1 L67.4 171.0 L69.8 170.0 L72.3 168.9 L74.8 167.9 L77.2 166.8 L79.7 165.8 L82.1 164.7 L84.6 163.7 L87.1 162.6 L89.5 161.6 L92.0 160.5 L94.5 159.5 L96.9 158.4 L99.4 157.4 L101.8 156.3 L104.3 155.3 L106.8 154.2 L109.2 153.2 L111.7 152.1 L114.1 151.1 L116.6 150.0 L119.1 149.0 L121.5 147.9 L124.0 146.9 L126.5 145.8 L128.9 144.8 L131.4 143.7 L133.8 142.7 L136.3 141.6 L138.8 140.6 L141.2 139.5 L143.7 138.5 L146.1 137.4 L148.6 136.4 L151.1 135.3 L153.5 134.3 L156.0 133.2 L158.5 132.2 L160.9 131.1 L163.4 130.1 L165.8 129.0 L168.3 128.0 L170.8 126.9 L173.2 125.9 L175.7 124.8" fill="none" stroke="#0f6e56" stroke-width="2.6"/>
<path d="M175.7 100.6 L178.0 99.7 L180.2 98.7 L182.5 97.7 L184.8 96.8 L187.0 95.8 L189.3 94.8 L191.6 93.9 L193.9 92.9 L196.1 91.9 L198.4 90.9 L200.7 90.0 L202.9 89.0 L205.2 88.0 L207.5 87.1 L209.8 86.1 L212.0 85.1 L214.3 84.2 L216.6 83.2 L218.8 82.2 L221.1 81.3 L223.4 80.3 L225.7 79.3 L227.9 78.4 L230.2 77.4 L232.5 76.4 L234.8 75.5 L237.0 74.5 L239.3 73.5 L241.6 72.5 L243.8 71.6 L246.1 70.6 L248.4 69.6 L250.7 68.7 L252.9 67.7 L255.2 66.7 L257.5 65.8 L259.7 64.8 L262.0 63.8 L264.3 62.9 L266.6 61.9 L268.8 60.9 L271.1 60.0 L273.4 59.0 L275.6 58.0 L277.9 57.1 L280.2 56.1 L282.5 55.1 L284.7 54.1 L287.0 53.2 L289.3 52.2 L291.6 51.2 L293.8 50.3 L296.1 49.3 L298.4 48.3 L300.6 47.4 L302.9 46.4 L305.2 45.4 L307.5 44.5 L309.7 43.5 L312.0 42.5" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<line x1="175.7" y1="197.5" x2="175.7" y2="100.6" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="62.1" y1="124.8" x2="175.7" y2="124.8" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="62.1" y1="100.6" x2="175.7" y2="100.6" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<circle cx="175.7" cy="124.8" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.2"/>
<circle cx="175.7" cy="100.6" r="4" fill="#ffffff" stroke="#1d4ed8" stroke-width="2.2"/>
</svg>
:::

Chaque branche indique la limite de son côté.

::: exemple Une valeur absolue en 4
Soit r(x) = |2x − 8|/(x − 4).

1. Pour x > 4, |2x − 8| = 2x − 8, donc r(x) = 2 : la limite à droite est 2.
2. Pour x < 4, |2x − 8| = 8 − 2x, donc r(x) = −2 : la limite à gauche est −2.
3. Les deux limites diffèrent : r n’a pas de limite en 4.

:::

::: piege
**Erreur : écrire |x − a| = x − a des deux côtés.** La simplification paraît directe, mais elle ne vaut que pour x ≥ a. À gauche, |x − a| = a − x : le signe change.
:::

::: propriete
(Théorème admis.) lim x→a f(x) = L si et seulement si les limites à droite et à gauche en a valent toutes deux L.
:::

::: verifie À toi : deux côtés qui s’accordent
s(x) = 3x si x < 1, et s(x) = x + 2 si x > 1. s a-t-elle une limite en 1 ?

---

À gauche, 3x tend vers 3 ; à droite, x + 2 tend vers 3. Les deux limites sont égales : lim x→1 s(x) = 3, même sans s(1).
:::

::: retenir
Limite en a : les deux côtés doivent exister et être égaux.
:::

## 🧩 Continuité à droite, à gauche et raccords

Soit u(x) = x + 1 si x < 1 et u(x) = 2x + p si x ≥ 1.
Quelle valeur de p évite le saut en 1 ?

::: propriete
f est continue à droite en a si et seulement si lim x→a⁺ f(x) = f(a) ; continue à gauche en a si et seulement si lim x→a⁻ f(x) = f(a). Sur un intervalle ouvert autour de a, f est continue en a si et seulement si elle l’est à droite et à gauche.
:::

::: figure Avec p = 2, le point plein (1 ; 4) et l’extrémité de gauche, à la hauteur 2, ne se touchent pas
<svg viewBox="0 0 340 240">
<title>Une branche à gauche de 1 arrivant à la hauteur 2 et une branche à droite partant de la hauteur 4</title>
<line x1="14" y1="189.0" x2="328" y2="189.0" stroke="#0f172a" stroke-width="1.4"/>
<line x1="126.8" y1="228" x2="126.8" y2="12" stroke="#0f172a" stroke-width="1.4"/>
<polygon points="328,189.0 320,185.0 320,193.0" fill="#0f172a"/>
<polygon points="126.8,12 122.8,20 130.8,20" fill="#0f172a"/>
<text x="326.0" y="182.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">x</text>
<text x="137.8" y="20.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">y</text>
<text x="117.8" y="203.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">0</text>
<line x1="188.5" y1="186.0" x2="188.5" y2="192.0" stroke="#0f172a" stroke-width="1.4"/>
<text x="188.5" y="205.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">1</text>
<line x1="123.8" y1="150.7" x2="129.8" y2="150.7" stroke="#0f172a" stroke-width="1.4"/>
<text x="118.8" y="154.7" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">2</text>
<line x1="123.8" y1="112.3" x2="129.8" y2="112.3" stroke="#0f172a" stroke-width="1.4"/>
<text x="118.8" y="116.3" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="4" stroke-linejoin="round">4</text>
<path d="M28.0 200.5 L30.7 199.7 L33.4 198.8 L36.0 198.0 L38.7 197.2 L41.4 196.3 L44.1 195.5 L46.7 194.7 L49.4 193.9 L52.1 193.0 L54.8 192.2 L57.4 191.4 L60.1 190.5 L62.8 189.7 L65.5 188.9 L68.1 188.0 L70.8 187.2 L73.5 186.4 L76.2 185.6 L78.8 184.7 L81.5 183.9 L84.2 183.1 L86.9 182.2 L89.5 181.4 L92.2 180.6 L94.9 179.7 L97.6 178.9 L100.2 178.1 L102.9 177.2 L105.6 176.4 L108.3 175.6 L110.9 174.8 L113.6 173.9 L116.3 173.1 L119.0 172.3 L121.6 171.4 L124.3 170.6 L127.0 169.8 L129.7 168.9 L132.3 168.1 L135.0 167.3 L137.7 166.4 L140.4 165.6 L143.0 164.8 L145.7 164.0 L148.4 163.1 L151.1 162.3 L153.7 161.5 L156.4 160.6 L159.1 159.8 L161.8 159.0 L164.4 158.1 L167.1 157.3 L169.8 156.5 L172.5 155.6 L175.1 154.8 L177.8 154.0 L180.5 153.2 L183.2 152.3 L185.8 151.5 L188.5 150.7" fill="none" stroke="#0f6e56" stroke-width="2.6"/>
<path d="M188.5 112.3 L190.6 111.1 L192.6 109.8 L194.7 108.5 L196.8 107.2 L198.8 105.9 L200.9 104.7 L202.9 103.4 L205.0 102.1 L207.0 100.8 L209.1 99.6 L211.2 98.3 L213.2 97.0 L215.3 95.7 L217.3 94.4 L219.4 93.2 L221.4 91.9 L223.5 90.6 L225.6 89.3 L227.6 88.1 L229.7 86.8 L231.7 85.5 L233.8 84.2 L235.9 82.9 L237.9 81.7 L240.0 80.4 L242.0 79.1 L244.1 77.8 L246.1 76.6 L248.2 75.3 L250.3 74.0 L252.3 72.7 L254.4 71.4 L256.4 70.2 L258.5 68.9 L260.6 67.6 L262.6 66.3 L264.7 65.1 L266.7 63.8 L268.8 62.5 L270.8 61.2 L272.9 59.9 L275.0 58.7 L277.0 57.4 L279.1 56.1 L281.1 54.8 L283.2 53.6 L285.2 52.3 L287.3 51.0 L289.4 49.7 L291.4 48.4 L293.5 47.2 L295.5 45.9 L297.6 44.6 L299.7 43.3 L301.7 42.1 L303.8 40.8 L305.8 39.5 L307.9 38.2 L309.9 36.9 L312.0 35.7" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<line x1="188.5" y1="189.0" x2="188.5" y2="112.3" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="126.8" y1="150.7" x2="188.5" y2="150.7" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="126.8" y1="112.3" x2="188.5" y2="112.3" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>
<circle cx="188.5" cy="150.7" r="4" fill="#ffffff" stroke="#0f6e56" stroke-width="2.2"/>
<circle cx="188.5" cy="112.3" r="4" fill="#1d4ed8" stroke="#1d4ed8" stroke-width="2.2"/>
</svg>
:::

::: exemple Trouver p

1. u(1) = 2 + p, avec l’expression valable en 1.
2. À droite, lim x→1⁺ u(x) = 2 + p : u est donc continue à droite en 1, quel que soit p.
3. À gauche, lim x→1⁻ u(x) = 2 : on impose 2 + p = 2, donc p = 0.

:::

::: piege
**Erreur : ne tester qu’un côté.** Avec p = 2, u est continue à droite en 1, et l’on conclut trop vite. La limite à gauche vaut 2 et u(1) = 4 : u saute.
:::

::: methode
Calcule f(a), la limite à gauche, puis la limite à droite, chacune avec sa formule. Égalise les trois pour trouver le paramètre. Variante au bord d’un intervalle : si g est continue à droite en a et égale à f sur ]a ; b[, alors lim x→a⁺ f(x) = g(a).
:::

::: verifie À toi : la partie entière
Rappel : E(x), la partie entière de x, est le plus grand entier inférieur ou égal à x.
En 5, E est-elle continue à droite ? à gauche ?

---

E(5) = 5. À droite, E(x) = 5 : la limite vaut E(5), donc E est continue à droite. À gauche, E(x) = 4 ≠ 5 : elle n’est pas continue à gauche.
:::

::: retenir
Continue en a : limite à gauche = limite à droite = f(a).
:::

> 🏆 Tu sais viser une hauteur sans la toucher et raccorder deux morceaux. Au chapitre suivant, x et f(x) partiront très loin.
