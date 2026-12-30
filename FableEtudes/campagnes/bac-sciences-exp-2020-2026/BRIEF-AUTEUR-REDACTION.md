# Consigne — chapitre « Réussir l'épreuve : rédiger sa copie », Bac Sciences expérimentales

**Le besoin.** Au Bac, l'élève rédige ; sur le portail, il clique. Ce chapitre lui montre, sur des questions types de la matière, **ce que le
correcteur attend** (étapes, justification, unité, conclusion), puis le fait rédiger sur papier et comparer.

Lis d'abord : `content-engine/SKILL.md` et ses `references/` (`content-schema.md`, `quality-bar.md`, `course-explanation.md`, `lecons-des-audits.md`,
`rewards-and-modes.md`, `math-and-notation.md`, `course-figures.md`), le skill `prof-<matière>-lycee`, les transcriptions de
`content/programmes-officiels/examens-nationaux/bac-sciences-exp/` (sessions 2020-2026 surtout), et un chapitre publié de la matière pour le ton.

## Le cours (`cours.md`) — 5 à 7 sections, une par question type
Chaque section suit le patron de notion, au service de la rédaction :
- **ancrage** : la question officielle, citée avec sa session ;
- `::: exemple` : **la copie modèle**, écrite comme l'élève doit l'écrire, étape par étape ; après chaque étape, en italique, ce que le correcteur y cherche ;
- `::: piege` : une copie réaliste qui perd des points, la ligne fautive ou manquante, la correction ;
- `::: methode` : la liste de contrôle, 3 à 5 points, réutilisable sur toute question de ce type ;
- `::: verifie` « Rédige sur ta feuille : … » : une **autre** question officielle ; après le `---`, la copie attendue et une grille
  « compte tes points » (une ligne par élément attendu) ;
- `::: retenir` : une phrase.
Première section ou introduction : comment utiliser ce chapitre (papier, crayon, chronomètre), et la gestion des 3 heures selon le barème imprimé.

## Barème : ne rien inventer
Les sujets impriment les points **par exercice** seulement. Les points **par question** ne sont officiels que pour les sciences physiques, session principale
2025 (`## Corrigé officiel et barème` de sa transcription) : cite-les alors comme tels. Partout ailleurs, écris « éléments attendus » et dis une fois, dans
l'introduction, que la grille est celle du portail, pas celle du Ministère. N'attribue jamais une exigence au « Ministère » sans source.

## Les exercices
`quiz.json` et quatre exercices (en-têtes et récompenses canoniques) qui font **juger et construire une copie**, pas recalculer :
`01-pratique` (d2), `02-boss` (d3), `03-revision` (d2, `practice`, 75 XP), `04-defi` (d4). Formats : `ordering` (remettre les lignes d'une rédaction en ordre),
`multi` (« quels éléments manquent à cette copie ? »), `mcq` (« quelle phrase de conclusion est complète ? », « à quelle ligne la copie perd-elle ses points ? »),
`matching` (consigne ↔ ce qu'elle demande : justifier, déduire, vérifier, montrer, calculer), `numeric` avec chiffres significatifs. Chaque énoncé porte la copie
à juger en entier et se lit seul. Une seule réponse défendable : un élément « manquant » doit être indispensable, pas une affaire de goût.
Aucune copie du cours ne se rejoue. `resume.md` : les listes de contrôle seulement.

`chapter.json` : `title`, `description`, `displayOrder` (à la suite), `domain` « Préparer l'épreuve », `sources[]` (transcriptions officielles), `coursePitfalls` réels.
Ajoute aussi le chapitre à `content/programmes-officiels/manifest/bac-sciences-exp.json`, dans ta seule matière (`{ "slug": …, "notion": "Réussir l'épreuve : rédiger sa copie" }`).

Tout calcul et toute démonstration de copie modèle se vérifient deux fois, par script quand c'est possible. Valide comme dans `BRIEF-AUTEUR-MISSIONS.md`,
plus `npx prettier --check` sur tes fichiers. Pas de commit, pas de sous-agent. Rapport court : questions types choisies, sessions citées, doutes.

## Leçons du premier audit (maths, 2026-12-30) — à appliquer d'emblée
- **La copie modèle respecte sa propre liste de contrôle** : chaque élément de la `methode` et de la grille « compte tes points » se retrouve écrit, avec ses mots,
  dans la copie. Relis-les face à face. Aucune valeur, limite ou formule ne tombe sans la ligne qui la justifie ; ce que l'énoncé n'admet pas se prouve.
- **La copie fautive ne contient que l'erreur annoncée** : tout le reste y est correct et complet.
- **Ce qu'on demande de dresser se dresse** : un tableau est un tableau, un schéma une figure, pas un récit.
- **Écris comme sur une copie** : AB⃗, ∫₀¹, unités, symboles du cours de la matière ; pas de paraphrase en toutes lettres.
- **Guillemets seulement pour du texte imprimé mot à mot.** Texte condensé ⇒ style indirect.
- Un commentaire « _Le correcteur cherche : …_ » après **chaque** étape. L'introduction dit : une section par séance ; et explique « montrer », « vérifier », « déduire », « justifier », « calculer ».
- Tableau : trois colonnes au plus à 390 px, sinon en lignes.
- Dans les exercices, une copie proposée comme bonne doit l'être entièrement, sinon une deuxième réponse devient défendable.

## Écriture des formules (moteur du 2026-12-30)
L'application compose fractions, indices, exposants, radicaux et vecteurs à partir du texte habituel (pas de LaTeX). Parenthèses autour de tout numérateur,
dénominateur ou exposant composé : (x + 1)/2, 1/(2x), e^(−t/τ), √(x² + 1). u_C et x_max s'affichent en indice. Vecteur : lettre(s) puis U+20D7 (F⃗). Unités,
probabilités p(A/B) et couples NH₄⁺/NH₃ restent sur une ligne.
