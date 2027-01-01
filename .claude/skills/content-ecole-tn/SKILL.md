---
name: content-ecole-tn
description: >-
  Author Tunisian national school-program (programme scolaire tunisien) content —
  courses, summaries, quizzes, and QCM exercises — for a specific grade and subject,
  faithful to the OFFICIAL curriculum. Use whenever the user wants school content for
  a grade level (1ère année de base … Baccalauréat, especially the national-exam years
  6ème, 9ème, Bac) and a school subject (maths, sciences physiques, SVT, arabe,
  français, anglais, histoire-géo, etc.) — e.g. "ajoute un chapitre de maths 9ème",
  "génère des exercices de physique pour le bac", "quiz d'arabe 9ème année". This is
  the sensitive, high-fidelity track: stay strictly on the official program. Defers to
  the content-engine skill for schema, quality bar, rewards, style, and validation.
---

# content-ecole-tn — national school program (faithful to the official curriculum)

This is the **critical, sensitive track**. Students rely on it for the national exam, so fidelity to
the official Tunisian program (CNP) is non-negotiable: right scope, right grade level, right
terminology, nothing off-syllabus.

First, **read the content-engine skill and its references** (`.claude/skills/content-engine/`) — they
define the file schema, quality bar, reward table, RPG style, and the validate-then-stop workflow.
This skill only adds the school-specific rules.

> **Hard/elite exercises → use a specialized professor skill.** When the task is specifically to
> author **difficulty-3/4** (⭐⭐⭐ boss / ⭐⭐⭐⭐ défi) exercises for a school subject at a given grade —
> to _raise the ceiling_ above the existing ladder — prefer the matching `prof-*` skill. **Exam years**
> (dedicated per matière×niveau): `prof-math-9eme`, `prof-physique-9eme`, `prof-svt-9eme`,
> `prof-francais-9eme`, `prof-arabe-9eme`, `prof-anglais-9eme`, `prof-math-6eme`. **Primary cycle**
> (grade-aware, multi-level, one per subject): `prof-math-primaire` (1ère→5ème), `prof-arabe-primaire`
> (1ère→5ème), `prof-eveil-primaire` (1ère→6ème), `prof-islamique-primaire` (1ère→4ème). **Collège
> cycle** (grade-aware, 7ème–8ème; 9ème keeps its dedicated professors): `prof-math-college`,
> `prof-physique-college`, `prof-svt-college`, `prof-arabe-college`, `prof-francais-college`,
> `prof-anglais-college`. **Lycée cycle** (section-aware, 1ère sec→bac — see
> `docs/lycee-architecture.md` for the section/grade model): `prof-math-lycee`,
> `prof-physique-lycee`, `prof-svt-lycee`, `prof-francais-lycee`, `prof-anglais-lycee`,
> `prof-arabe-lycee`, `prof-philo-lycee`, `prof-histoire-geo-lycee`, `prof-eco-gestion-lycee`,
> `prof-info-lycee` (they also own the `NN-annales-bac` d4 tier on `bac-*` grades). Each is a
> subject-specialist author that layers a per-grade chapter map +
> trap taxonomy (+ age calibration for primary/collège, exam calibration for lycée) on top of
> `content-engine/references/expert-exercises.md`, while still obeying every fidelity rule below.
> For **interactive/innovative mission formats** (cloze, appariement, remise en ordre, QCM visuel,
> histoire-problème, sprint — same fidelity rules, richer interaction), see the `content-interactif`
> skill and `content-engine/references/interactive-formats.md`. This skill remains the base for new
> chapters, courses, quizzes, and the free d1–2 progression.

## Official-program sources — precedence (consume the transcription; CNP = source of truth)

The authoritative scope is the **national CNP program**. It is now **transcribed once** into a
**persistence layer** (`content/programmes-officiels/programme/<gradeSlug>/<matière>.md`) by a
dedicated session, so generation **consumes that transcription instead of re-reading the scans**.
Start with the index at [`content/programmes-officiels/`](../../../content/programmes-officiels/) → its
[`README.md`](../../../content/programmes-officiels/README.md) (precedence policy, CNP-corpus location,
subject-`id` convention).

> **⭐ Combined official sources (every grade).** A CNP unit is **not** just the teacher guide: the
> **manuel élève** (student textbook) is an **indispensable complement** to the teacher guide for fuller,
> higher-quality content. **Teacher guide** = the program (scope, compétences, progression, bornes);
> **manuel élève** = the content actually taught (lessons, examples, exercises, depth, vocabulary in
> context). **Combination rule** (both layers — persistence transcription **and** generation): one source
> available ⇒ it is the reference; **several ⇒ combine them all** (never ignore the manuel élève when it
> exists). On a scope divergence, the teacher guide wins; flag the gap. The transcription you consume below
> already merges both — so generation inherits the combined content.

Precedence, for any grade+subject:

1. **Programme transcription — READ FIRST** —
   `content/programmes-officiels/programme/<gradeSlug>/<matière>.md`, if it exists: a faithful,
   structured transcription **combining the teacher guide (scope, محاور, progression, in/out-of-scope
   bornes) AND the manuel élève (lessons, examples, exercises, depth)**. **This is the scope + content
   source for generation.** Spec + work-list:
   [`programme/README.md`](../../../content/programmes-officiels/programme/README.md) ·
   [`programme/_INDEX.md`](../../../content/programmes-officiels/programme/_INDEX.md).
   ⛔ **Do NOT render→vision the CNP scans from the generation track** — scanning is owned by the
   persistence-layer session (it transcribes once; we consume, avoiding duplicate vision work). If the
   transcription for the (grade, subject) is **not yet produced**, the unit is **blocked on the
   persistence layer**: check `programme/_INDEX.md` and request/await its transcription — never scan as a
   workaround.
2. **CNP corpus scans** (Google Drive folder `cnp-officiel`) — the **ultimate authority**
   and the **two sources** the transcription is made from, **combined**: **teacher guide** / الدليل
   المرجعي = program (scope/progression); student **manuel élève** = content/examples/exercises/depth;
   `programmes-officiels/suivi/corpus-cnp.json` maps grade×subject → both files. Re-verifiable here via the transcription's cited pages
   (per source). **Reading the scans is the persistence session's job, not generation's.**
3. **Taybah school files** (`programmes-officiels/taybah/<gradeSlug>.md`) — **verification + detail
   complement** only: the kids' school **trimester sequencing** and a cross-check. **Never** use them to
   contradict or narrow the CNP scope — flag divergences, don't silently follow them.

## Inputs to confirm before writing

- **Grade + subject → scope source (authoritative)** → read
  `programmes-officiels/programme/<gradeSlug>/<matière>.md` (the persistence transcription); this sets the
  authoritative scope. If it doesn't exist yet, the unit is blocked on the persistence layer
  (`programme/_INDEX.md`) — don't scan the corpus here. (`programmes-officiels/suivi/corpus-cnp.json` maps
  grade×subject → the underlying CNP files, for traceability.)
- **Grade** → the `gradeSlug` (e.g. `1ere-base`, `9eme-base`, `bac`). See `content-engine/references/themes-and-trilingual.md`.
- **School (verification, optional)** → if the content targets a specific school (e.g. _Taybah Primaire_),
  use `programmes-officiels/<école>/<gradeSlug>.md` to cross-check and to follow its **trimester
  sequencing** — a complement to the CNP scope, never overriding it.
- **Subject** → the school subject `id`, **grade-suffixed to stay unique** (`math-1ere`, `arabic-1ere`,
  `eveil-scientifique-1ere`, `education-islamique-1ere`, `french-1ere`, `english-1ere` — see the
  programmes-officiels README); the bare `math`/`svt`/`arabic`/`french`/`english` ids are 9ème's. New
  subject ids live under `themeId: "ecole-tn"`.
- **Language** → the subject's official language of instruction (see the Language section) — one
  language, never trilingual.
- **Chapter** → which official-program chapter/theme, and its `displayOrder`.

## Language — official medium of instruction (monolingual, never trilingual)

School content is **monolingual**: author and test in the **official language of instruction** for
that subject at that grade. The trilingual fan-out (three sibling subjects FR/EN/AR) is for non-school
themes only — do **not** produce FR/EN/AR versions of school content.

Set `subject.json` `contentLanguage` to that language and write every cours/resume/quiz/exercise in
it. The Tunisian medium of instruction (confirm against the official program for the exact
subject+grade):

- **Basic education (1ère–9ème de base):** all subjects in **Arabic** (`ar`), except **français**
  (`fr`) and **anglais** (`en`). So math, sciences physiques, SVT, histoire-géo, arabe at e.g.
  `9eme-base` → `ar`.
- **Secondary (1ère sec–Bac):** scientific & technical subjects (mathématiques, sciences physiques,
  SVT, informatique) switch to **French** (`fr`); humanities (arabe, histoire-géo, philosophie,
  éducation islamique) stay **Arabic** (`ar`); économie/gestion `ar` _(à confirmer)_; language
  subjects in their own language.

**Lycée — the ar→fr switch is a language flip, NOT a translation exercise (décision 2026-07-13).**
The switched subjects (math, physique, SVT, informatique) were learned in Arabic through 9ème; from
1ère sec this skill authors them **natively in French, in the exact jargon of the official French
documentation** — the CNP manuels élève captured by the L1 transcriptions
(`content/programmes-officiels/programme/<gradeSlug>/`), which are the terminology reference.
**No translation apparatus of any kind**: no «lexique de transition» fr↔ar, no Arabic glosses at
first use, no `NN-pont-linguistique` mission (the former "transition bridge" of
`docs/lycee-architecture.md` §4 is withdrawn). A `fr` subject stays pure French (no code-switching
in stems/options). Notation was already standard LTR in the Arabic years (`math-and-notation.md`),
so digits/equations/units carry over unchanged. Lycée grade/section slugs and subject-id
conventions: `docs/lycee-architecture.md` §2 (sections are grade nodes; subject id =
`<matière>-<gradeSlug>` verbatim).

**Math/science in Arabic stays standard.** When the medium of instruction is Arabic (math, physique,
SVT in basic education), the **digits, equations, formulas, and units remain in standard
international notation** — Western digits (0–9), LTR formulas, SI units — exactly as in
French/English content. Arabic prose wraps standard math; never Arabic-Indic digits or arabized
notation. Hard rule: `content-engine/references/math-and-notation.md`.

## Petits lecteurs (1ère–4ème de base) — tashkīl complet, toujours (2026-12-02)

L'élève de 6 à 9 ans lit **seul** : tout texte arabe de ces quatre niveaux (cours, résumé, titre,
description, énoncé, options, explication) s'écrit **entièrement vocalisé, fins de mots comprises**
(إعراب juste), comme les manuels CNP. Le corpus existant l'est depuis le 2026-12-02 (#969) ; un
ajout non vocalisé le ferait régresser. Trois exceptions, et seulement elles :

- **Coran** : la citation reste telle que la source قالون la donne (§ suivant) — jamais vocalisée
  de mémoire ;
- **mot-cible d'une question de forme** (حركة، تنوين، شدّة، همزة، تاء مربوطة/مفتوحة، مقاطع…) :
  il garde exactement les signes qui ne donnent pas la réponse ;
- **découpages syllabiques et transcriptions de prononciation** (« شَ ـ مْ ـ س »، « كِتابُن ») :
  objets d'étude, intacts.

Toutes les options d'une question au même degré de vocalisation : une seule option vocalisée est
un indice de forme. Conventions des manuels : rien sur l'alif de « ال » ni sur la hamzat al-waṣl,
pas de sukūn sur les lettres de prolongation, tanwīn al-fatḥ sur la lettre avant l'alif. L'app
affiche ces niveaux en registre « petit lecteur » (gros corps, face arrondie — `isYoungReaderGrade`
du moteur) : la vocalisation y est lisible, elle doit donc être juste.

## Texte coranique — رواية قالون عن نافع (مصحف الجمهورية التونسية), jamais حفص

**Toute آية du Coran dans le contenu scolaire — éducation islamique en premier lieu, mais aussi toute
citation coranique dans une autre matière (arabe, etc.) — doit suivre la رواية قالون عن نافع, soit le
مصحف الجمهورية التونسية, lecture officielle de la Tunisie.** Ce n'est **ni حفص** (le défaut mondial des
polices et des claviers/IME — donc le piège : taper « de mémoire » produit du حفص) **ni ورش** (le reste
du Maghreb : Algérie/Maroc/Afrique de l'Ouest). Triple confirmation CNP : guides التربية الإسلامية
**1ère** (`511105`, p. 11), **4ème** (`511405`, p. 11), **5ème** (`511505`, p. 17) — prescription noir
sur blanc « اعتماد مصحف الجمهورية التونسية (رواية قالون) ». Voir la mémoire
`reference_tunisia_quran_qaloun.md`.

**Règle d'or : copie chaque آية caractère par caractère depuis une source قالون faisant autorité —
jamais de mémoire, jamais depuis un مصحف حفص/ورش.** Source machine de référence : les données **KFGQPC
(مجمع الملك فهد) رواية قالون** (miroir `thetruetruth/quran-data-kfgqpc` →
`qaloon/data/QaloonData_v10.json`).

**Méthode (génération ET audit de l'existant).** Récupère les corpus قالون **et** حفص (KFGQPC) ;
calcule l'ensemble des différences _farsh_ par sourate (squelette consonantique + voyelles courtes +
hamza, en neutralisant le seul bruit typographique : sukūn, `ٱ` vs `اِ۬`, ya-barree `ے`, alif suscrit
`ـٰ`, ordre tanwīn/alif) ; puis contrôle le contenu **à ces points précis**. Pour les petites classes
le texte est en **imlāʾī simplifié** : garde ce style (pas de conversion en rasm ʿuthmānī complet),
mais suis la lecture قالون à chaque point _farsh_. Une citation coranique non vocalisée est neutre si
la divergence ne porte que sur une voyelle (ex. `فهو`).

**Ancres de contrôle connues (قالون, juzʾ ʿamma + Fātiḥa)** — si le contenu montre la forme حفص, c'est faux :

| Sourate:āya                      | حفص (faux ici)       | قالون (correct)                                |
| -------------------------------- | -------------------- | ---------------------------------------------- |
| الفاتحة 1:4                      | مَٰلِكِ (مالك)       | **مَلِكِ** يومِ الدين                          |
| الإخلاص 112:4                    | كُفُوًا              | ولم يكن له **كُفُؤًا** أحد                     |
| الماعون 107:1 / العلق 96:9,11,13 | أَرَأَيْتَ           | **أَرَايْتَ**                                  |
| الشمس 91:15                      | وَلَا يخاف           | **فَلَا** يخاف عقباها                          |
| الهمزة 104:2 ; 104:8             | يَحْسَبُ ; مُؤْصَدَة | **يَحْسِبُ** ; **مُوصَدَة**                    |
| القارعة 101:7                    | فَهُوَ               | **فَهْوَ** (إسكان الهاء ; neutre en imlāʾī nu) |

La **notation reste standard** (chiffres 0–9, etc. — règle ci-dessus) ; cette règle ne concerne que le
**rasm / la lecture** du texte coranique, pas les chiffres ni les équations.

## Fidelity workflow (the part that makes this track different)

1. **Anchor to the CNP program (source of truth) — via the transcription.** Ground truth, in order:
   **(a)** the **programme transcription** `programmes-officiels/programme/<gradeSlug>/<matière>.md`
   (faithful render **combining** the teacher guide — scope, محاور, progression, in/out-of-scope bornes —
   **and the manuel élève** — lessons, examples, exercises, depth; one source ⇒ reference, several ⇒
   combined); **(b)** the **Taybah school file** (`programmes-officiels/<école>/<gradeSlug>.md`) as **verification +
   trimester sequencing** complement; **(c)** web only to fill genuine gaps (`tunisiecollege.net`,
   `tadris.tn`, edunet/CNP, and **Scribd for the Ministry's official programme only** — « البرامج الرسمية »,
   owner decision 2027-01-01; how to read it and where it ranks: `content/programmes-officiels/README.md`,
   § « Le programme officiel sur Scribd »). Establish the exact notions the chapter must cover — faithful to the
   CNP.
   ⛔ **Don't render→vision the CNP scans here** — that's the persistence session's job (consume its
   transcription). If `programme/<gradeSlug>/<matière>.md` is missing, stop: the unit is blocked on the
   persistence layer (`programme/_INDEX.md`). Heed the Taybah files' `[?]`/`[sic]` markers.
2. **Map your chapter to the syllabus.** Cover the official notions for that chapter — no more, no
   less. Match the official vocabulary and notation.
3. **Flag anything off-program.** If you're tempted to add a notion that isn't in the official
   program for this grade, do NOT silently include it — call it out in your report so the human can
   decide. Never inflate scope or pull in higher-grade material.
4. **Cite sources.** Put the official program reference + any pages/URLs you used in each
   `chapter.json` `sources[]`.
5. Then author the files exactly per the content-engine workflow (cours.md, resume.md, quiz.json,
   exercises ladder), keeping core free progression at difficulty 1–2 and boss/challenge at 3–4.
   **Every course is written at the notion pattern** (étude 35 —
   `content-engine/references/course-explanation.md`: anchor in a situation, name, show, a worked
   example with its whys, the typical mistake, the rule, a `::: verifie` on the spot, in that
   order). The Content CI rejects a new school chapter whose course is not
   (`content:tranche --fresh --strict-lessons`). **Every question avoids the form clues** of
   `quality-bar.md` § "No form clue" — the CI only sees the length one.
6. **Illustrate — course AND questions.** School content is where the visual gap was worst (a
   geometry course with no triangle, a «التموقع في الفضاء» chapter for 6-year-olds with no image).
   Every spatial/visual notion is drawn: in the **course** a `::: figure` next to the rule, and in
   every **question** whose notion is spatial/visual (shape, angle, solid, repère/vecteur, a
   graph/table to read, a science diagram) an inline `<svg>`. Only where it serves (a pure
   computation gets none); the figure must be **TRUE** (double-solve it) and must not leak the key;
   **young grades (1ère–3ème) illustrate almost everything, colourfully** — highest priority.
   Per-cycle vertex naming (Arabic letters أ/ب/ج at primary, Latin A/B/C from collège), families,
   drawing rules and copy-paste SVG templates: **`content-engine/references/course-figures.md`**
   (bars: `course-quality.md` Axis 5 + `quality-bar.md` § "Illustrate what the question is about").

## Sourcing

Hybrid, but official-source-led: the curriculum scope comes from the official program; model
knowledge fills in worked examples and explanations; web search verifies facts and exam-style
conventions. Exam-year grades (6ème/9ème/Bac) should reflect real exam (concours/annales) phrasing.
**Official national exam papers are official corpus** (owner decision 2026-09-28, study 27 Q-6): the
papers the Ministry publishes for the concours de 6ème, the concours de 9ème and the baccalauréat, every
session, can be taken up faithfully and cited in `sources[]`, like a CNP manuel. The scope still comes
from the programme in force: a notion an old paper tests and the programme has since dropped is
flagged, not taught. The **official corrigé** the Ministry publishes for a paper is official corpus
too (owner decision 2026-11-09): it is transcribed with the paper and is the reference for the
explanations, still re-solved. Third-party corrigés, school devoirs and teachers' séries stay web
sources (method, profile `source-web`: nothing is copied).
**Taking up the pupil's own manuel** (exercises, figures, encadrés) has its own normative doctrine —
closed taxonomy, exercise→format mapping, the three regimes, R-1→R-12 and the `manuel` traceability
field: `content-engine/references/manuel-valorisation.md` (étude 21).

## Then validate and stop

`npm run content:check` → `npm run content:qa:strict` → `npm run content:audit` (program conformance &
coverage vs the grade manifest under `content/programmes-officiels/manifest/` — flags missing
subjects/chapters, off-program chapters, and incomplete chapters; codify the chapter list there while
reading the CNP guide) → report (files created, grade/subject, official-program coverage, anything
flagged off-program, QA + audit results). Delivery and publication follow `campagne`, step 6.
