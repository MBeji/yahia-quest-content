# Audit — `physique-bac-techniques/01-condensateur-dipole-rc` (campagne, étape 5)

Auditeur opus en contexte vierge (il n'a pas écrit le chapitre). Méthode : `content-audit/SKILL.md`, brief
`BRIEF-AUDITEUR.md`. Fiche : `content/programmes-officiels/programme/bac-techniques/physique.md` § 2.1
(l. 203–714). Le chapitre n'a pas été modifié.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (10) + 4 exercices (24) + cours (12 exemples, 8 vérifie, 7 figures) + résumé | 34 / 34 | 0 | 1 | 9 |

- **Clés** : les 34 questions ont été résolues à l'aveugle avant toute lecture de clé. Les 34 clés concordent :
  27 QCM, 2 `multi`, 1 `matching` et 3 `numeric` (3,6·10⁻⁸ A ; 0,58 µF). Script jetable :
  `scratchpad/audit-01/solve.py`. Toutes les valeurs que les explications attribuent aux distracteurs ont été
  recalculées. Elles sont justes, sauf les deux formulations relevées en m4 et m5.
- **Figures** : les 4 courbes des exercices et les 7 figures du cours ont été vérifiées point par point
  (polylignes et échelles). Ex01 #2 : E = 8 V, τ = 20 ms. Boss #6 : (1) = u_C, (2) = u_R, τ = 150 ms.
  Révision #6 : τ₁ = 100 ms, bascule à 600 ms, τ₂ = 50 ms. Défi #2 : E = 5 V, τ = 20 ms. Cours : les 6 points du
  tableau à courant constant sont à la bonne place, avec une droite de pente 0,305 V/s. Les tangentes à
  l'origine coupent bien en τ = 100 ms. Le point 0,63 E est à (100 ms ; 3,79 V), le point 0,37 E à
  (100 ms ; 2,21 V). Sur le schéma, le circuit, les positions 1 et 2 et la flèche i dirigée vers A
  concordent avec le texte. Aucune figure n'est fausse.
- **Gates** (depuis `/home/user/engine`) : `content:check` et `content:qa:strict` ne donnent rien pour ce
  chapitre (aucune ligne `techniques/01`). Il en va de même pour `content:figures:check`.
  `content:tranche --chapters 01 --strict-lessons` : la clé n'est jamais strictement la plus longue (0/29), les
  positions de clé se répartissent a 24 % · b 31 % · c 31 % · d 14 %, et il n'y a ni paire proche ni candidat
  gabarit.
- **Doublons** : aucune question identique ni simplement re-chiffrée n'a été trouvée dans les chapitres frères
  (`sciences-exp`, `math`, `info`, ch. 01), ni dans les ch. 02 et 03 de la tranche. Des cadres voisins existent,
  mais la tâche diffère : u_R à 2τ en charge (info, boss #1) contre u_R à 2τ en décharge (ici boss #2) ;
  « on double R » (sciences-exp, boss #4) contre la paire durée/énergie (ici défi #4). Les reprises d'exercices
  du manuel (ex. 3, 4, 5, 8, 9, 10, exercice résolu) sont propres à ce chapitre et toutes recalculées.
- **Verdict** : **le chapitre peut partir après correction du MAJOR M1** (défi #1). Les MINOR sont recommandés
  mais ne bloquent pas.

## Les trois points demandés

### 1. k ≈ 0,31 V/s, tiré du tableau par l'auteur — conforme, avec un détail de rédaction (m1)

- La fiche (l. 94–98 et doute n° 3) dit que 223451 ne donne plus k et que la Fig.9 n'est pas graduée. Elle ajoute
  que « seul le tableau permet de calculer k ≈ 0,3 V.s⁻¹ » et que la mission doit faire calculer k sur le
  tableau. Le cours fait exactement cela et l'annonce honnêtement (« le manuel ne donne pas cette valeur : on la
  tire du tableau »). Le tableau I = 0,144 mA est recopié à l'identique de la fiche.
- Les calculs sont justes : 9,2/30 = 4,6/15 = 0,307 V·s⁻¹ ; C = 0,144·10⁻³/0,307 = 4,7·10⁻⁴ F ; vérification à
  20 s : 2,88 mC / 6,1 V = 0,472 mF. Le C chiffré est un calcul de l'auteur, que la fiche dit « NON imprimé ».
  Il n'est pas présenté comme une valeur du manuel, ce qui convient.
- Une petite incohérence reste (m1) : le texte « retient k ≈ 0,31 » mais calcule avec 0,307. Avec 0,31, on
  obtiendrait 465 µF ≈ 4,6·10⁻⁴ F.
- Ex01 #3 réutilise I = 0,144 mA avec d'autres tensions, ce qui donne une autre pente et 240 µF. Il ne rejoue
  donc pas l'exemple.

### 2. Ex. 13 (défibrillateur) en qualitatif seulement — conforme

- La fiche (l. 404–415 et ⛔ l. 483) indique que 223451 a remplacé les calculs (τ, énergie) par des questions
  qualitatives, et que le « Calcul de τ et de l'énergie du défibrillateur » est exclu en reprise.
- **Révision #1** interroge le sens de « choc exponentiel tronqué » : c'est la question 4°) réécrite du manuel.
  Elle ne fait aucun calcul. Les quatre options ont des longueurs comparables, et chaque distracteur encode une
  confusion (charge tronquée, décroissance linéaire, tension plafonnée par R).
- **Cours** (exemple « Un défibrillateur est un dipôle RC ») : on y trouve « quelques kilovolts », « de l'ordre
  de 75 Ω », « une dizaine de millisecondes » et le modèle RC. Ces données viennent toutes du texte de l'ex. 13
  repris par la fiche. Ni τ (2,4 ms) ni l'énergie (≈ 400 J) ne sont calculés, et C = 32 µF n'est même pas
  donné. Rien à corriger.

### 3. ε₀ pris à 8,8·10⁻¹² F/m — conforme

- Le manuel donne ε₀ = 1/(36π·10⁹) = 8,84·10⁻¹² F·m⁻¹, et son tableau donne 0,885·10⁻¹¹. Le cours écrit
  « ε₀ = 1/(36π·10⁹) ≈ 8,8·10⁻¹² F·m⁻¹ », ce qui est juste, et Ex01 #6 donne la valeur dans l'énoncé.
- L'arrondi ne change aucune clé. Ex01 #6, qui reprend l'ex. 3 du manuel, donne 0,880 mJ avec 8,8·10⁻¹² et
  0,885 mJ avec 8,854·10⁻¹². L'option « 0,88 mJ » reste donc la seule juste.
- Point positif : la réponse imprimée du manuel (8,8·10⁻³ J, erreur ×10, doute n° 1 de la fiche) n'est **pas**
  reprise comme clé. Elle sert de distracteur (« 8,8 mJ »), avec un diagnostic juste : une capacité dix fois
  trop grande.
- La coquille « ½ q u² » du manuel (doute n° 2) est correctement rétablie en « ½·q·u ».

## Constats

### MAJOR

**M1 — `exercices/04-defi.json` #1 (multi, d3) : du pur rappel dans le défi ⭐⭐⭐⭐.**
Les cinq affirmations recopient, ou nient, des phrases du cours : l'exemple « Trouver τ de plusieurs façons »,
points 2 et 4, et la propriété « Récapitulation ». La tangente à i(t) coupe en τ ; la tangente de décharge
coupe en τ ; 0,63 E contre 0,37 E ; E/2 ; 7 τ. Aucune ne demande un calcul ou une lecture. C'est le défaut
« difficulté 3 sur du rappel » du brief. Correction : chiffrer pour obliger à appliquer la loi. Les ids des
options vrais et la clé restent `['a','c','e']`.
- prompt : `Un dipôle RC a pour constante de temps τ = 20 ms ; on le charge sous E = 10 V (condensateur neutre), puis on le décharge depuis 10 V. Quelles affirmations sont vraies ?`
- a : `En charge, u_C vaut environ 6,3 V à t = 20 ms` (vrai : 10 × (1 − e⁻¹))
- b : `En décharge, u_C vaut environ 6,3 V à t = 20 ms` (faux : 3,7 V ; confusion charge/décharge)
- c : `En décharge, la tangente à l'origine de u_C(t) coupe l'axe des temps à t = 20 ms` (vrai)
- d : `En charge, l'intensité i a été divisée par 2 à t = 20 ms` (faux : divisée par e ≈ 2,7)
- e : `En charge, u_C dépasse 9,99 V à partir de t ≈ 0,14 s` (vrai : 6,9 τ = 138 ms)
- explanation : `Vraies : u_C(τ) = E(1 − e⁻¹) ≈ 0,63 × 10 = 6,3 V en charge ; en décharge, la tangente à l'origine u_C = E(1 − t/τ) s'annule en t = τ = 20 ms ; 9,99 V = 0,999 E est atteint pour e^(−t/τ) = 10⁻³, soit t = τ·Log 1000 ≈ 6,9 × 20 ms ≈ 0,14 s. Fausses : en décharge u_C(τ) = E·e⁻¹ ≈ 3,7 V (6,3 V est la valeur de la charge) ; à t = τ, i = I₀·e⁻¹ ≈ 0,37 I₀ : elle est divisée par e ≈ 2,7, et non par 2.`

### MINOR

**m1 — `cours.md` l. 105 (exemple « Calculer k puis C ») : la valeur retenue n'est pas celle du calcul.**
Remplacer `On retient k ≈ 0,31 V·s⁻¹ (le manuel ne donne pas cette valeur : on la tire du tableau).` par
`On retient k ≈ 0,307 V·s⁻¹ (le manuel ne donne pas cette valeur : on la tire du tableau).`

**m2 — `cours.md` l. 344–350 (ancrage de « La constante de temps ») : des valeurs calculées présentées comme relevées.**
La fiche (l. 140–141, doute n° 5) indique que le manuel laisse ce tableau vide (« t (ms) cases vides »). Les
durées 5,5 / 11 / 16,5 / 22 ms sont des calculs exacts de τ·Log 3, et non des mesures. De plus, la ligne
« τ = RC » donne la notion avant qu'elle soit définie. Correction :
- remplacer `on relève sur l'oscillogramme la durée t au bout de laquelle u_C atteint 4,0 V.` par
  `on relève sur l'oscillogramme la durée t au bout de laquelle u_C atteint 4,0 V (le manuel laisse le tableau à remplir ; les durées ci-dessous sont des valeurs d'illustration calculées).`
- supprimer la ligne `| τ = RC | 5 ms | 10 ms | 15 ms | 20 ms |` (la phrase suivante, « Elle suit donc le produit R·C », amène τ).

**m3 — `exercices/02-boss.json` #4 : la réponse figure déjà dans le cours.**
On y trouve τ = 20 ms, la cible 2/3 de E et la réponse 22 ms. C'est exactement la dernière colonne du tableau
d'ancrage du cours (R = 20 kΩ, C = 1 µF, 4,0 V sur 6,0 V → 22 ms). Correction : changer la cible.
- prompt : `… Combien de temps faut-il pour que u_C atteigne 8,0 V ? (Log est le logarithme népérien ; Log 9 ≈ 2,20 et Log(9/8) ≈ 0,118.)`
- options : a `2,4 ms` · b `20 ms` · c `44 ms` · d `92 ms` (clé c inchangée)
- explanation : `τ = R·C = 10·10³ × 2,0·10⁻⁶ = 20 ms. De u_C = E(1 − e^(−t/τ)) = 8,0 V on tire e^(−t/τ) = 1 − 8,0/9,0 = 1/9, d'où t = τ·Log 9 ≈ 20 × 2,20 = 44 ms ✓. La valeur 2,4 ms applique la formule de la décharge, e^(−t/τ) = 8,0/9,0 ; 20 ms prend t = τ (0,63 E ≈ 5,7 V seulement) ; 92 ms est la durée de charge à 1 % près (4,6 τ).`

**m4 — `exercices/02-boss.json` #6 : le distracteur « 69 kΩ » renvoie à une lecture impossible.**
L'explication parle de « ≈ 690 ms », alors que la figure s'arrête à 600 ms. Mieux vaut un distracteur qui
encode une vraie confusion de cette figure : lire 0,63 E sur la courbe (2). On a alors
u_R = 7,6 V à t = 150·Log(12/7,6) ≈ 69 ms, d'où R ≈ 6,9 kΩ. Correction (options triées, clé déplacée) :
- options : a `1,5 kΩ` · b `6,9 kΩ` · c `10 kΩ` · d `15 kΩ`, `correctOption` : `d`
- fin de l'explication : `… La valeur 10 kΩ prend l'abscisse du croisement des deux courbes (E/2 à environ 104 ms) pour τ ; 6,9 kΩ lit l'ordonnée 0,63 E ≈ 7,6 V sur la courbe (2), u_R, atteinte vers 69 ms, au lieu de la courbe (1) ; 1,5 kΩ se trompe d'un facteur 10 sur la capacité.`

**m5 — `exercices/02-boss.json` #3, explanation : le diagnostic de 40 kΩ est confus.**
Remplacer `40 kΩ égale E à ce second membre sans diviser par τ` par
`40 kΩ divise E par la charge finale Q₀, comme si Q₀ était une intensité (6,0 / 1,5·10⁻⁴)`.

**m6 — `exercices/04-defi.json` #6 (d3, défi) : une seule proportionnalité, sous le niveau ⭐⭐⭐⭐.**
Ajouter un second facteur :
- prompt : `Un condensateur plan à air (ε_r = 1) est chargé sous la tension E à travers un résistor de résistance R. On remplace l'air par du verre (ε_r = 5) et on divise par 2 l'écartement e des armatures, sans modifier S, E ni R. Par quel facteur la durée de charge à 1 % près est-elle multipliée ?`
- options : a `Divisée par 10` · b `Multipliée par 2,5` · c `Multipliée par 10` · d `Multipliée par 5` (clé c)
- explanation : `C = ε_r·ε₀·S/e est multipliée par 5 (ε_r) et par 2 (e divisé par 2), soit par 10 ; τ = R·C et la durée 4,6·τ sont donc multipliées par 10 ✓. « Divisée par 10 » inverse le rôle de C dans τ ; 2,5 divise par 2 au lieu de multiplier (e est au dénominateur) ; 5 oublie l'effet de l'écartement.`

**m7 — `resume.md`, puce « Intensité algébrique » : une formulation ambiguë.**
Les deux armatures « reçoivent » une charge (+q et −q). Remplacer
`avec le sens positif vers l'armature qui reçoit la charge, i > 0 en charge et i < 0 en décharge` par
`avec le sens positif vers l'armature reliée au pôle + du générateur pendant la charge, i > 0 en charge et i < 0 en décharge`.

**m8 — `quiz.json` #9 : l'exemple « Deux paliers de tension » du cours est seulement re-chiffré.**
Le cours fait 0 → 6 V → 12 V et obtient « 3 fois ». La question fait 0 → 4 V → 12 V et obtient « 8 fois » : même
tâche, mêmes étapes. C'est tolérable dans un quiz d2. Pour changer la tâche plutôt que le décor, on peut
demander la tension intermédiaire :
- prompt : `On charge un condensateur de 0 à U₁, puis de U₁ à 12 V ; les deux étapes apportent la même énergie. Que vaut U₁ ?`
- options : a `6,0 V` · b `8,5 V` · c `3,0 V` · d `4,0 V` (clé b)
- explanation : `½·C·U₁² = ½·C·12² − ½·C·U₁² donne U₁² = 144/2 = 72, soit U₁ = √72 ≈ 8,5 V ✓. 6,0 V partage la tension, pas l'énergie (l'énergie suit u²) ; 3,0 V et 4,0 V coupent 12 V en quatre ou en trois sans raison énergétique.`

**m9 — Rendu et SVG.**
(a) `cours.md` l. 6, 47, 84, 129, 173, 219, 279 et 342 : chaque `## …` suit directement une ligne de texte ou
un `:::`. Ajouter une ligne vide avant chacun, comme dans les chapitres frères. Le gate passe, mais la
séparation avec la fermeture des blocs devient plus sûre.
(b) `exercices/03-revision.json` #6 : le SVG contient une ligne de longueur nulle,
`<line x1="257.5" y1="22.4" x2="257.5" y2="22.4" …/>`. La supprimer, ou en faire le repère vertical de la
bascule : `x1="257.5" y1="22.4" x2="257.5" y2="190"`.

## Axes du cours (une ligne chacun)

- **Exhaustivité** : chaque notion testée est enseignée. Cela couvre la convention de signe vers B (définition
  de la section 2), I/k (section 3), ε en F·m⁻¹, l'équation en ∫ i dt (sections 6 et 7), l'énergie dissipée
  indépendante de R, le défibrillateur et 7 τ. Les bornes ⛔ sont respectées : pas d'association de
  condensateurs, pas de « ln », pas de créneau, et t½ = τ·Log 2 n'apparaît que dans des explications de
  distracteurs, jamais comme résultat de cours. Le tantale (0,1 – 0,01 µF) manque au tableau des ordres de
  grandeur, ce qui est négligeable.
- **Clarté et patron de notion** : les 8 sections (exactement 8 notions) suivent toutes l'ordre ancrage →
  question → définition ou figure → exemple résolu → piège → règle → vérifie → retenir. Les 12 exemples, les
  8 vérifie et les 7 pièges ont été re-dérivés : tous sont justes.
- **Illustration** : 7 figures, toutes vraies. Le galvanomètre G de l'ancrage n'est pas dessiné, mais la légende
  ne le cite pas, donc il n'y a pas de constat.
- **Résumé** : une puce par section et rien d'inventé, sauf la formulation relevée en m7.
- **Notation** : pas de LaTeX, pas de `$…$` en ligne (les 5 blocs `$$` sont en Unicode), le logarithme est noté
  « Log » comme dans le manuel, et toutes les unités sont SI.

## Revérification (après corrections de l'auteur)

Je n'ai revérifié que les points signalés par le coordinateur. Les questions réécrites ont été re-résolues à
l'aveugle, puis comparées à leur clé (script `scratchpad/audit-01`).

- **Défi #1** (τ = 20 ms, E = 10 V) :
  - en charge, u_C(τ) = 6,32 V : a est vraie ;
  - en décharge, u_C(τ) = 3,68 V : b est fausse ;
  - la tangente de décharge coupe l'axe à τ = 20 ms : c est vraie ;
  - à τ, i = 0,37·I₀ : d est fausse ;
  - 6,9·τ = 138 ms ≈ 0,14 s : e est vraie.
  Ma résolution donne {a, c, e}, ce qui correspond à la clé. Le rappel est remplacé par une application : **M1 levé**.
- **Défi #6** : C est multiplié par 5 × 2 = 10, donc la durée aussi. Ma résolution donne « Multipliée par 10 »,
  qui est la clé c. Les distracteurs (÷10, ×2,5, ×5) sont justes : **m6 levé**.
- **Boss #3** : le diagnostic de 40 kΩ (E/Q₀ = 6,0/1,5·10⁻⁴) est juste : **m5 levé**.
- **Boss #4** : t = 20·Log 9 = 43,9 ms ≈ 44 ms, ce qui correspond à la clé c. Les distracteurs se vérifient :
  20·Log(9/8) = 2,4 ms, τ = 20 ms et 4,6τ = 92 ms. La réponse ne figure plus dans le tableau du cours :
  **m3 levé**.
- **Boss #6** : la lecture de la courbe (1) donne R = 15 kΩ, ce qui correspond à la clé d. Le distracteur
  6,9 kΩ se vérifie : sur la courbe (2), u_R = 7,6 V vers 68,8 ms. Les options sont triées : **m4 levé**.
- **Quiz #9** : U₁ = √72 = 8,49 V ≈ 8,5 V, ce qui correspond à la clé d. Les options sont triées. La tâche n'est
  plus un re-chiffrage de l'exemple : **m8 levé**.
- **Révision #6** : la ligne SVG de longueur nulle a été supprimée (m9b).
- **cours.md** :
  - le texte retient k ≈ 0,307 V·s⁻¹ (m1) ;
  - le tableau d'ancrage est annoncé comme « valeurs d'illustration calculées » et la ligne « τ = RC » est
    retirée (m2) ;
  - chaque `##` est précédé d'une ligne vide (m9a).
- **resume.md** : la puce « Intensité algébrique » est reformulée en « armature reliée au pôle + » (m7).
- **Gates** :
  - `content:tranche --chapters 01` : 0/29 clé la plus longue ; positions de clé a 24 % · b 31 % · c 24 % ·
    d 21 % ; aucune paire proche.
  - `content:qa:strict` : rien sur ce chapitre.

**Verdict : 0 BLOCKER, 0 MAJOR, 0 MINOR ouvert. Le chapitre peut partir.**
