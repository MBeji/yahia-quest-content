# Consigne commune — auteur d'un chapitre, mathématiques 3ème secondaire Sciences expérimentales

Tu écris **un seul chapitre**, en un passage, dans `content/math-3eme-sec-sciences-exp/<slug>/`.
D'autres auteurs écrivent les autres chapitres : ne touche pas à leurs dossiers. Ne délègue pas.

## Source unique : la fiche
`content/programmes-officiels/programme/3eme-sec-sciences-exp/mathematiques.md`, section `## 2.N` de ton
chapitre (la trouver avec `grep -n '^## 2\.'`, la lire en entier). Aucun PDF. Rien hors des bornes ✅/⛔.
Notations et vocabulaire **du manuel**. Une erreur marquée `[sic]` ne se reprend jamais. Une valeur lue à
l'œil sur une figure n'est jamais une clé.

## À lire avant d'écrire
- `.claude/skills/content-engine/SKILL.md` et, dans ses `references/` : `content-schema.md`,
  `quality-bar.md`, `course-explanation.md`, `course-quality.md`, `course-figures.md`, `style-guide.md`,
  `math-and-notation.md`, `rewards-and-modes.md`, `expert-exercises.md` ; puis
  `.claude/skills/content-ecole-tn/SKILL.md` et `.claude/skills/prof-math-lycee/SKILL.md`.
- Forme : `content/math-bac-sciences-exp/03-derivabilite/` (tous les fichiers).
- Les chapitres déjà écrits de `content/math-3eme-sec-sciences-exp/` et le chapitre proche de
  `content/math-2eme-sec-sciences-info/` et de `content/math-bac-sciences-exp/` : change la **tâche**, pas
  seulement les nombres.

## À écrire
- `chapter.json` : `title` (titre — sous-titre), `description`, `displayOrder` = N, `domain`
  (« Analyse », « Géométrie », « Nombres complexes et trigonométrie » ou « Probabilités et statistiques »,
  donné dans ton message), `manuel` {code, pages}, `sources` (manuel CNP avec code et pages, puis fiche § 2.N).
- `cours.md` au patron de notion (ancrer → nommer → voir → exemple résolu → erreur typique → règle →
  `::: verifie`), **8 notions au plus**, figures SVG vraies (coordonnées calculées par script).
- `resume.md` : une puce par notion, dans l'ordre du cours.
- `quiz.json` (5 à 8 questions) et `exercices/01-pratique.json`, `02-boss.json`, `03-revision.json`,
  `04-defi.json` (6 questions chacun), au barème de `rewards-and-modes.md`. Pas de mission d'examen.

## Exigences mesurées à l'audit
- **Chaque clé recalculée par script** (python, sympy si présent) avant de rendre ; chaque distracteur aussi :
  aucun n'est juste, même sous une autre écriture, et chacun exécute une erreur précise.
- **Longueur** : la clé est strictement l'option la plus longue dans ≤ 20 % des questions du chapitre, et
  pas la plus courte non plus par système. Mesure avec `chk.sh`. Options de même forme.
- Tout théorème donné avec ses hypothèses ; aucune règle en absolu ; cours, exemples, pièges et résumé
  d'accord entre eux ; légende qui ne cite que ce qui est dessiné.
- Pas d'option absurde, synonyme, « consensus » ou seule marquée ; pas d'explication qui cite une option
  par lettre ou rang ; pas de question qui en révèle une autre ou qui rejoue un `::: verifie` ;
  pas de difficulté 3 sur du rappel ; rien de testé qui ne soit enseigné ; pas deux questions à même tâche.
- Pas de LaTeX : Unicode. Calculable à la main. **Notation unique de la matière** : intervalles et couples au
  point-virgule (`[a ; b]`, `]−∞ ; 2[`, `M(x ; y)`), virgule décimale (`1,25`), vrai signe moins `−`.

## Contrôle
`bash FableEtudes/campagnes/math-3eme-sec-sciences-exp/chk.sh NN` : 0 erreur (l’étage `5-fresh` peut échouer sur le chapitre incomplet
d’un autre auteur : le relancer à la fin, sans toucher à ce chapitre), avertissements de ton
chapitre traités. Étiquette d'erreur : réutilise celles de `content/misconceptions.json` (`math.*`) ; si
aucune ne convient, ajoute-la au format existant par insertion ciblée, après avoir relu le fichier.
Ni `content:gates`, ni `content:catalogue`, ni `content:build`, ni git.

## Rapport (court)
Notions, nombre de questions, taux de clé la plus longue, étiquettes ajoutées, doutes.

## Leçons du chapitre pilote (audit du ch.01) — à appliquer d'emblée
1. **Table piège → question → option** : chaque piège du cours a au moins un distracteur qui l'exécute.
2. Aucun « seul », « toujours », « jamais » dans un `retenir`, une règle ou une légende sans l'avoir
   confronté à tout le cours et aux cas limites (λ > 0, valeur nulle, borne).
3. Un distracteur = **un calcul faux précis** que tu sais écrire ; jamais une combinaison de mots.
4. L'étiquette d'erreur décrit l'erreur réelle de l'option.
5. Tout terme d'un énoncé est défini dans le cours avant son premier emploi.
6. **Regarde chaque figure rendue** (`content:figures:preview`, ou Chromium) : étiquette sur la bonne
   courbe, aucune graduation barrée par un tracé, tout repère cité est marqué.
7. Une question ne rejoue ni la tâche ni la réponse d'un exemple ou d'un `::: verifie`.
8. Pars des ✅ INCLUS de la fiche, pas seulement de la liste des notions ; chacun est enseigné ou exercé.
9. Si une affirmation est indécidable, demande ce qu'on peut « déduire à coup sûr ».
10. Plusieurs questions font lire une courbe ou un tableau quand le chapitre s'y prête.
