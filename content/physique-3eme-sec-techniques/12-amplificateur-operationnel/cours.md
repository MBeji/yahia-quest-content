# 🔺 L'amplificateur opérationnel — un composant, plusieurs opérations

> 💡 «Quelques résistances autour d'un même circuit intégré, et une tension se retrouve recopiée, amplifiée, inversée ou additionnée.»

Le signal d'un capteur est souvent trop faible pour être exploité tel quel. Un circuit intégré, l'amplificateur opérationnel (AO), permet de le traiter. Ce chapitre suit huit notions : le composant, sa caractéristique, le modèle idéal, quatre montages (inverseur, non inverseur, suiveur, sommateur) et la saturation d'un montage. Tu auras besoin de la loi d'Ohm, de la loi des nœuds et de la loi des mailles.

## 🔌 Le composant : brochage, symbole et polarisation

Tu as devant toi un petit boîtier noir à huit pattes et une alimentation symétrique.
Où faut-il brancher le signal, où recueillir le résultat ?

::: definition
**Amplificateur opérationnel** — Circuit intégré qui amplifie la différence des tensions appliquées à ses deux entrées. Il possède une entrée non inverseuse E⁺, une entrée inverseuse E⁻ et une sortie S. Les tensions v_E⁺, v_E⁻ et v_S sont mesurées par rapport à la masse.
:::

| Broche | Rôle |
|---|---|
| 2 | entrée inverseuse E⁻ |
| 3 | entrée non inverseuse E⁺ |
| 6 | sortie S |
| 7 et 4 | alimentation +V_cc et −V_cc |
| 1 et 5 | réglage du décalage (« offset ») |
| 8 | non connectée |

::: figure Boîtier vu de dessus : les broches se comptent à partir du repère, en tournant
<svg viewBox="0 0 340 190"><title>Boîtier à huit broches vu de dessus : broches 1 à 4 à gauche, 5 à 8 à droite, repère en haut</title><rect x="120" y="30" width="100" height="140" rx="8" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/><path d="M158 30 A12 12 0 0 0 182 30" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><circle cx="134.0" cy="44.0" r="3" fill="#0f172a"/><rect x="102" y="49" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><rect x="220" y="49" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><text x="132.0" y="60.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">1</text><text x="208.0" y="60.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">8</text><text x="96.0" y="60.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">offset</text><text x="244.0" y="60.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">non connectée</text><rect x="102" y="81" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><rect x="220" y="81" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><text x="132.0" y="92.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">2</text><text x="208.0" y="92.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">7</text><text x="96.0" y="92.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E⁻</text><text x="244.0" y="92.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+V_cc</text><rect x="102" y="113" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><rect x="220" y="113" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><text x="132.0" y="124.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">3</text><text x="208.0" y="124.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">6</text><text x="96.0" y="124.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E⁺</text><text x="244.0" y="124.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S (sortie)</text><rect x="102" y="145" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><rect x="220" y="145" width="18" height="14" fill="#94a3b8" stroke="#0f172a"/><text x="132.0" y="156.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">4</text><text x="208.0" y="156.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">5</text><text x="96.0" y="156.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−V_cc</text><text x="244.0" y="156.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">offset</text></svg>
:::

L'alimentation est généralement symétrique, +15 V et −15 V par rapport à la masse. Les schémas ne la représentent d'ordinaire pas : seules E⁺, E⁻ et S apparaissent. On appelle tension différentielle d'entrée :

$$ ε = v_E⁺ − v_E⁻ $$

::: figure La tension ε va de E⁻ vers E⁺ ; les trois autres tensions partent de la masse
<svg viewBox="0 0 320 188"><title>Amplificateur opérationnel : entrées E moins et E plus, sortie S, alimentations, tensions mesurées depuis la masse</title><rect x="150" y="45" width="56" height="70" fill="#eff6ff" stroke="#0f172a" stroke-width="2"/><text x="160.0" y="67.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><text x="160.0" y="103.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="185.0" y="85.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">▷∞</text><line x1="70.0" y1="62.0" x2="150.0" y2="62.0" stroke="#0f172a" stroke-width="1.8"/><line x1="70.0" y1="98.0" x2="150.0" y2="98.0" stroke="#0f172a" stroke-width="1.8"/><line x1="206.0" y1="80.0" x2="280.0" y2="80.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="70.0" cy="62.0" r="3" fill="#0f172a"/><circle cx="70.0" cy="98.0" r="3" fill="#0f172a"/><circle cx="280.0" cy="80.0" r="3" fill="#0f172a"/><text x="70.0" y="54.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E⁻</text><text x="70.0" y="116.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E⁺</text><text x="286.0" y="84.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><line x1="100.0" y1="62.0" x2="114.0" y2="62.0" stroke="#b91c1c" stroke-width="1.8"/><polygon points="122.0,62.0 114.0,65.6 114.0,58.4" fill="#b91c1c"/><text x="108.0" y="55.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i⁻</text><line x1="100.0" y1="98.0" x2="114.0" y2="98.0" stroke="#b91c1c" stroke-width="1.8"/><polygon points="122.0,98.0 114.0,101.6 114.0,94.4" fill="#b91c1c"/><text x="108.0" y="114.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i⁺</text><line x1="178.0" y1="45.0" x2="178.0" y2="22.0" stroke="#0f172a" stroke-width="1.8"/><text x="184.0" y="26.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+15 V</text><line x1="178.0" y1="115.0" x2="178.0" y2="138.0" stroke="#0f172a" stroke-width="1.8"/><text x="184.0" y="138.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−15 V</text><line x1="30.0" y1="170.0" x2="300.0" y2="170.0" stroke="#0f172a" stroke-width="1.8"/><line x1="169.0" y1="170.0" x2="191.0" y2="170.0" stroke="#0f172a" stroke-width="2.2"/><line x1="173.0" y1="175.0" x2="187.0" y2="175.0" stroke="#0f172a" stroke-width="2.2"/><line x1="177.0" y1="180.0" x2="183.0" y2="180.0" stroke="#0f172a" stroke-width="2.2"/><line x1="132.0" y1="65.0" x2="132.0" y2="87.0" stroke="#7c3aed" stroke-width="1.8"/><polygon points="132.0,95.0 135.6,87.0 128.4,87.0" fill="#7c3aed"/><text x="127.0" y="84.0" text-anchor="end" font-size="14" font-weight="700" fill="#7c3aed" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ε</text><line x1="84.0" y1="168.0" x2="84.0" y2="109.0" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="84.0,101.0 87.6,109.0 80.4,109.0" fill="#1d4ed8"/><text x="80.0" y="140.0" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v_E⁺</text><line x1="40.0" y1="168.0" x2="40.0" y2="74.0" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="40.0,66.0 43.6,74.0 36.4,74.0" fill="#1d4ed8"/><text x="36.0" y="120.0" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v_E⁻</text><line x1="40.0" y1="62.0" x2="70.0" y2="62.0" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/><line x1="280.0" y1="168.0" x2="280.0" y2="94.0" stroke="#0f6e56" stroke-width="1.8"/><polygon points="280.0,86.0 283.6,94.0 276.4,94.0" fill="#0f6e56"/><text x="286.0" y="130.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v_S</text></svg>
:::

::: exemple Calculer la tension différentielle

1. Lire les deux potentiels : v_E⁺ = 2,30 V et v_E⁻ = 2,50 V (valeurs d'illustration).
2. Respecter l'ordre, entrée non inverseuse d'abord : ε = 2,30 − 2,50 = −0,20 V.
3. Interpréter : ε est négative, E⁻ est au potentiel le plus élevé.

:::

::: piege
**Erreur : calculer ε = v_E⁻ − v_E⁺.** On change alors son signe, et donc le sens de la réponse du composant. Retiens : « plus moins moins ».
:::

::: propriete
**Ce qu'il faut savoir** — Les courants d'entrée i⁺ et i⁻ entrent par E⁺ et E⁻. Le courant de sortie i_s peut entrer ou sortir, et il n'est pas égal à i⁺ + i⁻ : le composant est aussi relié à son alimentation.
:::

::: verifie
On lit v_E⁺ = −1,0 V et v_E⁻ = −1,4 V. Combien vaut ε ?

---

ε = v_E⁺ − v_E⁻ = −1,0 − (−1,4) = +0,4 V.
:::

::: retenir
E⁺, E⁻, S ; ε = v_E⁺ − v_E⁻ ; alimentation ±15 V.
:::

## 📈 La caractéristique de transfert

On fait varier ε et on relève la tension de sortie.
La sortie peut-elle grandir indéfiniment ?

::: propriete
**Deux régimes** — Tant que ε reste entre −ε_m et +ε_m, la sortie est proportionnelle à ε : c'est le régime linéaire.

$$ v_S = A_d ε $$

Le coefficient d'amplification différentielle A_d, ou gain, est sans unité et très grand. En dehors de cet intervalle, la sortie reste bloquée à +V_sat ou à −V_sat : c'est le régime saturé.
:::

::: figure Autour de zéro, une droite très raide ; au-delà de 150 µV, des paliers (exemple A_d = 100 000, V_sat = 15 V)
<svg viewBox="0 0 340 195"><title>Tension de sortie en fonction de la tension différentielle pour un coefficient de 100 000 et une saturation à 15 volts</title><line x1="20.0" y1="100.0" x2="322.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><polygon points="330.0,100.0 322.0,103.6 322.0,96.4" fill="#0f172a"/><line x1="170.0" y1="185.0" x2="170.0" y2="20.0" stroke="#0f172a" stroke-width="1.8"/><polygon points="170.0,12.0 173.6,20.0 166.4,20.0" fill="#0f172a"/><text x="330.0" y="116.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">ε (µV)</text><text x="178.0" y="18.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v_S (V)</text><polyline points="30.0,167.5 110.0,167.5 230.0,32.5 310.0,32.5" fill="none" stroke="#1d4ed8" stroke-width="3"/><line x1="230.0" y1="100.0" x2="230.0" y2="32.5" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="110.0" y1="100.0" x2="110.0" y2="167.5" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="230.0" y="115.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+150</text><text x="110.0" y="94.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−150</text><text x="164.0" y="36.5" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+15</text><text x="176.0" y="171.5" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−15</text><line x1="167.0" y1="32.5" x2="173.0" y2="32.5" stroke="#0f172a" stroke-width="1.8"/><line x1="167.0" y1="167.5" x2="173.0" y2="167.5" stroke="#0f172a" stroke-width="1.8"/><text x="285.0" y="24.5" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">saturation haute</text><text x="60.0" y="185.5" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">saturation basse</text><text x="164.0" y="78.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">linéaire</text></svg>
:::

La pente de la partie droite vaut A_d. La tension de saturation V_sat ne peut pas dépasser la tension d'alimentation ; on la prend souvent égale à 15 V, alors qu'elle est en pratique un peu plus faible.

::: exemple Trouver la limite du régime linéaire

On prend A_d = 100 000 et V_sat = 15 V (valeurs d'illustration).

1. La limite est atteinte quand v_S vaut V_sat : ε_m = V_sat / A_d.
2. Calculer : ε_m = 15 / 100 000 = 1,5·10⁻⁴ V = 150 µV.
3. Pour ε = 50 µV, inférieure à ε_m : v_S = 100 000 × 50·10⁻⁶ = 5,0 V.
4. Pour ε = 2 mV, supérieure à ε_m : le produit donnerait 200 V, impossible. La sortie vaut 15 V.

:::

::: piege
**Erreur : appliquer v_S = A_d ε sans vérifier la saturation.** La sortie ne dépasse jamais V_sat en valeur absolue. Calcule, puis compare.
:::

::: propriete
**Impédance d'entrée** — La résistance vue entre les entrées est très élevée, de l'ordre de 10⁶ Ω : les courants d'entrée sont presque nuls. On admet aussi que la résistance de sortie est faible.
:::

::: verifie
Avec le même composant, que vaut v_S pour ε = −80 µV, puis pour ε = −1 mV ?

---

Pour −80 µV, on reste en régime linéaire : v_S = 100 000 × (−80·10⁻⁶) = −8,0 V. Pour −1 mV, ε est sous −ε_m : la sortie sature à −15 V.
:::

::: retenir
Linéaire : v_S = A_d ε, avec |v_S| < V_sat ; sinon v_S = ±V_sat.
:::

## ⚖️ Le modèle idéal et le comparateur

A_d est immense et les courants d'entrée presque nuls.
Peut-on simplifier les calculs ?

::: definition
**AO idéal** — Impédance d'entrée infinie (i⁺ = i⁻ = 0), impédance de sortie nulle, coefficient A_d infini.
:::

A_d étant infini, une sortie non saturée impose ε = 0. Et si ε n'est pas nulle, la sortie est saturée : +V_sat si ε > 0, −V_sat si ε < 0.

Sans liaison entre la sortie et une entrée (boucle ouverte), le composant compare donc deux tensions : c'est un **comparateur**. Pour que la sortie dépende de façon proportionnelle de l'entrée, il faut une **contre-réaction** : la sortie est reliée à l'entrée inverseuse E⁻, par un fil ou par un résistor. On dit que l'AO est bouclé.

::: figure Comparateur : U₁ sur E⁻, U₂ sur E⁺, et aucune liaison entre la sortie et une entrée
<svg viewBox="0 0 320 188"><title>Comparateur : U1 sur l entrée moins, U2 sur l entrée plus, sortie S reliée à aucune entrée</title><rect x="150" y="45" width="56" height="70" fill="#eff6ff" stroke="#0f172a" stroke-width="2"/><line x1="40" y1="62" x2="150" y2="62" stroke="#0f172a" stroke-width="1.8"/><line x1="90" y1="98" x2="150" y2="98" stroke="#0f172a" stroke-width="1.8"/><line x1="206" y1="80" x2="280" y2="80" stroke="#0f172a" stroke-width="1.8"/><line x1="24" y1="170" x2="300" y2="170" stroke="#0f172a" stroke-width="1.8"/><line x1="169" y1="170" x2="191" y2="170" stroke="#0f172a" stroke-width="2.2"/><line x1="173" y1="175" x2="187" y2="175" stroke="#0f172a" stroke-width="2.2"/><line x1="177" y1="180" x2="183" y2="180" stroke="#0f172a" stroke-width="2.2"/><circle cx="40" cy="62" r="3" fill="#0f172a"/><circle cx="90" cy="98" r="3" fill="#0f172a"/><circle cx="280" cy="80" r="3" fill="#0f172a"/><text x="160" y="67" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><text x="160" y="103" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="185" y="85" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">▷∞</text><text x="120" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E⁻</text><text x="120" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">E⁺</text><text x="286" y="84" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><line x1="40" y1="168" x2="40" y2="76" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="40,68 43.6,76 36.4,76" fill="#1d4ed8"/><line x1="90" y1="168" x2="90" y2="112" stroke="#1d4ed8" stroke-width="1.8"/><polygon points="90,104 93.6,112 86.4,112" fill="#1d4ed8"/><line x1="280" y1="168" x2="280" y2="94" stroke="#0f6e56" stroke-width="1.8"/><polygon points="280,86 283.6,94 276.4,94" fill="#0f6e56"/><text x="46" y="130" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U₁</text><text x="96" y="140" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">U₂</text><text x="286" y="130" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">v_S</text></svg>
:::

::: exemple Un détecteur de seuil

Une tension U₁ = 2,0 V est appliquée sur E⁻ et la tension U₂ d'un capteur sur E⁺, sans contre-réaction. On prend V_sat = 15 V.

1. Calculer ε = U₂ − U₁, car U₂ est sur E⁺.
2. Si le capteur donne U₂ = 2,3 V : ε = +0,3 V, donc la sortie vaut +15 V.
3. Si le capteur donne U₂ = 1,6 V : ε = −0,4 V, donc la sortie vaut −15 V.

La sortie ne prend que deux états : elle indique si le capteur dépasse le seuil.

:::

::: piege
**Erreur : écrire ε = 0 dans un comparateur.** Sans contre-réaction, rien ne ramène ε à zéro : la sortie est saturée.
:::

::: methode
**Avant tout calcul** — Cherche la liaison entre S et E⁻. Présente, et sortie non saturée : ε = 0 et i⁺ = i⁻ = 0. Absente : comparateur, sortie ±V_sat.
:::

::: verifie
Un comparateur a son entrée E⁺ à la masse et reçoit +0,8 V sur E⁻. Quelle est sa sortie (V_sat = 15 V) ?

---

ε = 0 − 0,8 = −0,8 V, négative : la sortie vaut −15 V.
:::

::: retenir
Contre-réaction et non saturé : ε = 0. Boucle ouverte : comparateur.
:::

## 🔄 Le montage amplificateur inverseur

Un signal de 0,40 V doit devenir cinq fois plus grand, et changer de signe.
Comment disposer deux résistors autour de l'AO ?

::: definition
**Montage inverseur** — Le signal u_e arrive sur E⁻ à travers R₁ ; R₂ relie la sortie à E⁻ ; E⁺ est à la masse. u_e et u_s sont mesurées par rapport à la masse, comme v_S.
:::

::: figure Les courants i₁ et i₂ se suivent au point A : rien n’entre dans l’entrée E⁻
<svg viewBox="0 0 340 200"><title>Montage amplificateur inverseur : R1 entre la source et l entrée moins A, R2 entre A et la sortie, entrée plus à la masse</title><rect x="170" y="65" width="56" height="70" fill="#eff6ff" stroke="#0f172a" stroke-width="2"/><text x="180.0" y="87.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><text x="180.0" y="123.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="205.0" y="105.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">▷∞</text><circle cx="45.0" cy="150.0" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="45.0" y="155.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">~</text><text x="30.0" y="154.0" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u_e</text><line x1="45.0" y1="139.0" x2="45.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="82.0" x2="77.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><rect x="77.0" y="75.0" width="36" height="14" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="95.0" y="71.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₁</text><line x1="113.0" y1="82.0" x2="170.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="140.0" cy="82.0" r="3" fill="#0f172a"/><text x="140.0" y="100.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><line x1="45.0" y1="161.0" x2="45.0" y2="185.0" stroke="#0f172a" stroke-width="1.8"/><line x1="34.0" y1="185.0" x2="56.0" y2="185.0" stroke="#0f172a" stroke-width="2.2"/><line x1="38.0" y1="190.0" x2="52.0" y2="190.0" stroke="#0f172a" stroke-width="2.2"/><line x1="42.0" y1="195.0" x2="48.0" y2="195.0" stroke="#0f172a" stroke-width="2.2"/><line x1="140.0" y1="82.0" x2="140.0" y2="35.0" stroke="#0f172a" stroke-width="1.8"/><line x1="140.0" y1="35.0" x2="180.0" y2="35.0" stroke="#0f172a" stroke-width="1.8"/><rect x="180.0" y="28.0" width="36" height="14" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="198.0" y="24.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₂</text><line x1="216.0" y1="35.0" x2="260.0" y2="35.0" stroke="#0f172a" stroke-width="1.8"/><line x1="260.0" y1="35.0" x2="260.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><line x1="226.0" y1="100.0" x2="295.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="260.0" cy="100.0" r="3" fill="#0f172a"/><circle cx="295.0" cy="100.0" r="3" fill="#0f172a"/><text x="301.0" y="104.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><line x1="170.0" y1="118.0" x2="145.0" y2="118.0" stroke="#0f172a" stroke-width="1.8"/><line x1="145.0" y1="118.0" x2="145.0" y2="150.0" stroke="#0f172a" stroke-width="1.8"/><line x1="134.0" y1="150.0" x2="156.0" y2="150.0" stroke="#0f172a" stroke-width="2.2"/><line x1="138.0" y1="155.0" x2="152.0" y2="155.0" stroke="#0f172a" stroke-width="2.2"/><line x1="142.0" y1="160.0" x2="148.0" y2="160.0" stroke="#0f172a" stroke-width="2.2"/><line x1="52.0" y1="74.0" x2="64.0" y2="74.0" stroke="#b91c1c" stroke-width="1.8"/><polygon points="72.0,74.0 64.0,77.6 64.0,70.4" fill="#b91c1c"/><text x="58.0" y="66.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i₁</text><line x1="147.0" y1="27.0" x2="164.0" y2="27.0" stroke="#b91c1c" stroke-width="1.8"/><polygon points="172.0,27.0 164.0,30.6 164.0,23.4" fill="#b91c1c"/><text x="157.0" y="20.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i₂</text><line x1="295.0" y1="185.0" x2="295.0" y2="114.0" stroke="#0f6e56" stroke-width="1.8"/><polygon points="295.0,106.0 298.6,114.0 291.4,114.0" fill="#0f6e56"/><text x="301.0" y="150.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u_s</text><line x1="284.0" y1="187.0" x2="306.0" y2="187.0" stroke="#0f172a" stroke-width="2.2"/><line x1="288.0" y1="192.0" x2="302.0" y2="192.0" stroke="#0f172a" stroke-width="2.2"/><line x1="292.0" y1="197.0" x2="298.0" y2="197.0" stroke="#0f172a" stroke-width="2.2"/></svg>
:::

::: exemple Établir u_s, puis calculer

On prend R₁ = 2,0 kΩ, R₂ = 10 kΩ et u_e = 0,40 V.

1. L'AO est idéal et bouclé : ε = 0, donc v_A = v_E⁺ = 0. Le point A est au potentiel de la masse sans y être relié : c'est une **masse virtuelle**.
2. Loi d'Ohm sur R₁ : i₁ = (u_e − v_A) / R₁ = 0,40 / 2 000 = 2,0·10⁻⁴ A.
3. Loi des nœuds en A avec i⁻ = 0 : i₂ = i₁.
4. Loi d'Ohm sur R₂ : v_A − u_s = R₂ i₂, d'où u_s = −R₂ i₁ = −10 000 × 2,0·10⁻⁴ = −2,0 V.

:::

En gardant les lettres, on obtient :

$$ u_s = −(R₂ / R₁) u_e $$

L'amplification du montage, G = u_s / u_e = −R₂ / R₁, est négative : en régime sinusoïdal, u_s est en opposition de phase avec u_e. Le générateur débite i₁ = u_e / R₁ : la résistance d'entrée du montage vaut R₁.

On peut retrouver ce résultat en écrivant le potentiel de A comme celui de deux générateurs en parallèle (théorème de Millman) : (u_e/R₁ + u_s/R₂) / (1/R₁ + 1/R₂) = 0.

::: piege
**Erreur : oublier le signe, ou écrire R₁/R₂.** Le résistor de contre-réaction R₂ est au numérateur. Contrôle le signe : une entrée positive donne une sortie négative.
:::

::: verifie
Avec R₁ = 3,0 kΩ et R₂ = 12 kΩ, que vaut u_s pour u_e = −0,50 V ?

---

G = −12 / 3,0 = −4, donc u_s = −4 × (−0,50) = +2,0 V.
:::

::: retenir
Inverseur : u_s = −(R₂/R₁) u_e ; E⁻ est une masse virtuelle.
:::

## ➕ Le montage amplificateur non inverseur

Tu veux amplifier la tension d'un microphone sans changer son signe.
Sur quelle entrée l'appliquer ?

::: definition
**Montage non inverseur** — u_e est appliquée directement sur E⁺ ; R₁ relie E⁻ à la masse et R₂ relie la sortie à E⁻.
:::

::: figure R₂ et R₁ ramènent sur E⁻ une fraction de la tension de sortie
<svg viewBox="0 0 340 205"><title>Montage amplificateur non inverseur : source sur l entrée plus, pont R1 R2 entre la sortie et la masse relié à l entrée moins</title><rect x="150" y="35" width="56" height="70" fill="#eff6ff" stroke="#0f172a" stroke-width="2"/><text x="160.0" y="57.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="160.0" y="93.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><text x="185.0" y="75.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">▷∞</text><circle cx="45.0" cy="100.0" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="45.0" y="105.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">~</text><text x="30.0" y="104.0" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u_e</text><line x1="45.0" y1="89.0" x2="45.0" y2="52.0" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="52.0" x2="150.0" y2="52.0" stroke="#0f172a" stroke-width="1.8"/><line x1="45.0" y1="111.0" x2="45.0" y2="185.0" stroke="#0f172a" stroke-width="1.8"/><line x1="34.0" y1="185.0" x2="56.0" y2="185.0" stroke="#0f172a" stroke-width="2.2"/><line x1="38.0" y1="190.0" x2="52.0" y2="190.0" stroke="#0f172a" stroke-width="2.2"/><line x1="42.0" y1="195.0" x2="48.0" y2="195.0" stroke="#0f172a" stroke-width="2.2"/><line x1="150.0" y1="88.0" x2="120.0" y2="88.0" stroke="#0f172a" stroke-width="1.8"/><line x1="120.0" y1="88.0" x2="120.0" y2="135.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="120.0" cy="135.0" r="3" fill="#0f172a"/><text x="110.0" y="139.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><line x1="120.0" y1="135.0" x2="162.0" y2="135.0" stroke="#0f172a" stroke-width="1.8"/><rect x="162.0" y="128.0" width="36" height="14" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="180.0" y="124.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₂</text><line x1="198.0" y1="135.0" x2="245.0" y2="135.0" stroke="#0f172a" stroke-width="1.8"/><line x1="245.0" y1="135.0" x2="245.0" y2="70.0" stroke="#0f172a" stroke-width="1.8"/><line x1="206.0" y1="70.0" x2="290.0" y2="70.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="245.0" cy="70.0" r="3" fill="#0f172a"/><circle cx="290.0" cy="70.0" r="3" fill="#0f172a"/><text x="296.0" y="74.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><line x1="120.0" y1="135.0" x2="120.0" y2="147.0" stroke="#0f172a" stroke-width="1.8"/><rect x="113.0" y="147.0" width="14" height="36" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="132.0" y="169.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₁</text><line x1="120.0" y1="183.0" x2="120.0" y2="188.0" stroke="#0f172a" stroke-width="1.8"/><line x1="109.0" y1="188.0" x2="131.0" y2="188.0" stroke="#0f172a" stroke-width="2.2"/><line x1="113.0" y1="193.0" x2="127.0" y2="193.0" stroke="#0f172a" stroke-width="2.2"/><line x1="117.0" y1="198.0" x2="123.0" y2="198.0" stroke="#0f172a" stroke-width="2.2"/><line x1="290.0" y1="180.0" x2="290.0" y2="84.0" stroke="#0f6e56" stroke-width="1.8"/><polygon points="290.0,76.0 293.6,84.0 286.4,84.0" fill="#0f6e56"/><text x="296.0" y="130.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u_s</text><line x1="279.0" y1="182.0" x2="301.0" y2="182.0" stroke="#0f172a" stroke-width="2.2"/><line x1="283.0" y1="187.0" x2="297.0" y2="187.0" stroke="#0f172a" stroke-width="2.2"/><line x1="287.0" y1="192.0" x2="293.0" y2="192.0" stroke="#0f172a" stroke-width="2.2"/></svg>
:::

::: exemple Établir u_s, puis calculer

On prend R₁ = 1,0 kΩ, R₂ = 5,0 kΩ et u_e d'amplitude 2,0 V.

1. ε = 0 : le point A est au potentiel de E⁺, donc v_A = u_e. Ce n'est pas une masse virtuelle.
2. i⁻ = 0 : R₁ et R₂ sont traversés par le même courant i.
3. Aux bornes de R₁ : u_e = R₁ i. Entre S et la masse : u_s = (R₁ + R₂) i.
4. Le rapport donne u_s / u_e = (R₁ + R₂) / R₁ = 6. L'amplitude de sortie vaut 12 V, en phase avec l'entrée.

:::

$$ u_s = (1 + R₂ / R₁) u_e $$

L'amplification est positive et au moins égale à 1. Comme i⁺ = 0, le générateur ne débite aucun courant.

::: piege
**Erreur : prendre G = R₂/R₁.** C'est la valeur absolue de l'amplification de l'inverseur. Ici il faut ajouter 1.
:::

::: verifie
Que vaut l'amplification avec R₁ = R₂ ? La sortie a-t-elle le signe de l'entrée ?

---

G = 1 + 1 = 2, positive : la sortie a le même signe que l'entrée.
:::

::: retenir
Non inverseur : u_s = (1 + R₂/R₁) u_e, en phase avec u_e.
:::

## 🪞 Le montage suiveur

Un diviseur de tension fournit 3,0 V à vide. Branche un appareil sur lui : la tension chute.
Comment alimenter la charge sans perturber le diviseur ?

::: definition
**Montage suiveur** — u_e est appliquée sur E⁺ et la sortie est reliée directement à E⁻. Alors v_E⁻ = u_s et ε = 0 donnent :

$$ u_s = u_e $$
:::

::: figure Le suiveur est placé entre le point M du diviseur et la charge R_ch
<svg viewBox="0 0 340 190"><title>Diviseur de tension suivi d un montage suiveur qui alimente la charge</title><line x1="30.0" y1="40.0" x2="75.0" y2="40.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="30.0" cy="40.0" r="3" fill="#0f172a"/><text x="30.0" y="30.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+U_e</text><line x1="75.0" y1="40.0" x2="75.0" y2="52.0" stroke="#0f172a" stroke-width="1.8"/><rect x="68.0" y="52.0" width="14" height="36" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="63.0" y="74.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₂</text><line x1="75.0" y1="88.0" x2="75.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="75.0" cy="100.0" r="3" fill="#0f172a"/><line x1="75.0" y1="100.0" x2="75.0" y2="112.0" stroke="#0f172a" stroke-width="1.8"/><rect x="68.0" y="112.0" width="14" height="36" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="63.0" y="134.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₁</text><line x1="75.0" y1="148.0" x2="75.0" y2="170.0" stroke="#0f172a" stroke-width="1.8"/><line x1="64.0" y1="170.0" x2="86.0" y2="170.0" stroke="#0f172a" stroke-width="2.2"/><line x1="68.0" y1="175.0" x2="82.0" y2="175.0" stroke="#0f172a" stroke-width="2.2"/><line x1="72.0" y1="180.0" x2="78.0" y2="180.0" stroke="#0f172a" stroke-width="2.2"/><rect x="130" y="47" width="56" height="70" fill="#eff6ff" stroke="#0f172a" stroke-width="2"/><text x="140.0" y="69.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><text x="140.0" y="105.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="165.0" y="87.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">▷∞</text><line x1="75.0" y1="100.0" x2="130.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><line x1="130.0" y1="64.0" x2="115.0" y2="64.0" stroke="#0f172a" stroke-width="1.8"/><line x1="115.0" y1="64.0" x2="115.0" y2="25.0" stroke="#0f172a" stroke-width="1.8"/><line x1="115.0" y1="25.0" x2="205.0" y2="25.0" stroke="#0f172a" stroke-width="1.8"/><line x1="205.0" y1="25.0" x2="205.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><line x1="186.0" y1="82.0" x2="255.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="205.0" cy="82.0" r="3" fill="#0f172a"/><line x1="255.0" y1="82.0" x2="255.0" y2="104.0" stroke="#0f172a" stroke-width="1.8"/><rect x="248.0" y="104.0" width="14" height="36" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="267.0" y="126.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R_ch</text><line x1="255.0" y1="140.0" x2="255.0" y2="170.0" stroke="#0f172a" stroke-width="1.8"/><line x1="244.0" y1="170.0" x2="266.0" y2="170.0" stroke="#0f172a" stroke-width="2.2"/><line x1="248.0" y1="175.0" x2="262.0" y2="175.0" stroke="#0f172a" stroke-width="2.2"/><line x1="252.0" y1="180.0" x2="258.0" y2="180.0" stroke="#0f172a" stroke-width="2.2"/><text x="94.0" y="95.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">M</text><text x="215.0" y="75.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text></svg>
:::

Son amplification vaut 1. Il ne prélève aucun courant à la source (i⁺ = 0) et se comporte, en sortie, comme un générateur de tension idéal : sa résistance de sortie est nulle.

Sans charge, le diviseur vérifie U = R₁ U_e / (R₁ + R₂), car le même courant traverse R₁ et R₂.

::: exemple Un diviseur chargé, sans puis avec suiveur

On prend U_e = 6,0 V, R₁ = R₂ = 1,0 kΩ et R_ch = 500 Ω.

1. Sans suiveur, R₁ et R_ch sont en parallèle : R = 1 000 × 500 / 1 500 = 333 Ω.
2. Le diviseur donne U = 6,0 × 333 / (333 + 1 000) = 1,5 V au lieu de 3,0 V.
3. Avec le suiveur, le diviseur n'est plus chargé : U_M = 3,0 V.
4. La sortie recopie U_M : la charge reçoit 3,0 V, quelle que soit sa résistance, tant que l'AO peut fournir le courant.

:::

::: piege
**Erreur : croire le suiveur inutile parce que u_s = u_e.** Il n'amplifie pas la tension, mais il sépare la charge de la source.
:::

::: propriete
**Montages en cascade** — La sortie d'un montage à AO idéal est une source de tension idéale. On peut donc la relier à l'entrée d'un second montage : les amplifications se multiplient.
:::

::: verifie
Un suiveur reçoit 4,0 V et alimente un résistor de 2,0 kΩ. Quels sont le courant dans le résistor et le courant prélevé à la source ?

---

La sortie vaut 4,0 V, donc I = 4,0 / 2 000 = 2,0 mA, fourni par l'AO. La source ne débite rien, car i⁺ = 0.
:::

::: retenir
Suiveur : u_s = u_e, courant d'entrée nul, charge sans effet sur la source.
:::

## 🎛️ Le montage sommateur inverseur

Deux signaux doivent être mélangés en une seule sortie.
Comment obtenir leur somme avec un seul AO ?

::: definition
**Sommateur inverseur** — Chaque tension u_k arrive sur E⁻ à travers son résistor R_k ; R₃ relie la sortie à E⁻ ; E⁺ est à la masse.
:::

::: figure Au point A, les courants des deux entrées s’ajoutent et traversent R₃
<svg viewBox="0 0 340 180"><title>Montage sommateur inverseur à deux entrées : R1 et R2 aboutissent au point A, R3 relie A à la sortie, entrée plus à la masse</title><rect x="185" y="65" width="56" height="70" fill="#eff6ff" stroke="#0f172a" stroke-width="2"/><text x="195.0" y="87.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−</text><text x="195.0" y="123.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+</text><text x="220.0" y="105.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">▷∞</text><circle cx="155.0" cy="48.0" r="3" fill="#0f172a"/><circle cx="45.0" cy="48.0" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="45.0" y="53.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">~</text><text x="30.0" y="52.0" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u₁</text><line x1="56.0" y1="48.0" x2="77.0" y2="48.0" stroke="#0f172a" stroke-width="1.8"/><rect x="77.0" y="41.0" width="36" height="14" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="95.0" y="37.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₁</text><line x1="113.0" y1="48.0" x2="155.0" y2="48.0" stroke="#0f172a" stroke-width="1.8"/><line x1="155.0" y1="48.0" x2="155.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="45.0" cy="105.0" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/><text x="45.0" y="110.0" text-anchor="middle" font-size="15" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">~</text><text x="30.0" y="109.0" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u₂</text><line x1="56.0" y1="105.0" x2="77.0" y2="105.0" stroke="#0f172a" stroke-width="1.8"/><rect x="77.0" y="98.0" width="36" height="14" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="95.0" y="94.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₂</text><line x1="113.0" y1="105.0" x2="135.0" y2="105.0" stroke="#0f172a" stroke-width="1.8"/><line x1="135.0" y1="105.0" x2="135.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><line x1="135.0" y1="82.0" x2="185.0" y2="82.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="155.0" cy="82.0" r="3" fill="#0f172a"/><text x="163.0" y="97.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">A</text><line x1="45.0" y1="59.0" x2="45.0" y2="72.0" stroke="#0f172a" stroke-width="1.8"/><line x1="34.0" y1="72.0" x2="56.0" y2="72.0" stroke="#0f172a" stroke-width="2.2"/><line x1="38.0" y1="77.0" x2="52.0" y2="77.0" stroke="#0f172a" stroke-width="2.2"/><line x1="42.0" y1="82.0" x2="48.0" y2="82.0" stroke="#0f172a" stroke-width="2.2"/><line x1="45.0" y1="116.0" x2="45.0" y2="135.0" stroke="#0f172a" stroke-width="1.8"/><line x1="34.0" y1="135.0" x2="56.0" y2="135.0" stroke="#0f172a" stroke-width="2.2"/><line x1="38.0" y1="140.0" x2="52.0" y2="140.0" stroke="#0f172a" stroke-width="2.2"/><line x1="42.0" y1="145.0" x2="48.0" y2="145.0" stroke="#0f172a" stroke-width="2.2"/><line x1="155.0" y1="48.0" x2="155.0" y2="28.0" stroke="#0f172a" stroke-width="1.8"/><line x1="155.0" y1="28.0" x2="197.0" y2="28.0" stroke="#0f172a" stroke-width="1.8"/><rect x="197.0" y="21.0" width="36" height="14" fill="#fef3c7" stroke="#0f172a" stroke-width="1.8"/><text x="215.0" y="17.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">R₃</text><line x1="233.0" y1="28.0" x2="272.0" y2="28.0" stroke="#0f172a" stroke-width="1.8"/><line x1="272.0" y1="28.0" x2="272.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><line x1="241.0" y1="100.0" x2="305.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><circle cx="272.0" cy="100.0" r="3" fill="#0f172a"/><circle cx="305.0" cy="100.0" r="3" fill="#0f172a"/><text x="311.0" y="104.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">S</text><line x1="185.0" y1="118.0" x2="168.0" y2="118.0" stroke="#0f172a" stroke-width="1.8"/><line x1="168.0" y1="118.0" x2="168.0" y2="150.0" stroke="#0f172a" stroke-width="1.8"/><line x1="157.0" y1="150.0" x2="179.0" y2="150.0" stroke="#0f172a" stroke-width="2.2"/><line x1="161.0" y1="155.0" x2="175.0" y2="155.0" stroke="#0f172a" stroke-width="2.2"/><line x1="165.0" y1="160.0" x2="171.0" y2="160.0" stroke="#0f172a" stroke-width="2.2"/><line x1="116.0" y1="40.0" x2="132.0" y2="40.0" stroke="#b91c1c" stroke-width="1.8"/><polygon points="140.0,40.0 132.0,43.6 132.0,36.4" fill="#b91c1c"/><text x="128.0" y="33.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i₁</text><line x1="114.0" y1="115.0" x2="126.0" y2="115.0" stroke="#b91c1c" stroke-width="1.8"/><polygon points="134.0,115.0 126.0,118.6 126.0,111.4" fill="#b91c1c"/><text x="124.0" y="128.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i₂</text><line x1="236.0" y1="20.0" x2="254.0" y2="20.0" stroke="#b91c1c" stroke-width="1.8"/><polygon points="262.0,20.0 254.0,23.6 254.0,16.4" fill="#b91c1c"/><text x="248.0" y="13.0" text-anchor="middle" font-size="12" font-weight="700" fill="#b91c1c" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">i₃</text><line x1="305.0" y1="165.0" x2="305.0" y2="114.0" stroke="#0f6e56" stroke-width="1.8"/><polygon points="305.0,106.0 308.6,114.0 301.4,114.0" fill="#0f6e56"/><text x="311.0" y="140.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u_s</text><line x1="294.0" y1="167.0" x2="316.0" y2="167.0" stroke="#0f172a" stroke-width="2.2"/><line x1="298.0" y1="172.0" x2="312.0" y2="172.0" stroke="#0f172a" stroke-width="2.2"/><line x1="302.0" y1="177.0" x2="308.0" y2="177.0" stroke="#0f172a" stroke-width="2.2"/></svg>
:::

A est une masse virtuelle : i₁ = u₁/R₁ et i₂ = u₂/R₂. La loi des nœuds donne i₃ = i₁ + i₂, et u_s = −R₃ i₃. D'où :

$$ u_s = −R₃ (u₁/R₁ + u₂/R₂) $$

::: exemple Additionner deux tensions continues

On prend R₃ = 12 kΩ, R₁ = 4,0 kΩ, R₂ = 6,0 kΩ, u₁ = 0,50 V et u₂ = 1,5 V.

1. Coefficient de chaque entrée : R₃/R₁ = 3 et R₃/R₂ = 2.
2. Somme pondérée : 3 × 0,50 + 2 × 1,5 = 4,5 V.
3. Appliquer l'inversion : u_s = −4,5 V.

:::

Si R₁ = R₂ = R₃, alors u_s = −(u₁ + u₂). Avec n entrées, on ajoute un terme u_k/R_k par entrée. Pour des signaux variables, la relation s'applique à chaque instant : u_s(t) se construit point par point. Elle ne contient pas la fréquence : pour un AO idéal, changer la fréquence des entrées ne modifie pas les coefficients.

::: piege
**Erreur : additionner les amplitudes de deux sinusoïdes déphasées.** Les valeurs instantanées s'ajoutent ; les amplitudes, multipliées chacune par son coefficient, ne s'ajoutent que si les deux signaux sont en phase.
:::

::: verifie
Avec R₁ = R₂ = R₃, que vaut u_s à l'instant où u₁ = 1,5 V et u₂ = −0,5 V ?

---

u_s = −(1,5 + (−0,5)) = −1,0 V.
:::

::: retenir
Sommateur inverseur : u_s = −R₃ (u₁/R₁ + u₂/R₂).
:::

## 📉 Saturation d'un montage et caractéristique u_s = f(u_e)

Un inverseur d'amplification −5 reçoit une tension de 4 V.
Obtient-on −20 V ?

::: propriete
**Caractéristique d'un montage bouclé** — Tant que |u_s| < V_sat, u_s = G u_e : la courbe u_s = f(u_e) est une droite de pente G. Au-delà, u_s reste à +V_sat ou à −V_sat. Le régime linéaire correspond à :

$$ |u_e| ≤ V_sat / |G| $$
:::

::: figure Inverseur de coefficient −5 : droite descendante, puis paliers dès que u_e dépasse 3 V en valeur absolue
<svg viewBox="0 0 320 195"><title>Caractéristique u_s en fonction de u_e du montage inverseur de coefficient moins 5 saturant à 15 volts</title><line x1="20.0" y1="100.0" x2="297.0" y2="100.0" stroke="#0f172a" stroke-width="1.8"/><polygon points="305.0,100.0 297.0,103.6 297.0,96.4" fill="#0f172a"/><line x1="160.0" y1="190.0" x2="160.0" y2="18.0" stroke="#0f172a" stroke-width="1.8"/><polygon points="160.0,10.0 163.6,18.0 156.4,18.0" fill="#0f172a"/><text x="305.0" y="118.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u_e (V)</text><text x="168.0" y="16.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">u_s (V)</text><polyline points="25.6,25.0 76.0,25.0 244.0,175.0 294.4,175.0" fill="none" stroke="#1d4ed8" stroke-width="3"/><line x1="76.0" y1="100.0" x2="76.0" y2="25.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="76.0" y="115.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−3</text><line x1="244.0" y1="100.0" x2="244.0" y2="175.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/><text x="244.0" y="94.0" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+3</text><text x="168.0" y="29.0" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">+15</text><text x="154.0" y="179.0" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3" stroke-linejoin="round">−15</text><line x1="157.0" y1="25.0" x2="163.0" y2="25.0" stroke="#0f172a" stroke-width="1.8"/><line x1="157.0" y1="175.0" x2="163.0" y2="175.0" stroke="#0f172a" stroke-width="1.8"/></svg>
:::

Si u_e est sinusoïdale et trop grande, la sortie est écrêtée : ses sommets sont coupés à ±V_sat.

::: exemple Que se passe-t-il à u_e = 4,0 V ?

On prend R₁ = 2,0 kΩ, R₂ = 10 kΩ (G = −5) et V_sat = 15 V.

1. Limite linéaire : 15 / 5 = 3,0 V. L'entrée de 4,0 V la dépasse.
2. La sortie vaut −15 V, et non −20 V.
3. ε n'est plus nulle : le point A n'est plus une masse virtuelle. Comme i⁻ = 0, R₁ et R₂ portent le même courant : i = (u_e − u_s)/(R₁ + R₂) = 19 / 12 000 = 1,58 mA.
4. Le potentiel de A vaut v_A = u_e − R₁ i = 4,0 − 2 000 × 19 / 12 000 = 0,83 V.

:::

::: piege
**Erreur : garder ε = 0 en régime saturé.** Seuls i⁺ = i⁻ = 0 restent vrais.
:::

::: methode
**Tracer u_s = f(u_e)** — 1. Écrire G. 2. Calculer la limite V_sat/|G|. 3. Tracer la droite entre ces deux abscisses. 4. Ajouter les deux paliers.
:::

::: verifie
Un montage non inverseur d'amplification 3 sature à 12 V. Jusqu'à quelle tension d'entrée reste-t-il linéaire ?

---

|u_e| ≤ 12 / 3 = 4,0 V.
:::

::: retenir
Linéaire si |u_e| ≤ V_sat/|G| ; sinon écrêtage à ±V_sat.
:::

## 🏁 Au laboratoire

> 🗡️ Câble avec l'alimentation à l'arrêt et relie toutes les masses. Mets ensuite en marche l'alimentation, puis le générateur. À la fin, arrête le générateur, puis l'alimentation.

> 🏆 Tu sais maintenant lire un montage à AO : repérer la contre-réaction, appliquer ε = 0 et i = 0, puis vérifier la saturation.
