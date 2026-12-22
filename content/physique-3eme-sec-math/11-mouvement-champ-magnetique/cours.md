# 🧲 Mouvement dans un champ magnétique uniforme — de la force de Lorentz au cyclotron

> 💡 «Le champ électrique pousse, le champ magnétique tourne.»

Au chapitre de la force de Laplace, un champ magnétique poussait un fil parcouru par un courant. Ce chapitre s'occupe des porteurs de charge eux-mêmes, un par un. Huit notions : la force de Lorentz (sens puis valeur), la nature du mouvement, sa durée, la déviation d'un faisceau, le cyclotron, le spectrographe de masse et le filtre de vitesse.
On suppose acquis : la deuxième loi de Newton, le repère de Frenet, le théorème de l'énergie cinétique et la règle de la main droite.
Dans tout le cours, les particules se déplacent dans le vide, dans un référentiel galiléen, leur poids est négligé et le champ B⃗ est uniforme. ⊙ désigne un vecteur sortant de la page, ⊗ un vecteur entrant.

## 🖐️ La force de Lorentz : direction et sens

Entre deux bobines de Helmholtz, qui créent un champ uniforme, une ampoule contenant une vapeur raréfiée rend visible un faisceau d'électrons. Lancé parallèlement à B⃗, il reste droit ; lancé perpendiculairement, il s'incurve ; lancé de biais, il dessine une hélice.
Quelle force produit cette courbure, et de quel côté ?

::: definition
**Force de Lorentz** — force magnétique F⃗ subie par une particule de charge q animée de la vitesse v⃗ dans un champ B⃗. Sa direction est perpendiculaire au plan (v⃗, B⃗). Son sens suit la **règle des trois doigts de la main droite** : pouce selon q v⃗, index selon B⃗, majeur selon F⃗.
:::

::: figure Même vitesse et même champ sortant : le proton et l'électron sont poussés de côtés opposés
<svg viewBox="0 0 340 200"><title>Champ sortant ; proton et électron montant : forces vers la droite et vers la gauche</title><rect x="10" y="12" width="320" height="176" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="30" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="32" r="2" fill="#0f6e56"/><circle cx="30" cy="72" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="72" r="2" fill="#0f6e56"/><circle cx="30" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="112" r="2" fill="#0f6e56"/><circle cx="30" cy="152" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="152" r="2" fill="#0f6e56"/><circle cx="62" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="32" r="2" fill="#0f6e56"/><circle cx="62" cy="72" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="72" r="2" fill="#0f6e56"/><circle cx="62" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="112" r="2" fill="#0f6e56"/><circle cx="62" cy="152" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="152" r="2" fill="#0f6e56"/><circle cx="278" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="278" cy="32" r="2" fill="#0f6e56"/><circle cx="278" cy="72" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="278" cy="72" r="2" fill="#0f6e56"/><circle cx="278" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="278" cy="112" r="2" fill="#0f6e56"/><circle cx="278" cy="152" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="278" cy="152" r="2" fill="#0f6e56"/><circle cx="310" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="310" cy="32" r="2" fill="#0f6e56"/><circle cx="310" cy="72" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="310" cy="72" r="2" fill="#0f6e56"/><circle cx="310" cy="112" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="310" cy="112" r="2" fill="#0f6e56"/><circle cx="310" cy="152" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="310" cy="152" r="2" fill="#0f6e56"/><circle cx="110" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="110" cy="32" r="2" fill="#0f6e56"/><circle cx="110" cy="172" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="110" cy="172" r="2" fill="#0f6e56"/><circle cx="150" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="150" cy="32" r="2" fill="#0f6e56"/><circle cx="150" cy="172" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="150" cy="172" r="2" fill="#0f6e56"/><circle cx="190" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="190" cy="32" r="2" fill="#0f6e56"/><circle cx="190" cy="172" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="190" cy="172" r="2" fill="#0f6e56"/><circle cx="230" cy="32" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="230" cy="32" r="2" fill="#0f6e56"/><circle cx="230" cy="172" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="230" cy="172" r="2" fill="#0f6e56"/><circle cx="170" cy="118" r="5" fill="#0f172a"/><line x1="170" y1="118" x2="170" y2="66" stroke="#2563eb" stroke-width="3"/><polygon points="170,58 175,68 165,68" fill="#2563eb"/><text x="184" y="66" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="170" y1="118" x2="220" y2="118" stroke="#b91c1c" stroke-width="3"/><polygon points="228,118 218,123 218,113" fill="#b91c1c"/><text x="222" y="138" text-anchor="middle" fill="#b91c1c" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F (proton)</text><line x1="170" y1="118" x2="120" y2="118" stroke="#b91c1c" stroke-width="3"/><polygon points="112,118 122,113 122,123" fill="#b91c1c"/><text x="118" y="138" text-anchor="middle" fill="#b91c1c" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F (électron)</text><text x="62" y="185" text-anchor="middle" fill="#0f6e56" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B sortant</text></svg>
:::

Sur la figure, le pouce suit v⃗ pour le proton, mais le sens opposé à v⃗ pour l'électron : la force change de sens avec le signe de q.

::: exemple Dans le repère direct (O, i⃗, j⃗, k⃗) de la page : i⃗ vers la droite, j⃗ vers le haut, k⃗ sortant

1. Un proton a v⃗ = v j⃗ et B⃗ = B k⃗. Comme q > 0, le pouce suit + j⃗.
2. L'index suit + k⃗ ; le majeur donne alors + i⃗ : F⃗ est portée par + i⃗.
3. Pour un électron dans les mêmes conditions, le pouce suit − j⃗ : F⃗ est portée par − i⃗.
4. Sens inverse : un ion de vitesse v j⃗ est poussé vers − i⃗ dans le champ B k⃗. La main droite, avec F⃗ vers − i⃗ et B⃗ selon + k⃗, impose un pouce selon − j⃗ : q v⃗ est opposé à v⃗, donc l'ion est négatif.

:::

::: piege
**Erreur : garder le pouce selon v⃗ pour une charge négative.** Le geste semble porter sur la vitesse, d'où l'erreur. Or le pouce suit le vecteur q v⃗ : pour q < 0, on le retourne.
:::

::: propriete
**Ce qu'il faut pour être dévié** — F⃗ existe si la particule est chargée, en mouvement, et si v⃗ n'est pas parallèle à B⃗. Elle est perpendiculaire à v⃗ et à B⃗. Cas limite : un neutron, ou un ion au repos, ne subit aucune force de Lorentz.
:::

::: verifie À toi : deux inversions à la fois
On remplace le proton par un ion négatif et on retourne B⃗, sans changer v⃗. Le sens de F⃗ change-t-il ?

---

Non. Changer le signe de q retourne la force, et retourner B⃗ la retourne une seconde fois : on retrouve le sens de départ.
:::

::: retenir
F⃗ ⊥ v⃗ et F⃗ ⊥ B⃗ ; pouce q v⃗, index B⃗, majeur F⃗.
:::

## 📏 La valeur de la force de Lorentz

Un proton file à 3,0·10⁵ m/s dans un champ de 0,20 T, sa vitesse faisant 30° avec les lignes de champ.
Quelle est la valeur de la force, et le poids compte-t-il devant elle ?

::: propriete
**Valeur de la force de Lorentz** — avec θ l'angle entre v⃗ et B⃗ :

$$ F = |q| v B sin θ $$

F en newtons (N), |q| en coulombs (C), v en m/s, B en teslas (T). Ici v, B et F désignent les valeurs des vecteurs.
:::

::: figure Seule la composante de B perpendiculaire à la vitesse agit : ici F sort de la page pour une charge positive
<svg viewBox="0 0 340 200"><title>Champ décomposé en une composante parallèle et une composante perpendiculaire à la vitesse ; force sortante</title><line x1="80" y1="150" x2="252" y2="150" stroke="#2563eb" stroke-width="3"/><polygon points="260,150 250,155 250,145" fill="#2563eb"/><text x="262" y="170" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><line x1="80" y1="150" x2="150.2" y2="56.4" stroke="#0f6e56" stroke-width="3"/><polygon points="155,50 153,61 145,55" fill="#0f6e56"/><text x="166" y="46" text-anchor="middle" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="155" y1="50" x2="155" y2="150" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="4 3"/><line x1="80" y1="150" x2="80" y2="58" stroke="#0f6e56" stroke-width="2"/><polygon points="80,50 85,60 75,60" fill="#0f6e56"/><line x1="80" y1="50" x2="155" y2="50" stroke="#0f6e56" stroke-width="1.5" stroke-dasharray="4 3"/><text x="56" y="100" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B⊥</text><line x1="80" y1="150" x2="147" y2="150" stroke="#0f6e56" stroke-width="5"/><polygon points="155,150 145,155 145,145" fill="#0f6e56"/><text x="124" y="170" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B∥</text><path d="M110 150 A30 30 0 0 0 98 126" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="120" y="135" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><circle cx="80" cy="150" r="5.5" fill="#ffffff" stroke="#b91c1c" stroke-width="1.6"/><circle cx="80" cy="150" r="2" fill="#b91c1c"/><text x="62" y="172" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Sur la figure, B sin θ est la composante B⊥ du champ ; la composante B∥, portée par la vitesse, ne produit aucune force.

::: exemple Le proton (e = 1,6·10⁻¹⁹ C ; m = 1,67·10⁻²⁷ kg ; g = 9,8 m/s²)

1. On applique la formule, car l'angle est connu : F = 1,6·10⁻¹⁹ × 3,0·10⁵ × 0,20 × 0,50 = 4,8·10⁻¹⁵ N.
2. Le poids vaut m g = 1,6·10⁻²⁶ N : le rapport m g / F est de l'ordre de 3·10⁻¹², on néglige le poids.
3. Avec des composantes, v⃗ = v i⃗ et B⃗ = 0,30 i⃗ + 0,40 j⃗ (en T) : seul 0,40 j⃗ est perpendiculaire à v⃗, donc F = |q| v × 0,40.
4. Contrôle : B = 0,50 T et sin θ = 0,40 / 0,50, d'où B sin θ = 0,40 T ✓.

:::

::: piege
**Erreur : croire la force maximale quand v⃗ est parallèle à B⃗.** « Dans le sens du champ » semble le cas le plus favorable. Or sin 0° = 0 : la force est nulle, et elle est maximale pour θ = 90°.
:::

::: methode
**Choisir son calcul** — Angle donné : |q| v B sin θ. Composantes données : garder la seule composante de B⃗ perpendiculaire à v⃗. Cas limite : θ = 90°, F = |q| v B.
:::

::: verifie À toi : la vitesse sur l'autre axe
Dans le champ B⃗ = 0,30 i⃗ + 0,40 j⃗ (en T), le proton a maintenant la vitesse 3,0·10⁵ j⃗ (en m/s). Que vaut F ?

---

La composante perpendiculaire à v⃗ est cette fois 0,30 i⃗ : F = 1,6·10⁻¹⁹ × 3,0·10⁵ × 0,30 = 1,4·10⁻¹⁴ N.
:::

::: retenir
F = |q| v B sin θ : seule la partie de B⃗ perpendiculaire à v⃗ agit.
:::

## ⭕ Vitesse perpendiculaire au champ : un mouvement circulaire uniforme

Un électron entre en O avec v⃗₀ = v₀ i⃗, v₀ = 8,0·10⁶ m/s, dans le champ B⃗ = B k⃗, B = 5,0·10⁻⁴ T.
Quelle courbe décrit-il ?

::: propriete
**Théorème** — Une particule entrant avec v⃗₀ perpendiculaire à B⃗ uniforme a un mouvement plan, circulaire et uniforme, dans le plan perpendiculaire à B⃗, de rayon :

$$ R = m v₀ / (|q| B) $$
:::

**Démonstration.** La relation m a⃗ = F⃗ montre que a⃗ ⊥ B⃗ : la composante v_z reste nulle, le mouvement est plan. F⃗ ⊥ v⃗ à chaque instant : la composante tangentielle dv/dt est nulle et v = v₀. La puissance de F⃗ est nulle, l'énergie cinétique ne change pas.
La composante normale donne |q| v₀ B = m v₀² / ρ, où ρ est le rayon de courbure : ρ = m v₀ / (|q| B) est constant, la trajectoire est un cercle.

::: figure Électron entré en O : F pointe toujours vers le centre C, et v est tangente au cercle
<svg viewBox="0 0 340 212"><title>Électron entrant en O vers la droite dans un champ sortant : arc de cercle de centre C au-dessus de O, force dirigée vers C</title><rect x="30" y="10" width="300" height="194" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="50" cy="30" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="50" cy="30" r="2" fill="#0f6e56"/><circle cx="50" cy="70" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="50" cy="70" r="2" fill="#0f6e56"/><circle cx="50" cy="130" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="50" cy="130" r="2" fill="#0f6e56"/><circle cx="50" cy="180" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="50" cy="180" r="2" fill="#0f6e56"/><circle cx="90" cy="30" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="90" cy="30" r="2" fill="#0f6e56"/><circle cx="90" cy="70" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="90" cy="70" r="2" fill="#0f6e56"/><circle cx="90" cy="130" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="90" cy="130" r="2" fill="#0f6e56"/><circle cx="90" cy="180" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="90" cy="180" r="2" fill="#0f6e56"/><circle cx="290" cy="30" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="30" r="2" fill="#0f6e56"/><circle cx="290" cy="70" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="70" r="2" fill="#0f6e56"/><circle cx="290" cy="130" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="130" r="2" fill="#0f6e56"/><circle cx="290" cy="180" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="180" r="2" fill="#0f6e56"/><path d="M170 180 A75 75 0 0 0 170 30" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="170" y1="180" x2="210" y2="180" stroke="#2563eb" stroke-width="3"/><polygon points="218,180 208,185 208,175" fill="#2563eb"/><line x1="170" y1="180" x2="170" y2="148" stroke="#b91c1c" stroke-width="3"/><polygon points="170,140 175,150 165,150" fill="#b91c1c"/><line x1="240.5" y1="130.7" x2="252.1" y2="98.7" stroke="#2563eb" stroke-width="3"/><polygon points="254.8,91.2 256.1,102.3 246.7,98.9" fill="#2563eb"/><line x1="240.5" y1="130.7" x2="214.2" y2="121.1" stroke="#b91c1c" stroke-width="3"/><polygon points="206.6,118.3 217.8,117.1 214.3,126.5" fill="#b91c1c"/><line x1="170" y1="105" x2="240.5" y2="130.7" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><circle cx="170" cy="105" r="3.5" fill="#0f172a"/><circle cx="170" cy="180" r="4" fill="#0f172a"/><circle cx="240.5" cy="130.7" r="4" fill="#0f172a"/><text x="158" y="109" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="158" y="194" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="222" y="196" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><text x="183" y="152" text-anchor="middle" fill="#b91c1c" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="257.5" y="138.7" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="250.5" y="86.7" text-anchor="middle" fill="#2563eb" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><text x="218.5" y="108.7" text-anchor="middle" fill="#b91c1c" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="190" y="103" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="68" y="108" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B ⊙</text></svg>
:::

Sur la figure, C est à la distance R de O, du côté vers lequel pointe la force à l'entrée.

::: exemple Rayon et centre (e = 1,6·10⁻¹⁹ C ; m = 9,1·10⁻³¹ kg)

1. R = 9,1·10⁻³¹ × 8,0·10⁶ / (1,6·10⁻¹⁹ × 5,0·10⁻⁴) = 9,1·10⁻² m, soit 9,1 cm.
2. À l'entrée, q < 0 et la main droite donnent F⃗ selon + j⃗ : le centre est C (0 ; 9,1 cm).
3. Équation de la trajectoire : x² + (y − R)² = R².

:::

::: piege
**Erreur : croire que le rayon grandit avec le champ.** « Plus de force, plus de cercle » : c'est l'inverse. B est au dénominateur, un champ plus fort courbe davantage et resserre le cercle.
:::

::: methode
**Placer une trajectoire** — Tracer F⃗ à l'entrée ; porter R dans ce sens pour avoir C ; tracer le cercle tangent à v⃗₀. Devant une trace, F⃗ pointe vers le creux de la courbe, ce qui permet de retrouver le signe de q ou le sens de B⃗. Cas limite : v⃗₀ parallèle à B⃗, la force est nulle et le mouvement est rectiligne uniforme.
:::

::: verifie À toi : un quart de tour plus loin
L'électron a tourné d'un quart de tour et se trouve en M (R ; R). Quelles sont les directions de sa vitesse et de la force ?

---

La vitesse est tangente au cercle : v⃗ = + v₀ j⃗, de même valeur qu'en O. La force pointe vers C (0 ; R), donc selon − i⃗.
:::

::: retenir
v⃗₀ ⊥ B⃗ : cercle parcouru à vitesse constante, de rayon R = m v₀ / (|q| B).
:::

## ⏱️ Période et temps passé dans le champ

Un proton à 2,0·10⁶ m/s pénètre, perpendiculairement à son bord, dans une zone où B = 0,50 T n'existe que pour x > 0.
Combien de temps y reste-t-il, et où ressort-il ?

::: propriete
**Vitesse angulaire et période** — la vitesse angulaire est ω = v / R = |q| B / m, et :

$$ T = 2π m / (|q| B) $$

Ni ω ni T ne dépendent de la vitesse. Après une durée t, la vitesse a tourné de l'angle φ = ω t (en radians), égal à l'angle au centre parcouru.
:::

::: figure Entré à angle droit, le proton décrit un demi-cercle et ressort en S, à la distance 2R de O
<svg viewBox="0 0 340 210"><title>Proton entrant en O dans un demi-espace de champ entrant : demi-cercle de centre C et sortie en S, à la distance 2R de O</title><rect x="110" y="10" width="220" height="195" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="200" cy="35" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="31.2" x2="203.8" y2="38.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="38.8" x2="203.8" y2="31.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="200" cy="85" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="81.2" x2="203.8" y2="88.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="88.8" x2="203.8" y2="81.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="200" cy="135" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="131.2" x2="203.8" y2="138.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="138.8" x2="203.8" y2="131.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="200" cy="180" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="176.2" x2="203.8" y2="183.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="196.2" y1="183.8" x2="203.8" y2="176.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="245" cy="35" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="31.2" x2="248.8" y2="38.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="38.8" x2="248.8" y2="31.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="245" cy="85" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="81.2" x2="248.8" y2="88.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="88.8" x2="248.8" y2="81.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="245" cy="135" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="131.2" x2="248.8" y2="138.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="138.8" x2="248.8" y2="131.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="245" cy="180" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="176.2" x2="248.8" y2="183.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="241.2" y1="183.8" x2="248.8" y2="176.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="35" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="31.2" x2="293.8" y2="38.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="38.8" x2="293.8" y2="31.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="85" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="81.2" x2="293.8" y2="88.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="88.8" x2="293.8" y2="81.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="135" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="131.2" x2="293.8" y2="138.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="138.8" x2="293.8" y2="131.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="180" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="176.2" x2="293.8" y2="183.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="286.2" y1="183.8" x2="293.8" y2="176.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="110" y1="10" x2="110" y2="205" stroke="#0f172a" stroke-width="1.6"/><path d="M110 185 A70 70 0 0 0 110 45" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="45" y1="185" x2="96" y2="185" stroke="#2563eb" stroke-width="3"/><polygon points="104,185 94,190 94,180" fill="#2563eb"/><text x="62" y="176" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="110" y1="45" x2="58" y2="45" stroke="#2563eb" stroke-width="3"/><polygon points="50,45 60,40 60,50" fill="#2563eb"/><text x="66" y="36" text-anchor="middle" fill="#2563eb" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v sortie</text><line x1="110" y1="115" x2="180" y2="115" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><text x="146" y="108" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><circle cx="110" cy="115" r="3.5" fill="#0f172a"/><circle cx="110" cy="185" r="4" fill="#0f172a"/><circle cx="110" cy="45" r="4" fill="#0f172a"/><text x="124" y="200" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="124" y="36" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="96" y="119" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="262" y="113" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B ⊗</text></svg>
:::

Sur la figure, la vitesse de sortie est opposée à la vitesse d'entrée : elle a tourné de 180°.

::: exemple Le proton (e = 1,6·10⁻¹⁹ C ; m = 1,67·10⁻²⁷ kg)

1. T = 2π × 1,67·10⁻²⁷ / (1,6·10⁻¹⁹ × 0,50) = 1,31·10⁻⁷ s.
2. Un demi-tour : il reste T / 2 = 6,6·10⁻⁸ s dans la zone.
3. R = m v / (e B) = 4,2 cm, donc OS = 2R = 8,4 cm.
4. Pour un quart de tour seulement, la durée serait T / 4 = 3,3·10⁻⁸ s.

:::

::: methode
**Lire une rotation** — Trouver l'angle dont tourne v⃗ entre l'entrée et la sortie, puis t = T × angle / 360°. Entrée inclinée par rapport au bord d'un demi-espace, v⃗₀ restant perpendiculaire à B⃗ : par symétrie du cercle, la vitesse de sortie fait avec le bord le même angle que la vitesse d'entrée ; le sens de rotation décide entre le petit arc et le grand arc.
En coordonnées, si v⃗₀ = v₀ i⃗ en O : x = R sin φ et y = ± R (1 − cos φ), le signe étant celui de la force à l'entrée.
:::

::: exemple Le même proton, entrée inclinée puis repérage

1. v⃗₀, toujours perpendiculaire à B⃗, pointe à 45° au-dessous de la normale au bord. Le champ entrant fait tourner la vitesse dans le sens inverse des aiguilles d'une montre.
2. À la sortie, la vitesse fait le même angle avec le bord : elle pointe vers la gauche, encore à 45° au-dessous de la normale.
3. De − 45° à 225°, elle a tourné de 270° : c'est le grand arc, t = 3T / 4 = 9,8·10⁻⁸ s.
4. Repérage, pour l'entrée selon + i⃗ : la force est selon + j⃗, donc y > 0. Après T / 8, φ = 45° : x = R sin 45° = 0,71 R et y = R (1 − cos 45°) = 0,29 R.

:::

::: piege
**Erreur : croire qu'une particule plus rapide boucle son tour plus tôt.** Elle va plus vite, mais son cercle est plus long dans la même proportion : T ne change pas.
:::

::: verifie À toi : trois fois plus vite
Le même proton entre à 6,0·10⁶ m/s. Que deviennent OS et la durée passée dans la zone ?

---

R est proportionnel à v : OS triple, soit environ 25 cm. La durée reste T / 2 = 6,6·10⁻⁸ s, car T ne dépend pas de v.
:::

::: retenir
T = 2π m / (|q| B), indépendante de la vitesse ; la durée suit l'angle dont v⃗ a tourné.
:::

## 📺 Déviation et déflexion magnétiques

Dans un tube cathodique, des électrons à 3,0·10⁷ m/s traversent une région de largeur ℓ = 2,0 cm où B = 5,0·10⁻⁴ T, puis filent jusqu'à un écran.
De combien le point d'impact se déplace-t-il ?

::: definition
**Déviation** α : angle entre les vitesses d'entrée et de sortie. **Déflexion** Y : distance sur l'écran entre l'impact avec champ I et l'impact sans champ O′. La distance D est mesurée de l'écran au point J où le prolongement de la droite de sortie coupe l'axe.
:::

::: figure Arc de cercle dans le champ, puis droite : la déflexion Y se lit sur l'écran
<svg viewBox="0 0 340 236"><title>Électron dévié vers le bas dans une région de largeur l à champ entrant, puis en ligne droite jusqu’à l’écran en I</title><rect x="45" y="32" width="75" height="160" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="62" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="42.2" x2="65.8" y2="49.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="49.8" x2="65.8" y2="42.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="86.2" x2="65.8" y2="93.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="93.8" x2="65.8" y2="86.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="136.2" x2="65.8" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="143.8" x2="65.8" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="176" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="172.2" x2="65.8" y2="179.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="179.8" x2="65.8" y2="172.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="100" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="42.2" x2="103.8" y2="49.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="49.8" x2="103.8" y2="42.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="100" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="86.2" x2="103.8" y2="93.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="93.8" x2="103.8" y2="86.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="100" cy="140" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="136.2" x2="103.8" y2="143.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="143.8" x2="103.8" y2="136.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="100" cy="176" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="172.2" x2="103.8" y2="179.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="96.2" y1="179.8" x2="103.8" y2="172.2" stroke="#0f6e56" stroke-width="1.6"/><line x1="20" y1="60" x2="270" y2="60" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="6 4"/><path d="M45 60 A130 130 0 0 1 120 83.8" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="120" y1="83.8" x2="270" y2="189.8" stroke="#b45309" stroke-width="2.8"/><line x1="86.3" y1="60" x2="120" y2="83.8" stroke="#0f172a" stroke-width="1.3" stroke-dasharray="4 3"/><line x1="8" y1="60" x2="36" y2="60" stroke="#2563eb" stroke-width="3"/><polygon points="44,60 34,65 34,55" fill="#2563eb"/><text x="24" y="50" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v₀</text><line x1="270" y1="25" x2="270" y2="210" stroke="#0f172a" stroke-width="4"/><line x1="284" y1="60" x2="284" y2="189.8" stroke="#b91c1c" stroke-width="2"/><line x1="278" y1="60" x2="290" y2="60" stroke="#b91c1c" stroke-width="2"/><line x1="278" y1="189.8" x2="290" y2="189.8" stroke="#b91c1c" stroke-width="2"/><text x="300" y="129.9" text-anchor="middle" fill="#b91c1c" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Y</text><line x1="45" y1="22" x2="120" y2="22" stroke="#b45309" stroke-width="1.8"/><line x1="45" y1="16" x2="45" y2="28" stroke="#b45309" stroke-width="1.8"/><line x1="120" y1="16" x2="120" y2="28" stroke="#b45309" stroke-width="1.8"/><text x="132" y="22" text-anchor="middle" fill="#b45309" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ℓ</text><line x1="86.3" y1="222" x2="270" y2="222" stroke="#0f6e56" stroke-width="1.8"/><line x1="86.3" y1="216" x2="86.3" y2="228" stroke="#0f6e56" stroke-width="1.8"/><line x1="270" y1="216" x2="270" y2="228" stroke="#0f6e56" stroke-width="1.8"/><text x="178.1" y="217" text-anchor="middle" fill="#0f6e56" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><circle cx="45" cy="60" r="4" fill="#0f172a"/><circle cx="120" cy="83.8" r="4" fill="#0f172a"/><circle cx="86.3" cy="60" r="4" fill="#0f172a"/><circle cx="270" cy="189.8" r="4" fill="#0f172a"/><circle cx="270" cy="60" r="4" fill="#0f172a"/><text x="36" y="76" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><text x="124" y="101.8" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="86.3" y="52" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">J</text><text x="256" y="195.8" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">I</text><text x="256" y="52" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O′</text><path d="M161.3 60 A75 75 0 0 1 147.5 103.3" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="138.3" y="78" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

Sur la figure, la géométrie donne sin α = ℓ / R dans la zone, puis tan α = Y / D après elle.

::: exemple Les électrons (e = 1,6·10⁻¹⁹ C ; m = 9,1·10⁻³¹ kg ; D = 25 cm)

1. R = m v / (e B) = 0,34 m, grand devant ℓ.
2. α = ℓ / R = 0,020 / 0,34 = 0,059 rad, soit 3,4° : l'angle est petit.
3. Y = D tan α ≈ D α = 25 × 0,059 = 1,5 cm.

:::

::: propriete
**Petits angles** — Si ℓ est petit devant R et α < 10° :

$$ α = |q| ℓ B / (m v) $$

$$ Y = |q| ℓ D B / (m v) $$

Y est proportionnelle à B, donc à l'intensité du courant des bobines : un téléviseur balaie son écran en faisant varier deux courants, l'un pour les lignes, l'autre pour passer d'une ligne à la suivante. Cas limite : si R est proche de ℓ, ces formules tombent ; on garde sin α = ℓ / R, et le faisceau ne sort par la face opposée que si R > ℓ.
:::

::: piege
**Erreur : attendre une déviation d'un champ parallèle au faisceau.** Des bobines mal orientées qui créent un champ selon le faisceau ne le dévient pas : sin θ = 0.
:::

::: verifie À toi : un faisceau plus rapide
Les électrons arrivent à 4,5·10⁷ m/s, sans autre changement. Que vaut Y ?

---

Y est inversement proportionnelle à v : la vitesse est multipliée par 1,5, donc Y = 1,47 / 1,5 ≈ 1,0 cm.
:::

::: retenir
sin α = ℓ / R ; pour les petits angles, Y = |q| ℓ D B / (m v).
:::

## 🌀 Le cyclotron

Pour donner à des protons une grande énergie sans tension gigantesque, on les fait repasser de nombreuses fois par la même tension modérée.
Comment les ramener sans cesse au même intervalle ?

::: definition
**Cyclotron** — deux demi-cylindres creux, les **dees**, placés dans un champ B⃗ et séparés par un intervalle étroit où règne un champ électrique alternatif. Dans un dee, B⃗ courbe la trajectoire ; dans l'intervalle, la tension accélère la particule.
:::

::: figure Demi-cercles de plus en plus grands : chaque traversée de l'intervalle augmente la vitesse
<svg viewBox="0 0 340 232"><title>Cyclotron vu de dessus : deux dees dans un champ entrant, demi-cercles de rayon croissant parcourus par un proton</title><path d="M40 112 A130 100 0 0 1 300 112 Z" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.6"/><path d="M40 128 A130 100 0 0 0 300 128 Z" fill="#ecfdf5" stroke="#0f172a" stroke-width="1.6"/><circle cx="62" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="88.2" x2="65.8" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="95.8" x2="65.8" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="62" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="146.2" x2="65.8" y2="153.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="58.2" y1="153.8" x2="65.8" y2="146.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="278" cy="92" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="274.2" y1="88.2" x2="281.8" y2="95.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="274.2" y1="95.8" x2="281.8" y2="88.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="278" cy="150" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="274.2" y1="146.2" x2="281.8" y2="153.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="274.2" y1="153.8" x2="281.8" y2="146.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="104" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="100.2" y1="42.2" x2="107.8" y2="49.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="100.2" y1="49.8" x2="107.8" y2="42.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="104" cy="192" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="100.2" y1="188.2" x2="107.8" y2="195.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="100.2" y1="195.8" x2="107.8" y2="188.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="236" cy="46" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="232.2" y1="42.2" x2="239.8" y2="49.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="232.2" y1="49.8" x2="239.8" y2="42.2" stroke="#0f6e56" stroke-width="1.6"/><circle cx="236" cy="192" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><line x1="232.2" y1="188.2" x2="239.8" y2="195.8" stroke="#0f6e56" stroke-width="1.6"/><line x1="232.2" y1="195.8" x2="239.8" y2="188.2" stroke="#0f6e56" stroke-width="1.6"/><path d="M200 112 A30 30 0 0 0 140 112" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="140" y1="112" x2="140" y2="128" stroke="#b45309" stroke-width="2.8"/><path d="M140 128 A44 44 0 0 0 228 128" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="228" y1="128" x2="228" y2="112" stroke="#b45309" stroke-width="2.8"/><path d="M228 112 A56 56 0 0 0 116 112" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="116" y1="112" x2="116" y2="128" stroke="#b45309" stroke-width="2.8"/><line x1="170" y1="82" x2="152" y2="82" stroke="#2563eb" stroke-width="3"/><polygon points="144,82 154,77 154,87" fill="#2563eb"/><line x1="184" y1="172" x2="202" y2="172" stroke="#2563eb" stroke-width="3"/><polygon points="210,172 200,177 200,167" fill="#2563eb"/><line x1="172" y1="56" x2="154" y2="56" stroke="#2563eb" stroke-width="3"/><polygon points="146,56 156,51 156,61" fill="#2563eb"/><circle cx="200" cy="120" r="4" fill="#0f172a"/><text x="212" y="124" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="200" y1="120" x2="200" y2="112" stroke="#b45309" stroke-width="2.8"/><text x="58" y="62" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D₁</text><text x="58" y="186" text-anchor="middle" fill="#0f172a" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D₂</text><text x="170" y="226" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B ⊗</text></svg>
:::

Sur la figure, chaque arc est parcouru à vitesse constante, et seul le passage d'un dee à l'autre change sa valeur.

::: exemple Protons, B = 0,80 T, rayon des dees 30 cm, tension U = 25 kV (e = 1,6·10⁻¹⁹ C ; m = 1,67·10⁻²⁷ kg)

1. Le champ électrique s'inverse entre deux demi-tours : sa fréquence est N = 1 / T = e B / (2π m) = 1,2·10⁷ Hz.
2. Sortie au rayon maximal : v = e B R / m = 2,3·10⁷ m/s.
3. Énergie cinétique de sortie : ½ m v² = 4,4·10⁻¹³ J.
4. Chaque traversée apporte e U = 4,0·10⁻¹⁵ J : partant d'une vitesse négligeable, il faut environ 110 traversées.

:::

::: propriete
**Ce que fixent les réglages** — N = |q| B / (2π m), indépendante de la vitesse. Au rayon R' des dees, Ec = q² B² R'² / (2 m). Partant d'une vitesse négligeable, après n traversées Ec = n |q| U, d'où un rayon proportionnel à √n. Cas limite : sans tension, le rayon reste le même à chaque tour.
:::

::: piege
**Erreur : croire que le champ magnétique fournit l'énergie.** Il est immense, donc on l'imagine moteur. Or sa force ne travaille pas : l'énergie vient de la tension de l'intervalle.
:::

::: verifie À toi : une tension doublée
On passe à U = 50 kV. Qu'arrive-t-il à l'énergie de sortie et au nombre de traversées ?

---

L'énergie de sortie ne dépend que de B et R' : elle reste 4,4·10⁻¹³ J. Chaque traversée apporte deux fois plus, il en faut deux fois moins, environ 55.
:::

::: retenir
E accélère dans l'intervalle, B retourne dans les dees ; N = |q| B / (2π m).
:::

## ⚖️ Le spectrographe de masse

Le néon contient des atomes de masses 3,34·10⁻²⁶ kg et 3,67·10⁻²⁶ kg, chimiquement identiques : ce sont deux **isotopes**.
Comment les séparer pour les compter ?

::: definition
**Spectrographe de masse** — appareil à quatre étages : ionisation, accélération sous une tension U, déviation dans un champ B⃗, détection.
:::

::: figure Des ions de même charge, accélérés sous la même tension, arrivent à des distances différentes selon leur masse
<svg viewBox="0 0 340 240"><title>Spectrographe de masse : ions positifs accélérés vers le haut puis décrivant deux demi-cercles de rayons différents dans un champ sortant</title><rect x="10" y="30" width="320" height="120" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="30" cy="48" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="48" r="2" fill="#0f6e56"/><circle cx="30" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="90" r="2" fill="#0f6e56"/><circle cx="30" cy="132" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="30" cy="132" r="2" fill="#0f6e56"/><circle cx="75" cy="48" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="75" cy="48" r="2" fill="#0f6e56"/><circle cx="75" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="75" cy="90" r="2" fill="#0f6e56"/><circle cx="75" cy="132" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="75" cy="132" r="2" fill="#0f6e56"/><circle cx="290" cy="48" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="48" r="2" fill="#0f6e56"/><circle cx="290" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="90" r="2" fill="#0f6e56"/><circle cx="290" cy="132" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="290" cy="132" r="2" fill="#0f6e56"/><circle cx="315" cy="48" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="315" cy="48" r="2" fill="#0f6e56"/><circle cx="315" cy="90" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="315" cy="90" r="2" fill="#0f6e56"/><circle cx="315" cy="132" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="315" cy="132" r="2" fill="#0f6e56"/><circle cx="130" cy="48" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="130" cy="48" r="2" fill="#0f6e56"/><circle cx="190" cy="48" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="190" cy="48" r="2" fill="#0f6e56"/><line x1="20" y1="150" x2="84" y2="150" stroke="#0f172a" stroke-width="4"/><line x1="96" y1="150" x2="320" y2="150" stroke="#0f172a" stroke-width="4"/><line x1="20" y1="215" x2="84" y2="215" stroke="#0f172a" stroke-width="4"/><line x1="96" y1="215" x2="180" y2="215" stroke="#0f172a" stroke-width="4"/><path d="M90 150 A55 55 0 0 1 200 150" fill="none" stroke="#b45309" stroke-width="2.8"/><path d="M90 150 A80 80 0 0 1 250 150" fill="none" stroke="#b45309" stroke-width="2.8"/><line x1="90" y1="208" x2="90" y2="164" stroke="#2563eb" stroke-width="3"/><polygon points="90,156 95,166 85,166" fill="#2563eb"/><text x="104" y="190" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><circle cx="90" cy="212" r="4" fill="#0f172a"/><text x="76" y="232" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><text x="76" y="166" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><circle cx="200" cy="150" r="4" fill="#0f172a"/><circle cx="250" cy="150" r="4" fill="#0f172a"/><text x="200" y="170" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₁</text><text x="250" y="170" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M₂</text><text x="195" y="219" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₁)</text><text x="310" y="170" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">(P₂)</text><line x1="140" y1="208" x2="140" y2="168" stroke="#0f6e56" stroke-width="2.2"/><polygon points="140,160 145,170 135,170" fill="#0f6e56"/><text x="154" y="190" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="285" y="26" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B ⊙</text></svg>
:::

Sur la figure, chaque ion parcourt un demi-cercle : l'impact est à un diamètre de l'entrée O, soit OM = 2R.

::: exemple Ions Ne⁺ partis du repos, U = 5,0 kV, B = 0,25 T (e = 1,6·10⁻¹⁹ C)

1. Théorème de l'énergie cinétique entre S et O : ½ m v² = |q| U.
2. Dans le champ, R = m v / (|q| B), d'où R = (1 / B) √(2 m U / |q|).
3. Ion léger : R₁ = 18,3 cm ; ion lourd : R₂ = 19,2 cm.
4. Écart des taches : 2 (R₂ − R₁) = 1,8 cm.

:::

::: piege
**Erreur : prendre la distance OM pour le rayon.** C'est elle qu'on mesure sur la plaque, d'où la tentation. Après un demi-cercle, OM est un diamètre : R = OM / 2.
:::

::: propriete
**Loi du tri** — À U et B fixés, R est proportionnel à √(m / |q|). Cas limite : deux ions de même rapport m / |q| frappent le même point.
:::

::: verifie À toi : lequel arrive le premier ?
Les deux ions du néon entrent ensemble en O. Lequel touche la plaque le premier ?

---

Chacun met T / 2 = π m / (|q| B) : le plus léger arrive le premier. Ici la durée ne dépend pas de U, car T ne dépend pas de la vitesse.
:::

::: retenir
R = (1 / B) √(2 m U / |q|) et OM = 2R.
:::

## 🚦 Le filtre de vitesse : champs électrique et magnétique croisés

Une source émet des protons de toutes les vitesses. On voudrait ne garder que ceux d'une vitesse choisie.
Comment les trier avec deux champs ?

::: definition
**Filtre de vitesse** — région où un champ électrique E⃗ et un champ magnétique B⃗, perpendiculaires entre eux et à la vitesse, ont des sens choisis pour que les deux forces exercées sur la particule soient de sens opposés.
:::

::: figure Entre les plaques, la force électrique et la force magnétique sur le proton sont opposées
<svg viewBox="0 0 340 200"><title>Filtre de vitesse : proton en ligne droite entre deux plaques, champ électrique vers le haut, champ magnétique sortant</title><rect x="60" y="45" width="220" height="110" fill="#ecfdf5" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="80" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="80" cy="66" r="2" fill="#0f6e56"/><circle cx="80" cy="134" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="80" cy="134" r="2" fill="#0f6e56"/><circle cx="130" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="130" cy="66" r="2" fill="#0f6e56"/><circle cx="130" cy="134" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="130" cy="134" r="2" fill="#0f6e56"/><circle cx="230" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="230" cy="66" r="2" fill="#0f6e56"/><circle cx="230" cy="134" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="230" cy="134" r="2" fill="#0f6e56"/><circle cx="260" cy="66" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="260" cy="66" r="2" fill="#0f6e56"/><circle cx="260" cy="134" r="5.5" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><circle cx="260" cy="134" r="2" fill="#0f6e56"/><line x1="60" y1="35" x2="280" y2="35" stroke="#0f172a" stroke-width="5"/><line x1="60" y1="165" x2="280" y2="165" stroke="#0f172a" stroke-width="5"/><text x="300" y="40" text-anchor="middle" fill="#0f172a" font-size="18" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="300" y="170" text-anchor="middle" fill="#0f172a" font-size="18" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="20" y1="100" x2="320" y2="100" stroke="#b45309" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="20" y1="100" x2="67" y2="100" stroke="#2563eb" stroke-width="3"/><polygon points="75,100 65,105 65,95" fill="#2563eb"/><text x="40" y="90" text-anchor="middle" fill="#2563eb" font-size="14" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">v</text><circle cx="170" cy="100" r="5" fill="#0f172a"/><line x1="170" y1="100" x2="170" y2="63" stroke="#b91c1c" stroke-width="3"/><polygon points="170,55 175,65 165,65" fill="#b91c1c"/><text x="196" y="62" text-anchor="middle" fill="#b91c1c" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F élec</text><line x1="170" y1="100" x2="170" y2="137" stroke="#b91c1c" stroke-width="3"/><polygon points="170,145 165,135 175,135" fill="#b91c1c"/><text x="196" y="146" text-anchor="middle" fill="#b91c1c" font-size="12" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F mag</text><line x1="100" y1="150" x2="100" y2="120" stroke="#0f6e56" stroke-width="2.2"/><polygon points="100,112 105,122 95,122" fill="#0f6e56"/><text x="114" y="128" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="255" y="104" text-anchor="middle" fill="#0f6e56" font-size="13" font-weight="700" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B ⊙</text></svg>
:::

Sur la figure, les deux flèches rouges ont la même valeur pour la vitesse choisie : la somme des forces est nulle.

::: exemple E = 4,0·10⁴ V/m et B = 0,10 T

1. Mouvement rectiligne uniforme : les forces se compensent, |q| E = |q| v B.
2. D'où v = E / B = 4,0·10⁵ m/s.
3. Le champ entre deux plaques distantes de d vient d'une tension U : E = U / d.

:::

::: propriete
**Vitesse sélectionnée** — v = E / B, sans q ni m. Cas limite : à la sortie, tous les ions ont la même vitesse, et dans un second champ B₂ leurs rayons m v / (|q| B₂) sont proportionnels à m / |q|.
:::

::: verifie À toi : un proton trop lent
Un proton entre à 3,0·10⁵ m/s dans ce filtre. De quel côté est-il dévié ?

---

La force magnétique |q| v B est plus petite que |q| E : la force électrique l'emporte. Le proton est dévié du côté de cette force, vers le haut sur la figure.
:::

::: retenir
Passent sans déviation les particules de vitesse v = E / B.
:::

> 🏆 Tu sais courber une trajectoire, la chronométrer, accélérer des protons et trier des ions.
