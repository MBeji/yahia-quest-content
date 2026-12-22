# ⚡ La loi de Coulomb

> 💡 «Un peigne frotté soulève des bouts de papier : la force électrique, minuscule en apparence, peut vaincre le poids.»

La poussière qui colle à un écran, la photocopieuse qui fixe l'encre, la foudre : derrière, des charges électriques qui s'attirent ou se repoussent. Ce chapitre répond à une question : **quelle force deux charges au repos exercent-elles l'une sur l'autre ?** Tu passeras de l'observation des pendules à la loi de Coulomb, puis à la somme de plusieurs forces. Prérequis : poids P = m·g, équilibre d'un solide, vecteurs et projections sur deux axes, trigonométrie du triangle rectangle.

## ⚡ L'interaction électrique

On suspend au même point deux pendules électriques identiques : deux boules légères recouvertes d'une couche conductrice, pendues à des fils de soie. Sans charge, elles se touchent. On les charge par la même borne d'une machine électrostatique : elles s'écartent.
Que se passe-t-il, et que peut-on dire des deux actions ?

::: definition
**Interaction électrique** — Action mutuelle entre deux corps électrisés : chacun exerce une force sur l'autre. Elle est répulsive si les charges ont le même signe, attractive si elles ont des signes contraires. Deux corps neutres n'exercent l'un sur l'autre aucune force électrique.
:::

Un corps se charge quand des électrons passent d'un corps à l'autre (frottement, contact) : s'il en gagne, sa charge q est négative ; s'il en perd, elle est positive. La charge se mesure en coulomb (C) et |q| = n·e, avec n le nombre d'électrons gagnés ou perdus et e = 1,6·10⁻¹⁹ C.

::: figure Les deux boules, chargées de même signe, s'écartent du même angle α ; F⃗₁ est la force subie par la boule 2, F⃗₂ celle subie par la boule 1
<svg viewBox="0 0 340 200"><title>Deux pendules de même point d attache, écartés du même angle alpha</title><line x1="170" y1="20" x2="170" y2="185" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="170" y1="20" x2="117.6" y2="149.8" stroke="#0f172a" stroke-width="1.4"/><line x1="170" y1="20" x2="222.4" y2="149.8" stroke="#0f172a" stroke-width="1.4"/><line x1="117.6" y1="149.8" x2="222.4" y2="149.8" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/><circle cx="170" cy="20" r="3.5" fill="#0f172a"/><path d="M170 65 A45 45 0 0 1 153.1 61.7" fill="none" stroke="#0f6e56" stroke-width="1.6"/><path d="M170 72 A52 52 0 0 0 189.5 68.2" fill="none" stroke="#0f6e56" stroke-width="1.6"/><text x="152" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><text x="188" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="107.6" y1="149.8" x2="66.6" y2="149.8" stroke="#c2410c" stroke-width="2.4"/><polygon points="57.6,149.8 66.6,145.6 66.6,154" fill="#c2410c"/><line x1="232.4" y1="149.8" x2="273.4" y2="149.8" stroke="#c2410c" stroke-width="2.4"/><polygon points="282.4,149.8 273.4,154 273.4,145.6" fill="#c2410c"/><circle cx="117.6" cy="149.8" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="117.6" y="154.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="222.4" cy="149.8" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="222.4" y="154.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><text x="79.6" y="139.8" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₂</text><text x="260.4" y="139.8" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₁</text><text x="117.6" y="177.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">boule 1</text><text x="222.4" y="177.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">boule 2</text></svg>
:::

Les deux forces ont la même direction (la droite joignant les boules), des sens contraires et la même valeur : F⃗₁ = −F⃗₂, comme l'exige le principe de l'action et de la réaction.

::: exemple Lire la charge des boules

Valeur d'illustration : chaque boule porte q = +4,0·10⁻⁹ C après avoir touché la borne.

1. Le signe est le même pour les deux boules, car elles ont touché la même borne : elles se repoussent.
2. q > 0 : chaque boule a **perdu** des électrons.
3. n = |q| / e = 4,0·10⁻⁹ / 1,6·10⁻¹⁹ = 2,5·10¹⁰ électrons perdus.

:::

> ⚠️ Piège classique : « la boule la plus chargée repousse l'autre plus fort qu'elle n'est repoussée ». Non : une interaction a deux forces de **même valeur**, même si les charges sont très différentes. Seuls les effets (masses, déviations) peuvent différer.

::: verifie À toi : attraction ou répulsion ?
Une tige de verre a perdu des électrons, une tige d'ébonite en a gagné. Que font-elles l'une sur l'autre ?

---

Le verre est positif (électrons perdus), l'ébonite négative (électrons gagnés) : signes contraires, donc attraction, avec deux forces opposées de même valeur.
:::

::: retenir
Même signe : répulsion ; signes contraires : attraction. Les deux forces sont opposées et de même valeur.
:::

## 📏 Ce dont dépend la force

Une tige, suspendue par son milieu à un fil vertical, porte une petite boule B₁ à un bout et un contrepoids à l'autre.
On approche une boule B₂, posée sur un support isolant et chargée du même signe que B₁ : la tige tourne. Que change-t-on quand l'angle de rotation θ change ?

::: propriete
**Les deux facteurs** — La valeur de la force entre les deux boules augmente quand la valeur absolue de l'une ou de l'autre charge augmente, et diminue quand la distance entre elles augmente.
:::

::: figure Vue de dessus : plus la force sur B₁ est grande, plus la tige s'écarte de sa position initiale (angle θ)
<svg viewBox="0 0 340 200"><title>Vue de dessus : la tige portant la boule B1 tourne d un angle theta quand on approche la boule chargée B2</title><line x1="80" y1="120" x2="260" y2="120" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="96.3" y1="68.4" x2="243.7" y2="171.6" stroke="#0f172a" stroke-width="3"/><circle cx="170" cy="120" r="4" fill="#0f172a"/><path d="M128 120 A42 42 0 0 1 135.6 95.9" fill="none" stroke="#0f6e56" stroke-width="1.6"/><text x="113" y="108" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">θ</text><circle cx="96.3" cy="68.4" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="96.3" y="72.9" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="80" cy="150" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="80" y="154.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><rect x="236.7" y="164.6" width="14" height="14" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><text x="90.3" y="50.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₁</text><text x="58" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B₂</text><text x="180" y="108" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">fil vertical</text><text x="243.7" y="195.6" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">contrepoids</text><text x="215" y="30" text-anchor="middle" font-size="11" font-weight="600" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">position sans charge : pointillés</text></svg>
:::

L'angle θ sert d'indicateur : θ grand signale une force grande. On compare des situations, sans mesurer la force en newtons.

::: exemple Interpréter trois observations

1. On continue de charger B₂ : θ augmente, donc la force augmente avec |q₂|.
2. On décharge partiellement B₂ : θ diminue, donc la force diminue avec |q₂|.
3. On éloigne le support de B₂ sans toucher B₁ : θ diminue, donc la force diminue quand r augmente.

:::

> ⚠️ Une charge négative n'est pas « plus faible » qu'une charge positive : c'est la **valeur absolue** qui compte. Sur une même troisième charge, à la même distance, une boule de −8 nC exerce une force plus grande qu'une boule de +3 nC.

La mesure précise montre ensuite une loi : la force est proportionnelle au produit des valeurs absolues des deux charges et inversement proportionnelle au carré de la distance qui les sépare.

::: verifie À toi : prévoir θ
On approche B₂ de B₁ et, en même temps, on augmente la charge de B₂. Que fait θ ?

---

Les deux changements augmentent la force : θ augmente. Si l'un la faisait croître et l'autre décroître, on ne pourrait pas conclure sans les valeurs.
:::

::: retenir
La force augmente avec |q₁| et |q₂|, et diminue quand r augmente.
:::

## 🧲 La loi de Coulomb

Vers 1785, Coulomb mesure avec une balance de torsion la force entre deux petites boules chargées : l'angle de torsion du fil la traduit.
Comment écrire sa valeur en une formule ?

::: definition
**Loi de Coulomb** — Deux charges ponctuelles immobiles q₁ et q₂, distantes de r, exercent l'une sur l'autre deux forces de même valeur :

$$ F = k·|q₁|·|q₂| / r² $$

Dans le vide (pratiquement dans l'air), k = 1/(4π·ε₀) = 9·10⁹ N·m²·C⁻², où ε₀ est la permittivité du vide. k dépend du milieu.
:::

La loi suppose les charges **au repos**. Elle vaut à l'échelle microscopique comme macroscopique, et pour des objets non ponctuels si leur distance est très grande devant leurs dimensions.

::: figure Force entre des charges telles que |q₁·q₂| = 1,0·10⁻¹⁵ C², de 5 cm à 20 cm : doubler r divise F par 4
<svg viewBox="0 0 340 200"><title>Courbe de la force en fonction de la distance : elle est divisée par quatre quand la distance double</title><line x1="40" y1="165" x2="320" y2="165" stroke="#0f172a" stroke-width="1.4"/><line x1="40" y1="165" x2="40" y2="15" stroke="#0f172a" stroke-width="1.4"/><path d="M105 35.4 L111.5 57.9 L118 75 L124.5 88.3 L131 98.9 L137.5 107.4 L144 114.4 L150.5 120.2 L157 125 L163.5 129.1 L170 132.6 L176.5 135.6 L183 138.2 L189.5 140.5 L196 142.5 L202.5 144.3 L209 145.8 L215.5 147.2 L222 148.5 L228.5 149.6 L235 150.6 L241.5 151.5 L248 152.3 L254.5 153.1 L261 153.8 L267.5 154.4 L274 155 L280.5 155.5 L287 156 L293.5 156.5 L300 156.9" fill="none" stroke="#0f6e56" stroke-width="2.4"/><line x1="105" y1="165" x2="105" y2="35.4" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><line x1="40" y1="35.4" x2="105" y2="35.4" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><circle cx="105" cy="35.4" r="3.5" fill="#0f6e56"/><text x="105" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="170" y1="165" x2="170" y2="132.6" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><line x1="40" y1="132.6" x2="170" y2="132.6" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><circle cx="170" cy="132.6" r="3.5" fill="#0f6e56"/><text x="170" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="300" y1="165" x2="300" y2="156.9" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><line x1="40" y1="156.9" x2="300" y2="156.9" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><circle cx="300" cy="156.9" r="3.5" fill="#0f6e56"/><text x="300" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><text x="34" y="39.4" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3,6</text><text x="34" y="136.6" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,9</text><text x="34" y="157.9" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,23</text><text x="48" y="16" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F (mN)</text><text x="315" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r (cm)</text></svg>
:::

Avec les trois points marqués : à 5 cm, F = 3,6 mN ; à 10 cm, F = 0,9 mN ; à 20 cm, F ≈ 0,23 mN.

::: exemple Calculer une force

Deux boules portent q₁ = +2,0·10⁻⁸ C et q₂ = +5,0·10⁻⁸ C, à r = 10 cm (valeurs d'illustration).

1. On convertit en mètres, car k impose les unités SI : r = 0,10 m.
2. On applique la loi : F = 9·10⁹ × 2,0·10⁻⁸ × 5,0·10⁻⁸ / (0,10)².
3. Le produit des charges vaut 1,0·10⁻¹⁵ C², donc F = 9,0·10⁻⁶ / 1,0·10⁻² = 9,0·10⁻⁴ N.
4. q₁·q₂ > 0 : répulsion.

:::

> ⚠️ Piège : écrire F = k·|q₁|·|q₂| / r (oubli du carré) ou garder r en centimètres. Autre piège : pour isoler r, on obtient r² = k·|q₁|·|q₂| / F, puis on prend la **racine carrée**.

La valeur F est toujours positive : les signes des charges ne servent qu'à dire s'il y a attraction ou répulsion.

::: verifie À toi : retrouver une distance
À 4,0 cm, la force entre deux charges vaut 1,8 mN. À quelle distance vaut-elle 0,20 mN ?

---

La force est divisée par 1,8 / 0,20 = 9. Comme F varie en 1/r², la distance est multipliée par √9 = 3 : r = 12 cm.
:::

::: retenir
F = k·|q₁|·|q₂| / r², avec k = 9·10⁹ N·m²·C⁻² ; charges au repos.
:::

## ➡️ L'écriture vectorielle

La formule précédente donne la valeur.
Une force a aussi une direction et un sens : comment les écrire d'un seul coup, attraction ou répulsion ?

::: definition
**Forme vectorielle** — q₁ est en A, q₂ en B, et u⃗ est le vecteur unitaire porté par (AB), dirigé de A vers B. On note F⃗(1/2) la force exercée par q₁ sur q₂ et F⃗(2/1) celle exercée par q₂ sur q₁ :

$$ F⃗(1/2) = −F⃗(2/1) = k·(q₁·q₂ / r²)·u⃗ $$
:::

Ici les charges gardent leur **signe** : si q₁·q₂ > 0, F⃗(1/2) a le sens de u⃗ (répulsion) ; si q₁·q₂ < 0, il a le sens contraire (attraction).

::: figure u⃗ va de A vers B dans les deux cas ; le signe du produit q₁·q₂ décide du sens des forces
<svg viewBox="0 0 340 200"><title>Vecteur unitaire de A vers B : en haut répulsion, en bas attraction</title><line x1="40" y1="50" x2="300" y2="50" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="102" y1="64" x2="133" y2="64" stroke="#0f6e56" stroke-width="2.4"/><polygon points="142,64 133,68.2 133,59.8" fill="#0f6e56"/><text x="122" y="81" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><line x1="80" y1="50" x2="44" y2="50" stroke="#c2410c" stroke-width="2.4"/><polygon points="35,50 44,45.8 44,54.2" fill="#c2410c"/><line x1="260" y1="50" x2="296" y2="50" stroke="#c2410c" stroke-width="2.4"/><polygon points="305,50 296,54.2 296,45.8" fill="#c2410c"/><text x="55" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(2/1)</text><text x="290" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(1/2)</text><circle cx="90" cy="50" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="90" y="54.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="250" cy="50" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="250" y="54.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><text x="90" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₁ en A</text><text x="250" y="32" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₂ en B</text><text x="170" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₁·q₂ > 0</text><line x1="40" y1="140" x2="300" y2="140" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="102" y1="154" x2="133" y2="154" stroke="#0f6e56" stroke-width="2.4"/><polygon points="142,154 133,158.2 133,149.8" fill="#0f6e56"/><text x="122" y="171" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><line x1="100" y1="140" x2="136" y2="140" stroke="#c2410c" stroke-width="2.4"/><polygon points="145,140 136,144.2 136,135.8" fill="#c2410c"/><line x1="240" y1="140" x2="204" y2="140" stroke="#c2410c" stroke-width="2.4"/><polygon points="195,140 204,135.8 204,144.2" fill="#c2410c"/><text x="148" y="132" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(2/1)</text><text x="197" y="132" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(1/2)</text><circle cx="90" cy="140" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="90" y="144.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="250" cy="140" r="10" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="250" y="144.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">−</text><text x="90" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₁ en A</text><text x="250" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₂ en B</text><text x="170" y="110" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₁·q₂ < 0</text></svg>
:::

F⃗(1/2) est appliquée en B, sur q₂ ; F⃗(2/1) est appliquée en A, sur q₁.

::: exemple Écrire une force vectoriellement

q₁ = +4,0 nC en A, q₂ = −3,0 nC en B, AB = 6,0 cm (valeurs d'illustration).

1. r = 0,060 m, donc r² = 3,6·10⁻³ m².
2. q₁·q₂ = 4,0·10⁻⁹ × (−3,0·10⁻⁹) = −1,2·10⁻¹⁷ C².
3. F⃗(1/2) = 9·10⁹ × (−1,2·10⁻¹⁷) / 3,6·10⁻³ · u⃗ = −3,0·10⁻⁵ N · u⃗.
4. Le signe moins : F⃗(1/2) est dirigée de B vers A, q₂ est attirée par q₁ ; sa valeur est 3,0·10⁻⁵ N.

:::

> ⚠️ Piège : prendre la force **exercée par** q₁ pour la force **subie par** q₁. F⃗(1/2) agit sur q₂, pas sur q₁.

Le sens de u⃗ est un choix fixé par la notation : il va toujours de A (charge 1) vers B (charge 2).

::: verifie À toi : de quel côté ?
q₁ = −2 nC en A, q₂ = −5 nC en B. Dans quel sens est F⃗(2/1) ?

---

q₁·q₂ > 0 : répulsion. F⃗(2/1) agit sur q₁ en A et l'éloigne de B : elle a le sens contraire de u⃗.
:::

::: retenir
F⃗(1/2) = k·(q₁·q₂ / r²)·u⃗ : u⃗ de A vers B, signes conservés.
:::

## ➕ Superposition : charges alignées

Un bâton chargé agit sur une boule pendant qu'un second bâton agit aussi sur elle : la boule prend une position intermédiaire.
Comment combiner plusieurs actions ?

::: propriete
**Principe de superposition** — La force entre deux charges ne dépend pas de la présence des autres. La force subie par une charge q est la somme **vectorielle** des forces que chaque autre charge exercerait seule sur elle : F⃗ = F⃗(2/1) + F⃗(3/1) + … Cette somme s'appelle la **force équivalente** (ou résultante).
:::

::: figure A et B se repoussent, C attire la charge placée en B : les deux forces sur q₂ ont le même sens
<svg viewBox="0 0 340 130"><title>Trois charges alignées : sur la charge du milieu les deux forces ont le même sens</title><line x1="25" y1="60" x2="315" y2="60" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="182" y1="52" x2="217" y2="52" stroke="#c2410c" stroke-width="2.4"/><polygon points="226,52 217,56.2 217,47.8" fill="#c2410c"/><line x1="182" y1="68" x2="231" y2="68" stroke="#7c3aed" stroke-width="2.4"/><polygon points="240,68 231,72.2 231,63.8" fill="#7c3aed"/><circle cx="50" cy="60" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="50" y="64.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="170" cy="60" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="64.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="290" cy="60" r="10" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="290" y="64.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">−</text><text x="50" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A : q₁</text><text x="170" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B : q₂</text><text x="290" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C : q₃</text><text x="204" y="38" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(1/2)</text><text x="212" y="87" text-anchor="middle" font-size="11" font-weight="700" fill="#7c3aed" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(3/2)</text><text x="170" y="118" text-anchor="middle" font-size="11" font-weight="600" fill="#64748b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB = BC = 4 cm</text></svg>
:::

Quand les forces sont portées par la même droite, on choisit un sens positif : les valeurs s'ajoutent si les forces ont le même sens, se retranchent sinon.

::: exemple La charge du milieu

q₁ = +3,0 nC en A, q₂ = +2,0 nC en B, q₃ = −4,0 nC en C, AB = BC = 4,0 cm (valeurs d'illustration).

1. F(1/2) = 9·10⁹ × 6,0·10⁻¹⁸ / 1,6·10⁻³ = 3,4·10⁻⁵ N, répulsion : sur B, vers C.
2. F(3/2) = 9·10⁹ × 8,0·10⁻¹⁸ / 1,6·10⁻³ = 4,5·10⁻⁵ N, attraction : sur B, vers C.
3. Même sens : F = 3,4·10⁻⁵ + 4,5·10⁻⁵ = 7,9·10⁻⁵ N, vers C.

:::

Pour trouver où la force totale sur une charge q est nulle, on égale les deux valeurs : k·|q₁|·|q| / x² = k·|q₂|·|q| / y², où x et y sont les distances à q₁ et q₂. Il vient y / x = √(|q₂| / |q₁|) : la position ne dépend pas de q.

Pour deux charges de **même signe**, ce point est entre elles. Pour deux charges de **signes contraires**, il est sur la droite, à l'extérieur. Dans les deux cas, il est plus près de la charge de plus petite valeur absolue. Si |q₁| = |q₂|, il est au milieu pour deux charges de même signe, et il n'existe pas pour deux charges opposées. Si les deux charges extrêmes sont aussi libres, l'équilibre exige en plus que la force sur chacune soit nulle.

> ⚠️ Piège : croire qu'une troisième charge « bloque » ou « affaiblit » la force entre deux autres. Chaque force se calcule comme si les deux charges étaient seules.

::: verifie À toi : point d'équilibre
Des charges de +1,0 µC et +9,0 µC sont distantes de 40 cm. Où la force sur une troisième charge est-elle nulle ?

---

Entre les deux : y / x = √9 = 3 et x + y = 40 cm, donc x = 10 cm de la charge de 1,0 µC.
:::

::: retenir
Somme vectorielle, chaque force calculée seule ; sur une droite, on ajoute ou on retranche selon le sens.
:::

## 📐 Superposition : forces non alignées

Une charge est au sommet d'un angle droit : deux autres la repoussent suivant deux directions différentes.
La force totale vaut-elle la somme des deux valeurs ?

::: methode
**Additionner des forces** — 1. Calculer chaque valeur avec la loi de Coulomb. 2. Représenter chaque force au point d'application, à l'échelle. 3. Construire la somme (parallélogramme). 4. Calculer par projections sur deux axes, ou par trigonométrie.
:::

::: figure Deux forces perpendiculaires sur la charge en M : la somme est la diagonale du rectangle
<svg viewBox="0 0 340 215"><title>Deux forces perpendiculaires appliquées en M et leur somme, diagonale du rectangle</title><line x1="50" y1="120" x2="150" y2="120" stroke="#0f172a" stroke-width="1.4"/><line x1="150" y1="190" x2="150" y2="120" stroke="#0f172a" stroke-width="1.4"/><line x1="198" y1="120" x2="198" y2="56" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><line x1="150" y1="56" x2="198" y2="56" stroke="#64748b" stroke-width="1" stroke-dasharray="4 3"/><line x1="150" y1="120" x2="189" y2="120" stroke="#c2410c" stroke-width="2.4"/><polygon points="198,120 189,124.2 189,115.8" fill="#c2410c"/><line x1="150" y1="120" x2="150" y2="65" stroke="#c2410c" stroke-width="2.4"/><polygon points="150,56 154.2,65 145.8,65" fill="#c2410c"/><line x1="150" y1="120" x2="192.6" y2="63.2" stroke="#0f6e56" stroke-width="2.8"/><polygon points="198,56 196,65.7 189.2,60.7" fill="#0f6e56"/><circle cx="50" cy="120" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="50" y="124.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="150" cy="190" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="150" y="194.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><circle cx="150" cy="120" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="150" y="124.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><text x="50" y="145" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="172" y="194" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="164" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="204" y="124" text-anchor="start" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A) : 3,0 mN</text><text x="142" y="60" text-anchor="end" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(B) : 4,0 mN</text><text x="204" y="58" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text></svg>
:::

Perpendiculaires, les forces donnent F = √(F₁² + F₂²). Deux forces de **même valeur** F₀ faisant l'angle β ont une somme de valeur F = 2·F₀·cos(β/2), portée par la bissectrice.

::: exemple Angle droit

Sur la figure, A agit sur la charge en M avec 3,0 mN (vers la droite) et B avec 4,0 mN (vers le haut).

1. Les axes sont les directions des deux forces : F_x = 3,0 mN, F_y = 4,0 mN.
2. F = √(3,0² + 4,0²) = 5,0 mN.
3. Direction : tan φ = 4,0 / 3,0, soit φ ≈ 53° au-dessus de l'axe horizontal.

:::

Si deux charges **égales** sont placées symétriquement par rapport à un axe, et la charge étudiée sur cet axe, les composantes perpendiculaires à l'axe s'annulent : il reste la somme des composantes le long de l'axe. Si elles sont **opposées** (+q et −q), c'est l'inverse : la somme est perpendiculaire à l'axe. Dans un carré de côté a, la diagonale vaut a·√2, donc sa distance au carré vaut 2a².

> ⚠️ Piège : additionner 3,0 et 4,0 pour obtenir 7,0 mN. Une somme de forces est vectorielle : les valeurs ne s'ajoutent que si les forces ont même direction et même sens.

::: verifie À toi : deux forces égales
Deux forces de 2,0 mN font entre elles un angle de 90°. Valeur de leur somme ?

---

F = 2 × 2,0 × cos 45° ≈ 2,8 mN, sur la bissectrice.
:::

::: retenir
Forces non alignées : projections (ou 2·F₀·cos(β/2) pour deux forces égales), jamais l'addition des valeurs.
:::

## ⚖️ La force électrique face au poids

Une petite boule de polystyrène chargée est posée sur un support isolant, un bâton chargé est approché par le haut.
La force électrique suffit-elle à la soulever ?

::: methode
**Comparer deux forces verticales** — Calculer le poids P = m·g (m en kg) et la force électrique F. La boule quitte le support seulement si F ≥ P.
:::

::: figure La force électrique, vers le bâton, s'oppose au poids
<svg viewBox="0 0 340 200"><title>Une boule posée sur un support isolant, un bâton chargé au-dessus : la force électrique monte, le poids descend</title><rect x="110" y="150" width="120" height="14" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6"/><rect x="161" y="12" width="18" height="50" fill="#44403c" stroke="#0f172a" stroke-width="1.6"/><line x1="170" y1="128" x2="170" y2="91" stroke="#c2410c" stroke-width="2.4"/><polygon points="170,82 174.2,91 165.8,91" fill="#c2410c"/><line x1="170" y1="149" x2="170" y2="183" stroke="#7c3aed" stroke-width="2.4"/><polygon points="170,192 165.8,183 174.2,183" fill="#7c3aed"/><circle cx="170" cy="139" r="11" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="143.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><text x="147" y="137" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q</text><text x="196" y="56" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q′ < 0</text><text x="184" y="98" text-anchor="start" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F électrique</text><text x="184" y="190" text-anchor="start" font-size="11" font-weight="700" fill="#7c3aed" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P = m·g</text><line x1="125" y1="62" x2="125" y2="139" stroke="#64748b" stroke-width="1.2"/><line x1="119" y1="62" x2="161" y2="62" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/><line x1="119" y1="139" x2="157" y2="139" stroke="#64748b" stroke-width="1" stroke-dasharray="3 3"/><text x="115" y="104" text-anchor="end" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text><text x="260" y="161" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">support</text></svg>
:::

Tant que F < P, la boule reste posée : le support exerce alors une réaction qui complète la force électrique.

::: exemple Une boule de 0,10 g

m = 0,10 g, q = +1,0·10⁻⁸ C, bâton de charge q′ = −5,0·10⁻⁸ C à r = 5,0 cm, g = 9,8 N·kg⁻¹ (valeurs d'illustration).

1. P = 1,0·10⁻⁴ × 9,8 = 9,8·10⁻⁴ N.
2. F = 9·10⁹ × 1,0·10⁻⁸ × 5,0·10⁻⁸ / (0,050)² = 1,8·10⁻³ N.
3. F > P : la boule se soulève.
4. Distance limite : F = P donne r₀ = √(k·|q·q′| / (m·g)) ≈ 6,8·10⁻² m. La boule se soulève si r ≤ 6,8 cm.

:::

> ⚠️ Piège : comparer F (en N) à la masse (en kg). On compare la force électrique au **poids** P = m·g.

Pour les particules élémentaires, le poids est tout à fait négligeable : la force électrique entre un proton et un électron est des milliards de milliards de fois plus grande que le poids de l'électron.

::: verifie À toi : la boule bouge-t-elle ?
Une boule de 0,50 g subit une force électrique verticale vers le haut de 6,0·10⁻³ N. Quitte-t-elle le support ?

---

P = 5,0·10⁻⁴ × 9,8 = 4,9·10⁻³ N ; F > P : oui, elle se soulève.
:::

::: retenir
La boule quitte le support quand F ≥ m·g ; la distance limite vient de F = m·g.
:::

## 🪀 Le pendule à l'équilibre

Un bâton chargé, approché d'une boule pendue et chargée, la dévie : le fil s'incline d'un angle α.
Peut-on en déduire la force électrique sans la mesurer ?

::: methode
**Bilan des trois forces** — Poids P⃗, tension T⃗ du fil, force électrique F⃗. À l'équilibre, P⃗ + T⃗ + F⃗ = 0⃗. On projette sur l'horizontale et sur la verticale.
:::

::: figure La boule, attirée par le bâton, reste en équilibre sous trois forces ; F⃗ est ici horizontale
<svg viewBox="0 0 340 230"><title>Pendule dévié par un bâton chargé : tension le long du fil, poids vertical, force électrique horizontale</title><line x1="90" y1="18" x2="170" y2="18" stroke="#0f172a" stroke-width="3"/><line x1="130" y1="18" x2="130" y2="180" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="130" y1="18" x2="184.9" y2="135.8" stroke="#0f172a" stroke-width="1.4"/><path d="M130 63 A45 45 0 0 0 149 58.8" fill="none" stroke="#0f6e56" stroke-width="1.6"/><text x="143" y="75" text-anchor="middle" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="184.9" y1="135.8" x2="159.2" y2="80.5" stroke="#0f6e56" stroke-width="2.4"/><polygon points="155.4,72.4 163,78.8 155.4,82.3" fill="#0f6e56"/><line x1="184.9" y1="135.8" x2="184.9" y2="190.3" stroke="#7c3aed" stroke-width="2.4"/><polygon points="184.9,199.3 180.7,190.3 189.1,190.3" fill="#7c3aed"/><line x1="184.9" y1="135.8" x2="205.5" y2="135.8" stroke="#c2410c" stroke-width="2.4"/><polygon points="214.5,135.8 205.5,140 205.5,131.6" fill="#c2410c"/><circle cx="184.9" cy="135.8" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="184.9" y="140.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">+</text><rect x="270" y="127.8" width="55" height="16" fill="#44403c" stroke="#0f172a" stroke-width="1.6"/><text x="167.4" y="74.4" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="196.9" y="199.3" text-anchor="start" font-size="13" font-weight="700" fill="#7c3aed" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="214.5" y="125.8" text-anchor="middle" font-size="13" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="297" y="163.8" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bâton</text></svg>
:::

Avec F⃗ horizontale : T·sin α = F et T·cos α = m·g. On en tire tan α = F / (m·g) et T = m·g / cos α.

::: exemple Force sur la boule

m = 0,10 g, α = 15°, g = 9,8 N·kg⁻¹ (valeurs d'illustration).

1. m = 1,0·10⁻⁴ kg, donc P = 9,8·10⁻⁴ N.
2. F = P·tan α = 9,8·10⁻⁴ × tan 15° ≈ 2,6·10⁻⁴ N.
3. T = P / cos α ≈ 1,0·10⁻³ N, un peu plus grande que P.

:::

Deux boules identiques de même charge, pendues au même point par des fils de longueur ℓ : chacune s'écarte de α de la verticale, **moitié** de l'angle entre les fils, et la distance entre elles vaut r = 2·ℓ·sin α.

> ⚠️ Piège : écrire T = m·g. La tension équilibre à la fois le poids et la force électrique, donc T > m·g.

::: verifie À toi : angle et force
Une boule de poids 2,0·10⁻³ N est écartée de α = 45° par une force horizontale. Que vaut cette force ?

---

F = m·g·tan 45° = 2,0·10⁻³ N : à 45°, la force égale le poids.
:::

::: retenir
tan α = F / (m·g) pour F horizontale ; α se compte à partir de la verticale.
:::
