# ⚡ Les électrolytes — quand une solution conduit le courant

> 💡 «L'eau pure laisse à peine passer le courant ; quelques grammes de sel suffisent à lui ouvrir la route : ce sont les ions qui la tracent.»

L'eau de mer conduit le courant électrique, l'eau distillée presque pas. Sept notions expliquent cette différence : l'électrolyte, la migration des ions, l'équation de dissociation ionique, les électrolytes forts et faibles, les concentrations massique et molaire, la molarité des ions, et ce que deviennent ces molarités quand on partage, dilue ou mélange une solution. On suppose acquis les mots solvant, soluté et solution, la concentration molaire C = n / V, la relation n = m / M, les ions monoatomiques et polyatomiques, et la formule statistique d'un composé ionique, qui rend nulle la somme des charges. Rappel : une solution est électriquement neutre, elle contient autant de charges positives que de charges négatives.

## 🔌 Qu'est-ce qu'un électrolyte ?

On place un électrolyseur à électrodes en graphite en série avec un générateur de tension continue, un interrupteur et un milliampèremètre. Avec 100 mL d'eau distillée, l'intensité est très faible. On y dissout 0,1 mol d'éthanol : l'aiguille dévie toujours très peu. Avec 0,1 mol de chlorure de sodium NaCl dans 100 mL d'eau, l'aiguille dévie nettement.
Tous les corps dissous ne changent donc pas la conduction de l'eau : lesquels la font augmenter ?

::: definition
**Électrolyte** — Un électrolyte est un corps composé dont la solution aqueuse conduit mieux le courant électrique que l'eau pure.
Sa solution est appelée **solution électrolytique**.
:::

::: figure Le montage : générateur G, interrupteur K, milliampèremètre (mA) et électrolyseur en série ; d'une expérience à l'autre, seul le liquide de l'électrolyseur change
<svg viewBox="0 0 340 250"><title>Électrolyseur en série avec un générateur, un interrupteur et un milliampèremètre</title>
<path d="M140 140 V100 H40 V40 H300 V100 H200 V140" stroke="#0f172a" stroke-width="2" fill="none"/>
<rect x="111" y="170" width="118" height="61" fill="#e0f2fe" stroke="none"/>
<path d="M110 145 V225 Q110 232 117 232 H223 Q230 232 230 225 V145" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="135" y="135" width="10" height="80" fill="#475569"/>
<rect x="195" y="135" width="10" height="80" fill="#475569"/>
<rect x="26" y="55" width="28" height="30" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
<rect x="152" y="32" width="36" height="16" fill="#ffffff" stroke="none"/>
<path d="M155 40 L184 27" stroke="#0f172a" stroke-width="2" fill="none"/>
<circle cx="155" cy="40" r="3" fill="#0f172a"/><circle cx="187" cy="40" r="3" fill="#0f172a"/>
<circle cx="300" cy="70" r="15" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="40" y="75">G</text><text x="170" y="22">K</text><text x="300" y="75">mA</text><text x="170" y="246">électrolyseur</text>
</g>
</svg>
:::

Sur la figure, le courant doit traverser le liquide entre les deux électrodes : c'est donc ce liquide qui fixe l'intensité lue sur le milliampèremètre.

| Liquide de l'électrolyseur | Intensité observée | Conclusion |
| -------------------------- | ------------------ | ---------- |
| eau distillée | très faible | référence |
| eau + éthanol | du même ordre que l'eau | l'éthanol n'est pas un électrolyte |
| eau + chlorure de sodium | nettement plus grande | NaCl est un électrolyte |

::: exemple Classer quatre solutés d'après l'expérience
Données : dans le même montage, des solutions de chlorure de potassium KCl et de sulfate de cuivre (II) CuSO₄ font nettement dévier l'aiguille ; des solutions de saccharose (sucre) et d'éthanol la font dévier aussi peu que l'eau distillée.

1. On compare chaque solution à l'eau pure dans le même montage, car c'est elle la référence de la définition.
2. Les solutions de KCl et de CuSO₄ conduisent mieux que l'eau pure : KCl et CuSO₄ sont des électrolytes.
3. Les solutions de sucre et d'éthanol ne conduisent pas mieux que l'eau pure : le sucre et l'éthanol sont bien dissous, mais ce ne sont pas des électrolytes.
4. L'électrolyte est le soluté, ici KCl ou CuSO₄ ; le liquide de l'électrolyseur est une solution électrolytique.

:::

::: piege
**Erreur : appeler « électrolyte » la solution qui conduit le courant.** Le mot tente, car c'est bien la solution qui conduit. Mais l'électrolyte est le corps composé dissous, le soluté : dans l'eau salée, l'électrolyte est le chlorure de sodium, et l'eau salée est une solution électrolytique.
:::

::: propriete
**Reconnaître un électrolyte.** On dissout le corps dans l'eau et on compare, dans le même montage, la conduction de la solution à celle de l'eau pure. Les solutions de KCl, CuCl₂, CuSO₄, K₂Cr₂O₇ ou KMnO₄ conduisent mieux : ce sont des électrolytes. Celles d'éthanol ou de sucre non.
Cas limite : l'eau distillée laisse passer un courant très faible, non nul. Un courant mesuré ne suffit donc pas : seule la comparaison avec l'eau pure décide.
:::

::: verifie À toi : nitrate de potassium et glucose
Dans le même montage, une solution de nitrate de potassium KNO₃ fait nettement dévier l'aiguille, une solution de glucose la fait dévier comme l'eau distillée. Lequel des deux solutés est un électrolyte, et comment s'appelle sa solution ?

---

La solution de KNO₃ conduit mieux que l'eau pure : le nitrate de potassium est un électrolyte, et sa solution est une solution électrolytique. La solution de glucose ne conduit pas mieux que l'eau pure : le glucose, bien que dissous, n'est pas un électrolyte.
:::

::: retenir
Un électrolyte est un corps composé dont la solution aqueuse, la solution électrolytique, conduit mieux le courant que l'eau pure.
:::

## 🧭 Cations, anions : les porteurs de charges

Dans un tube en U, on introduit par le bas une solution verte (S₁) de sulfate de cuivre (II) CuSO₄ et de dichromate de potassium K₂Cr₂O₇ (aussi appelé bichromate) dans l'acide sulfurique ; au-dessus, dans chaque branche, une solution incolore (S₂) d'acide sulfurique dilué. On plonge une électrode en graphite dans chaque branche et l'on fait passer un courant continu. Au bout de quelques minutes, une teinte bleue apparaît du côté de l'électrode reliée au pôle négatif, une teinte jaune orangé du côté de l'électrode reliée au pôle positif.
Quelles particules se sont déplacées, et pourquoi chacune vers une électrode différente ?

::: definition
**Cation, anion, cathode, anode** — Les ions positifs, appelés **cations**, migrent vers la **cathode**, l'électrode reliée au pôle négatif du générateur. Les ions négatifs, appelés **anions**, migrent vers l'**anode**, l'électrode reliée au pôle positif.
Dans une solution d'électrolyte, les porteurs de charges sont les cations et les anions : une telle solution est une **solution ionique**.
:::

::: figure Tube en U : la teinte bleue des ions Cu²⁺ monte vers l'électrode reliée au pôle −, la teinte orangée des ions Cr₂O₇²⁻ vers l'électrode reliée au pôle +
<svg viewBox="0 0 340 245"><title>Migration des ions dans un tube en U</title>
<path d="M101 140 V170 Q101 229 170 229 Q239 229 239 170 V140 H211 V170 Q211 199 170 199 Q129 199 129 170 V140 Z" fill="#bbf7d0" stroke="none"/>
<rect x="101" y="85" width="28" height="55" fill="#93c5fd"/>
<rect x="211" y="85" width="28" height="55" fill="#fdba74"/>
<rect x="101" y="55" width="28" height="30" fill="#f1f5f9"/>
<rect x="211" y="55" width="28" height="30" fill="#f1f5f9"/>
<path d="M100 45 V170 Q100 230 170 230 Q240 230 240 170 V45" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<path d="M130 45 V170 Q130 200 170 200 Q210 200 210 170 V45" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="111" y="24" width="8" height="80" fill="#475569"/>
<rect x="221" y="24" width="8" height="80" fill="#475569"/>
<path d="M115 24 V12 H150 M190 12 H225 V24" stroke="#0f172a" stroke-width="2" fill="none"/>
<rect x="150" y="4" width="40" height="16" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>
<path d="M115 182 V150" stroke="#1d4ed8" stroke-width="2.5" fill="none"/>
<polygon points="115,142 109,154 121,154" fill="#1d4ed8"/>
<path d="M225 182 V150" stroke="#c2410c" stroke-width="2.5" fill="none"/>
<polygon points="225,142 219,154 231,154" fill="#c2410c"/>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<text x="170" y="16">G</text><text x="98" y="20">−</text><text x="242" y="20">+</text><text x="62" y="160">Cu²⁺</text><text x="286" y="160">Cr₂O₇²⁻</text>
</g>
</svg>
:::

Sur la figure, chaque flèche part de la solution verte et monte vers une électrode : l'ion positif Cu²⁺ vers l'électrode reliée au pôle −, la cathode ; l'ion négatif Cr₂O₇²⁻ vers l'électrode reliée au pôle +, l'anode.

::: exemple Interpréter les deux teintes
Observation : bleu côté pôle −, jaune orangé côté pôle +.

1. La teinte bleue est celle des ions cuivre (II) Cu²⁺, apportés par CuSO₄. Elle apparaît du côté du pôle − : les ions Cu²⁺, positifs, sont attirés par la cathode.
2. La teinte jaune orangé est celle des ions dichromate Cr₂O₇²⁻, apportés par K₂Cr₂O₇. Elle apparaît du côté du pôle + : ces ions négatifs sont attirés par l'anode.
3. Les ions incolores, K⁺ et SO₄²⁻, migrent aussi : K⁺ vers la cathode, SO₄²⁻ vers l'anode. On ne les voit pas, c'est tout.
4. Conclusion : le courant est assuré dans la solution par un mouvement d'ensemble, ordonné et simultané, des cations dans un sens et des anions dans l'autre.

:::

::: piege
**Erreur : croire qu'une électrode attire les ions de son signe.** On relie volontiers « côté + » à « ions + », comme si l'électrode positive rassemblait ce qui lui ressemble. Mais des charges de signes opposés s'attirent : la cathode, reliée au pôle −, attire les cations, et l'anode, reliée au pôle +, attire les anions.
:::

::: propriete
**Sens de migration.** Cations vers la cathode (pôle −), anions vers l'anode (pôle +), en même temps et en sens opposés. La conductibilité est d'autant plus grande que la molarité des ions présents est élevée : le chlorure de sodium, composé ionique, libère des ions Na⁺ et Cl⁻ et l'eau salée conduit bien ; l'éthanol et le sucre ne forment pas d'ions et leur solution ne conduit pas mieux que l'eau.
Cas limite : un ion incolore migre comme un ion coloré ; la couleur sert seulement à rendre la migration visible.
:::

::: verifie À toi : le permanganate de potassium
Une solution de permanganate de potassium KMnO₄ contient des ions potassium K⁺, incolores, et des ions permanganate MnO₄⁻, violets. Vers quelle électrode la teinte violette se déplace-t-elle, et que font les ions K⁺ ?

---

L'ion MnO₄⁻ est un anion : il migre vers l'anode, l'électrode reliée au pôle + ; la teinte violette se déplace donc de ce côté. Les ions K⁺, cations, migrent en même temps vers la cathode, reliée au pôle −, sans qu'on les voie.
:::

::: retenir
Dans une solution ionique, les cations migrent vers la cathode (pôle −) et les anions vers l'anode (pôle +) : ce double mouvement porte le courant.
:::

## ⚗️ L'équation de dissociation ionique

Le sulfate de cuivre (II) solide est un cristal d'ions Cu²⁺ et SO₄²⁻. Dans l'eau, ces ions se séparent et se dispersent, entourés de molécules d'eau : on dit qu'ils sont **hydratés** (ou solvatés). Pour CuSO₄, il y a un ion de chaque sorte ; mais le dichromate de potassium s'écrit K₂Cr₂O₇.
Combien d'ions de chaque sorte une unité K₂Cr₂O₇ libère-t-elle, et comment l'écrire ?

::: definition
**Dissociation ionique** — Séparation, au cours de la dissolution, des ions d'un électrolyte, qui se dispersent dans l'eau.
Elle s'écrit par une équation où le solide, noté (sd), donne ses ions : CuSO₄(sd) → Cu²⁺ + SO₄²⁻.
:::

| Électrolyte | Ions libérés | Équation de dissociation ionique |
| ----------- | ------------ | -------------------------------- |
| NaCl | Na⁺, Cl⁻ | NaCl(sd) → Na⁺ + Cl⁻ |
| CuSO₄ | Cu²⁺, SO₄²⁻ | CuSO₄(sd) → Cu²⁺ + SO₄²⁻ |
| CuCl₂ | Cu²⁺, Cl⁻ | CuCl₂(sd) → Cu²⁺ + 2Cl⁻ |
| Na₂SO₄ | Na⁺, SO₄²⁻ | Na₂SO₄(sd) → 2Na⁺ + SO₄²⁻ |

Dans le tableau, l'indice qui suit un ion dans la formule statistique devient le coefficient placé devant cet ion dans l'équation : Cl₂ dans CuCl₂ donne 2Cl⁻.

::: exemple Le dichromate de potassium
Données : K₂Cr₂O₇ est formé d'ions potassium K⁺ et d'ions dichromate Cr₂O₇²⁻.

1. On repère les ions : K⁺ d'une part, l'ion polyatomique Cr₂O₇²⁻ d'autre part. Le « 2 » de Cr₂ appartient à l'ion dichromate : il reste à l'intérieur de sa formule.
2. On compte : l'indice 2 qui suit K donne 2 ions K⁺ pour 1 ion Cr₂O₇²⁻, ce qui rend le solide neutre : 2 × (+1) + (−2) = 0.
3. On écrit : K₂Cr₂O₇(sd) → 2K⁺ + Cr₂O₇²⁻.
4. On vérifie : 2 K, 2 Cr et 7 O de chaque côté ; charge totale nulle à gauche, 2 × (+1) − 2 = 0 à droite.

:::

::: piege
**Erreur : garder l'indice collé à l'ion, en écrivant Na₂SO₄(sd) → Na₂⁺ + SO₄²⁻.** On recopie la formule telle qu'on la lit. Mais Na₂⁺ n'existe pas, et l'équation n'est pas équilibrée en charges (+1 − 2 ≠ 0). L'indice 2 compte des ions séparés : il devient un coefficient, 2Na⁺.
:::

::: methode
**Écrire l'équation de dissociation ionique d'un électrolyte.**

1. Repérer les ions d'après le nom (chlorure Cl⁻, sulfate SO₄²⁻, nitrate NO₃⁻, cuivre (II) Cu²⁺, fer (III) Fe³⁺…).
2. Lire dans la formule statistique le nombre de chaque ion, sans toucher à l'intérieur d'un ion polyatomique.
3. Écrire le solide (sd) à gauche, les ions et leurs coefficients à droite.
4. Vérifier la conservation de chaque élément et la nullité de la charge totale à droite.

Cas limite : un indice placé après une parenthèse porte sur tout l'ion polyatomique. Le sulfate de fer (III) Fe₂(SO₄)₃ donne Fe₂(SO₄)₃(sd) → 2Fe³⁺ + 3SO₄²⁻, et 2 × (+3) + 3 × (−2) = 0.
:::

::: verifie À toi : le sulfate d'aluminium
Un électrolyte libère en solution des ions aluminium Al³⁺ et des ions sulfate SO₄²⁻. Écris sa formule statistique puis l'équation de sa dissociation ionique.

---

Pour une somme de charges nulle, il faut 2 ions Al³⁺ (+6) pour 3 ions SO₄²⁻ (−6) : la formule est Al₂(SO₄)₃. L'équation s'écrit Al₂(SO₄)₃(sd) → 2Al³⁺ + 3SO₄²⁻ ; on retrouve 2 Al, 3 S et 12 O de chaque côté.
:::

::: retenir
L'équation de dissociation ionique fait passer le solide (sd) à ses ions ; les indices de la formule statistique deviennent des coefficients, et la charge totale des ions est nulle.
:::

## 💪 Électrolytes forts, électrolytes faibles

Dans le même montage, 100 mL d'une solution de chlorure de sodium à 0,01 mol·L⁻¹ donnent une intensité de 12 mA. Avec 100 mL d'une solution d'acide éthanoïque CH₃COOH à 0,01 mol·L⁻¹, on ne lit que 2 mA ; la solution conduit pourtant mieux que l'eau pure.
Même concentration, même montage : pourquoi six fois moins de courant ?

::: definition
**Électrolyte fort, électrolyte faible** — Un électrolyte est **fort** lorsque son ionisation dans l'eau est pratiquement totale : la solution ne contient plus d'entités AB, AB → A⁺ + B⁻. Il est **faible** lorsque son ionisation est partielle : la solution contient encore des molécules non ionisées, AB ⇄ A⁺ + B⁻.
:::

::: figure Schéma d'illustration, dont le nombre de particules est choisi pour l'image (trois unités de soluté dans chaque bécher) et où les molécules d'eau ne sont pas dessinées : avec NaCl, seulement des ions ; avec CH₃COOH, des molécules côtoient quelques ions
<svg viewBox="0 0 340 250"><title>Particules dissoutes dans une solution de chlorure de sodium et dans une solution d'acide éthanoïque de même concentration</title>
<rect x="21" y="60" width="128" height="110" fill="#e0f2fe" stroke="none"/>
<path d="M20 30 V160 Q20 172 32 172 H138 Q150 172 150 160 V30" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<rect x="191" y="60" width="128" height="110" fill="#e0f2fe" stroke="none"/>
<path d="M190 30 V160 Q190 172 202 172 H308 Q320 172 320 160 V30" stroke="#0f172a" stroke-width="1.8" fill="none"/>
<g stroke="#0f172a" stroke-width="1.2">
<circle cx="45" cy="90" r="9" fill="#93c5fd"/><circle cx="95" cy="75" r="9" fill="#93c5fd"/><circle cx="70" cy="140" r="9" fill="#93c5fd"/>
<circle cx="110" cy="115" r="9" fill="#86efac"/><circle cx="55" cy="120" r="9" fill="#86efac"/><circle cx="125" cy="150" r="9" fill="#86efac"/>
<circle cx="300" cy="135" r="9" fill="#fca5a5"/><circle cx="270" cy="90" r="9" fill="#c4b5fd"/>
</g>
<g fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle"><text x="45" y="94">+</text><text x="95" y="79">+</text><text x="70" y="144">+</text><text x="110" y="119">−</text><text x="55" y="124">−</text><text x="125" y="154">−</text><text x="300" y="139">+</text><text x="270" y="94">−</text></g>
<g fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"><rect x="200" y="70" width="22" height="12" rx="4"/><rect x="235" y="135" width="22" height="12" rx="4"/></g>
<g font-size="14" font-weight="700" fill="#0f172a" text-anchor="middle" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"><text x="85" y="22">NaCl</text><text x="255" y="22">CH₃COOH</text></g>
<g font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">
<circle cx="24" cy="204" r="7" fill="#93c5fd" stroke="#0f172a" stroke-width="1.2"/><text x="36" y="208">Na⁺</text>
<circle cx="90" cy="204" r="7" fill="#86efac" stroke="#0f172a" stroke-width="1.2"/><text x="102" y="208">Cl⁻</text>
<circle cx="150" cy="204" r="7" fill="#fca5a5" stroke="#0f172a" stroke-width="1.2"/><text x="162" y="208">H₃O⁺</text>
<circle cx="225" cy="204" r="7" fill="#c4b5fd" stroke="#0f172a" stroke-width="1.2"/><text x="237" y="208">CH₃COO⁻</text>
<rect x="14" y="224" width="20" height="11" rx="4" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.2"/><text x="42" y="233">molécule CH₃COOH</text>
</g>
</svg>
:::

Sur la figure, les molécules grises du second bécher n'ont pas été ionisées : pour le même nombre d'unités de soluté, il y a moins d'ions de ce côté, et c'est ce qui se lit sur le milliampèremètre (2 mA au lieu de 12 mA).

::: exemple Interpréter 12 mA et 2 mA
Données : deux solutions à 0,01 mol·L⁻¹, même volume, même montage.

1. Tout est identique sauf la nature du soluté ; or la conductibilité dépend des ions réellement présents. La solution d'acide éthanoïque en contient donc moins.
2. L'acide éthanoïque n'est donc ionisé qu'en partie : CH₃COOH + H₂O ⇄ H₃O⁺ + CH₃COO⁻. La double flèche dit que des molécules CH₃COOH restent en solution : c'est un électrolyte faible.
3. Il reste un électrolyte, puisque sa solution conduit mieux que l'eau pure.
4. Le chlorure de sodium, lui, est entièrement dissocié, ce que d'autres expériences confirment : NaCl(sd) → Na⁺ + Cl⁻, c'est un électrolyte fort.

:::

::: piege
**Erreur : comparer la force de deux électrolytes sur des solutions de concentrations différentes.** On est tenté de dire « la solution qui conduit le mieux contient l'électrolyte le plus fort ». Mais une solution plus concentrée contient plus d'ions, même si son soluté s'ionise peu : la comparaison n'a de sens qu'à concentration égale, comme celle de 12 mA et 2 mA à 0,01 mol·L⁻¹.
:::

::: propriete
**Fort ou faible.** Électrolytes forts : NaCl, KCl, NaOH, CuSO₄… ; leur équation porte une flèche simple → et leur solution ne contient plus d'entités AB. Électrolytes faibles : CH₃COOH, NH₃… ; leur équation porte une double flèche ⇄. À concentration égale, plus un électrolyte est ionisé, mieux sa solution conduit : on dit qu'il est plus fort. « Plus fort » ne veut pas dire « fort » : de deux électrolytes faibles, l'un peut être plus fort que l'autre.
Cas limite : se dissoudre et s'ioniser sont deux choses. L'acide éthanoïque est entièrement dissous, mais une partie seulement de ses molécules s'ionise : sa solution contient à la fois des ions et des molécules CH₃COOH non ionisées.
:::

::: verifie À toi : chlorure de potassium et ammoniac
Valeurs d'illustration : dans le même montage, une solution de chlorure de potassium KCl à 0,1 mol·L⁻¹ donne 40 mA, une solution d'ammoniac NH₃ à 0,1 mol·L⁻¹ donne 3 mA, et l'eau distillée presque rien. Classe chaque soluté et dis quelle flèche porte l'équation de son ionisation.

---

Les deux solutions conduisent mieux que l'eau pure : KCl et NH₃ sont des électrolytes. À concentration égale, la solution de KCl conduit bien mieux : KCl est un électrolyte fort, ionisé totalement (flèche simple →) ; NH₃ est un électrolyte faible, ionisé partiellement (double flèche ⇄).
:::

::: retenir
Un électrolyte fort s'ionise totalement (→), un électrolyte faible partiellement (⇄) ; on compare leurs forces sur des solutions de même concentration.
:::

## ⚖️ Concentration massique, concentration molaire

Un élève dissout complètement 12,7 g de chlorure de fer (II) FeCl₂ dans l'eau et obtient 500 mL de solution. Sur un flacon voisin, une étiquette porte « NaCl 2,5 M ».
Comment dire, en grammes puis en moles, quelle quantité de soluté chaque litre contient ?

::: definition
**Concentrations d'un soluté** — La **concentration massique** est la masse de soluté dissoute par litre de solution, en g·L⁻¹. La **concentration molaire**, ou **molarité**, est la quantité de soluté dissoute par litre de solution, en mol·L⁻¹. Une solution qui contient n moles de soluté par litre est dite **n fois molaire**, notée n M : « NaCl 2,5 M » signifie 2,5 mol·L⁻¹.
Le manuel note les deux grandeurs C ; on note ici Cm la concentration massique pour ne pas les confondre.
:::

$$ Cm = m / V $$

$$ C = n / V $$

Dans ces formules, m est en g, n en mol et V en L ; Cm s'exprime en g·L⁻¹ et C en mol·L⁻¹. Les deux se relient par la masse molaire : n = m / M, donc C = m / (M × V) et Cm = C × M. La masse M d'une mole se lit en grammes, la concentration Cm aussi : c'est M qui fait passer des moles aux grammes.

::: exemple La solution de chlorure de fer (II)
Données : m = 12,7 g ; V = 500 mL ; M(Fe) = 56 g·mol⁻¹ ; M(Cl) = 35,5 g·mol⁻¹.

1. Masse molaire du soluté, d'après sa formule : M(FeCl₂) = 56 + 2 × 35,5 = 127 g·mol⁻¹. Le 2 de Cl₂ compte deux atomes de chlore.
2. Quantité dissoute : n = m / M = 12,7 / 127 = 0,1 mol.
3. Volume en litres, unité imposée par la formule : V = 500 mL = 0,5 L.
4. Concentration molaire : C = n / V = 0,1 / 0,5 = 0,2 mol·L⁻¹ ; la solution est « FeCl₂ 0,2 M ».
5. Concentration massique : Cm = m / V = 12,7 / 0,5 = 25,4 g·L⁻¹, et l'on vérifie Cm = C × M = 0,2 × 127 = 25,4 g·L⁻¹ ✓.

:::

::: piege
**Erreur : confondre concentration massique et concentration molaire, en écrivant C = 25,4 mol·L⁻¹.** La confusion tente d'autant plus que le manuel note les deux grandeurs par la même lettre. Mais 25,4 est un nombre de grammes par litre ; pour obtenir des moles par litre, il faut diviser par la masse molaire : 25,4 / 127 = 0,2 mol·L⁻¹.
:::

::: propriete
**Calculer la molarité d'une solution préparée par pesée.** C = m / (M × V), avec V en litres, et Cm = C × M.
Cas limite : un sel hydraté contient des molécules d'eau dans son cristal, et sa masse molaire les compte. Le sulfate de cuivre (II) pentahydraté CuSO₄,5H₂O a pour masse molaire 63,5 + 32 + 4 × 16 + 5 × 18 = 249,5 g·mol⁻¹, et non 159,5 g·mol⁻¹, celle de CuSO₄ anhydre.
:::

::: verifie À toi : le nitrate de potassium
On dissout 5,05 g de nitrate de potassium KNO₃ et l'on obtient 100 mL de solution. Données : M(K) = 39 g·mol⁻¹ ; M(N) = 14 g·mol⁻¹ ; M(O) = 16 g·mol⁻¹. Calcule C et Cm.

---

M(KNO₃) = 39 + 14 + 3 × 16 = 101 g·mol⁻¹, donc n = 5,05 / 101 = 0,05 mol. Avec V = 100 mL = 0,1 L : C = 0,05 / 0,1 = 0,5 mol·L⁻¹ (KNO₃ 0,5 M), et Cm = 5,05 / 0,1 = 50,5 g·L⁻¹, qu'on retrouve par C × M = 0,5 × 101.
:::

::: retenir
Concentration massique Cm = m / V en g·L⁻¹, concentration molaire C = n / V en mol·L⁻¹, avec V en litres : Cm = C × M.
:::

## 🔢 Concentration du soluté et molarité des ions

On dissout 0,1 mol de sulfate de sodium Na₂SO₄ dans l'eau et l'on obtient 1,0 L de solution : sa concentration est C = 0,1 mol·L⁻¹. Mais la solution ne contient plus d'entités Na₂SO₄ : elle contient des ions Na⁺ et SO₄²⁻.
Combien d'ions sodium et d'ions sulfate y a-t-il par litre ?

::: definition
**Concentration du soluté, molarité d'un ion** — La concentration molaire C (notée aussi C_A pour un soluté A) compte le soluté introduit, sans tenir compte de son ionisation. La **molarité d'un ion** i, notée [i], est la quantité de cet ion présente par litre de solution : [i] = n(i) / V.
:::

| Entité | Na₂SO₄ | Na⁺ | SO₄²⁻ |
| ------ | ------ | --- | ----- |
| Quantité introduite (mol) | 0,1 | 0 | 0 |
| Quantité en solution (mol) | 0 | 0,2 | 0,1 |

Le tableau se lit sur l'équation Na₂SO₄(sd) → 2Na⁺ + SO₄²⁻ : une mole de Na₂SO₄ donne 2 moles de Na⁺ et 1 mole de SO₄²⁻. Avec V = 1,0 L, [Na⁺] = 0,2 / 1,0 = 0,2 mol·L⁻¹ = 2C et [SO₄²⁻] = 0,1 / 1,0 = 0,1 mol·L⁻¹ = C.

::: exemple Les ions de la solution de chlorure de fer (II)
Données : solution FeCl₂ 0,2 M de la notion précédente ; FeCl₂ est un électrolyte fort.

1. Équation de dissociation, totale : FeCl₂(sd) → Fe²⁺ + 2Cl⁻.
2. Une mole de FeCl₂ donne une mole de Fe²⁺ : [Fe²⁺] = n(FeCl₂) / V = C = 0,2 mol·L⁻¹.
3. Elle donne deux moles de Cl⁻ : [Cl⁻] = 2 × n(FeCl₂) / V = 2C = 0,4 mol·L⁻¹.
4. Contrôle de neutralité : 2 × [Fe²⁺] = 2 × 0,2 = 0,4 mol·L⁻¹ de charges positives, 1 × [Cl⁻] = 0,4 mol·L⁻¹ de charges négatives ✓.

:::

::: piege
**Erreur : donner à chaque ion la concentration du soluté, en écrivant [Cl⁻] = C = 0,2 mol·L⁻¹.** On le fait parce que l'étiquette ne porte qu'un nombre, 0,2 M. Mais ce nombre compte les unités FeCl₂ dissoutes, et chacune libère deux ions chlorure : [Cl⁻] = 2C = 0,4 mol·L⁻¹.
:::

::: propriete
**Molarité des ions d'un électrolyte fort.** Si l'équation de dissociation donne k ions i par unité de soluté, alors [i] = k × C ; pour un électrolyte fort AB de concentration C, [A⁺] = C, [B⁻] = C et [AB] = 0. La somme des charges positives est égale à celle des charges négatives.
Cas limite : c'est le coefficient, et non la charge, qui fixe la molarité. Pour CuSO₄(sd) → Cu²⁺ + SO₄²⁻, [Cu²⁺] = [SO₄²⁻] = C, bien que chaque ion porte deux charges. Pour un électrolyte faible, l'ionisation est partielle : la molarité de ses ions reste inférieure à k × C et sa solution garde des molécules AB.
:::

::: verifie À toi : le sulfate d'aluminium
Une solution de sulfate d'aluminium Al₂(SO₄)₃, électrolyte fort, a pour concentration C = 0,05 mol·L⁻¹. Calcule [Al³⁺] et [SO₄²⁻].

---

Al₂(SO₄)₃(sd) → 2Al³⁺ + 3SO₄²⁻ : [Al³⁺] = 2C = 0,1 mol·L⁻¹ et [SO₄²⁻] = 3C = 0,15 mol·L⁻¹. Contrôle : 3 × 0,1 = 0,3 et 2 × 0,15 = 0,3, les charges se compensent.
:::

::: retenir
Pour un électrolyte fort de concentration C, la molarité d'un ion est son coefficient dans l'équation de dissociation multiplié par C : [i] = k × C.
:::

## 🫗 Partager, diluer, mélanger

On prépare 200 mL d'une solution de chlorure de calcium CaCl₂ à 0,1 mol·L⁻¹ : [Ca²⁺] = 0,1 mol·L⁻¹ et [Cl⁻] = 0,2 mol·L⁻¹. On la partage en deux béchers de 100 mL ; on ajoute 300 mL d'eau au premier ; on mélange le second avec 100 mL d'une solution de chlorure de sodium NaCl à 0,2 mol·L⁻¹.
Dans chacune de ces opérations, qu'est-ce qui change : la quantité d'ions, ou leur molarité ?

| Opération | Quantité de chaque ion | Volume | Molarité |
| --------- | ---------------------- | ------ | -------- |
| partager | divisée comme le volume | divisé | inchangée |
| diluer (ajouter de l'eau) | conservée | augmenté | diminue |
| mélanger deux solutions | somme des deux apports | somme des deux volumes | à recalculer |

Le tableau repose sur une seule idée : l'eau n'apporte ni ne retire aucun ion. On compte donc les ions, n(i) = [i] × V, puis on divise par le volume final.

::: exemple Les trois opérations sur la solution de chlorure de calcium
Données : CaCl₂(sd) → Ca²⁺ + 2Cl⁻, électrolyte fort.

1. Partage : chaque bécher de 100 mL contient la moitié des ions dans la moitié du volume. Les molarités restent [Ca²⁺] = 0,1 mol·L⁻¹ et [Cl⁻] = 0,2 mol·L⁻¹.
2. Dilution du premier bécher : n(Ca²⁺) = 0,1 × 0,1 = 0,01 mol, conservée. Le volume final est 100 + 300 = 400 mL = 0,4 L, et non les 300 mL d'eau ajoutés : [Ca²⁺] = 0,01 / 0,4 = 0,025 mol·L⁻¹ et [Cl⁻] = 2 × 0,025 = 0,05 mol·L⁻¹.
3. Mélange du second bécher avec la solution de NaCl : n(Cl⁻) = 0,2 × 0,1 + 0,2 × 0,1 = 0,04 mol, dans V = 0,1 + 0,1 = 0,2 L, d'où [Cl⁻] = 0,04 / 0,2 = 0,2 mol·L⁻¹.
4. Dans ce mélange, [Ca²⁺] = 0,01 / 0,2 = 0,05 mol·L⁻¹ et [Na⁺] = 0,02 / 0,2 = 0,1 mol·L⁻¹. Contrôle : 2 × 0,05 + 0,1 = 0,2 mol·L⁻¹ de charges positives, autant que de charges négatives ✓.

:::

::: piege
**Erreur : additionner les molarités lors d'un mélange, en écrivant [Cl⁻] = 0,2 + 0,2 = 0,4 mol·L⁻¹.** L'addition tente, puisque les deux solutions apportent des ions chlorure. Mais chaque solution est diluée par l'autre : ce sont les quantités qui s'additionnent (0,02 + 0,02 = 0,04 mol), et on les divise par le volume total, 0,2 L : [Cl⁻] = 0,2 mol·L⁻¹.
:::

::: propriete
**Molarité après une opération.** On calcule la quantité de chaque ion apportée, n = [i] × V, on additionne les quantités d'un même ion, puis [i] = n(total) / V(total), où V(total) est le volume final de la solution.
Cas limite : prélever ou partager une solution ne change aucune molarité ; seule la quantité d'ions du prélèvement est plus petite.
:::

::: verifie À toi : deux chlorures mélangés
On mélange 100 mL d'une solution de chlorure de potassium KCl à 0,3 mol·L⁻¹ et 200 mL d'une solution de chlorure de magnésium MgCl₂ à 0,15 mol·L⁻¹, deux électrolytes forts. Calcule [Cl⁻] dans le mélange.

---

n(Cl⁻) apporté par KCl : 0,3 × 0,1 = 0,03 mol ; par MgCl₂ : 2 × 0,15 × 0,2 = 0,06 mol. Au total 0,09 mol dans 0,1 + 0,2 = 0,3 L : [Cl⁻] = 0,09 / 0,3 = 0,3 mol·L⁻¹, et non 0,3 + 0,3 = 0,6 mol·L⁻¹.
:::

::: retenir
Partager ne change aucune molarité ; diluer ou mélanger conserve les quantités d'ions, que l'on divise par le volume final.
:::

> 🏆 Tu sais désormais reconnaître un électrolyte, prévoir le sens de migration de ses ions, écrire sa dissociation ionique, distinguer un électrolyte fort d'un faible et calculer la molarité de chaque ion d'une solution, même après une dilution ou un mélange. Au chapitre suivant, tu verras que tous les électrolytes ne se dissolvent pas sans limite, et que des ions peuvent se réunir en un précipité.
