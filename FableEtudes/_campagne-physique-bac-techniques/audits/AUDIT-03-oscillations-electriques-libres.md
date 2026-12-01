# Audit — `physique-bac-techniques/03-oscillations-electriques-libres` (campagne, étape 5)

Auditeur opus en contexte vierge (le chapitre n'a pas été écrit par lui). Méthode : `content-audit/SKILL.md`,
brief `BRIEF-AUDITEUR.md`. Fiche : `content/programmes-officiels/programme/bac-techniques/physique.md` § 2.3
(l. 1220–1612). Rien n'a été modifié dans le chapitre.

## Bilan

| Périmètre | Questions re-résolues | BLOCKER | MAJOR | MINOR |
|---|---|---|---|---|
| quiz (10) + 4 exercices (24) + cours (8 exemples, 8 vérifie, 9 figures) | 34 / 34 | 0 | 4 | 7 |

- **Clés** : les 34 clés sont celles que donne la résolution à l'aveugle. Le script Python est hors dépôt
  (`scratchpad/audit-03/sim.py`). Le RLC du manuel (C = 0,5 µF, L = 1 H, R = 112,5 Ω, puis R₀ = 500 Ω,
  3, 4 et 5 kΩ) a été intégré en RK4. Toutes les valeurs du cours ont été retrouvées : extrema +5,0 / −4,41 /
  +3,89 / −3,44 V ; T = 4,446 et 4,518 ms ; 0,5 V atteint à 2,99, 4,27 et 5,50 ms ; u_R₀(1,1 ms) = −0,333 V ;
  E = 6,25 / 4,87 / 3,79 µJ. Tous les nombres des exemples, des vérifie et des explications ont aussi été
  recalculés : ils sont justes.
- **Figures** : les 11 SVG (9 dans le cours, boss #1 et révision #3) ont été vérifiés point par point. On a
  extrait les polylignes et on les a converties en grandeurs physiques avec les graduations. Les figures sont
  toutes vraies : la figure de l'oscillogramme a ses maxima à 6,00 div (t = 0) et 5,01 div (t = 3,14 div), la
  figure LC a T₀ = 6,28 ms avec un point T₀/4 à 1,571 ms, et les énergies du LC ont un palier de 5,87 µJ et
  E_C nulle à 0,346 ms. Le schéma du circuit est juste, sauf le point de branchement de Y₂ (M1).
- **Gates** : `content:qa` donne 0 erreur (1 avertissement de matière, « un seul domaine », sans lien avec ce
  chapitre). `content:tranche --chapters 03` : 0/16 clé strictement la plus longue, positions 25/25/31/19 %,
  0 paire proche, 0 candidat gabarit.
- **Hors-programme (⛔)** : rien. Aucune oscillation entretenue ou forcée, pas de résonance ni d'impédance. Pas
  d'exponentielle × sinus, de facteur de qualité, de résistance critique chiffrée ni de condition R² / 4L/C. La
  solution générale est **admise**. Pas de Fresnel, pas d'analogie mécanique. L'oscilloscope analogique
  n'apparaît pas.
- **Verdict** : **le chapitre peut partir après correction des 4 MAJOR.** Ce sont des corrections de texte
  locales, sans changement de clé, sauf pour le défi #4. Les MINOR sont recommandés. Ils ne bloquent pas.

## Les quatre points demandés

### 1. Convention u_R₀ = R₀·i : le texte ne précise pas où est branchée la voie Y₂ → MAJOR M1

Le schéma du circuit du cours (section ∑) porte bien **B, A et M**. B est sur l'armature +q, A entre la bobine
et R₀, et la masse est en M. Le courant i est fléché de A vers B dans la bobine et entre dans l'armature reliée
à B, donc i = dq/dt (juste). La flèche de u_R₀ pointe vers M. **u_R₀ = R₀·i est donc u_MA.** La loi des mailles
u_BM + u_AB + u_MA = 0 est juste.

Mais les deux voies ont la même masse M (fiche : « voie Y₂ : u_R₀ = u_AM ; masse en M »). La voie Y₂, branchée
en A, affiche donc **u_AM = −R₀·i**. Or la ligne 16 dit que Y₂ « visualise u_R₀ = R₀·i ». La courbe du bas de
la 1ʳᵉ figure (u_R₀ < 0 entre 0 et 2,2 ms) est juste pour R₀·i, mais l'écran de l'oscilloscope montrerait la
courbe opposée. L'exemple (étape 5) et le vérifie « signe de la tension du résistor » reposent sur ce signe. Les
questions (boss #1, pratique #6) n'utilisent que les zéros de u_R₀ ou son carré : leurs clés ne sont pas
touchées.

### 2. Exercice résolu 2°c–d (5,5 V → 5 V ; T = 0,63 ms) : la cohérence est vérifiée, pas de constat bloquant

Le constat de l'auteur est exact. Avec r = 10 Ω, l'énergie disponible à l'ouverture est
½·L·I₀² + ½·C·u² = 12,63 µJ, ce qui limite U_m à **5,02 V au plus**. 5,5 V est donc impossible. De plus, avec
R = r = 10 Ω, l'amplitude serait multipliée par e^(−rT/2L) ≈ 0,73 en une pseudo-période, et non par 5/5,5 = 0,91.
L'auteur traite bien le problème :
- Boss #4 reprend les valeurs de la solution du manuel (comme l'exige la fiche, l. 1517–1518 : « une mission tirée
  de cet exercice doit prendre CES valeurs »). Il le fait dans un énoncé **détaché** du circuit de 2°a–b :
  condensateur « d'abord chargé », bobine « de résistance non nulle », sans E, R ni r. Pris seul, l'énoncé est
  cohérent : 5,5 → 5,0 V en T = 0,63 ms avec L ≈ 10 mH correspond à R ≈ 3 Ω.
  Recalcul : ΔE = ½·10⁻⁶·(25 − 30,25) = −2,625 µJ, puis |ΔE|/T = **4,17 mW**. La clé est juste.
- Les valeurs sont données dans l'énoncé, il n'y a pas de figure à lire. Le doute n° 2 de la fiche est ainsi
  respecté.
- La question de puissance moyenne est un prolongement, et p = dE/dt est au programme. Elle a l'avantage de ne pas
  dupliquer le boss #5 de bac-info, qui demande ΔE avec les mêmes valeurs (voir m1).
- Dans la même série, boss #3 (U_m = 5,56 V pour r = 0) et boss #5 (r = 10 Ω) restent sur le circuit de 2°a–b.
  Aucune question ne combine 5,5 V et r = 10 Ω. Le seul problème de ces deux items est qu'ils rejouent le cours
  (M2).

### 3. Quatre figures reprises de bac-info : elles sont identiques et légitimes

Les figures 1 à 3 (deux voies, 100/500 Ω, régime apériodique) et la figure 5 (énergies du RLC) du cours sont
**identiques octet pour octet** aux figures 0, 1, 2 et 4 de `physique-bac-info/03-…/cours.md`. Elles portent les
données de la manipulation du manuel 223451 : E = 5 V, C = 0,5 µF, L = 1 H, r = 12,5 Ω, R₀ = 100 Ω, puis
500 Ω, 3, 4 et 5 kΩ (fiche l. 1269–1287). Ces données sont identiques d'un manuel à l'autre, et la simulation
les confirme. Sur la figure des énergies, 6,25 µJ est la valeur physique. L'axe 0–0,6 µJ du manuel (doute n° 4)
est écarté à juste titre. Les cinq autres figures et les deux figures d'exercices sont propres au chapitre
(similarité ≤ 0,53). Les quatre figures reprises n'appellent aucun constat. Seul le marquage de la voie Y₂ de la
1ʳᵉ figure est concerné par M1.

### 4. Oscillations entretenues (⛔) : absentes

Aucune occurrence de « entreten », « forcé » (sauf dans une explication du quiz #1, pour dire qu'une période
imposée caractérise des oscillations *forcées, pas libres*, ce qui est légitime), « résonance », « impédance »,
« Fresnel » ou « mécanique ».

## Constats

### MAJOR

**M1 — `cours.md` l. 16 (et `resume.md` puce 1) : avec le schéma du chapitre, la voie Y₂ affiche −R₀·i.**
Le problème est décrit au point 1. Correction : remplacer la 2ᵉ phrase de la l. 16
« La voie Y₂ est branchée aux bornes de R₀ : elle visualise u_R₀ = R₀·i, image de l'intensité. » par :
> La voie Y₂ est branchée au point A, entre la bobine et R₀ : elle affiche u_AM, la tension aux bornes de R₀,
> proportionnelle à l'intensité. Avec l'orientation du schéma du circuit (plus bas), où i entre dans
> l'armature reliée à B, u_AM = −R₀·i ; on trace donc u_R₀ = −u_AM = R₀·i, image de l'intensité.

Dans `resume.md`, puce 1, remplacer « u_R₀ = R₀·i celle de i » par « u_R₀ = R₀·i (l'opposée de u_AM affichée
par la voie Y₂) celle de i ».

**M2 — `exercices/02-boss.json` #3 et #5 (d3) : ils rejouent l'exemple du cours avec les mêmes nombres.**
L'exemple « Deux conditions initiales différentes » (l. 256–258) traite exactement ces données : E = 5,0 V,
R = 90 Ω, L = 10 mH, C = 1,0 µF, d'où **U_m ≈ 5,56 V**, puis u = 0,50 V, d'où **r = 10 Ω**. Les deux questions
de boss se résolvent donc de mémoire. Comme le boss doit garder les valeurs du manuel, c'est l'exemple du
cours qu'il faut re-chiffrer. Remplacer les étapes 3 à 5 de cet exemple par :
> 3. **Courant initial.** Un générateur E = 6,0 V alimente en série un résistor R = 120 Ω et une bobine de
> résistance nulle (L = 20 mH), avec un condensateur C = 0,50 µF en parallèle sur la bobine. En régime
> permanent, la bobine est un fil (u = 0, donc q = 0) et le condensateur un interrupteur ouvert :
> i = E/R = 50 mA. On ouvre l'interrupteur du générateur à t = 0 : q(0) = 0 et i(0) = I₀ = 50 mA.
> 4. Ici ω₀ = 1/√(2,0·10⁻² × 5,0·10⁻⁷) = 1,0·10⁴ rad·s⁻¹. q(0) = Q_m·sin φ = 0 et i(0) = ω₀Q_m·cos φ > 0
> donnent φ = 0 et Q_m = I₀/ω₀ = 5,0 µC, soit une tension d'amplitude U_m = Q_m/C = 10 V. Contrôle par
> l'énergie : ½·L·I₀² = ½·C·U_m² = 25 µJ.
> 5. **Bobine résistive.** Si la bobine a une résistance r, le condensateur en parallèle sur elle est sous la
> tension u = r·I₀ avant l'ouverture, avec I₀ = (E − u)/R. En mesurant u = 0,60 V : I₀ = 5,4/120 = 45 mA et
> r = u/I₀ = u·R/(E − u) ≈ 13 Ω.

(Recalculé : ½·0,020·0,050² = 2,5·10⁻⁵ J = ½·0,50·10⁻⁶·10². 0,60/0,045 = 13,3 Ω.) Les boss #2, #3 et #5 ne
changent pas.

**M3 — `exercices/04-defi.json` #4 (d3) : la réponse est écrite dans le cours.** La propriété « Énergie du
circuit LC » (l. 313) dit « au premier instant où E_C = E_L, chacune vaut E/2 et |u_C| = U_m/√2 ». L'exemple
(l. 304) et le résumé le répètent. La question n'est donc qu'une application numérique (12/√2) placée en d3
dans un défi. Correction, en gardant le même id et le même type numeric :
- prompt : « Dans un circuit LC non amorti, la tension u_C aux bornes du condensateur a pour amplitude
  U_m = 12 V. À un instant où l'énergie magnétique de la bobine vaut 8 fois l'énergie électrique du
  condensateur, quelle est la valeur absolue de u_C, en V ? »
- answerKey : `{ "value": 4.0, "tolerance": 0.05, "unit": "V" }`
- explanation : « E_C + E_L = E et E_L = 8·E_C donnent E_C = E/9 : ½·C·u_C² = (1/9) × ½·C·U_m², donc
  |u_C| = U_m/3 = 12/3 = 4,0 V ✓ (U_m/√8 ≈ 4,24 V prendrait E_C = E/8 en oubliant que E = E_C + E_L ;
  U_m/√2 ≈ 8,49 V est la valeur où E_C = E_L). »
Les rapports 3/4 (sciences-exp boss #6) et 9/25 (math boss #6) des chapitres frères ne sont pas repris.

**M4 — `quiz.json` #6 : deux distracteurs sont absurdes.** « La mémoire supprime l'amortissement pendant la
durée de l'enregistrement » s'élimine à la lecture. « Un oscilloscope ordinaire ne peut pas afficher des
tensions de quelques volts » aussi. Les remplacer par des idées fausses plausibles :
- b → « Un oscilloscope ordinaire ne peut afficher qu'une tension sinusoïdale, or u_C est amortie »
- c → « Seul un oscilloscope à mémoire peut afficher deux voies, u_C et u_R₀, en même temps »
- explication, remplacer les phrases sur b et c par : « Un oscilloscope ordinaire affiche toute tension
  *répétée*, sinusoïdale ou non : c'est le caractère unique du phénomène qui pose problème, pas sa forme.
  L'affichage de deux voies existe aussi sur un oscilloscope ordinaire bicourbe. »

### MINOR

**m1 — `02-boss.json` #4 et `physique-bac-info/03-…/02-boss.json` #5 ont les mêmes données.** Les deux
questions utilisent C = 1,0 µF, 5,5 V puis 5,0 V, 3,15 div à 0,2 ms/div. Bac-info demande ΔE = −2,625 µJ.
Techniques demande ensuite |ΔE|/T = 4,17 mW. Ce n'est pas un simple re-chiffrage, la tâche finale diffère, et
la fiche impose ces valeurs. On peut garder la question telle quelle. Si l'on veut l'éloigner davantage, on peut
demander à la place la fraction d'énergie perdue sur la pseudo-période (2,625/15,125 ≈ 17 %). Ce n'est pas
recommandé, car math boss #1 pose déjà ce cadre.

**m2 — `03-revision.json` #2 est contenu dans `02-boss.json` #6.** Les deux questions viennent de l'ex. 7 du
manuel (T = 4,4 ms). La révision demande la date du 7ᵉ maximum (6 × 4,4 = 26,4 ms), et le boss #6 utilise
exactement ce calcul comme étape (Δt = 26,4 ms, même piège « 7 intervalles »). Correction : dans la révision #2,
demander la date du **5ᵉ minimum**, avec le 1ᵉʳ maximum à t = 0. Valeur : 4,5 × T = 19,8 ms, tolérance 0,1.
Explication : « Le 1ᵉʳ minimum suit le 1ᵉʳ maximum de T/2 ; chaque minimum suivant arrive une pseudo-période
plus tard : t = T/2 + 4T = 4,5 × 4,4 = 19,8 ms ✓ (5T = 22 ms oublierait le décalage d'une demi-période). »

**m3 — `03-revision.json` #4 (ordering) suit l'exemple du cours étape par étape.** L'exemple « Établir
l'équation puis la chiffrer » (l. 116–122) a les mêmes cinq étapes, dans le même ordre, avec les mêmes formules.
C'est acceptable en révision (d2). Pour en faire un exercice, on peut remplacer l'option « Diviser par L » par
« Remplacer q par C·u_C : L·C·d²u_C/dt² + R·C·du_C/dt + u_C = 0 » : l'élève doit alors transposer à u_C, et
l'ordre c, a, e, b, puis cette étape, reste unique.

**m4 — `cours.md` l. 343–344 : l'écart relatif est surestimé.** L = (0,63·10⁻³)²/(4π² × 10⁻⁶) = 10,05 mH. En
arrondissant d'abord à 10,1 mH, le cours trouve « ≈ 1 % », alors que l'écart vaut 0,5 %. Remplacer par :
« … ≈ 10,05 mH. Pour une bobine annoncée de 10 mH, l'écart relatif vaut (10,05 − 10)/10 ≈ 0,5 %. »

**m5 — `cours.md` l. 333–335 : l'oscillogramme reprend le cadre de la figure 2 de l'exercice résolu (C = 1 µF,
0,2 ms/div, 1 V/div, 3,15 div) avec un premier maximum à 6 V au lieu de 5,5 V.** Le cours ne dit pas que ces
valeurs viennent du manuel, mais un élève qui a lu l'exercice résolu peut confondre les deux. Ajouter à la
l. 333 : « (valeurs d'illustration, proches de l'exercice résolu du manuel) ».

**m6 — `cours.md` l. 86 et l. 16 : renvois en avant.** La propriété « Rôle de la résistance » utilise T₀ avant
sa définition (section 🎼). La l. 79 dit bien « vue plus loin », mais pas la l. 86. La l. 16 place B et M avant
le schéma du circuit (section ∑). Ajouter « (définie plus bas) » après T₀ à la l. 86. La correction de M1
annonce déjà le schéma pour la l. 16.

**m7 — `exercices/04-defi.json` #6 : l'explication cite les options par leur lettre.** Les marqueurs « (a) ✓ »,
« (c) ✓ » et « (e) est juste ✓ » désignent des lettres que l'élève ne voit pas, car les options sont mélangées à
l'affichage. Le contenu est aussi décrit, donc l'élève n'est pas induit en erreur. Supprimer « (a) », « (c) »
et remplacer « : (e) est juste ✓ » par « : E_C et E_L ne sont jamais nulles en même temps ✓ ».

## Axes du cours (une ligne par axe)

- **Exhaustivité** : toutes les notions testées sont enseignées. τ = L/R est à la section ∑. La période T/2 de
  E_C est en légende de figure et dans la propriété LC. Les régimes permanents RL et RC à l'ouverture sont dans
  l'exemple « Courant initial ». La valeur moyenne E/2 est à la l. 308. L'écart relatif est dans la méthode de
  la dernière section. Le capteur capacitif est dans la propriété « Période propre ». Tout l'Essentiel du manuel
  (p.91) est couvert en blocs typés. La conclusion contradictoire de la p.82 (« retour plus rapide ») est
  traitée en piège (l. 83), comme le demande la fiche.
- **Clarté** : bonne. Une notion par section, 8 sections pour 8 notions annoncées. Seuls défauts : les renvois
  en avant (m6).
- **Patron de notion** : complet dans les 8 sections (ancre et question, définition, figure et phrase-pont,
  exemple raisonné, piège, propriété avec cas limite, vérifie, retenir).
- **Illustration** : 9 figures, toutes vraies, avec une légende qui dit quoi regarder.
- **Notation et rendu** : pas de LaTeX, pas de `$` en ligne (le seul `$$ … $$` contient de l'Unicode simple),
  pas de `> - `, pas de `>` seul, pas de chiffres arabes-indiens. Tous les SVG ont un viewBox et une encre
  foncée.
- **Résumé** : il reprend les 8 sections, sans rien inventer. Le défaut de signe de M1 y est repris (puce 1).

## Revérification (après les corrections de l'auteur)

Je n'ai revérifié que les points corrigés. Les questions ont été re-résolues à l'aveugle, avant de lire la clé.

- **M1** : corrigé. Le cours (l. 16) dit maintenant que Y₂ est branchée en A, que u_AM = −R₀·i et qu'on trace u_R₀ = −u_AM = R₀·i. C'est cohérent avec le schéma (u_R₀ = u_MA). La puce 1 du résumé est corrigée. L'étape 3 de l'exemple du bilan d'énergie dit « courbe de u_R₀ = R₀·i (tracée à partir de la voie Y₂) ».
- **M2** : corrigé. Nouvel exemple recalculé : I₀ = 6,0/120 = 50 mA ; ω₀ = 1/√(2,0·10⁻² × 5,0·10⁻⁷) = 1,0·10⁴ rad·s⁻¹ ; Q_m = I₀/ω₀ = 5,0 µC ; U_m = 10 V ; ½·L·I₀² = ½·C·U_m² = 25 µJ ; I₀ = 5,4/120 = 45 mA ; r = 0,60/0,045 = 13,3 Ω, donc « ≈ 13 Ω ». Tout est juste. Les boss #3 et #5 ne rejouent plus le cours.
- **M3** : corrigé. Pour le défi #4, avec E_L = 8·E_C, on a E_C = E/9, donc |u_C| = 12/3 = **4,0 V**, et la clé vaut 4.0. Les valeurs des distracteurs dans l'explication (4,24 V et 8,49 V) sont justes. Détail sans effet : l'explication écrit « 4 V », alors que « 4,0 V » serait plus cohérent avec le reste.
- **M4** : corrigé. Pour le quiz #6, la clé reste a. Les distracteurs b et c sont plausibles et réfutés dans l'explication. La clé n'est pas l'option la plus longue (79 caractères, contre 86 et 82).
- **m2** : corrigé. Pour la révision #2, le 5ᵉ minimum tombe à T/2 + 4T = 4,5 × 4,4 = **19,8 ms**, et la clé vaut 19.8. La question ne recoupe plus le boss #6.
- **m3** : corrigé. Pour la révision #4, l'option d (remplacer q par C·u_C, d'où L·C·d²u_C/dt² + R·C·du_C/dt + u_C = 0) est juste. Elle ne peut venir qu'après b, car elle part de l'équation en q avec R. L'ordre c, a, e, b, d est donc unique.
- **m4–m6** : corrigés. Le cours dit maintenant 10,05 mH et 0,5 %, porte la mention « (valeurs d'illustration, proches de l'exercice résolu du manuel) » et ajoute « (définie plus bas) » après T₀ à la l. 86.
- **m7** : corrigé. L'explication du défi #6 ne cite plus aucune lettre.
- **Gates** : `content:qa` donne 0 erreur (seulement l'avertissement de matière « un seul domaine »). `content:tranche --chapters 03` : aucune fuite par la longueur.

**Verdict de revérification : les 4 MAJOR et les MINOR m2 à m7 sont corrigés, sans nouveau défaut. Le chapitre peut partir.** m1 (recoupement avec le boss #5 de bac-info) reste en l'état, comme le rapport le recommandait.
