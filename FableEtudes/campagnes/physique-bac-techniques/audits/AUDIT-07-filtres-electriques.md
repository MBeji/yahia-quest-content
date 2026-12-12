# Audit — `physique-bac-techniques/07-filtres-electriques` (campagne, étape 5)

Auditeur opus en contexte vierge : il n'a pas écrit ce chapitre. Méthode : `content-audit/SKILL.md`, brief
`BRIEF-AUDITEUR.md`, avec en plus les « Leçons des audits » (tranches 1 et 2) de `BRIEF-AUTEUR.md`. Fiche :
`content/programmes-officiels/programme/bac-techniques/physique.md` § 2.7 (l. 3131–3510). Le chapitre n'a pas
été modifié.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (10) + 4 exercices (24) + cours (8 exemples, 8 vérifie, 8 figures) + résumé | 34 / 34 | 0 | 7 | 10 |

- **Clés** : les 34 clés sont celles de la résolution à l'aveugle, faite avant de lire les clés. Les
  tolérances numériques sont correctes, sauf celle de défi n°1 (voir M7). Calculs refaits hors dépôt
  (`scratchpad/audit-07/`). Le modèle RC donne N_h = 1/(2π·620·10⁻⁶) = 256,7 Hz. Avec ce modèle, j'ai
  recalculé le tableau du cours (5,00 / 4,91 / 4,66 / 3,53 / 2,28 / 1,24 / 0,13 V), les U_Sm et les retards
  des oscillogrammes (4,9 / 3,5 / 1,2 / 0,4 V ; 48° à 257 Hz, 75° à 1 kHz), puis −0,6 / −32 / −12 / −6,7 dB,
  x = 5,6 et 10,4 cm, 316 Hz, −24 dB, 60 kHz, 1,41 V, 20 mV, 1,5 V et 1 000 Hz. Tous sont justes.
- **Figures** : les 8 SVG du cours et les 8 SVG des questions ont été rendus en image et lus point par point.
  Pour lire les courbes, j'ai converti les polylignes en (N, G) à l'aide des graduations. Toutes les coupures
  tombent où l'énoncé ou l'explication les place : quiz n°7 à 2 989 Hz ; boss n°1 à 809 et 1 206 Hz (palier
  −3,55 dB) ; révision n°4 à 517 Hz, avec −20,0 dB à 5 kHz ; défi n°3 à 520 et 4 991 Hz, avec −32,0 et
  −12,3 dB à 20 kHz ; défi n°5 à 2 001 Hz (palier −5,05 dB, −6,0 dB à 1 kHz, −19,2 dB à 10 kHz). Dans le
  cours : 255 Hz et la courbe chargée à 513 Hz (palier −6,02 dB). L'asymptote de la figure du cours va de
  (257 Hz ; 0) à (2 570 Hz ; −20). Les oscillogrammes donnent 2,5 / 1,5 div. Aucune figure n'est fausse.
- **Gates** : `content:qa` → 0 alerte. `content:tranche --chapters 07` → clé strictement la plus longue 0/18,
  positions 28/28/28/17 %, 0 paire proche, 0 candidat gabarit.
- **Points demandés par l'orchestrateur** :
  - *Modèle RC (N_h = 257 Hz)* : la formule 1/(2πRC) n'est ni enseignée ni testée. Aucune question ne
    contient 257, 620 ou 2πRC. 257 Hz est par ailleurs la valeur N₃ du manuel (Fig.2c), et la fiche lit
    N_h ≈ 250 Hz sur les Fig.5a/5b : l'écart est cohérent. Le tableau et la figure des oscillogrammes sont
    annoncés comme « valeurs d'illustration calculées ». Les courbes de réponse en découlent et leurs
    légendes ne le répètent pas, ce qui est acceptable. Il y a deux exceptions, qui sont des MINOR : la
    valeur T ≈ 0,13 à 2 kHz (m4) et N'_h ≈ 514 Hz (m5).
  - *Tableau du §2.1* : vérifié dans la fiche (l. 72–75). Avec le modèle RC, 1,88 V à 500 Hz est incohérent :
    le modèle donne 2,28 V. Les sept autres points s'accordent à ±0,01 V près, dont 3,25 V à 300 Hz. L'auteur
    a donc eu raison de ne pas reprendre ce tableau tel quel. Il l'a remplacé par des valeurs calculées et l'a
    dit. Seul le mot « on relève » reste à corriger (m6).
  - *Pente −18,7 dB/décade* (défi n°1, données de l'ex. 3 du manuel) : le calcul est juste. En revanche,
    l'énoncé suppose les deux points sur la partie rectiligne, alors que l'explication dit le contraire. De
    plus, la tolérance ±1,5 accepte −20, la pente récitée. Voir M7.
  - *T₀/√2, jamais T₀/2* : conforme partout (cours, résumé, quiz, exercices). Les items V/F 7° et QCM 5° du
    manuel, ambigus (doute C1 de la fiche), ne sont pas repris.
  - *Sélectivité ⛔* : absente. Le facteur de qualité, les filtres actifs, la phase de Bode, l'ordre et les
    dB/octave sont absents aussi. L'octave n'est définie que comme rapport 2, comme dans le manuel (p.181).
  - *Effet d'une charge* : il est **dans la fiche**. L'ex. 5 B du manuel (p.187–188) le traite (K fermé,
    courbe 2, « Préciser l'effet de la charge… »), et les bornes de scope le mettent en ✅ INCLUS (« effet
    d'une charge sur un filtre passif »). La fiche donne la réponse attendue : G₀' ≈ −6 dB, N'_h plus élevée,
    même pente −20 dB/déc. Elle décrit aussi les deux courbes qui se rejoignent sur la même asymptote. Le
    cours (G₀' < 0, T₀' < 1, N'_h > N_h, asymptote inchangée) est donc fidèle. La physique a été vérifiée :
    pour une charge R₁ en parallèle sur C, T₀' = R₁/(R+R₁), N'_h = N_h(R+R₁)/R₁, et l'asymptote est la même.
  - *T₀ = 1 « pour un filtre passif »* (L'essentiel p.183) : le cours restreint l'énoncé au « RC passif à
    vide ». C'est un écart volontaire et juste, puisqu'un filtre passif chargé a T₀ < 1. Ce n'est pas un
    constat.
- **Complétude manuel (R-8)** : les 10 énoncés de « L'essentiel » sont enseignés en bloc typé et repris dans
  le résumé.

## MAJOR

### M1 — `quiz.json` n°1 : doublon re-chiffré de `physique-bac-info/06…/quiz.json` n°1

Les deux questions demandent la même chose : quelle grandeur de u_S reste égale à celle de u_E pour une
entrée sinusoïdale. Les options sont les mêmes (amplitude / phase initiale / fréquence) et la clé aussi
(« même fréquence »). Seule la formulation change (« permet de dire que ce filtre est linéaire »).

**Correction** : remplacer la question par une décision sur des expressions de u_S. La clé reste `c`.
- prompt : « Un quadripôle reçoit u_E(t) = 2,0 sin(2π·200t), en V. Laquelle de ces tensions de sortie prouve
  qu'il n'est PAS un filtre linéaire ? »
- a : « u_S(t) = 1,2 sin(2π·200t − 0,9) » · b : « u_S(t) = 2,0 sin(2π·200t) » · c : « u_S(t) = 1,2 sin(2π·400t
  − 0,9) » · d : « u_S(t) = 3,0 sin(2π·200t + 0,4) »
- explanation : « Un filtre linéaire donne, pour une entrée sinusoïdale de fréquence N, une sortie
  sinusoïdale de même fréquence. Seule la tension 1,2 sin(2π·400t − 0,9) a une autre fréquence, 400 Hz au
  lieu de 200 Hz ✓. Une amplitude plus petite, la même amplitude, une amplitude plus grande ou une phase
  différente ne changent pas la fréquence : elles n'empêchent pas le filtre d'être linéaire. »

### M2 — `exercices/01-pratique.json` n°4 : doublon re-chiffré de `physique-bac-info/06…/03-revision.json` n°3

Les deux questions calculent G à partir des deux amplitudes (ou des deux valeurs efficaces) d'entrée et de
sortie. Ici : 4,00 V et 0,80 V → −14,0 dB. Là : 1,50 V et 0,45 V → −10,5 dB.

**Correction** : faire calculer une variation de gain entre deux points du relevé de l'ex. 3. La propriété
nouvelle est que U_Em se simplifie.
- prompt : « Un filtre est alimenté par une tension sinusoïdale d'amplitude U_Em = 4,00 V. On mesure
  U_Sm = 3,56 V à 200 Hz et U_Sm = 1,80 V à 1 000 Hz. De combien de décibels le gain diminue-t-il entre ces
  deux fréquences ? (arrondi au dixième) »
- answerKey : `{ "value": 5.9, "tolerance": 0.2, "unit": "dB" }`
- explanation : « G₂ − G₁ = 20 log(U_Sm2/U_Em) − 20 log(U_Sm1/U_Em) = 20 log(U_Sm2/U_Sm1), car U_Em se
  simplifie. On obtient 20 log(1,80/3,56) = 20 log 0,506 ≈ −5,9 dB : le gain diminue de 5,9 dB ✓.
  Calculer séparément G₁ ≈ −1,0 dB et G₂ ≈ −6,9 dB donne le même écart. »

### M3 — `exercices/03-revision.json` n°5 : doublon re-chiffré de `physique-bac-info/06…/01-pratique.json` n°5

Les deux questions ont la même tâche : choisir la bande passante qui garde le signal utile et exclut la
perturbation. Dans info, la perturbation est le secteur à 50 Hz ; ici, c'est la composante continue.

**Correction** : poser la question sur le filtre RC du chapitre. La clé est `a`.
- prompt : « Un signal est la somme d'une composante continue et d'une tension sinusoïdale de fréquence 1 kHz.
  Pour supprimer la composante continue, peut-on utiliser un filtre RC dont la sortie est prise aux bornes du
  condensateur ? »
- a : « Non : sa bande passante [0 ; N_h] contient N = 0, il transmet la composante continue » · b : « Oui :
  le condensateur bloque le courant continu, donc la sortie continue est nulle » · c : « Oui, à condition de
  choisir sa fréquence de coupure N_h inférieure à 1 kHz » · d : « Non : un filtre n'agit que sur des
  tensions sinusoïdales, jamais sur une tension continue »
- explanation : « La composante continue a la fréquence N = 0. La bande passante du filtre RC, [0 ; N_h], la
  contient : elle traverse le filtre avec T = 1 ✓. En continu, une fois le condensateur chargé, aucun courant
  ne traverse R, donc u_S = u_E. Le condensateur bloque le courant, pas la tension à ses bornes. Baisser N_h
  affaiblirait la tension de 1 kHz, mais jamais la composante continue. Enfin, la composante continue est
  bien un signal que le filtre trie : c'est le cas N = 0. »

### M4 — `exercices/04-defi.json` n°2 : les options re-chiffrent trois questions de `physique-bac-info/06…`

L'option a (T₀ à partir de G₀) refait révision n°4 d'info. L'option b (niveau G₀ − 3) refait quiz n°6 d'info.
L'option d (T à la coupure = T₀/√2 à partir de G₀) refait boss n°3 d'info. Seul le signe de G₀ change. Ce
défi ⭐⭐⭐⭐ n'apporte donc rien de propre au chapitre.

**Correction** : garder a, b, c et remplacer d et e par des options sur la charge et l'asymptote commune. La
clé reste `a, b, d`.
- d : « Si son asymptote coupe ce palier à 3,2 kHz, le même filtre à vide a sa coupure vers 1 kHz » (vrai)
- e : « Si son asymptote coupe ce palier à 3,2 kHz, le même filtre à vide a sa coupure vers 10 kHz » (faux)
- explanation : « G₀ = −10 dB donne T₀ = 10^(−0,5) ≈ 0,32 ✓. Le niveau de coupure est G₀ − 3 = −13 dB ✓ ;
  −3 dB est au-dessus du palier, et la courbe ne l'atteint jamais. Le filtre chargé garde l'asymptote du
  filtre à vide, qui part de 0 dB en N_h et perd 20 dB par décade. Elle est à −10 dB une demi-décade
  au-dessus de N_h (10^0,5 ≈ 3,2), donc N_h ≈ 3,2 kHz/3,2 = 1 kHz ✓. Remonter d'une décade (10 kHz) inverse
  le sens : à vide, la coupure est plus basse que N'_h. »

### M5 — `exercices/02-boss.json` n°1 : option consensus

La moitié « le palier descend de 3,5 dB environ » figure dans trois options sur quatre (a, c, d). La moitié
« la coupure passe de 800 à 1 200 Hz » figure dans b et c. Un élève rusé retient la moitié majoritaire de
chaque groupe et tombe sur c sans lire la figure.

**Correction** : utiliser une grille 2 × 2 où chaque moitié apparaît exactement deux fois. La clé reste `c`.
- a : « Le palier descend d'environ 3,5 dB et la coupure reste voisine de 800 Hz »
- b : « Le palier reste à 0 dB et la coupure monte de 800 Hz à 1 200 Hz environ »
- c : « Le palier descend d'environ 3,5 dB et la coupure monte de 800 Hz à 1 200 Hz environ »
- d : « Le palier reste à 0 dB et la coupure reste voisine de 800 Hz »
- explanation : garder le texte actuel. Ajouter à la fin : « Croire que la charge ne change rien, c'est ne
  pas lire le palier de la courbe 2. »

### M6 — `exercices/04-defi.json` n°5 : même tâche que boss n°1 dans le chapitre, et rejoue le vérifie § 6

La tâche est de lire N'_h sur la courbe d'un filtre chargé, au niveau G₀' − 3 dB. Le boss n°1 la fait déjà
(la coupure de la courbe 2 vers 1 200 Hz, au niveau −6,5 dB), et le vérifie « De G₀ à la coupure » la pose
(G₀ = −4 → −7 dB). Ce défi ⭐⭐⭐ refait donc la même lecture avec d'autres nombres.

**Correction** : garder la figure et faire décider si une fréquence donnée est dans la bande passante. Pour
1 kHz, la ligne verticale 10³ tombe à G = −6,0 dB, ce qui se lit sans peine. La clé est `a`.
- prompt : « Voici la courbe de réponse en gain d'un filtre RC chargé. Un signal de fréquence 1 kHz est-il
  dans la bande passante de ce filtre ? »
- a : « Oui : G ≈ −6 dB reste au-dessus de G₀' − 3 ≈ −8 dB » · b : « Non : G ≈ −6 dB est en dessous de
  −3 dB » · c : « Non : G ≈ −6 dB est en dessous du palier G₀' ≈ −5 dB » · d : « Oui : la coupure est vers
  10 kHz, où la courbe devient rectiligne »
- explanation : « Le palier est à G₀' ≈ −5 dB, donc le niveau de coupure est G₀' − 3 ≈ −8 dB. À 1 kHz, la
  courbe est à −6 dB, au-dessus de ce niveau : 1 kHz est dans la bande passante ✓. La coupure, atteinte à
  −8 dB, est vers 2 kHz. Le niveau −3 dB ne vaut que pour un palier à 0 dB. Être sous le palier ne suffit pas
  à sortir de la bande, puisque la bande va jusqu'à 3 dB sous le palier. L'endroit où la courbe devient
  rectiligne n'est pas la coupure. »

### M7 — `exercices/04-defi.json` n°1 : prémisse contredite par l'explication, et tolérance qui accepte la récitation

Le calcul est juste : −13,1 dB / 0,699 décade ≈ −18,7 dB/décade. Mais l'énoncé pose « en supposant que ces
deux points appartiennent à la partie rectiligne », et l'explication conclut « le point à 1 kHz est encore
près du coude ». Avec N_h ≈ 500 Hz, ce point est 0,97 dB sous l'asymptote : la prémisse est fausse. De plus,
la tolérance ±1,5 accepte −20, c'est-à-dire la pente du cours récitée sans exploiter les mesures. Pour un
⭐⭐⭐, la question ne départage donc pas l'élève qui calcule de celui qui récite.

**Correction** :
- prompt : « Un filtre RC est alimenté par une tension d'amplitude U_Em = 4,00 V. On mesure U_Sm = 1,80 V à
  N = 1 kHz, puis U_Sm = 0,40 V à N = 5 kHz. Calculer la pente, en dB par décade, de la droite qui joint ces
  deux points de la courbe de gain (log 5 = 0,699). »
- answerKey : `{ "value": -18.7, "tolerance": 0.5, "unit": "dB/décade" }`
- explanation : garder le calcul. Remplacer la fin par : « … ≈ −18,7 dB/décade ✓. Cette droite est un peu
  moins raide que l'asymptote (−20 dB/décade), car le point à 1 kHz, deux fois la coupure, n'est pas encore
  sur la partie rectiligne. Répondre −20 dB/décade, c'est réciter la pente de l'asymptote sans exploiter les
  mesures. »
- Voir aussi m8 : le cours doit enseigner ce calcul de pente entre deux fréquences quelconques.

## MINOR

- **m1 — `quiz.json` n°2** : la question rejoue le vérifie « Lire le schéma » (§ 2) avec la même figure, sur
  laquelle le cours fléchait u_S aux bornes de C. **Correction** : demander la tension entre E et S, c'est-à-
  dire celle du résistor. Nouvelle clé : « u_E − u_S, la tension du résistor : ni l'entrée ni la sortie ».
  Distracteurs : « la tension de sortie u_S », « la tension d'entrée u_E », « elle est nulle à vide, car
  i_S = 0 ».
- **m2 — `exercices/02-boss.json` n°4** : l'oscillogramme a les mêmes 2,5 / 1,5 div que celui du quiz n°6.
  Le distracteur −4,4 dB (le rapport 0,60 des divisions) redonne la clé du quiz n°6,
  T = 0,60. **Correction** : redessiner u_S à 1,6 div (0,80 V avec 0,5 V/div). On obtient T = 0,80/5,0 =
  0,16 et G = 20 log 0,16 ≈ −15,9 dB (donnée : log 0,16 = −0,796). Distracteurs : −3,9 dB (le rapport
  1,6/2,5 = 0,64), +15,9 dB, −8,0 dB (10 log).
- **m3 — `exercices/02-boss.json` n°5** : la dernière étape (amplitude à la coupure = U_Sm du palier/√2)
  est celle de pratique n°5, et aussi celle de défi n°2 de `physique-bac-info/06`. L'angle propre est la
  lecture de T₀' sur le filtre chargé : c'est acceptable, mais ce serait plus fort de demander la valeur
  efficace en sortie (U_S = 1,41/√2 ≈ 1,00 V), ou de faire déduire T₀' de G₀' lu sur une courbe.
- **m4 — `cours.md` § 6, exemple, étape 5** : la valeur T ≈ 0,13 à 2 kHz ne vient ni du tableau ni d'une
  notion enseignée. Elle sort du modèle RC (1/√(1 + (N/N_h)²)), qui n'est pas au programme du chapitre.
  **Correction** : « Un signal de 100 Hz est dans la bande passante (T ≈ 0,93 ≥ 0,71) et il est transmis ;
  un signal de 1 kHz n'y est pas (T ≈ 0,25 < 0,71) et il est fortement atténué. »
- **m5 — `cours.md` § 7, figure « à vide (1) et chargé (2) »** : le point N'_h est posé sur l'asymptote à
  −6 dB. Il tombe presque sur la courbe (1), puisque (1) est à −6,8 dB en 514 Hz, et il est loin de la
  courbe (2), qui est à −9 dB. Aucun trait ne prolonge le palier (2) jusqu'à lui. Un élève peut croire que
  N'_h se lit sur la courbe (1). De plus, 514 Hz suppose R₁ = R, ce que rien n'indique. **Correction** :
  tracer en tirets le palier −6 dB jusqu'au point. Marquer le point (514 Hz ; −9 dB) sur la courbe (2) avec
  l'étiquette « G₀' − 3 dB ». Ajouter à la légende : « valeurs d'illustration (charge R₁ = R) ».
- **m6 — `cours.md` § 3, ancrage** : « À chaque fréquence N, on relève l'amplitude U_Sm » présente des
  valeurs calculées comme des mesures, avant que la phrase suivante ne corrige. **Correction** : « Pour
  chaque fréquence N, voici l'amplitude U_Sm attendue à la sortie : ».
- **m7 — `cours.md` § 8, tableau** : la ligne « éliminer une perturbation | secteur à 50 Hz | toutes, sauf
  50 Hz » décrit un filtre qui coupe une seule fréquence (un réjecteur, non enseigné). Elle jure aussi avec
  l'exemple voisin, où un passe-bas RC (N_h = 5 Hz) ne garde que les fréquences inférieures à 5 Hz.
  **Correction** : remplacer la dernière colonne par « les fréquences utiles, mais pas 50 Hz ».
- **m8 — `cours.md` § 7** : la section porte deux notions, l'asymptote et l'effet d'une charge. Surtout, le
  calcul d'une pente entre deux fréquences qui ne sont pas dans un rapport 10 n'est pas enseigné, alors que
  défi n°1 l'exige. **Correction** : ajouter à la propriété de l'asymptote (ou en étape 5 de l'exemple) :
  « Entre deux fréquences N₁ et N₂, il y a log(N₂/N₁) décades ; la pente vaut (G₂ − G₁)/log(N₂/N₁), en dB
  par décade. »
- **m9 — `exercices/04-defi.json` n°6** : « Un filtre RC à vide a, par définition, un palier à 0 dB » est
  inexact : c'est une propriété (T₀ = 1 à vide), pas une définition. Par ailleurs, l'énoncé ne dit pas que
  le point à 20 kHz est sur la partie rectiligne. **Correction** : « Un filtre RC à vide a un palier à
  0 dB. … Avec la charge, on mesure à 20 kHz, où la courbe est confondue avec l'asymptote, une tension de
  sortie… ».
- **m10 — gabarits voisins de `physique-bac-info/06`, sans doublon strict** : quiz n°7 (N_h lue sur
  (C_G)) ressemble à info quiz n°7 (N_h lue sur (C_T)). Boss n°2 (relevé d'U_Sm → N_h) ressemble à info
  révision n°6 (relevé de G → bande). Quiz n°6 (identifier l'entrée et calculer T) ressemble à info quiz n°5
  (T et G). La représentation ou la grandeur change à chaque fois : à garder, mais à ne pas multiplier.
  Quiz n°3 a aussi un léger consensus : « atténué » dans b et d, une formule dans a et d. On peut le casser
  en écrivant b « Le signal est amplifié de 0,40 V ».

## Verdict

**Après correction des 7 MAJOR, le chapitre peut partir avec la tranche.** Il n'a aucune clé fausse, aucune
figure fausse et aucun contenu ⛔. Quatre MAJOR viennent de doublons avec `physique-bac-info/06` (M1–M4),
défaut déjà signalé en tranche 2. Deux tiennent au chapitre lui-même : une option consensus (M5) et une tâche
refaite (M6). Le dernier est la question de pente (M7). Les corrections sont locales : quatre questions sont
réécrites (quiz n°1, pratique n°4, révision n°5, défi n°5) et trois sont retouchées (boss n°1, défi n°1,
défi n°2). Les clés restent les mêmes, sauf pour les questions réécrites, qui reçoivent la leur ci-dessus. Les
MINOR sont recommandés, en particulier m4, m5 et m8.

## Revérification (après les corrections de l'auteur)

Ce passage ne couvre que les points changés. Le chapitre n'a pas été modifié par l'auditeur.

- **Re-résolution à l'aveugle** : les 12 questions changées ou reformulées ont été refaites avant lecture de
  la clé, et toutes les clés concordent.
  - quiz n°1 → c (400 Hz) ;
  - quiz n°2 → a (tension du résistor, u_E − u_S) ;
  - quiz n°3 → d. Le consensus est cassé : b dit « amplifié de 0,40 V » ;
  - pratique n°4 → 20 log(1,80/3,56) = −5,92 dB, soit une diminution de 5,9 dB (tolérance ±0,2) ;
  - boss n°1 → c. Les options forment une grille 2 × 2 où chaque moitié apparaît deux fois ;
  - boss n°4 → U_Em = 5,0 V, U_Sm = 0,80 V, T = 0,16, G = −15,9 dB. Les distracteurs −3,9 / +15,9 / −8,0
    sont justes ;
  - boss n°5 → 2,0/√2/√2 = 1,0 V efficace (tolérance ±0,03) ;
  - révision n°5 → a ;
  - défi n°1 → −18,7 dB/décade, ±0,5. La valeur −20 est désormais refusée, et l'explication est cohérente
    avec l'énoncé ;
  - défi n°2 → a, b, d (3,2/10^0,5 = 1,01 kHz) ;
  - défi n°5 → a (G = −6,0 dB à 1 kHz, au-dessus de −8 dB) ;
  - défi n°6 → 1 000 Hz.
- **Doublons** : aucun nouveau, ni avec `physique-bac-info/06` ni avec le cours.
  - La tension entre E et S n'est demandée ni dans info ni dans le cours. Seule la pratique n°3 d'info dit
    au passage que « lire entre E et S ne donne pas u_S », ce qui ne fait pas une question.
  - Rien dans info n'utilise « RC et composante continue ».
  - L'idée « ΔG = 20 log(U_Sm2/U_Sm1) » est absente d'info.
  - Boss n°5 (de l'amplitude vers la valeur efficace) et défi n°4 (de la valeur efficace vers l'amplitude)
    vont en sens inverse, sur d'autres données.
  - L'étape 5 ajoutée au cours est juste : −29,5 dB à 7 710 Hz, et −9,5/0,477 ≈ −19,9 ≈ −20 dB/décade. Elle
    prend d'autres nombres que défi n°1 et enseigne bien le calcul de pente qu'il exige (m8 levé).
- **Cours** : m4, m6 et m7 sont appliqués comme proposé.
- **Figures, rendues en image** :
  - **Boss n°4** : u_E fait 65 px pour 26 px/div, soit 2,5 div ; u_S fait 41,6 px, soit 1,6 div. La figure
    est vraie.
  - **Figure de la charge (cours § 7)** : le point N'_h est à 513 Hz, la courbe (2) y est à −9,02 dB, le
    palier en tirets est à −6,02 dB et l'asymptote est la même. La figure est vraie et m5 est levé.
  - **Reste un MINOR cosmétique (m5bis)** : l'étiquette « G₀' − 3 dB » (x = 213,9, y = 93,5) est écrite
    avant les courbes, qui la recouvrent en partie (« G₀' » est mangé par la courbe (2) et l'asymptote).
    Correction : la déplacer sous la courbe (2), vers x = 150, y = 100 et text-anchor="end", ou bien
    l'émettre après les tracés.
  - Défi n°5 et quiz n°2 ont toujours leurs figures inchangées (vérifié), qui restent justes.
- **Verdict** : les 7 MAJOR sont levés, ainsi que les MINOR m1, m2, m3, m4, m5, m6, m7, m8 et m9. Il ne reste
  qu'un MINOR, m5bis, l'étiquette recouverte, qui ne bloque pas. **Le chapitre peut partir avec la
  tranche.**
