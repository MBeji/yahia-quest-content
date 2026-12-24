# Consigne commune — auteur d'un chapitre neuf, SVT, Bac Sciences expérimentales

Tu écris **un seul chapitre**, en entier et d'un seul passage, dans le corpus /home/user/yahia-quest-content. Le moteur est cloné dans /home/user/engine, et son dossier `content/` est un lien vers ce corpus. D'autres auteurs écrivent en même temps les autres chapitres de la tranche : ne touche jamais à leurs dossiers.

## Ta source unique : la fiche
- Fichier : /home/user/yahia-quest-content/content/programmes-officiels/programme/bac-sciences-exp/svt.md
- Lis la section de ton chapitre (indiquée dans ton message) et la partie du §6 qui le concerne : erreurs scientifiques du manuel, contradictions internes, valeurs lues à l'œil.
- N'ouvre aucun PDF.
- Le programme officiel gagne : rien d'inventé, rien hors des bornes ✅/⛔.
- **Une erreur du manuel marquée `[sic]` ne se reprend jamais.** Écris la version scientifiquement juste, ou évite le point.
- Quand le manuel se contredit, n'en fais pas une question.
- Une valeur lue à l'œil sur un graphique ne devient jamais une clé exacte.

## Ce que tu lis avant d'écrire
1. Règles d'écriture (dossier /home/user/yahia-quest-content/.claude/skills/) :
   - `content-engine/SKILL.md`
   - `content-engine/references/` : `content-schema.md`, `quality-bar.md`, `course-explanation.md` (patron de notion), `course-quality.md`, `course-figures.md`, `style-guide.md`, `rewards-and-modes.md`, `expert-exercises.md`
   - `content-ecole-tn/SKILL.md`
   - `prof-svt-lycee/SKILL.md`
2. **Modèle de forme** dans la même section de lycée : un chapitre récent complet, par exemple /home/user/yahia-quest-content/content/chimie-bac-sciences-exp/01-avancement-reaction-chimique/ (chapter.json, cours.md, resume.md, quiz.json, quatre exercices). Pour le ton et les figures de SVT, lis un cours de /home/user/yahia-quest-content/content/svt-3eme-sec-sciences-exp/ (09-regulation-glycemie).
3. **Les chapitres déjà écrits de cette matière** : /home/user/yahia-quest-content/content/svt-bac-sciences-exp/ (s'il y en a), et les chapitres voisins de 3ème, /home/user/yahia-quest-content/content/svt-3eme-sec-sciences-exp/ (10 à 14 génétique, 17 évolution) : change la **tâche**, pas seulement le décor.

## Ce que tu écris
Dossier : /home/user/yahia-quest-content/content/svt-bac-sciences-exp/<ton slug>/

- **`chapter.json`** :
  - `title` : titre avec sous-titre, dans le style des chapitres du corpus ;
  - `description` : liste précise des notions ;
  - `displayOrder` : ton numéro de chapitre ;
  - `domain` : le thème du manuel (Reproduction humaine et santé · Génétique · Évolution biologique · Neurophysiologie · Immunité) ;
  - `manuel` : `{"code": "225432P00", "pages": "X-Y"}` ;
  - `sources` : d'abord « Programme officiel — Sciences de la vie et de la Terre, 4ème année de l'enseignement secondaire (section Sciences expérimentales), CNP Tunisie ; manuel élève 225432 (<titre du chapitre>, p.X–Y) », puis « Transcription du programme officiel — content/programmes-officiels/programme/bac-sciences-exp/svt.md (§T<n>) ».
- **`cours.md`**, au patron de notion. Pour chaque notion : ancrer → nommer → voir → exemple résolu → erreur typique → règle → `::: verifie`.
  - Au plus 8 notions.
  - En SVT, l'« exemple résolu » est souvent **l'exploitation d'un document** : un tableau de résultats ou une expérience, avec la démarche analyser → interpréter → conclure. Reprends les documents de la fiche (données exactes, source citée) ou des données d'illustration annoncées comme telles.
  - Figures en SVG inline selon `course-figures.md` : schémas légendés, graphiques avec axes et unités, tableaux. Chaque légende ne cite que ce qui est dessiné.
- **`resume.md`** : une puce par notion, dans l'ordre du cours.
- **`quiz.json`**.
- **Les quatre exercices**, dans `exercices/` : `01-pratique.json`, `02-boss.json`, `03-revision.json`, `04-defi.json`. Le défi monte vers l'exploitation de documents et le raisonnement expérimental, comme dans les exercices du manuel de la fiche.
- **Aucune mission d'examen dans cette passe** : elles suivent, dans une seconde consigne (`BRIEF-AUTEUR-EXAMENS.md`). Numérote donc tes quatre exercices 01 à 04, displayOrder 1 à 4. Tu peux lire les sujets officiels de `content/programmes-officiels/examens-nationaux/bac-sciences-exp/svt/` pour calibrer le niveau, sans en reprendre un exercice.

## Défauts récurrents à éviter (mesurés par les audits de 2026)
- Cours qui se contredit (tableau, exemple, piège, résumé).
- Règle énoncée en absolu.
- Distracteur absurde, contredit par l'énoncé, ou synonyme d'un autre.
- Clé la plus longue, la plus courte, ou seule marquée.
- Option « consensus ».
- Explication qui cite le rang d'une option.
- Question qui en révèle une autre, ou qui rejoue le `::: verifie`.
- Difficulté 3 sur du rappel.
- Notion testée mais non enseignée.
- Plus de 8 notions.
- Légende qui cite un repère absent du dessin.
- Valeur d'illustration non annoncée comme telle.

Refais chaque calcul (proportions, distances génétiques, probabilités, vitesses de conduction, sommations…). Un script Python est le bienvenu pour vérifier.

## Validation : obligatoire, sur ton seul chapitre
Lance depuis /home/user/engine :
```
npm run content:check
npm run content:qa:strict
npm run content:figures:check
npm run content:tranche -- --changed --fresh --strict-lessons
```
- 0 erreur dans ton chapitre ; les warnings qui le concernent sont traités.
- Étiquettes : cherche d'abord dans `content/misconceptions.json` (préfixes `bio.`). S'il en manque une, ajoute-la SEULEMENT par `python3 /tmp/claude-0/s/090884636293/scratchpad/svt/addtag.py <id> "<fr>" "<en>" "<ar>"` (verrou : d'autres auteurs écrivent en même temps). Nouvelles familles : `bio.spermato`, `bio.cycle`, `bio.procreation`, `bio.brassage`, `bio.heredite`, `bio.evol`, `bio.neurone`, `bio.reflexe`, `bio.muscle`, `bio.pression`, `bio.drogue`, `bio.soi`, `bio.immun`, `bio.allergie`, `bio.vih`. Le libellé dit l'erreur exécutée, à la 2ᵉ personne ; `subject` = bio.
- Ne lance ni `content:gates`, ni `content:catalogue`, ni `content:build`.
- Pas de SQL, pas de commit, pas de changement de branche.

## Rapport final
- Les fichiers écrits.
- Les notions.
- Le nombre de questions par fichier.
- La sortie résumée des commandes.
- Tes doutes : erreur du manuel évitée, borne interprétée.
