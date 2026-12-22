# 🚦 Les portes logiques — décider avec des 0 et des 1

> 💡 «Une calculatrice, un poste radio, un ordinateur contiennent des circuits intégrés. Que font-ils des signaux qu'on leur envoie ?»

Huit notions : le signal logique, la porte NON, les portes ET et OU, les portes NON-ET et NON-OU, le OU exclusif, la tension de basculement, les logigrammes, puis les circuits intégrés et leurs usages. Prérequis : tension, loi des mailles, diode LED et interrupteurs en série ou en dérivation.

## 📶 Signal analogique, signal logique, niveaux

Un thermomètre passe par toutes les températures intermédiaires ; une lampe commandée par un interrupteur est allumée ou éteinte.
Comment décrire ces deux comportements ?

::: definition
**Signal analogique, signal logique** — Un signal **analogique** prend des valeurs continues. Un signal **logique** ne prend que deux valeurs, appelées **niveaux logiques** : 0 (bas) et 1 (haut).
:::

::: figure À gauche des valeurs continues, à droite deux niveaux seulement
<svg viewBox="0 0 340 162"><title>Deux courbes en fonction du temps : une tension qui varie continûment et une tension qui saute entre deux niveaux notés 0 et 1</title><line x1="30" y1="120" x2="158" y2="120" stroke="#0f172a" stroke-width="1.4"/><line x1="30" y1="120" x2="30" y2="24" stroke="#0f172a" stroke-width="1.4"/><text x="158" y="136" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="34" y="20" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="96" y="154" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">signal analogique</text><line x1="200" y1="120" x2="328" y2="120" stroke="#0f172a" stroke-width="1.4"/><line x1="200" y1="120" x2="200" y2="24" stroke="#0f172a" stroke-width="1.4"/><text x="328" y="136" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t</text><text x="204" y="20" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u</text><text x="266" y="154" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">signal logique</text><polyline points="30,75 34,64.7 38,55.6 42,48.3 46,43.7 50,41.8 54,42.5 58,45.1 62,49 66,53.4 70,57.4 74,60.6 78,62.9 82,64.4 86,65.6 90,67 94,69.4 98,73.1 102,78.4 106,85 110,92.6 114,100.2 118,107 122,112 126,114.3 130,113.7 134,110 138,103.5 142,95.2 146,85.8 150,76.4" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linejoin="round"/><polyline points="200,120 218,120 218,50 250,50 250,120 268,120 268,50 304,50 304,120 320,120" fill="none" stroke="#0f6e56" stroke-width="2.8" stroke-linejoin="round"/><text x="194" y="54" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="194" y="124" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text></svg>
:::

Dans un circuit alimenté sous la tension E, le niveau 1 correspond idéalement à E et le niveau 0 à 0 V. Une entrée qui reçoit une autre tension est lue en la comparant à la **tension de basculement** Ur ≈ E/2 : au-dessus, niveau 1 ; au-dessous, niveau 0. C'est le modèle du manuel : sur un composant réel, le seuil dépend de la famille et se lit dans sa notice.

::: exemple Lire des niveaux sous E = 6 V

Valeurs d'illustration : E = 6 V, donc Ur ≈ 3 V.

1. 5,4 V dépasse 3 V : niveau 1.
2. 0,6 V est sous 3 V : niveau 0.
3. Le niveau est un état, sans unité ; la tension se mesure en volts.

:::

::: piege
**Erreur : croire que le niveau 1 signifie « 1 volt ».** Sous E = 6 V, une tension de 1 V est un niveau 0.
:::

::: verifie À toi : sous 10 V
Une porte alimentée sous 10 V reçoit 2 V. Quel est le niveau logique de cette entrée ?

---

Ur ≈ 5 V et 2 V est au-dessous : niveau 0.
:::

::: retenir
Analogique : valeurs continues. Logique : deux niveaux, 0 et 1, séparés par la tension de basculement.
:::

## 🔁 La table de vérité, les portes OUI et NON

La lampe d'un réfrigérateur s'éteint quand le bouton de la porte est enfoncé : la sortie fait le contraire de l'entrée.
Comment noter ce genre de règle ?

::: definition
**Porte logique** — Circuit à une ou plusieurs entrées et **une seule** sortie, chacune au niveau 0 ou 1. Sa **table de vérité** donne la sortie pour toutes les combinaisons des entrées.
:::

La porte **OUI** recopie l'entrée : s = e. La porte **NON** (inverseuse) la complémente : s = non e.

::: figure Le manuel utilise les symboles américains ; le rectangle est la forme européenne
<svg viewBox="0 0 340 142"><title>Symboles des portes OUI et NON : triangle, triangle suivi d’un petit rond, et rectangle européen suivi d’un rond</title><path d="M60 19 L92 35 L60 51 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="36" y1="35" x2="60" y2="35" stroke="#0f172a" stroke-width="1.8"/><text x="32" y="39" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e</text><line x1="92" y1="35" x2="116" y2="35" stroke="#0f172a" stroke-width="1.8"/><text x="120" y="39" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><path d="M220 19 L252 35 L220 51 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="256.5" cy="35" r="4.5" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="196" y1="35" x2="220" y2="35" stroke="#0f172a" stroke-width="1.8"/><text x="192" y="39" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e</text><line x1="261" y1="35" x2="285" y2="35" stroke="#0f172a" stroke-width="1.8"/><text x="289" y="39" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><text x="75" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OUI : s = e</text><text x="238" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NON : s = non e</text><line x1="196" y1="100" x2="220" y2="100" stroke="#0f172a" stroke-width="1.8"/><rect x="220" y="84" width="30" height="32" fill="#f1f5f9" stroke="#0f172a" stroke-width="2"/><text x="235" y="105" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><circle cx="254.5" cy="100" r="4.5" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="259" y1="100" x2="283" y2="100" stroke="#0f172a" stroke-width="1.8"/><text x="192" y="104" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e</text><text x="287" y="104" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><text x="235" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NON européen</text></svg>
:::

| e | OUI : s = e | NON : s = non e |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 1 | 0 |

::: exemple Tracer la sortie d'une porte NON

L'entrée vaut successivement 0, 0, 1, 0 pendant quatre durées égales.

1. On traite chaque intervalle séparément.
2. La sortie prend le complément : 1, 1, 0, 1.
3. Ses fronts ont lieu aux mêmes instants que ceux de l'entrée, en sens opposé.

:::

::: piege
**Erreur : oublier le petit rond.** Le triangle seul est la porte OUI ; avec le rond à la pointe, c'est la porte NON.
:::

::: verifie À toi : lire un symbole
Un triangle suivi d'un rond reçoit une entrée au niveau 1. Que vaut sa sortie ?

---

C'est une porte NON : la sortie vaut 0.
:::

::: retenir
NON : la sortie est le complément de l'entrée, noté « non e ». On rencontre aussi l'écriture ē.
:::

## ➕ Les portes ET et OU

Deux interrupteurs commandent une lampe. Montés en série ou en dérivation, ils ne donnent pas la même règle.
Laquelle dans chaque cas ?

::: definition
**ET** (AND) — s = 1 seulement si toutes les entrées valent 1 : s = e1 · e2 (noté aussi e1 & e2). **OU** (OR) — s = 1 dès qu'une entrée au moins vaut 1 : s = e1 + e2.
:::

::: figure Interrupteur ouvert : 0 ; fermé : 1 ; lampe allumée : s = 1
<svg viewBox="0 0 340 196"><title>À gauche deux interrupteurs en série avec une lampe et le symbole de la porte ET ; à droite deux interrupteurs en parallèle et le symbole de la porte OU</title><line x1="16" y1="40" x2="16" y2="110" stroke="#0f172a" stroke-width="1.8"/><text x="32" y="73" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><rect x="7" y="64" width="18" height="18" fill="#ffffff" stroke="none"/><line x1="4" y1="69" x2="28" y2="69" stroke="#0f172a" stroke-width="1.8"/><line x1="10" y1="77" x2="22" y2="77" stroke="#0f172a" stroke-width="3.2"/><line x1="16" y1="110" x2="146" y2="110" stroke="#0f172a" stroke-width="1.8"/><line x1="146" y1="110" x2="146" y2="86" stroke="#0f172a" stroke-width="1.8"/><circle cx="146" cy="73" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="137" y1="64" x2="155" y2="82" stroke="#0f172a" stroke-width="1.8"/><line x1="155" y1="64" x2="137" y2="82" stroke="#0f172a" stroke-width="1.8"/><line x1="146" y1="60" x2="146" y2="40" stroke="#0f172a" stroke-width="1.8"/><text x="128" y="78" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><line x1="16" y1="40" x2="38" y2="40" stroke="#0f172a" stroke-width="1.8"/><circle cx="38" cy="40" r="3" fill="#0f172a"/><circle cx="60" cy="40" r="3" fill="#0f172a"/><line x1="38" y1="40" x2="58" y2="29" stroke="#0f172a" stroke-width="1.8"/><text x="49" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text><line x1="60" y1="40" x2="88" y2="40" stroke="#0f172a" stroke-width="1.8"/><circle cx="88" cy="40" r="3" fill="#0f172a"/><circle cx="110" cy="40" r="3" fill="#0f172a"/><line x1="88" y1="40" x2="108" y2="29" stroke="#0f172a" stroke-width="1.8"/><text x="99" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K′</text><line x1="110" y1="40" x2="146" y2="40" stroke="#0f172a" stroke-width="1.8"/><text x="81" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">en série : ET</text><line x1="186" y1="40" x2="186" y2="110" stroke="#0f172a" stroke-width="1.8"/><text x="202" y="73" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><rect x="177" y="64" width="18" height="18" fill="#ffffff" stroke="none"/><line x1="174" y1="69" x2="198" y2="69" stroke="#0f172a" stroke-width="1.8"/><line x1="180" y1="77" x2="192" y2="77" stroke="#0f172a" stroke-width="3.2"/><line x1="186" y1="110" x2="316" y2="110" stroke="#0f172a" stroke-width="1.8"/><line x1="316" y1="110" x2="316" y2="86" stroke="#0f172a" stroke-width="1.8"/><circle cx="316" cy="73" r="13" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="307" y1="64" x2="325" y2="82" stroke="#0f172a" stroke-width="1.8"/><line x1="325" y1="64" x2="307" y2="82" stroke="#0f172a" stroke-width="1.8"/><line x1="316" y1="60" x2="316" y2="40" stroke="#0f172a" stroke-width="1.8"/><text x="298" y="78" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">L</text><line x1="186" y1="40" x2="220" y2="40" stroke="#0f172a" stroke-width="1.8"/><line x1="220" y1="22" x2="220" y2="58" stroke="#0f172a" stroke-width="1.8"/><line x1="220" y1="22" x2="236" y2="22" stroke="#0f172a" stroke-width="1.8"/><line x1="220" y1="58" x2="236" y2="58" stroke="#0f172a" stroke-width="1.8"/><circle cx="236" cy="22" r="3" fill="#0f172a"/><circle cx="258" cy="22" r="3" fill="#0f172a"/><line x1="236" y1="22" x2="256" y2="11" stroke="#0f172a" stroke-width="1.8"/><text x="247" y="8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text><circle cx="236" cy="58" r="3" fill="#0f172a"/><circle cx="258" cy="58" r="3" fill="#0f172a"/><line x1="236" y1="58" x2="256" y2="47" stroke="#0f172a" stroke-width="1.8"/><text x="247" y="44" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K′</text><line x1="258" y1="22" x2="278" y2="22" stroke="#0f172a" stroke-width="1.8"/><line x1="258" y1="58" x2="278" y2="58" stroke="#0f172a" stroke-width="1.8"/><line x1="278" y1="22" x2="278" y2="58" stroke="#0f172a" stroke-width="1.8"/><line x1="278" y1="40" x2="316" y2="40" stroke="#0f172a" stroke-width="1.8"/><circle cx="220" cy="40" r="3.2" fill="#0f172a"/><circle cx="278" cy="40" r="3.2" fill="#0f172a"/><text x="251" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">en parallèle : OU</text><path d="M60 150 L80 150 A18 18 0 0 1 80 186 L60 186 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="36" y1="158" x2="60" y2="158" stroke="#0f172a" stroke-width="1.8"/><text x="32" y="162" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e1</text><line x1="36" y1="178" x2="60" y2="178" stroke="#0f172a" stroke-width="1.8"/><text x="32" y="182" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e2</text><line x1="98" y1="168" x2="122" y2="168" stroke="#0f172a" stroke-width="1.8"/><text x="126" y="172" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><path d="M228 150 Q254 150 268 168 Q254 186 228 186 Q239 168 228 150 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="204" y1="158" x2="231.8" y2="158" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="162" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e1</text><line x1="204" y1="178" x2="231.8" y2="178" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="182" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e2</text><line x1="268" y1="168" x2="292" y2="168" stroke="#0f172a" stroke-width="1.8"/><text x="296" y="172" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text></svg>
:::

| e1 | e2 | e1 · e2 | e1 + e2 |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |

::: exemple Suivre une porte ET dans le temps

e1 vaut 1, 1, 0, 1 et e2 vaut 0, 1, 1, 1 sur quatre intervalles.

1. On repère les intervalles où les deux entrées valent 1 : le 2e et le 4e.
2. La porte ET donne donc 0, 1, 0, 1.
3. La porte OU donnerait 1, 1, 1, 1 : au moins une entrée vaut 1 partout.

:::

::: piege
**Erreur : écrire 1 + 1 = 2.** Le signe + est une somme logique : une sortie ne vaut que 0 ou 1, et 1 + 1 = 1.
:::

::: verifie À toi : quatre interrupteurs en dérivation
Quatre interrupteurs en dérivation commandent une lampe ; un seul est fermé. La lampe est-elle allumée ?

---

Oui : c'est une fonction OU à quatre entrées, une seule entrée à 1 suffit.
:::

::: retenir
ET : toutes les entrées à 1 (série). OU : au moins une (dérivation).
:::

## ⛔ Les portes NON-ET et NON-OU

Une alarme doit être coupée seulement quand deux clés sont tournées ensemble : sa sortie fait le contraire d'un ET.
Quelle porte le fait en un seul circuit ?

::: definition
**NON-ET (NAND)** : s = non(e1 · e2), un ET suivi d'un inverseur. **NON-OU (NOR)** : s = non(e1 + e2), un OU suivi d'un inverseur.
:::

::: figure Le rond en sortie complémente la fonction ET ou OU
<svg viewBox="0 0 340 80"><title>Symboles américains des portes NON-ET et NON-OU, chacun terminé par un petit rond</title><path d="M60 17 L80 17 A18 18 0 0 1 80 53 L60 53 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="102.5" cy="35" r="4.5" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="36" y1="25" x2="60" y2="25" stroke="#0f172a" stroke-width="1.8"/><text x="32" y="29" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e1</text><line x1="36" y1="45" x2="60" y2="45" stroke="#0f172a" stroke-width="1.8"/><text x="32" y="49" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e2</text><line x1="107" y1="35" x2="131" y2="35" stroke="#0f172a" stroke-width="1.8"/><text x="135" y="39" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><path d="M228 17 Q254 17 268 35 Q254 53 228 53 Q239 35 228 17 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="272.5" cy="35" r="4.5" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="204" y1="25" x2="231.8" y2="25" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="29" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e1</text><line x1="204" y1="45" x2="231.8" y2="45" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="49" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e2</text><line x1="277" y1="35" x2="301" y2="35" stroke="#0f172a" stroke-width="1.8"/><text x="305" y="39" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><text x="80" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NON-ET (NAND)</text><text x="248" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">NON-OU (NOR)</text></svg>
:::

| e1 | e2 | NON-ET | NON-OU |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

::: exemple Calculer dans le bon ordre

On donne e1 = 1 et e2 = 0.

1. NON-ET : d'abord le ET, 1 · 0 = 0, puis le complément : s = 1.
2. NON-OU : d'abord le OU, 1 + 0 = 1, puis le complément : s = 0.

:::

::: piege
**Erreur : complémenter les entrées à la place de la sortie.** Pour e1 = 1 et e2 = 0, non(e1 · e2) = 1, alors que (non e1) · (non e2) = 0 · 1 = 0.
:::

::: verifie À toi : trois entrées
Une porte NON-ET à trois entrées reçoit 1, 1 et 1. Que vaut sa sortie ?

---

Le ET des trois entrées vaut 1, donc s = 0.
:::

::: retenir
NON-ET : seule la combinaison « tout à 1 » donne 0. NON-OU : seule « tout à 0 » donne 1.
:::

## 🔀 Le OU exclusif

Dans un couloir, chaque interrupteur d'un va-et-vient change l'état de la lampe : basculer les deux la laisse comme avant.
Quelle fonction sépare « un seul » de « les deux » ?

::: definition
**OU exclusif (XOR)** — Pour deux entrées, s = 1 quand **une seule** entrée vaut 1. On le note s = e1 ⊕ e2.
:::

::: figure Les deux sorties ne diffèrent que là où e1 et e2 valent 1
<svg viewBox="0 0 340 226"><title>Symbole de la porte OU exclusif, puis chronogrammes de deux entrées et des sorties OU et OU exclusif</title><path d="M150 14 Q176 14 190 32 Q176 50 150 50 Q161 32 150 14 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M143 14 Q154 32 143 50" fill="none" stroke="#0f172a" stroke-width="2"/><line x1="126" y1="22" x2="146.8" y2="22" stroke="#0f172a" stroke-width="1.8"/><text x="122" y="26" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e1</text><line x1="126" y1="42" x2="146.8" y2="42" stroke="#0f172a" stroke-width="1.8"/><text x="122" y="46" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e2</text><line x1="190" y1="32" x2="214" y2="32" stroke="#0f172a" stroke-width="1.8"/><text x="218" y="36" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><line x1="66" y1="60" x2="66" y2="218" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 3"/><line x1="108" y1="60" x2="108" y2="218" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 3"/><line x1="150" y1="60" x2="150" y2="218" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 3"/><line x1="192" y1="60" x2="192" y2="218" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 3"/><line x1="234" y1="60" x2="234" y2="218" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 3"/><line x1="276" y1="60" x2="276" y2="218" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 3"/><line x1="318" y1="60" x2="318" y2="218" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4 3"/><line x1="66" y1="90" x2="326" y2="90" stroke="#0f172a" stroke-width="0.9"/><text x="44" y="83" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e1</text><text x="60" y="94" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="60" y="72" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><polyline points="66,90 108,90 108,68 150,68 150,68 192,68 192,90 234,90 234,68 276,68 276,90 318,90" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linejoin="round"/><line x1="66" y1="130" x2="326" y2="130" stroke="#0f172a" stroke-width="0.9"/><text x="44" y="123" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e2</text><text x="60" y="134" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="60" y="112" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><polyline points="66,130 108,130 108,130 150,130 150,108 192,108 192,108 234,108 234,108 276,108 276,130 318,130" fill="none" stroke="#b45309" stroke-width="2.6" stroke-linejoin="round"/><line x1="66" y1="170" x2="326" y2="170" stroke="#0f172a" stroke-width="0.9"/><text x="44" y="163" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">OU</text><text x="60" y="174" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="60" y="152" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><polyline points="66,170 108,170 108,148 150,148 150,148 192,148 192,148 234,148 234,148 276,148 276,170 318,170" fill="none" stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round"/><line x1="66" y1="210" x2="326" y2="210" stroke="#0f172a" stroke-width="0.9"/><text x="44" y="203" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">XOR</text><text x="60" y="214" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="60" y="192" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><polyline points="66,210 108,210 108,188 150,188 150,210 192,210 192,188 234,188 234,210 276,210 276,210 318,210" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round"/></svg>
:::

| e1 | e2 | e1 ⊕ e2 |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

::: exemple Comparer deux voies

Deux voies d'un capteur doublé doivent donner le même niveau ; s = e1 ⊕ e2 signale un désaccord.

1. Voies à 1 et 1 : s = 0, accord.
2. Voies à 0 et 1 : s = 1, désaccord.
3. La sortie dit si les entrées sont différentes.

:::

::: piege
**Erreur : lire XOR comme un OU ordinaire.** Pour 1 et 1, le OU donne 1 et le OU exclusif donne 0.
:::

::: verifie À toi : deux voies au repos
Les deux voies sont au niveau 0. Que vaut s = e1 ⊕ e2 ?

---

Les entrées sont égales : s = 0.
:::

::: retenir
XOR à deux entrées : 1 si les entrées diffèrent, 0 si elles sont égales.
:::

## 📉 Montage, caractéristique de transfert, basculement

Au laboratoire, on règle la tension d'entrée d'une porte et on observe une LED en sortie.
Que devient la sortie quand la tension monte peu à peu ?

::: definition
**Caractéristique de transfert** — La courbe us = f(ue). Dans le modèle de la porte, us saute d'un niveau à l'autre quand ue franchit la **tension de basculement** Ur ≈ E/2, la même à la montée et à la descente.
:::

::: figure Modèle du manuel pour une porte NON (7404) sous E = 5 V : Ur ≈ 2,4 V
<svg viewBox="0 0 340 176"><title>Caractéristique de transfert d’une porte NON sous 5 V : 5 volts jusqu’à 2,4 volts à l’entrée, puis 0 volt</title><line x1="50" y1="150" x2="300" y2="150" stroke="#0f172a" stroke-width="1.5"/><line x1="50" y1="150" x2="50" y2="28" stroke="#0f172a" stroke-width="1.5"/><polygon points="308,150 300,153.6 300,146.4" fill="#0f172a"/><polygon points="50,20 53.6,28 46.4,28" fill="#0f172a"/><line x1="96" y1="147" x2="96" y2="153" stroke="#0f172a" stroke-width="1.8"/><text x="96" y="166" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="47" y1="128" x2="53" y2="128" stroke="#0f172a" stroke-width="1.8"/><text x="42" y="132" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="142" y1="147" x2="142" y2="153" stroke="#0f172a" stroke-width="1.8"/><text x="142" y="166" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="47" y1="106" x2="53" y2="106" stroke="#0f172a" stroke-width="1.8"/><text x="42" y="110" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="188" y1="147" x2="188" y2="153" stroke="#0f172a" stroke-width="1.8"/><text x="188" y="166" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="47" y1="84" x2="53" y2="84" stroke="#0f172a" stroke-width="1.8"/><text x="42" y="88" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="234" y1="147" x2="234" y2="153" stroke="#0f172a" stroke-width="1.8"/><text x="234" y="166" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="47" y1="62" x2="53" y2="62" stroke="#0f172a" stroke-width="1.8"/><text x="42" y="66" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="280" y1="147" x2="280" y2="153" stroke="#0f172a" stroke-width="1.8"/><text x="280" y="166" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="47" y1="40" x2="53" y2="40" stroke="#0f172a" stroke-width="1.8"/><text x="42" y="44" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><polyline points="50,40 160.4,40 160.4,150 280,150" fill="none" stroke="#1d4ed8" stroke-width="2.8" stroke-linejoin="round"/><line x1="160.4" y1="40" x2="160.4" y2="30" stroke="#0f172a" stroke-width="1" stroke-dasharray="4 3"/><text x="160.4" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Ur = 2,4 V</text><text x="58" y="20" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">us (V)</text><text x="318" y="166" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ue (V)</text><text x="42" y="164" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><text x="110" y="56" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sortie haute</text><text x="240" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">sortie basse</text></svg>
:::

Modèle : résistance d'entrée quasi infinie, résistance de sortie quasi nulle, basculement en quelques dizaines de nanosecondes. La porte doit être alimentée pour fonctionner.

Pour une porte à deux entrées, on fait varier ue1 et on **fixe** e2. Avec ET ou NON-ET, on fixe e2 à 1 (tension E) : la sortie du ET monte en Ur, celle du NON-ET descend. Avec e2 à 0, la sortie ne bouge pas.

::: exemple Relever les deux paliers

Porte NON sous 5 V, Ur = 2,4 V, LED avec sa résistance de protection entre la sortie et la masse.

1. ue = 1,0 V, sous Ur : us = 5 V, la LED est allumée.
2. ue = 4,0 V, au-dessus de Ur : us = 0 V, la LED est éteinte.

:::

::: piege
**Erreur : tracer une droite.** La sortie ne suit pas l'entrée : elle reste sur un palier puis saute à l'autre.
:::

::: verifie À toi : la porte ET
e2 est reliée à E = 5 V ; ue1 passe de 1 V à 4 V. Que fait la sortie du ET ?

---

ue1 franchit Ur : la sortie passe de 0 V à 5 V.
:::

::: retenir
Sortie à deux paliers, 0 V et E ; saut en Ur ≈ E/2 ; l'autre entrée décide s'il y a saut.
:::

## 🧩 Associer des portes : le logigramme

Une tâche complète demande plusieurs portes reliées entre elles.
Comment trouver la sortie de l'ensemble ?

::: definition
**Logigramme** — Représentation graphique d'une association de portes. On nomme les sorties intermédiaires et on remplit la table colonne par colonne. Trois entrées donnent 8 combinaisons.
:::

::: figure Ici m = e1 · e2, n = non e3, puis s = m + n
<svg viewBox="0 0 340 140"><title>Logigramme : e1 et e2 entrent dans une porte ET de sortie m, e3 traverse une porte NON de sortie n, puis m et n entrent dans une porte OU de sortie s</title><path d="M90 22 L110 22 A18 18 0 0 1 110 58 L90 58 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="40" y1="30" x2="90" y2="30" stroke="#0f172a" stroke-width="1.8"/><line x1="40" y1="50" x2="90" y2="50" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="34" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e1</text><text x="34" y="54" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e2</text><path d="M92 94 L124 110 L92 126 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="128.5" cy="110" r="4.5" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="40" y1="110" x2="92" y2="110" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="114" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e3</text><path d="M210 57 Q236 57 250 75 Q236 93 210 93 Q221 75 210 57 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><polyline points="128,40 170,40 170,65 213.8,65" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><polyline points="133,110 170,110 170,85 213.8,85" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><line x1="250" y1="75" x2="280" y2="75" stroke="#0f172a" stroke-width="1.8"/><text x="286" y="79" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">s</text><text x="150" y="33" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">m</text><text x="154" y="126" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">n</text></svg>
:::

::: exemple Calculer une ligne

Entrées e1 = 1, e2 = 0, e3 = 1.

1. m = 1 · 0 = 0.
2. n = non 1 = 0.
3. s = 0 + 0 = 0.

:::

::: propriete NON-ET et NON-OU comme briques
En reliant ses deux entrées, une NON-ET ou une NON-OU devient une porte NON. Une NON-ET suivie d'une NON réalise un ET. Deux écritures sont **équivalentes** si elles ont la même table de vérité.
:::

::: piege
**Erreur : conclure sur une seule ligne.** Deux fonctions différentes peuvent coïncider sur une combinaison : il faut comparer toute la table.
:::

::: verifie À toi : une autre ligne
Sur le logigramme, e1 = 0, e2 = 1, e3 = 0. Que vaut s ?

---

m = 0 et n = 1, donc s = 1.
:::

::: retenir
Sorties intermédiaires d'abord, sortie finale ensuite ; l'équivalence se prouve sur toutes les lignes.
:::

## 🧱 Circuits intégrés et multiplexage

Les portes ne se vendent pas une par une : plusieurs sont logées dans un même boîtier à broches.
Comment les reconnaître et à quoi servent-elles ?

::: definition
**Circuit intégré logique** — Boîtier où sont intégrés de nombreux transistors, diodes et résistors formant des portes, avec des broches d'entrée, de sortie et deux broches d'alimentation. **TTL** (série 74) : 5 V, transistors bipolaires. **CMOS** (série 4000) : 3 V à 18 V, consommation très faible.
:::

Le 7400 (NON-ET) et le 7408 (ET) ont 14 broches et 4 portes : entrées 1-2, 4-5, 9-10, 12-13 ; sorties 3, 6, 8, 11 ; broche 14 : + E ; broche 7 : masse. Le 7404 contient 6 portes NON. Intégration : SSI (moins de 10 portes), MSI (moins de 100), LSI (moins de 1000), VLSI (plus de 1000).

Un **multiplexeur** envoie l'une de ses entrées de données sur une seule sortie, choisie par une **entrée d'adresse**.

::: figure A0 = 1 ouvre la voie de E1 ; A0 = 0 ouvre celle de E0
<svg viewBox="0 0 340 152"><title>Multiplexeur à deux entrées : une porte ET reçoit E1 et A0, une autre reçoit E0 et le complément de A0, une porte OU réunit leurs sorties vers S</title><path d="M160 22 L180 22 A18 18 0 0 1 180 58 L160 58 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M160 102 L180 102 A18 18 0 0 1 180 138 L160 138 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><path d="M84 114 L116 130 L84 146 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><circle cx="120.5" cy="130" r="4.5" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><path d="M244 62 Q270 62 284 80 Q270 98 244 98 Q255 80 244 62 Z" fill="#f1f5f9" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="40" y1="30" x2="160" y2="30" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="34" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E1</text><line x1="40" y1="110" x2="160" y2="110" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="114" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E0</text><line x1="40" y1="130" x2="84" y2="130" stroke="#0f172a" stroke-width="1.8"/><line x1="125" y1="130" x2="160" y2="130" stroke="#0f172a" stroke-width="1.8"/><text x="34" y="134" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A0</text><polyline points="64,130 64,50 160,50" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><circle cx="64" cy="130" r="3.2" fill="#0f172a"/><polyline points="198,40 222,40 222,70 247.8,70" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><polyline points="198,120 222,120 222,90 247.8,90" fill="none" stroke="#0f172a" stroke-width="1.8" stroke-linejoin="round"/><line x1="284" y1="80" x2="308" y2="80" stroke="#0f172a" stroke-width="1.8"/><text x="314" y="84" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

S = A0 · E1 + (non A0) · E0

::: exemple Choisir la voie

E0 = 1, E1 = 0, A0 = 0.

1. A0 · E1 = 0.
2. (non A0) · E0 = 1 · 1 = 1.
3. S = 1 : la sortie recopie E0.

:::

Le multiplexage fait circuler plusieurs informations sur un même support (réseaux, automobile). Dans un ordinateur, le microprocesseur place l'adresse d'une case mémoire sur le bus d'adresses, et la case met son contenu sur le bus de données.

::: piege
**Erreur : croire que l'adresse est transmise en sortie.** A0 ne fait que choisir ; c'est la donnée de l'entrée choisie qui sort.
:::

::: verifie À toi : l'autre voie
E0 = 1, E1 = 0, A0 = 1. Que vaut S ?

---

La voie de E1 est choisie : S = E1 = 0.
:::

::: retenir
TTL 5 V, CMOS 3 à 18 V ; multiplexeur : l'adresse choisit, la donnée passe.
:::

> 🏆 Tu sais lire une porte, dresser une table de vérité et suivre un logigramme. Au chapitre suivant, place à l'optique avec les lentilles minces.
