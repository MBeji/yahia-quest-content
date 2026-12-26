# Audit — 12-arithmetique (`math-3eme-sec-info`)

Méthode : 36 questions résolues sans la clé (force brute en python ; ordre de preuve à la main), puis comparées. Toutes les options vérifiées. Cours, résumé et `::: verifie` refaits. 4 figures rendues en PNG et regardées. Les deux programmes Pascal (`cours.md`, `03-revision` n° 6) exécutés en python.

**Clés : 36 sur 36 conformes, une seule option juste par QCM, `multi` exacts.**

## BLOCKER

Aucun.

## MAJOR

**M1. `exercices/02-boss.json` n° 1 — quasi-doublon publié.** « Somme des n tels que (n + 19)/(n − 3) soit entier » refait `math-2eme-sec-sciences-info/04-arithmetique`, défi n° 4 (« (n + 22)/(n + 4) entier, somme des n »), avec d'autres nombres. C'est aussi l'exemple du cours. Remplacer (reste `numeric`, d2) :
- énoncé, nouveau : `Combien d'entiers naturels n vérifient la condition suivante ?\nn + 2 divise n² + 2n + 15`
- `answerKey.value`, ancien : `48` ; nouveau : `3`
- explication, nouveau : `n² + 2n + 15 = n(n + 2) + 15, donc n + 2 divise ce nombre si et seulement s'il divise 15. Comme n + 2 ≥ 2, il vaut 3, 5 ou 15 : n = 1, 3 ou 13, soit 3 entiers. Le diviseur 1 est exclu, car il donnerait n + 2 = 1.`

**M2. `exercices/02-boss.json` n° 7 — clé trouvable sans calcul, et quasi-doublon.** Chaque distracteur (VDR, ZCR, ZDO) change une seule lettre de ZDR : la lettre majoritaire à chaque place redonne la clé. L'explication le reconnaît (« chacun sur une lettre »), sans nommer d'erreur. La tâche est celle de `math-bac-info/09`, mission 21 n° 1 (coder BAC par 5n + 2). Remplacer par le sens inverse (d3) :
- énoncé, nouveau : `Les lettres sont numérotées A = 0, B = 1, …, Z = 25. La lettre de rang x est codée par la lettre dont le rang est le reste de ax + b par 26, avec a et b entre 0 et 25.\nA est codée par F et B est codée par M. Par quelle lettre E est-elle codée ?`
- options, nouveau : a (clé) `H` ; b `C` ; c `B` ; d `O`
- explication, nouveau : `A = 0 donne b = 5 (F). B = 1 donne a + 5 = 12 (M), donc a = 7. E = 4 : 7 × 4 + 5 = 33 = 26 + 7, soit H. Répondre C oublie d'ajouter b (28 = 26 + 2) ; B prend a = 12 sans retirer b (53 = 26 × 2 + 1) ; O donne à E le rang 5 (40 = 26 + 14).`

**M3. `resume.md`, puce « Décomposition » — borne ⛔ franchie.** La fiche classe la règle écrite du PGCD/PPCM par exposants comme absente du chapitre : elle est pratiquée, jamais énoncée. L'exemple 360/84 du cours, traité comme une pratique, peut rester.
- ancien : `unique ; petits exposants communs pour le PGCD, grands exposants pour le PPCM, exposants pairs pour un carré parfait.`
- nouveau : `unique à l'ordre près ; elle fait apparaître les diviseurs communs, et un carré parfait n'a que des exposants pairs.`

**M4. `exercices/03-revision.json` n° 1 et n° 2 — « hérédité » et « initialisation » jamais définis.** Ni le cours ni le manuel n'emploient ces mots.
- n° 1, ancien : `L'hérédité sans premier rang vérifié ne prouve rien.` ; nouveau : `Le passage de n à n + 1, sans premier rang vérifié, ne prouve rien.`
- n° 2, ancien : `Initialisation, hypothèse au rang n, transformation qui fait` ; nouveau : `On vérifie le rang 0, on suppose la propriété au rang n, puis on fait` ; ensuite, ancien : `apparaître 7ⁿ − 1, puis conclusion : 6 divise` ; nouveau : `apparaître 7ⁿ − 1 et on conclut : 6 divise`

## MINOR

**m1. `quiz.json` n° 4 — quasi-doublon** de `math-bac-info/09`, révision n° 4 (a ∧ b et ab donnés, PPCM demandé). De plus, 438 n'est pas expliqué. Remplacer :
- énoncé : `Deux entiers naturels ont pour PGCD 6 et pour PPCM 72. L'un des deux vaut 18.\nQuel est l'autre ?`
- options : a `54` ; b (clé) `24` ; c `12` ; d `4`
- explication : `Le produit des deux nombres vaut (a ∧ b) × (a ∨ b) = 6 × 72 = 432, donc l'autre vaut 432 ÷ 18 = 24. Répondre 12 divise le PPCM par le PGCD ; 4 divise 72 par 18 sans tenir compte du PGCD ; 54 soustrait 18 de 72.`

**m2. `exercices/01-pratique.json` n° 3 — proche** de `math-2eme-sec-sciences-info/04`, quiz n° 1 (reste à partir d'un affichage) et de l'exemple 5000 ÷ 37 du cours. La tâche est au manuel (ex. 7) : on peut la garder. Sinon : `Dans une division euclidienne par 45, le quotient est 21 et le reste est le plus grand possible.\nQuel est le dividende ?`, valeur `989`, explication `Le reste est strictement inférieur à 45 : le plus grand possible est 44. Le dividende vaut 45 × 21 + 44 = 989.`

**m3. `exercices/03-revision.json` n° 7 — argument non enseigné et distracteurs non traités.** Ancien : `Deux entiers consécutifs sont premiers entre eux : il reste n.` ; nouveau : `Un diviseur commun de 3n et 3n + 1 divise leur différence, 1 : ils sont premiers entre eux, et il reste n. Répondre 1 oublie le facteur commun n ; 3n ne divise pas n(3n + 1).`

**m4. `exercices/03-revision.json` n° 6 — explication trop faible et incomplète.** À la sortie, a est toujours strictement supérieur à b. Ancien : `a ne contient pas en général le PGCD.` ; nouveau : `a contient un multiple du PGCD, plus grand que lui ; a+b n'est pas le produit.`

**m5. `exercices/03-revision.json` n° 4 — 12 non expliqué.** Ajouter à la fin : ` Répondre 12 calcule 2 × 9 + 7 = 25 : a² n'est pas 2a.`

**m6. `exercices/01-pratique.json` n° 6 — 210 non expliqué.** Ancien : `multiple commun mais pas le plus petit.` ; nouveau : `multiple commun mais pas le plus petit ; 210 est la somme.`

**m7. `cours.md`, PGCD — cas du reste nul d'emblée.** « Dernier reste non nul » n'a pas de sens si b divise a (condition écrite au manuel, p.289). Ancien : `Si a divise b, alors a ∧ b = a. Un entier` ; nouveau : `Si a divise b, alors a ∧ b = a : la première division donne déjà un reste nul. Un entier`

**m8. `cours.md`, crible — « premier » ambigu.** Ancien : `on garde le premier non barré et on barre` ; nouveau : `on garde le plus petit entier non barré et on barre`

**m9. `cours.md`, décomposition — le théorème « p divise ab » se lit comme admis.** Il ne l'est pas dans le manuel (théorème 4). Ancien : `Si un nombre premier p divise ab, alors` ; nouveau : `**Autre théorème.** Si un nombre premier p divise ab, alors`

**m10. `cours.md`, figure 157 — « reste 1 » presque collé à « a = 157 » et décalé.** Ancien : `<text x="257" y="32"` ; nouveau : `<text x="235" y="25"`

**m11. `cours.md`, figure PPCM — le trait vertical touche le 96 du haut.** Ancien : `y1="25" x2="404.79999999999995" y2="105"` ; nouveau : `y1="40" x2="404.79999999999995" y2="90"`

**m12. Difficulté surestimée, sans correction exigée.** `04-defi` n° 7 (d3) se résout en essayant p = 5. `02-boss` n° 4 (d3) refait l'exemple a + b = 96 du cours avec d'autres nombres.

## Voisinage

- Parentés acceptables (tâche du manuel, forme différente) : `02-boss` n° 2 et 2ᵉ boss n° 4 ; `02-boss` n° 4 et bac défi n° 5 ; `02-boss` n° 5 et 2ᵉ pratique n° 6 ; `03-revision` n° 4 et bac boss n° 3 ; `01-pratique` n° 7 et 2ᵉ quiz n° 5.
- Aucun doublon avec `11-logique-mathematique`.

## Contrôlé, rien à signaler

- Pascal : la boucle donne le PGCD et `p div b` le PPCM pour tous les couples 0 < b < a < 150, y compris quand b divise a (boucle non exécutée). Les trois autres variantes échouent (42 et 30 : 12, 12 et 105 au lieu de 210).
- Ni Bézout, ni congruence, ni ∑ dans le chapitre.
- Cours : tous les calculs, contre-exemples et réponses de `::: verifie` sont justes ; sections de 40 à 54 lignes.
- Figures : échelles et légendes exactes ; celle du boss (5 px par cm) donne bien 28 × 64 sans écrire la réponse.
- Lettres des clés réparties : a 5, b 4, c 5, d 5 (19 QCM).

## Verdict

**À corriger avant merge** : M1 à M4 (aucune clé fausse). Les MINOR peuvent suivre dans la même passe. Après M1, M2 et m1, relancer les gates : ce sont des questions neuves.

## Contre-vérification

Commit relu : `fbe9e79fc`, seulement les endroits modifiés.

- **Questions remplacées, résolues de nouveau par force brute** : `02-boss` n° 1 → 3 (n = 1, 3, 13) ; `02-boss` n° 7 → H (a = 7 et b = 5, seule solution entre 0 et 25) ; `quiz` n° 4 → 24 (seul entier possible). Les trois clés sont conformes, et chaque erreur citée redonne bien son distracteur.
- **M1 à M4** : corrigés. La règle par exposants a quitté le résumé ; « hérédité » et « initialisation » ont disparu du chapitre.
- **m1, m3 à m7, m9** : appliqués, textes justes. **m2** : question gardée, comme permis.
- **m8 (formulation de l'auteur)** : crible juste. « Le plus petit entier non barré », puis « le suivant non barré », décrit bien la méthode ; l'arrêt à 5 pour 30 reste exact.
- **m10, m11** : figures rendues de nouveau. « reste 1 » est centré au-dessus de « a = 157 », sans contact ; le trait vertical joint les deux points 96 sans toucher les nombres.
- **m12** : `04-defi` (p² par 24) et `02-boss` (a + b = 180) sont en d2 et remontées ; les deux séries restent non décroissantes. Leur contenu est inchangé.

Aucun nouveau défaut. Gates non relancés ici.

**Verdict : publiable**, sous réserve des gates.
