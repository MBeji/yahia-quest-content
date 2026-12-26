# Audit — 11-logique-mathematique (`math-3eme-sec-info`)

Méthode : 36 questions résolues sans la clé (tables de vérité, ensembles et bornes par script python ; les questions de vocabulaire et les deux énigmes à la main), puis comparées. Cours, résumé et `::: verifie` refaits. 5 figures rendues en PNG et regardées.

**Clés : 36 sur 36 conformes, une seule option juste à chaque fois.**

## BLOCKER

Aucun.

## MAJOR

**M1. `exercices/03-revision.json` n° 2 — explication fausse.** Elle dit que « les autres ne nient pas correctement les deux parties ». Or « x² = 25 ⇒ x = 5 » les nie correctement : son défaut est de ne pas les échanger.
- ancien : `La formule x ≠ 5 ⇒ x² ≠ 25 est la réciproque (fausse : x = −5) ; les autres ne nient pas correctement les deux parties.`
- nouveau : `La formule x ≠ 5 ⇒ x² ≠ 25 est la réciproque (fausse : x = −5). « x² = 25 ⇒ x = 5 » nie les deux parties sans les échanger. « x = 5 ⇒ x² ≠ 25 » les échange, mais oublie de nier x² ≠ 25.`

**M2. `exercices/04-defi.json` n° 8 — accord faux et règle du jeu absente.** Les options disent « la noire », « la blanche » pour un chapeau (masculin). L'énoncé ne dit pas que celui qui sait doit parler : sans cette règle, le silence de B ne prouve rien.
- énoncé, ancien : `chacun voit celui de l'autre. A voit`
- énoncé, nouveau : `chacun voit celui de l'autre et doit parler dès qu'il connaît la couleur du sien. A voit`
- options : a `Si A portait le noir, B parlerait` ; b `Si B se taisait, A porterait le blanc` ; c (clé) `Si A portait le blanc, B parlerait` ; d `Si B parlait, A porterait le noir`
- L'explication est déjà au masculin : rien à y changer.

**M3. `exercices/01-pratique.json` n° 3 — deux distracteurs équivalents.** « r = non p ∨ q » et « r = p ⇒ q » ont la même valeur (définition du cours) : l'élève les élimine ensemble.
- option c, ancien : `r = non p ∨ q` ; nouveau : `r = p ⇔ q`
- explication, ancien : `non p ∨ q et p ⇒ q donneraient` ; nouveau : `p ⇒ q et p ⇔ q donneraient`

**M4. `exercices/03-revision.json` n° 3 — deux distracteurs presque identiques.** « Il n'est pas rapide ou pas précis » et « Il est lent ou imprécis » disent la même chose, et l'explication ne traite pas le second.
- option c, ancien : `Il est lent ou imprécis` ; nouveau : `Il est à la fois rapide et précis`
- explication, ajouter à la fin : ` « À la fois rapide et précis » remplace le « ou » par « et » sans rien nier.`

**M5. `cours.md` — vocabulaire testé, jamais enseigné.** « en extension » (`01-pratique` n° 2), « en compréhension » (`04-defi` n° 5) et « connecteur » (`01-pratique` n° 5) sont des termes officiels de la fiche. Le cours ne définit aucun des trois ; « connecteur » n'y figure que dans le titre d'un piège.
- section « La négation et le complémentaire », dans la définition, ancien : `Dans un ensemble E, si A = {x ∈ E ; p(x)}, le **complémentaire** de A est A̅ = {x ∈ E ; non p(x)}.`
- nouveau : `Écrire A = {x ∈ E ; p(x)}, c'est définir A **en compréhension** ; donner la liste de ses éléments, c'est le définir **en extension**.` puis une ligne vide, puis `Le **complémentaire** de A dans E est A̅ = {x ∈ E ; non p(x)}.`
- section « Conjonction et disjonction », en tête de la définition, ajouter : `Un **connecteur logique** associe à deux propositions une troisième proposition.` puis une ligne vide.

**M6. Trois figures — lettre I coupée en haut.** Le repère « I » est à y = 8 (corps 13) : sa moitié haute sort du cadre. Constaté sur le rendu : `cours.md` (figure série et dérivation, montage 2), `01-pratique` n° 3, `02-boss` n° 1. Le nom de l'interrupteur est illisible.
- `cours.md`, ancien : `viewBox="0 0 520 200"` ; nouveau : `viewBox="0 -8 520 208"`
- `01-pratique` n° 3, ancien : `viewBox=\"0 0 260 185\"` ; nouveau : `viewBox=\"0 -8 260 193\"`
- `02-boss` n° 1, ancien : `viewBox=\"0 0 320 185\"` ; nouveau : `viewBox=\"0 -8 320 193\"`

## MINOR

**m1. `exercices/03-revision.json` n° 5 — comptage non enseigné.** Le cours donne 1_A + 1_B − 1_A × 1_B, jamais le nombre d'éléments d'une réunion. Dans le `::: propriete` de la section « La fonction caractéristique », ajouter à la fin : ` Pour compter les éléments de A ∪ B, on ajoute de même ceux de A et ceux de B, puis on retire ceux de A ∩ B, comptés deux fois.`

**m2. `exercices/03-revision.json` n° 6 — p(n) et q(n) absents de l'énoncé.** Explication, ancien : `l'implication p(n) ⇒ q(n) est vraie` ; nouveau : `l'implication « n multiple de 6 ⇒ n multiple de 3 » est vraie`.

**m3. `exercices/04-defi.json` n° 6 — raison inexacte.** {1 ; 3 ; 5 ; 7} n'agrandit pas l'intersection, il la remplace par {1 ; 3}. Ancien : `ce qui agrandirait l'intersection.` ; nouveau : `qui seraient alors dans l'intersection.`

**m4. `cours.md`, fonction caractéristique — « négation de 1_A ».** On nie une proposition, pas une fonction. Ancien : `La colonne du produit est celle de ∧, la colonne suivante celle de ∨, la dernière celle de la négation de 1_A.` ; nouveau : `Avec p : « x ∈ A » et q : « x ∈ B », la colonne du produit est celle de p ∧ q, la suivante celle de p ∨ q, la dernière celle de non p.`

**m5. `cours.md`, implication, exemple, étape 4 — la contraposée change de proposition.** q est « tu reçois un clavier ». Ancien : `« si tu n'as pas de clavier, tu n'as pas eu la moyenne »` ; nouveau : `« si tu ne reçois pas de clavier, tu n'as pas la moyenne »`.

**m6. `cours.md`, fonction caractéristique — accolades affichées telles quelles.** Le moteur ne rend pas les indices : l'élève lit « 1_{A∩B} ». Remplacer partout `1_{A∩B}` par `1_(A∩B)` et `1_{A∪B}` par `1_(A∪B)` (6 occurrences dans `cours.md`).

**m7. `exercices/01-pratique.json` n° 7 — reprend l'exemple du cours.** Même tâche et même contexte (« au plus 30 lignes » devient « au plus 50 lignes »). Changer au moins le sens : énoncé `Quelle est la négation de « La classe compte au moins 20 élèves » ?` ; a `La classe compte au plus 20 élèves` ; b `La classe compte au moins 21 élèves` ; c (clé) `La classe compte au plus 19 élèves` ; d `La classe compte exactement 20 élèves` ; explication `« Au moins 20 » signifie n ≥ 20 ; sa négation est n < 20, c'est-à-dire n ≤ 19 puisque n est entier. « Au plus 20 » laisserait n = 20 vérifier la proposition et sa négation ; « au moins 21 » et « exactement 20 » décrivent des effectifs qui vérifient la proposition.`

## Contrôlé, rien à signaler

- Tables du cours, 8 réponses de `::: verifie`, exemples, contre-exemples (x = −3, x = −2, âge 20) et code Pascal : justes.
- Figures : arbre, montages et zones de Morgan conformes à leur légende ; aucune ne donne la clé.
- Bornes ⛔ respectées (ni quantificateur, ni « ou exclusif », ni absurde). Résumé cohérent avec le cours.
- Difficulté non décroissante dans chaque fichier. Pas de renvoi par lettre ou par rang.
- Doublons avec les autres chapitres du sujet : non contrôlables, le chapitre 11 est le seul présent.
- Étiquette `math.num.intervalle-borne-mal-incluse` : déjà connue de l'orchestrateur, non relevée.

## Verdict

36 questions re-résolues, 36 clés justes. 0 BLOCKER, 6 MAJOR, 7 MINOR. **À corriger (M1 à M6) avant publication**, puis contre-vérification des points modifiés.

## Contre-vérification (2026-12-26)

Périmètre : le commit `fa5ea47bf` (« ch.11 corrigé après audit ») comparé à son parent, soit les seuls endroits modifiés. Le `git diff` du mandat était vide, les corrections étant déjà commitées.

- **M1 à M6 : appliqués et justes.** Les 3 figures ont été rendues de nouveau : la lettre I est entière partout.
- **m1 à m7 : appliqués et justes.**
- **Clé unique dans les questions retouchées.**
  - `04-defi` n° 8 : les 3 répartitions possibles (N,N), (N,B), (B,N) énumérées avec la règle « doit parler dès qu'il sait ». Seule « Si A portait le blanc, B parlerait » est vraie ; les trois autres implications sont fausses. L'explication reste exacte.
  - `01-pratique` n° 3 : les 4 lignes de la table comparées ; seule r = p ∨ q suit le montage. p ⇒ q et p ⇔ q allument bien la lampe avec I et J ouverts, comme le dit l'explication.
  - `01-pratique` n° 7 : seule « au plus 19 » est la négation de n ≥ 20.
  - `03-revision` n° 3 : seule « ni rapide ni précis » convient.
- **Étiquettes : 16 options portent une `math.log.*`**, toutes présentes au registre et conformes à l'erreur que produit l'option. Les 4 `coursePitfalls` sont chacun portés par au moins un distracteur.
- **Cours** : « en compréhension », « en extension », « connecteur logique », le comptage de A ∪ B et la contraposée sont justes. L'auteur a aussi ajouté une phrase non demandée au piège de l'implication (« dire p ⇒ q fausse quand p est fausse ; elle est alors vraie ») : elle est juste.
- Non refait ici : les gates (`content:check`, `content:qa:strict`, `content:tranche`).

**Verdict : PUBLIABLE.** 0 BLOCKER, 0 MAJOR, 0 MINOR restant, sous réserve des gates verts.
