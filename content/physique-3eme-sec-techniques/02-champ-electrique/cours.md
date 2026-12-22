# 🧲 Le champ électrique — ce que sent une charge là où elle se trouve

> 💡 «La charge source prépare le terrain : toute charge qui arrive ensuite y ressent une force.»

Un pendule chargé dévie sans qu'aucun objet ne le touche. Huit notions te mènent de cette observation au calcul d'un angle d'équilibre : la mise en évidence du champ, le vecteur champ et la relation F⃗ = q·E⃗, le champ d'une charge ponctuelle, les spectres, la superposition, le champ uniforme, la tension entre deux plaques et le pendule électrique. Tu dois connaître la loi de Coulomb, le poids, la tension d'un fil et la somme de vecteurs.

## ⚡ Mettre en évidence un champ électrique

Une boule (B), chargée négativement, pend à un fil dans une région sans autre charge : le fil reste vertical. On approche l'extrémité (A) d'une baguette de verre frottée : le fil s'incline d'un angle α vers la baguette, alors que rien ne touche la boule.
Qu'est-ce qui a changé à l'endroit où se trouve la boule ?

::: definition
**Champ électrique** — Il règne un champ électrique dans une région de l'espace si un corps chargé qu'on y place subit une force électrique. Une charge électrique crée un champ autour d'elle ; quand cette charge source est fixe, le champ est dit **électrostatique**.
:::

::: figure La boule s'incline vers la baguette : à son poids et à la tension du fil s'ajoute une force électrique horizontale
<svg viewBox="0 0 340 215"><title>Pendule à boule négative dévié vers une baguette chargée positivement : poids, tension du fil et force électrique</title><line x1="60" y1="20" x2="120" y2="20" stroke="#0f172a" stroke-width="2.4"/><line x1="90" y1="20" x2="90" y2="170" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="90" y1="20" x2="144.9" y2="137.8" stroke="#0f172a" stroke-width="1.4"/><path d="M90 60 A40 40 0 0 0 106.9 56.3" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="100" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><rect x="232" y="131.8" width="96" height="12" rx="3" fill="#fed7aa" stroke="#0f172a" stroke-width="1.4"/><text x="280" y="141.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+ + +</text><text x="234" y="159.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="300" y="159.8" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">baguette</text><line x1="144.9" y1="137.8" x2="144.9" y2="190.8" stroke="#0f172a" stroke-width="2.6"/><polygon points="144.9,197.8 140.9,188.8 148.9,188.8" fill="#0f172a"/><line x1="144.9" y1="137.8" x2="165.9" y2="137.8" stroke="#c2410c" stroke-width="2.6"/><polygon points="172.9,137.8 163.9,141.8 163.9,133.8" fill="#c2410c"/><line x1="144.9" y1="137.8" x2="119.9" y2="84.2" stroke="#0f172a" stroke-width="2.6"/><polygon points="117,77.8 124.4,84.3 117.1,87.7" fill="#0f172a"/><circle cx="144.9" cy="137.8" r="7" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="144.9" y="142.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="130.9" y="153.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="154.9" y="197.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="168.9" y="127.8" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="111" y="87.8" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text></svg>
:::

Sur la figure, la force F⃗ est celle que subit la boule : elle révèle le champ créé à cet endroit par les charges de la baguette.

::: exemple Interpréter l'expérience du pendule

1. Sans la baguette, la boule est soumise à son poids P⃗ et à la tension T⃗ du fil : ces deux forces se compensent, le fil est vertical.
2. Avec la baguette, l'équilibre change : une troisième force agit, car P⃗ et T⃗ seuls imposeraient un fil vertical.
3. La boule (négative) est attirée par la baguette (positive) : cette force F⃗ est électrique, puisqu'elle vient des charges en présence.
4. On dit que la charge de la baguette a créé un champ électrique dans la région, et que la boule chargée y est soumise à une force.

:::

> ⚠️ Attention : le champ n'est pas la force. Le champ est créé par la charge source ; la force s'exerce sur le corps chargé que l'on place dans ce champ. Si on retire la boule, la baguette crée toujours son champ.

::: propriete
**À retenir de l'expérience** — Un corps chargé placé dans un champ électrique subit une force électrique. Cas limite : un fil resté vertical ne prouve pas toujours l'absence de champ, car une force électrique verticale n'incline pas le fil.
:::

::: verifie À toi : changer le signe de la boule
On garde la baguette de verre frottée et on remplace la boule (B) par une boule chargée positivement. Que fait le fil, et le champ de la baguette a-t-il disparu ?

---

La boule et la baguette sont toutes deux positives : elles se repoussent, le fil s'incline en s'éloignant de la baguette. Le champ est toujours là, puisqu'il est créé par la baguette ; seule la force a changé de sens avec le signe de la boule.
:::

::: retenir
Une région où un corps chargé subit une force électrique est le siège d'un champ électrique, créé par d'autres charges.
:::

## 🎯 Le vecteur champ et la relation F⃗ = q·E⃗

Au même point M, en face de la même baguette, on place successivement trois petites boules de charges différentes (valeurs d'illustration). Les forces mesurées changent avec la boule.
Existe-t-il une grandeur qui décrive le point M, sans dépendre de la boule qu'on y met ?

::: definition
**Vecteur champ électrique** — Une charge q, appelée charge témoin, placée en M, subit une force F⃗. Le vecteur champ électrique en M est le quotient :

$$ E⃗(M) = F⃗ / q $$

Sa valeur s'exprime en V·m⁻¹ (unité égale au N·C⁻¹).
:::

On en tire la force subie par toute charge q placée en M : F⃗ = q·E⃗(M). Les deux vecteurs ont la même direction ; leur sens est le même si q > 0, contraire si q < 0.

::: figure Sous le même champ E⃗(M), la force sur une charge positive suit le champ et celle sur une charge négative s'y oppose
<svg viewBox="0 0 340 185"><title>Au même point M, la force sur une charge positive a le sens du champ, celle sur une charge négative le sens contraire</title><circle cx="170" cy="45" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="49.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="179.4" y1="41.6" x2="238.6" y2="20" stroke="#c2410c" stroke-width="2.6"/><polygon points="245.2,17.6 238.1,24.5 235.4,17" fill="#c2410c"/><text x="252.7" y="18.9" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₁</text><text x="170" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₁ > 0</text><line x1="40" y1="45" x2="86" y2="28.2" stroke="#0f6e56" stroke-width="2.6"/><polygon points="92.6,25.8 85.5,32.7 82.8,25.2" fill="#0f6e56"/><text x="102" y="24.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E(M)</text><circle cx="40" cy="45" r="3" fill="#0f172a"/><text x="30" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><circle cx="170" cy="130" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="170" y="134.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="160.6" y1="133.4" x2="101.4" y2="155" stroke="#c2410c" stroke-width="2.6"/><polygon points="94.8,157.4 101.9,150.5 104.6,158" fill="#c2410c"/><text x="87.3" y="164.1" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F₂</text><text x="170" y="156" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">q₂ < 0</text><line x1="40" y1="130" x2="86" y2="113.2" stroke="#0f6e56" stroke-width="2.6"/><polygon points="92.6,110.8 85.5,117.7 82.8,110.2" fill="#0f6e56"/><text x="102" y="109.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E(M)</text><circle cx="40" cy="130" r="3" fill="#0f172a"/><text x="30" y="144" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text></svg>
:::

Sur la figure, q₁ et q₂ ont la même valeur absolue et sont placées à tour de rôle en M, puis dessinées à part : F⃗₂ a la valeur de F⃗₁ et le sens contraire.

::: exemple Trois boules au même point M

| charge témoin q (nC) | +10      | +20      | +30      |
| -------------------- | -------- | -------- | -------- |
| force F (N)          | 2,0·10⁻⁴ | 4,0·10⁻⁴ | 6,0·10⁻⁴ |

1. On calcule chaque quotient, avec q en coulombs : 2,0·10⁻⁴ / 10·10⁻⁹ = 2,0·10⁴, puis 4,0·10⁻⁴ / 20·10⁻⁹ = 2,0·10⁴, puis 6,0·10⁻⁴ / 30·10⁻⁹ = 2,0·10⁴.
2. Les trois quotients sont égaux, car la force est proportionnelle à la charge témoin : E(M) = 2,0·10⁴ V·m⁻¹.
3. On place ensuite en M une charge de −50 nC : la force vaut |q|·E = 50·10⁻⁹ × 2,0·10⁴ = 1,0·10⁻³ N.
4. Cette charge est négative : F⃗ est de sens contraire à E⃗, donc contraire aux trois forces du tableau.

:::

> ⚠️ Piège classique : « la boule de 30 nC subit une force trois fois plus grande, donc le champ en M est trois fois plus grand ». La force triple, la charge aussi : le quotient E = F/|q| ne change pas.

> ⚠️ Autre piège : dessiner F⃗ dans le sens de E⃗ pour toute charge. Pour q < 0, la force est de sens contraire au champ.

::: propriete
**Ce qu'il faut savoir** — E⃗(M) dépend des charges qui le créent et de la position de M, pas de la charge témoin. Il est défini en M même quand aucune charge n'y est placée. La valeur d'une force est F = |q|·E.
:::

::: verifie À toi : remonter au champ
En P, une charge de −15 nC subit une force de 4,5·10⁻⁴ N dirigée vers le nord. Donne la valeur et le sens de E⃗(P).

---

E = F / |q| = 4,5·10⁻⁴ / 15·10⁻⁹ = 3,0·10⁴ V·m⁻¹. La charge est négative : le champ est de sens contraire à la force, donc dirigé vers le sud.
:::

::: retenir
E⃗ = F⃗/q et F⃗ = q·E⃗ : la force suit le champ si q > 0, s'y oppose si q < 0.
:::

## ⚛️ Le champ créé par une charge ponctuelle

Une charge ponctuelle Q est fixée en A. On veut connaître le champ en un point M situé à la distance AM = r, sans y placer d'avance de charge témoin.
Comment le champ dépend-il de Q et de la distance ?

::: propriete
**Champ d'une charge ponctuelle** — La loi de Coulomb donne la force sur une charge témoin q : F⃗ = K·(Q·q / AM²)·u⃗, où u⃗ est le vecteur unitaire dirigé de A vers M. En divisant par q :

$$ E⃗(M) = K·(Q / AM²)·u⃗ $$
:::

Origine : le point M. Direction : la droite (AM). Sens : le champ est **centrifuge** (il s'éloigne de A) si Q > 0, **centripète** (il va vers A) si Q < 0. Valeur : E = K·|Q| / AM², avec K = 9·10⁹ N·m²·C⁻² dans le vide (et, en pratique, dans l’air).

::: figure Quand la distance à la charge double, de M à N, le vecteur champ devient quatre fois plus court
<svg viewBox="0 0 340 200"><title>Champ d’une charge positive placée en A : en N, deux fois plus loin qu’en M, le vecteur champ est quatre fois plus court</title><line x1="50" y1="110" x2="320" y2="110" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><circle cx="50" cy="110" r="10" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="50" y="114.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="50" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><line x1="61" y1="92" x2="86" y2="92" stroke="#0f172a" stroke-width="2.2"/><polygon points="93,92 84,96 84,88" fill="#0f172a"/><text x="72" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><circle cx="140" cy="110" r="3.2" fill="#0f172a"/><circle cx="230" cy="110" r="3.2" fill="#0f172a"/><line x1="140" y1="110" x2="197" y2="110" stroke="#0f6e56" stroke-width="3"/><polygon points="204,110 195,114 195,106" fill="#0f6e56"/><line x1="230" y1="110" x2="239" y2="110" stroke="#0f6e56" stroke-width="3"/><polygon points="246,110 237,114 237,106" fill="#0f6e56"/><text x="140" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="230" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">N</text><text x="172" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E(M)</text><text x="254" y="98" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E(N)</text><line x1="50" y1="150" x2="140" y2="150" stroke="#0f172a" stroke-width="1.4"/><line x1="50" y1="145" x2="50" y2="155" stroke="#0f172a" stroke-width="1.4"/><line x1="140" y1="145" x2="140" y2="155" stroke="#0f172a" stroke-width="1.4"/><text x="95" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">r</text><line x1="50" y1="178" x2="230" y2="178" stroke="#0f172a" stroke-width="1.4"/><line x1="50" y1="173" x2="50" y2="183" stroke="#0f172a" stroke-width="1.4"/><line x1="230" y1="173" x2="230" y2="183" stroke="#0f172a" stroke-width="1.4"/><text x="185" y="194" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2r</text></svg>
:::

Sur la figure, Q est positive : les deux vecteurs ont le sens de u⃗, et E(N) = E(M)/4.

::: exemple Trouver le champ, puis la distance
On fixe en A une charge Q = −8,0 nC et on prend AM = 30 cm.

1. On utilise |Q|, car une valeur est positive : E = 9·10⁹ × 8,0·10⁻⁹ / (0,30)² = 72 / 0,090 = 800 V·m⁻¹.
2. Q < 0 : le champ est centripète, E⃗(M) est dirigé de M vers A.
3. On cherche le point où E = 200 V·m⁻¹ : AM² = K·|Q| / E = 72 / 200 = 0,36 m², donc AM = 0,60 m.
4. Contrôle : la distance a doublé et le champ a été divisé par 4, ce qui est cohérent avec la loi en 1/AM².

:::

> ⚠️ Piège classique : « deux fois plus loin, champ deux fois plus faible ». La distance intervient au carré : à 2·AM, le champ est divisé par 4.

> ⚠️ Autre piège : inverser centrifuge et centripète. Le champ s'éloigne d'une charge positive et pointe vers une charge négative.

::: propriete
**Cas limites** — Le point M doit être distinct de A. Très loin de la charge, le champ devient négligeable sans jamais s'annuler. Sur un cercle de centre A, le champ garde la même valeur mais change de direction.
:::

::: verifie À toi : à quelle distance ?
Une charge Q = +1,0 nC est placée en A. À quelle distance de A le champ vaut-il 100 V·m⁻¹ ?

---

AM² = K·|Q| / E = 9·10⁹ × 1,0·10⁻⁹ / 100 = 0,090 m², donc AM = 0,30 m. Le champ y est centrifuge, car Q est positive.
:::

::: retenir
E = K·|Q| / AM², le long de (AM) : centrifuge si Q > 0, centripète si Q < 0.
:::

## 🌌 Les lignes de champ et les spectres électriques

Dans un récipient transparent contenant un mélange d'huile de ricin et de grains de semoule, on plonge une pointe métallique reliée à une alimentation de haute tension (25 kV). Les grains, d'abord en désordre, s'alignent.
Que dessinent ces alignements ?

::: definition
**Ligne de champ et spectre** — Une ligne de champ est tangente au vecteur champ E⃗ en chacun de ses points, et orientée dans son sens. L'ensemble des lignes de champ forme le **spectre électrique**.
:::

Autour d'une seule pointe, les lignes sont des demi-droites radiales : orientées vers l'extérieur pour une charge positive, vers la charge pour une charge négative. Avec deux pointes, on obtient les deux spectres ci-dessous.

::: figure Les lignes relient deux charges de signes contraires, alors qu'elles se repoussent entre deux charges de même signe
<svg viewBox="0 0 340 204"><title>Deux spectres : à gauche les lignes vont de la charge positive à la charge négative, à droite les lignes des deux charges positives se repoussent</title><polyline points="57,110 63,110 69,110 75,110 81,110 87,110 93,110 99,110 105,110 111,110 115,110" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="91,110 83,113.5 83,106.5" fill="#0f172a"/><polyline points="54.1,117.1 58.5,121.2 63.1,125 68,128.4 73.4,131.1 79.1,132.9 85.1,133.5 91,132.8 96.7,131 102.1,128.3 107,124.9 111.6,121.1 116,117 117.4,115.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="83.1,133.4 74.8,136.4 75.3,129.4" fill="#0f172a"/><polyline points="54.1,102.9 58.5,98.8 63.1,95 68,91.6 73.4,88.9 79.1,87.1 85.1,86.5 91,87.2 96.7,89 102.1,91.7 107,95.1 111.6,98.9 116,103 117.4,104.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="83.1,86.6 75.3,90.6 74.8,83.6" fill="#0f172a"/><polyline points="47,120 47.2,126 47.7,132 48.5,137.9 49.8,143.8 51.6,149.5 54,155 57,160.2 60.6,165 64.9,169.1 69.9,172.5 75.3,175 81.2,176.4 87.1,176.5 93,175.5 98.6,173.3 103.7,170.2 108.2,166.2 112.1,161.6 115.2,156.5 117.8,151.1 119.7,145.4 121.2,139.6 122.1,133.7 122.7,127.7 123,121.7 123,117.7" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="53.1,153.2 46.6,147.4 53,144.5" fill="#0f172a"/><polyline points="47,100 47.2,94 47.7,88 48.5,82.1 49.8,76.2 51.6,70.5 54,65 57,59.8 60.6,55 64.9,50.9 69.9,47.5 75.3,45 81.2,43.6 87.1,43.5 93,44.5 98.6,46.7 103.7,49.8 108.2,53.8 112.1,58.4 115.2,63.5 117.8,68.9 119.7,74.6 121.2,80.4 122.1,86.3 122.7,92.3 123,98.3 123,102.3" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="53.1,66.8 53,75.5 46.6,72.6" fill="#0f172a"/><polyline points="39.3,116.4 34.8,120.4 30.3,124.4 26,128.5 21.7,132.7 17.5,137 13.4,141.4 9.5,145.9 5.6,150.5 4.4,152.1" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="14.8,139.9 17.6,131.6 22.8,136.4" fill="#0f172a"/><polyline points="39.3,103.6 34.8,99.6 30.3,95.6 26,91.5 21.7,87.3 17.5,83 13.4,78.6 9.5,74.1 5.6,69.5 4.4,67.9" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="14.8,80.1 22.8,83.6 17.6,88.4" fill="#0f172a"/><polyline points="130.7,116.4 135.2,120.4 139.7,124.4 144,128.5 148.3,132.7 152.5,137 156.6,141.4 160.5,145.9 164.4,150.5 165.6,152.1" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="155.2,139.9 163.2,143.4 158,148.2" fill="#0f172a"/><polyline points="130.7,103.6 135.2,99.6 139.7,95.6 144,91.5 148.3,87.3 152.5,83 156.6,78.6 160.5,74.1 164.4,69.5 165.6,67.9" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="155.2,80.1 158,71.8 163.2,76.6" fill="#0f172a"/><polyline points="123,120 122.8,126 122.3,132 121.5,137.9 120.2,143.8 118.4,149.5 116,155 113,160.2 109.4,165 105.1,169.1 100.1,172.5 94.7,175 88.8,176.4 82.9,176.5 77,175.5 71.4,173.3 66.3,170.2 61.8,166.2 57.9,161.6 54.8,156.5 52.2,151.1 50.3,145.4 48.8,139.6 47.9,133.7 47.3,127.7 47,121.7 47,117.7" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="116.9,153.2 116.8,161.9 110.4,159" fill="#0f172a"/><polyline points="123,100 122.8,94 122.3,88 121.5,82.1 120.2,76.2 118.4,70.5 116,65 113,59.8 109.4,55 105.1,50.9 100.1,47.5 94.7,45 88.8,43.6 82.9,43.5 77,44.5 71.4,46.7 66.3,49.8 61.8,53.8 57.9,58.4 54.8,63.5 52.2,68.9 50.3,74.6 48.8,80.4 47.9,86.3 47.3,92.3 47,98.3 47,102.3" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="116.9,66.8 110.4,61 116.8,58.1" fill="#0f172a"/><circle cx="47" cy="110" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="47" y="114.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="123" cy="110" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="123" y="114.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><polyline points="226.2,113.8 231.7,116.3 237.1,119 242.1,122.3 246.1,126.7 248.7,132.1 250.1,137.9 250.7,143.9 251.1,149.9 251.3,155.9 251.3,161.9 251.3,167.9 251.3,173.9 251.2,179.9 251,185.9 250.9,191.9 250.8,195.9" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="249.7,135.9 244.7,128.8 251.6,127.4" fill="#0f172a"/><polyline points="220.8,119.2 222.9,124.9 224.7,130.6 226,136.5 226.8,142.4 227.1,148.4 227,154.4 226.6,160.4 225.9,166.3 225.1,172.3 224,178.2 222.9,184.1 221.6,189.9 220.3,195.8 220.3,195.8" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="227.1,152.4 223.8,144.3 230.8,144.5" fill="#0f172a"/><polyline points="213.2,119.2 210.7,124.7 208.1,130.1 205.4,135.5 202.4,140.7 199.3,145.8 196.1,150.9 192.8,155.9 189.4,160.8 185.8,165.7 182.3,170.5 178.6,175.2 174.9,180 174.9,180" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="197.2,149.2 198.6,140.6 204.5,144.4" fill="#0f172a"/><polyline points="207.8,113.8 202.2,116.1 196.6,118.3 191,120.4 185.4,122.5 179.8,124.6 174.1,126.6 174.1,126.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="176,125.9 182.4,120 184.7,126.6" fill="#0f172a"/><polyline points="226.2,106.2 231.7,103.7 237.1,101 242.1,97.7 246.1,93.3 248.7,87.9 250.1,82.1 250.7,76.1 251.1,70.1 251.3,64.1 251.3,58.1 251.3,52.1 251.3,46.1 251.2,40.1 251,34.1 250.9,28.1 250.8,24.1" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="249.7,84.1 251.6,92.6 244.7,91.2" fill="#0f172a"/><polyline points="220.8,100.8 222.9,95.1 224.7,89.4 226,83.5 226.8,77.6 227.1,71.6 227,65.6 226.6,59.6 225.9,53.7 225.1,47.7 224,41.8 222.9,35.9 221.6,30.1 220.3,24.2 220.3,24.2" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="227.1,67.6 230.8,75.5 223.8,75.7" fill="#0f172a"/><polyline points="213.2,100.8 210.7,95.3 208.1,89.9 205.4,84.5 202.4,79.3 199.3,74.2 196.1,69.1 192.8,64.1 189.4,59.2 185.8,54.3 182.3,49.5 178.6,44.8 174.9,40 174.9,40" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="197.2,70.8 204.5,75.6 198.6,79.4" fill="#0f172a"/><polyline points="207.8,106.2 202.2,103.9 196.6,101.7 191,99.6 185.4,97.5 179.8,95.4 174.1,93.4 174.1,93.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="176,94.1 184.7,93.4 182.4,100" fill="#0f172a"/><polyline points="302.2,113.8 307.8,116.1 313.4,118.3 319,120.4 324.6,122.5 330.2,124.6 335.9,126.6 335.9,126.6" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="334,125.9 325.3,126.6 327.6,120" fill="#0f172a"/><polyline points="296.8,119.2 299.3,124.7 301.9,130.1 304.6,135.5 307.6,140.7 310.7,145.8 313.9,150.9 317.2,155.9 320.6,160.8 324.2,165.7 327.7,170.5 331.4,175.2 335.1,180 335.1,180" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="312.8,149.2 305.5,144.4 311.4,140.6" fill="#0f172a"/><polyline points="289.2,119.2 287.1,124.9 285.3,130.6 284,136.5 283.2,142.4 282.9,148.4 283,154.4 283.4,160.4 284.1,166.3 284.9,172.3 286,178.2 287.1,184.1 288.4,189.9 289.7,195.8 289.7,195.8" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="282.9,152.4 279.2,144.5 286.2,144.3" fill="#0f172a"/><polyline points="283.8,113.8 278.3,116.3 272.9,119 267.9,122.3 263.9,126.7 261.3,132.1 259.9,137.9 259.3,143.9 258.9,149.9 258.7,155.9 258.7,161.9 258.7,167.9 258.7,173.9 258.8,179.9 259,185.9 259.1,191.9 259.2,195.9" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="260.3,135.9 258.4,127.4 265.3,128.8" fill="#0f172a"/><polyline points="302.2,106.2 307.8,103.9 313.4,101.7 319,99.6 324.6,97.5 330.2,95.4 335.9,93.4 335.9,93.4" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="334,94.1 327.6,100 325.3,93.4" fill="#0f172a"/><polyline points="296.8,100.8 299.3,95.3 301.9,89.9 304.6,84.5 307.6,79.3 310.7,74.2 313.9,69.1 317.2,64.1 320.6,59.2 324.2,54.3 327.7,49.5 331.4,44.8 335.1,40 335.1,40" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="312.8,70.8 311.4,79.4 305.5,75.6" fill="#0f172a"/><polyline points="289.2,100.8 287.1,95.1 285.3,89.4 284,83.5 283.2,77.6 282.9,71.6 283,65.6 283.4,59.6 284.1,53.7 284.9,47.7 286,41.8 287.1,35.9 288.4,30.1 289.7,24.2 289.7,24.2" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="282.9,67.6 286.2,75.7 279.2,75.5" fill="#0f172a"/><polyline points="283.8,106.2 278.3,103.7 272.9,101 267.9,97.7 263.9,93.3 261.3,87.9 259.9,82.1 259.3,76.1 258.9,70.1 258.7,64.1 258.7,58.1 258.7,52.1 258.7,46.1 258.8,40.1 259,34.1 259.1,28.1 259.2,24.1" fill="none" stroke="#0f172a" stroke-width="1.4" stroke-linejoin="round"/><polygon points="260.3,84.1 265.3,91.2 258.4,92.6" fill="#0f172a"/><circle cx="217" cy="110" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="217" y="114.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="293" cy="110" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="293" y="114.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="170" y1="20" x2="170" y2="200" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/><text x="85" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">signes contraires</text><text x="255" y="14" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">même signe</text><circle cx="255" cy="110" r="2.5" fill="#0f172a"/><text x="255" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text></svg>
:::

Sur la figure, les deux charges de chaque dessin ont la même valeur absolue ; O, à droite, est un point où le champ est nul.

::: exemple Lire le spectre de gauche

1. Les lignes quittent la charge de gauche et arrivent sur celle de droite : l'orientation va du + vers le −, donc la gauche est positive et la droite négative.
2. En un point d'une ligne courbe, on trace la tangente : elle donne la direction de E⃗, la flèche de la ligne en donne le sens.
3. Près des charges, les lignes sont très rapprochées : le champ y est intense.
4. Loin des charges, elles s'écartent les unes des autres : le champ y est plus faible.

:::

> ⚠️ Piège classique : dessiner E⃗ perpendiculaire à la ligne de champ. Il lui est tangent.

::: propriete
**Reconnaître un spectre** — Demi-droites issues d'un point : une charge ponctuelle. Lignes allant d'une charge à l'autre : charges de signes contraires (on parle de **dipôle** si leurs valeurs absolues sont égales). Lignes qui se repoussent : charges de même signe. Cas limite : entre deux charges de signes contraires et de même valeur absolue, autant de lignes partent de la positive qu'il en arrive sur la négative, en les comptant toutes.
:::

::: verifie À toi : compter les lignes
Sur un dessin complet, 12 lignes quittent la charge A et les 12 mêmes lignes aboutissent sur la charge B. Que sais-tu des deux charges ?

---

Une ligne part d'une charge positive et arrive sur une charge négative : A est positive, B négative. Le nombre de lignes au départ égale le nombre à l'arrivée : les deux charges ont la même valeur absolue, c'est un dipôle.
:::

::: retenir
Une ligne de champ est tangente à E⃗ et orientée comme lui ; des lignes serrées signalent un champ intense.
:::

## ➕ La superposition de deux champs

Deux charges, +q en A et −q en B, avec q = 2,0 µC, sont placées à deux sommets d'un triangle équilatéral ABM de côté 30 cm (valeurs d'illustration). Chacune crée un champ en M.
Quel champ une charge témoin placée en M ressent-elle ?

::: propriete
**Superposition** — Le champ créé en M par plusieurs charges est la somme vectorielle des champs que chacune créerait seule :

$$ E⃗(M) = E⃗₁(M) + E⃗₂(M) $$
:::

On calcule chaque valeur avec |q|, on oriente chaque vecteur d'après le signe de sa charge, puis on additionne les vecteurs : dans un parallélogramme, ou par leurs composantes sur deux axes.

::: figure Les deux champs ont la même valeur, et leur somme est parallèle à la droite (AB), dirigée du côté de la charge négative
<svg viewBox="0 0 320 230"><title>Triangle équilatéral ABM : la somme des champs créés en M par la charge positive en A et la charge négative en B est parallèle à AB</title><line x1="80" y1="210" x2="240" y2="210" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="80" y1="210" x2="160" y2="71.4" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="160" y1="71.4" x2="240" y2="210" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/><line x1="186" y1="26.4" x2="212" y2="71.4" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="186" y1="116.5" x2="212" y2="71.4" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="160" y1="71.4" x2="182.5" y2="32.5" stroke="#c2410c" stroke-width="2.6"/><polygon points="186,26.4 185,36.2 178,32.2" fill="#c2410c"/><line x1="160" y1="71.4" x2="182.5" y2="110.4" stroke="#c2410c" stroke-width="2.6"/><polygon points="186,116.5 178,110.7 185,106.7" fill="#c2410c"/><line x1="160" y1="71.4" x2="205" y2="71.4" stroke="#0f6e56" stroke-width="3.2"/><polygon points="212,71.4 203,75.4 203,67.4" fill="#0f6e56"/><circle cx="160" cy="71.4" r="3" fill="#0f172a"/><circle cx="80" cy="210" r="9" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="80" y="214.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><circle cx="240" cy="210" r="9" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.6"/><text x="240" y="214.5" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="62" y="214" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="258" y="214" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="146" y="73.4" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">M</text><text x="178" y="26.4" text-anchor="end" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₁</text><text x="194" y="124.5" text-anchor="start" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E₂</text><text x="220" y="75.4" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

Sur la figure, E⃗₁ s'éloigne de A et E⃗₂ pointe vers B ; les trois flèches sont à la même échelle.

::: exemple Calculer le champ au sommet M

1. Les deux charges sont à 30 cm de M avec la même valeur absolue : E₁ = E₂ = 9·10⁹ × 2,0·10⁻⁶ / (0,30)² = 2,0·10⁵ V·m⁻¹.
2. On prend un axe (Mx) parallèle à (AB), orienté de A vers B, car la figure est symétrique par rapport à la médiatrice de [AB].
3. Chaque vecteur fait 60° avec (Mx) : E⃗₁ vers le haut, E⃗₂ vers le bas.
4. Composantes verticales : elles sont opposées et se compensent.
5. Composantes horizontales : E = E₁·cos 60° + E₂·cos 60° = 2,0·10⁵ V·m⁻¹, dirigé de A vers B.

:::

> ⚠️ Piège classique : écrire E = E₁ + E₂ = 4,0·10⁵ V·m⁻¹. Les valeurs ne s'ajoutent que si les deux vecteurs ont même direction et même sens ; ici, ils font entre eux un angle de 120°.

::: propriete
**Deux plans de symétrie à connaître** — Soit P le plan médiateur de [AB] et M un point de P hors du milieu de [AB]. Charges égales de même signe : E⃗(M) est contenu dans P. Charges égales de signes contraires : E⃗(M) est perpendiculaire à P. Cas limite au milieu de [AB] : E⃗ = 0⃗ pour le même signe, E = 2·E₁ pour des signes contraires.
:::

::: verifie À toi : deux champs perpendiculaires
En M, E⃗₁ (valeur 1200 V·m⁻¹) et E⃗₂ (valeur 500 V·m⁻¹) sont perpendiculaires. Quelle est la valeur du champ résultant ?

---

Les vecteurs sont perpendiculaires : la somme est la diagonale d'un rectangle, donc E = √(1200² + 500²) = 1300 V·m⁻¹, et non 1700 V·m⁻¹.
:::

::: retenir
E⃗ = E⃗₁ + E⃗₂ : on additionne des vecteurs, jamais les valeurs sans regarder les directions.
:::

## 🔬 Le champ électrique uniforme

Deux plaques métalliques planes, parallèles et verticales, proches l'une de l'autre par rapport à leurs dimensions, sont reliées aux pôles d'une machine électrostatique et plongent dans de l'huile. On déplace un petit pendule chargé entre elles : son inclinaison ne change pas.
Que dit ce pendule sur le champ qui règne entre les plaques ?

::: definition
**Champ uniforme** — Un champ électrique est uniforme dans une région si, en tout point de cette région, le vecteur E⃗ a la même direction, le même sens et la même valeur.
:::

Entre deux plaques électrisées, loin des bords, le champ est uniforme. Il est perpendiculaire aux plaques et dirigé de la plaque positive vers la plaque négative. Son spectre est formé de droites parallèles.

::: figure Les lignes de champ sont des droites parallèles, et le pendule garde la même inclinaison en deux endroits différents
<svg viewBox="0 0 340 206"><title>Entre deux plaques verticales, des lignes de champ parallèles vont de la plaque positive à la plaque négative ; le pendule a la même inclinaison en deux endroits</title><rect x="41" y="26" width="9" height="170" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/><rect x="290" y="26" width="9" height="170" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/><text x="45" y="19" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="295" y="19" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="50" y1="48" x2="290" y2="48" stroke="#0f172a" stroke-width="1.4"/><polygon points="178,48 169,52 169,44" fill="#0f172a"/><line x1="50" y1="88" x2="290" y2="88" stroke="#0f172a" stroke-width="1.4"/><polygon points="178,88 169,92 169,84" fill="#0f172a"/><line x1="50" y1="128" x2="290" y2="128" stroke="#0f172a" stroke-width="1.4"/><polygon points="178,128 169,132 169,124" fill="#0f172a"/><line x1="50" y1="168" x2="290" y2="168" stroke="#0f172a" stroke-width="1.4"/><polygon points="178,168 169,172 169,164" fill="#0f172a"/><line x1="90" y1="56" x2="90" y2="118" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="90" y1="56" x2="111" y2="107.9" stroke="#0f172a" stroke-width="1.8"/><circle cx="111" cy="107.9" r="7" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="111" y="112.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="220" y1="104" x2="220" y2="166" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="4 3"/><line x1="220" y1="104" x2="241" y2="155.9" stroke="#0f172a" stroke-width="1.8"/><circle cx="241" cy="155.9" r="7" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="241" y="160.4" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text></svg>
:::

Sur la figure, la boule est positive : elle est poussée dans le sens du champ, vers la plaque négative.

::: exemple Exploiter le déplacement du pendule

1. La boule porte la même charge q partout : toute variation de la force viendrait donc du champ.
2. Le poids ne change pas et l'angle α reste le même : la force électrique F⃗ = q·E⃗ est la même en tout point exploré.
3. Comme q est fixe, E⃗ est le même vecteur en ces points : le champ est uniforme dans la zone explorée.
4. La boule positive s'écarte vers la droite : E⃗ va vers la droite, de la plaque (+) vers la plaque (−).

:::

> ⚠️ Piège classique : orienter les lignes parallèlement aux plaques. Elles leur sont perpendiculaires.

> ⚠️ Autre piège : « même valeur, donc champ uniforme ». Autour d'une charge ponctuelle, la valeur est constante sur un cercle, mais la direction change : ce champ n'est pas uniforme.

::: propriete
**Limite du modèle** — Près des bords des plaques, les lignes se courbent : l'uniformité n'est acquise que dans la zone centrale.
:::

::: verifie À toi : près d'une plaque
Entre les plaques, loin des bords, une charge subit au milieu une force de 3,0·10⁻⁴ N. Quelle force subit-elle tout près de la plaque positive, toujours loin des bords ?

---

Le champ y est uniforme : E⃗ est le même près de la plaque et au milieu. La force F⃗ = q·E⃗ garde donc sa valeur, 3,0·10⁻⁴ N, sa direction et son sens.
:::

::: retenir
Loin des bords, entre deux plaques parallèles, E⃗ est constant, perpendiculaire aux plaques, du + vers le −.
:::

## 🔋 Champ uniforme et différence de potentiel

On remplace l'huile par une solution de sulfate de cuivre et on relie les plaques à un générateur de 6 V. Deux sondes reliées à un voltmètre plongent en A et B, sur une même perpendiculaire aux plaques. On écarte peu à peu les sondes.
Comment l'indication du voltmètre dépend-elle de la distance AB ?

::: propriete
**Relation entre champ et tension** — Dans un champ uniforme, pour deux points A et B situés sur une même ligne de champ, la différence de potentiel (d.d.p.) lue au voltmètre est proportionnelle à AB :

$$ E = U / AB $$
:::

U s'exprime en volts et AB, mesurée perpendiculairement aux plaques, en mètres ; E est alors en V·m⁻¹. Ici, U désigne la valeur positive affichée.

::: figure Les points du tableau sont alignés sur une droite passant par l'origine : la tension est proportionnelle à la distance
<svg viewBox="0 0 340 220"><title>La tension lue au voltmètre en fonction de la distance AB : une droite qui passe par l’origine</title><line x1="50" y1="180" x2="50" y2="30" stroke="#cbd5e1" stroke-width="1"/><text x="50" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="102" y1="180" x2="102" y2="30" stroke="#cbd5e1" stroke-width="1"/><text x="102" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="154" y1="180" x2="154" y2="30" stroke="#cbd5e1" stroke-width="1"/><text x="154" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="206" y1="180" x2="206" y2="30" stroke="#cbd5e1" stroke-width="1"/><text x="206" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="258" y1="180" x2="258" y2="30" stroke="#cbd5e1" stroke-width="1"/><text x="258" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="310" y1="180" x2="310" y2="30" stroke="#cbd5e1" stroke-width="1"/><text x="310" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="50" y1="180" x2="310" y2="180" stroke="#cbd5e1" stroke-width="1"/><text x="42" y="184" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="50" y1="150" x2="310" y2="150" stroke="#cbd5e1" stroke-width="1"/><text x="42" y="154" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1,2</text><line x1="50" y1="120" x2="310" y2="120" stroke="#cbd5e1" stroke-width="1"/><text x="42" y="124" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,4</text><line x1="50" y1="90" x2="310" y2="90" stroke="#cbd5e1" stroke-width="1"/><text x="42" y="94" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3,6</text><line x1="50" y1="60" x2="310" y2="60" stroke="#cbd5e1" stroke-width="1"/><text x="42" y="64" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4,8</text><line x1="50" y1="30" x2="310" y2="30" stroke="#cbd5e1" stroke-width="1"/><text x="42" y="34" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="50" y1="180" x2="317" y2="180" stroke="#0f172a" stroke-width="1.6"/><polygon points="324,180 315,184 315,176" fill="#0f172a"/><line x1="50" y1="180" x2="50" y2="23" stroke="#0f172a" stroke-width="1.6"/><polygon points="50,16 54,25 46,25" fill="#0f172a"/><text x="304" y="212" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">AB (cm)</text><text x="58" y="14" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">U (V)</text><line x1="50" y1="180" x2="284" y2="45" stroke="#0f6e56" stroke-width="2.4"/><circle cx="102" cy="150" r="3.5" fill="#0f6e56"/><circle cx="154" cy="120" r="3.5" fill="#0f6e56"/><circle cx="206" cy="90" r="3.5" fill="#0f6e56"/><circle cx="258" cy="60" r="3.5" fill="#0f6e56"/></svg>
:::

Sur la figure, la pente de la droite est la valeur du champ ; les points sont des valeurs d'illustration.

::: exemple Exploiter le tableau des sondes
Valeurs d'illustration, plaques distantes de 10 cm :

| AB (cm) | 2,0 | 4,0 | 6,0 | 8,0 |
| ------- | --- | --- | --- | --- |
| U (V)   | 1,2 | 2,4 | 3,6 | 4,8 |

1. On calcule U/AB avec AB en mètres : 1,2 / 0,020 = 60, puis 2,4 / 0,040 = 60, et de même pour les deux autres.
2. Le quotient est constant : la d.d.p. est proportionnelle à AB, et cette constante est E = 60 V·m⁻¹.
3. Pour toute la distance entre les plaques : U = E·d = 60 × 0,10 = 6,0 V, la tension du générateur.
4. Si on déplace les deux sondes ensemble sans changer AB, le voltmètre garde la même valeur, car le champ est uniforme.

:::

> ⚠️ Attention : convertir AB en mètres. Avec des centimètres, le quotient 1,2 / 2,0 = 0,6 est en V·cm⁻¹, cent fois plus petit que la valeur en V·m⁻¹.

::: propriete
**Domaine** — La relation E = U/AB suppose un champ uniforme et une distance AB prise le long d'une ligne de champ. Elle ne s'applique pas au champ d'une charge ponctuelle, qui varie d'un point à l'autre.
:::

::: verifie À toi : prévoir une lecture
Dans une cuve, le voltmètre indique 2,8 V pour AB = 3,5 cm. Quelle est la valeur du champ, et qu'indiquera-t-il pour AB = 5,0 cm ?

---

E = U/AB = 2,8 / 0,035 = 80 V·m⁻¹. Le champ est le même partout, donc U = E·AB = 80 × 0,050 = 4,0 V.
:::

::: retenir
Entre deux plaques, E = U/d : un champ en volts par mètre.
:::

## ⚖️ Le pendule électrique à l'équilibre

Une petite boule de masse m = 1,5 g et de charge q = +30 nC pend entre deux plaques verticales distantes de d = 8,0 cm, soumises à U = 24 kV (valeurs d'illustration, ‖g⃗‖ = 9,8 N·kg⁻¹).
De quel angle α le fil s'écarte-t-il de la verticale ?

::: propriete
**Condition d'équilibre** — La boule au repos est soumise à son poids P⃗, à la tension T⃗ du fil et à la force électrique F⃗ = q·E⃗ :

$$ P⃗ + T⃗ + F⃗ = 0⃗ $$
:::

Les trois vecteurs mis bout à bout forment un triangle fermé. Quand F⃗ est horizontale, ce triangle est rectangle : tan α = F/P et T² = P² + F².

::: figure Les trois forces appliquées à la boule se ferment en un triangle rectangle dont un angle est α
<svg viewBox="0 0 340 210"><title>Pendule chargé positivement entre deux plaques verticales et, à droite, le triangle fermé formé par le poids, la force électrique et la tension</title><rect x="21" y="26" width="9" height="174" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/><rect x="200" y="26" width="9" height="174" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/><text x="25" y="19" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="205" y="19" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="60" y1="30" x2="120" y2="30" stroke="#0f172a" stroke-width="2.4"/><line x1="90" y1="30" x2="90" y2="160" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="5 4"/><line x1="90" y1="30" x2="147.4" y2="123.8" stroke="#0f172a" stroke-width="1.4"/><path d="M90 66 A36 36 0 0 0 108.8 60.7" fill="none" stroke="#0f172a" stroke-width="1.4"/><text x="102" y="82" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text><line x1="147.4" y1="123.8" x2="147.4" y2="176.8" stroke="#0f172a" stroke-width="2.6"/><polygon points="147.4,183.8 143.4,174.8 151.4,174.8" fill="#0f172a"/><line x1="147.4" y1="123.8" x2="177.2" y2="123.8" stroke="#c2410c" stroke-width="2.6"/><polygon points="184.2,123.8 175.2,127.8 175.2,119.8" fill="#c2410c"/><line x1="147.4" y1="123.8" x2="114.4" y2="69.8" stroke="#0f172a" stroke-width="2.6"/><polygon points="110.7,63.8 118.8,69.4 112,73.6" fill="#0f172a"/><circle cx="147.4" cy="123.8" r="7" fill="#fed7aa" stroke="#0f172a" stroke-width="1.6"/><text x="147.4" y="128.3" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="155.4" y="183.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="184.2" y="114.8" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="135.1" y="89.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><line x1="255" y1="60" x2="255" y2="113" stroke="#0f172a" stroke-width="2.6"/><polygon points="255,120 251,111 259,111" fill="#0f172a"/><line x1="255" y1="120" x2="284.7" y2="120" stroke="#c2410c" stroke-width="2.6"/><polygon points="291.7,120 282.7,124 282.7,116" fill="#c2410c"/><line x1="291.7" y1="120" x2="258.7" y2="66" stroke="#0f172a" stroke-width="2.6"/><polygon points="255,60 263.1,65.6 256.3,69.8" fill="#0f172a"/><text x="246" y="95" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">P</text><text x="273.4" y="136" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">F</text><text x="285" y="82" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">T</text><text x="264" y="97" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">α</text></svg>
:::

Sur la figure, le triangle de droite reprend les mêmes vecteurs que ceux du pendule.

::: exemple Calculer l'angle et la tension

1. Champ entre les plaques : E = U/d = 24·10³ / 0,080 = 3,0·10⁵ V·m⁻¹, car il est uniforme.
2. Force électrique : F = |q|·E = 30·10⁻⁹ × 3,0·10⁵ = 9,0·10⁻³ N.
3. Poids : P = m·‖g⃗‖ = 1,5·10⁻³ × 9,8 = 1,47·10⁻² N.
4. F⃗ est horizontale et P⃗ verticale : tan α = F/P = 0,612, donc α ≈ 31°.
5. Tension : T = √(P² + F²) = 1,72·10⁻² N.

:::

> ⚠️ Piège classique : écrire T = P. La tension compense à la fois le poids et la force électrique : elle dépasse ici le poids.

::: propriete
**Autres situations** — La boule s'écarte dans le sens de F⃗, donc à l'opposé du champ si q < 0. Si la force n'est pas horizontale (créée par une charge placée à côté), la relation P⃗ + T⃗ + F⃗ = 0⃗ reste vraie, mais tan α = F/P ne l'est plus : on projette ou on étudie le triangle des forces. Cas limite : sans champ, F = 0 et le fil est vertical.
:::

::: verifie À toi : remonter à la charge
Une boule de 2,0 g s'incline de 15° dans un champ horizontal de 1,0·10⁵ V·m⁻¹. Quelle est la valeur absolue de sa charge ? (‖g⃗‖ = 9,8 N·kg⁻¹)

---

F = P·tan α = 2,0·10⁻³ × 9,8 × tan 15° = 5,25·10⁻³ N. Puis |q| = F/E = 5,25·10⁻³ / 1,0·10⁵ = 5,3·10⁻⁸ C.
:::

::: retenir
À l'équilibre P⃗ + T⃗ + F⃗ = 0⃗ ; si F⃗ est horizontale, tan α = |q|·E / (m·‖g⃗‖).
:::

> 🏆 Tu sais décrire un champ, le dessiner, le calculer et t'en servir pour prévoir un équilibre : la porte des interactions magnétiques est ouverte.
