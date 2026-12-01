# ⚡ Le condensateur et le dipôle RC : de la charge stockée à la constante de temps

> 💡 «Un condensateur se remplit comme un réservoir, mais le robinet s'appelle une résistance : plus il est étroit, plus le plein est lent.»

Un flash d'appareil photo se recharge en quelques secondes sur une pile, puis se vide en un éclair : derrière ce petit miracle, il y a un **condensateur**. Huit notions te mènent de sa définition jusqu'à la loi exponentielle qui règle sa charge et sa décharge : le condensateur et son fonctionnement, l'intensité algébrique et i = dq/dt, la capacité q = C·u, le condensateur plan, l'énergie emmagasinée, la charge puis la décharge d'un dipôle RC, et la constante de temps τ. On suppose acquises la loi d'Ohm, la loi des mailles et la relation Q = I·Δt.

## 🏰 Le condensateur : deux armatures qui stockent des charges

Au laboratoire, on reproduit le flash avec un générateur, un résistor, un condensateur et un galvanomètre balistique G placé en série, qui accuse le passage de charges. Quand on bascule K sur 1, l'aiguille dévie puis revient à zéro.
Que se passe-t-il dans le condensateur, et peut-on le vider puis le remplir encore ?

::: definition
**Condensateur** — Un condensateur est un composant électrique formé de deux plaques conductrices très faiblement espacées, les **armatures**, séparées par un isolant, le **diélectrique** (air, papier imbibé de paraffine, céramique, mica, alumine…). C'est un dipôle : ses deux bornes sont reliées directement à ses armatures. Quand les armatures sont planes et parallèles, le condensateur est dit **plan**. Il en existe à air, à diélectrique solide (feuilles métalliques minces roulées) et électrochimiques (armatures en aluminium, diélectrique en alumine).
:::

Voici le montage : le générateur de f.é.m. E, le résistor R, le condensateur C et le commutateur K, qui relie le point D soit au pôle + du générateur (position 1), soit à la borne B (position 2).

::: figure Circuit de charge et de décharge : en position 1 le générateur charge le condensateur à travers R, en position 2 le condensateur se ferme sur R ; la flèche i indique le sens positif choisi (vers l'armature A)
<svg viewBox="0 0 340 175"><title>Circuit de charge et de décharge : générateur E, commutateur K, résistor R, condensateur C</title><line x1="40" y1="40" x2="110" y2="40" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="40" x2="40" y2="85" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="95" x2="40" y2="150" stroke="#0f172a" stroke-width="1.6"/><line x1="28" y1="85" x2="52" y2="85" stroke="#0f172a" stroke-width="2.6"/><line x1="33" y1="95" x2="47" y2="95" stroke="#0f172a" stroke-width="2.6"/><line x1="40" y1="150" x2="270" y2="150" stroke="#0f172a" stroke-width="1.6"/><line x1="110" y1="110" x2="110" y2="150" stroke="#0f172a" stroke-width="1.6"/><circle cx="110" cy="40" r="3.2" fill="#fff" stroke="#0f172a" stroke-width="1"/><circle cx="110" cy="110" r="3.2" fill="#fff" stroke="#0f172a" stroke-width="1"/><circle cx="170" cy="75" r="3.6" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><line x1="170" y1="75" x2="110" y2="40" stroke="#0f172a" stroke-width="2.4"/><line x1="170" y1="75" x2="110" y2="110" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 3"/><line x1="170" y1="75" x2="200" y2="75" stroke="#0f172a" stroke-width="1.6"/><rect x="200" y="67" width="40" height="16" fill="#fff7ed" stroke="#0f172a" stroke-width="1.8"/><line x1="240" y1="75" x2="270" y2="75" stroke="#0f172a" stroke-width="1.6"/><circle cx="270" cy="75" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><line x1="270" y1="75" x2="270" y2="105" stroke="#0f172a" stroke-width="1.6"/><line x1="255" y1="105" x2="285" y2="105" stroke="#0f172a" stroke-width="2.6"/><line x1="255" y1="115" x2="285" y2="115" stroke="#0f172a" stroke-width="2.6"/><line x1="270" y1="115" x2="270" y2="150" stroke="#0f172a" stroke-width="1.6"/><circle cx="270" cy="150" r="3.2" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="28" y="70" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="28" y="112" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="110" y="30" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><text x="98" y="118" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><text x="148" y="64" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">K</text><text x="170" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">D</text><text x="220" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><text x="284" y="72" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="284" y="160" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="296" y="114" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">C</text><line x1="205" y1="97" x2="243" y2="97" stroke="#c2410c" stroke-width="1.8"/><polygon points="251,97 243,93 243,101" fill="#c2410c"/><text x="228" y="115" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text></svg>
:::

::: exemple Lire la déviation du galvanomètre

1. K passe en 1 : l'aiguille dévie d'un angle α dans le sens 1 puis revient lentement à zéro. Un courant a donc circulé un court instant : des électrons quittent l'armature A vers le pôle + du générateur et d'autres partent du pôle − vers B.
2. A porte alors la charge +q et B la charge −q. Aucun électron ne traverse le diélectrique, qui est isolant : le courant circule seulement dans les fils, et il cesse quand la tension entre A et B égale celle du générateur.
3. On ouvre puis on referme K en 1 : l'aiguille ne bouge plus. Le condensateur est **chargé** et n'a plus rien à absorber sous cette tension.
4. K passe en 2 : l'aiguille dévie du même angle α, mais dans le sens 2, puis revient à zéro. Des électrons reviennent de B vers A à travers R, donc un courant de sens contraire à celui de la charge, jusqu'à ce que A et B soient neutres : le condensateur est **déchargé**.

:::

> ⚠️ Piège classique : « le courant traverse le condensateur ». Non : des électrons arrivent sur une armature et en quittent l'autre, mais le diélectrique ne laisse rien passer. Ne confonds pas non plus la **charge q** d'un condensateur (une grandeur) avec le **phénomène de charge** (une évolution dans le temps).

::: propriete
**Ce qu'il faut savoir** — Un condensateur stocke des charges électriques : +q sur une armature, −q sur l'autre. Il se charge sous une tension continue et se décharge quand on le ferme sur un récepteur. Une fois déchargé, il peut être chargé de nouveau.
:::

::: verifie À toi : recharger
Un condensateur vient d'être déchargé (K en 2, aiguille revenue à zéro). Peut-on le charger de nouveau, et que voit-on sur G ?

---

Oui : on remet K en 1. Il n'a plus de charge, il peut donc en reprendre : l'aiguille dévie à nouveau dans le sens 1 puis revient à zéro. Charge et décharge se répètent aussi souvent qu'on bascule K.
:::

::: retenir
Un condensateur, c'est deux armatures conductrices séparées par un isolant : il stocke +q et −q sans que rien ne traverse le diélectrique, et on peut le charger puis le décharger à volonté.
:::

## 🧭 L'intensité algébrique et la relation i = dq/dt

On place en série avec le condensateur deux diodes électroluminescentes montées tête-bêche : K en 1, seule D1 s'allume ; K en 2, seule D2 s'allume. Le courant a donc changé de sens.
Comment un seul symbole i peut-il dire les deux sens, et comment relier i à la charge stockée ?

::: definition
**Intensité algébrique** — On choisit arbitrairement un **sens positif** pour le courant. L'intensité i est positive si le courant circule dans ce sens, négative s'il circule en sens contraire. La **charge q du condensateur** est la charge de l'armature vers laquelle ce sens positif est orienté.
:::

::: propriete
**Relation fondamentale** — Entre t et t + Δt, le courant apporte la quantité d'électricité Δq à l'armature qui porte q. L'intensité est la quantité d'électricité transportée par unité de temps :

$$ i = dq/dt  (limite de Δq/Δt quand Δt tend vers 0) $$
:::

::: exemple Un seul signe pour deux sens

1. Le sens positif est orienté vers l'armature A (D1 s'allume dans ce sens). Pendant la charge, q passe de 0 à 18 µC en 4,0 s à rythme constant : i = Δq/Δt = 18 µC / 4,0 s = +4,5 µA, car q augmente.
2. Pendant la décharge, q passe de 18 µC à 6,0 µC en 2,0 s : i = (6,0 − 18) µC / 2,0 s = −6,0 µA, car q diminue ; c'est D2 qui s'allume.
3. Le signe − ne dit pas que l'intensité est « petite » : il dit que le courant de 6,0 µA circule en sens **contraire** au sens positif choisi.
4. Si q reste constante (condensateur isolé), Δq = 0 donc i = 0.

:::

> ⚠️ Piège classique : « une intensité est toujours positive ». Ce n'est vrai que de sa valeur absolue. Avec le sens positif orienté vers A, le courant de décharge est **négatif** ; si on avait orienté le sens positif vers B, c'est celui de la charge qui serait négatif. Le signe dépend du sens choisi, jamais du « gros » ou du « petit » courant.

::: verifie À toi : lire un signe
Sur un oscilloscope, la tension aux bornes d'un résistor R = 1,5 kΩ vaut u_R = −3,0 V pendant la décharge (u_R = R·i). Que vaut i ?

---

i = u_R / R = −3,0 V / 1,5·10³ Ω = −2,0·10⁻³ A = −2,0 mA. Le signe négatif confirme un courant de décharge, de sens contraire au sens positif choisi pour la charge (i = dq/dt avec q qui diminue).
:::

::: retenir
i est une grandeur algébrique liée à la charge par i = dq/dt : positif si le courant va dans le sens choisi, négatif sinon.
:::

## 📐 La capacité : q = C·u_C

On charge un condensateur avec un **générateur de courant** idéal qui débite un courant constant I = 0,144 mA. Un voltmètre numérique donne la tension u_C toutes les 5 s.
Comment la tension grandit-elle avec la charge accumulée ?

| t (s) | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| u_C (V) | 0 | 1,5 | 3,0 | 4,6 | 6,1 | 7,6 | 9,2 |

::: figure Les mesures du tableau (points orange) s'alignent sur une droite passant par l'origine : u_C = k·t
<svg viewBox="0 0 340 230"><title>Points mesurés de u_C(t) à courant constant, alignés sur une droite passant par l'origine</title><line x1="52" y1="22" x2="52" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="97.7" y1="22" x2="97.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="143.3" y1="22" x2="143.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="189" y1="22" x2="189" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="234.7" y1="22" x2="234.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="280.3" y1="22" x2="280.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326" y1="22" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="156.4" x2="326" y2="156.4" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="122.8" x2="326" y2="122.8" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="89.2" x2="326" y2="89.2" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="55.6" x2="326" y2="55.6" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="22" x2="326" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="196" x2="52" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="52,12 48,20 56,20" fill="#0f172a"/><line x1="52" y1="187" x2="52" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="52" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="97.7" y1="187" x2="97.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="97.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="143.3" y1="187" x2="143.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="143.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="189" y1="187" x2="189" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="189" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="234.7" y1="187" x2="234.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="234.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="280.3" y1="187" x2="280.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="280.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">25</text><line x1="326" y1="187" x2="326" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="326" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><line x1="49" y1="190" x2="55" y2="190" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="194" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="49" y1="156.4" x2="55" y2="156.4" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="160.4" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="49" y1="122.8" x2="55" y2="122.8" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="126.8" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="49" y1="89.2" x2="55" y2="89.2" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="93.2" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><line x1="49" y1="55.6" x2="55" y2="55.6" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="59.6" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">8</text><line x1="49" y1="22" x2="55" y2="22" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="26" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><text x="322" y="224" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (s)</text><text x="60" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_C (V)</text><line x1="52" y1="190" x2="326" y2="36.1" stroke="#0f6e56" stroke-width="2.6"/><circle cx="97.7" cy="164.8" r="3.6" fill="#c2410c" stroke="#0f172a" stroke-width="1"/><circle cx="143.3" cy="139.6" r="3.6" fill="#c2410c" stroke="#0f172a" stroke-width="1"/><circle cx="189" cy="112.7" r="3.6" fill="#c2410c" stroke="#0f172a" stroke-width="1"/><circle cx="234.7" cy="87.5" r="3.6" fill="#c2410c" stroke="#0f172a" stroke-width="1"/><circle cx="280.3" cy="62.3" r="3.6" fill="#c2410c" stroke="#0f172a" stroke-width="1"/><circle cx="326" cy="35.4" r="3.6" fill="#c2410c" stroke="#0f172a" stroke-width="1"/><text x="171.9" y="89.9" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_C = k t</text></svg>
:::

La droite passe par l'origine : u_C est proportionnelle à t. Comme le courant est constant, la charge reçue est q = I·t : u_C est donc aussi proportionnelle à q.

::: definition
**Capacité** — La charge q d'un condensateur est proportionnelle à la tension u_C à ses bornes : **q = C·u_C**. Le coefficient C est la **capacité** du condensateur ; elle ne dépend que de sa géométrie et du diélectrique. Son unité est le **farad** (F) : 1 F est la capacité d'un condensateur qui prend la charge de 1 coulomb sous 1 volt. Le farad est une grande unité : on utilise 1 mF = 10⁻³ F, 1 µF = 10⁻⁶ F, 1 nF = 10⁻⁹ F, 1 pF = 10⁻¹² F, 1 fF = 10⁻¹⁵ F.
:::

::: exemple Calculer k puis C à partir du tableau

1. On calcule k = u_C/t sur plusieurs mesures pour vérifier la droite : 9,2 V / 30 s ≈ 0,307 V·s⁻¹ et 4,6 V / 15 s ≈ 0,307 V·s⁻¹. On retient k ≈ 0,307 V·s⁻¹ (le manuel ne donne pas cette valeur : on la tire du tableau).
2. Comme q = I·t et q = C·u_C, on a u_C = (I/C)·t, donc k = I/C et **C = I/k**.
3. C = 0,144·10⁻³ A / 0,307 V·s⁻¹ ≈ 4,7·10⁻⁴ F = 470 µF.
4. Vérification en t = 20 s : q = I·t = 0,144 mA × 20 s = 2,88 mC et q/u_C = 2,88 mC / 6,1 V ≈ 0,47 mF ✓.

:::

> ⚠️ Piège classique : les préfixes. 1 mF = 10⁻³ F, 1 µF = 10⁻⁶ F, 1 nF = 10⁻⁹ F : oublier de convertir un µF en F fausse le résultat d'un facteur un million. Autre piège : croire que u_C vaut 0 au départ de toute expérience ; un condensateur déjà chargé indique une tension non nulle, et il faut d'abord le décharger.

::: propriete
**Ordres de grandeur** — Condensateurs électrochimiques : du µF au F. Mica et céramique : du pF au nF. Polypropylène : du nF au µF. Papier : de l'ordre du µF. Un condensateur de capacité C chargé sous u_C porte q = C·u_C, et la capacité d'un condensateur donné ne change pas avec la tension.
:::

::: verifie À toi : tension atteinte
Un générateur de courant débite I = 0,10 mA pendant 22 s dans un condensateur neutre de 220 µF. Quelle tension à ses bornes ?

---

q = I·t = 0,10·10⁻³ A × 22 s = 2,2·10⁻³ C, puis u_C = q/C = 2,2·10⁻³ C / 220·10⁻⁶ F = 10 V.
:::

::: retenir
q = C·u_C : à C fixée, la charge est proportionnelle à la tension ; à courant constant, u_C = (I/C)·t et la pente k de la droite donne C = I/k.
:::

## 🧱 Le condensateur plan et ses limites de tension

Pourquoi un condensateur au mica est-il minuscule tandis qu'un électrochimique est plus gros qu'une pile ? Qu'est-ce qui, dans la construction d'un condensateur, fixe sa capacité ?

::: figure Un condensateur plan : deux armatures parallèles de surface S en regard, écartées de e, séparées par un diélectrique de permittivité ε
<svg viewBox="0 0 340 175"><title>Condensateur plan : deux armatures de surface S écartées de e autour d'un diélectrique</title><rect x="70" y="60" width="180" height="8" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><rect x="70" y="68" width="180" height="44" fill="#fed7aa" stroke="#0f172a" stroke-width="1.2"/><rect x="70" y="112" width="180" height="8" fill="#94a3b8" stroke="#0f172a" stroke-width="1.6"/><line x1="160" y1="60" x2="160" y2="28" stroke="#0f172a" stroke-width="1.6"/><line x1="160" y1="120" x2="160" y2="152" stroke="#0f172a" stroke-width="1.6"/><line x1="268" y1="68" x2="268" y2="112" stroke="#0f172a" stroke-width="1.6"/><polygon points="268,68 264,76 272,76" fill="#0f172a"/><polygon points="268,112 264,104 272,104" fill="#0f172a"/><text x="284" y="94" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e</text><text x="160" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="160" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text><text x="160" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">diélectrique (ε)</text><text x="100" y="52" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">armature, surface S</text></svg>
:::

La figure montre les trois grandeurs qui fixent C : la surface S des armatures en regard, leur écartement e et le diélectrique, de permittivité ε.

::: propriete
**Capacité d'un condensateur plan** — La capacité est proportionnelle à S et inversement proportionnelle à e :

$$ C = ε·S/e $$

ε est la **permittivité absolue** du diélectrique ; elle s'exprime en farads par mètre (F·m⁻¹). Pour le vide, ε₀ = 1/(36π·10⁹) ≈ 8,8·10⁻¹² F·m⁻¹ ; celle de l'air est pratiquement égale à ε₀, et tous les autres diélectriques ont une permittivité plus grande. La **permittivité relative** ε_r = ε/ε₀ donne C = ε_r·ε₀·S/e. Quelques ε_r : air 1 ; papier paraffiné 2 à 2,5 ; polystyrène 2 à 3 ; verre 4 à 7 ; mica 5 à 8 ; céramique 15 à 2500.
:::

::: exemple Capacité d'un condensateur au mica

1. Données : S = 0,20 m², e = 0,050 mm, ε_r = 6. On convertit d'abord e = 0,050 mm = 5,0·10⁻⁵ m, car ε₀ est en F·m⁻¹.
2. ε = ε_r·ε₀ = 6 × 8,8·10⁻¹² ≈ 5,3·10⁻¹¹ F·m⁻¹.
3. C = ε·S/e = 5,3·10⁻¹¹ × 0,20 / 5,0·10⁻⁵ ≈ 2,1·10⁻⁷ F, soit 0,21 µF.
4. Si on divise e par 2, S et ε_r étant inchangés, C est multipliée par 2 : on gagne en capacité en rapprochant les armatures.

:::

> ⚠️ Piège classique : laisser e en millimètres (ou S en cm²) dans la formule. Le résultat est alors faux d'un facteur 1000 (ou 10⁴). Convertis toujours en mètres et en mètres carrés avant de calculer.

::: propriete
**Tensions caractéristiques** — Une tension trop élevée fait jaillir une étincelle dans le diélectrique, qui est alors troué s'il est solide : c'est le **claquage**. La **tension de claquage** est la plus petite tension (en valeur absolue) qui fait jaillir cette étincelle. La **tension de service**, indiquée sur le boîtier, est la tension nominale : elle est nettement inférieure à la tension de claquage.
:::

::: verifie À toi : rapprocher les armatures
Dans un condensateur plan, on divise l'écartement e par 4 sans changer S ni le diélectrique. Comment varie C ?

---

C = ε·S/e est inversement proportionnelle à e : si e est divisé par 4, C est multipliée par 4. Les autres facteurs (ε, S) ne changent pas.
:::

::: retenir
C = ε·S/e = ε_r·ε₀·S/e pour un condensateur plan (ε en F·m⁻¹) ; la tension de service reste nettement sous la tension de claquage.
:::

## 🔋 L'énergie emmagasinée par un condensateur

Dans un flash, une pile charge lentement le condensateur sous quelques centaines de volts ; l'éclair le vide en une fraction de seconde. Relié à un petit moteur, un condensateur chargé le fait tourner, puis le moteur s'arrête tout seul.
Combien d'énergie contient le condensateur, et de quoi dépend-elle ?

::: definition
**Énergie emmagasinée** — Un condensateur est un réservoir d'énergie potentielle électrique (ou électrostatique). Sous la tension u, l'énergie qu'il emmagasine vaut, avec C en F, u en V et E_C en J :

$$ E_C = ½·C·u² = q²/(2C) = ½·q·u $$
:::

Les trois écritures sont équivalentes, car q = C·u : on choisit celle qui utilise les données. Cette énergie est restituée à la décharge : en chaleur dans les conducteurs, en énergie cinétique dans un moteur, en lumière dans une DEL ou dans l'éclair d'un flash. Le moteur s'arrête quand le réservoir est vide.

::: exemple Énergie d'un flash : 150 µF sous 300 V

1. Avec la tension : E_C = ½ × 150·10⁻⁶ F × (300 V)² = ½ × 150·10⁻⁶ × 9,0·10⁴ = 6,75 J.
2. Avec la charge : q = C·u = 150·10⁻⁶ × 300 = 4,5·10⁻² C, puis ½·q·u = ½ × 4,5·10⁻² × 300 = 6,75 J ✓.
3. Avec q²/(2C) : (4,5·10⁻²)² / (2 × 150·10⁻⁶) = 2,025·10⁻³ / 3,0·10⁻⁴ = 6,75 J ✓.

:::

::: exemple Deux paliers de tension

1. On charge un condensateur de capacité C de 0 à 6 V, puis de 6 V à 12 V. À 6 V il emmagasine ½·C·6² = 18·C (en joules, C en farads).
2. À 12 V il emmagasine ½·C·12² = 72·C, donc la seconde étape ajoute 72·C − 18·C = 54·C.
3. C'est 3 fois ce qu'a coûté la première étape, alors que la tension n'a « que » doublé de 6 V à 12 V : l'énergie suit u², pas u.

:::

> ⚠️ Piège classique : « si je double la tension, j'ai deux fois plus d'énergie ». Non : u est au carré, donc doubler u multiplie E_C par **4**. Autre oubli fréquent : le facteur ½.

::: propriete
**Proportionnalités** — À tension fixée, E_C est proportionnelle à C. À capacité fixée, E_C est proportionnelle à u² (et à q²) : doubler u ou q multiplie E_C par 4.
:::

::: verifie À toi : une énergie
Quelle énergie emmagasine un condensateur de 22 µF chargé sous 15 V ?

---

E_C = ½·C·u² = ½ × 22·10⁻⁶ × 15² = ½ × 22·10⁻⁶ × 225 = 2,475·10⁻³ J, soit environ 2,5 mJ ; la tension est bien au carré et le facteur ½ est gardé.
:::

::: retenir
E_C = ½·C·u² = q²/(2C) = ½·q·u : proportionnelle à C et à u², restituée à la décharge sous forme de chaleur, de mouvement ou de lumière.
:::

## ⏱️ La charge d'un dipôle RC

Avec un oscilloscope à mémoire, on observe la tension u_C aux bornes du condensateur quand on bascule K en 1 sur un condensateur neutre associé à un résistor : la courbe ne saute pas à E, elle monte progressivement.
Selon quelle loi, et que devient le courant pendant ce temps ?

::: definition
**Dipôle RC et échelon de tension** — Un dipôle RC est un résistor de résistance R associé en série avec un condensateur de capacité C. Quand la tension à ses bornes passe brusquement de 0 à une valeur constante E, on dit qu'il reçoit un **échelon de tension**. La charge du condensateur n'est pas instantanée : c'est un **phénomène transitoire**.
:::

Pour la décrire, on applique la loi des mailles au circuit de charge, avec u_R = R·i et i = dq/dt = C·du_C/dt.

::: exemple Mettre en équation puis résoudre

1. Loi des mailles : u_R + u_C − E = 0, soit R·i + u_C = E.
2. Avec i = C·du_C/dt : **u_C + RC·du_C/dt = E**. On pose τ = RC, d'où du_C/dt + u_C/τ = E/τ.
3. Avec u_C = q/C, la même équation s'écrit dq/dt + q/τ = E/R ; en multipliant par τ : τ·dq/dt + q = C·E, dont le second membre est la charge finale Q₀ = C·E. Avec u_C = (1/C)·∫ i dt, elle s'écrit aussi i + (1/τ)·∫ i dt = E/R.
4. On cherche une solution de la forme u_C(t) = A·e^(−αt) + B. À t = 0, u_C = 0 donne A + B = 0, soit B = −A et u_C = A(e^(−αt) − 1).
5. On remplace dans l'équation : −A + (1 − ατ)·A·e^(−αt) = E, vraie pour tout t. Donc A = −E (et B = E) et 1 − ατ = 0, soit α = 1/τ.
6. D'où la solution, puis q = C·u_C et i = dq/dt :

$$ u_C(t) = E·(1 − e^(−t/τ))   q(t) = Q₀·(1 − e^(−t/τ))   i(t) = I₀·e^(−t/τ) $$

avec Q₀ = C·E et I₀ = E/R.

:::

Voici la courbe de u_C(t) pour E = 6,0 V, R = 2,0 kΩ et C = 50 µF, donc τ = RC = 2,0·10³ × 50·10⁻⁶ = 0,10 s = 100 ms.

::: figure La tension u_C part de 0, croît de plus en plus lentement et s'approche de l'asymptote u_C = E = 6,0 V (τ = 100 ms)
<svg viewBox="0 0 340 230"><title>Courbe de charge u_C(t) croissante vers l'asymptote E = 6,0 V</title><line x1="52" y1="22" x2="52" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="74.8" y1="22" x2="74.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="97.7" y1="22" x2="97.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="120.5" y1="22" x2="120.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="143.3" y1="22" x2="143.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="166.2" y1="22" x2="166.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="189" y1="22" x2="189" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="211.8" y1="22" x2="211.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="234.7" y1="22" x2="234.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="257.5" y1="22" x2="257.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="280.3" y1="22" x2="280.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="303.2" y1="22" x2="303.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326" y1="22" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="162" x2="326" y2="162" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="134" x2="326" y2="134" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="106" x2="326" y2="106" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="78" x2="326" y2="78" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="50" x2="326" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="22" x2="326" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="196" x2="52" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="52,12 48,20 56,20" fill="#0f172a"/><line x1="52" y1="187" x2="52" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="52" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="97.7" y1="187" x2="97.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="97.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="143.3" y1="187" x2="143.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="143.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="189" y1="187" x2="189" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="189" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">300</text><line x1="234.7" y1="187" x2="234.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="234.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><line x1="280.3" y1="187" x2="280.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="280.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">500</text><line x1="326" y1="187" x2="326" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="326" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">600</text><line x1="49" y1="190" x2="55" y2="190" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="194" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="49" y1="162" x2="55" y2="162" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="166" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="49" y1="134" x2="55" y2="134" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="138" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="49" y1="106" x2="55" y2="106" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="110" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="49" y1="78" x2="55" y2="78" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="82" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="49" y1="50" x2="55" y2="50" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="49" y1="22" x2="55" y2="22" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="26" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="322" y="224" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="60" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_C (V)</text><line x1="52" y1="22" x2="326" y2="22" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><polyline points="52,190 54.3,181.8 56.6,174 58.9,166.6 61.1,159.5 63.4,152.8 65.7,146.5 68,140.4 70.3,134.6 72.5,129.1 74.8,123.9 77.1,118.9 79.4,114.2 81.7,109.7 84,105.4 86.2,101.4 88.5,97.5 90.8,93.8 93.1,90.3 95.4,87 97.7,83.8 100,80.8 102.2,77.9 104.5,75.2 106.8,72.6 109.1,70.1 111.4,67.8 113.7,65.6 115.9,63.4 118.2,61.4 120.5,59.5 122.8,57.7 125.1,55.9 127.3,54.3 129.6,52.7 131.9,51.2 134.2,49.8 136.5,48.4 138.8,47.1 141.1,45.9 143.3,44.7 145.6,43.6 147.9,42.6 150.2,41.6 152.5,40.6 154.8,39.7 157,38.8 159.3,38 161.6,37.2 163.9,36.5 166.2,35.8 168.4,35.1 170.7,34.5 173,33.9 175.3,33.3 177.6,32.7 179.9,32.2 182.2,31.7 184.4,31.2 186.7,30.8 189,30.4 191.3,30 193.6,29.6 195.8,29.2 198.1,28.8 200.4,28.5 202.7,28.2 205,27.9 207.3,27.6 209.6,27.3 211.8,27.1 214.1,26.8 216.4,26.6 218.7,26.4 221,26.2 223.2,26 225.5,25.8 227.8,25.6 230.1,25.4 232.4,25.2 234.7,25.1 236.9,24.9 239.2,24.8 241.5,24.6 243.8,24.5 246.1,24.4 248.4,24.3 250.7,24.2 252.9,24.1 255.2,24 257.5,23.9 259.8,23.8 262.1,23.7 264.4,23.6 266.6,23.5 268.9,23.5 271.2,23.4 273.5,23.3 275.8,23.3 278.1,23.2 280.3,23.1 282.6,23.1 284.9,23 287.2,23 289.5,22.9 291.8,22.9 294,22.8 296.3,22.8 298.6,22.8 300.9,22.7 303.2,22.7 305.4,22.7 307.7,22.6 310,22.6 312.3,22.6 314.6,22.5 316.9,22.5 319.1,22.5 321.4,22.5 323.7,22.4 326,22.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><text x="307.7" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text></svg>
:::

La courbe commence avec une forte pente puis s'aplatit sur l'asymptote d'ordonnée E : le « E » de la formule est cette asymptote.

::: exemple Valeurs à t = 200 ms

1. t/τ = 200 ms / 100 ms = 2 et e^(−2) ≈ 0,135.
2. u_C = E(1 − e^(−2)) = 6,0 × (1 − 0,135) ≈ 5,2 V.
3. i = I₀·e^(−2) avec I₀ = E/R = 6,0 / 2,0·10³ = 3,0 mA, donc i ≈ 3,0 × 0,135 ≈ 0,41 mA, positif pendant la charge.
4. Q₀ = C·E = 50·10⁻⁶ × 6,0 = 300 µC est la charge maximale ; à 200 ms, q = C·u_C = 50 µF × 5,2 V ≈ 260 µC, soit 87 % de Q₀.

:::

> ⚠️ Piège classique : « le condensateur est déchargé donc i = 0 à t = 0 ». Faux : c'est la **tension** u_C qui vaut 0 à t = 0 (elle ne peut pas sauter). Toute la tension E se retrouve alors aux bornes de R, donc i(0) = E/R = I₀, le maximum. C'est à la **fin** de la charge que i tend vers 0 et que u_C tend vers E.

::: propriete
**Charge d'un dipôle RC** — Au début : u_C = 0 et i = E/R. À la fin : u_C = E, q = C·E et i = 0. Entre les deux, u_C et q croissent exponentiellement tandis que i décroît exponentiellement. Pour voir i, on lit u_R = R·i sur une voie de l'oscilloscope : le générateur est à masse flottante, la masse en A ; Y1 donne u_DA = R·i et Y2, avec le bouton INV, donne u_AB = u_C.
:::

::: verifie À toi : une charge numérique
E = 15 V, R = 5,0 kΩ, C = 12 µF. Donne τ, I₀ et la tension à t = τ.

---

τ = R·C = 5,0·10³ × 12·10⁻⁶ = 6,0·10⁻² s = 60 ms ; I₀ = E/R = 15 / 5,0·10³ = 3,0 mA ; à t = τ, u_C = E(1 − e^(−1)) = 15 × 0,63 ≈ 9,5 V.
:::

::: retenir
Charge : u_C = E(1 − e^(−t/τ)), q = Q₀(1 − e^(−t/τ)), i = I₀·e^(−t/τ) avec τ = RC, Q₀ = CE, I₀ = E/R.
:::

## 🔻 La décharge d'un condensateur dans un résistor

Le condensateur est chargé sous E et on bascule K en position 2 : il se ferme sur R, sans générateur. Sa tension descend progressivement, et le courant change de sens.
Comment u_C, q et i évoluent-ils ?

::: exemple Mettre en équation puis résoudre

1. Loi des mailles : u_C + u_R = 0, soit u_C + R·i = 0. Avec i = C·du_C/dt : **u_C + RC·du_C/dt = 0** ; l'équation n'a pas de second membre. En q : dq/dt + q/τ = 0 ; en i : i + (1/τ)·∫ i dt = 0.
2. Solution de la forme u_C = A·e^(−αt). À t = 0, u_C = E donne A = E.
3. On remplace dans l'équation : (−α + 1/τ)·A·e^(−αt) = 0 pour tout t, donc α = 1/τ.
4. Avec q = C·u_C et i = dq/dt :

$$ u_C(t) = E·e^(−t/τ)   q(t) = Q₀·e^(−t/τ)   i(t) = −I₀·e^(−t/τ) $$

avec Q₀ = C·E et I₀ = E/R.

:::

::: figure Décharge pour E = 6,0 V et τ = 100 ms : u_C part de E et tend vers 0 ; la tangente à l'origine coupe l'axe des temps en t = τ, où la courbe vaut 0,37 E
<svg viewBox="0 0 340 230"><title>Courbe de décharge u_C(t) décroissante depuis E = 6,0 V, avec sa tangente à l'origine</title><line x1="52" y1="22" x2="52" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="74.8" y1="22" x2="74.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="97.7" y1="22" x2="97.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="120.5" y1="22" x2="120.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="143.3" y1="22" x2="143.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="166.2" y1="22" x2="166.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="189" y1="22" x2="189" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="211.8" y1="22" x2="211.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="234.7" y1="22" x2="234.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="257.5" y1="22" x2="257.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="280.3" y1="22" x2="280.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="303.2" y1="22" x2="303.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326" y1="22" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="162" x2="326" y2="162" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="134" x2="326" y2="134" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="106" x2="326" y2="106" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="78" x2="326" y2="78" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="50" x2="326" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="22" x2="326" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="196" x2="52" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="52,12 48,20 56,20" fill="#0f172a"/><line x1="52" y1="187" x2="52" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="52" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="97.7" y1="187" x2="97.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="97.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="143.3" y1="187" x2="143.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="143.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="189" y1="187" x2="189" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="189" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">300</text><line x1="234.7" y1="187" x2="234.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="234.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><line x1="280.3" y1="187" x2="280.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="280.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">500</text><line x1="326" y1="187" x2="326" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="326" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">600</text><line x1="49" y1="190" x2="55" y2="190" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="194" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="49" y1="162" x2="55" y2="162" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="166" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="49" y1="134" x2="55" y2="134" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="138" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="49" y1="106" x2="55" y2="106" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="110" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="49" y1="78" x2="55" y2="78" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="82" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="49" y1="50" x2="55" y2="50" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="49" y1="22" x2="55" y2="22" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="26" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="322" y="224" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="60" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_C (V)</text><line x1="52" y1="22" x2="97.7" y2="190" stroke="#c2410c" stroke-width="1.8" stroke-dasharray="5 3"/><polyline points="52,22 54.3,30.2 56.6,38 58.9,45.4 61.1,52.5 63.4,59.2 65.7,65.5 68,71.6 70.3,77.4 72.5,82.9 74.8,88.1 77.1,93.1 79.4,97.8 81.7,102.3 84,106.6 86.2,110.6 88.5,114.5 90.8,118.2 93.1,121.7 95.4,125 97.7,128.2 100,131.2 102.2,134.1 104.5,136.8 106.8,139.4 109.1,141.9 111.4,144.2 113.7,146.4 115.9,148.6 118.2,150.6 120.5,152.5 122.8,154.3 125.1,156.1 127.3,157.7 129.6,159.3 131.9,160.8 134.2,162.2 136.5,163.6 138.8,164.9 141.1,166.1 143.3,167.3 145.6,168.4 147.9,169.4 150.2,170.4 152.5,171.4 154.8,172.3 157,173.2 159.3,174 161.6,174.8 163.9,175.5 166.2,176.2 168.4,176.9 170.7,177.5 173,178.1 175.3,178.7 177.6,179.3 179.9,179.8 182.2,180.3 184.4,180.8 186.7,181.2 189,181.6 191.3,182 193.6,182.4 195.8,182.8 198.1,183.2 200.4,183.5 202.7,183.8 205,184.1 207.3,184.4 209.6,184.7 211.8,184.9 214.1,185.2 216.4,185.4 218.7,185.6 221,185.8 223.2,186 225.5,186.2 227.8,186.4 230.1,186.6 232.4,186.8 234.7,186.9 236.9,187.1 239.2,187.2 241.5,187.4 243.8,187.5 246.1,187.6 248.4,187.7 250.7,187.8 252.9,187.9 255.2,188 257.5,188.1 259.8,188.2 262.1,188.3 264.4,188.4 266.6,188.5 268.9,188.5 271.2,188.6 273.5,188.7 275.8,188.7 278.1,188.8 280.3,188.9 282.6,188.9 284.9,189 287.2,189 289.5,189.1 291.8,189.1 294,189.2 296.3,189.2 298.6,189.2 300.9,189.3 303.2,189.3 305.4,189.3 307.7,189.4 310,189.4 312.3,189.4 314.6,189.5 316.9,189.5 319.1,189.5 321.4,189.5 323.7,189.6 326,189.6" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="97.7" y1="190" x2="97.7" y2="128.2" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="2 3"/><circle cx="97.7" cy="128.2" r="3.6" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="105.7" y="120.2" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,37 E</text><text x="97.7" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">τ</text></svg>
:::

La courbe est l'image « retournée » de la charge : u_C part de E et tend vers 0, sans jamais couper l'axe en un temps fini.

::: figure Le courant i part de +I₀ pendant la charge, tend vers 0, puis se retourne en un courant négatif à la bascule de K en 2 (I₀ = 3,0 mA, τ = 100 ms)
<svg viewBox="0 0 340 230"><title>Intensité i(t) : positive pendant la charge, négative pendant la décharge</title><line x1="52" y1="22" x2="52" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="74.8" y1="22" x2="74.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="97.7" y1="22" x2="97.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="120.5" y1="22" x2="120.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="143.3" y1="22" x2="143.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="166.2" y1="22" x2="166.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="189" y1="22" x2="189" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="211.8" y1="22" x2="211.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="234.7" y1="22" x2="234.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="257.5" y1="22" x2="257.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="280.3" y1="22" x2="280.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="303.2" y1="22" x2="303.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326" y1="22" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="106" x2="326" y2="106" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="22" x2="326" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="106" x2="332" y2="106" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="196" x2="52" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,106 328,102 328,110" fill="#0f172a"/><polygon points="52,12 48,20 56,20" fill="#0f172a"/><line x1="52" y1="103" x2="52" y2="109" stroke="#0f172a" stroke-width="1.2"/><text x="52" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="97.7" y1="103" x2="97.7" y2="109" stroke="#0f172a" stroke-width="1.2"/><text x="97.7" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="143.3" y1="103" x2="143.3" y2="109" stroke="#0f172a" stroke-width="1.2"/><text x="143.3" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><line x1="189" y1="103" x2="189" y2="109" stroke="#0f172a" stroke-width="1.2"/><text x="189" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">600</text><line x1="234.7" y1="103" x2="234.7" y2="109" stroke="#0f172a" stroke-width="1.2"/><text x="234.7" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">800</text><line x1="280.3" y1="103" x2="280.3" y2="109" stroke="#0f172a" stroke-width="1.2"/><text x="280.3" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1000</text><line x1="326" y1="103" x2="326" y2="109" stroke="#0f172a" stroke-width="1.2"/><text x="326" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1200</text><line x1="49" y1="190" x2="55" y2="190" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="194" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="49" y1="106" x2="55" y2="106" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="110" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="49" y1="22" x2="55" y2="22" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="26" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><text x="322" y="224" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="60" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i (mA)</text><polyline points="52,22 53.7,28.1 55.4,33.7 57.1,38.9 58.8,43.8 60.6,48.3 62.3,52.4 64,56.3 65.7,59.9 67.4,63.2 69.1,66.3 70.8,69.2 72.5,71.8 74.3,74.3 76,76.6 77.7,78.7 79.4,80.7 81.1,82.5 82.8,84.2 84.5,85.8 86.2,87.3 88,88.6 89.7,89.9 91.4,91 93.1,92.1 94.8,93.1 96.5,94 98.2,94.9 99.9,95.7 101.7,96.5 103.4,97.1 105.1,97.8 106.8,98.4 108.5,98.9 110.2,99.4 111.9,99.9 113.6,100.4 115.4,100.8 117.1,101.1 118.8,101.5 120.5,101.8 122.2,102.1 123.9,102.4 125.6,102.7 127.3,102.9 129.1,103.1 130.8,103.3 132.5,103.5 134.2,103.7 135.9,103.9 137.6,104 139.3,104.2 141,104.3 142.8,104.4 144.5,104.5 146.2,104.6 147.9,104.7 149.6,104.8 151.3,104.9 153,105 154.7,105.1 156.5,105.1 158.2,105.2 159.9,105.3 161.6,105.3 163.3,105.4 165,105.4 166.7,105.4 168.4,105.5 170.2,105.5 171.9,105.6 173.6,105.6 175.3,105.6 177,105.6 178.7,105.7 180.4,105.7 182.1,105.7 183.9,105.7 185.6,105.8 187.3,105.8 189,105.8" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="189" y1="105.8" x2="189" y2="189.8" stroke="#0f6e56" stroke-width="1.6" stroke-dasharray="2 3"/><polyline points="189,189.8 190.7,183.7 192.4,178.1 194.1,172.9 195.8,168.1 197.6,163.6 199.3,159.4 201,155.6 202.7,152 204.4,148.7 206.1,145.6 207.8,142.7 209.6,140.1 211.3,137.6 213,135.3 214.7,133.2 216.4,131.2 218.1,129.4 219.8,127.7 221.5,126.2 223.2,124.7 225,123.3 226.7,122.1 228.4,120.9 230.1,119.9 231.8,118.8 233.5,117.9 235.2,117.1 236.9,116.3 238.7,115.5 240.4,114.8 242.1,114.2 243.8,113.6 245.5,113.1 247.2,112.5 248.9,112.1 250.7,111.6 252.4,111.2 254.1,110.8 255.8,110.5 257.5,110.2 259.2,109.9 260.9,109.6 262.6,109.3 264.4,109.1 266.1,108.9 267.8,108.7 269.5,108.5 271.2,108.3 272.9,108.1 274.6,108 276.3,107.8 278.1,107.7 279.8,107.6 281.5,107.5 283.2,107.4 284.9,107.3 286.6,107.2 288.3,107.1 290,107 291.8,106.9 293.5,106.9 295.2,106.8 296.9,106.7 298.6,106.7 300.3,106.6 302,106.6 303.7,106.6 305.4,106.5 307.2,106.5 308.9,106.4 310.6,106.4 312.3,106.4 314,106.4 315.7,106.3 317.4,106.3 319.1,106.3 320.9,106.3 322.6,106.2 324.3,106.2 326,106.2" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><text x="251" y="36" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">bascule de K en 2</text></svg>
:::

Sur le graphe, le saut de la valeur presque nulle de fin de charge à environ −I₀ montre que le courant de décharge circule en sens contraire de celui de charge, ce que traduit le signe moins de i(t).

::: exemple Valeurs à t = τ (E = 6,0 V, R = 2,0 kΩ, C = 50 µF)

1. τ = 100 ms et e^(−1) ≈ 0,37 : u_C(τ) = 6,0 × 0,37 ≈ 2,2 V.
2. I₀ = E/R = 3,0 mA, donc i(τ) = −3,0 × 0,37 ≈ −1,1 mA : négatif, car le courant va à contre-sens du sens positif de la charge.
3. L'énergie emmagasinée au départ, ½·C·E² = ½ × 50·10⁻⁶ × 36 = 9,0·10⁻⁴ J = 0,90 mJ, est dissipée peu à peu par effet Joule dans R, et cette énergie totale ne dépend pas de la valeur de R.

:::

> ⚠️ Piège classique : écrire i(t) = + I₀·e^(−t/τ) pour la décharge. Le signe + décrirait un courant de même sens que celui de la charge, alors que q diminue : i = dq/dt est négatif.

::: exemple Un défibrillateur est un dipôle RC

1. Un condensateur est chargé lentement sous une tension de quelques kilovolts : c'est un réservoir d'énergie, qui sert à rétablir un rythme cardiaque en choquant le thorax.
2. Le thorax du patient a une résistance, de l'ordre de 75 Ω : le condensateur et le thorax, en série, forment un dipôle RC.
3. À la décharge, la tension décroît comme E·e^(−t/τ), mais l'impulsion est coupée au bout d'une dizaine de millisecondes, avant que le condensateur soit vide : c'est un « choc exponentiel **tronqué** ».

:::

::: propriete
**Décharge d'un dipôle RC** — u_C = E·e^(−t/τ) décroît de E vers 0 ; q = Q₀·e^(−t/τ) tend vers 0 ; i = −I₀·e^(−t/τ) est négatif et tend vers 0 par valeurs négatives. Toute l'énergie ½·C·E² est finalement dissipée dans le résistor.
:::

::: verifie À toi : une décharge numérique
E = 10 V, R = 5,0 kΩ, C = 4,0 µF. Quelles valeurs de u_C et de i à t = 40 ms ?

---

τ = RC = 5,0·10³ × 4,0·10⁻⁶ = 20 ms, donc t = 2τ et e^(−2) ≈ 0,135. u_C = 10 × 0,135 ≈ 1,4 V ; I₀ = 10 / 5,0·10³ = 2,0 mA, donc i = −2,0 × 0,135 ≈ −0,27 mA (négatif : décharge).
:::

::: retenir
Décharge : u_C = E·e^(−t/τ), q = Q₀·e^(−t/τ), i = −I₀·e^(−t/τ) : le courant est négatif et toute l'énergie finit en chaleur dans R.
:::

## 🎯 La constante de temps τ = RC

On charge un condensateur de 1,0 µF sous E = 6,0 V à travers quatre résistors successifs, et on relève sur l'oscillogramme la durée t au bout de laquelle u_C atteint 4,0 V (le manuel laisse le tableau à remplir ; les durées ci-dessous sont des valeurs d'illustration calculées).
Comment résumer en un seul nombre la rapidité d'un dipôle RC, et comment le lire sur une courbe ?

| R | 5 kΩ | 10 kΩ | 15 kΩ | 20 kΩ |
| --- | --- | --- | --- | --- |
| durée pour u_C = 4,0 V | 5,5 ms | 11 ms | 16,5 ms | 22 ms |

La durée est proportionnelle à R ; avec R fixé, on trouverait de même qu'elle est proportionnelle à C. Elle suit donc le produit R·C.

::: definition
**Constante de temps** — **τ = R·C**. Elle a la dimension d'un temps : R = tension/intensité et C = charge/tension, donc R·C = charge/intensité, soit des secondes (Ω·F = s). C'est la grandeur qui renseigne sur la rapidité de la charge et de la décharge : plus τ est petite, plus elles sont rapides.
:::

::: figure Deux lectures de τ sur la courbe de charge (E = 6,0 V, τ = 100 ms) : la tangente à l'origine (orange) coupe l'asymptote u_C = E en t = τ, et la courbe passe par le point 0,63 E à t = τ
<svg viewBox="0 0 340 230"><title>Courbe de charge avec sa tangente à l'origine et le point d'ordonnée 0,63 E</title><line x1="52" y1="22" x2="52" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="74.8" y1="22" x2="74.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="97.7" y1="22" x2="97.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="120.5" y1="22" x2="120.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="143.3" y1="22" x2="143.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="166.2" y1="22" x2="166.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="189" y1="22" x2="189" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="211.8" y1="22" x2="211.8" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="234.7" y1="22" x2="234.7" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="257.5" y1="22" x2="257.5" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="280.3" y1="22" x2="280.3" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="303.2" y1="22" x2="303.2" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="326" y1="22" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="326" y2="190" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="162" x2="326" y2="162" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="134" x2="326" y2="134" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="106" x2="326" y2="106" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="78" x2="326" y2="78" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="50" x2="326" y2="50" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="22" x2="326" y2="22" stroke="#e2e8f0" stroke-width="1"/><line x1="52" y1="190" x2="332" y2="190" stroke="#0f172a" stroke-width="1.6"/><line x1="52" y1="196" x2="52" y2="16" stroke="#0f172a" stroke-width="1.6"/><polygon points="336,190 328,186 328,194" fill="#0f172a"/><polygon points="52,12 48,20 56,20" fill="#0f172a"/><line x1="52" y1="187" x2="52" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="52" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="97.7" y1="187" x2="97.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="97.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">100</text><line x1="143.3" y1="187" x2="143.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="143.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">200</text><line x1="189" y1="187" x2="189" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="189" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">300</text><line x1="234.7" y1="187" x2="234.7" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="234.7" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">400</text><line x1="280.3" y1="187" x2="280.3" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="280.3" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">500</text><line x1="326" y1="187" x2="326" y2="193" stroke="#0f172a" stroke-width="1.2"/><text x="326" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">600</text><line x1="49" y1="190" x2="55" y2="190" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="194" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0</text><line x1="49" y1="162" x2="55" y2="162" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="166" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="49" y1="134" x2="55" y2="134" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="138" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2</text><line x1="49" y1="106" x2="55" y2="106" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="110" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="49" y1="78" x2="55" y2="78" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="82" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="49" y1="50" x2="55" y2="50" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="54" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="49" y1="22" x2="55" y2="22" stroke="#0f172a" stroke-width="1.2"/><text x="45" y="26" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="322" y="224" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="60" y="14" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_C (V)</text><line x1="52" y1="22" x2="326" y2="22" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="52" y1="190" x2="97.7" y2="22" stroke="#c2410c" stroke-width="1.8" stroke-dasharray="5 3"/><polyline points="52,190 54.3,181.8 56.6,174 58.9,166.6 61.1,159.5 63.4,152.8 65.7,146.5 68,140.4 70.3,134.6 72.5,129.1 74.8,123.9 77.1,118.9 79.4,114.2 81.7,109.7 84,105.4 86.2,101.4 88.5,97.5 90.8,93.8 93.1,90.3 95.4,87 97.7,83.8 100,80.8 102.2,77.9 104.5,75.2 106.8,72.6 109.1,70.1 111.4,67.8 113.7,65.6 115.9,63.4 118.2,61.4 120.5,59.5 122.8,57.7 125.1,55.9 127.3,54.3 129.6,52.7 131.9,51.2 134.2,49.8 136.5,48.4 138.8,47.1 141.1,45.9 143.3,44.7 145.6,43.6 147.9,42.6 150.2,41.6 152.5,40.6 154.8,39.7 157,38.8 159.3,38 161.6,37.2 163.9,36.5 166.2,35.8 168.4,35.1 170.7,34.5 173,33.9 175.3,33.3 177.6,32.7 179.9,32.2 182.2,31.7 184.4,31.2 186.7,30.8 189,30.4 191.3,30 193.6,29.6 195.8,29.2 198.1,28.8 200.4,28.5 202.7,28.2 205,27.9 207.3,27.6 209.6,27.3 211.8,27.1 214.1,26.8 216.4,26.6 218.7,26.4 221,26.2 223.2,26 225.5,25.8 227.8,25.6 230.1,25.4 232.4,25.2 234.7,25.1 236.9,24.9 239.2,24.8 241.5,24.6 243.8,24.5 246.1,24.4 248.4,24.3 250.7,24.2 252.9,24.1 255.2,24 257.5,23.9 259.8,23.8 262.1,23.7 264.4,23.6 266.6,23.5 268.9,23.5 271.2,23.4 273.5,23.3 275.8,23.3 278.1,23.2 280.3,23.1 282.6,23.1 284.9,23 287.2,23 289.5,22.9 291.8,22.9 294,22.8 296.3,22.8 298.6,22.8 300.9,22.7 303.2,22.7 305.4,22.7 307.7,22.6 310,22.6 312.3,22.6 314.6,22.5 316.9,22.5 319.1,22.5 321.4,22.5 323.7,22.4 326,22.4" fill="none" stroke="#0f6e56" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/><line x1="97.7" y1="190" x2="97.7" y2="22" stroke="#0f6e56" stroke-width="1.2" stroke-dasharray="2 3"/><circle cx="97.7" cy="83.8" r="3.6" fill="#0f6e56" stroke="#0f172a" stroke-width="1"/><text x="105.7" y="97.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,63 E</text><text x="307.7" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E</text><text x="97.7" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#c2410c" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">τ</text></svg>
:::

Sur la figure, la tangente à l'origine rejoint l'asymptote d'ordonnée E à l'abscisse τ, et la verticale de cette abscisse coupe la courbe à l'ordonnée 0,63 E.

::: exemple Trouver τ de plusieurs façons

1. **Par calcul** : τ = R·C, par exemple 2,0 kΩ × 50 µF = 100 ms.
2. **Par la tangente à l'origine** : u_C = a·t avec a = (du_C/dt) à t = 0 = E/τ ; cette droite atteint u_C = E quand E·t/τ = E, donc en t = τ. Pour la décharge, elle coupe l'axe des temps en t = τ ; pour i(t), la tangente à l'origine coupe aussi l'axe des temps en t = τ.
3. **Par la lecture de 0,63 E** (charge) : pour t = τ, u_C = E(1 − e^(−1)) ≈ 0,63 E. En décharge, u_C(τ) = E·e^(−1) ≈ 0,37 E.
4. **Durée « complète »** : u_C ≥ 0,99 E équivaut à e^(−t/τ) ≤ 0,01, soit t ≥ τ·Log 100 = 2·τ·Log 10 ≈ 4,6 τ (Log désigne le logarithme népérien, comme dans le manuel), donc t ≃ 5 τ. À 1 ‰ près, t ≥ τ·Log 1000 ≈ 6,9 τ ≃ 7 τ.

:::

> ⚠️ Piège classique : prendre τ pour la durée totale de la charge. À t = τ, la charge n'est faite qu'à **63 %** ; il faut environ 5 τ pour la terminer à 1 % près.

::: propriete
**Récapitulation** — Pour une charge, u_C vaut 0, 0,63 E, 0,99 E, 0,999 E aux instants 0, τ, 4,6 τ, 6,9 τ ; pour une décharge, E, 0,37 E, 0,01 E, 0,001 E aux mêmes instants. Cas limite : u_C n'atteint E (ou 0) qu'au bout d'une durée infinie.
:::

::: verifie À toi : lire τ
Sur une courbe de décharge partant de E = 9,0 V, on lit que u_C = 3,3 V à t = 12 ms. Que vaut τ, et quelle est la résistance si C = 0,50 µF ?

---

3,3 V ≈ 0,37 × 9,0 V : c'est l'ordonnée 0,37 E, donc l'abscisse lue est τ = 12 ms. Alors R = τ/C = 12·10⁻³ / 0,50·10⁻⁶ = 2,4·10⁴ Ω = 24 kΩ.
:::

::: retenir
τ = RC en secondes : 63 % de E à t = τ (en charge), 37 % de E (en décharge), tangente à l'origine qui coupe l'asymptote en τ, et charge terminée vers 5 τ.
:::

> 🏆 Tu sais désormais lire le temps dans une courbe : un nombre, τ, résume toute la dynamique d'un dipôle RC.
