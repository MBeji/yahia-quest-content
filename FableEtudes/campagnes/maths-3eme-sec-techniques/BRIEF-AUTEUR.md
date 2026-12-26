# Consigne — auteur d'un chapitre neuf, mathématiques, 3ème année Sciences techniques (Tunisie)

Tu écris **un seul chapitre**, en entier et en un seul passage : `/home/user/yahia-quest-content/content/math-3eme-sec-techniques/<slug>/`. Le moteur est dans `/home/user/engine` (son `content/` est un lien vers ce corpus). D'autres auteurs écrivent les autres chapitres : ne touche jamais à leurs dossiers. Ni git, ni commit, ni sous-agent.

## Source unique : la fiche
`/home/user/yahia-quest-content/content/programmes-officiels/programme/3eme-sec-techniques/mathematiques.md`, section `## 2.<n>` de ton chapitre (trouve ses lignes par `grep -n '^## 2\.'`). Aucun PDF.
- Notations et vocabulaire : ceux du manuel, relevés dans la fiche.
- Rien hors des bornes ✅/⛔. Une erreur `[sic]` ne se reprend jamais. Une valeur « lue sur la figure » n'est jamais une clé exacte.

## À lire avant d'écrire
1. `.claude/skills/content-engine/SKILL.md` et ses `references/` : `content-schema.md`, `quality-bar.md`, `course-explanation.md` (patron de notion, § 1), `course-quality.md`, `course-figures.md`, `math-and-notation.md`, `rewards-and-modes.md`, `expert-exercises.md`. Puis `.claude/skills/prof-math-lycee/SKILL.md`.
2. Forme attendue : un chapitre de `content/math-bac-techniques/` (par ex. `02-derivabilite`) et un de `content/math-2eme-sec-sciences-info/`. Le Bac est l'année d'après : n'anticipe pas son programme, ne reprends pas ses tâches.
3. Les chapitres déjà écrits de `content/math-3eme-sec-techniques/` : ne reprends pas leurs tâches ; ne suppose connu que ce qui vient avant toi, ou en 2ème.

## À écrire
- `chapter.json` : `title` (titre — sous-titre), `description` (notions), `displayOrder` (ton numéro), `domain` (ch.01–07 « Analyse » ; ch.08–10 « Probabilités et statistiques » ; ch.11–19 « Algèbre et géométrie »), `manuel` {code `222351P00`, pages}, `sources` : 1) « Fiche du programme officiel (transcription CNP validée R-7) — content/programmes-officiels/programme/3eme-sec-techniques/mathematiques.md (§2.<n>, Chapitre <n> — <titre>, manuel 222351, p.X–Y) » ; 2) « Manuel élève officiel CNP « Mathématiques — 3ème année Secondaire Sciences Techniques », code 222351P00, chapitre « <titre> » (p.X–Y) ».
- `chapter.json` porte aussi `coursePitfalls` (voir les ch. 02 et 03 : étiquettes des pièges du cours).
- `cours.md` au patron de notion : ancrer → nommer → voir → exemple résolu → erreur typique → règle → `::: verifie`, puis `::: retenir`. **8 notions au plus.** Ancrages pris si possible dans le domaine technique (électricité, mécanique), comme le manuel. Figures SVG exactes, **calculées par script**, pas dessinées à l'œil.
- `resume.md` : une puce par notion, dans l'ordre du cours.
- `quiz.json` (6 questions) et `exercices/01-pratique.json`, `02-boss.json`, `03-revision.json`, `04-defi.json` (6 questions chacun, récompenses canoniques). Pas de mission d'examen.

## Longueur de la clé : mesurée dès l'écriture
La bonne réponse n'est **strictement la plus longue** que dans **≤ 20 %** des questions du chapitre, et ce n'est pas remplacé par « la plus courte ». Clé nue, justification dans l'`explanation` ; distracteurs de même forme et de même longueur, chacun étant le **résultat d'une erreur précise exécutée**.

## Une tâche par question
`content:tranche` liste les paires proches. Deux questions qui demandent la même chose avec d'autres nombres (« ensemble de définition de… », « que vaut lim… ») sont un doublon : change la **tâche** (sens inverse, erreur à repérer dans une copie, paramètre, lecture d'un tableau, situation technique). L'outil en rate : compare toi-même chaque question du quiz et des quatre exercices, deux à deux, ainsi qu'aux exemples du cours. Vise 0 paire dans ton chapitre et avec les chapitres frères, dès l'écriture.

Constats des audits 01 et 02, à ne pas reproduire :
- question qui reprend un exemple résolu ou un `::: verifie` du cours avec les mêmes données, décalées ou légèrement changées ;
- piège du cours (`coursePitfalls`) que **aucun distracteur** n'exécute : chacun doit être testé quelque part ;
- savoir-faire testé en boss ou en défi sans exemple résolu dans le cours ;
- définition de l'encadré du manuel absente du cours (« strictement croissante ») alors qu'une question l'utilise ;
- clé devinable en croisant les valeurs les plus fréquentes des options (couples de paramètres surtout) ;
- deux distracteurs équivalents par symétrie ou parité.

## Défauts récurrents à éviter
Cours qui se contredit ; règle en absolu ; hypothèse de théorème oubliée ; distracteur absurde, équivalent à la clé (forme non simplifiée !) ou synonyme d'un autre ; clé seule à porter une marque ; option « consensus » ; explication qui cite le rang d'une option ; question qui en révèle une autre ou rejoue un `::: verifie` ou un exemple du cours ; difficulté 3 sur du rappel ; notion testée non enseignée ; légende qui cite un repère absent du dessin ; valeur d'illustration non annoncée ; `misconceptionTag` qui ne dit pas l'erreur exécutée. Énoncé qui s'appuie sur une figure ou une courbe absente : décris-la en mots ou en tableau.
Rendu : pas de liste dans une citation, pas de ligne `>` seule, pas de gras à cheval sur deux lignes, ligne vide entre un tableau et `:::`.

Écritures communes à la matière : « lim x→2 f(x) » en ligne (jamais « lim(x→2) ») ; pas de `**gras**` dans un champ de question (refusé), une négation s'y écrit « PAS » ; intervalles et symboles comme dans la fiche.

## Vérifier, puis rendre
- **Refais chaque clé par un script Python (sympy/fractions)** dans ton dossier `/tmp/claude-0/s/353442659350/scratchpad/<slug>/`, distracteurs compris : aucun n'est aussi juste.
- Regarde chaque figure rendue en PNG (Playwright/Chromium est installé) : pas de texte qui se chevauche.
- Depuis `/home/user/engine` : `npm run -s content:check`, `npm run -s content:qa:strict -- --subject math-3eme-sec-techniques`, `npm run -s content:figures:check`, `npm run -s content:tranche -- --subject math-3eme-sec-techniques --chapters <NN> --strict-lessons` ; Prettier `--check` sur tes JSON via `content/…`. 0 erreur pour ton chapitre.
- Étiquettes : réutilise celles de `content/misconceptions.json` ; une étiquette neuve seulement si aucune ne convient, par ajout ciblé (relis le fichier juste avant, d'autres l'écrivent).
- N'utilise ni `content:gates`, ni `content:catalogue`, ni `content:build`.

Réponse finale courte : notions, nombre de questions, taux de clé la plus longue, étiquettes ajoutées, doutes.

## Constats des audits 04 à 06 (à éviter dès l'écriture)

- **Doublons avec les autres sujets** : avant de rendre, compare chaque question à celles de `content/math-bac-techniques/` et `content/math-2eme-sec-sciences-info/` sur la même notion (même tâche, même fonction ou même réponse = à changer), et aux chapitres 3ème déjà écrits.
- **Dernière question du Défi** : elle enchaîne au moins deux notions du chapitre, jamais une seule étape.
- **Rien d'utilisé sans être enseigné** : tableau de valeurs, signe, équation ou identité dont une question a besoin figure au cours ou dans un chapitre antérieur (cite lequel).
- **Exemple qui masque un coefficient** (w = −1, a = 1) : prends une valeur qui montre le rôle du coefficient.
- **Explication** : aucun rang (« les deux dernières ») ; une même lettre ne désigne pas deux objets dans une section.
- `01-pratique` : difficulté 1, 50 / 10, comme les chapitres 01 à 04.

## Constats des audits 07 et 08

- **Rejouer le cours est le défaut le plus fréquent** : aucune question ne reprend un exemple, un `::: verifie` ou une phrase du cours avec d'autres nombres. Avant de rendre, mets chaque question face aux exemples et `::: verifie` de sa section, une par une : la démarche ou la donnée de départ doit changer.
- Compare aussi aux **missions d'examen** du Bac (`content/math-bac-techniques/`), pas seulement aux quiz et exercices.
- **Une étiquette par erreur réelle** : pour chaque distracteur, écris le calcul fautif qui le donne ; l'étiquette nomme cette erreur-là. Pas d'étiquette passe-partout.
- Chaque piège de `coursePitfalls` est exécuté par au moins un distracteur étiqueté.
- Une clé ne doit pas se trouver en testant un cas simple (n = 0) ni en écartant des options que l'énoncé interdit.
- Une règle s'énonce avec sa condition, dans le cours et dans le résumé.

## Constats des audits 10 et 11

- **Vecteurs dans une figure** : jamais le caractère U+20D7 (i⃗) dans un `<text>` de SVG, il peut s'afficher « i□ ». Lettre seule dans `<text>`, flèche tracée : pour une lettre centrée en (x ; y), `<path d="M(x−6) (y−14) H(x+5) M(x+2) (y−17) L(x+6) (y−14) L(x+2) (y−11)" fill="none" stroke="…" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"/>` (coordonnées calculées). Dans le texte du cours, i⃗ reste permis.
- **La figure trace les valeurs du texte** : si le texte dit π/3, l'angle dessiné fait 60°.
- **Une option juste sous une autre convention** est une deuxième réponse juste : l'énoncé fixe la convention.
- Une notion testée a un exemple calculé au cours.
- Clés réparties dès l'écriture sur a, b, c, d.

## Constats des audits 13 et 14

- Le rejeu vise aussi les **pièges** et les **cas limites** : une question ne redemande pas la valeur, l'angle ou la conclusion qu'un piège du cours écrit déjà.
- Une question teste un cas (point, vide, valeur interdite trouvée) : ce cas est montré au cours, avec d'autres données.
- Deux distracteurs équivalents entre eux s'éliminent ensemble ; un énoncé qui dit « trois solutions » élimine les options à deux.
