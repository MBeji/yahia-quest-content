# 🔀 Multiplexeur, démultiplexeur et U.A.L.

> 💡 « Plus de 4000 mètres de fils dans une voiture : comment en faire passer moins sans perdre une seule commande ? »

Une voiture accumule les options : clignotants, feux, voyants, klaxon, essuie-glace. Avec un fil par commande, le câblage s'alourdit vite. Ce chapitre montre comment faire circuler plusieurs informations sur un même fil, puis comment un **calculateur** effectue ses opérations.

> 🗡️ Les circuits sont étudiés par leurs broches et leur rôle. Le manuel est un manuel d'**activités** sans corrigé : les nombres de ce cours sont des **valeurs d'illustration**. Une barre de négation s'écrit ici **/** : /Y se lit « Y barre ».

## 🚗 Un seul fil pour plusieurs informations : le multiplexeur

Dans le câblage classique, 8 boutons commandent 8 récepteurs par **8 fils**. Dans le câblage multiplexé, les 8 informations passent **à tour de rôle** sur **un seul fil** de données.

Qui choisit l'information qui occupe le fil ?

::: definition Multiplexeur (MUX)
Le **multiplexeur** a N **entrées de données**, **une sortie** et n **entrées de sélection** (ou d'adresse), avec **N = 2ⁿ**. La combinaison de sélection, l'**adresse**, désigne l'entrée recopiée sur la sortie. Le **multiplexage** consiste à envoyer sur une même ligne des informations venant de sources différentes.
:::

::: figure L'adresse B A = 10 place le commutateur sur D2 : la sortie Y recopie D2
<svg viewBox="0 0 340 200"><title>Multiplexeur 4 vers 1 vu comme un commutateur placé sur D2</title><polyline points="50 35 120 35" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="122" cy="35" r="3" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><text x="44" y="39" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">D0</text><polyline points="50 75 120 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="122" cy="75" r="3" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><text x="44" y="79" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">D1</text><polyline points="50 115 120 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="122" cy="115" r="3" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><text x="44" y="119" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">D2</text><polyline points="50 155 120 155" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="122" cy="155" r="3" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><text x="44" y="159" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">D3</text><polyline points="220 95 124 114" fill="none" stroke="#b91c1c" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="220" cy="95" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.3"/><polyline points="220 95 290 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="290 95 284 92 284 98" fill="#0f172a"/><text x="298" y="99" font-size="12" font-weight="700" text-anchor="start" fill="#0f172a">Y</text><polyline points="175 175 175 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="175 110 172 116 178 116" fill="#0f172a"/><text x="175" y="190" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">B A = 10</text><text x="175" y="18" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">un commutateur commandé par B A</text></svg>
:::

::: exemple Un multiplexeur 4 vers 1
1. **Compter** : 4 entrées de données demandent 2 entrées de sélection, car 2² = 4.
2. **Lire l'adresse** : B A = 11 désigne l'entrée D3.
3. **Recopier** : si D3 = 0, alors Y = 0, quels que soient D0, D1 et D2.

:::

::: piege Confondre données et adresse
On croit que les entrées de sélection transportent l'information. Elles ne font que **désigner** l'entrée de données ; c'est le contenu de cette entrée qui apparaît sur Y.
:::

::: propriete Le bon nombre d'entrées de sélection
n entrées de sélection distinguent 2ⁿ entrées de données : 2 pour 4, 3 pour 8, 4 pour 16.
:::

::: verifie
Un multiplexeur 4 vers 1 reçoit D0 = 1, D1 = 0, D2 = 0, D3 = 0 et l'adresse B A = 00. Que vaut Y ?
---
L'adresse 00 désigne D0, donc **Y = D0 = 1**.
:::

## 🎛️ Le multiplexeur 8 vers 1 : le 74151

Huit boutons demandent un multiplexeur à 8 entrées.

Comment lire son adresse, et comment le mettre au repos ?

::: definition Le circuit 74151
Le **74151** a 8 entrées de données **X0 à X7**, 3 entrées de sélection **C, B, A** (A de poids faible), une **entrée de validation /E active à 0** et deux sorties complémentaires **Y** et **/Y**. Avec /E = 0, Y recopie l'entrée désignée ; avec /E = 1, le circuit est bloqué : **Y = 0 et /Y = 1**.
:::

::: figure Huit données à gauche, trois bits d'adresse en bas, la validation en haut, deux sorties opposées
<svg viewBox="0 0 350 325"><title>Symbole du 74151 et ses numéros de broches</title><rect x="120" y="25" width="110" height="250" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="175" y="100" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">74151</text><text x="175" y="116" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">8 vers 1</text><polyline points="60 40 120 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 40 114 37 114 43" fill="#0f172a"/><text x="54" y="44" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X0</text><text x="90" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">4</text><polyline points="60 62 120 62" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 62 114 59 114 65" fill="#0f172a"/><text x="54" y="66" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X1</text><text x="90" y="59" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">3</text><polyline points="60 84 120 84" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 84 114 81 114 87" fill="#0f172a"/><text x="54" y="88" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X2</text><text x="90" y="81" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">2</text><polyline points="60 106 120 106" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 106 114 103 114 109" fill="#0f172a"/><text x="54" y="110" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X3</text><text x="90" y="103" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><polyline points="60 128 120 128" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 128 114 125 114 131" fill="#0f172a"/><text x="54" y="132" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X4</text><text x="90" y="125" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">15</text><polyline points="60 150 120 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 150 114 147 114 153" fill="#0f172a"/><text x="54" y="154" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X5</text><text x="90" y="147" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">14</text><polyline points="60 172 120 172" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 172 114 169 114 175" fill="#0f172a"/><text x="54" y="176" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X6</text><text x="90" y="169" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">13</text><polyline points="60 194 120 194" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 194 114 191 114 197" fill="#0f172a"/><text x="54" y="198" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">X7</text><text x="90" y="191" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">12</text><polyline points="145 305 145 275" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="145 275 142 281 148 281" fill="#0f172a"/><text x="145" y="319" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">A</text><text x="154" y="292" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">11</text><polyline points="175 305 175 275" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="175 275 172 281 178 281" fill="#0f172a"/><text x="175" y="319" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">B</text><text x="184" y="292" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">10</text><polyline points="205 305 205 275" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="205 275 202 281 208 281" fill="#0f172a"/><text x="205" y="319" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">C</text><text x="214" y="292" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">9</text><polyline points="175 8 175 17" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="175" cy="21" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><text x="183" y="14" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">/E (7)</text><polyline points="230 120 285 120" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 120 279 117 279 123" fill="#0f172a"/><text x="292" y="124" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">Y (5)</text><circle cx="234" cy="170" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="238 170 285 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 170 279 167 279 173" fill="#0f172a"/><text x="292" y="174" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">/Y (6)</text></svg>
:::

Quand /E = 0, l'équation de la sortie compte un terme par entrée (« · » se lit ET, « + » se lit OU) :

$$ Y = /C·/B·/A·X0 + /C·/B·A·X1 + /C·B·/A·X2 + /C·B·A·X3 + C·/B·/A·X4 + C·/B·A·X5 + C·B·/A·X6 + C·B·A·X7 $$

::: exemple Lire la sortie
1. **Données** : X5 = 1 et les sept autres entrées à 0, avec /E = 0.
2. **Adresse** : C B A = 101 vaut 4 + 1 = 5, donc X5 est désignée.
3. **Sorties** : Y = 1 et /Y = 0.

:::

::: piege Lire l'adresse à l'envers
C est le bit de poids **fort** : C B A = 001 désigne X1, et non X4. Écrire les bits dans l'ordre C, B, A avant de convertir.
:::

::: retenir
/E = 0 : le 74151 travaille. /E = 1 : Y reste à 0 quelles que soient les données et l'adresse.
:::

::: verifie
X6 = 0, les autres entrées à 1, /E = 0 et C B A = 110. Que valent Y et /Y ?
---
110 désigne X6, donc **Y = 0** et **/Y = 1**.
:::

## 🔀 Le démultiplexeur 1 vers 8 : le 74138

À l'arrivée du fil, il faut rendre chaque information à son récepteur.

Comment aiguiller une entrée unique vers la bonne sortie ?

::: definition Démultiplexeur (DMUX) et circuit 74138
Le **démultiplexeur** aiguille une entrée de données vers l'une de N = 2ⁿ sorties désignée par n entrées de sélection : c'est la fonction inverse du multiplexage. Le **74138** a la sélection **C, B, A**, trois **entrées de validation** (**E1** active à 1, **/E2** et **/E3** actives à 0) et 8 sorties **Y0 à Y7 actives à 0**. Il travaille quand **E1 = 1, /E2 = 0 et /E3 = 0** ; sinon les huit sorties restent à 1.
:::

::: figure Une seule des huit sorties peut descendre à 0 : celle que désigne C B A
<svg viewBox="0 0 340 300"><title>Symbole du 74138 : sélection, validations et sorties actives à 0</title><rect x="120" y="25" width="100" height="250" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="170" y="140" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">74138</text><text x="170" y="156" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1 vers 8</text><polyline points="55 55 120 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 55 114 52 114 58" fill="#0f172a"/><text x="48" y="59" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">A</text><text x="88" y="52" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><polyline points="55 85 120 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 85 114 82 114 88" fill="#0f172a"/><text x="48" y="89" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">B</text><text x="88" y="82" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">2</text><polyline points="55 115 120 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 115 114 112 114 118" fill="#0f172a"/><text x="48" y="119" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">C</text><text x="88" y="112" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">3</text><polyline points="55 180 120 180" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 180 114 177 114 183" fill="#0f172a"/><text x="48" y="184" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">E1</text><text x="88" y="177" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">6</text><polyline points="55 215 112 215" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="116" cy="215" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><text x="48" y="219" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">/E2</text><text x="88" y="212" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">4</text><polyline points="55 245 112 245" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="116" cy="245" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><text x="48" y="249" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">/E3</text><text x="88" y="242" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">5</text><circle cx="224" cy="42" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 42 285 42" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 42 279 39 279 45" fill="#0f172a"/><text x="292" y="46" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y0</text><text x="256" y="39" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">15</text><circle cx="224" cy="72" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 72 285 72" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 72 279 69 279 75" fill="#0f172a"/><text x="292" y="76" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y1</text><text x="256" y="69" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">14</text><circle cx="224" cy="102" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 102 285 102" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 102 279 99 279 105" fill="#0f172a"/><text x="292" y="106" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y2</text><text x="256" y="99" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">13</text><circle cx="224" cy="132" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 132 285 132" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 132 279 129 279 135" fill="#0f172a"/><text x="292" y="136" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y3</text><text x="256" y="129" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">12</text><circle cx="224" cy="162" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 162 285 162" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 162 279 159 279 165" fill="#0f172a"/><text x="292" y="166" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y4</text><text x="256" y="159" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">11</text><circle cx="224" cy="192" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 192 285 192" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 192 279 189 279 195" fill="#0f172a"/><text x="292" y="196" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y5</text><text x="256" y="189" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">10</text><circle cx="224" cy="222" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 222 285 222" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 222 279 219 279 225" fill="#0f172a"/><text x="292" y="226" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y6</text><text x="256" y="219" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">9</text><circle cx="224" cy="252" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="228 252 285 252" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 252 279 249 279 255" fill="#0f172a"/><text x="292" y="256" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Y7</text><text x="256" y="249" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">7</text><text x="70" y="20" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">sélection</text><text x="70" y="160" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">validation</text><text x="170" y="292" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">les ronds marquent les broches actives à 0</text></svg>
:::

Pour l'employer en démultiplexeur, la donnée entre sur **E1**, avec /E2 et /E3 à la masse. La sortie désignée vaut alors **l'inverse de la donnée** : 0 si E1 = 1, 1 si E1 = 0.

::: exemple Aiguiller vers Y6
1. **Valider** : /E2 = 0 et /E3 = 0.
2. **Désigner** : C B A = 110 vaut 6, donc la sortie Y6.
3. **Donnée à 1** : E1 = 1 donne Y6 = 0, les sept autres sorties à 1.
4. **Donnée à 0** : E1 = 0 donne les huit sorties à 1.

:::

::: piege Croire qu'une sortie « active » est à 1
Sur le 74138, la sortie choisie est à **0**. Une LED placée entre Vcc (à travers sa résistance) et la sortie s'allume alors ; placée entre la sortie et la masse, c'est elle seule qui s'éteint.
:::

::: retenir
74138 : validation 1, 0, 0 pour E1, /E2, /E3 ; sortie désignée à 0.
:::

::: verifie
E1 = 1, /E2 = 1, /E3 = 0 et C B A = 010. Quel est l'état de Y2 ?
---
/E2 = 1 bloque le circuit : **Y2 = 1**, comme les sept autres sorties.
:::

## 🔗 La liaison multiplexée émission-réception

Le 74151 émet, le 74138 reçoit, un fil les relie.

Comment être sûr que le bouton 5 commande bien le récepteur 5 ?

::: definition Liaison synchronisée
La sortie **Y** du multiplexeur est reliée à l'entrée **E1** du démultiplexeur. Les deux circuits reçoivent la **même adresse C B A au même instant** : ils sont **synchronisés**. Dans le montage du manuel, un compteur **74LS93**, commandé par une horloge, produit en boucle les adresses 000 à 111.
:::

::: figure Le fil rouge porte les données une par une ; l'adresse, commune, dit à qui elles appartiennent
<svg viewBox="0 0 380 248"><title>Liaison multiplexée : multiplexeur, un fil de données, démultiplexeur, adresse commune</title><rect x="60" y="30" width="70" height="130" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="95" y="90" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">74151</text><text x="95" y="106" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">MUX</text><rect x="250" y="30" width="70" height="130" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="285" y="90" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">74138</text><text x="285" y="106" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">DMUX</text><polyline points="34 45 60 45" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="60 45 54 42 54 48" fill="#0f172a"/><text x="30" y="49" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">BT0</text><polyline points="320 45 346 45" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="346 45 340 42 340 48" fill="#0f172a"/><text x="350" y="49" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">D0</text><polyline points="34 70 60 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="60 70 54 67 54 73" fill="#0f172a"/><text x="30" y="74" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">BT1</text><polyline points="320 70 346 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="346 70 340 67 340 73" fill="#0f172a"/><text x="350" y="74" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">D1</text><polyline points="34 145 60 145" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="60 145 54 142 54 148" fill="#0f172a"/><text x="30" y="149" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">BT7</text><polyline points="320 145 346 145" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="346 145 340 142 340 148" fill="#0f172a"/><text x="350" y="149" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">D7</text><text x="34" y="112" font-size="14" font-weight="500" text-anchor="middle" fill="#0f172a">…</text><text x="346" y="112" font-size="14" font-weight="500" text-anchor="middle" fill="#0f172a">…</text><polyline points="130 95 250 95" fill="none" stroke="#b91c1c" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="250 95 244 92 244 98" fill="#b91c1c"/><text x="190" y="85" font-size="10" font-weight="700" text-anchor="middle" fill="#b91c1c">un fil de données</text><text x="134" y="111" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">Y</text><text x="246" y="111" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">E1</text><rect x="140" y="185" width="100" height="34" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="190" y="200" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">74LS93</text><text x="190" y="213" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">compteur</text><polyline points="140 202 95 202 95 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="95 160 92 166 98 166" fill="#0f172a"/><polyline points="240 202 285 202 285 160" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 160 282 166 288 166" fill="#0f172a"/><text x="190" y="238" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">la même adresse C B A des deux côtés</text></svg>
:::

Dans ce montage, BT0 à BT7 valent 1 quand on appuie, et chaque récepteur est commandé par un niveau 0. Le défilement est rapide : chaque bouton est relu très souvent, et les LED paraissent allumées de façon continue.

::: exemple Boutons BT2 et BT5 appuyés
1. **Adresse 010** : Y = BT2 = 1, donc E1 = 1 et la sortie Y2 passe à 0 : D2 s'allume.
2. **Adresse 101** : Y = BT5 = 1, donc la sortie Y5 passe à 0 : D5 s'allume.
3. **Autres adresses** : Y = 0, les huit sorties restent à 1.

:::

::: piege Deux adresses indépendantes
Deux compteurs qui ne sont pas synchronisés suffisent à tout fausser : la donnée d'un bouton arrive sur le récepteur d'un autre. Le fil unique transporte la donnée, **pas** son numéro.
:::

::: propriete Ce que l'on gagne
Entre boutons et récepteurs, les 8 fils de données deviennent **1 seul**. En contrepartie, il faut un multiplexeur, un démultiplexeur et une sélection commune. Le même principe sert en télécommunication et sur fibre optique, en partageant le temps entre les liaisons.
:::

::: verifie
L'adresse commune vaut 111 et BT7 est relâché. Quel est le niveau de la sortie Y7 du 74138 ?
---
Y = BT7 = 0, donc E1 = 0 : le démultiplexeur est au repos et **Y7 = 1**.
:::

## 🧠 L'unité arithmétique et logique (U.A.L.)

Le calculateur de la voiture doit additionner, soustraire et combiner des bits.

Comment un même circuit fait-il plusieurs opérations ?

::: definition U.A.L.
L'**unité arithmétique et logique** (en anglais A.L.U.) est un circuit combinatoire à deux mots d'entrée, les **opérandes A et B**, des **entrées de sélection** qui choisissent l'opération, une sortie **F** pour le résultat et un **indicateur** (drapeau) qui signale son état : dépassement de capacité, résultat négatif, division par zéro. Elle existe en circuit intégré ou dans un microprocesseur et un microcontrôleur.
:::

::: figure Deux mots entrent par le haut, la sélection choisit l'opération, le résultat sort en bas
<svg viewBox="0 0 380 190"><title>Symbole d une unité arithmétique et logique : deux mots, une sélection, un résultat et un indicateur</title><path d="M 110 40 L 165 40 L 185 65 L 205 40 L 260 40 L 225 130 L 145 130 Z" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="185" y="105" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">U.A.L.</text><polyline points="137 12 137 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="137 40 134 34 140 34" fill="#0f172a"/><text x="128" y="22" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">mot A</text><polyline points="232 12 232 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="232 40 229 34 235 34" fill="#0f172a"/><text x="241" y="22" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">mot B</text><polyline points="185 130 185 165" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="185 165 182 159 188 159" fill="#0f172a"/><text x="185" y="180" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">résultat F</text><polyline points="70 85 128 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="128 85 122 82 122 88" fill="#0f172a"/><text x="66" y="80" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">sélection</text><text x="66" y="96" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">(opération)</text><polyline points="242 85 300 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="300 85 294 82 294 88" fill="#0f172a"/><text x="305" y="89" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">indicateur</text></svg>
:::

Les opérations **arithmétiques** (addition, soustraction) propagent une retenue d'un rang au suivant. Les opérations **logiques** (ET, OU, OU exclusif) se font **bit à bit** : chaque rang est calculé seul.

| Bits du rang | ET | OU | OU exclusif |
| --- | --- | --- | --- |
| 0 et 0 | 0 | 0 | 0 |
| 0 et 1 | 0 | 1 | 1 |
| 1 et 0 | 0 | 1 | 1 |
| 1 et 1 | 1 | 1 | 0 |

::: exemple Trois opérations logiques sur A = 1100 et B = 1010
1. **ET** : un 1 seulement là où les deux bits sont à 1, soit **1000**.
2. **OU** : un 1 dès qu'un des bits est à 1, soit **1110**.
3. **OU exclusif** : un 1 là où les bits diffèrent, soit **0110**.

:::

::: piege Confondre OU logique et addition
1100 OU 1010 donne 1110, sans aucune retenue. L'addition 1100 + 1010 donne 1 0110, soit 22.
:::

::: retenir
Sélection différente, opération différente, sur les mêmes opérandes.
:::

::: verifie
A = 0111 et B = 0101. Que valent A ET B, puis A OU exclusif B ?
---
**ET** : 0101. **OU exclusif** : 0010, seul le bit de poids 2 diffère.
:::

## 🧮 Une U.A.L. en circuit intégré : le 74381

Le manuel câble un **74381** et renvoie à son **document constructeur** pour la table des opérations.

Comment choisir une opération avec trois bits ?

::: definition Le circuit 74381
Le **74381** traite deux mots de 4 bits, A3 à A0 et B3 à B0, avec une **retenue d'entrée Cn**, trois bits de sélection **S2, S1, S0** et un résultat F3 à F0. Ses sorties **/G** et **/P** servent à associer plusieurs circuits avec un calcul rapide de la retenue ; elles restent libres ici.
:::

::: figure Le code S2 S1 S0 entre par le bas, les opérandes et la retenue par la gauche
<svg viewBox="0 0 370 290"><title>Brochage utile du circuit 74381</title><rect x="130" y="25" width="110" height="210" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="185" y="120" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">74381</text><text x="185" y="136" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">U.A.L. 4 bits</text><polyline points="60 55 130 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="130 55 124 52 124 58" fill="#0f172a"/><text x="54" y="59" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">A3 … A0</text><text x="95" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">17, 19, 1, 3</text><polyline points="60 95 130 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="130 95 124 92 124 98" fill="#0f172a"/><text x="54" y="99" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">B3 … B0</text><text x="95" y="91" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">16, 18, 2, 4</text><polyline points="60 140 130 140" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="130 140 124 137 124 143" fill="#0f172a"/><text x="54" y="144" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">Cn</text><text x="95" y="136" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">15</text><polyline points="155 265 155 235" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="155 235 152 241 158 241" fill="#0f172a"/><text x="155" y="279" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">S0</text><text x="160" y="252" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">5</text><polyline points="185 265 185 235" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="185 235 182 241 188 241" fill="#0f172a"/><text x="185" y="279" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">S1</text><text x="190" y="252" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">6</text><polyline points="215 265 215 235" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="215 235 212 241 218 241" fill="#0f172a"/><text x="215" y="279" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">S2</text><text x="220" y="252" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">7</text><polyline points="240 65 305 65" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="305 65 299 62 299 68" fill="#0f172a"/><text x="310" y="69" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">F3 … F0</text><text x="272" y="61" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">12, 11, 9, 8</text><circle cx="244" cy="165" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="248 165 305 165" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="305 165 299 162 299 168" fill="#0f172a"/><text x="310" y="169" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">/G</text><text x="275" y="161" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">13</text><circle cx="244" cy="205" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.3"/><polyline points="248 205 305 205" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="305 205 299 202 299 208" fill="#0f172a"/><text x="310" y="209" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">/P</text><text x="275" y="201" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">14</text></svg>
:::

Table d'après le **document constructeur** (elle n'est pas imprimée dans le manuel) :

| S2 S1 S0 | Sortie F (4 bits) | Type |
| --- | --- | --- |
| 000 | 0000 (mise à zéro) | — |
| 001 | B + /A + Cn : B − A si Cn = 1 | arithmétique |
| 010 | A + /B + Cn : A − B si Cn = 1 | arithmétique |
| 011 | A + B + Cn | arithmétique |
| 100 | A OU exclusif B | logique |
| 101 | A OU B | logique |
| 110 | A ET B | logique |
| 111 | 1111 (mise à un) | — |

::: exemple Deux opérations
1. **Addition** : S2 S1 S0 = 011, Cn = 0, A = 0101, B = 0100 donnent 5 + 4 = 9, soit F = **1001**.
2. **Soustraction** : S2 S1 S0 = 010, Cn = 1, A = 1001, B = 0011 donnent 9 − 3 = 6, soit F = **0110**.

:::

::: piege Soustraire avec Cn = 0
La soustraction est un complément à 2 : le « + 1 » vient de Cn. Avec Cn = 0, on obtient **A − B − 1**.
:::

::: propriete Rôle de Cn
Cn agit dans les trois opérations arithmétiques ; il ne change rien aux opérations logiques. La sortie F n'a que 4 bits et ce circuit n'a pas de sortie de retenue.
:::

::: verifie
S2 S1 S0 = 001, Cn = 1, A = 0010 et B = 0111. Que vaut F ?
---
Le code 001 donne B − A : 7 − 2 = 5, soit **F = 0101**.
:::

## 💻 Une U.A.L. programmée en MikroC

Un **PIC16F877A** peut jouer le rôle de l'U.A.L. : A sur RC0 à RC3, B sur RD0 à RD3, la sélection sur RE0 à RE2 et le résultat F sur RB0 à RB4 (C4 F3 F2 F1 F0).

Comment passer d'un code de sélection à une opération ?

::: definition Programme de l'U.A.L.
Le programme lit les opérandes en **masquant** les 4 bits utiles (`& 0x0F`), lit le code E sur le port E, puis exécute la **routine** qui correspond. Les opérateurs bit à bit de MikroC sont `&` (ET), `|` (OU) et `^` (OU exclusif).
:::

::: figure Trois groupes d'entrées à gauche, cinq LED de résultat à droite
<svg viewBox="0 0 370 215"><title>PIC16F877A programmé en unité arithmétique et logique</title><rect x="130" y="30" width="120" height="170" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="190" y="110" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">PIC16F877A</text><text x="190" y="128" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">programme</text><polyline points="40 55 130 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="130 55 124 52 124 58" fill="#0f172a"/><text x="44" y="49" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">mot A</text><text x="126" y="69" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">RC0 … RC3</text><polyline points="40 105 130 105" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="130 105 124 102 124 108" fill="#0f172a"/><text x="44" y="99" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">mot B</text><text x="126" y="119" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">RD0 … RD3</text><polyline points="40 155 130 155" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="130 155 124 152 124 158" fill="#0f172a"/><text x="44" y="149" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">sélection</text><text x="126" y="169" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">RE0, RE1, RE2</text><polyline points="250 110 330 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="330 110 324 107 324 113" fill="#0f172a"/><text x="256" y="102" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">RB0 … RB4</text><text x="290" y="130" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">C4 F3 F2 F1 F0</text><text x="335" y="95" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">5 LED</text></svg>
:::

| E (RE2 RE1 RE0) | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Opération | ET | OU | OU exclusif | A + B | A − B | A × B | A / B |

```c
char A, B, E, Fc;
void ET_logique()     { Fc = A & B; }
void OU_logique()     { Fc = A | B; }
void OU_exclusive()   { Fc = A ^ B; }
void addition()       { Fc = A + B; }
void soustraction()   { Fc = A - B; }
void multiplication() { Fc = A * B; }
void division()       { Fc = A / B; }
void main() {
  ADCON1 = 0x17;                      // PORTE en numérique
  TRISB = 0b11100000; TRISC = 255;
  TRISD = 255; TRISE = 7;
  PORTB = 0;
  while (1) {
    A = (PORTC & 0x0F);
    B = (PORTD & 0x0F);
    E = PORTE;
    PORTB = Fc;
    if (E == 1) ET_logique();
    if (E == 2) OU_logique();
    if (E == 3) OU_exclusive();
    if (E == 4) addition();
    if (E == 5) soustraction();
    if (E == 6) multiplication();
    if (E == 7) division();
  }
}
```

::: exemple Tracer l'addition de A = 9 et B = 14
1. **Sélection** : E = 4, la routine `addition` calcule Fc = 23.
2. **Affichage** : au tour suivant, PORTB = Fc.
3. **Lire** : 23 = 1 0111, donc C4 = 1 et F3 F2 F1 F0 = 0111.

:::

::: piege Écrire && à la place de &
`&&` est un ET **logique** entre deux conditions : il rend 0 ou 1. Avec A = 5 et B = 6, `A && B` vaut 1, alors que `A & B` vaut 4.
:::

::: propriete Limites de ce montage
Cinq sorties affichent de 0 à 31. La somme de deux mots de 4 bits (30 au plus) tient ; un produit peut aller jusqu'à 225 et son affichage n'est exact que **s'il ne dépasse pas 31**. La division est **entière**, et le cas B = 0 n'est pas traité par ce programme.
:::

::: verifie
A = 13 et B = 4, avec E = 7. Que reçoit Fc ?
---
E = 7 lance la division entière : **Fc = 3**, le reste 1 est perdu.
:::
