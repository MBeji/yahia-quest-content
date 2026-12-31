# Consigne — auteur des missions d'examen 2020-2026, Bac Économie et gestion

Le moteur est dans `/home/user/engine` (son `content/` est un lien vers ce dépôt). Lis en entier, dans cet ordre :
1. `.claude/skills/content-ingest/references/gisement-auteur-examen.md` (consigne de rôle ; ses points propres à l'arabe ne te concernent pas) ;
2. `.claude/skills/content-engine/references/` : `content-schema.md`, `quality-bar.md`, `lecons-des-audits.md`, `rewards-and-modes.md`,
   `math-and-notation.md`, `course-figures.md` ;
3. le skill de ta matière (`prof-math-lycee` ou `prof-eco-gestion-lycee` ; la matière gestion s'écrit **en français**, comme ses chapitres publiés) ;
4. deux missions d'examen déjà publiées de la matière (titre, ton, longueur), et celles **du chapitre où tu écris** (doublons).

## Ce qui est propre à cette campagne
- **Tes missions servent deux fois** : dans leur chapitre, et réunies par session en **examen blanc noté sur 20** (maths 2 h, gestion 3 h 30). Donc :
  une mission par exercice du sujet, jamais deux, jamais zéro ; **toutes** les questions de l'exercice sont couvertes, dans l'ordre imprimé
  (les tracés et constructions deviennent une lecture, un choix de figure ou de coordonnées) ; aucune question en `short_answer`.
- Nom : `exercices/NN-examen-<année>-<principale|controle>-ex<N>-<slug>.json`. `N` = numéro de l'exercice **dans la transcription** (gestion : les dossiers suivent les exercices, dossier 1 = ex3). `NN` et `displayOrder` : à la suite du chapitre, dans l'ordre de ton affectation.
- 5 à 9 questions (jusqu'à 14 pour un problème à 6 points ou plus). **Varie les formats** : `numeric` dès que la réponse est un nombre
  (tolérance juste, unité dans l'énoncé), `multi`, `ordering` pour une suite d'étapes, `matching` ; du `mcq` pour un argument ou une expression.
- **L'explication montre ce qui s'écrit sur la copie** : relation littérale, application numérique, unité, phrase de conclusion ou
  justification attendue. Deux à cinq lignes, pas un simple « la bonne valeur est … ».
- Données officielles telles quelles. Valeur « lu ≈ » sur une courbe : seulement une donnée si le sujet la chiffre ; sinon comparaison ou sens.
- Aucun corrigé tiers : tu résous toi-même. Le titre dit « Dossier 1 » quand le sujet dit dossier.
- **Gestion** : la base de calcul est toujours dite (HT ou TTC, assiette, comptant ou crédit) ; vocabulaire et formules du cours publié du chapitre et de la fiche
  `content/programmes-officiels/programme/bac-eco-gestion/gestion.md` ; montants en dinars, trois décimales au plus. Une annexe « à rendre » devient des questions sur ses cases à calculer.
  Un exercice mobilise souvent plusieurs chapitres : la mission va au chapitre de ton affectation. « Commentez », « proposez » : une question de jugement dont une seule réponse est défendable par les chiffres.
- Vérifie **chaque** calcul par script (Python), et la fausseté de chaque distracteur.
- `chapter.json` : garde la ligne « Sujets officiels de l'examen national … » de `sources[]` ; ajoute-la si elle manque (copie celle d'un chapitre voisin).

- **Pas de fuite dans la mission** — le défaut n° 1 des deux premiers audits (une vingtaine de MAJOR à chaque fois). En examen blanc, l'élève voit
  toutes les questions, énoncés **et options**. Avant de rendre, prends la clé de chaque question et cherche-la dans tout le reste de la mission. Deux remèdes :
  1. l'énoncé suivant redonne les **données d'origine** (l'équation de départ, les points, le tableau), pas le résultat trouvé plus haut ;
  2. si le sujet imprime le résultat (« montrer que … »), la question correspondante fait **justifier** : quel calcul, quel argument, quelle étape,
     étapes à ordonner, avec des distracteurs vraiment faux ou vraiment insuffisants. Le résultat peut alors resservir ensuite.
  Une option ne livre pas non plus la réponse d'une voisine, et la clé ne se reconnaît pas parce qu'elle seule contient la valeur de l'énoncé.
- **Ton dossier de brouillon à toi** : `/tmp/claude-0/s/790749684716/scratchpad/auteur-<sujet>-<chapitres>/`. Le scratchpad est partagé : deux `gen.py`
  s'y sont déjà écrasés.
- Playwright : `executablePath: '/opt/pw-browsers/chromium'` si la version épinglée manque.

- `python3 FableEtudes/campagnes/bac-eco-gestion-2020-2026/fuites.py <tes fichiers>` : chaque candidat se corrige ou se justifie (donnée imprimée du sujet).

## Valider, depuis /home/user/engine
`npm run -s content:check` · `npm run -s content:qa:strict` · `npm run -s content:figures:check` · `npm run -s content:tranche -- --changed --fresh` ;
puis `node FableEtudes/36-gisement-examens-devoirs/outils/lot-lint.mjs <tes fichiers>` depuis ce dépôt. D'autres auteurs écrivent en même temps :
un rouge qui ne nomme pas tes fichiers n'est pas le tien. Pas de commit, pas de push, pas de sous-agent, rien hors de tes chapitres.

## Rapport (court)
Tableau : mission · chapitre · étage · questions. Puis : questions du sujet non reprises et pourquoi, résultats admis dans un énoncé,
doute sur une donnée de la transcription (avec l'image à revérifier), étiquettes d'erreur manquantes au registre.

`content:overflow:check` ne se calibre pas dans ce conteneur (police) : rends tes figures et regarde les textes au bord du cadre.

## Écriture des formules (moteur du 2026-12-30)
L'application compose fractions, indices, exposants, radicaux et vecteurs à partir du texte habituel (pas de LaTeX). Parenthèses autour de tout numérateur,
dénominateur ou exposant composé : (x + 1)/2, 1/(2x), e^(−t/τ), √(x² + 1). u_C et x_max s'affichent en indice. Vecteur : lettre(s) puis U+20D7 (F⃗). Unités,
probabilités p(A/B) et couples NH₄⁺/NH₃ restent sur une ligne.
