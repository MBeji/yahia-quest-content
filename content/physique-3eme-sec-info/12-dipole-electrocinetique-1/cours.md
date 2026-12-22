# 🔌 Dipôles électrocinétiques — caractéristiques, conventions, puissance

> 💡 «Une carte électronique porte des résistors, des diodes, des condensateurs : tous n'ont que deux bornes, mais ils ne se comportent pas de la même façon.»

Comment décrire le fonctionnement d'un composant à deux bornes ? Sept notions : le dipôle et ses grandeurs algébriques, les deux conventions, la caractéristique, la symétrie, les dipôles actifs et passifs, la puissance, puis le bilan d'un circuit série. Prérequis : intensité, tension, loi des mailles et puissance électrique p = u·i.

## 🔋 Le dipôle et ses grandeurs algébriques

Sur un schéma, on ne sait pas toujours d'avance dans quel sens circule le courant.
Comment écrire quand même une intensité et une tension ?

::: definition
**Dipôle électrocinétique** — Tout composant, ou toute association de composants, relié au reste du circuit par **deux bornes** (lampe, diode, pile, résistor…). On le branche en série ou en dérivation.
:::

On place sur le fil une flèche, choisie librement : i_AB est **positive** si le courant traverse réellement le dipôle de A vers B, négative sinon. La tension u_AB = V_A − V_B se représente par une flèche dont la pointe est du côté de **A**. Ce sont des grandeurs **algébriques** :

$$ i_BA = − i_AB   et   u_BA = − u_AB $$

::: exemple Lire les signes d'un capteur

Valeurs d'illustration : on note i_AB = − 40 mA et u_AB = − 5,0 V pour un module branché entre A et B.

1. i_AB est négative : le courant réel traverse le module de B vers A, avec 40 mA.
2. u_AB est négative : V_A est plus petit que V_B.
3. Avec les autres orientations : i_BA = + 40 mA et u_BA = + 5,0 V.

:::

::: piege
**Erreur : croire qu'une valeur négative est une erreur de mesure.** Le signe moins indique seulement que la réalité est en sens contraire de la flèche choisie.
:::

::: verifie À toi : un haut-parleur
On mesure u_BA = − 2,5 V aux bornes d'un haut-parleur. Que vaut u_AB, et de quel côté le potentiel est-il le plus élevé ?

---

u_AB = − u_BA = + 2,5 V : V_A est supérieur à V_B.
:::

::: retenir
Une flèche se choisit librement ; le signe de la grandeur dit ensuite ce qui se passe réellement. Retourner la flèche change le signe.
:::

## 🧭 Convention récepteur et convention générateur

Les flèches de u et de i se choisissent indépendamment l'une de l'autre.
Comment nommer les deux façons de les associer ?

::: definition
**Les deux conventions** — Un dipôle est étudié en **convention récepteur** quand les flèches de u et de i sont de **sens contraires**, en **convention générateur** quand elles sont de **même sens**.
:::

::: figure À gauche u = u_AB avec i = i_AB ; à droite u = u_BA avec i = i_AB
<svg viewBox="0 0 340 100"><title>Deux dipôles AB : à gauche la flèche de u est opposée à celle de i, à droite elle a le même sens</title><line x1="13" y1="55" x2="60" y2="55" stroke="#0f172a" stroke-width="1.8"/><line x1="110" y1="55" x2="157" y2="55" stroke="#0f172a" stroke-width="1.8"/><circle cx="13" cy="55" r="3.5" fill="#0f172a"/><circle cx="157" cy="55" r="3.5" fill="#0f172a"/><text x="13" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="157" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><rect x="60" y="41" width="50" height="28" fill="#f1f5f9" stroke="#0f172a" stroke-width="2"/><text x="85" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><line x1="29" y1="55" x2="42" y2="55" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="51,55 42,59 42,51" fill="#1d4ed8"/><text x="40" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="107" y1="30" x2="72" y2="30" stroke="#b45309" stroke-width="2.4"/><polygon points="63,30 72,26 72,34" fill="#b45309"/><text x="85" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><line x1="183" y1="55" x2="230" y2="55" stroke="#0f172a" stroke-width="1.8"/><line x1="280" y1="55" x2="327" y2="55" stroke="#0f172a" stroke-width="1.8"/><circle cx="183" cy="55" r="3.5" fill="#0f172a"/><circle cx="327" cy="55" r="3.5" fill="#0f172a"/><text x="183" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="327" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><rect x="230" y="41" width="50" height="28" fill="#f1f5f9" stroke="#0f172a" stroke-width="2"/><text x="255" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><line x1="199" y1="55" x2="212" y2="55" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="221,55 212,59 212,51" fill="#1d4ed8"/><text x="210" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="233" y1="30" x2="268" y2="30" stroke="#b45309" stroke-width="2.4"/><polygon points="277,30 268,34 268,26" fill="#b45309"/><text x="255" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="85" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">récepteur</text><text x="255" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">générateur</text></svg>
:::

Il y a quatre orientations possibles : deux en convention récepteur, deux en convention générateur.

::: exemple Écrire les grandeurs d'un dipôle AB

On choisit la flèche de courant de B vers A : i = i_BA.

1. Convention récepteur : la flèche de u est opposée, sa pointe est du côté de B, donc u = u_BA.
2. Convention générateur : la flèche de u a le même sens que i, sa pointe est du côté de A, donc u = u_AB.

:::

::: piege
**Erreur : confondre la convention avec la nature du dipôle.** La convention est un choix de flèches ; elle ne transforme pas une pile en récepteur.
:::

::: verifie À toi : nommer la convention
Pour un dipôle CD, on écrit u = u_DC et i = i_DC. Quelle convention est utilisée ?

---

La flèche de i va de D vers C, donc vers la droite si D est à gauche. La pointe de u_DC est du côté de D : la flèche u va en sens contraire de i. C'est la convention récepteur.
:::

::: retenir
Récepteur : flèches opposées. Générateur : flèches de même sens. On annonce la convention avant tout calcul.
:::

## 📈 La caractéristique d'un dipôle

Pour un dipôle donné, la tension et l'intensité sont liées.
Comment représenter ce lien ?

::: definition
**Caractéristique** — La courbe qui représente I = f(U) (ou U = f(I)) pour un dipôle. Il est dit **linéaire** si sa caractéristique est **rectiligne** dans le domaine d'utilisation choisi.
:::

Avant de lire un point, on regarde quelle grandeur est sur chaque axe et dans quelle unité (A ou mA).

::: figure Un composant linéaire entre M et N seulement
<svg viewBox="0 0 340 200"><title>Caractéristique U = f(I) courbe près de O, rectiligne entre le point M (20 mA ; 3,2 V) et le point N (80 mA ; 5,0 V)</title><line x1="40" y1="30" x2="40" y2="180" stroke="#cbd5e1" stroke-width="0.8"/><line x1="92" y1="30" x2="92" y2="180" stroke="#cbd5e1" stroke-width="0.8"/><line x1="144" y1="30" x2="144" y2="180" stroke="#cbd5e1" stroke-width="0.8"/><line x1="196" y1="30" x2="196" y2="180" stroke="#cbd5e1" stroke-width="0.8"/><line x1="248" y1="30" x2="248" y2="180" stroke="#cbd5e1" stroke-width="0.8"/><line x1="300" y1="30" x2="300" y2="180" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="155" x2="300" y2="155" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="130" x2="300" y2="130" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="105" x2="300" y2="105" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="80" x2="300" y2="80" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="55" x2="300" y2="55" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="30" x2="300" y2="30" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="180" x2="303" y2="180" stroke="#0f172a" stroke-width="1.4"/><polygon points="312,180 303,184 303,176" fill="#0f172a"/><line x1="40" y1="180" x2="40" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="40,18 44,27 36,27" fill="#0f172a"/><line x1="92" y1="177" x2="92" y2="183" stroke="#0f172a" stroke-width="1.8"/><text x="92" y="194" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="144" y1="177" x2="144" y2="183" stroke="#0f172a" stroke-width="1.8"/><text x="144" y="194" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">40</text><line x1="196" y1="177" x2="196" y2="183" stroke="#0f172a" stroke-width="1.8"/><text x="196" y="194" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">60</text><line x1="248" y1="177" x2="248" y2="183" stroke="#0f172a" stroke-width="1.8"/><text x="248" y="194" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">80</text><line x1="300" y1="177" x2="300" y2="183" stroke="#0f172a" stroke-width="1.8"/><text x="300" y="194" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="37" y1="155" x2="43" y2="155" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="158.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="37" y1="130" x2="43" y2="130" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="133.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="37" y1="105" x2="43" y2="105" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="108.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="37" y1="80" x2="43" y2="80" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="83.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="37" y1="55" x2="43" y2="55" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="58.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="37" y1="30" x2="43" y2="30" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="33.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="310" y="173" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (mA)</text><text x="48" y="22" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><text x="34" y="193" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><path d="M40 180 C46.9 164.2 53.9 142.4 60.8 132.5 C71.2 117.6 81.6 110.8 92 100" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M92 100 L248 55" fill="none" stroke="#0f6e56" stroke-width="2.6"/><circle cx="92" cy="100" r="4" fill="#0f172a"/><circle cx="248" cy="55" r="4" fill="#0f172a"/><text x="100" y="115" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M (20 mA ; 3,2 V)</text><text x="248" y="46" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N (80 mA ; 5,0 V)</text></svg>
:::

::: exemple Lire le domaine linéaire

Sur la figure, la courbe est incurvée entre O et M, puis rectiligne de M à N.

1. De O à M, le composant n'est pas linéaire.
2. De M à N, il l'est : 1,8 V de plus pour 60 mA de plus, régulièrement.
3. À 50 mA, milieu de ce domaine, U est au milieu de 3,2 V et 5,0 V, soit 4,1 V.

:::

::: piege
**Erreur : dire « linéaire » seulement si la droite passe par O.** Un dipôle linéaire a une caractéristique rectiligne ; elle peut ne pas passer par l'origine.
:::

::: verifie À toi : hors du domaine
Peut-on obtenir la tension à 10 mA en prolongeant la droite (MN) ?

---

Non : à 10 mA on est dans la partie courbe. La droite ne décrit le composant qu'entre M et N.
:::

::: retenir
Linéaire = caractéristique rectiligne, sur le domaine précisé.
:::

## 🔁 Dipôle symétrique ou dissymétrique

On permute les deux bornes d'un composant dans un montage.
Son comportement change-t-il ?

::: definition
**Dipôle symétrique** — Son comportement est le même quel que soit le sens du courant : sa caractéristique est **symétrique par rapport à l'origine O**. Il n'a pas de sens de branchement. Sinon, il est **dissymétrique**.
:::

Pour la tracer des deux côtés, on relève des points, puis on **permute les bornes du dipôle** et on recommence. Les flèches de U et de I restent attachées aux bornes A et B du dipôle : les nouvelles valeurs sont donc négatives.

::: figure Lampe à incandescence : dipôle symétrique, mais non linéaire
<svg viewBox="0 0 340 230"><title>Caractéristique I = f(U) d’une lampe : courbe passant par O, les points M (4 V ; 0,23 A) et M′ (−4 V ; −0,23 A) sont symétriques par rapport à O</title><line x1="40" y1="30" x2="40" y2="210" stroke="#cbd5e1" stroke-width="0.8"/><line x1="83.3" y1="30" x2="83.3" y2="210" stroke="#cbd5e1" stroke-width="0.8"/><line x1="126.7" y1="30" x2="126.7" y2="210" stroke="#cbd5e1" stroke-width="0.8"/><line x1="170" y1="30" x2="170" y2="210" stroke="#cbd5e1" stroke-width="0.8"/><line x1="213.3" y1="30" x2="213.3" y2="210" stroke="#cbd5e1" stroke-width="0.8"/><line x1="256.7" y1="30" x2="256.7" y2="210" stroke="#cbd5e1" stroke-width="0.8"/><line x1="300" y1="30" x2="300" y2="210" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="200" x2="300" y2="200" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="160" x2="300" y2="160" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="120" x2="300" y2="120" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="80" x2="300" y2="80" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="40" x2="300" y2="40" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="120" x2="303" y2="120" stroke="#0f172a" stroke-width="1.4"/><polygon points="312,120 303,124 303,116" fill="#0f172a"/><line x1="170" y1="210" x2="170" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="170,18 174,27 166,27" fill="#0f172a"/><line x1="40" y1="117" x2="40" y2="123" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="134" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−12</text><line x1="83.3" y1="117" x2="83.3" y2="123" stroke="#0f172a" stroke-width="1.8"/><text x="83.3" y="134" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−8</text><line x1="126.7" y1="117" x2="126.7" y2="123" stroke="#0f172a" stroke-width="1.8"/><text x="126.7" y="134" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−4</text><line x1="213.3" y1="117" x2="213.3" y2="123" stroke="#0f172a" stroke-width="1.8"/><text x="213.3" y="134" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="256.7" y1="117" x2="256.7" y2="123" stroke="#0f172a" stroke-width="1.8"/><text x="256.7" y="134" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="300" y1="117" x2="300" y2="123" stroke="#0f172a" stroke-width="1.8"/><text x="300" y="134" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">12</text><line x1="167" y1="200" x2="173" y2="200" stroke="#0f172a" stroke-width="1.8"/><text x="164" y="203.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−0,4</text><line x1="167" y1="160" x2="173" y2="160" stroke="#0f172a" stroke-width="1.8"/><text x="164" y="163.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−0,2</text><line x1="167" y1="80" x2="173" y2="80" stroke="#0f172a" stroke-width="1.8"/><text x="164" y="83.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,2</text><line x1="167" y1="40" x2="173" y2="40" stroke="#0f172a" stroke-width="1.8"/><text x="164" y="43.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,4</text><text x="310" y="113" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><text x="178" y="22" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (A)</text><text x="178" y="133" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><path d="M40 204 C54.4 198.7 68.9 194.2 83.3 188 C97.8 181.8 112.2 174.7 126.7 166 C133.9 161.7 141.1 157 148.3 150 C155.6 143 162.8 130 170 120 C177.2 110 184.4 97 191.7 90 C198.9 83 206.1 78.3 213.3 74 C227.8 65.3 242.2 58.2 256.7 52 C271.1 45.8 285.6 41.3 300 36" fill="none" stroke="#0f6e56" stroke-width="2.6"/><circle cx="213.3" cy="74" r="4" fill="#0f172a"/><circle cx="126.7" cy="166" r="4" fill="#0f172a"/><line x1="126.7" y1="166" x2="213.3" y2="74" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/><text x="219.3" y="90" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="120.7" y="157" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M′</text></svg>
:::

Plus la lampe est traversée par un courant intense, plus son filament chauffe et plus sa résistance augmente : I augmente de moins en moins vite, et la courbe s'incline vers l'axe des tensions.

::: figure Diode électroluminescente (LED) : dipôle dissymétrique
<svg viewBox="0 0 340 210"><title>Caractéristique I = f(U) d’une diode électroluminescente : intensité nulle jusqu’à 1,6 V, puis 10 mA à 2,0 V et 24 mA à 2,2 V</title><line x1="40" y1="30" x2="40" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="83.3" y1="30" x2="83.3" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="126.7" y1="30" x2="126.7" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="170" y1="30" x2="170" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="213.3" y1="30" x2="213.3" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="256.7" y1="30" x2="256.7" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="300" y1="30" x2="300" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="121.4" x2="300" y2="121.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="75.7" x2="300" y2="75.7" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="30" x2="300" y2="30" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="167.1" x2="303" y2="167.1" stroke="#0f172a" stroke-width="1.4"/><polygon points="312,167.1 303,171.1 303,163.1" fill="#0f172a"/><line x1="170" y1="190" x2="170" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="170,18 174,27 166,27" fill="#0f172a"/><line x1="40" y1="164.1" x2="40" y2="170.1" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="181.1" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="83.3" y1="164.1" x2="83.3" y2="170.1" stroke="#0f172a" stroke-width="1.8"/><text x="83.3" y="181.1" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−2</text><line x1="126.7" y1="164.1" x2="126.7" y2="170.1" stroke="#0f172a" stroke-width="1.8"/><text x="126.7" y="181.1" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−1</text><line x1="213.3" y1="164.1" x2="213.3" y2="170.1" stroke="#0f172a" stroke-width="1.8"/><text x="213.3" y="181.1" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="256.7" y1="164.1" x2="256.7" y2="170.1" stroke="#0f172a" stroke-width="1.8"/><text x="256.7" y="181.1" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="300" y1="164.1" x2="300" y2="170.1" stroke="#0f172a" stroke-width="1.8"/><text x="300" y="181.1" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="167" y1="121.4" x2="173" y2="121.4" stroke="#0f172a" stroke-width="1.8"/><text x="164" y="124.9" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="167" y1="75.7" x2="173" y2="75.7" stroke="#0f172a" stroke-width="1.8"/><text x="164" y="79.2" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="167" y1="30" x2="173" y2="30" stroke="#0f172a" stroke-width="1.8"/><text x="164" y="33.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><text x="310" y="160.1" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><text x="178" y="22" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (mA)</text><text x="164" y="180.1" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><path d="M40 167.1 L239.3 167.1" fill="none" stroke="#0f6e56" stroke-width="2.6"/><path d="M239.3 167.1 C242.2 162.6 245.1 159.8 248 153.4 C250.9 147 253.8 135.7 256.7 121.4 C259.6 107.2 262.4 78.8 265.3 57.4" fill="none" stroke="#0f6e56" stroke-width="2.6"/></svg>
:::

::: exemple Le test des deux points

1. Lampe : M (4 V ; 0,23 A) est sur la courbe, M′ (− 4 V ; − 0,23 A) aussi. Cela vaut pour chaque point : elle est symétrique.
2. LED : à + 2 V elle laisse passer 10 mA ; à − 2 V, rien. Elle est dissymétrique : elle a un sens de branchement.

:::

::: piege
**Erreur : juger la symétrie au seul passage par O.** La caractéristique de la LED passe par O et n'est pas symétrique.
:::

::: verifie À toi : le bon sens de branchement
Une LED protégée par un résistor brille dans un circuit ; une petite lampe brille dans un autre. On permute les deux bornes de chacune. Que voit-on ?

---

La LED s'éteint : elle est dissymétrique et ne laisse plus passer le courant. La lampe brille de la même façon : elle est symétrique.
:::

::: retenir
Symétrique : (U ; I) sur la courbe entraîne (− U ; − I) sur la courbe. Exemples : résistor, lampe à incandescence. Dissymétriques : diode, LED, pile.
:::

## ♨️ Dipôles actifs et dipôles passifs

Un résistor chauffe ; un moteur chauffe aussi, mais il tourne.
Que devient l'énergie électrique reçue ?

::: definition
**Actif, passif** — Un dipôle **passif** transforme toute l'énergie électrique mise en jeu en **énergie thermique** : il ne peut être qu'un récepteur. Un dipôle **actif** ne la transforme pas seulement en énergie thermique.
:::

Actifs : la pile (générateur), le moteur et l'électrolyseur (**récepteurs actifs**). Passifs : le résistor, la résistance chauffante, la lampe à incandescence, classée ainsi car sa lumière vient du filament chauffé.

::: figure Allures de U = f(I) : (1) pile, (2) électrolyseur, (3) résistor
<svg viewBox="0 0 340 210"><title>Trois caractéristiques U = f(I) : (1) droite décroissante partant de 6 V, (2) droite croissante partant de 2 V, (3) droite passant par O</title><line x1="40" y1="30" x2="40" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="86" y1="30" x2="86" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="132" y1="30" x2="132" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="178" y1="30" x2="178" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="224" y1="30" x2="224" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="270" y1="30" x2="270" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="150" x2="270" y2="150" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="110" x2="270" y2="110" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="70" x2="270" y2="70" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="30" x2="270" y2="30" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="190" x2="273" y2="190" stroke="#0f172a" stroke-width="1.4"/><polygon points="282,190 273,194 273,186" fill="#0f172a"/><line x1="40" y1="190" x2="40" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="40,18 44,27 36,27" fill="#0f172a"/><line x1="86" y1="187" x2="86" y2="193" stroke="#0f172a" stroke-width="1.8"/><text x="86" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,2</text><line x1="132" y1="187" x2="132" y2="193" stroke="#0f172a" stroke-width="1.8"/><text x="132" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,4</text><line x1="178" y1="187" x2="178" y2="193" stroke="#0f172a" stroke-width="1.8"/><text x="178" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,6</text><line x1="224" y1="187" x2="224" y2="193" stroke="#0f172a" stroke-width="1.8"/><text x="224" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,8</text><line x1="270" y1="187" x2="270" y2="193" stroke="#0f172a" stroke-width="1.8"/><text x="270" y="204" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="37" y1="150" x2="43" y2="150" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="153.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="37" y1="110" x2="43" y2="110" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="113.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="37" y1="70" x2="43" y2="70" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="73.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="37" y1="30" x2="43" y2="30" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="33.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><text x="280" y="183" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I (A)</text><text x="48" y="22" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><text x="34" y="203" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><path d="M40 70 L270 102" fill="none" stroke="#1d4ed8" stroke-width="2.6"/><path d="M40 150 L86 142.8" fill="none" stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"/><path d="M86 142.8 L270 114" fill="none" stroke="#b45309" stroke-width="2.6"/><path d="M40 190 L178 46" fill="none" stroke="#0f6e56" stroke-width="2.6"/><text x="276" y="106" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(1)</text><text x="276" y="118" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(2)</text><text x="186" y="48" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(3)</text></svg>
:::

::: exemple Reconnaître les trois allures

1. Pile : droite **décroissante**, tension non nulle à courant nul. Elle consomme elle-même une partie de l'énergie par effet Joule.
2. Électrolyseur : droite **croissante** dans son domaine de fonctionnement ; son prolongement (pointillés) ne passe pas par O. Aux très faibles intensités, la mesure s'écarte de cette droite.
3. Résistor : droite passant **par O**, dipôle passif et linéaire.

:::

::: piege
**Erreur : réserver le mot « actif » aux générateurs.** Un électrolyseur reçoit de l'énergie et il est actif : une partie sert à une réaction chimique.
:::

::: verifie À toi : le chargeur
Un accumulateur en charge reçoit de l'énergie électrique et la stocke sous forme chimique, en chauffant un peu. Comment le qualifier ?

---

C'est alors un récepteur actif : il ne transforme pas toute l'énergie reçue en chaleur.
:::

::: retenir
Passif : chaleur seulement. Actif : autre chose que la chaleur seule. Trois propriétés différentes : actif ou passif, symétrique ou non, linéaire ou non.
:::

## ⚡ La puissance électrique : signe et convention

Un dipôle peut recevoir de l'énergie électrique ou en céder au reste du circuit.
Comment le savoir par le calcul ?

::: definition
**Puissance** — On compte **positive** la puissance reçue (dipôle récepteur), **négative** la puissance cédée (dipôle générateur). Alors :

- convention récepteur : p = + u·i ;
- convention générateur : p = − u·i.

p en watts (W), u en volts, i en ampères.
:::

| Convention | Dipôle récepteur | Dipôle générateur |
| ---------- | ---------------- | ----------------- |
| récepteur  | u·i > 0          | u·i < 0           |
| générateur | u·i < 0          | u·i > 0           |

::: exemple Une pile de montre connectée

En convention générateur, u = 3,0 V et i = 20 mA.

1. p = − u·i = − 3,0 × 0,020 = − 0,060 W.
2. p < 0 : la pile est générateur, elle cède 60 mW.
3. En retournant la flèche de i (convention récepteur), i = − 20 mA et p = u·i = − 0,060 W : même puissance.

:::

::: piege
**Erreur : conclure sur le signe de u·i sans regarder la convention.** Un produit positif désigne un récepteur dans un cas et un générateur dans l'autre.
:::

::: verifie À toi : un ventilateur
En convention récepteur, u = − 5,0 V et i = − 0,30 A. Calcule p et conclus.

---

p = u·i = (− 5,0) × (− 0,30) = + 1,5 W : le ventilateur reçoit 1,5 W.
:::

::: retenir
p = + u·i en récepteur, − u·i en générateur ; p > 0 reçue, p < 0 cédée, quelle que soit la convention.
:::

## 🔄 Bilan dans un circuit série

Un même courant traverse tous les dipôles d'une boucle.
Que dire des puissances ?

::: definition
**Bilan** — On flèche tous les dipôles en convention récepteur avec le même i. La loi des mailles donne u₁ + u₂ + u₃ = 0, donc, en multipliant par i : p₁ + p₂ + p₃ = 0. La puissance **reçue** par les récepteurs égale la puissance **cédée** par les générateurs.
:::

::: figure Trois dipôles en série, tous en convention récepteur
<svg viewBox="0 0 340 210"><title>Circuit série de trois dipôles : i parcourt A, B, C puis revient à A ; chaque dipôle est fléché en convention récepteur</title><line x1="60" y1="45" x2="280" y2="45" stroke="#0f172a" stroke-width="1.8"/><line x1="280" y1="45" x2="280" y2="165" stroke="#0f172a" stroke-width="1.8"/><line x1="280" y1="165" x2="60" y2="165" stroke="#0f172a" stroke-width="1.8"/><line x1="60" y1="165" x2="60" y2="45" stroke="#0f172a" stroke-width="1.8"/><rect x="145" y="31" width="50" height="28" fill="#f1f5f9" stroke="#0f172a" stroke-width="2"/><text x="170" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D₁</text><rect x="255" y="91" width="50" height="28" fill="#f1f5f9" stroke="#0f172a" stroke-width="2"/><text x="280" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D₂</text><rect x="145" y="151" width="50" height="28" fill="#f1f5f9" stroke="#0f172a" stroke-width="2"/><text x="170" y="169" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D₃</text><circle cx="60" cy="45" r="3.5" fill="#0f172a"/><circle cx="280" cy="45" r="3.5" fill="#0f172a"/><circle cx="280" cy="165" r="3.5" fill="#0f172a"/><text x="50" y="39" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="290" y="39" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="290" y="179" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><line x1="89" y1="45" x2="102" y2="45" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="111,45 102,49 102,41" fill="#1d4ed8"/><text x="100" y="62" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="192" y1="23" x2="157" y2="23" stroke="#b45309" stroke-width="2.4"/><polygon points="148,23 157,19 157,27" fill="#b45309"/><text x="170" y="17" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₁</text><line x1="312" y1="127" x2="312" y2="92" stroke="#b45309" stroke-width="2.4"/><polygon points="312,83 316,92 308,92" fill="#b45309"/><text x="325" y="109" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₂</text><line x1="148" y1="187" x2="183" y2="187" stroke="#b45309" stroke-width="2.4"/><polygon points="192,187 183,191 183,183" fill="#b45309"/><text x="170" y="203" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u₃</text></svg>
:::

::: exemple Trouver la tension manquante

Valeurs d'illustration : i = 0,20 A, u₁ = − 12 V, u₂ = 7,0 V.

1. u₃ = − (u₁ + u₂) = 5,0 V.
2. p₁ = − 2,4 W (générateur), p₂ = + 1,4 W, p₃ = + 1,0 W.
3. Reçu : 1,4 + 1,0 = 2,4 W, égal à la puissance cédée.

:::

::: piege
**Erreur : additionner des tensions fléchées au hasard.** u_BA doit d'abord être remplacée par − u_AB pour suivre le sens de parcours de la maille.
:::

::: verifie À toi : deux dipôles seuls
Deux dipôles forment à eux seuls une boucle ; le premier cède 4,5 W. Que reçoit le second ?

---

4,5 W : p₁ + p₂ = 0, avec p₁ = − 4,5 W.
:::

::: retenir
Dans une boucle, la somme algébrique des puissances est nulle.
:::

> 🏆 Tu sais flécher un dipôle, lire sa caractéristique et dire qui donne et qui reçoit l'énergie. Au chapitre suivant, tu modéliseras les générateurs.
