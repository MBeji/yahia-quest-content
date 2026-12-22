# ⚗️ Étude de quelques réactions d'oxydoréduction — compter les électrons même quand ils se cachent

> 💡 «Un ion montre sa charge ; dans une molécule, c'est le nombre d'oxydation qui la révèle.»

Dans un haut fourneau, un gaz arrache le fer à son minerai sans qu'une goutte d'eau intervienne et sans qu'aucun ion ne se promène en solution. Est-ce encore de l'oxydoréduction ? Huit notions permettent de répondre et d'écrire l'équation. On suppose acquis : la demi-équation, le couple redox, l'équation bilan et la liaison covalente.

## 🔥 Voie sèche et voie humide

Un fragment de sodium qui commence à brûler est plongé dans un flacon sec de dichlore : il flambe avec une flamme jaune et une fumée blanche apparaît. Une lame de fer plongée dans du sulfate de cuivre rougit sans flamme.
Les deux expériences échangent des électrons. Qu'est-ce qui les sépare ?

::: definition
**Voie sèche** — Une réaction d'oxydoréduction qui se fait en l'absence d'eau.
**Voie humide** — Une réaction d'oxydoréduction qui se fait en milieu aqueux.
:::

::: figure À gauche le flacon sec de dichlore, à droite le bécher de solution : seul le bécher contient de l'eau
<svg viewBox="0 0 340 190"><title>Un flacon sec et un bécher de solution aqueuse</title>
<path d="M60 50 V68 L35 95 V150 H135 V95 L110 68 V50 Z" fill="#fef3c7" stroke="#0f172a" stroke-width="2"/>
<path d="M85 20 V125" fill="none" stroke="#0f172a" stroke-width="3"/>
<circle cx="85" cy="128" r="9" fill="#f59e0b" stroke="#0f172a" stroke-width="2"/>
<circle cx="65" cy="100" r="7" fill="#94a3b8" opacity="0.6"/><circle cx="108" cy="108" r="9" fill="#94a3b8" opacity="0.6"/>
<text x="85" y="175" text-anchor="middle" font-size="13" fill="#0f172a">Na + Cl₂ (sec)</text>
<path d="M210 60 V150 H300 V60" fill="none" stroke="#0f172a" stroke-width="2"/>
<rect x="212" y="90" width="86" height="58" fill="#60a5fa" opacity="0.45"/>
<path d="M255 30 V135" fill="none" stroke="#475569" stroke-width="8"/>
<text x="255" y="175" text-anchor="middle" font-size="13" fill="#0f172a">Fe + Cu²⁺ (aq)</text>
</svg>
:::

Le flacon de gauche ne contient que des réactifs secs ; dans celui de droite, les ions Cu²⁺ nagent dans l'eau.

::: exemple Classer les deux expériences

1. Sodium et dichlore : 2 Na (sd) + Cl₂ (g) → 2 NaCl (sd). Aucune eau n'intervient : voie sèche.
2. Le solide NaCl est formé d'ions Na⁺ et Cl⁻ : chaque Na a cédé un électron, chaque Cl₂ en a capté deux.
3. Fer et cuivre : Cu²⁺ + Fe (sd) → Cu (sd) + Fe²⁺. Les ions sont dissous dans l'eau : voie humide.
4. Le charbon incandescent qui brûle dans le dioxygène, C (sd) + O₂ (g) → CO₂ (g), est aussi une réaction par voie sèche.

:::

::: piege
**Erreur : appeler « voie sèche » toute réaction qui met un solide en jeu.** La lame de fer est bien solide, d'où la tentation. Mais le critère est l'eau : Cu²⁺ + Fe (sd) se fait en solution, donc par voie humide.
:::

::: propriete
**Le critère** — On regarde le milieu, jamais l'état d'un seul réactif.
Cas limite : un gaz qui barbote dans une solution réagit par voie humide, même si le gaz était sec au départ.
:::

::: verifie À toi : le ruban de magnésium
Un ruban de magnésium brûle dans l'air et laisse une poudre blanche d'oxyde MgO, formée d'ions Mg²⁺ et O²⁻. Quelle voie ? Qui cède des électrons ?

---

Aucune eau : voie sèche. Chaque atome Mg devient Mg²⁺, il a cédé deux électrons ; le dioxygène les a captés.
:::

::: retenir
Voie sèche : sans eau ; voie humide : en milieu aqueux.
:::

## 🔢 Le nombre d'oxydation

Le dioxyde de carbone formé par le charbon n'a pas d'ions : ses atomes sont liés par des liaisons covalentes, des électrons partagés. Aucun électron n'est passé entièrement d'un atome à un autre.
Comment dire alors qui a « perdu » et qui a « gagné » ?

::: definition
**Nombre d'oxydation** (n.o.) — Charge, en charges élémentaires, qui resterait sur un atome si l'on coupait fictivement toutes les liaisons en donnant les électrons de chaque liaison à l'atome le plus électronégatif. Entre atomes identiques, la coupure est symétrique. On l'écrit en chiffres romains.
:::

L'électronégativité est l'aptitude à attirer les électrons d'une liaison. Pour H, Cl et O, elle croît dans l'ordre H, Cl, O.

::: figure L'acide hypochloreux HClO : chaque trait en pointillés coupe une liaison du côté qui perd le doublet, l'oxygène garde les deux
<svg viewBox="0 0 320 170"><title>Coupure fictive des liaisons de HClO</title>
<text x="60" y="95" text-anchor="middle" font-size="26" fill="#0f172a">H</text>
<text x="160" y="95" text-anchor="middle" font-size="26" fill="#0f172a">O</text>
<text x="260" y="95" text-anchor="middle" font-size="26" fill="#0f172a">Cl</text>
<path d="M78 86 H140 M182 86 H238" fill="none" stroke="#0f172a" stroke-width="3"/>
<path d="M148 66 H172 M148 108 H172 M248 66 H272 M248 108 H272 M286 74 V100" fill="none" stroke="#0f6e56" stroke-width="3"/>
<path d="M95 55 V120 M225 55 V120" fill="none" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 5"/>
<text x="60" y="35" text-anchor="middle" font-size="18" fill="#b91c1c">+I</text>
<text x="160" y="35" text-anchor="middle" font-size="18" fill="#b91c1c">−II</text>
<text x="260" y="35" text-anchor="middle" font-size="18" fill="#b91c1c">+I</text>
<text x="160" y="155" text-anchor="middle" font-size="13" fill="#475569">somme : 0</text>
</svg>
:::

Les trois nombres écrits au-dessus des atomes sont les charges fictives ; leur somme est nulle, comme la charge de la molécule.

::: exemple Les n.o. dans HClO

1. O est plus électronégatif que H et que Cl : les deux doublets liants lui reviennent.
2. O se retrouve avec 8 électrons externes au lieu de 6 : n.o.(O) = −II, deux charges négatives de plus.
3. H n'a plus d'électron au lieu d'un : n.o.(H) = +I.
4. Cl a 6 électrons externes au lieu de 7 : n.o.(Cl) = +I.

:::

::: piege
**Erreur : donner le doublet à l'atome le moins électronégatif.** On obtient les signes à l'envers, par exemple O à +II. C'est le plus électronégatif qui tire les électrons, il devient donc négatif.
:::

::: propriete
**Corps simple et ion monoatomique** — Dans un corps simple (H₂, Cl₂, Fe), n.o. = 0. Dans un ion monoatomique, n.o. = charge de l'ion (Al³⁺ : +III).
Le n.o. sert à nommer le cation : Fe²⁺ est l'ion fer (II), Fe³⁺ l'ion fer (III).
Cas limite : le n.o. n'est pas une charge réelle dans une molécule ; CO₂ ne contient pas d'ion C⁴⁺.
:::

::: verifie À toi : le difluorure d'oxygène
Dans OF₂ (F–O–F), le fluor est plus électronégatif que l'oxygène. Quels n.o. ?

---

Les deux doublets liants vont au fluor : chaque F a 8 électrons au lieu de 7, soit −I ; O en a 4 au lieu de 6, soit +II. Contrôle : +II + 2 × (−I) = 0.
:::

::: retenir
n.o. : charge fictive après coupure au profit du plus électronégatif ; 0 pour un corps simple, la charge pour un ion monoatomique.
:::

## 🧮 Les règles de calcul

Un conservateur du vin apporte des ions hydrogénosulfite HSO₃⁻, qui protègent la boisson en s'oxydant à sa place.
Dessiner leur formule développée serait long : quel est le n.o. du soufre, sans aucun schéma ?

::: exemple Le soufre dans HSO₃⁻

1. On pose x = n.o.(S). H et O ont les valeurs trouvées dans HClO : H à +I, chaque O à −II.
2. On multiplie par le nombre d'atomes : (+I) pour l'unique H, 3 × (−II) pour les trois O.
3. La somme doit valoir la charge de l'ion, −1 : (+I) + x + 3 × (−II) = −1.
4. On résout : x = −1 − 1 + 6 = +4, soit +IV.

:::

::: propriete
**Règles pratiques** — Dans la plupart des composés, n.o.(O) = −II et n.o.(H) = +I. La somme des n.o., chacun multiplié par le nombre d'atomes, est égale à la charge de l'édifice.
:::

| Situation                    | Oxygène | Hydrogène |
| ---------------------------- | ------- | --------- |
| cas général                  | −II     | +I        |
| peroxyde (H₂O₂)              | −I      | +I        |
| hydrure de métal (LiH, CaH₂) | —       | −I        |

Le tableau donne les valeurs à poser avant de chercher l'inconnue.

::: piege
**Erreur : écrire une somme nulle pour un ion.** On trouve x = +V dans HSO₃⁻ au lieu de +IV. La somme vaut la charge : 0 seulement pour une molécule.
:::

::: methode
**Calculer un n.o.** (1) Poser les valeurs connues. (2) Multiplier par le nombre d'atomes. (3) Égaler la somme à la charge. (4) Résoudre.
Cas limite : dans un peroxyde, O vaut −I, et dans OF₂ +II : on vérifie toujours à quoi O est lié.
:::

::: verifie À toi : le carbone de l'acide oxalique
Trouver n.o.(C) dans H₂C₂O₄.

---

Molécule neutre : 2 × (+I) + 2x + 4 × (−II) = 0, donc 2x = +6 et x = +III.
:::

::: retenir
La somme des n.o. est égale à la charge de l'édifice.
:::

## ↕️ Oxydation, réduction et couple

Au contact de l'air, le monoxyde d'azote NO, incolore, devient un gaz brun, le dioxyde d'azote NO₂.
Ces molécules n'ont pas d'ions. Peut-on dire qui est oxydé ?

::: definition
**Oxydation** — augmentation du nombre d'oxydation d'un élément. **Réduction** — diminution.
**Couple redox** — deux entités contenant le même élément à deux n.o. différents ; la forme oxydée est celle où il est le plus élevé.
:::

::: figure Sur l'axe des n.o., monter est une oxydation (N, de +II à +IV), descendre une réduction (O, de 0 à −II)
<svg viewBox="0 0 320 285"><title>Variations du nombre d'oxydation sur un axe vertical</title>
<path d="M70 265 V20" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M70 12 L64 24 H76 Z" fill="#0f172a"/>
<path d="M65 40 H75 M65 75 H75 M65 110 H75 M65 145 H75 M65 180 H75 M65 215 H75 M65 250 H75" fill="none" stroke="#0f172a" stroke-width="2"/>
<text x="55" y="45" text-anchor="end" font-size="13" fill="#0f172a">+IV</text>
<text x="55" y="80" text-anchor="end" font-size="13" fill="#0f172a">+III</text>
<text x="55" y="115" text-anchor="end" font-size="13" fill="#0f172a">+II</text>
<text x="55" y="150" text-anchor="end" font-size="13" fill="#0f172a">+I</text>
<text x="55" y="185" text-anchor="end" font-size="13" fill="#0f172a">0</text>
<text x="55" y="220" text-anchor="end" font-size="13" fill="#0f172a">−I</text>
<text x="55" y="255" text-anchor="end" font-size="13" fill="#0f172a">−II</text>
<path d="M130 110 V48" fill="none" stroke="#b91c1c" stroke-width="4"/><path d="M130 40 L123 52 H137 Z" fill="#b91c1c"/>
<text x="142" y="80" font-size="13" fill="#b91c1c">N : oxydation</text>
<path d="M235 180 V242" fill="none" stroke="#1d4ed8" stroke-width="4"/><path d="M235 250 L228 238 H242 Z" fill="#1d4ed8"/>
<text x="228" y="170" text-anchor="middle" font-size="13" fill="#1d4ed8">O : réduction</text>
</svg>
:::

Chaque flèche relie le n.o. de départ au n.o. d'arrivée du même élément.

::: exemple La réaction 2 NO (g) + O₂ (g) → 2 NO₂ (g)

1. Dans NO, O vaut −II, donc N vaut +II ; dans NO₂, N vaut +IV.
2. L'azote monte de +II à +IV : NO est oxydé, c'est le réducteur.
3. Dans O₂, corps simple, O vaut 0 ; il finit à −II : O₂ est réduit, c'est l'oxydant.
4. Le couple de l'azote est NO₂/NO, et NO₂, où N a le n.o. le plus élevé, en est la forme oxydée.

:::

::: piege
**Erreur : refuser le mot oxydoréduction parce qu'aucun ion ne se forme.** Le n.o. varie bel et bien, même sans transfert total d'électrons. Inversement, deux entités où le n.o. ne change pas (NH₄⁺/NH₃, n.o.(N) = −III des deux côtés) ne forment pas un couple redox.
:::

::: propriete
**Reconnaître** — Une réaction est redox si au moins un élément change de n.o. ; l'oxydant contient l'élément qui descend, le réducteur celui qui monte.
Cas limite : sans variation d'aucun n.o. (un précipité, un échange de H⁺), la réaction n'est pas redox.
:::

::: verifie À toi : le magnésium dans le dioxyde de carbone
Un ruban de magnésium continue de brûler dans CO₂ : 2 Mg (sd) + CO₂ (g) → 2 MgO (sd) + C (sd). Écrire les symboles des deux couples mis en jeu.

---

Mg passe de 0 à +II et C de +IV à 0. La forme oxydée, où le n.o. est le plus élevé, s'écrit en premier : MgO/Mg et CO₂/C.
:::

::: retenir
Oxydation : le n.o. monte ; réduction : il descend ; un couple partage un élément à deux n.o.
:::

## ⚖️ Équilibrer avec les n.o.

On peut oxyder le chlorure d'hydrogène gazeux par le dioxygène : il se forme du dichlore et de l'eau. L'équation n'a pas d'ions, donc pas de demi-équations à additionner.
Comment trouver les coefficients ?

::: exemple HCl (g) + O₂ (g) → Cl₂ (g) + H₂O (g)

1. Les n.o. qui changent : Cl passe de −I à 0, O de 0 à −II. H reste à +I.
2. Par molécule : HCl monte de 1 ; O₂, avec ses deux O, descend de 4.
3. Pour compenser une descente de 4, il faut 4 HCl pour 1 O₂ ; les 4 Cl donnent 2 Cl₂.
4. On ajuste le reste : 4 H et 2 O donnent 2 H₂O, soit 4 HCl + O₂ → 2 Cl₂ + 2 H₂O.

:::

::: methode
**La règle des n.o.** (1) Calculer les n.o. qui changent. (2) Compter la montée et la descente par molécule de réactif. (3) Choisir des coefficients pour que le total monté égale le total descendu. (4) Ajuster les autres éléments.
:::

::: piege
**Erreur : compter la variation pour un seul atome quand la molécule en contient deux.** On prend O₂ comme descendant de 2 et on écrit 2 HCl + O₂ → Cl₂ + H₂O : il reste deux O à gauche pour un seul à droite. On multiplie toujours la variation par le nombre d'atomes.
:::

::: propriete
**Bilan des n.o.** — Total des montées = total des descentes, c'est-à-dire le nombre d'électrons échangés.
Cas limite : un élément qui garde son n.o. (H ici) ne compte pas, mais il faut quand même l'équilibrer.
:::

::: verifie À toi : brûler le sulfure d'hydrogène
Équilibrer H₂S (g) + O₂ (g) → SO₂ (g) + H₂O (g).

---

S monte de −II à +IV (+6 par H₂S) ; O descend de 4 par O₂. Le plus petit total commun est 12 : 2 H₂S et 3 O₂. Alors 2 H₂S + 3 O₂ → 2 SO₂ + 2 H₂O (6 O de chaque côté).
:::

::: retenir
Équilibrer par les n.o. : total des montées = total des descentes, atomes multipliés.
:::

## 🏭 Arracher un métal à son oxyde

Pour souder deux rails, on enflamme un mélange de poudre d'aluminium et d'oxyde de fer (III) : le mélange rougeoie et du fer en fusion coule dans le joint. L'amorce est un ruban de magnésium.
Quelle masse d'aluminium prévoir pour une masse donnée d'oxyde ?

::: definition
**Aluminothermie** — Réduction d'un oxyde métallique par l'aluminium : un réducteur par voie sèche prend l'oxygène au métal. Le carbone et le monoxyde de carbone CO jouent le même rôle dans le haut fourneau.
:::

::: figure Creuset réfractaire : le ruban de magnésium enflammé amorce la réaction, le fer descend au fond sous l'alumine
<svg viewBox="0 0 300 200"><title>Aluminothermie dans un creuset</title>
<path d="M80 80 L105 180 H195 L220 80 Z" fill="#d6d3d1" stroke="#0f172a" stroke-width="3"/>
<path d="M92 125 L105 180 H195 L208 125 Z" fill="#f97316" opacity="0.8"/>
<path d="M99 152 L105 180 H195 L201 152 Z" fill="#475569"/>
<path d="M150 125 L170 40" fill="none" stroke="#64748b" stroke-width="5"/>
<circle cx="172" cy="32" r="11" fill="#fde047" stroke="#0f172a" stroke-width="1.5"/>
<text x="190" y="35" font-size="13" fill="#0f172a">Mg</text>
<text x="150" y="145" text-anchor="middle" font-size="13" fill="#0f172a">Al₂O₃</text>
<text x="150" y="172" text-anchor="middle" font-size="13" fill="#ffffff">Fe</text>
</svg>
:::

La couche grise du bas est le fer, plus dense, et celle du dessus l'oxyde d'aluminium Al₂O₃.

::: exemple Aluminium pour 80 g de Fe₂O₃ (valeur d'illustration)

1. Équation : 2 Al (sd) + Fe₂O₃ (sd) → Al₂O₃ (sd) + 2 Fe (sd). Al monte de 0 à +III, Fe descend de +III à 0.
2. M(Fe₂O₃) = 2 × 56 + 3 × 16 = 160 g·mol⁻¹, donc n = 80 / 160 = 0,50 mol.
3. Il faut deux Al par Fe₂O₃ : n(Al) = 1,0 mol, soit m = 1,0 × 27 = 27 g.

:::

::: piege
**Erreur : croire que l'oxygène est l'oxydant parce qu'il change de partenaire.** Il quitte le fer pour l'aluminium, mais reste à −II dans Fe₂O₃ comme dans Al₂O₃. L'oxydant est Fe₂O₃, par son fer.
:::

::: propriete
**Oxyde + réducteur** — Le métal de l'oxyde est réduit (jusqu'à 0), le réducteur (Al, C, CO) est oxydé, l'oxygène garde −II.
Ainsi C (sd) + 2 CuO (sd) → CO₂ (g) + 2 Cu (sd) et, dans le haut fourneau, 3 CO (g) + Fe₂O₃ (sd) → 2 Fe (sd) + 3 CO₂ (g).
Cas limite : avec une quantité de réducteur trop faible, une partie de l'oxyde reste ; on compare n / coefficient.
:::

::: verifie À toi : quel oxyde économise l'aluminium ?
Pour obtenir 1 mol de fer par aluminothermie, vaut-il mieux partir de FeO ou de Fe₂O₃ si l'on veut dépenser le moins d'aluminium ?

---

Chaque Al fournit 3 électrons. Un Fe en capte 2 dans FeO (+II vers 0) et 3 dans Fe₂O₃ (+III vers 0). Il faut donc 2/3 mol d'Al avec FeO contre 1 mol avec Fe₂O₃ : FeO est le plus économe.
:::

::: retenir
Réduire un oxyde : le métal descend à 0, le réducteur monte, l'oxygène reste à −II.
:::

## 🧪 Une équation formelle par les n.o.

On verse de l'eau oxygénée H₂O₂ dans une solution incolore d'iodure de potassium acidifiée par l'acide sulfurique : le mélange brunit peu à peu, du diiode apparaît.
Quelles sont les deux demi-équations ?

::: exemple Le couple H₂O₂/H₂O, puis le bilan

1. O passe de −I à −II : 1 électron par O, soit 2 pour H₂O₂ : H₂O₂ + 2 e⁻ + … ⇆ H₂O.
2. Deux O à gauche : H₂O₂ + 2 e⁻ + … ⇆ 2 H₂O.
3. Quatre H à droite : H₂O₂ + 2 e⁻ + 2 H⁺ ⇆ 2 H₂O.
4. Avec H₃O⁺ : H₂O₂ + 2 e⁻ + 2 H₃O⁺ ⇆ 4 H₂O (charges : 0 à gauche, 0 à droite).

Pour I⁻ : 2 I⁻ ⇆ I₂ + 2 e⁻. La somme des deux donne H₂O₂ + 2 I⁻ + 2 H₃O⁺ → I₂ + 4 H₂O.

:::

::: methode
**Quatre étapes en milieu acide** (1) Électrons : variation du n.o. × nombre d'atomes. (2) Oxygène : ajouter H₂O. (3) Hydrogène : ajouter H⁺. (4) Remplacer chaque H⁺ par H₃O⁺, avec autant de H₂O de l'autre côté. La charge doit alors se conserver.
:::

::: piege
**Erreur : laisser des ions H⁺ ou oublier l'eau ajoutée en les remplaçant.** Deux H⁺ devenus deux H₃O⁺ imposent deux molécules d'eau de plus à droite, sinon les H ne s'équilibrent pas.
:::

::: propriete
**Contrôle** — Si éléments et électrons sont bons, les charges le sont d'elles-mêmes.
Cas limite : quand seul l'élément et la charge changent (I⁻ → I₂), les étapes 2 à 4 sont inutiles.
:::

::: verifie À toi : le couple ClO⁻/Cl⁻
Écrire son équation formelle en milieu acide.

---

Cl passe de +I à −I : 2 électrons. Un O à gauche : une H₂O à droite, puis 2 H⁺ à gauche. Avec H₃O⁺ : ClO⁻ + 2 H₃O⁺ + 2 e⁻ ⇆ Cl⁻ + 3 H₂O. Charges : −1 de chaque côté.
:::

::: retenir
Électrons par les n.o., puis O par H₂O, H par H⁺, puis H₃O⁺.
:::

## 💧 Une espèce, deux sorts

Le flacon d'eau oxygénée de la pharmacie porte « 10 volumes ». Gardé trop longtemps, il se vide peu à peu de son contenu actif : du dioxygène s'en échappe.
Que devient H₂O₂, et que signifient ces « 10 volumes » ?

::: definition
**Dismutation** — Une même entité est à la fois oxydée et réduite : un seul élément monte et descend.
**Titre en volumes** — « N volumes » : 1 L de solution libère N litres de O₂ lors de la décomposition complète, mesurés avec V_M = 22,4 L·mol⁻¹.
:::

::: figure Depuis le n.o. −I de l'oxygène dans H₂O₂, une flèche monte vers O₂ (0) et une autre descend vers H₂O (−II)
<svg viewBox="0 0 320 180"><title>Dismutation de l'eau oxygénée</title>
<text x="50" y="100" text-anchor="middle" font-size="17" fill="#0f172a">H₂O₂</text>
<text x="50" y="122" text-anchor="middle" font-size="13" fill="#475569">O : −I</text>
<path d="M90 82 L210 40" fill="none" stroke="#b91c1c" stroke-width="3"/><path d="M220 36 L206 34 L210 47 Z" fill="#b91c1c"/>
<path d="M90 108 L210 140" fill="none" stroke="#1d4ed8" stroke-width="3"/><path d="M220 143 L210 133 L206 146 Z" fill="#1d4ed8"/>
<text x="265" y="38" text-anchor="middle" font-size="17" fill="#0f172a">O₂</text>
<text x="265" y="60" text-anchor="middle" font-size="13" fill="#b91c1c">O : 0</text>
<text x="265" y="145" text-anchor="middle" font-size="17" fill="#0f172a">H₂O</text>
<text x="265" y="167" text-anchor="middle" font-size="13" fill="#1d4ed8">O : −II</text>
</svg>
:::

La flèche montante est l'oxydation, la flèche descendante la réduction.

::: exemple Concentration d'une eau à 10 volumes

1. Décomposition : 2 H₂O₂ → 2 H₂O + O₂ ; H₂O₂ est oxydant (couple H₂O₂/H₂O) et réducteur (couple O₂/H₂O₂). Pour ce second couple : H₂O₂ + 2 H₂O ⇆ O₂ + 2 H₃O⁺ + 2 e⁻.
2. Pour 1 L : n(O₂) = 10 / 22,4 = 0,446 mol.
3. D'après l'équation, n(H₂O₂) = 2 × 0,446 = 0,893 mol, donc c = 0,893 mol·L⁻¹.
4. Masse : 0,893 × 34 = 30,4 g par litre, environ 3 % de la masse d'un litre (1010 g avec ρ = 1,01 g·cm⁻³).

:::

::: piege
**Erreur : écrire n(H₂O₂) = n(O₂).** Deux molécules de H₂O₂ sont nécessaires pour former une seule molécule O₂ : le facteur 2 vient de l'équation.
:::

::: propriete
**Titre et concentration** — c = 2 N / V_M, en mol·L⁻¹.
Cas limite : après une dilution, c est divisée par le facteur de dilution, et le titre aussi.
L'eau de Javel vient aussi d'une dismutation : Cl₂ + 2 OH⁻ → ClO⁻ + Cl⁻ + H₂O, où Cl passe de 0 à +I et à −I.
:::

::: verifie À toi : le monoxyde de carbone tout seul
Dans les zones les moins chaudes du haut fourneau, 2 CO (g) → C (sd) + CO₂ (g). Quelle fraction du carbone est oxydée ? Est-ce une dismutation ?

---

Dans CO, C vaut +II. Il monte à +IV dans CO₂ et descend à 0 dans C : une moitié est oxydée, l'autre réduite. Le même élément de la même entité fait les deux : c'est une dismutation.
:::

::: retenir
Dismutation : un élément de la même entité monte et descend ; N volumes : c = 2 N / 22,4.
:::

> 🏆 Tu sais désormais suivre les électrons jusque dans les gaz et les oxydes : un n.o. posé, une variation lue, et l'équation s'écrit. La suite du programme change de famille de réactions avec les acides et les bases.
