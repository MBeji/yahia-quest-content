# ⚡ Interaction électrique — de la loi de Coulomb au champ électrique

> 💡 «Une force qui agit sans contact : pour la comprendre, on apprend à décrire l'espace lui-même.»

Entre un nuage d'orage et le sol, aucun fil, et pourtant des charges agissent les unes sur les autres. Ce chapitre construit les outils vectoriels qui décrivent cette action, en huit notions. Tu as besoin des vecteurs, de leurs composantes dans un repère, de la trigonométrie et de l'équilibre d'un solide soumis à trois forces.

## 🔋 Charges électriques et interaction

Un bâton d'ébonite frotté avec de la laine repousse un autre bâton d'ébonite frotté, mais attire un bâton de verre frotté.
Combien d'espèces de charges faut-il pour expliquer ces deux effets ?

::: definition
**Électrisation** — Le frottement transfère des électrons d'un corps à l'autre. Un **excès** d'électrons donne une charge négative, un **défaut** d'électrons une charge positive. Deux charges de même signe se **repoussent**, deux charges de signes contraires s'**attirent**.
:::

La charge se mesure en coulomb (C). Elle est un multiple de la charge élémentaire e = 1,6·10⁻¹⁹ C :

$$ |q| = n·e $$

::: exemple La laine et l'ébonite

Valeur d'illustration : au cours du frottement, 2,5·10¹⁰ électrons passent de la laine à l'ébonite.

1. La charge déplacée vaut n·e = 2,5·10¹⁰ × 1,6·10⁻¹⁹ = 4,0·10⁻⁹ C.
2. L'ébonite a reçu des électrons : q = −4,0 nC, car il y a excès.
3. La laine les a perdus : q′ = +4,0 nC, car il y a défaut.
4. Vérification : q + q′ = 0, le frottement n'a fait que déplacer des charges.

:::

> ⚠️ Piège classique : « un corps devient positif en recevant des charges positives ». Seuls les électrons se déplacent : un corps positif en a **perdu**.

::: verifie À toi : compter les électrons
Une petite sphère porte q = −9,6 nC. Combien d'électrons a-t-elle en excès ?

---

n = |q| / e = 9,6·10⁻⁹ / 1,6·10⁻¹⁹ = 6,0·10¹⁰ électrons.
:::

::: retenir
Seuls les électrons se déplacent : excès = charge négative, défaut = charge positive, et n = |q| / e.
:::

## 🧲 La loi de Coulomb sous forme vectorielle

Dans un repère orthonormé de vecteurs unitaires x⃗ et y⃗, une charge q(A) = +0,20 µC est en A(0 ; 0) et une charge q(B) = −0,50 µC en B(6,0 cm ; 8,0 cm) (valeurs d'illustration).
Quelles sont les composantes de la force exercée par (A) sur (B) ?

::: definition
**Loi de Coulomb** — Entre deux objets ponctuels immobiles, i⃗ étant le vecteur unitaire de (AB) dirigé de A vers B :

$$ F⃗(A/B) = K·(q(A)·q(B) / AB²)·i⃗ $$

Dans le vide ou l'air, K = 1/(4πε₀) = 9·10⁹ N·m²·C⁻². Ici les charges sont prises avec leur signe.
:::

La force exercée par (B) sur (A) est l'opposée : F⃗(B/A) = −F⃗(A/B). La valeur commune est F = K·|q(A)|·|q(B)| / AB².

::: figure La force F(A/B) est appliquée en B ; comme les charges sont de signes contraires, elle est de sens contraire à i
<svg viewBox="0 0 300 240"><title>Repère x, y ; A à l'origine, B plus haut à droite ; vecteur unitaire i de A vers B ; force F(A/B) appliquée en B et dirigée vers A</title><line x1="70" y1="200" x2="263" y2="200" stroke="#94a3b8" stroke-width="1.4"/><polygon points="270,200 261,204.1 261,195.9" fill="#94a3b8"/><line x1="70" y1="200" x2="70" y2="27" stroke="#94a3b8" stroke-width="1.4"/><polygon points="70,20 74,29 66,29" fill="#94a3b8"/><text x="266" y="216" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="58" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><line x1="70" y1="200" x2="178" y2="56" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="70" y1="200" x2="98.8" y2="161.6" stroke="#0f172a" stroke-width="2.4"/><polygon points="103,156 100.8,165.6 94.4,160.8" fill="#0f172a"/><text x="108" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="178" y1="56" x2="143.2" y2="102.4" stroke="#0f6e56" stroke-width="2.8"/><polygon points="139,108 141.2,98.4 147.6,103.2" fill="#0f6e56"/><text x="119" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text><circle cx="70" cy="200" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="204.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="178" cy="56" r="10" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="178" y="60.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="64" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="198" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Des coordonnées à la force

1. AB = √(6,0² + 8,0²) = 10 cm = 0,10 m.
2. i⃗ = AB⃗ / AB = 0,60·x⃗ + 0,80·y⃗, car on divise chaque composante de AB⃗ par sa longueur.
3. F = 9·10⁹ × 0,20·10⁻⁶ × 0,50·10⁻⁶ / (0,10)² = 0,090 N.
4. q(A)·q(B) < 0, donc F⃗(A/B) = −0,090·i⃗ : la charge en B est attirée vers A.
5. F⃗(A/B) = −0,054·x⃗ − 0,072·y⃗ (en N). Vérification : √(0,054² + 0,072²) = 0,090 N.

:::

> ⚠️ Piège classique : écrire AB au dénominateur au lieu de AB². La force varie en 1/AB² : si la distance triple, elle est divisée par 9, pas par 3.

::: propriete
**Ce qu'il faut savoir** — Les deux forces ont la même valeur, même si les charges sont très différentes. Le signe de q(A)·q(B) donne le sens. Dans un milieu diélectrique, ε₀ est remplacée par ε = ε₀·εᵣ.
:::

::: verifie À toi : l'autre force
Avec les mêmes points, q(A) = −0,30 µC et q(B) = −0,40 µC. Donne les composantes de F⃗(B/A).

---

F = 9·10⁹ × 0,30·10⁻⁶ × 0,40·10⁻⁶ / (0,10)² = 0,108 N. Le produit est positif : F⃗(A/B) = +0,108·i⃗. Donc F⃗(B/A) = −0,108·i⃗ = −0,065·x⃗ − 0,086·y⃗ (en N).
:::

::: retenir
F⃗(A/B) = K·q(A)·q(B)/AB² · i⃗ avec i⃗ de A vers B, et F⃗(B/A) = −F⃗(A/B).
:::

## 🔭 Le champ électrique

En un point M voisin d'un corps chargé fixe, on place successivement plusieurs charges témoins positives (valeurs d'illustration) :

| q (nC) | 2,0 | 4,0 | 6,0 |
| --- | --- | --- | --- |
| F (µN) | 5,0 | 10 | 15 |

La force change avec q. Qu'est-ce qui, au point M, ne change pas ?

::: definition
**Champ électrique** — Un champ électrique règne dans une région si un corps électrisé y subit une force électrique. En un point M, le vecteur champ est le rapport F⃗/q, indépendant de la charge témoin q :

$$ F⃗ = q·E⃗(M) $$

La valeur de E⃗ s'exprime en N·C⁻¹ ou V·m⁻¹.
:::

::: figure Le champ E en M est le même dans les deux cas ; seul le signe de la charge change le sens de la force F
<svg viewBox="0 0 260 140"><title>Même champ E en M ; charge positive : F de même sens que E ; charge négative : F de sens contraire</title><circle cx="120" cy="35" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="120" y="39.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="120" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><line x1="132" y1="25" x2="193" y2="25" stroke="#0f172a" stroke-width="2.2"/><polygon points="200,25 191,29.1 191,20.9" fill="#0f172a"/><text x="204" y="29" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="132" y1="43" x2="185" y2="43" stroke="#0f6e56" stroke-width="2.8"/><polygon points="192,43 183,47 183,39" fill="#0f6e56"/><text x="204" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><circle cx="120" cy="103" r="10" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="120" y="107.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="120" y="127" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><line x1="132" y1="93" x2="193" y2="93" stroke="#0f172a" stroke-width="2.2"/><polygon points="200,93 191,97 191,89" fill="#0f172a"/><text x="204" y="97" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="108" y1="111" x2="55" y2="111" stroke="#0f6e56" stroke-width="2.8"/><polygon points="48,111 57,107 57,115" fill="#0f6e56"/><text x="36" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

::: exemple Exploiter le tableau

1. Pour la première colonne : F/q = 5,0·10⁻⁶ / 2,0·10⁻⁹ = 2,5·10³ N·C⁻¹.
2. Les deux autres colonnes donnent le même rapport : F est proportionnelle à q, donc ce rapport caractérise le point M.
3. On place maintenant en M une charge q = −8,0 nC : F = |q|·E = 8,0·10⁻⁹ × 2,5·10³ = 2,0·10⁻⁵ N.
4. q < 0 : F⃗ est de sens contraire à E⃗, donc contraire aux forces du tableau.

:::

> ⚠️ Piège classique : « si je double la charge témoin, le champ en M double ». La force double, le rapport F/q reste le même : le champ ne dépend pas de la charge placée en M.

::: propriete
**Sens de la force** — Si q > 0, F⃗ a le sens de E⃗ ; si q < 0, F⃗ a le sens contraire. Dans les deux cas F = |q|·E, et E⃗ existe même si aucune charge n'est placée en M.
:::

::: verifie À toi : d'une charge à l'autre
Une charge de +4,0 µC placée en un point subit une force de 0,020 N. Quelle force subirait au même point une charge de −1,0 µC ?

---

E = 0,020 / 4,0·10⁻⁶ = 5,0·10³ N·C⁻¹. La force vaut 1,0·10⁻⁶ × 5,0·10³ = 5,0·10⁻³ N, de sens contraire à la première.
:::

::: retenir
E⃗(M) = F⃗/q décrit le point M, pas la charge témoin : F⃗ = q·E⃗.
:::

## 🌾 Lignes de champ et spectre électrique

Dans de l'huile de paraffine où plongent des conducteurs chargés, des grains légers se disposent en files régulières.
Que dessinent ces files ?

::: definition
**Ligne de champ** — Ligne tangente en chacun de ses points au vecteur E⃗, et orientée dans le sens de E⃗. L'ensemble des lignes de champ forme le **spectre électrique**.
:::

::: figure En P et en R, le vecteur E est tangent à la ligne de champ, dans le sens de son orientation
<svg viewBox="0 0 320 180"><title>Une ligne de champ courbe orientée ; en P et en R, le vecteur E est tangent à la ligne et de même sens</title><path d="M30 150 C90 20 210 20 280 110" fill="none" stroke="#0f172a" stroke-width="1.6"/><polygon points="165.1,46.8 156.1,50.8 156.2,42.7" fill="#0f172a"/><line x1="67.6" y1="92.2" x2="104.9" y2="51.8" stroke="#0f6e56" stroke-width="2.6"/><polygon points="109.7,46.7 106.5,56 100.6,50.5" fill="#0f6e56"/><circle cx="67.6" cy="92.2" r="3.2" fill="#0f172a"/><text x="63.6" y="110.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="121.7" y="48.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="245.5" y1="75.7" x2="289.4" y2="108.8" stroke="#0f6e56" stroke-width="2.6"/><polygon points="295,113 285.4,110.8 290.3,104.3" fill="#0f6e56"/><circle cx="245.5" cy="75.7" r="3.2" fill="#0f172a"/><text x="241.5" y="93.7" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="307" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Pourquoi un grain s'aligne

1. Un grain allongé placé dans E⃗ porte à ses extrémités les charges +|q′| et −|q′|.
2. Elles subissent |q′|·E⃗ et −|q′|·E⃗ : deux forces opposées, car F⃗ = q·E⃗.
3. Ces deux forces forment un couple qui fait tourner le grain.
4. Le grain s'arrête quand son axe a la direction de E⃗ : la file de grains matérialise la ligne.

:::

> ⚠️ Piège classique : tracer E⃗ perpendiculairement à la ligne. E⃗ est **tangent** à la ligne : en un point d'une ligne courbe, on trace d'abord la tangente.

::: propriete
**Lire un spectre** — La direction de E⃗ est celle de la tangente, son sens celui de la flèche. Le long d'une ligne droite, la direction ne change pas ; le long d'une courbe, elle change.
:::

::: verifie À toi : ligne circulaire
Une ligne de champ est un arc de cercle. Quel angle fait E⃗, en un point P de cet arc, avec le rayon qui aboutit en P ?

---

Un angle droit : E⃗ est porté par la tangente en P, et la tangente à un cercle est perpendiculaire au rayon.
:::

::: retenir
Une ligne de champ est tangente à E⃗ et orientée comme lui ; les lignes forment le spectre.
:::

## ⚛️ Le champ d'une charge ponctuelle

Une charge Q est fixée en O. Une charge témoin q placée en M subit la force de Coulomb K·(Q·q / OM²)·u⃗, où u⃗ est dirigé de O vers M.
Que reste-t-il quand on retire la charge témoin ?

::: definition
**Champ créé par Q** — En identifiant q·E⃗(M) avec la force de Coulomb, on obtient :

$$ E⃗(M) = K·(Q / OM²)·u⃗ $$

Le champ est **centrifuge** si Q > 0 et **centripète** si Q < 0. Sa valeur est E = K·|Q| / OM².
:::

::: figure Les lignes de champ d'une charge positive sont des droites issues de O ; en M, le champ est porté par (OM) et s'éloigne de O
<svg viewBox="0 0 280 260"><title>Droites issues de la charge positive placée en O, orientées vers l'extérieur ; le champ en M est porté par la droite OM et s'éloigne de O</title><line x1="151" y1="140" x2="245" y2="140" stroke="#94a3b8" stroke-width="1.1"/><polygon points="206,140 198,143.6 198,136.4" fill="#94a3b8"/><line x1="147.8" y1="132.2" x2="214.2" y2="65.8" stroke="#94a3b8" stroke-width="1.1"/><polygon points="186.7,93.3 183.6,101.5 178.5,96.4" fill="#94a3b8"/><line x1="140" y1="129" x2="140" y2="35" stroke="#94a3b8" stroke-width="1.1"/><polygon points="140,74 143.6,82 136.4,82" fill="#94a3b8"/><line x1="132.2" y1="132.2" x2="65.8" y2="65.8" stroke="#94a3b8" stroke-width="1.1"/><polygon points="93.3,93.3 101.5,96.4 96.4,101.5" fill="#94a3b8"/><line x1="129" y1="140" x2="35" y2="140" stroke="#94a3b8" stroke-width="1.1"/><polygon points="74,140 82,136.4 82,143.6" fill="#94a3b8"/><line x1="132.2" y1="147.8" x2="65.8" y2="214.2" stroke="#94a3b8" stroke-width="1.1"/><polygon points="93.3,186.7 96.4,178.5 101.5,183.6" fill="#94a3b8"/><line x1="140" y1="151" x2="140" y2="245" stroke="#94a3b8" stroke-width="1.1"/><polygon points="140,206 136.4,198 143.6,198" fill="#94a3b8"/><line x1="147.8" y1="147.8" x2="214.2" y2="214.2" stroke="#94a3b8" stroke-width="1.1"/><polygon points="186.7,186.7 178.5,183.6 183.6,178.5" fill="#94a3b8"/><line x1="140" y1="140" x2="200" y2="60" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="4 3"/><circle cx="200" cy="60" r="3.2" fill="#0f172a"/><line x1="200" y1="60" x2="228.8" y2="21.6" stroke="#0f6e56" stroke-width="2.6"/><polygon points="233,16 230.8,25.6 224.4,20.8" fill="#0f6e56"/><text x="188" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="244" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="140" cy="140" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="140" y="144.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="136" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

::: exemple Composantes du champ en M

Valeurs d'illustration : Q = +2,0 nC en O ; M(3,0 cm ; 4,0 cm).

1. OM = √(3,0² + 4,0²) = 5,0 cm = 0,050 m.
2. u⃗ = OM⃗ / OM = 0,60·x⃗ + 0,80·y⃗.
3. E = 9·10⁹ × 2,0·10⁻⁹ / (0,050)² = 7,2·10³ N·C⁻¹.
4. Q > 0, donc E⃗ = E·u⃗ = 4,32·10³·x⃗ + 5,76·10³·y⃗ (en N·C⁻¹).

:::

> ⚠️ Piège classique : annoncer une valeur négative pour le champ d'une charge négative. Une valeur est positive ; le signe de Q intervient dans le **sens** du vecteur.

::: propriete
**Spectre** — Les lignes de champ d'une charge ponctuelle sont des droites passant par la charge, dans toutes les directions. La valeur du champ est la même en tous les points d'une sphère centrée sur la charge, mais le vecteur ne l'est pas.
:::

::: verifie À toi : une charge négative
Q = −1,0 nC est en O. Écris E⃗ au point N(0 ; −10 cm).

---

E = 9·10⁹ × 1,0·10⁻⁹ / (0,10)² = 9,0·10² N·C⁻¹. Le champ est centripète : de N vers O, c'est-à-dire vers les y croissants. E⃗ = +9,0·10²·y⃗ (en N·C⁻¹).
:::

::: retenir
E⃗ = K·Q/OM² · u⃗, u⃗ de O vers M : centrifuge si Q > 0, centripète si Q < 0.
:::

## ➕ Deux charges : superposition et spectres

Une charge de +9,0 nC est en A et une charge de −4,0 nC en B, avec AB = 10 cm (valeurs d'illustration).
Existe-t-il, sur la droite (AB), un point où le champ est nul ?

::: propriete
**Superposition** — En un point M, les champs créés par deux charges s'ajoutent **vectoriellement** :

$$ E⃗ = E⃗₁ + E⃗₂ $$

On calcule E⃗₁ et E⃗₂, puis on additionne leurs composantes dans un repère. La règle vaut pour trois charges ou plus, et pour les forces : F⃗ = F⃗₁ + F⃗₂.
:::

::: figure Charges de signes contraires : des lignes de champ relient la charge positive à la charge négative
<svg viewBox="0 0 300 200"><title>Spectre de deux charges de signes contraires : des lignes partent de la charge positive en A et aboutissent à la charge négative en B</title><path d="M107 100 L116 100 L125 100 L134 100 L143 100 L152 100 L161 100 L170 100 L179 100 L188 100 L194 100" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="152,100 144,103.6 144,96.4" fill="#0f172a"/><path d="M103.5 108.5 L110 114.7 L116.9 120.5 L124.2 125.7 L132.1 130 L140.7 132.8 L149.6 133.9 L158.5 133 L167.1 130.3 L175.1 126.2 L182.5 121 L189.4 115.2 L195.9 109.1 L195.9 109.1" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="149.6,133.9 141.5,137.4 141.6,130.2" fill="#0f172a"/><path d="M103.5 91.5 L110 85.3 L116.9 79.5 L124.2 74.3 L132.1 70 L140.7 67.2 L149.6 66.1 L158.5 67 L167.1 69.7 L175.1 73.8 L182.5 79 L189.4 84.8 L195.9 90.9 L195.9 90.9" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="149.6,66.1 141.6,69.8 141.5,62.6" fill="#0f172a"/><path d="M95 112 L95.2 121 L95.9 130 L97.1 138.9 L98.9 147.7 L101.5 156.3 L105 164.6 L109.5 172.4 L115 179.5 L121.5 185.7 L129 190.7 L134.5 193.2" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="102.6,159.1 96.3,153 103,150.3" fill="#0f172a"/><path d="M95 88 L95.2 79 L95.9 70 L97.1 61.1 L98.9 52.3 L101.5 43.7 L105 35.4 L109.5 27.6 L115 20.5 L121.5 14.3 L129 9.3 L134.5 6.8" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="102.6,40.9 103,49.7 96.3,47" fill="#0f172a"/><path d="M85.8 107.7 L79 113.6 L72.3 119.6 L65.7 125.7 L59.3 132 L53 138.5 L46.9 145.1 L40.9 151.8 L35.2 158.8 L29.6 165.9 L24.3 173.1 L19.1 180.5 L14.2 188 L11 193.1" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="44.9,147.3 47.5,138.9 52.9,143.7" fill="#0f172a"/><path d="M85.8 92.3 L79 86.4 L72.3 80.4 L65.7 74.3 L59.3 68 L53 61.5 L46.9 54.9 L40.9 48.2 L35.2 41.2 L29.6 34.1 L24.3 26.9 L19.1 19.5 L14.2 12 L11 6.9" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="44.9,52.7 52.9,56.3 47.5,61.1" fill="#0f172a"/><path d="M214.2 107.7 L221 113.6 L227.7 119.6 L234.3 125.7 L240.7 132 L247 138.5 L253.1 145.1 L259.1 151.8 L264.8 158.8 L270.4 165.9 L275.7 173.1 L280.9 180.5 L285.8 188 L289 193.1" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="255.1,147.3 263.1,150.9 257.7,155.7" fill="#0f172a"/><path d="M214.2 92.3 L221 86.4 L227.7 80.4 L234.3 74.3 L240.7 68 L247 61.5 L253.1 54.9 L259.1 48.2 L264.8 41.2 L270.4 34.1 L275.7 26.9 L280.9 19.5 L285.8 12 L289 6.9" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="255.1,52.7 257.7,44.3 263.1,49.1" fill="#0f172a"/><path d="M205 112 L204.8 121 L204.1 130 L202.9 138.9 L201.1 147.7 L198.5 156.3 L195 164.6 L190.5 172.4 L185 179.5 L178.5 185.7 L171 190.7 L165.5 193.2" fill="none" stroke="#0f172a" stroke-width="1.3"/><path d="M205 88 L204.8 79 L204.1 70 L202.9 61.1 L201.1 52.3 L198.5 43.7 L195 35.4 L190.5 27.6 L185 20.5 L178.5 14.3 L171 9.3 L165.5 6.8" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="200.2,152.1 200.5,160.9 193.9,158.3" fill="#0f172a"/><polygon points="200.2,47.9 193.9,41.7 200.5,39.1" fill="#0f172a"/><circle cx="95" cy="100" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="95" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="205" cy="100" r="10" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="205" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="95" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="205" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: figure Charges de même signe : les lignes de champ s'écartent et aucune ne relie les deux charges
<svg viewBox="0 0 300 200"><title>Spectre de deux charges positives : les lignes s'écartent et aucune ne relie A à B</title><path d="M106.3 104.1 L114.7 107.3 L123 110.9 L130.8 115.2 L137.5 121.2 L141.8 129.1 L143.9 137.8 L144.9 146.8 L145.4 155.7 L145.7 164.7 L145.7 173.7 L145.7 182.7 L145.7 191.7 L145.7 191.7" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="143.9,137.8 139.1,130.5 146.2,129.3" fill="#0f172a"/><path d="M106.3 95.9 L114.7 92.7 L123 89.1 L130.8 84.8 L137.5 78.8 L141.8 70.9 L143.9 62.2 L144.9 53.2 L145.4 44.3 L145.7 35.3 L145.7 26.3 L145.7 17.3 L145.7 8.3 L145.7 8.3" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="143.9,62.2 146.2,70.7 139.1,69.5" fill="#0f172a"/><path d="M99.1 111.3 L101.9 119.8 L104.3 128.5 L106 137.3 L107.1 146.3 L107.4 155.3 L107 164.3 L106.2 173.2 L105 182.1 L103.5 191 L102.9 193.9" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="107.3,152.3 103.6,144.3 110.8,144.2" fill="#0f172a"/><path d="M99.1 88.7 L101.9 80.2 L104.3 71.5 L106 62.7 L107.1 53.7 L107.4 44.7 L107 35.7 L106.2 26.8 L105 17.9 L103.5 9 L102.9 6.1" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="107.3,47.7 110.8,55.8 103.6,55.7" fill="#0f172a"/><path d="M87.3 109.2 L81.4 116 L75.4 122.7 L69.2 129.2 L62.9 135.6 L56.4 141.9 L49.9 148.1 L43.2 154.1 L36.5 160.1 L29.7 166 L22.8 171.8 L15.9 177.5 L8.9 183.2 L6.5 185.1" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="47.7,150.1 51.1,142.1 56,147.4" fill="#0f172a"/><path d="M87.3 90.8 L81.4 84 L75.4 77.3 L69.2 70.8 L62.9 64.4 L56.4 58.1 L49.9 51.9 L43.2 45.9 L36.5 39.9 L29.7 34 L22.8 28.2 L15.9 22.5 L8.9 16.8 L6.5 14.9" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="47.7,49.9 56,52.6 51.1,57.9" fill="#0f172a"/><path d="M193.7 95.9 L185.3 92.7 L177 89.1 L169.2 84.8 L162.5 78.8 L158.2 70.9 L156.1 62.2 L155.1 53.2 L154.6 44.3 L154.3 35.3 L154.3 26.3 L154.3 17.3 L154.3 8.3 L154.3 8.3" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="156.1,62.2 160.9,69.5 153.8,70.7" fill="#0f172a"/><path d="M193.7 104.1 L185.3 107.3 L177 110.9 L169.2 115.2 L162.5 121.2 L158.2 129.1 L156.1 137.8 L155.1 146.8 L154.6 155.7 L154.3 164.7 L154.3 173.7 L154.3 182.7 L154.3 191.7 L154.3 191.7" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="156.1,137.8 153.8,129.3 160.9,130.5" fill="#0f172a"/><path d="M200.9 88.7 L198.1 80.2 L195.7 71.5 L194 62.7 L192.9 53.7 L192.6 44.7 L193 35.7 L193.8 26.8 L195 17.9 L196.5 9 L197.1 6.1" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="192.7,47.7 196.4,55.7 189.2,55.8" fill="#0f172a"/><path d="M200.9 111.3 L198.1 119.8 L195.7 128.5 L194 137.3 L192.9 146.3 L192.6 155.3 L193 164.3 L193.8 173.2 L195 182.1 L196.5 191 L197.1 193.9" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="192.7,152.3 189.2,144.2 196.4,144.3" fill="#0f172a"/><path d="M212.7 90.8 L218.6 84 L224.6 77.3 L230.8 70.8 L237.1 64.4 L243.6 58.1 L250.1 51.9 L256.8 45.9 L263.5 39.9 L270.3 34 L277.2 28.2 L284.1 22.5 L291.1 16.8 L293.5 14.9" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="252.3,49.9 248.9,57.9 244,52.6" fill="#0f172a"/><path d="M212.7 109.2 L218.6 116 L224.6 122.7 L230.8 129.2 L237.1 135.6 L243.6 141.9 L250.1 148.1 L256.8 154.1 L263.5 160.1 L270.3 166 L277.2 171.8 L284.1 177.5 L291.1 183.2 L293.5 185.1" fill="none" stroke="#0f172a" stroke-width="1.3"/><polygon points="252.3,150.1 244,147.4 248.9,142.1" fill="#0f172a"/><circle cx="95" cy="100" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="95" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="205" cy="100" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="205" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="95" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="205" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: exemple Deux champs non colinéaires

Valeurs d'illustration : q₁ = +3,2 nC en A(0 ; 0) et q₂ = −5,0 nC en B(6,0 cm ; 0). On cherche le champ en M(0 ; 8,0 cm) ; alors BM = 10 cm.

1. E₁ = 9·10⁹ × 3,2·10⁻⁹ / (0,080)² = 4,5·10³ N·C⁻¹ ; q₁ > 0, donc E⃗₁ s'éloigne de A : E⃗₁ = 4,5·10³·y⃗.
2. E₂ = 9·10⁹ × 5,0·10⁻⁹ / (0,10)² = 4,5·10³ N·C⁻¹ ; q₂ < 0, donc E⃗₂ va de M vers B, suivant le vecteur unitaire 0,60·x⃗ − 0,80·y⃗ : E⃗₂ = 2,7·10³·x⃗ − 3,6·10³·y⃗.
3. On additionne composante par composante : Ex = 2,7·10³ et Ey = 4,5·10³ − 3,6·10³ = 0,90·10³ N·C⁻¹.
4. Valeur : E = √(Ex² + Ey²) = 2,8·10³ N·C⁻¹, bien moins que E₁ + E₂ = 9,0·10³ N·C⁻¹.
5. Direction : tan β = Ey / Ex = 0,33, donc E⃗ fait β = 18° avec (Ox).

:::

::: exemple Trouver le point de champ nul

On reprend les charges du début : +9,0 nC en A et −4,0 nC en B, avec AB = 10 cm.

1. Entre A et B, les deux champs sont dirigés de A vers B : leur somme ne peut pas être nulle.
2. Hors du segment, ils sont opposés ; il faut alors des valeurs égales, donc le point est plus loin de la plus grande charge : au-delà de B.
3. Avec BM = d : 9,0 / (0,10 + d)² = 4,0 / d², d'où 3·d = 2·(0,10 + d), soit d = 0,20 m.
4. Vérification : E₁ = 9·10⁹ × 9,0·10⁻⁹ / (0,30)² = 900 N·C⁻¹ et E₂ = 9·10⁹ × 4,0·10⁻⁹ / (0,20)² = 900 N·C⁻¹.

:::

> ⚠️ Piège classique : additionner les valeurs E₁ + E₂ sans regarder les directions. Cela n'est juste que si les deux vecteurs ont même direction et même sens.

::: propriete
**Reconnaître le spectre de deux charges** — Des lignes vont d'une charge à l'autre : signes contraires, de la positive vers la négative. Aucune ligne ne relie les charges et les lignes s'écartent : même signe.
:::

::: verifie À toi : au milieu
Pour les charges +9,0 nC en A et −4,0 nC en B, avec AB = 10 cm, quelle est la valeur du champ au milieu de [AB] ?

---

E₁ = 9·10⁹ × 9,0·10⁻⁹ / (0,050)² = 3,24·10⁴ N·C⁻¹ et E₂ = 1,44·10⁴ N·C⁻¹, tous deux de A vers B : E = 4,68·10⁴ N·C⁻¹.
:::

::: retenir
E⃗ = E⃗₁ + E⃗₂ : une somme de vecteurs, qui ne devient une somme ou une différence de valeurs que si les vecteurs sont colinéaires.
:::

## 🟰 Le champ électrique uniforme

Entre deux plaques métalliques parallèles reliées à un générateur, des grains de semoule dans l'huile dessinent des droites parallèles.
Que peut-on dire du champ d'un point à l'autre ?

::: definition
**Champ uniforme** — Le champ est uniforme dans une région si le vecteur E⃗ y est constant : même direction, même sens, même valeur en tout point.
:::

::: figure Lignes parallèles, perpendiculaires aux plaques et orientées de la plaque positive vers la négative ; E est le même en P et en R
<svg viewBox="0 0 280 180"><title>Deux plaques parallèles, la positive en haut : lignes droites perpendiculaires aux plaques, de la plaque positive vers la négative ; même vecteur E en P et en R</title><line x1="50" y1="30" x2="250" y2="30" stroke="#0f172a" stroke-width="5"/><line x1="50" y1="150" x2="250" y2="150" stroke="#0f172a" stroke-width="5"/><text x="34" y="35" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="34" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="75" y1="33" x2="75" y2="147" stroke="#0f172a" stroke-width="1.3"/><polygon points="75,100 71,91 79,91" fill="#0f172a"/><line x1="125" y1="33" x2="125" y2="147" stroke="#0f172a" stroke-width="1.3"/><polygon points="125,100 121,91 129.1,91" fill="#0f172a"/><line x1="175" y1="33" x2="175" y2="147" stroke="#0f172a" stroke-width="1.3"/><polygon points="175,100 170.9,91 179.1,91" fill="#0f172a"/><line x1="225" y1="33" x2="225" y2="147" stroke="#0f172a" stroke-width="1.3"/><polygon points="225,100 220.9,91 229.1,91" fill="#0f172a"/><circle cx="100" cy="55" r="3.2" fill="#0f172a"/><line x1="100" y1="55" x2="100" y2="80" stroke="#0f6e56" stroke-width="2.6"/><polygon points="100,87 96,78 104,78" fill="#0f6e56"/><text x="88" y="57" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="112" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="200" cy="115" r="3.2" fill="#0f172a"/><line x1="200" y1="115" x2="200" y2="140" stroke="#0f6e56" stroke-width="2.6"/><polygon points="200,147 195.9,138 204.1,138" fill="#0f6e56"/><text x="188" y="117" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="212" y="139" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Une charge entre les plaques

Valeurs d'illustration : E = 2,0·10⁴ V·m⁻¹, plaque positive en haut ; charge q = −3,0 nC.

1. E⃗ est dirigé de la plaque positive vers la plaque négative, ici vers le bas.
2. F = |q|·E = 3,0·10⁻⁹ × 2,0·10⁴ = 6,0·10⁻⁵ N.
3. q < 0 : F⃗ est dirigée vers le haut, vers la plaque positive.
4. En P comme en R, la force est la même, car E⃗ est le même.

:::

> ⚠️ Piège classique : « même valeur partout, donc champ uniforme ». Il faut aussi la même direction et le même sens : autour d'une charge ponctuelle, E a la même valeur sur un cercle centré sur la charge, et le champ n'y est pas uniforme.

::: propriete
**Entre deux plaques parallèles** — Les lignes de champ sont des droites parallèles, perpendiculaires aux plaques, orientées de la plaque positive vers la négative. Une charge donnée y subit la même force en tout point.
:::

::: verifie À toi : changer de charge et de point
Dans un champ uniforme, une charge de +2,0 nC subit 8,0·10⁻⁶ N. Quelle force subit une charge de +6,0 nC en un autre point ?

---

E = 8,0·10⁻⁶ / 2,0·10⁻⁹ = 4,0·10³ N·C⁻¹, le même partout. F = 6,0·10⁻⁹ × 4,0·10³ = 2,4·10⁻⁵ N.
:::

::: retenir
Champ uniforme : E⃗ constant en direction, sens et valeur ; lignes droites parallèles.
:::

## ⚖️ L'équilibre d'un pendule électrique

Une petite sphère de masse 0,80 g, de charge q = −40 nC, pend à un fil. Dans un champ horizontal, le fil s'incline de α = 15° vers la droite (valeurs d'illustration ; g = 9,8 N·kg⁻¹).
Que valent le champ et la tension du fil ?

::: methode
**Méthode** — Système : la sphère ; référentiel terrestre. Forces : poids P⃗, tension T⃗, force électrique F⃗ = q·E⃗. Écrire P⃗ + T⃗ + F⃗ = 0⃗, projeter sur un axe horizontal et un axe vertical, puis diviser.
:::

::: figure La sphère est déviée du côté de F ; comme q est négative, le champ E est dirigé à l'opposé de F
<svg viewBox="0 0 300 270"><title>Pendule dévié d'un angle α vers la droite : poids P vers le bas, tension T le long du fil vers O, force électrique F vers la droite ; champ E vers la gauche</title><line x1="80" y1="25" x2="160" y2="25" stroke="#0f172a" stroke-width="3"/><line x1="120" y1="25" x2="120" y2="180" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="120" y1="25" x2="151.1" y2="140.9" stroke="#0f172a" stroke-width="1.3"/><line x1="151.1" y1="140.9" x2="151.1" y2="241.9" stroke="#0f172a" stroke-width="2.6"/><polygon points="151.1,248.9 147,239.9 155.1,239.9" fill="#0f172a"/><line x1="151.1" y1="140.9" x2="173" y2="140.9" stroke="#0f6e56" stroke-width="2.6"/><polygon points="180,140.9 171,145 171,136.9" fill="#0f6e56"/><line x1="151.1" y1="140.9" x2="123.9" y2="39.7" stroke="#0f172a" stroke-width="2.6"/><polygon points="122.1,32.9 128.4,40.6 120.5,42.7" fill="#0f172a"/><circle cx="151.1" cy="140.9" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="151.1" y="145.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="163.1" y="248.9" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="190" y="144.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="108.1" y="48.9" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="128" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="110" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="270" y1="60" x2="207" y2="60" stroke="#0f172a" stroke-width="2"/><polygon points="200,60 209,56 209,64" fill="#0f172a"/><text x="235" y="50" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

::: exemple Résoudre l'équilibre

1. Projection horizontale : F = T·sin α. Projection verticale : m·g = T·cos α.
2. Le quotient élimine T : tan α = F / (m·g).
3. F = 0,80·10⁻³ × 9,8 × tan 15° = 2,1·10⁻³ N.
4. E = F / |q| = 2,1·10⁻³ / 40·10⁻⁹ = 5,3·10⁴ N·C⁻¹ ; F⃗ vers la droite et q < 0 : E⃗ est vers la gauche.
5. T = m·g / cos α = 8,1·10⁻³ N, un peu plus que le poids.

:::

> ⚠️ Piège classique : écrire T = m·g. La tension équilibre **à la fois** le poids et la force électrique : T = m·g / cos α.

::: verifie À toi : doubler le champ
Le champ double. L'angle double-t-il ?

---

Non : c'est tan α qui double, car tan α = |q|·E / (m·g). tan α′ = 2 × tan 15° = 0,536, soit α′ ≈ 28°, et non 30°.
:::

::: retenir
À l'équilibre : tan α = |q|·E / (m·g) pour un champ horizontal, et T = m·g / cos α.
:::
