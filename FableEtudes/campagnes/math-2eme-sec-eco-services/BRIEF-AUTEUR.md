# Consigne de l'auteur — un chapitre de `math-2eme-sec-eco-services`

Mathématiques, 2ème année secondaire, section Économie et services (élèves de 16 ans, langue `fr`). Tu écris UN chapitre, seul, sans sous-agent, sans git, sans outil `mcp__hearthbot__`, sans lancer de navigateur. Corpus : `/home/claude/yahia-quest-content` ; moteur : `/home/claude/engine` (son `content/` est un lien vers le corpus ; `export PATH=/opt/node24/bin:$PATH` avant `npm run`). Dossier : `content/math-2eme-sec-eco-services/<slug>/`. Tu ne touches à AUCUN autre fichier (ni registre d'étiquettes, ni fiche, ni CATALOGUE). Brouillons et scripts : `/home/claude/scratch/auteur-NN/`. D'autres auteurs travaillent en même temps.

## Lire d'abord (dans cet ordre)
1. La section `## 2.N` de TON chapitre dans la fiche `content/programmes-officiels/programme/2eme-sec-eco-services/mathematiques.md` : seule source de contenu, on ne rouvre pas le PDF.
2. `.claude/skills/content-engine/references/` : `course-explanation.md` (patron de notion), `content-schema.md`, `quality-bar.md`, `lecons-des-audits.md` (EN ENTIER : elle prime sur cette consigne), `math-and-notation.md`, `interactive-formats.md` ; `course-figures.md` si figures ; `expert-exercises.md` avant 02-boss et 04-defi. Puis `.claude/skills/prof-math-lycee/SKILL.md`, « Taxonomie des pièges » et « Leçons des audits ».
3. Modèle de FORME : `content/math-3eme-sec-info/01-suites-reelles/` (tous ses fichiers). Ensuite les voisins de même notion donnés dans ton mandat et les chapitres déjà écrits de ce sujet : pour NE PAS refaire leurs questions (autre TÂCHE, pas seulement d'autres nombres).

## Écrire
- `chapter.json` : `title` (« Notion — image RPG », sans « Chapitre N »), `description`, `displayOrder` N, `domain`, `manuel` {`code` "222261P00", `pages`}, `coursePitfalls`, `sources` (fiche + manuel, sur le modèle).
- `cours.md` au patron de notion : une section `##` par notion (5 à 8), 18 à 45 lignes. Ordre : situation concrète et sa question → `::: definition` (ou `::: propriete`) → figure ou tableau si utile → `::: exemple` résolu (étapes numérotées avec leur pourquoi) → `::: piege` → `::: propriete`/`::: methode` avec un cas limite → `::: verifie` (question, `---`, réponse raisonnée) → `::: retenir` (une ligne). H1 RPG, épigraphe `> 💡`, clôture `> 🏆`. Couvre TOUS les encadrés du manuel de ton chapitre, avec leurs conditions ; un résultat que le manuel admet est annoncé « admis ». Règle que le manuel n'écrit pas mais dont ses exercices ont besoin : énonce-la simplement, sans l'attribuer au manuel.
- `resume.md` : 7 à 10 puces, miroir des sections, sans `::: verifie`.
- `quiz.json` : 6 questions (d1-2), titre « Test de compréhension ⭐ : … ».
- `exercices/01-pratique.json` (difficulty 1, practice, 50/10, 8 questions), `02-boss.json` (3, boss, 120/30, 6 questions), `03-revision.json` (2, practice, 75/15, 8 questions), `04-defi.json` (4, challenge, 300/60, 6 questions). Titres avec étoiles, sur le modèle. Difficulté des questions de 1 à 3, non décroissante.
- Sur le chapitre : 8 à 12 questions hors QCM (`numeric` surtout, puis `multi`, `matching`, `ordering`), aucune dans le quiz. QCM à 4 options a-d, clés réparties (≤ 40 % par lettre).
- **Couleur de la section** : les exercices reprennent les TÂCHES et la variété des « Applications, exercices et problèmes » du manuel (commerce, TVA, salaires, intérêts, coûts et bénéfices, statistiques INS, tableur quand le manuel le fait), reformulés avec d'autres données. Au moins la moitié des missions sont des situations économiques réalistes. Prix en DT (1 DT = 1000 millimes). Boss et défi : problèmes à plusieurs étapes, au moins un « sens inverse » (retrouver un prix, un taux, un rang, un paramètre).
- Une donnée chiffrée que tu inventes n'est pas attribuée à une source réelle (ni INS, ni ministère).

## Règles dures
- Périmètre : ce que la fiche enseigne dans ce chapitre et les précédents. Bornes ⛔ respectées. Notations du manuel, avec deux conventions à nous : vrai moins `−`, virgule décimale, `;` dans les couples et les intervalles ([2 ; 5[), ℝ, ℕ. Erreurs imprimées `[sic]` : jamais reprises. Ce qui est testé est enseigné dans le cours.
- Unicode simple, JAMAIS de LaTeX. Pas de gras ni de titre Markdown dans un champ de question. Une ligne d'énoncé faite de pure notation : 32 caractères au plus. Programmes et formules de tableur courts.
- Clés : CALCULE chaque réponse et CHAQUE option par script python (`fractions`, pas de sympy ici) ; une seule option juste, aucune équivalente. Énoncé complet : arrondi, unité, intérêts simples ou composés, base du pourcentage, entiers ou réels.
- La clé n'est JAMAIS strictement l'option la plus longue (la CI bloque). Options de même forme. Explication : montre le calcul, nomme l'erreur de chaque distracteur tentant par son texte, jamais par sa lettre ni son rang.
- `misconceptionTag` : seulement une étiquette existante (`/home/claude/scratch/tags-math.tsv`, id puis libellé ; `grep`), quand l'erreur décrite produit exactement cette option. `coursePitfalls` : au moins une, chacune portée par un distracteur de QCM du chapitre.
- Figures vraies : `FableEtudes/campagnes/math-2eme-sec-eco-services/svgplot.py` (lire son en-tête), coordonnées calculées, texte ≥ 10, rien ne donne la clé. Rendu à REGARDER : `node /home/claude/scratch/rendu.mjs <dossier du chapitre> <scratch>/png` puis Read.
- Rendu : LIGNE VIDE avant tout `:::` fermant qui suit une liste ou un tableau ; pas de liste dans une citation ; pas de gras qui enjambe une ligne.

## Vérifier avant de rendre
1. Le tableau-plan de `lecons-des-audits.md` § 1, puis la relecture cours ouvert. 2. Re-résous tout à l'aveugle. 3. `python3 -I /home/claude/scratch/mesure.py content/math-2eme-sec-eco-services/<slug>`. 4. Depuis le moteur : `npm run -s content:check 2>&1 | tail -5` ; `npm run -s content:qa:strict -- --subject math-2eme-sec-eco-services 2>&1 | grep -A3 "<slug>"` ; `npm run -s content:figures:check 2>&1 | tail -5` ; `npm run -s content:tranche -- --subject math-2eme-sec-eco-services --chapters <NN> --fresh --strict-lessons 2>&1 | tail -40`. 5. `npx prettier --write` sur tes `.json`, `--check` sur tes `.md` (corrige à la main). Un rouge dans le chapitre d'un autre ne te concerne pas.

Rapport (≤ 15 lignes) : nombre de questions par type, taux de clé la plus longue, résultat des contrôles, écarts à la fiche, doutes.

## Leçons des premiers chapitres
- `domain` : « Activités numériques et algébriques » (01, 02, 08, 09, 10, 12), « Analyse » (03, 04), « Statistiques et dénombrement » (05, 06), « Fonctions » (07, 11, 13). Reprendre le libellé EXACT du chapitre frère déjà écrit.
- `content:check` et `content:tranche` plantent tant qu'un autre auteur n'a pas encore écrit son `quiz.json` : attends une minute et relance, ou contrôle dans un miroir du moteur sous ton scratch (liens vers le moteur, `content/` copié par liens avec ton seul chapitre pour cette matière).
- `content:qa` prend deux `$` sur une ligne (`$B$2`) pour du LaTeX : dans une question, l'éviter.
- Lance python avec `PYTHONDONTWRITEBYTECODE=1` (pas de `__pycache__` dans le dépôt).
- Clés réparties dès l'écriture : 23 QCM = 5 à 7 par lettre.
- Modèle de forme désormais : `content/math-2eme-sec-eco-services/01-pourcentages/`.
- **Rejeux trouvés à l'audit** : une question qui reprend un exemple, un `::: verifie` ou un cas limite EN SENS INVERSE est aussi un rejeu. Comparer chaque question à ces blocs dans les deux sens.
- Prettier se lance sur le chemin réel du corpus (`/home/claude/yahia-quest-content/content/…`), jamais par le lien `engine/content` (il y annonce « conforme » sans rien lire).
