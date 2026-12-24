# 🎚️ Le hacheur série et la variation de vitesse

> 💡 « On ne baisse pas la tension : on la coupe, très vite et très souvent. »

Les essuie-glaces d'une voiture balaient lentement ou rapidement. Leur moteur à courant continu est pourtant relié à une source de tension **fixe**. Ce chapitre montre comment un interrupteur électronique fabrique à partir d'elle une tension moyenne réglable, et comment on le commande : par un montage câblé ou par un microcontrôleur.

## 🔌 Le principe du hacheur série

Une source donne 24 V, ni plus ni moins. Le moteur doit pourtant tourner à plusieurs vitesses.

Comment régler la tension sans changer de source ?

::: definition Hacheur série
C'est un convertisseur statique **continu – continu** : à partir d'une tension continue fixe U, il délivre une tension v de valeur moyenne réglable. Il comprend un **interrupteur électronique H** (un transistor) placé **en série**, qu'un circuit de commande ferme et ouvre périodiquement.
:::

::: figure Le transistor est en série avec la charge ; la diode D est en parallèle, cathode vers le haut ; L est la bobine de lissage
<svg viewBox="0 0 370 176"><title>Hacheur série alimentant un moteur</title><polyline points="40 84 40 40 108 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="28 84 52 84" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="34 96 46 96" fill="none" stroke="#0f172a" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 96 40 150 320 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="16" y="94" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">U</text><text x="30" y="76" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">+</text><polyline points="108 46 132 46" fill="none" stroke="#0f172a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><polyline points="108 40 114 46" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="126 46 132 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="132,40 123,42 129,49" fill="#0f172a"/><polyline points="120 46 120 76" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="84" y="76" width="72" height="24" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="120" y="92" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">commande</text><text x="120" y="28" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">H : transistor</text><polyline points="132 40 230 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="200 40 200 84" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="190 84 210 84" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="200,84 190,102 210,102" fill="#0f172a"/><polyline points="200 102 200 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="218" y="97" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">D</text><path d="M 230 40 q 6 -14 12.5 0 q 6 -14 12.5 0 q 6 -14 12.5 0 q 6 -14 12.5 0" fill="none" stroke="#0f172a" stroke-width="1.5"/><text x="255" y="22" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">L</text><polyline points="280 40 320 40 320 76" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="304,40 294,35 294,45" fill="#0f172a"/><text x="299" y="28" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">i</text><circle cx="320" cy="94" r="18" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/><text x="320" y="99" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">M</text><polyline points="320 112 320 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="172 142 172 54" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="172,48 168,58 176,58" fill="#1d4ed8"/><text x="162" y="100" font-size="13" font-weight="700" text-anchor="middle" fill="#1d4ed8">v</text></svg>
:::

Deux composants accompagnent le transistor :

- la **diode de roue libre D**, qui laisse circuler le courant quand H s'ouvre et protège ainsi le transistor contre les surtensions dues à l'inductance ;
- la **bobine de lissage L**, en série avec le moteur, qui réduit les ondulations du courant. Plus L est grande, plus le courant est lisse.

::: exemple Suivre un essuie-glace
1. **Source** : la tension continue fixe, ici U = 24 V (valeur d'illustration), car le hacheur ne la modifie pas.
2. **Découpage** : H se ferme puis s'ouvre, des centaines de fois par seconde, pour que la charge reçoive tantôt U, tantôt rien.
3. **Effet** : le moteur, trop lent à réagir à chaque coupure, répond à la **moyenne** de la tension reçue.

:::

::: piege Placer la diode en série avec le moteur
En série, la diode n'offrirait aucun chemin au courant quand H s'ouvre : la bobine provoquerait une surtension aux bornes du transistor. La diode de roue libre est en **parallèle** sur la charge, bloquée tant que H conduit.
:::

::: verifie
Quel composant du hacheur réduit les ondulations du courant dans le moteur ?
---
La **bobine de lissage** L, en série avec l'induit.
:::

## 🔁 Les deux intervalles d'une période

La commande répète le même cycle, de durée T : H est fermé pendant une première partie, ouvert pendant le reste. On note αT la durée de fermeture, avec 0 ≤ α ≤ 1.

Que valent les tensions et les courants dans chaque partie ?

::: propriete Fonctionnement sur une période (composants parfaits, courant jamais nul)
De 0 à αT : **H fermé, D bloquée** ; la source transmet de l'énergie au moteur. De αT à T : **H ouvert, D passante** ; le courant de la charge se referme par D, sans échange avec la source. C'est la **phase de roue libre**.
:::

::: figure La boucle du courant (tirets) passe par la source, puis par la diode
<svg viewBox="0 0 370 168"><title>Le courant pendant les deux intervalles d’une période</title><polyline points="20 75 20 45 50 45" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="20 95 20 130 155 130 155 108" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="20" cy="85" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="20" y="89" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U</text><polyline points="90 45 155 45 155 68" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="138" y="68" width="34" height="40" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/><text x="155" y="92" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">L + M</text><polyline points="50 45 90 45" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="70" y="36" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">H fermé</text><polyline points="100 45 100 72" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 102 100 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="100" y="91" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">D bloquée</text><polyline points="32 57 126 57 126 118 32 118" fill="none" stroke="#c2410c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><polygon points="90,57 80,52 80,62" fill="#c2410c"/><polyline points="208 75 208 45 238 45" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="208 95 208 130 343 130 343 108" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="208" cy="85" r="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><text x="208" y="89" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U</text><polyline points="278 45 343 45 343 68" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="326" y="68" width="34" height="40" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/><text x="343" y="92" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">L + M</text><circle cx="238" cy="45" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><polyline points="238 45 272 26" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="278" cy="45" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="240" y="20" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">H ouvert</text><polyline points="288 45 288 74" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="278 74 298 74" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="288,74 278,92 298,92" fill="#0f172a"/><polyline points="288 92 288 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="258" y="88" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">D passe</text><polyline points="302 57 318 57 318 118 302 118 302 57" fill="none" stroke="#c2410c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><polygon points="318,93 313,83 323,83" fill="#c2410c"/><text x="90" y="154" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">0 ≤ t &lt; αT</text><text x="278" y="154" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">αT ≤ t &lt; T</text><polyline points="185 12 185 160" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

| Intervalle | u_H | v | i_H | i_D |
| --- | --- | --- | --- | --- |
| 0 ≤ t < αT | 0 | U | i | 0 |
| αT ≤ t < T | U | 0 | 0 | i |

Dans ce tableau, u_H est la tension aux bornes de H et i le courant de la charge.

::: exemple Lire la phase de roue libre
1. **Interrupteur** : H est ouvert, donc aucun courant ne le traverse : i_H = 0.
2. **Diode** : la bobine s'oppose à la coupure du courant, qui passe alors par D : i_D = i.
3. **Tension de charge** : une diode parfaite passante a une tension nulle, donc v = 0.
4. **Interrupteur ouvert** : il supporte toute la source, car u_H + v = U à chaque instant.

:::

::: piege Croire que le courant s'annule quand H s'ouvre
La tension v est nulle, mais le courant du moteur continue : la bobine l'entretient et la diode lui offre un chemin.
:::

::: verifie
Complète, pour 0 ≤ t < αT : la diode est …… et u_H vaut …….
---
La diode est **bloquée** et u_H = **0** (interrupteur parfait fermé).
:::

## ⏱️ Le rapport cyclique, la période et la fréquence

Sur un oscilloscope, la tension v apparaît comme une suite de créneaux.

Quels nombres résument ce signal ?

::: definition Rapport cyclique
**α** est la fraction de la période pendant laquelle H est fermé : tf est la durée de fermeture et T la période. La **fréquence** f est le nombre de périodes par seconde, en hertz.
:::

$$ α = tf / T $$

$$ f = 1 / T $$

::: figure Deux périodes de 4 ms : la tension vaut 24 V pendant les 3 premières millisecondes de chacune ; la moyenne est en tirets
<svg viewBox="0 0 360 170"><title>Tension aux bornes de la charge : 24 V pendant 3 ms sur une période de 4 ms</title><polyline points="40 130 344 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 130 40 20" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="46" y="18" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">v (V)</text><text x="348" y="162" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">t (ms)</text><polyline points="40 40 145 40 145 130 180 130 180 40 285 40 285 130 320 130" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 62.5 330 62.5" fill="none" stroke="#b91c1c" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><text x="343" y="66" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">18</text><text x="92.5" y="78" font-size="10" font-weight="700" text-anchor="middle" fill="#b91c1c">moyenne</text><text x="32" y="44" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">24</text><text x="32" y="134" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">0</text><polyline points="145 130 145 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="145" y="147" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><polyline points="180 130 180 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="180" y="147" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><polyline points="285 130 285 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="285" y="147" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">7</text><polyline points="320 130 320 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="320" y="147" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">8</text><text x="92.5" y="32" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">αT</text><text x="162.5" y="122" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">bloqué</text></svg>
:::

::: exemple Lire l'oscillogramme
1. **Période** : le motif recommence au bout de T = 4 ms.
2. **Fermeture** : v = U de 0 à 3 ms, donc tf = 3 ms.
3. **Rapport cyclique** : α = 3 / 4 = **0,75**, sans unité, car c'est un quotient de durées.
4. **Fréquence** : f = 1 / 0,004 = **250 Hz**, avec T en secondes.

:::

::: piege Diviser la durée haute par la durée basse
3 / 1 = 3 ne peut pas être un rapport cyclique : α reste entre 0 et 1. Au dénominateur, on met la **période entière**.
:::

::: verifie
Un signal reste à U pendant 2 ms sur une période de 5 ms. Que valent α et f ?
---
α = 2 / 5 = **0,4** et f = 1 / 0,005 = **200 Hz**.
:::

## 📐 La tension moyenne

La charge reçoit U pendant αT, puis 0 pendant le reste de la période.

Quelle tension continue produirait la même moyenne ?

::: propriete Tension moyenne du hacheur série
La valeur moyenne de v est l'aire du créneau divisée par la période. Elle se note ⟨v⟩ ou Vmoy et se règle par α seul quand U est fixe.
:::

$$ Vmoy = α × U $$

::: exemple La moyenne du signal précédent
1. **Aire** d'une période : 24 V pendant 3 ms, puis 0 V pendant 1 ms.
2. **Moyenne** : (24 × 3) / 4 = 18 V, car on divise par la période entière.
3. **Contrôle** : α × U = 0,75 × 24 = **18 V**.
4. **Cas limites** : α = 0 donne 0 V (H toujours ouvert) et α = 1 donne U (H toujours fermé).

:::

::: piege Lire la tension maximale comme tension reçue
La tension **instantanée** atteint U à chaque créneau ; la tension **moyenne** est plus faible dès que α < 1. C'est la moyenne qu'on relie à la vitesse.
:::

::: verifie
Sous U = 12 V, avec α = 0,25, que vaut Vmoy ?
---
Vmoy = 0,25 × 12 = **3 V**.
:::

## 🏎️ L'effet du rapport cyclique sur la vitesse

Le moteur ne suit pas chaque créneau : il répond à la tension moyenne.

Comment la vitesse dépend-elle de α ?

::: propriete Vitesse du moteur alimenté par un hacheur
En régime établi, la loi de l'induit s'applique aux valeurs moyennes (la bobine idéale n'a pas de chute de tension moyenne). E' = K × n, à flux constant. Si α augmente, Vmoy augmente et la vitesse aussi.
:::

$$ E' = Vmoy − R × I $$

$$ n = (α × U − R × I) / K $$

::: figure Moteur de l'exemple : la droite bleue passe sous la droite en tirets, à cause de la chute R × I
<svg viewBox="0 0 360 190"><title>Vitesse en fonction du rapport cyclique, avec et sans la chute R × I</title><polyline points="50 150 330 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 150 50 14" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="56" y="14" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">n (tr/min)</text><text x="336" y="182" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">rapport cyclique α</text><polyline points="50 150 310 20.0" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><polyline points="93.3 150 310 41.7" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 106.7 180.0 106.7 180.0 150" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><circle cx="180.0" cy="106.7" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="180.0" y="164" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">0,5</text><text x="310" y="164" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><text x="44" y="110.66666666666666" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">600</text><text x="44" y="45.66666666666667" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">1500</text><polyline points="45 41.7 50 41.7" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="228" y="44" font-size="10" font-weight="700" text-anchor="middle" fill="#475569">R négligée</text><text x="286" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">avec R × I</text></svg>
:::

::: exemple Deux réglages du même moteur (valeurs d'illustration)
Données : U = 36 V, R = 2 Ω, courant I = 3 A constant (même couple demandé), K = 1,2 V/(tr/s).

1. **α = 1** : E' = 36 − 2 × 3 = 30 V, donc n = 30 / 1,2 = 25 tr/s = **1500 tr/min**.
2. **α = 0,5** : Vmoy = 18 V, E' = 18 − 6 = 12 V, donc n = 10 tr/s = **600 tr/min**.
3. **Bilan** : α est divisé par deux, mais la vitesse baisse davantage, car la chute R × I ne diminue pas.

:::

::: methode Choisir la bonne relation
1. Si la résistance est négligée (R = 0), alors E' = Vmoy et n est proportionnelle à α.
2. Sinon, retranche d'abord R × I, puis divise par K.
3. Vérifie l'unité de vitesse attachée à K.

:::

::: piege Écrire « α moitié, donc vitesse moitié » sans regarder R
C'est exact seulement quand la chute R × I est négligeable. Avec la résistance de l'exemple, 1500 / 2 = 750 tr/min serait faux : on a trouvé 600 tr/min.
:::

::: verifie
La résistance est négligée. Un moteur tourne à 1000 tr/min avec α = 1. À quelle vitesse tourne-t-il avec α = 0,4 ?
---
n est proportionnelle à α : n = 0,4 × 1000 = **400 tr/min**.
:::

## 🔺 La solution câblée : comparer une consigne à un triangle

Pour ouvrir et fermer le transistor, il faut un signal rectangulaire dont on peut régler α.

Comment le fabriquer avec des A.L.I. ?

::: definition Commande par comparaison
Deux A.L.I. produisent une tension **triangulaire** V3. Un troisième, en **comparateur**, la compare à une consigne continue Vref appliquée sur son entrée + (V3 sur l'entrée −). Sa sortie V4 est au niveau haut tant que Vref > V3, et le transistor, commandé par V4, conduit ; au niveau bas il est bloqué.
:::

::: figure Plus la consigne monte dans le triangle, plus le créneau V4 reste longtemps en haut
<svg viewBox="0 0 366 214"><title>La comparaison d’un triangle et d’une consigne fabrique un signal rectangulaire</title><polyline points="50 70 356 70" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 122 50 16" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 115 125 25 200 115 275 25 350 115" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 52 350 52" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="44" y="29" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">+10</text><text x="44" y="119" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">−10</text><text x="44" y="56" font-size="10" font-weight="700" text-anchor="end" fill="#b91c1c">Vref</text><text x="125" y="16" font-size="10" font-weight="700" text-anchor="middle" fill="#1d4ed8">V3 (triangle)</text><polyline points="50 155 356 155" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 180 50 128" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 135 102.5 135 102.5 175 147.5 175 147.5 135 252.5 135 252.5 175 297.5 175 297.5 135 350 135" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><text x="44" y="139" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">+15</text><text x="44" y="179" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">−15</text><text x="200" y="130" font-size="11" font-weight="700" text-anchor="middle" fill="#0f6e56">V4</text><polyline points="102.5 52 102.5 135" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><polyline points="147.5 52 147.5 135" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="5 4"/><polyline points="50 190 50 196" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="200 190 200 196" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 193 200 193" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="125" y="208" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">une période T</text></svg>
:::

Pour un triangle qui monte et descend régulièrement entre Vmin et Vmax, et une consigne comprise entre ces deux valeurs :

$$ α = (Vref − Vmin) / (Vmax − Vmin) $$

::: exemple Une consigne de 4 V (valeurs d'illustration)
1. **Triangle** : de −10 V à +10 V, soit une course de 20 V.
2. **Part sous la consigne** : de −10 V à 4 V, soit 14 V, car V4 est haut tant que V3 reste sous Vref.
3. **Rapport cyclique** : α = 14 / 20 = **0,7**.
4. **Moteur sous 24 V** : Vmoy = 0,7 × 24 = 16,8 V.

:::

Si la consigne dépasse le sommet du triangle, la comparaison ne bascule plus : V4 reste en haut et α = 1. Sous le creux, α = 0.

Sur le schéma du manuel, un commutateur à quatre positions fournit Vref et le transistor est un NPN qui met le moteur sous 24 V quand il est saturé ; la diode est aux bornes du moteur.

::: piege Appliquer α = Vref / Vmax avec un triangle symétrique
Avec Vref = 0, cette formule donne α = 0, alors que V4 est haut la moitié du temps. Mesure toujours la consigne **à partir du creux** du triangle.
:::

::: verifie
Un triangle va de −10 V à +10 V et Vref = −6 V. Que vaut α ?
---
α = (−6 + 10) / 20 = **0,2**.
:::

## 🧠 La solution programmée : la M.L.I. du microcontrôleur

Le PIC 16F876A sait fabriquer lui-même un signal rectangulaire de rapport cyclique réglable.

Comment passer du potentiomètre à ce signal ?

::: definition Modulation de largeur d'impulsion (M.L.I., en anglais PWM)
La fréquence reste fixe et on règle la **largeur** de l'impulsion haute. En MikroC, `PWM1_Init(f)` fixe la fréquence en hertz, `PWM1_Start()` démarre le module et `PWM1_Set_Duty(K)` règle le rapport cyclique par un octet K de 0 à 255. La sortie est RC2/CCP1.
:::

$$ α = K / 255 $$

::: figure De la tension de consigne au moteur : le CAN lit, le programme calcule, le module PWM commande le transistor
<svg viewBox="0 0 370 120"><title>La chaîne de la solution programmée</title><rect x="6" y="30" width="76" height="40" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="44" y="54" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">potentiomètre</text><polyline points="82 50 92 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="98,50 90,46 90,54" fill="#0f172a"/><text x="90" y="22" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Vref</text><rect x="98" y="30" width="76" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="136" y="54" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">CAN</text><polyline points="174 50 184 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="190,50 182,46 182,54" fill="#0f172a"/><text x="182" y="22" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">N</text><rect x="190" y="30" width="76" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="228" y="54" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">calcul</text><polyline points="266 50 276 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="282,50 274,46 274,54" fill="#0f172a"/><text x="274" y="22" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">K</text><rect x="282" y="30" width="76" height="40" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/><text x="320" y="54" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">module PWM</text><polyline points="320 70 320 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="320,98 316,90 324,90" fill="#0f172a"/><text x="312" y="88" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">RC2</text><text x="290" y="112" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">transistor, puis moteur</text></svg>
:::

Le C.A.N (chapitre 28) convertit Vref, de 0 à 5 V, en un nombre N de 0 à 1023. Le programme en tire les grandeurs voulues :

$$ N = Vref × 1023 / 5 $$

$$ K = N × 255 / 1023 $$

```
unsigned int N;
unsigned char K;

void main() {
  ADCON1 = 0x80;
  TRISC = 0;
  ADC_Init();
  PWM1_Init(1000);
  PWM1_Start();
  while (1) {
    N = ADC_Read(0);
    K = N * 255.0 / 1023.0;
    PWM1_Set_Duty(K);
  }
}
```

Le manuel affiche aussi la vitesse, qu'il fait varier de 0 à 3000 tr/min : n = N × 3000 / 1023. Pour l'écrire sur le LCD, on la range dans un entier `vitesse`, puis `WordToStr(vitesse, txt)` produit 5 caractères : la chaîne doit avoir 6 places (`char txt[6]`), une de plus pour la marque de fin. `ByteToStr` produit 3 caractères : 4 places.

::: exemple Tracer un tour de boucle (N = 614, soit une consigne proche de 3 V)
1. **Lecture** : `N = ADC_Read(0);` place 614 dans N.
2. **Calcul** : 614 × 255 / 1023 ≈ 153,05 ; K est un entier, il garde **153**.
3. **Rapport cyclique** : α = 153 / 255 = **0,6**.
4. **Moteur sous 24 V** : Vmoy = 0,6 × 24 = 14,4 V.

:::

Les sujets d'examen programment en MikroPascal : `N := ADC_Read(0);`, `PWM1_Init(1000);`, `PWM1_Set_Duty(K);`, avec `%` devant un nombre binaire et `$` devant un nombre hexadécimal. `byte(x)` garde la partie entière d'un réel x, et `Lcd_Chr(ligne, colonne, caractère)` écrit un seul caractère.

::: piege Ranger un résultat à virgule dans une variable entière
Si `Vref` est déclarée `unsigned int`, l'instruction `Vref = N * 5.0 / 1023.0;` perd la partie décimale : 3,75 devient 3. Déclare-la `float`, ou calcule en millivolts.
:::

::: verifie
Le CAN donne N = 409. Quelle valeur reçoit l'octet K ?
---
409 × 255 / 1023 ≈ 101,9 ; la partie entière est **101**.
:::

::: retenir
Hacheur série : H en série, D de roue libre, L de lissage ; α = tf / T ; Vmoy = α × U ; E' = Vmoy − R × I ; la vitesse croît avec α ; commande par triangle et comparateur, ou par M.L.I. avec K de 0 à 255.
:::

> 🏆 Tu sais découper une tension fixe pour faire tourner un moteur à la vitesse voulue.
