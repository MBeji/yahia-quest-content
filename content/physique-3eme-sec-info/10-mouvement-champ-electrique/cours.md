# ⚡ Mouvement dans un champ électrique — accélérer et dévier une particule chargée

> 💡 «Une imprimante à jet d'encre dévie des gouttelettes chargées, un oscilloscope dévie des électrons : deux applications d'une même idée, une force constante dans un champ uniforme.»

Au chapitre 2, tu as vu le champ électrique uniforme entre deux plaques. Ce chapitre répond à la question : comment **accélérer** et **dévier** une particule chargée ? Huit notions : le travail de la force électrique, la différence de potentiel, les équipotentielles, l'accélération et le freinage, le canon à électrons, la déviation parabolique, le tir oblique, puis la sortie des plaques et l'oscilloscope. Prérequis : la relation F⃗ = qE⃗, la relation fondamentale de la dynamique (RFD) et les lois horaires du mouvement.

Conventions du chapitre : le référentiel du laboratoire est galiléen ; E = ‖E⃗‖ désigne la **valeur** du champ (positive) ; U_AB = V_A − V_B est **algébrique**. On prend e = 1,6·10⁻¹⁹ C, la masse de l'électron m = 9,1·10⁻³¹ kg et celle du proton 1,67·10⁻²⁷ kg.

## 🔋 Le travail de la force électrique

Entre deux plaques, une particule chargée passe de A à B, soit tout droit, soit par une courbe.
Le travail de la force électrique dépend-il du chemin ?

::: definition
**Travail de la force électrique** — Dans un champ uniforme E⃗, la force F⃗ = qE⃗ est constante. Quand la charge q va de A à B, son travail est le produit scalaire :

$$ W_A→B(F⃗) = F⃗ · AB⃗ = q E⃗ · AB⃗ $$

Avec un axe (x'x) de même sens que E⃗ : W = q E (x_B − x_A). W en joules (J), q en coulombs, E en N·C⁻¹, x en mètres. Ce travail ne dépend pas du chemin suivi.
:::

::: figure Deux chemins de A à B : seul compte le décalage x_B − x_A, compté suivant le champ
<svg viewBox="0 0 340 200"><title>Deux chemins de A à B entre les plaques (P) et (N) : un segment et une courbe ; la distance comptée suivant le champ vaut 5 cm</title><line x1="45" y1="28" x2="45" y2="190" stroke="#0f172a" stroke-width="5"/><line x1="300" y1="28" x2="300" y2="190" stroke="#0f172a" stroke-width="5"/><text x="45" y="19" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P) +</text><text x="300" y="19" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(N) −</text><line x1="62" y1="36" x2="278" y2="36" stroke="#94a3b8" stroke-width="1.4"/><polygon points="285,36 278,39.4 278,32.6" fill="#94a3b8"/><line x1="62" y1="180" x2="278" y2="180" stroke="#94a3b8" stroke-width="1.4"/><polygon points="285,180 278,183.4 278,176.6" fill="#94a3b8"/><text x="172" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#94a3b8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><polyline points="100,145 250,55" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><path d="M100,145 C 90,60 190,30 250,55" fill="none" stroke="#1d4ed8" stroke-width="2.4"/><line x1="100" y1="145" x2="250" y2="145" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="250" y1="145" x2="250" y2="55" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="4 3"/><text x="175" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x_B − x_A = 5 cm</text><text x="258" y="104" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3 cm</text><circle cx="100" cy="145" r="4" fill="#0f172a"/><circle cx="250" cy="55" r="4" fill="#0f172a"/><text x="90" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="262" y="51" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="190" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">chemin 1</text><text x="88" y="72" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">chemin 2</text></svg>
:::

::: exemple Un ion He²⁺ dans un champ uniforme

Valeurs d'illustration : q = +3,2·10⁻¹⁹ C, E = 2,0·10³ N·C⁻¹, x_B − x_A = 5,0 cm, décalage perpendiculaire au champ 3,0 cm.

1. La force a le sens du champ (q > 0) : F = qE = 6,4·10⁻¹⁶ N.
2. Seul le décalage suivant le champ compte : W = q E (x_B − x_A).
3. W = 3,2·10⁻¹⁹ × 2,0·10³ × 0,050 = 3,2·10⁻¹⁷ J, travail moteur.

:::

::: piege
**Erreur : prendre la longueur AB ou la longueur du chemin.** Ici AB ≈ 5,8 cm, mais seuls les 5,0 cm suivant le champ interviennent. Pendant un déplacement parallèle aux plaques, perpendiculaire à F⃗, le travail de la force électrique est nul.
:::

::: verifie À toi : l'électron qui revient
Un électron va de B à A dans le même champ. Calcule le travail de la force électrique.

---

q = −1,6·10⁻¹⁹ C et x_A − x_B = −0,050 m : W = (−1,6·10⁻¹⁹) × 2,0·10³ × (−0,050) = +1,6·10⁻¹⁷ J. Deux signes négatifs : le travail est moteur.
:::

::: retenir
W_A→B(F⃗) = q E⃗ · AB⃗ : seul le déplacement compté suivant le champ intervient, pas la forme du chemin.
:::

## 🔌 Différence de potentiel, volt et électron-volt

Le produit E⃗ · AB⃗ ne dépend que des points A et B. On l'écrit comme une différence entre deux nombres attachés à ces points.
Comment calculer un travail à partir d'un voltmètre ?

::: definition
**Différence de potentiel (d.d.p.) ou tension** — Dans un champ uniforme, V_A − V_B = E⃗ · AB⃗, où V_A est le potentiel électrique du point A. On note U_AB = V_A − V_B, en volts (V). Alors :

$$ W_A→B(F⃗) = q (V_A − V_B) $$

**Volt** : entre deux points séparés par 1 V, la force subie par une charge de 1 C fournit un travail de valeur 1 J. **Électron-volt** : 1 eV = 1,6·10⁻¹⁹ J, travail reçu par une charge e sous 1 V.
:::

| Signe de q | Signe de V_A − V_B | Travail de A vers B |
| ---------- | ------------------ | ------------------- |
| +          | +                  | moteur (W > 0)      |
| +          | −                  | résistant (W < 0)   |
| −          | +                  | résistant (W < 0)   |
| −          | −                  | moteur (W > 0)      |

::: exemple Le même ion He²⁺, avec la tension

Reprenons q = +2e, E = 2,0·10³ N·C⁻¹ et x_B − x_A = 5,0 cm.

1. Tension : V_A − V_B = E (x_B − x_A) = 2,0·10³ × 0,050 = 100 V.
2. Travail : W = q (V_A − V_B) = 3,2·10⁻¹⁹ × 100 = 3,2·10⁻¹⁷ J.
3. En électron-volts : la charge 2e sous 100 V reçoit 2 × 100 = 200 eV.

:::

::: piege
**Erreur : écrire W = q (V_B − V_A).** La formule est « départ moins arrivée ». Avec V_B − V_A, on obtient le bon nombre avec le mauvais signe.
:::

::: verifie À toi : des joules aux électron-volts
Exprime en électron-volts un travail de 4,8·10⁻¹⁷ J.

---

On divise par 1,6·10⁻¹⁹ : W = 4,8·10⁻¹⁷ / 1,6·10⁻¹⁹ = 300 eV.
:::

::: retenir
W_A→B(F⃗) = q (V_A − V_B), relation algébrique ; 1 eV = 1,6·10⁻¹⁹ J.
:::

## 🗺️ Équipotentielles et relation U = E·d

Deux plaques de cuivre trempent dans une solution de sulfate de cuivre, sous 6 V. Une sonde reliée à un voltmètre explore le liquide : en la déplaçant parallèlement aux plaques, l'affichage ne change pas.
Que révèle cette observation ?

::: definition
**Surface équipotentielle** — Ensemble de points de même potentiel. Dans un champ uniforme, ce sont des plans parallèles aux plaques, donc perpendiculaires à E⃗.

**Champ et tension** — Pour deux plaques (P) et (N) distantes de d, avec un axe perpendiculaire aux plaques, orienté de (P) vers (N) :

$$ V_P − V_N = E (x_N − x_P) = E d $$

donc E = |U| / d, en V·m⁻¹ (unité équivalente au N·C⁻¹). E⃗ est dirigé du potentiel le plus élevé vers le moins élevé.
:::

::: figure Cuve vue de dessus : les points M₁, M₂, M₃ d'une même équipotentielle indiquent la même tension
<svg viewBox="0 0 340 208"><title>Cuve vue de dessus : plaques (P) à 6 V et (N) à 0 V, surfaces équipotentielles parallèles aux plaques à 4,5 V, 3 V et 1,5 V</title><rect x="60" y="40" width="220" height="130" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/><line x1="60" y1="40" x2="60" y2="170" stroke="#0f172a" stroke-width="5"/><line x1="280" y1="40" x2="280" y2="170" stroke="#0f172a" stroke-width="5"/><text x="60" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P) 6 V</text><text x="280" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(N) 0 V</text><line x1="115" y1="46" x2="115" y2="164" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><text x="115" y="31" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,5 V</text><line x1="170" y1="46" x2="170" y2="164" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><text x="170" y="31" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3 V</text><line x1="225" y1="46" x2="225" y2="164" stroke="#1d4ed8" stroke-width="1.4" stroke-dasharray="5 4"/><text x="225" y="31" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,5 V</text><circle cx="170" cy="70" r="4" fill="#b91c1c"/><circle cx="170" cy="105" r="4" fill="#b91c1c"/><circle cx="170" cy="140" r="4" fill="#b91c1c"/><text x="179" y="74" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₁</text><text x="179" y="109" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₂</text><text x="179" y="144" text-anchor="start" font-size="11" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₃</text><line x1="75" y1="156" x2="117" y2="156" stroke="#0f172a" stroke-width="2.2"/><polygon points="125,156 117,159.4 117,152.6" fill="#0f172a"/><text x="100" y="149" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="60" y1="186" x2="280" y2="186" stroke="#0f172a" stroke-width="1.3"/><line x1="60" y1="180" x2="60" y2="192" stroke="#0f172a" stroke-width="1.6"/><line x1="280" y1="180" x2="280" y2="192" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="202" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">d = 10 cm</text></svg>
:::

::: exemple Lire le champ dans la cuve

Données d'illustration : U = V_P − V_N = 6 V et d = 10 cm.

1. E = U / d = 6 / 0,10 = 60 V·m⁻¹.
2. E⃗ va de (P), à 6 V, vers (N), à 0 V.
3. À 2,5 cm de (N), la sonde est à V − V_N = 60 × 0,025 = 1,5 V.

:::

::: piege
**Erreur : laisser d en centimètres.** 6 / 10 = 0,6 donne un champ en V·cm⁻¹ ; en V·m⁻¹ il vaut 60.
:::

::: propriete
**Ce qu'il faut savoir** — Sur une équipotentielle, V_A = V_B : le travail de la force électrique entre ces deux points est nul.
:::

::: verifie À toi : deux écarts
Dans cette cuve, quelle tension sépare deux points distants de 4,0 cm suivant le champ ? et deux points distants de 4,0 cm parallèlement aux plaques ?

---

Suivant le champ : 60 × 0,040 = 2,4 V. Parallèlement aux plaques : 0 V, les deux points sont sur la même équipotentielle.
:::

::: retenir
Équipotentielles parallèles aux plaques ; E = |U| / d ; E⃗ pointe vers les potentiels décroissants.
:::

## 🚀 Vitesse parallèle au champ : accélérer ou freiner

Une particule entre entre deux plaques avec une vitesse v⃗₀ parallèle à E⃗ (ou nulle).
Quel mouvement prend-elle ?

Le poids est ici négligeable devant la force électrique : pour un proton dans un champ de 5,0·10³ V·m⁻¹, P/F ≈ 2·10⁻¹¹.

::: definition
**Accélération dans un champ uniforme** — La RFD donne m a⃗ = q E⃗, donc :

$$ a⃗ = q E⃗ / m $$

a⃗ est constante. Comme v⃗₀ est parallèle à a⃗, le mouvement est rectiligne uniformément varié : **accéléré** si a⃗ et v⃗ ont le même sens, **retardé** sinon. Entre deux points : v² − v₀² = 2 a (x − x₀).
:::

Sous la tension |U| entre le point d'entrée et le point atteint, on obtient v² = v₀² + 2 |q| |U| / m si la force pousse dans le sens de v⃗₀, et v² = v₀² − 2 |q| |U| / m si elle s'y oppose. Une particule freinée peut s'arrêter puis faire demi-tour avant la seconde plaque.

::: figure Proton entre deux plaques : la force F a le sens de E, quel que soit le sens de la vitesse
<svg viewBox="0 0 350 208"><title>Proton dans un champ dirigé de la plaque positive vers la plaque négative : la force a le sens du champ ; il accélère si v0 a ce sens, il freine si v0 est opposé</title><line x1="60" y1="32" x2="60" y2="88" stroke="#0f172a" stroke-width="5"/><line x1="290" y1="32" x2="290" y2="88" stroke="#0f172a" stroke-width="5"/><text x="42" y="65" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="308" y="65" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><circle cx="110" cy="60" r="5" fill="#0f172a"/><line x1="116" y1="60" x2="168" y2="60" stroke="#0f172a" stroke-width="2.4"/><polygon points="176,60 168,63.4 168,56.6" fill="#0f172a"/><text x="150" y="52" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="90" y1="77" x2="132" y2="77" stroke="#b91c1c" stroke-width="2.4"/><polygon points="140,77 132,80.4 132,73.6" fill="#b91c1c"/><text x="150" y="82" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="175" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀ dans le sens de la force : accéléré</text><line x1="60" y1="122" x2="60" y2="178" stroke="#0f172a" stroke-width="5"/><line x1="290" y1="122" x2="290" y2="178" stroke="#0f172a" stroke-width="5"/><text x="42" y="155" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="308" y="155" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><circle cx="230" cy="150" r="5" fill="#0f172a"/><line x1="224" y1="150" x2="172" y2="150" stroke="#0f172a" stroke-width="2.4"/><polygon points="164,150 172,146.6 172,153.4" fill="#0f172a"/><text x="190" y="142" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="210" y1="167" x2="252" y2="167" stroke="#b91c1c" stroke-width="2.4"/><polygon points="260,167 252,170.4 252,163.6" fill="#b91c1c"/><text x="270" y="172" text-anchor="start" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="175" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀ contre la force : freiné</text><line x1="140" y1="196" x2="202" y2="196" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="210,196 202,199.4 202,192.6" fill="#1d4ed8"/><text x="224" y="200" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Proton accéléré sous 200 V

Valeurs d'illustration : v₀ = 1,0·10⁵ m·s⁻¹, d = 4,0 cm, U = 200 V, force dans le sens de v⃗₀.

1. E = U / d = 200 / 0,040 = 5,0·10³ V·m⁻¹.
2. a = eE / m = 1,6·10⁻¹⁹ × 5,0·10³ / 1,67·10⁻²⁷ = 4,8·10¹¹ m·s⁻².
3. v² = v₀² + 2 a d = 1,0·10¹⁰ + 3,8·10¹⁰ = 4,8·10¹⁰, donc v = 2,2·10⁵ m·s⁻¹.
4. Sorti des plaques, le proton ne subit plus de force : mouvement rectiligne uniforme (principe d'inertie).

:::

::: piege
**Erreur : ajouter les vitesses.** Ce sont les carrés qui s'ajoutent : v = √(v₀² + 2 |q| |U| / m), et non v₀ + √(2 |q| |U| / m).
:::

::: verifie À toi : départ au repos
Un proton part sans vitesse et franchit 500 V. Quelle est sa vitesse ?

---

v = √(2 e U / m) = √(2 × 1,6·10⁻¹⁹ × 500 / 1,67·10⁻²⁷) = 3,1·10⁵ m·s⁻¹.
:::

::: retenir
a⃗ = qE⃗ / m constante ; v² = v₀² ± 2 |q| |U| / m, et cette vitesse ne dépend pas de la distance entre les plaques.
:::

## 🔭 Le canon à électrons

Dans un tube d'oscilloscope, il faut des électrons rapides, tous lancés dans la même direction.
Comment les fabriquer ?

Un filament chauffe la **cathode** C, qui émet des électrons avec une vitesse négligeable (effet thermoélectronique). Plusieurs **anodes** cylindriques, portées à des potentiels de plus en plus élevés, les accélèrent ; le faisceau traverse leurs trous en ligne droite.

::: definition
**Vitesse à la sortie du canon** — Pour des électrons émis sans vitesse, sous la tension U entre la cathode et la dernière anode :

$$ v = √(2 e U / m) $$

Les anodes intermédiaires ne changent pas cette valeur finale.
:::

::: figure Canon à électrons : chaque tension est mesurée entre la cathode et une anode
<svg viewBox="0 0 345 196"><title>Canon à électrons : filament, cathode C, anodes cylindriques A1 et A2 ; les tensions sont mesurées entre la cathode et chaque anode</title><path d="M38 71 l -16 0 l 0 6 l 10 4 l -10 4 l 10 4 l -10 4 l 0 6 l 16 0" fill="none" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="55" x2="52" y2="115" stroke="#0f172a" stroke-width="5"/><rect x="140" y="51" width="40" height="24" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><rect x="140" y="95" width="40" height="24" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><text x="160" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₁</text><rect x="250" y="51" width="40" height="24" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><rect x="250" y="95" width="40" height="24" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/><text x="270" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A₂</text><line x1="58" y1="85" x2="327" y2="85" stroke="#0f6e56" stroke-width="2.2"/><polygon points="335,85 327,88.4 327,81.6" fill="#0f6e56"/><text x="30" y="125" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">filament</text><text x="56" y="47" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">cathode C</text><text x="215" y="77" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">électrons</text><line x1="52" y1="140" x2="160" y2="140" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="133" x2="52" y2="147" stroke="#0f172a" stroke-width="1.6"/><line x1="160" y1="133" x2="160" y2="147" stroke="#0f172a" stroke-width="1.6"/><text x="106" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₁ = 400 V</text><line x1="52" y1="172" x2="270" y2="172" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="165" x2="52" y2="179" stroke="#0f172a" stroke-width="1.6"/><line x1="270" y1="165" x2="270" y2="179" stroke="#0f172a" stroke-width="1.6"/><text x="161" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U₂ = 1 600 V</text></svg>
:::

::: exemple Vitesse au passage de chaque anode

Valeurs d'illustration : U₁ = 400 V entre C et A₁, U₂ = 1 600 V entre C et A₂.

1. En A₁ : v₁ = √(2 × 1,6·10⁻¹⁹ × 400 / 9,1·10⁻³¹) = 1,19·10⁷ m·s⁻¹.
2. En A₂ : v₂ = √(2 × 1,6·10⁻¹⁹ × 1 600 / 9,1·10⁻³¹) = 2,37·10⁷ m·s⁻¹.
3. La tension est multipliée par 4, la vitesse seulement par √4 = 2.

:::

::: piege
**Erreur : additionner les tensions des anodes.** U₂ est déjà mesurée depuis la cathode : l'électron franchit 1 600 V en tout, pas 400 + 1 600.
:::

::: verifie À toi : une seule anode
Quelle vitesse a un électron qui atteint une anode sous 250 V ?

---

v = √(2 × 1,6·10⁻¹⁹ × 250 / 9,1·10⁻³¹) = 9,4·10⁶ m·s⁻¹.
:::

::: retenir
v = √(2eU/m) avec U entre la cathode et la dernière anode : v croît comme √U.
:::

## 🎯 Vitesse perpendiculaire au champ : la parabole

Un proton entre en O entre deux plaques horizontales avec une vitesse v⃗₀ horizontale.
Quelle courbe suit-il ?

::: definition
**Équations du mouvement** — Axe Ox suivant v⃗₀, axe Oy dans le sens de la force. Alors aₓ = 0 et a_y = |q| E / m :

$$ x = v₀ t $$

$$ y = ½ (|q| E / m) t² $$

En éliminant t = x / v₀ : y = |q| E x² / (2 m v₀²). La trajectoire est un **arc de parabole**.
:::

::: figure Proton dans un champ vertical : la vitesse initiale est horizontale, la force verticale
<svg viewBox="0 0 345 226"><title>Proton entrant en O avec une vitesse perpendiculaire au champ : champ et force vers le bas, trajectoire parabolique jusqu à la sortie S</title><line x1="60" y1="10" x2="300" y2="10" stroke="#0f172a" stroke-width="5"/><line x1="60" y1="190" x2="300" y2="190" stroke="#0f172a" stroke-width="5"/><text x="312" y="14" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="312" y="195" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="25" y1="100" x2="335" y2="100" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><text x="335" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><line x1="60" y1="16" x2="60" y2="175" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="60" y1="140" x2="60" y2="172" stroke="#94a3b8" stroke-width="1.4"/><polygon points="60,180 56.6,172 63.4,172" fill="#94a3b8"/><text x="51" y="178" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="60,100 72,100.1 84,100.6 96,101.3 108,102.3 120,103.6 132,105.2 144,107.1 156,109.2 168,111.7 180,114.4 192,117.4 204,120.7 216,124.3 228,128.2 240,132.4 252,136.9 264,141.6 276,146.7 288,152 300,157.6" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><circle cx="60" cy="100" r="4" fill="#0f172a"/><text x="50" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="300" cy="157.6" r="4" fill="#0f6e56"/><text x="311" y="162.6" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="15" y1="86" x2="47" y2="86" stroke="#0f172a" stroke-width="2.4"/><polygon points="55,86 47,89.4 47,82.6" fill="#0f172a"/><text x="32" y="78" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="110" y1="30" x2="110" y2="56" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="110,64 106.6,56 113.4,56" fill="#1d4ed8"/><text x="122" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="228" cy="128.2" r="3.5" fill="#0f6e56"/><line x1="228" y1="128.2" x2="228" y2="154.2" stroke="#b91c1c" stroke-width="2.4"/><polygon points="228,162.2 224.6,154.2 231.4,154.2" fill="#b91c1c"/><text x="216" y="156.2" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><line x1="60" y1="205" x2="300" y2="205" stroke="#0f172a" stroke-width="1.6"/><line x1="60" y1="199" x2="60" y2="211" stroke="#0f172a" stroke-width="1.6"/><line x1="300" y1="199" x2="300" y2="211" stroke="#0f172a" stroke-width="1.6"/><text x="180" y="220" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ = 8,0 cm</text></svg>
:::

::: exemple Ordonnée de sortie d'un proton

Valeurs d'illustration : v₀ = 4,0·10⁵ m·s⁻¹, E = 1,0·10⁴ V·m⁻¹, ℓ = 8,0 cm, plaques distantes de 6,0 cm, O à mi-distance.

1. a_y = eE / m = 9,6·10¹¹ m·s⁻².
2. Durée de traversée : t = ℓ / v₀ = 0,080 / 4,0·10⁵ = 2,0·10⁻⁷ s.
3. y_S = ½ a_y t² = ½ × 9,6·10¹¹ × 4,0·10⁻¹⁴ = 1,9·10⁻² m = 1,9 cm.
4. 1,9 cm < 3,0 cm : le proton sort sans toucher la plaque.

:::

::: piege
**Erreur : croire que la vitesse horizontale augmente.** La force est perpendiculaire à Ox : vₓ = v₀ pendant toute la traversée.
:::

::: verifie À toi : la vitesse en S
Pour ce proton, calcule v_y puis la valeur de la vitesse en S.

---

v_y = a_y t = 9,6·10¹¹ × 2,0·10⁻⁷ = 1,9·10⁵ m·s⁻¹ ; v = √(vₓ² + v_y²) = 4,4·10⁵ m·s⁻¹.
:::

::: retenir
x = v₀ t, y = ½ (|q| E / m) t² : mouvement uniforme sur Ox, uniformément varié sur Oy, trajectoire parabolique.
:::

## 📐 Le cas général : vitesse oblique

La particule entre maintenant avec v⃗₀ faisant un angle α avec l'axe Ox, perpendiculaire à E⃗.
La trajectoire reste-t-elle une parabole ?

::: definition
**Trajectoire oblique** — Ox perpendiculaire à E⃗, Oy parallèle aux lignes de champ, orienté du côté où pointe v⃗₀, a_y = valeur **algébrique** de l'accélération :

$$ x = (v₀ cos α) t $$

$$ y = ½ a_y t² + (v₀ sin α) t $$

$$ y = a_y x² / (2 v₀² cos² α) + x tan α $$

C'est encore un arc de parabole. Au **sommet** H, v_y = 0 et la vitesse vaut v₀ cos α.
:::

::: figure Proton lancé vers le haut, plaque positive en haut : le champ le ramène vers le bas
<svg viewBox="0 0 350 182"><title>Proton lancé obliquement vers le haut dans un champ dirigé vers le bas : arc de parabole, sommet H à x = 2 cm, retour sur l axe à x = 4 cm</title><line x1="55" y1="30" x2="325" y2="30" stroke="#0f172a" stroke-width="5"/><line x1="55" y1="170" x2="325" y2="170" stroke="#0f172a" stroke-width="5"/><text x="40" y="35" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="40" y="175" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="30" y1="130" x2="332" y2="130" stroke="#94a3b8" stroke-width="1.4"/><polygon points="340,130 332,133.4 332,126.6" fill="#94a3b8"/><text x="338" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><line x1="55" y1="162" x2="55" y2="50" stroke="#94a3b8" stroke-width="1.4"/><polygon points="55,42 58.4,50 51.6,50" fill="#94a3b8"/><text x="46" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><polyline points="55,130 61,124.2 67,118.6 73,113.3 79,108.4 85,103.8 91,99.4 97,95.3 103,91.6 109,88.2 115,85 121,82.1 127,79.6 133,77.3 139,75.4 145,73.8 151,72.4 157,71.3 163,70.6 169,70.2 175,70 181,70.2 187,70.6 193,71.3 199,72.4 205,73.8 211,75.4 217,77.3 223,79.6 229,82.2 235,85 241,88.2 247,91.6 253,95.3 259,99.4 265,103.8 271,108.4 277,113.4 283,118.6 289,124.1 295,130" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><circle cx="55" cy="130" r="4" fill="#0f172a"/><text x="45" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="55" y1="130" x2="89.3" y2="95.7" stroke="#0f172a" stroke-width="2.4"/><polygon points="95,90 91.7,98.1 86.9,93.3" fill="#0f172a"/><text x="77" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><path d="M77,130 A22,22 0 0 0 70.6,114.4" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="89" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><circle cx="175" cy="70" r="4" fill="#0f6e56"/><line x1="175" y1="70" x2="175" y2="130" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><text x="175" y="46" text-anchor="middle" font-size="11" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sommet H</text><line x1="175" y1="70" x2="209" y2="70" stroke="#0f172a" stroke-width="2.4"/><polygon points="217,70 209,73.4 209,66.6" fill="#0f172a"/><text x="225" y="74" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v_H</text><text x="175" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2 cm</text><circle cx="295" cy="130" r="4" fill="#0f6e56"/><text x="295" y="145" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4 cm</text><line x1="285" y1="45" x2="285" y2="72" stroke="#1d4ed8" stroke-width="2.4"/><polygon points="285,80 281.6,72 288.4,72" fill="#1d4ed8"/><text x="297" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Un proton lancé à 45°

Valeurs d'illustration : v₀ = 2,0·10⁵ m·s⁻¹, α = 45°, a_y = −1,0·10¹² m·s⁻², x et y en mètres.

1. cos² 45° = 0,50 et tan 45° = 1, donc y = −25 x² + x.
2. Au sommet la pente est nulle : −50 x + 1 = 0, soit x = 0,020 m.
3. Ordonnée du sommet : y = −25 × 0,020² + 0,020 = 0,010 m.
4. Retour sur l'axe : y = 0 pour x = 0,040 m.

:::

::: piege
**Erreur : échanger cos α et sin α.** La composante le long de Ox, adjacente à l'angle, est v₀ cos α ; celle le long de Oy est v₀ sin α.
:::

::: verifie À toi : polarité inversée
On échange les bornes du générateur, sans rien changer d'autre. Quelle est la nouvelle équation ?

---

a_y change de signe : y = +25 x² + x. Le proton s'écarte de plus en plus de l'axe, sans sommet.
:::

::: retenir
Vitesse oblique : projeter v⃗₀ en v₀ cos α et v₀ sin α ; la trajectoire est une parabole.
:::

## 📺 La sortie des plaques et l'oscilloscope

Après le point de sortie S, il n'y a plus de champ : la particule suit en ligne droite, à vitesse constante, la tangente à la parabole en S.
Où frappe-t-elle l'écran ?

::: definition
**Angle de déviation et déflexion** — Pour v⃗₀ perpendiculaire à E⃗, plaques de longueur ℓ :

$$ tan β = v_y / v₀ = |q| E ℓ / (m v₀²) = |q| |U| ℓ / (m d v₀²) $$

La tangente en S passe par I, milieu de la zone de champ. Avec L la distance de I à l'écran : Y = L tan β. La **déflexion** Y est proportionnelle à la tension U. La **sensibilité verticale** est U / Y (V·cm⁻¹ ou V par division).
:::

L'**oscilloscope** est un tube vidé d'air (les électrons ne heurtent pas de molécules) : un canon, des plaques horizontales qui dévient le faisceau verticalement, des plaques verticales qui le dévient horizontalement, et un écran luminescent où apparaît le **spot**. Ici on l'étudie sans balayage horizontal.

::: figure La droite SS′ prolongée passe par I : le triangle de sommet I donne Y = L tan β (angle exagéré)
<svg viewBox="0 0 350 230"><title>Après la sortie S, l électron va en ligne droite jusqu au point S prime de l écran ; la tangente en S prolongée passe par I, milieu de la zone de champ</title><line x1="40" y1="68" x2="150" y2="68" stroke="#0f172a" stroke-width="5"/><line x1="40" y1="152" x2="150" y2="152" stroke="#0f172a" stroke-width="5"/><text x="30" y="72" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="30" y="158" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="15" y1="110" x2="310" y2="110" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><polyline points="40,110 45.5,110 51,109.8 56.5,109.6 62,109.3 67.5,109 73,108.5 78.5,108 84,107.4 89.5,106.7 95,105.9 100.5,105 106,104.1 111.5,103 117,101.9 122.5,100.7 128,99.4 133.5,98.1 139,96.6 144.5,95.1 150,93.5" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/><line x1="150" y1="93.5" x2="310" y2="45.5" stroke="#0f6e56" stroke-width="2.6"/><line x1="95" y1="110" x2="150" y2="93.5" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="5 4"/><line x1="310" y1="18" x2="310" y2="180" stroke="#0f172a" stroke-width="4"/><text x="310" y="196" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">écran</text><circle cx="40" cy="110" r="4" fill="#0f172a"/><text x="34" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="95" cy="110" r="4" fill="#0f172a"/><text x="95" y="127" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><circle cx="150" cy="93.5" r="4" fill="#0f6e56"/><text x="158" y="110.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><circle cx="310" cy="110" r="4" fill="#0f172a"/><text x="320" y="124" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O′</text><circle cx="310" cy="45.5" r="4" fill="#0f6e56"/><text x="320" y="49.5" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S′</text><path d="M123,110 A28,28 0 0 0 121.8,102" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="131" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">β</text><line x1="327" y1="110" x2="327" y2="45.5" stroke="#0f172a" stroke-width="1.6"/><line x1="322" y1="110" x2="332" y2="110" stroke="#0f172a" stroke-width="1.6"/><line x1="322" y1="45.5" x2="332" y2="45.5" stroke="#0f172a" stroke-width="1.6"/><text x="336" y="81.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Y</text><line x1="95" y1="172" x2="310" y2="172" stroke="#0f172a" stroke-width="1.6"/><line x1="95" y1="166" x2="95" y2="178" stroke="#0f172a" stroke-width="1.6"/><line x1="310" y1="166" x2="310" y2="178" stroke="#0f172a" stroke-width="1.6"/><text x="205" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><line x1="40" y1="210" x2="150" y2="210" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="204" x2="40" y2="216" stroke="#0f172a" stroke-width="1.6"/><line x1="150" y1="204" x2="150" y2="216" stroke="#0f172a" stroke-width="1.6"/><text x="95" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text></svg>
:::

::: exemple Déflexion et sensibilité

Valeurs d'illustration : électrons du canon (v₀ = 2,37·10⁷ m·s⁻¹), ℓ = 4,0 cm, d = 1,6 cm, U = 64 V, L = 24 cm.

1. tan β = e U ℓ / (m d v₀²) = 0,050.
2. Sortie : la droite partant de I donne y_S = (ℓ/2) tan β = 1,0 mm, bien moins que d/2.
3. Y = L tan β = 24 × 0,050 = 1,2 cm.
4. Sensibilité : U / Y = 64 / 1,2 ≈ 53 V·cm⁻¹.

:::

::: piege
**Erreur : prolonger la parabole jusqu'à l'écran.** Hors du champ, aucune force ne courbe la trajectoire : elle est droite.
:::

::: verifie À toi : un écran plus loin
Dans ce montage, on porte L à 48 cm. Que devient Y sous 64 V ?

---

tan β est inchangée et Y = L tan β : la déflexion double, Y = 2,4 cm.
:::

::: retenir
Hors du champ, trajectoire droite ; tan β = |q| |U| ℓ / (m d v₀²) ; Y = L tan β, proportionnelle à U.
:::

> 🏆 Tu sais suivre une particule chargée de la cathode à l'écran : sa tension, sa vitesse, sa parabole et son point d'impact. Au chapitre suivant, c'est un champ magnétique qui la dévie.
