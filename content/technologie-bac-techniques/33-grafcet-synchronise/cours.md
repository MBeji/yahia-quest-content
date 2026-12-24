# 🔗 Le GRAFCET synchronisé : plusieurs GRAFCETs, un seul système

> 💡 «Un seul GRAFCET géant, on s'y perd. Une équipe de petits GRAFCETs qui se parlent, on la dépanne.»

Ce chapitre suit un **système de tri** : un vérin pousse une pièce hors du magasin, un convoyeur la déplace, puis des vérins l'aiguillent. On découpe ce fonctionnement en **tâches**, on les coordonne, on les sécurise, puis on les programme dans un **PIC16F876A**.

> 🗡️ Le manuel est un manuel d'**activités** : ses cases à compléter n'ont pas de corrigé. Les réponses de ce cours sont établies avec le résumé officiel et les règles usuelles du GRAFCET ; les systèmes et les valeurs inventés pour s'entraîner sont annoncés comme **illustrations**.

Notation des équations : « · » se lit **et**, « + » se lit **ou**, et « / » placé devant un nom se lit **barre** (/a est le complément de a).

## 🧩 Rappel : étapes, transitions et franchissement

Au départ du tri, un vérin doit sortir sa tige pour pousser une pièce, puis la rentrer.
Comment écrire cet ordre sans ambiguïté ?

::: definition Les éléments d'un GRAFCET
Une **étape** (carré numéroté) est active ou inactive ; sa variable Xn vaut 1 quand l'étape n est active. Une **action** est ce que commande l'étape. Une **transition** (petit trait) sépare deux étapes et porte une **réceptivité**, la condition logique du passage. L'étape **initiale** est dessinée avec un double carré.
:::

::: figure Le cycle du vérin : une étape au repos, une étape qui commande YV1, une étape de retour, chaque passage étant gardé par sa réceptivité
<svg viewBox="0 0 340 270">
<path d="M100 8V20" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<rect x="87" y="20" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="90" y="23" width="20" height="18" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="100" y="36" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">0</text>
<path d="M100 44V100" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M91 72H109" fill="none" stroke="#0f172a" stroke-width="3"/><text x="114" y="76" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">SB1</text>
<rect x="87" y="100" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="100" y="116" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M113 112H124" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="124" y="102" width="56" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="152.0" y="116" text-anchor="middle" fill="#0f172a" font-size="11">YV1</text>
<path d="M100 124V180" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M91 152H109" fill="none" stroke="#0f172a" stroke-width="3"/><text x="114" y="156" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">SQ6</text>
<rect x="87" y="180" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="100" y="196" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">2</text>
<path d="M100 204V252H40V8H100" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M91 230H109" fill="none" stroke="#0f172a" stroke-width="3"/><text x="114" y="234" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">SQ5</text>
<text x="232" y="36" text-anchor="start" fill="#0f172a" font-size="11">étape (initiale)</text>
<path d="M228 32H118" fill="none" stroke="#0f6e56" stroke-width="1" stroke-dasharray="3 3"/>
<text x="232" y="116" text-anchor="start" fill="#0f172a" font-size="11">action</text>
<path d="M228 112H184" fill="none" stroke="#0f6e56" stroke-width="1" stroke-dasharray="3 3"/>
<text x="232" y="76" text-anchor="start" fill="#0f172a" font-size="11">transition</text>
<text x="232" y="156" text-anchor="start" fill="#0f172a" font-size="11">réceptivité : SQ6</text>
<path d="M228 152H146" fill="none" stroke="#0f6e56" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M228 72H136" fill="none" stroke="#0f6e56" stroke-width="1" stroke-dasharray="3 3"/>
</svg>
:::

Sur la figure, la variable X1 vaut 1 exactement quand le carré 1 est l'étape active.

::: exemple Suivre le vérin (SB1 : bouton départ, SQ6 : tige sortie, SQ5 : tige rentrée)

1. L'étape 0 est active : elle **valide** la transition qui la suit, car seule une transition validée peut être franchie.
2. On appuie sur SB1 : la réceptivité devient vraie, la transition est franchie, 0 se désactive et 1 s'active.
3. L'étape 1 commande YV1 : la tige sort tant que 1 est active.
4. SQ6 s'actionne : passage à l'étape 2, sans action, donc le ressort de ce vérin rentre la tige.
5. SQ5 s'actionne : retour à l'étape 0.

:::

::: piege Croire qu'une réceptivité vraie suffit
Si SQ6 est actionné alors que l'étape 1 est inactive, rien ne se passe. L'erreur tente parce que le capteur « dit oui ». Il faut **les deux** : étape amont active **et** réceptivité vraie.
:::

::: propriete Règle de franchissement
Une transition est franchie quand elle est **validée** (toutes ses étapes amont actives) **et** que sa réceptivité est vraie. Le franchissement active les étapes aval et désactive les étapes amont.
:::

::: verifie
L'étape 2 est active et SB1 est enfoncé. Que se passe-t-il ?
---

La transition qui suit l'étape 2 porte SQ5, pas SB1 : elle n'est franchie que lorsque SQ5 est vrai. SB1 n'agit que si l'étape 0 est active.
:::

::: retenir
Franchir une transition : étape amont active **et** réceptivité vraie.
:::

## 👓 Trois points de vue d'un même GRAFCET

La phrase « sortir la tige » parle à l'utilisateur ; « RB0 » parle au microcontrôleur.
Comment passer de l'une à l'autre sans changer le fonctionnement ?

::: definition Les points de vue
Le GRAFCET de la **partie opérative** décrit ce que fait la machine, avec des phrases. Celui de la **partie commande** nomme les préactionneurs (YV1, KA1) et les capteurs (SQ6). Le GRAFCET **codé microcontrôleur** remplace chaque nom par la broche du circuit (RB0, RC2) et les étapes par des variables X0, X1…
:::

::: figure La même étape écrite trois fois : la structure ne change pas, seuls les noms changent
<svg viewBox="0 0 340 175">
<text x="55" y="16" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">Partie</text>
<text x="55" y="30" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">opérative</text>
<path d="M18 40V90" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M9 62H27" fill="none" stroke="#0f172a" stroke-width="3"/><text x="31" y="66" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">départ</text>
<rect x="5" y="90" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="18" y="106" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M31 102H42" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="42" y="92" width="58" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="71.0" y="106" text-anchor="middle" fill="#0f172a" font-size="11">Sortir tige</text>
<path d="M18 114V166" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M9 140H27" fill="none" stroke="#0f172a" stroke-width="3"/><text x="31" y="144" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">tige sortie</text>
<text x="169" y="16" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">Partie</text>
<text x="169" y="30" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">commande</text>
<path d="M132 40V90" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M123 62H141" fill="none" stroke="#0f172a" stroke-width="3"/><text x="145" y="66" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">SB1</text>
<rect x="119" y="90" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="132" y="106" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M145 102H156" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="156" y="92" width="58" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="185.0" y="106" text-anchor="middle" fill="#0f172a" font-size="11">YV1</text>
<path d="M132 114V166" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M123 140H141" fill="none" stroke="#0f172a" stroke-width="3"/><text x="145" y="144" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">SQ6</text>
<text x="283" y="16" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">Codé</text>
<text x="283" y="30" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">microcontrôleur</text>
<path d="M246 40V90" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M237 62H255" fill="none" stroke="#0f172a" stroke-width="3"/><text x="259" y="66" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">RC0</text>
<rect x="233" y="90" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="246" y="106" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M259 102H270" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="270" y="92" width="58" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="299.0" y="106" text-anchor="middle" fill="#0f172a" font-size="11">RB0</text>
<path d="M246 114V166" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M237 140H255" fill="none" stroke="#0f172a" stroke-width="3"/><text x="259" y="144" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">RC2</text>
</svg>
:::

La broche RB0 de la troisième colonne est celle qui commande YV1 dans la table d'affectation.

::: exemple Coder « sortir la tige » avec la table : SB1 → RC0, SQ6 → RC2, YV1 → RB0

1. L'action « sortir la tige » est réalisée par le distributeur à commande **YV1** : c'est le nom en partie commande.
2. « Tige sortie » est détectée par **SQ6** : la phrase devient un capteur.
3. La table relie YV1 à **RB0** et SQ6 à **RC2** : on remplace chaque nom par sa broche.

:::

::: piege Mettre un capteur dans une case d'action
Écrire SQ6 dans la case d'action inverse les rôles : le capteur **renseigne** (réceptivité), le préactionneur **agit** (action). Le nom ressemble à une sortie, mais SQ6 est une entrée du circuit.
:::

::: methode Passer d'un point de vue à l'autre

1. Garder les mêmes étapes et les mêmes transitions.
2. Traduire chaque action : phrase → préactionneur → broche de sortie.
3. Traduire chaque réceptivité : phrase → capteur ou bouton → broche d'entrée.

Cas limite : une étape sans action reste sans action dans les trois points de vue.

:::

::: verifie
La table donne KA1 → RB1. Comment s'écrit l'action « faire tourner le convoyeur » dans les deux autres points de vue ?
---

En partie commande, c'est **KA1**, le relais qui alimente le moteur ; en codé microcontrôleur, on remplace KA1 par sa broche, **RB1**.
:::

::: retenir
Trois points de vue, une seule structure : phrase, puis préactionneur et capteur, puis broche.
:::

## 🔀 Divergence en OU, divergence en ET

Après une étape, deux suites sont possibles : **choisir** l'une des deux, ou **lancer les deux** en même temps. Comment les distinguer sur le dessin ?

Le résumé de cette séquence n'expose pas ces règles : ce sont les règles usuelles du GRAFCET, utiles pour les sujets d'examen.

::: definition Les deux divergences
**Divergence en OU** : un trait **simple**, puis **une transition par branche** ; on suit la branche dont la réceptivité est vraie, et les réceptivités doivent s'exclure. **Divergence en ET** : **une seule transition**, puis un trait **double** ; toutes les branches s'activent ensemble.
:::

::: figure À gauche on choisit une branche ; à droite on lance les deux, puis on les attend toutes les deux
<svg viewBox="0 0 340 225">
<text x="85" y="14" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">Divergence en OU</text>
<rect x="72" y="22" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="85" y="38" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">3</text>
<path d="M85 46V60H45V95" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M85 60H125V95" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M36 76H54" fill="none" stroke="#0f172a" stroke-width="3"/><text x="59" y="80" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">a</text>
<path d="M116 76H134" fill="none" stroke="#0f172a" stroke-width="3"/><text x="139" y="80" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">/a</text>
<rect x="32" y="95" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="45" y="111" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">4</text>
<rect x="112" y="95" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="125" y="111" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">5</text>
<path d="M45 119V166H85V192" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M125 119V166H85" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M36 142H54" fill="none" stroke="#0f172a" stroke-width="3"/><text x="59" y="146" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">b</text>
<path d="M116 142H134" fill="none" stroke="#0f172a" stroke-width="3"/><text x="139" y="146" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">c</text>
<rect x="72" y="192" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="85" y="208" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">6</text>
<path d="M170 10V218" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 4"/>
<text x="255" y="14" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">Divergence en ET</text>
<rect x="242" y="22" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="255" y="38" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">3</text>
<path d="M255 46V72" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M246 58H264" fill="none" stroke="#0f172a" stroke-width="3"/><text x="269" y="62" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">a</text>
<path d="M205 72H305" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M205 76H305" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M215 76V95" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M295 76V95" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<rect x="202" y="95" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="215" y="111" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">4</text>
<rect x="282" y="95" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="295" y="111" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">5</text>
<path d="M215 119V150" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M295 119V150" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M205 150H305" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M205 154H305" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M255 154V192" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M246 172H264" fill="none" stroke="#0f172a" stroke-width="3"/><text x="269" y="176" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">=1</text>
<rect x="242" y="192" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="255" y="208" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">6</text>
</svg>
:::

Le trait double du dessin de droite est celui qui signifie « en même temps ».

::: exemple Lire les deux dessins

1. À gauche, depuis 3, si a = 1 on active 4 ; si /a = 1 (a = 0) on active 5 : une seule des deux, car a et /a s'excluent.
2. La convergence en OU a une transition au bout de **chaque** branche : b mène de 4 à 6, c mène de 5 à 6.
3. À droite, quand a devient vrai, 4 **et** 5 s'activent, car la transition précède le trait double.
4. La convergence en ET n'est franchie que lorsque 4 **et** 5 sont actives ; ici la réceptivité « =1 » est toujours vraie.

:::

::: piege Franchir une convergence en ET dès la première branche finie
La branche terminée semble « prête ». Mais la transition n'est validée que si **toutes** les étapes au-dessus du trait double sont actives : la branche la plus lente impose sa durée.
:::

::: propriete Compter les étapes actives
Après une divergence en OU, **une** branche évolue ; après une divergence en ET, **toutes** les branches évoluent, chacune à son rythme.
:::

::: verifie
Dans le dessin de droite, l'étape 4 est active et 5 ne l'est plus encore : elle n'a jamais été atteinte. Est-ce possible juste après la divergence ?
---

Non : la divergence en ET active 4 et 5 au même instant. Seul un dessin en OU laisse l'une des deux étapes inactive.
:::

::: retenir
OU : une transition par branche, une seule branche ; ET : une transition, un trait double, toutes les branches.
:::

## ⏱️ Temporisation d'étape et compteur

Une cuve doit être mélangée 8 s, et l'on veut arrêter après trois cuves. Comment un GRAFCET mesure-t-il une durée et compte-t-il des passages ?

Ces deux écritures viennent des usages du GRAFCET et des sujets d'examen ; le résumé de la séquence ne les expose pas.

::: definition Temporisation et compteur
La réceptivité **t1/1/8s** se lit : temporisateur T1, lancé par l'étape 1, durée 8 s. Elle devient vraie 8 s après l'activation de l'étape 1. Un **compteur** est une variable : l'action **C:=0** l'initialise, l'action **C:=C+1** ajoute 1 ; les réceptivités testent sa valeur (C<3, C=3).
:::

::: figure Illustration : la boucle 1 → 2 → 1 se répète tant que C<3, puis on revient à l'étape initiale
<svg viewBox="0 0 340 262">
<path d="M110 6V18" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<rect x="97" y="18" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="100" y="21" width="20" height="18" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="110" y="34" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">0</text>
<path d="M123 30H134" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="134" y="20" width="56" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="162.0" y="34" text-anchor="middle" fill="#0f172a" font-size="11">C:=0</text>
<path d="M110 42V84" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M101 62H119" fill="none" stroke="#0f172a" stroke-width="3"/><text x="124" y="66" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">m</text>
<rect x="97" y="84" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="110" y="100" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M123 96H134" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="134" y="86" width="66" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="167.0" y="100" text-anchor="middle" fill="#0f172a" font-size="11">KM1, T1</text>
<path d="M110 108V150" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M101 130H119" fill="none" stroke="#0f172a" stroke-width="3"/><text x="124" y="134" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">t1/1/8s</text>
<rect x="97" y="150" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="110" y="166" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">2</text>
<path d="M123 162H134" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="134" y="152" width="66" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="167.0" y="166" text-anchor="middle" fill="#0f172a" font-size="11">C:=C+1</text>
<path d="M110 174V188H70V220" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M110 188H190V220" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M61 204H79" fill="none" stroke="#0f172a" stroke-width="3"/><text x="82" y="208" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">C&lt;3</text>
<path d="M181 204H199" fill="none" stroke="#0f172a" stroke-width="3"/><text x="204" y="208" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">C=3</text>
<path d="M70 220V232H34V72H110" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M190 220V246H14V6H110" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<text x="218" y="66" text-anchor="start" fill="#0f172a" font-size="11">m : départ</text>
<text x="218" y="100" text-anchor="start" fill="#0f172a" font-size="11">mélange 8 s</text>
<text x="218" y="166" text-anchor="start" fill="#0f172a" font-size="11">compte 1 cuve</text>
</svg>
:::

Le temporisateur repart de zéro à chaque nouvelle activation de l'étape 1.

::: exemple Durée et comptage pour trois cuves (valeurs d'illustration)

1. L'étape 0 met C à 0 : sans cela, le comptage du cycle précédent resterait.
2. Étape 1 : mélange pendant 8 s ; puis étape 2 : C passe à 1.
3. C<3 : on repart à l'étape 1. Aux passages suivants, C vaut 2 puis 3.
4. C=3 : retour à l'étape 0. Il y a eu 3 mélanges, soit 3 × 8 = 24 s de mélange.

:::

::: piege Incrémenter à chaque tour de programme
Dans un programme, écrire « si X2 alors C:=C+1 » avec les sorties ajoute 1 **à chaque tour de boucle** tant que l'étape 2 reste active. Le signe tente, car il ressemble à une action. Il faut ajouter 1 **au franchissement** qui active l'étape, une seule fois.
:::

::: methode Programmer la durée et le compteur
En MikroC, la temporisation est faite dans la partie « sorties » ; T passe à 1 quand le délai est écoulé.

```
if (x0 && m)        { x0=0; x1=1; }
if (x1 && T)        { x1=0; x2=1; C++; }  // franchissement : C + 1 une fois
if (x2 && (C < 3))  { x2=0; x1=1; }
if (x2 && (C == 3)) { x2=0; x0=1; }
if (x0) C = 0;
if (x1) { delay_ms(8000); T = 1; } else T = 0;
```

Cas limite : pendant `delay_ms`, le programme attend et ne lit plus aucune entrée. En MikroPascal, les sujets écrivent aussi `vdelay_ms(…)`, même rôle.

:::

::: verifie
La réceptivité d'une étape 4 est t2/4/6s. Quand devient-elle vraie ?
---

6 s après l'activation de l'étape 4 : le deuxième nombre désigne l'étape qui lance le temporisateur, le dernier donne la durée.
:::

::: retenir
t1/n/d : vrai d secondes après l'activation de l'étape n ; un compteur s'incrémente une fois par passage.
:::

## 🤝 GRAFCET de coordination et GRAFCETs de tâches

Le tri peut s'écrire en un seul grand GRAFCET, difficile à lire et à dépanner.
Comment le découper sans changer le fonctionnement ?

::: definition GCT, GT et dialogue
Chaque **tâche** (positionner, déplacer, aiguiller) a son **GRAFCET de tâche (GT)**. Un **GRAFCET de coordination de tâches (GCT)** les lance dans l'ordre. Ils dialoguent par les **variables d'étape Xi**, en quatre temps : **appel → exécution → réponse → initialisation**.
:::

::: figure Le GCT appelle la tâche de positionnement, attend sa réponse, puis l'autorise à revenir au départ
<svg viewBox="0 0 340 300">
<text x="70" y="16" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700">GCT</text>
<text x="258" y="16" text-anchor="middle" fill="#0f172a" font-size="13" font-weight="700">GT1 (positionner)</text>
<rect x="57" y="30" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="60" y="33" width="20" height="18" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="70" y="46" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M70 54V100" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M61 76H79" fill="none" stroke="#0f172a" stroke-width="3"/><text x="58" y="80" text-anchor="end" fill="#0f6e56" font-size="11" font-weight="700">SB1·SQ1</text>
<rect x="57" y="100" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="116" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">2</text>
<path d="M70 124V190" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M61 160H79" fill="none" stroke="#0f172a" stroke-width="3"/><text x="58" y="164" text-anchor="end" fill="#0f6e56" font-size="11" font-weight="700">X8</text>
<rect x="57" y="190" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="70" y="206" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">3</text>
<path d="M70 214V240" fill="none" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="3 3"/>
<rect x="237" y="30" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="240" y="33" width="20" height="18" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="250" y="46" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">5</text>
<path d="M250 54V100" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M241 82H259" fill="none" stroke="#0f172a" stroke-width="3"/><text x="264" y="86" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">X2</text>
<rect x="237" y="100" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="250" y="116" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">6</text>
<path d="M263 112H274" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="274" y="102" width="40" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="294.0" y="116" text-anchor="middle" fill="#0f172a" font-size="11">YV1</text>
<path d="M250 124V150" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M241 137H259" fill="none" stroke="#0f172a" stroke-width="3"/><text x="264" y="141" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">SQ6</text>
<rect x="237" y="150" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="250" y="166" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">7</text>
<path d="M250 174V200" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M241 187H259" fill="none" stroke="#0f172a" stroke-width="3"/><text x="264" y="191" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">SQ5</text>
<rect x="237" y="200" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="250" y="216" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">8</text>
<path d="M250 224V262H185V22H250V30" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M241 244H259" fill="none" stroke="#0f172a" stroke-width="3"/><text x="264" y="248" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">X3</text>
<path d="M83 112L232 83" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 3"/><path d="M240 82L231 79L233 87Z" fill="#0f6e56"/>
<circle cx="150" cy="99" r="9" fill="#0f6e56"/><text x="150" y="103" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">1</text>
<path d="M237 212L90 162" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 3"/><path d="M80 159L90 158L87 167Z" fill="#0f6e56"/>
<circle cx="150" cy="183" r="9" fill="#0f6e56"/><text x="150" y="187" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">3</text>
<path d="M83 202L232 243" fill="none" stroke="#0f6e56" stroke-width="1.4" stroke-dasharray="5 3"/><path d="M241 245L233 238L231 247Z" fill="#0f6e56"/>
<circle cx="150" cy="221" r="9" fill="#0f6e56"/><text x="150" y="225" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">4</text>
<circle cx="322" cy="162" r="9" fill="#0f6e56"/><text x="322" y="166" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700">2</text>
<text x="70" y="280" text-anchor="middle" fill="#0f172a" font-size="11">1 appel · 2 exécution</text>
<text x="250" y="280" text-anchor="middle" fill="#0f172a" font-size="11">3 réponse · 4 initialisation</text>
</svg>
:::

Sur le dessin, la réceptivité X2 du GT est vraie parce que le carré 2 du GCT est actif.

::: exemple Le dialogue avec la tâche « positionner »

1. **Appel** : le GCT active son étape 2 ; X2 = 1 fait quitter à GT1 son étape initiale 5.
2. **Exécution** : GT1 passe par 6 (YV1) puis 7, seul, avec ses capteurs SQ6 et SQ5.
3. **Réponse** : GT1 arrive à l'étape 8, **sans action** ; X8 = 1 informe le GCT, qui passe à 3.
4. **Initialisation** : X3 = 1 permet à GT1 de revenir à l'étape 5, prêt pour le cycle suivant.

:::

Les autres tâches du tri suivent le même schéma : le GCT passe de 3 à 4 sur la réponse de la tâche de déplacement, puis de 4 à 1 quand **l'une** des tâches d'aiguillage a répondu.

::: piege Faire attendre au GCT le capteur de la tâche
Mettre SQ5 après l'étape 2 du GCT semble suffisant, puisque SQ5 marque la fin. Mais SQ5 peut être vrai **avant** la sortie de la tige : la tige est rentrée au départ. Le GCT attend la **variable d'étape** d'attente, ici X8.
:::

::: methode Construire la synchronisation

1. Une transition initiale du GT contient la variable d'étape du GCT qui l'appelle.
2. Le GT se termine par une étape d'attente, dont la variable sert de réceptivité au GCT.
3. La dernière réceptivité du GT est la variable de l'étape du GCT qui suit la réponse, ou d'une étape plus loin.

Cas limite : si une tâche est appelée plusieurs fois par cycle, sa réceptivité d'appel est un **OU** de plusieurs variables (X2+X6).

:::

::: verifie
Un GCT appelle par son étape 4 une tâche dont les étapes sont 20 (initiale), 21 (action) et 22 (attente). Écris la réceptivité d'appel et celle que teste le GCT après l'étape 4.
---

La tâche quitte 20 quand l'étape appelante est active : réceptivité **X4**. Le GCT attend l'étape d'attente de la tâche : réceptivité **X22**.
:::

::: retenir
Appel (Xi du GCT), exécution, réponse (étape d'attente du GT), initialisation (Xi du GCT suivant).
:::

## 🛡️ Sécurité, conduite et forçage

Pendant une tâche, le GCT attend la réponse : il ne peut rien interrompre.
Si un opérateur frappe l'arrêt d'urgence, qui arrête tout ?

::: definition Les GRAFCETs de niveau supérieur
Le **GRAFCET de sécurité (GS)** gère l'énergie de la partie opérative et la sécurité. Le **GRAFCET de conduite (GC)** gère les modes de marche (automatique, manuel) et d'arrêt. Un **forçage** impose à un GRAFCET inférieur une situation : **GC {10}** impose à GC que seule son étape 10 soit active.
:::

::: figure À gauche : le GS du résumé, qui force GC et GCT tant qu'il reste à l'étape 0 ; à droite : la hiérarchie
<svg viewBox="0 0 340 270">
<text x="92" y="16" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">GS avec arrêt d'urgence</text>
<path d="M62 26V44" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<rect x="49" y="44" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="52" y="47" width="20" height="18" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="62" y="60" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">0</text>
<path d="M75 56H86" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="86" y="46" width="70" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="121.0" y="60" text-anchor="middle" fill="#0f172a" font-size="11">GC {10}</text>
<path d="M145 68V78" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<rect x="86" y="78" width="70" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="121" y="92" text-anchor="middle" fill="#0f172a" font-size="11">GCT {20}</text>
<path d="M156 56H162V88H156" fill="none" stroke="#0f6e56" stroke-width="1.6"/>
<path d="M62 68V140" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M53 112H71" fill="none" stroke="#0f172a" stroke-width="3"/><text x="76" y="116" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">/ARU</text>
<rect x="49" y="140" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="62" y="156" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M62 164V218H20V26H62" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M53 192H71" fill="none" stroke="#0f172a" stroke-width="3"/><text x="76" y="196" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">ARU</text>
<rect x="212" y="30" width="116" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="270" y="51" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">GS : sécurité</text>
<rect x="212" y="95" width="116" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="270" y="116" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">GC : conduite</text>
<rect x="212" y="160" width="116" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="270" y="181" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">GCT : coordination</text>
<rect x="212" y="225" width="116" height="34" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="270" y="246" text-anchor="middle" fill="#0f172a" font-size="11" font-weight="700">GT : tâches</text>
<path d="M270 64V95" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M270 95l-4 -8h8Z" fill="#0f6e56"/><text x="276" y="83" text-anchor="start" fill="#0f6e56" font-size="11">force</text>
<path d="M270 129V160" fill="none" stroke="#0f6e56" stroke-width="2"/><path d="M270 160l-4 -8h8Z" fill="#0f6e56"/><text x="276" y="148" text-anchor="start" fill="#0f6e56" font-size="11">force</text>
<path d="M270 194V225" fill="none" stroke="#0f172a" stroke-width="1.2" stroke-dasharray="4 3"/><text x="276" y="213" text-anchor="start" fill="#0f172a" font-size="11">coordonne</text>
</svg>
:::

La hiérarchie est GS > GC > GCT > GT : un niveau peut forcer un niveau inférieur, jamais l'inverse. Le GS peut forcer GC, GCT et GT ; le GC peut forcer le GCT ; entre GCT et GT, il n'y a que la coordination, sans forçage.

::: exemple Arrêt d'urgence (ARU = 1 quand le bouton est enfoncé)

1. En marche normale, le GS est à l'étape 1 : aucun forçage, le GC et le GCT évoluent librement.
2. Le GC est à l'étape 14, le GCT à l'étape 23, et l'on enfonce ARU : la transition 1→0 du GS est franchie.
3. L'étape 0 force : GC à {10} et GCT à {20}. Les étapes 14 et 23 sont désactivées.
4. On déverrouille ARU : /ARU = 1, le GS revient à 1. Le GC repart de 10, **pas** de 14.

:::

L'arrêt d'urgence met les actionneurs **hors énergie** et arrête immédiatement tout processus.

::: piege Croire qu'un forçage met la machine en pause
L'idée tente : on relâche et « ça reprend ». Or le forçage **désactive** les étapes en cours et impose la situation indiquée ; rien n'est mémorisé.
:::

::: methode Programmer un forçage
On écrit le forçage **après** les transitions, pour qu'il l'emporte : on met à 1 l'étape imposée et à 0 **toutes les autres** du GRAFCET forcé.

```
if (ARU) { x10=1; x11=0; x12=0; x13=0; x14=0; x15=0; }
```

:::

Sur certains systèmes, un capteur de capot joue le rôle de l'arrêt d'urgence : on lit toujours sa convention (quelle valeur au repos ?) avant d'écrire les réceptivités.

::: verifie
Le GC peut-il forcer le GS en situation initiale ?
---

Non : le GS est au-dessus du GC. Un forçage descend la hiérarchie (GS vers GC, GCT ou GT ; GC vers GCT), il ne la remonte pas.
:::

::: retenir
GS > GC > GCT > GT ; {10} : seule l'étape 10 du GRAFCET forcé est active.
:::

## ➕ Équations d'activation et de désactivation

Un microcontrôleur ne voit pas un dessin : il lui faut des équations. Quand une étape doit-elle s'allumer, et quand doit-elle s'éteindre ?

Cette écriture est la **règle usuelle** de traduction d'un GRAFCET ; les sujets d'examen la demandent.

::: definition Activation A(Xn) et désactivation D(Xn)
**A(Xn)** : la somme, sur chaque transition qui arrive à n, du produit « étape(s) amont · réceptivité ». **D(Xn)** : la variable de l'étape qui suit n ; en cas de choix (OU), la somme des étapes possibles. L'étape s'écrit Xn = A(Xn) + Xn · /D(Xn).
:::

::: figure Illustration : un poste de marquage ; depuis l'étape 3, on reprend une pièce (c·/d) ou l'on termine (c·d)
<svg viewBox="0 0 340 295">
<path d="M160 8V20" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<rect x="147" y="20" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><rect x="150" y="23" width="20" height="18" fill="none" stroke="#0f172a" stroke-width="1.2"/><text x="160" y="36" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">0</text>
<path d="M160 44V80" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M151 62H169" fill="none" stroke="#0f172a" stroke-width="3"/><text x="174" y="66" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">m</text>
<rect x="147" y="80" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="160" y="96" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">1</text>
<path d="M173 92H184" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="184" y="82" width="62" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="215.0" y="96" text-anchor="middle" fill="#0f172a" font-size="11">serrer</text>
<path d="M160 104V140" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M151 122H169" fill="none" stroke="#0f172a" stroke-width="3"/><text x="174" y="126" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">a</text>
<rect x="147" y="140" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="160" y="156" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">2</text>
<path d="M173 152H184" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="184" y="142" width="62" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="215.0" y="156" text-anchor="middle" fill="#0f172a" font-size="11">marquer</text>
<path d="M160 164V200" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M151 182H169" fill="none" stroke="#0f172a" stroke-width="3"/><text x="174" y="186" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">b</text>
<rect x="147" y="200" width="26" height="24" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/><text x="160" y="216" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">3</text>
<path d="M173 212H184" fill="none" stroke="#0f172a" stroke-width="1.6"/><rect x="184" y="202" width="62" height="20" fill="#ffffff" stroke="#0f6e56" stroke-width="1.6"/><text x="215.0" y="216" text-anchor="middle" fill="#0f172a" font-size="11">desserrer</text>
<path d="M160 224V238H100V264" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M160 238H264V264" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M91 251H109" fill="none" stroke="#0f172a" stroke-width="3"/><text x="114" y="255" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">c·/d</text>
<path d="M255 251H273" fill="none" stroke="#0f172a" stroke-width="3"/><text x="278" y="255" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">c·d</text>
<path d="M100 264V276H52V68H160" fill="none" stroke="#0f172a" stroke-width="1.6"/>
<path d="M264 264V290H22V8H160" fill="none" stroke="#0f172a" stroke-width="1.6"/>
</svg>
:::

Ici c signifie « pièce desserrée » et d « dernière pièce » : les deux réceptivités c·/d et c·d s'excluent.

::: exemple Étapes 1 et 3 du poste de marquage

1. Deux transitions arrivent à 1 : depuis 0 (m) et depuis 3 (c·/d). D'où **A(X1) = X0 · m + X3 · c · /d**.
2. Après 1, on ne va que vers 2 : **D(X1) = X2**.
3. Une transition arrive à 3 : **A(X3) = X2 · b**.
4. Après 3, deux suites possibles : **D(X3) = X1 + X0**, car l'une ou l'autre désactive 3.

:::

::: piege Oublier une arrivée
On lit seulement la transition dessinée juste au-dessus de l'étape, ici m pour l'étape 1. La **reprise de séquence** arrive aussi à l'étape 1 : son terme manque, et la machine ne traite qu'une seule pièce.
:::

::: methode Écrire les équations

1. Repérer **toutes** les arrivées sur l'étape : un terme « étape · réceptivité » par arrivée, reliés par « + ».
2. Pour une convergence en ET, le terme est le **produit** de toutes les étapes amont.
3. La désactivation est la ou les étapes aval ; après une divergence en ET, le produit de ces étapes.

Cas limite : l'étape initiale reçoit aussi la condition d'initialisation au démarrage.

:::

::: verifie
Écris A(X2) et D(X2) pour le poste de marquage.
---

Une seule arrivée sur 2 : depuis 1 avec a, donc **A(X2) = X1 · a**. Après 2, on va vers 3 : **D(X2) = X3**.
:::

::: retenir
A(Xn) = somme des « amont · réceptivité » ; D(Xn) = étape(s) aval.
:::

## 💻 Traduire le GRAFCET synchronisé en programme

Le PIC ne sait pas ce qu'est un GT, et notre tri en compte plusieurs.
Comment lui faire exécuter le GCT et la tâche « positionner » ensemble ?

::: definition Le programme d'un GRAFCET synchronisé
On déclare **une variable par étape**, on écrit **une condition par transition** (elle met l'étape amont à 0 et l'étape aval à 1), on affecte les **actions** d'après les étapes actives, et l'on met **une fonction par tâche**. La boucle infinie évalue le GCT puis appelle les tâches.
:::

::: figure La table d'affectation donne les TRIS : un capteur est une entrée (bit à 1), un préactionneur une sortie (bit à 0)
<svg viewBox="0 0 340 186">
<rect x="118" y="24" width="104" height="132" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>
<text x="170" y="18" text-anchor="middle" fill="#0f172a" font-size="12" font-weight="700">PIC16F876A</text>
<text x="62" y="18" text-anchor="middle" fill="#0f172a" font-size="11">entrées</text>
<text x="278" y="18" text-anchor="middle" fill="#0f172a" font-size="11">sorties</text>
<path d="M66 46H118" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="60" y="50" text-anchor="end" fill="#0f172a" font-size="11" font-weight="700">SB1</text><text x="124" y="50" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">RC0</text>
<path d="M66 76H118" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="60" y="80" text-anchor="end" fill="#0f172a" font-size="11" font-weight="700">SQ1</text><text x="124" y="80" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">RC1</text>
<path d="M66 106H118" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="60" y="110" text-anchor="end" fill="#0f172a" font-size="11" font-weight="700">SQ6</text><text x="124" y="110" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">RC2</text>
<path d="M66 136H118" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="60" y="140" text-anchor="end" fill="#0f172a" font-size="11" font-weight="700">SQ5</text><text x="124" y="140" text-anchor="start" fill="#0f6e56" font-size="11" font-weight="700">RC3</text>
<path d="M222 46H274" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="280" y="50" text-anchor="start" fill="#0f172a" font-size="11" font-weight="700">YV1</text><text x="216" y="50" text-anchor="end" fill="#0f6e56" font-size="11" font-weight="700">RB0</text>
<path d="M222 76H274" fill="none" stroke="#0f172a" stroke-width="1.6"/><text x="280" y="80" text-anchor="start" fill="#0f172a" font-size="11" font-weight="700">KA1</text><text x="216" y="80" text-anchor="end" fill="#0f6e56" font-size="11" font-weight="700">RB1</text>
<text x="170" y="176" text-anchor="middle" fill="#0f172a" font-size="10">RC4–RC7, RB2–RB7 : libres</text>
</svg>
:::

Sur cet exemple, TRISC = 0xFF (toutes les broches de PORTC en entrée) et TRISB = 0x00 (toutes en sortie). Si l'énoncé demande de mettre en entrée les broches **non utilisées**, TRISB devient 0xFC : RB7 à RB2 à 1, RB1 et RB0 à 0.

::: exemple Extrait en MikroC : GCT, début, et tâche « positionner »

```
sbit SB1 at RC0_bit; sbit SQ1 at RC1_bit;
sbit SQ6 at RC2_bit; sbit SQ5 at RC3_bit;
sbit YV1 at RB0_bit;
bit x1,x2,x3,x5,x6,x7,x8;
void tache1(){
  if (x5 && x2)  { x5=0; x6=1; }
  if (x6 && SQ6) { x6=0; x7=1; }
  if (x7 && SQ5) { x7=0; x8=1; }
  if (x8 && x3)  { x8=0; x5=1; }
  YV1 = x6;
}
void main(){
  TRISB = 0x00; TRISC = 0xFF; PORTB = 0;
  x1=1; x2=0; x3=0; x5=1; x6=0; x7=0; x8=0;
  while (1) {
    if (x1 && SB1 && SQ1) { x1=0; x2=1; }
    if (x2 && x8)         { x2=0; x3=1; }
    tache1();
  }
}
```

1. Au départ, seules les étapes **initiales** x1 et x5 valent 1.
2. Chaque `if` teste l'étape amont **et** la réceptivité, puis bascule les deux variables.
3. `YV1 = x6;` suit l'étape qui porte l'action, et `tache1();` est rappelée à chaque tour.

:::

Les sujets d'examen écrivent souvent ces programmes en **MikroPascal** (table d'équivalence au chapitre des interruptions) ; la tâche devient :

```
procedure tache1;  begin
  if (x5 = 1) and (x2 = 1)  then begin x5 := 0; x6 := 1; end;
  if (x6 = 1) and (SQ6 = 1) then begin x6 := 0; x7 := 1; end;
  if (x7 = 1) and (SQ5 = 1) then begin x7 := 0; x8 := 1; end;
  if (x8 = 1) and (x3 = 1)  then begin x8 := 0; x5 := 1; end;
  if x6 = 1 then YV1 := 1 else YV1 := 0;
end;
```

Les étapes y sont des `byte`, les broches sont déclarées par `var YV1 : sbit at RB0_bit;`.

::: piege Écrire deux fois la même sortie
Si deux étapes commandent la même sortie, deux lignes « si X2 alors 1 sinon 0 » puis « si X3 alors 1 sinon 0 » se contredisent : la dernière l'emporte. On écrit **une seule** affectation avec un OU : `KA1 = x2 || x3;`.
:::

::: verifie
Dans `tache1`, que manquerait-il si l'on supprimait la quatrième condition ?
---

GT1 resterait bloqué à l'étape 8 : x5 ne repasserait jamais à 1. Au cycle suivant, l'appel X2 ne trouverait plus l'étape initiale active.
:::

::: retenir
Une variable par étape, une condition par transition, une affectation par sortie, une fonction par tâche.
:::

> 🏆 Tu sais découper un système en tâches, le protéger et le programmer. Le quiz attend !
