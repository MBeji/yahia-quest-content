# 🧩 Systèmes et interactions mécaniques — qui agit sur qui ?

> 💡 «Un cycliste tire une voiturette. Il pédale, la chaîne tire, la voiturette retient : quelles forces faut-il vraiment compter ? Tout dépend de ce que tu entoures.»

Un atome, un vélo, le Système solaire : la mécanique étudie des objets de tailles très différentes avec les mêmes outils. Ce chapitre apprend à **dire ce qu'on étudie**, puis à **trier les forces**. Huit notions : les corps, le point matériel, le système matériel, sa masse et son poids, le centre d'inertie de deux masses, celui des solides homogènes, les forces intérieures et extérieures, le bilan des forces. On suppose connus la force et ses caractéristiques, le poids d'un corps, et le fait que si A agit sur B, alors B agit sur A avec une force directement opposée.

## 🧱 Les corps : solides ou déformables

Tu serres dans ta main une bille d'acier, puis une balle de tennis, puis de la pâte à modeler.
La première garde sa forme. Que font les deux autres quand tu lâches ?

::: definition
**Corps** — Tout objet matériel, solide, liquide ou gazeux, caractérisé par ses propriétés physiques. Un corps **solide** (on dit « un solide ») est indéformable. Un corps **déformable** peut changer de forme sous l'effet d'actions extérieures : il est **élastique** s'il peut reprendre sa forme initiale quand les forces déformantes disparaissent, **plastique** s'il ne la reprend pas.
:::

::: figure Deux familles de corps, et deux sortes de corps déformables
<svg viewBox="0 0 340 200"><title>Classement des corps</title><path d="M170 44 L85 70" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M170 44 L250 70" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M250 104 L185 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M250 104 L290 140" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="125" y="10" width="90" height="34" rx="6" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><text x="170" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Corps</text><rect x="20" y="70" width="130" height="34" rx="6" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><text x="85" y="85" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Solides</text><text x="85" y="99" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(indéformables)</text><rect x="185" y="70" width="130" height="34" rx="6" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><text x="250" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Déformables</text><rect x="135" y="140" width="100" height="34" rx="6" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><text x="185" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Élastiques</text><text x="185" y="169" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">forme reprise</text><rect x="243" y="140" width="94" height="34" rx="6" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.4"/><text x="290" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Plastiques</text><text x="290" y="169" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">forme gardée</text></svg>
:::

Une bille d'acier, un caillou, une bouteille en verre sont des solides ; un ressort, un élastique, un tremplin de piscine sont élastiques ; un tas de sable et la pâte à modeler sont plastiques. Un liquide ou un gaz enfermé dans un vase est déformable.

::: exemple Classer un objet
1. On applique une force : une raquette frappe une balle de tennis, la balle s'écrase. Elle est **déformable**.
2. La force disparaît : la balle reprend sa forme ronde.
3. Conclusion : la balle est un corps **élastique**.
:::

::: piege
**Erreur : croire qu'un corps à l'état solide est forcément indéformable.** Un ressort et un tas de sable sont faits de matière solide, ce qui rend l'erreur tentante. Pourtant ils se déforment : en mécanique, « solide » veut dire **indéformable**.
:::

::: verifie À toi : le tas de sable
Un enfant pose le pied sur un tas de sable puis le retire : l'empreinte reste. Élastique ou plastique ?

---

Plastique : la cause de la déformation a disparu et la forme initiale n'est pas revenue.
:::

::: retenir
Solide : indéformable. Déformable : élastique (forme reprise) ou plastique (forme gardée).
:::

## 📍 Le point matériel

Un satellite de télévision tourne à 36 000 km d'altitude. Son envergure est d'une douzaine de mètres.
Sur un dessin qui montre la Terre et l'orbite, comment le représenter ?

::: definition
**Point matériel** — Un corps dont les dimensions sont assez petites par rapport à celles de l'espace où il évolue pour qu'on le considère comme un point géométrique, confondu avec son centre d'inertie G et portant toute la masse du corps.
:::

La forme, les dimensions, l'orientation et la rotation sur lui-même ne sont alors plus prises en compte : la seule propriété du point matériel retenue en mécanique est sa **masse** m. Il a un poids P⃗ = m g⃗.

::: exemple Le satellite à l'échelle
Le dessin est à l'échelle 1 cm pour 6 000 km, soit 1 cm pour 6 × 10⁶ m.
1. Taille du satellite sur le dessin : 12 / (6 × 10⁶) = 2 × 10⁻⁶ cm.
2. C'est 2 × 10⁻⁸ m, invisible même au microscope optique.
3. On dessine donc un **point**, à 36 000 / 6 000 = 6 cm de la surface de la Terre.
:::

::: piege
**Erreur : décider d'après la seule taille de l'objet.** On se dit qu'un gros objet ne peut jamais être un point. Or c'est la **comparaison** avec l'espace parcouru qui compte : la Terre est un point sur son orbite autour du Soleil, pas quand on étudie le trajet d'un car à sa surface.
:::

::: verifie À toi : le saut en hauteur
Peut-on traiter comme un point matériel l'athlète qui franchit une barre en hauteur ?

---

Non : sa taille est comparable à celle du saut. La position de ses bras et de ses jambes compte.
:::

::: retenir
Point matériel : dimensions petites devant l'espace parcouru ; seule la masse compte, placée en G.
:::

## 🔲 Le système matériel

Un nuage est fait de gouttelettes, la Voie lactée d'étoiles, un vélo de dizaines de pièces.
Comment désigner sans ambiguïté ce qu'on étudie ?

::: definition
**Système matériel (ou mécanique)** — Tout ensemble de points matériels ou de corps parfaitement bien délimité, noté S = {éléments}. Sur un schéma, une ligne fermée en pointillé, la **frontière**, entoure ses éléments. Il est **indéformable** (c'est un solide) si la distance entre deux quelconques de ses points reste invariable pendant l'observation ; il est **déformable** si au moins une de ces distances varie ou peut varier.
:::

::: figure Entre les instants t₁ et t₂, la distance AB est conservée par la tige, pas par le ressort
<svg viewBox="0 0 340 190"><title>Distance AB à deux instants</title><text x="85" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Tige rigide</text><text x="255" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ressort</text><path d="M170 10 L170 180" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><text x="20" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t₁</text><path d="M40 52 L130 52" fill="none" stroke="#0f172a" stroke-width="4"/><circle cx="40" cy="52" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="130" cy="52" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><text x="40" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="130" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M210 52 L217 59 L224 45 L231 59 L238 45 L245 59 L252 45 L259 59 L266 45 L273 59 L280 52" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="210" cy="52" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="280" cy="52" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><text x="210" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="280" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="20" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">t₂</text><path d="M48 112 L138 112" fill="none" stroke="#0f172a" stroke-width="4"/><circle cx="48" cy="112" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="138" cy="112" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><text x="48" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="138" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M200 112 L212 119 L224 105 L236 119 L248 105 L260 119 L272 105 L284 119 L296 105 L308 119 L320 112" fill="none" stroke="#0f172a" stroke-width="1.5"/><circle cx="200" cy="112" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="320" cy="112" r="8" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><text x="200" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="320" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="85" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB inchangée</text><text x="255" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">AB a changé</text></svg>
:::

Un solide peut réunir plusieurs corps : {HotBird, Terre}, un satellite géostationnaire et la Terre, gardent leurs positions relatives. Une bicyclette, un ressort, un atome, le Système solaire sont des systèmes déformables.

Le solide parfait n'existe pas : une bille d'acier posée sur un plan s'aplatit un peu, et les atomes d'une molécule d'eau vibrent. On parle de solide quand ces petits déplacements sont **négligeables** devant les dimensions.

::: exemple Deux systèmes à partir d'une porte
1. S₁ = {le battant seul} : les distances entre ses points ne changent pas quand on l'ouvre. S₁ est un solide.
2. S₂ = {le battant, le cadre} : la poignée s'éloigne du montant du cadre quand on ouvre.
3. S₂ est **déformable**, bien que ses deux éléments soient des solides.
:::

::: piege
**Erreur : juger un système d'après ses pièces.** Des pièces toutes rigides font penser à un ensemble rigide. Il faut regarder les distances **entre** les pièces : si elles bougent les unes par rapport aux autres, le système est déformable.
:::

::: verifie À toi : bouteille et eau
On secoue une bouteille d'eau à moitié pleine. Le système {bouteille, eau} est-il un solide ?

---

Non : des points de l'eau changent de distance avec ceux de la bouteille. Le système est déformable.
:::

::: retenir
Un système est ce qu'on entoure. Solide : toutes les distances entre ses points restent invariables.
:::

## ⚖️ Masse et poids d'un système

À la douane, on pèse une voiture et on compare avec la somme des masses de ses pièces, donnée par le constructeur.
Pourquoi cette comparaison trahit-elle une cache remplie de marchandise ?

::: propriete
**Masse et poids** — La masse M d'un système est la somme des masses de ses parties : M = m₁ + m₂ + … + mₙ. Son poids est la somme des poids de ses parties ; si g⃗ est le même en tous les points, P⃗ = M g⃗. C'est un vecteur vertical, dirigé vers le bas, appliqué au centre d'inertie (ou centre de gravité) G, de valeur ‖P⃗‖ = M·‖g⃗‖.
:::

‖P⃗‖ se lit « valeur de la force P⃗ » ; elle s'exprime en newtons (N), M en kilogrammes, ‖g⃗‖ en N·kg⁻¹.

::: figure Le système formé des deux roues et des deux blocs a un seul poids, appliqué en G
<svg viewBox="0 0 300 210"><title>Le poids P d'un système est appliqué en G</title><path d="M40 190 H260" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="80" y="110" width="140" height="60" rx="0" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="110" cy="180" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="190" cy="180" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="100" y="70" width="60" height="40" rx="0" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="130" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">m₁</text><text x="195" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">m₂</text><circle cx="145" cy="125" r="3.2" fill="#0f172a"/><text x="133" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><path d="M145 125 L145 172" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M145 178 L148.9 169.9 L141.1 169.9 Z" fill="#b91c1c"/><text x="161" y="170" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><path d="M156.7 157.3 L165.3 157.3" fill="none" stroke="#b91c1c" stroke-width="1.3"/><path d="M167.3 157.3 L162.3 154.5 L162.3 160.1 Z" fill="#b91c1c"/></svg>
:::

::: exemple Une trottinette et son sac (valeurs d'illustration)
Trottinette : m₁ = 11 kg. Sac accroché : m₂ = 4,0 kg. ‖g⃗‖ = 9,8 N·kg⁻¹.
1. M = m₁ + m₂ = 11 + 4,0 = 15 kg.
2. ‖P⃗‖ = 15 kg × 9,8 N·kg⁻¹ = 147 N, soit environ 1,5 × 10² N.
3. Vérification : 11 × 9,8 + 4,0 × 9,8 = 107,8 + 39,2 = 147 N.
:::

::: piege
**Erreur : donner un poids en kilogrammes.** La balance de la salle de bains affiche des kilogrammes et on dit « je pèse 50 kilos », d'où l'habitude. C'est une **masse**. Le poids est une force : M = 50 kg donne ‖P⃗‖ = 490 N pour ‖g⃗‖ = 9,8 N·kg⁻¹.
:::

::: verifie À toi : retrouver une masse
Un colis a un poids de 196 N et ‖g⃗‖ = 9,8 N·kg⁻¹ (valeurs d'illustration). Quelle est sa masse ?

---

M = ‖P⃗‖ / ‖g⃗‖ = 196 / 9,8 = 20 kg.
:::

::: retenir
M = Σmᵢ et P⃗ = M g⃗ : un seul vecteur, appliqué en G.
:::

## 🎯 Le centre d'inertie de deux masses

On fixe deux boules aux extrémités A et B d'une tige très légère, et on soulève l'ensemble avec un fil passé sous la tige.
Une seule position du fil garde la tige horizontale. Laquelle ?

Avec deux boules identiques, c'est le milieu : la tension T⃗ du fil et le poids P⃗ du système y sont directement opposés, donc ce point est G. Avec des boules différentes, G se rapproche de la plus lourde.

::: propriete
**Relation barycentrique** — Pour deux masses m₁ en A et m₂ en B, G est sur le segment [AB] et m₁·GA⃗ + m₂·GB⃗ = 0⃗. En valeurs : m₁·AG = m₂·GB. G est le **barycentre** de A et B affectés des masses m₁ et m₂.
:::

Plus généralement, le centre d'inertie d'un système est le barycentre de ses points matériels, chacun pondéré par sa masse. Avec une origine O quelconque :

**OG⃗ = (m₁·OG⃗₁ + m₂·OG⃗₂) / (m₁ + m₂)**

où G₁ et G₂ sont les centres d'inertie des deux parties. Avec plus de deux parties, on les associe **deux à deux** : le résultat d'une première paire, chargé de la somme de ses masses, s'associe à la suivante.

::: figure La boule de 300 g en A et celle de 100 g en B : G est trois fois plus près de A (valeurs d'illustration)
<svg viewBox="0 0 340 210"><title>Tige AB soulevée par un fil sous G</title><path d="M50 110 L290 110" fill="none" stroke="#0f172a" stroke-width="3.5"/><circle cx="50" cy="110" r="21" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="290" cy="110" r="13" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><path d="M110 110 L110 44" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M110 38 L106.1 46.1 L113.9 46.1 Z" fill="#0f6e56"/><path d="M110 110 L110 176" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M110 182 L113.9 173.9 L106.1 173.9 Z" fill="#b91c1c"/><text x="126" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">T</text><path d="M121.7 35.3 L130.3 35.3" fill="none" stroke="#0f6e56" stroke-width="1.3"/><path d="M132.3 35.3 L127.3 32.5 L127.3 38.1 Z" fill="#0f6e56"/><text x="126" y="180" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">P</text><path d="M121.7 167.3 L130.3 167.3" fill="none" stroke="#b91c1c" stroke-width="1.3"/><path d="M132.3 167.3 L127.3 164.5 L127.3 170.1 Z" fill="#b91c1c"/><circle cx="110" cy="110" r="3.2" fill="#0f172a"/><text x="121" y="101" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="50" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="290" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><path d="M50 200 L290 200" fill="none" stroke="#94a3b8" stroke-width="1.2"/><path d="M50 194 L50 206" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M110 194 L110 206" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M290 194 L290 206" fill="none" stroke="#94a3b8" stroke-width="1.6"/><text x="84" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">10 cm</text><text x="200" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">30 cm</text></svg>
:::

::: exemple Placer le fil (valeurs d'illustration)
m₁ = 300 g en A, m₂ = 100 g en B, AB = 40 cm, tige de masse négligeable.
1. On pose x = AG, donc GB = 40 − x.
2. 300 x = 100 (40 − x), soit 400 x = 4 000.
3. x = 10 cm. G est à 10 cm de A et à 30 cm de B, du côté de la masse la plus grande.
:::

::: piege
**Erreur : mettre G au milieu, ou du côté de la masse légère.** Le milieu est le réflexe du cas symétrique, et la relation invite à associer m₁ à « sa » distance dans le mauvais sens. La grande masse va avec la **petite** distance : contrôle toujours m₁·AG = m₂·GB.
:::

::: verifie À toi : des masses dans le rapport 2
m₁ = 2m en A, m₂ = m en B, AB = 90 cm (valeurs d'illustration). Calcule AG.

---

2m·AG = m·(90 − AG), donc 3·AG = 90 et AG = 30 cm.
:::

::: retenir
m₁·AG = m₂·GB : G est entre les deux, plus près de la masse la plus lourde.
:::

## 🔷 Le centre d'inertie des solides homogènes

Un anneau, une boule, une plaque triangulaire : faut-il couper chacun en points pour trouver G ?
La symétrie évite souvent le calcul.

::: propriete
**Symétrie** — Un solide est **homogène** si sa masse volumique est la même en tout point. Son G appartient à tout élément de symétrie (centre, axe, plan) ; s'il y en a plusieurs, G est à leur intersection.
:::

Une barre homogène de section constante a son G en son milieu : ses points vont par paires de même masse, symétriques par rapport à ce milieu. Le G d'un anneau ou d'un tube est à leur centre, **hors de la matière**.

::: figure Les éléments de symétrie se coupent en G, parfois dans le vide (anneau)
<svg viewBox="0 0 340 270"><title>Centre d'inertie de solides homogènes symétriques</title><circle cx="60" cy="70" r="42" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><path d="M8 70 L112 70" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><path d="M60 18 L60 122" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><circle cx="60" cy="70" r="3.2" fill="#0f172a"/><text x="69" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="60" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">disque</text><path d="M128 70 a44 44 0 1 0 88 0 a44 44 0 1 0 -88 0 Z M142 70 a30 30 0 1 0 60 0 a30 30 0 1 0 -60 0 Z" fill-rule="evenodd" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><path d="M120 70 L224 70" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><path d="M172 18 L172 122" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><circle cx="172" cy="70" r="3.2" fill="#0f172a"/><text x="181" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="172" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">anneau</text><path d="M290 40.7 L250 110 L330 110 Z" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><path d="M290 40.7 L290 110" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><path d="M250 110 L310 75.4" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><path d="M330 110 L270 75.4" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><circle cx="290" cy="86.9" r="3.2" fill="#0f172a"/><text x="301" y="79.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="290" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">triangle</text><text x="290" y="152" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">équilatéral</text><rect x="90" y="170" width="160" height="66" rx="0" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><path d="M72 203 L268 203" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><path d="M170 155 L170 248" fill="none" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="6 3"/><circle cx="170" cy="203" r="3.2" fill="#0f172a"/><text x="180" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="170" y="264" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">plaque rectangulaire</text></svg>
:::

Une forme compliquée se **décompose** en parties simples de centre connu, puis on applique la relation barycentrique. Pour une plaque homogène d'épaisseur constante, la masse de chaque partie est proportionnelle à son **aire**. Pour une plaque trouée, on remarque que la plaque entière est la réunion de la pièce restante et du morceau retiré.

::: exemple Une plaque en trapèze (exercice du manuel)
Plaque de 1 g par cm², sommets O(0 ; 0), A(0 ; 12), B(12 ; 12), D(24 ; 0), axes en cm.
1. Carré OABC : m₁ = 144 g, G₁(6 ; 6).
2. Triangle BCD : m₂ = 72 g, G₂(16 ; 4), au tiers d'une médiane à partir du côté.
3. x = (144 × 6 + 72 × 16) / 216 = 9,33 cm.
4. y = (144 × 6 + 72 × 4) / 216 = 5,33 cm. G est bien sur [G₁G₂], plus près de G₁.
:::

::: figure G est sur le segment G₁G₂, plus près du centre du carré, la partie la plus lourde
<svg viewBox="0 0 350 210"><title>Plaque en trapèze coupée en un carré et un triangle</title><path d="M40 170 L40 38 L172 38 L304 170 Z" fill="#d1e7e0" stroke="none" stroke-width="0"/><path d="M84 170 L84 27" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M128 170 L128 27" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M172 170 L172 27" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M216 170 L216 27" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M260 170 L260 27" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M304 170 L304 27" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M40 126 L315 126" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M40 82 L315 82" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M40 38 L315 38" fill="none" stroke="#cbd5e1" stroke-width="0.7"/><path d="M40 170 L40 38 L172 38 L304 170 Z" fill="none" stroke="#0f172a" stroke-width="1.6"/><path d="M172 38 L172 170" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="5 3"/><path d="M106 104 L216 126" fill="none" stroke="#0f6e56" stroke-width="1.5"/><path d="M40 170 L331 170" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M337 170 L328.9 166.1 L328.9 173.9 Z" fill="#0f172a"/><path d="M40 170 L40 11" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M40 5 L36.1 13.1 L43.9 13.1 Z" fill="#0f172a"/><text x="331" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">x (cm)</text><text x="48" y="11" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">y (cm)</text><circle cx="106" cy="104" r="3.2" fill="#0f172a"/><text x="102" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G₁</text><circle cx="216" cy="126" r="3.2" fill="#0f172a"/><text x="225" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G₂</text><circle cx="142.7" cy="111.3" r="4" fill="#b91c1c"/><text x="145.7" y="101.3" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">G</text><text x="32" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O</text><text x="30" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><text x="172" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B</text><text x="172" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">C</text><text x="304" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">D</text><text x="84" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="216" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">16</text><text x="31" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text></svg>
:::

On vérifie par l'expérience. La plaque posée en G sur une pointe reste horizontale ; si elle bascule, le vrai G est du côté vers lequel elle penche. Suspendue successivement par deux trous, elle prend des positions où la verticale du fil passe par G : G est à l'intersection des deux traces.

::: piege
**Erreur : faire la moyenne simple des centres des parties.** (G₁ + G₂) / 2 est tentant parce qu'il y a deux points. On obtiendrait x = 11 cm au lieu de 9,33 cm : chaque centre doit être **pondéré** par la masse de sa partie.
:::

::: verifie À toi : une équerre de bureau
Deux règles minces, homogènes et identiques, sont assemblées à angle droit. Où est G par rapport à leurs milieux G₁ et G₂ ?

---

Au milieu de [G₁G₂] : les deux masses sont égales. Ce point n'est pas dans la matière des règles.
:::

::: retenir
Symétrie d'abord ; sinon décomposer et pondérer chaque centre par la masse de sa partie.
:::

## 🔁 Forces intérieures, forces extérieures

Dans le système {vélo, cycliste, voiturette}, le vélo tire la voiturette et la voiturette retient le vélo.
Ces deux forces changent-elles quelque chose pour l'ensemble ?

::: definition
**Force extérieure** — Force due à l'action d'un élément **extérieur** à (S) sur un élément de (S). **Force intérieure** — Force due à l'action d'un élément de (S) sur un autre élément de (S). F⃗_V/B se lit « force exercée par V sur B » ; ici, V est la voiturette et B la bicyclette (le vélo).
:::

::: figure La voiturette agit sur le vélo et le vélo agit sur la voiturette : deux forces directement opposées
<svg viewBox="0 0 340 150"><title>Les deux forces de l'attelage entre le vélo et la voiturette</title><path d="M20 120 H320" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="40" y="70" width="70" height="40" rx="0" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="55" cy="111" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="95" cy="111" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="75" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">vélo</text><rect x="215" y="70" width="85" height="40" rx="0" fill="#d1e7e0" stroke="#0f172a" stroke-width="1.6"/><circle cx="232" cy="111" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="283" cy="111" r="9" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="258" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">voiturette</text><path d="M110 85 L215 85" fill="none" stroke="#94a3b8" stroke-width="1.6"/><path d="M110 85 L154 85" fill="none" stroke="#b91c1c" stroke-width="2.6"/><path d="M160 85 L151.9 81.1 L151.9 88.9 Z" fill="#b91c1c"/><path d="M215 85 L171 85" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M165 85 L173.1 88.9 L173.1 81.1 Z" fill="#0f6e56"/><text x="128" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M123.7 49.3 L132.3 49.3" fill="none" stroke="#b91c1c" stroke-width="1.3"/><path d="M134.3 49.3 L129.3 46.5 L129.3 52.1 Z" fill="#b91c1c"/><text x="133" y="65" text-anchor="start" font-size="10" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">V/B</text><text x="182" y="62" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">F</text><path d="M177.7 49.3 L186.3 49.3" fill="none" stroke="#0f6e56" stroke-width="1.3"/><path d="M188.3 49.3 L183.3 46.5 L183.3 52.1 Z" fill="#0f6e56"/><text x="187" y="65" text-anchor="start" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">B/V</text><path d="M200 30 L146 30" fill="none" stroke="#0f172a" stroke-width="1.4"/><path d="M140 30 L148.1 33.9 L148.1 26.1 Z" fill="#0f172a"/><text x="206" y="34" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">sens de la marche</text></svg>
:::

F⃗_V/B = −F⃗_B/V, donc F⃗_V/B + F⃗_B/V = 0⃗. Toutes les forces intérieures vont ainsi **par paires** directement opposées : dans un système quelconque, leur ensemble est **équivalent à la force nulle**. Elles ne peuvent modifier ni la position ni la vitesse du centre d'inertie, même si elles peuvent déformer le système. Dans un solide, elles assurent sa cohésion et sa rigidité.

Une même force change de catégorie avec la frontière : pour S₁ = {voiturette}, F⃗_B/V est extérieure ; pour {vélo, cycliste, voiturette}, elle est intérieure.

::: exemple Le saut de la barque
Un nageur plonge de l'arrière d'une barque ; on étudie S = {barque, nageur}.
1. Le nageur pousse la barque, la barque pousse le nageur : ces deux forces sont intérieures à S.
2. Pour S₃ = {barque} seule, la poussée du nageur devient extérieure.
3. C'est elle qui fait partir la barque en sens opposé.
:::

::: piege
**Erreur : croire qu'une force est « intérieure » ou « extérieure » par nature.** La traction d'une remorque paraît toujours venir du dehors. Mais tout dépend de la frontière choisie : nomme d'abord le système, puis classe.
:::

::: verifie À toi : le chariot et le sac
Un sac est posé dans un chariot ; on étudie {chariot, sac}. L'appui du sac sur le fond du chariot est-il intérieur ?

---

Oui : le sac et le fond appartiennent au système. Cette force va de pair avec l'action du fond sur le sac.
:::

::: retenir
Intérieures : entre deux éléments de (S), somme nulle. Extérieures : venues du dehors.
:::

## 🗺️ Faire le bilan : le diagramme des interactions

Un cycliste tire une voiturette sur une route. On veut les forces extérieures sur S₂ = {cycliste, vélo}.
Comment n'en oublier aucune et n'en compter aucune de trop ?

::: propriete
**Démarche** — 1. Représenter tous les éléments, sans oublier la Terre et le sol. 2. Relier par une flèche à double sens en **pointillé** les interactions à distance (poids), en **trait plein** les interactions de contact (tension d'un fil, réaction d'un support). 3. Tracer la frontière du système. 4. Les flèches qui la **traversent** donnent les forces extérieures ; celles qui restent dedans donnent les forces intérieures.
:::

::: figure Quatre flèches traversent la frontière de S₂ : quatre forces extérieures (air négligé)
<svg viewBox="0 0 340 292"><title>Diagramme des interactions et frontière de S2</title><path d="M145.1 40.5 L99.9 73.5" fill="none" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M95 77 L102.9 75.6 L98.8 69.9 Z" fill="#b91c1c"/><path d="M150 37 L142.1 38.4 L146.2 44.1 Z" fill="#b91c1c"/><path d="M162.1 42.2 L105.9 141.8" fill="none" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M103 147 L109.6 142.4 L103.5 139 Z" fill="#b91c1c"/><path d="M165 37 L158.4 41.6 L164.5 45 Z" fill="#b91c1c"/><path d="M198.1 42.1 L258.9 141.9" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M262 147 L261.2 139 L255.3 142.7 Z" fill="#0f172a"/><path d="M195 37 L195.8 45 L201.7 41.3 Z" fill="#0f172a"/><path d="M70 109 L70 141" fill="none" stroke="#1d4ed8" stroke-width="1.8"/><path d="M70 147 L73.5 139.8 L66.5 139.8 Z" fill="#1d4ed8"/><path d="M70 103 L66.5 110.2 L73.5 110.2 Z" fill="#1d4ed8"/><path d="M126 160 L214 160" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M220 160 L212.8 156.5 L212.8 163.5 Z" fill="#b91c1c"/><path d="M120 160 L127.2 163.5 L127.2 156.5 Z" fill="#b91c1c"/><path d="M99.3 177.2 L145.7 222.8" fill="none" stroke="#b91c1c" stroke-width="1.8"/><path d="M150 227 L147.3 219.5 L142.4 224.4 Z" fill="#b91c1c"/><path d="M95 173 L97.7 180.5 L102.6 175.6 Z" fill="#b91c1c"/><path d="M250.5 177 L199.5 223" fill="none" stroke="#0f172a" stroke-width="1.8"/><path d="M195 227 L202.7 224.8 L198 219.6 Z" fill="#0f172a"/><path d="M255 173 L247.3 175.2 L252 180.4 Z" fill="#0f172a"/><rect x="130" y="11" width="80" height="26" rx="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Terre</text><rect x="40" y="77" width="80" height="26" rx="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="80" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cycliste</text><rect x="40" y="147" width="80" height="26" rx="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="80" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Vélo</text><rect x="220" y="147" width="80" height="26" rx="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="260" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Voiturette</text><rect x="130" y="227" width="80" height="26" rx="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="244" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Sol</text><rect x="22" y="62" width="116" height="123" rx="26" fill="none" stroke="#0f6e56" stroke-width="2" stroke-dasharray="7 4"/><text x="34" y="56" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S₂</text><path d="M30 268 L62 268" fill="none" stroke="#0f172a" stroke-width="1.8"/><text x="70" y="272" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">contact</text><path d="M170 268 L202 268" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-dasharray="5 4"/><text x="210" y="272" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">à distance</text></svg>
:::

Sur les vecteurs d'un schéma, on trace souvent les forces intérieures en bleu et les extérieures en rouge.

::: exemple Le bilan sur S₂ = {cycliste, vélo}
L'action de l'air est négligée. On compte une force par flèche qui traverse la frontière.
1. Terre → cycliste : le poids du cycliste.
2. Terre → vélo : le poids du vélo.
3. Sol → vélo : la réaction du sol.
4. Voiturette → vélo : la force F⃗_V/B.

On compte un poids par élément. Les remplacer par un seul vecteur M g⃗, appliqué en G, est possible aussi, mais ce n'est plus compter les flèches. La flèche cycliste–vélo reste à l'intérieur : elle regroupe les appuis sur la selle, le guidon et les pédales.
:::

::: piege
**Erreur : inscrire dans le bilan une force que le système exerce sur le dehors.** L'appui du vélo sur le sol est réel, d'où la tentation de l'écrire. Mais il agit sur le sol, pas sur S₂ : on garde seulement ce que le dehors exerce **sur** le système.
:::

::: verifie À toi : la voiturette seule
Avec le même diagramme, combien de forces extérieures agissent sur S₁ = {voiturette} ?

---

Trois : son poids, la réaction du sol et la force F⃗_B/V exercée par le vélo.
:::

::: retenir
Choisir S, tracer la frontière, compter les flèches qui la traversent.
:::

> 🏆 Quête réussie : tu sais dire ce que tu étudies, placer son centre d'inertie et trier les forces qui agissent sur lui.
