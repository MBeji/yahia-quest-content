# 🔺 L’amplificateur opérationnel

> 💡 «Un boîtier à huit pattes, une vingtaine de transistors à l’intérieur : selon la façon dont on le branche, il amplifie, additionne ou compare des tensions.»

Comment le même composant peut-il rendre des services aussi différents ? Huit notions : le composant et ses tensions, sa caractéristique, le modèle idéal, le bouclage, les montages inverseur, non inverseur et sommateur, puis le comparateur. Prérequis : loi d’Ohm, loi des nœuds, loi des mailles, diviseur de tension, tension sinusoïdale.

## 🧩 Le composant, ses broches et ses tensions

La carte son d’un ordinateur doit agrandir le faible signal d’un microphone.
Elle utilise un petit circuit intégré : que faut-il lui brancher pour qu’il travaille ?

::: definition
**Amplificateur opérationnel (A.O.)** — Circuit intégré qui a une **entrée inverseuse E⁻** (signe −), une **entrée non inverseuse E⁺** (signe +) et une **sortie S**. Il doit être **polarisé** par deux tensions continues symétriques par rapport à la masse, par exemple +Vp = +15 V et −Vp = −15 V.
:::

::: figure Toutes les tensions se mesurent à partir de la masse ; ε va de E⁻ vers E⁺
<svg viewBox="0 0 340 204"><title>Symbole d’un amplificateur opérationnel avec ses deux entrées, sa sortie, son alimentation et les tensions par rapport à la masse</title><line x1="50" y1="82" x2="170" y2="82" stroke="#0f172a" stroke-width="1.8"/><circle cx="50" cy="82" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="100" y1="118" x2="170" y2="118" stroke="#0f172a" stroke-width="1.8"/><circle cx="100" cy="118" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="235" y1="100" x2="300" y2="100" stroke="#0f172a" stroke-width="1.8"/><circle cx="300" cy="100" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><polygon points="170,66 170,134 235,100" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="181" y="87" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="181" y="123" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="195" y1="42" x2="195" y2="80.3" stroke="#0f172a" stroke-width="1.8"/><circle cx="195" cy="42" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="195" y1="119.7" x2="195" y2="158" stroke="#0f172a" stroke-width="1.8"/><circle cx="195" cy="158" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="203" y="45" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+Vp</text><text x="203" y="162" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−Vp</text><line x1="40" y1="190" x2="60" y2="190" stroke="#0f172a" stroke-width="2"/><line x1="44" y1="194" x2="56" y2="194" stroke="#0f172a" stroke-width="1.8"/><line x1="47.5" y1="198" x2="52.5" y2="198" stroke="#0f172a" stroke-width="1.8"/><line x1="90" y1="190" x2="110" y2="190" stroke="#0f172a" stroke-width="2"/><line x1="94" y1="194" x2="106" y2="194" stroke="#0f172a" stroke-width="1.8"/><line x1="97.5" y1="198" x2="102.5" y2="198" stroke="#0f172a" stroke-width="1.8"/><line x1="290" y1="190" x2="310" y2="190" stroke="#0f172a" stroke-width="2"/><line x1="294" y1="194" x2="306" y2="194" stroke="#0f172a" stroke-width="1.8"/><line x1="297.5" y1="198" x2="302.5" y2="198" stroke="#0f172a" stroke-width="1.8"/><line x1="50" y1="187" x2="50" y2="95" stroke="#b45309" stroke-width="2.2"/><polygon points="50,86 54,95 46,95" fill="#b45309"/><text x="43" y="140" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u⁻</text><line x1="100" y1="187" x2="100" y2="131" stroke="#b45309" stroke-width="2.2"/><polygon points="100,122 104,131 96,131" fill="#b45309"/><text x="93" y="158" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u⁺</text><line x1="300" y1="187" x2="300" y2="113" stroke="#b45309" stroke-width="2.2"/><polygon points="300,104 304,113 296,113" fill="#b45309"/><text x="307" y="149" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text><line x1="150" y1="86" x2="150" y2="105" stroke="#1d4ed8" stroke-width="2.2"/><polygon points="150,114 146,105 154,105" fill="#1d4ed8"/><text x="143" y="104" text-anchor="end" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ε</text><text x="132" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⁻</text><text x="132" y="135" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⁺</text><text x="292" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

La masse est au potentiel zéro : u⁺, u⁻ et u_s sont les potentiels de E⁺, E⁻ et S. La **tension différentielle d’entrée** est leur différence côté entrée :

$$ ε = u⁺ − u⁻ $$

Sur un schéma, on ne dessine souvent ni l’alimentation ni les broches de réglage. La position des signes + et − peut changer d’un schéma à l’autre : on les lit à chaque fois.

::: exemple Câbler un boîtier μA741 ou TL081 (8 broches)

Vu de dessus, encoche placée à gauche, la broche 1 est en bas à gauche, puis on numérote en tournant dans le sens inverse des aiguilles d’une montre.

1. Les broches 1 à 4 sont donc en bas, de gauche à droite ; les broches 5 à 8 en haut, de droite à gauche.
2. Entrées et sortie : E⁻ sur la broche 2, E⁺ sur la 3, S sur la 6.
3. Alimentation : −Vp sur la broche 4, +Vp sur la 7.

:::

::: piege
**Erreur : prendre E⁻ pour une entrée « négative ».** Le signe − ne dit rien du signe de la tension appliquée : il nomme l’entrée dont le potentiel est **retranché** dans ε.
:::

::: verifie À toi : où est le zéro ?
On polarise un A.O. avec deux piles de 9 V montées en série. Quel point prend-on pour masse ?

---

Le point commun aux deux piles : les deux bornes libres sont alors à +9 V et −9 V, symétriques par rapport à la masse.
:::

::: retenir
Deux entrées, une sortie, une alimentation symétrique ; ε = u⁺ − u⁻.
:::

## 📈 Caractéristique de transfert : linéaire ou saturé

On fait varier ε très lentement de part et d’autre de zéro et on relève la sortie.
La tension u_s peut-elle grandir sans limite ?

::: definition
**Les deux régimes** — **Linéaire** : u_s = A0·ε, où A0 est l’**amplification différentielle**. **Saturé** : u_s reste bloquée à **+U_sat** ou **−U_sat**, tensions de saturation un peu inférieures en valeur absolue à Vp.
:::

::: figure A.O. alimenté en ±15 V avec A0 = 1,0 × 10⁵ et U_sat = 14 V
<svg viewBox="0 0 345 216"><title>Caractéristique de transfert : droite passant par l’origine entre ε = −0,14 mV et +0,14 mV, paliers à −14 V et +14 V</title><line x1="94.1" y1="30" x2="94.1" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="134.6" y1="30" x2="134.6" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="175" y1="30" x2="175" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="215.4" y1="30" x2="215.4" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="255.9" y1="30" x2="255.9" y2="190" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="172.2" x2="305" y2="172.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="141.1" x2="305" y2="141.1" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="110" x2="305" y2="110" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="78.9" x2="305" y2="78.9" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="47.8" x2="305" y2="47.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="110" x2="310" y2="110" stroke="#0f172a" stroke-width="1.4"/><polygon points="319,110 310,114 310,106" fill="#0f172a"/><line x1="175" y1="190" x2="175" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="175,18 179,27 171,27" fill="#0f172a"/><line x1="94.1" y1="107" x2="94.1" y2="113" stroke="#0f172a" stroke-width="1.8"/><text x="94.1" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−0,28</text><line x1="134.6" y1="107" x2="134.6" y2="113" stroke="#0f172a" stroke-width="1.8"/><text x="134.6" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−0,14</text><line x1="215.4" y1="107" x2="215.4" y2="113" stroke="#0f172a" stroke-width="1.8"/><text x="215.4" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,14</text><line x1="255.9" y1="107" x2="255.9" y2="113" stroke="#0f172a" stroke-width="1.8"/><text x="255.9" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">0,28</text><line x1="172" y1="172.2" x2="178" y2="172.2" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="175.7" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−14</text><line x1="172" y1="141.1" x2="178" y2="141.1" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="144.6" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−7</text><line x1="172" y1="78.9" x2="178" y2="78.9" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="82.4" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">7</text><line x1="172" y1="47.8" x2="178" y2="47.8" stroke="#0f172a" stroke-width="1.8"/><text x="170" y="51.3" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">14</text><text x="323" y="103" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ε (mV)</text><text x="182" y="24" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s (V)</text><text x="170" y="123" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><polyline points="53.7,172.2 134.6,172.2 215.4,47.8 296.3,47.8" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/><text x="255.9" y="39.8" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">saturé</text><text x="94.1" y="188.2" text-anchor="middle" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">saturé</text><text x="201" y="87.8" text-anchor="start" font-size="12" font-weight="700" fill="#0f6e56" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">linéaire</text></svg>
:::

La pente de la partie rectiligne est A0 ; elle s’arrête en ε0 = U_sat / A0 = 0,14 mV. Pour un A.O. réel, A0 est de l’ordre de 10⁵.

::: exemple Trois tensions d’entrée (A0 = 1,0 × 10⁵, U_sat = 14 V)

1. ε = +40 µV : |ε| < ε0, régime linéaire, u_s = 10⁵ × 40 × 10⁻⁶ = +4,0 V.
2. ε = −0,10 mV : encore linéaire, u_s = −10 V.
3. ε = +2,0 mV : au-delà de ε0, régime saturé, u_s = +14 V (et non 200 V).

:::

L’A.O. réel se représente par un schéma équivalent : une résistance d’entrée Re très grande, et à la sortie un générateur de f.é.m. e = A0·ε avec une résistance Rs très faible. Pour un μA741 : A0 = 10⁵, Re = 2 MΩ, Rs = 75 Ω. Le courant d’entrée i = ε / Re est donc minuscule.

::: figure Le modèle de l’A.O. réel en régime linéaire : un récepteur à l’entrée, un générateur à la sortie
<svg viewBox="0 0 345 186"><title>Schéma équivalent : la résistance Re entre E⁺ et E⁻, et à la sortie un générateur e en série avec la résistance Rs</title><line x1="40" y1="40" x2="110" y2="40" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="40" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="40" y1="150" x2="110" y2="150" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="150" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="110" y1="40" x2="110" y2="76" stroke="#0f172a" stroke-width="1.8"/><rect x="103" y="76" width="14" height="38" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="122" y="99" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Re</text><line x1="110" y1="114" x2="110" y2="150" stroke="#0f172a" stroke-width="1.8"/><rect x="80" y="16" width="190" height="158" rx="8" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="200" y1="165" x2="200" y2="128" stroke="#0f172a" stroke-width="1.8"/><circle cx="200" cy="112" r="16" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><line x1="200" y1="123" x2="200" y2="109" stroke="#0f172a" stroke-width="1.6"/><polygon points="200,100 204,109 196,109" fill="#0f172a"/><text x="178" y="116" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">e</text><line x1="200" y1="96" x2="200" y2="60" stroke="#0f172a" stroke-width="1.8"/><line x1="200" y1="60" x2="215" y2="60" stroke="#0f172a" stroke-width="1.8"/><rect x="215" y="53" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="237" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">Rs</text><line x1="259" y1="60" x2="305" y2="60" stroke="#0f172a" stroke-width="1.8"/><circle cx="305" cy="60" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="165" x2="210" y2="165" stroke="#0f172a" stroke-width="2"/><line x1="194" y1="169" x2="206" y2="169" stroke="#0f172a" stroke-width="1.8"/><line x1="197.5" y1="173" x2="202.5" y2="173" stroke="#0f172a" stroke-width="1.8"/><line x1="295" y1="165" x2="315" y2="165" stroke="#0f172a" stroke-width="2"/><line x1="299" y1="169" x2="311" y2="169" stroke="#0f172a" stroke-width="1.8"/><line x1="302.5" y1="173" x2="307.5" y2="173" stroke="#0f172a" stroke-width="1.8"/><line x1="55" y1="146" x2="55" y2="54" stroke="#1d4ed8" stroke-width="2.2"/><polygon points="55,45 59,54 51,54" fill="#1d4ed8"/><text x="62" y="99" text-anchor="start" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">ε</text><line x1="305" y1="162" x2="305" y2="73" stroke="#b45309" stroke-width="2.2"/><polygon points="305,64 309,73 301,73" fill="#b45309"/><text x="312" y="116.5" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text><text x="40" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⁺</text><text x="40" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">E⁻</text><text x="305" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">S</text></svg>
:::

::: piege
**Erreur : appliquer u_s = A0·ε quelle que soit ε.** On calcule d’abord, puis on compare à U_sat : si le résultat dépasse, la sortie est saturée.
:::

::: verifie À toi : lire la courbe
Sur la caractéristique ci-dessus, que vaut u_s pour ε = −0,07 mV, et dans quel régime est-on ?

---

ε est à mi-chemin entre 0 et −ε0 : la droite donne u_s = −7 V, en régime linéaire.
:::

::: retenir
Linéaire : u_s = A0·ε ; saturé : u_s = ±U_sat, du signe de ε.
:::

## ✨ L’amplificateur opérationnel idéal

A0 et Re sont immenses, Rs est minuscule.
Peut-on simplifier les calculs sans les fausser ?

::: definition
**A.O. idéal** — Amplification **A0 infinie**, résistance d’entrée **Re infinie**, résistance de sortie **Rs nulle**.
:::

Deux conséquences, à ne pas mélanger :

- **toujours** : aucun courant n’entre dans les entrées, i⁺ = i⁻ = 0 ;
- **en régime linéaire seulement** : ε = u_s / A0 = 0, donc E⁺ et E⁻ sont au même potentiel.

En régime saturé, ε n’est pas nulle en général : c’est son signe qui donne la sortie. La borne S, elle, fournit ou absorbe le courant de tout ce qui y est relié, charge et résistors (loi des nœuds en S). Rs nulle signifie que u_s ne baisse pas quand ce courant augmente, dans les limites de puissance du composant.

::: exemple Qui donne le courant ?

Un A.O. idéal saturé à u_s = +13 V alimente un résistor de 1,0 kΩ placé entre S et la masse.

1. Entrées : i⁺ = i⁻ = 0, car Re est infinie.
2. Résistor : i = 13 / 1000 = 13 mA.
3. Ces 13 mA sortent par S : ils viennent de l’alimentation de l’A.O., pas du signal d’entrée.

:::

::: piege
**Erreur : écrire ε = 0 dans tous les montages.** Sans réaction qui maintient le régime linéaire, E⁺ et E⁻ ont des potentiels différents.
:::

::: verifie À toi : vrai ou faux ?
« Puisque i⁺ = i⁻ = 0, aucun courant ne circule dans le montage. »

---

Faux : seules les entrées ne prennent rien. Les résistors reliés au générateur d’entrée ou à la sortie peuvent être parcourus par un courant.
:::

::: retenir
Idéal : i⁺ = i⁻ = 0 toujours, ε = 0 en régime linéaire seulement.
:::

## 🔁 Boucle ouverte et boucle fermée

Avec A0 = 10⁵, moins de deux dixièmes de millivolt suffisent à saturer.
Comment obtenir malgré tout un amplificateur ?

::: definition
**Bouclage** — En **boucle ouverte**, rien ne relie la sortie aux entrées. En **boucle fermée**, un fil ou un dipôle ramène la sortie sur une entrée : **réaction négative** s’il va vers E⁻, **réaction positive** s’il va vers E⁺.
:::

::: figure La différence tient à l’entrée qui reçoit le retour de la sortie
<svg viewBox="0 0 345 178"><title>À gauche la sortie est reliée par un résistor à l’entrée inverseuse, à droite à l’entrée non inverseuse</title><polygon points="78,46 78,114 143,80" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="89" y="67" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="89" y="103" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="143" y1="80" x2="164" y2="80" stroke="#0f172a" stroke-width="1.8"/><circle cx="164" cy="80" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="152" cy="80" r="3.2" fill="#0f172a"/><line x1="40" y1="145" x2="60" y2="145" stroke="#0f172a" stroke-width="2"/><line x1="44" y1="149" x2="56" y2="149" stroke="#0f172a" stroke-width="1.8"/><line x1="47.5" y1="153" x2="52.5" y2="153" stroke="#0f172a" stroke-width="1.8"/><line x1="9" y1="62" x2="16" y2="62" stroke="#0f172a" stroke-width="1.8"/><circle cx="9" cy="62" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="16" y="55" width="30" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="31" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R′</text><line x1="46" y1="62" x2="78" y2="62" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="62" r="3.2" fill="#0f172a"/><line x1="60" y1="62" x2="60" y2="28" stroke="#0f172a" stroke-width="1.8"/><line x1="60" y1="28" x2="86" y2="28" stroke="#0f172a" stroke-width="1.8"/><rect x="86" y="21" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="108" y="16" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="130" y1="28" x2="152" y2="28" stroke="#0f172a" stroke-width="1.8"/><line x1="152" y1="28" x2="152" y2="80" stroke="#0f172a" stroke-width="1.8"/><line x1="50" y1="98" x2="78" y2="98" stroke="#0f172a" stroke-width="1.8"/><line x1="50" y1="98" x2="50" y2="145" stroke="#0f172a" stroke-width="1.8"/><text x="85" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">réaction négative</text><polygon points="253,46 253,114 318,80" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="264" y="67" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="264" y="103" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="318" y1="80" x2="339" y2="80" stroke="#0f172a" stroke-width="1.8"/><circle cx="339" cy="80" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="327" cy="80" r="3.2" fill="#0f172a"/><line x1="227" y1="145" x2="247" y2="145" stroke="#0f172a" stroke-width="2"/><line x1="231" y1="149" x2="243" y2="149" stroke="#0f172a" stroke-width="1.8"/><line x1="234.5" y1="153" x2="239.5" y2="153" stroke="#0f172a" stroke-width="1.8"/><line x1="184" y1="98" x2="191" y2="98" stroke="#0f172a" stroke-width="1.8"/><circle cx="184" cy="98" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="237" y1="62" x2="253" y2="62" stroke="#0f172a" stroke-width="1.8"/><line x1="237" y1="62" x2="237" y2="145" stroke="#0f172a" stroke-width="1.8"/><rect x="191" y="91" width="30" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="206" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R′</text><line x1="221" y1="98" x2="253" y2="98" stroke="#0f172a" stroke-width="1.8"/><circle cx="247" cy="98" r="3.2" fill="#0f172a"/><line x1="247" y1="98" x2="247" y2="130" stroke="#0f172a" stroke-width="1.8"/><line x1="247" y1="130" x2="261" y2="130" stroke="#0f172a" stroke-width="1.8"/><rect x="261" y="123" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="283" y="150" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="305" y1="130" x2="327" y2="130" stroke="#0f172a" stroke-width="1.8"/><line x1="327" y1="130" x2="327" y2="80" stroke="#0f172a" stroke-width="1.8"/><text x="260" y="170" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">réaction positive</text></svg>
:::

::: propriete
- **Boucle ouverte** : la moindre tension ε sature la sortie, qui ne prend que deux valeurs.
- **Réaction négative** : le fonctionnement est stable et linéaire, tant que la sortie calculée reste entre −U_sat et +U_sat.
- **Réaction positive** : le fonctionnement est instable ; la sortie va à +U_sat ou à −U_sat.
:::

Avec une réaction négative, si la sortie calculée dépasse U_sat, u_s reste bloquée à la saturation. Une sinusoïde trop amplifiée a donc ses sommets aplatis à +U_sat et à −U_sat : on dit qu’elle est **écrêtée**.

::: exemple Pourquoi la réaction négative stabilise

1. Supposons que u_s monte un peu trop.
2. Une partie de u_s revient sur E⁻ : u⁻ monte, donc ε = u⁺ − u⁻ diminue.
3. La sortie A0·ε redescend : l’écart est corrigé. Vers E⁺, au contraire, il serait aggravé.

:::

::: piege
**Erreur : croire que tout bouclage donne un régime linéaire.** Il faut regarder quelle entrée reçoit le retour.
:::

::: verifie À toi : quel bouclage ?
Un résistor relie S à E⁻, un autre relie E⁻ à la masse. De quelle réaction s’agit-il ?

---

La sortie est ramenée sur l’entrée inverseuse : réaction négative. Le résistor vers la masse ne change pas ce verdict.
:::

::: retenir
Régime linéaire : il faut une réaction négative, et une sortie qui ne dépasse pas U_sat.
:::

## 🔃 Le montage amplificateur inverseur

On veut agrandir un signal avec une amplification réglée par deux résistors, et non par A0. Comment les disposer ?

::: figure u_e attaque E⁻ à travers R1 ; R2 assure la réaction négative
<svg viewBox="0 0 345 192"><title>Montage inverseur : u_e par R1 sur E⁻, R2 entre E⁻ et la sortie, E⁺ à la masse</title><line x1="30" y1="82" x2="68" y2="82" stroke="#0f172a" stroke-width="1.8"/><rect x="68" y="75" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="90" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R1</text><line x1="112" y1="82" x2="170" y2="82" stroke="#0f172a" stroke-width="1.8"/><circle cx="30" cy="82" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="140" cy="82" r="3.2" fill="#0f172a"/><line x1="140" y1="82" x2="140" y2="32" stroke="#0f172a" stroke-width="1.8"/><line x1="140" y1="32" x2="178" y2="32" stroke="#0f172a" stroke-width="1.8"/><rect x="178" y="25" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R2</text><line x1="222" y1="32" x2="262" y2="32" stroke="#0f172a" stroke-width="1.8"/><line x1="262" y1="32" x2="262" y2="100" stroke="#0f172a" stroke-width="1.8"/><circle cx="262" cy="100" r="3.2" fill="#0f172a"/><line x1="235" y1="100" x2="305" y2="100" stroke="#0f172a" stroke-width="1.8"/><circle cx="305" cy="100" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="170" y1="118" x2="150" y2="118" stroke="#0f172a" stroke-width="1.8"/><line x1="150" y1="118" x2="150" y2="175" stroke="#0f172a" stroke-width="1.8"/><polygon points="170,66 170,134 235,100" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="181" y="87" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="181" y="123" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="20" y1="175" x2="40" y2="175" stroke="#0f172a" stroke-width="2"/><line x1="24" y1="179" x2="36" y2="179" stroke="#0f172a" stroke-width="1.8"/><line x1="27.5" y1="183" x2="32.5" y2="183" stroke="#0f172a" stroke-width="1.8"/><line x1="140" y1="175" x2="160" y2="175" stroke="#0f172a" stroke-width="2"/><line x1="144" y1="179" x2="156" y2="179" stroke="#0f172a" stroke-width="1.8"/><line x1="147.5" y1="183" x2="152.5" y2="183" stroke="#0f172a" stroke-width="1.8"/><line x1="295" y1="175" x2="315" y2="175" stroke="#0f172a" stroke-width="2"/><line x1="299" y1="179" x2="311" y2="179" stroke="#0f172a" stroke-width="1.8"/><line x1="302.5" y1="183" x2="307.5" y2="183" stroke="#0f172a" stroke-width="1.8"/><line x1="30" y1="172" x2="30" y2="95" stroke="#b45309" stroke-width="2.2"/><polygon points="30,86 34,95 26,95" fill="#b45309"/><text x="37" y="132.5" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e</text><line x1="305" y1="172" x2="305" y2="113" stroke="#b45309" stroke-width="2.2"/><polygon points="305,104 309,113 301,113" fill="#b45309"/><text x="312" y="141.5" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text><polygon points="61,82 51,77 51,87" fill="#1d4ed8"/><text x="55" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i1</text><polygon points="161,32 151,27 151,37" fill="#1d4ed8"/><text x="155" y="23" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i2</text><circle cx="140" cy="82" r="3.2" fill="#0f172a"/><text x="137" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

::: propriete
Avec un A.O. idéal en régime linéaire :

$$ u_s = − (R2 / R1) · u_e $$

L’**amplification en tension** A_v = u_s / u_e = − R2 / R1 est négative : u_s et u_e sont de signes contraires (en opposition de phase pour une sinusoïde). Si R2 < R1, le montage atténue.
:::

La démonstration : E⁺ est à la masse et ε = 0, donc E⁻ est à 0 V. Alors u_e = R1·i1 et u_s = − R2·i2. Comme i⁻ = 0, la loi des nœuds en B donne i1 = i2, d’où la formule.

::: exemple Amplifier un capteur (R1 = 2,2 kΩ, R2 = 22 kΩ)

1. A_v = − 22 / 2,2 = −10, car seul le rapport compte.
2. Pour u_e = 0,30 V : u_s = −3,0 V, à l’intérieur de ±14 V : le régime est bien linéaire.
3. Le courant dans R1 et R2 vaut 0,30 / 2200 ≈ 0,14 mA ; il est fourni par la source d’entrée.

:::

::: figure Avec R2 = 3·R1 : amplitude triplée et opposition de phase
<svg viewBox="0 0 345 188"><title>Deux sinusoïdes de même période : u_e d’amplitude 2 V et u_s d’amplitude 6 V, en opposition de phase</title><line x1="40" y1="30" x2="40" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="107.5" y1="30" x2="107.5" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="175" y1="30" x2="175" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="242.5" y1="30" x2="242.5" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="310" y1="30" x2="310" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="160" x2="310" y2="160" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="130" x2="310" y2="130" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="100" x2="310" y2="100" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="70" x2="310" y2="70" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="40" x2="310" y2="40" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="100" x2="315" y2="100" stroke="#0f172a" stroke-width="1.4"/><polygon points="324,100 315,104 315,96" fill="#0f172a"/><line x1="40" y1="170" x2="40" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="40,18 44,27 36,27" fill="#0f172a"/><line x1="37" y1="160" x2="43" y2="160" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="163.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−6</text><line x1="37" y1="130" x2="43" y2="130" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="133.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−3</text><line x1="37" y1="70" x2="43" y2="70" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="73.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">3</text><line x1="37" y1="40" x2="43" y2="40" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="43.5" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">6</text><text x="328" y="182" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="47" y="24" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u (V)</text><text x="35" y="113" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="107.5" y1="97" x2="107.5" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="119.5" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="175" y1="97" x2="175" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="187" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="242.5" y1="97" x2="242.5" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="254.5" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">15</text><line x1="310" y1="97" x2="310" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="322" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><polyline points="40,100 42.2,97.9 44.5,95.8 46.8,93.8 49,91.9 51.2,90 53.5,88.2 55.8,86.6 58,85.1 60.2,83.8 62.5,82.7 64.8,81.7 67,81 69.2,80.4 71.5,80.1 73.8,80 76,80.1 78.2,80.4 80.5,81 82.8,81.7 85,82.7 87.2,83.8 89.5,85.1 91.8,86.6 94,88.2 96.2,90 98.5,91.9 100.8,93.8 103,95.8 105.2,97.9 107.5,100 109.8,102.1 112,104.2 114.2,106.2 116.5,108.1 118.7,110 121,111.8 123.2,113.4 125.5,114.9 127.8,116.2 130,117.3 132.2,118.3 134.5,119 136.8,119.6 139,119.9 141.2,120 143.5,119.9 145.8,119.6 148,119 150.2,118.3 152.5,117.3 154.8,116.2 157,114.9 159.2,113.4 161.5,111.8 163.8,110 166,108.1 168.2,106.2 170.5,104.2 172.8,102.1 175,100 177.2,97.9 179.5,95.8 181.8,93.8 184,91.9 186.3,90 188.5,88.2 190.8,86.6 193,85.1 195.2,83.8 197.5,82.7 199.8,81.7 202,81 204.2,80.4 206.5,80.1 208.8,80 211,80.1 213.2,80.4 215.5,81 217.8,81.7 220,82.7 222.2,83.8 224.5,85.1 226.8,86.6 229,88.2 231.2,90 233.5,91.9 235.8,93.8 238,95.8 240.2,97.9 242.5,100 244.8,102.1 247,104.2 249.2,106.2 251.5,108.1 253.8,110 256,111.8 258.2,113.4 260.5,114.9 262.8,116.2 265,117.3 267.2,118.3 269.5,119 271.8,119.6 274,119.9 276.2,120 278.5,119.9 280.8,119.6 283,119 285.2,118.3 287.5,117.3 289.8,116.2 292,114.9 294.2,113.4 296.5,111.8 298.8,110 301,108.1 303.2,106.2 305.5,104.2 307.8,102.1 310,100" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><polyline points="40,100 42.2,106.3 44.5,112.5 46.8,118.5 49,124.4 51.2,130 53.5,135.3 55.8,140.1 58,144.6 60.2,148.5 62.5,152 64.8,154.8 67,157.1 69.2,158.7 71.5,159.7 73.8,160 76,159.7 78.2,158.7 80.5,157.1 82.8,154.8 85,152 87.2,148.5 89.5,144.6 91.8,140.1 94,135.3 96.2,130 98.5,124.4 100.8,118.5 103,112.5 105.2,106.3 107.5,100 109.8,93.7 112,87.5 114.2,81.5 116.5,75.6 118.7,70 121,64.7 123.2,59.9 125.5,55.4 127.8,51.5 130,48 132.2,45.2 134.5,42.9 136.8,41.3 139,40.3 141.2,40 143.5,40.3 145.8,41.3 148,42.9 150.2,45.2 152.5,48 154.8,51.5 157,55.4 159.2,59.9 161.5,64.7 163.8,70 166,75.6 168.2,81.5 170.5,87.5 172.8,93.7 175,100 177.2,106.3 179.5,112.5 181.8,118.5 184,124.4 186.3,130 188.5,135.3 190.8,140.1 193,144.6 195.2,148.5 197.5,152 199.8,154.8 202,157.1 204.2,158.7 206.5,159.7 208.8,160 211,159.7 213.2,158.7 215.5,157.1 217.8,154.8 220,152 222.2,148.5 224.5,144.6 226.8,140.1 229,135.3 231.2,130 233.5,124.4 235.8,118.5 238,112.5 240.2,106.3 242.5,100 244.8,93.7 247,87.5 249.2,81.5 251.5,75.6 253.8,70 256,64.7 258.2,59.9 260.5,55.4 262.8,51.5 265,48 267.2,45.2 269.5,42.9 271.8,41.3 274,40.3 276.2,40 278.5,40.3 280.8,41.3 283,42.9 285.2,45.2 287.5,48 289.8,51.5 292,55.4 294.2,59.9 296.5,64.7 298.8,70 301,75.6 303.2,81.5 305.5,87.5 307.8,93.7 310,100" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round"/><text x="73.8" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e</text><text x="141.2" y="34" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text></svg>
:::

::: piege
**Erreur : écrire A_v = − R1 / R2.** Le résistor de **réaction** est au numérateur, celui d’entrée au dénominateur.
:::

::: verifie À toi : deux résistors égaux
Que fait un montage inverseur lorsque R2 = R1 ?

---

A_v = −1 : u_s = − u_e. La forme et l’amplitude sont conservées, seul le signe change.
:::

::: retenir
Inverseur : u_s = − (R2 / R1)·u_e.
:::

## ➕ Les montages non inverseur et suiveur

Peut-on amplifier sans changer le signe, et sans demander de courant à la source ?

::: figure Cette fois u_e est appliquée directement sur E⁺
<svg viewBox="0 0 345 214"><title>Montage non inverseur : u_e sur E⁺, R2 entre la sortie et E⁻, R1 entre E⁻ et la masse</title><line x1="40" y1="57" x2="170" y2="57" stroke="#0f172a" stroke-width="1.8"/><circle cx="40" cy="57" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="170" y1="93" x2="140" y2="93" stroke="#0f172a" stroke-width="1.8"/><line x1="140" y1="93" x2="140" y2="135" stroke="#0f172a" stroke-width="1.8"/><circle cx="140" cy="135" r="3.2" fill="#0f172a"/><line x1="140" y1="135" x2="178" y2="135" stroke="#0f172a" stroke-width="1.8"/><rect x="178" y="128" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="200" y="155" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R2</text><line x1="222" y1="135" x2="262" y2="135" stroke="#0f172a" stroke-width="1.8"/><line x1="262" y1="135" x2="262" y2="75" stroke="#0f172a" stroke-width="1.8"/><circle cx="262" cy="75" r="3.2" fill="#0f172a"/><line x1="140" y1="135" x2="140" y2="147" stroke="#0f172a" stroke-width="1.8"/><rect x="133" y="147" width="14" height="38" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="152" y="170" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R1</text><line x1="140" y1="185" x2="140" y2="200" stroke="#0f172a" stroke-width="1.8"/><line x1="235" y1="75" x2="305" y2="75" stroke="#0f172a" stroke-width="1.8"/><circle cx="305" cy="75" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><polygon points="170,41 170,109 235,75" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="181" y="62" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="181" y="98" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="30" y1="200" x2="50" y2="200" stroke="#0f172a" stroke-width="2"/><line x1="34" y1="204" x2="46" y2="204" stroke="#0f172a" stroke-width="1.8"/><line x1="37.5" y1="208" x2="42.5" y2="208" stroke="#0f172a" stroke-width="1.8"/><line x1="130" y1="200" x2="150" y2="200" stroke="#0f172a" stroke-width="2"/><line x1="134" y1="204" x2="146" y2="204" stroke="#0f172a" stroke-width="1.8"/><line x1="137.5" y1="208" x2="142.5" y2="208" stroke="#0f172a" stroke-width="1.8"/><line x1="295" y1="200" x2="315" y2="200" stroke="#0f172a" stroke-width="2"/><line x1="299" y1="204" x2="311" y2="204" stroke="#0f172a" stroke-width="1.8"/><line x1="302.5" y1="208" x2="307.5" y2="208" stroke="#0f172a" stroke-width="1.8"/><line x1="40" y1="197" x2="40" y2="70" stroke="#b45309" stroke-width="2.2"/><polygon points="40,61 44,70 36,70" fill="#b45309"/><text x="47" y="132.5" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e</text><line x1="305" y1="197" x2="305" y2="88" stroke="#b45309" stroke-width="2.2"/><polygon points="305,79 309,88 301,88" fill="#b45309"/><text x="312" y="141.5" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text></svg>
:::

::: propriete
$$ u_s = (1 + R2 / R1) · u_e $$

A_v ≥ 1 et positive : u_s et u_e sont en phase.
:::

R2 et R1 forment un diviseur (i⁻ = 0), et u⁻ = u⁺ = u_e. Donc u_e = u_s · R1 / (R1 + R2).

::: exemple Signal d’un microphone (R1 = 1,0 kΩ, R2 = 4,7 kΩ, u_e = 0,40 V)

1. A_v = 1 + 4,7 / 1,0 = 5,7.
2. u_s = 5,7 × 0,40 ≈ 2,3 V : linéaire.
3. La source n’a aucun courant à fournir, puisque i⁺ = 0.

:::

Cas particulier, le **suiveur** : la sortie est reliée directement à E⁻, et A_v = 1.

::: figure Le suiveur recopie la tension d’entrée
<svg viewBox="0 0 345 178"><title>Montage suiveur : u_e sur E⁺, sortie reliée directement à E⁻</title><line x1="60" y1="52" x2="170" y2="52" stroke="#0f172a" stroke-width="1.8"/><circle cx="60" cy="52" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="170" y1="88" x2="148" y2="88" stroke="#0f172a" stroke-width="1.8"/><line x1="148" y1="88" x2="148" y2="128" stroke="#0f172a" stroke-width="1.8"/><line x1="148" y1="128" x2="262" y2="128" stroke="#0f172a" stroke-width="1.8"/><line x1="262" y1="128" x2="262" y2="70" stroke="#0f172a" stroke-width="1.8"/><circle cx="262" cy="70" r="3.2" fill="#0f172a"/><line x1="235" y1="70" x2="305" y2="70" stroke="#0f172a" stroke-width="1.8"/><circle cx="305" cy="70" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><polygon points="170,36 170,104 235,70" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="181" y="57" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="181" y="93" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="50" y1="165" x2="70" y2="165" stroke="#0f172a" stroke-width="2"/><line x1="54" y1="169" x2="66" y2="169" stroke="#0f172a" stroke-width="1.8"/><line x1="57.5" y1="173" x2="62.5" y2="173" stroke="#0f172a" stroke-width="1.8"/><line x1="295" y1="165" x2="315" y2="165" stroke="#0f172a" stroke-width="2"/><line x1="299" y1="169" x2="311" y2="169" stroke="#0f172a" stroke-width="1.8"/><line x1="302.5" y1="173" x2="307.5" y2="173" stroke="#0f172a" stroke-width="1.8"/><line x1="60" y1="162" x2="60" y2="65" stroke="#b45309" stroke-width="2.2"/><polygon points="60,56 64,65 56,65" fill="#b45309"/><text x="67" y="112.5" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e</text><line x1="305" y1="162" x2="305" y2="83" stroke="#b45309" stroke-width="2.2"/><polygon points="305,74 309,83 301,83" fill="#b45309"/><text x="312" y="121.5" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text></svg>
:::

Une source réelle (E, r) branchée seule sur une charge R_u ne lui donne que E·R_u / (R_u + r). Derrière un suiveur, elle ne débite rien : u_e = E, et la charge reçoit E.

Comme Rs est nulle, on peut aussi **enchaîner** deux montages : la sortie du premier sert d’entrée au second, et les amplifications se multiplient.

::: piege
**Erreur : croire le suiveur inutile puisque A_v = 1.** Il isole la source de la charge : c’est un générateur de tension presque parfait.
:::

::: verifie À toi : peut-on atténuer ?
Un montage non inverseur peut-il donner |u_s| < |u_e| ?

---

Non : A_v = 1 + R2 / R1 est au moins égale à 1, car R2 / R1 n’est pas négatif.
:::

::: retenir
Non inverseur : A_v = 1 + R2 / R1 ; suiveur : A_v = 1.
:::

## 🎚️ Les montages sommateurs

Une table de mixage mélange deux voix, chacune avec son niveau. Comment additionner des tensions ?

::: figure Sommateur inverseur : les courants s’ajoutent au nœud A
<svg viewBox="0 0 350 214"><title>Sommateur inverseur : deux entrées par R1 et R2 sur E⁻, réaction par R, E⁺ à la masse</title><line x1="62" y1="102" x2="88" y2="102" stroke="#0f172a" stroke-width="1.8"/><rect x="88" y="95" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="110" y="122" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R1</text><line x1="132" y1="102" x2="200" y2="102" stroke="#0f172a" stroke-width="1.8"/><line x1="30" y1="58" x2="88" y2="58" stroke="#0f172a" stroke-width="1.8"/><rect x="88" y="51" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="110" y="46" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R2</text><line x1="132" y1="58" x2="166" y2="58" stroke="#0f172a" stroke-width="1.8"/><line x1="166" y1="58" x2="166" y2="102" stroke="#0f172a" stroke-width="1.8"/><circle cx="166" cy="102" r="3.2" fill="#0f172a"/><circle cx="62" cy="102" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="30" cy="58" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="166" y1="58" x2="166" y2="40" stroke="#0f172a" stroke-width="1.8"/><line x1="166" y1="40" x2="208" y2="40" stroke="#0f172a" stroke-width="1.8"/><rect x="208" y="33" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="230" y="28" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="252" y1="40" x2="292" y2="40" stroke="#0f172a" stroke-width="1.8"/><line x1="292" y1="40" x2="292" y2="120" stroke="#0f172a" stroke-width="1.8"/><circle cx="292" cy="120" r="3.2" fill="#0f172a"/><circle cx="166" cy="58" r="3.2" fill="#0f172a"/><line x1="265" y1="120" x2="328" y2="120" stroke="#0f172a" stroke-width="1.8"/><circle cx="328" cy="120" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="200" y1="138" x2="180" y2="138" stroke="#0f172a" stroke-width="1.8"/><line x1="180" y1="138" x2="180" y2="200" stroke="#0f172a" stroke-width="1.8"/><polygon points="200,86 200,154 265,120" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="211" y="107" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="211" y="143" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="52" y1="200" x2="72" y2="200" stroke="#0f172a" stroke-width="2"/><line x1="56" y1="204" x2="68" y2="204" stroke="#0f172a" stroke-width="1.8"/><line x1="59.5" y1="208" x2="64.5" y2="208" stroke="#0f172a" stroke-width="1.8"/><line x1="20" y1="200" x2="40" y2="200" stroke="#0f172a" stroke-width="2"/><line x1="24" y1="204" x2="36" y2="204" stroke="#0f172a" stroke-width="1.8"/><line x1="27.5" y1="208" x2="32.5" y2="208" stroke="#0f172a" stroke-width="1.8"/><line x1="170" y1="200" x2="190" y2="200" stroke="#0f172a" stroke-width="2"/><line x1="174" y1="204" x2="186" y2="204" stroke="#0f172a" stroke-width="1.8"/><line x1="177.5" y1="208" x2="182.5" y2="208" stroke="#0f172a" stroke-width="1.8"/><line x1="318" y1="200" x2="338" y2="200" stroke="#0f172a" stroke-width="2"/><line x1="322" y1="204" x2="334" y2="204" stroke="#0f172a" stroke-width="1.8"/><line x1="325.5" y1="208" x2="330.5" y2="208" stroke="#0f172a" stroke-width="1.8"/><line x1="62" y1="197" x2="62" y2="115" stroke="#b45309" stroke-width="2.2"/><polygon points="62,106 66,115 58,115" fill="#b45309"/><text x="69" y="155" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e1</text><line x1="30" y1="197" x2="30" y2="71" stroke="#b45309" stroke-width="2.2"/><polygon points="30,62 34,71 26,71" fill="#b45309"/><text x="33" y="150" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e2</text><line x1="328" y1="197" x2="328" y2="133" stroke="#b45309" stroke-width="2.2"/><polygon points="328,124 332,133 324,133" fill="#b45309"/><text x="321" y="164" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text><polygon points="84,102 74,97 74,107" fill="#1d4ed8"/><text x="78" y="93" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i1</text><polygon points="68,58 58,53 58,63" fill="#1d4ed8"/><text x="62" y="49" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i2</text><polygon points="190,40 180,35 180,45" fill="#1d4ed8"/><text x="184" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="#1d4ed8" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">i</text><text x="160" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text></svg>
:::

::: propriete
$$ u_s = − R · (u_e1 / R1 + u_e2 / R2) $$

Si R = R1 = R2 : u_s = − (u_e1 + u_e2).
:::

E⁻ est à 0 V : i1 = u_e1 / R1, i2 = u_e2 / R2 et u_s = − R·i, avec i = i1 + i2.

::: exemple Deux voix (R = 10 kΩ, R1 = 5,0 kΩ, R2 = 10 kΩ)

1. u_e1 = 1,0 V compte double, car R / R1 = 2 ; u_e2 = 3,0 V compte une fois.
2. u_s = − (2 × 1,0 + 1 × 3,0) = −5,0 V.

:::

::: figure Sommateur non inverseur : les deux sources agissent sur E⁺
<svg viewBox="0 0 345 240"><title>Sommateur non inverseur : deux entrées par R1 et R2 sur E⁺, R entre la sortie et E⁻, R0 entre E⁻ et la masse</title><line x1="62" y1="77" x2="82" y2="77" stroke="#0f172a" stroke-width="1.8"/><rect x="82" y="70" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="104" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R1</text><line x1="126" y1="77" x2="190" y2="77" stroke="#0f172a" stroke-width="1.8"/><line x1="30" y1="35" x2="82" y2="35" stroke="#0f172a" stroke-width="1.8"/><rect x="82" y="28" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="104" y="23" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R2</text><line x1="126" y1="35" x2="158" y2="35" stroke="#0f172a" stroke-width="1.8"/><line x1="158" y1="35" x2="158" y2="77" stroke="#0f172a" stroke-width="1.8"/><circle cx="158" cy="77" r="3.2" fill="#0f172a"/><circle cx="62" cy="77" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><circle cx="30" cy="35" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="190" y1="113" x2="170" y2="113" stroke="#0f172a" stroke-width="1.8"/><line x1="170" y1="113" x2="170" y2="155" stroke="#0f172a" stroke-width="1.8"/><circle cx="170" cy="155" r="3.2" fill="#0f172a"/><line x1="170" y1="155" x2="198" y2="155" stroke="#0f172a" stroke-width="1.8"/><rect x="198" y="148" width="44" height="14" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="220" y="175" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R</text><line x1="242" y1="155" x2="282" y2="155" stroke="#0f172a" stroke-width="1.8"/><line x1="282" y1="155" x2="282" y2="95" stroke="#0f172a" stroke-width="1.8"/><circle cx="282" cy="95" r="3.2" fill="#0f172a"/><line x1="170" y1="155" x2="170" y2="166" stroke="#0f172a" stroke-width="1.8"/><rect x="163" y="166" width="14" height="38" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.8"/><text x="182" y="189" text-anchor="start" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">R0</text><line x1="170" y1="204" x2="170" y2="225" stroke="#0f172a" stroke-width="1.8"/><line x1="255" y1="95" x2="322" y2="95" stroke="#0f172a" stroke-width="1.8"/><circle cx="322" cy="95" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><polygon points="190,61 190,129 255,95" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="201" y="82" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><text x="201" y="118" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><line x1="52" y1="225" x2="72" y2="225" stroke="#0f172a" stroke-width="2"/><line x1="56" y1="229" x2="68" y2="229" stroke="#0f172a" stroke-width="1.8"/><line x1="59.5" y1="233" x2="64.5" y2="233" stroke="#0f172a" stroke-width="1.8"/><line x1="20" y1="225" x2="40" y2="225" stroke="#0f172a" stroke-width="2"/><line x1="24" y1="229" x2="36" y2="229" stroke="#0f172a" stroke-width="1.8"/><line x1="27.5" y1="233" x2="32.5" y2="233" stroke="#0f172a" stroke-width="1.8"/><line x1="160" y1="225" x2="180" y2="225" stroke="#0f172a" stroke-width="2"/><line x1="164" y1="229" x2="176" y2="229" stroke="#0f172a" stroke-width="1.8"/><line x1="167.5" y1="233" x2="172.5" y2="233" stroke="#0f172a" stroke-width="1.8"/><line x1="312" y1="225" x2="332" y2="225" stroke="#0f172a" stroke-width="2"/><line x1="316" y1="229" x2="328" y2="229" stroke="#0f172a" stroke-width="1.8"/><line x1="319.5" y1="233" x2="324.5" y2="233" stroke="#0f172a" stroke-width="1.8"/><line x1="62" y1="222" x2="62" y2="90" stroke="#b45309" stroke-width="2.2"/><polygon points="62,81 66,90 58,90" fill="#b45309"/><text x="69" y="155" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e1</text><line x1="30" y1="222" x2="30" y2="48" stroke="#b45309" stroke-width="2.2"/><polygon points="30,39 34,48 26,48" fill="#b45309"/><text x="33" y="150" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e2</text><line x1="322" y1="222" x2="322" y2="108" stroke="#b45309" stroke-width="2.2"/><polygon points="322,99 326,108 318,108" fill="#b45309"/><text x="315" y="164" text-anchor="end" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text><text x="152" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">A</text><text x="162" y="151" text-anchor="end" font-size="12" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">B</text></svg>
:::

La loi des nœuds en A (i⁺ = 0) donne u⁺ = (u_e1 / R1 + u_e2 / R2)·R1·R2 / (R1 + R2) ; le diviseur R, R0 donne ensuite u_s = (1 + R / R0)·u⁺. Lorsque R1 = R2, u⁺ est la moyenne des deux entrées ; si de plus R = R0, u_s = u_e1 + u_e2.

::: piege
**Erreur : écrire u_s = u_e1 + u_e2 avec des résistors quelconques.** La somme simple suppose des résistances égales ; sinon chaque entrée a son coefficient.
:::

::: verifie À toi : une entrée à zéro
Dans le sommateur inverseur, on relie l’entrée 2 à la masse. Que devient le montage ?

---

u_e2 = 0 : il reste u_s = − (R / R1)·u_e1, un montage inverseur. R2 est alors entre deux points à 0 V et n’est traversée par aucun courant.
:::

::: retenir
Inverseur : on somme les courants sur E⁻ ; non inverseur : on passe par u⁺.
:::

## ⚖️ Le comparateur simple

Un ventilateur de PC doit démarrer quand la tension d’un capteur dépasse un seuil. Un A.O. sans bouclage sait-il prendre cette décision ?

::: figure Boucle ouverte : u_e sur E⁺, la référence sur E⁻
<svg viewBox="0 0 340 184"><title>Comparateur : u_e sur E⁺, tension de référence sur E⁻</title><line x1="45" y1="72" x2="170" y2="72" stroke="#0f172a" stroke-width="1.8"/><circle cx="45" cy="72" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="115" y1="108" x2="170" y2="108" stroke="#0f172a" stroke-width="1.8"/><circle cx="115" cy="108" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><line x1="235" y1="90" x2="295" y2="90" stroke="#0f172a" stroke-width="1.8"/><circle cx="295" cy="90" r="3.2" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><polygon points="170,56 170,124 235,90" fill="#ffffff" stroke="#0f172a" stroke-width="2"/><text x="181" y="77" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−</text><text x="181" y="113" text-anchor="middle" font-size="16" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">+</text><line x1="35" y1="170" x2="55" y2="170" stroke="#0f172a" stroke-width="2"/><line x1="39" y1="174" x2="51" y2="174" stroke="#0f172a" stroke-width="1.8"/><line x1="42.5" y1="178" x2="47.5" y2="178" stroke="#0f172a" stroke-width="1.8"/><line x1="105" y1="170" x2="125" y2="170" stroke="#0f172a" stroke-width="2"/><line x1="109" y1="174" x2="121" y2="174" stroke="#0f172a" stroke-width="1.8"/><line x1="112.5" y1="178" x2="117.5" y2="178" stroke="#0f172a" stroke-width="1.8"/><line x1="285" y1="170" x2="305" y2="170" stroke="#0f172a" stroke-width="2"/><line x1="289" y1="174" x2="301" y2="174" stroke="#0f172a" stroke-width="1.8"/><line x1="292.5" y1="178" x2="297.5" y2="178" stroke="#0f172a" stroke-width="1.8"/><line x1="45" y1="167" x2="45" y2="85" stroke="#b45309" stroke-width="2.2"/><polygon points="45,76 49,85 41,85" fill="#b45309"/><text x="52" y="125" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_ref</text><line x1="115" y1="167" x2="115" y2="121" stroke="#b45309" stroke-width="2.2"/><polygon points="115,112 119,121 111,121" fill="#b45309"/><text x="122" y="143" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e</text><line x1="295" y1="167" x2="295" y2="103" stroke="#b45309" stroke-width="2.2"/><polygon points="295,94 299,103 291,103" fill="#b45309"/><text x="302" y="134" text-anchor="start" font-size="12" font-weight="700" fill="#b45309" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s</text></svg>
:::

::: definition
**Comparateur** — A.O. en boucle ouverte qui compare deux tensions : u_s = **+U_sat** si u⁺ > u⁻, et **−U_sat** si u⁺ < u⁻.
:::

La sortie **bascule** à l’instant où u⁺ = u⁻. Pour le montage dessiné, cela se produit quand u_e = u_ref. Si l’on permute les deux entrées, les conclusions s’inversent.

::: figure Avec u_ref = 2,5 V et U_sat = 13 V : un basculement net au seuil
<svg viewBox="0 0 345 196"><title>Caractéristique du comparateur : u_s vaut −13 V sous 2,5 V et +13 V au-dessus</title><line x1="45" y1="30" x2="45" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="88.3" y1="30" x2="88.3" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="131.7" y1="30" x2="131.7" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="153.3" y1="30" x2="153.3" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="175" y1="30" x2="175" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="218.3" y1="30" x2="218.3" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="261.7" y1="30" x2="261.7" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="305" y1="30" x2="305" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="156.9" x2="305" y2="156.9" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="100" x2="305" y2="100" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="43.1" x2="305" y2="43.1" stroke="#cbd5e1" stroke-width="0.8"/><line x1="45" y1="100" x2="310" y2="100" stroke="#0f172a" stroke-width="1.4"/><polygon points="319,100 310,104 310,96" fill="#0f172a"/><line x1="45" y1="170" x2="45" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="45,18 49,27 41,27" fill="#0f172a"/><line x1="88.3" y1="97" x2="88.3" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="88.3" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">1</text><line x1="218.3" y1="97" x2="218.3" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="218.3" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">4</text><line x1="261.7" y1="97" x2="261.7" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="261.7" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><line x1="42" y1="156.9" x2="48" y2="156.9" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="160.4" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−13</text><line x1="42" y1="43.1" x2="48" y2="43.1" stroke="#0f172a" stroke-width="1.8"/><text x="40" y="46.6" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">13</text><text x="323" y="93" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e (V)</text><text x="52" y="24" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s (V)</text><text x="40" y="113" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="153.3" y1="97" x2="153.3" y2="103" stroke="#0f172a" stroke-width="1.8"/><text x="167.3" y="114" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">2,5</text><polyline points="45,156.9 153.3,156.9 153.3,43.1 296.3,43.1" fill="none" stroke="#0f6e56" stroke-width="2.4" stroke-linejoin="round"/></svg>
:::

::: exemple D’un sinus à un signal carré

u_e, d’amplitude 5 V, est appliquée sur E⁺ et E⁻ est à la masse.

1. Pendant l’alternance positive, u⁺ > u⁻ : u_s = +13 V.
2. Pendant l’alternance négative, u_s = −13 V.
3. La sortie est carrée, de même période que u_e.

:::

::: figure Le comparateur à référence nulle met en forme la sinusoïde
<svg viewBox="0 0 345 224"><title>En haut une sinusoïde d’amplitude 5 V, en bas un signal carré entre +13 V et −13 V de même période</title><line x1="40" y1="30" x2="40" y2="100" stroke="#cbd5e1" stroke-width="0.8"/><line x1="107.5" y1="30" x2="107.5" y2="100" stroke="#cbd5e1" stroke-width="0.8"/><line x1="175" y1="30" x2="175" y2="100" stroke="#cbd5e1" stroke-width="0.8"/><line x1="242.5" y1="30" x2="242.5" y2="100" stroke="#cbd5e1" stroke-width="0.8"/><line x1="310" y1="30" x2="310" y2="100" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="94.2" x2="310" y2="94.2" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="65" x2="310" y2="65" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="35.8" x2="310" y2="35.8" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="65" x2="315" y2="65" stroke="#0f172a" stroke-width="1.4"/><polygon points="324,65 315,69 315,61" fill="#0f172a"/><line x1="40" y1="100" x2="40" y2="27" stroke="#0f172a" stroke-width="1.4"/><polygon points="40,18 44,27 36,27" fill="#0f172a"/><line x1="37" y1="94.2" x2="43" y2="94.2" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="97.7" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−5</text><line x1="37" y1="35.8" x2="43" y2="35.8" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="39.3" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">5</text><text x="328" y="58" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="47" y="24" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_e (V)</text><text x="35" y="78" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="107.5" y1="62" x2="107.5" y2="68" stroke="#0f172a" stroke-width="1.8"/><text x="121.5" y="79" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="175" y1="62" x2="175" y2="68" stroke="#0f172a" stroke-width="1.8"/><text x="189" y="79" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="242.5" y1="62" x2="242.5" y2="68" stroke="#0f172a" stroke-width="1.8"/><text x="256.5" y="79" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><polyline points="40,65 42.2,62 44.5,58.9 46.8,56 49,53.1 51.2,50.4 53.5,47.9 55.8,45.5 58,43.3 60.2,41.4 62.5,39.7 64.8,38.4 67,37.3 69.2,36.5 71.5,36 73.8,35.8 76,36 78.2,36.5 80.5,37.3 82.8,38.4 85,39.7 87.2,41.4 89.5,43.3 91.8,45.5 94,47.9 96.2,50.4 98.5,53.1 100.8,56 103,58.9 105.2,62 107.5,65 109.8,68 112,71.1 114.2,74 116.5,76.9 118.7,79.6 121,82.1 123.2,84.5 125.5,86.7 127.8,88.6 130,90.3 132.2,91.6 134.5,92.7 136.8,93.5 139,94 141.2,94.2 143.5,94 145.8,93.5 148,92.7 150.2,91.6 152.5,90.3 154.8,88.6 157,86.7 159.2,84.5 161.5,82.1 163.8,79.6 166,76.9 168.2,74 170.5,71.1 172.8,68 175,65 177.2,62 179.5,58.9 181.8,56 184,53.1 186.3,50.4 188.5,47.9 190.8,45.5 193,43.3 195.2,41.4 197.5,39.7 199.8,38.4 202,37.3 204.2,36.5 206.5,36 208.8,35.8 211,36 213.2,36.5 215.5,37.3 217.8,38.4 220,39.7 222.2,41.4 224.5,43.3 226.8,45.5 229,47.9 231.2,50.4 233.5,53.1 235.8,56 238,58.9 240.2,62 242.5,65 244.8,68 247,71.1 249.2,74 251.5,76.9 253.8,79.6 256,82.1 258.2,84.5 260.5,86.7 262.8,88.6 265,90.3 267.2,91.6 269.5,92.7 271.8,93.5 274,94 276.2,94.2 278.5,94 280.8,93.5 283,92.7 285.2,91.6 287.5,90.3 289.8,88.6 292,86.7 294.2,84.5 296.5,82.1 298.8,79.6 301,76.9 303.2,74 305.5,71.1 307.8,68 310,65" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/><line x1="40" y1="135" x2="40" y2="205" stroke="#cbd5e1" stroke-width="0.8"/><line x1="107.5" y1="135" x2="107.5" y2="205" stroke="#cbd5e1" stroke-width="0.8"/><line x1="175" y1="135" x2="175" y2="205" stroke="#cbd5e1" stroke-width="0.8"/><line x1="242.5" y1="135" x2="242.5" y2="205" stroke="#cbd5e1" stroke-width="0.8"/><line x1="310" y1="135" x2="310" y2="205" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="198.4" x2="310" y2="198.4" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="170" x2="310" y2="170" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="141.6" x2="310" y2="141.6" stroke="#cbd5e1" stroke-width="0.8"/><line x1="40" y1="170" x2="315" y2="170" stroke="#0f172a" stroke-width="1.4"/><polygon points="324,170 315,174 315,166" fill="#0f172a"/><line x1="40" y1="205" x2="40" y2="132" stroke="#0f172a" stroke-width="1.4"/><polygon points="40,123 44,132 36,132" fill="#0f172a"/><line x1="37" y1="198.4" x2="43" y2="198.4" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="201.9" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">−13</text><line x1="37" y1="141.6" x2="43" y2="141.6" stroke="#0f172a" stroke-width="1.8"/><text x="35" y="145.1" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">13</text><text x="328" y="163" text-anchor="end" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">t (ms)</text><text x="47" y="129" text-anchor="start" font-size="11" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">u_s (V)</text><text x="35" y="183" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">O</text><line x1="107.5" y1="167" x2="107.5" y2="173" stroke="#0f172a" stroke-width="1.8"/><text x="121.5" y="184" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">10</text><line x1="175" y1="167" x2="175" y2="173" stroke="#0f172a" stroke-width="1.8"/><text x="189" y="184" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">20</text><line x1="242.5" y1="167" x2="242.5" y2="173" stroke="#0f172a" stroke-width="1.8"/><text x="256.5" y="184" text-anchor="middle" font-size="10" font-weight="700" fill="#0f172a" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">30</text><polyline points="40,141.6 107.5,141.6 107.5,198.4 175,198.4 175,141.6 242.5,141.6 242.5,198.4 310,198.4" fill="none" stroke="#b45309" stroke-width="2.4" stroke-linejoin="round"/></svg>
:::

Certains comparateurs sont alimentés entre 0 V et +Vcc seulement : leur sortie ne prend alors que les valeurs 0 et +U_sat.

::: piege
**Erreur : croire que u_s vaut u_e − u_ref.** En boucle ouverte, cette différence est multipliée par A0 : la sortie ne prend que les deux valeurs de saturation.
:::

::: verifie À toi : permuter les entrées
Dans la mise en forme ci-dessus, on applique u_e sur E⁻ et on met E⁺ à la masse. Quel signal obtient-on ?

---

Un signal carré de même période, mais inversé : u_s = −13 V quand u_e est positive et +13 V quand elle est négative.
:::

::: retenir
Comparateur : le signe de u⁺ − u⁻ décide, au seuil la sortie bascule.
:::

> 🏆 Tu sais désormais reconnaître un montage à son câblage, vérifier son régime et calculer sa sortie.
