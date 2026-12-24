# 🚨 Les interruptions : réagir sans attendre

> 💡 «Un programme fait sa ronde, ligne après ligne. L'intrus, lui, n'attend pas que la ronde arrive à sa porte.»

Ce chapitre ouvre la partie **génie électrique** et le thème « Microcontrôleurs ». Le support est un **système d'alarme** commandé par un **PIC16F876A** : des détecteurs, une icône « Armer » sur la console, deux voyants et une sirène.

> 🗡️ Le manuel est un manuel d'**activités** : ses cases à compléter n'ont pas de corrigé. Les réponses de ce cours sont établies avec le résumé officiel et les règles usuelles du microcontrôleur ; les valeurs choisies pour s'entraîner sont annoncées comme **illustrations**.

## 🔤 Lire un programme : registres en hexadécimal, MikroC et MikroPascal

Au début du programme de l'alarme, on lit `TRISB = 0xF0;`. Deux caractères après `0x`, et huit broches d'un coup sont réglées.
Comment savoir, broche par broche, ce que cette ligne décide ?

::: definition Un registre de 8 bits
Un registre contient **8 bits**, numérotés de **7** (à gauche) à **0** (à droite). En **hexadécimal**, noté `0x…` en MikroC, **un chiffre vaut 4 bits** : de 0 à 9, puis A = 1010, B = 1011, C = 1100, D = 1101, E = 1110, F = 1111.

Dans un registre **TRIS**, un bit à **1** met la broche en **entrée**, un bit à **0** la met en **sortie**.
:::

::: exemple Décoder TRISB = 0xF0
1. **Découper** en deux chiffres : F et 0, car chaque chiffre porte 4 bits.
2. **Traduire** : F = 1111 (bits 7 à 4) et 0 = 0000 (bits 3 à 0), donc 0xF0 = 1111 0000.
3. **Lire les broches** : RB7 à RB4 sont des **entrées**, RB3 à RB0 des **sorties**.
:::

Le manuel programme en **MikroC** ; les sujets d'examen programment en **MikroPascal**. La logique est la même, l'écriture change :

| Rôle | MikroC | MikroPascal |
| --- | --- | --- |
| Déclarer une variable sur un octet | `unsigned char n;` | `var n : byte;` |
| Affecter | `n = 1;` | `n := 1;` |
| Comparer | `n == 1` | `n = 1` |
| Regrouper des instructions | `{ … }` | `begin … end;` |
| Écrire en hexadécimal | `0xFF` | `$FF` |
| Boucle infinie | `while (1)` | `while true do` |
| Choisir | `if (c) … else …` | `if c then … else …` |
| Désigner le bit 0 du port B | `PORTB.B0` ou `PORTB.F0` | `PORTB.0` (sujets d'examen) ou `PORTB.B0` |
| Déclarer une procédure | `void f() { … }` | `procedure f; begin … end;` |
| Routine d'interruption | `void interrupt() { … }` | `procedure interrupt; begin … end;` |

En MikroPascal, on ne met pas de `;` juste avant `else`.

::: piege Confondre affecter et comparer
En MikroC, `if (n = 1)` ne teste pas `n` : il lui **donne** la valeur 1. Le signe tente, parce qu'il se lit « égale ». Pour comparer, on écrit `n == 1`. En MikroPascal, c'est l'affectation qui se distingue : `:=`.
:::

::: verifie
Après `TRISA = 0x0C;`, quels sont les bits à 1, et que deviennent les broches correspondantes ?
---
Le chiffre de gauche 0 donne 0000, le chiffre de droite C donne 1100 : les bits **3 et 2** sont à 1. Les broches **RA3 et RA2** sont donc des entrées, car un 1 dans TRIS met la broche en entrée.
:::

## ⏸️ Qu'est-ce qu'une interruption ?

Le programme de l'alarme tourne en boucle : il regarde l'icône « Armer » et allume ou éteint le voyant `mode_veille`. Un intrus peut entrer à n'importe quel instant.

Comment faire réagir le microcontrôleur au moment même de l'intrusion, quelle que soit la ligne en cours ?

::: definition Interruption
Une **interruption** est un évènement qui provoque l'**arrêt** du programme en cours pour aller exécuter un autre programme, la **routine** (ou programme) **d'interruption**. À la fin de la routine, le microcontrôleur **reprend le programme principal à l'endroit où il s'est arrêté**.
:::

::: figure Le programme principal (bleu) est quitté quand l'évènement survient ; la routine (jaune) s'exécute en entier, puis le programme principal continue avec l'instruction suivante
<svg viewBox="0 0 340 232"><title>Déroulement d’une interruption : le programme principal est quitté, la routine s’exécute, puis le programme principal reprend</title><text x="85" y="18" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Programme principal</text><text x="262" y="18" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Routine d’interruption</text><rect x="30" y="28" width="110" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="85" y="44" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Début</text><rect x="30" y="62" width="110" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="85" y="78" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Instruction 1</text><rect x="30" y="96" width="110" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="85" y="112" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Instruction n</text><rect x="30" y="168" width="110" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="85" y="184" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Instruction n + 1</text><rect x="30" y="202" width="110" height="24" fill="#dbeafe" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="85" y="218" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Instruction n + 2</text><line x1="85" y1="52" x2="85" y2="62" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="85,62 88.0,55.7 82.0,55.7" fill="#0f172a"/><line x1="85" y1="86" x2="85" y2="96" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="85,96 88.0,89.7 82.0,89.7" fill="#0f172a"/><line x1="85" y1="120" x2="85" y2="168" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="85,168 88.0,161.7 82.0,161.7" fill="#0f172a"/><line x1="85" y1="192" x2="85" y2="202" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="85,202 88.0,195.7 82.0,195.7" fill="#0f172a"/><rect x="207" y="62" width="110" height="24" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="262" y="78" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Instruction 1’</text><rect x="207" y="114" width="110" height="24" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="262" y="130" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Instruction 2’</text><rect x="207" y="166" width="110" height="24" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="262" y="182" font-size="11" font-weight="500" text-anchor="middle" fill="#0f172a">Instruction n’</text><line x1="262" y1="86" x2="262" y2="114" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="262,114 265.0,107.7 259.0,107.7" fill="#0f172a"/><line x1="262" y1="138" x2="262" y2="166" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="262,166 265.0,159.7 259.0,159.7" fill="#0f172a"/><line x1="140" y1="108" x2="207" y2="74" stroke="#b91c1c" stroke-width="1.6" stroke-linecap="round"/><polygon points="207,74 200.0,74.1 202.8,79.6" fill="#b91c1c"/><text x="176" y="112" font-size="10" font-weight="500" text-anchor="middle" fill="#b91c1c">évènement</text><line x1="207" y1="178" x2="140" y2="180" stroke="#0f6e56" stroke-width="1.6" stroke-linecap="round"/><polygon points="140,180 146.4,182.9 146.2,176.8" fill="#0f6e56"/><text x="173" y="196" font-size="10" font-weight="500" text-anchor="middle" fill="#0f6e56">retour</text></svg>
:::

Sur le dessin, l'évènement arrive pendant l'instruction n : elle se termine, la routine passe, et l'on revient à l'instruction n + 1.

::: exemple Une intrusion pendant la veille
1. **Avant** : le programme principal boucle et tient le voyant `mode_veille` allumé, car l'icône « Armer » est sélectionnée.
2. **Évènement** : le détecteur change d'état ; le microcontrôleur quitte la boucle, puisque cet évènement est autorisé à l'interrompre.
3. **Routine** : tant que l'icône reste sélectionnée, la sirène sonne et `voyant_flash` clignote.
4. **Retour** : l'opérateur désarme ; la routine se termine et la boucle principale reprend où elle en était.
:::

::: piege La routine n'est pas appelée par le programme principal
Il est tentant de croire que la fonction principale « appelle » la routine par son nom, comme une fonction ordinaire. C'est faux : aucune ligne `interrupt();` n'est écrite. C'est l'**évènement** qui déclenche la routine, à un instant que le programme ne choisit pas.
:::

::: verifie
Une intrusion survient alors que le programme principal exécute la 3e des 6 instructions de sa boucle. Qu'exécute le microcontrôleur ensuite ?
---
Il termine la 3e instruction, exécute **toute la routine d'interruption**, puis reprend à la **4e instruction**, car le retour se fait à l'endroit de l'arrêt.
:::

## 🔗 D'où vient l'interruption ? Sources et autorisations

Une alarme peut être alertée par un détecteur, par un autre, ou par le temps qui passe.
Le microcontrôleur doit-il réagir à tout ce qui bouge ?

::: definition Source, indicateur, autorisation
Chaque **source** d'interruption possède un **indicateur** (drapeau, nom finissant par F), qui passe à 1 quand l'évènement a lieu, et une **autorisation** (nom finissant par E), que le programmeur met à 1 pour l'accepter. Le bit **GIE** est l'**autorisation générale**.

- **INT** : un front sur la broche **RB0** (source **externe**) ;
- **RBI** : un changement d'état sur **RB4 à RB7** (source **externe**) ;
- **Timer0** : le débordement d'un compteur du microcontrôleur (source **interne**) ;
- **autres périphériques** (CAN, EEPROM…), internes, ouverts par le bit PEIE.
:::

::: figure Une interruption n'a lieu que si l'indicateur ET son autorisation sont à 1, et si GIE vaut 1
<svg viewBox="0 0 340 216"><title>Chaîne logique des sources d’interruption : chaque indicateur ET son autorisation, réunis par un OU, puis ET avec GIE</title><text x="8" y="25" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">INTF</text><text x="8" y="43" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">INTE</text><line x1="40" y1="21" x2="110" y2="21" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="40" y1="39" x2="110" y2="39" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><rect x="110" y="15" width="34" height="30" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="127" y="34.0" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ET</text><text x="44" y="57" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">front sur RB0</text><text x="8" y="85" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">RBIF</text><text x="8" y="103" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">RBIE</text><line x1="40" y1="81" x2="110" y2="81" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="40" y1="99" x2="110" y2="99" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><rect x="110" y="75" width="34" height="30" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="127" y="94.0" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ET</text><text x="44" y="117" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">changement RB4–RB7</text><text x="8" y="145" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">T0IF</text><text x="8" y="163" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">T0IE</text><line x1="40" y1="141" x2="110" y2="141" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="40" y1="159" x2="110" y2="159" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><rect x="110" y="135" width="34" height="30" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="127" y="154.0" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ET</text><text x="44" y="177" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">débordement Timer0</text><text x="8" y="205" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">autres (PEIE)</text><line x1="82" y1="202" x2="178" y2="202" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="144" y1="30" x2="160" y2="30" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="160" y1="30" x2="160" y2="88" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="160" y1="88" x2="178" y2="88" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="144" y1="90" x2="166" y2="90" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="166" y1="90" x2="166" y2="108" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="166" y1="108" x2="178" y2="108" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="144" y1="150" x2="160" y2="150" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="160" y1="150" x2="160" y2="128" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="160" y1="128" x2="178" y2="128" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><rect x="178" y="78" width="34" height="134" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="195" y="149" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">OU</text><line x1="212" y1="145" x2="250" y2="145" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><text x="232" y="186" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">GIE</text><line x1="232" y1="174" x2="232" y2="163" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="232" y1="163" x2="250" y2="163" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><rect x="250" y="136" width="34" height="36" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="267" y="158.0" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">ET</text><line x1="284" y1="154" x2="318" y2="154" stroke="#b91c1c" stroke-width="1.6" stroke-linecap="round"/><polygon points="318,154 311.7,151.0 311.7,157.0" fill="#b91c1c"/><text x="300" y="128" font-size="10" font-weight="500" text-anchor="middle" fill="#b91c1c">interruption</text></svg>
:::

Sur le dessin, chaque porte ET du haut est un couple « indicateur, autorisation » ; la dernière porte ajoute GIE. L'indicateur se lève même sans autorisation : il ne provoque alors aucune interruption.

::: exemple Un front arrive sur RB0
1. **L'indicateur** : INTF passe à 1, car un front vient d'arriver sur RB0.
2. **L'autorisation de la source** : INTE vaut 1, donc la sortie du couple INTF, INTE vaut 1.
3. **L'autorisation générale** : GIE vaut 1, donc l'interruption a lieu. Avec GIE à 0, rien ne se passerait.
:::

::: verifie
INTE vaut 0, GIE vaut 1, et un front arrive sur RB0. Y a-t-il interruption ?
---
**Non** : INTF passe bien à 1, mais l'autorisation INTE est à 0. La porte ET du couple donne 0, donc rien n'arrive à la suite de la chaîne.
:::

## 🎛️ Le registre INTCON, bit par bit

Les autorisations et les indicateurs doivent bien être rangés quelque part.
Quel registre faut-il remplir, et avec quoi ?

::: definition INTCON
**INTCON** est le registre de contrôle des interruptions : **GIE** (bit 7), **PEIE** (6), **T0IE** (5), **INTE** (4), **RBIE** (3), **T0IF** (2), **INTF** (1), **RBIF** (0). Les bits 7 à 3 sont des autorisations (GIE étant la générale) ; les bits 2 à 0 sont des indicateurs.
:::

::: figure INTCON = 0x90 : seuls GIE et INTE sont à 1
<svg viewBox="0 0 340 124"><title>Les huit bits du registre INTCON et leur valeur quand INTCON vaut 0x90</title><text x="170" y="14" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">INTCON = 0x90</text><text x="30" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">7</text><rect x="10" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="30" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">GIE</text><rect x="10" y="66" width="40" height="26" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="30" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><text x="70" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">6</text><rect x="50" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="70" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">PEIE</text><rect x="50" y="66" width="40" height="26" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="70" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="110" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">5</text><rect x="90" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="110" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">T0IE</text><rect x="90" y="66" width="40" height="26" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="110" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="150" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">4</text><rect x="130" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="150" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">INTE</text><rect x="130" y="66" width="40" height="26" fill="#fde68a" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="150" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><text x="190" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">3</text><rect x="170" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="190" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">RBIE</text><rect x="170" y="66" width="40" height="26" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="190" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="230" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">2</text><rect x="210" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="230" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">T0IF</text><rect x="210" y="66" width="40" height="26" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="230" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="270" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">1</text><rect x="250" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="270" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">INTF</text><rect x="250" y="66" width="40" height="26" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="270" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="310" y="34" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0</text><rect x="290" y="40" width="40" height="26" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="310" y="57" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">RBIF</text><rect x="290" y="66" width="40" height="26" fill="#ffffff" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="310" y="84" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><line x1="10" y1="100" x2="170" y2="100" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="170" y1="100" x2="170" y2="94" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="10" y1="100" x2="10" y2="94" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><text x="90" y="116" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">9 (chiffre de gauche)</text><line x1="174" y1="100" x2="330" y2="100" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="330" y1="100" x2="330" y2="94" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><line x1="174" y1="100" x2="174" y2="94" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><text x="252" y="116" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0 (chiffre de droite)</text></svg>
:::

Les deux chiffres hexadécimaux du dessin sont les deux moitiés du registre : 9 = 1001 et 0 = 0000.

| Valeur au début du programme | En binaire | Bits à 1 | Sources autorisées |
| --- | --- | --- | --- |
| `INTCON = 0x90;` | 1001 0000 | GIE, INTE | INT (RB0) |
| `INTCON = 0x88;` | 1000 1000 | GIE, RBIE | RBI (RB4 à RB7) |
| `INTCON = 0x98;` | 1001 1000 | GIE, INTE, RBIE | INT et RBI |

::: exemple Suivre INTCON avant, pendant et après une interruption INT
On recopie INTCON sur des témoins (`PORTC = INTCON;`). On suppose qu'aucun autre évènement n'a lieu (T0IF et RBIF restent à 0).
1. **Avant** : 1001 0000, soit **0x90**, la valeur écrite par le programme.
2. **Pendant** la routine : INTF est à 1, car le front a eu lieu ; GIE est à 0, car le microcontrôleur le remet à 0 pour ne pas être réinterrompu. On lit 0001 0010, soit **0x12**.
3. **Après** : la routine a écrit `INTCON = 0x90;`, donc INTF est effacé et GIE rétabli : **0x90**.
:::

::: verifie
Avec la même méthode, un témoin montre INTCON = 1000 1000 dans le programme principal. Quelle valeur hexadécimale, et quelle source est autorisée ?
---
1000 = 8 et 1000 = 8 : la valeur est **0x88**. Les bits à 1 sont GIE (bit 7) et RBIE (bit 3), donc c'est l'interruption **RBI** qui est autorisée.
:::

## 🚪 L'interruption externe INT, par RB0

Dans le premier montage de l'alarme, un seul signal de détection, `detect_intrusion`, est relié à la broche RB0.

Quelles broches faut-il configurer, et à quel instant exact du signal l'interruption part-elle ?

::: figure Montage de principe : le détecteur sur RB0, l'icône sur RA0, les voyants et la sirène sur RB1 à RB3
<svg viewBox="0 0 340 192"><title>Câblage du système d’alarme : deux entrées à gauche, trois sorties à droite</title><rect x="120" y="20" width="100" height="160" fill="#f1f5f9" stroke="#0f172a" stroke-width="1.6" stroke-linejoin="round"/><text x="170" y="42" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">PIC16F876A</text><text x="126" y="74" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">RB0/INT</text><text x="126" y="134" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">RA0</text><line x1="10" y1="70" x2="120" y2="70" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="120,70 113.7,67.0 113.7,73.0" fill="#0f172a"/><text x="10" y="63" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">détecteur d’intrusion</text><line x1="10" y1="130" x2="120" y2="130" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="120,130 113.7,127.0 113.7,133.0" fill="#0f172a"/><text x="10" y="123" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">icône armer</text><text x="214" y="74" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">RB1</text><line x1="220" y1="70" x2="330" y2="70" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,70 323.7,67.0 323.7,73.0" fill="#0f172a"/><text x="228" y="63" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">mode_veille</text><text x="214" y="114" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">RB2</text><line x1="220" y1="110" x2="330" y2="110" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,110 323.7,107.0 323.7,113.0" fill="#0f172a"/><text x="228" y="103" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">voyant_flash</text><text x="214" y="154" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">RB3</text><line x1="220" y1="150" x2="330" y2="150" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/><polygon points="330,150 323.7,147.0 323.7,153.0" fill="#0f172a"/><text x="228" y="143" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">sirène</text></svg>
:::

Sur ce montage, RB0 et RA0 reçoivent un signal : ce sont des entrées (`TRISB = 0x01;`, `TRISA = 0xFF;`). RB1 à RB3 commandent : ce sont des sorties.

::: definition Front actif
Un **front** est le passage d'un niveau à l'autre : **montant** (0 vers 1) ou **descendant** (1 vers 0). Le bit **INTEDG** (bit 6 du registre OPTION_REG) choisit le front actif de INT : **0** pour le front descendant, **1** pour le front montant. À la mise sous tension, il vaut 1.
:::

::: figure Le même signal : seuls les fronts marqués en rouge lèvent INTF
<svg viewBox="0 0 340 164"><title>Même signal sur RB0 : les fronts qui lèvent INTF selon la valeur de INTEDG, repérés en rouge</title><text x="8" y="20" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">INTEDG = 1 : front montant</text><text x="8" y="58" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">RB0</text><polyline points="40,70 80,70 80,35 130,35 130,70 210,70 210,35 270,35 270,70 330,70" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="80" y1="72" x2="80" y2="39" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><polygon points="80,39 77.0,45.3 83.0,45.3" fill="#b91c1c"/><line x1="210" y1="72" x2="210" y2="39" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><polygon points="210,39 207.0,45.3 213.0,45.3" fill="#b91c1c"/><text x="8" y="104" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">INTEDG = 0 : front descendant</text><text x="8" y="142" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">RB0</text><polyline points="40,154 80,154 80,119 130,119 130,154 210,154 210,119 270,119 270,154 330,154" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="130" y1="117" x2="130" y2="150" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><polygon points="130,150 133.0,143.7 127.0,143.7" fill="#b91c1c"/><line x1="270" y1="117" x2="270" y2="150" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><polygon points="270,150 273.0,143.7 267.0,143.7" fill="#b91c1c"/></svg>
:::

Un niveau qui reste à 1 n'est pas un front : la flèche rouge tombe toujours sur un changement.

::: exemple Choisir le front (détecteur d'illustration)
1. **Observer le détecteur** : au repos sa sortie est à 1, et elle passe à 0 à l'intrusion.
2. **Repérer l'instant utile** : l'intrusion est le passage de 1 à 0, donc un front descendant.
3. **Configurer** : `OPTION_REG.INTEDG = 0;` dans `main`, avant la boucle. Avec la valeur 1, la routine ne partirait qu'au retour au repos.
:::

::: verifie
Un autre détecteur est à 0 au repos et passe à 1 à l'intrusion. Quelle valeur donner à INTEDG pour réagir dès l'intrusion ?
---
L'intrusion est un passage de 0 à 1, un front **montant** : **INTEDG = 1**, qui est aussi sa valeur à la mise sous tension.
:::

## 🏘️ L'interruption RBI, pour quatre zones

L'alarme couvre en réalité **quatre zones** contrôlées séparément, mais il n'y a qu'une broche INT.

Comment surveiller quatre signaux de détection ?

::: definition RBI
L'interruption **RBI** survient sur un **changement d'état** de l'une des broches **RB4, RB5, RB6 ou RB7** configurées en **entrées**. Elle utilise l'indicateur **RBIF** et l'autorisation **RBIE** (`INTCON = 0x88;`). Une zone par broche : quatre zones.
:::

::: figure Un changement dans un sens comme dans l'autre lève RBIF
<svg viewBox="0 0 340 74"><title>Une broche RB6 en entrée : chacun de ses deux changements de niveau lève RBIF</title><text x="8" y="36" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">RB6</text><polyline points="40,48 90,48 90,14 200,14 200,48 330,48" fill="none" stroke="#0f172a" stroke-width="2" stroke-linejoin="round"/><line x1="90" y1="50" x2="90" y2="18" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><polygon points="90,18 87.0,24.3 93.0,24.3" fill="#b91c1c"/><line x1="200" y1="12" x2="200" y2="44" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><polygon points="200,44 203.0,37.7 197.0,37.7" fill="#b91c1c"/><text x="90" y="66" font-size="10" font-weight="500" text-anchor="middle" fill="#b91c1c">RBIF se lève</text><text x="200" y="66" font-size="10" font-weight="500" text-anchor="middle" fill="#b91c1c">RBIF se lève</text></svg>
:::

À la différence de INT, RBI ne choisit pas de front : INTEDG ne la concerne pas. La routine ne dit pas d'elle-même quelle zone a changé ; les programmes de ce chapitre déclenchent la même alarme pour les quatre.

::: exemple Préparer les quatre zones
1. **Entrées** : les détecteurs sont sur RB4 à RB7, donc ces bits de TRISB valent 1 ; les voyants et la sirène (RB1 à RB3) restent en sorties : `TRISB = 0xF0;`.
2. **Autorisation** : `INTCON = 0x88;` met GIE et RBIE à 1.
3. **Fin de routine** : `INTCON = 0x88;` efface RBIF et garde la source autorisée.
:::

Sur le circuit réel, la routine doit aussi lire PORTB avant d'effacer RBIF ; ici, l'inversion du voyant s'en charge.

::: verifie
Deux détecteurs sont reliés à RB5 et RB7. Le détecteur de RB5 revient au repos, de 1 à 0. L'indicateur RBIF se lève-t-il ?
---
**Oui** : RBI réagit à tout **changement** sur RB4 à RB7, retour au repos compris, contrairement à INT qui n'a qu'un front actif.
:::

## 🧱 Écrire le programme : la routine et la remise à zéro

Le montage est prêt. Reste à écrire le programme, et surtout la fin de la routine.

Que doit contenir la routine pour que le programme principal reprenne, et qu'une prochaine intrusion soit encore détectée ?

::: methode Structure d'un programme avec interruption INT
1. **Déclarer** les variables et les noms des broches.
2. **Écrire la routine** `void interrupt()` : le traitement, puis l'effacement de l'indicateur.
3. **Configurer** dans `main` les ports (TRIS) puis INTCON.
4. **Boucler** avec `while (1)` sur le travail courant.
:::

Voici le programme de l'alarme, écrit à partir du manuel :

```c
sbit icone_armer at PortA.B0;
sbit mode_veille at PortB.B1;
sbit voyant_flash at PortB.B2;

void interrupt() {
  while (icone_armer == 1) {
    mode_veille = 1;
    voyant_flash = !voyant_flash;
    Sound_Play(2000, 1000);      // son à 2000 Hz pendant 1000 ms
  }
  mode_veille = 0;
  INTCON = 0x90;                 // efface INTF, réautorise INT
}

void main() {
  TRISA = 0xFF; TRISB = 0x01; ADCON1 = 0x86;
  INTCON = 0x90;
  PORTB = 0;
  Sound_Init(&PORTB, 3);         // sirène sur RB3
  while (1) {
    voyant_flash = 0;
    if (icone_armer == 1) mode_veille = 1;
    else mode_veille = 0;
  }
}
```

Le signe `!` inverse un bit : `voyant_flash = !voyant_flash;` lit l'état du voyant et écrit l'état contraire.

La ligne `ADCON1 = 0x86;`, reprise du manuel, fait de RA0 une entrée logique.

::: exemple Trois passages dans la boucle de la routine
1. **Passage 1** : `voyant_flash` vaut 0 au départ, il devient 1 ; la sirène sonne 1 s.
2. **Passage 2** : il redevient 0 ; la sirène sonne encore 1 s.
3. **Passage 3** : il repasse à 1. Le voyant change donc d'état toutes les secondes : il **clignote** tant que l'icône reste sélectionnée.
:::

::: piege Oublier d'effacer l'indicateur
Sans `INTCON = 0x90;` (ou `INTCON.INTF = 0;`), INTF reste à 1. Tentant : « la routine est finie, le travail est fait ». Mais au retour, INTF et INTE valent encore 1 et le microcontrôleur remet GIE à 1 de lui-même : la routine est **relancée aussitôt**, encore et encore, et le programme principal n'avance pratiquement plus.
:::

Le résumé du manuel fait terminer la routine en remettant l'indicateur à 0 et GIE à 1 : écrire `INTCON = 0x90;` (INT), `0x88` (RBI) ou `0x98` (les deux) fait les deux à la fois. Le geste indispensable est l'effacement de l'indicateur, INTF ou RBIF selon la source.

::: verifie
La routine d'une interruption RBI se termine par `INTCON.INTF = 0;`. Que se passe-t-il au retour après un changement sur RB4 ?
---
C'est **RBIF** que le changement a levé, et il n'est pas effacé : comme RBIE vaut 1, la routine est **relancée sans fin**. Il faut effacer l'indicateur de la source utilisée.
:::

::: retenir
Un évènement autorisé (**indicateur ET autorisation ET GIE**) suspend le programme principal, exécute `void interrupt()`, puis rend la main ; **0x90** pour RB0, **0x88** pour RB4 à RB7, **0x98** pour les deux, et la routine **efface son indicateur**.
:::

> 🏆 L'alarme ne fait plus sa ronde à l'aveugle : elle répond à l'instant. Tu sais lire le registre, câbler la source et refermer proprement la routine.
