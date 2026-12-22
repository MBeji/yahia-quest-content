# 🛡️ Corrosion des métaux — sauver le fer avant la rouille

> 💡 «Un portail, une carrosserie, une boîte de conserve : l'air et l'eau les attaquent sans bruit. Le technicien doit savoir pourquoi, et comment les en empêcher.»

Ce chapitre réutilise tout ce qui précède : les demi-équations, la classification électrochimique (Mg, Al, Mn, Zn, Fe, Ni, Pb, Cu, Ag, pouvoir réducteur décroissant) et les relations n = m / M et n = V / V_M. Huit notions mènent de l'observation d'un métal terni au choix d'une protection.

## 🔍 La corrosion : un métal qui change à l'air

Dans un vieux grenier, une bassine en cuivre est devenue verdâtre, une gouttière en zinc est gris foncé et une chaîne en fer est couverte d'une croûte marron.
Ces métaux sont-ils seulement sales, ou ont-ils été transformés ?

::: definition
**Corrosion** — Transformation chimique destructrice qu'exerce, à froid, le milieu ambiant (air, humidité) sur un métal.
:::

Frotter un côté de l'échantillon au papier abrasif (on dit qu'on le **décape**) fait réapparaître le métal sous la couche formée.

| métal     | aspect à l'air            | après décapage         | produit formé                                              |
| --------- | ------------------------- | ---------------------- | ---------------------------------------------------------- |
| cuivre    | terne, vert-de-gris       | rouge brique brillant  | oxyde de cuivre CuO et hydroxycarbonate de cuivre          |
| zinc      | terne, gris foncé         | gris bleuâtre brillant | oxyde de zinc                                              |
| aluminium | terne, gris               | gris brillant          | oxyde d'aluminium Al₂O₃ (**alumine**)                      |
| fer       | marron, couvert de rouille | gris métallique (si toute la rouille est ôtée) | hydroxyde de fer (III) et oxyde de fer (III) hydraté       |

Chaque ligne relie un aspect à une substance nouvelle : la couche n'est pas une poussière posée sur le métal, elle contient des atomes du métal lui-même.

::: exemple Reconnaître un métal gris sous sa couche
Un bloc gris et terne, décapé, devient gris brillant. Il pèse 27,0 g pour un volume de 10,0 cm³.

1. La masse volumique vaut ρ = m / V, car elle ne dépend pas de la taille du bloc : ρ = 27,0 / 10,0 = 2,70 g·cm⁻³.
2. Parmi les métaux du tableau qui sont gris avant et après décapage, on compare : l'aluminium a ρ = 2,7 g·cm⁻³ et le zinc 7,14 g·cm⁻³.
3. Le bloc est donc en aluminium, et sa couche terne est de l'alumine.

:::

::: piege
**Erreur : croire que l'aluminium ne réagit pas avec l'air, parce qu'il ne rouille pas.** On ne voit ni croûte ni trous, et « rouiller » ne se dit que du fer. Or l'aluminium s'oxyde bel et bien, selon 4 Al + 3 O₂ → 2 Al₂O₃ : il se couvre d'une fine couche d'alumine, qui le ternit.
:::

::: propriete
Laissés à l'air libre, les métaux usuels comme le cuivre, le zinc, l'aluminium et le fer subissent une **corrosion**. Chacun donne ses propres produits. Le vert-de-gris est toxique : une casserole en cuivre se décape avant usage.
:::

::: verifie
Un autre bloc gris et terne pèse 71,4 g pour 10,0 cm³. De quel métal du tableau s'agit-il, et quel produit le ternit ?

---

ρ = 71,4 / 10,0 = 7,14 g·cm⁻³ : c'est la masse volumique du zinc. Il est terni par une couche d'oxyde de zinc.
:::

::: retenir
La corrosion est la transformation chimique, à froid, d'un métal par le milieu qui l'entoure.
:::

## 🧱 Couche protectrice ou rouille qui ronge

Deux objets restent dix ans dehors : un cadre de fenêtre en aluminium et une barre de fer de même taille. Le cadre est seulement terni, la barre est rongée.
Pourquoi la corrosion s'arrête-t-elle sur l'un et pas sur l'autre ?

::: definition
**Corrosion superficielle** — La couche formée reste compacte et **imperméable** : elle isole le métal qui est dessous. **Corrosion en profondeur** — La couche est **poreuse** : l'air et l'eau la traversent et l'attaque continue.
:::

::: figure L'alumine arrête l'air et l'eau en surface ; la rouille les laisse passer jusqu'au fer
<svg viewBox="0 0 340 205"><title>Couche d'alumine compacte sur l'aluminium et rouille poreuse sur le fer</title>
<rect x="20" y="100" width="130" height="60" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<rect x="20" y="90" width="130" height="10" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.4"/>
<rect x="190" y="100" width="130" height="60" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<rect x="190" y="82" width="24" height="24" fill="#b45309" stroke="#0f172a" stroke-width="1.4"/>
<rect x="218" y="78" width="20" height="34" fill="#b45309" stroke="#0f172a" stroke-width="1.4"/>
<rect x="242" y="84" width="10" height="20" fill="#b45309" stroke="#0f172a" stroke-width="1.4"/>
<rect x="264" y="80" width="28" height="40" fill="#b45309" stroke="#0f172a" stroke-width="1.4"/>
<rect x="296" y="84" width="24" height="22" fill="#b45309" stroke="#0f172a" stroke-width="1.4"/>
<path d="M85 30 V82 M85 82 L80 72 M85 82 L90 72" stroke="#0369a1" stroke-width="2.2" fill="none"/>
<path d="M76 82 H94" stroke="#0f172a" stroke-width="2.5" fill="none"/>
<path d="M258 30 V118 M258 118 L253 108 M258 118 L263 108" stroke="#0369a1" stroke-width="2.2" fill="none"/>
<text x="85" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O₂, eau</text>
<text x="255" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O₂, eau</text>
<text x="85" y="178" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Al sous l'alumine</text>
<text x="255" y="178" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe sous la rouille</text>
<text x="85" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">attaque arrêtée en surface</text>
<text x="255" y="196" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">attaque qui s'enfonce</text>
</svg>
:::

Sur la figure, la flèche s'arrête sur l'alumine mais traverse les interstices de la rouille : c'est la porosité, et non l'épaisseur, qui décide.

::: exemple Deux carrosseries après un accrochage
La peinture est arrachée sur la voiture V1, en aluminium, et sur la voiture V2, en acier (alliage de fer et de carbone). Personne ne repeint pendant des mois.

1. Sur V1, le métal nu s'oxyde en alumine, couche imperméable : l'attaque reste à la surface.
2. Sur V2, le fer de l'acier rouille et la rouille est poreuse : l'attaque descend, et s'étend sous la peinture voisine.
3. La carrosserie de V2 risque de se trouer ; celle de V1 perd surtout son éclat.

:::

::: piege
**Erreur : laisser la rouille en place pour qu'elle protège le fer, comme l'alumine protège l'aluminium.** Les deux sont des couches formées à l'air, d'où la confusion. Mais la rouille est poreuse : elle ne barre pas le passage, et le fer peut disparaître entièrement, quelle que soit son épaisseur.
:::

::: propriete
**À l'air**, sur le **zinc**, l'**aluminium** et le **cuivre**, la corrosion reste superficielle : leur couche d'oxyde fait office de revêtement. Sur le **fer**, elle peut détruire toute la pièce : le fer doit être protégé.
:::

::: verifie
Une gouttière en zinc est devenue gris foncé. Faut-il la peindre pour l'empêcher de se trouer ?

---

Non, pas pour cela : la couche d'oxyde de zinc reste en surface et protège le métal situé dessous.
:::

::: retenir
Une couche imperméable arrête la corrosion, une couche poreuse comme la rouille la laisse continuer.
:::

## 💧 Ce qu'il faut pour que le fer rouille

Une bicyclette reste intacte dans un local sec, rouille sur un balcon humide et se ronge bien plus vite près de la mer.
Quels sont les responsables, et quel rôle joue le sel ?

::: definition
**Facteur de corrosion** — Condition du milieu qui permet la corrosion ou la rend plus rapide.
:::

On place un clou de fer dans cinq tubes et l'on attend quelques dizaines d'heures. L'eau bouillie a perdu son dioxygène dissous ; la couche d'huile l'empêche d'en reprendre.

::: figure La rouille augmente du tube (b) au tube (d) et manque dans les tubes (a) et (e)
<svg viewBox="0 0 340 184"><title>Cinq clous de fer placés dans cinq milieux différents après quelques dizaines d'heures</title>
<path d="M22 30 V126 Q22 140 38 140 Q54 140 54 126 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="35" y="66" width="6" height="68" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<text x="38" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(a)</text>
<text x="38" y="160" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">air sec</text>
<rect x="89" y="90" width="30" height="45" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M88 30 V126 Q88 140 104 140 Q120 140 120 126 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="101" y="66" width="6" height="68" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<circle cx="101" cy="128" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="107" cy="120" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="101" cy="112" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<text x="104" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(b)</text>
<text x="104" y="160" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">eau</text>
<text x="104" y="174" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+ air</text>
<rect x="155" y="90" width="30" height="45" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M154 30 V126 Q154 140 170 140 Q186 140 186 126 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="167" y="66" width="6" height="68" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<circle cx="167" cy="128" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="173" cy="120" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="167" cy="112" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="173" cy="104" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="167" cy="96" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<text x="170" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(c)</text>
<text x="170" y="160" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O₂ + eau</text>
<rect x="221" y="90" width="30" height="45" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M220 30 V126 Q220 140 236 140 Q252 140 252 126 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="233" y="66" width="6" height="68" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<circle cx="233" cy="128" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="239" cy="120" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="233" cy="112" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="239" cy="104" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="233" cy="96" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="239" cy="128" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="233" cy="120" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="239" cy="112" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="233" cy="104" r="3.4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<text x="236" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(d)</text>
<text x="236" y="160" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">eau salée</text>
<text x="236" y="174" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+ air</text>
<rect x="287" y="70" width="30" height="65" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<rect x="287" y="56" width="30" height="14" fill="#fde68a" stroke="none" stroke-width="1.4"/>
<path d="M286 30 V126 Q286 140 302 140 Q318 140 318 126 V30" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="299" y="66" width="6" height="68" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<text x="302" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(e)</text>
<text x="302" y="160" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">eau bouillie</text>
<text x="302" y="174" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+ huile</text>
</svg>
:::

La quantité de points bruns sur chaque clou traduit la quantité de rouille : presque nulle en (a) et (e), croissante de (b) à (d).

::: exemple Lire les tubes deux à deux
1. (a) et (b) ne diffèrent que par l'eau : sans elle, l'air sec est pratiquement sans action à froid.
2. (b) et (e) montrent le rôle de l'autre réactif : avec de l'eau mais sans dioxygène, le clou ne rouille pratiquement pas.
3. (c) donne plus de rouille que (b) : le dioxygène pur remplace l'air, ce qui confirme que c'est lui qui agit dans l'air.
4. (d) en donne le plus : le sel apporte des ions, qui accélèrent la corrosion.

:::

::: piege
**Erreur : dire que le sel fait rouiller le fer, même à sec.** Au bord de la mer tout rouille vite, et l'on accuse le sel. Or le sel n'est pas un réactif de la rouille : sans eau ou sans dioxygène il ne se passe pratiquement rien. Il **accélère** une corrosion que ces deux réactifs rendent possible.
:::

::: propriete
La corrosion du fer demande la présence **simultanée** du dioxygène et de l'eau. Un milieu **ionique** (eau salée) l'accélère.
:::

::: verifie
On refait le tube (e) sans la couche d'huile, et on le laisse ouvert plusieurs jours. Le clou reste-t-il intact ?

---

Non : le dioxygène de l'air se redissout dans l'eau. L'eau et le dioxygène sont alors réunis, et le clou rouille.
:::

::: retenir
Le fer rouille quand l'eau et le dioxygène sont réunis, et plus vite en présence d'ions.
:::

## ⚡ La rouille, une oxydoréduction lente

Sous une goutte d'eau restée sur une tôle, des taches brunes apparaissent peu à peu.
Qui cède des électrons, qui les reçoit, et comment arrive-t-on à la rouille ?

::: definition
**Corrosion du fer** — Réaction d'oxydoréduction lente, à froid, entre le fer et le dioxygène en présence d'eau ; elle met en jeu les couples **Fe²⁺/Fe** et **O₂/OH⁻**.
:::

::: figure Le fer passe dans l'eau à l'état de Fe²⁺ et le dioxygène, avec l'eau, devient OH⁻
<svg viewBox="0 0 340 200"><title>Goutte d'eau sur du fer : des ions Fe²⁺ passent dans l'eau et le dioxygène reçoit les électrons</title>
<rect x="10" y="130" width="320" height="50" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<path d="M60 130 Q170 20 280 130 Z" stroke="#0369a1" stroke-width="1.6" fill="#e0f2fe"/>
<text x="40" y="168" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">fer</text>
<text x="122" y="114" text-anchor="middle" font-size="13" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe²⁺</text>
<path d="M122 144 V120 M122 120 L117 129 M122 120 L127 129" stroke="#0f6e56" stroke-width="2.2" fill="none"/>
<text x="170" y="30" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">O₂ de l'air</text>
<path d="M170 38 V84 M170 84 L165 74 M170 84 L175 74" stroke="#0f172a" stroke-width="2.2" fill="none"/>
<text x="220" y="112" text-anchor="middle" font-size="13" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">OH⁻</text>
<path d="M112 150 Q170 185 222 142" stroke="#d97706" stroke-width="2.4" fill="none"/>
<path d="M222 142 L209 145 M222 142 L219 155" stroke="#d97706" stroke-width="2.4" fill="none"/>
<text x="170" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">les électrons passent par le métal</text>
</svg>
:::

La flèche orange est le transfert d'électrons : ils quittent les atomes de fer et arrivent au dioxygène, réduit en ions OH⁻.

::: exemple Construire l'équation de la rouille
1. Le fer cède des électrons, c'est le réducteur : Fe → Fe²⁺ + 2 e⁻.
2. Le dioxygène les capte, c'est l'oxydant : O₂ + 2 H₂O + 4 e⁻ → 4 OH⁻.
3. On double la première demi-équation pour échanger 4 e⁻, puis Fe²⁺ et OH⁻ précipitent : (1) 2 Fe + O₂ + 2 H₂O → 2 Fe(OH)₂.
4. L'hydroxyde de fer (II) est vite oxydé par le dioxygène : (2) 4 Fe(OH)₂ + O₂ + 2 H₂O → 4 Fe(OH)₃.
5. On double (1) et on ajoute (2) ; Fe(OH)₂ disparaît : **4 Fe + 3 O₂ + 6 H₂O → 4 Fe(OH)₃**.

:::

L'hydroxyde de fer (III) se transforme ensuite, entre autres produits, en oxyde de fer (III) hydraté :

$$ 2 Fe(OH)₃ → Fe₂O₃.3H₂O $$

La rouille est un mélange complexe d'oxydes et d'hydroxydes de fer. Trois indices permettent de suivre la réaction : la phénolphtaléine **rosit** là où se forment les ions OH⁻, les ions Fe²⁺ donnent à l'eau un **vert pâle**, les ions Fe³⁺ une teinte **rouille**.

::: piege
**Erreur : faire du fer l'oxydant parce que la rouille est un « oxyde de fer ».** Les mots se ressemblent. Le fer **cède** des électrons : il est le réducteur et il s'oxyde. L'oxydant est le dioxygène, qui les capte.
:::

::: propriete
Dans la corrosion du fer à l'air humide, le fer est le réducteur et le dioxygène l'oxydant. Le bilan jusqu'à l'hydroxyde de fer (III) est 4 Fe + 3 O₂ + 6 H₂O → 4 Fe(OH)₃.
:::

::: verifie
Dans l'équation (2), quel élément fournit des électrons au dioxygène ?

---

Le fer : il passe de Fe(OH)₂, où il est au n.o. +II, à Fe(OH)₃, où il est au n.o. +III. Il s'oxyde donc une seconde fois.
:::

::: retenir
La rouille résulte de l'oxydation lente du fer par le dioxygène en présence d'eau.
:::

## ⚖️ Peser la rouille

Une pièce en fer a perdu une partie de son métal sous forme de rouille, que l'on a grattée et recueillie.
Quelle masse de rouille correspond à une masse donnée de fer ?

::: definition
**Bilan de matière de la rouille** — Tous les atomes de fer disparus se retrouvent dans le produit : on passe de l'un à l'autre par les coefficients, puis par les masses molaires.
:::

Données pour la section : M(H) = 1, M(O) = 16, M(Fe) = 56 g·mol⁻¹.

| espèce     | atomes de fer par formule | masse molaire (g·mol⁻¹) |
| ---------- | ------------------------- | ----------------------- |
| Fe         | 1                         | 56                      |
| Fe(OH)₃    | 1                         | 107                     |
| Fe₂O₃.3H₂O | 2                         | 214                     |

La deuxième colonne donne le lien entre les quantités de matière : deux moles de fer fournissent une seule mole d'oxyde hydraté.

::: exemple De 11,2 g de fer à l'oxyde hydraté
1. On convertit en quantité de matière, seule comparable d'une espèce à l'autre : n(Fe) = 11,2 / 56 = 0,200 mol.
2. Chaque formule Fe₂O₃.3H₂O contient 2 Fe : n(oxyde) = 0,200 / 2 = 0,100 mol.
3. On revient à la masse : m = 0,100 × 214 = 21,4 g.

:::

::: piege
**Erreur : annoncer 11,2 g de rouille pour 11,2 g de fer oxydé.** « Le fer devient rouille » laisse croire que la masse se conserve sur le seul fer. Or la rouille contient en plus de l'oxygène et de l'hydrogène venus du dioxygène et de l'eau : elle pèse davantage que le fer qu'elle renferme.
:::

::: propriete
Masse de rouille = quantité de produit × sa masse molaire, avec les molécules d'eau comprises. Pour le dioxygène, on lit les coefficients : 4 mol de Fe consomment 3 mol de O₂, donc n(O₂) = 3 × n(Fe) / 4. La masse totale des réactifs, fer, dioxygène et eau, se retrouve dans les produits.
:::

::: verifie
Quelle masse de Fe(OH)₃ obtient-on à partir de 2,80 g de fer ?

---

n(Fe) = 2,80 / 56 = 0,0500 mol. Un Fe par formule, donc n(Fe(OH)₃) = 0,0500 mol et m = 0,0500 × 107 = 5,35 g.
:::

::: retenir
On passe du fer à la rouille par les moles, en comptant les atomes de fer de la formule.
:::

## 🎨 Le revêtement passif : isoler le métal

Un artisan termine un portail en fer forgé qui passera sa vie sous la pluie.
Comment empêcher le dioxygène et l'eau d'atteindre le métal ?

::: definition
**Revêtement passif** — Couche d'une substance non métallique (peinture, vernis, émail, film plastique) qui recouvre le métal et le sépare du milieu corrosif.
:::

::: figure Seul le clou nu fait rosir la phénolphtaléine et donne de la rouille
<svg viewBox="0 0 340 195"><title>Clou peint et clou nu dans de l'eau salée avec de la phénolphtaléine</title>
<rect x="31" y="70" width="118" height="90" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M30 50 V160 H150 V50" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="191" y="70" width="118" height="90" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M190 50 V160 H310 V50" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="80" y="35" width="20" height="110" fill="#dc2626" stroke="#0f172a" stroke-width="1.4"/>
<rect x="84" y="39" width="12" height="102" fill="#64748b" stroke="none" stroke-width="1.4"/>
<rect x="244" y="35" width="12" height="110" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<circle cx="236" cy="128" r="5" fill="#f472b6" stroke="none" stroke-width="1.2"/>
<circle cx="266" cy="118" r="5" fill="#f472b6" stroke="none" stroke-width="1.2"/>
<circle cx="232" cy="104" r="5" fill="#f472b6" stroke="none" stroke-width="1.2"/>
<circle cx="268" cy="142" r="5" fill="#f472b6" stroke="none" stroke-width="1.2"/>
<circle cx="236" cy="146" r="5" fill="#f472b6" stroke="none" stroke-width="1.2"/>
<circle cx="264" cy="96" r="5" fill="#f472b6" stroke="none" stroke-width="1.2"/>
<circle cx="214" cy="155" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="226" cy="154" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="240" cy="156" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="262" cy="155" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="276" cy="154" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<text x="90" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">clou peint</text>
<text x="250" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">clou nu</text>
<text x="90" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">rien ne change</text>
<text x="250" y="182" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">rose, puis rouille</text>
</svg>
:::

La couche rouge de la figure est la peinture : elle ne réagit pas, elle barre seulement le passage.

::: exemple Interpréter les deux béchers
Les deux clous trempent dans de l'eau salée additionnée de phénolphtaléine.

1. Autour du clou peint, rien ne change : le métal n'est touché ni par l'eau ni par le dioxygène.
2. Autour du clou nu, le rose apparaît : des ions OH⁻ se forment, par réduction du dioxygène dissous.
3. La solution verdit ensuite : des ions Fe²⁺ apparaissent, par oxydation du fer.
4. Elle jaunit enfin et un dépôt de rouille se forme : Fe²⁺ s'oxyde en Fe³⁺.

:::

::: piege
**Erreur : croire que la peinture s'oxyde à la place du fer, et qu'un portail rayé reste donc protégé.** La peinture ne réagit pas, elle isole seulement. Une fissure ou une rayure met le fer à nu ; la rouille y commence et peut progresser sous la peinture. Il faut retoucher.
:::

::: methode
Décaper et nettoyer la surface, appliquer le revêtement partout, puis surveiller : un défaut du film est une source de corrosion.
:::

::: verifie
Un émail de cuisinière éclate sous un choc, et le métal dessous est en fer. Que se passe-t-il à cet endroit en milieu humide ?

---

Le film est interrompu : le fer nu est au contact de l'eau et du dioxygène, il rouille à cet endroit.
:::

::: retenir
Un revêtement passif protège en isolant, et seulement tant qu'il reste continu.
:::

## 🔗 Deux métaux en contact : lequel est attaqué ?

Dans un atelier, une pièce en fer touche une pièce d'un autre métal, et les deux sont mouillées.
Le fer sera-t-il attaqué plus, moins, ou pas du tout ?

::: definition
**Contact de deux métaux en milieu corrosif** — Deux métaux reliés et plongés dans un même milieu : des électrons peuvent passer de l'un à l'autre, et un seul des deux est attaqué en priorité.
:::

::: figure Avec le zinc, le fer reste intact ; avec le cuivre, c'est le fer qui rouille
<svg viewBox="0 0 340 200"><title>Lames de fer et de zinc puis de fer et de cuivre reliées par un milliampèremètre dans de l'eau salée</title>
<rect x="21" y="100" width="128" height="70" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M20 80 V170 H150 V80" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="48" y="65" width="14" height="90" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<rect x="108" y="65" width="14" height="90" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.4"/>
<path d="M55 65 V35 H72 M98 35 H115 V65" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="85" cy="35" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
<text x="85" y="39" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">mA</text>
<text x="36" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<text x="134" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn</text>
<rect x="191" y="100" width="128" height="70" fill="#e0f2fe" stroke="none" stroke-width="1.4"/>
<path d="M190 80 V170 H320 V80" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<rect x="218" y="65" width="14" height="90" fill="#64748b" stroke="#0f172a" stroke-width="1.4"/>
<rect x="278" y="65" width="14" height="90" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/>
<path d="M225 65 V35 H242 M268 35 H285 V65" stroke="#0f172a" stroke-width="1.6" fill="none"/>
<circle cx="255" cy="35" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="1.2"/>
<text x="255" y="39" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">mA</text>
<circle cx="210" cy="120" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="240" cy="135" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="212" cy="148" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="242" cy="112" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<circle cx="238" cy="155" r="4" fill="#b45309" stroke="none" stroke-width="1.2"/>
<text x="206" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<text x="304" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Cu</text>
<text x="85" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(A) Zn attaqué</text>
<text x="255" y="190" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">(B) Fe attaqué</text>
</svg>
:::

Le milliampèremètre signale un courant dans les deux montages : des électrons circulent bien entre les lames.

::: exemple Zinc puis cuivre
1. Sur la classification, Zn est avant Fe : le zinc est le plus réducteur, il s'oxyde (Zn → Zn²⁺ + 2 e⁻) et le fer reste intact.
2. Cu est après Fe : le fer est cette fois le plus réducteur, c'est lui qui s'oxyde et sa solution brunit avec le temps.
3. Le même fer est donc corrodé ou non selon son voisin.

:::

::: piege
**Erreur : croire que le métal le moins réducteur est attaqué, parce qu'il serait « le plus faible ».** C'est le contraire : le métal qui cède le plus facilement ses électrons, donc le plus réducteur, est celui qui disparaît. L'autre est protégé.
:::

::: propriete
Quand deux métaux sont en contact dans un même milieu corrosif, c'est le **plus réducteur** qui s'oxyde.
:::

::: verifie
Une lame de fer est reliée à une lame de plomb dans de l'eau salée. Laquelle est corrodée ?

---

La lame de fer : Fe est avant Pb sur la classification, il est plus réducteur et s'oxyde ; le plomb reste intact.
:::

::: retenir
De deux métaux en contact dans l'eau, le plus réducteur est corrodé et protège l'autre.
:::

## 🏭 Revêtement métallique : que se passe-t-il s'il est rayé ?

Un seau, une boîte de conserve et un pare-chocs sont en fer ou en acier, mais chacun porte une mince couche d'un autre métal.
La protection tient-elle encore quand cette couche est rayée ?

::: definition
**Revêtement métallique** — Mince couche d'un autre métal déposée sur le métal à protéger : **galvanisation** (zinc), **étamage** (étain), **chromage** (chrome). La galvanisation se fait par exemple par immersion dans un bain de zinc fondu.
:::

::: figure Rayé, le zinc est consommé à la place du fer ; le cuivre, lui, laisse le fer se creuser
<svg viewBox="0 0 340 165"><title>Coupe de deux revêtements rayés : le zinc disparaît à la place du fer, le cuivre laisse le fer se creuser</title>
<rect x="15" y="90" width="140" height="45" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<rect x="15" y="74" width="62" height="16" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.4"/>
<rect x="93" y="74" width="62" height="16" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.4"/>
<rect x="185" y="90" width="140" height="45" fill="#94a3b8" stroke="#0f172a" stroke-width="1.4"/>
<rect x="185" y="74" width="62" height="16" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/>
<rect x="263" y="74" width="62" height="16" fill="#d97706" stroke="#0f172a" stroke-width="1.4"/>
<path d="M255 90 L266 90 L255 112 L244 90 Z" stroke="#0f172a" stroke-width="1.2" fill="#b45309"/>
<circle cx="72" cy="80" r="3.5" fill="#0f6e56" stroke="none" stroke-width="1.2"/>
<circle cx="98" cy="82" r="3.5" fill="#0f6e56" stroke="none" stroke-width="1.2"/>
<circle cx="70" cy="70" r="3.5" fill="#0f6e56" stroke="none" stroke-width="1.2"/>
<circle cx="100" cy="71" r="3.5" fill="#0f6e56" stroke="none" stroke-width="1.2"/>
<text x="85" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">zinc rayé</text>
<text x="255" y="30" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">cuivre rayé</text>
<text x="85" y="55" text-anchor="middle" font-size="10" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Zn s'use</text>
<text x="255" y="55" text-anchor="middle" font-size="10" font-weight="700" fill="#9a3412" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe s'use</text>
<text x="85" y="120" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<text x="215" y="120" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">Fe</text>
<text x="85" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">le fer reste intact</text>
<text x="255" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">le fer se creuse</text>
</svg>
:::

Les points verts de la figure sont les ions Zn²⁺ qui quittent le revêtement ; le creux brun, à droite, est le fer perdu.

::: exemple Deux seaux rayés sous la pluie
Un seau en fer galvanisé et un seau en fer étamé sont rayés jusqu'au métal. L'étain est moins réducteur que le fer.

1. La rayure met en contact les deux métaux et l'eau : on applique la règle du plus réducteur.
2. Seau galvanisé : le zinc est plus réducteur, il s'oxyde ; le fer reste protégé tant qu'il reste du zinc.
3. Seau étamé : le fer est plus réducteur que l'étain, il rouille à la rayure.

:::

::: piege
**Erreur : penser que tout revêtement métallique rayé a perdu son rôle.** C'est vrai pour la peinture, et l'on étend l'idée aux métaux. Un métal **plus réducteur** que le fer le protège encore : il est oxydé à sa place. Seul un métal **moins réducteur** exige une couche continue.
:::

::: propriete
Métal de revêtement plus réducteur que le fer (zinc) : protection même discontinue. Métal moins réducteur (étain, cuivre, nickel) : protection seulement si la couche est continue. Le chrome, plus réducteur que le fer, se couvre d'une fine couche d'oxyde : son attaque reste superficielle. On peut aussi changer le métal lui-même : certains **alliages**, comme l'**acier inoxydable**, résistent bien à la corrosion.
:::

::: verifie
Un clou en fer cuivré est rayé puis laissé dans l'eau. Le cuivre le protège-t-il encore ?

---

Non : le cuivre est moins réducteur que le fer. À la rayure, le fer est attaqué.
:::

::: retenir
Rayé, un revêtement de zinc protège encore le fer, un revêtement d'un métal moins réducteur ne le protège plus.
:::

> 🏆 Tu sais maintenant lire une tache de rouille comme un transfert d'électrons, et choisir la bonne armure pour le fer.
