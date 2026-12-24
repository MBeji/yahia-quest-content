# 🔢 Les compteurs intégrés

> 💡 « Compteur de vitesse, compte-tours, compteur kilométrique, compteur journalier : sur le tableau de bord, des circuits comptent des impulsions. »

Un capteur transforme chaque événement (un tour de roue, une pièce qui passe) en une **impulsion** d'horloge. Un **compteur** est un circuit séquentiel qui avance d'un état à chaque front actif. Ce chapitre utilise des compteurs **intégrés synchrones** : on les règle par leurs broches, sans étudier leur structure interne.

> 🗡️ Le manuel est un manuel d'**activités** : ses cases vides n'ont pas de corrigé, et les chronogrammes des circuits n'y sont pas imprimés. Les chronogrammes et les nombres de ce cours sont des **illustrations** construites à partir des tables de fonctionnement. Une barre de négation s'écrit ici **/** : /CE se lit « CE barre ».

## 🔁 Compter : binaire, BCD et modulo

Un distributeur range les bouteilles par paquets de 6 : après la sixième, le compte doit repartir de zéro.

Combien d'états différents le compteur doit-il parcourir ?

::: definition Modulo et cycle
Le **modulo** M d'un compteur est le nombre d'états différents de son cycle. Avec n bits, le cycle est **complet** s'il passe par les 2^n états ; sinon il est **incomplet**. Un compteur **binaire** 4 bits va de 0 à 15. Un compteur **BCD** (décimal) va de 0 à 9 : quatre bits par chiffre décimal.
:::

::: figure Le cycle 0 à 5 revient à zéro après six états
<svg viewBox="0 0 350 120"><title>Cycle d'un compteur modulo 6</title><rect x="20" y="40" width="36" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="38" y="60" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><text x="38" y="88" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0000</text><polyline points="56 55 75 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="75 55 69 52 69 58" fill="#0f172a"/><rect x="75" y="40" width="36" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="93" y="60" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><text x="93" y="88" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0001</text><polyline points="111 55 130 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="130 55 124 52 124 58" fill="#0f172a"/><rect x="130" y="40" width="36" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="148" y="60" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">2</text><text x="148" y="88" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0010</text><polyline points="166 55 185 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="185 55 179 52 179 58" fill="#0f172a"/><rect x="185" y="40" width="36" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="203" y="60" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><text x="203" y="88" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0011</text><polyline points="221 55 240 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="240 55 234 52 234 58" fill="#0f172a"/><rect x="240" y="40" width="36" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="258" y="60" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><text x="258" y="88" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0100</text><polyline points="276 55 295 55" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="295 55 289 52 289 58" fill="#0f172a"/><rect x="295" y="40" width="36" height="30" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="313" y="60" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">5</text><text x="313" y="88" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">0101</text><polyline points="313 40 313 18 38 18 38 40" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="38 40 35 34 41 34" fill="#0f172a"/><text x="175" y="13" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">retour à 0</text><text x="175" y="110" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">6 états différents : modulo 6</text></svg>
:::

Chaque case de la figure est un état ; le nombre écrit dessous est le contenu des sorties Q3 Q2 Q1 Q0.

::: exemple 38 impulsions sur le compteur de bouteilles
1. **Fixer le modulo** : le cycle est 0, 1, 2, 3, 4, 5, donc M = 6, car on compte les états et non la dernière valeur.
2. **Retirer les cycles entiers** : 38 = 6 × 6 + 2, car toutes les 6 impulsions le compteur revient à 0.
3. **Lire l'état** : le reste vaut 2, donc Q3 Q2 Q1 Q0 = 0010.

:::

::: piege Le modulo n'est pas la dernière valeur
On croit qu'un compteur qui va de 0 à 5 est « modulo 5 », parce que 5 est le plus grand nombre affiché. L'état 0 compte aussi : le modulo est **6**.
:::

::: methode Trois calculs à savoir
- Nombre d'impulsions pendant une durée t, à la fréquence f : N = f × t.
- État après N impulsions, en partant de 0 : le **reste** de la division de N par M.
- Cas limite : si N est un multiple de M, le compteur est revenu à 0.

:::

::: verifie
Un compteur 4 bits parcourt 0 à 11. Quel est son modulo, et le cycle est-il complet ?
---
Les états 0 à 11 sont au nombre de **12**. Avec 4 bits il y en aurait 16 : le cycle est **incomplet**.
:::

## 🎛️ Les entrées de commande

Le conducteur remet son compteur journalier à zéro en appuyant sur un bouton, à n'importe quel instant.

La remise à zéro attend-elle l'impulsion suivante du capteur ?

::: definition Entrées de commande
Une entrée de **validation** autorise le comptage ; une entrée de **sens** choisit comptage ou décomptage ; le **chargement** recopie les entrées de données sur les sorties ; la **remise à zéro** met les sorties à 0. Une commande est **asynchrone** si elle agit sans attendre l'horloge, **synchrone** si elle n'agit qu'au front actif suivant.
:::

::: figure La même impulsion MR, sur un circuit asynchrone (a) puis synchrone (s)
<svg viewBox="0 0 340 205"><title>Remise à zéro asynchrone et synchrone</title><polyline points="50 50 80 50 80 25 110 25 110 50 140 50 140 25 170 25 170 50 200 50 200 25 230 25 230 50 260 50 260 25 290 25 290 50 320 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="10" y="42" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">CP</text><polyline points="50 90 170 90 170 66 230 66 230 90 320 90" fill="none" stroke="#b91c1c" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="10" y="83" font-size="11" font-weight="700" text-anchor="start" fill="#b91c1c">MR</text><polyline points="80 20 80 135" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="80 150 80 185" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="140 20 140 135" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="140 150 140 185" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="200 20 200 135" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="200 150 200 185" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="260 20 260 135" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><polyline points="260 150 260 185" fill="none" stroke="#64748b" stroke-width="0.8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="4 3"/><rect x="50" y="112" width="30" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="65.0" y="127" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">2</text><rect x="80" y="112" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="110.0" y="127" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><rect x="140" y="112" width="30" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="155.0" y="127" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><rect x="170" y="112" width="90" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="215.0" y="127" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><rect x="260" y="112" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="290.0" y="127" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><rect x="50" y="160" width="30" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="65.0" y="175" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">2</text><rect x="80" y="160" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="110.0" y="175" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><rect x="140" y="160" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="170.0" y="175" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><rect x="200" y="160" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="230.0" y="175" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><rect x="260" y="160" width="60" height="22" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="290.0" y="175" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><text x="10" y="127" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Q (a)</text><text x="10" y="175" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Q (s)</text><text x="185" y="146" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">(a) asynchrone : effacé dès que MR = 1</text><text x="185" y="196" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">(s) synchrone : effacé au front suivant</text></svg>
:::

Dans la figure, les traits pointillés sont les fronts montants de CP : seule la ligne (s) les attend.

::: exemple MR passe à 1 entre deux fronts, le compteur étant à 4
1. **Asynchrone** : les sorties passent à 0 tout de suite, car l'horloge n'intervient pas.
2. **Synchrone** : les sorties restent à 4, car le circuit ne lit MR qu'au front.
3. **Au front suivant** : le circuit synchrone passe à 0 au lieu de passer à 5.

:::

Le **niveau actif** est indépendant du mode. Une entrée notée avec une barre (/CLR, /LOAD) agit à **0** ; une entrée sans barre (MR, PL) agit à **1**.

::: piege « Niveau bas » ne veut pas dire « asynchrone »
On voit /LOAD et /CLR actifs à 0 et l'on en déduit leur mode. La barre ne donne que le **niveau**. Le mode se lit dans la table de fonctionnement : la commande demande-t-elle un front ↑ ?
:::

::: methode Lire une ligne de table
1. Repérer le niveau qui active la commande.
2. Regarder la colonne de l'horloge : **X** (indifférent) signifie asynchrone, **↑** signifie synchrone.

:::

::: verifie
La table d'un circuit porte la ligne : /LOAD = 0, CLK = ↑, fonction « chargement ». Que vaut le niveau actif et quel est le mode ?
---
La commande agit à **0** (la barre) et exige un front montant : le chargement est **synchrone**.
:::

## 🧩 Les circuits du manuel

Deux montages ont le même câblage mais pas le même circuit : l'un s'arrête à 9, l'autre à 15.

Quelle référence choisir, et que faut-il savoir de ses broches ?

::: definition Carte d'identité d'un compteur
On la lit dans le document constructeur : **type** (BCD ou binaire), horloge, niveau et mode de la remise à zéro et du chargement, sortie de retenue.
:::

| Circuit | Type | Horloge | Remise à zéro | Chargement |
| --- | --- | --- | --- | --- |
| 4510 | BCD | CP, sens par U/D | MR à 1, asynchrone | PL à 1, asynchrone |
| 4516 | binaire | CP, sens par U/D | MR à 1, asynchrone | PL à 1, asynchrone |
| 74192 | BCD | UP ou DOWN | CLR à 1, asynchrone | /PL à 0, asynchrone |
| 74193 | binaire | UP ou DOWN | CLR à 1, asynchrone | /PL à 0, asynchrone |
| 74160 | BCD | CLK, compte seulement | /CLR à 0, asynchrone | /LOAD à 0, synchrone |
| 74163 | binaire | CLK, compte seulement | /CLR à 0, synchrone | /LOAD à 0, synchrone |

La table résume les caractéristiques des documents constructeurs ; l'entrée /PL des 74192 et 74193 est aussi nommée /LOAD.

::: figure Le 4510 : commandes à gauche, sorties à droite, données en bas
<svg viewBox="0 0 350 264"><title>Entrées et sorties du 4510</title><rect x="110" y="30" width="120" height="170" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="170" y="108" font-size="14" font-weight="700" text-anchor="middle" fill="#0f172a">4510</text><text x="170" y="126" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">CTR DIV10</text><polyline points="75 50 110 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="110 50 104 47 104 53" fill="#0f172a"/><text x="70" y="54" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">horloge</text><text x="116" y="54" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">CP</text><polyline points="75 80 110 80" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="110 80 104 77 104 83" fill="#0f172a"/><text x="70" y="84" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">validation</text><text x="116" y="84" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">/CE</text><polyline points="75 110 110 110" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="110 110 104 107 104 113" fill="#0f172a"/><text x="70" y="114" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">sens</text><text x="116" y="114" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">U/D</text><polyline points="75 140 110 140" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="110 140 104 137 104 143" fill="#0f172a"/><text x="70" y="144" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">chargement</text><text x="116" y="144" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">PL</text><polyline points="75 170 110 170" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="110 170 104 167 104 173" fill="#0f172a"/><text x="70" y="174" font-size="11" font-weight="500" text-anchor="end" fill="#0f172a">RAZ</text><text x="116" y="174" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">MR</text><polyline points="230 50 265 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="265 50 259 47 259 53" fill="#0f172a"/><text x="224" y="54" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">Q0</text><text x="272" y="54" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">poids 1</text><polyline points="230 75 265 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="265 75 259 72 259 78" fill="#0f172a"/><text x="224" y="79" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">Q1</text><text x="272" y="79" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">poids 2</text><polyline points="230 100 265 100" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="265 100 259 97 259 103" fill="#0f172a"/><text x="224" y="104" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">Q2</text><text x="272" y="104" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">poids 4</text><polyline points="230 125 265 125" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="265 125 259 122 259 128" fill="#0f172a"/><text x="224" y="129" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">Q3</text><text x="272" y="129" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">poids 8</text><polyline points="230 175 265 175" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="265 175 259 172 259 178" fill="#0f172a"/><text x="224" y="179" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">/TC</text><text x="272" y="179" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">fin de compte</text><polyline points="125 228 125 200" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="125 200 122 206 128 206" fill="#0f172a"/><text x="125" y="241" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">P0</text><polyline points="150 228 150 200" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="150 200 147 206 153 206" fill="#0f172a"/><text x="150" y="241" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">P1</text><polyline points="175 228 175 200" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="175 200 172 206 178 206" fill="#0f172a"/><text x="175" y="241" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">P2</text><polyline points="200 228 200 200" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="200 200 197 206 203 206" fill="#0f172a"/><text x="200" y="241" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">P3</text><text x="170" y="256" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">entrées de programmation</text><text x="170" y="18" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">compteur/décompteur BCD</text></svg>
:::

Sur le symbole, **U/D = 1** fait compter et **U/D = 0** fait décompter ; le 4510 avance quand **/CE = 0**, sur front montant de CP.

::: exemple Faire décompter un 74193
1. **Horloge** : les impulsions vont sur **DOWN**, car ce circuit a une horloge par sens.
2. **Autre horloge** : UP reste à **1**, sinon le décomptage ne se fait pas.
3. **Commandes** : CLR = 0 et /PL = 1, pour ne rien effacer ni charger.

:::

Pour les 74160 et 74163, les deux validations **ENP et ENT** doivent être à 1 pour compter.

::: piege Deux circuits « jumeaux » ne sont pas identiques
Le 74160 et le 74163 ont les mêmes broches, et l'on croit leurs remises à zéro pareilles. Celle du 74160 est **asynchrone**, celle du 74163 **synchrone** : le câblage d'un recyclage change.
:::

::: verifie
Il faut compter en binaire avec une remise à zéro qui attend le front d'horloge. Quel circuit de la table convient ?
---
Le **74163** : c'est un compteur binaire, et sa /CLR n'agit qu'au front montant.
:::

## ♻️ Recycler par la remise à zéro

Le compteur de bouteilles utilise un 4510, qui sait aller jusqu'à 9.

Comment le forcer à revenir à 0 après 5 ?

::: definition Recyclage et état fugitif
**Recycler**, c'est ramener le compteur au début du cycle par une porte logique qui détecte un état. Avec une commande **asynchrone**, on détecte la valeur qui **suit** le dernier état voulu : elle apparaît un très bref instant et disparaît. C'est l'**état fugitif**.
:::

::: figure L'état 6 déclenche MR puis disparaît aussitôt
<svg viewBox="0 0 340 198"><title>État fugitif d'un compteur modulo 6 recyclé par MR</title><polyline points="50 50 80 50 80 25 110 25 110 50 140 50 140 25 170 25 170 50 200 50 200 25 230 25 230 50 260 50 260 25 290 25 290 50 320 50" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="10" y="42" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">CP</text><rect x="50" y="68" width="30" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="65.0" y="84" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><rect x="80" y="68" width="60" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="110.0" y="84" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><rect x="140" y="68" width="60" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="170.0" y="84" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">5</text><rect x="200" y="68" width="12" height="24" fill="#fecaca" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="206.0" y="84" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a"></text><rect x="212" y="68" width="48" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="236.0" y="84" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">0</text><rect x="260" y="68" width="60" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="290.0" y="84" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">1</text><text x="10" y="84" font-size="11" font-weight="500" text-anchor="start" fill="#0f172a">Q</text><polyline points="50 130 200 130 200 108 212 108 212 130 320 130" fill="none" stroke="#b91c1c" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="10" y="124" font-size="11" font-weight="700" text-anchor="start" fill="#b91c1c">MR</text><polyline points="206 160 206 96" fill="none" stroke="#b91c1c" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"/><polygon points="206 96 203 102 209 102" fill="#b91c1c"/><text x="206" y="173" font-size="11" font-weight="500" text-anchor="middle" fill="#b91c1c">état fugitif 6 (0110) : très bref</text><text x="185" y="190" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">chronogramme d'illustration, durée de 6 agrandie</text></svg>
:::

Sur la figure, l'impulsion rouge de MR dure le même temps que la case de l'état 6.

::: exemple Modulo 6 avec un 4510
1. **État à détecter** : M = 6, donc 6 = 0110, car MR est asynchrone.
2. **Porte** : MR = Q2·Q1, les deux bits à 1 ; aucun état de 0 à 5 ne les a ensemble.
3. **Bouton d'initialisation** : MR = Init + Q2·Q1, car l'une ou l'autre cause doit effacer.
4. **Cycle obtenu** : 0, 1, 2, 3, 4, 5, puis 0.

:::

Avec /CLR, qui agit à 0, la porte est inversée : /CLR = /(Init + détection), une porte NON-OU.

::: piege Détecter l'état 5 avec MR
On écrit la porte pour 5 parce que 5 est la dernière valeur voulue. Avec une remise à zéro asynchrone, 5 serait effacé dès son apparition : le cycle serait 0 à 4, soit modulo **5**.
:::

::: propriete Quel état détecter ?
- Remise à zéro **asynchrone** : détecter **M**, qui est fugitif.
- Remise à zéro **synchrone** (74163) : détecter **M − 1**, qui reste une période entière.
- En comptage depuis 0, un ET des seuls bits à 1 suffit ; en décomptage, il faut vérifier les autres états du cycle.

:::

::: verifie
On veut un modulo 12 avec un 74163. Écrire /CLR.
---
La remise à zéro est synchrone : on détecte 11 = 1011, et /CLR est à 0 pour cet état, soit **/CLR = /(Q3·Q1·Q0)**.
:::

## 📥 Recycler par le chargement

Un compteur de casiers doit numéroter de 3 à 8, sans jamais afficher 0, 1 ou 2.

La remise à zéro ne sait revenir qu'à 0 : quelle autre commande utiliser ?

::: definition Recyclage par chargement
On place la **valeur initiale** sur les entrées P0 à P3 (ou A à D), puis une porte active PL ou /LOAD à la fin du cycle. Le « mot de recyclage » du résumé est la valeur détectée : la **suivante** de la valeur finale si le chargement est asynchrone, la **valeur finale** elle-même s'il est synchrone.
:::

::: figure De 3 à 8 : l'état détecté dépend du mode de chargement
<svg viewBox="0 0 350 172"><title>Cycle de 3 à 8 selon le mode de chargement</title><text x="20" y="18" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">Chargement asynchrone : 9 est fugitif</text><rect x="20" y="28" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="35" y="46" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><polyline points="50 41 67 41" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="67 41 61 38 61 44" fill="#0f172a"/><rect x="67" y="28" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="82" y="46" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><polyline points="97 41 114 41" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="114 41 108 38 108 44" fill="#0f172a"/><rect x="114" y="28" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="129" y="46" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">5</text><polyline points="144 41 161 41" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="161 41 155 38 155 44" fill="#0f172a"/><rect x="161" y="28" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="176" y="46" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">6</text><polyline points="191 41 208 41" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="208 41 202 38 202 44" fill="#0f172a"/><rect x="208" y="28" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="223" y="46" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">7</text><polyline points="238 41 255 41" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="255 41 249 38 249 44" fill="#0f172a"/><rect x="255" y="28" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="270" y="46" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">8</text><polyline points="285 41 302 41" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="302 41 296 38 296 44" fill="#0f172a"/><rect x="302" y="28" width="30" height="26" fill="#fecaca" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-dasharray="4 3"/><text x="317" y="46" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">9</text><polyline points="317 54 317 72 35 72 35 54" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="35 54 32 60 38 60" fill="#0f172a"/><text x="20" y="106" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">Chargement synchrone : 8 est un état réel</text><rect x="20" y="116" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="35" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">3</text><polyline points="50 129 67 129" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="67 129 61 126 61 132" fill="#0f172a"/><rect x="67" y="116" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="82" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">4</text><polyline points="97 129 114 129" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="114 129 108 126 108 132" fill="#0f172a"/><rect x="114" y="116" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="129" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">5</text><polyline points="144 129 161 129" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="161 129 155 126 155 132" fill="#0f172a"/><rect x="161" y="116" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="176" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">6</text><polyline points="191 129 208 129" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="208 129 202 126 202 132" fill="#0f172a"/><rect x="208" y="116" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="223" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">7</text><polyline points="238 129 255 129" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="255 129 249 126 249 132" fill="#0f172a"/><rect x="255" y="116" width="30" height="26" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="270" y="134" font-size="12" font-weight="700" text-anchor="middle" fill="#0f172a">8</text><polyline points="270 142 270 160 35 160 35 142" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="35 142 32 148 38 148" fill="#0f172a"/></svg>
:::

La case rouge de la première ligne n'existe pas sur la seconde.

::: exemple Cycle de 3 à 8 avec un 4510 puis avec un 74160
1. **Valeur à charger** : 3, donc 0011 sur les entrées, car c'est le début du cycle.
2. **4510, asynchrone** : détecter 9 = 1001, donc PL = Q3·Q0.
3. **74160, synchrone** : détecter 8 = 1000 ; de 3 à 8, Q3 ne vaut 1 qu'à 8, donc /LOAD = /Q3.
4. **Modulo** : 8 − 3 + 1 = 6 états dans les deux cas.

:::

::: piege Le modulo n'est pas la valeur finale
Pour un cycle de 3 à 8, on répond « modulo 8 » ou « modulo 9 » d'après la porte. Le modulo compte les états **parcourus** : final − initial + 1.
:::

::: propriete Modulo d'un cycle chargé
En comptage, M = valeur finale − valeur initiale + 1. Cas limite : charger 0 revient à recycler à zéro, avec M = valeur finale + 1.
:::

::: verifie
Un 4516 doit parcourir 5 à 12. Que placer sur P3 P2 P1 P0, et quelle équation donner à PL ?
---
P3 P2 P1 P0 = **0101**. Le chargement est asynchrone, on détecte 13 = 1101, donc **PL = Q3·Q2·Q0** ; le modulo vaut 8.
:::

## ⏬ Décompter avec préchargement

Un minuteur affiche le temps restant : il part de la valeur réglée et doit finir à 0.

Que se passe-t-il à l'impulsion qui suit 0 ?

::: definition Décompteur préchargé
En décomptage, un compteur passe après 0 à **9** (BCD) ou à **15** (binaire, 4 bits). On **précharge** la valeur de départ, puis on choisit : **recharger** (le cycle recommence) ou **bloquer** (le compte reste à 0).
:::

::: figure Tant que Q n'est pas nul, l'horloge H passe ; à 0000 elle est bloquée
<svg viewBox="0 0 355 192"><title>Décompteur à préchargement qui s'arrête à zéro</title><rect x="150" y="50" width="90" height="100" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="195" y="95" font-size="13" font-weight="700" text-anchor="middle" fill="#0f172a">4510</text><text x="195" y="113" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">U/D = 0</text><text x="156" y="79" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">CP</text><text x="156" y="139" font-size="10" font-weight="700" text-anchor="start" fill="#0f172a">PL</text><path d="M 90 60 L 105 60 A 15 15 0 0 1 105 90 L 90 90 Z" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="102" y="80" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">ET</text><polyline points="40 68 90 68" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="34" y="72" font-size="12" font-weight="700" text-anchor="end" fill="#0f172a">H</text><polyline points="120 75 150 75" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="150 75 144 72 144 78" fill="#0f172a"/><polyline points="110 135 150 135" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="150 135 144 132 144 138" fill="#0f172a"/><text x="104" y="139" font-size="11" font-weight="700" text-anchor="end" fill="#0f172a">Init</text><polyline points="240 65 280 65" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="246" y="62" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">Q0</text><polyline points="240 85 280 85" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="246" y="82" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">Q1</text><polyline points="240 105 280 105" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="246" y="102" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">Q2</text><polyline points="240 125 280 125" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><text x="246" y="122" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">Q3</text><rect x="280" y="55" width="40" height="80" fill="#fde68a" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="300" y="99" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">OU</text><polyline points="320 95 340 95 340 25 65 25 65 82 90 82" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="90 82 84 79 84 85" fill="#0f172a"/><text x="200" y="19" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">Z = 0 seulement quand Q = 0000</text><text x="341" y="112" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">Z</text><polyline points="165 172 165 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="165 150 162 156 168 156" fill="#0f172a"/><polyline points="185 172 185 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="185 150 182 156 188 156" fill="#0f172a"/><polyline points="205 172 205 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="205 150 202 156 208 156" fill="#0f172a"/><polyline points="225 172 225 150" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="225 150 222 156 228 156" fill="#0f172a"/><text x="195" y="186" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">P3 P2 P1 P0 : valeur chargée</text></svg>
:::

La sortie Z du OU ouvre ou ferme le ET placé devant CP, et Init commande PL.

::: exemple Décompteur modulo 6 avec un 4510 qui recharge
1. **Cycle** : 5, 4, 3, 2, 1, 0, soit six états, et l'on charge 5 = 0101.
2. **Sortie du cycle** : après 0 vient 9 = 1001, car le 4510 est BCD.
3. **Porte** : PL = Q3·Q0 détecte ce 9 fugitif et recharge 5, car PL est asynchrone.

:::

::: piege Détecter 0 pour recharger
Avec PL asynchrone, recharger dès que Q = 0000 efface l'état 0 aussitôt : il n'est plus affiché. Pour garder 0 dans le cycle, on détecte la valeur **qui le suit**.
:::

::: methode Arrêter à zéro
- Bloquer l'horloge : CP = H·Z, avec Z = Q3 + Q2 + Q1 + Q0.
- Ou agir sur la validation : /CE = 1 pour un 4510.
- Partant de N, le compteur atteint 0 après **N** impulsions.

:::

La même porte sur l'horloge bloque un comptage à une **butée haute** : on coupe l'horloge dès que l'état limite est détecté.

::: verifie
Un 4516 décompteur doit parcourir 9 à 0 puis recommencer. Quel état détecter, et que charger ?
---
Après 0 vient **15 = 1111** (binaire) : PL = Q3·Q2·Q1·Q0, avec **1001** sur P3 à P0.
:::

## 🔗 Mise en cascade

Le compteur journalier doit compter des kilomètres jusqu'à 99, et un 4510 s'arrête à 9.

Comment le second circuit sait-il qu'il doit avancer ?

::: definition Cascade synchrone et asynchrone
**Synchrone** : tous les étages reçoivent la **même horloge**, et la retenue d'un étage **valide** le suivant. **Asynchrone** : seul le premier reçoit l'horloge, et la retenue d'un étage sert d'**horloge** au suivant.
:::

::: figure Seul le fil de la retenue change de destination
<svg viewBox="0 0 340 236"><title>Cascade synchrone et cascade asynchrone de deux 4510</title><text x="10" y="15" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">Synchrone : horloge commune</text><rect x="70" y="40" width="80" height="50" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="110" y="70" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">unités</text><rect x="230" y="40" width="80" height="50" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="270" y="70" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">dizaines</text><polyline points="40 110 270 110 270 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="270 90 267 96 273 96" fill="#0f172a"/><polyline points="110 110 110 90" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="110 90 107 96 113 96" fill="#0f172a"/><circle cx="110" cy="110" r="2.5" fill="#0f172a"/><text x="34" y="114" font-size="12" font-weight="700" text-anchor="end" fill="#0f172a">H</text><text x="118" y="102" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">CP</text><text x="278" y="102" font-size="10" font-weight="500" text-anchor="start" fill="#0f172a">CP</text><polyline points="150 65 230 65" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="230 65 224 62 224 68" fill="#0f172a"/><text x="190" y="58" font-size="10" font-weight="500" text-anchor="middle" fill="#b91c1c">/TC → /CE</text><polyline points="40 65 70 65" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="70 65 64 62 64 68" fill="#0f172a"/><text x="36" y="69" font-size="10" font-weight="500" text-anchor="end" fill="#0f172a">/CE = 0</text><text x="10" y="145" font-size="11" font-weight="700" text-anchor="start" fill="#0f172a">Asynchrone : la retenue sert d'horloge</text><rect x="70" y="160" width="80" height="50" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="110" y="190" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">unités</text><rect x="230" y="160" width="80" height="50" fill="#dbeafe" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round"/><text x="270" y="190" font-size="11" font-weight="700" text-anchor="middle" fill="#0f172a">dizaines</text><polyline points="40 185 70 185" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="70 185 64 182 64 188" fill="#0f172a"/><text x="34" y="189" font-size="12" font-weight="700" text-anchor="end" fill="#0f172a">H</text><text x="58" y="178" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">CP</text><polyline points="150 185 230 185" fill="none" stroke="#0f172a" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/><polygon points="230 185 224 182 224 188" fill="#0f172a"/><text x="190" y="178" font-size="10" font-weight="500" text-anchor="middle" fill="#b91c1c">/TC → CP</text><text x="190" y="228" font-size="10" font-weight="500" text-anchor="middle" fill="#0f172a">/CE = 0 sur les deux étages</text></svg>
:::

Les signaux nommés sur la figure sont ceux du 4510 ; /TC vaut 0 à la fin du cycle.

| Famille | Cascade synchrone | Cascade asynchrone |
| --- | --- | --- |
| 4510, 4516 | /TC → /CE | /TC → CP |
| 74160, 74163 | RCO → ENT | RCO inversé → CLK |
| 74192, 74193 | non étudiée ici | CO → UP, BO → DOWN |

::: exemple Recycler à 37 une cascade de deux 4510
1. **Modulo maximal** : 10 × 10 = 100, car chaque étage BCD compte ses dix états.
2. **Écrire 37 en BCD** : dizaines 0011, unités 0111.
3. **Porte** : MR = Q1D·Q0D·Q2U·Q1U·Q0U, envoyée aux **deux** circuits.

:::

Avec deux 4516, les poids sont 1 à 8 puis 16, 32, 64, 128 : 37 = 32 + 4 + 1, donc MR = Q5·Q2·Q0.

::: piege Lire une cascade binaire comme une cascade BCD
La sortie Q0 du second étage pèse **10** derrière un étage BCD, mais **16** derrière un étage binaire. On lit le type du circuit avant d'écrire les poids.
:::

::: propriete Modulo d'une cascade
Le modulo maximal est le **produit** des modulos des étages : 100 pour deux étages BCD, 256 pour deux étages binaires, 16 × 16 × 16 = 4096 pour trois. Un recyclage réduit ensuite ce modulo, et les bits sont numérotés à la suite : Q0 à Q3, puis Q4 à Q7, puis Q8 à Q11. En décomptage, après 00 vient 99 (deux étages BCD) ou 255 (deux étages binaires) : c'est cet état que l'on détecte pour recharger.
:::

::: verifie
Trois 4516 en cascade doivent former un modulo 600. Quelle équation donner à MR ?
---
600 = 512 + 64 + 16 + 8, soit les bits de rangs 9, 6, 4 et 3 : **MR = Q9·Q6·Q4·Q3**.
:::

::: retenir
Modulo = nombre d'états ; asynchrone : on détecte la valeur suivante ; synchrone : la dernière valeur ; cascade : les modulos se multiplient.
:::

> 🏆 Vous savez maintenant plier un compteur intégré au cycle que la machine réclame.
