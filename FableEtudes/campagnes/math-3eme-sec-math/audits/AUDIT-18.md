# AUDIT-18 : Dénombrement

**Verdict : À CORRIGER (retouches légères). 0 BLOCKER, 2 MAJOR, 11 MINOR.** 30 clés sur 30 confirmées : résolues sans voir les clés (sauf
`01-pratique` Q1 à Q3, dont la clé est apparue à l'ouverture du fichier), puis recalculées par script (`/tmp/claude-0/s/076569942386/scratchpad/audit-18/calc.py`). Énumération complète partout où l'objet se liste (tirages, mots,
chemins, partages, mains de 4 cartes, parties) ; sympy pour les trois développements ; calcul direct pour 12!/(10! × 3!), (n + 1)!/(n − 1)!
(n de 1 à 7), Cₙ³ = 5n (n de 3 à 199) et la somme en 3ᵏ. Exemples, pièges chiffrés (825, PAPA) et `::: verifie` du cours : tous justes.
Le chapitre n'a pas été modifié.

## MAJOR

**M1. `cours.md`, « Combinaisons » : deux techniques testées, aucun exemple résolu.** Le partage en groupes sans nom (défi Q1) et le codage par un
mot (boss Q1, défi Q2) n'ont que deux phrases chacun, sans un nombre. Le patron demande un exemple par règle. La section a déjà 49 lignes (le gate en
refuse plus de 60) : **remplacer** les deux paragraphes « Si des groupes… » et « Un trajet… » par ce bloc (+4 lignes nettes) :

```markdown
::: exemple Groupes sans nom, chemins

1. Partager A, B, C, D en deux groupes de 2 : avec un groupe 1 et un groupe 2, C₄² = 6 choix. Sans numéro, « AB puis CD » et « CD puis AB » sont le même partage. On divise par 2! : **3** partages.
2. Avec trois groupes de même taille, on diviserait par 3!, le nombre de façons de permuter les groupes.
3. Aller 3 fois à droite (D) et 2 fois en haut (H), c'est écrire un mot comme DHDDH. On choisit les 2 places des H parmi 5 : C₅² = **10** chemins.

:::
```

Les nombres sont vérifiés et ne sont ceux d'aucune question. Les gates sont à relancer après la pose.

**M2. `exercices/03-revision.json` Q6 : l'exemple du cours en miroir.** (2x − 1)⁴ a les coefficients de l'exemple (x − 2)⁴ lus à l'envers :
16, −32, 24, −8, 1 contre 1, −8, 24, −32, 16. Mêmes étapes, mêmes nombres. Remplacer par (QCM, clé **b**, difficulté 2) :

- Énoncé : « Quel est le développement de (3x − 2)³ ? »
- a « 27x³ + 54x² + 36x + 8 » ; **b « 27x³ − 54x² + 36x − 8 »** ; c « 3x³ − 18x² + 36x − 8 » (`math.prob.binome-puissance-du-terme-oubliee`) ;
  d « 27x³ − 54x² + 36x + 8 ».
- Explication : « Les coefficients sont 1, 3, 3, 1. On élève 3x et −2 aux puissances voulues : 27x³ + 3 × 9x² × (−2) + 3 × 3x × 4 + (−8), soit
  27x³ − 54x² + 36x − 8. »
- Les quatre options ont la même longueur, à un caractère près : la clé n'est pas la plus longue. Aucun (3x − 2)³ dans les trois niveaux.

## MINOR

**m1. `02-boss.json` Q3 : « des nombres de 4 chiffres, tous distincts ».** « Tous distincts » peut se rapporter aux nombres ; avec répétition des
chiffres on trouve 588. Écrire : « On écrit des nombres de 4 chiffres. Les 4 chiffres sont différents deux à deux et pris parmi 0, 1, 2, 3, 4, 5, 6.
Un nombre de 4 chiffres ne commence pas par 0. Combien de ces nombres sont divisibles par 5 ? »

**m2. `quiz.json` Q4 : étiquettes à contresens sur b et c.** Le libellé dit « Tu comptes l'ordre alors que le tirage est simultané ». Ici l'élève
fait l'inverse : il oublie l'ordre là où il compte. Retirer `math.prob.tirage-simultane-et-successif-confondus` de b et de c (elle reste portée par
`01-pratique` Q6, où elle est juste). Garder celle de d.

**m3. `quiz.json` Q4 : donnée inutile et clé la plus courte.** « dont Sami » ne sert pas : écrire « Une classe compte 11 volontaires. Dans
laquelle… ». Option a : « Choisir 3 volontaires qui feront ensemble la même tâche » (elle n'est plus la plus courte ni la plus longue).

**m4. Libellé de `math.prob.reunion-intersection-non-retranchee` (registre).** Il parle de « p(A) et p(B) », alors que `quiz` Q1 et le premier piège du
cours comptent des éléments, sans probabilité. L'étiquette vient du ch. 12, donc à élargir dans `content/misconceptions.json` : « Tu additionnes A et B
alors qu'ils ont une partie commune : retranche une fois ce qui correspond à A ∩ B » (mettre `en` et `ar` en accord).

**m5. `quiz.json` Q5 : l'égalité C₁₀² = C₁₀⁸ est l'exemple du cours.** Mettre l'option a à « C₁₂³ = C₁₂⁹ » et, dans l'explication, « Choisir
3 éléments parmi 12 revient à écarter les 9 autres. »

**m6. `01-pratique.json` Q3 : même paire (multiples de 4 et de 10) que `12-probabilites/quiz` Q5.** La question diffère, mais les nombres se
rappellent. Écrire « multiples de 6 sans être des multiples de 15 », clé **13**. Explication : « Il y a 16 multiples de 6. Ceux qui sont aussi
multiples de 15 sont les multiples de 30 : il y en a 3. Il reste 16 − 3 = 13. »

**m7. Les quatre `multi` ont tous 3 réponses exactes sur 5.** Trois ont la clé {a, b, c}. Le moteur mélange les options, mais pas leur nombre.
Dans `04-defi` Q4, remplacer « 128 parties contiennent à la fois 1 et 2 » par « 64 parties contiennent à la fois 1 et 2 » : clé {a, b, c, d}.
L'explication convient telle quelle.

**m8. `04-defi.json` Q6 : « main » n'est pas défini.** Le cours ne pose pas ce mot. Écrire « …on tire 4 cartes simultanément : c'est une main.
Combien de mains contiennent… ».

**m9. `cours.md` : deux accroches sans réponse écrite.** Section 1 : le 4 n'est que sur la figure ; ajouter après elle « Au moins une activité :
18 + 13 − 5 = 26 élèves. Aucune des deux : 30 − 26 = 4. » Section Newton : (a + b)⁶ n'est jamais développé, et il s'agit de cinq
multiplications, pas six. Accroche : « Comment obtenir (a + b)⁶ sans multiplier six facteurs ? » ; après « Les coefficients se lisent… »,
ajouter « Avec la ligne 6 : (a + b)⁶ = a⁶ + 6a⁵b + 15a⁴b² + 20a³b³ + 15a²b⁴ + 6ab⁵ + b⁶. »

**m10. `cours.md`, figure 2 (arbre) : le mot « soupe » coupe la branche.** Son halo blanc efface une partie du trait. Remplacer
`<text x="120" y="160"` par `<text x="112" y="190"` : rendu vérifié, plus de contact.

**m11. Complémentaire écrit de deux façons.** Le ch. 12 emploie « Ā » (un caractère), le ch. 18 « A̅ » (A et trait combinant, mal placé avec
certaines polices). Prendre « Ā » partout : 2 fois dans `cours.md`, 1 fois dans `resume.md`.

## Points demandés

- **Groupes sans nom et chemins : dans les bornes.** Le manuel les travaille : ex. 15 b p.123 (douze personnes en trois groupes de quatre),
  situation 2 p.121 (mots en d et h, puis chemins), activité 4 p.117 (mot de a et de b), ex. 10 p.123 (escalier). Le cours ne les présente pas
  comme des encadrés du manuel. Assez expliqués : **non**, voir M1.
- **Ordre, répétition, objets distinguables.** Les 30 énoncés relus un à un sur ces trois points : un seul à préciser (m1). Lettres « toutes
  différentes », boîtes et casiers numérotés, boules « numérotées différemment », groupes « ni nom ni numéro » : c'est dit.
- **Doublons.** Ch. 12 lu question par question ; `math-bac-math/18` : énoncés de comptage relus ; `math-2eme-sec-sciences-info` et reste du bac :
  recherche par mots-clés, aucun dénombrement de ce type en 2ᵉ. Aucune question identique ni re-chiffrée entre chapitres (seulement m6).
  Voisinages acceptés : l'association 35/210/343 du `12/quiz` Q6 et `01-pratique` Q5 (parties, 2ⁿ et n! en plus) ; le piège du comité et
  `12/04-defi` Q3 ; le comité du cours (5 filles, 7 garçons, 4 personnes) et `bac/18/02-boss` Q6 (7 filles, 5 garçons, 4 personnes, probabilité).
- **Accord avec le ch. 12.** card E, n!, Cₙᵖ, nᵖ, tirages avec ou sans remise et simultané : mêmes sens, formules équivalentes. Le ch. 12 annonce
  que les trois formules seront démontrées ici : c'est fait (produit, choix par rang, division par p!). Seul écart : m11.
- **Hors programme.** Aucune probabilité ; ni crible à trois ensembles, ni Σ, ni bijection. Aucune anticipation du ch. 19 : pas de récurrence, de
  PGCD ni de PPCM nommés ; « multiple de » est un acquis antérieur. Le binôme est annoncé admis, comme au manuel.
- **Encadrés du manuel** : tous présents, avec leurs hypothèses.
- **Figures** : les 4 du cours et celle du boss rendues dans Chrome et regardées. Justes, légendes conformes, clé non révélée ; un défaut (m10).
- **Forme** : clé la plus longue 0 sur 13 QCM ; la plus courte 1 sur 13 (m3). Clés QCM réparties entre a, b, c et d. 17 questions hors QCM.
- **Gates** : `content:check` passe ; `content:qa:strict` et `content:figures:check` ne signalent rien sur ce chapitre.

## Contre-vérification (2026-12-26)

**Verdict : CONFORME. 0 BLOCKER, 0 MAJOR, 0 MINOR restant.** M1, M2 et m1 à m11 vérifiés un par un dans les fichiers : tous posés. Aucune retouche de
ma part. Script : `/tmp/claude-0/s/076569942386/scratchpad/audit-18/cv.py`.

- **Valeurs nouvelles recomptées** : 6 choix numérotés et 3 partages de {A, B, C, D} ; 10 mots de 3 D et 2 H ; (a + b)⁶ ; (3x − 2)³, dont l'option c
  vient bien de l'erreur décrite par son étiquette ; pratique Q3 : 16 − 3 = 13 ; quiz Q5 : C₁₂³ = C₁₂⁹ ; défi Q4 : 64 parties contiennent 1 et 2.
- **Options** : dans les 13 QCM, une seule option vraie, et c'est la clé. Dans les 4 `multi`, les options vraies sont exactement celles de la clé
  (3, 3, 3 et 4 réponses exactes). Clé strictement la plus longue ou la plus courte : 0 sur 13.
- **M1** : le cours suffit. Il montre la division par 2! et sa raison, étend à 3! pour trois groupes, et code un trajet par un mot. Restent à
  l'élève : C₉³ × C₆³ × C₃³ puis la division (défi Q1), le passage par M et le complémentaire (boss Q1), les cas selon le nombre de pas doubles
  (défi Q2). Aucun de ces nombres n'est dans l'exemple. Section : 53 lignes sur 60.
- **m4** : libellé identique dans `content/misconceptions.json` et `etiquettes/12.json`, juste et concordant en fr, en et ar. Il convient aux
  probabilités (`12/quiz` Q5, option 0,35) comme aux cardinaux (`18/quiz` Q1, option 3).
- **Figures** : les cinq rendues de nouveau ; « soupe » ne touche plus la branche.
- **Gates** : `content:check` et `content:figures:check` passent. `content:tranche` sort en 0, aucune paire proche affichée pour le 18.
  `content:qa:strict` sort en 1 : 17 erreurs, toutes des étiquettes non déclarées du chapitre 20 ; rien sur le 12 ni le 18.
