# 🧮 Additionner, soustraire, comparer

> 💡 « Combien de kilomètres reste-t-il avant la panne sèche ? Pour répondre, l'ordinateur de bord doit additionner, soustraire, puis comparer. »

Le support est l'**ordinateur de bord** d'une voiture, qui gère l'autonomie de distance. Trois fonctions se suivent : **FP1** additionne la distance d'un complément de carburant (Nc) et l'autonomie initiale (Na) pour obtenir l'autonomie totale Nt ; **FP2** retranche la distance parcourue Np pour obtenir la distance restante Nr ; **FP3** compare Nr à une distance minimale Nm et allume un voyant. Chaque fonction se réalise avec des circuits intégrés ou avec un microcontrôleur.

> 🗡️ Les circuits sont étudiés par leurs broches et leur rôle, sans leur structure interne. Le manuel est un manuel d'**activités** sans corrigé : les nombres de ce cours sont des **valeurs d'illustration**. Une barre de négation s'écrit ici **/** : /B se lit « B barre ».

## ➕ L'additionneur 4 bits : le 74283

FP1 doit additionner deux nombres écrits en binaire. Sur 4 bits, chacun va de 0 à 15.

Que fait le circuit quand le résultat dépasse 15 ?

::: definition Additionneur complet 4 bits
Le **74283** additionne le mot **A** (a3 a2 a1 a0), le mot **B** (b3 b2 b1 b0) et la **retenue d'entrée C0**. Il donne le mot **S** (S3 S2 S1 S0) et la **retenue de sortie C4**, qui est le bit de poids le plus fort du résultat. Le résumé du manuel numérote aussi les bits de 1 à 4.
:::

::: figure Le 74283 : deux mots et une retenue entrent, un mot et une retenue sortent
<svg viewBox="0 0 390 210"><title>Symbole du 74283 avec ses numéros de broches</title><g transform="translate(40 0)"><rect x="120" y="30" width="100" height="150" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="170" y="100" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">74283</text><text x="170" y="118" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">Σ</text><polyline points="60 45 120 45" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 45 114 42 114 48" fill="#0f172a"/><text x="52" y="49" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">a3 a2 a1 a0</text><text x="128" y="49" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">A</text><polyline points="60 90 120 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 90 114 87 114 93" fill="#0f172a"/><text x="52" y="94" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">b3 b2 b1 b0</text><text x="128" y="94" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">B</text><polyline points="60 165 120 165" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 165 114 162 114 168" fill="#0f172a"/><text x="52" y="169" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">C0</text><text x="128" y="169" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">C0</text><polyline points="220 70 280 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="280 70 274 67 274 73" fill="#0f172a"/><text x="288" y="74" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">S3 … S0</text><text x="212" y="74" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">S</text><polyline points="220 150 280 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="280 150 274 147 274 153" fill="#0f172a"/><text x="288" y="154" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">C4</text><text x="212" y="154" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">C4</text><text x="90" y="38" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">12, 14, 3, 5</text><text x="90" y="83" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">11, 15, 2, 6</text><text x="90" y="158" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">7</text><text x="250" y="63" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">10, 13, 1, 4</text><text x="250" y="143" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">9</text><text x="170" y="20" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">4 bits + 4 bits + retenue</text><text x="170" y="200" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">broches citées du bit 3 au bit 0</text></g></svg>
:::

::: exemple Additionner 1010 et 0111, avec C0 = 0
1. **Lire les opérandes** : A = 1010 vaut 10 et B = 0111 vaut 7.
2. **Calculer** : 10 + 7 + 0 = 17, car C0 compte pour 1 seulement quand elle est à 1.
3. **Découper** : 17 = 16 + 1, et le poids 16 est celui de C4.
4. **Lire les sorties** : C4 = 1 et S = 0001.

:::

::: piege La retenue n'est pas un bit perdu
On croit que le résultat s'arrête aux 4 bits de S et que 10 + 7 « donne 1 ». Il manque C4 : le résultat se lit sur **5 bits**, C4 S3 S2 S1 S0.
:::

::: propriete Équation de l'addition
A + B + C0 = 16 × C4 + S, où A, B et S sont les valeurs des mots. La famille C-MOS offre la même fonction avec le **4008** (règle usuelle), alimenté de 3 V à 18 V environ.
:::

::: verifie
A = 1100, B = 0101 et C0 = 1. Que valent C4 et S ?
---
12 + 5 + 1 = 18 = 16 + 2, donc **C4 = 1** et **S = 0010**.
:::

## 🔗 Additionneurs en cascade

Dans la voiture, Nc et Na ont **8 bits** chacun : un seul 74283 ne suffit plus.

Comment les deux circuits se transmettent-ils la retenue ?

::: definition Mise en cascade
On place un circuit pour le **quartet de poids faible** (bits 3 à 0) et un autre pour le **quartet de poids fort** (bits 7 à 4). La **sortie C4 du premier** est reliée à l'**entrée C0 du second**. La C0 du premier est à la **masse**.
:::

::: figure La retenue passe des poids faibles aux poids forts, comme dans une addition posée
<svg viewBox="0 0 360 190"><title>Deux additionneurs 4 bits en cascade</title><rect x="50" y="60" width="100" height="60" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="100" y="86" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">74283</text><text x="100" y="104" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">poids forts</text><rect x="220" y="60" width="100" height="60" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="270" y="86" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">74283</text><text x="270" y="104" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">poids faibles</text><polyline points="70 30 70 60" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="70 60 67 54 73 54" fill="#0f172a"/><polyline points="120 30 120 60" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 60 117 54 123 54" fill="#0f172a"/><text x="70" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">a7…a4</text><text x="125" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">b7…b4</text><polyline points="240 30 240 60" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="240 60 237 54 243 54" fill="#0f172a"/><polyline points="290 30 290 60" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="290 60 287 54 293 54" fill="#0f172a"/><text x="240" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">a3…a0</text><text x="295" y="22" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">b3…b0</text><polyline points="220 90 150 90" fill="none" stroke="#b91c1c" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="150 90 156 87 156 93" fill="#b91c1c"/><text x="185" y="82" font-size="10" font-weight="700" text-anchor="middle" fill="#b91c1c">C4 → C0</text><polyline points="350 90 320 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="320 90 326 87 326 93" fill="#0f172a"/><polyline points="350 90 350 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="342 115 358 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="345 119 355 119" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="345" y="135" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">C0 = 0</text><polyline points="50 90 20 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="20 90 26 87 26 93" fill="#0f172a"/><text x="14" y="80" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">C8</text><polyline points="100 120 100 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="100 150 97 144 103 144" fill="#0f172a"/><polyline points="270 120 270 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="270 150 267 144 273 144" fill="#0f172a"/><text x="100" y="166" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">S7…S4</text><text x="270" y="166" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">S3…S0</text><text x="180" y="185" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">résultat sur 9 bits : C8 S7 … S0</text></svg>
:::

::: exemple Additionner 184 et 105
1. **Découper** : 184 = 1011 1000 et 105 = 0110 1001.
2. **Poids faibles** : 1000 + 1001 = 8 + 9 = 17, donc S3…S0 = 0001 et retenue 1.
3. **Poids forts** : 1011 + 0110 + 1 = 11 + 6 + 1 = 18, donc S7…S4 = 0010 et C8 = 1.
4. **Lire** : C8 S = 1 0010 0001, soit 256 + 33 = 289, ce qui est bien 184 + 105.

:::

::: piege Oublier la liaison de retenue
Deux circuits posés côte à côte sans liaison additionnent chaque quartet à part. Le résultat reste juste tant que les poids faibles ne débordent pas, ce qui cache le défaut : on le teste avec une addition **qui produit une retenue**.
:::

::: propriete Nombre de circuits
Pour des mots de n bits, il faut un 74283 par tranche de 4 bits : deux pour 8 bits, trois pour 12 bits. La somme de deux mots de 8 bits tient sur **9 bits** (C8 en tête).
:::

::: verifie
Deux mots de 8 bits valent 255 chacun. Combien de bits faut-il pour écrire leur somme, et que vaut C8 ?
---
255 + 255 = 510, qui dépasse 255 : il faut **9 bits**, et **C8 = 1** (510 = 256 + 254).
:::

## 🔟 Additionner en BCD : le 4560 et la correction

Le conducteur lit des chiffres décimaux, saisis et affichés en **BCD** : chaque chiffre de 0 à 9 sur 4 bits.

Que se passe-t-il quand un additionneur binaire additionne 8 et 5 ?

::: definition Addition BCD et additionneur 4560
Le **4560** additionne deux chiffres BCD A (A4…A1) et B (B4…B1) et la retenue d'entrée CI. Il donne le chiffre BCD S (S4…S1) et la **retenue décimale CO**, qui vaut 1 quand la somme atteint 10. Avec des 74283, on obtient le même résultat en **ajoutant 6 (0110)** à la somme binaire quand elle n'est pas un chiffre : on note **CR** ce signal de correction. Pour l'affichage, un décodeur **4511** transforme chaque chiffre BCD en segments (LT et BI à Vcc, LE à la masse).
:::

Avec S = S3 S2 S1 S0 la somme du premier additionneur, la correction est nécessaire si elle dépasse 9 **ou** s'il y a une retenue C4 (« + » se lit OU, « · » se lit ET) :

$$ CR = C4 + S3 · (S2 + S1) $$

Avec des sorties numérotées de 1 à 4, comme dans des sujets d'examen, c'est CR = C4 + S4 · (S3 + S2).

Pour ajouter 0110, on relie **CR** aux entrées b2 et b1 (poids 4 et 2) du second additionneur ; b3 et b0 sont à la **masse**, comme son C0. Quand CR = 0, il ajoute 0000 et recopie la somme. Sa propre retenue de sortie, qui peut valoir 1, n'entre pas dans le résultat : la retenue décimale, c'est CR.

::: figure La logique fabrique CR ; le second additionneur ajoute alors 0110, et CR sert de retenue décimale
<svg viewBox="0 0 380 330"><title>Additionneur BCD : un premier 74283, une logique de correction, un second 74283</title><rect x="100" y="40" width="150" height="44" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="175" y="58" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">74283 n° 1</text><text x="175" y="74" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">somme binaire</text><polyline points="140 16 140 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="140 40 137 34 143 34" fill="#0f172a"/><polyline points="210 16 210 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="210 40 207 34 213 34" fill="#0f172a"/><text x="140" y="12" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">chiffre A</text><text x="210" y="12" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">chiffre B</text><polyline points="120 84 120 250" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="120 250 117 244 123 244" fill="#0f172a"/><text x="114" y="110" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">S3…S0</text><polyline points="170 84 170 121 217 121" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="192 84 192 135 217 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="174" y="100" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">S2</text><text x="196" y="100" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">S1</text><path d="M 212 114 q 12 14 0 28 q 24 0 34 -14 q -10 -14 -34 -14 z" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><polyline points="246 128 262 128 262 152 270 152" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="158 84 158 166 270 166" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="164" y="178" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">S3</text><path d="M 270 145 h 16 a 14 14 0 0 1 0 28 h -16 z" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><polyline points="300 159 308 159 308 187 294 187" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="250 62 350 62 350 201 294 201" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="344" y="56" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">C4</text><path d="M 300 180 q -12 14 0 28 q -24 0 -34 -14 q 10 -14 34 -14 z" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><polyline points="266 194 236 194 236 270" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="230" y="188" font-size="11" font-weight="700" text-anchor="end" fill="#b91c1c">CR</text><polyline points="236 270 200 270" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="200 270 206 267 206 273" fill="#0f172a"/><text x="290" y="274" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ajoute 0110 si CR = 1</text><rect x="70" y="250" width="130" height="44" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="135" y="268" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">74283 n° 2</text><text x="135" y="284" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">correction</text><polyline points="135 294 135 312" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="135 312 132 306 138 306" fill="#0f172a"/><text x="135" y="325" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">chiffre des unités</text><polyline points="236 230 300 230" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="300 230 294 227 294 233" fill="#0f172a"/><text x="306" y="234" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">dizaine</text><circle cx="236" cy="230" r="2.5" fill="#0f172a"/></svg>
:::

::: exemple 8 + 5 en BCD
1. **Somme binaire** : 1000 + 0101 = 1101, soit 13, avec C4 = 0.
2. **Tester** : S3 = 1 et S2 = 1, donc CR = 1 : 1101 n'est pas un chiffre.
3. **Corriger** : 1101 + 0110 = 1 0011. Les 4 bits 0011 valent 3.
4. **Lire** : dizaine CR = 1, unité 3, donc **13**.

:::

::: exemple Deux chiffres : 58 + 67 avec deux 4560
1. **Unités** : 8 + 7 = 15, donc le premier 4560 donne 5 et CO = 1.
2. **Dizaines** : la CO des unités entre sur CI : 5 + 6 + 1 = 12, donc 2 et CO = 1.
3. **Centaines** : la dernière CO vaut 1. On affiche **125**, avec trois 4511.

:::

::: piege Tester seulement « la somme dépasse 9 » sur S
Avec 9 + 8 = 17, le premier additionneur donne S = 0001 et C4 = 1. S seul ressemble à un chiffre, mais la somme vaut 17 : il faut corriger (0001 + 0110 = 0111, et l'on affiche 17). C'est pourquoi **C4** figure dans CR.
:::

::: retenir
Somme binaire de 10 à 19 ⇒ CR = 1, on ajoute 6, et CR devient la retenue vers le chiffre suivant.
:::

::: verifie
Le premier additionneur donne C4 = 0 et S = 1001. Faut-il corriger ?
---
**Non** : S3 = 1 mais S2 = 0 et S1 = 0, donc CR = 0. La somme vaut 9, qui est déjà un chiffre BCD.
:::

## ➖ Soustraire avec un additionneur : le complément à 2

FP2 calcule Nr = Nt − Np, mais on ne dispose que d'additionneurs.

Comment leur faire soustraire ?

::: definition Complément à 2
L'**opposé** d'un mot B s'obtient en **inversant tous ses bits** (complément à 1) puis en **ajoutant 1**. Ainsi A − B = A + /B + 1. Sur 8 bits, le bit **S7** est le **bit de signe** (0 : positif ; 1 : négatif) et les valeurs signées vont de −128 à +127.
:::

::: figure Les inverseurs donnent /B et l'entrée C0 fournit le « + 1 »
<svg viewBox="0 0 340 230"><title>Soustraction : inverseurs sur B et retenue d'entrée à 1</title><rect x="150" y="80" width="110" height="70" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="205" y="110" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">2 × 74283</text><text x="205" y="128" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">en cascade</text><polyline points="30 95 150 95" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="150 95 144 92 144 98" fill="#0f172a"/><text x="24" y="99" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">A</text><polyline points="30 135 66 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="66 122 66 148 90 135" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><circle cx="94" cy="135" r="4" fill="#fff" stroke="#0f172a" stroke-width="1.5"/><polyline points="98 135 150 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="150 135 144 132 144 138" fill="#0f172a"/><text x="24" y="139" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">B</text><text x="124" y="128" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">/B</text><text x="78" y="165" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">8 inverseurs</text><polyline points="205 185 205 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="205 150 202 156 208 156" fill="#0f172a"/><text x="205" y="202" font-size="11" font-weight="700" text-anchor="middle" fill="#b91c1c">C0 = 1</text><polyline points="260 115 300 115" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="300 115 294 112 294 118" fill="#0f172a"/><text x="305" y="119" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">S7…S0</text><text x="170" y="30" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">A − B = A + /B + 1</text><text x="205" y="60" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">S7 = bit de signe</text></svg>
:::

::: exemple Calculer 93 − 58 sur 8 bits
1. **Écrire** : A = 93 = 0101 1101 et B = 58 = 0011 1010.
2. **Inverser** : /B = 1100 0101, grâce aux 8 inverseurs.
3. **Additionner** avec C0 = 1 : 0101 1101 + 1100 0101 + 1 = 1 0010 0011.
4. **Ignorer** la retenue C8 et lire S = 0010 0011 : S7 = 0, donc **+35**.

:::

::: exemple Un résultat négatif : 40 − 75
1. **Calculer** : le montage fournit S = 1101 1101, avec C8 = 0.
2. **Lire le signe** : S7 = 1, donc le résultat est négatif.
3. **Retrouver la valeur** : inverser S donne 0010 0010, ajouter 1 donne 0010 0011, soit 35. Le résultat est **−35**.

:::

::: piege Oublier le « + 1 »
Avec les inverseurs seuls et C0 à la masse, on calcule A + /B = A − B − 1 : tous les résultats sont trop petits d'une unité. L'entrée C0 de l'étage faible doit être à **Vcc**.
:::

::: propriete Lire le résultat
Pour des opérandes positifs de 0 à 127, S se lit en complément à 2 : si S7 = 1, la valeur est S − 256, et la retenue C8 ne fait pas partie du résultat.
:::

::: verifie
Sur 8 bits, comment s'écrit −1 ?
---
1 = 0000 0001 ; on inverse (1111 1110) puis on ajoute 1 : **1111 1111**.
:::

## ⚖️ Comparer deux mots : le 7485

FP3 doit allumer le voyant quand la distance restante devient inférieure au minimum.

Quel circuit dit lequel de deux nombres est le plus grand ?

::: definition Comparateur 4 bits
Le **7485** compare les mots A et B de 4 bits et, en câblage normal, active une sortie : **QA>B**, **QA=B** ou **QA<B**. Il possède aussi trois **entrées de mise en cascade** A>B, A=B et A<B. Si les mots diffèrent, la réponse ne dépend que d'eux. S'ils sont égaux, elle dépend de ces entrées : la sortie QA=B ne prend 1 que si l'entrée A=B est à 1.
:::

| Comparaison des mots | Entrées de cascade | Sortie à 1 |
| --- | --- | --- |
| A > B | indifférentes | QA>B |
| A < B | indifférentes | QA<B |
| A = B | A=B à 1 | QA=B |
| A = B | A>B seule à 1 | QA>B |
| A = B | A<B seule à 1 | QA<B |
| A = B | A>B et A<B à 1, A=B à 0 | aucune |
| A = B | les trois à 0 | QA>B et QA<B |

Les deux dernières lignes sont des câblages anormaux : on les reconnaît à zéro ou deux sorties actives.

Broches : A0 à A3 en 10, 12, 13, 15 ; B0 à B3 en 9, 11, 14, 1 ; entrées de cascade A<B 2, A=B 3, A>B 4 ; sorties QA<B 7, QA=B 6, QA>B 5.

::: exemple Comparer 1001 et 0110
1. **Comparer les poids forts** : A3 = 1 et B3 = 0.
2. **Conclure** : A (9) est supérieur à B (6), quelles que soient les entrées de cascade.
3. **Lire** : QA>B = 1, les deux autres sorties à 0.

:::

::: piege Croire les entrées de cascade prioritaires
Une entrée A>B à 1 ne force pas la sortie QA>B. Les entrées de cascade ne départagent que deux mots **égaux**. Un C-MOS équivalent existe (le **4585**, règle usuelle), à câbler d'après sa propre fiche.
:::

::: verifie
A = 0101, B = 0101, entrée A=B à 1, les deux autres à 0. Quelle sortie passe à 1 ?
---
Les mots sont égaux, l'entrée A=B commande : **QA=B = 1**.
:::

## 🪜 Comparer en cascade

Nr et Nm ont 8 bits : il faut deux 7485.

Qui décide quand les quartets de poids fort sont égaux ?

::: definition Cascade de comparateurs
Les **sorties** du 7485 de **poids faible** sont reliées aux **entrées de cascade** du 7485 de **poids fort**, chacune à son homologue. Le résultat final se lit sur le circuit de poids fort. L'étage de poids faible n'a pas de prédécesseur : son entrée **A=B est à Vcc**, ses entrées **A>B et A<B à la masse**.
:::

::: figure Le circuit de poids fort décide ; il consulte le faible seulement à égalité
<svg viewBox="0 0 380 210"><title>Deux comparateurs 7485 en cascade</title><rect x="60" y="55" width="90" height="110" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="105" y="100" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">7485</text><text x="105" y="118" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">poids faibles</text><rect x="240" y="55" width="90" height="110" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="285" y="100" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">7485</text><text x="285" y="118" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">poids forts</text><polyline points="105 28 105 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="105 55 102 49 108 49" fill="#0f172a"/><text x="105" y="20" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">A3…A0 ; B3…B0</text><polyline points="285 28 285 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="285 55 282 49 288 49" fill="#0f172a"/><text x="285" y="20" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">A7…A4 ; B7…B4</text><polyline points="20 75 60 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="60 75 54 72 54 78" fill="#0f172a"/><text x="16" y="79" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">0</text><text x="64" y="79" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">&gt;</text><polyline points="20 130 60 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="60 130 54 127 54 133" fill="#0f172a"/><text x="16" y="134" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">1</text><text x="64" y="134" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">=</text><polyline points="20 150 60 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="60 150 54 147 54 153" fill="#0f172a"/><text x="16" y="154" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">0</text><text x="64" y="154" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">&lt;</text><polyline points="150 75 240 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="240 75 234 72 234 78" fill="#0f172a"/><text x="145" y="79" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">&gt;</text><text x="244" y="79" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">&gt;</text><polyline points="150 130 240 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="240 130 234 127 234 133" fill="#0f172a"/><text x="145" y="134" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">=</text><text x="244" y="134" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">=</text><polyline points="150 150 240 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="240 150 234 147 234 153" fill="#0f172a"/><text x="145" y="154" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">&lt;</text><text x="244" y="154" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">&lt;</text><polyline points="330 75 360 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="360 75 354 72 354 78" fill="#0f172a"/><text x="364" y="79" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">&gt;</text><polyline points="330 130 360 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="360 130 354 127 354 133" fill="#0f172a"/><text x="364" y="134" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">=</text><polyline points="330 150 360 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="360 150 354 147 354 153" fill="#0f172a"/><text x="364" y="154" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">&lt;</text><text x="195" y="190" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">les sorties du faible entrent dans le fort</text></svg>
:::

::: exemple Comparer 0111 0010 et 0111 1001
1. **Poids faible** : 0010 < 1001, donc le premier circuit active QA<B.
2. **Poids fort** : 0111 = 0111, donc le second circuit suit ses entrées de cascade.
3. **Conclure** : il reçoit A<B, et le résultat final est **A < B** (114 < 121).

:::

::: piege Câbler la cascade à l'envers
On croit logique de faire passer le résultat « du fort vers le faible ». C'est l'inverse : les poids forts ont le dernier mot, donc c'est leur circuit qui doit recevoir le résultat du faible.
:::

::: verifie
A = 1000 0000 et B = 0111 1111. Quel circuit décide, et quel est le résultat ?
---
Les quartets forts diffèrent (1000 > 0111) : le circuit de **poids fort** décide seul, **A > B**, sans regarder le faible.
:::

## 💻 La solution programmée en MikroC

Le **PIC16F877A** peut remplacer les trois montages.

Comment garder la retenue d'une addition et comparer deux ports ?

::: definition Ports et types
Une variable déclarée `at` un port désigne ce port. Un `char` tient sur 8 bits (0 à 255) ; un `int` sur 16 bits. Un bit de TRIS à 1 met la broche en entrée.
:::

L'addition : Nc sur le port C, Na sur le port D, Nt sur 9 LED (8 sur le port B, la 9e sur RA0).

```c
int Nt;
char Na at PORTD;
char Nc at PORTC;
void main() {
  TRISC = 0xFF; TRISD = 0xFF;   // entrées
  TRISB = 0; TRISA.B0 = 0;      // sorties
  PORTB = 0; PORTA.B0 = 0;
  while (1) {
    Nt = Na;                    // copie dans 16 bits
    Nt = Nt + Nc;               // la retenue est gardée
    PORTB = Nt;                 // 8 bits de poids faible
    PORTA.B0 = Nt >> 8;         // 9e bit
  }
}
```

La soustraction tient en une ligne, `Nr = Nt - Np;` avec des `char` : le résultat sur 8 bits est déjà en complément à 2.

La comparaison, avec une entrée de validation EV sur RE0 et les LED H1, H2, H3 sur RA0, RA1, RA2 :

```c
char Nr at PORTB;
char Nm at PORTC;
sbit H1 at PORTA.B0;
sbit H2 at PORTA.B1;
sbit H3 at PORTA.B2;
sbit EV at PORTE.B0;
void main() {
  TRISB = 0xFF; TRISC = 0xFF;
  TRISE.B0 = 1; ADCON1 = 7;     // PORTE en numérique
  TRISA = 0; PORTA = 0;
  while (1) {
    while (EV == 1) {
      if (Nr == Nm) { H1 = 0; H2 = 1; H3 = 0; }
      if (Nr > Nm)  { H1 = 1; H2 = 0; H3 = 0; }
      if (Nr < Nm)  { H1 = 0; H2 = 0; H3 = 1; }
    }
  }
}
```

Les sujets officiels programment en **MikroPascal** (`byte`, `:=`, `=`, `begin … end`, table au chapitre 26).

::: exemple Tracer l'addition avec Nc = 200 et Na = 90
1. **Copier** : Nt = 90.
2. **Additionner** : Nt = 90 + 200 = 290, possible car Nt est un `int`.
3. **Afficher** : 290 = 256 + 34, donc PORTB reçoit 34 et RA0 passe à 1.

:::

::: piege Faire la somme dans un char
Si Nt était un `char`, 290 deviendrait 34 et la retenue disparaîtrait. Le type de la variable qui reçoit la somme doit couvrir le plus grand résultat (510).
:::

::: verifie
Que font les LED quand EV passe à 0 après une comparaison ?
---
La boucle `while (EV == 1)` n'est plus exécutée : aucune instruction ne modifie les LED, qui **gardent leur dernier état**.
:::
