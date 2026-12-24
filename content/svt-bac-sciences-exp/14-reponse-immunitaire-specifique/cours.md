# ⚔️ La réponse immunitaire spécifique — du premier contact à l'élimination

> 💡 «Des bactéries échappent à la phagocytose et se multiplient. Les lymphocytes, eux, commencent par reconnaître, puis se multiplient à leur tour.»

Au chapitre précédent, tu as rencontré les acteurs : lymphocytes B et T, leurs récepteurs, les anticorps et les organes lymphoïdes. Ici, on les voit agir **dans le temps** : d'abord l'**induction** (reconnaissance puis activation), ensuite l'**amplification** (prolifération puis différenciation), enfin la phase **effectrice** (élimination de l'antigène). L'induction et l'amplification se déroulent surtout dans les organes lymphoïdes périphériques, comme la rate et les ganglions ; les effecteurs agissent ensuite là où se trouve l'antigène.

## 🔍 Reconnaître l'antigène : le début de l'induction

Une bactérie entre dans un ganglion. Un LB peut la toucher directement, mais un LT ne « voit » rien tant qu'elle est libre.
Comment chaque lymphocyte reconnaît-il l'antigène ?

::: definition
**CPAg** (cellule présentatrice de l'antigène) : cellule qui fragmente un antigène et en expose des morceaux sur sa membrane, associés à ses molécules HLA. Ce sont surtout les **macrophages** ; les LB peuvent aussi jouer ce rôle.
**Phase d'induction** : reconnaissance de l'antigène, puis activation des lymphocytes.
:::

Le LB fixe l'antigène **libre** grâce à son immunoglobuline de surface. Le LT, avec son TCR, ne reconnaît qu'un fragment **présenté** : c'est la **double reconnaissance** (HLA du soi + peptide du non-soi).

| Lymphocyte | Ce qu'il reconnaît | Molécule HLA |
| --- | --- | --- |
| LB | antigène libre (ou à la surface d'une cellule) | aucune n'est nécessaire |
| LT4 | peptide présenté par une CPAg | HLA de classe II |
| LT8 | peptide présenté par une CPAg ou une cellule cible | HLA de classe I |

::: figure Le même déterminant antigénique est présenté de deux façons : sur HLA II au LT4, sur HLA I au LT8
<svg viewBox="0 0 340 220">
<title>Un macrophage présente un déterminant antigénique à un LT4 et à un LT8</title>
<circle cx="84" cy="112" r="62" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/>
<text x="84" y="106" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">macrophage</text>
<text x="84" y="121" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">(CPAg)</text>
<rect x="139" y="70" width="26" height="8" rx="2" fill="#16a34a" stroke="#0f172a" stroke-width="1"/>
<polygon points="170,68 176,78.2 164,78.2" fill="#dc2626" stroke="#0f172a" stroke-width="1"/>
<rect x="139" y="146" width="26" height="8" rx="2" fill="#db2777" stroke="#0f172a" stroke-width="1"/>
<polygon points="170,144 176,154.2 164,154.2" fill="#dc2626" stroke="#0f172a" stroke-width="1"/>
<circle cx="232" cy="58" r="32" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/>
<text x="238" y="62" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">LT4</text>
<circle cx="232" cy="164" r="32" fill="#c7d2fe" stroke="#0f172a" stroke-width="1.5"/>
<text x="238" y="168" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">LT8</text>
<path d="M204 67 L176 72 L204 77" fill="none" stroke="#1d4ed8" stroke-width="3" stroke-linejoin="round"/>
<path d="M204 145 L176 150 L204 155" fill="none" stroke="#1d4ed8" stroke-width="3" stroke-linejoin="round"/>
<text x="152" y="44" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">HLA II</text>
<line x1="152" y1="49" x2="152" y2="68" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<text x="152" y="193" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">HLA I</text>
<line x1="152" y1="182" x2="152" y2="156" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<text x="188" y="116" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">TCR</text>
<line x1="188" y1="103" x2="188" y2="80" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<line x1="188" y1="121" x2="188" y2="142" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<polygon points="20,200 26,210.2 14,210.2" fill="#dc2626" stroke="#0f172a" stroke-width="1"/>
<text x="32" y="210" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">= déterminant antigénique</text>
</svg>
:::

Sur le schéma, les deux fragments rouges sont identiques ; seule la molécule HLA qui les porte diffère, et avec elle le lymphocyte qui les reconnaît par son TCR.

::: exemple Suivre une bactérie jusqu'aux lymphocytes

1. Le macrophage **ingère** la bactérie et la **fragmente** : des peptides apparaissent.
2. Il les place sur des molécules HLA et les expose sur sa membrane.
3. Un LT4 dont le TCR correspond à « HLA II + peptide » s'y lie ; un LT8 correspondant à « HLA I + peptide » aussi.
4. Un LB, lui, a fixé la bactérie par ses Ig ; il l'**endocyte**, la découpe et présente à son tour un peptide sur HLA II à un LT4.

:::

::: piege
**Erreur : associer le LT4 au HLA I et le LT8 au HLA II.** Le chiffre « 4 » ou « 8 » ne renvoie pas à une classe de HLA. Retiens le couple : LT4 avec HLA **II**, LT8 avec HLA **I**.
:::

> ⚠️ Autre piège : croire qu'un LT lit un antigène libre dans le plasma. Sans présentation sur une molécule HLA, son TCR ne le reconnaît pas.

La reconnaissance par le LT se fait « dans le contexte du soi » : le peptide doit être porté par un HLA que ce LT sait lire, donc celui du sujet (ou d'un vrai jumeau, qui a les mêmes).

::: verifie À toi : un LB présentateur
Un LB a fixé un antigène, l'a endocyté et découpé. Que peut-il encore faire avec un fragment ?

---

Le présenter à un LT4, associé à une molécule HLA de classe II : le LB joue alors le rôle de CPAg.
:::

::: retenir
LB : antigène libre ; LT4 : peptide sur HLA II ; LT8 : peptide sur HLA I ; CPAg : surtout le macrophage.
:::

## 🎯 La sélection clonale : l'antigène trie

L'organisme possède des millions de clones de lymphocytes, chacun avec un seul type de récepteur, et cela avant tout microbe.
Lesquels entrent en action quand un antigène arrive ?

::: definition
**Répertoire immunologique** : l'ensemble des clones préexistants, avec leurs récepteurs variés. **Sélection clonale** : l'antigène retient les seuls lymphocytes dont le récepteur est complémentaire de l'un de ses déterminants ; eux seuls vont se multiplier.
:::

::: figure L'antigène ne se fixe que sur le LB3, qui se multiplie en un clone identique
<svg viewBox="0 -32 340 246">
<title>Quatre LB aux récepteurs différents, un seul reconnaît l'antigène et se multiplie</title>
<circle cx="40" cy="72" r="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/>
<line x1="40" y1="46" x2="40" y2="34" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="40" cy="28" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<text x="40" y="77" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB1</text>
<circle cx="113" cy="72" r="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/>
<line x1="113" y1="46" x2="113" y2="34" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/>
<rect x="107" y="22" width="12" height="12" rx="0" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<text x="113" y="77" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB2</text>
<circle cx="186" cy="72" r="26" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<line x1="186" y1="46" x2="186" y2="34" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/>
<polygon points="186,21 193,32.9 179,32.9" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
<text x="186" y="77" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB3</text>
<circle cx="259" cy="72" r="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/>
<line x1="259" y1="46" x2="259" y2="34" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/>
<polygon points="259,20 266,28 259,36 252,28" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<text x="259" y="77" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB4</text>
<polygon points="186,-26 194,-12.4 178,-12.4" fill="#dc2626" stroke="#0f172a" stroke-width="1"/>
<text x="202" y="-14" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">antigène</text>
<line x1="186" y1="-8" x2="186.0" y2="11.2" stroke="#dc2626" stroke-width="2" stroke-linecap="round"/><polygon points="186.0,16.0 189.5,8.8 182.5,8.8" fill="#dc2626"/>
<line x1="186" y1="100" x2="186.0" y2="123.2" stroke="#475569" stroke-width="2" stroke-linecap="round"/><polygon points="186.0,128.0 189.5,120.8 182.5,120.8" fill="#475569"/>
<text x="196" y="118" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">sélection puis mitoses</text>
<circle cx="90" cy="162" r="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<text x="90" y="167" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB3</text>
<polygon points="90,128 96,138.2 84,138.2" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
<circle cx="154" cy="162" r="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<text x="154" y="167" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB3</text>
<polygon points="154,128 160,138.2 148,138.2" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
<circle cx="218" cy="162" r="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<text x="218" y="167" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB3</text>
<polygon points="218,128 224,138.2 212,138.2" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
<circle cx="282" cy="162" r="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<text x="282" y="167" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">LB3</text>
<polygon points="282,128 288,138.2 276,138.2" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
<text x="186" y="204" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">clone du LB3</text>
</svg>
:::

Sur le dessin, les récepteurs de LB1, LB2 et LB4 ne correspondent pas à l'antigène : ces cellules restent au repos.

::: exemple Comparer deux infections

1. Le virus V entre : ses déterminants retiennent quelques lymphocytes au récepteur complémentaire ; leur clone grossit.
2. Plus tard, la bactérie Q entre : elle retient **d'autres** lymphocytes, donc un autre clone.
3. Conclusion : la réponse est **spécifique** parce que chaque antigène choisit son clone.

:::

::: piege
**Erreur : croire que l'antigène active tous les lymphocytes.** L'infection gonfle les ganglions, on imagine que tout se multiplie. En fait seuls les clones sélectionnés prolifèrent ; les autres attendent leur propre antigène.
:::

::: verifie À toi : qui existait avant ?
Un antigène fabriqué au laboratoire, jamais rencontré dans la nature, provoque une réponse. Que peut-on en déduire sur les lymphocytes ?

---

Des lymphocytes au récepteur complémentaire existaient déjà dans le répertoire : l'antigène les a sélectionnés, il n'a pas fabriqué leur récepteur.
:::

::: retenir
Les clones préexistent ; l'antigène sélectionne ceux qui lui correspondent.
:::

## 🤝 La coopération entre cellules : personne n'agit seul

Un lymphocyte B reconnaît l'antigène tout seul, alors on pourrait croire qu'il produit seul les anticorps.
Est-ce vrai ?

::: definition
**Coopération cellulaire** : collaboration des macrophages et des lymphocytes, qui communiquent par contacts et par messagers chimiques.
:::

Des macrophages M1, des LB1 et des LT1 d'un sujet malade sont cultivés, et l'on dose les gammaglobulines (les anticorps).

| Culture | Cellules présentes | Gammaglobulines |
| --- | --- | --- |
| 1 | M1 | nulle |
| 2 | LB1 | très faible |
| 3 | LT1 | nulle |
| 4 | M1 + LB1 + LT1 | très importante |
| 5 | M1 + LB1 | très faible |
| 6 | M1 + LT1 | nulle |
| 7 | LB1 + LT1 | très faible |

Claman (1966) confirme chez la souris la coopération entre LB et LT. Des souris privées de thymus puis irradiées reçoivent un antigène, des globules rouges de mouton, après une injection de lymphocytes. Une semaine plus tard, leur sérum agglutine-t-il ces globules ?

| Lot | Lymphocytes reçus | Sérum + globules de mouton |
| --- | --- | --- |
| 1 | LB seuls | pas d'agglutination |
| 2 | LT seuls | pas d'agglutination |
| 3 | LB et LT | agglutination |
| 4 | témoin non traité | agglutination |

::: exemple Exploiter les sept cultures

1. Les LB sont présents partout où l'on mesure des gammaglobulines : ce sont eux qui fournissent les producteurs.
2. LB seuls (culture 2), avec macrophages (5) ou avec LT (7) : production très faible.
3. Les trois ensemble (4) : production très importante.
4. Conclusion : une forte production d'anticorps exige la coopération macrophages, LT et LB.

:::

::: piege
**Erreur : attribuer les anticorps aux seuls LB.** Les LB sont bien à l'origine des cellules productrices, mais sans aide la production reste très faible ou nulle.
:::

::: verifie À toi : Claman
Dans l'expérience de Claman, quel lot montre que les LT seuls ne produisent pas d'anticorps ?

---

Le lot 2 : il ne reçoit que des LT, et son sérum n'agglutine pas. Le lot 3, avec LB et LT, agglutine.
:::

::: retenir
Une forte production d'anticorps exige macrophages, LT4 et LB : s'il en manque un, elle est très faible ou nulle.
:::

## 📨 L'activation : les interleukines

Les cellules doivent se « parler ». Or le surnageant (le liquide) d'une culture de LT activés, sans aucune cellule, fait proliférer d'autres lymphocytes.
Que contient ce liquide ?

::: definition
**Interleukines** : protéines sécrétées par des cellules de l'immunité, qui agissent à distance sur d'autres cellules immunitaires. **IL1** : libérée par le macrophage, elle active les LT qui ont reconnu l'antigène. **IL2** : libérée par les LT4 activés, elle fait proliférer et se différencier les lymphocytes activés.
:::

::: figure Deux messagers en relais : l'IL1 du macrophage vers les LT, puis l'IL2 du LT4 vers lui-même, les LB et les LT8
<svg viewBox="0 0 340 180">
<title>L'IL1 du macrophage agit sur le LT4 et le LT8, puis l'IL2 du LT4 agit sur le LT4, le LB et le LT8</title>
<rect x="8" y="76" width="96" height="44" rx="8" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/>
<text x="56" y="102" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">macrophage</text>
<rect x="140" y="76" width="64" height="44" rx="8" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/>
<text x="172" y="103" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">LT4</text>
<line x1="104" y1="98" x2="135.2" y2="98.0" stroke="#b45309" stroke-width="2.5" stroke-linecap="round"/><polygon points="140.0,98.0 132.8,94.5 132.8,101.5" fill="#b45309"/>
<path d="M56 120 L56 160 L254 160" fill="none" stroke="#b45309" stroke-width="2.5" stroke-linejoin="round"/><polygon points="262,160 254.8,156.5 254.8,163.5" fill="#b45309"/>
<text x="122" y="154" text-anchor="middle" font-size="11" font-weight="600" fill="#b45309">IL1</text>
<text x="122" y="90" text-anchor="middle" font-size="11" font-weight="600" fill="#b45309">IL1</text>
<path d="M156 76 C130 26 214 26 188 70" fill="none" stroke="#1d4ed8" stroke-width="2.5"/>
<polygon points="187,75 185,64 194,69" fill="#1d4ed8"/>
<text x="172" y="30" text-anchor="middle" font-size="11" font-weight="600" fill="#1d4ed8">IL2 sur lui-même</text>
<rect x="262" y="24" width="66" height="40" rx="8" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<text x="295" y="49" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">LB</text>
<rect x="262" y="132" width="66" height="40" rx="8" fill="#c7d2fe" stroke="#0f172a" stroke-width="1.5"/>
<text x="295" y="157" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">LT8</text>
<line x1="204" y1="88" x2="258.0" y2="50.7" stroke="#1d4ed8" stroke-width="2.5" stroke-linecap="round"/><polygon points="262.0,48.0 254.1,49.2 258.0,55.0" fill="#1d4ed8"/>
<line x1="204" y1="108" x2="258.0" y2="145.3" stroke="#1d4ed8" stroke-width="2.5" stroke-linecap="round"/><polygon points="262.0,148.0 258.0,141.0 254.1,146.8" fill="#1d4ed8"/>
<text x="225" y="58" text-anchor="middle" font-size="11" font-weight="600" fill="#1d4ed8">IL2</text>
<text x="225" y="144" text-anchor="middle" font-size="11" font-weight="600" fill="#1d4ed8">IL2</text>
</svg>
:::

Le LT4 activé par l'IL1 devient la source de l'IL2 ; on l'appelle alors **LT auxiliaire** (ou helper, LTh) une fois différencié.

::: exemple Exploiter la culture de surnageant

1. Des LT stimulés sont cultivés ; on prélève le **surnageant**, sans les cellules.
2. On l'ajoute à des cultures de lymphocytes T ou B eux-mêmes activés : ils prolifèrent. Sans surnageant (témoins), aucune prolifération.
3. L'analyse montre une substance protéique : une interleukine.
4. Conclusion : les cellules communiquent par des messagers chimiques, pas seulement par contact.

:::

Une interleukine ne reconnaît pas l'antigène : elle agit sur les lymphocytes **déjà activés**, qui portent le récepteur correspondant. Le **premier signal** est la reconnaissance de l'antigène ; l'interleukine vient ensuite.

::: piege
**Erreur : confondre IL1 et IL2, ou croire qu'une interleukine agit sur n'importe quel lymphocyte.** IL1 vient du macrophage, IL2 des LT4 ; aucune ne remplace la sélection par l'antigène.
:::

::: verifie À toi : sans LT4
Des lymphocytes activés attendent leur signal. Si les LT4 sont absents, quel messager manquera ?

---

L'IL2, qui provient des LT4 activés : la multiplication des LB et des LT8 sera très réduite.
:::

::: retenir
IL1 (macrophage) active les LT ; IL2 (LT4) fait proliférer les lymphocytes activés.
:::

## 🧫 Amplification : prolifération puis différenciation

Quelques lymphocytes seulement ont été sélectionnés, pour des millions de bactéries.
Comment l'armée devient-elle assez grande et spécialisée ?

::: definition
**Prolifération** : multiplication par mitoses des lymphocytes activés, qui donne un clone identique. **Différenciation** : certaines cellules du clone deviennent des cellules **effectrices** spécialisées, les autres des cellules **à mémoire**.
:::

| Lymphocyte de départ | Cellules effectrices | Cellules à mémoire |
| --- | --- | --- |
| LB | **plasmocytes** (sécrètent les anticorps) | LB mémoire |
| LT8 | **LT cytotoxiques** (LTc) | LT8 mémoire |
| LT4 | LT auxiliaires (LTh) | LT4 mémoire |

Les LTc apparaissent après la multiplication des LT8 : ils en dérivent.

::: figure Courbes d'illustration : les LB augmentent d'abord, puis les plasmocytes, puis les anticorps
<svg viewBox="0 0 340 198">
<title>Évolution illustrative des LB, des plasmocytes et des anticorps après une infection</title>
<line x1="40" y1="170" x2="325.2" y2="170.0" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="330.0,170.0 322.8,166.5 322.8,173.5" fill="#0f172a"/>
<line x1="40" y1="170" x2="40.0" y2="20.8" stroke="#0f172a" stroke-width="1.5" stroke-linecap="round"/><polygon points="40.0,16.0 36.5,23.2 43.5,23.2" fill="#0f172a"/>
<text x="185" y="190" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">temps après l'infection</text>
<text x="16" y="95" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a" transform="rotate(-90 16 95)">quantité</text>
<polyline points="40,150 70,148 105,45 125,42 160,120 190,135 320,135" fill="none" stroke="#15803d" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
<polyline points="40,168 122,166 145,110 172,55 202,55 235,130 270,155 320,160" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="7 4"/>
<polyline points="40,168 145,164 175,130 207,75 240,60 280,62 320,85" fill="none" stroke="#7c3aed" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="2 4"/>
<text x="98" y="36" text-anchor="middle" font-size="12" font-weight="600" fill="#15803d">LB</text>
<text x="184" y="44" text-anchor="middle" font-size="12" font-weight="600" fill="#b91c1c">plasmocytes</text>
<text x="285" y="52" text-anchor="middle" font-size="12" font-weight="600" fill="#6d28d9">anticorps</text>
</svg>
:::

Le nombre de LB baisse quand les plasmocytes apparaissent, puisqu'une partie des LB se transforme en plasmocytes.

::: figure Le plasmocyte est équipé pour fabriquer et exporter des protéines
<svg viewBox="0 0 340 208">
<title>Plasmocyte : noyau, réticulum endoplasmique rugueux, mitochondries et vésicule d'exocytose</title>
<ellipse cx="120" cy="100" rx="104" ry="86" fill="#fef9c3" stroke="#0f172a" stroke-width="2"/>
<circle cx="86" cy="110" r="32" fill="#c4b5fd" stroke="#0f172a" stroke-width="1.5"/>
<path d="M100.3 70.5 A42 42 0 0 1 120.4 133.9" fill="none" stroke="#0f766e" stroke-width="4" stroke-linecap="round"/>
<path d="M103.7 61.1 A52 52 0 0 1 128.6 139.6" fill="none" stroke="#0f766e" stroke-width="4" stroke-linecap="round"/>
<path d="M107.1 51.7 A62 62 0 0 1 136.8 145.3" fill="none" stroke="#0f766e" stroke-width="4" stroke-linecap="round"/>
<g transform="rotate(-20 70 42)"><ellipse cx="70" cy="42" rx="16" ry="8" fill="#fdba74" stroke="#0f172a" stroke-width="1.5"/><path d="M61 42 L65 38 L69 45 L74 38 L79 42" fill="none" stroke="#0f172a" stroke-width="1"/></g>
<g transform="rotate(35 176 142)"><ellipse cx="176" cy="142" rx="16" ry="8" fill="#fdba74" stroke="#0f172a" stroke-width="1.5"/><path d="M167 142 L171 138 L175 145 L180 138 L185 142" fill="none" stroke="#0f172a" stroke-width="1"/></g>
<g transform="rotate(0 96 170)"><ellipse cx="96" cy="170" rx="16" ry="8" fill="#fdba74" stroke="#0f172a" stroke-width="1.5"/><path d="M87 170 L91 166 L95 173 L100 166 L105 170" fill="none" stroke="#0f172a" stroke-width="1"/></g>
<circle cx="188" cy="70" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
<circle cx="184" cy="67" r="2" fill="#7c3aed" stroke="#7c3aed" stroke-width="1"/>
<circle cx="192" cy="70" r="2" fill="#7c3aed" stroke="#7c3aed" stroke-width="1"/>
<circle cx="186" cy="75" r="2" fill="#7c3aed" stroke="#7c3aed" stroke-width="1"/>
<path d="M240 56.4 L240 48 L234.6 41.4 M240 48 L245.4 41.4" fill="none" stroke="#7c3aed" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" transform="rotate(90 240 48)"/>
<path d="M240 70.4 L240 62 L234.6 55.4 M240 62 L245.4 55.4" fill="none" stroke="#7c3aed" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" transform="rotate(90 240 62)"/>
<path d="M240 88.4 L240 80 L234.6 73.4 M240 80 L245.4 73.4" fill="none" stroke="#7c3aed" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" transform="rotate(90 240 80)"/>
<text x="294" y="100" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">anticorps</text>
<text x="294" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">libérés</text>
<line x1="276" y1="90" x2="252" y2="72" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<text x="262" y="26" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">vésicule</text>
<line x1="258" y1="22" x2="196" y2="66" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<text x="262" y="146" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">mitochondrie</text>
<line x1="258" y1="142" x2="188" y2="143" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<text x="236" y="176" text-anchor="start" font-size="11" font-weight="600" fill="#0f172a">RE rugueux</text>
<line x1="232" y1="172" x2="129" y2="142" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
<text x="46" y="200" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">noyau</text>
<line x1="46" y1="188" x2="72" y2="126" stroke="#475569" stroke-width="1" stroke-linecap="round"/>
</svg>
:::

Dans ce dessin, le **réticulum endoplasmique rugueux** synthétise l'anticorps, les **mitochondries** fournissent l'énergie et les vésicules le libèrent par **exocytose**. D'après le manuel, un plasmocyte produit jusqu'à 5 000 molécules d'anticorps identiques par seconde. Un plasmocyte ne se divise plus : il sécrète.

::: exemple Du clone aux anticorps

1. Un LB sélectionné et activé par IL2 se divise : un clone apparaît, avec les mêmes gènes d'immunoglobuline.
2. Une partie du clone devient plasmocytes : ils sécrètent un anticorps de même spécificité que le récepteur du LB de départ.
3. Le reste devient LB mémoire, gardés longtemps.

:::

::: piege
**Erreur : confondre multiplication et différenciation.** Les mitoses donnent plus de cellules identiques ; la différenciation change leur structure et leur rôle. Un LB n'est pas un plasmocyte.
:::

> ⚠️ Autre piège : croiser les lignées. Les plasmocytes viennent des LB ; les LTc viennent des LT8, non des LT4.

::: verifie À toi : deux cellules d'un même clone
Dans un clone de LB, une cellule est devenue plasmocyte, une autre LB mémoire. Ont-elles les mêmes gènes d'immunoglobuline ?

---

Oui : elles descendent du même LB par mitoses. La différenciation a changé leur structure et leur rôle, pas la spécificité de leur immunoglobuline.
:::

::: retenir
Prolifération (mitoses) puis différenciation : LB en plasmocytes, LT8 en LTc ; une réserve en cellules à mémoire.
:::

## 🧲 Phase effectrice humorale : les anticorps agissent

Les plasmocytes ont libéré des anticorps dans le sang. Ils ne « mangent » rien.
Comment l'antigène est-il donc éliminé ?

::: definition
**Complexe immun** : assemblage d'un antigène et des anticorps spécifiques fixés sur lui. **Neutralisation** : l'antigène fixé ne peut plus agir. **Complément** : ensemble de protéines du sérum, activé par les complexes immuns. **Opsonisation** : les anticorps fixés sur l'antigène facilitent sa capture par un phagocyte.
:::

::: figure Trois suites de la fixation des anticorps : bloquer, percer, faire capturer
<svg viewBox="0 0 340 144">
<title>Trois effets des anticorps : neutralisation, action du complément, opsonisation</title>
<text x="58" y="16" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">neutralisation</text>
<circle cx="58" cy="76" r="13" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/>
<text x="58" y="80" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">T</text>
<path d="M58 61.6 L58 49 L49.9 39.1 M58 49 L66.1 39.1" fill="none" stroke="#7c3aed" stroke-width="3.15" stroke-linecap="round" stroke-linejoin="round" transform="rotate(180 58 49)"/>
<path d="M31 88.6 L31 76 L22.9 66.1 M31 76 L39.1 66.1" fill="none" stroke="#7c3aed" stroke-width="3.15" stroke-linecap="round" stroke-linejoin="round" transform="rotate(90 31 76)"/>
<path d="M85 88.6 L85 76 L76.9 66.1 M85 76 L93.1 66.1" fill="none" stroke="#7c3aed" stroke-width="3.15" stroke-linecap="round" stroke-linejoin="round" transform="rotate(-90 85 76)"/>
<text x="58" y="132" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">toxine T bloquée</text>
<line x1="114" y1="8" x2="114" y2="140" stroke="#94a3b8" stroke-width="1" stroke-linecap="round"/>
<text x="170" y="16" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">complément</text>
<rect x="144" y="66" width="52" height="28" rx="14" fill="#bae6fd" stroke="#0f172a" stroke-width="1.5"/>
<path d="M155 67.6 L155 55 L146.9 45.1 M155 55 L163.1 45.1" fill="none" stroke="#7c3aed" stroke-width="3.15" stroke-linecap="round" stroke-linejoin="round" transform="rotate(180 155 55)"/>
<path d="M188 67.6 L188 55 L179.9 45.1 M188 55 L196.1 45.1" fill="none" stroke="#7c3aed" stroke-width="3.15" stroke-linecap="round" stroke-linejoin="round" transform="rotate(180 188 55)"/>
<rect x="158" y="89" width="8" height="12" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
<rect x="178" y="89" width="8" height="12" rx="2" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
<text x="170" y="132" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">membrane percée</text>
<line x1="226" y1="8" x2="226" y2="140" stroke="#94a3b8" stroke-width="1" stroke-linecap="round"/>
<text x="284" y="16" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">opsonisation</text>
<rect x="258" y="36" width="52" height="28" rx="14" fill="#bae6fd" stroke="#0f172a" stroke-width="1.5"/>
<path d="M270 88.6 L270 76 L261.9 66.1 M270 76 L278.1 66.1" fill="none" stroke="#7c3aed" stroke-width="3.15" stroke-linecap="round" stroke-linejoin="round" transform="rotate(0 270 76)"/>
<path d="M298 88.6 L298 76 L289.9 66.1 M298 76 L306.1 66.1" fill="none" stroke="#7c3aed" stroke-width="3.15" stroke-linecap="round" stroke-linejoin="round" transform="rotate(0 298 76)"/>
<path d="M240 96 Q284 80 328 96 L328 116 Q284 126 240 116 Z" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/>
<rect x="264" y="87" width="12" height="6" rx="1" fill="#16a34a" stroke="#0f172a" stroke-width="1"/>
<rect x="292" y="87" width="12" height="6" rx="1" fill="#16a34a" stroke="#0f172a" stroke-width="1"/>
<text x="284" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">phagocyte</text>
<text x="284" y="134" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">capture facilitée</text>
</svg>
:::

L'extrémité variable des anticorps tient l'antigène ; leur tige (**Fc**), libre, est reconnue par des récepteurs du macrophage.

::: exemple Éliminer une bactérie (d'après le manuel)

1. Les anticorps se fixent sur la bactérie par leurs sites : un **complexe immun** se forme.
2. Les tiges Fc s'attachent aux récepteurs de la membrane du macrophage.
3. Le macrophage entoure puis digère la bactérie : la phagocytose est **accélérée**.
4. Pour une bactérie, le complément activé peut aussi percer sa membrane et la lyser.

:::

::: piege
**Erreur : confondre lyse par le complément et opsonisation.** Toutes deux commencent par des anticorps fixés. Mais le complément perce la membrane de la cellule étrangère ; l'opsonisation conduit le macrophage à l'ingérer.
:::

Un anticorps **ne détruit pas seul** l'antigène : la neutralisation bloque, la destruction vient ensuite (complément ou phagocytose). La réponse humorale est la seule possible contre les antigènes solubles, comme les toxines.

::: verifie À toi : sans complément
Des bactéries couvertes d'anticorps sont placées dans un sérum privé de complément, sans aucun phagocyte. Sont-elles lysées ?

---

Non : les anticorps forment des complexes immuns, mais ils ne percent pas la membrane. Il faudrait le complément pour la lyse, ou un phagocyte pour l'ingestion.
:::

::: retenir
Complexe immun, neutralisation, lyse par le complément, opsonisation : l'élimination se fait en coopération.
:::

## 🗡️ Phase effectrice cellulaire : les LTc frappent

Une cellule infectée par un virus cache ce virus : les anticorps ne l'atteignent pas à l'intérieur.
Comment l'organisme s'en débarrasse-t-il ?

::: definition
**Cytotoxicité** : capacité de détruire une cellule étrangère ou du soi modifié. **Cytolyse** : éclatement de la cellule cible. **Perforine** : protéine libérée par le LTc ; en présence de calcium, elle se polymérise en canaux (**polyperforine**) dans la membrane de la cible.
:::

::: figure Le LTc déverse son contenu : la membrane de la cible est percée de canaux par où entrent l'eau et les enzymes
<svg viewBox="0 0 340 164">
<title>Un LTc libère perforine et enzymes contre une cellule cible, dont la membrane est percée de canaux</title>
<circle cx="70" cy="86" r="52" fill="#fbcfe8" stroke="#0f172a" stroke-width="1.5"/>
<text x="62" y="80" text-anchor="middle" font-size="12" font-weight="600" fill="#0f172a">LTc</text>
<circle cx="96" cy="74" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
<circle cx="96" cy="74" r="2" fill="#7c3aed" stroke="#7c3aed" stroke-width="1"/>
<circle cx="104" cy="94" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
<circle cx="104" cy="94" r="2" fill="#7c3aed" stroke="#7c3aed" stroke-width="1"/>
<circle cx="88" cy="108" r="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>
<circle cx="88" cy="108" r="2" fill="#7c3aed" stroke="#7c3aed" stroke-width="1"/>
<circle cx="248" cy="86" r="70" fill="#e0f2fe" stroke="#0f172a" stroke-width="1.5"/>
<rect x="172.9" y="58" width="20" height="5" rx="1" fill="#64748b" stroke="#0f172a" stroke-width="1"/>
<rect x="172.9" y="69" width="20" height="5" rx="1" fill="#64748b" stroke="#0f172a" stroke-width="1"/>
<line x1="126" y1="66" x2="166.1" y2="66.0" stroke="#7c3aed" stroke-width="2" stroke-linecap="round"/><polygon points="170.9,66.0 163.7,62.5 163.7,69.5" fill="#7c3aed"/>
<rect x="171.9" y="94" width="20" height="5" rx="1" fill="#64748b" stroke="#0f172a" stroke-width="1"/>
<rect x="171.9" y="105" width="20" height="5" rx="1" fill="#64748b" stroke="#0f172a" stroke-width="1"/>

<text x="262" y="70" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">cellule cible</text>
<text x="262" y="86" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">infectée</text>
<line x1="166" y1="102" x2="209.2" y2="102.0" stroke="#0369a1" stroke-width="2.5" stroke-linecap="round"/><polygon points="214.0,102.0 206.8,98.5 206.8,105.5" fill="#0369a1"/>
<text x="250" y="124" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">eau et enzymes</text>
<text x="150" y="26" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">perforine + enzymes</text>
<text x="150" y="40" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">(avec Ca²⁺)</text>
</svg>
:::

Les vésicules du LTc libèrent par exocytose la perforine et des **enzymes protéolytiques**.

::: exemple Les étapes de la cytolyse

1. **Reconnaissance** : le TCR du LTc se lie au complexe « HLA I + peptide étranger » de la cellule cible.
2. **Libération** : par exocytose, le LTc déverse perforine et enzymes contre la membrane.
3. **Perforation** : avec le calcium, la perforine forme des canaux.
4. **Lyse** : l'eau **entre** par les canaux, les enzymes agissent : la cellule cible éclate.

:::

Les cibles : cellules infectées (virus ou bactéries vivant dans les cellules, comme le bacille tuberculeux), cellules cancéreuses, cellules d'un greffon.

::: piege
**Erreur : croire que la perforine détruit le virus libre.** Elle perce la membrane d'une **cellule** que le LTc a reconnue. L'eau n'est pas fournie par le LTc : elle pénètre dans la cible par les canaux.
:::

::: verifie À toi : sans calcium
Des LTc sont mis avec leurs cellules cibles dans un milieu sans calcium. Les canaux se forment-ils ?

---

Non : la polymérisation de la perforine en canaux demande du calcium ; la lyse ne se produit pas par ce mécanisme.
:::

::: retenir
LTc : reconnaître (HLA I + peptide), libérer la perforine, percer, lyser.
:::

## 🔁 Mémoire et arrêt de la réponse

Après la guérison, l'antigène a disparu et la plupart des effecteurs aussi. Au retour du même antigène, la riposte est plus rapide.
Qu'est-ce qui a été gardé, et qu'est-ce qui met fin à la riposte ?

::: definition
**Cellules à mémoire** : lymphocytes B et T issus du clone activé, spécifiques, à longue durée de vie. **Réponse secondaire** : réponse au second contact, plus rapide et plus intense. **LT suppresseurs** (LTs) : lymphocytes qui sécrètent des facteurs immunosuppresseurs et arrêtent la réponse quand l'antigène est éliminé.
:::

::: figure La différenciation donne deux destins, et les cellules à mémoire relancent la réponse au second contact
<svg viewBox="0 0 340 236">
<title>Après un premier contact naissent des cellules effectrices et des cellules à mémoire, mobilisées au second contact</title>
<rect x="100" y="6" width="140" height="34" rx="8" fill="#fee2e2" stroke="#0f172a" stroke-width="1.5"/>
<text x="170.0" y="28" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">1er contact</text>
<line x1="170" y1="40" x2="170.0" y2="55.2" stroke="#475569" stroke-width="2" stroke-linecap="round"/><polygon points="170.0,60.0 173.5,52.8 166.5,52.8" fill="#475569"/>
<rect x="80" y="60" width="180" height="34" rx="8" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/>
<text x="170.0" y="82" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">réponse primaire</text>
<line x1="130" y1="94" x2="92.2" y2="115.6" stroke="#475569" stroke-width="2" stroke-linecap="round"/><polygon points="88.0,118.0 96.0,117.4 92.5,111.4" fill="#475569"/>
<line x1="210" y1="94" x2="247.8" y2="115.6" stroke="#475569" stroke-width="2" stroke-linecap="round"/><polygon points="252.0,118.0 247.5,111.4 244.0,117.4" fill="#475569"/>
<rect x="12" y="118" width="152" height="34" rx="8" fill="#fecaca" stroke="#0f172a" stroke-width="1.5"/>
<text x="88.0" y="140" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">cellules effectrices</text>
<rect x="176" y="118" width="152" height="34" rx="8" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<text x="252.0" y="140" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">cellules à mémoire</text>
<text x="88" y="166" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">vie courte</text>
<text x="252" y="166" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">vie longue</text>
<line x1="252" y1="172" x2="252.0" y2="191.2" stroke="#475569" stroke-width="2" stroke-linecap="round"/><polygon points="252.0,196.0 255.5,188.8 248.5,188.8" fill="#475569"/>
<rect x="12" y="196" width="120" height="34" rx="8" fill="#fee2e2" stroke="#0f172a" stroke-width="1.5"/>
<text x="72.0" y="218" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">2e contact</text>
<line x1="132" y1="213" x2="157.2" y2="213.0" stroke="#475569" stroke-width="2" stroke-linecap="round"/><polygon points="162.0,213.0 154.8,209.5 154.8,216.5" fill="#475569"/>
<rect x="162" y="196" width="166" height="34" rx="8" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/>
<text x="245.0" y="218" text-anchor="middle" font-size="11" font-weight="600" fill="#0f172a">réponse secondaire</text>
</svg>
:::

Les cellules effectrices vivent peu ; les cellules à mémoire persistent, parfois des dizaines d'années.

::: exemple Pourquoi le second contact est plus efficace

1. Au premier contact, peu de lymphocytes correspondent : il faut les multiplier.
2. La différenciation laisse de nombreux LB mémoire, déjà sélectionnés.
3. Au second contact, ces cellules sont plus nombreuses que les LB d'origine : la multiplication et la différenciation donnent vite beaucoup d'effecteurs.
4. Conclusion : la mémoire immunologique est portée par des cellules, pas par les anticorps produits la première fois.

:::

Aujourd'hui, on parle plutôt de lymphocytes T **régulateurs** ; le programme emploie « LT suppresseurs ».

::: piege
**Erreur : confondre cellules à mémoire et cellules effectrices.** Les plasmocytes et les LTc éliminent puis disparaissent ; les cellules à mémoire ne combattent pas à ce moment-là, elles attendent.
:::

> ⚠️ Autre piège : croire que les LTs tuent le microbe. Ils freinent la réponse une fois le travail fait.

::: verifie À toi : le temps gagné
Avant toute infection, 20 LB reconnaissent un antigène ; après guérison, il reste 640 LB mémoire (données d'illustration). Combien de divisions successives des 20 LB faudrait-il pour atteindre ce nombre ?

---

640 ÷ 20 = 32 = 2⁵ : cinq divisions. Au second contact, elles sont déjà faites, d'où une réponse plus rapide.
:::

::: retenir
Mémoire : longue vie, réponse secondaire rapide ; LTs : ils arrêtent la réponse.
:::

> 🏆 Tu suis maintenant tout le trajet : reconnaître, sélectionner, activer, amplifier, éliminer, se souvenir. Au chapitre suivant, on verra ce qui se passe quand ce système se dérègle.
