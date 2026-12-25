# ⚡ La conductibilité électrique — le passage plus ou moins facile du courant

> 💡 «Deux fils qui se ressemblent peuvent laisser passer le courant très différemment : leur matière, leur taille et leur température comptent.»

Bobines de cuivre, résistances d'un sèche-cheveux, carte électronique : pour chaque usage, on choisit un métal ou un alliage. Huit notions éclairent ce choix : conducteurs et isolants, conductibilité, résistance, rhéostat, mesure à l'ohmmètre, dimensions d'un fil, résistivité et influence de la température. On suppose acquis le circuit en série, l'intensité I et le sens conventionnel du courant.

## 🔌 Conducteurs et isolants

Un générateur alimente une lampe et un ampèremètre ; entre deux pinces A et B on place un échantillon : une clé en métal, puis un morceau de plastique.
Qu'est-ce qui décide que la lampe s'allume ?

::: figure Le montage d'essai : l'échantillon entre A et B fait partie de la boucle en série
<svg viewBox="0 0 320 240"><title>Générateur, lampe, ampèremètre et échantillon entre les points A et B, en série</title>
<path d="M46 100 V50 H140" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M176 50 H270 V95" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M270 125 V190 H215" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M125 190 H46 V140" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M28 112 H64" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M37 128 H55" stroke="#0f172a" stroke-width="4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M46 100 V112" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M46 128 V140" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="158" cy="50" r="18" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><path d="M145 37 L171 63 M171 37 L145 63" stroke="#0f172a" stroke-width="1.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="270" cy="110" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="125" cy="190" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><circle cx="215" cy="190" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><rect x="132" y="180" width="76" height="20" rx="3" fill="#d1fae5" stroke="#0f6e56" stroke-width="2" stroke-dasharray="5 3"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="80" y="124">G</text>
<text x="64" y="106">+</text>
<text x="158" y="24">lampe</text>
<text x="270" y="115">mA</text>
<text x="125" y="215">A</text>
<text x="215" y="215">B</text>
<text x="170" y="232" fill="#0f6e56">échantillon à tester</text>
</g>
</svg>
:::

::: definition
**Conducteur** : matière qui laisse passer le courant électrique (métaux, graphite, solution de sel de cuisine).
**Isolant électrique** : matière avec laquelle il ne se passe apparemment rien (verre, bois sec, matières plastiques).
:::

Sur la figure, tout le courant doit traverser l'échantillon : c'est lui qui laisse la boucle ouverte ou fermée.

::: exemple Un isolant est-il un barrage total ?
On remplace l'ampèremètre par un microampèremètre, on place une baguette de verre propre et sèche entre A et B et on utilise un générateur de quelques milliers de volts.

1. On choisit un appareil très sensible, car un courant très faible ne se voit pas sur un ampèremètre ordinaire.
2. On élève la tension, ce qui rend le courant détectable.
3. L'aiguille dévie : une petite intensité circule.
4. Donc le verre conduit, mais **très faiblement**.

:::

::: piege
**Erreur : « un isolant ne laisse passer aucun courant ».** La lampe reste éteinte et l'ampèremètre semble au zéro, ce qui trompe. Avec un microampèremètre et une forte tension, on voit pourtant un courant : un isolant conduit très faiblement.
:::

::: propriete
**Les isolants conduisent très faiblement le courant électrique.** Le bois mouillé, lui, ne se comporte pas comme le bois sec : l'état de l'échantillon compte.
:::

::: verifie
Dans le montage d'essai avec l'ampèremètre ordinaire, on place un fil de nylon : la lampe reste éteinte. Peut-on affirmer que le nylon n'a laissé passer aucun courant ?

---

Non. L'ampèremètre ordinaire n'est pas assez sensible : le fil de nylon est un isolant, il conduit très faiblement, et un microampèremètre avec une forte tension permettrait de le voir.
:::

::: retenir
Un isolant n'est pas un conducteur nul : il conduit très faiblement.
:::

## 📏 La conductibilité

Avec des échantillons de mêmes formes et dimensions, on remplace le fer par le cuivre, puis par l'eau salée : l'intensité change à chaque fois.
Comment nommer cette différence entre matières ?

::: definition
**La conductibilité** est la propriété physique qui caractérise la facilité avec laquelle la matière se laisse traverser par le courant électrique.
:::

| Conductibilité | Matière | Cas idéal |
| -------------- | ------- | --------- |
| élevée | bon conducteur | conducteur parfait : infinie |
| faible | mauvais conducteur | isolant parfait : nulle |

Dans le tableau, plus la conductibilité est grande, plus le courant passe facilement.

::: exemple Comparer deux matières sans se tromper
On veut savoir laquelle de deux tiges métalliques, T₁ et T₂, conduit le mieux (valeurs d'illustration).

1. On donne aux deux tiges la même forme et les mêmes dimensions, pour que seule la matière change.
2. On garde le même générateur, pour comparer dans les mêmes conditions.
3. On lit I = 0,80 A avec T₁ et I = 0,50 A avec T₂.
4. L'intensité est plus grande avec T₁ : la matière de T₁ a la plus grande conductibilité.

:::

::: piege
**Erreur : « tous les métaux conduisent pareil, puisqu'ils conduisent tous ».** Les métaux et leurs alliages sont bien des conducteurs, mais leurs conductibilités diffèrent : l'argent et le cuivre font mieux que le fer.
:::

::: propriete
**Tous les métaux et leurs alliages sont de bons conducteurs**, mais ils n'ont pas tous la même conductibilité.
:::

::: verifie
Deux tiges de mêmes dimensions donnent, sous le même générateur, l'une 0,30 A et l'autre 0,60 A (valeurs d'illustration). Laquelle a la plus grande conductibilité ?

---

Celle qui donne 0,60 A : à conditions égales, le courant y passe plus facilement, donc sa matière a la plus grande conductibilité.
:::

::: retenir
La conductibilité mesure la facilité de passage du courant : elle dépend de la matière.
:::

## 🧱 La résistance électrique

On coupe le fil chauffant d'un réchaud en morceaux de tailles différentes, placés tour à tour entre A et B : l'éclat de la lampe change.
Qu'est-ce qui, dans chaque morceau, freine le courant ?

::: definition
**Résistance R** d'un corps conducteur : grandeur physique qui caractérise le freinage des porteurs de charges assurant le passage du courant dans ce conducteur.
:::

L'idée rappelle l'eau qui circule : sans obstacle, une pompe fait passer 10 L/s ; avec du gravier dans la conduite, le même montage ne fait plus passer que 2 L/s.

::: figure Dans un métal, les électrons libres avancent en heurtant les atomes fixes du réseau
<svg viewBox="0 0 340 235"><title>Électrons libres qui avancent entre les atomes fixes d'un métal, et sens conventionnel du courant opposé</title>
<rect x="20" y="40" width="300" height="130" rx="8" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="65" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="105" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="145" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="110" cy="65" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="110" cy="105" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="110" cy="145" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="170" cy="65" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="170" cy="105" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="170" cy="145" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="230" cy="65" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="230" cy="105" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="230" cy="145" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="290" cy="65" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="290" cy="105" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><circle cx="290" cy="145" r="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><path d="M50 91 L60 78 L68 89 L77 81" stroke="#0f6e56" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="80" cy="81" r="5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/><path d="M170 91 L180 78 L188 89 L197 81" stroke="#0f6e56" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="200" cy="81" r="5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/><path d="M110 131 L120 118 L128 129 L137 121" stroke="#0f6e56" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="140" cy="121" r="5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/><path d="M230 131 L240 118 L248 129 L257 121" stroke="#0f6e56" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="260" cy="121" r="5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/><path d="M110 22 L230 22" stroke="#0f6e56" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M230 22 L222.0 26.4 L222.0 17.6 Z" fill="#0f6e56"/><path d="M230 192 L110 192" stroke="#b91c1c" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M110 192 L118.0 187.6 L118.0 196.4 Z" fill="#b91c1c"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="170" y="14" fill="#0f6e56">mouvement des électrons</text>
<text x="170" y="212" fill="#b91c1c">sens conventionnel de I</text>
<text x="170" y="230">gros disques : atomes fixes ; points verts : électrons</text>
</g>
</svg>
:::

Sur la figure, chaque choc sur un atome freine les électrons : c'est le freinage que mesure R. En l'absence de courant (I = 0), l'agitation des électrons est désordonnée, sans mouvement d'ensemble.

::: exemple Expliquer l'échauffement d'un fil
On fait passer un courant dans le fil d'un fer à repasser.

1. Dans un métal, les porteurs de charges sont les **électrons libres**.
2. Leur mouvement d'ensemble est gêné par des chocs avec les atomes du réseau cristallin.
3. Ils ralentissent : l'intensité I diminue.
4. Les chocs dégagent de la chaleur : c'est l'**effet Joule**, comme un freinage par frottement.

:::

::: piege
**Erreur : « dans l'eau salée, ce sont aussi des électrons libres qui circulent ».** Le mot « courant » fait penser aux électrons. Dans une solution électrolytique, les porteurs de charges sont des **ions**, gênés par le reste des particules.
:::

::: propriete
**Porteurs de charges** : électrons libres dans les métaux, ions dans les solutions électrolytiques. Les deux sont freinés : solution et métal ont chacun une résistance.
:::

::: verifie
En l'absence de courant, les électrons libres d'un fil de cuivre sont-ils immobiles ?

---

Non : ils s'agitent de façon désordonnée, sans mouvement d'ensemble, donc I = 0.
:::

::: retenir
La résistance R caractérise le freinage des porteurs de charges : électrons ou ions.
:::

## 🎚️ Le rhéostat

Une lampe brille trop fort. On voudrait baisser l'intensité sans changer le générateur.
Comment ajouter une résistance que l'on règle à la main ?

::: definition
**Rhéostat** (noté Rh) : conducteur résistant à curseur mobile C, placé en série, qui insère dans le circuit la longueur de fil voulue. On l'appelle aussi potentiomètre.
:::

::: figure Symbole du rhéostat de bornes A et B, branché ici entre A et le curseur C
<svg viewBox="0 0 340 175"><title>Symbole du rhéostat Rh : seule la partie de fil comprise entre A et le curseur C est parcourue par le courant</title>
<path d="M60 100 H280" stroke="#94a3b8" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/><rect x="80" y="85" width="180" height="30" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><rect x="80" y="85" width="72" height="30" fill="#d1fae5" stroke="#0f6e56" stroke-width="2"/><path d="M40 100 H80" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M260 100 H300" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M152 45 L152 84" stroke="#0f172a" stroke-width="2.2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M152 84 L147.6 76.0 L156.4 76.0 Z" fill="#0f172a"/><path d="M152 45 H40" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="40" cy="100" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><circle cx="300" cy="100" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="45" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="32" y="124">A</text>
<text x="304" y="124">B</text>
<text x="166" y="72">C</text>
<text x="116" y="105" fill="#0f6e56">AC</text>
<text x="210" y="105" fill="#94a3b8">CB</text>
<text x="170" y="145" fill="#0f6e56">partie parcourue : A → C</text>
<text x="170" y="165">Rh</text>
</g>
</svg>
:::

Sur la figure, la partie colorée de A à C est celle que le courant parcourt : la partie restante ne fait pas partie du circuit.

::: exemple Lire le réglage
Le fil est branché entre A et C. On rapproche le curseur C de A.

1. La longueur de fil parcourue, de A à C, diminue.
2. Un morceau plus court oppose moins de résistance (comme les morceaux du réchaud).
3. Le freinage est plus faible : l'intensité augmente.
4. La lampe en série brille davantage.

:::

::: piege
**Erreur : « pour augmenter l'intensité, on augmente la résistance du rhéostat ».** Le mot « augmenter » se copie d'un côté à l'autre. En réalité, pour augmenter I il faut **diminuer** la résistance insérée.
:::

::: methode
**Régler un circuit** : repère les bornes branchées, puis le sens de déplacement du curseur. Fil inséré plus long, R plus grande, I plus faible ; fil plus court, I plus forte.
:::

::: verifie
Sur le même symbole, on éloigne le curseur de A. Que devient l'intensité du courant ?

---

La longueur insérée, de A à C, augmente, donc la résistance augmente et l'intensité diminue.
:::

::: retenir
Un rhéostat en série règle l'intensité en faisant varier la longueur de fil insérée.
:::

## 🧪 Mesurer une résistance à l'ohmmètre

Tu as devant toi un résistor et un multimètre.
Comment obtenir sa résistance sans rien calculer ?

::: definition
**Ohmmètre** : appareil qui mesure directement la résistance d'un conducteur ; c'est souvent une fonction du multimètre (position OHM ou Ω). La résistance s'exprime en **ohm (Ω)**, unité du Système International.
:::

::: figure La mesure se fait hors circuit : le résistor est isolé, l'ohmmètre branché à ses bornes
<svg viewBox="0 0 340 205"><title>Résistor isolé du reste du circuit, ohmmètre branché à ses bornes</title>
<path d="M90 70 H130" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M210 70 H250" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><rect x="130" y="55" width="80" height="30" fill="#d1fae5" stroke="#0f172a" stroke-width="1.8"/><path d="M90 70 V150 H148" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M192 150 H250 V70" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="170" cy="150" r="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><circle cx="90" cy="70" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><circle cx="250" cy="70" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><path d="M40 70 H68" stroke="#94a3b8" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 5"/><path d="M272 70 H300" stroke="#94a3b8" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 5"/><path d="M70 60 L80 80 M270 60 L260 80" stroke="#b91c1c" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="170" y="44">résistor</text>
<text x="170" y="157">Ω</text>
<text x="68" y="34" fill="#b91c1c">coupé</text>
<text x="272" y="34" fill="#b91c1c">coupé</text>
<text x="170" y="192">ohmmètre</text>
</g>
</svg>
:::

Sur la figure, les deux liaisons vers le reste du circuit sont coupées : seul l'ohmmètre est relié au résistor.

::: exemple Lire l'ohmmètre et changer d'unité
L'appareil affiche 2,7 kΩ (valeur d'illustration). On veut la résistance en ohms puis en mégohms.

1. 1 kΩ = 10³ Ω : R = 2,7 × 1000 = 2 700 Ω.
2. 1 MΩ = 10⁶ Ω : R = 2 700 / 10⁶ = 0,0027 MΩ.
3. Vérification : en une unité plus grande (MΩ), le nombre est plus petit ✓.

:::

::: piege
**Erreur : mesurer la résistance avec le courant qui passe.** On est tenté de brancher l'ohmmètre sur un circuit qui fonctionne. **On ne mesure jamais la résistance d'un conducteur parcouru par un courant** : la mesure se fait hors circuit.
:::

::: methode
1. Coupe l'alimentation et isole le conducteur.
2. Règle le multimètre sur Ω.
3. Branche-le aux bornes et lis, avec l'unité (Ω, kΩ ou MΩ) donnée par le calibre.

:::

::: verifie
Un ohmmètre affiche 0,047 MΩ (valeur d'illustration). Exprime cette résistance en kΩ.

---

1 MΩ = 1000 kΩ, donc 0,047 MΩ = 47 kΩ : en passant à une unité plus petite, le nombre grandit.
:::

::: retenir
La résistance se mesure à l'ohmmètre, hors circuit, en Ω (1 kΩ = 10³ Ω, 1 MΩ = 10⁶ Ω).
:::

## 📐 La résistance dépend des dimensions

Avec le réchaud, plus le morceau de fil est long, plus la résistance est grande. Et si le fil est plus épais ?
Comment R varie-t-elle avec la longueur ℓ et la section S ?

::: figure Même métal : longueur doublée, R doublée ; section doublée, R divisée par 2
<svg viewBox="0 0 340 215"><title>Trois fils du même métal : référence, longueur double, section double</title>
<rect x="95" y="40" width="100" height="10" rx="5.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.6"/><rect x="95" y="100" width="200" height="10" rx="5.0" fill="#d1fae5" stroke="#0f172a" stroke-width="1.6"/><rect x="95" y="161" width="100" height="14" rx="7" fill="#d1fae5" stroke="#0f172a" stroke-width="1.6"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="14" y="50" text-anchor="start">fil 1</text>
<text x="14" y="110" text-anchor="start">fil 2</text>
<text x="14" y="173" text-anchor="start">fil 3</text>
<text x="145" y="30">ℓ , S</text>
<text x="270" y="49" fill="#0f6e56">R</text>
<text x="195" y="90">2ℓ , S</text>
<text x="315" y="110" fill="#0f6e56">2R</text>
<text x="145" y="148">ℓ , 2S</text>
<text x="270" y="173" fill="#0f6e56">R/2</text>
</g>
</svg>
:::

Sur la figure, le fil 2 est deux fois plus long que le fil 1 ; le fil 3 a une section deux fois plus grande (son diamètre n'est multiplié que par 1,4 environ) : la résistance suit ℓ/S.

::: exemple Des fils de nichrome de même section
Un fil de nichrome de longueur 0,75 m a une résistance de 0,83 Ω. On cherche celles de fils de même section, de 0,25 m et 1,25 m.

1. Même section et même métal : R est proportionnelle à ℓ.
2. Pour 0,25 m, la longueur est 3 fois plus petite : R = 0,83 / 3 ≈ 0,28 Ω.
3. Pour 1,25 m : R = 0,83 × 1,25 / 0,75 ≈ 1,38 Ω.
4. Vérification : le fil le plus long a la plus grande résistance ✓.

:::

::: piege
**Erreur : « si le diamètre double, la section double ».** Le diamètre se voit, la section non. L'aire d'un disque est π·d²/4 : quand d double, S est multipliée par **4**, donc R est divisée par 4.
:::

::: propriete
À une température donnée et pour une même matière, **la résistance d'un fil est proportionnelle à ℓ/S** : ℓ sa longueur, S sa section.
:::

::: methode
Pour comparer deux fils de même matière, écris le rapport des résistances :

$$R₂ / R₁ = (ℓ₂ / ℓ₁) × (S₁ / S₂)$$

Le rapport des sections est celui des diamètres **au carré**. Cas limite : mêmes ℓ et mêmes S, même R.

:::

::: verifie
Deux fils de même métal ont la même longueur ; le second a un diamètre trois fois plus grand. Que vaut R₂ / R₁ ?

---

La section est multipliée par 3² = 9. R étant proportionnelle à 1/S à longueur égale, R₂ / R₁ = 1/9.
:::

::: retenir
R est proportionnelle à ℓ/S : un fil long et fin résiste plus qu'un fil court et épais.
:::

## 🔬 La résistivité

Quatre fils de mêmes dimensions (cuivre, nichrome, maillechort, ferronickel) donnent quatre résistances différentes.
Quelle grandeur ne dépend que de la matière ?

::: definition
**Résistivité ρ** d'un matériau conducteur homogène : grandeur qui caractérise la résistance d'un cube unitaire de ce matériau. Sa valeur numérique, en SI, est la résistance entre deux faces opposées d'un cube d'arête 1 m. Elle s'exprime en **Ω·m**.
:::

::: figure La résistivité se lit sur un cube de 1 m d'arête : ohmmètre entre deux faces opposées, dessus et dessous
<svg viewBox="0 0 340 265"><title>Cube d'arête 1 m et ohmmètre branché entre la face du dessus et la face du dessous</title>
<path d="M110 90 H210 V190 H110 Z" fill="#d1fae5" stroke="#0f172a" stroke-width="2"/><path d="M110 90 L155 55 H255 L210 90 Z" fill="#a7f3d0" stroke="#0f172a" stroke-width="2"/><path d="M210 90 L255 55 V155 L210 190 Z" fill="#ecfdf5" stroke="#0f172a" stroke-width="2"/><path d="M110 190 L155 155 H255 M155 155 V55" stroke="#94a3b8" stroke-width="1.5" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><path d="M183 72 V30 H50 V230 H88" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M132 230 H183 V190" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M183 190 V173" stroke="#0f172a" stroke-width="2" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 4"/><circle cx="183" cy="72" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><circle cx="183" cy="173" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.8"/><circle cx="110" cy="230" r="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="92" y="145" fill="#0f6e56">1 m</text>
<text x="110" y="237">Ω</text>
<text x="235" y="30">face du dessus</text>
<text x="262" y="215">face du dessous</text>
<text x="262" y="232">(cachée)</text>
</g>
</svg>
:::

Sur la figure, la longueur (1 m) et la section (1 m²) sont fixées : seule la matière peut alors changer la lecture.

Avec la relation R ∝ ℓ/S, la constante de proportionnalité est ρ :

::: propriete
$$R = ρ × ℓ / S$$
R en Ω, ρ en Ω·m, ℓ en m, S en m² (1 mm² = 10⁻⁶ m²).
:::

| Matière (à 20 °C) | ρ en 10⁻⁸ Ω·m |
| ----------------- | -------------- |
| argent | 1,63 |
| cuivre | 1,72 |
| or | 2,20 |
| aluminium | 2,83 |
| tungstène | 5,51 |
| nickel | 7,98 |
| fer | 10,06 |
| maillechort | 30 |
| ferronickel | 81,5 |
| nichrome | 110 |

Plus ρ est grande, plus la matière est résistante, donc moins bonne conductrice. Ordres de grandeur : métaux, 10⁻⁸ à 10⁻⁶ Ω·m ; semiconducteurs (silicium, germanium), 0,1 à 10⁵ Ω·m ; bons isolants (matières plastiques, huiles…), 10¹⁰ à 10¹⁶ Ω·m.

::: exemple Un fil de cuivre
Un fil de cuivre a une longueur ℓ = 100 m et un diamètre d = 0,2 mm (ρ = 1,72 × 10⁻⁸ Ω·m).

1. Rayon : 0,1 mm = 1 × 10⁻⁴ m ; section S = π × (10⁻⁴)² ≈ 3,14 × 10⁻⁸ m².
2. R = ρ × ℓ / S = 1,72 × 10⁻⁸ × 100 / (3,14 × 10⁻⁸).
3. R ≈ 55 Ω : un fil très fin et très long résiste beaucoup ✓.

:::

::: exemple Retrouver la résistivité
Un fil de maillechort de 10 m et de 0,5 mm de diamètre a une résistance de 15,2 Ω.

1. S = π × (0,25 × 10⁻³)² ≈ 1,96 × 10⁻⁷ m².
2. ρ = R × S / ℓ = 15,2 × 1,96 × 10⁻⁷ / 10.
3. ρ ≈ 2,98 × 10⁻⁷ Ω·m, soit 29,8 × 10⁻⁸ Ω·m : proche des 30 du tableau ✓.

:::

::: piege
**Erreur : « une grande résistivité désigne un bon conducteur ».** Un grand nombre évoque la qualité. C'est l'inverse : **plus ρ est grande, plus la conductibilité est faible**. L'argent, à la plus petite ρ du tableau, est le meilleur conducteur.
:::

::: methode
La résistance d'un objet dépend de sa forme ; la résistivité ρ, elle, ne dépend que du matériau (à une température donnée). Convertis toujours S en m² avant d'utiliser R = ρ × ℓ / S.

:::

::: verifie
Un fil A et un fil B ont les mêmes dimensions ; ρ de A vaut 2,83 × 10⁻⁸ Ω·m, celui de B vaut 1,72 × 10⁻⁸ Ω·m. Lequel résiste le plus, et quel métal semble être B ?

---

Le fil A : à dimensions égales, R est proportionnelle à ρ, et 2,83 > 1,72. B a la résistivité du cuivre, A celle de l'aluminium.
:::

::: retenir
ρ (Ω·m) caractérise le matériau : R = ρ × ℓ / S ; une petite ρ désigne un bon conducteur.
:::

## 🌡️ L'influence de la température

Un fil de fer ou de cuivre très fin mesure 47,9 Ω à température ambiante et 49,2 Ω quand on le chauffe.
Toutes les matières réagissent-elles ainsi à la chaleur ?

::: figure La résistivité de deux métaux purs augmente avec la température
<svg viewBox="0 -14 360 259"><title>Résistivité du cuivre et de l'aluminium à 0, 20 et 100 °C</title>
<path d="M60 200 H325" stroke="#0f172a" stroke-width="1.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 200 V14" stroke="#0f172a" stroke-width="1.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M325 200 L317.0 204.4 L317.0 195.6 Z" fill="#0f172a"/><path d="M60 10 L64.4 18 L55.6 18 Z" fill="#0f172a"/><path d="M60 200 v5" stroke="#0f172a" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M108 200 v5" stroke="#0f172a" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M300 200 v5" stroke="#0f172a" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M55 150 H60" stroke="#0f172a" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 150 H310" stroke="#94a3b8" stroke-width="0.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M55 100 H60" stroke="#0f172a" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 100 H310" stroke="#94a3b8" stroke-width="0.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M55 50 H60" stroke="#0f172a" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 50 H310" stroke="#94a3b8" stroke-width="0.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 76 L108 58.5 L300 22.5" stroke="#b91c1c" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="60" cy="76" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.8"/><circle cx="108" cy="58.5" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.8"/><circle cx="300" cy="22.5" r="3.5" fill="#b91c1c" stroke="#b91c1c" stroke-width="1.8"/><path d="M60 122 L108 114 L300 88" stroke="#0f6e56" stroke-width="2.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><circle cx="60" cy="122" r="3.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/><circle cx="108" cy="114" r="3.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/><circle cx="300" cy="88" r="3.5" fill="#0f6e56" stroke="#0f6e56" stroke-width="1.8"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="60" y="218">0</text>
<text x="108" y="218">20</text>
<text x="300" y="218">100</text>
<text x="200" y="237">température (°C)</text>
<text x="46" y="154">1</text>
<text x="46" y="104">2</text>
<text x="46" y="54">3</text>
<text x="50" y="2" text-anchor="start">ρ (en 10⁻⁸ Ω·m)</text>
<text x="292" y="12.5" fill="#b91c1c">aluminium</text>
<text x="292" y="76" fill="#0f6e56">cuivre</text>
</g>
</svg>
:::

Sur la figure, les deux courbes montent : à chaque température, l'aluminium reste plus résistif que le cuivre.

::: exemple Lire une expérience sur une mine de graphite
Une électrode en graphite mesure 0,3 Ω à froid, et moins de 0,1 Ω à chaud.

1. La température monte quand on chauffe l'électrode.
2. La résistance mesurée diminue : de 0,3 Ω à moins de 0,1 Ω.
3. Le graphite n'est donc pas un métal de ce point de vue : ρ décroît quand la température monte.
4. Une eau salée chauffée à la base d'un tube en U voit aussi sa résistance diminuer.

:::

::: piege
**Erreur : « la chaleur augmente toujours la résistance ».** La règle des métaux est généralisée à tout. Pour le graphite, les semiconducteurs et les solutions, c'est l'inverse.
:::

::: propriete
La résistivité d'un matériau varie avec la température ; **le sens de variation dépend du matériau**.
:::

| Matière | Quand la température s'élève |
| ------- | ---------------------------- |
| métaux purs | ρ augmente (filament de lampe : R 10 à 12 fois plus grande vers 2500 °C) |
| alliages | ρ augmente peu ; presque pas pour le constantan |
| graphite et semiconducteurs | ρ diminue |
| solutions conductrices | la résistance diminue |
| isolants (verre, air sec) | ils isolent moins bien |

Pour certains conducteurs, à très basse température, ρ s'effondre brusquement et devient nulle : on parle de **supraconductivité**. Le matériau est alors un **supraconducteur**, c'est-à-dire un conducteur parfait, au-dessous d'une **température critique θc**, toujours négative, propre à chacun. Le mercure le devient vers −269 °C (environ 4 K) ; un courant lancé dans un circuit supraconducteur y continue sans générateur et sans perte par effet Joule.

::: figure Allure de R pour le mercure : chute brusque à la température critique, puis R nulle
<svg viewBox="0 0 340 235"><title>Allure de la résistance du mercure en fonction de la température : nulle au-dessous de la température critique</title>
<path d="M60 190 H320" stroke="#0f172a" stroke-width="1.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 190 V30" stroke="#0f172a" stroke-width="1.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M320 190 L312.0 194.4 L312.0 185.6 Z" fill="#0f172a"/><path d="M60 26 L64.4 34.0 L55.6 34.0 Z" fill="#0f172a"/><path d="M175 188 V75 C210 70 250 62 300 55" stroke="#0f6e56" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M60 188 H175" stroke="#0f6e56" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M175 190 v6" stroke="#0f172a" stroke-width="1.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="75" y="18">R</text>
<text x="175" y="212">θc</text>
<text x="300" y="215">température</text>
<text x="118" y="172" fill="#0f6e56">R = 0</text>
<text x="245" y="100" fill="#0f6e56">R non nulle</text>
</g>
</svg>
:::

Sur la figure, la chute de R se produit à θc : au-dessus, le conducteur est ordinaire ; au-dessous, R = 0. Cela ne concerne pas toutes les matières.

::: verifie
On chauffe une solution conductrice et un fil de cuivre. Comment évolue la résistance de chacun ?

---

Celle de la solution diminue (solutions conductrices) ; celle du cuivre augmente (métal pur). Le sens dépend du matériau.
:::

::: retenir
Métaux : ρ croît avec la température ; graphite, semiconducteurs, solutions : elle décroît ; sous θc, un supraconducteur a ρ = 0.
:::

> 🏆 Tu sais maintenant distinguer conducteurs et isolants, comparer des matériaux, mesurer une résistance, prévoir l'effet de la longueur, de la section et de la température, et lire une résistivité. Au chapitre suivant, on cherchera la relation entre la tension et l'intensité aux bornes d'un récepteur.
