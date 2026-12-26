# Audit indépendant — 01-suites-reelles

Méthode : 33 questions (5 quiz + 28) extraites sans clé ni explication, résolues à la main, puis contrôlées par script (fractions, sympy) ; comparaison aux clés ensuite. Algorithmes et formules de tableur exécutés en Python. Sept figures rendues en PNG et regardées. Numéros 1-based.

**Clés : 33/33 justes, une seule option juste partout.** Étiquettes : les 10 de `coursePitfalls` sont chacune portées par un distracteur qui produit l'erreur ; deux emplois particuliers sont à retirer (m1, m2).

## BLOCKER

**B1. `cours.md`, section « Suite arithmétique », situation.** Une dette de 5 dinars donne un solde de départ −5, puis −3,5. Le texte annonce −1 ; 0,5 ; 2, comme la figure et l'exemple (u₀ = −1).
- ancien : `Sami a déjà 5 dinars de dettes envers sa tirelire puis y glisse 1,5 dinar chaque semaine : son solde vaut −1, puis 0,5, puis 2.`
- nouveau : `Sami doit 1 dinar à sa tirelire, puis y glisse 1,5 dinar chaque semaine : son solde vaut −1, puis 0,5, puis 2.`

## MAJOR

**M1. Renvoi par rang dans trois explications** (« la dernière écriture »). Les options sont mélangées à l'affichage : la phrase désigne alors une autre option. Deux de ces phrases décrivent aussi une erreur qui n'est pas celle du distracteur.
- `quiz.json` n° 4. ancien : `et la dernière écriture oublie le premier terme 5.` → nouveau : `et (1 − 2⁸)/(1 − 2) oublie le premier terme 5.`
- `02-boss.json` n° 5 (4 + 6 × (1/3)ⁿ vient de α = 4, donc v₀ = 10 − 4 = 6 ; rien n'est « échangé »). ancien : `la dernière écriture échange α et v₀.` → nouveau : `4 + 6 × (1/3)ⁿ prend b = 4 pour α, d'où v₀ = 10 − 4 = 6.`
- `04-defi.json` n° 7 (sans la constante on aurait 2 − (1/2)ⁿ ; 6 − (1/2)ⁿ compte 4 une seule fois). ancien : `4n compte n termes au lieu de n + 1 ; la dernière écriture oublie la partie constante.` → nouveau : `4n + 2 − (1/2)ⁿ compte 4 seulement n fois au lieu de n + 1 ; 6 − (1/2)ⁿ ne le compte qu'une fois ; 4n + 6 − (1/2)ⁿ⁺¹ se trompe d'un rang dans la partie géométrique.`

**M2. `04-defi.json` n° 6 : quasi-doublon** de `math-3eme-sec-math/09-suites-reelles/02-boss.json` n° 5 (bassin : perte de 20 %, apport fixe, premier passage sous un seuil ; même raison 0,8, même tâche). Remplacer par un sens inverse :
- énoncé : `Une ville compte 25 000 habitants. Chaque année, 20 % des habitants partent et d nouveaux s'installent : pₙ₊₁ = 0,8pₙ + d. On choisit d pour que la population tende vers 18 000.\nCalcule la population au bout de 2 ans.`
- `answerKey` : `{"value": 11}` → `{"value": 22480}`
- explication : `La limite α vérifie α = 0,8α + d, donc d = 0,2 × 18 000 = 3600. Alors p₁ = 0,8 × 25 000 + 3600 = 23 600 et p₂ = 0,8 × 23 600 + 3600 = 22 480.`

**M3. `cours.md` : uₙ = Sₙ − Sₙ₋₁ n'est enseigné nulle part**, alors que `02-boss.json` n° 2 l'exige. Ajouter dans la section « Somme de termes d'une suite arithmétique », à la fin de la seconde `::: propriete` :
- ancien : `Cas limite : pour n = p la somme se réduit à uₚ, et la formule donne bien 1 × 2uₚ/2.`
- nouveau : le même texte, puis une ligne vide et `Retrouver un terme à partir des sommes : si Sₙ = u₁ + u₂ + … + uₙ, alors uₙ = Sₙ − Sₙ₋₁ pour n ≥ 2, car seul uₙ distingue les deux sommes.`

## MINOR

**m1. `04-defi.json` n° 4, option « 1/2 »** : l'erreur est de donner la raison a pour la limite, pas de mal lire la limite de qⁿ. Retirer `"misconceptionTag": "math.suite.limite-q-puissance-n"` (l'étiquette reste portée ailleurs).

**m2. `quiz.json` n° 2** : la tâche est celle de `math-2eme-sec-sciences-info/10-suites-arithmetiques/02-boss.json` n° 1 (Uₚ et r donnés, avancer jusqu'à U₁₀) ; de plus « 37 » se trompe de 4 rangs, pas d'un, contrairement au libellé de `decalage-du-rang`. Remplacer par un recul :
- énoncé : `Une suite arithmétique de raison −3 vérifie u₉ = 5.\nQue vaut u₂ ?`
- options : a `26` (clé) ; b `−16` (sans étiquette) ; c `23` (`math.suite.decalage-du-rang`) ; d `−1`
- explication : `u₂ = u₉ + (2 − 9) × (−3) = 5 + 21 = 26. −16 ajoute 7 fois la raison au lieu de reculer ; 23 ne compte que 6 pas ; −1 prend u₉ pour u₀.`

**m3. `01-pratique.json` n° 2** : même tâche que le `::: verifie` « un saut de trois rangs » du cours et que `11-suites-geometriques/01-pratique.json` n° 6. Remplacer par le sens inverse : énoncé `Une suite géométrique de raison −3 vérifie u₅ = −135.\nCalcule u₂.` ; valeur `-135` → `5` ; explication `De u₂ à u₅ il y a 3 pas : −135 = (−3)³ × u₂ = −27u₂, donc u₂ = 5.`

**m4. `02-boss.json` n° 1** : même tâche que le `::: verifie` « deux termes connus » (deux termes, trouver r puis u₀). ancien : `Calcule son premier terme u₀.` → nouveau : `Pour quel entier n a-t-on uₙ = −63 ?` ; valeur `37` → `25` ; explication : `De u₅ à u₁₂ il y a 7 pas : −11 = 17 + 7r, donc r = −4. Puis uₙ = 17 − 4(n − 5) = 37 − 4n, et 37 − 4n = −63 donne n = 25.`

**m5. `02-boss.json` n° 4** : même équation 6q² − 13q + 6 = 0 et même réponse 2/3 que l'exercice 6 du manuel. Changer les données : `= 38` → `= 37` (u₀u₂ = 144 inchangé) ; options a `3/4` (clé), b `4/3`, c `2/3`, d `1/4` ; explication : `u₀u₂ = u₁², donc u₁ = 12. Alors 12/q + 12 + 12q = 37, soit 12q² − 25q + 12 = 0 : q = 3/4 ou q = 4/3. La condition u₀ > u₁, avec des termes positifs, impose q < 1, donc q = 3/4 (u₀ = 16, u₂ = 9).`

**m6. `quiz.json` n° 3 et `03-revision.json` n° 1** posent la même question (« limite 0 ? »). Changer le quiz : énoncé `Laquelle de ces suites n'admet pas de limite ?` ; options a `uₙ = 1,2ⁿ` (étiquette gardée), b `uₙ = (−0,7)ⁿ` (étiquette gardée), c `uₙ = 0,7ⁿ` (sans étiquette), d `uₙ = (−1,2)ⁿ` (clé) ; explication : `Une suite (qⁿ) n'a pas de limite si q ≤ −1, ce qui est le cas de q = −1,2. 1,2ⁿ tend vers +∞ (q > 1) ; (−0,7)ⁿ et 0,7ⁿ tendent vers 0 (−1 < q < 1).`

**m7. `03-revision.json` n° 7** : 418/999 est inférieur à 1 alors que d dépasse 4 : distracteur absurde. Option d `418/999` → `21/5` (raison 1/10 au lieu de 1/100 : 4 + 0,18/0,9 = 4,2). Explication, ancien : `418/99 et 418/999 changent le dénominateur de la période.` → nouveau : `418/99 = 4,18/0,99 prend 4,18 pour premier terme au lieu de 0,18 ; 21/5 prend 1/10 pour raison au lieu de 1/100.`

**m8. `04-defi.json` n° 5** : « formée des deux segments » alors que les formules valent pour tout x ≤ 1 et tout x ≥ 1. ancien : `f est la fonction dont la courbe est formée des deux segments, avec` → nouveau : `f est la fonction définie sur IR, tracée en partie ci-dessous, avec`. Explication, ancien : `L'exposant n oublie que la géométrie commence au rang 2.` → nouveau : `3 − (−1/2)ⁿ oublie que la suite géométrique part du rang 2 ; 3 + (−1/2)ⁿ⁻² se trompe sur le signe de v₂ ; 3 − (1/2)ⁿ⁻² perd le signe de la raison.`

**m9. Figures** (toutes vraies, légendes conformes, aucune fuite) : défi n° 5, l'étiquette « (9 ; 0) » est traversée par la courbe : la descendre sous l'axe (y ≈ 160 au lieu de 131,3) ; cours, figure 4 (5 × (−0,7)ⁿ), les graduations 5 et 7 sont cachées par les points : placer les nombres 1, 3, 5, 7 au-dessus de l'axe ; cours, figure 5, le « 3 » de l'axe des ordonnées est barré par D : le décaler ou l'ôter.

**m10. `cours.md`, première situation** : 8/3 de pièce n'a pas de sens. ancien : `Un jeu distribue 8 pièces à partager entre les joueurs : 8 pour l'hôte seul, 4 chacun avec un invité, puis 8/3 avec deux invités.` → nouveau : `Un hôte partage 8 litres de jus à parts égales : 8 litres pour lui seul, 4 chacun avec un invité, puis 8/3 chacun avec deux invités.`

**m11. Libellé hors chapitre (registre, pour l'orchestrateur)** : `math.suite.raison-sans-premier-terme`, porté par `01-pratique.json` n° 6, affiche à l'élève « une raison négative empêche la monotonie », mot absent du manuel. L'étiquette décrit bien l'erreur ; le libellé est partagé avec d'autres niveaux. À arbitrer, sans action dans le chapitre.

## Contrôles sans défaut

- Cours : autres exemples, tableaux, pièges et `::: verifie` refaits, justes (59, 120, 155, −24, 1092, 10, 1562, 6 + 5 × 0,5ⁿ, 1 + 2ⁿ⁺¹, 2382,03, 3/11). Le cas a = 0 est corrigé par rapport au manuel (« à partir du rang 1 »). Résumé conforme au cours.
- Algorithme du cours : donne c₃ = 2382,03 et S = c₁ + c₂ + c₃ = 6749,23. Programme de révision n° 3 : 128. Formule `=3/8*B2-1/2` recopiée : 2 ; 0,25 ; −0,40625 ; … vers −0,8, conforme à la suite. `=1,06*B2` conforme.
- Termes interdits (monotone, converge, diverge, adjacentes, encadrement, ∑, raisonnement par récurrence) : aucun dans le chapitre ; seule « relation de récurrence » apparaît, terme du manuel.
- `math-bac-info/01` et le chapitre 12 : aucun quasi-doublon (thèmes voisins, tâches différentes).
- `content:tranche` : clé strictement la plus longue 0/22 ; positions a 6, b 6, c 5, d 5.
- Non vérifié : `content:check`, `qa:strict` et `figures:check` n'ont pas été relancés.

## Bilan

33 questions re-résolues ; 1 BLOCKER, 3 MAJOR, 11 MINOR.

**Verdict : à corriger avant livraison** (B1 et M1 à M3 obligatoires). Contre-vérification à faire sur les questions réécrites. Les réponses des remplacements proposés ont été calculées par script.

## Contre-vérification

Périmètre : commit 5530d7830, endroits modifiés seulement. Les 11 questions demandées et `03-revision` n° 7 ont été recalculées par script à partir des énoncés. Limite : je connaissais déjà la plupart des réponses, car ces remplacements viennent de mon rapport ; ce n'est donc pas une vraie relecture à l'aveugle.

**Clés : 12/12 justes et uniques.** quiz n° 2 → 26 ; n° 3 → (−1,2)ⁿ ; n° 4 → 5 × (1 − 2⁸)/(1 − 2) ; pratique n° 2 → 5 ; boss n° 1 → 25 ; n° 2 → 45 ; n° 4 → 3/4 ; n° 5 → 6 + 4 × (1/3)ⁿ ; défi n° 5 → 3 − (−1/2)ⁿ⁻² ; n° 6 → 22 480 ; n° 7 → 4n + 6 − (1/2)ⁿ ; révision n° 7 → 46/11. Chaque erreur citée redonne son distracteur.

- **B1, M1, M3 : corrigés.** Relation uₙ = Sₙ − Sₙ₋₁ juste avec ses conditions : n ≥ 1 et u₀ = S₀ si la somme part de u₀ ; n ≥ 2 et u₁ = S₁ si elle part de u₁. Résumé conforme.
- **m1 à m10 : corrigés.** Les trois figures retouchées, rendues et regardées, sont lisibles et vraies.
- **m11 : appliqué.** Étiquette absente du chapitre ; les 9 restantes de `coursePitfalls` sont toutes portées.
- **M2 : corrigé, mais un nouveau quasi-doublon apparaît (MAJOR, erreur de ma part).** Le remplacement que j'avais proposé reprend la tâche de `math-3eme-sec-math/09-suites-reelles/03-revision.json` n° 6 (u₀ et a donnés, b fixé par α, calculer u₂). Ce que j'avais écrit ci-dessus ne l'avait pas vu. Nouveau texte pour `04-defi.json` n° 6 :
  - énoncé : `Une ville compte 25 000 habitants. Chaque année, 20 % des habitants partent et d nouveaux s'installent : pₙ₊₁ = 0,8pₙ + d. Au bout de 3 ans, elle compte 20 120 habitants.\nCalcule d.`
  - valeur : `22480` → `3000`
  - explication : `p₁ = 20 000 + d ; p₂ = 0,8p₁ + d = 16 000 + 1,8d ; p₃ = 0,8p₂ + d = 12 800 + 2,44d. L'égalité 12 800 + 2,44d = 20 120 donne d = 7320/2,44 = 3000. On écrit 3000 dans la case.`
- **MINOR**, `cours.md`, ajout de M3. ancien : `la différence vaut pour n ≥ 2 et u₁ = S₁.` → nouveau : `cette relation est vraie pour n ≥ 2, et u₁ = S₁.`

Gates relancés : `content:check`, `figures:check` et `content:tranche` verts (clé la plus longue 0/22) ; `qa:strict` **non passé** : il s'arrête sur `content/misconceptions.json`, qui porte des marqueurs de conflit de fusion non résolus (lignes 25379, 25642 et 25857, constatés à 12:37 UTC). Ce fichier est hors du chapitre et n'a pas été touché ; à relancer une fois la fusion terminée.

**Verdict : non publiable en l'état ; publiable dès que `04-defi` n° 6 est remplacé par le texte ci-dessus et que `qa:strict` est vert.** Réponse 3000 calculée par script (25 000 → 23 000 → 21 400 → 20 120). Reste : 0 BLOCKER, 1 MAJOR, 1 MINOR.

**Suite donnée (orchestrateur, 2026-12-26)** : les deux textes ci-dessus sont appliqués tels quels ; calcul refait (25 000 → 23 000 → 21 400 → 20 120). `qa:strict` relancé sur l'arbre de livraison, voir la PR.
