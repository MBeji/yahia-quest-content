# Audit — `physique-bac-techniques/08-exemples-de-filtres-electriques` (campagne, étape 5)

Auditeur opus en contexte vierge (il n'a pas écrit le chapitre). Méthode : `content-audit/SKILL.md`, brief
`BRIEF-AUDITEUR.md`, « Leçons des audits » (tranches 1 et 2) de `BRIEF-AUTEUR.md`. Fiche :
`content/programmes-officiels/programme/bac-techniques/physique.md` § 2.8 (l. 3511–4102). Le chapitre n'a pas
été modifié.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (8) + 4 exercices (24) + cours (8 notions, 12 exemples, 8 vérifie, 13 figures) + résumé | 32 / 32 | 0 | 4 | 10 |

- **Clés** : les 32 questions ont été résolues à l'aveugle avant lecture de la clé (script jetable
  `scratchpad/audit-08/solve.py`). **Les 32 clés concordent.** La valeur attribuée à chaque distracteur a aussi
  été recalculée (0,063 V, 26 mA, 67/83/167 µs, 0,15 V, 5,4 V, 0,95 H, 1205 Hz, 0,48 / 0,57, 352 / 163 nF /
  1,26 µF, 95 / 239 Hz, 127°…). Toutes sont justes.
- **Recalculs des erreurs du manuel : confirmés.**
  - **Ex. 7 → défi #2** : R = 5,0/0,020 = 250 Ω ; ΔN = 1600 Hz ; L = R/(2πΔN) = **24,87 mH** ;
    N₀ = √(900 × 2500) = **1500 Hz** ; C = 1/(4π²N₀²L) = **452,7 nF**, donc la clé 453 nF est juste. La fiche
    note 455 nF parce qu'elle arrondit L à 24,8 mH. Le distracteur 352 nF correspond à N₀ = 1700 Hz. Il
    représente la méthode du manuel, qui imprime 346 nF. Ce piège est voulu et le cours l'enseigne (« Piège
    classique : prendre N₀ = (N_b + N_h)/2 »).
  - **Ex. 4 → pratique #4** : N_b = 1/(2π · 10³ · 10⁻⁸) = **15,9 kHz**, et la clé est juste. La coquille
    « 15,9 Hz » du manuel sert de distracteur et l'explication l'attribue à une erreur de puissance de dix.
    C'est correct.
- **Sélectivité** : la notion est **dans la fiche § 2.8** (§ 4.4 du manuel, p.214–216, définition encadrée
  ΔN ≪ N₀, ΔN = N₀/Q, Q = 2πN₀L/R_t ; bornes ✅ « sélectivité ΔN << N₀ ⇔ Q >> 1 »). Le ch.07 a raison de
  l'exclure, et le ch.08 a raison de l'enseigner. Le quiz #7 et le défi #5 E sont donc conformes.
- **Formules de N_b et N_h du passe-bande** : elles sont **admises** dans le cours (« Les formules suivantes sont
  admises », l. 311), comme le veut le ⛔ « démonstration des formules de N_b, N_h ». Le cours dit « En retranchant
  les deux formules des coupures, on obtient ΔN = N₀/Q » (l. 340). C'est une soustraction des formules admises
  et non leur démonstration : c'est conforme.
- **⛔ ordre d'un filtre, fréquence réduite, dB/octave, déphasage du passe-bande, complexes** : aucune
  occurrence dans le cours, le résumé, le quiz ou les exercices. Ces termes n'apparaissent que dans le chapitre
  frère `physique-bac-info/07` (quiz #1, révision #5 B), et aucune question de ce chapitre n'en est issue.
  L'asymptote « −20 dB par décade » est permise, car c'est la remarque du manuel p.202.
- **« opaque » / « transparent » (p.208)** : le cours n'emploie aucun des deux mots. Il dit « laisse passer les
  hautes fréquences » / « laisse mal passer les signaux lents ». La coquille du manuel n'est donc pas reprise.
- **Valeurs « lues » contre valeurs calculées** : la figure du passe-bas RC (C = 0,90 µF) est tracée avec la
  formule exacte. Elle coupe −3 dB vers 551–555 Hz et elle est légendée « ≈ 552 Hz », la valeur lue du manuel.
  La théorie donne 556 Hz. Le cours ne présente jamais 552 Hz comme un calcul. Le produit N_h × C
  (4,97·10⁻⁴) est explicitement une exploitation de mesures. L'écart reste sous la précision de lecture et il
  n'y a pas de contradiction. Il en va de même pour 1060 Hz, contre 1065 Hz calculé, et pour 532 Hz.
- **Filtre actif R₂ en entrée / R₁ en rétroaction** : la notation du manuel est respectée **partout** (cours,
  résumé, 7 questions, 3 schémas SVG vérifiés : R₂ côté E, R₁ ∥ C entre (−) et S, (+) à la masse). T₀ = R₁/R₂,
  N_h = 1/(2πR₁C) et l'équation (R₂/R₁)u_S + R₂C du_S/dt = −u_E sont justes. Le cours note C au lieu de C₁ :
  cette simplification est acceptable.
- **Figures** : les 13 SVG du cours et les 7 SVG des questions ont été recalculés. Aucun écart :
  - oscillogramme à 5 kHz : 2,5 div, 0,52 div, retard de 0,85 div sur 4 div, soit 76° ;
  - courbes de gain : plateaux de 4,92 et 10,93 dB, coupures à 1061 et 529 Hz ;
  - passe-bande : maximum de 0,806 à 519 Hz, coupures à 495 et 544 Hz ;
  - sélectivité : T₀ = 0,806, 0,944 et 0,985 ;
  - écran 7 → 5 carreaux ;
  - constructions de Fresnel : longueurs et sens de rotation justes, y compris le passe-bas actif
    (OA₁ en retard de θ sur OA).
- **Rendu** : aucun `> - …`, aucun `>` seul, aucun gras sur deux lignes, aucun tableau collé à `:::`. Il y a
  8 notions.

## MAJOR

**M1 — `exercices/02-boss.json` #1 rejoue le `::: verifie` « À toi : un autre passe-bande » avec d'autres
nombres.** La tâche est identique : calculer T₀ = R/(R + r), puis U_Smo = T₀·U_Em, puis U_Sm = U_Smo/√2. Le
distracteur U_Em/√2 est le même. Le vérifie (cours l. 322–327 : R = 75, r = 25, U_Em = 4,0 → 2,1 V) donne même la
même réponse finale, 2,1 V. Le boss (R = 60, r = 40, U_Em = 5,0) donne **2,1 V**. La clé de la boss est donc
écrite dans le cours. **Correction** (autre tâche, autre grandeur demandée) : remplacer la question par la
suivante.
> « Un passe-bande RLC série (bobine de résistance r = 40 Ω, sortie aux bornes de R) est alimenté sous
> U_Em = 5,0 V constante. À la résonance, on lit U_Smo = 3,0 V. Quelle est la résistance R ? » — options
> `40 Ω` / `60 Ω` ✓ / `100 Ω` / `27 Ω`.

Explication : T₀ = 3,0/5,0 = 0,60 = R/(R + 40), donc R = 60 Ω. La valeur 100 Ω est R_t. La valeur 27 Ω
vient de R/(R + r) = 0,40 avec T₀ inversé, puis R = 0,4·40/0,6 = 26,7 Ω. La valeur 40 Ω confond R avec r.

**M2 — `exercices/03-revision.json` #3 refait le `::: verifie` « À toi : un filtre actif qui atténue ».** Les deux
prennent un passe-bas actif où R₁ = R₂/2 et demandent N_h = 1/(2πR₁C), avec le même piège « utiliser R₂ ».
Le vérifie prend 1,2 kΩ / 2,4 kΩ / 68 nF et donne 1950 Hz. La révision prend 300 Ω / 600 Ω / 0,22 µF et donne
2410 Hz. **Correction** : faire chercher un composant à partir de N_h et G₀.
> « On veut un passe-bas actif inverseur de résistance d'entrée R₂ = 600 Ω, de gain maximal G₀ = −6 dB et de
> fréquence de coupure N_h = 2,4 kHz. Calculer la capacité C, en nF. »

Réponse : R₁ = R₂·10^(−6/20) = 300 Ω, donc C = 1/(2π·300·2400) = **221 nF**, tolérance 5. Cette tâche
diffère aussi de `physique-bac-info/07` révision #4, qui fixe R₀ et G₀ = +20 dB et dont les options sont des
couples (R₁ ; C).

**M3 — `exercices/02-boss.json` #6 (difficulté 3) se résout par simple lecture du graphe, et sa tâche re-chiffre
`physique-bac-info/07` boss #2.**
- La courbe tracée va jusqu'à 10⁵ Hz. À 3,0 kHz (x = 221,9), elle passe à y = 87,5, soit **G = 3,8 dB**, lisible
  directement entre les graduations 0 et 5 dB. La relation G = G₀ − 10 log(1 + (N/N_h)²) annoncée par
  l'explication n'est donc pas nécessaire.
- La tâche « gain à N = k·N_h » est celle de bac-info boss #2 (−8,6 dB à 2,5 N_h), à laquelle on ajoute
  seulement G₀.
- La figure est celle de bac-info boss #6 : passe-bas actif, palier à 14 dB.

**Correction** : garder la figure, changer la tâche.
> « La courbe est celle d'un passe-bas actif inverseur de capacité C = 47 nF. Quelle est sa résistance
> d'entrée R₂ ? » — options `680 Ω` ✓ / `3,4 kΩ` / `17 kΩ` / `240 Ω`.

Lecture : G₀ ≈ 14 dB, donc T₀ = 10^0,7 = 5,0, et N_h ≈ 1 kHz (point à 11 dB). D'où R₁ = 1/(2πN_hC) = 3,39 kΩ et
R₂ = R₁/T₀ ≈ 680 Ω. Les distracteurs sont R₁ lui-même, R₁·T₀ et R₁/14 (G₀ pris pour T₀).

**M4 — `exercices/04-defi.json` #1 demande un résultat écrit tel quel dans une propriété du cours.** Le cas
limite de la propriété « Sélectivité » (cours l. 368) dit : « si R_t double, ΔN double et N₀ ne change pas ».
Le résumé et le `retenir` le redisent. La question (« doubler ΔN sans modifier N₀ en changeant un seul
composant ») a donc sa clé dans le cours. Elle reprend en outre les données exactes du manuel ex. 10 6°)
(L = 0,5 H, C = 10 µF, R = 50 Ω → R = 100 Ω). Elle est cotée 2 dans un défi. L'option D du défi #5 (« Si l'on
double R_t, ΔN est doublée et N₀ ne change pas ») recopie la même phrase, mot pour mot.

**Correction** :
1. Remplacer le cas limite du cours (l. 368) par : « Cas limite : si l'on double L en divisant C par 2, N₀ ne
   change pas mais ΔN = R_t/(2πL) est divisée par 2 : le filtre devient plus sélectif. »
2. Réécrire le défi #1 pour qu'il demande l'opération inverse avec deux composants, avec la difficulté 3 :
   > « On veut diviser par 2 la largeur ΔN de sa bande passante sans modifier N₀ ni R_t. Que faut-il faire ? » —
   > options `Remplacer L par 1,0 H et C par 5,0 µF` ✓ / `Remplacer L par 1,0 H seulement` /
   > `Remplacer C par 20 µF seulement` / `Remplacer L par 0,25 H et C par 20 µF`.

   Les données restent L = 0,50 H, C = 10 µF, R_t = 50 Ω.
3. Reformuler le défi #5 D : « Si l'on double R_t, Q est divisé par 2 et N₀ ne change pas » (vrai). La clé
   reste a, b, d.

## MINOR

**m1 — `exercices/04-defi.json` #3 : la courbe permet de lire ΔN directement.** Le tracé (1400–1800 Hz)
franchit 0,57 à **1532 Hz et 1652 Hz**, avec un quadrillage tous les 50 Hz. On lit ΔN ≈ 120 Hz, ce qui
départage 119 Hz de 95 Hz sans utiliser L, r ni T₀. **Correction** : restreindre la fenêtre à 1560–1620 Hz
(les coupures sortent du cadre) et ajouter au titre : « seule la partie proche du maximum est tracée ».
La lecture de T₀ = 0,80 reste possible.

**m2 — `exercices/04-defi.json` #2 et `physique-bac-techniques/04` défi #2 se ressemblent.** Les deux
calculent C à partir de deux fréquences de même intensité, avec N₀ = √(N₁N₂). Le ch.08 ajoute l'étape
L = R/(2πΔN), puisque L n'est pas donnée, et c'est la mission tirée du manuel ex. 7. Le cumul reste acceptable.
Si le ch.04 garde sa question, ajouter au ch.08 une phrase d'explication qui signale la différence : « ici L
n'est pas donnée : on la tire de ΔN = R/(2πL) ».

**m3 — `exercices/04-defi.json` #6 et `physique-bac-info/07` révision #6 ont la même forme** : « quelle est sa
bande passante ? », avec quatre intervalles. Le choix Q = 1, où l'approximation N₀ ± ΔN/2 échoue, change le
raisonnement, et le doublon n'est donc pas bloquant. Pour l'éloigner davantage, demander seulement N_b en
réponse numérique (`answerKey` 618 Hz, tolérance 5).

**m4 — `quiz.json` #1 révèle la moitié de `quiz.json` #8.** Le #1 a pour clé « N_h dépend de R₁ et C ». Le #8
demande l'effet d'une hausse de R₂ sur G₀ et N_h. Le #8 est aussi le rappel direct de la ligne « R₂ augmentée »
du tableau du cours, et son explication le dit. **Correction** : au #8, demander l'effet d'une hausse de R₁ à
R₂ fixé (« G₀ augmente et N_h diminue »), avec les mêmes options, la clé devenant c. L'explication devient :
« R₁ figure dans G₀ = 20 log(R₁/R₂) et dans N_h = 1/(2πR₁C) ».

**m5 — `exercices/02-boss.json` #3 donne comme donnée ce que `exercices/03-revision.json` #4 C fait juger.**
Le boss #3 dit : « alimenté sous ± 15 V, ce qui limite l'amplitude de la tension de sortie à environ 15 V ». La
révision #4 C fait juger vraie la même affirmation. **Correction** : à la révision #4 C, remplacer par « Un
passe-bas actif de T₀ = 10 alimenté sous ± 15 V transmet sans écrêtage un signal d'amplitude 2,0 V aux très
basses fréquences » (faux, 20 V > 15 V). La clé devient a, d.

**m6 — `quiz.json` #6 : le distracteur D est contredit par l'énoncé.** L'équation (R₂/R₁)·u_S + R₂C·du_S/dt =
−u_E contient R₁ et R₂, que le CR ne comporte pas. **Correction** : remplacer par « u_S + RC·∫u_S dt = u_E »,
qui confond 1/RC et RC.

**m7 — cours l. 269 : l'identité T_RC² + T_CR² = 1 est classée « Cas limite ».** C'est une relation valable à
toute fréquence. Elle ne figure pas dans la fiche (ajout dérivé, juste, testé au boss #4). **Correction** : la
sortir du cas limite et en faire une phrase de la propriété : « Avec les mêmes R et C et la même entrée, T_RC² +
T_CR² = 1 à toute fréquence (vecteurs de Fresnel de u_C et u_R en quadrature, de somme u_E). » Remplacer alors le
cas limite par : « à N = N_b, T = 1/√2 et Δφ = +45° ».

**m8 — cours l. 34 : la phrase « À 50 Hz les deux courbes sont confondues » renvoie à un oscillogramme que le
cours ne montre pas.** Seul l'oscillogramme à 5 kHz est dessiné. **Correction** : « À 50 Hz (mesure non
représentée), on relève U_Sm ≈ U_Em : T ≈ 1 et G₀ = 0 dB. »

**m9 — cours l. 165 : erreur d'accord dans le vérifie « deux composants à la fois ».** Le texte dit « G₀ ne
dépend pas de C : elle reste celle de R₁ = 636 Ω ». **Correction** : « il reste celui obtenu avec
R₁ = 636 Ω, soit 11 dB ».

**m10 — cours l. 360–364 et résumé : N₀ = √(N_b N_h) est un ajout qui n'est pas dans le manuel.** La fiche
signale que le cours p.214 ne la donne pas. La relation est juste et le cours la présente honnêtement comme
« conséquence des deux formules admises », avec vérification numérique. Elle porte la clé du défi #2 contre la
réponse imprimée du manuel (346 nF). Rien à corriger sur le fond. Pour la traçabilité, ajouter dans
`chapter.json` `sources[]` la mention « relation N₀ = √(N_bN_h) déduite des formules du manuel (p.214) ; réponse
imprimée de l'ex. 7 (N₀ ≈ 1,7 kHz, C = 346 nF) corrigée, fiche § 2.8 [?] C4 ».

## Points vérifiés sans constat

- **Doublons** : le quiz, les 4 exercices et les questions des chapitres frères ont été comparés un à un
  (`physique-bac-info/07` et `/06`, `physique-bac-techniques/04` et `/07`). Hors M3, m2 et m3, aucune question
  n'est identique ni simplement re-chiffrée.
  - Le boss #2 (retard temporel à partir de R, C, N) est l'inverse de bac-info boss #1 (N/N_h à partir du
    retard).
  - La pratique #1 (critère 1/√2 sur un oscillogramme) et le quiz #5 (8 carreaux → 5,7) sont propres à ce
    chapitre.
  - Le défi #4 (Δφ du passe-bas actif par Fresnel, 143°) aussi.
  - Le boss #4 (T_RC² + T_CR² = 1) aussi.
- **Exercices du manuel repris** : ex. 4 (pratique #4), ex. 7 (défi #2), ex. 8 (boss #5 : L = 65,5/(2π·10) =
  1,04 H), ex. 9 (révision #6 : C ≥ 15,9 nF) et ex. 10 (défi #1, voir M4). Ce sont des matières premières
  légitimes, et leurs réponses ont été recalculées.
- **Équilibre des clés** : a × 6, b × 6, c × 9, d × 6, plus 2 multi et 3 numeric. Aucune clé n'est
  systématiquement la plus longue, et aucune explication ne cite une option par sa lettre.
- **Tableaux du cours** : expériences du filtre actif (T₀ = 1,78 / 1,00 / 3,55 ; N_h·R₁·C = 0,158 / 0,158 /
  0,159) et sélectivité (Q = 10,5 / 3,08 / 0,80 ; ΔN = 49 / 169 / 646 Hz ; coupures 495–544, 442–610,
  288–935 Hz). Tous ont été recalculés et sont justes.

## Verdict

Les clés sont justes. Les recalculs du manuel (ex. 7 : N₀ = 1500 Hz, L = 24,9 mH, C = 453 nF ; ex. 4 :
15,9 kHz) sont confirmés. Le chapitre respecte les bornes de la fiche (sélectivité ✅, N_b/N_h admises, rien
de ⛔) et la notation R₂/R₁. **Le chapitre peut partir après correction des 4 MAJOR** (M1 et M2 : questions
qui rejouent un vérifie ; M3 : boss lisible sur la courbe et proche de bac-info ; M4 : clé écrite dans une
propriété). Les MINOR sont recommandés mais non bloquants.

## Revérification (après corrections de l'auteur)

J'ai re-résolu à l'aveugle les 12 questions modifiées, avant de lire les clés.

**Clés concordantes (12 / 12)**

| Question | Résolution | Valeurs des distracteurs |
|---|---|---|
| quiz #6 | c | — |
| quiz #8 | c | — |
| boss #1 | c (60 Ω) | 27, 40 et 100 Ω justes |
| boss #6 | b (680 Ω) | — |
| révision #3 | 221 nF | 110 nF juste |
| révision #4 | a, d | — |
| révision #5 | 0,281 → 0,28 | 0,47 et 0,42 justes |
| défi #1 | b | — |
| défi #2 | c | — |
| défi #3 | c | — |
| défi #5 | a, b, d | — |
| défi #6 | 618 Hz | — |

**Figure du défi #3** : la fenêtre va de 1560 à 1620 Hz. Le maximum T₀ = 0,80 est à 1590 Hz. Aux bords, T ≈ 0,70, ce qui reste au-dessus de 0,57 : les coupures sont bien hors cadre, et m1 est résolu.

**Cours** : les corrections m7, m8 et m9 sont faites, et m10 l'est dans `sources[]`.
- m7 : l'identité T_RC² + T_CR² = 1 est maintenant dans la propriété, et le cas limite devient « à N_b ».
- m8 : la mention « 50 Hz (mesure non représentée) » est ajoutée.
- m9 : l'accord « il reste celui » est corrigé.

**R1 — MAJOR, régression causée par ma propre correction M4.** Le nouveau cas limite de la propriété « Sélectivité » (cours l. 368) dit : « si l'on double L en divisant C par 2, N₀ ne change pas mais ΔN est divisée par 2 ». C'est exactement la clé du nouveau défi #1, donc le défaut M4 est simplement déplacé.

Correction : remplacer la l. 368 par
> « Cas limite : pour Q ≲ 1, la largeur ΔN est du même ordre que N₀ ou plus grande : le filtre ne privilégie aucune fréquence. »

Le défi #1 reste inchangé.

**R2 — MAJOR, ma correction M2 était mal choisie.** La nouvelle révision #3 (R₂ et G₀ imposés, N_h donnée, on calcule C) re-chiffre `physique-bac-info/07` révision #4. Cette question impose elle aussi R₀ et G₀, donne N_h et demande R₁ et C. Mon rapport affirmait à tort que les deux tâches différaient.

Correction : remplacer la révision #3 par la question suivante, en réponse numérique.
> « Un passe-bas actif inverseur a R₂ = 600 Ω, R₁ = 300 Ω et C = 0,22 µF. Calculer le déphasage Δφ = φ_S − φ_E, en degrés, pour N = 4,8 kHz. »

- `answerKey` : 117, tolérance 1.
- Calcul : N_h = 2411 Hz, donc N/N_h = 1,99 et Δφ = 180° − arctan 1,99 = 116,7°.
- Explication : 63° correspond à θ seul ; 153° vient de 180° − arctan(N_h/N).

**Autres questions revues** : sans constat, et sans doublon nouveau avec les chapitres frères. Le boss #6 (calculer R₂ à partir de la courbe et de C) diffère de bac-info révision #4, puisqu'il demande de lire le graphe et de trouver une autre inconnue.

**Verdict** : 2 MAJOR restent, R1 et R2, tous deux issus de mes corrections proposées. Une fois ces deux remplacements faits, le chapitre peut partir.
