# ⚡ Mouvement dans un champ électrique uniforme — du travail de la force électrique à la déflexion d'un faisceau

> 💡 «Entre deux plaques, le champ ne pousse pas au hasard : sa force est constante, et tout ce qui arrive à une particule se calcule avec une tension et quelques lignes d'algèbre.»

Un faisceau d'électrons que l'on accélère puis que l'on dévie, c'est le principe du tube cathodique d'un oscilloscope. Huit notions te mènent du travail d'une force électrique jusqu'à la tache lumineuse sur l'écran : le travail de la force électrique, la différence de potentiel et l'électron-volt, la valeur et le sens du champ entre deux plaques, l'accélération d'une particule chargée, sa vitesse de sortie et le canon à électrons, le mouvement parabolique entre les plaques, la déviation à la sortie, puis la déflexion sur l'écran. Tu auras besoin de la relation F⃗ = qE⃗ (interaction électrique), des équations horaires (cinématique), de la deuxième loi de Newton (dynamique) et du théorème de l'énergie cinétique. Partout, le référentiel du laboratoire est supposé galiléen, e = 1,6·10⁻¹⁹ C et la masse d'un électron vaut m = 9,1·10⁻³¹ kg.

## ⚡ Le travail de la force électrique dans un champ uniforme

Entre deux plaques parallèles, le champ électrique est uniforme, de valeur 500 V/m, orienté de la plaque (P₁) vers la plaque (P₂). Une particule de charge q = +3,2·10⁻¹⁹ C passe d'un point A à un point B situés à 1,0 cm l'un de l'autre le long du champ et à 3,0 cm l'un de l'autre perpendiculairement au champ (valeurs d'illustration). Elle peut suivre une droite ou une courbe.
Quelle énergie le champ lui cède-t-il, et faut-il connaître la forme du trajet pour le savoir ?

::: definition
**Travail de la force électrique** — Dans un champ électrique uniforme E⃗, la force F⃗e = qE⃗ subie par une charge ponctuelle q est constante. Quand la charge va de A à B, le travail de cette force est le produit scalaire :

$$ W_A→B(F⃗e) = F⃗e · AB⃗ = q E⃗ · AB⃗ $$

Il s'exprime en joule (J). Il ne dépend que des positions de A et de B, jamais de la forme du chemin suivi.
:::

::: figure Deux chemins de A à B entre deux plaques : (C) est droit, (C') est courbe ; la force Fe en A est la même sur les deux, et le trait en tirets donne la projection de AB sur la direction du champ
<svg viewBox="0 0 340 196"><title>Deux chemins (C) et (C') de A à B entre deux plaques : la force électrique Fe est la même en A et seule la projection de AB sur le champ E compte</title><line x1="55" y1="28" x2="55" y2="176" stroke="#0f172a" stroke-width="5"/><line x1="285" y1="28" x2="285" y2="176" stroke="#0f172a" stroke-width="5"/><text x="55" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁) +</text><text x="285" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂) −</text><line x1="70" y1="46" x2="261" y2="46" stroke="#94a3b8" stroke-width="1.4"/><polygon points="268,46 261,49.4 261,42.6" fill="#94a3b8"/><line x1="70" y1="100" x2="261" y2="100" stroke="#94a3b8" stroke-width="1.4"/><polygon points="268,100 261,103.4 261,96.6" fill="#94a3b8"/><line x1="70" y1="160" x2="261" y2="160" stroke="#94a3b8" stroke-width="1.4"/><polygon points="268,160 261,163.4 261,156.6" fill="#94a3b8"/><text x="170" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#94a3b8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="105" y1="138" x2="225" y2="138" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="225" y1="138" x2="225" y2="72" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="4 3"/><text x="165" y="153" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">xB − xA</text><line x1="105" y1="138" x2="225" y2="72" stroke="#0f6e56" stroke-width="2.4"/><path d="M105,138 C 88,84 178,38 225,72" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><line x1="105" y1="138" x2="139" y2="138" stroke="#b91c1c" stroke-width="2.4"/><polygon points="147,138 139,141.4 139,134.6" fill="#b91c1c"/><text x="151" y="130" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Fe</text><circle cx="105" cy="138" r="4.2" fill="#0f172a"/><circle cx="225" cy="72" r="4.2" fill="#0f172a"/><text x="94" y="153" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="237" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="206" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C)</text><text x="112" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(C')</text></svg>
:::

Sur la figure, le trajet droit (C) et le trajet courbe (C') relient les mêmes points : la force constante Fe est la même partout, et seule la projection de AB sur le champ (xB − xA) intervient dans le produit scalaire.

::: exemple Calculer le travail de la force électrique de A à B

Valeurs d'illustration : E = 500 V/m, q = +3,2·10⁻¹⁹ C, AB⃗ = (1,0 cm ; 3,0 cm), l'axe des abscisses étant perpendiculaire aux plaques et orienté dans le sens du champ.

1. Écrire la force, constante et dans le sens du champ puisque q > 0 : Fe = qE = 3,2·10⁻¹⁹ × 500 = 1,6·10⁻¹⁶ N.
2. Écrire le produit scalaire : F⃗e a une seule composante, selon l'abscisse, donc F⃗e · AB⃗ = Fe × (xB − xA), car la composante de AB⃗ perpendiculaire au champ est multipliée par 0.
3. Calculer, en mètres : W = 1,6·10⁻¹⁶ × 1,0·10⁻² = 1,6·10⁻¹⁸ J. Le travail est positif : le champ aide la charge.
4. Vérifier : un chemin droit ou courbe de A à B donne le même résultat, et le déplacement de 3,0 cm perpendiculaire au champ n'a rien coûté ni rapporté.

:::

::: piege
**Erreur : croire que le travail dépend de la forme du trajet, ou le calculer avec la longueur parcourue.** L'erreur tente, parce qu'au quotidien plus on pousse longtemps, plus on dépense. Mais la force est constante et le travail est un produit scalaire avec le seul vecteur AB⃗. Le trajet courbe, plus long que le droit, ne change donc rien. De même, prendre la norme AB = √(1,0² + 3,0²) = 3,2 cm au lieu de la projection 1,0 cm donnerait 5,1·10⁻¹⁸ J, plus de trois fois trop.
:::

::: propriete
**Ce qu'il faut savoir** — Le travail W_A→B(F⃗e) = q E⃗ · AB⃗ est positif (moteur) si la projection de AB⃗ est de même sens que F⃗e, négatif (résistant) si elle est de sens contraire. Cas limite : sur un déplacement perpendiculaire au champ, donc parallèle aux plaques, le travail est nul. Un aller-retour A → B → A donne un travail total nul.
:::

::: verifie
Un électron (q = −1,6·10⁻¹⁹ C) va de A à B dans le même champ (E = 500 V/m), avec le même vecteur AB⃗ = (1,0 cm ; 3,0 cm). Quel est le travail de la force électrique ?

---

La force est F⃗e = qE⃗ ; comme q < 0, elle est de sens contraire au champ. Seule la projection de AB⃗ sur le champ compte : W = q E (xB − xA) = −1,6·10⁻¹⁹ × 500 × 1,0·10⁻² = −8,0·10⁻¹⁹ J. Le travail est négatif : la force s'oppose à ce déplacement le long du champ.
:::

::: retenir
Dans un champ uniforme, W_A→B(F⃗e) = q E⃗ · AB⃗ ne dépend que de A et de B : seule la projection de AB⃗ sur le champ compte, jamais la forme du chemin.
:::

## 🔋 La différence de potentiel et l'électron-volt

Le produit scalaire E⃗ · AB⃗ ne dépend que des points A et B : on peut donc l'écrire comme la différence de deux nombres, un attaché à chacun des points. Dans notre exemple, E⃗ · AB⃗ = 500 × 1,0·10⁻² = 5,0 : ce nombre ne dépend pas du chemin, et le travail trouvé, 1,6·10⁻¹⁸ J, est une énergie minuscule à l'échelle humaine.
Quel nombre associer à chaque point pour calculer le travail sans connaître le trajet, et quelle unité adopter pour ces petites énergies ?

::: definition
**Différence de potentiel et électron-volt** — Le potentiel électrique d'un point M du champ uniforme est V_M = −E⃗ · OM⃗ (O est l'origine du repère) ; il s'exprime en volt (V). La **différence de potentiel** (d.d.p.), ou tension, entre A et B est :

$$ U_AB = V_A − V_B = E⃗ · AB⃗ $$

Le travail de la force électrique sur une charge q qui va de A à B s'écrit alors :

$$ W_A→B(F⃗e) = q (V_A − V_B) = q U_AB $$

L'**électron-volt** est l'énergie gagnée par une charge e qui franchit 1 V : 1 eV = 1,6·10⁻¹⁹ J.
:::

| q | U_AB = V_A − V_B | signe de W = q U_AB | le champ… |
| --- | --- | --- | --- |
| positive | positive | positif | aide le mouvement |
| positive | négative | négatif | s'oppose au mouvement |
| négative | positive | négatif | s'oppose au mouvement |
| négative | négative | positif | aide le mouvement |

Dans le tableau, le travail est positif exactement quand q et U_AB ont le même signe : c'est le signe du produit q U_AB qui décide.

::: exemple Du produit scalaire à la tension, puis au travail en eV

Mêmes valeurs d'illustration que dans la section précédente : E = 500 V/m, q = +3,2·10⁻¹⁹ C, xB − xA = 1,0 cm.

1. Calculer la tension, car elle ne dépend que des positions : U_AB = E⃗ · AB⃗ = E (xB − xA) = 500 × 1,0·10⁻² = 5,0 V, donc V_A est supérieur à V_B de 5,0 V.
2. Appliquer W = q U_AB, avec la charge en coulombs : W = 3,2·10⁻¹⁹ × 5,0 = 1,6·10⁻¹⁸ J, comme dans la section précédente.
3. Convertir en électron-volts, en divisant par la valeur de 1 eV : W = 1,6·10⁻¹⁸ / 1,6·10⁻¹⁹ = 10 eV.
4. Vérifier : la charge vaut 2e et franchit 5,0 V, donc elle gagne 2 × 5,0 = 10 eV, ce qui concorde.

:::

::: piege
**Erreur : écrire W = q (V_B − V_A).** L'erreur tente, parce qu'on pense « arrivée moins départ », comme pour une variation. Mais la formule est q (V_A − V_B), départ moins arrivée : ici elle donnerait −1,6·10⁻¹⁸ J, un travail résistant, alors que la charge positive descend les potentiels et est aidée par le champ. Autre faute fréquente : pour passer des joules aux électron-volts, on divise par 1,6·10⁻¹⁹ et on ne multiplie jamais.
:::

::: propriete
**Ce qu'il faut savoir** — U_BA = −U_AB, donc le travail change de signe quand on parcourt le trajet en sens inverse. Cas limite : si V_A = V_B, alors U_AB = 0 et le travail est nul, quelle que soit la charge.
:::

::: verifie
Un électron (q = −e) va d'un point A à un point B tels que V_A − V_B = −50 V. Quel est le travail de la force électrique, en joule puis en électron-volt ?

---

La charge est négative et la tension U_AB aussi, donc le travail est positif : W = q U_AB = (−1,6·10⁻¹⁹) × (−50) = +8,0·10⁻¹⁸ J. En électron-volt : 8,0·10⁻¹⁸ / 1,6·10⁻¹⁹ = 50 eV, c'est-à-dire la valeur absolue de la tension en volts, puisque |q| = e.
:::

::: retenir
U_AB = V_A − V_B = E⃗ · AB⃗ (en volt) et W_A→B(F⃗e) = q (V_A − V_B) : départ moins arrivée ; 1 eV = 1,6·10⁻¹⁹ J, on divise les joules par cette valeur pour avoir des eV.
:::

## 📏 La valeur du champ et son sens

Les deux plaques de notre exemple sont distantes de 2,0 cm et soumises à une tension de 10 V (valeurs d'illustration, celles de la section précédente).
Comment passer de ces deux données à la valeur du champ entre les plaques, et comment savoir vers quelle plaque il est orienté ?

::: definition
**Valeur et sens du champ uniforme** — Entre deux plaques parallèles distantes de d, la valeur du champ est le quotient de la valeur absolue de la tension par la distance :

$$ ‖E⃗‖ = |U_P₁P₂| / d $$

Plus généralement, pour deux points A et B alignés sur un axe perpendiculaire aux plaques : ‖E⃗‖ = |U_AB| / |xB − xA|. La valeur s'exprime en V/m, unité égale au N/C. Le champ est dirigé dans le sens des **potentiels décroissants**.
:::

::: figure Potentiel entre deux plaques distantes de 2 cm, pour une tension de 10 V : V décroît de 10 V sur (P₁) à 0 V sur (P₂), et le champ E est orienté dans le sens où V diminue
<svg viewBox="0 0 340 218"><title>Potentiel électrique entre deux plaques distantes de 2 cm : il décroît linéairement de 10 V sur la plaque (P1) à 0 V sur la plaque (P2), et le champ E est orienté dans le sens des potentiels décroissants</title><line x1="62" y1="170" x2="308" y2="170" stroke="#0f172a" stroke-width="1.6"/><polygon points="316,170 308,166.6 308,173.4" fill="#0f172a"/><line x1="62" y1="170" x2="62" y2="28" stroke="#0f172a" stroke-width="1.6"/><polygon points="62,20 58.6,28 65.4,28" fill="#0f172a"/><line x1="62" y1="40" x2="292" y2="170" stroke="#0f6e56" stroke-width="2.6"/><line x1="177" y1="170" x2="177" y2="105" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="62" y1="105" x2="177" y2="105" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="62" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="177" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="292" y="185" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="55" y="174" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="55" y="109" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="55" y="44" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><circle cx="62" cy="40" r="4.2" fill="#0f6e56"/><circle cx="292" cy="170" r="4.2" fill="#0f6e56"/><circle cx="177" cy="105" r="4.2" fill="#0f6e56"/><text x="92" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁)</text><text x="288" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂)</text><text x="312" y="186" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x (cm)</text><text x="72" y="26" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">V (V)</text><line x1="82" y1="200" x2="144" y2="200" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="152,200 144,203.4 144,196.6" fill="#1d4ed8"/><text x="164" y="204" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

Sur la figure, la droite descend de 10 V en x = 0 à 0 V en x = 2 cm : sa pente en valeur absolue, 10 V pour 2,0 cm, est la valeur de E, et le champ pointe dans le sens où V baisse.

::: exemple Trouver la valeur et le sens du champ entre les plaques

Valeurs d'illustration : d = 2,0 cm, V(P₁) − V(P₂) = U_P₁P₂ = 10 V.

1. Convertir la distance en mètres, car la tension est en volts et le champ en V/m : d = 2,0·10⁻² m.
2. Appliquer la définition : ‖E⃗‖ = 10 / 2,0·10⁻² = 5,0·10² V/m = 500 V/m.
3. Trouver le sens : V(P₁) > V(P₂), et le champ va vers les potentiels décroissants, donc de (P₁) vers (P₂).
4. Vérifier par le graphique : à 1,0 cm de (P₁), U_AB = 500 × 1,0·10⁻² = 5,0 V, et la droite donne bien 5 V pour x = 1 cm.

:::

::: piege
**Erreur : garder la distance en centimètres.** L'erreur tente, parce que 10 / 2,0 donne un résultat « propre », 5,0. Mais le champ est en V/m : 10 / 2,0 = 5,0 est une valeur en V/cm, et la lire comme 5,0 V/m donne une valeur 100 fois trop petite. On convertit d'abord, comme dans toute formule de physique.
:::

::: propriete
**Ce qu'il faut savoir** — La relation relie la tension à la distance mesurée **perpendiculairement aux plaques** : U_AB = E (xB − xA). Cas limite : deux points d'un même plan parallèle aux plaques ont xB − xA = 0, donc U_AB = 0 : même potentiel, même s'ils sont très éloignés l'un de l'autre.
:::

::: verifie
Deux plaques distantes de 5,0 cm sont soumises à une tension de 1,0 kV. Quelle est la valeur du champ, et vers quelle plaque est-il orienté ?

---

On convertit d'abord : 1,0 kV = 1,0·10³ V et 5,0 cm = 5,0·10⁻² m. Alors ‖E⃗‖ = 1,0·10³ / 5,0·10⁻² = 2,0·10⁴ V/m. Le champ va de la plaque au potentiel le plus élevé vers celle au potentiel le plus bas, puisqu'il est dirigé dans le sens des potentiels décroissants.
:::

::: retenir
‖E⃗‖ = |U| / d (d en mètres, E en V/m) et E⃗ est dirigé vers les potentiels décroissants, de la plaque la plus haute en potentiel vers l'autre.
:::

## 🚀 Accélérer une particule chargée entre deux plaques

Dans une ampoule où l'on a fait le vide, un électron est libéré avec une vitesse nulle devant l'orifice O₁ d'une plaque (A). En face, une plaque (B) est percée d'un orifice O₂, la droite O₁O₂ étant parallèle au champ. Les plaques sont distantes de d = 5,0 cm et la tension entre elles a pour valeur absolue 1,0 kV (valeurs d'illustration).
Quel mouvement l'électron prend-il, et peut-on négliger son poids ?

::: definition
**Champ accélérateur** — Un champ uniforme est accélérateur pour une particule de charge q lorsque le travail de la force électrique est moteur entre l'entrée et la sortie, c'est-à-dire lorsque q et la tension U_AB, entre la plaque de départ (A) et la plaque d'arrivée (B), ont le même signe. Si le poids est négligeable devant F⃗e, la deuxième loi de Newton donne un vecteur accélération constant :

$$ a⃗ = F⃗e / m = q E⃗ / m $$

Partie de la vitesse nulle, la particule a un mouvement rectiligne uniformément accéléré, de valeur algébrique a = q U_AB / (m d).
:::

::: figure Un électron part de l'orifice O₁ de la plaque (A) sans vitesse : le champ E va de (B) vers (A), la force Fe sur l'électron est de sens contraire et le pousse vers l'orifice O₂ de (B)
<svg viewBox="0 0 340 200"><title>Un électron part de l'orifice O1 de la plaque (A) avec une vitesse nulle : le champ E est orienté de (B) vers (A), la force électrique Fe sur l'électron est de sens contraire et le pousse vers l'orifice O2 de (B)</title><line x1="85" y1="28" x2="85" y2="84" stroke="#0f172a" stroke-width="5"/><line x1="85" y1="106" x2="85" y2="162" stroke="#0f172a" stroke-width="5"/><text x="85" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(A) −</text><line x1="255" y1="28" x2="255" y2="84" stroke="#0f172a" stroke-width="5"/><line x1="255" y1="106" x2="255" y2="162" stroke="#0f172a" stroke-width="5"/><text x="255" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(B) +</text><line x1="57" y1="95" x2="285" y2="95" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="235" y1="56" x2="116" y2="56" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="108,56 116,52.6 116,59.4" fill="#1d4ed8"/><text x="172" y="48" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="91" y1="95" x2="146" y2="95" stroke="#b91c1c" stroke-width="2.6"/><polygon points="155,95 146,98.4 146,91.6" fill="#b91c1c"/><text x="133" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Fe</text><circle cx="85" cy="95" r="5" fill="#0f172a"/><text x="71" y="100" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₁</text><text x="269" y="100" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O₂</text><circle cx="255" cy="95" r="4" fill="#0f6e56"/><line x1="85" y1="178" x2="255" y2="178" stroke="#0f172a" stroke-width="1.3"/><line x1="85" y1="172" x2="85" y2="184" stroke="#0f172a" stroke-width="1.3"/><line x1="255" y1="172" x2="255" y2="184" stroke="#0f172a" stroke-width="1.3"/><text x="170" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text></svg>
:::

Sur la figure, la force Fe a le sens de O₁ vers O₂ : l'accélération a le même sens, et l'électron, parti de O₁, avance en ligne droite.

::: exemple Accélérer un électron sous 1,0 kV

Valeurs d'illustration : d = 5,0 cm, tension de valeur absolue U = 1,0 kV, électron de charge −e, g = 9,8 m/s².

1. Comparer le poids à la force électrique : P / Fe = m g / (e E) = m g d / (e U) = 9,1·10⁻³¹ × 9,8 × 5,0·10⁻² / (1,6·10⁻¹⁹ × 1,0·10³) = 2,8·10⁻¹⁵. Ce rapport est très inférieur à 1 : le poids est négligeable.
2. Trouver le sens du champ : la charge est négative, donc F⃗e est de sens contraire à E⃗. L'électron va de (A) vers (B), donc F⃗e va de (A) vers (B) et E⃗ de (B) vers (A) : V(B) > V(A), et U_AB < 0 comme q.
3. Calculer l'accélération : a = e U / (m d) = 1,6·10⁻¹⁹ × 1,0·10³ / (9,1·10⁻³¹ × 5,0·10⁻²) = 3,5·10¹⁵ m/s².
4. Conclure : a est constante, de même direction et de même sens que le mouvement, donc le mouvement est rectiligne uniformément accéléré.

:::

::: piege
**Erreur : orienter l'accélération d'un électron dans le sens du champ, ou négliger son poids « parce qu'il est minuscule ».** Le sens est faux : F⃗e = qE⃗ avec q < 0 est de sens contraire à E⃗. Quant au poids, on ne le néglige pas au jugé : on calcule le rapport P / Fe. Ici il vaut 2,8·10⁻¹⁵, mais la justification est ce calcul, pas la petitesse de la particule.
:::

::: propriete
**Ce qu'il faut savoir** — La même démarche vaut pour un ion ou un proton : seuls le signe et la valeur de q/m changent, et a⃗ est de même sens que E⃗ si q > 0, de sens contraire si q < 0. Cas limite : si q et U_AB sont de signes contraires, le travail de F⃗e est résistant : le champ ne l'accélère pas vers O₂. Pour un objet macroscopique (une boule électrisée de quelques centigrammes), le poids n'est plus négligeable : s'il est équilibré par la force électrique, Fe = P avec Fe = |q| |U| / d. Exemple : une boule de 0,020 g immobile entre des plaques distantes de 5,0 cm sous 2,0 kV (valeurs d'illustration) a P = 2,0·10⁻⁵ × 9,8 = 1,96·10⁻⁴ N, donc |q| = P d / U = 1,96·10⁻⁴ × 5,0·10⁻² / 2,0·10³ = 4,9·10⁻⁹ C.
:::

::: verifie
Le même électron est accéléré entre deux plaques distantes de 4,0 cm, sous une tension de valeur absolue 600 V. Quelle est la valeur de son accélération ?

---

Le poids reste négligeable, donc a = |q| E / m avec E = U / d, après conversion de d en mètres : E = 600 / 4,0·10⁻² = 1,5·10⁴ V/m. Alors a = 1,6·10⁻¹⁹ × 1,5·10⁴ / 9,1·10⁻³¹ = 2,6·10¹⁵ m/s², constante pendant tout le trajet.
:::

::: retenir
Entre deux plaques, a⃗ = qE⃗ / m est constante : une particule partie de la vitesse nulle a un mouvement rectiligne uniformément accéléré si q et U_AB ont le même signe, et on justifie le poids négligé par le rapport P / Fe.
:::

## 🔭 La vitesse de sortie et le canon à électrons

L'électron de la section précédente traverse l'orifice O₂ et sort du champ accélérateur.
À quelle vitesse sort-il, comment la régler, et comment un oscilloscope obtient-il des électrons qui ont tous la même vitesse ?

::: definition
**Vitesse de sortie** — Le théorème de l'énergie cinétique entre O₁ (vitesse nulle) et O₂ donne ½ m v² − 0 = |q| |U_AB|, donc :

$$ ‖v⃗‖ = √(2 |q| |U_AB| / m) $$

La valeur de la vitesse de sortie est proportionnelle à la racine carrée de la valeur absolue de la tension accélératrice.
:::

::: figure Vitesse de sortie d'un électron en fonction de la tension accélératrice U (valeurs calculées pour l'illustration) : quand U est multipliée par 4, de 100 V à 400 V, la vitesse n'est multipliée que par 2
<svg viewBox="0 0 340 200"><title>Vitesse de sortie d'un électron en fonction de la tension accélératrice : courbe en racine carrée passant par 5,9 ; 11,9 et 17,8 millions de m/s pour 100 V, 400 V et 900 V</title><line x1="62" y1="172" x2="316" y2="172" stroke="#0f172a" stroke-width="1.6"/><polygon points="324,172 316,168.6 316,175.4" fill="#0f172a"/><line x1="62" y1="172" x2="62" y2="24" stroke="#0f172a" stroke-width="1.6"/><polygon points="62,16 58.6,24 65.4,24" fill="#0f172a"/><polyline points="62,172 64.4,158.9 66.8,153.4 69.2,149.3 71.6,145.7 74,142.6 76.4,139.8 78.8,137.3 81.2,134.9 83.6,132.6 86,130.5 88.4,128.5 90.8,126.5 93.2,124.7 95.6,122.9 98,121.2 100.4,119.5 102.8,117.9 105.2,116.3 107.6,114.8 110,113.3 112.4,111.8 114.8,110.4 117.2,109 119.6,107.7 122,106.4 124.4,105.1 126.8,103.8 129.2,102.5 131.6,101.3 134,100.1 136.4,98.9 138.8,97.7 141.2,96.6 143.6,95.5 146,94.3 148.4,93.2 150.8,92.2 153.2,91.1 155.6,90 158,89 160.4,87.9 162.8,86.9 165.2,85.9 167.6,84.9 170,83.9 172.4,83 174.8,82 177.2,81.1 179.6,80.1 182,79.2 184.4,78.3 186.8,77.3 189.2,76.4 191.6,75.5 194,74.7 196.4,73.8 198.8,72.9 201.2,72 203.6,71.2 206,70.3 208.4,69.5 210.8,68.6 213.2,67.8 215.6,67 218,66.2 220.4,65.4 222.8,64.6 225.2,63.8 227.6,63 230,62.2 232.4,61.4 234.8,60.6 237.2,59.8 239.6,59.1 242,58.3 244.4,57.6 246.8,56.8 249.2,56.1 251.6,55.3 254,54.6 256.4,53.9 258.8,53.1 261.2,52.4 263.6,51.7 266,51 268.4,50.3 270.8,49.6 273.2,48.9 275.6,48.2 278,47.5 280.4,46.8 282.8,46.1 285.2,45.4 287.6,44.7 290,44.1 292.4,43.4 294.8,42.7 297.2,42.1 299.6,41.4 302,40.7" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><line x1="86" y1="172" x2="86" y2="130.5" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="62" y1="130.5" x2="86" y2="130.5" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="86" cy="130.5" r="4.2" fill="#0f6e56"/><text x="86" y="187" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><text x="56" y="134.5" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5,9</text><line x1="158" y1="172" x2="158" y2="89" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="62" y1="89" x2="158" y2="89" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="158" cy="89" r="4.2" fill="#0f6e56"/><text x="158" y="187" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><text x="56" y="93" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">11,9</text><line x1="278" y1="172" x2="278" y2="47.5" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="62" y1="47.5" x2="278" y2="47.5" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="278" cy="47.5" r="4.2" fill="#0f6e56"/><text x="278" y="187" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">900</text><text x="56" y="51.5" text-anchor="end" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">17,8</text><text x="62" y="187" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="324" y="188" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><text x="70" y="18" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v (10⁶ m/s)</text></svg>
:::

Sur la figure, la courbe est celle de √U : les trois points marqués sont des valeurs calculées avec la formule, et la courbure montre que la vitesse croît moins vite que la tension.

::: exemple Calculer la vitesse de sortie sous 1,0 kV

Mêmes valeurs d'illustration que dans la section précédente : électron, d = 5,0 cm, |U| = 1,0 kV.

1. Appliquer le théorème de l'énergie cinétique dans le référentiel du laboratoire galiléen : la seule force qui travaille est F⃗e, le poids étant négligeable.
2. Calculer le travail : W = q U_AB = (−e)(−|U|) = e |U| = 1,6·10⁻¹⁹ × 1,0·10³ = 1,6·10⁻¹⁶ J, soit 1,0 keV.
3. En déduire la vitesse : v = √(2 × 1,6·10⁻¹⁶ / 9,1·10⁻³¹) = 1,9·10⁷ m/s (1,875·10⁷ m/s avant arrondi).
4. Vérifier avec la cinématique : v² = 2 a d = 2 × 3,5·10¹⁵ × 5,0·10⁻² = 3,5·10¹⁴ m²/s², donc v = 1,9·10⁷ m/s, le même résultat que par l'énergie.

:::

::: piege
**Erreur : croire que la vitesse est proportionnelle à la tension.** L'erreur tente, parce qu'« une tension double pousse deux fois plus fort ». Mais v varie comme √|U| : sur la figure, de 100 V à 400 V (tension ×4), la vitesse passe de 5,9·10⁶ à 11,9·10⁶ m/s, soit seulement ×2. Autre oubli : la masse intervient, car à même tension une particule plus lourde sort plus lentement.
:::

::: propriete
**Ce qu'il faut savoir** — La vitesse dépend de |q| / m et de |U|, pas de la distance d entre les plaques. À 1,0 kV, un proton (m = 1,67·10⁻²⁷ kg) sort à 4,4·10⁵ m/s, bien moins vite qu'un électron. Cas limite : sans tension, U = 0 et la vitesse de sortie est nulle.
:::

::: propriete
**Le canon à électrons** — Dans l'ampoule sous vide d'un oscilloscope, un filament chauffé libère des électrons de la cathode (C) avec une vitesse pratiquement nulle. La grille (G) règle leur débit, donc la luminosité du spot ; l'électrode (F) focalise le faisceau ; l'anode (A), au potentiel le plus élevé, achève l'accélération : v = √(2e U_AC / m). Tous les électrons ont la même vitesse, le faisceau est dit **homocinétique**. Pour U_AC = 2 000 V, v = 2,65·10⁷ m/s.
:::

::: verifie
La tension accélératrice d'un électron passe de 100 V à 900 V. Par quel facteur la vitesse de sortie est-elle multipliée ?

---

La vitesse est proportionnelle à √|U| : la tension est multipliée par 9, la vitesse par √9 = 3. Vérification avec les valeurs de la figure : 5,9·10⁶ m/s à 100 V devient 17,8·10⁶ m/s à 900 V, soit environ 3 fois plus.
:::

::: retenir
‖v⃗‖ = √(2 |q| |U| / m) : la vitesse de sortie croît comme √|U|, et un canon à électrons fournit un faisceau homocinétique.
:::

## 🎯 Le mouvement entre les plaques de déviation

Le faisceau sort du canon avec v₀ = 1,875·10⁷ m/s, la valeur trouvée plus haut. Il pénètre en O entre deux plaques horizontales, la vitesse v⃗₀ étant parallèle aux plaques. La distance des plaques est d = 2,0 cm, leur longueur ℓ = 5,0 cm, et la tension U = V(P₁) − V(P₂) vaut 100 V (valeurs d'illustration).
Quelle trajectoire suit un électron entre les plaques, et par où sort-il ?

::: figure Un électron entre en O avec la vitesse v0 parallèle aux plaques : E va de (P₁) vers (P₂), la force Fe est dirigée vers (P₁), et la trajectoire est un arc de parabole qui sort en A
<svg viewBox="0 0 360 224"><title>Un électron pénètre en O entre deux plaques horizontales avec une vitesse v0 parallèle aux plaques : le champ E est orienté de (P1) vers (P2), la force Fe est dirigée vers (P1) et la trajectoire est un arc de parabole jusqu'à la sortie A</title><line x1="70" y1="50" x2="270" y2="50" stroke="#0f172a" stroke-width="5"/><line x1="70" y1="170" x2="270" y2="170" stroke="#0f172a" stroke-width="5"/><text x="74" y="42" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁) +</text><text x="74" y="188" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂) −</text><line x1="30" y1="110" x2="303" y2="110" stroke="#94a3b8" stroke-width="1.4"/><polygon points="310,110 303,113.4 303,106.6" fill="#94a3b8"/><text x="308" y="102" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><polyline points="70,110 75,110 80,109.9 85,109.7 90,109.5 95,109.3 100,109 105,108.6 110,108.2 115,107.7 120,107.2 125,106.6 130,106 135,105.2 140,104.5 145,103.7 150,102.8 155,101.9 160,100.9 165,99.8 170,98.8 175,97.6 180,96.4 185,95.1 190,93.8 195,92.4 200,91 205,89.5 210,88 215,86.3 220,84.7 225,83 230,81.2 235,79.4 240,77.5 245,75.5 250,73.6 255,71.5 260,69.4 265,67.2 270,65" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><line x1="32" y1="96" x2="58" y2="96" stroke="#0f172a" stroke-width="2.4"/><polygon points="66,96 58,99.4 58,92.6" fill="#0f172a"/><text x="49" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><circle cx="70" cy="110" r="4.4" fill="#0f172a"/><text x="72" y="126" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="110" y1="62" x2="110" y2="86" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,94 106.6,86 113.4,86" fill="#1d4ed8"/><text x="124" y="82" text-anchor="start" font-size="13" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="210" y1="88" x2="210" y2="64" stroke="#b91c1c" stroke-width="2.4"/><polygon points="210,56 213.4,64 206.6,64" fill="#b91c1c"/><circle cx="210" cy="88" r="3.6" fill="#0f6e56"/><text x="216" y="68" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Fe</text><circle cx="270" cy="65" r="4.4" fill="#0f6e56"/><text x="264" y="83" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="70" y1="164" x2="70" y2="56" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="62" y="60" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="70" y1="202" x2="270" y2="202" stroke="#0f172a" stroke-width="1.3"/><line x1="70" y1="196" x2="70" y2="208" stroke="#0f172a" stroke-width="1.3"/><line x1="270" y1="196" x2="270" y2="208" stroke="#0f172a" stroke-width="1.3"/><text x="170" y="217" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text><line x1="310" y1="50" x2="310" y2="170" stroke="#0f172a" stroke-width="1.3"/><line x1="304" y1="50" x2="316" y2="50" stroke="#0f172a" stroke-width="1.3"/><line x1="304" y1="170" x2="316" y2="170" stroke="#0f172a" stroke-width="1.3"/><text x="319" y="114" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d</text></svg>
:::

Sur la figure, le champ E est vertical vers le bas, la force Fe vers le haut, perpendiculaire à v0 : la vitesse selon x n'a aucune raison de changer, et celle selon y part de 0.

::: exemple Établir la trajectoire de l'électron et la position de sortie

Valeurs d'illustration : v₀ = 1,875·10⁷ m/s, U = 100 V, d = 2,0 cm, ℓ = 5,0 cm. Repère (O, i⃗, j⃗) avec i⃗ parallèle aux plaques et de même sens que v⃗₀, et j⃗ vers (P₁).

1. Calculer le champ et la force : E = U / d = 100 / 2,0·10⁻² = 5,0·10³ V/m, orienté vers (P₂), donc vers −j⃗. La force F⃗e = −eE⃗ est vers +j⃗. Le poids est négligeable (rapport de l'ordre de 10⁻¹⁵).
2. Appliquer la deuxième loi de Newton, a⃗ = F⃗e / m, et projeter : aₓ = 0 et a_y = eU / (m d) = 1,6·10⁻¹⁹ × 100 / (9,1·10⁻³¹ × 2,0·10⁻²) = 8,8·10¹⁴ m/s².
3. Intégrer avec les conditions initiales (position O, vitesse v⃗₀ selon i⃗) : vₓ = v₀, v_y = a_y t, x = v₀ t et y = ½ a_y t². Éliminer t = x / v₀ donne y = (eU / (2 m d v₀²)) x² : la trajectoire est un arc de parabole.
4. Chercher la sortie, en x = ℓ : t_A = ℓ / v₀ = 5,0·10⁻² / 1,875·10⁷ = 2,7·10⁻⁹ s, puis y_A = ½ × 8,8·10¹⁴ × (2,7·10⁻⁹)² = 3,1·10⁻³ m. Comme 3,1 mm est inférieur à d/2 = 10 mm, l'électron sort sans toucher la plaque.

:::

::: piege
**Erreur : croire que la vitesse selon x augmente elle aussi, parce que « l'électron est accéléré ».** L'erreur tente, parce que la force électrique agit sur l'électron. Mais cette force est perpendiculaire à v⃗₀ : aₓ = 0, donc vₓ = v₀ reste constante, et seule la composante v_y croît. C'est pourquoi x = v₀ t est un mouvement uniforme.
:::

::: propriete
**Ce qu'il faut savoir** — Entre les plaques, aₓ = 0 et a_y = eU / (m d) : vₓ = v₀, v_y = (eU / (m d)) t, x = v₀ t, y = (eU / (2 m d)) t², donc y = (eU / (2 m d v₀²)) x². La déviation est proportionnelle à U et varie comme 1/v₀². Cas limite : si U = 0, y = 0 et la trajectoire est la droite de départ ; si U < 0, l'électron est dévié vers (P₂).
:::

::: verifie
Dans les mêmes conditions, l'électron entre avec une vitesse v₀ deux fois plus grande, la tension et les plaques restant identiques. Quelle est l'ordonnée de sortie y_A ?

---

L'ordonnée est y_A = eU ℓ² / (2 m d v₀²), donc elle varie comme 1/v₀². Avec v₀ doublée, elle est divisée par 4 : y_A = 3,1 / 4 = 0,78 mm. L'électron, plus rapide, passe moins de temps dans le champ et est donc moins dévié.
:::

::: retenir
Entre les plaques, vₓ = v₀ reste constante et y = (eU / (2 m d v₀²)) x² : la trajectoire est un arc de parabole dont la courbure croît avec U.
:::

## 📐 La sortie des plaques : vitesse et angle de déviation

Reprenons l'électron de la section précédente, qui sort en A, en x = ℓ, avec y_A = 3,1 mm.
Avec quelle vitesse quitte-t-il le champ, dans quelle direction poursuit-il son chemin, et de quel angle a-t-il été dévié ?

::: definition
**Déviation** — À la sortie en A, t_A = ℓ / v₀ et le vecteur vitesse a pour composantes v_Ax = v₀ et v_Ay = eUℓ / (m d v₀). La **déviation** α est l'angle entre les directions de v⃗₀ et de v⃗_A :

$$ tanα = v_Ay / v_Ax = eUℓ / (m d v₀²) $$

Après le point A, il n'y a plus de champ : le poids étant négligé, le mouvement est rectiligne uniforme, sur la droite qui porte v⃗_A.
:::

::: figure Au point de sortie A, la vitesse vA a pour composantes v0 selon l'horizontale et vAy selon la verticale ; l'angle α sépare vA de la direction de v0, et le trait en tirets prolonge la trajectoire, devenue rectiligne (angle exagéré pour la lisibilité)
<svg viewBox="0 0 360 190"><title>Au point A de sortie des plaques, le vecteur vitesse vA a pour composantes v0 selon l'axe horizontal et vAy selon la verticale ; l'angle α sépare vA de la direction de v0</title><line x1="20" y1="130" x2="350" y2="130" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="40,130 44.5,130 49,129.9 53.5,129.7 58,129.6 62.5,129.3 67,129 71.5,128.6 76,128.2 80.5,127.7 85,127.2 89.5,126.6 94,126 98.5,125.2 103,124.5 107.5,123.7 112,122.8 116.5,121.9 121,120.9 125.5,119.8 130,118.8 134.5,117.6 139,116.4 143.5,115.1 148,113.8 152.5,112.4 157,111 161.5,109.5 166,108 170.5,106.3 175,104.7 179.5,103 184,101.2 188.5,99.4 193,97.5 197.5,95.5 202,93.5 206.5,91.5 211,89.4 215.5,87.2 220,85" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><circle cx="40" cy="130" r="4.4" fill="#0f172a"/><text x="36" y="146" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="220" y1="85" x2="350" y2="85" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="220" y1="85" x2="302" y2="85" stroke="#0f172a" stroke-width="2.4"/><polygon points="310,85 302,88.4 302,81.6" fill="#0f172a"/><text x="265" y="102" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀ = vAx</text><line x1="220" y1="85" x2="220" y2="48" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="220,40 223.4,48 216.6,48" fill="#1d4ed8"/><text x="212" y="62.5" text-anchor="end" font-size="11" font-weight="700" fill="#1d4ed8"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vAy</text><line x1="220" y1="85" x2="302" y2="44" stroke="#b91c1c" stroke-width="2.6"/><polygon points="310,40 303.5,47.1 300.4,41" fill="#b91c1c"/><text x="304" y="30" text-anchor="end" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">vA</text><path d="M258,85 A38,38 0 0 0 254,68" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="270" y="80" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="220" cy="85" r="4.6" fill="#0f6e56"/><text x="212" y="101" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="310" y1="40" x2="350" y2="20" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="5 4"/></svg>
:::

Sur la figure, vAy et v0 sont les côtés d'un triangle rectangle dont vA est l'hypoténuse : tanα est le rapport du côté vertical au côté horizontal.

::: exemple Calculer la vitesse de sortie et la déviation

Mêmes valeurs d'illustration que dans la section précédente : a_y = 8,8·10¹⁴ m/s², t_A = 2,7·10⁻⁹ s, v₀ = 1,875·10⁷ m/s.

1. Calculer la composante verticale : v_Ay = a_y t_A = 8,8·10¹⁴ × 2,7·10⁻⁹ = 2,3·10⁶ m/s.
2. Calculer la valeur de la vitesse, avec l'hypoténuse : ‖v⃗_A‖ = √(v₀² + v_Ay²) = √((1,875·10⁷)² + (2,3·10⁶)²) = 1,9·10⁷ m/s.
3. Calculer la déviation : tanα = v_Ay / v₀ = 2,3·10⁶ / 1,875·10⁷ = 0,125, donc α = 7,1°.
4. Vérifier par l'énergie : entre O et A, la d.d.p. vaut E y_A = 5,0·10³ × 3,1·10⁻³ = 15,5 V, donc W = e × 15,5 V = 2,5·10⁻¹⁸ J. Alors ½ m v_A² = ½ m v₀² + W = 1,6·10⁻¹⁶ + 0,025·10⁻¹⁶ J, ce qui donne bien 1,9·10⁷ m/s.

:::

::: piege
**Erreur : prolonger la parabole au-delà des plaques.** L'erreur tente, parce que la trajectoire est courbe depuis le début. Mais la parabole n'existe que là où règne le champ : en A, le champ disparaît, la somme des forces est nulle, et le principe d'inertie impose un mouvement rectiligne uniforme sur la tangente en A.
:::

> ⚠️ La tangente de la déviation est v_Ay / v_Ax, jamais l'inverse : avec tanα = v₀ / v_Ay = 8, on trouverait α = 83°, un électron presque perpendiculaire à sa direction d'entrée, ce que la figure et l'ordre de grandeur de v_Ay démentent.

::: propriete
**Ce qu'il faut savoir** — tanα = eUℓ / (m d v₀²) est proportionnelle à U : la déviation augmente avec la tension et diminue avec la vitesse d'entrée. Cas limite : si U = 0, tanα = 0, il n'y a aucune déviation et le faisceau reste sur son axe.
:::

::: verifie
La tension entre les plaques passe de 100 V à 150 V, tout le reste étant inchangé. Que valent alors tanα et α ?

---

tanα = eUℓ / (m d v₀²) est proportionnelle à U : tanα = 0,125 × 1,5 = 0,19. On en déduit α = 10,6°, supérieur aux 7,1° d'avant, ce qui est cohérent avec « plus de tension, plus de déviation ».
:::

::: retenir
tanα = v_Ay / v₀ = eUℓ / (m d v₀²) : à la sortie des plaques, le mouvement redevient rectiligne uniforme, sur la droite portant v⃗_A.
:::

## 📺 La déflexion sur l'écran et l'oscilloscope

Le faisceau sorti en A va frapper un écran fluorescent perpendiculaire à l'axe, à la distance D = 30 cm du centre C des plaques (valeur d'illustration). Là où il frappe, une petite tache lumineuse, le spot, apparaît.
À quelle distance du centre de l'écran le spot se forme-t-il, et comment s'en servir pour mesurer une tension ?

::: figure Le prolongement vers l'arrière de la droite portant vA coupe l'axe en C, au milieu de la longueur ℓ des plaques ; le spot frappe l'écran en I, à la distance Y = O'I du centre O' de l'écran, D étant mesurée à partir de C
<svg viewBox="0 0 380 222"><title>Après la sortie en A, le mouvement est rectiligne : la droite portant vA prolongée vers l'arrière coupe l'axe en C, au milieu de la longueur ℓ des plaques, et le spot atteint l'écran en I, à la distance Y du point O'</title><line x1="36" y1="78" x2="196" y2="78" stroke="#0f172a" stroke-width="5"/><line x1="36" y1="158" x2="196" y2="158" stroke="#0f172a" stroke-width="5"/><line x1="18" y1="118" x2="332" y2="118" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="36,118 40,118 44,117.9 48,117.9 52,117.8 56,117.6 60,117.5 64,117.3 68,117 72,116.8 76,116.5 80,116.2 84,115.8 88,115.5 92,115.1 96,114.6 100,114.2 104,113.7 108,113.1 112,112.6 116,112 120,111.4 124,110.7 128,110.1 132,109.4 136,108.6 140,107.9 144,107.1 148,106.2 152,105.4 156,104.5 160,103.6 164,102.6 168,101.7 172,100.7 176,99.6 180,98.6 184,97.5 188,96.3 192,95.2 196,94" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><line x1="196" y1="94" x2="306" y2="61" stroke="#0f6e56" stroke-width="2.6"/><line x1="116" y1="118" x2="196" y2="94" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="306" y1="35" x2="306" y2="168" stroke="#0f172a" stroke-width="4"/><text x="310" y="184" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">écran</text><circle cx="36" cy="118" r="4" fill="#0f172a"/><text x="32" y="134" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="116" cy="118" r="4.2" fill="#b91c1c"/><text x="116" y="135" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><circle cx="196" cy="94" r="4.2" fill="#0f6e56"/><text x="200" y="112" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="306" cy="118" r="4" fill="#0f172a"/><text x="316" y="134" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O'</text><circle cx="306" cy="61" r="4.2" fill="#0f6e56"/><text x="316" y="65" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><line x1="334" y1="118" x2="334" y2="61" stroke="#0f172a" stroke-width="1.3"/><line x1="329" y1="118" x2="339" y2="118" stroke="#0f172a" stroke-width="1.3"/><line x1="329" y1="61" x2="339" y2="61" stroke="#0f172a" stroke-width="1.3"/><text x="343" y="93.5" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Y</text><line x1="116" y1="202" x2="306" y2="202" stroke="#0f172a" stroke-width="1.3"/><line x1="116" y1="196" x2="116" y2="208" stroke="#0f172a" stroke-width="1.3"/><line x1="306" y1="196" x2="306" y2="208" stroke="#0f172a" stroke-width="1.3"/><text x="211" y="217" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><line x1="36" y1="180" x2="196" y2="180" stroke="#0f172a" stroke-width="1.3"/><line x1="36" y1="175" x2="36" y2="185" stroke="#0f172a" stroke-width="1.3"/><line x1="196" y1="175" x2="196" y2="185" stroke="#0f172a" stroke-width="1.3"/><text x="116" y="194" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text><path d="M150,118 A34,34 0 0 0 148.6,108.2" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="162" y="114" text-anchor="start" font-size="13" font-weight="700" fill="#0f172a"  paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

Sur la figure, le triangle rectangle de sommet C a pour côtés D (de C à l'écran) et Y (de O' à I) : l'angle α en C y est le même que celui de la déviation, donc Y / D = tanα.

::: propriete
**La déflexion électrique** — La tangente à la parabole en A coupe l'axe au point C d'abscisse ℓ/2, milieu des plaques. La **déflexion** Y = O'I vérifie tanα = Y / D, donc :

$$ Y = D tanα = (D e ℓ / (m d v₀²)) U = K U $$

où K = D e ℓ / (m d v₀²) est une constante pour un montage donné. La déflexion est proportionnelle à la tension appliquée aux plaques.
:::

::: exemple Calculer la déflexion et la sensibilité

Mêmes valeurs d'illustration que dans la section précédente : tanα = 0,125 pour U = 100 V, avec D = 30 cm.

1. Convertir D en mètres : D = 0,30 m.
2. Appliquer Y = D tanα : Y = 0,30 × 0,125 = 3,75·10⁻² m, soit environ 3,8 cm au-dessus du centre O' de l'écran.
3. Calculer la constante : K = Y / U = 3,75·10⁻² / 100 = 3,75·10⁻⁴ m/V, donc la sensibilité du montage, rapport U / Y = 1 / K, vaut 2 667 V/m, soit 27 V/cm.
4. Vérifier la proportionnalité : pour U = 40 V, Y = K × 40 = 1,5·10⁻² m = 1,5 cm, 2,5 fois plus petit pour une tension 2,5 fois plus petite.

:::

::: piege
**Erreur : mesurer D à partir de la sortie des plaques.** L'erreur tente, parce que la sortie est le dernier endroit où l'électron est dévié. Mais la droite qui porte v⃗_A semble issue du point C, au milieu des plaques : c'est de C que D se mesure. Avec 27,5 cm au lieu de 30 cm, on trouverait Y = 3,4 cm au lieu de 3,75 cm, une valeur trop petite d'environ 8 %.
:::

::: propriete
**L'oscilloscope** — Le tube comprend le canon à électrons, un système de déviation à deux paires de plaques, et l'écran fluorescent. Une tension en dents de scie, appliquée aux plaques qui dévient le faisceau suivant l'horizontale, croît proportionnellement au temps puis revient très vite à sa valeur de départ : la déflexion horizontale, proportionnelle à cette tension, fait balayer l'écran de gauche à droite à vitesse constante. La tension à étudier, appliquée aux plaques qui le dévient suivant la verticale, déplace le spot verticalement de Y = K u : le spot trace la courbe u(t). Cas limite : sans tension verticale, le spot décrit une droite horizontale.
:::

::: verifie
Avec le même montage (K = 3,75·10⁻⁴ m/V), on applique U = 60 V entre les plaques. Quelle est la déflexion Y ?

---

La déflexion est proportionnelle à la tension : Y = K U = 3,75·10⁻⁴ × 60 = 2,25·10⁻² m, soit environ 2,3 cm. On retrouve aussi ce résultat par proportion : 60 V vaut 0,6 fois 100 V, donc Y = 0,6 × 3,75 cm = 2,25 cm.
:::

::: retenir
Y = D tanα = K U : la déflexion sur l'écran, mesurée depuis le centre des plaques, est proportionnelle à la tension, ce qui permet à l'oscilloscope de la mesurer.
:::

> 🏆 Tu sais maintenant suivre une particule chargée de bout en bout : le travail et la tension qui lui donnent son énergie, la vitesse qu'elle atteint, la parabole qu'elle décrit entre les plaques et le point d'impact sur l'écran. Il te reste à voir ce que fait un champ magnétique à ce même faisceau.
