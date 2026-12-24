# 🌡️ Le convertisseur analogique-numérique : faire entrer les mesures dans le programme

> 💡 «Un capteur parle en volts, un programme ne comprend que des nombres. Entre les deux, il faut un traducteur.»

Les chapitres précédents sur le microcontrôleur manipulaient des entrées « tout ou rien » : un bouton, un capteur de présence. Ce chapitre traite les grandeurs qui varient de façon continue (température, position d'un potentiomètre, coordonnées d'un écran tactile) et le module du PIC qui les transforme en nombres : le **convertisseur analogique-numérique**. Le programme est écrit en **MikroC** ; les sujets officiels du baccalauréat l'ont écrit en **MikroPascal**, où `ADCON1 = 0x80;` devient `adcon1 := $80;` et `N = ADC_Read(0);` devient `N := adc_read(0);` (la table complète est au chapitre 26).

## 🔌 Deux sortes de signaux et un traducteur

Un potentiomètre de réglage délivre une tension que l'on peut fixer à 3,4 V, à 3,41 V ou à n'importe quelle valeur entre 0 et 5 V. Un bouton, lui, ne donne que 0 ou 1.
Comment un microcontrôleur, qui ne traite que des bits, peut-il lire la position de ce potentiomètre ?

::: definition Signal analogique, mot numérique, C.A.N
Un **signal analogique** peut prendre toutes les valeurs d'un intervalle. Un **mot numérique** est un nombre entier écrit avec un nombre fixé de bits. Le **convertisseur analogique-numérique** (C.A.N, en anglais A.D.C) transforme une tension en mot numérique N. Celui du PIC 16F876A / 877A travaille sur **10 bits** : N va de 0 à 1023 pour une tension de 0 à 5 V.
:::

::: figure La chaîne de la mesure à l'action : le capteur donne une tension, le C.A.N la change en mot N, le programme traite N et commande
<svg viewBox="0 0 340 150"><title>Chaîne d'acquisition : grandeur physique, capteur, C.A.N, programme, préactionneur</title><rect x="8" y="20" width="90" height="36" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="53" y="36" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">Grandeur</text><text x="53" y="49" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">physique</text><line x1="98" y1="38" x2="124" y2="38" stroke="#0f172a" stroke-width="1.4"/><polygon points="124.0,38.0 116.8,34.5 116.8,41.5" fill="#0f172a"/><rect x="124" y="20" width="90" height="36" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/><text x="169" y="42" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">Capteur</text><line x1="214" y1="38" x2="240" y2="38" stroke="#0f172a" stroke-width="1.4"/><polygon points="240.0,38.0 232.8,34.5 232.8,41.5" fill="#0f172a"/><rect x="240" y="20" width="90" height="36" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="285" y="42" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">C.A.N du PIC</text><line x1="285" y1="56" x2="285" y2="96" stroke="#0f172a" stroke-width="1.4"/><polygon points="285.0,96.0 288.5,88.8 281.5,88.8" fill="#0f172a"/><text x="280" y="80" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">mot N</text><text x="227" y="14" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">tension V</text><rect x="240" y="96" width="90" height="36" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><text x="285" y="118" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">Programme</text><line x1="240" y1="114" x2="214" y2="114" stroke="#0f172a" stroke-width="1.4"/><polygon points="214.0,114.0 221.2,117.5 221.2,110.5" fill="#0f172a"/><rect x="124" y="96" width="90" height="36" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="169" y="112" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">Actionneurs</text><text x="169" y="125" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ou afficheur</text><text x="53" y="112" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">Convertir</text><text x="53" y="126" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">traiter, agir</text></svg>
:::

La case « C.A.N du PIC » est la frontière : à sa gauche des volts, à sa sortie le nombre N que le programme peut calculer, comparer et afficher.

::: exemple Que reçoit le programme quand le potentiomètre est à 3,4 V ?
1. **Nature de l'entrée.** La tension peut prendre toute valeur entre 0 et 5 V : c'est un signal analogique, il lui faut une broche réglée en analogique.
2. **Taille du résultat.** 10 bits offrent 2¹⁰ = 1024 mots différents, de 0 à 1023, car la numérotation part de zéro.
3. **Résultat.** Pour 3,4 V, le programme reçoit le mot N = 695 (le calcul est fait à la section suivante), soit 10 1011 0111 en binaire.

:::

::: piege 1024 n'est pas une valeur de N
Il y a **1024 mots possibles**, mais le plus grand est **1023**, puisque le premier est 0.
:::

::: verifie
Un détecteur de porte donne « ouverte » ou « fermée », un capteur de lumière donne une tension qui suit l'éclairement. Lequel a besoin du C.A.N ?
---
Le **capteur de lumière** : sa tension varie de façon continue. Le détecteur de porte n'a que deux états, une entrée numérique suffit.
:::

::: retenir
Le C.A.N 10 bits change une tension de 0 à 5 V en un entier N de 0 à 1023.
:::

## 🧮 De la tension au nombre, et retour

Le curseur du potentiomètre est à 3,4 V. Quel nombre le programme va-t-il lire ? 
Et si le programme lit 695, quelle était la tension ?

::: definition Relation de conversion
La tension 0 V donne 0, la tension 5 V donne 1023, et entre les deux N est **proportionnel** à V :

$$ N = 1023 × V / 5 $$

$$ V = 5 × N / 1023 $$

:::

Le convertisseur rend un **entier**. Dans ce cours on garde la **partie entière** du calcul ; dans un exercice, on suit l'arrondi demandé par l'énoncé.

::: figure La relation entre V et N est une droite qui part de l'origine ; le point repéré correspond à 3,4 V
<svg viewBox="0 0 340 215"><title>Droite N en fonction de V, de 0 V à 5 V, avec le point d'abscisse 3,4 V</title><line x1="50" y1="180" x2="325" y2="180" stroke="#0f172a" stroke-width="1.4"/><polygon points="325.0,180.0 317.8,176.5 317.8,183.5" fill="#0f172a"/><line x1="50" y1="180" x2="50" y2="14" stroke="#0f172a" stroke-width="1.4"/><polygon points="50.0,14.0 46.5,21.2 53.5,21.2" fill="#0f172a"/><line x1="50" y1="180" x2="310" y2="30.0" stroke="#1d4ed8" stroke-width="2.4"/><line x1="226.8" y1="180" x2="226.8" y2="78.1" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="50" y1="78.1" x2="226.8" y2="78.1" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="226.8" cy="78.1" r="3.5" fill="#1d4ed8"/><text x="44" y="34.0" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">1023</text><line x1="46" y1="30.0" x2="54" y2="30.0" stroke="#0f172a" stroke-width="1.4"/><text x="44" y="82.1" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">695</text><text x="44" y="184" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">0</text><text x="226.8" y="196" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">3,4</text><line x1="310" y1="176" x2="310" y2="184" stroke="#0f172a" stroke-width="1.4"/><text x="310" y="196" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">5</text><text x="62" y="18" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">N</text><text x="322" y="208" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">V (volts)</text></svg>
:::

Sur le dessin, 3,4 V sur l'axe horizontal correspond à 695 sur l'axe vertical : c'est la formule N = 1023 × V / 5 lue graphiquement.

::: exemple Aller puis retour avec 3,4 V
1. **Aller.** N = 1023 × 3,4 / 5 = 695,64, car N est proportionnel à V.
2. **Entier.** On garde la partie entière : N = 695.
3. **Retour.** V = 5 × 695 / 1023 ≈ 3,397 V : on retrouve 3,4 V à l'arrondi près, la partie décimale abandonnée expliquant l'écart.

:::

Quand le potentiomètre n'est pas chargé, la tension de son curseur suit le **pont diviseur** : V = 5 × R₂ / (R₁ + R₂), R₂ étant la partie entre le curseur et la masse. Avec R₁ = 720 Ω et R₂ = 280 Ω, V = 5 × 280 / 1000 = 1,4 V, donc N = 286 (partie entière de 286,44).

::: piege Diviser au mauvais endroit
Écrire N = V × 5 / 1023 donne un nombre minuscule : pour 3,4 V, environ 0,017. Contrôle rapide : la tension maximale, 5 V, doit donner **1023**.
:::

::: verifie
Une entrée reçoit 2 V. Complète : N = 1023 × …… / 5 = ……, puis garde la partie entière.
---
N = 1023 × **2** / 5 = **409,2**, donc N = **409** : la tension va au numérateur, car N grandit avec V.
:::

::: retenir
N = 1023 × V / 5 et V = 5 × N / 1023.
:::

## 🗂️ Dix bits dans deux registres : ADRESH et ADRESL

Le résultat 695 occupe 10 bits, or un registre du PIC n'en contient que 8.
Où le programme va-t-il le trouver ?

::: definition Résultat, ADRESH, ADRESL et justification
Le résultat est rangé dans deux registres de 8 bits : **ADRESH** (partie haute) et **ADRESL** (partie basse). Cela fait 16 cases pour 10 bits : le bit **ADFM** du registre ADCON1 choisit leur place.
- **ADFM = 1, justification à droite** : ADRESL reçoit les 8 bits de poids faible, ADRESH les 2 bits de poids fort.
- **ADFM = 0, justification à gauche** : ADRESH reçoit les 8 bits de poids fort, ADRESL les 2 bits de poids faible, placés à gauche.

Les cases inutilisées valent 0.
:::

::: figure Le nombre 695 = 10 1011 0111 rangé des deux façons
<svg viewBox="0 0 340 160"><title>Les dix bits du nombre 695 dans ADRESH et ADRESL, justifiés à droite puis à gauche</title><text x="170" y="14" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ADFM = 1 : justification à droite</text><text x="92" y="33" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ADRESH</text><text x="248" y="33" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ADRESL</text><rect x="24" y="38" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="32.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="41" y="38" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="49.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="58" y="38" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="66.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="75" y="38" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="83.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="92" y="38" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="100.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="109" y="38" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="117.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="126" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="134.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="143" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="151.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="180" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="188.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="197" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="205.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="214" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="222.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="231" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="239.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="248" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="256.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="265" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="273.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="282" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="290.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="299" y="38" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="307.5" y="51" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><text x="170" y="90" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ADFM = 0 : justification à gauche</text><text x="92" y="109" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ADRESH</text><text x="248" y="109" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ADRESL</text><rect x="24" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="32.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="41" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="49.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="58" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="66.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="75" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="83.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="92" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="100.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="109" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="117.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="126" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="134.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="143" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="151.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="180" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="188.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="197" y="114" width="17" height="18" fill="#bfdbfe" stroke="#0f172a" stroke-width="1.4"/><text x="205.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="214" y="114" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="222.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="231" y="114" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="239.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="248" y="114" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="256.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="265" y="114" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="273.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="282" y="114" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="290.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="299" y="114" width="17" height="18" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="307.5" y="127" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><text x="170" y="152" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">en bleu : les dix bits du résultat</text></svg>
:::

Les cases bleues sont toujours les mêmes dix bits, dans le même ordre ; seule leur position dans les seize cases change.

::: exemple Retrouver 695 à partir des registres
1. **À droite.** ADRESH = 0000 0010 (soit 2) et ADRESL = 1011 0111 (soit 183). Le poids d'ADRESH est 256 : N = 2 × 256 + 183 = 695.
2. **À gauche.** ADRESH = 1010 1101 (soit 173) et ADRESL = 1100 0000. Les deux bits utiles d'ADRESL valent 3.
3. **Recombinaison.** Il manque deux places à ADRESH, donc N = 173 × 4 + 3 = 695.

:::

::: piege Lire 256 × ADRESH + ADRESL avec ADFM = 0
La formule N = 256 × ADRESH + ADRESL ne vaut que pour la justification **à droite**. À gauche, elle donne 256 × 173 + 192, très au-dessus de 1023 : un résultat impossible qui signale l'erreur.
:::

::: verifie
En justification à droite, ADRESH = 0000 0001 et ADRESL = 0000 0101. Que vaut N ?
---
N = 1 × 256 + 5 = **261**, car ADRESH contient les bits de poids 256 et plus.
:::

::: retenir
ADFM = 1 : droite, N = 256 × ADRESH + ADRESL ; ADFM = 0 : gauche, les 8 bits forts sont dans ADRESH.
:::

## ⚙️ Configurer l'entrée : ADCON1, les canaux et TRISA

Les broches du port A peuvent être des entrées ou sorties ordinaires, ou des entrées de mesure.
Comment dire au PIC que la broche du capteur est analogique ?

::: definition Canal analogique et registre ADCON1
Une entrée analogique du PIC s'appelle un **canal**, de **AN0 à AN7** sur le 16F877A : AN0 à AN3 sont les broches RA0 à RA3, AN4 est RA5, AN5 à AN7 sont RE0 à RE2 (le 16F876A, sans port E, a les cinq premiers). La broche RA4 n'a pas de canal.

Le registre **ADCON1** porte le bit ADFM (bit 7) et les bits **PCFG3 à PCFG0** (bits 3 à 0) :
- PCFG = **0000** : port A (et port E) **analogique** ;
- PCFG = **011x** (x vaut 0 ou 1) : **numérique**.

La broche de mesure doit aussi être une **entrée** : son bit de TRISA vaut 1.
:::

::: figure Le registre ADCON1 rempli avec la valeur 0x80
<svg viewBox="0 0 340 118"><title>Le registre ADCON1 et ses bits, remplis avec la valeur 0x80</title><text x="37" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 7</text><rect x="18" y="22" width="38" height="22" fill="#fde68a" stroke="#0f172a" stroke-width="1.4"/><text x="37" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ADFM</text><rect x="18" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="37" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><text x="75" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 6</text><rect x="56" y="22" width="38" height="22" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="75" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">–</text><rect x="56" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="75" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="113" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 5</text><rect x="94" y="22" width="38" height="22" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="113" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">–</text><rect x="94" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="113" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="151" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 4</text><rect x="132" y="22" width="38" height="22" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.4"/><text x="151" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">–</text><rect x="132" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="151" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="189" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 3</text><rect x="170" y="22" width="38" height="22" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><text x="189" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">PCFG3</text><rect x="170" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="189" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="227" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 2</text><rect x="208" y="22" width="38" height="22" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><text x="227" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">PCFG2</text><rect x="208" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="227" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="265" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 1</text><rect x="246" y="22" width="38" height="22" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><text x="265" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">PCFG1</text><rect x="246" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="265" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="303" y="16" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">bit 0</text><rect x="284" y="22" width="38" height="22" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><text x="303" y="37" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">PCFG0</text><rect x="284" y="44" width="38" height="20" fill="#ffffff" stroke="#0f172a" stroke-width="1.4"/><text x="303" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="37" y="82" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">justification</text><line x1="37" y1="64" x2="37" y2="72" stroke="#0f172a" stroke-width="1.4"/><text x="246" y="82" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">mode du port : analogique ou numérique</text><line x1="172" y1="70" x2="320" y2="70" stroke="#0f172a" stroke-width="1.4"/><text x="170" y="106" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ligne du bas : ADCON1 = 0x80 = 1000 0000 en binaire</text></svg>
:::

Lis le registre de gauche à droite : le premier bit règle la justification, les quatre derniers le mode du port ; les trois du milieu restent à 0.

| ADCON1 | ADFM | PCFG | effet |
| --- | --- | --- | --- |
| 0x80 | 1 | 0000 | analogique, justifié à droite |
| 0x00 | 0 | 0000 | analogique, justifié à gauche |
| 0x86 ou 0x87 | 1 | 011x | port A numérique |

::: exemple Préparer la lecture d'un potentiomètre à 3,4 V branché sur RA2
1. **Canal.** RA2 est AN2 : on lira le canal **2**, le numéro de AN, pas le numéro de la broche du boîtier.
2. **Sens.** La broche reçoit la tension, donc `TRISA = 0xFF;` la met en entrée.
3. **Mode.** `ADCON1 = 0x80;` met le port en analogique et justifie à droite, pour lire directement 695.

:::

::: piege Régler TRISA sans régler ADCON1
`TRISA` dit si la broche est une entrée ; il ne dit pas si elle est analogique. Avec `ADCON1 = 0x86;`, la broche reste numérique et la mesure n'a pas de sens.
:::

::: verifie
Que change-t-on en écrivant 0x00 au lieu de 0x80 dans ADCON1 ?
---
Seul le bit 7 change : le port reste **analogique**, mais le résultat est **justifié à gauche**.
:::

::: retenir
ADCON1 = 0x80 : port A analogique, résultat à droite ; la broche de mesure est une entrée dans TRISA.
:::

## 💻 Programmer une conversion

Le potentiomètre est branché sur RA2, et l'on veut voir les dix bits sur des LED reliées aux ports B et C.
Dans quel ordre écrire les instructions ?

::: methode Structure d'un programme de conversion
1. Déclarer N en `unsigned int` (une variable sur 8 bits ne peut pas contenir 1023).
2. Régler les sens des ports avec les registres TRIS.
3. Initialiser le module avec `ADC_Init();` puis configurer `ADCON1`.
4. Dans la boucle infinie, lire le canal avec `ADC_Read(canal)` ou `ADC_Get_Sample(canal)`, puis utiliser N.

:::

La bibliothèque de MikroC fournit les deux fonctions de lecture du manuel, `ADC_Read` et `ADC_Get_Sample` ; on leur donne le numéro du canal et elles rendent le résultat de la conversion.

::: exemple Afficher en binaire la tension de 3,4 V lue sur AN2
```
unsigned int N;
void main() {
  TRISA = 0xFF;
  TRISB = 0;
  TRISC = 0;
  ADC_Init();
  ADCON1 = 0x80;
  while (1) {
    N = ADC_Read(2);
    PORTB = ADRESL;
    PORTC = ADRESH;
  }
}
```
1. `TRISA = 0xFF;` : le port A reçoit la tension ; B et C sont des sorties pour les LED.
2. `N = ADC_Read(2);` : la conversion du canal 2 place 695 dans N et dans les registres de résultat.
3. `PORTB = ADRESL;` affiche 1011 0111 ; `PORTC = ADRESH;` affiche 0000 0010 sur RC1 et RC0.

:::

::: piege Lire une seule fois, hors de la boucle
Une lecture placée avant `while (1)` fige N : les LED ne suivent plus le potentiomètre. La conversion se relance **à chaque tour**.
:::

::: verifie
Complète pour lire un capteur branché sur RA0 : `N = ADC_Read(……);`
---
`N = ADC_Read(0);` : RA0 est le canal AN0.
:::

::: retenir
ADC_Init, puis ADCON1, puis dans la boucle : lire le canal avec ADC_Read ou ADC_Get_Sample.
:::

## 🌡️ Du nombre à la grandeur physique

Un bouton tournant permet de régler une température de consigne entre 10 et 40 °C (valeurs d'illustration). 
Le programme lit N = 682 : quelle consigne doit-il comprendre ?

::: definition Relation affine
Quand la grandeur G varie régulièrement avec N, on écrit

$$ G = a × N + b $$

**b** est la valeur de G pour N = 0, et **a** = (G pour 1023 − G pour 0) / 1023.
:::

::: figure La consigne en fonction de N : la droite ne part pas de zéro mais de 10 °C
<svg viewBox="0 0 340 215"><title>Relation affine entre le mot N et la température, de 10 °C à 40 °C</title><line x1="50" y1="180" x2="328" y2="180" stroke="#0f172a" stroke-width="1.4"/><polygon points="328.0,180.0 320.8,176.5 320.8,183.5" fill="#0f172a"/><line x1="50" y1="180" x2="50" y2="14" stroke="#0f172a" stroke-width="1.4"/><polygon points="50.0,14.0 46.5,21.2 53.5,21.2" fill="#0f172a"/><line x1="50.0" y1="180" x2="310.0" y2="30" stroke="#ea580c" stroke-width="2.4"/><line x1="223.3" y1="180" x2="223.3" y2="80" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="50" y1="80" x2="223.3" y2="80" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="223.3" cy="80" r="3.5" fill="#ea580c"/><text x="44" y="184" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">10</text><text x="44" y="84" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">30</text><text x="44" y="34" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">40</text><line x1="46" y1="30" x2="54" y2="30" stroke="#0f172a" stroke-width="1.4"/><text x="50" y="196" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><text x="223.3" y="196" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">682</text><text x="310.0" y="196" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1023</text><line x1="310.0" y1="176" x2="310.0" y2="184" stroke="#0f172a" stroke-width="1.4"/><text x="70" y="18" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">T (°C)</text><text x="322" y="210" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">N</text></svg>
:::

La hauteur de départ de la droite est b = 10 ; la montée totale de 30 °C répartie sur 1023 pas donne a = 30/1023.

::: exemple La consigne pour N = 682
1. **b.** Pour N = 0 la consigne est 10 °C, donc b = 10.
2. **a.** La plage vaut 40 − 10 = 30 °C pour 1023, donc a = 30/1023.
3. **Valeur.** T = 30 × 682 / 1023 + 10 = 20 + 10 = **30 °C**.

:::

En MikroC on écrit `Tc = (30.0 / 1023.0) * N + 10;` (MikroPascal, avec N de type `word` et Tc réel : `Tc := (N * 30) / 1023 + 10;`).

La même idée place le doigt sur un **écran tactile** de 240 × 320 pixels : deux tensions Vx et Vy sont converties sur AN0 et AN1, puis Px = Nx × 240/1023 et Py = Ny × 320/1023 (ici b = 0). Une icône est touchée si **les deux** coordonnées sont dans son rectangle :

```
Px = (240.0 / 1023.0) * Nx;
Py = (320.0 / 1023.0) * Ny;
if ((Px > 50 && Px < 80) && (Py > 200 && Py < 230)) RB0_bit = 1;
else RB0_bit = 0;
```

::: piege La division entière qui annule tout
Écrit `(240 / 1023) * Nx`, le calcul divise deux entiers : 240 / 1023 vaut **0**, et Px reste nul. Les points décimaux de `240.0 / 1023.0` imposent un calcul réel.
:::

::: verifie
Une jauge indique de 0 à 100 % quand N va de 0 à 1023. Que valent a et b ?
---
**b = 0**, car N = 0 donne 0 %, et **a = 100/1023**, la plage divisée par 1023.
:::

::: retenir
G = a × N + b : b est la valeur à N = 0, a est la plage divisée par 1023.
:::

## 🔥 Réguler avec deux seuils autour d'une consigne

La consigne est Tc = 30 °C.
Si la résistance chauffait dès 29,9 °C et s'arrêtait à 30,1 °C, elle s'enclencherait sans cesse. Comment éviter ce battement ?

::: definition Deux seuils autour de la consigne
On choisit un **écart** e. La résistance est **mise sous tension** si Te < Tc − e, **mise hors tension** si Te > Tc + e. Entre les deux seuils, **son état ne change pas**. Te est la température mesurée.
:::

::: figure Avec Tc = 30 °C et e = 3 °C : la résistance s'allume sous 27 °C, s'éteint au-dessus de 33 °C, et garde son état entre les deux
<svg viewBox="0 0 340 200"><title>Température oscillant entre deux seuils et état de la résistance chauffante</title><line x1="40" y1="8" x2="40" y2="130" stroke="#0f172a" stroke-width="1.4"/><line x1="40" y1="130" x2="320" y2="130" stroke="#0f172a" stroke-width="1.4"/><line x1="40" y1="47.5" x2="310" y2="47.5" stroke="#dc2626" stroke-width="1.2" stroke-dasharray="6 4"/><line x1="40" y1="70" x2="310" y2="70" stroke="#475569" stroke-width="1" stroke-dasharray="2 3"/><line x1="40" y1="92.5" x2="310" y2="92.5" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="6 4"/><polyline points="40,115 100,47.5 110,40 180,92.5 190,100 250,47.5 260,40 300,70" fill="none" stroke="#0f172a" stroke-width="2.2"/><text x="34" y="51" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">33</text><text x="34" y="74" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">30</text><text x="34" y="96" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">27</text><text x="34" y="16" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">°C</text><text x="314" y="51" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">haut</text><text x="314" y="96" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">bas</text><text x="314" y="74" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">Tc</text><text x="318" y="144" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">temps</text><line x1="100" y1="47.5" x2="100" y2="172" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="3 3"/><line x1="180" y1="92.5" x2="180" y2="172" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="3 3"/><line x1="250" y1="47.5" x2="250" y2="172" stroke="#94a3b8" stroke-width="0.8" stroke-dasharray="3 3"/><polyline points="40,154 100,154 100,176 180,176 180,154 250,154 250,176 300,176" fill="none" stroke="#ea580c" stroke-width="2.4"/><text x="34" y="158" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">ON</text><text x="34" y="180" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">OFF</text><text x="170" y="195" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">résistance chauffante</text></svg>
:::

Compare le point où la courbe traverse 30 °C à la courbe orange : rien ne se passe à la consigne, les changements n'ont lieu qu'aux seuils bas et haut.

::: exemple Tc = 30 °C, e = 3 °C, résistance sur RC0
1. **Seuils.** Bas : 30 − 3 = 27 °C ; haut : 30 + 3 = 33 °C.
2. **Instructions.** Deux `if` séparés, **sans** `else`, pour que rien ne soit écrit entre les seuils :

```
if (Te < Tc - 3) RC0_bit = 1;
if (Te > Tc + 3) RC0_bit = 0;
```

3. **Lecture.** À 31 °C aucune des deux conditions n'est vraie : RC0 garde la valeur précédente, qui dépend de ce qui s'est passé avant.

:::

En MikroPascal : `if Te < Tc - 3 then ... ;` puis `if Te > Tc + 3 then ... ;`.

::: piege Ajouter un else au premier test
Avec `if (Te < Tc - 3) RC0_bit = 1; else RC0_bit = 0;`, la résistance s'arrête dès que Te repasse 27 °C : le seuil haut disparaît et le battement revient autour du seuil bas.
:::

::: verifie
Avec Tc = 20 et e = 2, la résistance est éteinte et Te = 19. Que se passe-t-il ?
---
Elle **reste éteinte** : 19 n'est pas inférieur à 18, et la zone entre 18 et 22 conserve l'état.
:::

::: retenir
Marche sous Tc − e, arrêt au-dessus de Tc + e, état conservé entre les deux.
:::

## 📟 Montrer le résultat : afficheur LCD et BCD

Le programme connaît la température, 25 °C, mais l'utilisateur ne voit rien.
Comment écrire ce nombre sur un afficheur LCD à 2 lignes de 16 caractères ?

::: definition Les instructions d'affichage
- `lcd_init();` initialise l'afficheur ; `lcd_cmd(_LCD_CLEAR);` l'efface ; `lcd_cmd(_LCD_CURSOR_OFF);` masque le curseur.
- `IntToStr(T, txt);` change l'entier T en texte ; `txt` se déclare `char txt[7];`.
- `lcd_out(ligne, colonne, texte);` écrit le texte à partir de cette position.

:::

`IntToStr` produit toujours **6 caractères**, complétés par des **espaces à gauche** (le septième élément marque la fin du texte). Les liaisons du LCD avec le port C se déclarent avant `main` par des lignes `sbit` (LCD_RS, LCD_EN, LCD_D4 à LCD_D7 et leurs directions).

::: figure L'afficheur après les deux lcd_out : le texte de 25 commence par quatre espaces
<svg viewBox="0 0 340 100"><title>Afficheur LCD de deux lignes et seize colonnes affichant T= puis le texte de 25</title><rect x="26" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="44" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="62" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="80" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="98" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="116" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="134" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="152" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="170" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="188" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="206" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="224" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="242" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="260" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="278" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="296" y="32" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="26" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="44" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="62" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="80" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="98" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="116" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="134" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="152" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="170" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="188" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="206" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="224" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="242" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="260" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="278" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><rect x="296" y="56" width="18" height="24" fill="#bbf7d0" stroke="#0f172a" stroke-width="1.4"/><text x="35" y="49" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">T</text><text x="53" y="49" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">=</text><text x="143" y="49" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">2</text><text x="161" y="49" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">5</text><text x="35" y="24" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><text x="53" y="24" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">2</text><text x="71" y="24" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">3</text><text x="89" y="24" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">4</text><text x="305" y="24" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">16</text><text x="14" y="48" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">L1</text><text x="14" y="72" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">L2</text><text x="170" y="94" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">"T=" en colonne 1, le texte de 25 à partir de la colonne 3</text></svg>
:::

`lcd_out(1, 3, txt)` place le **premier caractère** du texte en colonne 3 ; comme quatre espaces précèdent les chiffres, le « 2 » apparaît en colonne 7.

::: exemple Afficher la température 25
```
char txt[7];
lcd_init();
lcd_cmd(_LCD_CURSOR_OFF);
lcd_cmd(_LCD_CLEAR);
IntToStr(25, txt);
lcd_out(1, 1, "T=");
lcd_out(1, 3, txt);
```
1. Le texte de 25 est converti **avant** d'être écrit : `lcd_out` attend des caractères, pas un nombre.
2. « T= » occupe les colonnes 1 et 2.
3. `txt` démarre en colonne 3 et ses chiffres tombent en colonnes 7 et 8.

:::

Certains sujets affichent sur deux afficheurs 7 segments à décodeurs BCD. En MikroPascal, `Dec2Bcd(45)` rend `$45` : les dizaines dans les 4 bits hauts, les unités dans les 4 bits bas, ce qui revient à calculer dizaines × 16 + unités. La partie entière d'un réel s'obtient avec `byte(temperature)`. Pour un nombre à deux chiffres, `x div 10` donne les dizaines et `x mod 10` les unités : pour 45, ce sont 4 et 5.

::: piege Confondre ligne et colonne
`lcd_out(1, 2, txt)` écrit en **ligne 1, colonne 2**, et non en ligne 2 : le premier nombre est toujours la ligne.
:::

::: verifie
Quelle instruction écrit « Px= » au début de la deuxième ligne ?
---
`lcd_out(2, 1, "Px=");` : ligne 2, colonne 1.
:::

::: retenir
IntToStr convertit en 6 caractères, lcd_out(ligne, colonne, texte) les écrit.
:::

> 🏆 Du capteur à l'écran, tu sais maintenant convertir, ranger, calculer, réguler et afficher.
