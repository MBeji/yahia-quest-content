# 🔌 Adaptation — ce que la pile et la lampe décident ensemble

> 💡 «Une lampe de 220 V sur 110 V éclaire à peine ; une lampe de 110 V sur 220 V grille. Brancher n'est pas tout : il faut que les deux s'accordent.»

Voici quatre lampes et quatre générateurs : une pile ronde, une pile bouton, une pile de 9 V et une photopile. Toutes les associations sont-elles possibles ? Et toutes donnent-elles un fonctionnement satisfaisant de la lampe ? Ce chapitre apprend à **prévoir**, avant de brancher, l'intensité et la tension d'un circuit formé de générateurs et de récepteurs. Sept notions : le point de fonctionnement, la méthode graphique, la méthode analytique, l'adaptation, la loi de Pouillet, les circuits à réduire et l'adaptation optimale. On suppose acquises les caractéristiques intensité-tension, la loi d'Ohm d'un résistor (U = R·I), celle d'un générateur (U = E − r·I), celle d'un récepteur actif (U = E′ + r′·I) et la puissance électrique.

## 🎯 Le point de fonctionnement d'un circuit

Circuit ouvert, la pile présente la tension E et ne débite rien ; la lampe, elle, a U = 0 et I = 0. On ferme le circuit.
Quelles valeurs de I et de U s'installent ?

::: definition
**Point de fonctionnement d'un circuit** — Un générateur et un récepteur reliés en circuit fermé sont traversés par le même courant I et ont la même tension U à leurs bornes (les fils ne font perdre aucune tension). Ce couple unique (I, U), noté F, est le **point de fonctionnement du circuit**.
:::

::: figure La pile (bornes P et N) et la lampe L partagent le même courant I et la même tension U entre A et B
<svg viewBox="0 0 330 180"><title>Pile et lampe en circuit fermé, ampèremètre en série et voltmètre en dérivation</title><path d="M60 45 H265 V150 H60 V45" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M175 45 V150" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="52" y="91" width="16" height="12" fill="#ffffff"/><path d="M46 91 H74" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M53 103 H67" fill="none" stroke="#0f172a" stroke-width="5"/><circle cx="120" cy="45" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="120" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><circle cx="175" cy="97" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="175" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V</text><circle cx="265" cy="97" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M255.8 87.8 L274.2 106.2 M255.8 106.2 L274.2 87.8" fill="none" stroke="#0f172a" stroke-width="1.6"/><circle cx="175" cy="45" r="3" fill="#0f172a"/><circle cx="175" cy="150" r="3" fill="#0f172a"/><text x="34" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><text x="34" y="113" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><text x="175" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="175" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="292" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">L</text><path d="M214 45 L238 45" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M238 45 L229.0 49.5 L229.0 40.5 Z" fill="#0f6e56"/><text x="228" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text></svg>
:::

Sur la figure, l'ampèremètre en série lit I ; le voltmètre en dérivation lit U, qui est à la fois la tension de la pile et celle de la lampe.

::: exemple Prévoir puis vérifier
On prévoit F pour une pile et une lampe (données de l'exemple du manuel).
1. La prévision donne I = 0,25 A et U = 4,2 V.
2. On ferme le circuit : l'ampèremètre en série affiche I.
3. Le voltmètre entre P et N affiche U.
4. Ces deux lectures, aux incertitudes près, doivent redonner 0,25 A et 4,2 V.
:::

::: piege
**Erreur : croire que le circuit garde les valeurs « à vide » du générateur.** La pile affichait E avant qu'on branche la lampe : c'est tentant de garder ce nombre. Dès que le courant passe, la tension prend la valeur U du point F, plus petite que E pour une pile réelle.
:::

::: verifie À toi : lire les deux appareils
Dans un circuit pile et résistor, l'ampèremètre lit 0,12 A et le voltmètre 3,6 V (valeurs d'illustration). Quel est le point de fonctionnement ?

---

F (0,12 A ; 3,6 V) : l'intensité d'abord, la tension ensuite, les mêmes pour la pile et pour le résistor.
:::

::: retenir
Un générateur et un récepteur en série n'ont qu'un seul point de fonctionnement F (I, U), commun aux deux.
:::

## 📈 La méthode graphique

On connaît la caractéristique de la pile (droite décroissante U = E − r·I) et celle de la lampe (courbe croissante partant de O, de plus en plus raide).
Comment trouver F sans câbler ?

::: definition
**Méthode graphique** — On trace les deux caractéristiques dans un même repère. F appartient à l'une **et** à l'autre : c'est leur **intersection**. On lit ses coordonnées (I, U). Elle convient même à un dipôle qui ne suit pas la loi d'Ohm.
:::

::: figure La droite de la pile (E = 4,5 V ; r = 1,2 Ω, valeurs d'illustration) coupe la courbe de la lampe en F
<svg viewBox="0 0 330 224"><title>Caractéristiques de la pile et de la lampe et leur point d'intersection F</title><path d="M108.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M168.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M228.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M288.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 171.7 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 143.3 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 115.0 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 86.7 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 58.3 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 30.0 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 200 L308 200" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M308 200 L299.0 204.5 L299.0 195.5 Z" fill="#0f172a"/><path d="M48 200 L48 12" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M48 12 L52.5 21.0 L43.5 21.0 Z" fill="#0f172a"/><text x="108.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,10</text><text x="198.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,25</text><text x="288.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,40</text><text x="41" y="147.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="41" y="85.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4,2</text><text x="41" y="34.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="41" y="214" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="302" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I (A)</text><text x="56" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U (V)</text><path d="M48.0 72.5 L54.0 72.8 L60.0 73.2 L66.0 73.5 L72.0 73.9 L78.0 74.2 L84.0 74.5 L90.0 74.9 L96.0 75.2 L102.0 75.6 L108.0 75.9 L114.0 76.2 L120.0 76.6 L126.0 76.9 L132.0 77.3 L138.0 77.6 L144.0 77.9 L150.0 78.3 L156.0 78.6 L162.0 79.0 L168.0 79.3 L174.0 79.6 L180.0 80.0 L186.0 80.3 L192.0 80.7 L198.0 81.0 L204.0 81.3 L210.0 81.7 L216.0 82.0 L222.0 82.4 L228.0 82.7 L234.0 83.0 L240.0 83.4 L246.0 83.7 L252.0 84.1 L258.0 84.4 L264.0 84.7 L270.0 85.1 L276.0 85.4 L282.0 85.8 L288.0 86.1" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M48.0 200.0 L52.5 198.2 L57.0 196.4 L61.5 194.4 L66.0 192.3 L70.5 190.1 L75.0 187.8 L79.5 185.4 L84.0 182.8 L88.5 180.2 L93.0 177.4 L97.5 174.5 L102.0 171.5 L106.5 168.4 L111.0 165.2 L115.5 161.9 L120.0 158.4 L124.5 154.9 L129.0 151.2 L133.5 147.4 L138.0 143.6 L142.5 139.6 L147.0 135.4 L151.5 131.2 L156.0 126.9 L160.5 122.4 L165.0 117.9 L169.5 113.2 L174.0 108.4 L178.5 103.5 L183.0 98.5 L187.5 93.4 L192.0 88.2 L196.5 82.8 L201.0 77.3 L205.5 71.8 L210.0 66.1 L214.5 60.3 L219.0 54.4 L223.5 48.4 L228.0 42.2" fill="none" stroke="#c2410c" stroke-width="2.4"/><path d="M48 81.0 H198.0 V200" fill="none" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/><circle cx="198.0" cy="81.0" r="3.5" fill="#0f172a"/><text x="190.0" y="71.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="258.0" y="74.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pile</text><text x="206.0" y="140.5" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">lampe</text></svg>
:::

La figure le montre : hors de F, les deux dipôles n'ont pas à la fois le même courant et la même tension, donc ils ne peuvent pas fonctionner ensemble.

::: exemple Lire F sur le graphique
1. On repère le croisement des deux tracés, F.
2. On descend verticalement vers l'axe I : I = 0,25 A.
3. On va horizontalement vers l'axe U : U = 4,2 V.
4. Contrôle avec la droite de la pile : 4,5 − 1,2 × 0,25 = 4,2 V. ✓
:::

::: methode
**Tracer les caractéristiques.** Pour une droite de générateur, deux points suffisent : (0 ; E) et un second point. Pour un récepteur formé de **deux dipôles en série**, traversés par le même courant, on additionne leurs tensions à chaque intensité, puis on trace la courbe de l'ensemble.
:::

::: piege
**Erreur : lire un point d'une seule courbe.** Le point (0 ; E) sur la droite de la pile est bien visible et semble donner la réponse. Ce n'est que le circuit ouvert : F est le point commun aux deux tracés.
:::

::: verifie À toi : deux courbes
La droite d'un générateur passe par (0 A ; 9 V) et la courbe d'un récepteur la coupe en (0,40 A ; 7 V) (valeurs d'illustration). Quel est F ?

---

F (0,40 A ; 7 V), l'intersection. La tension 9 V est celle à vide, pas celle du circuit fermé.
:::

::: retenir
Deux caractéristiques dans le même repère : leur intersection donne F.
:::

## 🧮 La méthode analytique : trois générateurs, un résistor

Le récepteur est un conducteur ohmique R : sa caractéristique est la droite U = R·I.
Peut-on alors calculer F sans rien tracer ?

::: propriete
**Trois générateurs face à un résistor R** (U = R·I).
- Générateur de tension idéal (f.é.m. E) : U = E, donc **I = E/R**.
- Générateur de courant (intensité I₀) : I = I₀, donc **U = R·I₀**.
- Générateur réel linéaire (E, r) : R·I = E − r·I, donc **I = E/(r + R)** et **U = R·E/(R + r)**.
:::

::: figure Avec une source idéale, F est à l'intersection de la droite R·I et d'une horizontale (tension) ou d'une verticale (courant)
<svg viewBox="0 0 330 212"><title>Générateur de tension idéal et générateur de courant avec un résistor</title><path d="M28 170 L158 170" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M158 170 L149.0 174.5 L149.0 165.5 Z" fill="#0f172a"/><path d="M28 170 L28 22" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M28 22 L32.5 31.0 L23.5 31.0 Z" fill="#0f172a"/><text x="110.5" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I<tspan font-size="9" dy="3">F</tspan></text><text x="21" y="76.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E</text><text x="21" y="184" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="152" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><text x="36" y="28" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U</text><path d="M28.0 72.5 L30.6 72.5 L33.2 72.5 L35.8 72.5 L38.5 72.5 L41.1 72.5 L43.7 72.5 L46.3 72.5 L48.9 72.5 L51.5 72.5 L54.1 72.5 L56.7 72.5 L59.4 72.5 L62.0 72.5 L64.6 72.5 L67.2 72.5 L69.8 72.5 L72.4 72.5 L75.0 72.5 L77.6 72.5 L80.2 72.5 L82.9 72.5 L85.5 72.5 L88.1 72.5 L90.7 72.5 L93.3 72.5 L95.9 72.5 L98.5 72.5 L101.2 72.5 L103.8 72.5 L106.4 72.5 L109.0 72.5 L111.6 72.5 L114.2 72.5 L116.8 72.5 L119.4 72.5 L122.0 72.5 L124.7 72.5 L127.3 72.5 L129.9 72.5 L132.5 72.5" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M28.0 170.0 L30.6 166.9 L33.2 163.8 L35.8 160.7 L38.5 157.7 L41.1 154.6 L43.7 151.5 L46.3 148.4 L48.9 145.3 L51.5 142.2 L54.1 139.1 L56.7 136.0 L59.4 132.9 L62.0 129.9 L64.6 126.8 L67.2 123.7 L69.8 120.6 L72.4 117.5 L75.0 114.4 L77.6 111.3 L80.2 108.2 L82.9 105.2 L85.5 102.1 L88.1 99.0 L90.7 95.9 L93.3 92.8 L95.9 89.7 L98.5 86.6 L101.2 83.5 L103.8 80.5 L106.4 77.4 L109.0 74.3 L111.6 71.2 L114.2 68.1 L116.8 65.0 L119.4 61.9 L122.0 58.9 L124.7 55.8 L127.3 52.7 L129.9 49.6 L132.5 46.5" fill="none" stroke="#c2410c" stroke-width="2.4"/><circle cx="110.5" cy="72.5" r="3.5" fill="#0f172a"/><path d="M110.5 72.5 V170" fill="none" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/><text x="101.5" y="65.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="136.5" y="42.5" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R·I</text><path d="M194 170 L324 170" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M324 170 L315.0 174.5 L315.0 165.5 Z" fill="#0f172a"/><path d="M194 170 L194 22" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M194 22 L198.5 31.0 L189.5 31.0 Z" fill="#0f172a"/><text x="249.0" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I<tspan font-size="9" dy="3">0</tspan></text><text x="187" y="109.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R·I<tspan font-size="9" dy="3">0</tspan></text><text x="187" y="184" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="318" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><text x="202" y="28" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U</text><path d="M249.0 170 V46.5" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M194.0 170.0 L196.6 166.9 L199.2 163.8 L201.8 160.7 L204.4 157.7 L207.1 154.6 L209.7 151.5 L212.3 148.4 L214.9 145.3 L217.5 142.2 L220.1 139.1 L222.7 136.0 L225.3 132.9 L228.0 129.9 L230.6 126.8 L233.2 123.7 L235.8 120.6 L238.4 117.5 L241.0 114.4 L243.6 111.3 L246.2 108.2 L248.9 105.2 L251.5 102.1 L254.1 99.0 L256.7 95.9 L259.3 92.8 L261.9 89.7 L264.5 86.6 L267.1 83.5 L269.8 80.5 L272.4 77.4 L275.0 74.3 L277.6 71.2 L280.2 68.1 L282.8 65.0 L285.4 61.9 L288.0 58.9 L290.7 55.8 L293.3 52.7 L295.9 49.6 L298.5 46.5" fill="none" stroke="#c2410c" stroke-width="2.4"/><path d="M194 105.0 H249.0" fill="none" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/><circle cx="249.0" cy="105.0" r="3.5" fill="#0f172a"/><text x="259.0" y="113.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="302.5" y="42.5" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R·I</text><text x="80" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">tension imposée</text><text x="250" y="204" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">intensité imposée</text></svg>
:::

La figure montre que la source de tension impose U et que la source de courant impose I ; on calcule l'autre grandeur.

::: exemple La pile et le résistor (valeurs d'illustration)
E = 4,5 V, r = 1,2 Ω, R = 16,8 Ω.
1. Résistance totale : r + R = 1,2 + 16,8 = 18 Ω.
2. I = E/(r + R) = 4,5 / 18 = 0,25 A.
3. U = R·I = 16,8 × 0,25 = 4,2 V.
4. Contrôle : E − r·I = 4,5 − 1,2 × 0,25 = 4,2 V. ✓
:::

::: propriete
**Bilan en F** — Le générateur fournit au circuit la puissance 𝒫_u = U·I ; le récepteur reçoit 𝒫_e = U·I. Donc **𝒫_e = 𝒫_u** : tout ce qui sort de l'un entre dans l'autre.
:::

::: piege
**Erreur : écrire I = E/R pour une pile réelle.** La formule est courte et on l'a déjà apprise. Mais la pile a une résistance interne r qui limite elle aussi le courant : on divise par r + R.
:::

::: verifie À toi : une alimentation idéale
Une alimentation idéale de 6,0 V alimente un résistor de 24 Ω (valeurs d'illustration). Que vaut F ?

---

I = 6,0 / 24 = 0,25 A et U = 6,0 V, donc F (0,25 A ; 6,0 V).
:::

::: retenir
Avec deux dipôles linéaires, deux équations du premier degré donnent I et U.
:::

## 🤝 Des dipôles adaptés

Le calcul ou le tracé donne un point F. Mais une petite lampe ne supporte pas n'importe quel courant.
Le point trouvé est-il acceptable pour chacun ?

::: definition
**Dipôles adaptés** — Deux dipôles associés sont adaptés quand le point de fonctionnement (I, U) appartient au **domaine de fonctionnement normal** du générateur **et** à celui du récepteur.
:::

On compare donc F aux limites de chacun : valeurs nominales d'une lampe (en général, loin en dessous elle éclaire faiblement, bien au-dessus elle grille), puissance maximale d'un résistor, intensité maximale d'un générateur.

::: figure Une lampe 21 W – 2 A sur E = 12 V, r = 8 Ω : F est bien au-dessous du point nominal N (tracé d'après le manuel, valeurs lues)
<svg viewBox="0 0 330 224"><title>Point de fonctionnement F d'une lampe 21 W loin de son point nominal N</title><path d="M108.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M168.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M228.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M288.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 171.7 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 143.3 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 115.0 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 86.7 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 58.3 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 30.0 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 200 L308 200" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M308 200 L299.0 204.5 L299.0 195.5 Z" fill="#0f172a"/><path d="M48 200 L48 12" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M48 12 L52.5 21.0 L43.5 21.0 Z" fill="#0f172a"/><text x="108.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,5</text><text x="168.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,0</text><text x="228.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,5</text><text x="288.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2,0</text><text x="41" y="147.3" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="41" y="90.7" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><text x="41" y="34.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12</text><text x="41" y="214" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="302" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I (A)</text><text x="56" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U (V)</text><path d="M48.0 30.0 L52.5 34.2 L57.0 38.5 L61.5 42.8 L66.0 47.0 L70.5 51.2 L75.0 55.5 L79.5 59.8 L84.0 64.0 L88.5 68.2 L93.0 72.5 L97.5 76.8 L102.0 81.0 L106.5 85.3 L111.0 89.5 L115.5 93.8 L120.0 98.0 L124.5 102.2 L129.0 106.5 L133.5 110.8 L138.0 115.0 L142.5 119.2 L147.0 123.5 L151.5 127.8 L156.0 132.0 L160.5 136.2 L165.0 140.5 L169.5 144.8 L174.0 149.0 L178.5 153.2 L183.0 157.5 L187.5 161.8 L192.0 166.0 L196.5 170.2 L201.0 174.5 L205.5 178.8 L210.0 183.0 L214.5 187.2 L219.0 191.5 L223.5 195.8 L228.0 200.0" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M48.0 200.0 L54.0 199.0 L60.0 198.1 L66.0 197.1 L72.0 196.0 L78.0 195.0 L84.0 193.8 L90.0 192.7 L96.0 191.4 L102.0 190.1 L108.0 188.7 L114.0 187.1 L120.0 185.5 L126.0 183.8 L132.0 181.9 L138.0 179.9 L144.0 177.7 L150.0 175.4 L156.0 172.9 L162.0 170.3 L168.0 167.4 L174.0 164.4 L180.0 161.1 L186.0 157.6 L192.0 153.9 L198.0 150.0 L204.0 145.8 L210.0 141.3 L216.0 136.6 L222.0 131.6 L228.0 126.3 L234.0 120.7 L240.0 114.9 L246.0 108.7 L252.0 102.1 L258.0 95.2 L264.0 88.0 L270.0 80.5 L276.0 72.5 L282.0 64.2 L288.0 55.5" fill="none" stroke="#c2410c" stroke-width="2.4"/><circle cx="184.2" cy="158.7" r="3.5" fill="#0f172a"/><circle cx="288.0" cy="55.5" r="4" fill="#c2410c"/><text x="180.2" y="147.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><text x="274.0" y="51.5" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><text x="90.0" y="55.5" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">12 − 8·I</text><text x="240.0" y="143.3" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">lampe</text></svg>
:::

La figure le montre : la droite du générateur coupe la courbe de la lampe loin de N, vers 1,1 A et environ 3 V. La lampe reçoit environ 3 W au lieu de 21 W : les dipôles ne sont pas adaptés.

::: exemple Un résistor de 470 Ω (valeurs du manuel)
E = 12 V, r = 30 Ω, résistor de 470 Ω, puissance maximale 0,5 W.
1. I = 12 / (30 + 470) = 0,024 A, soit 24 mA.
2. U = 470 × 0,024 = 11,28 V.
3. 𝒫 = U·I = 11,28 × 0,024 ≈ 0,27 W.
4. 0,27 W < 0,5 W : le résistor fonctionne normalement. Aucune limite n'est donnée pour le générateur, on ne conclut rien sur lui.
:::

::: methode
**Résoudre un problème d'adaptation** : trouver F (par le calcul si les deux dipôles sont linéaires, sinon par le graphique), puis comparer F aux deux domaines. Inversement, pour **réaliser** l'adaptation, on impose le point nominal du récepteur et on cherche la résistance qui le donne.
:::

::: piege
**Erreur : conclure « adaptés » dès qu'un des deux dipôles est satisfait.** Vérifier le récepteur suffit souvent à rassurer, mais le générateur peut être incapable de débiter I. Les deux conditions sont exigées.
:::

::: verifie À toi : juger un point F
Une lampe marquée 6 V ; 0,50 A est branchée sur un générateur qui débite au plus 1,0 A. Le graphique donne F (0,49 A ; 5,9 V) (valeurs d'illustration). Les dipôles sont-ils adaptés ?

---

Oui : F est très proche du point nominal de la lampe, et 0,49 A est inférieur à 1,0 A, donc le générateur convient aussi.
:::

::: retenir
Adaptés : F est normal pour le générateur et pour le récepteur.
:::

## 🔗 La loi de Pouillet

Un générateur (E, r), un moteur (E′, r′) et un résistor R sont en série. Le générateur n'a plus un seul récepteur à ses bornes : superposer deux caractéristiques ne suffit plus.
Tous les dipôles étant linéaires, peut-on obtenir I directement ?

::: propriete
**Loi de Pouillet** — Dans un circuit série, l'intensité du courant est égale au quotient de la somme des f.é.m. des générateurs diminuée de la somme des f.c.é.m. des récepteurs actifs, par la somme des résistances de tous les dipôles :
**I = (E₁ + E₂ + … − E′₁ − E′₂ − …) / (r₁ + r₂ + … + r′₁ + r′₂ + … + R₁ + R₂ + …)**
Elle ne vaut que si tous les dipôles sont **linéaires** : une lampe à filament, ou un générateur sorti de la partie droite de sa caractéristique, ne le sont pas. Le courant ne circule que si la somme des f.é.m. est **supérieure** à la somme des f.c.é.m. des récepteurs actifs ; sinon I = 0.
:::

::: figure Un seul courant I traverse le générateur, le résistor R et le moteur M
<svg viewBox="0 0 330 190"><title>Circuit série : générateur, résistor et moteur</title><path d="M55 45 H285 V165 H55 V45" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="47" y="99" width="16" height="12" fill="#ffffff"/><path d="M41 99 H69" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M48 111 H62" fill="none" stroke="#0f172a" stroke-width="5"/><rect x="125" y="34" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="285" cy="105" r="17" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="285" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><circle cx="95" cy="45" r="3" fill="#0f172a"/><circle cx="230" cy="45" r="3" fill="#0f172a"/><circle cx="95" cy="165" r="3" fill="#0f172a"/><text x="32" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><text x="32" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">N</text><text x="90" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E, r</text><text x="155" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R</text><text x="314" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E′</text><text x="314" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">r′</text><text x="95" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="230" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="95" y="183" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><path d="M200 45 L222 45" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M222 45 L213.0 49.5 L213.0 40.5 Z" fill="#0f6e56"/><text x="206" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text></svg>
:::

Sur la figure, la loi des mailles s'écrit U_PN = U_AC = U_AB + U_BC, avec U_AB la tension du résistor et U_BC celle du moteur.

::: exemple Le moteur et le résistor (exercice du manuel)
E = 12 V, r = 5 Ω, E′ = 6 V, r′ = 2 Ω, R = 3 Ω.
1. Lois d'Ohm : générateur E − r·I ; moteur E′ + r′·I ; résistor R·I.
2. Maille : E − r·I = E′ + r′·I + R·I, donc I = (E − E′)/(r + r′ + R).
3. I = (12 − 6) / (5 + 2 + 3) = 6 / 10 = 0,6 A.
4. Contrôle : U_PN = 12 − 5 × 0,6 = 9 V, et moteur 7,2 V + résistor 1,8 V = 9 V. ✓
:::

::: methode
**Moteur bloqué** : il ne tourne plus, E′ = 0, mais r′ reste dans la somme des résistances. **Générateurs en opposition** : ceux dont la f.é.m. totale est la plus grande imposent le sens du courant ; les autres, traversés de (+) vers (−), se comptent avec les f.c.é.m.
:::

::: piege
**Erreur : ajouter les f.c.é.m. aux f.é.m., ou retrancher r′ au dénominateur.** Le signe « moins » des f.c.é.m. se propage facilement. Les f.c.é.m. se retranchent au numérateur ; toutes les résistances s'**ajoutent** au dénominateur.
:::

::: verifie À toi : une pile, un résistor, un moteur
Pile (6,0 V ; 1,0 Ω), résistor 5,0 Ω, moteur (E′ = 3,0 V ; r′ = 2,0 Ω) (valeurs d'illustration). Que vaut I ?

---

I = (6,0 − 3,0) / (1,0 + 5,0 + 2,0) = 3,0 / 8,0 ≈ 0,38 A.
:::

::: retenir
I = (ΣE − ΣE′) / ΣR, pour des dipôles linéaires en série, avec ΣE > ΣE′.
:::

## 🧩 Réduire le circuit, puis appliquer Pouillet

La loi de Pouillet vise un circuit série. Or on rencontre des résistors en parallèle, ou deux piles identiques côte à côte.
Comment s'y ramener ?

::: methode
**Réduire d'abord** : remplacer chaque groupe par son dipôle équivalent.
- Résistors en parallèle : 1/R_éq = 1/R₂ + 1/R₃ (on note R₂ // R₃) ; en série, ils s'ajoutent.
- Générateurs identiques (E, r) en parallèle : f.é.m. E, résistance r/2 pour deux. En série : les E et les r s'ajoutent. Deux générateurs en opposition : E = |E₁ − E₂|, r = r₁ + r₂.
Ensuite on applique Pouillet, puis on **revient** au circuit initial pour les tensions et les courants de chaque branche.
:::

::: figure R₂ et R₃ sont entre les mêmes points C et D : on les remplace par une résistance équivalente, en série avec R₁
<svg viewBox="0 0 260 160"><title>Un générateur alimente R1 en série avec R2 et R3 en parallèle</title><path d="M40 40 H170 V60" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M170 120 V140 H40 V40" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M130 60 H210 V120 H130 V60" fill="none" stroke="#0f172a" stroke-width="1.8"/><rect x="32" y="84" width="16" height="12" fill="#ffffff"/><path d="M26 84 H54" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M33 96 H47" fill="none" stroke="#0f172a" stroke-width="5"/><rect x="75" y="30" width="44" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="97" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">1</tspan></text><rect x="119" y="70" width="22" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="199" y="70" width="22" height="40" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="170" cy="60" r="3" fill="#0f172a"/><circle cx="170" cy="120" r="3" fill="#0f172a"/><text x="106" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">2</tspan></text><text x="236" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R<tspan font-size="9" dy="3">3</tspan></text><text x="184" y="54" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="184" y="136" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><path d="M128 40 L156 40" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M156 40 L147.0 44.5 L147.0 35.5 Z" fill="#0f6e56"/><text x="146" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">I</text><text x="20" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E, r</text></svg>
:::

La figure montre qu'après réduction il ne reste qu'une seule maille : le courant I est celui du générateur et de R₁.

::: exemple Trois résistors (valeurs d'illustration)
E = 12 V, r = 2 Ω, R₁ = 10 Ω, R₂ = 20 Ω, R₃ = 30 Ω.
1. R_éq = 20 × 30 / 50 = 12 Ω.
2. I = 12 / (2 + 10 + 12) = 12 / 24 = 0,50 A.
3. Tension entre C et D : 12 × 0,50 = 6,0 V.
4. Branches : I₂ = 6,0 / 20 = 0,30 A et I₃ = 6,0 / 30 = 0,20 A ; la somme redonne 0,50 A. ✓
:::

::: piege
**Erreur : répartir I à parts égales entre deux branches.** Deux branches, donc « la moitié chacune » paraît naturel. Elles ont la même **tension** ; le courant est plus grand dans la plus petite résistance.
:::

::: propriete
**Limite** : la méthode vaut pour des générateurs groupés en un seul équivalent et une seule maille après réduction.
:::

::: verifie À toi : deux piles côte à côte
Deux piles identiques (4,5 V ; 1,2 Ω) en parallèle alimentent un résistor de 5,4 Ω (valeurs d'illustration). Que vaut I ?

---

Générateur équivalent : E = 4,5 V et r = 0,60 Ω. I = 4,5 / (0,60 + 5,4) = 4,5 / 6,0 = 0,75 A.
:::

::: retenir
Réduire à une maille, appliquer Pouillet, puis redescendre dans les branches.
:::

## ⚡ L'adaptation optimale : la puissance maximale

On branche un rhéostat sur un générateur (E, r) et on diminue R à partir d'une grande valeur, sans aller jusqu'au court-circuit. Le wattmètre monte, passe par un maximum, puis redescend.
Pour quelle résistance le transfert d'énergie est-il le plus rapide ?

::: propriete
**Adaptation optimale** — La puissance reçue par R est maximale quand la résistance du récepteur est égale à la résistance interne du générateur : **R = r**. Alors **𝒫_max = E²/(4r)**.
:::

::: figure La puissance reçue passe par un maximum pour R = r ; deux valeurs de R, de part et d'autre, donnent la même puissance (E = 4,5 V, r = 1,5 Ω, valeurs d'illustration)
<svg viewBox="0 0 330 224"><title>Puissance reçue par le résistor en fonction de sa résistance : maximum pour R = r</title><path d="M88.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M128.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M168.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M208.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M248.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M288.0 200 V30.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 157.5 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 115.0 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 72.5 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 30.0 H288.0" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M48 200 L308 200" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M308 200 L299.0 204.5 L299.0 195.5 Z" fill="#0f172a"/><path d="M48 200 L48 12" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M48 12 L52.5 21.0 L43.5 21.0 Z" fill="#0f172a"/><text x="88.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1,5</text><text x="128.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="168.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4,5</text><text x="208.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="248.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7,5</text><text x="288.0" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">9</text><text x="41" y="161.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="41" y="119.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="41" y="76.5" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="41" y="34.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="41" y="214" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><text x="302" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R (Ω)</text><text x="56" y="18" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">𝒫 (W)</text><path d="M48.0 200.0 L50.7 166.4 L53.3 140.4 L56.0 120.3 L58.7 104.6 L61.3 92.4 L64.0 82.9 L66.7 75.5 L69.3 69.8 L72.0 65.5 L74.7 62.3 L77.3 60.0 L80.0 58.3 L82.7 57.3 L85.3 56.7 L88.0 56.6 L90.7 56.7 L93.3 57.1 L96.0 57.7 L98.7 58.5 L101.3 59.5 L104.0 60.5 L106.7 61.7 L109.3 62.9 L112.0 64.2 L114.7 65.5 L117.3 66.9 L120.0 68.3 L122.7 69.7 L125.3 71.1 L128.0 72.5 L130.7 73.9 L133.3 75.3 L136.0 76.7 L138.7 78.1 L141.3 79.5 L144.0 80.9 L146.7 82.2 L149.3 83.6 L152.0 84.9 L154.7 86.2 L157.3 87.5 L160.0 88.7 L162.7 90.0 L165.3 91.2 L168.0 92.4 L170.7 93.6 L173.3 94.8 L176.0 95.9 L178.7 97.0 L181.3 98.2 L184.0 99.2 L186.7 100.3 L189.3 101.4 L192.0 102.4 L194.7 103.4 L197.3 104.4 L200.0 105.4 L202.7 106.3 L205.3 107.3 L208.0 108.2 L210.7 109.1 L213.3 110.0 L216.0 110.9 L218.7 111.7 L221.3 112.6 L224.0 113.4 L226.7 114.2 L229.3 115.0 L232.0 115.8 L234.7 116.6 L237.3 117.4 L240.0 118.1 L242.7 118.9 L245.3 119.6 L248.0 120.3 L250.7 121.0 L253.3 121.7 L256.0 122.4 L258.7 123.1 L261.3 123.7 L264.0 124.4 L266.7 125.0 L269.3 125.6 L272.0 126.2 L274.7 126.8 L277.3 127.4 L280.0 128.0 L282.7 128.6 L285.3 129.2 L288.0 129.7" fill="none" stroke="#0f6e56" stroke-width="2.4"/><path d="M48 56.6 H88.0 V200" fill="none" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/><circle cx="88.0" cy="56.6" r="3.5" fill="#0f172a"/><circle cx="61.3" cy="92.4" r="3.5" fill="#c2410c"/><circle cx="168.0" cy="92.4" r="3.5" fill="#c2410c"/><text x="117.3" y="47.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R = r</text></svg>
:::

Pour le démontrer : 𝒫 = R·I² = R·E²/(R + r)² = E² / (R + r²/R + 2r). 𝒫 est la plus grande quand R + r²/R est la plus petite. Or le produit R × (r²/R) = r² est constant : la somme de deux termes de produit constant est minimale quand ils sont égaux, donc R = r²/R, soit **R = r**.

Attention : optimale veut dire « puissance reçue maximale », pas « rendement maximal ». Ici le rendement du générateur vaut ρ = U/E = R/(R + r) = 0,5 : autant d'énergie est perdue dans le générateur que transmise. Quand R augmente, ρ augmente.

::: exemple Trois valeurs autour du maximum (valeurs d'illustration)
E = 4,5 V, r = 1,5 Ω.
1. R = 1,5 Ω : I = 4,5 / 3,0 = 1,5 A, 𝒫 = 1,5 × 1,5² ≈ 3,4 W.
2. R = 0,50 Ω : I = 4,5 / 2,0 = 2,25 A, 𝒫 ≈ 2,5 W.
3. R = 4,5 Ω : I = 4,5 / 6,0 = 0,75 A, 𝒫 ≈ 2,5 W.
4. Le maximum est bien pour R = r.
:::

::: methode
**Résistance fixe en série** : si un résistor R₀ est déjà entre le générateur et le récepteur étudié R, on le compte avec le générateur : à eux deux, ils se comportent comme un générateur (E ; r + R₀), car I = E/(r + R₀ + R). La résistance interne « vue » par R est donc r + R₀, et le maximum s'obtient pour R = r + R₀.
:::

::: piege
**Erreur : croire que la plus petite résistance reçoit le plus de puissance.** Elle laisse passer le plus grand courant, et c'est tentant. Mais quand R est très petite, la tension aux bornes de R devient très faible : la puissance U·I chute.
:::

::: verifie À toi : le maximum d'un autre générateur
Un générateur (6,0 V ; 1,0 Ω) alimente un rhéostat (valeurs d'illustration). Quelle valeur de R donne la puissance maximale, et que vaut ce maximum ?

---

R = r = 1,0 Ω et 𝒫_max = 6,0² / (4 × 1,0) = 9,0 W.
:::

::: retenir
Puissance maximale pour R = r, avec 𝒫_max = E²/(4r) et ρ = 0,5.
:::

> 🏆 Tu sais maintenant prévoir F, juger une adaptation et calculer I avec la loi de Pouillet. Prochaine étape : les tensions variables.
