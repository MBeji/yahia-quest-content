# 🧬 Les réactions de polymérisation — des petites molécules aux chaînes géantes

> 💡 « Une perle seule ne fait pas un collier. Des milliers de petites molécules accrochées font une matière. »

Ce chapitre répond à sept questions : comment se forme un polymère, comment écrire son équation, que deviennent les groupes du monomère, comment compter les motifs, à quoi servent ces matières, quelles sont leurs propriétés et où la nature fabrique ses propres polymères. On suppose acquis : la réaction d'addition sur la double liaison, les formules semi-développées, la relation n = m / M.

## 🔗 Polymère, monomère et deux façons de s'enchaîner

Une bouteille en plastique, un tissu en nylon et une peinture contiennent tous des molécules géantes. Aucune n'existait au départ : on les a construites à partir de petites molécules.
Comment des petites molécules peuvent-elles s'accrocher les unes aux autres ?

::: definition
**Polymère (ou macromolécule)** — Composé organique de masse molaire élevée, formé par la répétition d'un grand nombre de petites unités.
**Polymérisation** — Réaction qui fabrique le polymère. Par **polyaddition**, des molécules insaturées identiques, les **monomères**, s'ajoutent les unes aux autres. Par **polycondensation**, des molécules différentes, les **hétéromères**, s'unissent en éliminant à chaque liaison une petite molécule, par exemple H₂O ou NH₃.
:::

::: figure En haut, tous les atomes restent dans la chaîne ; en bas, une molécule d'eau part à chaque accrochage
<svg viewBox="0 0 340 200"><title>Comparaison entre une polyaddition et une polycondensation</title>
<text x="170" y="18" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">Polyaddition</text>
<g stroke="#0f172a" stroke-width="2" fill="none"><path d="M82 50 H112"/><path d="M148 50 H178"/><path d="M214 50 H244"/></g>
<g fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"><circle cx="64" cy="50" r="18"/><circle cx="130" cy="50" r="18"/><circle cx="196" cy="50" r="18"/><circle cx="262" cy="50" r="18"/></g>
<path d="M10 92 H330" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5 5"/>
<text x="170" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">Polycondensation</text>
<g stroke="#0f172a" stroke-width="2" fill="none"><path d="M82 142 H112"/><path d="M148 142 H178"/><path d="M214 142 H244"/></g>
<g fill="#0f6e56" stroke="#0f172a" stroke-width="1.5"><circle cx="64" cy="142" r="18"/><circle cx="196" cy="142" r="18"/></g>
<g fill="#f59e0b" stroke="#0f172a" stroke-width="1.5"><rect x="112" y="124" width="36" height="36"/><rect x="244" y="124" width="36" height="36"/></g>
<g font-size="13" font-weight="700" text-anchor="middle" fill="#1d4ed8"><text x="97" y="186">H₂O</text><text x="163" y="186">H₂O</text><text x="229" y="186">H₂O</text></g>
<g stroke="#1d4ed8" stroke-width="1.5" fill="none" stroke-dasharray="3 3"><path d="M97 148 V172"/><path d="M163 148 V172"/><path d="M229 148 V172"/></g>
</svg>
:::

::: exemple Le nylon, une polycondensation
Un diacide HOOC–(CH₂)₄–COOH réagit avec une diamine H₂N–(CH₂)₆–NH₂ : ce sont les hétéromères.

1. Le groupe –COOH d'une molécule rencontre le groupe –NH₂ d'une autre.
2. Il se forme une liaison –CO–NH– et une molécule d'eau part.
3. L'enchaînement continue aux deux bouts : le motif répété est –CO–(CH₂)₄–CO–NH–(CH₂)₆–NH–.
4. Un motif contient deux liaisons –CO–NH– : il a fallu éliminer 2 molécules d'eau par motif.

En négligeant les deux bouts de la chaîne :

$$ n HOOC–(CH₂)₄–COOH + n H₂N–(CH₂)₆–NH₂ → –[CO–(CH₂)₄–CO–NH–(CH₂)₆–NH]ₙ– + 2n H₂O $$

:::

::: piege
**Erreur : appeler « polyaddition » toute réaction qui fabrique un polymère.** On le fait parce que les deux réactions donnent une longue chaîne. Regarde les produits : si une petite molécule sort avec le polymère, c'est une polycondensation.
:::

::: propriete
**Comment les distinguer.** Polyaddition : un monomère insaturé, un seul produit, le polymère. Polycondensation : des hétéromères, le polymère et une petite molécule.
Cas limite : le nylon a un motif qui vient de deux molécules différentes. Son motif ne correspond à aucune des deux prise seule.
:::

::: verifie À toi : un seul produit
Une réaction enchaîne des milliers de molécules CH₂=CHF et ne donne qu'un seul produit. De quel type de polymérisation s'agit-il ?

---

C'est une polyaddition : les molécules sont identiques et insaturées, et rien n'est éliminé.
:::

::: retenir
Polyaddition : des monomères insaturés s'ajoutent sans rien perdre. Polycondensation : des hétéromères s'unissent en éliminant une petite molécule.
:::

## ✏️ Le motif et l'équation d'une polyaddition

Le polyéthène des sacs vient de l'éthène, un gaz. La réaction demande une température, une pression et un catalyseur convenables. Des milliers de molécules s'y enchaînent.
Comment écrire cette réaction en une seule ligne ?

::: definition
**Motif** — Groupe d'atomes qui se répète le long de la chaîne. Dans une polyaddition, c'est le monomère dont la double liaison est devenue simple, avec une liaison libre à chaque bout.
:::

::: figure La double liaison du chloroéthène s'ouvre : le motif a les mêmes atomes et deux liaisons libres
<svg viewBox="0 0 340 130"><title>Passage du chloroéthène au motif du polychlorure de vinyle</title>
<g font-size="17" font-weight="700" text-anchor="middle" fill="#0f172a"><text x="30" y="55">CH₂</text><text x="90" y="55">CH</text><text x="225" y="55">CH₂</text><text x="285" y="55">CH</text></g>
<g stroke="#0f172a" stroke-width="2" fill="none"><path d="M48 46 H74"/><path d="M48 53 H74"/><path d="M90 62 V82"/><path d="M186 49 H206"/><path d="M244 49 H270"/><path d="M302 49 H326"/><path d="M285 62 V82"/></g>
<g font-size="17" font-weight="700" text-anchor="middle" fill="#dc2626"><text x="90" y="101">Cl</text><text x="285" y="101">Cl</text></g>
<path d="M124 49 H158" stroke="#0f6e56" stroke-width="3" fill="none"/><polygon points="168,49 155,42 155,56" fill="#0f6e56"/>
<g font-size="12" text-anchor="middle" fill="#0f172a"><text x="60" y="123">monomère</text><text x="255" y="123">motif</text></g>
</svg>
:::

::: exemple Du monomère à l'équation
Monomère : le chloroéthène (chlorure de vinyle) CH₂=CHCl.

1. On écrit n CH₂=CHCl : il réagit n molécules.
2. On remplace la double liaison par une liaison simple : –CH₂–CHCl–.
3. On met le motif entre parenthèses avec l'indice n : c'est le polychlorure de vinyle (PVC).
4. Vérification : 2n carbones, 3n hydrogènes et n chlores de chaque côté. La formule brute du PVC est C₂ₙH₃ₙClₙ.

$$ n CH₂=CHCl → –(CH₂–CHCl)ₙ– $$

:::

::: piege
**Erreur : garder la double liaison dans le motif, –(CH₂=CHCl)ₙ–.** On recopie le monomère tel quel. Mais chaque carbone aurait alors cinq liaisons : c'est impossible.
:::

::: propriete
**Équation d'une polyaddition.** n monomères donnent –(motif)ₙ–. Pour l'éthène : n CH₂=CH₂ → –(CH₂–CH₂)ₙ–, de formule C₂ₙH₄ₙ.
Cas limite : cette écriture oublie les deux bouts de la chaîne. Ton manuel les écrit : CH₃–CH₂–(CH₂–CH₂)ₙ₋₂–CH=CH₂. Le total reste 2n carbones et 4n hydrogènes.
:::

::: verifie À toi : remonter au monomère
Un polymère a pour motif –CH₂–CF₂–. Écris la formule de son monomère.

---

On remet la double liaison entre les deux carbones de la chaîne, chacun gardant ses atomes : CH₂=CF₂.
:::

::: retenir
Le motif est le monomère dont la double liaison est devenue simple : n CH₂=CHCl → –(CH₂–CHCl)ₙ–.
:::

## 🌿 Des groupes accrochés à la chaîne

Une fenêtre en Plexiglas et une pince à linge en polystyrène viennent de monomères plus encombrés que l'éthène. Ils portent un groupe en plus, parfois deux.
Où vont ces groupes quand la chaîne se forme ?

::: definition
**Groupe latéral (ou branchement)** — Atome ou groupe porté par un carbone de la double liaison. Il reste sur ce carbone, hors de la chaîne principale.
:::

| Monomère                                 | Polymère                             | Motif                |
| ---------------------------------------- | ------------------------------------ | -------------------- |
| propène CH₂=CH–CH₃                       | polypropène (PP)                     | –CH₂–CH(CH₃)–        |
| styrène CH₂=CH–C₆H₅                      | polystyrène (PS)                     | –CH₂–CH(C₆H₅)–       |
| méthacrylate de méthyle CH₂=C(CH₃)COOCH₃ | polyméthacrylate de méthyle (PMMA)   | –CH₂–C(CH₃)(COOCH₃)– |
| tétrafluoroéthène CF₂=CF₂                | polytétrafluoroéthène (PTFE, Téflon) | –CF₂–CF₂–            |

::: figure Morceau de polystyrène : les groupes C₆H₅ pendent d'un carbone sur deux
<svg viewBox="0 0 340 120"><title>Trois motifs de polystyrène enchaînés</title>
<g stroke="#0f172a" stroke-width="2" fill="none"><path d="M4 40 H18"/><path d="M50 40 H68"/><path d="M96 40 H118"/><path d="M150 40 H178"/><path d="M206 40 H228"/><path d="M260 40 H288"/><path d="M316 40 H336"/></g>
<g stroke="#0f6e56" stroke-width="2" fill="none"><path d="M82 48 V72"/><path d="M192 48 V72"/><path d="M302 48 V72"/></g>
<g font-size="15" font-weight="700" text-anchor="middle" fill="#0f172a"><text x="34" y="45">CH₂</text><text x="82" y="45">CH</text><text x="134" y="45">CH₂</text><text x="192" y="45">CH</text><text x="244" y="45">CH₂</text><text x="302" y="45">CH</text></g>
<g font-size="15" font-weight="700" text-anchor="middle" fill="#0f6e56"><text x="82" y="92">C₆H₅</text><text x="192" y="92">C₆H₅</text><text x="302" y="92">C₆H₅</text></g>
</svg>
:::

::: exemple Le propène devient polypropène

1. Les deux carbones de la double liaison sont ceux de CH₂= et de =CH–.
2. Eux seuls entrent dans la chaîne ; le CH₃ reste accroché au second.
3. n CH₂=CH–CH₃ → –(CH₂–CH(CH₃))ₙ–.
4. Contrôle : le motif a 3 carbones et 6 hydrogènes, comme C₃H₆.

:::

::: piege
**Erreur : allonger la chaîne avec le groupe, –(CH₂–CH₂–CH₂)ₙ–.** On lit la formule du propène en ligne. Or le CH₃ n'est pas un carbone de la double liaison : il reste en branchement.
:::

::: propriete
**Règle.** Seuls les deux carbones de la double liaison forment la chaîne ; chacun garde ses groupes.
Cas limite : un carbone peut porter deux groupes, comme dans le PMMA, ou les deux carbones peuvent être substitués, comme dans le PTFE.
:::

::: verifie À toi : l'acrylonitrile
Écris le motif du polymère obtenu à partir de CH₂=CH–CN.

---

La double liaison relie CH₂ et CH : elle devient simple et le groupe CN reste sur son carbone. Le motif est –CH₂–CH(CN)–.
:::

::: retenir
Seuls les carbones de la double liaison forment la chaîne ; les autres groupes restent en branchement.
:::

## 🔢 Le degré de polymérisation

Un polypropène a pour masse molaire 54 600 g·mol⁻¹. On ne peut pas compter ses motifs un par un.
Combien de molécules de propène contient une macromolécule ?

::: definition
**Degré de polymérisation n** — Nombre de motifs d'une macromolécule. Dans un échantillon, c'est une moyenne, car les chaînes n'ont pas toutes la même longueur.
:::

En polyaddition, rien n'est perdu : un motif a la même masse molaire que le monomère.

$$ M(polymère) = n × M(monomère) $$

::: exemple Des sacs en polypropène
Données : M(PP) = 54 600 g·mol⁻¹ ; M(C) = 12 et M(H) = 1 g·mol⁻¹ ; 1 000 sacs de 13,65 g chacun.

1. M(C₃H₆) = 36 + 6 = 42 g·mol⁻¹.
2. n = 54 600 / 42 = 1 300 motifs.
3. Masse totale : 1 000 × 13,65 = 13 650 g.
4. Quantité de macromolécules : 13 650 / 54 600 = 0,25 mol.
5. Quantité de propène consommée : 13 650 / 42 = 325 mol, soit 1 300 fois plus.

:::

::: piege
**Erreur : confondre les moles de polymère et les moles de monomère.** On divise la masse par 42 alors qu'on cherche des macromolécules. Une mole de macromolécules contient n moles de motifs : diviser par M(polymère) compte les chaînes.
:::

::: propriete
**Trois relations.** n = M(polymère) / M(monomère) ; quantité de polymère = m / M(polymère) ; en polyaddition totale, masse de monomère consommé = masse de polymère.
Cas limite : en polycondensation, une petite molécule part. La masse du polymère est alors plus petite que la somme des masses des réactifs.
:::

::: verifie À toi : un polystyrène
Un polystyrène a pour masse molaire 52 000 g·mol⁻¹. Calcule son degré de polymérisation. Données : M(styrène) = 104 g·mol⁻¹.

---

Le motif pèse autant que le styrène : n = 52 000 / 104 = 500.
:::

::: retenir
n = M(polymère) / M(monomère) en polyaddition ; m / M(polymère) donne les moles de chaînes.
:::

## 🏭 Les polymères courants et leurs usages

Un sachet souple et un casier à bouteilles rigide sont tous deux en polyéthène.
Comment un même motif peut-il donner deux matières différentes ?

::: definition
**PEHD et PEBD** — Polyéthène haute densité et polyéthène basse densité. Le procédé de fabrication (température et pression) change les propriétés.
:::

| Fabrication     | PEHD                                       | PEBD                                               |
| --------------- | ------------------------------------------ | -------------------------------------------------- |
| température     | 90 °C                                      | 200 °C                                             |
| pression        | 10 bars                                    | 2 500 bars                                         |
| usages typiques | réservoirs, canalisations, caisses rigides | films pour serres, sachets, jouets, tuyaux souples |

| Polymère | Exemples d'usages                                                    |
| -------- | -------------------------------------------------------------------- |
| PVC      | gaines électriques, gouttières, fibres textiles (Rhovyl), bouteilles |
| PS       | pots de yaourt, pinces à linge, stylos à bille, brosses à dents      |
| PMMA     | Plexiglas : enseignes lumineuses, optiques de voiture, lentilles     |

::: exemple Lire le tableau
Une usine règle son réacteur à 200 °C et 2 500 bars.

1. Ces conditions sont celles de la colonne PEBD.
2. Le produit est souple, même à basse température.
3. Il convient à des films pour serres ou à des sachets, pas à une caisse rigide.

:::

::: piege
**Erreur : penser que « haute densité » veut dire « haute pression ».** Les deux mots se ressemblent. Le tableau montre le contraire : le PEHD se fait à 10 bars et le PEBD à 2 500 bars.
:::

::: propriete
**PEHD et PEBD.** Le PEHD, plutôt rigide, se fabrique à basse température et basse pression ; le PEBD, plutôt souple, à haute température et haute pression.
Cas limite : certains usages, comme les tuyaux ou l'emballage, existent avec les deux.
:::

::: verifie À toi : une serre
Un agriculteur veut un film pour couvrir sa serre. Quel polyéthène choisir, et sous quelle pression a-t-il été fabriqué ?

---

Le PEBD, souple, fabriqué sous 2 500 bars.
:::

::: retenir
PEHD : 90 °C, 10 bars, rigide. PEBD : 200 °C, 2 500 bars, souple.
:::

## 🛡️ Les propriétés des polymères

Les polymères ont remplacé le bois et le verre dans beaucoup d'objets.
Qu'ont-ils donc de si pratique ?

::: definition
**Densité d'un matériau** — Comparaison de sa masse à celle du même volume d'eau. Un litre d'eau pèse 1 kg : un litre d'un matériau de densité d pèse d kg.
:::

| Propriété            | Ce que dit la mesure ou l'observation                                                 |
| -------------------- | ------------------------------------------------------------------------------------- |
| légèreté             | densité le plus souvent de 0,9 à 1,8 (compact) ; environ 0,01 (expansé, plein de gaz) |
| optique              | plusieurs sont transparents ; certains, comme le PMMA, plus que le verre              |
| imperméabilité       | ils retiennent bien les liquides et, en général, les gaz : canalisations, récipients  |
| stabilité thermique  | faible en général ; le PTFE (Téflon) fait exception                                   |
| propriété électrique | isolants : revêtement des câbles                                                      |
| résistance aux chocs | variable : PS, PMMA et PVC sont fragiles                                              |

::: exemple Un panneau en polystyrène expansé
Un panneau d'isolation occupe 20 L et sa densité est 0,01.

1. 20 L d'eau pèseraient 20 kg.
2. Le panneau pèse 20 × 0,01 = 0,2 kg, soit 200 g.
3. On le porte d'une main : c'est le gaz enfermé qui le rend si léger.

:::

::: piege
**Erreur : croire que brûler du PVC donne seulement du CO₂ et de l'eau.** Le PVC contient du chlore : sa combustion dégage du chlorure d'hydrogène HCl, un gaz toxique. Il ne faut pas brûler les objets en PVC.
:::

::: propriete
**Des qualités et des limites.** Les polymères sont en général légers, isolants et imperméables, mais craignent la chaleur, à quelques exceptions près comme le PTFE.
Cas limite : un plastifiant ajouté au PVC le rend assez résistant pour des pare-chocs.
:::

::: verifie À toi : dans l'eau
Un morceau compact de polymère a une densité de 0,9. Flotte-t-il sur l'eau ?

---

Oui : à volume égal, il pèse moins que l'eau (0,9 kg par litre contre 1 kg).
:::

::: retenir
Légers, imperméables et isolants, les polymères craignent la chaleur, à quelques exceptions près comme le PTFE.
:::

## 🌾 Les polymères naturels : amidon et glycogène

Le pain, le maïs et la pomme de terre nourrissent, sans avoir le goût du sucre.
Sous quelle forme le sucre s'y cache-t-il ?

::: definition
**Amidon et glycogène** — Polymères naturels formés d'un grand nombre de molécules de glucose. L'amidon est la réserve de certains végétaux ; le glycogène est celle du foie et des muscles.
:::

::: exemple Le test à l'eau iodée

1. On dépose une goutte d'eau iodée sur une pomme de terre coupée.
2. La goutte prend une teinte bleu foncé.
3. Cette teinte révèle la présence d'amidon.
4. Dans la bouche, l'enzyme amylase de la salive commence à découper l'amidon. La digestion s'achève plus loin et donne du glucose, assimilé par le corps.

:::

::: piege
**Erreur : placer le glycogène dans les plantes.** Les deux réserves sont faites de glucose, d'où la confusion. L'amidon est végétal, le glycogène est animal.
:::

::: propriete
**Synthétique ou naturel.** Le polyéthène ou le PVC sont fabriqués par l'homme ; l'amidon et le glycogène par les êtres vivants.
Cas limite : le glucose seul n'est pas un polymère, c'est l'unité qui les construit.
:::

::: verifie À toi : un épi de blé
Quel polymère de réserve trouve-t-on dans un grain de blé ?

---

Le blé est un végétal : il met son glucose en réserve sous forme d'amidon.
:::

::: retenir
Amidon (végétaux) et glycogène (foie, muscles) sont des polymères naturels du glucose.
:::

> 🏆 Tu sais lire une chaîne, écrire sa fabrication et compter ses motifs. Le programme de chimie organique est bouclé.
