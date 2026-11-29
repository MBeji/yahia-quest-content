# ⚡ L'interaction électrique — de la loi de Coulomb au champ électrique

> 💡 «Deux charges n'ont pas besoin de se toucher pour s'influencer : l'espace qui les sépare porte déjà le message.»

Un éclair jaillit entre un nuage et le sol sans que rien ne les relie : des charges électriques agissent à distance. Huit notions te mènent de la charge électrique jusqu'à l'équilibre d'un pendule électrique : les deux espèces de charges, la loi de Coulomb, le champ électrique et la relation F⃗ = qE⃗, les lignes de champ, le champ d'une charge ponctuelle, la superposition de deux champs, les spectres de deux charges et le champ uniforme, enfin l'équilibre d'un pendule électrique. Tu auras besoin des forces (poids, tension d'un fil), des vecteurs et de leurs projections sur deux axes.

## ⚡ Les deux espèces de charges et l'interaction électrique

Deux petites sphères métalliques (A) et (B) pendent à des fils isolants, fils verticaux. On touche les deux avec un bâton d'ébonite frotté : elles s'écartent. On recommence en touchant (A) avec l'ébonite et (B) avec un bâton de verre frotté : elles se rapprochent.
Qu'est-ce qui écarte ou rapproche ces sphères, et comment décrire cette interaction ?

::: definition
**Charge et interaction électrique** — Le frottement de deux corps s'accompagne d'un transfert d'électrons : le corps qui en gagne a un **excès** de charges négatives (il est électrisé négativement), l'autre a un **défaut** de charges négatives (il est électrisé positivement). Il existe donc deux espèces de charges. Deux corps électrisés exercent l'un sur l'autre une **interaction électrique**, répulsive si leurs charges ont le même signe, attractive si elles ont des signes contraires.
:::

::: propriete
**Charge quantifiée** — La charge d'un corps est un multiple entier de la charge élémentaire : q = ± n·e, avec e = 1,6·10⁻¹⁹ C (valeur usuelle). La charge s'exprime en coulomb (C), et le nombre d'électrons en excès ou en défaut est n = |q| / e.
:::

::: figure Deux sphères suspendues : à gauche elles portent des charges de même signe et s'écartent, à droite des charges de signes contraires et elles se rapprochent ; les flèches sont les forces F(B/A) et F(A/B)
<svg viewBox="0 0 340 200"><title>Deux sphères suspendues : même signe, elles s'écartent ; signes contraires, elles se rapprochent</title><line x1="60" y1="22" x2="45" y2="130" stroke="#0f172a" stroke-width="1.4"/><circle cx="60" cy="22" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><line x1="110" y1="22" x2="125" y2="130" stroke="#0f172a" stroke-width="1.4"/><circle cx="110" cy="22" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="45" cy="130" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="45" y="134.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><circle cx="125" cy="130" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="125" y="134.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="36" y1="130" x2="14" y2="130" stroke="#c2410c" stroke-width="2.4"/><polygon points="6,130 15,126 15,134" fill="#c2410c"/><line x1="134" y1="130" x2="156" y2="130" stroke="#c2410c" stroke-width="2.4"/><polygon points="164,130 155,134 155,126" fill="#c2410c"/><text x="22" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(B/A)</text><text x="148" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text><text x="45" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="125" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="85" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">même signe : répulsion</text><line x1="205" y1="22" x2="225" y2="130" stroke="#0f172a" stroke-width="1.4"/><circle cx="205" cy="22" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><line x1="305" y1="22" x2="285" y2="130" stroke="#0f172a" stroke-width="1.4"/><circle cx="305" cy="22" r="2.5" fill="#0f172a" stroke="#0f172a" stroke-width="1.6"/><circle cx="225" cy="130" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="225" y="134.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><circle cx="285" cy="130" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="285" y="134.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="236" y1="130" x2="246" y2="130" stroke="#c2410c" stroke-width="2.4"/><polygon points="254,130 245,134 245,126" fill="#c2410c"/><line x1="274" y1="130" x2="264" y2="130" stroke="#c2410c" stroke-width="2.4"/><polygon points="256,130 265,126 265,134" fill="#c2410c"/><text x="222" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(B/A)</text><text x="288" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text><text x="225" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="285" y="160" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="255" y="188" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">signes contraires : attraction</text></svg>
:::

Sur la figure, chaque sphère subit une force : F⃗(A/B) est la force exercée par (A) sur (B), F⃗(B/A) celle exercée par (B) sur (A). Elles sont opposées et portées par la droite (AB).

::: exemple Compter les électrons en excès sur la sphère (A)

Valeur d'illustration : la sphère (A), touchée par l'ébonite, porte q(A) = −3,2·10⁻⁹ C.

1. Le signe est négatif : (A) a **gagné** des électrons, car seuls les électrons passent d'un corps à l'autre.
2. Chaque électron porte −e, donc le nombre d'électrons en excès est n = |q(A)| / e.
3. n = 3,2·10⁻⁹ / 1,6·10⁻¹⁹ = 2,0·10¹⁰ électrons en excès.
4. Vérification : n·e = 2,0·10¹⁰ × 1,6·10⁻¹⁹ = 3,2·10⁻⁹ C, la charge de départ.
5. (B), touchée par le verre frotté, porte une charge de signe contraire à celle d'(A) : l'interaction est attractive, comme on l'observe.

:::

> ⚠️ Piège classique : « le verre est positif parce qu'il a reçu des charges positives ». Non : seuls des électrons se déplacent d'un corps à l'autre, et le verre est positif parce qu'il a **perdu** des électrons.

::: propriete
**Ce qu'il faut savoir** — Des charges de même signe se repoussent, des charges de signes contraires s'attirent, par deux forces opposées portées par (AB). Si les deux objets sont neutres, ils n'exercent aucune force électrique l'un sur l'autre : les fils de deux sphères neutres restent verticaux. (Un objet chargé attire un objet neutre par influence : phénomène hors du cadre de la loi de Coulomb, qui ne traite que des charges ponctuelles.)
:::

::: verifie À toi : excès ou défaut ?
Une tige de verre frottée porte q = +6,4·10⁻⁹ C. A-t-elle gagné ou perdu des électrons, et combien ?

---

q > 0 : la tige a perdu des électrons (défaut), car un électron porte une charge négative. Leur nombre est n = |q| / e = 6,4·10⁻⁹ / 1,6·10⁻¹⁹ = 4,0·10¹⁰.
:::

::: retenir
Un corps électrisé a un excès (q < 0) ou un défaut (q > 0) d'électrons, n = |q| / e, et deux corps chargés se repoussent s'ils ont le même signe, s'attirent sinon.
:::

## 🧲 La loi de Coulomb

Coulomb a mesuré la force entre deux petites sphères chargées avec une balance de torsion : l'angle dont la fibre se tord donne la valeur de la force. Il a trouvé qu'elle est proportionnelle au produit des valeurs absolues des charges et inversement proportionnelle au carré de la distance.
Comment écrire cela en une formule, et quelle force s'exerce entre deux objets ponctuels de charges q(A) = +2,0 µC et q(B) = −3,0 µC, distants de 30 cm (valeurs d'illustration) ?

::: definition
**Loi de Coulomb** — Deux objets ponctuels immobiles (A) et (B), de charges q(A) et q(B), exercent l'un sur l'autre deux forces de **même valeur** :

$$ F = ‖F⃗(A/B)‖ = ‖F⃗(B/A)‖ = K·|q(A)|·|q(B)| / AB² $$

Dans le vide, K = 1/(4πε₀) = 9·10⁹ N·m²·C⁻² (ε₀ est la permittivité du vide). Dans l'air, K a pratiquement la même valeur.
:::

Voici ce que devient la force F₀ = 0,60 N de notre exemple quand on change une seule donnée à la fois :

| Changement | Valeur de la force |
| --- | --- |
| aucun (30 cm, 2,0 µC et 3,0 µC) | 0,60 N |
| distance doublée (60 cm) | 0,15 N |
| distance triplée (90 cm) | 6,7·10⁻² N |
| charge de (B) doublée (6,0 µC) | 1,2 N |
| les deux charges doublées | 2,4 N |

Les valeurs de ce tableau découlent de la formule : la force est divisée par le carré du facteur sur la distance, et multipliée par le produit des facteurs sur les charges.

::: exemple Calculer la force entre (A) et (B)

1. On convertit en unités SI, car K est donné en N·m²·C⁻² : q(A) = 2,0·10⁻⁶ C, |q(B)| = 3,0·10⁻⁶ C, AB = 0,30 m.
2. On applique la loi de Coulomb : F = K·|q(A)|·|q(B)| / AB².
3. F = 9·10⁹ × 2,0·10⁻⁶ × 3,0·10⁻⁶ / (0,30)² = 5,4·10⁻² / 9,0·10⁻² = 0,60 N.
4. q(A)·q(B) < 0 : les charges ont des signes contraires, donc l'interaction est attractive.
5. Ordre de grandeur : 0,60 N est le poids d'une masse de 61 g environ (0,60 / 9,8), une force bien mesurable.

:::

> ⚠️ Piège classique : « doubler la distance divise la force par 2 ». Ce serait vrai si la force variait en 1/AB. Elle varie en 1/AB² : à 60 cm, F = 0,60 / 4 = 0,15 N, et non 0,30 N.

::: propriete
**Forme vectorielle** — La force exercée par (A) sur (B) est :

$$ F⃗(A/B) = K·(q(A)·q(B) / AB²)·i⃗ $$

où i⃗, vecteur unitaire de la droite (AB), est dirigé de A vers B. Si q(A)·q(B) > 0, F⃗(A/B) a le sens de i⃗ : (B) est repoussé. Si q(A)·q(B) < 0, elle a le sens contraire : (B) est attiré vers (A).
:::

::: figure Force F(A/B) exercée par A sur B selon le signe du produit des charges, avec le vecteur unitaire i dirigé de A vers B
<svg viewBox="0 0 340 180"><title>Force exercée par A sur B : même sens que le vecteur unitaire i si le produit des charges est positif, sens contraire s'il est négatif</title><line x1="60" y1="52" x2="280" y2="52" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="80" cy="52" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="80" y="56.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="240" cy="52" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="240" y="56.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="80" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="240" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="80" y1="30" x2="116" y2="30" stroke="#0f172a" stroke-width="2.2"/><polygon points="124,30 115,34 115,26" fill="#0f172a"/><text x="102" y="24" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="240" y1="52" x2="288" y2="52" stroke="#c2410c" stroke-width="2.6"/><polygon points="296,52 287,56 287,48" fill="#c2410c"/><text x="278" y="44" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text><text x="170" y="80" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q(A)·q(B) > 0</text><line x1="60" y1="136" x2="280" y2="136" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="80" cy="136" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="80" y="140.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="240" cy="136" r="10" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="240" y="140.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="80" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="240" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><line x1="80" y1="114" x2="116" y2="114" stroke="#0f172a" stroke-width="2.2"/><polygon points="124,114 115,118 115,110" fill="#0f172a"/><text x="102" y="108" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><line x1="240" y1="136" x2="192" y2="136" stroke="#c2410c" stroke-width="2.6"/><polygon points="184,136 193,132 193,140" fill="#c2410c"/><text x="190" y="128" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F(A/B)</text><text x="170" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q(A)·q(B) < 0</text></svg>
:::

Sur la figure, le vecteur i⃗ part de A vers B et la force F⃗(A/B), tracée sur (B), a le sens de i⃗ dans la rangée du haut, le sens contraire dans la rangée du bas.

Trois précisions sur la loi :

- les deux forces ont la même valeur même si |q(B)| est plus grand que |q(A)| : c'est l'interaction qui a une valeur, pas chaque charge ;
- le signe des charges ne donne que le **sens** : la valeur F utilise |q(A)| et |q(B)|, donc elle est toujours positive ;
- dans un isolant autre que l'air ou le vide (milieu diélectrique), on remplace ε₀ par ε = ε₀·εᵣ, où εᵣ est la permittivité relative de l'isolant : K devient 1/(4πε₀εᵣ).

::: verifie À toi : refaire le calcul
Dans l'air, deux objets ponctuels portent q(A) = +1,0 µC et q(B) = +4,0 µC et sont à 20 cm l'un de l'autre. Quelle est la valeur des forces, et quelle est la nature de l'interaction ?

---

On convertit : AB = 0,20 m. F = 9·10⁹ × 1,0·10⁻⁶ × 4,0·10⁻⁶ / (0,20)² = 3,6·10⁻² / 4,0·10⁻² = 0,90 N. Les deux forces ont cette valeur (même si q(B) est quatre fois plus grande). Le produit q(A)·q(B) est positif : l'interaction est répulsive.
:::

::: retenir
F = K·|q(A)|·|q(B)| / AB² avec K = 9·10⁹ N·m²·C⁻² : même valeur pour les deux forces, en 1/AB², et le signe de q(A)·q(B) donne seulement le sens.
:::

## 🔭 Le champ électrique et la relation F⃗ = qE⃗

Dans une région sans autre charge, une petite boule (B), chargée négativement, pend à un fil vertical. On approche l'extrémité d'une baguette d'ébonite chargée négativement : le fil dévie. Une troisième force, d'origine électrique, agit sur la boule. Supposons qu'en un point M une autre boule, de charge q₁ = +2,0 nC, subisse une force de valeur 6,0·10⁻⁴ N (valeurs d'illustration).
Que faut-il changer dans l'espace autour de la baguette pour expliquer cette force, et comment la décrire sans dépendre de la boule choisie ?

::: definition
**Champ électrique** — Un champ électrique règne dans une région de l'espace si, dans cette région, un corps électrisé subit une force électrique. En un point M, le **vecteur champ électrique** est E⃗(M) = F⃗/q : il ne dépend pas de la charge q placée en M, appelée charge témoin.
:::

Quand on remplace la boule par des charges de valeurs absolues de plus en plus petites, la force diminue, mais le rapport F⃗/q garde la même valeur en M : c'est ce rapport qui décrit le champ.

::: propriete
**Force électrique** — Une charge ponctuelle q placée en M, où le champ est E⃗(M), subit la force :

$$ F⃗ = q·E⃗(M) $$

Si q > 0, F⃗ a le sens de E⃗ ; si q < 0, F⃗ a le sens contraire. La valeur du champ s'exprime en N·C⁻¹ ou en V·m⁻¹.
:::

::: figure Le champ E en M est le même dans les deux rangées : la force F sur une charge placée en M a le sens de E si la charge est positive, le sens contraire si elle est négative
<svg viewBox="0 0 340 168"><title>Le même champ E en M : la force F a le sens de E pour une charge positive, le sens contraire pour une charge négative</title><circle cx="70" cy="48" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><line x1="70" y1="48" x2="124" y2="48" stroke="#0f6e56" stroke-width="2.8"/><polygon points="132,48 123,52 123,44" fill="#0f6e56"/><text x="101" y="39" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E(M)</text><text x="70" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><circle cx="236" cy="48" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="236" y="52.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="246" y1="48" x2="304" y2="48" stroke="#c2410c" stroke-width="2.8"/><polygon points="312,48 303,52 303,44" fill="#c2410c"/><text x="282" y="39" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="236" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q > 0</text><circle cx="70" cy="128" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><line x1="70" y1="128" x2="124" y2="128" stroke="#0f6e56" stroke-width="2.8"/><polygon points="132,128 123,132 123,124" fill="#0f6e56"/><text x="101" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E(M)</text><text x="70" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><circle cx="236" cy="128" r="10" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="236" y="132.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="226" y1="128" x2="168" y2="128" stroke="#c2410c" stroke-width="2.8"/><polygon points="160,128 169,124 169,132" fill="#c2410c"/><text x="190" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="236" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q < 0</text><text x="70" y="12" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">champ en M</text><text x="236" y="12" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">charge q placée en M (reportée)</text></svg>
:::

Sur la figure, le champ E⃗(M) est le même dans les deux rangées : seul le signe de la charge change le sens de la force F⃗ = q·E⃗.

::: exemple Du champ à la force

1. En M, la charge témoin q₁ = +2,0 nC subit F₁ = 6,0·10⁻⁴ N : le champ vaut E = F₁ / q₁ = 6,0·10⁻⁴ / 2,0·10⁻⁹ = 3,0·10⁵ N·C⁻¹, et E⃗ a le sens de F⃗₁ car q₁ > 0.
2. On remplace q₁ par q₂ = −5,0 nC au même point : E⃗(M) ne change pas, car il ne dépend pas de la charge placée en M.
3. La force vaut maintenant F₂ = |q₂|·E = 5,0·10⁻⁹ × 3,0·10⁵ = 1,5·10⁻³ N.
4. q₂ < 0 : F⃗₂ a le sens **contraire** de E⃗(M).
5. Vérification : le rapport F₂ / |q₂| = 1,5·10⁻³ / 5,0·10⁻⁹ = 3,0·10⁵ N·C⁻¹, la valeur de départ.

:::

> ⚠️ Piège classique : « le champ en M change quand on change la charge placée en M ». Non : la force change (F₂ n'est pas F₁), mais E⃗(M) = F⃗/q reste le même, car la force est proportionnelle à q.

::: propriete
**Ce qu'il faut savoir** — Le champ en M se calcule avec n'importe quelle charge témoin, et il est défini même si aucune charge n'y est placée. Pour une charge négative, la force est de sens contraire au champ ; sa valeur est |q|·E.
:::

::: verifie À toi : prévoir la force
En un point, le champ a pour valeur E = 2,0·10⁴ N·C⁻¹. Une charge q = −3,0 µC y est placée. Quelles sont la valeur et le sens de la force ?

---

F = |q|·E = 3,0·10⁻⁶ × 2,0·10⁴ = 6,0·10⁻² N. La charge est négative : la force a le sens contraire de E⃗, car F⃗ = q·E⃗ et q < 0.
:::

::: retenir
E⃗(M) = F⃗/q ne dépend pas de la charge placée en M, et F⃗ = q·E⃗ : même sens que E⃗ si q > 0, sens contraire si q < 0.
:::

## 🌌 Les lignes de champ et le spectre électrique

On plonge dans l'huile de paraffine la pointe d'une tige reliée à une machine électrostatique, puis on saupoudre de graines de ricin légères. Les graines se rangent sur des droites qui rayonnent autour de la pointe.
Comment une graine « sent »-elle le champ, et que dessine l'ensemble des graines ?

::: definition
**Ligne de champ et spectre** — Une ligne de champ est une ligne qui, en chacun de ses points, est **tangente** au vecteur champ électrique E⃗ en ce point ; elle est orientée dans le sens de E⃗. L'ensemble des lignes de champ forme le **spectre électrique**.
:::

::: figure Les grains (traits épais) s'alignent le long de droites qui se rejoignent à la pointe : ils matérialisent les lignes de champ, et E est porté par ces droites
<svg viewBox="0 0 340 210"><title>Grains allongés rangés le long de droites qui se rejoignent à la pointe d'une tige reliée à la machine</title><line x1="184" y1="105" x2="274" y2="105" stroke="#cbd5e1" stroke-width="1"/><line x1="205" y1="105" x2="219" y2="105" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="229" y1="105" x2="243" y2="105" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="253" y1="105" x2="267" y2="105" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="179.9" y1="114.9" x2="243.5" y2="178.5" stroke="#cbd5e1" stroke-width="1"/><line x1="194.7" y1="129.7" x2="204.6" y2="139.6" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="211.7" y1="146.7" x2="221.6" y2="156.6" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="228.7" y1="163.7" x2="238.6" y2="173.6" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="170" y1="119" x2="170" y2="209" stroke="#cbd5e1" stroke-width="1"/><line x1="170" y1="140" x2="170" y2="154" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="170" y1="164" x2="170" y2="178" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="170" y1="188" x2="170" y2="202" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="160.1" y1="114.9" x2="96.5" y2="178.5" stroke="#cbd5e1" stroke-width="1"/><line x1="145.3" y1="129.7" x2="135.4" y2="139.6" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="128.3" y1="146.7" x2="118.4" y2="156.6" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="111.3" y1="163.7" x2="101.4" y2="173.6" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="156" y1="105" x2="66" y2="105" stroke="#cbd5e1" stroke-width="1"/><line x1="135" y1="105" x2="121" y2="105" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="111" y1="105" x2="97" y2="105" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="87" y1="105" x2="73" y2="105" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="160.1" y1="95.1" x2="96.5" y2="31.5" stroke="#cbd5e1" stroke-width="1"/><line x1="145.3" y1="80.3" x2="135.4" y2="70.4" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="128.3" y1="63.3" x2="118.4" y2="53.4" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="111.3" y1="46.3" x2="101.4" y2="36.4" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="170" y1="91" x2="170" y2="1" stroke="#cbd5e1" stroke-width="1"/><line x1="170" y1="70" x2="170" y2="56" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="170" y1="46" x2="170" y2="32" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="170" y1="22" x2="170" y2="8" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="179.9" y1="95.1" x2="243.5" y2="31.5" stroke="#cbd5e1" stroke-width="1"/><line x1="194.7" y1="80.3" x2="204.6" y2="70.4" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="211.7" y1="63.3" x2="221.6" y2="53.4" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><line x1="228.7" y1="46.3" x2="238.6" y2="36.4" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><circle cx="170" cy="105" r="8" fill="#0f172a" stroke="#0f172a" stroke-width="1.2"/><text x="166" y="129" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">pointe</text><line x1="276" y1="105" x2="312" y2="105" stroke="#0f6e56" stroke-width="3.0"/><polygon points="320,105 311,109 311,101" fill="#0f6e56"/><text x="298" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

Sur la figure, chaque grain est un trait épais aligné sur une droite qui passe par la pointe ; le vecteur E⃗ tracé en un point est porté par cette droite.

::: exemple Exploiter l'expérience des graines de ricin

1. Une graine est ovale : placée dans un champ E⃗, elle porte à ses deux extrémités les charges +|q| et −|q|.
2. D'après F⃗ = q·E⃗, ces extrémités subissent les forces F⃗ = +|q|·E⃗ et F⃗′ = −|q|·E⃗ : deux forces opposées, qui forment un couple.
3. Ce couple fait tourner la graine jusqu'à ce que son axe soit dans la direction de E⃗.
4. En chaque point, une graine indique donc la direction de E⃗ : leur ensemble dessine les lignes de champ, ici des droites qui concourent à la pointe.

:::

> ⚠️ Piège classique : dessiner E⃗ perpendiculaire à la ligne de champ, en le confondant avec la normale d'une courbe. Non : E⃗ est **tangent** à la ligne, donc porté par elle. Les graines montrent la direction de E⃗ ; elles ne s'alignent pas en travers.

::: propriete
**Lire une ligne de champ** — En un point d'une ligne, E⃗ est tangent à la ligne et a le sens de son orientation. Sur une ligne courbe, la direction de E⃗ change d'un point à l'autre ; sur une droite, elle ne change pas. Une ligne de champ ne donne pas la valeur de E⃗ : celle-ci se calcule avec les formules du chapitre.
:::

::: verifie À toi : tracer E⃗ sur une ligne courbe
Une ligne de champ est un demi-cercle orienté de gauche à droite en passant par le haut. Quelle est la direction de E⃗ au sommet du demi-cercle ?

---

Au sommet, la tangente au demi-cercle est horizontale. E⃗ est donc horizontal, orienté de gauche à droite, comme la ligne.
:::

::: retenir
Une ligne de champ est tangente à E⃗ en chaque point et orientée dans son sens ; l'ensemble des lignes est le spectre électrique.
:::

## ⚛️ Le champ créé par une charge ponctuelle

On place une charge Q en un point A. Une charge témoin q, placée en M, subit d'après Coulomb la force F⃗ = K·(Q·q / AM²)·u⃗, où u⃗ est le vecteur unitaire de la droite (AM) dirigé de A vers M. D'après la définition du champ, cette force vaut aussi q·E⃗(M).
Que vaut le champ créé par Q seule, et quel est son sens selon le signe de Q ?

::: definition
**Champ d'une charge ponctuelle** — En identifiant q·E⃗(M) et K·(Q·q / AM²)·u⃗, on obtient le champ créé en M par la charge Q placée en A :

$$ E⃗(M) = K·(Q / AM²)·u⃗ $$

Sa valeur est E = K·|Q| / AM², en N·C⁻¹. Le champ est **centrifuge** (il s'éloigne de A) si Q > 0, **centripète** (il va vers A) si Q < 0.
:::

::: figure Lignes de champ d'une charge ponctuelle placée en A : droites orientées vers l'extérieur pour Q > 0 (champ centrifuge), vers l'intérieur pour Q < 0 (champ centripète)
<svg viewBox="0 0 340 200"><title>Champ d'une charge ponctuelle : lignes droites issues de A, vers l'extérieur si Q est positive, vers l'intérieur si Q est négative</title><line x1="99" y1="100" x2="159" y2="100" stroke="#0f172a" stroke-width="1.4"/><polygon points="137,100 129,103.5 129,96.5" fill="#0f172a"/><line x1="94.9" y1="109.9" x2="137.3" y2="152.3" stroke="#0f172a" stroke-width="1.4"/><polygon points="121.8,136.8 113.6,133.6 118.6,128.6" fill="#0f172a"/><line x1="85" y1="114" x2="85" y2="174" stroke="#0f172a" stroke-width="1.4"/><polygon points="85,152 81.5,144 88.5,144" fill="#0f172a"/><line x1="75.1" y1="109.9" x2="32.7" y2="152.3" stroke="#0f172a" stroke-width="1.4"/><polygon points="48.2,136.8 51.4,128.6 56.4,133.6" fill="#0f172a"/><line x1="71" y1="100" x2="11" y2="100" stroke="#0f172a" stroke-width="1.4"/><polygon points="33,100 41,96.5 41,103.5" fill="#0f172a"/><line x1="75.1" y1="90.1" x2="32.7" y2="47.7" stroke="#0f172a" stroke-width="1.4"/><polygon points="48.2,63.2 56.4,66.4 51.4,71.4" fill="#0f172a"/><line x1="85" y1="86" x2="85" y2="26" stroke="#0f172a" stroke-width="1.4"/><polygon points="85,48 88.5,56 81.5,56" fill="#0f172a"/><line x1="94.9" y1="90.1" x2="137.3" y2="47.7" stroke="#0f172a" stroke-width="1.4"/><polygon points="121.8,63.2 118.6,71.4 113.6,66.4" fill="#0f172a"/><circle cx="85" cy="100" r="11" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="85" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="75" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="147" cy="100" r="3" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><line x1="147" y1="84" x2="173" y2="84" stroke="#0f6e56" stroke-width="2.8"/><polygon points="181,84 172,88 172,80" fill="#0f6e56"/><text x="147" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="153" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><line x1="269" y1="100" x2="329" y2="100" stroke="#0f172a" stroke-width="1.4"/><polygon points="295,100 303,96.5 303,103.5" fill="#0f172a"/><line x1="264.9" y1="109.9" x2="307.3" y2="152.3" stroke="#0f172a" stroke-width="1.4"/><polygon points="283.3,128.3 291.4,131.5 286.5,136.4" fill="#0f172a"/><line x1="255" y1="114" x2="255" y2="174" stroke="#0f172a" stroke-width="1.4"/><polygon points="255,140 258.5,148 251.5,148" fill="#0f172a"/><line x1="245.1" y1="109.9" x2="202.7" y2="152.3" stroke="#0f172a" stroke-width="1.4"/><polygon points="226.7,128.3 223.5,136.4 218.6,131.5" fill="#0f172a"/><line x1="241" y1="100" x2="181" y2="100" stroke="#0f172a" stroke-width="1.4"/><polygon points="215,100 207,103.5 207,96.5" fill="#0f172a"/><line x1="245.1" y1="90.1" x2="202.7" y2="47.7" stroke="#0f172a" stroke-width="1.4"/><polygon points="226.7,71.7 218.6,68.5 223.5,63.6" fill="#0f172a"/><line x1="255" y1="86" x2="255" y2="26" stroke="#0f172a" stroke-width="1.4"/><polygon points="255,60 251.5,52 258.5,52" fill="#0f172a"/><line x1="264.9" y1="90.1" x2="307.3" y2="47.7" stroke="#0f172a" stroke-width="1.4"/><polygon points="283.3,71.7 286.5,63.6 291.4,68.5" fill="#0f172a"/><circle cx="255" cy="100" r="11" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="255" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="245" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><circle cx="317" cy="100" r="3" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><line x1="317" y1="84" x2="291" y2="84" stroke="#0f6e56" stroke-width="2.8"/><polygon points="283,84 292,80 292,88" fill="#0f6e56"/><text x="300" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="323" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="85" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q > 0 : champ centrifuge</text><text x="255" y="190" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Q < 0 : champ centripète</text></svg>
:::

Sur la figure, les lignes de champ sont des droites issues du point A où se trouve la charge ; E⃗(M) est tangent à la droite (AM), et l'orientation des lignes dit si le champ est centrifuge ou centripète.

::: exemple Champ de Q = +4,0 nC à 20 cm de A

Valeurs d'illustration : Q = +4,0 nC placée en A ; M est à AM = 0,20 m.

1. La valeur ne dépend que de |Q| et de la distance : E = K·|Q| / AM² = 9·10⁹ × 4,0·10⁻⁹ / (0,20)² = 36 / 0,040 = 9,0·10² N·C⁻¹.
2. Q > 0 : le champ est centrifuge, donc E⃗(M) est porté par (AM) et dirigé de A vers M (sens de u⃗).
3. Si Q valait −4,0 nC, la valeur serait la même (9,0·10² N·C⁻¹), car elle utilise |Q|, mais E⃗ serait centripète : dirigé de M vers A.
4. À 10 cm au lieu de 20 cm, le champ est quatre fois plus grand : 36 / 0,010 = 3,6·10³ N·C⁻¹, car il varie en 1/AM².

:::

> ⚠️ Piège classique : écrire ‖E⃗‖ = −9,0·10² N·C⁻¹ pour une charge négative. Une valeur est toujours positive : le signe de Q ne change pas la valeur, il change seulement le sens de E⃗ par rapport à u⃗.

::: propriete
**Ce qu'il faut savoir** — E⃗(M) = K·(Q / AM²)·u⃗ : le champ ne dépend que de Q et de la position de M, et pas de la charge témoin. Le point M est distinct de A : la formule n'a pas de sens en A. Les lignes de champ sont des droites issues de A, orientées vers l'extérieur si Q > 0 et vers l'intérieur si Q < 0.
:::

::: verifie À toi : valeur et sens du champ
Une charge Q = −5,0 nC est placée en A. Quels sont la valeur et le sens du champ en M, à 30 cm de A ?

---

E = K·|Q| / AM² = 9·10⁹ × 5,0·10⁻⁹ / (0,30)² = 45 / 0,090 = 5,0·10² N·C⁻¹. Q < 0 : le champ est centripète, donc E⃗ est dirigé de M vers A.
:::

::: retenir
E⃗(M) = K·(Q / AM²)·u⃗ : valeur K·|Q| / AM², centrifuge si Q > 0, centripète si Q < 0, lignes droites issues de la charge.
:::

## ➕ La superposition de deux champs

Deux charges q₁ = −3 µC en A et q₂ = +1 µC en C sont placées aux sommets d'un triangle ABC rectangle en C, avec AB = 10 cm et BC = 5 cm. Chacune crée un champ au point B.
Quel champ règne réellement en B ?

::: propriete
**Superposition** — En un point P autre que A et C, le champ E⃗₁ créé par q₁ et le champ E⃗₂ créé par q₂ existent en même temps. Une charge témoin q y subit F⃗₁ + F⃗₂ = q·(E⃗₁ + E⃗₂), donc le champ résultant est :

$$ E⃗ = E⃗₁ + E⃗₂ $$
:::

::: figure Au point B, E₁ (porté par BA) et E₂ (porté par CB) s'additionnent en E, diagonale du parallélogramme en pointillés ; la charge négative est en A et la charge positive en C
<svg viewBox="0 0 340 215"><title>Triangle ABC rectangle en C : les champs E₁ et E₂ en B et leur somme E, diagonale du parallélogramme</title><line x1="70" y1="130" x2="190" y2="130" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="70" y1="130" x2="70" y2="14" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><text x="196" y="134" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">x</text><text x="58" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">y</text><path d="M70 130 L156.6 180 L70 180 Z" fill="#0f6e56" opacity="0.08"/><path d="M70 130 L156.6 180 L70 180 Z" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><path d="M70 170 L80 170 L80 180" fill="none" stroke="#0f172a" stroke-width="1.4"/><line x1="128.5" y1="163.8" x2="128.5" y2="73.8" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="70" y1="40" x2="128.5" y2="73.8" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="70" y1="130" x2="70" y2="48" stroke="#c2410c" stroke-width="2.8"/><polygon points="70,40 74,49 66,49" fill="#c2410c"/><line x1="70" y1="130" x2="121.5" y2="159.8" stroke="#c2410c" stroke-width="2.8"/><polygon points="128.5,163.8 118.7,162.7 122.7,155.8" fill="#c2410c"/><line x1="70" y1="130" x2="122.7" y2="79.3" stroke="#0f6e56" stroke-width="3.2"/><polygon points="128.5,73.8 124.7,82.9 119.2,77.1" fill="#0f6e56"/><circle cx="156.6" cy="180" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="156.6" y="184.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><circle cx="70" cy="180" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="184.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="70" cy="130" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="176.6" y="185" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="50" y="185" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><text x="60" y="146" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="62" y="44" text-anchor="end" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₂</text><text x="136.5" y="157.8" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₁</text><text x="136.5" y="69.8" text-anchor="start" font-size="14" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

Sur la figure, E⃗₁ est porté par (BA) et E⃗₂ par (CB) ; leur somme E⃗ est la diagonale du parallélogramme tracé en pointillés, et les trois flèches sont à la même échelle.

::: exemple Le champ résultant en B (K = 9·10⁹ N·m²·C⁻²)

1. Valeurs : E₁ = K·|q₁| / AB² = 9·10⁹ × 3·10⁻⁶ / (0,10)² = 2,7·10⁶ V·m⁻¹ et E₂ = K·|q₂| / BC² = 9·10⁹ × 1·10⁻⁶ / (0,050)² = 3,6·10⁶ V·m⁻¹, car chaque champ utilise sa propre distance à B.
2. Sens : q₁ < 0 donc E⃗₁ est centripète, dirigé de B vers A ; q₂ > 0 donc E⃗₂ est centrifuge, dirigé de C vers B puis au-delà.
3. Les deux vecteurs ne sont pas colinéaires : on projette sur les axes (Bx) et (By), (By) porté par CB. Dans le triangle ABC, sin Â = BC / AB = 0,5, donc l'angle en A vaut 30° et E⃗₁ fait 30° avec (Bx).
4. Eₓ = E₁·cos 30° = 2,7·10⁶ × 0,866 = 2,34·10⁶ V·m⁻¹ ; E_y = −E₁·sin 30° + E₂ = −1,35·10⁶ + 3,6·10⁶ = 2,25·10⁶ V·m⁻¹.
5. E = √(Eₓ² + E_y²) = 3,24·10⁶ V·m⁻¹ ; tan β = E_y / Eₓ = 0,96 donne β ≈ 44° avec (Bx), vers le haut. Vérification : E est compris entre |E₂ − E₁| = 0,9·10⁶ et E₁ + E₂ = 6,3·10⁶ V·m⁻¹.

:::

> ⚠️ Piège classique : « E = E₁ + E₂ = 2,7·10⁶ + 3,6·10⁶ = 6,3·10⁶ V·m⁻¹ ». La somme est **vectorielle** : les valeurs ne s'ajoutent que si les deux vecteurs ont même direction et même sens. Ici E = 3,24·10⁶ V·m⁻¹, bien plus petit que 6,3·10⁶.

::: propriete
**Cas colinéaires et cas limite** — Si E⃗₁ et E⃗₂ ont même direction et même sens, E = E₁ + E₂ ; s'ils ont des sens contraires, E = |E₁ − E₂|. Au milieu de deux charges **égales et de même signe**, les deux champs sont opposés et de même valeur : E⃗ = 0⃗. Au milieu de deux charges égales et de signes contraires, ils ont le même sens et E = 2E₁.
:::

::: verifie À toi : champ au milieu de deux charges
Deux charges +6,0 nC et −6,0 nC sont placées en A et en B, distants de 40 cm. Quelle est la valeur du champ au milieu O de [AB], et quel est son sens ?

---

Chaque charge est à 0,20 m de O : E₁ = E₂ = 9·10⁹ × 6,0·10⁻⁹ / (0,20)² = 54 / 0,040 = 1,35·10³ N·C⁻¹. En O, E⃗₁ s'éloigne de A (charge positive) et E⃗₂ va vers B (charge négative) : les deux vont de A vers B. Ils s'ajoutent : E = 2,7·10³ N·C⁻¹, dirigé de A vers B.
:::

::: retenir
E⃗ = E⃗₁ + E⃗₂ : somme de vecteurs, calculée par projections si les champs ne sont pas colinéaires ; les valeurs ne s'ajoutent pas en général.
:::

## 🔬 Les spectres de deux charges et le champ uniforme

Une machine électrostatique relie deux pointes plongées dans l'huile, saupoudrée de grains : selon que les pointes sont reliées à deux bornes différentes ou à la même borne, les grains dessinent deux formes. Entre deux plaques parallèles reliées au générateur, ils se rangent en droites parallèles.
Comment reconnaître, d'après la forme d'un spectre, le champ de deux charges ou un champ uniforme ?

::: definition
**Champ uniforme** — Dans une région de l'espace règne un champ électrique **uniforme** si, en tout point de cette région, le vecteur champ électrique E⃗ est constant : même direction, même sens et même valeur.
:::

::: figure Deux spectres de deux charges : des lignes allant de la charge positive à la charge négative (à gauche), des lignes qui partent de deux charges positives en s'écartant (à droite)
<svg viewBox="0 0 340 214"><title>Spectres de deux charges ponctuelles : des lignes qui vont de la charge positive à la charge négative, ou des lignes qui s'écartent entre deux charges positives</title><path d="M54.7 102.6 L56.6 103.1 L58.5 103.6 L60.5 104.1 L62.4 104.5 L64.4 105 L66.3 105.4 L68.3 105.8 L70.3 106.2 L72.2 106.5 L74.2 106.8 L76.2 107 L78.2 107.2 L80.2 107.4 L82.2 107.5 L84.2 107.6 L86.2 107.5 L88.2 107.5 L90.2 107.4 L92.2 107.2 L94.1 107 L96.1 106.7 L98.1 106.4 L100.1 106.1 L102 105.7 L104 105.3 L106 104.9 L107.9 104.5 L109.8 104 L111.8 103.5 L113.7 103 L115.7 102.5 L125 100 L125 100" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="90.2,107.4 82.4,111.3 82,104.3" fill="#0f172a"/><path d="M52.1 107.1 L53.5 108.5 L55 109.8 L56.4 111.2 L57.9 112.5 L59.5 113.8 L61 115 L62.6 116.3 L64.2 117.4 L65.9 118.5 L67.6 119.6 L69.4 120.5 L71.2 121.4 L73 122.2 L74.9 122.9 L76.8 123.5 L78.7 124 L80.7 124.3 L82.7 124.6 L84.7 124.7 L86.7 124.6 L88.7 124.4 L90.6 124.1 L92.6 123.7 L94.5 123.1 L96.4 122.5 L98.2 121.7 L100 120.9 L101.8 119.9 L103.5 118.9 L105.2 117.8 L106.8 116.7 L108.4 115.5 L110 114.2 L111.6 112.9 L113.1 111.6 L114.5 110.3 L116 108.9 L117.5 107.5 L125 100 L125 100" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="90.6,124.1 83.3,128.8 82.2,121.9" fill="#0f172a"/><path d="M47.6 109.7 L48.1 111.6 L48.7 113.5 L49.3 115.4 L50 117.3 L50.7 119.2 L51.4 121 L52.1 122.9 L52.9 124.7 L53.8 126.5 L54.7 128.3 L55.6 130.1 L56.7 131.8 L57.7 133.5 L58.9 135.1 L60.1 136.7 L61.4 138.2 L62.7 139.7 L64.2 141.1 L65.7 142.4 L67.2 143.7 L68.9 144.8 L70.6 145.9 L72.3 146.8 L74.1 147.7 L76 148.4 L77.9 149 L79.9 149.4 L81.9 149.7 L83.8 149.9 L85.8 149.9 L87.8 149.7 L89.8 149.5 L91.8 149 L93.7 148.5 L95.6 147.8 L97.4 147 L99.2 146 L100.9 145 L102.5 143.9 L104.1 142.6 L105.6 141.3 L107 139.9 L108.4 138.5 L109.7 136.9 L110.9 135.4 L112.1 133.7 L113.2 132.1 L114.2 130.3 L115.2 128.6 L116.1 126.8 L116.9 125 L117.8 123.2 L118.5 121.3 L119.2 119.5 L119.9 117.6 L120.6 115.7 L121.2 113.8 L121.8 111.9 L122.3 110 L125 100 L125 100" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="91.8,149 84.7,154.1 83.2,147.3" fill="#0f172a"/><path d="M42.4 109.7 L41.9 111.6 L41.5 113.5 L41 115.5 L40.6 117.4 L40.2 119.4 L39.8 121.4 L39.5 123.3 L39.2 125.3 L38.9 127.3 L38.6 129.3 L38.4 131.3 L38.2 133.3 L38.1 135.3 L38 137.3 L37.9 139.3 L37.9 141.3 L37.9 143.3 L38 145.3 L38.1 147.2 L38.3 149.2 L38.5 151.2 L38.8 153.2 L39.1 155.2 L39.4 157.2 L39.8 159.1 L40.3 161.1 L40.8 163 L41.4 164.9 L42 166.8 L42.7 168.7 L43.5 170.5 L44.3 172.4 L45.1 174.2 L46 176 L47 177.7 L48.1 179.4 L49.2 181.1 L50.3 182.7 L51.5 184.3 L52.8 185.8 L54.2 187.3 L55.6 188.7 L57 190.1 L58.5 191.4 L58.5 191.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="38.8,153.2 34.2,145.7 41.2,144.8" fill="#0f172a"/><path d="M37.9 107.1 L36.5 108.5 L35.1 109.9 L33.8 111.4 L32.4 112.8 L31 114.3 L29.7 115.8 L28.3 117.3 L27 118.8 L25.7 120.3 L24.4 121.8 L23.1 123.3 L21.8 124.8 L20.5 126.4 L19.3 127.9 L18 129.5 L16.8 131.1 L15.6 132.7 L14.4 134.3 L13.2 135.9 L12.1 137.5 L10.9 139.2 L9.8 140.8 L8.7 142.5 L7.6 144.2 L6.5 145.8 L6.5 145.8" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="20.5,126.4 22.9,118 28.3,122.4" fill="#0f172a"/><path d="M35.3 102.6 L33.4 103.1 L31.5 103.6 L29.6 104.2 L27.6 104.7 L25.7 105.2 L23.8 105.8 L21.9 106.3 L19.9 106.9 L18 107.5 L16.1 108 L14.2 108.6 L12.3 109.2 L10.3 109.7 L8.4 110.3 L6.5 110.9 L6.5 110.9" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="19.9,106.9 26.7,101.3 28.6,108" fill="#0f172a"/><path d="M35.3 97.4 L33.4 96.9 L31.5 96.4 L29.6 95.8 L27.6 95.3 L25.7 94.8 L23.8 94.2 L21.9 93.7 L19.9 93.1 L18 92.5 L16.1 92 L14.2 91.4 L12.3 90.8 L10.3 90.3 L8.4 89.7 L6.5 89.1 L6.5 89.1" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="19.9,93.1 28.6,92 26.7,98.7" fill="#0f172a"/><path d="M37.9 92.9 L36.5 91.5 L35.1 90.1 L33.8 88.6 L32.4 87.2 L31 85.7 L29.7 84.2 L28.3 82.7 L27 81.2 L25.7 79.7 L24.4 78.2 L23.1 76.7 L21.8 75.2 L20.5 73.6 L19.3 72.1 L18 70.5 L16.8 68.9 L15.6 67.3 L14.4 65.7 L13.2 64.1 L12.1 62.5 L10.9 60.8 L9.8 59.2 L8.7 57.5 L7.6 55.8 L6.5 54.2 L6.5 54.2" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="20.5,73.6 28.3,77.6 22.9,82" fill="#0f172a"/><path d="M42.4 90.3 L41.9 88.4 L41.5 86.5 L41 84.5 L40.6 82.6 L40.2 80.6 L39.8 78.6 L39.5 76.7 L39.2 74.7 L38.9 72.7 L38.6 70.7 L38.4 68.7 L38.2 66.7 L38.1 64.7 L38 62.7 L37.9 60.7 L37.9 58.7 L37.9 56.7 L38 54.7 L38.1 52.8 L38.3 50.8 L38.5 48.8 L38.8 46.8 L39.1 44.8 L39.4 42.8 L39.8 40.9 L40.3 38.9 L40.8 37 L41.4 35.1 L42 33.2 L42.7 31.3 L43.5 29.5 L44.3 27.6 L45.1 25.8 L46 24 L47 22.3 L48.1 20.6 L49.2 18.9 L50.3 17.3 L51.5 15.7 L52.8 14.2 L54.2 12.7 L55.6 11.3 L57 9.9 L58.5 8.6 L58.5 8.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="38.8,46.8 41.2,55.2 34.2,54.3" fill="#0f172a"/><path d="M47.6 90.3 L48.1 88.4 L48.7 86.5 L49.3 84.6 L50 82.7 L50.7 80.8 L51.4 79 L52.1 77.1 L52.9 75.3 L53.8 73.5 L54.7 71.7 L55.6 69.9 L56.7 68.2 L57.7 66.5 L58.9 64.9 L60.1 63.3 L61.4 61.8 L62.7 60.3 L64.2 58.9 L65.7 57.6 L67.2 56.3 L68.9 55.2 L70.6 54.1 L72.3 53.2 L74.1 52.3 L76 51.6 L77.9 51 L79.9 50.6 L81.9 50.3 L83.8 50.1 L85.8 50.1 L87.8 50.3 L89.8 50.5 L91.8 51 L93.7 51.5 L95.6 52.2 L97.4 53 L99.2 54 L100.9 55 L102.5 56.1 L104.1 57.4 L105.6 58.7 L107 60.1 L108.4 61.5 L109.7 63.1 L110.9 64.6 L112.1 66.3 L113.2 67.9 L114.2 69.7 L115.2 71.4 L116.1 73.2 L116.9 75 L117.8 76.8 L118.5 78.7 L119.2 80.5 L119.9 82.4 L120.6 84.3 L121.2 86.2 L121.8 88.1 L122.3 90 L125 100 L125 100" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="91.8,51 83.2,52.7 84.7,45.9" fill="#0f172a"/><path d="M52.1 92.9 L53.5 91.5 L55 90.2 L56.4 88.8 L57.9 87.5 L59.5 86.2 L61 85 L62.6 83.7 L64.2 82.6 L65.9 81.5 L67.6 80.4 L69.4 79.5 L71.2 78.6 L73 77.8 L74.9 77.1 L76.8 76.5 L78.7 76 L80.7 75.7 L82.7 75.4 L84.7 75.3 L86.7 75.4 L88.7 75.6 L90.6 75.9 L92.6 76.3 L94.5 76.9 L96.4 77.5 L98.2 78.3 L100 79.1 L101.8 80.1 L103.5 81.1 L105.2 82.2 L106.8 83.3 L108.4 84.5 L110 85.8 L111.6 87.1 L113.1 88.4 L114.5 89.7 L116 91.1 L117.5 92.5 L125 100 L125 100" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="90.6,75.9 82.2,78.1 83.3,71.2" fill="#0f172a"/><path d="M54.7 97.4 L56.6 96.9 L58.5 96.4 L60.5 95.9 L62.4 95.5 L64.4 95 L66.3 94.6 L68.3 94.2 L70.3 93.8 L72.2 93.5 L74.2 93.2 L76.2 93 L78.2 92.8 L80.2 92.6 L82.2 92.5 L84.2 92.4 L86.2 92.5 L88.2 92.5 L90.2 92.6 L92.2 92.8 L94.1 93 L96.1 93.3 L98.1 93.6 L100.1 93.9 L102 94.3 L104 94.7 L106 95.1 L107.9 95.5 L109.8 96 L111.8 96.5 L113.7 97 L115.7 97.5 L125 100 L125 100" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="90.2,92.6 82,95.7 82.4,88.7" fill="#0f172a"/><circle cx="45" cy="100" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="45" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="125" cy="100" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="125" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="85" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">charges de signes contraires</text><path d="M224.2 103.8 L226.1 104.6 L227.9 105.4 L229.7 106.2 L231.5 107.1 L233.3 108 L235.1 108.9 L236.9 109.9 L238.6 110.9 L240.2 112.1 L241.8 113.3 L243.2 114.7 L244.6 116.1 L245.8 117.8 L246.8 119.5 L247.6 121.3 L248.3 123.2 L248.9 125.1 L249.3 127 L249.7 129 L250 131 L250.3 133 L250.5 134.9 L250.6 136.9 L250.7 138.9 L250.8 140.9 L250.9 142.9 L251 144.9 L251 146.9 L251.1 148.9 L251.1 150.9 L251.1 152.9 L251.1 154.9 L251.1 156.9 L251.1 158.9 L251.1 160.9 L251.1 162.9 L251.1 164.9 L251.1 166.9 L251 168.9 L251 170.9 L251 172.9 L250.9 174.9 L250.9 176.9 L250.8 178.9 L250.8 180.9 L250.8 182.9 L250.7 184.9 L250.7 186.9 L250.6 188.9 L250.6 190.9 L250.6 190.9" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="250.9,142.9 247.1,135.1 254.1,134.8" fill="#0f172a"/><path d="M218.8 109.2 L219.6 111.1 L220.3 113 L220.9 114.9 L221.6 116.8 L222.2 118.7 L222.7 120.6 L223.3 122.5 L223.7 124.5 L224.1 126.4 L224.5 128.4 L224.8 130.4 L225.1 132.3 L225.3 134.3 L225.4 136.3 L225.6 138.3 L225.6 140.3 L225.6 142.3 L225.6 144.3 L225.5 146.3 L225.4 148.3 L225.3 150.3 L225.1 152.3 L225 154.3 L224.7 156.3 L224.5 158.3 L224.2 160.2 L223.9 162.2 L223.6 164.2 L223.3 166.2 L223 168.1 L222.6 170.1 L222.3 172.1 L221.9 174 L221.5 176 L221.1 178 L220.7 179.9 L220.3 181.9 L219.8 183.8 L219.4 185.8 L218.9 187.7 L218.5 189.7 L218 191.6 L218 191.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="225.1,152.3 222.3,144 229.3,144.6" fill="#0f172a"/><path d="M211.2 109.2 L210.4 111.1 L209.6 112.9 L208.7 114.7 L207.9 116.5 L207 118.3 L206.2 120.1 L205.3 121.9 L204.4 123.7 L203.4 125.5 L202.5 127.2 L201.5 129 L200.5 130.7 L199.5 132.5 L198.5 134.2 L197.5 135.9 L196.4 137.6 L195.4 139.3 L194.3 141 L193.2 142.7 L192.1 144.3 L191 146 L189.9 147.7 L188.8 149.3 L187.6 151 L186.5 152.6 L185.3 154.2 L184.1 155.8 L183 157.5 L181.8 159.1 L180.6 160.7 L179.4 162.3 L178.2 163.9 L177 165.5 L177 165.5" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="195.4,139.3 196.7,130.7 202.6,134.4" fill="#0f172a"/><path d="M205.8 103.8 L203.9 104.6 L202.1 105.3 L200.2 106.1 L198.3 106.8 L196.5 107.6 L194.6 108.3 L192.8 109 L190.9 109.7 L189 110.4 L187.2 111.2 L185.3 111.9 L183.4 112.6 L181.5 113.3 L179.7 113.9 L177.8 114.6 L177.8 114.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="190.9,109.7 197.1,103.6 199.6,110.1" fill="#0f172a"/><path d="M205.8 96.2 L203.9 95.4 L202.1 94.7 L200.2 93.9 L198.3 93.2 L196.5 92.4 L194.6 91.7 L192.8 91 L190.9 90.3 L189 89.6 L187.2 88.8 L185.3 88.1 L183.4 87.4 L181.5 86.7 L179.7 86.1 L177.8 85.4 L177.8 85.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="190.9,90.3 199.6,89.9 197.1,96.4" fill="#0f172a"/><path d="M211.2 90.8 L210.4 88.9 L209.6 87.1 L208.7 85.3 L207.9 83.5 L207 81.7 L206.2 79.9 L205.3 78.1 L204.4 76.3 L203.4 74.5 L202.5 72.8 L201.5 71 L200.5 69.3 L199.5 67.5 L198.5 65.8 L197.5 64.1 L196.4 62.4 L195.4 60.7 L194.3 59 L193.2 57.3 L192.1 55.7 L191 54 L189.9 52.3 L188.8 50.7 L187.6 49 L186.5 47.4 L185.3 45.8 L184.1 44.2 L183 42.5 L181.8 40.9 L180.6 39.3 L179.4 37.7 L178.2 36.1 L177 34.5 L177 34.5" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="195.4,60.7 202.6,65.6 196.7,69.3" fill="#0f172a"/><path d="M218.8 90.8 L219.6 88.9 L220.3 87 L220.9 85.1 L221.6 83.2 L222.2 81.3 L222.7 79.4 L223.3 77.5 L223.7 75.5 L224.1 73.6 L224.5 71.6 L224.8 69.6 L225.1 67.7 L225.3 65.7 L225.4 63.7 L225.6 61.7 L225.6 59.7 L225.6 57.7 L225.6 55.7 L225.5 53.7 L225.4 51.7 L225.3 49.7 L225.1 47.7 L225 45.7 L224.7 43.7 L224.5 41.7 L224.2 39.8 L223.9 37.8 L223.6 35.8 L223.3 33.8 L223 31.9 L222.6 29.9 L222.3 27.9 L221.9 26 L221.5 24 L221.1 22 L220.7 20.1 L220.3 18.1 L219.8 16.2 L219.4 14.2 L218.9 12.3 L218.5 10.3 L218 8.4 L218 8.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="225.1,47.7 229.3,55.4 222.3,56" fill="#0f172a"/><path d="M224.2 96.2 L226.1 95.4 L227.9 94.6 L229.7 93.8 L231.5 92.9 L233.3 92 L235.1 91.1 L236.9 90.1 L238.6 89.1 L240.2 87.9 L241.8 86.7 L243.2 85.3 L244.6 83.9 L245.8 82.2 L246.8 80.5 L247.6 78.7 L248.3 76.8 L248.9 74.9 L249.3 73 L249.7 71 L250 69 L250.3 67 L250.5 65.1 L250.6 63.1 L250.7 61.1 L250.8 59.1 L250.9 57.1 L251 55.1 L251 53.1 L251.1 51.1 L251.1 49.1 L251.1 47.1 L251.1 45.1 L251.1 43.1 L251.1 41.1 L251.1 39.1 L251.1 37.1 L251.1 35.1 L251.1 33.1 L251 31.1 L251 29.1 L251 27.1 L250.9 25.1 L250.9 23.1 L250.8 21.1 L250.8 19.1 L250.8 17.1 L250.7 15.1 L250.7 13.1 L250.6 11.1 L250.6 9.1 L250.6 9.1" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="250.9,57.1 254.1,65.2 247.1,64.9" fill="#0f172a"/><path d="M304.2 103.8 L306.1 104.6 L307.9 105.3 L309.8 106.1 L311.7 106.8 L313.5 107.6 L315.4 108.3 L317.2 109 L319.1 109.7 L321 110.4 L322.8 111.2 L324.7 111.9 L326.6 112.6 L328.5 113.3 L330.3 113.9 L332.2 114.6 L332.2 114.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="319.1,109.7 310.4,110.1 312.9,103.6" fill="#0f172a"/><path d="M298.8 109.2 L299.6 111.1 L300.4 112.9 L301.3 114.7 L302.1 116.5 L303 118.3 L303.8 120.1 L304.7 121.9 L305.6 123.7 L306.6 125.5 L307.5 127.2 L308.5 129 L309.5 130.7 L310.5 132.5 L311.5 134.2 L312.5 135.9 L313.6 137.6 L314.6 139.3 L315.7 141 L316.8 142.7 L317.9 144.3 L319 146 L320.1 147.7 L321.2 149.3 L322.4 151 L323.5 152.6 L324.7 154.2 L325.9 155.8 L327 157.5 L328.2 159.1 L329.4 160.7 L330.6 162.3 L331.8 163.9 L333 165.5 L333 165.5" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="314.6,139.3 307.4,134.4 313.3,130.7" fill="#0f172a"/><path d="M291.2 109.2 L290.4 111.1 L289.7 113 L289.1 114.9 L288.4 116.8 L287.8 118.7 L287.3 120.6 L286.7 122.5 L286.3 124.5 L285.9 126.4 L285.5 128.4 L285.2 130.4 L284.9 132.3 L284.7 134.3 L284.6 136.3 L284.4 138.3 L284.4 140.3 L284.4 142.3 L284.4 144.3 L284.5 146.3 L284.6 148.3 L284.7 150.3 L284.9 152.3 L285 154.3 L285.3 156.3 L285.5 158.3 L285.8 160.2 L286.1 162.2 L286.4 164.2 L286.7 166.2 L287 168.1 L287.4 170.1 L287.7 172.1 L288.1 174 L288.5 176 L288.9 178 L289.3 179.9 L289.7 181.9 L290.2 183.8 L290.6 185.8 L291.1 187.7 L291.5 189.7 L292 191.6 L292 191.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="284.9,152.3 280.7,144.6 287.7,144" fill="#0f172a"/><path d="M285.8 103.8 L283.9 104.6 L282.1 105.4 L280.3 106.2 L278.5 107.1 L276.7 108 L274.9 108.9 L273.1 109.9 L271.4 110.9 L269.8 112.1 L268.2 113.3 L266.8 114.7 L265.4 116.1 L264.2 117.8 L263.2 119.5 L262.4 121.3 L261.7 123.2 L261.1 125.1 L260.7 127 L260.3 129 L260 131 L259.7 133 L259.5 134.9 L259.4 136.9 L259.3 138.9 L259.2 140.9 L259.1 142.9 L259 144.9 L259 146.9 L258.9 148.9 L258.9 150.9 L258.9 152.9 L258.9 154.9 L258.9 156.9 L258.9 158.9 L258.9 160.9 L258.9 162.9 L258.9 164.9 L258.9 166.9 L259 168.9 L259 170.9 L259 172.9 L259.1 174.9 L259.1 176.9 L259.2 178.9 L259.2 180.9 L259.2 182.9 L259.3 184.9 L259.3 186.9 L259.4 188.9 L259.4 190.9 L259.4 190.9" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="259.1,142.9 255.9,134.8 262.9,135.1" fill="#0f172a"/><path d="M285.8 96.2 L283.9 95.4 L282.1 94.6 L280.3 93.8 L278.5 92.9 L276.7 92 L274.9 91.1 L273.1 90.1 L271.4 89.1 L269.8 87.9 L268.2 86.7 L266.8 85.3 L265.4 83.9 L264.2 82.2 L263.2 80.5 L262.4 78.7 L261.7 76.8 L261.1 74.9 L260.7 73 L260.3 71 L260 69 L259.7 67 L259.5 65.1 L259.4 63.1 L259.3 61.1 L259.2 59.1 L259.1 57.1 L259 55.1 L259 53.1 L258.9 51.1 L258.9 49.1 L258.9 47.1 L258.9 45.1 L258.9 43.1 L258.9 41.1 L258.9 39.1 L258.9 37.1 L258.9 35.1 L258.9 33.1 L259 31.1 L259 29.1 L259 27.1 L259.1 25.1 L259.1 23.1 L259.2 21.1 L259.2 19.1 L259.2 17.1 L259.3 15.1 L259.3 13.1 L259.4 11.1 L259.4 9.1 L259.4 9.1" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="259.1,57.1 262.9,64.9 255.9,65.2" fill="#0f172a"/><path d="M291.2 90.8 L290.4 88.9 L289.7 87 L289.1 85.1 L288.4 83.2 L287.8 81.3 L287.3 79.4 L286.7 77.5 L286.3 75.5 L285.9 73.6 L285.5 71.6 L285.2 69.6 L284.9 67.7 L284.7 65.7 L284.6 63.7 L284.4 61.7 L284.4 59.7 L284.4 57.7 L284.4 55.7 L284.5 53.7 L284.6 51.7 L284.7 49.7 L284.9 47.7 L285 45.7 L285.3 43.7 L285.5 41.7 L285.8 39.8 L286.1 37.8 L286.4 35.8 L286.7 33.8 L287 31.9 L287.4 29.9 L287.7 27.9 L288.1 26 L288.5 24 L288.9 22 L289.3 20.1 L289.7 18.1 L290.2 16.2 L290.6 14.2 L291.1 12.3 L291.5 10.3 L292 8.4 L292 8.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="284.9,47.7 287.7,56 280.7,55.4" fill="#0f172a"/><path d="M298.8 90.8 L299.6 88.9 L300.4 87.1 L301.3 85.3 L302.1 83.5 L303 81.7 L303.8 79.9 L304.7 78.1 L305.6 76.3 L306.6 74.5 L307.5 72.8 L308.5 71 L309.5 69.3 L310.5 67.5 L311.5 65.8 L312.5 64.1 L313.6 62.4 L314.6 60.7 L315.7 59 L316.8 57.3 L317.9 55.7 L319 54 L320.1 52.3 L321.2 50.7 L322.4 49 L323.5 47.4 L324.7 45.8 L325.9 44.2 L327 42.5 L328.2 40.9 L329.4 39.3 L330.6 37.7 L331.8 36.1 L333 34.5 L333 34.5" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="314.6,60.7 313.3,69.3 307.4,65.6" fill="#0f172a"/><path d="M304.2 96.2 L306.1 95.4 L307.9 94.7 L309.8 93.9 L311.7 93.2 L313.5 92.4 L315.4 91.7 L317.2 91 L319.1 90.3 L321 89.6 L322.8 88.8 L324.7 88.1 L326.6 87.4 L328.5 86.7 L330.3 86.1 L332.2 85.4 L332.2 85.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="319.1,90.3 312.9,96.4 310.4,89.9" fill="#0f172a"/><circle cx="215" cy="100" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="215" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="295" cy="100" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="295" y="104.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="255" y="204" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">charges de même signe</text></svg>
:::

Sur la figure de gauche, les lignes vont de la charge positive à la charge négative ; sur celle de droite, elles partent des deux charges positives et s'écartent l'une de l'autre.

::: figure Entre deux plaques, les lignes de champ sont des droites parallèles, perpendiculaires aux plaques, et le vecteur E est identique en P₁ et en P₂
<svg viewBox="0 0 340 190"><title>Champ uniforme entre deux plaques : lignes parallèles perpendiculaires aux plaques, même vecteur E en P₁ et en P₂</title><rect x="40" y="26" width="260" height="9" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/><rect x="40" y="165" width="260" height="9" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/><text x="24" y="36" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="24" y="175" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="70" y1="35" x2="70" y2="157" stroke="#0f172a" stroke-width="1.4"/><polygon points="70,165 66,156 74,156" fill="#0f172a"/><line x1="110" y1="35" x2="110" y2="157" stroke="#0f172a" stroke-width="1.4"/><polygon points="110,165 106,156 114,156" fill="#0f172a"/><line x1="150" y1="35" x2="150" y2="157" stroke="#0f172a" stroke-width="1.4"/><polygon points="150,165 146,156 154,156" fill="#0f172a"/><line x1="190" y1="35" x2="190" y2="157" stroke="#0f172a" stroke-width="1.4"/><polygon points="190,165 186,156 194,156" fill="#0f172a"/><line x1="230" y1="35" x2="230" y2="157" stroke="#0f172a" stroke-width="1.4"/><polygon points="230,165 226,156 234,156" fill="#0f172a"/><line x1="270" y1="35" x2="270" y2="157" stroke="#0f172a" stroke-width="1.4"/><polygon points="270,165 266,156 274,156" fill="#0f172a"/><line x1="90" y1="70" x2="90" y2="102" stroke="#0f6e56" stroke-width="3.2"/><polygon points="90,110 86,101 94,101" fill="#0f6e56"/><text x="104" y="94" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="90" cy="70" r="3" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><text x="78" y="68" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P₁</text><line x1="210" y1="90" x2="210" y2="122" stroke="#0f6e56" stroke-width="3.2"/><polygon points="210,130 206,121 214,121" fill="#0f6e56"/><text x="224" y="114" text-anchor="start" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><circle cx="210" cy="90" r="3" fill="#0f6e56" stroke="#0f6e56" stroke-width="1"/><text x="198" y="88" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P₂</text></svg>
:::

Sur la figure du champ uniforme, les lignes sont des droites parallèles perpendiculaires aux plaques, et le vecteur E⃗ est le même en P₁ et en P₂.

::: exemple Reconnaître trois champs d'après leur spectre

1. Des lignes **issues de la charge positive et arrivant sur la charge négative** : deux charges de signes contraires. Une ligne sort d'une charge positive, car le champ s'éloigne d'elle, et elle finit sur une charge négative, vers laquelle il va.
2. Des lignes **partant des deux charges et s'écartant l'une de l'autre** : deux charges de même signe. Ici elles sont positives, car les lignes en sortent ; si elles étaient négatives, les lignes arriveraient sur elles.
3. Des **droites parallèles**, perpendiculaires aux deux plaques conductrices : champ uniforme. Entre les plaques, E⃗ est le même en tous les points, orienté de la plaque reliée au pôle (+) vers celle reliée au pôle (−).
4. Des **droites issues d'un point** : champ d'une seule charge ponctuelle, comme à la notion précédente.

:::

> ⚠️ Piège classique : « le champ est uniforme dès que sa valeur est la même ». Non : autour d'une charge ponctuelle, E = K·|Q| / AM² est le même sur un cercle centré sur A, mais la direction change d'un point à l'autre. Un champ uniforme garde **aussi** sa direction et son sens.

> ⚠️ Autre piège : orienter les lignes d'un champ uniforme parallèlement aux plaques. Les grains de semoule se rangent perpendiculairement aux plaques : les lignes de champ leur sont perpendiculaires.

::: propriete
**Reconnaître un spectre** — Droites issues d'un point : une seule charge. Lignes allant d'une charge à l'autre : charges de signes contraires. Lignes qui s'écartent entre deux charges : charges de même signe. Droites parallèles : champ uniforme. Cas limite : entre deux charges égales de même signe, il existe un point (le milieu) où le champ est nul.
:::

::: verifie À toi : lire un spectre
Un spectre montre des lignes qui partent toutes de deux points A et B en s'écartant l'une de l'autre. Que peut-on dire des charges placées en A et B ?

---

Les lignes partent des deux points : le champ s'éloigne de chacun, donc les deux charges sont positives. Des lignes qui s'écartent entre deux charges indiquent des charges de même signe.
:::

::: retenir
Droites issues d'un point : une charge ; lignes de l'une à l'autre : charges de signes contraires ; lignes qui s'écartent : même signe ; droites parallèles : champ uniforme.
:::

## ⚖️ L'équilibre d'un pendule électrique

Une sphère (S) de masse m = 2,5 g, assimilable à un point, porte une charge q = −0,5 µC et pend à un fil inextensible de masse négligeable. Placée dans un champ électrique uniforme E⃗ horizontal, elle prend une position d'équilibre où le fil fait un angle α = 10° avec la verticale (valeurs de l'exercice résolu du manuel, avec g = 9,8 N·kg⁻¹).
Quel est le sens de E⃗, et quelle est sa valeur ?

::: propriete
**Condition d'équilibre** — La sphère (S), au repos dans le référentiel terrestre, est soumise à trois forces : son poids P⃗ = m·g⃗, la tension T⃗ du fil et la force électrique F⃗ = q·E⃗. Elle est en équilibre si :

$$ P⃗ + T⃗ + F⃗ = 0⃗ $$
:::

::: figure Pendule électrique à l'équilibre : le poids P, la tension T du fil et la force électrique F horizontale, avec le champ E de sens contraire à F
<svg viewBox="0 0 340 285"><title>Pendule électrique à l'équilibre dans un champ horizontal : poids P, tension T du fil, force électrique F, angle α avec la verticale</title><line x1="80" y1="14" x2="140" y2="14" stroke="#0f172a" stroke-width="2.4"/><line x1="110" y1="14" x2="110" y2="171.9" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="110" y1="14" x2="134.3" y2="151.9" stroke="#0f172a" stroke-width="1.6"/><path d="M110 54 A40 40 0 0 0 116.9 53.4" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="128" y="66" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="134.3" y1="151.9" x2="134.3" y2="251.7" stroke="#0f172a" stroke-width="2.6"/><polygon points="134.3,259.7 130.3,250.7 138.3,250.7" fill="#0f172a"/><line x1="134.3" y1="151.9" x2="145.3" y2="151.9" stroke="#c2410c" stroke-width="2.6"/><polygon points="153.3,151.9 144.3,155.9 144.3,147.9" fill="#c2410c"/><line x1="134.3" y1="151.9" x2="116.7" y2="52" stroke="#0f172a" stroke-width="2.6"/><polygon points="115.3,44.1 120.8,52.2 112.9,53.6" fill="#0f172a"/><circle cx="134.3" cy="151.9" r="6" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="148.3" y="255.7" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="159.3" y="145.9" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="107.3" y="98" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="122.3" y="167.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text><line x1="300" y1="110" x2="238" y2="110" stroke="#0f6e56" stroke-width="3.2"/><polygon points="230,110 239,106 239,114" fill="#0f6e56"/><text x="265" y="100" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><line x1="240" y1="260" x2="272" y2="260" stroke="#0f172a" stroke-width="1.6"/><polygon points="280,260 271,264 271,256" fill="#0f172a"/><line x1="240" y1="260" x2="240" y2="228" stroke="#0f172a" stroke-width="1.6"/><polygon points="240,220 244,229 236,229" fill="#0f172a"/><text x="284" y="264" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="240" y="212" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">j</text></svg>
:::

Sur la figure, P⃗ est vertical vers le bas, T⃗ est porté par le fil, F⃗ est horizontal vers la droite, et E⃗ (vers la gauche) est de sens contraire à F⃗ car q est négative ; les trois forces sont à la même échelle.

::: exemple Calculer E et la tension du fil

1. Forces sur (S) : P⃗ (poids), T⃗ (tension du fil) et F⃗ = q·E⃗ (force électrique). La sphère est déviée vers la droite : F⃗ est dirigé vers la droite.
2. q < 0 et F⃗ = q·E⃗ : E⃗ a le sens contraire de F⃗, donc E⃗ est dirigé vers la gauche.
3. On projette P⃗ + T⃗ + F⃗ = 0⃗ sur l'axe horizontal (S, i⃗), orienté vers la droite, et sur l'axe vertical (S, j⃗), orienté vers le haut : −T·sin α + F = 0 et −m·g + T·cos α = 0.
4. On divise les deux égalités : tan α = F / (m·g), donc F = m·g·tan α et E = F / |q| = m·g·tan α / |q| ; la seconde égalité donne T = m·g / cos α.
5. m·g = 2,5·10⁻³ × 9,8 = 2,45·10⁻² N ; E = 2,45·10⁻² × tan 10° / 0,5·10⁻⁶ = 8,64·10³ N·C⁻¹ ; T = 2,45·10⁻² / cos 10° = 2,49·10⁻² N. Vérification : √(P² + F²) = √((2,45·10⁻²)² + (4,32·10⁻³)²) = 2,49·10⁻² N, la même valeur que T.

:::

> ⚠️ Piège classique : écrire T = m·g, « la tension équilibre le poids ». Non : la tension équilibre le poids **et** la force électrique ; ici T = m·g / cos α = 2,49·10⁻² N, légèrement plus grande que m·g = 2,45·10⁻² N.

::: propriete
**Formules du pendule** — E = m·g·tan α / |q| et T = m·g / cos α. La sphère est déviée dans le sens de F⃗ : dans le sens de E⃗ si q > 0, dans le sens contraire si q < 0. Cas limite : α = 0 donne F = 0, donc pas de force électrique : le fil reste vertical.
:::

::: verifie À toi : un pendule jumeau
Une sphère de masse 1,0 g porte q = +0,20 µC. Dans un champ horizontal, le fil se stabilise à α = 45° (g = 9,8 N·kg⁻¹). Quelle est la valeur de E, et dans quel sens la sphère est-elle déviée par rapport à E⃗ ?

---

tan 45° = 1, donc F = m·g·tan α = 1,0·10⁻³ × 9,8 × 1 = 9,8·10⁻³ N et E = F / |q| = 9,8·10⁻³ / 0,20·10⁻⁶ = 4,9·10⁴ N·C⁻¹. Comme q > 0, F⃗ a le sens de E⃗ : la sphère est déviée dans le sens de E⃗.
:::

::: retenir
À l'équilibre, P⃗ + T⃗ + F⃗ = 0⃗ : tan α = F / (m·g), donc E = m·g·tan α / |q|, et T = m·g / cos α.
:::

> 🏆 Tu sais maintenant calculer une force de Coulomb, décrire et superposer des champs électriques, lire un spectre et résoudre l'équilibre d'un pendule électrique : la voie est ouverte vers les autres interactions de l'Univers.
