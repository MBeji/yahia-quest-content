# ⚡ Mouvement dans un champ électrique uniforme — du travail de la force à la déflexion d'un faisceau

> 💡 «Donne-moi le champ et les conditions initiales : je te dirai où ira la particule, et à quelle vitesse.»

La force électrique F⃗ = q E⃗ est connue depuis le premier chapitre. Ici, on en déduit le travail, puis le mouvement. Huit notions : le travail de F⃗, la différence de potentiel, le champ entre deux plaques, l'accélération et le freinage, la déviation, la sortie des plaques, la déflexion sur un écran, l'entrée oblique. Dans tout le cours, les référentiels liés au laboratoire sont supposés galiléens, les particules se déplacent dans le vide, e = 1,6·10⁻¹⁹ C, m(électron) = 9,1·10⁻³¹ kg, m(proton) = 1,67·10⁻²⁷ kg.

## 🧭 Le travail de la force électrique

Une charge va de A à B entre des plaques chargées, soit tout droit, soit en faisant un long détour.
La force électrique travaille-t-elle davantage sur le détour ?

::: propriete
**Théorème** — Dans un champ uniforme E⃗, le travail de la force électrique de A à B ne dépend pas du chemin suivi : W(A→B) = q E⃗ · AB⃗.
:::

**Démonstration.** On découpe le chemin en petits déplacements δl⃗. Sur chacun, δW = q E⃗ · δl⃗. Le vecteur q E⃗ est le même partout, on le met en facteur :

$$ W(A→B) = q E⃗ · (δl⃗₁ + δl⃗₂ + … + δl⃗ₙ) = q E⃗ · AB⃗ $$

La somme des déplacements vaut AB⃗ (relation de Chasles), quel que soit le chemin.

::: figure Les chemins (1) et (2) donnent le même travail : seul compte AH, projection de AB⃗ sur la direction du champ
<svg viewBox="0 0 340 195"><title>Deux chemins de A à B dans un champ uniforme horizontal : (1) droit et (2) courbe ; H est la projection de B sur la parallèle au champ passant par A</title><line x1="40" y1="30" x2="302" y2="30" stroke="#94a3b8" stroke-width="1.4"/><polygon points="310,30 302,33.6 302,26.4" fill="#94a3b8"/><line x1="40" y1="180" x2="302" y2="180" stroke="#94a3b8" stroke-width="1.4"/><polygon points="310,180 302,183.6 302,176.4" fill="#94a3b8"/><text x="322" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><polyline points="80,150 250,60" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><polyline points="80,150 100,95 130,60 170,45 215,45 250,60" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="5 4"/><line x1="80" y1="150" x2="250" y2="150" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="250" y1="150" x2="250" y2="60" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="80" cy="150" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="250" cy="60" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="250" cy="150" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="66" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="264" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="262" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><text x="170" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(1)</text><text x="118" y="56" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(2)</text></svg>
:::

::: exemple Une charge négative, repérée par ses coordonnées

Valeurs d'illustration : E⃗ = 2,0·10⁴ i⃗ (V/m), q = −4,0 nC, A(1,0 ; 2,0) et B(4,0 ; 6,0) en centimètres.

1. Écrire AB⃗ en mètres, pour obtenir des joules : AB⃗ = 0,030 i⃗ + 0,040 j⃗.
2. Faire le produit scalaire : E⃗ n'a pas de composante sur j⃗, donc E⃗ · AB⃗ = 2,0·10⁴ × 0,030 = 600 V.
3. Multiplier par la charge, avec son signe : W = −4,0·10⁻⁹ × 600 = −2,4·10⁻⁶ J.
4. Contrôler le signe : la force, opposée à E⃗, freine un déplacement qui avance dans le sens du champ.

:::

::: piege
**Erreur : multiplier la force par la longueur du trajet.** Cela suppose une force partout parallèle au chemin. Seule la projection de AB⃗ sur le champ compte : ici 3,0 cm, pas les 5,0 cm du segment AB.
:::

::: verifie À toi : aller et retour
La charge de l'exemple va de A à B par un chemin, puis revient en A par un autre. Quel est le travail total de la force électrique ?

---

Le travail vaut q E⃗ · (AB⃗ + BA⃗) = 0 : le point d'arrivée est le point de départ, les deux chemins n'interviennent pas.
:::

::: retenir
W(A→B) = q E⃗ · AB⃗ : seuls comptent le départ, l'arrivée et la charge.
:::

## 🔋 Potentiel et différence de potentiel

Entre A et B, le produit E⃗ · AB⃗ revient dans tous les calculs, quelle que soit la charge.
Peut-on l'écrire comme une différence entre un nombre attaché à A et un nombre attaché à B ?

::: definition
**Potentiel électrique** — Dans un champ uniforme, l'origine O étant choisie, V(M) = −E⃗ · OM⃗. La **différence de potentiel** (d.d.p.), ou tension, est U_AB = V_A − V_B. Unité : le volt (V).
:::

Comme AB⃗ = OB⃗ − OA⃗, il vient :

$$ U_AB = V_A − V_B = E⃗ · AB⃗    W(A→B) = q (V_A − V_B) = q U_AB $$

::: figure Le potentiel est le même sur chaque droite perpendiculaire à E⃗ (une équipotentielle) et il diminue dans le sens du champ
<svg viewBox="0 0 340 215"><title>Trois équipotentielles parallèles, perpendiculaires au champ uniforme E ; le potentiel diminue dans le sens de E : 60 V, 40 V puis 20 V</title><line x1="81.2" y1="103.4" x2="201.2" y2="193.4" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5 4"/><text x="205.2" y="205.4" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">V = 60 V</text><line x1="110" y1="65" x2="230" y2="155" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5 4"/><text x="234" y="167" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">V = 40 V</text><line x1="138.8" y1="26.6" x2="258.8" y2="116.6" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="5 4"/><text x="262.8" y="128.6" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">V = 20 V</text><line x1="128" y1="166" x2="210.2" y2="56.4" stroke="#c2410c" stroke-width="2.4"/><polygon points="215,50 213.1,58.6 207.3,54.2" fill="#c2410c"/><text x="227.2" y="48.4" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Un champ qui n'est porté par aucun axe

Valeurs d'illustration : E⃗ = 3,0·10³ i⃗ + 4,0·10³ j⃗ (V/m), A(2,0 ; 1,0) et B(5,0 ; −1,0) en centimètres.

1. Calculer AB⃗ : 0,030 i⃗ − 0,020 j⃗ (en m).
2. Additionner les produits des composantes : U_AB = 3,0·10³ × 0,030 + 4,0·10³ × (−0,020) = 90 − 80 = 10 V.
3. Calculer le travail sur un proton : W = e × 10 V = 1,6·10⁻¹⁸ J.
4. L'exprimer en **électron-volts**, unité adaptée aux particules : 1 eV = 1,6·10⁻¹⁹ J, donc W = 10 eV.

:::

::: propriete
**Règles** — L'origine O change les potentiels d'une même constante : elle ne change ni U_AB ni W. Pour un champ quelconque, W(A→B) = q (V_A − V_B) reste vraie (résultat admis). Cas limite : A et B sur une même équipotentielle, W = 0.
:::

::: piege
**Erreur : écrire W = q (V_B − V_A).** La tension se lit départ moins arrivée. Contrôle : un proton qui va vers les bas potentiels est poussé par le champ, son travail est positif.
:::

::: verifie À toi : le potentiel d'un point
Avec le champ de l'exemple et V(O) = 0, quel est le potentiel du point M(2,0 ; 3,0) en centimètres ?

---

V(M) = −E⃗ · OM⃗ = −(3,0·10³ × 0,020 + 4,0·10³ × 0,030) = −(60 + 120) = −180 V.
:::

::: retenir
U_AB = V_A − V_B = E⃗ · AB⃗ ; W = q U_AB ; 1 eV = 1,6·10⁻¹⁹ J.
:::

## 📏 Le champ entre deux plaques

Un générateur impose une tension entre deux plaques parallèles.
Que vaut le champ créé entre elles, et dans quel sens pointe-t-il ?

::: propriete
**Champ entre plaques parallèles** — E⃗ est perpendiculaire aux plaques, dirigé **vers les potentiels décroissants**, de valeur E = |U| / d, où d est l'écartement et U la tension entre les plaques.
:::

::: figure Ici V(P₂) > V(P₁) : le champ pointe de (P₂) vers (P₁), et M est entre les deux
<svg viewBox="0 0 340 228"><title>Deux plaques verticales distantes de 8 mm ; M est à 2 mm de (P₁) ; le champ E est dirigé de (P₂) vers (P₁) ; la droite en tirets est l'équipotentielle de M</title><line x1="70" y1="35" x2="70" y2="150" stroke="#0f172a" stroke-width="5"/><line x1="270" y1="35" x2="270" y2="150" stroke="#0f172a" stroke-width="5"/><text x="70" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁)</text><text x="270" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂)</text><line x1="225" y1="60" x2="123" y2="60" stroke="#c2410c" stroke-width="2.4"/><polygon points="115,60 123,56.4 123,63.6" fill="#c2410c"/><text x="170" y="50" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="120" cy="110" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="107" y="106" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><line x1="120" y1="35" x2="120" y2="150" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="70" y1="172" x2="120" y2="172" stroke="#0f172a" stroke-width="1.6"/><line x1="70" y1="167" x2="70" y2="177" stroke="#0f172a" stroke-width="1.6"/><line x1="120" y1="167" x2="120" y2="177" stroke="#0f172a" stroke-width="1.6"/><text x="95" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2 mm</text><line x1="70" y1="206" x2="270" y2="206" stroke="#0f172a" stroke-width="1.6"/><line x1="70" y1="201" x2="70" y2="211" stroke="#0f172a" stroke-width="1.6"/><line x1="270" y1="201" x2="270" y2="211" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="220" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8 mm</text></svg>
:::

::: exemple Une tension négative (U_P₁P₂ = −240 V, d = 8,0 mm)

1. Le signe donne le sens : V(P₁) − V(P₂) < 0, donc (P₂) est au plus haut potentiel et E⃗ va de (P₂) vers (P₁).
2. La valeur absolue donne la norme : E = 240 / 8,0·10⁻³ = 3,0·10⁴ V/m.
3. Pour le point M, à 2,0 mm de (P₁) : M est en amont de (P₁) dans le sens du champ, donc V_M − V(P₁) = 3,0·10⁴ × 2,0·10⁻³ = 60 V.

:::

::: piege
**Erreur : diriger E⃗ vers les potentiels croissants**, ou tracer ses lignes parallèles aux plaques. Elles sont perpendiculaires aux plaques et descendent les potentiels.
:::

::: verifie À toi : l'autre plaque
Dans la même situation, que vaut V_M − V(P₂) ?

---

V_M − V(P₂) = [V_M − V(P₁)] + [V(P₁) − V(P₂)] = 60 − 240 = −180 V : M est à un potentiel plus bas que (P₂).
:::

::: retenir
E = |U|/d, perpendiculaire aux plaques, vers les potentiels décroissants.
:::

## 🚀 Accélérer ou freiner

Un proton passe par un orifice et avance vers une plaque qui le repousse.
Arrive-t-il jusqu'à elle ?

::: methode
**Vitesse initiale nulle ou colinéaire à E⃗** — Deuxième loi de Newton : m a⃗ = q E⃗, le poids étant négligé après calcul du rapport P/F. a⃗ est constante et colinéaire à la vitesse : le mouvement est rectiligne uniformément varié, accéléré si q E⃗ a le sens de v⃗, retardé sinon. Théorème de l'énergie cinétique entre A et B :

$$ ½ m v_B² − ½ m v_A² = q (V_A − V_B) $$
:::

::: figure La force sur le proton s'oppose à sa vitesse : le mouvement est retardé
<svg viewBox="0 0 340 200"><title>Un proton passé par l'orifice de la plaque (A) avec une vitesse vers (B) subit une force dirigée vers (A), comme le champ E</title><line x1="70" y1="30" x2="70" y2="88" stroke="#0f172a" stroke-width="5"/><line x1="70" y1="108" x2="70" y2="170" stroke="#0f172a" stroke-width="5"/><line x1="270" y1="30" x2="270" y2="170" stroke="#0f172a" stroke-width="5"/><text x="70" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(A)</text><text x="270" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(B)</text><line x1="230" y1="50" x2="128" y2="50" stroke="#c2410c" stroke-width="2.4"/><polygon points="120,50 128,46.4 128,53.6" fill="#c2410c"/><text x="175" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="20" y1="98" x2="250" y2="98" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="130" cy="98" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><line x1="130" y1="98" x2="182" y2="98" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="190,98 182,101.6 182,94.4" fill="#1d4ed8"/><text x="186" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="130" y1="98" x2="93" y2="98" stroke="#c2410c" stroke-width="2.4"/><polygon points="85,98 93,94.4 93,101.6" fill="#c2410c"/><text x="98" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="130" y="120" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">proton</text><line x1="70" y1="186" x2="262" y2="186" stroke="#0f172a" stroke-width="1.4"/><polygon points="270,186 262,189.6 262,182.4" fill="#0f172a"/><text x="280" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text></svg>
:::

::: exemple Un proton freiné (v₀ = 3,0·10⁵ m/s ; d = 4,0 cm ; U_AB = −800 V)

1. E = 800 / 0,040 = 2,0·10⁴ V/m ; P/F = m g / (e E) = 5,1·10⁻¹² (g = 9,8 m/s²) : le poids est négligeable.
2. (B) est au plus haut potentiel : E⃗ va de (B) vers (A), la force s'oppose à v⃗₀, a = −e E/m = −1,9·10¹² m/s².
3. La vitesse s'annule après la distance L telle que 0 − v₀² = 2 a L : L = 9,0·10¹⁰ / (2 × 1,92·10¹²) = 2,3·10⁻² m.
4. L < d : le proton n'atteint pas (B). La force agit toujours : il repart et ressort par (A) à 3,0·10⁵ m/s.

:::

::: propriete
**Départ au repos** — Si v_A = 0 et si q (V_A − V_B) > 0, alors v_B = √(2 |q U_AB| / m) : la vitesse varie comme la racine carrée de la tension.
**Canon à électrons** : émis par la cathode (C) avec une vitesse négligeable, les électrons traversent des électrodes puis l'anode (A) ; v = √(2 e U_AC / m), quels que soient les potentiels intermédiaires. Ils forment un faisceau **homocinétique** (même vitesse).
Cas limite : avec v_A non nulle, la racine seule est fausse ; il faut garder ½ m v_A².
:::

::: piege
**Erreur : tripler la vitesse quand on triple la tension.** Départ au repos, c'est l'énergie cinétique qui triple ; la vitesse est multipliée par √3.
:::

::: verifie À toi : tension plus faible
Le même proton arrive avec 3,0·10⁵ m/s, mais U_AB = −400 V. Atteint-il (B) ? Si oui, à quelle vitesse ?

---

v_B² = v₀² + 2 e U_AB / m = 9,0·10¹⁰ − 7,7·10¹⁰ = 1,3·10¹⁰, positif : il atteint (B), à v_B = 1,2·10⁵ m/s.
:::

::: retenir
a⃗ = q E⃗/m ; Δ(énergie cinétique) = q (V_A − V_B), avec la vitesse initiale s'il y en a une.
:::

## ↘️ La déviation entre deux plaques

Le proton entre cette fois **parallèlement** aux plaques, donc perpendiculairement à E⃗.
Quelle courbe suit-il, et sort-il sans les toucher ?

::: propriete
**Équations** — Repère (O, i⃗, j⃗), O à l'entrée à mi-distance des plaques, i⃗ de même sens que v⃗₀, E⃗ = E_y j⃗. Alors a_x = 0 et a_y = q E_y / m (poids négligé) :

$$ x = v₀ t    y = ½ a_y t²    y = (q E_y / (2 m v₀²)) x² $$
:::

La trajectoire est un arc de **parabole**, courbé du côté de la force q E⃗.

::: figure Proton : la courbure est du côté de la plaque négative, dans le sens de E⃗
<svg viewBox="0 0 340 195"><title>Un proton entre en O parallèlement aux plaques ; la plaque du haut est positive, E est dirigé vers le bas et la trajectoire se courbe vers le bas jusqu'à la sortie A</title><line x1="60" y1="35" x2="240" y2="35" stroke="#0f172a" stroke-width="5"/><line x1="60" y1="175" x2="240" y2="175" stroke="#0f172a" stroke-width="5"/><text x="254" y="32" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+ + +</text><text x="254" y="184" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">− − −</text><line x1="60" y1="100" x2="312" y2="100" stroke="#0f172a" stroke-width="1.4"/><polygon points="320,100 312,103.6 312,96.4" fill="#0f172a"/><line x1="60" y1="100" x2="60" y2="53" stroke="#0f172a" stroke-width="1.4"/><polygon points="60,45 63.6,53 56.4,53" fill="#0f172a"/><text x="326" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="50" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><text x="48" y="104" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="60,100 65.6,100 71.2,100.2 76.9,100.4 82.5,100.7 88.1,101.1 93.8,101.6 99.4,102.2 105,102.8 110.6,103.6 116.2,104.4 121.9,105.3 127.5,106.3 133.1,107.4 138.8,108.6 144.4,109.9 150,111.2 155.6,112.7 161.2,114.2 166.9,115.9 172.5,117.6 178.1,119.4 183.8,121.3 189.4,123.2 195,125.3 200.6,127.5 206.2,129.7 211.9,132 217.5,134.5 223.1,137 228.8,139.6 234.4,142.2 240,145" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><circle cx="240" cy="145" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="252" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="60" y1="100" x2="107" y2="100" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="115,100 107,103.6 107,96.4" fill="#1d4ed8"/><text x="110" y="91" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="95" y1="50" x2="95" y2="77" stroke="#c2410c" stroke-width="2.4"/><polygon points="95,85 91.4,77 98.6,77" fill="#c2410c"/><text x="108" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Un proton à 4,0·10⁵ m/s (ℓ = 10 cm ; d = 4,0 cm ; U = 200 V, plaque du haut positive)

1. E = U/d = 5,0·10³ V/m, vers le bas : a_y = −e E / m = −4,8·10¹¹ m/s².
2. La sortie est en x = ℓ, à la date t = ℓ / v₀ = 2,5·10⁻⁷ s.
3. y_A = ½ a_y t² = −1,5·10⁻² m.
4. |y| croît avec x : il suffit de tester la sortie. 1,5 cm < d/2 = 2,0 cm, le proton sort.

:::

::: methode
**Toucher ou sortir ?** — Comparer |y(ℓ)| à d/2. S'il le dépasse, chercher l'abscisse où |y| = d/2. Si le poids n'est pas négligeable (grain, gouttelette), m a⃗ = q E⃗ + m g⃗ : on ajoute les deux forces avant de projeter.
:::

::: exemple Une gouttelette dont le poids compte (m = 2,0·10⁻¹⁵ kg ; q = −3,2·10⁻¹⁹ C ; E = 8,0·10⁴ V/m vers le bas ; g = 9,8 m/s²)

1. Comparer les forces : F = |q| E = 2,56·10⁻¹⁴ N et P = m g = 1,96·10⁻¹⁴ N. P/F = 0,77 : on garde les deux.
2. Trouver les sens : q < 0, donc F⃗ est opposée à E⃗, vers le haut ; P⃗ est vers le bas.
3. Projeter m a⃗ = q E⃗ + m g⃗ sur j⃗, vers le haut : a_y = (F − P)/m = 0,60·10⁻¹⁴ / 2,0·10⁻¹⁵ = 3,0 m/s².
4. Conclure : a⃗ est constante. Lâchée sans vitesse, la gouttelette monte ; lancée horizontalement, elle suit encore x = v₀ t et y = ½ a_y t².

:::

::: piege
**Erreur : faire aussi varier v_x.** La force est perpendiculaire aux plaques : sur l'axe des x, rien ne pousse. v_x = v₀ pendant toute la traversée.
:::

::: verifie À toi : tension augmentée
Avec le même proton et les mêmes plaques, U = 300 V. Sort-il ? Sinon, où frappe-t-il ?

---

a_y vaut 1,5 fois plus : |y(ℓ)| = 2,25 cm > 2,0 cm, il frappe la plaque du bas. |y| = 2,0 cm pour x = ℓ × √(2,0/2,25) = 9,4 cm.
:::

::: retenir
Parallèlement aux plaques : mouvement uniforme ; perpendiculairement : uniformément accéléré ; au total, une parabole.
:::

## 🎯 La sortie des plaques

À l'abscisse ℓ, la particule quitte le champ.
Dans quelle direction part-elle ?

::: propriete
**Vitesse de sortie** — v_x = v₀, v_y = a_y ℓ / v₀, et la **déviation** α vérifie tan α = |v_y| / v₀ = |q| E ℓ / (m v₀²). Hors du champ, le poids étant négligé, le mouvement est rectiligne uniforme suivant v⃗(A).
:::

::: figure La tangente en A, portée par v⃗(A), semble partir du milieu C des plaques
<svg viewBox="0 0 350 190"><title>À la sortie A, le vecteur vitesse est tangent à la parabole ; la tangente prolongée coupe l'axe des x au point C, milieu de OH</title><line x1="60" y1="30" x2="240" y2="30" stroke="#0f172a" stroke-width="5"/><line x1="60" y1="175" x2="240" y2="175" stroke="#0f172a" stroke-width="5"/><line x1="60" y1="130" x2="317" y2="130" stroke="#0f172a" stroke-width="1.4"/><polygon points="325,130 317,133.6 317,126.4" fill="#0f172a"/><text x="330" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="48" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="60,130 65.6,129.9 71.2,129.7 76.9,129.4 82.5,128.9 88.1,128.3 93.8,127.5 99.4,126.7 105,125.6 110.6,124.5 116.2,123.2 121.9,121.7 127.5,120.2 133.1,118.4 138.8,116.6 144.4,114.6 150,112.5 155.6,110.2 161.2,107.9 166.9,105.3 172.5,102.7 178.1,99.9 183.8,96.9 189.4,93.8 195,90.6 200.6,87.3 206.2,83.8 211.9,80.2 217.5,76.4 223.1,72.5 228.8,68.5 234.4,64.3 240,60" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><line x1="150" y1="130" x2="240" y2="60" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="240" y1="60" x2="282.6" y2="26.8" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="288.9,21.9 284.8,29.7 280.4,24" fill="#1d4ed8"/><text x="304.1" y="27.9" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v(A)</text><circle cx="240" cy="60" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="252" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="150" cy="130" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="150" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><line x1="240" y1="60" x2="240" y2="130" stroke="#0f172a" stroke-width="1.1" stroke-dasharray="5 4"/><text x="240" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">H</text><path d="M180 130 A30 30 0 0 0 173.7 111.6" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="192" y="123" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

**Démonstration de la propriété de C.** On pose y = k x². En A : y_A = k ℓ² et la pente est 2 k ℓ. La tangente s'écrit y = k ℓ² + 2 k ℓ (x − ℓ). Elle coupe l'axe (y = 0) en x = ℓ/2. On en tire tan α = |y_A| / (ℓ/2) = 2 |y_A| / ℓ.

::: exemple Le proton de l'exemple précédent, sous 200 V

1. |v_y| = 4,8·10¹¹ × 2,5·10⁻⁷ = 1,2·10⁵ m/s.
2. tan α = 1,2·10⁵ / 4,0·10⁵ = 0,30, donc α = 17°.
3. v(A) = √(v₀² + v_y²) = √(16 + 1,44)·10⁵ = 4,2·10⁵ m/s.
4. Contrôle par la géométrie : 2 × 1,5 cm / 10 cm = 0,30.

:::

::: piege
**Erreur : prolonger la parabole après A.** Sans champ, plus de force : la trajectoire devient la tangente en A.
:::

::: verifie À toi : remonter à l'angle
Un faisceau sort de plaques de 5,0 cm, écarté de 4,0 mm de sa direction d'entrée. Que vaut sa déviation α ?

---

tan α = 2 × 0,40 / 5,0 = 0,16, donc α = 9,1°. Aucune autre donnée n'est nécessaire.
:::

::: retenir
tan α = |v_y|/v₀ ; la tangente de sortie passe par le milieu des plaques ; ensuite, ligne droite.
:::

## 📺 La déflexion sur l'écran

Dans un oscilloscope, on lit une tension en regardant où se pose un point lumineux, le **spot**.
Quel lien y a-t-il entre la position du spot et la tension ?

::: definition
**Déflexion électrique** — Distance Y entre le point d'impact I et le point O′ atteint sans champ. Avec D la distance du **milieu C** des plaques à l'écran : Y = D tan α.
:::

::: figure Après A, ligne droite ; D se compte depuis C
<svg viewBox="0 0 345 230"><title>Après la sortie A, l'électron va en ligne droite jusqu'au point I de l'écran ; la distance D est comptée du milieu C des plaques à l'écran, la déflexion Y va de O′ à I</title><line x1="40" y1="100" x2="120" y2="100" stroke="#0f172a" stroke-width="5"/><line x1="40" y1="180" x2="120" y2="180" stroke="#0f172a" stroke-width="5"/><line x1="40" y1="140" x2="280" y2="140" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="280" y1="20" x2="280" y2="185" stroke="#0f172a" stroke-width="4"/><polyline points="40,140 43.3,140 46.7,139.9 50,139.7 53.3,139.4 56.7,139.1 60,138.8 63.3,138.3 66.7,137.8 70,137.2 73.3,136.5 76.7,135.8 80,135 83.3,134.1 86.7,133.2 90,132.2 93.3,131.1 96.7,130 100,128.8 103.3,127.5 106.7,126.1 110,124.7 113.3,123.2 116.7,121.6 120,120" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><line x1="120" y1="120" x2="280" y2="40" stroke="#0f6e56" stroke-width="2.4"/><line x1="80" y1="140" x2="120" y2="120" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="80" cy="140" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><circle cx="120" cy="120" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="280" cy="40" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><circle cx="280" cy="140" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="80" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="132" y="133" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="294" y="42" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="294" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O′</text><line x1="310" y1="140" x2="310" y2="48" stroke="#c2410c" stroke-width="2.4"/><polygon points="310,40 313.6,48 306.4,48" fill="#c2410c"/><text x="323" y="90" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Y</text><line x1="80" y1="205" x2="280" y2="205" stroke="#0f172a" stroke-width="1.6"/><line x1="80" y1="199" x2="80" y2="211" stroke="#0f172a" stroke-width="1.6"/><line x1="280" y1="199" x2="280" y2="211" stroke="#0f172a" stroke-width="1.6"/><text x="180" y="221" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text></svg>
:::

Avec E = U/d, on obtient Y = K U, où K = |q| D ℓ / (m d v₀²) : la déflexion est **proportionnelle à la tension**. Si U change de signe, Y aussi : le spot passe de l'autre côté de O′. La **sensibilité** s'exprime par U/Y, en V/cm : la tension qui déplace le spot de 1 cm.

::: exemple Des électrons issus d'un canon sous 1,5 kV (ℓ = 3,0 cm ; d = 1,0 cm ; D = 24 cm ; U = 50 V)

1. Le canon fixe la vitesse d'entrée : v₀ = √(2 e × 1500 / m) = 2,3·10⁷ m/s.
2. tan α = e U ℓ / (m d v₀²) = 0,050.
3. Y = 0,24 × 0,050 = 1,2·10⁻² m = 1,2 cm.
4. Sensibilité : U/Y = 50 / 1,2 = 42 V/cm.

:::

**L'oscilloscope** a un canon, deux paires de plaques et un écran. La tension étudiée u, sur les plaques horizontales, déplace le spot verticalement. Les plaques verticales le déplacent horizontalement : on leur applique une tension en **dents de scie**, qui fait balayer l'écran à vitesse constante. Le spot trace alors u(t). Sans ce balayage, il ne se déplace que verticalement : une tension alternative dessine un segment.

::: piege
**Erreur : mesurer D depuis la sortie des plaques**, ou prendre pour Y l'écart à la sortie. La droite d'impact semble venir de C, et Y se mesure sur l'écran.
:::

::: verifie À toi : polarité inversée
Sur le même montage, on applique U = −75 V. Où va le spot ?

---

Y est proportionnelle à U : Y = 1,2 × 75/50 = 1,8 cm, de l'autre côté de O′.
:::

::: retenir
Y = D tan α = K U, D comptée depuis le milieu des plaques.
:::

## 📐 L'entrée oblique

On incline le canon : les électrons entrent en visant la plaque négative, qui les repousse.
Vont-ils la toucher ?

::: methode
**Vitesse inclinée de α sur les plaques** — L'axe y est orienté vers la plaque visée, supposée repoussante (de même signe que q). Les conditions initiales sont v_x = v₀ cos α et v_y = v₀ sin α, et a_y = −|q| E / m. D'où y = −(|q| E / (2 m v₀² cos² α)) x² + x tan α. Au point S le plus proche de la plaque, v_y = 0 et v = v₀ cos α. L'énergie donne alors sans calculer de date :

$$ ½ m v₀² sin² α = |q| E y_S $$
:::

::: figure En S, il ne reste que la composante de la vitesse parallèle aux plaques
<svg viewBox="0 0 340 215"><title>Des électrons entrent en O avec une vitesse inclinée de α = 20° vers la plaque négative ; au point S, le plus proche de cette plaque, la vitesse est parallèle aux plaques</title><line x1="50" y1="60" x2="290" y2="60" stroke="#0f172a" stroke-width="5"/><line x1="50" y1="200" x2="290" y2="200" stroke="#0f172a" stroke-width="5"/><text x="305" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(−)</text><text x="305" y="206" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(+)</text><line x1="50" y1="130" x2="315" y2="130" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="5 4"/><text x="38" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="322" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><polyline points="50,130 56,127.9 62,125.9 68,123.9 74,122.1 80,120.4 86,118.9 92,117.4 98,116 104,114.8 110,113.6 116,112.6 122,111.7 128,110.8 134,110.1 140,109.5 146,109 152,108.7 158,108.4 164,108.2 170,108.2 176,108.2 182,108.4 188,108.7 194,109 200,109.5 206,110.1 212,110.8 218,111.7 224,112.6 230,113.6 236,114.8 242,116 248,117.4 254,118.9 260,120.4 266,122.1 272,123.9 278,125.9 284,127.9 290,130" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><line x1="50" y1="130" x2="113" y2="107.1" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="120.5,104.3 114.2,110.5 111.7,103.7" fill="#1d4ed8"/><text x="106" y="94" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><path d="M94 130 A44 44 0 0 0 91.3 115" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="106" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="170" cy="108.2" r="4.2" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="170" y="126.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="170" y1="108.2" x2="217" y2="108.2" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="225,108.2 217,111.8 217,104.6" fill="#1d4ed8"/><text x="232" y="100.2" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v(S)</text><line x1="272" y1="175" x2="272" y2="98" stroke="#c2410c" stroke-width="2.4"/><polygon points="272,90 275.6,98 268.4,98" fill="#c2410c"/><text x="286" y="165" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Des électrons à α = 20° (accélérés sous 500 V ; d = 3,0 cm ; 150 V entre les plaques)

1. À l'entrée, ½ m v₀² = 500 eV ; la part « perpendiculaire » vaut 500 × sin² 20° = 58 eV.
2. E = 150 / 0,030 = 5,0·10³ V/m.
3. y_S = 58 / 5000 = 1,2·10⁻² m : dans un champ de 5000 V/m, un électron qui avance dans le sens de E⃗ perd 5000 eV par mètre.
4. y_S < d/2 = 1,5 cm : la plaque n'est pas touchée.

:::

::: piege
**Erreur : annuler toute la vitesse au point S.** Seule v_y s'annule ; la particule continue d'avancer.
:::

::: verifie À toi : champ plus faible
Même faisceau, avec 100 V entre les plaques. Touche-t-il la plaque négative ?

---

E = 3,3·10³ V/m, y_S = 58 / 3333 = 1,75 cm > 1,5 cm : le faisceau frappe la plaque avant d'atteindre S.
:::

::: retenir
Entrée oblique : v_x constante, v_y uniformément variée ; au point le plus proche de la plaque repoussante, v_y = 0.
:::

> 🏆 Du volt au spot lumineux, tu tiens toute la chaîne. Prochaine étape : les particules dans un champ magnétique.
