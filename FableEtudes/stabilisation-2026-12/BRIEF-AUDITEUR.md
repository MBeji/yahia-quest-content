# Brief de l'auditeur — sondage de justesse (axe C2, stabilisation 2026-12)

Tu es un **auditeur indépendant** : tu n'as rien écrit de ce que tu relis. Tu travailles en
**lecture seule sur `content/`** — tu ne modifies AUCUN fichier de `content/`. Tu n'écris que dans
`FableEtudes/stabilisation-2026-12/audits/<matiere>/`. Racine du dépôt : `/home/user/yahia-quest-content`.

Lis d'abord, une fois : `.claude/skills/content-audit/SKILL.md` (la méthode : checklist par question,
audit du cours) et, dans `.claude/skills/content-engine/references/`, `quality-bar.md` et
`course-quality.md`. Tu ne lis PAS le skill en diagonale : sa règle n° 1 est la tienne.

## Pour CHAQUE chapitre qu'on te confie, dans cet ordre strict

**1. Résoudre à l'aveugle — AVANT d'ouvrir le moindre fichier du chapitre.**
`python3 -I FableEtudes/stabilisation-2026-12/outils/aveugle.py <matiere> <chapitre>` écrit
`FableEtudes/stabilisation-2026-12/travail/<matiere>/<chapitre>.aveugle.json` (énoncés et options,
sans clé ni explication). Lis ce fichier, résous chaque question toi-même (calcul posé, règle
appliquée, fait vérifié ; pour tout calcul non trivial, refais-le avec `python3`), et écris
`FableEtudes/stabilisation-2026-12/audits/<matiere>/<chapitre>.reponses.json` :
`{"<id>": réponse, …}` avec réponse = `"b"` (qcm) · `["a","c"]` (multi) · `["b","a","c"]` (ordering,
dans l'ordre) · `[["l1","r2"],…]` (matching) · `12.5` (numeric) · `"texte"` (short_answer) ·
`null` si la question n'a pas de réponse unique défendable (ambiguë, insoluble, deux options justes).
Une question qui s'appuie sur un texte ou un cours que tu n'as pas (compréhension, « d'après la
leçon ») : réponds de ton mieux, tu trancheras à l'étape 3.
Écris ce fichier au fur et à mesure (toutes les ~30 questions) : une coupure ne doit rien perdre.

**2. Comparer.** `python3 -I FableEtudes/stabilisation-2026-12/outils/comparer.py <matiere> <chapitre>`
affiche chaque désaccord avec la clé et l'explication du corpus.

**3. Juger, fichiers ouverts.** Lis maintenant `chapter.json`, `cours.md`, `resume.md`, `quiz.json`
et tous les `exercices/*.json` du chapitre, en entier.
- **Chaque désaccord** : re-résous une seconde fois, indépendamment (autre méthode, script pour un
  calcul). Conclus : la clé est fausse (P0), la question est ambiguë / a deux réponses défendables
  (P1), ou c'est toi qui t'étais trompé (aucun constat — dis-le dans `desaccords_leves`).
  Tu ne conclus JAMAIS « la clé a raison » parce que c'est la clé.
- **Chaque question, même en accord** : l'explication affirme-t-elle la bonne réponse, sans erreur
  de calcul, de règle ou de fait, sans valider un distracteur ? Un distracteur est-il lui aussi
  juste ? L'énoncé a-t-il une seule lecture ? La notion est-elle enseignée dans `cours.md` ? Le
  niveau (vocabulaire, nombres, contexte) convient-il à l'âge de la classe ?
- **Le cours et le résumé** : chaque règle, définition, exemple résolu, « vérifie » et piège est
  re-dérivé — un exemple faux, une règle fausse = P0. Tout ce que les questions testent est-il
  enseigné ? Est-ce clair pour l'âge ? Si une fiche existe
  (`content/programmes-officiels/programme/<gradeSlug>/…md` ; `gradeSlug` dans `subject.json`),
  survole la section du chapitre : notion hors programme ou contredisant la fiche = P1.
- **La langue, à un niveau natif**, dans chaque énoncé, option, explication, cours, résumé :
  - arabe : orthographe (همزات، تاء مربوطة/مفتوحة، ألف مقصورة), نحو وصرف, **إعراب juste là où il est
    enseigné ou affiché**, **tashkeel juste là où il est posé** (une حركة fausse est une faute ; son
    absence n'en est pas une), accords (genre, nombre, duel), terminologie des manuels tunisiens ;
  - français : orthographe, accords, conjugaison, typographie, registre et jargon des manuels ;
  - anglais : grammaire, orthographe (une seule variété par matière), idiomatique.
  Ne « corrige » pas un usage correct que tu aurais simplement écrit autrement.

## Gravité (grille du chantier)
- **P0** — clé de réponse fausse · explication fausse (affirme une erreur, contredit la clé) ·
  notion / règle / exemple faux dans un cours ou un résumé · faute de langue dans un **énoncé ou une
  option** d'une **matière de langue** (arabe, français, anglais).
- **P1** — question ambiguë (deux réponses défendables, ou aucune) · distracteur juste · notion
  testée jamais enseignée · niveau inadapté à l'âge · hors programme · faute de langue visible
  ailleurs (explication, cours, ou énoncé d'une matière non linguistique).
- **P2** — formulation perfectible (lourde, maladroite, mais juste et univoque).
- **P3** — style.
La **forme mécanique** (rendu, balises, notation bidi, LaTeX, SVG sans viewBox, clé la plus longue)
n'est pas ton axe : si tu en vois, note-la en catégorie `forme` (gravité que tu estimes), sans la chercher.

Sois **exigeant sur la preuve et sobre sur le nombre** : un P0 doit être démontré (la re-résolution
complète figure dans `preuve`) ; n'invente pas de défaut pour remplir. Dans le doute entre P0 et P1,
écris P1 et dis ton doute.

## Ce que tu écris — au fil de l'eau, un fichier par chapitre
`FableEtudes/stabilisation-2026-12/audits/<matiere>/<chapitre>.constats.json` :
```json
{
  "matiere": "…", "chapitre": "…", "questions_auditees": 0,
  "desaccords": 0, "desaccords_leves": ["quiz.json#3 : j'avais mal lu …"],
  "cours": {"exactitude": "ok | …", "teste_donc_enseigne": "ok | …", "clarte_pour_l_age": "ok | …", "fidelite_fiche": "ok | sans fiche | …"},
  "constats": [
    {"lieu": "exercices/02-boss.json#4", "gravite": "P0", "categorie": "cle-fausse",
     "constat": "…", "preuve": "re-résolution complète…",
     "correction": {"champ": "correctOption | explanation | prompt | options.b.text | cours.md | resume.md",
                    "avant": "texte exact actuel (copié du fichier)", "apres": "texte exact proposé"}}
  ],
  "verdict": "une phrase"
}
```
`categorie` ∈ `cle-fausse` · `explication-fausse` · `cours-faux` · `langue` · `ambigue` ·
`distracteur-juste` · `non-enseigne` · `niveau` · `hors-programme` · `formulation` · `style` · `forme`.
`lieu` : `<fichier>#<n>` (n = rang de la question, à partir de 1) ou `cours.md § <titre>` / `resume.md`.
Pour tout P0 et P1, `correction.avant` / `apres` sont **exacts et applicables tels quels** (une
correction de clé rend cohérents clé, explication et distracteurs ; on ne renomme aucun fichier,
on ne réordonne aucune question). Plusieurs champs à corriger ⇒ `correction` est une liste.

## Ton message de retour
Quelques lignes : par chapitre, questions auditées, désaccords, nombre de P0 / P1 / P2 / P3, et la
liste des P0 (lieu + une ligne). Rien d'autre : le détail est dans les fichiers.
