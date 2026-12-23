# ⚡ Mouvement dans un champ électrique uniforme — accélérer et dévier des particules

> 💡 «Une tension entre deux plaques suffit pour lancer un électron à des milliers de kilomètres par seconde, puis pour le guider jusqu'au point voulu d'un écran.»

Comment un oscilloscope dessine-t-il une tension avec des électrons ? Il faut les accélérer, puis les dévier. Ce chapitre suit ce trajet en huit notions : l'accélération d'une particule chargée, le travail de la force électrique, la différence de potentiel, le lien entre tension et champ, l'accélération entre deux plaques, la déviation, l'arrivée sur l'écran et l'oscilloscope. Tu auras besoin du champ uniforme, de la cinématique, de la deuxième loi de Newton et du théorème de l'énergie cinétique.

Partout, le référentiel terrestre est supposé galiléen, e = 1,6·10⁻¹⁹ C, masse de l'électron 9,1·10⁻³¹ kg, masse du proton 1,67·10⁻²⁷ kg et g = 9,8 m/s². La notation E désigne la valeur ‖E⃗‖ du champ.

## ⚖️ Poids négligeable et accélération d'une particule

Entre les plaques d'un tube à vide règne un champ uniforme de valeur 3,0·10⁴ V/m. Un électron s'y trouve (valeurs d'illustration).
Il subit son poids et une force électrique : faut-il tenir compte des deux pour prévoir son mouvement ?

::: propriete
**Accélération dans un champ électrique uniforme** — La particule subit son poids P⃗ = m g⃗ et la force électrique F⃗ = q E⃗. Quand le poids est négligeable devant F⃗, la deuxième loi de Newton donne q E⃗ = m a⃗ :

$$ a⃗ = (q / m) E⃗ $$

Le vecteur accélération est constant, colinéaire à E⃗ : de même sens que E⃗ si q > 0, de sens contraire si q < 0. Sa valeur est a = |q| E / m.
:::

::: figure Champ E dirigé vers le haut entre deux plaques : sur un électron, de charge négative, la force F est dirigée vers le bas
<svg viewBox="0 0 340 196"><title>Électron entre deux plaques horizontales : le champ E pointe de la plaque positive du bas vers la plaque négative du haut, la force électrique F est dirigée vers le bas</title><line x1="50.0" y1="30.0" x2="290.0" y2="30.0" stroke="#0f172a" stroke-width="5"/><line x1="50.0" y1="170.0" x2="290.0" y2="170.0" stroke="#0f172a" stroke-width="5"/><text x="56.0" y="22.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">plaque (P₁) −</text><text x="56.0" y="188.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">plaque (P₂) +</text><line x1="90.0" y1="160.0" x2="90.0" y2="50.0" stroke="#94a3b8" stroke-width="1.6"/><polygon points="90.0,42.0 93.6,50.0 86.4,50.0" fill="#94a3b8"/><line x1="250.0" y1="160.0" x2="250.0" y2="50.0" stroke="#94a3b8" stroke-width="1.6"/><polygon points="250.0,42.0 253.6,50.0 246.4,50.0" fill="#94a3b8"/><text x="262.0" y="62.0" text-anchor="start" font-size="13" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⃗</text><circle cx="170.0" cy="95.0" r="7" fill="#1d4ed8"/><text x="186.0" y="92.0" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">électron</text><line x1="170.0" y1="102.0" x2="170.0" y2="144.0" stroke="#b91c1c" stroke-width="2.8"/><polygon points="170.0,152.0 166.4,144.0 173.6,144.0" fill="#b91c1c"/><text x="182.0" y="142.0" text-anchor="start" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F⃗</text></svg>
:::

Sur la figure, F⃗ est opposée à E⃗ parce que la charge de l'électron est négative.

::: exemple Comparer les forces, puis calculer l'accélération

1. Force électrique, avec la valeur absolue de la charge : F = e E = 1,6·10⁻¹⁹ × 3,0·10⁴ = 4,8·10⁻¹⁵ N.
2. Poids, pour le comparer : P = m g = 9,1·10⁻³¹ × 9,8 = 8,9·10⁻³⁰ N.
3. Rapport, qui décide : P / F = 1,9·10⁻¹⁵. Le poids est donc négligeable.
4. Accélération, puisqu'il ne reste que F⃗ : a = F / m = 4,8·10⁻¹⁵ / 9,1·10⁻³¹ = 5,3·10¹⁵ m/s².

:::

::: piege
**Erreur : supprimer le poids sans calcul, pour n'importe quel objet chargé.** La petitesse ne suffit pas : on compare P à F. Pour une gouttelette de masse 4,9·10⁻¹⁵ kg immobile dans ce même champ, c'est le poids qui est compensé par la force électrique : |q| E = m g, donc |q| = 4,9·10⁻¹⁵ × 9,8 / 3,0·10⁴ = 1,6·10⁻¹⁸ C, soit 10 fois e.
:::

::: propriete
**Ce qu'il faut savoir** — À champ égal, a dépend du rapport |q| / m de la particule. Cas limite : une particule neutre (q = 0) ne subit aucune force électrique ; elle n'est ni accélérée ni déviée par le champ.
:::

::: verifie
Un noyau d'hélium (q = +2e, m = 6,64·10⁻²⁷ kg) est placé dans le même champ de 3,0·10⁴ V/m. Quelle est la valeur de son accélération ?

---

a = 2e E / m = 3,2·10⁻¹⁹ × 3,0·10⁴ / 6,64·10⁻²⁷ = 1,4·10¹² m/s², dans le sens de E⃗ car la charge est positive.
:::

::: retenir
Poids négligeable : a⃗ = (q/m) E⃗, constante et colinéaire au champ.
:::

## 🛤️ Le travail de la force électrique

Deux plaques verticales créent un champ uniforme de 3,0·10⁴ V/m. Une charge q = +2e va d'un point A à un point B situé 2,0 cm plus loin dans le sens du champ et 3,5 cm plus haut (valeurs d'illustration).
Le travail de la force électrique dépend-il du chemin choisi ?

::: definition
**Travail élémentaire et travail de A à B** — Sur un déplacement très petit δl⃗, assimilé à un segment, la force F⃗ effectue le travail élémentaire δW = F⃗ · δl⃗. Dans un champ uniforme, F⃗ = q E⃗ est la même partout ; en additionnant les travaux élémentaires, les δl⃗ mis bout à bout donnent AB⃗ :

$$ W_A→B(F⃗) = q E⃗ · AB⃗ $$

Ce travail, en joule, ne dépend pas du chemin suivi, seulement des points A et B.
:::

::: figure Deux trajets de A à B : la courbe (C₁), découpée en petits déplacements δl, et le segment (C₂) ; le travail est le même
<svg viewBox="0 0 340 196"><title>Deux chemins de A à B entre deux plaques verticales : un trajet courbe C1, découpé en petits déplacements, et un trajet droit C2 ; les points A et B sont séparés de 2,0 cm suivant le champ</title><line x1="50.0" y1="25.0" x2="50.0" y2="185.0" stroke="#0f172a" stroke-width="5"/><line x1="290.0" y1="25.0" x2="290.0" y2="185.0" stroke="#0f172a" stroke-width="5"/><text x="50.0" y="17.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁) +</text><text x="290.0" y="17.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂) −</text><line x1="62.0" y1="40.0" x2="271.0" y2="40.0" stroke="#94a3b8" stroke-width="1.4"/><polygon points="278.0,40.0 271.0,43.1 271.0,36.9" fill="#94a3b8"/><line x1="62.0" y1="178.0" x2="271.0" y2="178.0" stroke="#94a3b8" stroke-width="1.4"/><polygon points="278.0,178.0 271.0,181.2 271.0,174.8" fill="#94a3b8"/><text x="170.0" y="33.0" text-anchor="middle" font-size="13" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⃗</text><polyline points="110.0,140.0 108.5,134.0 107.4,128.6 106.9,123.8 106.9,119.5 107.3,115.9 108.1,112.7 109.3,110.0 111.0,107.8 112.9,105.9 115.2,104.5 117.9,103.3 120.8,102.5 124.0,102.0 127.4,101.7 131.1,101.6 135.0,101.7 139.0,101.9 143.2,102.3 147.5,102.7 152.0,103.1 156.5,103.6 161.2,104.0 165.8,104.4 170.5,104.7 175.2,104.9 179.8,104.9 184.4,104.7 189.0,104.3 193.4,103.7 197.8,102.7 202.0,101.5 206.0,99.8 209.9,97.8 213.5,95.4 217.0,92.5 220.2,89.1 223.1,85.2 225.7,80.7 228.0,75.7 230.0,70.0" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linejoin="round"/><line x1="108.1" y1="112.7" x2="113.5" y2="107.5" stroke="#0f172a" stroke-width="2.4"/><polygon points="117.9,103.3 115.4,109.4 111.7,105.5" fill="#0f172a"/><line x1="135.0" y1="101.7" x2="150.6" y2="103.1" stroke="#0f172a" stroke-width="2.4"/><polygon points="156.5,103.6 150.3,105.8 150.8,100.4" fill="#0f172a"/><line x1="189.0" y1="104.3" x2="204.1" y2="99.6" stroke="#0f172a" stroke-width="2.4"/><polygon points="209.9,97.8 204.9,102.2 203.3,97.0" fill="#0f172a"/><line x1="110.0" y1="140.0" x2="230.0" y2="70.0" stroke="#0f6e56" stroke-width="2.4" stroke-dasharray="6 3"/><line x1="110.0" y1="160.0" x2="230.0" y2="160.0" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="230.0" y1="160.0" x2="230.0" y2="70.0" stroke="#0f172a" stroke-width="1.0" stroke-dasharray="4 3"/><line x1="110.0" y1="140.0" x2="110.0" y2="164.0" stroke="#0f172a" stroke-width="1.0" stroke-dasharray="4 3"/><text x="170.0" y="174.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x_B − x_A = 2,0 cm</text><circle cx="110.0" cy="140.0" r="4" fill="#0f172a"/><circle cx="230.0" cy="70.0" r="4" fill="#0f172a"/><text x="100.0" y="150.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="241.0" y="66.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="97.0" y="104.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">δl⃗</text><text x="186.0" y="122.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C₂)</text><text x="150.0" y="93.0" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C₁)</text></svg>
:::

Sur la figure, les deux trajets ont le même vecteur AB⃗ : le produit E⃗ · AB⃗ vaut E (x_B − x_A), avec l'axe (Ox) dirigé comme E⃗.

::: exemple Calculer le travail de A à B

1. Poser le produit scalaire : W = q E (x_B − x_A), car le déplacement vertical est perpendiculaire à E⃗ et ne compte pas.
2. Convertir en mètres : x_B − x_A = 2,0·10⁻² m.
3. Calculer : W = 3,2·10⁻¹⁹ × 3,0·10⁴ × 2,0·10⁻² = 1,9·10⁻¹⁶ J.
4. Lire le signe : W > 0, le travail est moteur, la force aide ce déplacement.

:::

::: piege
**Erreur : multiplier la force par la longueur du trajet.** La longueur de la courbe (C₁), ou même celle du segment AB (environ 4,0 cm), ne convient pas : seul le déplacement le long du champ entre dans le produit scalaire.
:::

::: propriete
**Ce qu'il faut savoir** — W > 0 (moteur), W < 0 (résistant) ou W = 0. Cas limite : entre deux points d'un même plan perpendiculaire au champ, le travail est nul.
:::

::: verifie
Dans le même champ, un électron fait le trajet inverse, de B vers A. Quel est le travail de la force électrique ?

---

W = q E⃗ · BA⃗, avec q = −e et un déplacement de 2,0 cm en sens contraire du champ : W = (−1,6·10⁻¹⁹) × 3,0·10⁴ × (−2,0·10⁻²) = +9,6·10⁻¹⁷ J.
:::

::: retenir
Champ uniforme : W_A→B(F⃗) = q E⃗ · AB⃗, indépendant du chemin.
:::

## 🔋 Potentiel, différence de potentiel et électron-volt

Le produit E⃗ · AB⃗ ne dépend que de A et de B : dans l'exemple précédent, il vaut 3,0·10⁴ × 2,0·10⁻² = 600.
Peut-on attacher à chaque point un nombre dont la différence redonne ces 600 ?

::: definition
**Potentiel et tension** — Dans un champ uniforme, le potentiel d'un point M est V_M = −E⃗ · OM⃗, où O est l'origine choisie ; il s'exprime en volt (V). La différence de potentiel, ou tension, entre A et B est :

$$ U_AB = V_A − V_B = E⃗ · AB⃗ $$

Le travail de la force électrique s'écrit alors :

$$ W_A→B(F⃗) = q (V_A − V_B) = q U_AB $$
:::

Cette dernière expression reste valable dans un champ électrique quelconque, non uniforme : le travail ne dépend que des potentiels du départ et de l'arrivée.

Le travail d'une particule est minuscule en joules. On emploie l'**électron-volt** : 1 eV = 1,6·10⁻¹⁹ J, énergie du travail sur une charge e pour une tension de 1 V.

::: exemple Retrouver le travail avec les potentiels

1. Tension entre les deux points de l'exemple : U_AB = 600 V, donc V_A dépasse V_B de 600 V.
2. Travail en joules : W = q U_AB = 3,2·10⁻¹⁹ × 600 = 1,9·10⁻¹⁶ J, comme avec le produit scalaire.
3. Travail en électron-volts : la charge vaut 2e, donc W = 2 × 600 = 1200 eV.

:::

::: piege
**Erreur : écrire W = q (V_B − V_A).** La variation d'une grandeur se calcule « arrivée moins départ », mais le travail électrique est q (V_A − V_B), potentiel de départ moins potentiel d'arrivée. Pour passer des joules aux électron-volts, on divise par 1,6·10⁻¹⁹.
:::

::: propriete
**Ce qu'il faut savoir** — Le travail est moteur quand q et U_AB ont le même signe. Changer l'origine O ajoute la même constante à tous les potentiels : les tensions ne changent pas. Cas limite : si V_A = V_B, le travail est nul.
:::

::: verifie
Un proton va d'un point au potentiel 250 V à un point au potentiel 400 V. Quel est le travail de la force électrique, en eV puis en joules ?

---

U_AB = 250 − 400 = −150 V et q = +e : W = −150 eV = −150 × 1,6·10⁻¹⁹ = −2,4·10⁻¹⁷ J. Le travail est résistant.
:::

::: retenir
W_A→B = q (V_A − V_B) ; U_AB = V_A − V_B = E⃗ · AB⃗ ; 1 eV = 1,6·10⁻¹⁹ J.
:::

## 📏 Tension, valeur et sens du champ

Les deux plaques de l'exemple sont distantes de d = 4,0 cm ; on applique entre elles U = V(P₁) − V(P₂) = 1200 V (valeurs d'illustration).
Comment retrouver le champ à partir de ces deux données ?

::: propriete
**Champ entre deux plaques** — Pour des points A et B d'abscisses x_A et x_B sur un axe perpendiculaire aux plaques :

$$ E = |U_AB| / |x_B − x_A| $$

Avec les deux plaques elles-mêmes : E = |U| / d, en V/m. Le champ E⃗ est dirigé dans le sens des **potentiels décroissants**.
:::

::: figure Potentiel entre les plaques : il décroît de 1200 V sur (P₁), en x = 0, à 0 V sur (P₂), en x = 4 cm ; A est à 900 V et B à 300 V
<svg viewBox="0 0 340 212"><title>Potentiel entre les plaques en fonction de la distance x à la plaque positive : il décroît de 1200 V en x = 0 à 0 V en x = 4 cm ; A est à 900 V et B à 300 V ; le champ E pointe vers les x croissants</title><line x1="60.0" y1="175.0" x2="314.0" y2="175.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="322.0,175.0 314.0,178.6 314.0,171.4" fill="#0f172a"/><line x1="60.0" y1="175.0" x2="60.0" y2="30.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="60.0,22.0 63.6,30.0 56.4,30.0" fill="#0f172a"/><line x1="120.0" y1="175.0" x2="120.0" y2="179.0" stroke="#0f172a" stroke-width="1.6"/><text x="120.0" y="192.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="180.0" y1="175.0" x2="180.0" y2="179.0" stroke="#0f172a" stroke-width="1.6"/><text x="180.0" y="192.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="240.0" y1="175.0" x2="240.0" y2="179.0" stroke="#0f172a" stroke-width="1.6"/><text x="240.0" y="192.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="300.0" y1="175.0" x2="300.0" y2="179.0" stroke="#0f172a" stroke-width="1.6"/><text x="300.0" y="192.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><text x="60.0" y="192.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="52.0" y="146.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">300</text><line x1="56.0" y1="142.0" x2="60.0" y2="142.0" stroke="#0f172a" stroke-width="1.6"/><text x="52.0" y="80.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">900</text><line x1="56.0" y1="76.0" x2="60.0" y2="76.0" stroke="#0f172a" stroke-width="1.6"/><text x="52.0" y="47.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1200</text><line x1="56.0" y1="43.0" x2="60.0" y2="43.0" stroke="#0f172a" stroke-width="1.6"/><line x1="60.0" y1="43.0" x2="300.0" y2="175.0" stroke="#0f6e56" stroke-width="2.8"/><line x1="120.0" y1="175.0" x2="120.0" y2="76.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60.0" y1="76.0" x2="120.0" y2="76.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="120.0" cy="76.0" r="4.2" fill="#0f6e56"/><text x="130.0" y="70.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="240.0" y1="175.0" x2="240.0" y2="142.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60.0" y1="142.0" x2="240.0" y2="142.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="240.0" cy="142.0" r="4.2" fill="#0f6e56"/><text x="250.0" y="136.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="322.0" y="206.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (cm)</text><text x="68.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">V (V)</text><line x1="190.0" y1="36.0" x2="254.0" y2="36.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="262.0,36.0 254.0,39.6 254.0,32.4" fill="#1d4ed8"/><text x="276.0" y="40.0" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⃗</text></svg>
:::

Sur la figure, la droite descend : E⃗ pointe vers les x croissants, de (P₁) vers (P₂), et la pente vaut 1200 V pour 4 cm.

::: exemple Champ entre les plaques et tension entre deux points

1. Distance en mètres : d = 4,0·10⁻² m.
2. Valeur du champ : E = 1200 / 4,0·10⁻² = 3,0·10⁴ V/m.
3. Sens : V(P₁) > V(P₂), donc E⃗ va de (P₁) vers (P₂).
4. Contrôle entre A (x = 1,0 cm) et B (x = 3,0 cm) : U_AB = E (x_B − x_A) = 3,0·10⁴ × 2,0·10⁻² = 600 V, c'est bien 900 − 300.

:::

::: piege
**Erreur : laisser la distance en centimètres.** 1200 / 4,0 = 300 est une valeur en V/cm ; la lire en V/m donne un champ 100 fois trop faible.
:::

::: propriete
**Ce qu'il faut savoir** — Le champ uniforme a la même valeur en tout point entre les plaques, mais le potentiel, lui, varie d'un point à l'autre. Cas limite : deux points d'un même plan parallèle aux plaques ont le même potentiel.
:::

::: verifie
Deux plaques distantes de 2,5 cm sont sous une tension de 500 V, la plaque de gauche étant au potentiel le plus bas. Donne la valeur et le sens du champ.

---

E = 500 / 2,5·10⁻² = 2,0·10⁴ V/m. Le champ va vers les potentiels décroissants : de la plaque de droite vers la plaque de gauche.
:::

::: retenir
E = |U| / d ; E⃗ est dirigé vers les potentiels décroissants.
:::

## 🚀 Accélérer une particule : vitesse de sortie et canon à électrons

Un proton est déposé sans vitesse à l'orifice O₁ de la plaque (P₁) du même dispositif (d = 4,0 cm, U = 1200 V) et sort par l'orifice O₂ de la plaque (P₂), la droite O₁O₂ étant parallèle à E⃗.
À quelle vitesse sort-il ?

::: propriete
**Champ accélérateur** — Si q et U = V(P₁) − V(P₂) ont le même signe, le travail de la force électrique de (P₁) vers (P₂) est moteur. Partie du repos, la particule a un mouvement rectiligne uniformément accéléré, avec a = |q| |U| / (m d). Le théorème de l'énergie cinétique donne ½ m v² − 0 = |q| |U|, donc à la sortie :

$$ v = √(2 |q| |U| / m) $$

La vitesse de sortie est proportionnelle à la racine carrée de la tension accélératrice ; elle ne dépend pas de d.
:::

::: exemple Vitesse de sortie par deux méthodes

1. Cinématique : a = qU / (md) = 1,6·10⁻¹⁹ × 1200 / (1,67·10⁻²⁷ × 4,0·10⁻²) = 2,87·10¹² m/s².
2. Relation v² − 0 = 2 a d, puisque la vitesse initiale est nulle : v² = 2 × 2,87·10¹² × 4,0·10⁻² = 2,30·10¹¹, donc v = 4,8·10⁵ m/s.
3. Énergie : v = √(2 × 1,6·10⁻¹⁹ × 1200 / 1,67·10⁻²⁷) = 4,8·10⁵ m/s, le même résultat en une ligne.
4. Durée : v = a t donne t = 4,8·10⁵ / 2,87·10¹² = 1,7·10⁻⁷ s.

:::

Le **canon à électrons** emploie ce principe dans une ampoule sous vide. Un filament chauffé extrait les électrons de la cathode (C) avec une vitesse pratiquement nulle. La grille (G) règle leur débit, donc la luminosité du spot ; l'électrode (F) focalise le faisceau et poursuit l'accélération ; l'anode (A) l'achève. Les électrons sortent avec la même vitesse : le faisceau est **homocinétique**.

::: figure Canon à électrons : les tensions successives 100 V, 1000 V et 900 V s'ajoutent pour donner U_AC = 2000 V
<svg viewBox="0 0 350 212"><title>Canon à électrons : filament, cathode C, grille G, électrode de focalisation F et anode A percées sur le même axe ; tensions U_GC = 100 V, U_FG = 1000 V, U_AF = 900 V, soit U_AC = 2000 V</title><polyline points="22.0,70.0 32.0,80.0 20.0,90.0 32.0,100.0 20.0,110.0 30.0,118.0" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round"/><line x1="60.0" y1="45.0" x2="60.0" y2="86.0" stroke="#0f172a" stroke-width="5"/><line x1="60.0" y1="104.0" x2="60.0" y2="145.0" stroke="#0f172a" stroke-width="5"/><text x="60.0" y="37.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text><line x1="125.0" y1="45.0" x2="125.0" y2="86.0" stroke="#0f172a" stroke-width="5"/><line x1="125.0" y1="104.0" x2="125.0" y2="145.0" stroke="#0f172a" stroke-width="5"/><text x="125.0" y="37.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(G)</text><line x1="205.0" y1="45.0" x2="205.0" y2="86.0" stroke="#0f172a" stroke-width="5"/><line x1="205.0" y1="104.0" x2="205.0" y2="145.0" stroke="#0f172a" stroke-width="5"/><text x="205.0" y="37.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(F)</text><line x1="290.0" y1="45.0" x2="290.0" y2="86.0" stroke="#0f172a" stroke-width="5"/><line x1="290.0" y1="104.0" x2="290.0" y2="145.0" stroke="#0f172a" stroke-width="5"/><text x="290.0" y="37.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(A)</text><line x1="38.0" y1="95.0" x2="338.0" y2="95.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="215.0" y1="95.0" x2="321.0" y2="95.0" stroke="#0f6e56" stroke-width="2.8"/><polygon points="330.0,95.0 321.0,99.0 321.0,91.0" fill="#0f6e56"/><text x="26.0" y="140.0" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">filament</text><text x="344.0" y="72.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">faisceau</text><line x1="60.0" y1="158.0" x2="125.0" y2="158.0" stroke="#0f172a" stroke-width="1.6"/><line x1="60.0" y1="152.0" x2="60.0" y2="164.0" stroke="#0f172a" stroke-width="1.6"/><line x1="125.0" y1="152.0" x2="125.0" y2="164.0" stroke="#0f172a" stroke-width="1.6"/><text x="92.5" y="172.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100 V</text><line x1="125.0" y1="158.0" x2="205.0" y2="158.0" stroke="#0f172a" stroke-width="1.6"/><line x1="125.0" y1="152.0" x2="125.0" y2="164.0" stroke="#0f172a" stroke-width="1.6"/><line x1="205.0" y1="152.0" x2="205.0" y2="164.0" stroke="#0f172a" stroke-width="1.6"/><text x="165.0" y="172.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1000 V</text><line x1="205.0" y1="158.0" x2="290.0" y2="158.0" stroke="#0f172a" stroke-width="1.6"/><line x1="205.0" y1="152.0" x2="205.0" y2="164.0" stroke="#0f172a" stroke-width="1.6"/><line x1="290.0" y1="152.0" x2="290.0" y2="164.0" stroke="#0f172a" stroke-width="1.6"/><text x="247.5" y="172.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">900 V</text><line x1="60.0" y1="190.0" x2="290.0" y2="190.0" stroke="#0f172a" stroke-width="1.6"/><line x1="60.0" y1="184.0" x2="60.0" y2="196.0" stroke="#0f172a" stroke-width="1.6"/><line x1="290.0" y1="184.0" x2="290.0" y2="196.0" stroke="#0f172a" stroke-width="1.6"/><text x="175.0" y="206.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U_AC = 2000 V</text></svg>
:::

Sur la figure, les trois tensions s'additionnent : la vitesse finale ne dépend que de U_AC, soit v = √(2e U_AC / m) = 2,65·10⁷ m/s.

::: piege
**Erreur : additionner les vitesses de deux accélérations successives.** Ce sont les travaux, donc les énergies cinétiques, qui s'ajoutent : après deux tensions U₁ et U₂ de même effet, ½ m v² = e (U₁ + U₂), et non v = v₁ + v₂.
:::

::: methode
**Choisir la voie** — Pour une vitesse, le théorème de l'énergie cinétique suffit. Pour une durée ou une position à une date donnée, on passe par a puis par les équations horaires. Cas limite : sans tension, la vitesse ne change pas.
:::

::: verifie
Sous 1200 V, des protons partis du repos sortent à 4,8·10⁵ m/s. Quelle vitesse auraient-ils sous 4800 V ?

---

v est proportionnelle à √U : la tension est multipliée par 4, la vitesse par √4 = 2, soit 9,6·10⁵ m/s.
:::

::: retenir
Accélération depuis le repos : ½ m v² = |q| |U| ; q et U = V(départ) − V(arrivée) de même signe.
:::

## 🎯 Dévier un faisceau : la trajectoire parabolique

Des électrons entrent en O avec v₀ = 2,0·10⁷ m/s, parallèlement à deux plaques horizontales de longueur ℓ = 6,0 cm, distantes de d = 2,0 cm, sous U = 91 V, la plaque du haut étant positive (valeurs d'illustration).
Quelle courbe décrivent-ils, et de combien montent-ils ?

::: propriete
**Équations du mouvement** — Pour des électrons, avec l'axe (Ox) suivant v⃗₀ et l'axe (Oy) dirigé dans le sens de la force, le poids étant négligé : a_x = 0 et a_y = e E / m = e U / (m d), de vitesse initiale (v₀ ; 0). Donc v_x = v₀, v_y = a_y t, puis x = v₀ t et y = ½ a_y t². En éliminant t :

$$ y = e U x² / (2 m d v₀²) $$

La trajectoire est un arc de parabole, contenu dans le plan formé par v⃗₀ et E⃗.
:::

::: figure L'électron est dévié vers la plaque positive ; l'ordonnée y est dessinée à une échelle agrandie par rapport à x
<svg viewBox="0 0 360 212"><title>Électron entrant en O entre deux plaques horizontales avec une vitesse parallèle aux plaques : le champ pointe vers le bas, la trajectoire est un arc de parabole montant jusqu'au point A, à 3,6 mm au-dessus de l'axe après 6,0 cm</title><line x1="50.0" y1="50.0" x2="290.0" y2="50.0" stroke="#0f172a" stroke-width="5"/><line x1="50.0" y1="170.0" x2="290.0" y2="170.0" stroke="#0f172a" stroke-width="5"/><text x="54.0" y="41.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁) +</text><text x="54.0" y="188.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂) −</text><line x1="20.0" y1="110.0" x2="314.0" y2="110.0" stroke="#94a3b8" stroke-width="1.4"/><polygon points="322.0,110.0 314.0,113.6 314.0,106.4" fill="#94a3b8"/><text x="322.0" y="126.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><line x1="50.0" y1="110.0" x2="50.0" y2="36.0" stroke="#94a3b8" stroke-width="1.4"/><polygon points="50.0,28.0 53.6,36.0 46.4,36.0" fill="#94a3b8"/><text x="40.0" y="34.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="50.0,110.0 54.0,110.0 58.0,110.0 62.0,109.9 66.0,109.9 70.0,109.8 74.0,109.8 78.0,109.7 82.0,109.6 86.0,109.5 90.0,109.4 94.0,109.3 98.0,109.1 102.0,109.0 106.0,108.8 110.0,108.7 114.0,108.5 118.0,108.3 122.0,108.1 126.0,107.8 130.0,107.6 134.0,107.4 138.0,107.1 142.0,106.8 146.0,106.5 150.0,106.2 154.0,105.9 158.0,105.6 162.0,105.3 166.0,105.0 170.0,104.6 174.0,104.2 178.0,103.9 182.0,103.5 186.0,103.1 190.0,102.7 194.0,102.2 198.0,101.8 202.0,101.3 206.0,100.9 210.0,100.4 214.0,99.9 218.0,99.4 222.0,98.9 226.0,98.4 230.0,97.8 234.0,97.3 238.0,96.7 242.0,96.2 246.0,95.6 250.0,95.0 254.0,94.4 258.0,93.8 262.0,93.1 266.0,92.5 270.0,91.8 274.0,91.2 278.0,90.5 282.0,89.8 286.0,89.1 290.0,88.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><line x1="14.0" y1="110.0" x2="40.0" y2="110.0" stroke="#0f172a" stroke-width="2.4"/><polygon points="48.0,110.0 40.0,113.6 40.0,106.4" fill="#0f172a"/><text x="26.0" y="100.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v⃗₀</text><circle cx="50.0" cy="110.0" r="4" fill="#0f172a"/><text x="42.0" y="126.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="290.0" cy="88.4" r="4.4" fill="#0f6e56"/><text x="302.0" y="86.4" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="150.0" y1="66.0" x2="150.0" y2="84.0" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="150.0,92.0 146.4,84.0 153.6,84.0" fill="#1d4ed8"/><text x="162.0" y="82.0" text-anchor="start" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⃗</text><line x1="290.0" y1="110.0" x2="290.0" y2="88.4" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="3 3"/><text x="293.0" y="103.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3,6 mm</text><line x1="50.0" y1="192.0" x2="290.0" y2="192.0" stroke="#0f172a" stroke-width="1.6"/><line x1="50.0" y1="186.0" x2="50.0" y2="198.0" stroke="#0f172a" stroke-width="1.6"/><line x1="290.0" y1="186.0" x2="290.0" y2="198.0" stroke="#0f172a" stroke-width="1.6"/><text x="170.0" y="207.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ = 6,0 cm</text><line x1="336.0" y1="50.0" x2="336.0" y2="170.0" stroke="#0f172a" stroke-width="1.6"/><line x1="330.0" y1="50.0" x2="342.0" y2="50.0" stroke="#0f172a" stroke-width="1.6"/><line x1="330.0" y1="170.0" x2="342.0" y2="170.0" stroke="#0f172a" stroke-width="1.6"/><text x="345.0" y="104.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text></svg>
:::

Sur la figure, E⃗ pointe vers le bas, donc la force sur l'électron, et la courbure, vont vers le haut.

::: exemple Position à la sortie des plaques

1. Accélération : a_y = 1,6·10⁻¹⁹ × 91 / (9,1·10⁻³¹ × 2,0·10⁻²) = 8,0·10¹⁴ m/s².
2. Durée de traversée, donnée par le mouvement uniforme suivant x : t = ℓ / v₀ = 6,0·10⁻² / 2,0·10⁷ = 3,0·10⁻⁹ s.
3. Ordonnée de sortie : y_A = ½ × 8,0·10¹⁴ × (3,0·10⁻⁹)² = 3,6·10⁻³ m, soit 3,6 mm.
4. Contrôle : 3,6 mm < d/2 = 10 mm, le faisceau sort sans toucher la plaque.

:::

Si la vitesse d'entrée fait un angle β avec (Ox), inclinée à l'opposé de l'accélération a⃗ de valeur a, les conditions initiales deviennent (v₀ cos β ; v₀ sin β) et l'équation est y = −a x² / (2 v₀² cos² β) + x tan β.

::: figure Vitesse d'entrée inclinée de 5° vers le haut, accélération de 8,0·10¹⁴ m/s² vers le bas
<svg viewBox="0 0 350 154"><title>Électron lancé avec une vitesse inclinée vers le haut alors que son accélération a est dirigée vers le bas : la trajectoire monte jusqu'au sommet S, à 1,9 mm, puis redescend (angle agrandi par l'échelle verticale)</title><line x1="20.0" y1="130.0" x2="327.0" y2="130.0" stroke="#94a3b8" stroke-width="1.4"/><polygon points="335.0,130.0 327.0,133.6 327.0,126.4" fill="#94a3b8"/><text x="335.0" y="146.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><line x1="40.0" y1="130.0" x2="40.0" y2="38.0" stroke="#94a3b8" stroke-width="1.4"/><polygon points="40.0,30.0 43.6,38.0 36.4,38.0" fill="#94a3b8"/><text x="30.0" y="36.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="40.0,130.0 44.5,127.4 49.0,124.9 53.5,122.4 58.0,120.0 62.5,117.6 67.0,115.3 71.5,113.1 76.0,110.9 80.5,108.8 85.0,106.8 89.5,104.8 94.0,102.9 98.5,101.0 103.0,99.2 107.5,97.4 112.0,95.7 116.5,94.1 121.0,92.6 125.5,91.0 130.0,89.6 134.5,88.2 139.0,86.9 143.5,85.6 148.0,84.4 152.5,83.3 157.0,82.2 161.5,81.2 166.0,80.2 170.5,79.3 175.0,78.5 179.5,77.7 184.0,77.0 188.5,76.3 193.0,75.7 197.5,75.2 202.0,74.7 206.5,74.3 211.0,73.9 215.5,73.6 220.0,73.4 224.5,73.2 229.0,73.1 233.5,73.0 238.0,73.0 242.5,73.1 247.0,73.2 251.5,73.4 256.0,73.7 260.5,74.0 265.0,74.3 269.5,74.8 274.0,75.3 278.5,75.8 283.0,76.4 287.5,77.1 292.0,77.8 296.5,78.6 301.0,79.5 305.5,80.4 310.0,81.3" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><circle cx="40.0" cy="130.0" r="4" fill="#0f172a"/><text x="32.0" y="146.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="40.0" y1="130.0" x2="103.1" y2="93.2" stroke="#0f172a" stroke-width="2.4"/><polygon points="110.0,89.2 104.9,96.3 101.3,90.1" fill="#0f172a"/><text x="92.0" y="86.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v⃗₀</text><circle cx="235.4" cy="73.0" r="4.2" fill="#0f6e56"/><text x="235.4" y="63.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="235.4" y1="130.0" x2="235.4" y2="73.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="241.4" y="112.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,9 mm</text><line x1="290.0" y1="40.0" x2="290.0" y2="72.0" stroke="#b91c1c" stroke-width="2.4"/><polygon points="290.0,80.0 286.4,72.0 293.6,72.0" fill="#b91c1c"/><text x="300.0" y="64.0" text-anchor="start" font-size="13" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">a⃗</text></svg>
:::

Sur la figure, au sommet S, v_y = 0 : avec v₀ = 2,0·10⁷ m/s, la hauteur atteinte est v₀² sin² β / (2a) = 1,9 mm.

::: piege
**Erreur : faire augmenter aussi la vitesse suivant x.** La force est perpendiculaire à (Ox) : v_x reste constante, seule v_y change. Pour une entrée parallèle aux plaques, et tant que le faisceau sort sans les toucher, la durée de traversée vaut ℓ / v₀, quelle que soit la tension.
:::

::: methode
**Étudier une déviation** — Repère et conditions initiales, deuxième loi de Newton, équations horaires, élimination de t. On vérifie enfin que |y| reste inférieure à d/2. Cas limite : U = 0, la trajectoire est une droite.
:::

::: verifie
Mêmes plaques et même v₀, avec U = 182 V. Que vaut l'ordonnée de sortie, et le faisceau sort-il ?

---

y_A est proportionnelle à U : la tension double, y_A = 2 × 3,6 = 7,2 mm, inférieure à 10 mm : le faisceau sort.
:::

::: retenir
Entrée parallèle aux plaques : x = v₀ t, y = e U t² / (2 m d), trajectoire parabolique.
:::

## 📐 Après les plaques : angle de déviation et déflexion

Les électrons précédents quittent les plaques en A et frappent un écran perpendiculaire à l'axe, placé à D = 25 cm du milieu C des plaques (valeurs d'illustration).
Où le point d'impact se trouve-t-il ?

::: definition
**Déviation et déflexion** — La déviation α est l'angle entre v⃗₀ et la vitesse de sortie v⃗_A, de composantes v_x = v₀ et v_y = e U ℓ / (m d v₀) :

$$ tan α = v_y / v_x = e U ℓ / (m d v₀²) $$

Au-delà de A, sans champ et avec un poids négligé, le mouvement est rectiligne uniforme. La déflexion Y est la distance O'I entre le centre O' de l'écran et l'impact I.
:::

La droite (AI) est la tangente à la parabole en A : elle coupe l'axe en C, d'abscisse ℓ/2. Le triangle CO'I donne Y = D tan α, soit :

$$ Y = (D e ℓ / (m d v₀²)) U = K U $$

La déflexion est proportionnelle à la tension de déviation.

::: figure Impact sur l'écran : la droite (AI), prolongée vers l'arrière, passe par le milieu C des plaques (échelle verticale agrandie)
<svg viewBox="0 0 340 230"><title>Après la sortie en A le trajet est droit jusqu'à l'impact I sur l'écran ; la droite AI prolongée vers l'arrière coupe l'axe en C, au milieu des plaques ; la distance D de 25 cm est comptée de C à l'écran et la déflexion Y va de O' à I</title><line x1="30.0" y1="100.0" x2="84.0" y2="100.0" stroke="#0f172a" stroke-width="5"/><line x1="30.0" y1="160.0" x2="84.0" y2="160.0" stroke="#0f172a" stroke-width="5"/><line x1="14.0" y1="130.0" x2="290.0" y2="130.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="30.0,130.0 30.9,130.0 31.8,130.0 32.7,130.0 33.6,130.0 34.5,129.9 35.4,129.9 36.3,129.9 37.2,129.8 38.1,129.8 39.0,129.7 39.9,129.6 40.8,129.6 41.7,129.5 42.6,129.4 43.5,129.3 44.4,129.2 45.3,129.1 46.2,129.0 47.1,128.9 48.0,128.8 48.9,128.7 49.8,128.5 50.7,128.4 51.6,128.3 52.5,128.1 53.4,128.0 54.3,127.8 55.2,127.6 56.1,127.5 57.0,127.3 57.9,127.1 58.8,126.9 59.7,126.7 60.6,126.5 61.5,126.3 62.4,126.1 63.3,125.9 64.2,125.7 65.1,125.4 66.0,125.2 66.9,125.0 67.8,124.7 68.7,124.5 69.6,124.2 70.5,123.9 71.4,123.7 72.3,123.4 73.2,123.1 74.1,122.8 75.0,122.5 75.9,122.2 76.8,121.9 77.7,121.6 78.6,121.3 79.5,120.9 80.4,120.6 81.3,120.3 82.2,119.9 83.1,119.6 84.0,119.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><line x1="84.0" y1="119.2" x2="282.0" y2="40.0" stroke="#0f6e56" stroke-width="2.6"/><line x1="57.0" y1="130.0" x2="84.0" y2="119.2" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="282.0" y1="22.0" x2="282.0" y2="175.0" stroke="#0f172a" stroke-width="4"/><text x="282.0" y="192.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">écran</text><circle cx="30.0" cy="130.0" r="4" fill="#0f172a"/><text x="21.0" y="146.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="57.0" cy="130.0" r="4.2" fill="#b91c1c"/><text x="57.0" y="148.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="84.0" cy="119.2" r="4" fill="#0f6e56"/><text x="86.0" y="107.2" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="282.0" cy="130.0" r="4" fill="#0f172a"/><text x="291.0" y="146.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O'</text><circle cx="282.0" cy="40.0" r="4.2" fill="#0f6e56"/><text x="291.0" y="44.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="304.0" y1="130.0" x2="304.0" y2="40.0" stroke="#0f172a" stroke-width="1.6"/><line x1="299.0" y1="130.0" x2="309.0" y2="130.0" stroke="#0f172a" stroke-width="1.6"/><line x1="299.0" y1="40.0" x2="309.0" y2="40.0" stroke="#0f172a" stroke-width="1.6"/><text x="312.0" y="88.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Y</text><line x1="57.0" y1="208.0" x2="282.0" y2="208.0" stroke="#0f172a" stroke-width="1.6"/><line x1="57.0" y1="202.0" x2="57.0" y2="214.0" stroke="#0f172a" stroke-width="1.6"/><line x1="282.0" y1="202.0" x2="282.0" y2="214.0" stroke="#0f172a" stroke-width="1.6"/><text x="169.5" y="224.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D = 25 cm</text><line x1="30.0" y1="178.0" x2="84.0" y2="178.0" stroke="#0f172a" stroke-width="1.6"/><line x1="30.0" y1="172.0" x2="30.0" y2="184.0" stroke="#0f172a" stroke-width="1.6"/><line x1="84.0" y1="172.0" x2="84.0" y2="184.0" stroke="#0f172a" stroke-width="1.6"/><text x="57.0" y="194.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text><path d="M127,130 A70,70 0 0 0 122,104" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="136.0" y="123.0" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

Sur la figure, D se compte à partir de C, et non à partir de la sortie des plaques.

::: exemple Vitesse de sortie, angle et déflexion

1. Composante verticale : v_y = a_y t = 8,0·10¹⁴ × 3,0·10⁻⁹ = 2,4·10⁶ m/s.
2. Valeur de la vitesse en A : v_A = √((2,0·10⁷)² + (2,4·10⁶)²) = 2,01·10⁷ m/s.
3. Angle : tan α = 2,4·10⁶ / 2,0·10⁷ = 0,12, donc α = 6,8°.
4. Déflexion : Y = D tan α = 25 × 0,12 = 3,0 cm.

:::

Si les électrons ont d'abord été accélérés sous une tension U₀, alors m v₀² = 2 e U₀, et l'angle devient tan α = U ℓ / (2 d U₀).

::: piege
**Erreur : confondre Y avec l'ordonnée de sortie y_A.** Ici y_A = 3,6 mm, alors que Y = 3,0 cm : après A, le faisceau continue de s'écarter de l'axe.
:::

::: propriete
**Ce qu'il faut savoir** — tan α et Y augmentent avec U et diminuent quand v₀ augmente. Cas limite : U = 0, le spot est au centre O'.
:::

::: verifie
Avec le même montage, on place l'écran à D = 40 cm de C. Que devient la déflexion sous 91 V ?

---

L'angle ne change pas : Y = D tan α = 40 × 0,12 = 4,8 cm.
:::

::: retenir
tan α = v_y / v₀ ; Y = D tan α = K U, D mesurée depuis le milieu des plaques.
:::

## 📺 L'oscilloscope

Sur l'écran d'un oscilloscope, une sinusoïde apparaît alors que le faisceau n'est qu'un mince trait d'électrons.
Comment un point lumineux peut-il dessiner une courbe u(t) ?

::: definition
**Tube cathodique** — Il comprend le canon à électrons, deux paires de plaques de déviation et un écran fluorescent sur lequel l'impact du faisceau donne une petite tache lumineuse, le **spot**. Une paire de plaques dévie le faisceau horizontalement, l'autre verticalement. La couleur du spot dépend de la substance qui recouvre l'écran.
:::

::: figure La tension de balayage en dents de scie : montée de durée θ, retour de durée τ très petite devant θ
<svg viewBox="-8 0 348 166"><title>Tension en dents de scie en fonction du temps : montée de moins U_m à plus U_m, proportionnelle au temps, pendant la durée theta, puis retour très bref de durée tau, et ainsi de suite</title><line x1="40.0" y1="80.0" x2="317.0" y2="80.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="325.0,80.0 317.0,83.6 317.0,76.4" fill="#0f172a"/><line x1="40.0" y1="136.0" x2="40.0" y2="26.0" stroke="#0f172a" stroke-width="1.6"/><polygon points="40.0,18.0 43.6,26.0 36.4,26.0" fill="#0f172a"/><line x1="40.0" y1="40.0" x2="246.0" y2="40.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="40.0" y1="120.0" x2="246.0" y2="120.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><polyline points="40.0,120.0 140.0,40.0 143.0,120.0 243.0,40.0 246.0,120.0 300.0,77.0" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><text x="325.0" y="96.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="46.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_x</text><text x="34.0" y="44.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+U_m</text><text x="34.0" y="124.0" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−U_m</text><line x1="40.0" y1="142.0" x2="140.0" y2="142.0" stroke="#0f172a" stroke-width="1.6"/><line x1="40.0" y1="136.0" x2="40.0" y2="148.0" stroke="#0f172a" stroke-width="1.6"/><line x1="140.0" y1="136.0" x2="140.0" y2="148.0" stroke="#0f172a" stroke-width="1.6"/><text x="90.0" y="158.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ : aller</text><text x="143.0" y="28.0" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">τ : retour</text><line x1="143.0" y1="32.0" x2="142.0" y2="54.0" stroke="#94a3b8" stroke-width="1"/></svg>
:::

Sur la figure, la montée proportionnelle au temps, de −U_m à +U_m, déplace le spot à vitesse constante de gauche à droite ; le retour est presque instantané.

La tension à étudier u est appliquée aux plaques de déviation verticale. L'ordonnée du spot est proportionnelle à u et son abscisse au temps : le spot trace la courbe u(t). La **sensibilité** U/Y, en V/cm, donne la tension qui déplace le spot de 1 cm.

::: exemple Lire un écran

Le balayage a une durée θ = 20 ms et la sensibilité verticale est 5,0 V/cm (valeurs d'illustration). On observe deux périodes complètes d'amplitude 3,0 cm.

1. Période : deux périodes durent θ, donc T = 10 ms et la fréquence vaut 100 Hz.
2. Tension maximale : U_max = 5,0 × 3,0 = 15 V.
3. Sens de la lecture : l'axe horizontal donne le temps, l'axe vertical la tension.

:::

::: piege
**Erreur : attendre une courbe sans balayage.** Sans tension sur les plaques de déviation horizontale, le spot ne fait que monter et descendre : une tension alternative assez rapide donne un segment vertical.
:::

::: propriete
**Ce qu'il faut savoir** — Deux tensions continues placent le spot en un point fixe : chaque paire de plaques agit sur une direction. Cas limite : balayage seul, on voit une droite horizontale au centre.
:::

::: verifie
Balayage coupé, on applique une tension sinusoïdale de valeur maximale 60 V aux plaques de déviation verticale, de sensibilité 20 V/cm. Que voit-on ?

---

Le spot oscille entre +3,0 cm et −3,0 cm : on voit un segment vertical de 6,0 cm de long.
:::

::: retenir
Balayage horizontal (temps) et tension u en vertical : le spot trace u(t) ; Y = U / sensibilité.
:::

> 🏆 Tu sais suivre une particule de la tension qui la lance jusqu'au point qu'elle marque sur l'écran. Au chapitre suivant, c'est un champ magnétique qui la guidera.
