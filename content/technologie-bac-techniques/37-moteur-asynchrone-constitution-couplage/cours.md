# 🔄 Le moteur asynchrone : vitesse et couplage

> 💡 « Trois bobines immobiles, et pourtant quelque chose tourne : c'est le champ. »

Une voiture électrique ne rejette aucun gaz et roule presque sans bruit. Le manuel part de là pour étudier le **moteur asynchrone triphasé** (MAS) : de quoi il est fait, pourquoi il tourne, à quelle vitesse et comment le brancher au réseau du chapitre 36. Les puissances, puis le démarrage et la protection, sont pour les chapitres 38 et 39.

## 🧩 Un stator fixe, un rotor qui tourne

On démonte un moteur d'atelier : une carcasse à ailettes, des bobinages, un cylindre monté sur un arbre, un ventilateur.

Parmi toutes ces pièces, lesquelles tournent ?

::: definition Stator et rotor
Le **stator** est la partie fixe : il porte trois enroulements (bobines) logés dans des encoches, couplés en étoile ou en triangle. Le **rotor** est la partie tournante, solidaire de l'arbre. Le moteur étudié est dit **à cage** (on dit aussi rotor en court-circuit) : aucun fil du réseau n'arrive sur le rotor.
:::

::: figure Les enroulements sont dans la couronne fixe, le cylindre central est libre de tourner
<svg viewBox="0 0 360 220"><title>Coupe d'un moteur asynchrone : stator, rotor et arbre</title><circle cx="120" cy="110" r="90" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.5"/><circle cx="120" cy="110" r="66" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><circle cx="120.0" cy="32.0" r="11" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="120.0" y="36.0" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U</text><circle cx="187.5" cy="149.0" r="11" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="187.5" y="153.0" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V</text><circle cx="52.5" cy="149.0" r="11" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="52.5" y="153.0" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W</text><circle cx="120" cy="110" r="52" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><circle cx="160.0" cy="110.0" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="148.3" cy="138.3" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="120.0" cy="150.0" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="91.7" cy="138.3" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="80.0" cy="110.0" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="91.7" cy="81.7" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="120.0" cy="70.0" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="148.3" cy="81.7" r="5" fill="#64748b" stroke="#0f172a" stroke-width="1.5"/><circle cx="120" cy="110" r="11" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><polyline points="196 60 250 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="254" y="44" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">stator (fixe)</text><polyline points="160 90 250 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="254" y="96" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">rotor (tourne)</text><polyline points="131 112 250 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="254" y="154" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">arbre</text></svg>
:::

Sur la figure, les repères U, V, W marquent les trois enroulements du stator ; les petits ronds du rotor figurent les barres de la cage. Autour : la carcasse, deux flasques, deux roulements qui portent l'arbre, un ventilateur, la boîte à bornes et la plaque signalétique.

::: exemple Classer quatre pièces
1. **Arbre** : il transmet la rotation à la machine entraînée, il tourne.
2. **Carcasse** : elle enveloppe le stator et se fixe au bâti, elle reste immobile.
3. **Ventilateur** : il est monté sur l'arbre, il tourne avec lui.
4. **Boîte à bornes** : les fils du réseau y arrivent, elle est fixe.

:::

::: piege Croire que le rotor est branché au réseau
L'erreur est tentante : « s'il tourne, c'est qu'on l'alimente ». Pourtant seuls les enroulements du **stator** reçoivent les tensions du réseau.
:::

::: verifie
Les roulements à billes sont entre l'arbre et les flasques. À quoi servent-ils ?
---
Ils portent l'arbre du rotor et le laissent tourner par rapport aux flasques, qui sont fixes.
:::

## 🧲 Le champ magnétique tournant

On dispose trois bobines identiques à 120° l'une de l'autre, une aiguille aimantée au centre, et on les alimente en triphasé.

L'aiguille se met à tourner alors qu'aucune pièce du montage ne la pousse. Qu'est-ce qui tourne autour d'elle ?

::: figure Trois bobines immobiles créent un champ qui fait le tour de l'aiguille
<svg viewBox="0 0 320 190"><title>Trois bobines à 120 degrés autour d'une aiguille aimantée</title><circle cx="150" cy="110" r="45" fill="#f1f5f9" stroke="#0f172a" stroke-width="1"/><rect x="128.0" y="35.0" width="44" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" transform="rotate(0 150.0 44.0)"/><rect x="185.2" y="134.0" width="44" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" transform="rotate(120 207.2 143.0)"/><rect x="70.8" y="134.0" width="44" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" transform="rotate(240 92.8 143.0)"/><text x="150" y="20" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">bobine 1</text><text x="250" y="160" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">bobine 2</text><text x="52" y="160" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">bobine 3</text><polygon points="180 93 152 116 148 104" fill="#b91c1c"/><polygon points="120 127 148 104 152 116" fill="#94a3b8"/><circle cx="150" cy="110" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><path d="M 162 70 A 42 42 0 0 1 191 101" fill="none" stroke="#1d4ed8" stroke-width="2"/><polygon points="191 103 185 95 193 93" fill="#1d4ed8"/><text x="206" y="78" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">120° entre les axes</text></svg>
:::

::: propriete Champ tournant
Trois bobines décalées de 120°, alimentées par un réseau triphasé, créent un **champ magnétique tournant**. Sa vitesse est la **vitesse de synchronisme** ns :
:::

$$ ns = f / p $$

f est la fréquence du réseau (50 Hz), p le **nombre de paires de pôles** du stator (le nombre de pôles est 2p), et ns s'obtient en **tours par seconde**. En tours par minute, on multiplie par 60.

L'**aiguille** tourne à la même vitesse que le champ : sa rotation est **synchrone**. Remplacée par un **disque** en aluminium ou en cuivre, elle laisse place à un objet qui tourne dans le même sens, mais un peu moins vite que le champ : la rotation est **asynchrone**. Dans le moteur, le rotor tient la place du disque.

| Pôles 2p | Paires p | ns (tr/min) |
|---|---|---|
| 2 (bipolaire) | 1 | 3000 |
| 4 (tétrapolaire) | 2 | 1500 |
| 6 (hexapolaire) | 3 | 1000 |
| 8 (octopolaire) | 4 | 750 |

::: exemple La vitesse du champ d'un moteur à 4 pôles
1. **Paires** : 4 pôles font p = 2, car les pôles vont par deux.
2. **En tours par seconde** : ns = 50 / 2 = 25 tr/s, avec le réseau à 50 Hz.
3. **En tours par minute** : 25 × 60 = **1500 tr/min**, car une minute compte 60 s.

:::

::: piege Mettre le nombre de pôles à la place de p
La formule veut des **paires**. Avec 4 pôles, diviser 50 par 4 donne une vitesse deux fois trop faible.
:::

::: verifie
Calculer la vitesse de synchronisme, en tr/min, d'un moteur à 6 pôles sur 50 Hz.
---
p = 3 ; ns = 50/3 tr/s, soit 50 × 60 / 3 = **1000 tr/min**.
:::

## 🐢 Le glissement

Le champ d'un moteur à 4 pôles fait 1500 tr/min ; son rotor, mesuré au tachymètre, n'en fait que 1410.

Comment chiffrer ce retard ?

::: definition Glissement
Le **glissement** g compare la vitesse n du rotor à la vitesse de synchronisme ns (n et ns dans la même unité) :
:::

$$ g = (ns − n) / ns = 1 − n / ns $$

g n'a pas d'unité ; on l'exprime souvent en pourcentage. Avec les vitesses angulaires Ω = 2πn et Ωs = 2πns (n et ns en tr/s, Ω en rad/s), g = (Ωs − Ω) / Ωs.

::: figure L'écart entre les deux barres est le retard du rotor sur le champ
<svg viewBox="0 0 360 150"><title>Le rotor tourne un peu moins vite que le champ</title><polyline points="30 120 340 120" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="138" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="30" y="40" width="300" height="22" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="34" y="55" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">champ : ns = 1500 tr/min</text><rect x="30" y="80" width="282" height="22" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="34" y="95" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">rotor : n = 1410 tr/min</text><polyline points="312 34 312 108" fill="none" stroke="#b91c1c" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="3 3"/><polyline points="330 34 330 108" fill="none" stroke="#b91c1c" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="3 3"/><polyline points="312 30 330 30" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="321" y="22" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">ns − n</text></svg>
:::

::: exemple Le glissement, puis le chemin inverse
1. **Écart** : ns − n = 1500 − 1410 = 90 tr/min, le retard du rotor.
2. **Rapport** : g = 90 / 1500 = 0,06, car on compare ce retard à la vitesse du champ.
3. **Pourcentage** : g = **6 %**.
4. **Retour** : n = ns × (1 − g) = 1500 × 0,94 = 1410 tr/min.

:::

::: propriete Démarrage et fonctionnement à vide
**Au démarrage**, le rotor est immobile : n = 0, donc **g = 1**. **À vide** (arbre sans charge), n est presque égale à ns : **g ≈ 0**. En marche, le glissement reste entre ces deux valeurs.
:::

Pour trouver p à partir de la vitesse indiquée sur un moteur en charge normale, on prend la vitesse de synchronisme **juste au-dessus** : 1410 tr/min conduit à 1500 tr/min, donc p = 2.

::: piege Diviser par la vitesse du rotor
Le dénominateur est ns, pas n : 90 / 1410 n'est pas le glissement.
:::

::: verifie
Un moteur à 2 pôles sur 50 Hz a un glissement de 4 %. Quelle est sa vitesse ?
---
ns = 3000 tr/min, donc n = 3000 × (1 − 0,04) = **2880 tr/min**.
:::

## 🔁 Inverser le sens de rotation

Une voiture électrique doit avancer et reculer avec le même moteur.

Que changer au branchement pour que le rotor tourne dans l'autre sens ?

::: methode Permuter deux phases
1. **Couper** l'alimentation et isoler le moteur du réseau.
2. **Permuter deux** fils de phase quelconques parmi trois ; le troisième reste en place.
3. **Remettre** sous tension : le champ tourne en sens contraire, et le rotor le suit.

:::

::: figure Seuls les fils L2 et L3 ont échangé leurs bornes
<svg viewBox="0 0 340 165"><title>Permuter L2 et L3 inverse le sens de rotation</title><text x="80" y="16" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Sens 1</text><rect x="10" y="56" width="140" height="96" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><circle cx="35" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="22" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U1</text><circle cx="80" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="67" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V1</text><circle cx="125" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="112" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W1</text><circle cx="35" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="35" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W2</text><circle cx="80" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="80" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U2</text><circle cx="125" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="125" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V2</text><rect x="30" y="122" width="100" height="8" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="35" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="35" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="80" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="80" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="125" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="125" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><polyline points="35 38 35 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="35" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L1</text><polyline points="80 38 80 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="80" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L2</text><polyline points="125 38 125 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="125" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L3</text><text x="260" y="16" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Sens inversé</text><rect x="190" y="56" width="140" height="96" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><circle cx="215" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="202" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U1</text><circle cx="260" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="247" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V1</text><circle cx="305" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="292" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W1</text><circle cx="215" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="215" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W2</text><circle cx="260" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="260" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U2</text><circle cx="305" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="305" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V2</text><rect x="210" y="122" width="100" height="8" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="215" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="215" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="260" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="260" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="305" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="305" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><polyline points="215 38 215 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="215" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L1</text><polyline points="260 38 260 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="260" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L3</text><polyline points="305 38 305 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="305" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L2</text></svg>
:::

::: exemple Inverser un tapis qui part du mauvais côté
1. **Repérer** le branchement : L1 sur U1, L2 sur V1, L3 sur W1.
2. **Échanger** par exemple L2 et L3 : L3 sur V1, L2 sur W1, ce qui suffit.
3. **Garder** les barrettes : le couplage ne décide pas du sens.

:::

::: piege Faire « tourner » les trois fils
Décaler les trois fils à la fois (L1 vers V1, L2 vers W1, L3 vers U1) conserve l'ordre des phases : le moteur tourne comme avant.
:::

::: verifie
On échange seulement les fils L1 et L3. Que fait le rotor ?
---
Deux phases sont permutées : le champ, donc le rotor, tourne dans l'**autre sens**.
:::

## 🏷️ La plaque signalétique

Sur la carcasse, une petite plaque porte une série de nombres sans phrase.

Que dit chacun d'eux sur le moteur ?

::: figure Les tensions et les courants vont par paires, dans le même ordre
<svg viewBox="0 0 360 150"><title>Plaque signalétique d'un moteur</title><rect x="10" y="10" width="340" height="130" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><text x="180" y="30" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Moteur asynchrone triphasé 3~</text><polyline points="10 40 350 40" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><text x="20" y="58" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Tensions</text><text x="90" y="58" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">230 V / 400 V</text><text x="20" y="78" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Courants</text><text x="90" y="78" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">16,3 A / 9,4 A</text><text x="20" y="98" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Fréquence</text><text x="90" y="98" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">50 Hz</text><text x="20" y="118" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Vitesse</text><text x="90" y="118" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">1410 tr/min</text><text x="205" y="58" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">cos φ</text><text x="280" y="58" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">0,94</text><text x="205" y="78" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Puissance</text><text x="280" y="78" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">4760 W</text></svg>
:::

::: definition Indications de la plaque
Elle donne les valeurs **nominales** (fonctionnement normal prévu par le constructeur) : les deux **tensions**, les deux **courants** en ligne, la **fréquence**, la **vitesse** de rotation n, la **puissance utile** (mécanique, fournie par l'arbre, en W ou kW) et le facteur de puissance **cos φ**. Certaines ajoutent le rendement, l'indice de protection IP ou le type.
:::

::: exemple Lire la plaque de la figure
1. **Tensions 230 V / 400 V** : la plus petite est celle qu'un enroulement supporte.
2. **Courants 16,3 A / 9,4 A** : le premier va avec 230 V (triangle), le second avec 400 V (étoile).
3. **1410 tr/min** : c'est la vitesse du rotor, pas celle du champ (1500 tr/min).
4. **4760 W** : puissance utile nominale, disponible sur l'arbre.

:::

::: piege Prendre la vitesse de la plaque pour ns
La plaque indique n, un peu inférieure à ns. C'est ce petit écart qui rend g différent de zéro.
:::

::: verifie
Une plaque porte « 955 tr/min » et « 50 Hz ». Quelle est la vitesse de synchronisme ?
---
La vitesse de synchronisme juste au-dessus est **1000 tr/min** (6 pôles).
:::

## 🔺 Choisir le couplage selon le réseau

Un moteur marqué 230 V / 400 V arrive dans un atelier alimenté en 230 V / 400 V.

Étoile ou triangle ?

Chaque enroulement supporte une tension précise : **la plus petite** des deux de la plaque. En étoile il reçoit la tension **simple** V du réseau, en triangle la tension **composée** U (chapitre 36).

::: methode Deux comparaisons
1. **Lire** la tension d'un enroulement : la plus petite valeur de la plaque.
2. **Lire** les deux tensions du réseau : simple V et composée U = √3 × V.
3. Si l'enroulement supporte **U**, coupler en **triangle** ; s'il supporte **V**, coupler en **étoile**.

:::

::: exemple Le moteur 230 V / 400 V sur le réseau 230 V / 400 V
1. **Enroulement** : 230 V, la plus petite valeur de la plaque.
2. **Réseau** : tension simple 230 V, tension composée 400 V.
3. **Choix** : l'enroulement veut la tension simple, donc **étoile**. En triangle, il recevrait 400 V, √3 fois trop.

:::

::: piege Lire la tension la plus grande comme celle d'un enroulement
Brancher ce moteur en triangle « parce que la plaque dit 400 » détruit les enroulements : ils ne supportent que 230 V.
:::

::: verifie
Un moteur 400 V / 690 V doit fonctionner sur le réseau 230 V / 400 V. Quel couplage ?
---
L'enroulement supporte 400 V, qui est la tension composée du réseau : **triangle**.
:::

## 🔌 La plaque à bornes, les barrettes et les courants

Sous le couvercle, six bornes et trois petites lames de cuivre.

Comment les placer pour obtenir le couplage choisi ?

Les trois enroulements vont de U1 à U2, de V1 à V2 et de W1 à W2. La rangée du haut porte U1, V1, W1, où arrivent L1, L2, L3 ; la rangée du bas porte, dans l'ordre, W2, U2, V2.

::: figure Une barrette horizontale réunit les fins d'enroulement, trois verticales ferment le triangle
<svg viewBox="0 0 340 165"><title>Barrettes de la plaque à bornes en étoile et en triangle</title><text x="80" y="16" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Étoile</text><rect x="10" y="56" width="140" height="96" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><circle cx="35" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="22" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U1</text><circle cx="80" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="67" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V1</text><circle cx="125" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="112" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W1</text><circle cx="35" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="35" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W2</text><circle cx="80" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="80" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U2</text><circle cx="125" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="125" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V2</text><rect x="30" y="122" width="100" height="8" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="35" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="35" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="80" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="80" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="125" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="125" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><polyline points="35 38 35 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="35" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L1</text><polyline points="80 38 80 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="80" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L2</text><polyline points="125 38 125 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="125" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L3</text><text x="260" y="16" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Triangle</text><rect x="190" y="56" width="140" height="96" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><circle cx="215" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="202" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U1</text><circle cx="260" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="247" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V1</text><circle cx="305" cy="86" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="292" y="82" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W1</text><circle cx="215" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="215" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">W2</text><circle cx="260" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="260" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">U2</text><circle cx="305" cy="126" r="6" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="305" y="146" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">V2</text><rect x="211" y="81" width="8" height="50" fill="#b45309" stroke="#0f172a" stroke-width="1"/><rect x="256" y="81" width="8" height="50" fill="#b45309" stroke="#0f172a" stroke-width="1"/><rect x="301" y="81" width="8" height="50" fill="#b45309" stroke="#0f172a" stroke-width="1"/><circle cx="215" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="215" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="260" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="260" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="305" cy="86" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="305" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><polyline points="215 38 215 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="215" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L1</text><polyline points="260 38 260 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="260" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L2</text><polyline points="305 38 305 80" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><text x="305" y="34" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">L3</text></svg>
:::

Avec ce décalage des bornes du bas, les barrettes verticales relient U1 à W2, V1 à U2 et W1 à V2 : les enroulements se suivent en triangle.

| Couplage | Barrettes | Tension d'un enroulement | Courants |
|---|---|---|---|
| Étoile | W2, U2, V2 reliées ensemble | V (simple) | I = J |
| Triangle | U1-W2, V1-U2, W1-V2 | U (composée) | I = √3 × J |

I est le courant **de ligne** (dans un fil du réseau), J le courant **dans un enroulement**.

::: exemple Les courants de la plaque 16,3 A / 9,4 A
1. **Étoile** (réseau 230 V / 400 V) : I = 9,4 A, et J = I = 9,4 A.
2. **Triangle** (réseau 133 V / 230 V) : I = 16,3 A, et J = 16,3 / √3 ≈ 9,4 A.
3. **Conclure** : l'enroulement est parcouru par le même courant dans les deux cas.

:::

::: piege Poser les barrettes en biais ou mélanger les deux dessins
En étoile, il n'y a qu'une liaison, en bas. Ajouter des barrettes verticales à une barrette horizontale mettrait les phases en court-circuit.
:::

::: verifie
Un moteur en triangle absorbe en ligne I = 12 A. Quel courant traverse un enroulement ?
---
J = I / √3 = 12 / √3 ≈ **6,93 A**.
:::

::: retenir
ns = f/p (tr/s) ; g = (ns − n)/ns ; inversion par permutation de deux phases ; un enroulement supporte la plus petite tension de la plaque.
:::

> 🏆 Tu sais lire la plaque d'un moteur, trouver sa vitesse et le brancher sans le griller.
