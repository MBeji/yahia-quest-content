# AUDIT-04 — 04-association-resistors-loi-joule (T4, p.55–68)

**0 BLOCKER · 8 MAJOR · 10 MINOR. Clés fausses : 0/29.** Verdict : publiable après application des MAJOR.

Les 29 questions ont été résolues sans voir les clés, puis comparées : toutes concordent. Calculs du cours, des `::: verifie` et des explications refaits : justes. Clé strictement la plus longue 0/15 ; positions a3 b4 c5 d3. Les 10 figures ont été rendues et regardées. `content:check`, `qa:strict`, `content:tranche` et `check-figures` : aucune erreur sur ce chapitre.
Les remplacements ci-dessous gardent la position de la clé, n'en font jamais la plus longue et ne dépassent pas la difficulté 3. Ils n'ont pas été passés aux gates (chapitre non modifié) : les relancer après application.

## Points signalés par l'auteur
| Point | Décision |
| --- | --- |
| ΔR = plus grand écart à la moyenne | **Accepté comme convention**, à annoncer comme telle dans le cours (m1). La révision n° 5 l'énonce déjà : rien à y changer. |
| Diviseur de tension | **À garder** : il est dans les bornes INCLUS (exercice 11) et se déduit de la série. Seule la révision n° 1 est à refaire (M7). |
| Révision n° 4 | **À remplacer** (M5) : la propriété du cours avec 2 kΩ au lieu de 1 kΩ. |
| Boss n° 2 | **À remplacer** (M4) : le piège « le plus grand résistor chauffe toujours le plus » donne la réponse. |
| Boss n° 6 | **Une seule réponse** : 66,7 ; 330 ; 124,5 ; **150** Ω. |
| Pratique n° 6 | **Une seule réponse** : 60 ; 750 ; 62,5 ; **250** Ω. |

## MAJOR
**M1 — quiz n° 1 : a et d sont synonymes** (« un point commun » = « même courant sous une tension choisie »).
- d → « ils supportent la même tension maximale », sans étiquette.
- Explication → « Deux dipôles équivalents sont traversés par la même intensité quelle que soit la tension : leurs caractéristiques sont identiques. Un seul point commun ne suffit pas, en série tous les dipôles partagent déjà la même intensité, et la tension maximale supportée ne dit rien du courant qui passe. »

**M2 — la notation « // » est employée sans être enseignée** (quiz n° 5, options a, b, c ; explications des boss n° 1 et n° 4). C'est la notation du manuel, R(R1//R2) : l'enseigner.
- Cours, propriété « Association en parallèle », ajouter à la fin : « On note R<sub>1</sub> // R<sub>2</sub> le groupement de R<sub>1</sub> et R<sub>2</sub> en parallèle. »
- `resume.md`, puce Parallèle, ajouter à la fin : « ; notation R1 // R2 ».

**M3 — 01-pratique n° 2 : la réponse est écrite dans le cours** (association mixte, étape 4 : « 30 × 60 / 90 = 20 Ω »).
- Énoncé → « On branche entre les deux mêmes points trois résistors de 20 Ω, 30 Ω et 60 Ω. Quelle résistance unique les remplace, en ohm ? »
- Valeur **10** Ω, difficulté 1.
- Explication → « 1/R = 1/20 + 1/30 + 1/60 = 3/60 + 2/60 + 1/60 = 6/60, donc R = 10 Ω, inférieure à 20 Ω. »

**M4 — 02-boss n° 2 : rappel du piège du cours.** Remplacer :
- Énoncé → « Trois résistors identiques : R1 est en série avec l'association en parallèle de R2 et R3. R1 dissipe 8 W. Quelle puissance dissipe R2 ? »
- a « 4 W » (`phys.ohm.puissance-carre-oublie`) · **b « 2 W »** · c « 8 W » (`phys.assoc.tension-intensite-mal-reparties`) · d « 16 W » (sans étiquette). Difficulté 3.
- Explication → « R2 et R3 sont identiques : le courant I de R1 se partage en deux moitiés. Avec 𝒫 = R·I², une intensité deux fois plus petite donne une puissance quatre fois plus petite : 8 / 4 = 2 W. Répondre 4 W oublie le carré. »

**M5 — 03-revision n° 4 : rejoue la propriété « En série ou en parallèle ».** Remplacer :
- Énoncé → « Un résistor de 100 Ω à 10 % est en série avec un résistor de 400 Ω à 5 %. Quelle est l'incertitude relative de l'association ? »
- a « 15 % » (`phys.assoc.tolerances-additionnees`) · **b « 6 % »** · c « 7,5 % » · d « 5 % » (c, d sans étiquette). Difficulté 2.
- Explication → « Les écarts en ohm s'ajoutent en série : 10 % de 100 Ω font 10 Ω, 5 % de 400 Ω font 20 Ω, soit 30 Ω pour 500 Ω. 30 / 500 = 6 %. Ni la somme (15 %) ni la moyenne (7,5 %) des tolérances ne convient. »
- Contrôle : de 90 + 380 = 470 Ω à 110 + 420 = 530 Ω, soit 500 ± 30 Ω. Appui dans le cours : piège « les écarts en ohm s'ajoutent en série ».

**M6 — 03-revision n° 6 : rejoue l'exemple « Comparer deux dipôles point par point »** (mêmes noms X et Y), et la clé est la seule option « Non équivalents ». Remplacer :
- Énoncé → « On relève pour un dipôle D (tension ; intensité) : (2 V ; 10 mA), (4 V ; 20 mA), (6 V ; 26 mA), (8 V ; 30 mA). D'après ces mesures, un résistor de 200 Ω peut-il remplacer D ? »
- a « Oui, quelle que soit la tension » (`phys.assoc.equivalence-un-seul-point`) · b « Oui, seulement au-delà de 6 V » · **c « Oui, seulement jusqu'à 4 V »** · d « Non, sous aucune tension » (b, d sans étiquette). Difficulté 2.
- Explication → « Le résistor de 200 Ω laisse passer 10, 20, 30 et 40 mA sous 2, 4, 6 et 8 V. Les points coïncident à 2 V et 4 V, puis s'écartent : l'équivalence n'est valable que sur ce petit intervalle. »
- Appui dans le cours : piège « l'équivalence peut n'être qu'approximative sur un petit intervalle ».

**M7 — 03-revision n° 1 : rejoue l'exemple « Le diviseur de tension ».** Poser le problème inverse :
- Énoncé → « Un résistor R1 = 100 Ω est en série avec un résistor R2 inconnu, sous 12 V. La tension aux bornes de R1 vaut 3,0 V. Calculer R2, en ohm. »
- Valeur **300** Ω, difficulté 2.
- Explication → « I = 3,0 / 100 = 0,030 A. La tension aux bornes de R2 vaut 12 − 3,0 = 9,0 V, donc R2 = 9,0 / 0,030 = 300 Ω. »

**M8 — 01-pratique n° 5 : rejoue le `::: verifie` « 10 Ω pendant une minute ».** Inverser :
- Énoncé → « Un résistor parcouru pendant 2 min par un courant de 0,50 A dégage 600 J. Calculer sa résistance, en ohm. »
- Valeur **20** Ω, difficulté 2.
- Explication → « Δt = 120 s et R = E<sub>th</sub> / (I²·Δt) = 600 / (0,25 × 120) = 600 / 30 = 20 Ω. »

## MINOR
- **m1 — cours, « Écrire une mesure »** : ΔR n'est pas défini. Après « où ΔR est l'**incertitude** », ajouter : « ; ici, on convient de prendre pour ΔR le plus grand écart à la moyenne (d'autres conventions existent) ».
- **m2 — cours, situation de départ sans réponse** : la guirlande et le lustre ne sont jamais repris. Après le paragraphe « Intérêt : … galvanomètre. », ajouter un paragraphe : « Et nos lampes ? Dans une guirlande classique, elles sont en série : une lampe grillée coupe le seul chemin du courant, tout s'éteint. Dans le lustre, elles sont en parallèle : les autres restent allumées. »
- **m3 — quiz n° 4 : le piège du cours donne la réponse** (« doubler I multiplie l'énergie par quatre »). Énoncé → « Dans un résistor, on divise l'intensité par 2 et on double la durée. L'énergie dégagée par effet Joule… » ; a « est multipliée par 2 » · b « est divisée par 4 » · c « ne change pas » (`phys.ohm.puissance-carre-oublie`) · **d « est divisée par 2 »** ; a, b sans étiquette. Explication → « E<sub>th</sub> = R·I²·Δt : le carré de l'intensité est divisé par 4 et la durée est doublée, donc l'énergie est divisée par 2. Oublier le carré ferait croire qu'elle ne change pas. »
- **m4 — figure « association en parallèle »** : la flèche U<sub>AB</sub> touche le nœud B et passe pour un fil. `M300 110 L146 110` → `M286 110 L158 110` ; `M146 110 L155 105.5 L155 114.5 Z` → `M154 110 L163 105.5 L163 114.5 Z` (rendu vérifié).
- **m5 — figure des trois droites (67, 33, 22 Ω)** : l'axe I n'a aucune valeur alors que la légende en cite trois. `viewBox="0 0 348 236"` → `viewBox="0 0 348 250"`, et avant `</svg>` ajouter trois textes au style des autres étiquettes (`y="242"`, `font-size="11"`, `text-anchor="middle"`) : `x="120"` « 0,045 », `x="198.5"` « 0,091 », `x="274.7"` « 0,136 » (rendu vérifié).
- **m6 — figure de l'association mixte** : la lettre B chevauche le fil. `<text x="320" y="134"` → `<text x="330" y="134"` (rendu vérifié).
- **m7 — cours, valeurs normalisées** : la liste citée (10, 15, 22, 33, 47, 68) ne contient pas le 18 utilisé juste après. → « (10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82 à chaque décade, pour l'une d'elles) ».
- **m8 — cours, données absentes de la fiche et non annoncées** : ajouter « (valeurs d'illustration) » dans les `::: verifie` 50 mA / 5 V, boîte 2-4-7, 12 Ω et 36 Ω, 20 Ω et 40 Ω, 24 Ω sous 12 V, 10 Ω / 2,0 A, 470 Ω à 10 %.
- **m9 — 04-defi n° 3** : « Deux résistances identiques » → « Deux résistors identiques » (le composant), « branchées » → « branchés », « montées » → « montés », « dégagent » inchangé.
- **m10 — 04-defi n° 6, explication confuse** → « Avec R commune : les trois en parallèle donnent R/3 ; deux en série (2R), en parallèle avec le troisième, 2R/3 ; deux en parallèle (R/2), en série avec le troisième, 1,5R ; les trois en série, 3R. »

## Doublons et fidélité
- Chapitres 01 à 03 et `physique-1ere-sec` : aucun énoncé identique ou re-chiffré. Pratique n° 3 et n° 4 reprennent une règle vue en 1ʳᵉ (`03-intensite-courant`, quiz n° 3) avec une autre question : à garder. Défi n° 4 et n° 5 prolongent `03/04-defi` n° 3 à deux résistors : à garder. `physique-3eme-sec-info/13` (seul chapitre de 3ᵉ comparé) : pas de doublon.
- Boss n° 1, n° 3, n° 6 et défi n° 3 sont proches des exercices 7, 2, 12-b et 3 du manuel officiel, source citée : permis. Boss n° 3 précise « en série », ce qui lève l'ambiguïté du manuel.
- Aucune notion ⛔, aucun `[sic]` repris ; le fusible est bien renvoyé au chapitre 1.

## Contre-vérification (corrections appliquées, avant commit)
**0 BLOCKER · 0 MAJOR restant · 1 MINOR neuf. Clés fausses : 0/29.** Verdict : publiable.
- **Fidélité** : les 8 MAJOR et les 10 MINOR sont appliqués. Trois écarts, acceptés : M7 reformulé, question de M8 placée en 6ᵉ position de 01-pratique (l'ancienne n° 6 devient n° 5), m7 réécrit (« répétées à chaque décade »), exact.
- **Questions neuves re-résolues** : quiz n° 1 (b), n° 4 (d) ; pratique n° 2 (10 Ω), n° 6 (20 Ω) ; boss n° 2 (b) ; révision n° 1 (300 Ω), n° 4 (b), n° 6 (c). Clés et explications concordent.
- **MINOR neuf, 03-revision n° 1** : « un montage série » ne dit pas qu'il n'y a que deux résistors ; seul « le second » le laisse entendre. Début de l'énoncé → « Dans un montage de deux résistors en série alimenté en 12 V, un voltmètre lit… », le reste inchangé.
- **Figures** : les trois retouches (m4, m5, m6) ont été rendues dans leur état final et regardées.
- **Gates relancés** : `content:check`, `qa:strict` (0 erreur, aucun avertissement sur ce chapitre), `content:tranche` (clé la plus longue 0/15 ; a3 b4 c5 d3 ; 0 paire proche), `check-figures` et `prettier` verts.
