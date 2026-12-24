# 🚦 Le moteur asynchrone : démarrer et protéger

> 💡 « Un moteur ne se lance pas en douceur de lui-même : c'est au câblage d'y veiller. »

Une station de lavage de voitures compte cinq moteurs asynchrones triphasés : l'un avance et recule le portique, un autre monte et descend le rouleau horizontal, un troisième fait tourner les rouleaux, deux entraînent les brosses des jantes. Comment les mettre en marche, les arrêter et les protéger ? Le couplage et le glissement sont au chapitre 37, les puissances au chapitre 38.

## ⚡ La pointe de courant au démarrage

À l'instant où l'on alimente un moteur, son rotor est immobile. L'ampèremètre monte alors bien au-dessus de sa valeur habituelle, puis redescend.

Faut-il laisser faire ?

::: definition Démarrage direct et courant de démarrage
Dans le **démarrage direct**, le stator est branché directement sur le réseau, sous sa tension normale. Le courant absorbé à l'instant de la mise sous tension est le **courant de démarrage** Id. Il vaut plusieurs fois le **courant nominal** In inscrit sur la plaque, et il diminue à mesure que le rotor prend de la vitesse.
:::

::: figure La courbe pleine démarre haut ; la courbe en pointillés est celle d'un autre procédé, vu plus loin
<svg viewBox="0 0 350 205"><title>Courant absorbé au démarrage en fonction de la vitesse, direct et étoile-triangle</title><polyline points="50 20 50 180 330 180" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 30.0 180.0 40.5 232.0 58.5 271.0 90.0 291.8 126.0 310.0 168.0" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 130.0 180.0 133.5 232.0 139.5 271.0 150.0 271.0 90.0" fill="none" stroke="#b91c1c" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="46 30 50 30" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="46 130.0 50 130.0" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="42" y="34" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Id</text><text x="42" y="134.0" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">Id/3</text><text x="36" y="18" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">I</text><text x="336" y="196" font-size="12" font-weight="700" text-anchor="end" fill="#0f172a">n</text><text x="310" y="196" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">ns</text><text x="50" y="196" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><text x="165" y="62" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">direct</text><text x="150" y="112" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">étoile puis triangle</text></svg>
:::

::: exemple Comparer le démarrage au régime nominal (valeurs d'illustration)
1. **Données** : In = 5 A et Id = 6 × In, rapport lu dans un catalogue fictif.
2. **Calcul** : Id = 6 × 5 = 30 A, car le rapport Id/In se multiplie par In.
3. **Lecture** : pendant un court instant, la ligne porte six fois son courant habituel.

:::

Ce courant fort échauffe les conducteurs et peut perturber le réseau. Le démarrage direct reste le plus simple : on l'adopte quand l'appel de courant est acceptable, en particulier pour un petit moteur.

::: piege Prendre le courant de démarrage pour une panne
Une pointe brève à la mise sous tension est normale. C'est un courant trop fort **qui dure** qui doit faire réagir la protection.
:::

::: verifie
Un moteur a In = 4 A et Id/In = 7. Quel courant absorbe-t-il au démarrage direct ?
---
Id = 7 × 4 = **28 A**.
:::

## 🧰 Les appareils de commande et de protection

Entre la prise triphasée et le moteur, le manuel place trois appareils à la suite.

Que fait chacun d'eux ?

| Repère | Appareil | Rôle |
|---|---|---|
| Q | sectionneur porte-fusibles | isoler l'installation pour intervenir ; ses fusibles coupent les courts-circuits |
| KM | contacteur | établir et couper le courant du moteur à distance, commandé par sa bobine A1-A2 |
| F | relais thermique | détecter les surcharges lentes et ouvrir le circuit de commande |

Le **sectionneur** se manœuvre à vide, moteur arrêté. Le relais thermique ne coupe pas lui-même les fils du moteur : ses contacts, dans la commande, font retomber le contacteur.

::: definition Contacts et repères
Un contact **NO** (normalement ouvert, à fermeture) est ouvert au repos ; un contact **NF** (normalement fermé, à ouverture) est fermé au repos. Sur un contacteur, les **pôles** de puissance sont numérotés 1-2, 3-4, 5-6 ; un contact auxiliaire NO porte 13-14, un contact NF 61-62. Le relais thermique porte un contact NF 95-96 et un contact NO 97-98.
:::

::: figure La puissance descend du réseau au moteur en traversant les trois appareils
<svg viewBox="0 0 310 270"><title>Circuit de puissance d'un démarrage direct à un seul sens de marche</title><text x="60" y="16" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L1</text><polyline points="60 22 60 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 70 60 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 125 60 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 180 60 205" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="90" y="16" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L2</text><polyline points="90 22 90 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 70 90 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 125 90 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 180 90 205" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="120" y="16" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L3</text><polyline points="120 22 120 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 70 120 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 125 120 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 180 120 205" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="45" y="40" width="90" height="30" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><rect x="45" y="95" width="90" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><rect x="45" y="150" width="90" height="30" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="59" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Q</text><text x="90" y="114" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">KM1</text><text x="90" y="169" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">F1</text><rect x="45" y="205" width="90" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="229" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">M 3~</text><text x="148" y="59" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">sectionneur porte-fusibles</text><text x="148" y="114" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">contacteur</text><text x="148" y="169" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">relais thermique</text><text x="148" y="229" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">moteur</text></svg>
:::

Deux familles de fusibles sont citées par le manuel : le type **aM** (accompagnement moteur) résiste aux courants de démarrage et protège les moteurs ; le type **gG** sert à la protection générale des installations. Un autre appareil, le **disjoncteur magnétothermique**, réunit un déclencheur thermique (surcharges) et un déclencheur magnétique (courts-circuits).

::: exemple Attribuer trois incidents à trois appareils
1. **Deux fils de phase se touchent** : courant énorme et brutal, les **fusibles** fondent.
2. **La machine force pendant plusieurs minutes** : le courant reste un peu trop fort, le **relais thermique** déclenche.
3. **Un technicien change une courroie** : il ouvre le **sectionneur**, moteur arrêté, pour isoler l'installation.

:::

La carcasse du moteur est reliée à la **terre** : si un isolant cède, le courant de défaut s'évacue et la personne qui touche la carcasse est protégée.

::: piege Compter sur le relais thermique contre un court-circuit
Le relais thermique réagit à une surcharge qui dure, grâce à l'échauffement. Contre un court-circuit, ce sont les fusibles (ou le déclencheur magnétique) qui agissent.
:::

::: verifie
Quel contact du relais thermique, 95-96 ou 97-98, peut allumer un voyant « défaut moteur » ?
---
Le **97-98**, ouvert au repos, se ferme quand le relais déclenche.
:::

## ▶️ Démarrage direct à un sens : marche, arrêt, auto-maintien

On appuie sur « marche », puis on lâche le bouton. Le moteur doit continuer à tourner.

Comment la bobine reste-t-elle alimentée ?

::: definition Auto-maintien
Un contact NO 13-14 du contacteur est placé **en parallèle** avec le bouton « marche » S2. Une fois la bobine alimentée, ce contact se ferme et l'alimente à la place du bouton relâché : c'est l'**auto-maintien** (ou auto-alimentation).
:::

Les contacts d'arrêt sont des NF placés **en série** : le relais thermique F1 (95-96), l'arrêt d'urgence S0 et le bouton d'arrêt S1. La commande est alimentée à part ; sur la maquette du manuel, un transformateur 400 V / 24 V fournit cette tension.

::: figure Les contacts à ouverture sont en série, le contact 13-14 encadre le bouton marche
<svg viewBox="0 0 270 280"><title>Circuit de commande d'un démarrage direct à un sens avec auto-maintien</title><polyline points="30 20 110 20 110 30" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="14" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">phase (après protection)</text><polyline points="110 30 110 39 117 39" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 52 119 36" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 52 110 60" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 60 110 68" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 68 110 77 117 77" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 90 119 74" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 90 110 98" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 98 110 106" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 106 110 115 117 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 128 119 112" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 128 110 136" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 136 110 150 110 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="110" cy="150" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="110 160 110 169" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="101 169 110 182" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 182 110 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 190 110 204" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="110" cy="204" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="110 150 185 150 185 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="185 160 185 169" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="176 169 185 182" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="185 182 185 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="185 190 185 204 110 204" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 204 110 214" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 214 110 220" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="94" y="220" width="32" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><polyline points="110 238 110 244" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 244 110 258 30 258" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="272" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">retour</text><text x="90" y="49" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">F1 95-96</text><text x="90" y="87" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S0 arrêt d'urgence</text><text x="90" y="125" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S1 arrêt</text><text x="90" y="179" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S2 marche</text><text x="90" y="233" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">KM1 A1-A2</text><text x="195" y="179" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">KM1 13-14</text></svg>
:::

::: exemple Suivre la commande pas à pas
1. **Appui sur S2** : le chemin passe par F1, S0, S1 et S2, la bobine KM1 est alimentée.
2. **Le contacteur colle** : ses pôles alimentent le moteur et son contact 13-14 se ferme.
3. **S2 relâché** : le courant passe par le contact 13-14, la bobine reste alimentée.
4. **Appui sur S1** : le chemin est coupé, la bobine retombe, le contact 13-14 se rouvre.
5. **S1 relâché** : rien ne redémarre, car S2 et le 13-14 sont ouverts.

:::

::: piege Mettre le contact d'auto-maintien en série avec S2
En série, le contact ouvert au repos empêche la bobine d'être alimentée : le moteur ne démarre jamais.
:::

::: verifie
Pourquoi le bouton d'arrêt S1 est-il un contact NF et non NO ?
---
Au repos il laisse passer le courant ; l'appui **ouvre** le chemin. Un fil coupé arrête aussi le moteur, au lieu d'empêcher l'arrêt.
:::

## ↔️ Démarrage direct à deux sens de marche

Le portique doit avancer puis reculer avec le même moteur.

Comment câbler deux sens sans jamais se tromper ?

Le moteur tourne dans l'autre sens quand on **permute deux phases** (chapitre 37). On utilise donc **deux contacteurs**, KM1 et KM2 : KM2 amène au moteur les mêmes trois phases avec deux d'entre elles croisées.

::: figure En sortie de KM2, les phases des bornes V1 et W1 sont échangées
<svg viewBox="0 0 280 285"><title>Circuit de puissance à deux sens de marche : deux contacteurs, deux phases croisées</title><text x="60" y="14" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L1</text><polyline points="60 20 60 35" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 65 60 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="90" y="14" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L2</text><polyline points="90 20 90 35" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 65 90 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="120" y="14" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L3</text><polyline points="120 20 120 35" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 65 120 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="45" y="35" width="90" height="30" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="54" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Q</text><circle cx="60" cy="74" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="60 74 190 74 190 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="90" cy="82" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="90 82 220 82 220 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="120" cy="90" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="120 90 250 90 250 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="45" y="100" width="90" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><rect x="175" y="100" width="90" height="30" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="119" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">KM1</text><text x="220" y="119" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">KM2</text><polyline points="135 115 175 115" fill="none" stroke="#0f172a" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="155" y="110" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">∇</text><polyline points="60 130 60 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 130 90 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 130 120 190" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="190 130 190 142 60 142" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="60" cy="142" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="220 130 220 154 120 154" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="120" cy="154" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="250 130 250 166 90 166" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="90" cy="166" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><rect x="45" y="190" width="90" height="30" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="209" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">F1</text><polyline points="60 220 60 238" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 220 90 238" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 220 120 238" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="45" y="238" width="90" height="40" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="262" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">M 3~</text><text x="48" y="234" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">U1</text><text x="84" y="234" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">V1</text><text x="126" y="234" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">W1</text></svg>
:::

KM1 et KM2 fermés ensemble relieraient deux phases du réseau : c'est un **court-circuit**. Il faut un **verrouillage**.

::: definition Verrouillages
Le **verrouillage électrique** place dans la branche de chaque bobine un contact NF de l'autre contacteur (61-62) : KM1 collé, la branche de KM2 est ouverte. Le **verrouillage mécanique**, noté ∇, empêche physiquement les deux contacteurs de coller en même temps.
:::

::: figure Chaque branche porte son auto-maintien et le contact NF de l'autre contacteur
<svg viewBox="0 0 330 310"><title>Circuit de commande à deux sens de marche avec verrouillage électrique</title><polyline points="30 16 160 16" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="11" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">phase</text><polyline points="100 16 100 24" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 24 100 33 107 33" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 46 109 30" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 46 100 54" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 54 100 62" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 62 100 71 107 71" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 84 109 68" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 84 100 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 92 100 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 100 100 109 107 109" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 122 109 106" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 122 100 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 130 100 142" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="100" cy="142" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="65 142 260 142" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 142 65 154" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 154 65 163" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="56 163 65 176" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 176 65 184" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 142 110 154" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 154 110 163" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="101 163 110 176" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="110 176 110 184" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 184 65 198 110 198 110 184" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="65" cy="198" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="65 198 65 208" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 208 65 217 72 217" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 230 74 214" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 230 65 238" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 238 65 246" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 246 65 252" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="49" y="252" width="32" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><polyline points="65 270 65 276" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="65 276 65 290" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="52" y="173" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S2</text><text x="120" y="173" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM1 13-14</text><text x="51" y="227" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">KM2 61-62</text><text x="45" y="265" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">KM1</text><polyline points="215 142 215 154" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 154 215 163" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="206 163 215 176" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 176 215 184" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="260 142 260 154" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="260 154 260 163" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="251 163 260 176" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="260 176 260 184" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 184 215 198 260 198 260 184" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="215" cy="198" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="215 198 215 208" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 208 215 217 222 217" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 230 224 214" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 230 215 238" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 238 215 246" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 246 215 252" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="199" y="252" width="32" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><polyline points="215 270 215 276" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="215 276 215 290" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="202" y="173" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S3</text><text x="270" y="173" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM2 13-14</text><text x="201" y="227" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">KM1 61-62</text><text x="195" y="265" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">KM2</text><polyline points="30 290 260 290" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="304" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">retour</text><text x="80" y="43" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">F1</text><text x="80" y="81" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S0</text><text x="80" y="119" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S1</text></svg>
:::

::: exemple Passer du sens 1 au sens 2
1. **S2 appuyé** : KM1 colle, son 13-14 le maintient, son 61-62 ouvre la branche de KM2.
2. **S3 appuyé pendant ce temps** : rien ne se passe, la branche de KM2 est ouverte.
3. **S1 appuyé** : KM1 retombe, son 61-62 se referme.
4. **S3 appuyé** : KM2 colle, le moteur tourne dans l'autre sens.

:::

::: piege Croire que les deux verrouillages font double emploi
Un contact électrique peut rester soudé, une pièce mécanique peut s'user : les deux protections se complètent contre le court-circuit.
:::

::: verifie
Dans la branche de la bobine KM2, quel contact de KM1 trouve-t-on ?
---
Un contact **NF** de KM1, repéré 61-62.
:::

## ⭐ Démarrer en étoile, continuer en triangle

Un moteur puissant appelle un courant trop fort en démarrage direct.

Comment réduire la pointe sans changer de moteur ?

::: definition Démarrage étoile-triangle
Premier temps : les enroulements sont couplés en **étoile** et reçoivent chacun la **tension simple** V, réduite. Second temps : on supprime l'étoile et on couple en **triangle** ; chaque enroulement reçoit la **tension composée** U, sa tension normale.
:::

::: propriete Condition et résultat
Le procédé n'est possible que si le moteur doit fonctionner **en triangle** sur le réseau, c'est-à-dire que chaque enroulement supporte U (moteur 400 V / 690 V sur le réseau 230 V / 400 V), et que les six extrémités des enroulements sont accessibles. Au démarrage en étoile, le courant de ligne **et** le couple sont **divisés par 3** par rapport au démarrage direct en triangle.
:::

Le couple réduit impose que la machine soit peu chargée au lancement : le couple de démarrage en étoile doit rester supérieur au couple résistant. Sur les courbes du manuel, on bascule en triangle quand la vitesse approche 0,85 ns.

::: exemple Un moteur 400 V / 690 V sur le réseau 230 V / 400 V (valeurs d'illustration)
1. **Condition** : l'enroulement supporte 400 V = U, le triangle est le couplage normal.
2. **Démarrage direct** : on donne Id = 72 A et un couple de démarrage de 45 N·m.
3. **En étoile** : Id = 72 / 3 = 24 A, car le courant de ligne est divisé par 3.
4. **Couple** : 45 / 3 = 15 N·m, à comparer au couple résistant au lancement.

:::

::: piege Appliquer le procédé à un moteur 230 V / 400 V sur le même réseau
Ce moteur doit rester en étoile sur 230 V / 400 V. Le basculer en triangle enverrait 400 V sur des enroulements prévus pour 230 V.
:::

::: verifie
Un moteur absorbe 54 A en démarrage direct triangle. Et en étoile ?
---
54 / 3 = **18 A**.
:::

## 🔀 Les circuits du démarrage étoile-triangle

Six extrémités de fils, trois contacteurs et une temporisation.

Qui ferme quoi, et dans quel ordre ?

**KM1** est le contacteur de ligne, **KM3** réalise l'étoile en réunissant W2, U2 et V2, **KM2** réalise le triangle. KM2 doit relier **U1 à W2, V1 à U2 et W1 à V2**. Sur ce montage, la protection est assurée par un disjoncteur magnétothermique Q.

::: figure KM3 réunit les fins d'enroulement ; KM2 relie chaque début à la fin d'un autre enroulement
<svg viewBox="0 0 345 310"><title>Circuit de puissance étoile-triangle : contacteur de ligne, contacteur triangle, contacteur étoile</title><text x="60" y="14" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L1</text><polyline points="60 20 60 32" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 58 60 72" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 98 60 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="90" y="14" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L2</text><polyline points="90 20 90 32" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 58 90 72" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 98 90 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="120" y="14" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">L3</text><polyline points="120 20 120 32" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 58 120 72" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 98 120 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="45" y="32" width="90" height="26" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="50" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">Q</text><rect x="45" y="72" width="90" height="26" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="90" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">KM1</text><circle cx="60" cy="108" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="60 108 220 108 220 162" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="90" cy="117" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="90 117 250 117 250 162" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="120" cy="126" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="120 126 280 126 280 162" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="45" y="150" width="90" height="50" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="180" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">M 3~</text><text x="60" y="163" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">U1</text><text x="90" y="163" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">V1</text><text x="120" y="163" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">W1</text><text x="60" y="195" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">W2</text><text x="90" y="195" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">U2</text><text x="120" y="195" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">V2</text><polyline points="60 200 60 262" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 200 90 262" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 200 120 262" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="205" y="162" width="90" height="26" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="250" y="180" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">KM2</text><polyline points="220 188 220 214 60 214" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="60" cy="214" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="250 188 250 226 90 226" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="90" cy="226" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="280 188 280 238 120 238" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="120" cy="238" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><rect x="45" y="262" width="90" height="26" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="90" y="280" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">KM3</text><polyline points="60 288 60 300" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="90 288 90 300" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="120 288 120 300" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="60 300 120 300" fill="none" stroke="#0f172a" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="90" cy="300" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><text x="205" y="280" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">KM3 : couplage étoile</text><text x="250" y="154" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">triangle</text></svg>
:::

KM2 et KM3 fermés ensemble court-circuiteraient le réseau : ils sont verrouillés, électriquement (contacts 61-62) et mécaniquement. La **temporisation** de KM1 retarde le basculement : un contact temporisé NF 55-56 s'ouvre, un contact temporisé NO 67-68 se ferme, après la durée réglée.

::: figure La branche étoile part après S2, la branche triangle attend le contact temporisé
<svg viewBox="0 0 290 356"><title>Circuit de commande étoile-triangle avec contacts temporisés du contacteur de ligne</title><polyline points="30 16 180 16" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="11" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">phase</text><polyline points="100 16 100 24" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 24 100 33 107 33" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 46 109 30" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 46 100 54" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 54 100 62" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 62 100 71 107 71" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 84 109 68" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 84 100 92" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 92 100 104" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="80" y="43" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S0</text><text x="80" y="81" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S1</text><circle cx="100" cy="104" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="100 104 100 112" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 112 100 121" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="91 121 100 134" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 134 100 142" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="86" y="131" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">S2</text><polyline points="100 104 180 104 180 112" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="180 112 180 121" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="171 121 180 134" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="180 134 180 142" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="192" y="131" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM1 13-14</text><circle cx="100" cy="156" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="100 142 100 156" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 156 100 164" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 164 100 173" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="91 173 100 186" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="100 186 100 194" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="112" y="183" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM3 13-14</text><polyline points="100 194 100 206 180 206" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="180 142 180 206" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="180" cy="206" r="3" fill="#0f172a" stroke="#0f172a" stroke-width="1"/><polyline points="100 156 40 156 40 206 40 214" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 214 40 223 47 223" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 236 49 220" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 236 40 244" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 244 40 252" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 252 40 261 47 261" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 274 49 258" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 274 40 282" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 282 40 292" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 292 40 298" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="24" y="298" width="32" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><polyline points="40 316 40 322" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="40 322 40 336" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="48" y="232" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM1 55-56</text><text x="48" y="270" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM2 61-62</text><text x="40" y="350" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">KM3</text><polyline points="180 206 150 206 150 214" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 214 150 223" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="141 223 150 236" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 236 150 244" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 244 150 252" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 252 150 261 157 261" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 274 159 258" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 274 150 282" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 282 150 292" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 292 150 298" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="134" y="298" width="32" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><polyline points="150 316 150 322" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="150 322 150 336" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="158" y="232" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM1 67-68</text><text x="158" y="270" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">KM3 61-62</text><text x="150" y="350" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">KM2</text><polyline points="180 206 250 206 250 292" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 292 250 298" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="234" y="298" width="32" height="18" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><polyline points="250 316 250 322" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 322 250 336" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="250" y="350" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">KM1</text><polyline points="30 336 260 336" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/></svg>
:::

::: exemple L'ordre des événements après l'appui sur S2
1. **KM3 colle** par 55-56 et 61-62 (étoile), et son contact 13-14 se ferme.
2. **KM1 colle** par ce 13-14 (ligne) et s'auto-maintient par son propre 13-14.
3. **La durée s'écoule** : le contact 55-56 s'ouvre, KM3 retombe.
4. **KM2 colle** par 67-68, le 61-62 de KM3 étant refermé : le moteur est en triangle.

:::

::: piege Relier chaque début à sa propre fin
Un contact de KM2 entre U1 et U2 court-circuite un enroulement. Le triangle relie toujours deux enroulements différents.
:::

::: verifie
Quel contacteur reste alimenté du début à la fin du fonctionnement ?
---
**KM1**, le contacteur de ligne.
:::

## 📋 Choisir les appareils sur documents

Pour le moteur des brosses de lavage, le manuel renvoie aux catalogues des constructeurs.

Dans quel ordre les lire ?

::: methode Cinq choix enchaînés
1. **Moteur** : puissance nominale au moins égale à la puissance demandée, vitesse voisine de la vitesse voulue ; relever In.
2. **Relais thermique** : une zone de réglage qui contient In ; on le règle à In.
3. **Fusibles aM** : le premier calibre au moins égal à In, dans la taille de cartouche indiquée.
4. **Sectionneur porte-fusibles** : un calibre au moins égal à celui des fusibles, pour la même taille de cartouche.
5. **Contacteur** : capable de commander la puissance et le courant du moteur, avec une bobine à la tension de la commande (24 V dans le manuel).

:::

::: exemple Équiper un moteur de 1,5 kW (données d'illustration)
1. **Moteur** : In = 3,4 A sous 400 V, relevé au catalogue.
2. **Relais** : parmi les zones 1,6-2,5 A, 2,5-4 A et 4-6 A, on prend 2,5-4 A, qui contient 3,4 A.
3. **Fusibles** : calibres aM proposés 2, 4, 6 A ; on prend 4 A, le premier au moins égal à 3,4 A.
4. **Contacteur** : bobine 24 V alternatif, puissance au moins 1,5 kW.

:::

::: piege Choisir un appareil sur la seule puissance
La tension de la bobine et le courant du moteur comptent aussi : une bobine 230 V sur une commande 24 V ne collera pas.
:::

::: verifie
Un moteur a In = 5,2 A ; les zones de relais sont 2,5-4 A, 4-6 A et 7-10 A. Laquelle choisir ?
---
La zone **4-6 A**, qui contient 5,2 A.
:::

::: retenir
Auto-maintien : contact 13-14 en parallèle avec « marche ». Deux sens : deux phases croisées et double verrouillage. Étoile-triangle : moteur prévu en triangle, courant et couple divisés par 3.
:::

> 🏆 Tu sais lancer un moteur, l'inverser, l'adoucir au démarrage et le protéger.
