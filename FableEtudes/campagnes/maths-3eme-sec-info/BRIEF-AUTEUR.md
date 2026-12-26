# Consigne de l'auteur — un chapitre de `math-3eme-sec-info`

Tu écris UN chapitre, seul, sans sous-agent, sans git. Corpus : `/home/user/yahia-quest-content` ; moteur : `/home/user/engine` (son `content/` est un lien vers le corpus ; les commandes `npm run` s'y lancent). Dossier : `content/math-3eme-sec-info/<slug>/`. Tu ne touches à AUCUN autre fichier (ni registre d'étiquettes, ni fiche, ni CATALOGUE). Brouillons et scripts : `/tmp/claude-0/s/999222231708/scratchpad/<slug>/`. D'autres auteurs travaillent en même temps.

## Lire d'abord (dans cet ordre)
1. La section de TON chapitre dans la fiche `content/programmes-officiels/programme/3eme-sec-info/mathematiques.md` (seule source de contenu : on ne rouvre pas le PDF). La repérer par `grep -n "^## 2\."`, puis lire toute la section.
2. `.claude/skills/content-engine/references/` : `course-explanation.md` (§ 1-3, patron de notion), `math-and-notation.md`, `quality-bar.md`, `rewards-and-modes.md` (table et échelle) ; `course-figures.md` si ton chapitre a des figures ; `expert-exercises.md` avant 02-boss et 04-defi.
3. Le voisin publié de même notion, indiqué dans ton mandat : le lire pour la forme et pour NE PAS refaire ses questions (tâche différente, pas seulement d'autres nombres). Les chapitres déjà écrits de `content/math-3eme-sec-info/` aussi.

## Écrire
- `chapter.json` : `title`, `description`, `displayOrder`, `domain`, `manuel` {code "222371P00", pages}, `coursePitfalls` (seulement des étiquettes portées par un distracteur du chapitre), `sources` (fiche + manuel, comme `content/physique-3eme-sec-info/01-loi-coulomb/chapter.json`).
- `cours.md` au patron de notion : une section `##` = une notion (5 à 8 par chapitre), 18 à 45 lignes, jamais plus de 60. Ordre : situation concrète et sa question → `::: definition` → figure/tableau → `::: exemple` (étapes numérotées, chacune avec son pourquoi) → `::: piege` → `::: propriete`/`::: methode` avec un cas limite → `::: verifie` (question, `---`, réponse qui redit le raisonnement) → `::: retenir` (une ligne). H1 : titre RPG sans « Chapitre N », épigraphe `> 💡`, clôture `> 🏆`. Rien de narratif dans l'explication. LIGNE VIDE avant tout `:::` fermant qui suit une liste ; aucun tableau collé à un `:::` ; pas de liste dans une citation.
- `resume.md` : 7 à 10 puces, miroir des sections ; pas de `::: verifie`.
- `quiz.json` : 5 questions (d1-2) répondables par le cours seul, qui ne rejouent pas les `::: verifie`.
- `exercices/01-pratique.json` (d1, practice, 50/10), `02-boss.json` (d3, boss, 120/30), `03-revision.json` (d2, practice, 70/15), `04-defi.json` (d4, challenge, 300/60) : 6 à 8 questions chacun, difficulté non décroissante, 4 options (ids a-d). Titres avec étoiles. Types variés permis : `numeric` (réponse calculée), `matching`, `ordering`, `multi` ; au moins 2 questions non QCM par chapitre, aucune dans le quiz.
- Spécificité de la section : quand le manuel le fait (rubrique « Avec l'outil informatique »), une question ou un exemple d'algorithme, de tableur ou de programme, dans le langage de la fiche.
- Les exercices reprennent les TÂCHES et la variété des « Exercices et problèmes » du manuel, reformulés avec d'autres données. Boss et défi : problèmes à plusieurs étapes, au moins un « sens inverse » (retrouver un paramètre).

## Règles dures
- Périmètre : seulement ce que la fiche enseigne dans ce chapitre et les précédents. Bornes ⛔ respectées. Notations et vocabulaire du manuel. Ce qui est testé est enseigné dans le cours. Erreurs imprimées signalées dans la fiche : jamais reprises.
- Notation : Unicode simple, JAMAIS de LaTeX ni `$…$`. Vrai moins `−`, `×`, virgule décimale, `;` dans intervalles et couples, exposants et indices Unicode, `lim x→2 f(x)`. Une formule longue ou l'objet à traiter : seul sur sa ligne (`\n` avant et après) dans un énoncé.
- Clés : CALCULE chaque réponse par script (python : fractions, sympy installé) avant d'écrire, et garde le script dans tes brouillons. Une seule option juste.
- **Longueur** : la clé n'est JAMAIS strictement l'option la plus longue (la CI bloque pour toute question neuve) et pas systématiquement la plus courte. Options de même forme et de même longueur ; la justification va dans `explanation`.
- Pas d'indice de forme : marque, condition, nuance, unité portée par la clé seule ; clé réunissant des morceaux des autres ; distracteur absurde, contredit par l'énoncé, ou équivalent à la clé (attention : deux écritures d'un même nombre ou d'un même ensemble). Pas de « aucune de ces réponses ».
- Une question ne donne pas la réponse d'une autre (chaque énoncé se suffit ; le tirage est au hasard). Pas de questions miroirs ni de doublon.
- Explication : montre le calcul, nomme l'erreur de chaque distracteur tentant en citant son TEXTE ou l'erreur, jamais sa lettre ni son rang.
- Répartis `correctOption` sur a/b/c/d (≤ 40 % par lettre).
- `misconceptionTag` : seulement une étiquette existante de `content/misconceptions.json` (`grep '"math\.'`) quand l'erreur produit exactement cette option ; sinon rien. `coursePitfalls` est OBLIGATOIRE (au moins une étiquette, portée par un distracteur du chapitre : la CI le vérifie). Le registre a été complété le 26-12 : analyse et trigonométrie `math.ana.*`, `math.trig.*`, suites `math.suite.*`, `math.vec.*`, `math.log.*`, `math.arith.*`, `math.base.*`, `math.denomb.*`, `math.prob.*`.
- Figures vraies : utilise `FableEtudes/campagnes/maths-3eme-sec-info/svgplot.py` (lire son en-tête ; importer par `sys.path`), y compris pour les questions de lecture graphique. Pas de noms ou valeurs qui donnent la clé. Toute légende correspond au dessin. Regarde le rendu de chaque figure (Playwright déjà installé : page HTML → PNG → Read) au moins une fois.
- Règle énoncée avec ses conditions ; cours, tableau, exemple, piège et résumé cohérents entre eux.

## Vérifier avant de rendre
1. Re-résous tout à l'aveugle, dans un ordre différent. 2. Depuis `/home/user/engine` (en parallèle) : `npm run -s content:check` ; `npm run -s content:qa:strict -- --subject math-3eme-sec-info 2>&1 | grep -A3 "<slug>"` ; `npm run -s content:figures:check 2>&1 | tail -5` ; `npm run -s content:tranche -- --subject math-3eme-sec-info --chapters <NN> --fresh --strict-lessons`. 3. `npx prettier --write content/math-3eme-sec-info/<slug>/**/*.json`, et `--check` seul sur les `.md` (corrige à la main). Relance l'étape 2 après toute retouche. Des erreurs dans le chapitre d'un autre auteur ne te concernent pas.

Rapport (≤ 20 lignes) : fichiers, nombre de questions, taux de clé la plus longue, résultats des gates, écarts à la fiche et doutes.

## Défauts trouvés par les audits (à ne pas refaire)
- Deux distracteurs qui disent la même chose (équivalents logiques ou synonymes) : ils s'éliminent ensemble.
- Un mot technique employé dans un exercice mais jamais défini dans le cours.
- Une explication qui attribue à un distracteur une erreur qui n'est pas la sienne : refaire l'erreur et vérifier qu'elle donne bien ce texte.
- Une hypothèse implicite dans un problème (règle du jeu, tirage, domaine) : l'écrire dans l'énoncé.
- Une étiquette de figure coupée par le bord : garder une marge dans le viewBox et regarder le rendu.
- Une règle classée ⛔ dans la fiche qui revient dans le résumé, ou un mot absent du manuel (« hérédité », « initialisation ») dans une explication.
- Une clé dont chaque distracteur ne change qu'un seul élément : elle se retrouve par comparaison des options, sans calcul.
- Un quasi-doublon d'une question d'un voisin publié (même tâche, autres nombres).
- Une question `ordering` où deux étapes indépendantes peuvent s'échanger : un seul ordre doit être valide, sinon mettre l'étape libre dans l'énoncé.
- Les quasi-doublons sont le défaut le plus fréquent (5 dans un seul chapitre) : avant de rendre, cherche les données et la tâche de chaque question par `grep -r` dans tous les `content/math-*`, pas seulement chez le voisin.
- **Tirages** : l'énoncé dit que les objets sont numérotés ou discernables quand on dénombre, et « indiscernables au toucher » (ou « au hasard ») quand on calcule une probabilité par équiprobabilité.
- **Ligne de pure notation** : sur téléphone (375 px), une ligne d'énoncé faite seulement de notation ne passe pas à la ligne, elle défile hors écran sans que rien ne le signale. Couper par `\n` : deux ou trois égalités courtes par ligne au plus.
- **Programmes** : une instruction par ligne, courte ; suivre la lecture des données ligne par ligne (`readln` d'un `char` après des nombres lit l'espace).
- **Largeur mesurée** : 32 caractères au plus par ligne de pure notation et par ligne de code ; 15 caractères d'affilée par formule dans une option `ordering` ou `matching` (couper par des mots). Pas de tableau markdown dans un énoncé ou une explication : le lecteur d'exercices ne les rend pas. Contrôle obligatoire avant de rendre, depuis la racine du corpus : `node FableEtudes/campagnes/maths-3eme-sec-info/audits/mesure-375px.mjs --chapitres NN` (0 débordement).
