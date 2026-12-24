# 🔌 Le moteur à courant continu : bilan et caractéristiques

> 💡 « Alimente-le, il tourne ; fais-le tourner, il produit une tension. »

Le manuel part d'un problème réel : démarrer une voiture sans manivelle. La solution est un démarreur, un moteur à courant continu alimenté par la batterie. Ce chapitre étudie ce moteur à **excitation indépendante** (ou à aimant permanent) : son schéma équivalent, ses puissances et ses courbes. La commande de la vitesse par hacheur est au chapitre 41.

Valeurs d'illustration : le moteur des exemples a un induit de résistance R = 2 Ω, alimenté sous U = 110 V ; en charge il absorbe I = 5 A et tourne à 1500 tr/min.

## 🧲 Constitution, réversibilité et plaque signalétique

Sur le banc d'essai du manuel, deux machines identiques sont accouplées : l'une, alimentée, entraîne l'autre, qui débite dans un rhéostat.

Comment la même machine peut-elle jouer deux rôles ?

::: definition Moteur à courant continu
Il convertit une énergie électrique continue en énergie mécanique. L'**inducteur** (stator, fixe) crée le champ : aimant permanent ou bobinage à courant continu. L'**induit** (rotor, mobile) porte les conducteurs parcourus par le courant. La machine est **réversible** : entraînée, elle fonctionne en **générateur**.
:::

::: figure L'inducteur fixe entoure l'induit qui tourne : le champ va du pôle N au pôle S à travers le rotor
<svg viewBox="0 0 370 190"><title>Coupe de principe d'un moteur à courant continu</title><circle cx="120" cy="100" r="80" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5"/><circle cx="120" cy="100" r="58" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/><path d="M 90 50.4 A 58 58 0 0 1 150 50.4 L 140 66 A 40 40 0 0 0 100 66 Z" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/><path d="M 90 149.6 A 58 58 0 0 0 150 149.6 L 140 134 A 40 40 0 0 1 100 134 Z" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="120" y="60" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">N</text><text x="120" y="148" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">S</text><circle cx="120" cy="100" r="30" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/><circle cx="120" cy="77" r="4" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><circle cx="140" cy="88" r="4" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><circle cx="140" cy="112" r="4" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><circle cx="120" cy="123" r="4" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><circle cx="100" cy="112" r="4" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><circle cx="100" cy="88" r="4" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="120" y="104" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">M</text><polyline points="182 62 236 44" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="240" y="42" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">inducteur (stator)</text><text x="240" y="56" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">fixe : crée le champ</text><polyline points="147 100 236 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="240" y="98" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">induit (rotor)</text><text x="240" y="112" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">mobile : conducteurs</text><text x="240" y="126" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">parcourus par I</text></svg>
:::

Sur le rotor, un **collecteur** à lames et des **balais** amènent le courant aux conducteurs. Quand l'inducteur bobiné a sa propre source, on parle d'**excitation indépendante**.

La **plaque signalétique** donne les valeurs **nominales**, celles du fonctionnement prévu : tension Un, courant In, vitesse n, puissance.

::: exemple Lire la plaque du banc
1. **Plaque** : 24 V DC, 48 W, 1000 tr/min, 2 A, aimants permanents.
2. **Contrôle** : 24 × 2 = 48 W, donc ces 48 W sont la puissance **absorbée** par l'induit.
3. **Inducteur** : un aimant ne consomme rien, donc la puissance absorbée par l'inducteur est nulle.

:::

::: piege Prendre la puissance écrite pour la puissance utile sans vérifier
Sur la plaque du banc, les 48 W valent Un × In : c'est ce que le moteur prend, et il rend moins sur l'arbre. Compare toujours la puissance écrite au produit Un × In.
:::

::: verifie
Une machine à courant continu est entraînée par un autre moteur et alimente une lampe. Comment fonctionne-t-elle ?
---
En **générateur** : elle reçoit une énergie mécanique et fournit une énergie électrique.
:::

## ⚙️ La force contre-électromotrice

Quand l'induit tourne dans le champ, ses conducteurs coupent les lignes de champ. Une tension apparaît, qui s'oppose à celle de la source.

De quoi dépend cette tension ?

::: definition Force contre-électromotrice E'
**E'** (f.c.é.m, en volts) est la tension induite dans l'induit en rotation : N est le nombre de conducteurs actifs, φ le flux sous un pôle (Wb), n la vitesse en **tr/s**.
:::

$$ E' = N × φ × n $$

$$ E' = K × n $$

La deuxième écriture vaut quand le flux est constant (aimant, ou courant d'excitation constant) : K = N × φ.

::: figure À flux constant, E' et la vitesse sont proportionnelles : ici 100 V à 25 tr/s
<svg viewBox="0 0 360 196"><title>La f.c.é.m proportionnelle à la vitesse</title><polyline points="50 170 340 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 170 50 14" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="56" y="16" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">E' (V)</text><text x="340" y="188" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">n (tr/s)</text><polyline points="140 170 140 175" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="140" y="188" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">10</text><polyline points="230 170 230 175" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="230" y="188" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">20</text><polyline points="320 170 320 175" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="45 122.0 50 122.0" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="126.0" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">40</text><polyline points="45 74.0 50 74.0" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="78.0" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">80</text><polyline points="45 26.0 50 26.0" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="30.0" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">120</text><polyline points="50 170.0 320 26.0" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 50.0 275 50.0 275 170" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><circle cx="275" cy="50.0" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="275" y="188" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">25</text></svg>
:::

::: exemple La constante du moteur
1. **Données** : E' = 100 V à 1500 tr/min.
2. **Vitesse en tr/s** : n = 1500 / 60 = 25 tr/s, car la formule du manuel emploie des tr/s.
3. **Constante** : K = 100 / 25 = **4 V/(tr/s)**.
4. **Usage** : à 20 tr/s, E' = 4 × 20 = 80 V.

:::

Un sujet peut écrire la même loi avec une autre unité de vitesse : E' = K × n avec n en tr/min, ou E' = K × Ω avec Ω en rad/s. La valeur de K change avec l'unité.

$$ Ω = 2π × n $$

Dans cette relation, n est en tr/s et Ω en rad/s.

::: piege Garder une constante en changeant d'unité
Avec K = 4 V/(tr/s), écrire E' = 4 × 1500 donne 6000 V, un résultat absurde sous 110 V. Vérifie l'unité de vitesse attachée à K.
:::

::: verifie
Un induit donne E' = 60 V à 20 tr/s. Que vaut E' à 30 tr/s, à flux constant ?
---
K = 60 / 20 = 3 V/(tr/s), donc E' = 3 × 30 = **90 V**.
:::

## 🔋 Le schéma équivalent de l'induit

Sous 110 V, l'induit n'oppose pas seulement une résistance : il se comporte aussi comme une source en opposition.

Comment relier la tension, la vitesse et le courant ?

::: definition Loi de l'induit
Vu de ses bornes, l'induit équivaut à sa **résistance R** en série avec la **f.c.é.m E'** (en régime établi).
:::

$$ U = E' + R × I $$

::: figure La tension d'alimentation se partage entre la chute R × I et la f.c.é.m E'
<svg viewBox="0 0 330 156"><title>Schéma équivalent de l'induit</title><polyline points="40 40 110 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="110" y="30" width="60" height="20" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><polyline points="170 40 250 40 250 66" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="250" cy="90" r="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.5"/><polyline points="250 114 250 140 40 140" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="40" cy="40" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><circle cx="40" cy="140" r="4" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="250" y="95" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">E'</text><text x="140" y="22" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">R</text><polygon points="92,40 82,35 82,45" fill="#0f172a"/><text x="84" y="28" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">I</text><polyline points="24 132 24 52" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="24,46 20,56 28,56" fill="#1d4ed8"/><text x="12" y="94" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">U</text><polyline points="172 60 108 60" fill="none" stroke="#b91c1c" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="104,60 113,56 113,64" fill="#b91c1c"/><text x="140" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="#b91c1c">R × I</text><polyline points="292 132 292 52" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="292,46 288,56 296,56" fill="#0f6e56"/><text x="306" y="94" font-size="13" font-weight="700" text-anchor="middle" fill="#0f6e56">E'</text></svg>
:::

::: exemple Trouver E' en charge
1. **Chute de tension** : R × I = 2 × 5 = 10 V, perdus dans la résistance.
2. **F.c.é.m** : E' = U − R × I = 110 − 10 = **100 V**.
3. **Vitesse** : avec K = 4 V/(tr/s), n = E' / K = 25 tr/s.

:::

**Mesurer R** : à chaud, à l'ohmmètre ; ou **rotor bloqué** sous faible tension. Alors n = 0, donc E' = 0, et il reste U = R × I. Par exemple, 8 V et 4 A donnent R = 2 Ω.

Un **rhéostat** Rh peut être placé en série avec l'induit pour observer le courant : la résistance totale est R + Rh et U = E' + (R + Rh) × I. La tension Rh × I aux bornes du rhéostat est proportionnelle à I ; un comparateur à ALI (chapitre 35) peut la comparer à un seuil pour détecter un blocage. Ce seuil est pris aux bornes de R2 dans un diviseur R1-R2 alimenté sous Vs : la tension vaut Vs × R2 / (R1 + R2). Avec Vs = 10 V, R1 = 4 kΩ et R2 = 1 kΩ (valeurs d'illustration), le seuil vaut 2 V.

::: piege Écrire I = U / R quand le moteur tourne
Ici 110 / 2 = 55 A, alors que le moteur en charge n'absorbe que 5 A : E' retranche l'essentiel de la tension. La forme juste est I = (U − E') / R.
:::

::: verifie
Sous 36 V, un induit de 0,8 Ω absorbe 5 A. Que vaut E' ?
---
E' = 36 − 0,8 × 5 = **32 V**.
:::

## 🌬️ L'essai à vide : les pertes constantes

On fait tourner le moteur sans charge. Il absorbe pourtant un petit courant I0.

Où va cette puissance ?

::: definition Pertes constantes
Les **pertes constantes** (ou collectives) pc regroupent les frottements, la ventilation et les pertes dans le fer. On les mesure à vide et on les suppose inchangées en charge.
:::

$$ E'0 = U − R × I0 $$

$$ pc = E'0 × I0 $$

::: figure À vide, l'induit dissipe un peu de chaleur dans R ; le reste couvre les pertes constantes
<svg viewBox="0 0 340 120"><title>Partage de la puissance absorbée à vide</title><rect x="20" y="40" width="300" height="34" fill="#f8fafc" stroke="#0f172a" stroke-width="1.5"/><rect x="20" y="40" width="60" height="34" fill="#fca5a5" stroke="#0f172a" stroke-width="1.5"/><rect x="80" y="40" width="240" height="34" fill="#fde68a" stroke="#0f172a" stroke-width="1.5"/><text x="170" y="24" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Puissance absorbée par l'induit à vide : U × I0</text><text x="50" y="61" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">R·I0²</text><text x="200" y="61" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">pc = E'0 × I0</text><polyline points="80 82 80 90 320 90 320 82" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="200" y="108" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">frottements, ventilation, pertes dans le fer</text></svg>
:::

::: exemple Exploiter un essai à vide
1. **Mesures** : U = 110 V, I0 = 0,8 A, R = 2 Ω.
2. **F.c.é.m à vide** : E'0 = 110 − 2 × 0,8 = 108,4 V.
3. **Pertes constantes** : pc = 108,4 × 0,8 ≈ **86,7 W**.
4. **Contrôle** : U × I0 = 88 W et R × I0² = 1,28 W ; la différence redonne pc.

:::

::: piege Confondre pc et la puissance absorbée à vide
U × I0 contient encore les pertes Joule de l'induit. Elles sont petites, mais il faut les retrancher.
:::

::: verifie
Sous 50 V, un induit de 1 Ω absorbe à vide 2 A. Que valent les pertes constantes ?
---
E'0 = 48 V, donc pc = 48 × 2 = **96 W**.
:::

## 📊 Le bilan des puissances et le rendement

En charge, la puissance entre par les bornes et sort par l'arbre. Une partie reste en route.

Que perd-on à chaque étage ?

::: definition Puissances du bilan
**Pa** : puissance absorbée par le moteur ; **PaI** = U × I par l'induit ; **Pai** = u × i par l'inducteur bobiné (tension u, courant i). **Pem** : puissance électromagnétique ; **Pu** : puissance utile sur l'arbre.
:::

$$ Pa = U × I + u × i $$

$$ Pem = U × I − R × I² = E' × I $$

$$ Pu = Pem − pc $$

$$ η = Pu / Pa $$

Toute la puissance de l'inducteur devient chaleur : Pji = u × i = r × i², où r est sa résistance. Avec un aimant permanent, ce terme n'existe pas et Pa = U × I.

::: figure La puissance diminue à chaque étage ; les flèches rouges sont les pertes
<svg viewBox="0 0 370 146"><title>Bilan des puissances du moteur à courant continu</title><polyline points="6 68 42 68" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="48,68 40,64 40,72" fill="#0f172a"/><text x="27.0" y="60" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Pa</text><rect x="48" y="50" width="54" height="36" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="75" y="73" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">inducteur</text><polyline points="102 68 142 68" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="148,68 140,64 140,72" fill="#0f172a"/><text x="125.0" y="60" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">PaI</text><rect x="148" y="50" width="54" height="36" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="175" y="73" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">induit</text><polyline points="202 68 242 68" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="248,68 240,64 240,72" fill="#0f172a"/><text x="225.0" y="60" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Pem</text><rect x="248" y="50" width="54" height="36" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.5"/><text x="275" y="73" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">arbre</text><polyline points="302 68 354 68" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="360,68 352,64 352,72" fill="#0f172a"/><text x="331.0" y="60" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Pu</text><polyline points="75 86 75 112" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="75,120 71,112 79,112" fill="#b91c1c"/><text x="75" y="136" font-size="10" font-weight="700" text-anchor="middle" fill="#b91c1c">Pji = u·i</text><polyline points="175 86 175 112" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="175,120 171,112 179,112" fill="#b91c1c"/><text x="175" y="136" font-size="10" font-weight="700" text-anchor="middle" fill="#b91c1c">pjI = R·I²</text><polyline points="275 86 275 112" fill="none" stroke="#b91c1c" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polygon points="275,120 271,112 279,112" fill="#b91c1c"/><text x="275" y="136" font-size="10" font-weight="700" text-anchor="middle" fill="#b91c1c">pc</text><polyline points="148 30 148 22 362 22 362 30" fill="none" stroke="#94a3b8" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/><text x="255" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">aimant permanent : le bilan part de PaI</text></svg>
:::

::: exemple Le bilan du moteur en charge
1. **Induit** : PaI = 110 × 5 = 550 W.
2. **Joule induit** : pjI = 2 × 5² = 50 W, donc Pem = 500 W, qu'on retrouve avec E' × I = 100 × 5.
3. **Utile** : Pu = 500 − 86,7 = 413,3 W.
4. **Aimant permanent** : η = 413,3 / 550 ≈ **75 %**.
5. **Inducteur bobiné** (110 V, 0,5 A) : Pa = 550 + 55 = 605 W et η ≈ **68 %**.

:::

::: piege Oublier l'inducteur dans Pa
Avec un inducteur bobiné, le rendement du **moteur** se calcule avec toute la puissance prise à la source, U × I + u × i.
:::

::: verifie
Un moteur à aimant permanent absorbe 200 W ; ses pertes sont pjI = 18 W et pc = 22 W. Que vaut son rendement ?
---
Pu = 200 − 18 − 22 = 160 W, donc η = 160 / 200 = **80 %**.
:::

## 🎯 Les couples

L'arbre fournit un couple, que la charge ressent en N·m.

Comment passer des puissances aux couples ?

::: definition Couples
Le **couple électromagnétique** Tem, le **couple des pertes** Tp et le **couple utile** Tu s'obtiennent en divisant les puissances par Ω (rad/s).
:::

$$ Tem = Pem / Ω $$

$$ Tp = pc / Ω $$

$$ Tu = Tem − Tp = Pu / Ω $$

Puisque Pem = E' × I avec E' = K × n et Ω = 2π × n, la vitesse se simplifie :

$$ Tem = K × I / (2π) $$

Avec K en V/(tr/s), le couple électromagnétique est donc **proportionnel au courant** d'induit. Avec E' = K × Ω, la même simplification donne Tem = K × I.

::: exemple Les couples à 1500 tr/min
1. **Vitesse angulaire** : Ω = 2π × 25 ≈ 157,1 rad/s.
2. **Électromagnétique** : Tem = 500 / 157,1 ≈ 3,18 N·m ; on retrouve 4 × 5 / (2π).
3. **Utile** : Tu = 413,3 / 157,1 ≈ 2,63 N·m.
4. **Pertes** : Tp = Tem − Tu ≈ **0,55 N·m**.

:::

::: piege Diviser par n au lieu de Ω
500 / 1500 ou 500 / 25 ne donnent pas des N·m. Convertis la vitesse en rad/s avant de diviser.
:::

::: verifie
Un arbre fournit Pu = 314 W à 3000 tr/min. Que vaut Tu ?
---
Ω = 2π × 50 ≈ 314,2 rad/s, donc Tu ≈ **1,0 N·m**.
:::

## 📈 Caractéristiques et point de fonctionnement

Au banc, on charge de plus en plus le moteur et on relève vitesse, courant et couple, sous une tension constante.

Quelles courbes obtient-on, et où le moteur s'installe-t-il ?

::: definition Les trois caractéristiques
À U et excitation constantes : la **caractéristique de vitesse** n = f(I), droite légèrement décroissante ; la **caractéristique de couple** Tu = f(I), parallèle sous Tem = f(I) ; la **caractéristique mécanique** Tu = f(n), droite décroissante.
:::

::: figure Entre Tem et Tu, l'écart vertical est le couple des pertes Tp ; n0 et I0 sont la vitesse et le courant à vide
<svg viewBox="0 0 360 152"><title>Les trois caractéristiques à tension constante</title><polyline points="12 130 112 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="12 130 12 24" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="10" y="16" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">n</text><text x="112" y="146" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">I</text><polyline points="32 46 106 66" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="32 130 32 46" fill="none" stroke="#94a3b8" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="32" y="146" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">I0</text><text x="16" y="42" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">n0</text><polyline points="132 130 232 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="132 130 132 24" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="130" y="16" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">T</text><text x="232" y="146" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">I</text><polyline points="132 130 152 114" fill="none" stroke="#0f6e56" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="152 114 222 58" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="152 130 222 74" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><text x="152" y="146" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">I0</text><text x="214" y="48" font-size="11" font-weight="700" text-anchor="middle" fill="#0f6e56">Tem</text><text x="222" y="92" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">Tu</text><polyline points="252 130 352 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="252 130 252 24" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="250" y="16" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">T</text><text x="352" y="146" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">n</text><polyline points="252 46 320 130" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="268 46 336 130" fill="none" stroke="#0f6e56" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><text x="286" y="44" font-size="11" font-weight="700" text-anchor="middle" fill="#0f6e56">Tem</text><text x="264" y="90" font-size="11" font-weight="700" text-anchor="middle" fill="#1d4ed8">Tu</text><text x="320" y="146" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">n0</text></svg>
:::

En combinant Tem = K × I / (2π) et I = (U − E') / R, on obtient la caractéristique électromagnétique Tem = f(n), de la forme Tem = a × U − b × n, donc une droite.

::: definition Point de fonctionnement
C'est l'intersection de la caractéristique mécanique du moteur et de la courbe du couple résistant Tr de la charge : **Tu = Tr**.
:::

::: figure Le moteur et la charge s'équilibrent au point P
<svg viewBox="0 0 360 188"><title>Point de fonctionnement</title><polyline points="50 150 350 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50 150 50 16" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="56" y="16" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">T (N·m)</text><text x="350" y="182" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">n (tr/min)</text><polyline points="110.0 150 110.0 155" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="110.0" y="167" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">1300</text><polyline points="230.0 150 230.0 155" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="230.0" y="167" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">1500</text><polyline points="290.0 150 290.0 155" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="290.0" y="167" font-size="10" font-weight="700" text-anchor="middle" fill="#0f172a">1600</text><polyline points="45 108 50 108" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="112" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">3</text><polyline points="45 66 50 66" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="70" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">6</text><polyline points="45 24 50 24" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="40" y="28" font-size="10" font-weight="700" text-anchor="end" fill="#0f172a">9</text><polyline points="50.0 24 320.0 150" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="50.0 116.4 320.0 103.80000000000001" fill="none" stroke="#b91c1c" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="230.0" cy="108" r="5" fill="#0f172a" stroke="#0f172a" stroke-width="1.5"/><text x="244.0" y="100" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">P</text><text x="80.0" y="29.60000000000001" font-size="11" font-weight="700" text-anchor="start" fill="#1d4ed8">Tu du moteur</text><text x="86.0" y="130.4" font-size="11" font-weight="700" text-anchor="start" fill="#b91c1c">Tr de la charge</text></svg>
:::

::: exemple Trouver le point P (autre réglage, valeurs d'illustration)
1. **Moteur** : Tu = 33 − 0,02 × n (n en tr/min).
2. **Charge** : Tr = 0,002 × n.
3. **Équilibre** : 33 − 0,02 n = 0,002 n, car en régime établi les couples sont égaux.
4. **Résultat** : n = 33 / 0,022 = **1500 tr/min**, et Tu = 3 N·m.

:::

Sur un graphe, on lit directement les coordonnées de P, puis on calcule Pu = Tu × Ω. Quand les pertes constantes sont négligées, Tu et Tem se confondent.

::: piege Choisir la vitesse à vide comme point de fonctionnement
À n0, le couple utile est nul : ce point ne vaut que sans charge. Avec une charge, le moteur ralentit jusqu'à l'intersection.
:::

::: verifie
Un moteur suit Tu = 12 − 0,004 n et entraîne une charge de couple constant 4 N·m. À quelle vitesse tourne-t-il ?
---
12 − 0,004 n = 4 donne n = **2000 tr/min**.
:::

::: retenir
E' = N φ n = K n ; U = E' + R I ; pc = E'0 I0 ; Pem = E' I ; Pu = Pem − pc ; η = Pu / Pa ; T = P / Ω ; Tem proportionnel à I ; point de fonctionnement : Tu = Tr.
:::

> 🏆 Tu sais suivre l'énergie de la batterie jusqu'à l'arbre, et prévoir la vitesse sous charge.
