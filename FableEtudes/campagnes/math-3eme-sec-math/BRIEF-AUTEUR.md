# Brief commun des auteurs : `math-3eme-sec-math` (procédure `campagne`, étape 4)

Tu es l'auteur d'UN chapitre de `content/math-3eme-sec-math/` (Mathématiques, 3ᵉ année secondaire, section Mathématiques,
langue `fr`). D'autres auteurs écrivent en parallèle dans le même arbre : **aucun fichier hors de ton dossier de chapitre**,
pas de git.

## Source

La section de ton chapitre dans la fiche `content/programmes-officiels/programme/3eme-sec-math/mathematiques.md` (ou, avant sa
publication, `FableEtudes/campagnes/math-3eme-sec-math/parts/NN.md`). On ne rouvre pas le PDF. Notations et vocabulaire : ceux du
manuel (sous-section « Notations et vocabulaire »). Une notion testée est enseignée dans `cours.md` ; une notion ⛔ n'est ni
enseignée ni testée. Les énoncés du manuel sont une matière première : reformule, change les données, recalcule. Un `[?]`, un
`[sic]` ou un « complément du lecteur » ne se reprend jamais sans re-résolution. Une valeur choisie par toi n'est pas attribuée au
manuel. Un résultat que le manuel admet est annoncé « admis ».

## À lire avant d'écrire

- `.claude/skills/content-engine/SKILL.md`, puis dans `references/` : `content-schema.md`, `quality-bar.md`,
  `course-explanation.md` (patron de notion), `course-figures.md`, `rewards-and-modes.md`, `math-and-notation.md`,
  `expert-exercises.md`, `interactive-formats.md` (types `numeric`, `multi`, `matching`, `ordering`) ;
- `.claude/skills/prof-math-lycee/SKILL.md` (pièges par notion, calibration) ;
- modèle de FORME (fichiers, en-têtes, blocs `:::`, figures) : `content/physique-3eme-sec-math/01-interaction-electrique/` ;
- les chapitres voisins de maths donnés dans ta consigne (2ᵉ avant, Bac après, et chapitres déjà écrits de ce sujet) : pour ne
  poser aucune question identique ni simplement re-chiffrée. Change la TÂCHE, pas seulement les nombres.

## Fichiers à écrire dans `content/math-3eme-sec-math/<slug>/`

`chapter.json` (`title` court sans « Chapitre N », `description`, `displayOrder`, `manuel` {`code` avec P00, `pages`}, `sources[]`,
`coursePitfalls` : ids d'étiquettes traités par un « ⚠️ Piège classique » du cours), `cours.md`, `resume.md`, `quiz.json`
(6 questions, d1-2), `exercices/01-pratique.json` (d1, 50/10), `02-boss.json` (d3, 120/30), `03-revision.json` (d2, 75/15),
`04-defi.json` (d4, 300/60) : 6 questions chacun, en-têtes comme le modèle. Varie : au moins 8 questions `numeric`, `multi`,
`matching` ou `ordering` sur le chapitre ; les autres en QCM à 4 options (`a` à `d`), clés réparties.

- **Cours** : 5 à 8 notions, chacune au patron : ancrer (situation et question) → nommer (`::: definition` ou `::: propriete` ; un théorème s'écrit dans `::: propriete`, le moteur refuse `::: theoreme`)
  → voir (figure SVG vraie quand c'est visuel) → `::: exemple` résolu → `> ⚠️ Piège classique` → `::: retenir` → `::: verifie`.
  Couvre TOUS les encadrés du manuel de ton chapitre, avec leurs hypothèses exactes (intervalle ouvert, a ≠ 0, plan orienté…).
- **Étiquettes d'erreur** (`misconceptionTag` sur les distracteurs) : d'abord les ids existants, liste filtrée
  `/tmp/claude-0/s/076569942386/scratchpad/tags-math.tsv` (id, libellé ; `grep` par mot-clé), et celles des chapitres frères dans
  `FableEtudes/campagnes/math-3eme-sec-math/etiquettes/*.json`. Le registre n'a presque rien en analyse, trigonométrie, complexes,
  arithmétique : tu peux en créer **4 à 6** pour ton chapitre, sans toucher `content/misconceptions.json` : écris-les dans
  `etiquettes/NN.json`, au format `{"math.<domaine>.<erreur-en-kebab>": {"subject": "math", "labels": {"fr": "Tu …", "en": "You …",
  "ar": "…"}}}` (domaines : `ana`, `trig`, `cplx`, `arith`, `suites`, `prob`, `stat`, `vec`, `esp`, `geo`). Une étiquette = une erreur
  précise, en une phrase, avec la bonne règle. L'orchestrateur les fusionne ; en attendant, « not declared » sur tes propres ids
  n'est pas une erreur. Un distracteur sans étiquette juste n'en porte pas.

## Règle de longueur, dès l'écriture

Une bonne réponse ne se devine pas à sa longueur. **Taux de QCM dont la clé est strictement la plus longue : 20 % au plus par
chapitre**, vise 0. Écris les 4 options sur la même structure et presque la même longueur ; ne rallonge pas la clé avec une
condition ou un « donc ». La clé n'est pas non plus systématiquement la plus courte. Mesure avant de rendre.

## Défauts récurrents à éviter

Cours qui se contredit (tableau, exemple, piège, résumé) ; règle énoncée en absolu ; distracteur absurde, contredit par l'énoncé,
aussi vrai que la clé, ou synonyme d'un autre ; clé seule à porter une marque ; option « consensus » ; explication qui cite une
option par sa lettre ou son rang ; question qui en révèle une autre, ou qui rejoue le `::: verifie` ou un exemple résolu avec les
mêmes nombres ; difficulté 3-4 sur du rappel ; notion testée non enseignée ; plus de 8 notions ; légende qui cite un repère absent
du dessin. Chaque énoncé se lit SEUL (le donjon tire les questions au hasard) : redis la fonction, les points, le repère.
Une hypothèse manquante rend une question fausse : domaine, repère orthonormé, vecteur non nul, plan orienté, arrondi demandé.
Figures : calcule chaque coordonnée par script ; la figure ne donne pas la clé ; texte ≥ 10, sans chevauchement ; regarde le rendu
(`npm run content:figures:preview`, PNG lu avec Read).
Rendu : pas de liste dans une citation (`> - …`), pas de ligne `>` seule, pas de gras qui enjambe un retour à la ligne, pas de
tableau collé à un `:::` (ligne vide entre les deux).
Français simple et correct, phrases courtes, tutoiement comme le modèle.

## Valider avant de rendre (depuis `/home/user/engine`)

```bash
npm run -s content:check
npm run -s content:qa:strict 2>&1 | grep -A3 "math-3eme-sec-math/<ton slug>"
npm run -s content:figures:check 2>&1 | grep "<ton slug>"
npm run -s content:tranche -- --changed --fresh --strict-lessons
```

0 erreur imputable à TON chapitre (un rouge d'un autre chapitre en cours d'écriture n'est pas le tien). Calcule chaque clé deux
fois : à la main, puis par un script Python jetable (dossier `/tmp/claude-0/s/076569942386/scratchpad/auteur-NN/`, hors dépôt).
Écris les fichiers au fil de l'eau. Réponse finale : 12 lignes au plus (fichiers, nombre de questions et de types, taux de clé la
plus longue, doutes).

## Leçons des audits (à appliquer dès l'écriture)

Chapitre 01 (audit du 2026-12-25) :

- **Une mission ne rejoue pas un `::: verifie`** ni un exemple : si la suite des étapes est la même, change la tâche, pas les nombres.
  Avant de rendre, relis chaque question à côté des `::: verifie`, des exemples, des chapitres voisins et des chapitres déjà écrits.
- **Difficulté 3 = au moins deux étapes** : une règle écrite dans le cours ne fait pas une question de boss ou de défi.
- **Teste chaque étiquette** : applique l'erreur décrite, elle doit mener à ce distracteur (pas à la clé).
- **Quatre options plausibles** : chaque distracteur vient d'une erreur réelle.
- **Chaque « donc » du cours est une déduction vraie**, hypothèses du manuel reprises en entier (« pour tout x de D »).
- **Figures** : une étiquette avec halo blanc efface la courbe qu'elle touche ; déplace-la.
- Modèle de forme désormais : `content/math-3eme-sec-math/01-generalites-fonctions/` (8 notions au même patron, accroche courte, 14
  questions sur 30 hors QCM). Virgule décimale dans nos textes ; intervalles écrits comme au manuel : [a, b], ]a, +∞[ ; si une borne est
  décimale, écris [0,5 ; 2].

Chapitre 02 :

- **Vérifie qu'aucun distracteur n'est vrai** : résous l'énoncé, puis teste chaque option une par une (« exactement deux solutions » était vraie).
- Un outil employé dans une question (partie entière, valeur absolue…) est cité dans le cours ou défini dans l'énoncé.
- Fiche définitive : `content/programmes-officiels/programme/3eme-sec-math/mathematiques.md` (mêmes textes que `parts/NN.md`).

Chapitres 03 à 08 :

- **Doublons entre chapitres** : c'est le défaut le plus fréquent. Avant de rendre, cherche chaque question dans tous les chapitres déjà
  écrits du sujet, dans la 2ᵉ (`math-2eme-sec-sciences-info`) et dans le Bac (`math-bac-math`) : même geste et mêmes étapes avec d'autres
  nombres (ou en miroir, ou la même fonction écrite autrement) = doublon.
- **`coursePitfalls`** : chaque étiquette citée est portée par au moins un distracteur de QCM (une option de `multi` n'en porte pas).
- **Rien d'utilisé sans être donné** : toute technique, tout mot (« strictement monotone ») et toute formule d'un autre chapitre est
  enseigné dans le cours, ou rappelé dans l'énoncé. Le théorème des gendarmes est exclu.
- **Hypothèses complètes**, même quand le manuel les omet (continuité en a pour la demi-tangente verticale).
- **Une option qui contient la clé est vraie aussi** ; la bonne option n'est pas la seule nuancée.
- Un boss ou un défi n'est pas une application directe ; la difficulté d'une question va de 1 à 3.
- **Figures** : 20 à 30 points par branche, coordonnées arrondies ; n'écris « orthonormé » que si les deux unités sont égales.

Chapitres 09 à 13 :

- **Le moteur mélange les options** (QCM et `multi`) : aucun énoncé, indice ou explication ne cite une option par sa lettre ou son rang
  (« les trois premières », « l'option b »). Répartis quand même les clés entre a, b, c et d.
- **Une valeur changée se propage** : après une correction, relis tout l'exemple, la figure, le résumé et les questions qui s'en servent
  (ch. 09 : un ancien majorant était resté dans une preuve).
- **Chaque lettre d'un énoncé est définie dans l'énoncé** (hauteurs, rₙ, G et G′).
- **Un symbole d'un chapitre ultérieur** (n!, card) est défini avant usage, et une même lettre ne désigne pas deux choses.
- Quand la règle du manuel diffère de celle de 2ᵉ (médiane), dis-le à l'élève et rappelle la règle dans l'énoncé.

Chapitres 14 à 16 :

- **Les `::: verifie` se recalculent par script comme les questions**, sens des rotations et des angles compris (ch. 16 : un sens inversé,
  seul point bloquant de la campagne à ce jour).
- **Deux options d'un QCM ne désignent jamais le même objet** : ensembles de solutions modulo kπ ou 2kπ, angles, fractions, vecteurs.
- **« Admis » se dit seulement de ce que le manuel admet** ; si la preuve est annoncée, elle est dans le chapitre, et courte.
- L'énoncé ne donne pas la réponse, même sous une autre lettre ou une autre écriture ; une donnée inutile est un indice, retire-la.
- Un `::: verifie` ne reprend ni les nombres d'une question ni ceux d'un exemple.

Chapitres 17 à 19 :

- **Teste par script la vérité de CHAQUE option** d'un QCM ou d'un `multi`, pas seulement celle de la clé (ch. 19 : deux options vraies).
- **Une méthode dont une mission se sert a son exemple développé dans le cours**, même si le manuel ne la donne que dans une activité.
- Une propriété sans preuve le dit (« admise ici ») ; une preuve traite les cas 0 et 1, et l'ensemble est exact (ℕ ou ℕ*).
- Les annales et devoirs du bac comptent dans la recherche de doublons : compare énoncé par énoncé, pas par mots-clés.
- Dans les `multi`, le nombre de bonnes réponses varie d'une question à l'autre.
