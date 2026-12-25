# Audit à l'aveugle : 09-repartition-vegetaux-tunisie (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 2 MAJOR, 13 MINOR). Les deux MAJOR se corrigent en quelques lignes. 29 questions re-résolues avant lecture des clés, calculs refaits : 0 clé fausse, 0 question à deux réponses défendables. 7 figures rendues et regardées (4 du cours, 3 des questions).

Contrôle automatique : check, qa, figures, patron à 0 ; clé strictement la plus longue 0/21 ; strictement la plus courte 6/21 (29 %, proche du hasard) ; positions a 4, b 7, c 6, d 4 ; aucune paire proche.

## Contrôles demandés
- **Formule d'Emberger** : conforme au manuel (forme longue et 2000 P / (M² − m²)), K = °C + 273, P, M et m bien définis.
- **Q recalculés** : Bizerte 96,3 ; Kairouan 30,7 ; Rémada 7,4 ; Sousse 46,6 ; Gabès 23,2 ; Kébili 7,7 ; Béja 74,3 ; Gafsa 15,6 ; Médenine 16,0 ; Grombalia 61,2 ; U 30,0 ; V 46,5 ; défi q6 41,3. Tous justes. Erreurs simulées : 428 (Kairouan en °C) et 509 (Gabès, écart au carré), justes.
- **Étages** : les 8 bornes sont celles du manuel et chaque classement est juste. Aucun classement demandé ne dépend de l'arrondi : le plus proche d'une borne parmi les étages cités est Gabès (23,2 pour 25), et son étage est donné dans l'énoncé. Matmata (25,4) ne sert qu'au choix de M et m, jamais au classement. Rôle de l'hiver : présent par m seulement ; les variantes d'hiver, exclues par la fiche, sont absentes.
- **Carte** : Tunisie reconnaissable (cap Bon, golfes de Tunis, Hammamet et Gabès, Djerba, pointe sud). Les 9 zones sont à la place donnée par la fiche ; « très simplifiée, aux limites schématiques » est annoncé. Les points X, Y, Z, T de révision q1 tombent chacun loin d'une limite.
- **Valeurs lues à l'œil** : dites « environ », aucune n'est une clé.
- **Tabarka, Thala, Djerba** : aucun total utilisé (Tabarka et Djerba ne sont que des lieux). **Diagramme ombrothermique, climagramme** : absents.
- **Figure alfa / chêne liège** : 100–600 et 600–1800 mm, valeurs du BILAN, à l'échelle. Le graphe p.117 n'est pas utilisé.
- **Tableau des séries** : identique au document 8, ligne à ligne.
- **Doublons avec 07 et 08** : aucun. Le 08 traite les mécanismes d'adaptation, le 09 n'y touche pas.

## MAJOR

**M1. `exercices/01-pratique.json` q2 : énoncé faux.** « quatre villes côtières » : Médenine n'est pas sur la côte, elle est à l'intérieur des terres. La clé n'est pas touchée.
Correction : « Ce graphique donne la pluie annuelle de quatre villes de l'Est tunisien, rangées du nord au sud. Que montre-t-il ? » (figure, options et clé inchangées).

**M2. `exercices/03-revision.json` q3 donne la réponse de q4.** Le tableau de q3 range les huit étages de l'humide au saharien ; q4 demande de ranger cinq de ces étages dans ce même ordre. Il suffit de recopier.
Correction, q4 réécrite (type `ordering`, d2) :
- énoncé : « Un indice est connu pour chacun de ces quatre lieux (exemple d'illustration). Range-les du climat le plus humide au climat le plus sec. »
- a « Lieu où domine l'armoise » ; b « Lieu où pousse le chêne zen » ; c « Lieu où pousse le jujubier » ; d « Lieu dont le quotient Q vaut 90 »
- ordre : b, d, a, c
- explication : « Le chêne zen indique un climat humide ; Q = 90 est entre 70 et 110, donc subhumide ; l'armoise indique un climat aride et le jujubier un climat saharien. »
Le tableau de q3 devient alors une aide pour un seul des quatre indices.

## MINOR

**m1. `cours.md`, quotient, phrase après `::: methode` : règle trop absolue.** « à pluie égale, il diminue quand l'écart M − m grandit » n'est vrai que si M + m ne change pas (Q = 2000 P / ((M + m)(M − m))).
→ « À températures égales, Q augmente avec la pluie ; à pluie et à température moyenne égales, il diminue quand l'écart M − m grandit. »

**m2. `cours.md`, séries, `::: piege` : « d'une colonne voisine ».** Dans le tableau du cours, les étages sont en lignes ; il n'y a pas de colonne voisine.
→ « **Erreur : attribuer à un étage les plantes d'une ligne voisine.** » (suite inchangée).

**m3. `cours.md`, classement : le cas Q > 150 manque.** L'élève qui calcule Aïn Draham (1582 mm, 31,0 °C, 3,9 °C) trouve 201, hors du tableau.
→ ajouter après « …ne donne pas de borne pour eux. » : « Il s'arrête aussi à 150 : Aïn Draham, avec Q ≈ 201, le dépasse ; c'est un lieu très humide. »

**m4. `cours.md`, étage, `::: exemple` : étapes mal nommées.** L'étape 2 (« Interpréter ») ne fait que relever d'autres données.
→ « 2. Comparer : au centre-est (armoise), il tombe environ 200 à 350 mm et l'air est plus chaud. »

**m5. `cours.md`, végétation : deux manques.** La garrigue et le maquis, cités par la légende du manuel, sont absents ; le désert (quiz q1) n'est situé que par la carte.
→ après « …au sud du golfe de Tunis » : « et, par petites zones, la **garrigue** et le **maquis** ». Puis, après le paragraphe sur la végétation halophile : « Le désert (8) occupe l'ouest du Sud, au sud des chotts. »

**m6. `cours.md`, carte : Djerba n'est pas nommée**, alors que le `::: verifie` interroge l'île. Ajouter avant `</svg>` (rendu vérifié, ni débordement ni chevauchement ; carte complète : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-09/fix/carte.svg`) :
`<text x="132" y="150" text-anchor="start" font-size="8.5" font-weight="700" fill="#0f172a">Djerba</text>`

**m7. `exercices/02-boss.json` q6 : sites nommés K et M**, comme le kelvin et la température M du chapitre.
→ renommer K, L, M, N en A, B, C, D dans le tableau et les options (clé c = « Le site C »). Explication : « C reçoit 750 mm, dans l'intervalle, et ses −6 °C restent au-dessus de −12 °C. B descend trop bas en température ; A et D sont trop secs. »

**m8. Deux explications approximatives.**
- `02-boss.json` q3 : 360000 ÷ 708 donne 508, pas 509. → « En kelvins, (305,5 − 278,9)² ≈ 707,6 et 360000 ÷ 707,6 ≈ 509. » (suite inchangée).
- `04-defi.json` q3 : « compense largement » est excessif (+12 % contre +8 %). → « À Gafsa, M − m vaut 34,1 contre 30,5 à Médenine : le dénominateur M² − m² y est plus grand d'environ 12 %, la pluie de 8 % seulement. Q est donc un peu plus faible. »

**m9. `01-pratique.json` q5 donne une étape du boss q2** : 31,2 °C → 304,2 K est le M de Sousse.
→ énoncé avec « M = 28,4 °C », `value` 301.4, explication « 28,4 + 273 = 301,4 K ».

**m10. `01-pratique.json` q3 et q6 se recoupent** : q3 établit que le jujubier est saharien, ce qui élimine l'option d de q6.
→ q6, option d : « Le pin maritime ». Explication : « Alfa, romarin et armoise indiquent un climat aride. Les chênes zen et liège indiquent un climat humide ; le pin maritime est cité dans l'étage humide inférieur. »

**m11. `quiz.json` q5, option c « Nul »** : absurde, il pleut dans les deux stations.
→ « Impossible à prévoir » (pas de fuite de longueur : la clé fait 10 caractères).

**m12. Rampe et calibration.** Le compilateur trie par difficulté, donc l'ordre écrit n'est pas l'ordre affiché.
- `02-boss.json` : q3 mérite d3 (il faut tester plusieurs erreurs par le calcul), q6 mérite d2 (deux conditions à lire). Ordre à écrire : q1, q4, q6, q2, q3, q5.
- `03-revision.json` : placer q3 (d1) en tête.
- `04-defi.json` q5 : valeurs sur les barres et bornes dans l'énoncé, donc d2 ; la placer après q1.

**m13. Formulations et étiquettes.**
- « zone / station / lieu / région / sites d'illustration » se lit mal. → « (exemple d'illustration) » après le nom, comme dans les chapitres 07 et 08 (boss q4, q5, q6 ; révision q5 ; défi q5, q6 ; cours). Boss q4 : « Dans une zone (exemple d'illustration), le chêne zen pousse naturellement. »
- `04-defi.json` q4 : l'étiquette `quotient-donnees-mal-choisies` ne décrit aucune des trois erreurs. → a et c : `bio.eco.quotient-mal-calcule` ; b (cause et effet inversés) : `bio.eco.espece-indicatrice-confondue`.

## À savoir, sans correction exigée
Boss q5 et défi q3 reposent sur la même idée (rôle de l'écart M − m). La seconde y ajoute une pluie qui joue en sens contraire : progression acceptable.

## Axes du cours
- **Clarté** : bonne ; 7 notions, une par section.
- **Compréhension** : patron complet et dans l'ordre dans les 7 sections ; exemples, pièges et vérifications recalculés, justes (réserves m1, m2, m4).
- **Exhaustivité** : tous les énoncés du BILAN sont enseignés ; rien hors programme (m3, m5).
- **Expérience** : résumé en 7 puces, une par section.
- **Illustration** : 4 figures vraies et lisibles (m6).
