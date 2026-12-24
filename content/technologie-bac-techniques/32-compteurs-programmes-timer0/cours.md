# 🔢 Compter avec le microcontrôleur : le Timer0 en mode compteur

> 💡 « La roue tourne, le capteur à effet Hall envoie des impulsions, et le tableau de bord affiche des kilomètres. Qui les compte ? »

Le chapitre 31 comptait avec des **circuits intégrés**. Ici, c'est le **PIC 16F876A** qui compte, avec deux moyens : le compteur **TMR0** du Timer0, puis l'**interruption** sur RB0. Les supports sont le compteur d'une voiture : distance parcourue et autonomie restante.

> 🗡️ Les programmes sont en **MikroC** ; les sujets d'examen utilisent le **MikroPascal** (table d'équivalence au chapitre 26). Le manuel est un manuel d'**activités** sans corrigé : les programmes et les nombres d'entraînement de ce cours sont établis avec les règles usuelles du PIC, et les valeurs choisies sont des **illustrations**.

## 📡 Compter des impulsions sur RA4

Un capteur à effet Hall envoie une impulsion à chaque passage d'un aimant fixé sur la roue.
Comment le PIC les compte-t-il sans que le programme surveille lui-même le signal ?

::: definition Le Timer0 en mode compteur
Avec **T0CS = 1** (bit 5 d'OPTION_REG), **TMR0** avance à chaque impulsion reçue sur la broche **RA4/T0CKI**. Le bit **T0SE** (bit 4) choisit le front compté : **0** pour le front montant, **1** pour le front descendant.
:::

::: figure Le capteur entre par RA4 et le résultat sort en BCD sur RB0 à RB3
<svg viewBox="0 0 400 132"><title>Le capteur envoie ses impulsions sur RA4, le PIC commande un afficheur</title><rect x="8" y="55" width="86" height="40" fill="#fef3c7" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="51" y="72" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">capteur</text><text x="51" y="87" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">(impulsions)</text><polyline points="94 75 146 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="150 75 144 72 144 78" fill="#0f172a"/><text x="122" y="68" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">RA4</text><rect x="150" y="35" width="110" height="80" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="205" y="68" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">PIC16F876A</text><text x="205" y="86" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">Timer0 (TMR0)</text><polyline points="260 75 326 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="330 75 324 72 324 78" fill="#0f172a"/><text x="295" y="68" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">RB0–RB3</text><text x="295" y="90" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">code BCD</text><rect x="330" y="45" width="62" height="60" fill="#dcfce7" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="361" y="82" font-size="28" font-weight="700" text-anchor="middle" fill="#0f172a">8</text><text x="361" y="122" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">afficheur</text></svg>
:::

Sur le schéma, RA4 est une **entrée** (bit 4 de TRISA à 1) et RB0 à RB3 sont des **sorties** (bits de TRISB à 0). Le registre **OPTION_REG** se lit comme au chapitre 27 : /RBPU, INTEDG, T0CS, T0SE, PSA, PS2, PS1, PS0 (« / » se lit « barre »).

::: figure Le même signal compté sur ses montées (a) ou sur ses descentes (b)
<svg viewBox="0 0 340 168"><title>TMR0 avance au front montant ou au front descendant selon T0SE</title><polyline points="30 50 60 50 60 22 90 22 90 50 120 50 120 22 150 22 150 50 180 50 180 22 210 22 210 50 240 50 240 22 270 22 270 50 300 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="40" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">RA4</text><polyline points="60 22 60 96" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="90 50 90 140" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="120 22 120 96" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="150 50 150 140" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="180 22 180 96" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="210 50 210 140" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="240 22 240 96" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="270 50 270 140" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="8" y="89" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">(a)</text><rect x="48" y="74" width="12" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="54.0" y="89" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><rect x="60" y="74" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="90.0" y="89" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><rect x="120" y="74" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="150.0" y="89" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">2</text><rect x="180" y="74" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="210.0" y="89" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><rect x="240" y="74" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="270.0" y="89" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><text x="8" y="133" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">(b)</text><rect x="48" y="118" width="42" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="69.0" y="133" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><rect x="90" y="118" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="120.0" y="133" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><rect x="150" y="118" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="180.0" y="133" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">2</text><rect x="210" y="118" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="240.0" y="133" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><rect x="270" y="118" width="30" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="285.0" y="133" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><text x="170" y="160" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">(a) T0SE = 0 : front montant     (b) T0SE = 1 : front descendant</text></svg>
:::

Chaque case donne la valeur de TMR0 : en (a) il change aux montées de RA4, en (b) aux descentes.

::: exemple Construire OPTION_REG pour compter chaque impulsion au front montant
1. **Bits 7 et 6** : /RBPU = 1 et INTEDG = 1, les valeurs des tableaux du manuel ; on n'utilise ici ni les résistances de rappel ni l'interruption INT.
2. **Bits 5 et 4** : T0CS = 1 (compteur) et T0SE = 0 (montant).
3. **Bits 3 à 0** : PSA = 1, sans prédivision : une impulsion fait avancer TMR0 de 1 ; PS2-PS0 ne servent pas, on met 000.
4. **Résultat** : 1110 1000, soit **0xE8** (en MikroPascal, $E8).

:::

::: piege Laisser T0CS à 0
Avec T0CS = 0, TMR0 compte l'horloge interne et ignore RA4 : le capteur semble sans effet. Le réflexe tente, car c'est la valeur des temporisations du chapitre 27. Pour compter des évènements, il faut **T0CS = 1**.
:::

::: verifie
Que change OPTION_REG = 0xF8 par rapport à 0xE8 ?
---
0xF8 = 1111 1000 : seul le bit 4 passe à 1. **T0SE = 1**, TMR0 compte désormais les **fronts descendants**, toujours sans prédivision.
:::

::: retenir
Compteur : T0CS = 1, impulsions sur RA4, front choisi par T0SE.
:::

## 🔄 Lire TMR0 : un compteur modulo N

Une roue d'illustration porte 5 aimants : un tour donne 5 impulsions, et l'afficheur doit repartir de 0 après 4.
Comment arrêter le cycle avant la fin naturelle de TMR0 ?

::: definition Modulo N avec TMR0
TMR0 compte seul de 0 à 255. Pour un **modulo N**, le programme **remet TMR0 à 0** dès qu'il lit la valeur **N** : le cycle affiché va de 0 à N − 1.
:::

::: figure TMR0 compte de 0 à 4 ; à la 5e impulsion il est aussitôt ramené à 0
<svg viewBox="0 0 400 154"><title>TMR0 compte de 0 à 4 puis est remis à zéro : la valeur 5 ne dure pas</title><polyline points="36 130 36 20" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="36 130 390 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="30" y="14" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">TMR0</text><text x="394" y="120" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">impulsions</text><text x="28" y="134" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">0</text><polyline points="33 130 36 130" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="28" y="114" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">1</text><polyline points="33 110 36 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="28" y="94" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">2</text><polyline points="33 90 36 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="28" y="74" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">3</text><polyline points="33 70 36 70" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="28" y="54" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">4</text><polyline points="33 50 36 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="28" y="34" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">5</text><polyline points="33 30 36 30" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polyline points="36 130 66 130 66 110 96 110 96 90 126 90 126 70 156 70 156 50 186 50 186 130 216 130 216 110 246 110 246 90 276 90 276 70 306 70 306 50 336 50 336 130 366 130" fill="none" stroke="#0f6e56" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><polyline points="36 30 366 30" fill="none" stroke="#b91c1c" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="372" y="34" font-size="11" font-weight="700" text-anchor="start" fill="#b91c1c">5</text><text x="66" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><text x="96" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">2</text><text x="126" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">3</text><text x="156" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">4</text><text x="186" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">5</text><text x="216" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">6</text><text x="246" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">7</text><text x="276" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">8</text><text x="306" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">9</text><text x="336" y="145" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">10</text></svg>
:::

La marche à 5 n'apparaît pas : le programme remet TMR0 à 0 avant d'afficher.

```c
void main() {
  TRISB = 0;  TRISA = 0xFF;
  OPTION_REG = 0xE8;          // compteur, front montant, sans prédivision
  TMR0 = 0;
  while (1) {
    if (TMR0 == 5) TMR0 = 0;  // modulo 5
    PORTB = TMR0;             // chiffre en BCD
  }
}
```

::: exemple 12 impulsions depuis 0
1. **Cycle** : 0, 1, 2, 3, 4 : cinq états, car 5 est effacé aussitôt.
2. **Cycles entiers** : 12 = 2 × 5 + 2, deux retours à zéro.
3. **Affichage** : le reste, **2**.

:::

::: piege Tester la mauvaise valeur
Écrire `if (TMR0 == 4) TMR0 = 0;` tente, parce que 4 est le plus grand chiffre du cycle. Mais 4 est alors effacé avant d'être affiché : le cycle n'a plus que 4 états. On teste **N**, ici 5.
:::

::: verifie
Quel test écrire pour un compteur qui affiche 0 à 8 puis recommence ?
---
Le cycle a 9 états, de 0 à 8 : on remet à zéro à la lecture de la valeur suivante, `if (TMR0 == 9) TMR0 = 0;`.
:::

::: retenir
Modulo N : tester TMR0 == N, puis TMR0 = 0.
:::

## ➗ Pré-diviser : une unité pour plusieurs impulsions

Sur la voiture, le capteur fournit **256 impulsions par kilomètre**.
Comment faire avancer TMR0 d'une unité par kilomètre ?

::: definition Le prédiviseur en mode compteur
Avec **PSA = 0**, TMR0 avance de 1 toutes les **DIV** impulsions reçues sur RA4. DIV vaut 2, 4, 8, 16, 32, 64, 128 ou 256 pour PS2-PS0 de 000 à 111 (même table qu'au chapitre 27). Avec PSA = 1, DIV = 1.
:::

::: figure Le prédiviseur regroupe les impulsions avant TMR0, puis le programme reporte les dizaines dans n
<svg viewBox="0 0 420 102"><title>Prédiviseur, TMR0 puis variable n : le compte dépasse 256</title><text x="30" y="36" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">RA4</text><polyline points="45 32 86 32" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="90 32 84 29 84 35" fill="#0f172a"/><text x="62" y="50" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">impulsions</text><rect x="90" y="14" width="90" height="36" fill="#dcfce7" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="135" y="36" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">÷ DIV</text><polyline points="180 32 226 32" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="230 32 224 29 224 35" fill="#0f172a"/><rect x="230" y="14" width="70" height="36" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="265" y="36" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">TMR0</text><polyline points="300 32 340 32" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="344 32 338 29 338 35" fill="#0f172a"/><rect x="344" y="14" width="66" height="36" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="377" y="36" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">n</text><text x="135" y="66" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">prédiviseur (matériel)</text><text x="265" y="66" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0 à 9</text><text x="377" y="66" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">logiciel</text><text x="322" y="24" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">10</text><text x="230" y="92" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">compte affiché : i = TMR0 + n × 10</text></svg>
:::

::: exemple Une voiture parcourt une distance avec DIV = 256
1. **Choisir DIV** : 256 impulsions valent 1 km, donc DIV = 256, soit PSA = 0 et PS2-PS0 = 111.
2. **OPTION_REG** : 1110 0111, soit **0xE7**.
3. **Après 1 800 impulsions** : TMR0 = 7, car 7 × 256 = 1 792 ; les 8 impulsions restantes attendent dans le prédiviseur.

:::

::: piege Croire que TMR0 compte chaque impulsion
Avec le prédiviseur, lire TMR0 = 7 ne signifie pas 7 impulsions : il faut multiplier par DIV, à quelques impulsions près. Et PSA = 1 supprime la division quelle que soit la valeur de PS2-PS0.
:::

::: verifie
Un capteur donne 32 impulsions par mètre de câble et TMR0 doit compter les mètres. Que valent PSA et PS2-PS0 ?
---
DIV = 32 : il faut le prédiviseur, donc **PSA = 0**, et 32 correspond à **PS2-PS0 = 100**.
:::

::: retenir
PSA = 0 : TMR0 avance toutes les DIV impulsions.
:::

## 📈 Dépasser 256 : TMR0 et une variable

Un compteur journalier doit afficher jusqu'à 9 999 km, alors que TMR0 s'arrête à 255.
Comment garder le compte au-delà ?

::: definition Compteur de modulo supérieur à 256
On fait de TMR0 le chiffre des unités : quand **TMR0 == 10**, on le remet à 0 et on ajoute 1 à une variable **n**. Le compte vaut alors **i = TMR0 + n × 10**.
:::

```c
sbit RAZ at PORTA.B0;
int i, n;
ADCON1 = 0x86;   // RA0 en entrée logique (chapitre 26)
n = 0;  TMR0 = 0;
while (1) {
  if (TMR0 == 10) { TMR0 = 0;  n = n + 1; }
  if (RAZ == 1)   { TMR0 = 0;  n = 0; }   // remise à zéro manuelle
  i = TMR0 + n * 10;
}
```

La figure de la notion précédente montre la chaîne complète : TMR0 transmet les dizaines à n. Le bouton RAZ, câblé avec une résistance vers la masse, vaut 1 quand on appuie.

::: exemple 437 km
1. **Dizaines** : n a été incrémenté 43 fois.
2. **Unités** : TMR0 vaut 7.
3. **Compte** : i = 7 + 43 × 10 = **437**.

:::

::: piege Choisir un type trop petit
Déclarer n en `char` (0 à 255) tente, car n avance lentement. Mais n repart de 0 après 255, soit à partir de 2 560 km le compte est faux. Ici n et i sont des **int**.
:::

::: verifie
À un instant, n = 120 et TMR0 = 3. Quelle valeur a i, et quel est le rôle de chaque terme ?
---
i = 3 + 120 × 10 = **1 203** : TMR0 donne le chiffre des unités, n le nombre de dizaines.
:::

::: retenir
i = TMR0 + n × 10, avec TMR0 remis à 0 à chaque dizaine.
:::

## ✂️ Séparer les chiffres : division et reste

Le nombre i = 4 072 doit être envoyé sur quatre afficheurs, un chiffre chacun.
Comment isoler chaque chiffre ?

::: definition Division entière et reste
En MikroC, `/` donne le quotient entier de deux entiers et `%` le reste. En MikroPascal, ce sont `div` et `mod`.
:::

::: figure Chaque chiffre de 4 072 s'obtient par une division puis un reste
<svg viewBox="0 0 340 118"><title>Les quatre chiffres de 4 072</title><text x="170" y="18" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">i = 4 072</text><polyline points="170 26 47 44" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="12" y="44" width="70" height="34" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="47" y="67" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><text x="47" y="94" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">mil</text><text x="47" y="110" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">i / 1000</text><polyline points="170 26 129 44" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="94" y="44" width="70" height="34" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="129" y="67" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="129" y="94" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">cent</text><text x="129" y="110" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">(i / 100) % 10</text><polyline points="170 26 211 44" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="176" y="44" width="70" height="34" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="211" y="67" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">7</text><text x="211" y="94" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">diz</text><text x="211" y="110" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">(i / 10) % 10</text><polyline points="170 26 293 44" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><rect x="258" y="44" width="70" height="34" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="293" y="67" font-size="16" font-weight="700" text-anchor="middle" fill="#0f172a">2</text><text x="293" y="94" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">unit</text><text x="293" y="110" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">i % 10</text></svg>
:::

::: exemple Les chiffres de 4 072
1. **unit** = 4072 % 10 = 2, le reste de la division par 10.
2. **diz** = (4072 / 10) % 10 = 407 % 10 = 7 : on retire les unités, puis on prend le reste.
3. **cent** = (4072 / 100) % 10 = 40 % 10 = 0.
4. **mil** = 4072 / 1000 = 4, car i ne dépasse pas 9 999.

:::

::: piege Oublier le reste
Écrire `diz = i / 10;` tente : on « enlève les unités ». Mais on obtient 407, pas le chiffre 7. Il manque `% 10`.
:::

::: verifie
Que valent cent et diz pour i = 9 305 ?
---
cent = (9305 / 100) % 10 = 93 % 10 = **3** ; diz = (9305 / 10) % 10 = 930 % 10 = **0**.
:::

::: retenir
Un chiffre = quotient par la puissance de 10, puis reste par 10.
:::

## 💡 L'affichage multiplexé

Quatre afficheurs auraient besoin de beaucoup de broches.
Comment les commander avec un seul décodeur ?

::: definition Multiplexage
Les quatre afficheurs partagent les mêmes segments, pilotés par un décodeur **7447** relié à RB0-RB3. Des transistors **PNP**, commandés par RC3-RC0, n'en alimentent **qu'un à la fois** : une broche de RC à **0** allume son afficheur. On les balaie assez vite pour que l'œil les voie tous allumés.
:::

| PORTC (RC3 à RC0) | 0b1110 | 0b1101 | 0b1011 | 0b0111 | 0b1111 |
|---|---|---|---|---|---|
| Afficheur allumé | unités | dizaines | centaines | milliers | aucun |

::: figure Un afficheur à la fois : 5 ms allumé, puis 1 ms où tous sont éteints
<svg viewBox="0 0 366 170"><title>Chaque afficheur est allumé à tour de rôle, à l'état bas de sa broche</title><polyline points="100 18 100 18 100 36 150 36 150 18 340 18" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="31" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">RC0 unités</text><text x="125" y="32" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">allumé</text><polyline points="100 52 160 52 160 70 210 70 210 52 340 52" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="65" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">RC1 dizaines</text><text x="185" y="66" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">allumé</text><polyline points="100 86 220 86 220 104 270 104 270 86 340 86" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="99" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">RC2 centaines</text><text x="245" y="100" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">allumé</text><polyline points="100 120 280 120 280 138 330 138 330 120 340 120" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="8" y="133" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">RC3 milliers</text><text x="305" y="134" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">allumé</text><polyline points="100 10 100 150" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="100" y="162" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><polyline points="160 10 160 150" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="160" y="162" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">6</text><polyline points="220 10 220 150" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="220" y="162" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">12</text><polyline points="280 10 280 150" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="280" y="162" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">18</text><polyline points="340 10 340 150" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><text x="340" y="162" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">24</text><text x="354" y="162" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ms</text></svg>
:::

::: exemple Rafraîchir l'afficheur des unités puis des dizaines
1. **Chiffre** : `PORTB = unit;` prépare la valeur sur le décodeur.
2. **Allumage** : `PORTC = 0b1110; delay_ms(5);` alimente les unités seules.
3. **Extinction** : `PORTC = 0b1111; delay_ms(1);` évite qu'un chiffre déborde sur l'afficheur suivant.
4. **Suivant** : `PORTB = diz; PORTC = 0b1101; delay_ms(5);` puis on éteint à nouveau.

:::

::: piege Allumer avec des 1
Écrire `PORTC = 0b0001;` pour les unités tente, comme pour une LED. Ici les transistors sont **PNP** : un 1 bloque, un 0 allume. 0b0001 allume les trois autres.
:::

Le balayage des quatre chiffres dure 4 × (5 + 1) = **24 ms**, soit environ 42 images par seconde.

::: verifie
Quel mot écrire sur PORTC pour n'allumer que les centaines, et quelle est la broche à 0 ?
---
Les centaines sont commandées par **RC2** : seule cette broche est à 0, soit **0b1011**.
:::

::: retenir
Un seul afficheur alimenté à la fois ; la broche à 0 sélectionne, 1111 éteint tout.
:::

## ⬇️ Décompter avec TMR0

Le tableau de bord affiche l'**autonomie restante** : 29 km, puis un de moins à chaque kilomètre parcouru.
TMR0 ne sait que monter : comment afficher un nombre qui descend ?

::: definition Décompteur à partir d'un compteur
On calcule **Nr = 29 − TMR0** : quand TMR0 monte, Nr descend. Pour un **modulo 30**, TMR0 ne doit pas dépasser 29 : à **TMR0 == 30**, on le remet à 0.
:::

::: figure Avec 128 impulsions par kilomètre, Nr perd 1 à chaque pas de TMR0
<svg viewBox="0 0 366 114"><title>TMR0 monte pendant que le nombre affiché Nr descend</title><rect x="8" y="10" width="110" height="32" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="63" y="30" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">impulsions</text><rect x="118" y="10" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="142" y="30" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="166" y="10" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="190" y="30" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">128</text><rect x="214" y="10" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="238" y="30" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">256</text><rect x="262" y="10" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="286" y="30" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">…</text><rect x="310" y="10" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="334" y="30" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">3 712</text><rect x="8" y="42" width="110" height="32" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="63" y="62" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">TMR0</text><rect x="118" y="42" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="142" y="62" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="166" y="42" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="190" y="62" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="214" y="42" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="238" y="62" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">2</text><rect x="262" y="42" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="286" y="62" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">…</text><rect x="310" y="42" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="334" y="62" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">29</text><rect x="8" y="74" width="110" height="32" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="63" y="94" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Nr = 29 − TMR0</text><rect x="118" y="74" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="142" y="94" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">29</text><rect x="166" y="74" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="190" y="94" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">28</text><rect x="214" y="74" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="238" y="94" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">27</text><rect x="262" y="74" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="286" y="94" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">…</text><rect x="310" y="74" width="48" height="32" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="334" y="94" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">0</text></svg>
:::

Ici DIV = 128 (PSA = 0, PS2-PS0 = 110) : OPTION_REG = **0xE6**. La fonction MikroC **Dec2Bcd** convertit Nr en BCD : les dizaines vont sur RC7-RC4, les unités sur RC3-RC0.

```c
unsigned short Nr;
void main() {
  TRISC = 0;  TRISA = 0xFF;
  OPTION_REG = 0xE6;
  TMR0 = 0;
  while (1) {
    if (TMR0 == 30) TMR0 = 0;   // le test précède le calcul
    Nr = 29 - TMR0;
    PORTC = Dec2Bcd(Nr);
  }
}
```

::: exemple Après 5 km
1. **TMR0** : 5 × 128 = 640 impulsions font avancer TMR0 de 5.
2. **Nr** : 29 − 5 = 24.
3. **PORTC** : 0x24, soit 2 sur les dizaines et 4 sur les unités.

:::

::: piege Tester après le calcul
Si l'on calcule `Nr = 29 - TMR0;` avant le test, à TMR0 = 30 Nr devrait valoir −1 : en non signé, il devient **255** et l'afficheur reçoit une valeur absurde. On teste TMR0 d'abord.
:::

::: verifie
TMR0 vaut 29. Que vaut Nr, et qu'affiche-t-on à l'impulsion suivante de TMR0 ?
---
Nr = 29 − 29 = **0**. Ensuite TMR0 passe à 30, le test le ramène à 0, donc Nr revient à **29**.
:::

::: retenir
Nr = valeur de départ − TMR0, avec TMR0 borné par le test.
:::

## 🚨 Décompter par l'interruption RB0

Le capteur est cette fois relié à **RB0/INT**, et il envoie toujours 128 impulsions par kilomètre.
Comment décompter sans le Timer0 ?

::: definition Décompteur par interruption
Chaque front sur RB0 déclenche la routine `interrupt()` (chapitre 26). Elle incrémente une variable **j** ; quand **j = 128**, un kilomètre est passé : **Nr** perd 1 et j repart de 0.
:::

::: figure La routine compte les impulsions, le programme principal affiche
<svg viewBox="0 0 386 106"><title>Chaque front sur RB0 lance la routine ; au 128e, Nr perd 1</title><rect x="8" y="30" width="70" height="34" fill="#fef3c7" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="43" y="52" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">RB0/INT</text><polyline points="78 47 118 47" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="122 47 116 44 116 50" fill="#0f172a"/><text x="100" y="38" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">front</text><rect x="122" y="20" width="110" height="54" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="177" y="40" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">interrupt()</text><text x="177" y="58" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">j = j + 1</text><polyline points="232 47 272 47" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="276 47 270 44 270 50" fill="#0f172a"/><text x="254" y="38" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">j = 128</text><rect x="276" y="20" width="100" height="54" fill="#dcfce7" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="326" y="40" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Nr = Nr − 1</text><text x="326" y="58" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">j = 0</text><text x="190" y="96" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">le programme principal affiche Nr</text></svg>
:::

```c
signed int Nr, j;
void interrupt() {
  j = j + 1;
  if (j == 128) { Nr = Nr - 1;  j = 0; }
  INTCON = 0x90;              // efface INTF, réautorise INT
}
void main() {
  TRISC = 0;  TRISB = 0x01;      // RB0 en entrée
  OPTION_REG = 0xFF;          // INTEDG = 1 : front montant
  INTCON = 0x90;              // GIE et INTE
  j = 0;  Nr = 29;
  while (1) {
    if (Nr < 0) Nr = 29;      // le test précède l'affichage
    PORTC = Dec2Bcd(Nr);
  }
}
```

INTEDG = 1 choisit le front montant ; le bit 0 de TRISB à 1 met RB0 en entrée. Les autres bits d'OPTION_REG sont sans effet ici, car le Timer0 n'est pas utilisé.

::: exemple 400 impulsions depuis le départ
1. **Kilomètres** : 400 = 3 × 128 + 16, donc Nr a été décrémenté 3 fois.
2. **Valeurs** : Nr = 29 − 3 = 26 et j = 16.
3. **Affichage** : 0x26.

:::

::: piege Déclarer Nr non signé
Avec un type non signé, `Nr < 0` n'est **jamais** vrai : après 0 vient une grande valeur au lieu de 29. Le test exige un type **signé**.
:::

::: propriete Timer0 ou interruption
Le Timer0 compte en **matériel** ; son prédiviseur n'offre que des puissances de 2 (2 à 256). Avec l'interruption, c'est le programme qui compte : on peut choisir n'importe quel nombre d'impulsions par unité, 250 par exemple.
:::

::: verifie
Que modifier pour 200 impulsions par kilomètre, et pourquoi aucun réglage du prédiviseur ne suffit-il à lui seul ?
---
Dans la routine, on teste **j == 200**. Le prédiviseur ne propose que des puissances de 2 : aucun réglage ne fait avancer TMR0 d'une unité tous les 200 fronts.
:::

::: retenir
RB0 : INTCON = 0x90, j compte les impulsions, Nr perd 1 quand j atteint le nombre par unité.
:::

> 🗡️ **Pour les sujets d'examen** : en MikroPascal, la boucle infinie s'écrit `while true do begin … end;`. Quand un GRAFCET est programmé, chaque étape est une variable d'un bit, activée par l'étape précédente **et** sa réceptivité, puis maintenue tant que l'étape suivante n'est pas active. Pour une étape 1 placée entre les étapes 0 et 2 (réceptivité a) : `X1 := (X0 and a) or (X1 and not X2);`. Le GRAFCET synchronisé a son propre chapitre. Sur un afficheur LCD, `Lcd_Out(ligne, colonne, texte)` écrit un texte à la position donnée et `ByteToStr(octet, texte)` convertit d'abord un octet en texte de 3 caractères.

> 🏆 Du capteur à l'afficheur, tu sais compter, diviser, afficher et décompter avec le microcontrôleur.
