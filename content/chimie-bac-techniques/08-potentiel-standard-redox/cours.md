# ⚖️ Potentiel standard d'un couple redox et pouvoir oxydant

> 💡 «Une pile qui débite change ses solutions, et ses solutions changent sa f.é.m. : en suivant cette boucle, on sait où elle s'arrête.»

Deux piles faites des mêmes métaux peuvent ne pas afficher la même tension, et toute pile finit par s'arrêter. Huit notions disent pourquoi : la fonction des concentrations, la loi de la f.é.m., la pile usée, les concentrations à l'équilibre, le sens d'évolution, l'électrode à hydrogène, le potentiel standard et le classement des couples. On suppose acquis la pile du type Daniell, son symbole, son équation associée, le signe de E et l'avancement.

## 🧪 La fonction des concentrations Π

On monte trois fois la pile nickel-étain, Ni | Ni²⁺ || Sn²⁺ | Sn, avec les mêmes métaux mais d'autres concentrations : la f.é.m. vaut 0,18 V, puis 0,12 V, puis 0,06 V (valeurs calculées, à 25 °C).
Quelle grandeur, tirée des deux concentrations, commande ce résultat ?

::: definition
**Fonction des concentrations Π** — Pour l'équation associée M₂ + M₁ⁿ⁺ ⇄ M₂ⁿ⁺ + M₁, on écrit Π = [M₂ⁿ⁺] / [M₁ⁿ⁺], les deux métaux solides n'y figurant pas. M₂ est le métal de la demi-pile de gauche.
:::

::: exemple Les trois montages nickel-étain

1. L'équation associée est Ni + Sn²⁺ ⇄ Ni²⁺ + Sn, donc Π = [Ni²⁺] / [Sn²⁺].
2. Premier montage, [Ni²⁺] = 0,010 et [Sn²⁺] = 1,0 mol·L⁻¹ : Π = 1,0·10⁻².
3. Deuxième, les deux à 0,10 mol·L⁻¹ : Π = 1.
4. Troisième, [Ni²⁺] = 1,0 et [Sn²⁺] = 0,010 mol·L⁻¹ : Π = 1,0·10². Plus Π est grande, plus E est petite.

:::

::: piege
**Erreur : placer au numérateur l'ion de la demi-pile de droite.** On croit que l'ion de droite, écrit en dernier, est le produit. Π suit l'**équation associée** : les produits en haut. Ici Ni²⁺, ion de gauche, est le produit.
:::

::: verifie À toi : deux dilutions
Deux piles nickel-étain ont pour concentrations (en mol·L⁻¹) : [Ni²⁺] = 0,30 et [Sn²⁺] = 0,60 pour la première, 0,050 et 0,10 pour la seconde. Comparer leurs valeurs de Π.

---

Π = 0,30 / 0,60 = 0,50 et Π = 0,050 / 0,10 = 0,50 : elles sont égales. Ces deux piles ont donc la même f.é.m.
:::

::: retenir
Π = [ion de la demi-pile de gauche] / [ion de la demi-pile de droite], pour des ions de même charge.
:::

## 📉 La loi de la f.é.m. à 25 °C

Les trois mesures précédentes, portées en fonction de log Π, sont alignées.
Comment calculer E pour n'importe quel couple de concentrations ?

::: propriete
**Loi de la f.é.m.** — À 25 °C, pour une pile du type Daniell :
E = E° − (0,06/n) log Π
E° est la **f.é.m. standard**, valeur de E lorsque Π = 1 ; n est le nombre d'électrons échangés dans les deux demi-équations de l'équation associée.
:::

::: figure La f.é.m. de la pile nickel-étain décroît linéairement avec log Π : E° se lit en log Π = 0
<svg viewBox="0 0 410 246"><title>Droite E en fonction de log Π de la pile nickel-étain</title><line x1="60" y1="62.0" x2="380" y2="62.0" stroke="#cbd5e1" stroke-width="0.8"/><text x="52" y="66.0" text-anchor="end" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,18</text><line x1="60" y1="98.0" x2="380" y2="98.0" stroke="#cbd5e1" stroke-width="0.8"/><text x="52" y="102.0" text-anchor="end" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,12</text><line x1="60" y1="134.0" x2="380" y2="134.0" stroke="#cbd5e1" stroke-width="0.8"/><text x="52" y="138.0" text-anchor="end" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,06</text><line x1="60" y1="206.0" x2="380" y2="206.0" stroke="#cbd5e1" stroke-width="0.8"/><text x="52" y="210.0" text-anchor="end" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,06</text><text x="52" y="174" text-anchor="end" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="60" y1="170" x2="60" y2="175" stroke="#0f172a" stroke-width="1.2"/><text x="60" y="187" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−2</text><line x1="140" y1="170" x2="140" y2="175" stroke="#0f172a" stroke-width="1.2"/><text x="134" y="187" text-anchor="end" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0</text><line x1="220" y1="170" x2="220" y2="175" stroke="#0f172a" stroke-width="1.2"/><text x="220" y="187" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><line x1="300" y1="170" x2="300" y2="175" stroke="#0f172a" stroke-width="1.2"/><text x="300" y="187" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><line x1="380" y1="170" x2="380" y2="175" stroke="#0f172a" stroke-width="1.2"/><text x="380" y="187" text-anchor="middle" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><line x1="60" y1="170" x2="392" y2="170" stroke="#0f172a" stroke-width="1.6"/><line x1="140" y1="222" x2="140" y2="40" stroke="#0f172a" stroke-width="1.6"/><line x1="60" y1="62.0" x2="380" y2="206.0" stroke="#1d4ed8" stroke-width="2.4"/><circle cx="140" cy="98.0" r="4" fill="#f59e0b" stroke="#0f172a" stroke-width="1.4"/><circle cx="300" cy="170" r="4" fill="#f59e0b" stroke="#0f172a" stroke-width="1.4"/><text x="150" y="90.0" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E°</text><text x="304" y="160" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">pile usée</text><text x="150" y="44" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E (V)</text><text x="400" y="238" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">log Π</text></svg>
:::

La droite coupe l'axe des ordonnées en E° et sa pente vaut −0,06/n, soit −0,03 V pour n = 2.

::: exemple Retrouver les trois mesures

1. Pour les ions 2+, n = 2, donc E = E° − 0,03 log Π.
2. Avec Π = 1, E = E° : la deuxième mesure donne E° = 0,12 V.
3. Avec Π = 1,0·10⁻², log Π = −2 et E = 0,12 + 0,06 = 0,18 V.
4. Avec Π = 1,0·10², log Π = 2 et E = 0,12 − 0,06 = 0,06 V.

:::

::: piege
**Erreur : lire E° sur le voltmètre d'une pile quelconque.** Le même montage donne trois valeurs ci-dessus. Seule la pile où Π = 1 affiche E° ; les autres affichent E.
:::

::: verifie À toi : une pile zinc-cuivre
La pile Zn | Zn²⁺ (1,0 mol·L⁻¹) || Cu²⁺ (0,010 mol·L⁻¹) | Cu a pour f.é.m. standard E° = 1,10 V. Calculer E.

---

Π = 1,0 / 0,010 = 1,0·10², donc E = 1,10 − 0,03 × 2 = 1,04 V.
:::

::: retenir
E = E° − (0,06/n) log Π à 25 °C ; E = E° quand Π = 1.
:::

## 🪫 La pile usée et la constante d'équilibre

La pile nickel-étain débite : [Ni²⁺] augmente, [Sn²⁺] diminue, Π grandit et E baisse.
Où cette baisse s'arrête-t-elle ?

::: definition
**Pile usée** — La pile ne débite plus : E = 0. Son contenu est en équilibre chimique et Π a la valeur de la constante d'équilibre K de l'équation associée.
:::

En écrivant E = 0 et Π = K dans la loi de la f.é.m., on obtient la relation entre E° et K :

::: propriete
E° = (0,06/n) log K, c'est-à-dire K = 10^(nE°/0,06), à 25 °C.
:::

::: exemple La constante de la pile nickel-étain

1. À l'usure : 0 = 0,12 − 0,03 log K.
2. Donc log K = 0,12 / 0,03 = 4 et K = 10⁴.
3. Sur la figure, la droite coupe bien l'axe des abscisses en log Π = 4.
4. L'équation écrite dans l'autre sens, Sn + Ni²⁺ ⇄ Sn²⁺ + Ni, a pour constante 1/K = 10⁻⁴.

:::

::: piege
**Erreur : croire qu'une pile usée a des concentrations égales.** Deux solutions identiques donnent Π = 1 et E = E°, qui n'est pas nulle ici. L'usure correspond à Π = K : dans la pile nickel-étain, [Ni²⁺] vaut alors 10⁴ fois [Sn²⁺]. Autre oubli fréquent : écrire K = 10^(E°/0,06) sans le nombre n. Pour des ions 2+, l'exposant est 2E°/0,06.
:::

::: verifie À toi : une f.é.m. standard négative
Pour une pile à ions 2+, E° = −0,09 V. Que vaut K ? La pile neuve à concentrations égales débite-t-elle ?

---

log K = −0,09 / 0,03 = −3, donc K = 10⁻³. À concentrations égales E = E° = −0,09 V : elle n'est pas nulle, la pile débite, dans le sens inverse.
:::

::: retenir
Pile usée : E = 0 et Π = K ; K = 10^(nE°/0,06).
:::

## 🧮 Les concentrations à l'équilibre

On laisse la pile Fe | Fe²⁺ (0,20 mol·L⁻¹) || Cd²⁺ (0,20 mol·L⁻¹) | Cd débiter jusqu'à l'arrêt ; E° = 0,04 V et les volumes des deux solutions sont égaux.
Que reste-t-il dans chaque compartiment ?

::: methode
1. Calculer K à partir de E°.
2. Chercher le sens spontané (signe de E initiale).
3. Écrire le bilan avec l'**avancement volumique** y = x / V : un ion gagne y, l'autre perd y.
4. Poser Π = K, avec Π celle de l'équation associée, puis résoudre.
:::

::: exemple La pile fer-cadmium

1. log K = 0,04 / 0,03, soit K ≈ 21,5.
2. Π = 1 au départ, E = E° > 0 : la réaction directe Fe + Cd²⁺ → Fe²⁺ + Cd se produit.
3. [Fe²⁺] = 0,20 + y et [Cd²⁺] = 0,20 − y.
4. (0,20 + y) / (0,20 − y) = 21,5 donne y ≈ 0,18 mol·L⁻¹.
5. [Fe²⁺] ≈ 0,38 mol·L⁻¹ et [Cd²⁺] ≈ 0,018 mol·L⁻¹. La somme des deux reste égale à 0,40 mol·L⁻¹.

:::

La masse d'une lame varie ensuite de y·V·M, avec M la masse molaire du métal.

::: piege
**Erreur : annoncer qu'à l'arrêt un réactif a disparu.** C'est vrai en pratique seulement quand K est très grande, par exemple 10²⁰. Avec K ≈ 21,5 il reste des ions Cd²⁺.
:::

::: verifie À toi : une constante très grande
Dans la pile nickel-étain (K = 10⁴), les deux solutions, de même volume, sont à 0,10 mol·L⁻¹ au départ. Donner des valeurs approchées des concentrations à l'usure.

---

La somme reste 0,20 mol·L⁻¹ et [Ni²⁺] = 10⁴ [Sn²⁺] : [Ni²⁺] ≈ 0,20 mol·L⁻¹ et [Sn²⁺] ≈ 2,0·10⁻⁵ mol·L⁻¹.
:::

::: retenir
Volumes égaux : la somme des concentrations des deux ions 2+ se conserve, et leur rapport final vaut K.
:::

## 🔄 Prévoir le sens d'évolution, relancer une pile

La pile fer-cadmium précédente est usée. On double, avec de l'eau, le volume de la solution de Cd²⁺.
La pile reste-t-elle au repos ?

::: propriete
**Sens spontané** — On compare Π à K pour l'équation associée :
- Π < K : E > 0, réaction directe ;
- Π = K : E = 0, équilibre ;
- Π > K : E < 0, réaction inverse.
:::

::: exemple La dilution du côté cadmium

1. Avant l'ajout, Π = K ≈ 21,5.
2. [Cd²⁺], au dénominateur de Π, est divisée par 2 : Π ≈ 43.
3. Π > K, donc E = 0,04 − 0,03 log 43 ≈ −0,009 V.
4. La pile débite de nouveau, dans le sens inverse : Cd + Fe²⁺ → Cd²⁺ + Fe, jusqu'à retrouver Π = K.

:::

::: piege
**Erreur : déduire le sens de la quantité d'ions présente.** « Il y a beaucoup plus de Fe²⁺ que de Cd²⁺, la réaction doit en consommer » : au repos, ce déséquilibre était déjà là. Seule la comparaison de Π à K décide.
:::

::: verifie À toi : ajouter un sel
On repart de la pile fer-cadmium usée et l'on dissout un peu de sulfate de cadmium dans son compartiment, sans variation de volume. Quel est le signe de E ?

---

[Cd²⁺] augmente, donc Π diminue et devient inférieure à K : E > 0, la réaction directe reprend.
:::

::: retenir
Π < K : direct ; Π > K : inverse ; toute modification qui change Π relance une pile usée.
:::

## 💨 L'électrode normale à hydrogène

La f.é.m. compare deux demi-piles : aucune n'a, seule, une tension mesurable.
Quelle demi-pile prendre comme référence commune ?

::: definition
**Électrode normale à hydrogène (E.N.H.)** — Demi-pile du couple H₃O⁺/H₂ dans les conditions standards : [H₃O⁺] = 1 mol·L⁻¹ et dihydrogène sous 1 atm (1,013·10⁵ Pa). Le conducteur électronique est une lame de **platine platiné**, qui ne réagit pas et fixe le gaz.
:::

::: figure L'électrode normale à hydrogène : le gaz arrive au contact du platine platiné plongé dans la solution acide
<svg viewBox="0 0 300 220"><title>Électrode normale à hydrogène</title><rect x="70" y="100" width="160" height="90" fill="#e2e8f0"/><path d="M69 70 V190 H231 V70" stroke="#0f172a" stroke-width="1.6" fill="none"/><rect x="128" y="30" width="44" height="130" rx="4" fill="none" stroke="#0f172a" stroke-width="1.4"/><line x1="150" y1="40" x2="150" y2="135" stroke="#475569" stroke-width="3"/><rect x="138" y="135" width="24" height="34" fill="#475569" stroke="#0f172a" stroke-width="1.4"/><line x1="196" y1="58" x2="172" y2="58" stroke="#0f172a" stroke-width="1.6"/><path d="M178 54 L172 58 L178 62" stroke="#0f172a" stroke-width="1.6" fill="none"/><text x="200" y="62" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₂ (1 atm)</text><text x="150" y="22" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fil de platine</text><line x1="190" y1="150" x2="164" y2="150" stroke="#0f172a" stroke-width="1.6"/><text x="194" y="142" text-anchor="start" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">platine</text><text x="194" y="154" text-anchor="start" font-size="9" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">platiné</text><text x="150" y="210" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₃O⁺ à 1 mol·L⁻¹</text></svg>
:::

::: exemple Écrire une pile avec la référence

1. On place l'E.N.H. à gauche et la demi-pile Cu²⁺/Cu à droite.
2. L'équation associée est H₂ + Cu²⁺ + 2 H₂O ⇄ 2 H₃O⁺ + Cu.
3. Deux électrons sont échangés : n = 2.
4. Π = [H₃O⁺]² / [Cu²⁺] ; l'E.N.H. imposant [H₃O⁺] = 1 mol·L⁻¹, Π = 1 / [Cu²⁺].

:::

::: piege
**Erreur : croire que le platine est le réducteur.** C'est la seule lame visible, on lui attribue donc l'oxydation. Il ne fait que conduire les électrons ; le réducteur du couple est H₂.
:::

::: verifie À toi : pourquoi pas une électrode « en hydrogène » ?
Pourquoi faut-il un autre matériau pour réaliser la demi-pile du couple H₃O⁺/H₂ ?

---

Le réducteur H₂ est un gaz : il ne peut pas former une électrode. Le platine conduit les électrons sans réagir.
:::

::: retenir
E.N.H. : platine platiné, H₂ sous 1 atm, [H₃O⁺] = 1 mol·L⁻¹.
:::

## 🎯 Le potentiel standard d'électrode

On relie l'E.N.H., à gauche, à une lame de cuivre dans des ions Cu²⁺ à 1 mol·L⁻¹, à droite : le voltmètre indique +0,34 V.
Que mesure-t-on ainsi ?

::: definition
**Potentiel standard d'électrode E°(Mⁿ⁺/M)** — F.é.m. de la pile formée par l'E.N.H. placée à **gauche** et la demi-pile Mⁿ⁺/M placée à droite, avec [Mⁿ⁺] = 1 mol·L⁻¹. Par suite, E°(H₃O⁺/H₂) = 0 V.
:::

La f.é.m. standard d'une pile quelconque se calcule à partir de ces valeurs :

E° = E°(droite) − E°(gauche)

::: exemple La pile plomb-cuivre

1. E°(Cu²⁺/Cu) = +0,34 V et E°(Pb²⁺/Pb) = −0,13 V.
2. Pour Pb | Pb²⁺ || Cu²⁺ | Cu : E° = 0,34 − (−0,13) = 0,47 V.
3. Dessinée dans l'autre sens, la même pile a E° = −0,47 V.
4. Avec l'E.N.H. à gauche et une solution de Cu²⁺ à 0,010 mol·L⁻¹ à droite, Π = 1 / 0,010 = 10² et E = 0,34 − 0,03 × 2 = 0,28 V.

:::

::: piege
**Erreur : soustraire « droite moins gauche » en perdant le signe d'un potentiel négatif.** 0,34 − (−0,13) vaut 0,47 V et non 0,21 V. Soustraire dans l'ordre gauche moins droite donne aussi une valeur fausse : le signe de E° est inversé.
:::

::: verifie À toi : retrouver un potentiel
La pile E.N.H. à gauche, argent dans Ag⁺ à 1 mol·L⁻¹ à droite, mesure +0,80 V. Que vaut E°(Ag⁺/Ag) ? Et la f.é.m. si l'on permute les deux demi-piles ?

---

E°(Ag⁺/Ag) = +0,80 V. Après permutation, la f.é.m. mesurée vaut −0,80 V.
:::

::: retenir
E°(couple) est la f.é.m. standard face à l'E.N.H. placée à gauche ; E°(pile) = E°(droite) − E°(gauche).
:::

## 🏆 Classer les oxydants et les réducteurs

On dispose des potentiels standards de nombreux couples.
Comment dire, sans monter de pile, quel oxydant est le plus fort ?

::: propriete
Plus E°(Mⁿ⁺/M) est élevé, plus l'oxydant Mⁿ⁺ est fort et plus le réducteur M est faible. Ce classement ne dépend pas des coefficients choisis pour écrire l'équation.
:::

::: figure Huit couples rangés par potentiel standard croissant de bas en haut (l'espacement n'est pas à l'échelle)
<svg viewBox="0 0 280 340"><title>Classement de huit couples selon leur potentiel standard à 25 °C</title><line x1="120" y1="14" x2="120" y2="330" stroke="#0f172a" stroke-width="1.8"/><path d="M115 22 L120 12 L125 22" stroke="#0f172a" stroke-width="1.6" fill="none"/><line x1="112" y1="34" x2="128" y2="34" stroke="#0f172a" stroke-width="2"/><text x="104" y="38" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Ag⁺/Ag</text><text x="136" y="38" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+0,80 V</text><line x1="112" y1="74" x2="128" y2="74" stroke="#0f172a" stroke-width="2"/><text x="104" y="78" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu²⁺/Cu</text><text x="136" y="78" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+0,34 V</text><line x1="112" y1="112" x2="128" y2="112" stroke="#b45309" stroke-width="2"/><text x="104" y="116" text-anchor="end" font-size="10" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">H₃O⁺/H₂</text><text x="136" y="116" text-anchor="start" font-size="10" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">0,00 V</text><line x1="112" y1="146" x2="128" y2="146" stroke="#0f172a" stroke-width="2"/><text x="104" y="150" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Pb²⁺/Pb</text><text x="136" y="150" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,13 V</text><line x1="112" y1="172" x2="128" y2="172" stroke="#0f172a" stroke-width="2"/><text x="104" y="176" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Sn²⁺/Sn</text><text x="136" y="176" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,14 V</text><line x1="112" y1="208" x2="128" y2="208" stroke="#0f172a" stroke-width="2"/><text x="104" y="212" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe²⁺/Fe</text><text x="136" y="212" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,44 V</text><line x1="112" y1="246" x2="128" y2="246" stroke="#0f172a" stroke-width="2"/><text x="104" y="250" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn²⁺/Zn</text><text x="136" y="250" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−0,76 V</text><line x1="112" y1="312" x2="128" y2="312" stroke="#0f172a" stroke-width="2"/><text x="104" y="316" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Al³⁺/Al</text><text x="136" y="316" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−1,66 V</text><text x="206" y="40" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">oxydant</text><text x="206" y="53" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">plus fort</text><text x="206" y="300" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">réducteur</text><text x="206" y="313" text-anchor="start" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">plus fort</text></svg>
:::

::: exemple Comparer le zinc et le fer

1. E°(Fe²⁺/Fe) = −0,44 V est plus élevé que E°(Zn²⁺/Zn) = −0,76 V.
2. Fe²⁺ est donc un oxydant plus fort que Zn²⁺, et Zn un réducteur plus fort que Fe.
3. Pour Zn | Zn²⁺ || Fe²⁺ | Fe, E° = −0,44 − (−0,76) = 0,32 V > 0 : K > 1.
4. Les deux potentiels sont négatifs : H₃O⁺, à 0 V, est un oxydant plus fort que les deux ions.

:::

::: piege
**Erreur : conclure qu'une réaction possible est forcément observée.** Le classement dit quel sens est spontané, pas sa vitesse : certaines réactions sont si lentes qu'on ne voit rien (équilibre métastable).
:::

::: verifie À toi : plomb et argent
Lequel des métaux Pb et Ag est le meilleur réducteur ?

---

E°(Pb²⁺/Pb) = −0,13 V est plus petit que E°(Ag⁺/Ag) = +0,80 V : le plomb est le meilleur réducteur.
:::

::: retenir
E° élevé : oxydant fort, réducteur conjugué faible ; une pile de f.é.m. standard positive a l'oxydant le plus fort à droite.
:::

> 🏆 D'une f.é.m. standard tu tires une constante, d'une constante l'état final, et d'un tableau le sens des réactions.
