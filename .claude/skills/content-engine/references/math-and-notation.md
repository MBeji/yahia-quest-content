# Math & notation standard — digits, equations, symbols (ALL languages, including Arabic)

This is a **hard rule**, not a style preference: numbers and mathematical/scientific notation are
**standard and international in every subject, whatever its `contentLanguage`** — identical in
Arabic, French, and English content. The production math subject (`content/math`, Arabic, 9ème) is
the precedent: Arabic prose around standard math. Never "arabize" the math itself.

## Digits — Western digits only, everywhere

- Always `0 1 2 3 4 5 6 7 8 9`. **Never Arabic-Indic digits** (`٠١٢٣٤٥٦٧٨٩`) — not in prompts,
  options, explanations, titles, cours.md, resume.md, or SVG figures. This applies to Arabic
  content too (math, sciences, but also dates and quantities in arabe/culture-générale).
- `content:qa` rejects Arabic-Indic digits as an `[error]`.

## Equations & expressions — standard international notation, LTR

- Formulas are written exactly as in a French/English textbook: Latin variable names (`x`, `y`,
  `a`, `b`), left-to-right, standard structure. E.g. in an Arabic prompt:
  `ما حلّ المعادلة: 2x + 5 = 13 ؟` — the Arabic question surrounds a standard equation.
- **Operators/symbols**: true minus `−` (U+2212, not the hyphen `-`), `×` for multiplication
  (never the letter x), `÷` or fraction bars, `=`, `≠`, `<`, `>`, `≤`, `≥`, `√`, `π`, `∈`, `⊂`,
  `⟺`, `→`. Exponents as `x²`, `10³` (Unicode superscripts).
- **Exposants et indices SIGNÉS — sûrs depuis le 2026-08-18 seulement.** `10⁻⁴`, `(√3)⁻⁸`,
  `u₋₁` s'écrivent en Unicode comme les autres. Ils ne l'étaient PAS auparavant : ni
  `isMathExpression` (qui décide la direction du texte d'une **option**) ni `SIGNED_NUMBER`
  (qui isole les runs mathématiques dans la **prose**) ne connaissaient `⁻` (U+207B) ni `₋`
  (U+208B), si bien qu'une option comme `(√3)⁻⁸` se rendait **`⁸⁻(3√)`** en contexte RTL —
  y compris quand c'était la bonne réponse. Corrigé par arena #765 ; 234 options du corpus
  étaient concernées. **Piège de diagnostic à connaître si le symptôme réapparaît** : sans
  parenthèse ni radical, `10⁻³` s'affiche correctement tout seul (la règle W4 de l'algorithme
  bidi le sauve). C'est la PRÉSENCE de `(` ou `√` qui déclenchait la casse — donc envelopper
  de parenthèses, réflexe naturel, aggravait le problème au lieu de le résoudre.
- **Keep each formula a contiguous LTR run** inside RTL text: never interleave Arabic words
  _inside_ an equation; write the Arabic sentence, then the full expression, then resume Arabic
  (as the production math content does). In cours.md, put substantial formulas on their own line.
- **UNE FORMULE, UNE LIGNE — l'objet que l'énoncé donne à traiter ne se mêle pas à sa phrase.**
  Quand un énoncé NOMME l'objet mathématique qu'il pose — « المعادلة », « المتراجحة »,
  « العبارة », « الجملة », « الدالة … تُعرَّف بـ », « المجموعة », « قانون », « علاقة »,
  « الحصر » — cette formule s'écrit **seule sur sa ligne**, un `\n` avant, et un autre après si
  la phrase continue. Le player rend alors cette ligne en bloc centré LTR (`.math-equation`),
  détaché du texte de la question.

  ```jsonc
  // ✗ l'équation se mêle à la phrase
  "prompt": "بتطبيق مبدأ الجداء المعدوم، ما حلول المعادلة (x − 4)(x + 2) = 0 ؟"
  // ✓ l'équation est posée seule
  "prompt": "بتطبيق مبدأ الجداء المعدوم، ما حلول المعادلة التالية؟\n(x − 4)(x + 2) = 0"
  // ✓ la phrase continue après la formule → un saut de chaque côté
  "prompt": "الدالة التآلفية f تُعرَّف بـ:\nf(x) = 2x + 1\nما قيمة f(3) ؟"
  ```

  Signalé en capture le 2026-08-24 : mêlée à la phrase, une équation un peu longue était
  **coupée entre deux lignes** par le navigateur, et comme l'algorithme bidi réordonne chaque
  ligne pour elle-même, l'élève lisait deux moitiés de formule mélangées à l'arabe. Le rendu ne
  coupe plus une formule (arena, `.math-run`) — mais la règle d'écriture reste, pour la
  lisibilité. `content:qa` la porte (`auditInlineEquation`), en `[error]`.

  **Ce qui n'est PAS visé, et doit rester dans la phrase** : la DONNÉE citée dans le récit d'un
  problème — `صخرة كتلتها m = 1500 g`, `ρ = 0.7 g/cm³`, `M(S) = 32 g/mol`, `BC = 10 cm` — et
  l'arithmétique d'un énoncé de primaire (`في العمليّة 40 + 25 = 65، ما هما الحدّان؟`). Elles font
  partie de la phrase ; les isoler la casserait. C'est le mot qui introduit la formule, pas sa
  forme, qui décide.
- **Arabic units in plain arithmetic are fine — don't fear them.** A quantity that repeats an
  Arabic-script unit across a linear chain (`10 مي + 2 مي + 2 مي = ؟`, `5 د + 200 مي`) renders
  **correctly natively**: digits and the linear operators (`+ − × ÷ =`) follow the sentence, so
  the browser orders the whole line right. The renderer (`src/shared/lib/bidi.ts`) deliberately
  leaves these alone; isolating them would _break_ them. So write money/measure sums the natural
  way — no tricks needed.
- **Signed numbers TIGHT, binary operators SPACED — the one spacing rule that keeps negatives
  unambiguous.** A leading sign glued to its digit marks a _signed number_ (`−5`, `+90°`, `−2x`);
  spaces around a sign mark a _binary operation_ (`5 − 3`, `10 مي − 2 مي`, `0 د − 1`). The renderer
  keys on exactly this: it auto-isolates a **tight** signed number (`−5` → stays `−5`, never `5−`)
  but leaves spaced subtraction to the native algorithm. So **always write `x = −2`, `(−5)`,
  `مجموعة الحلول −3`, `الدوران +90°` tight**, and **always space a subtraction `12 − 5`**. Never
  write a signed number spaced (`− 5`) or a subtraction tight next to Arabic (`5د−1`) — both defeat
  the rule and can scramble. This is what fixed the concours-défi énoncés below.
- **Comparisons and abs-value in the énoncé: keep the whole relation a contiguous LTR run.** Write
  `|x − 3| < 4`, `−1 < x < 7`, `|−5| < |−2|` as one uninterrupted math run (no Arabic word inside),
  and the renderer isolates it so it reads left-to-right exactly as written — the inequality never
  flips and the bars never migrate. This is preferred over spelling the comparison in Arabic words;
  standard notation stays standard. The three reported ambiguous prompts, written correctly:
  - `كم عددًا صحيحًا يحقّق عدم المساواة |x − 3| < 4؟` — the abs-value inequality is one run.
  - `ما قيمة (2√3 − √5)(2√3 + √5)؟` — the difference-of-squares product is one run.
  - `بما أنّ −5 < −2، فإنّ |−5| < |−2|، إذن −5 أقرب إلى الصفر…` — every `−5`/`−2` is tight, so each
    signed number and each relation is isolated; none scrambles.
- **Never put Arabic script _inside_ a bidi-mirrored construct** — i.e. as the radicand of a
  radical or inside the brackets/relation it needs isolated. `√(المساحة)`, `√المساحة`, `(عدد ما)>0`
  fragment the LTR isolate and render scrambled. Write the operand as a **number or Latin symbol**
  (`√(S)`, `√32`), or say the root **in words**: `جذر المساحة` / `الجذر التربيعي للمساحة`, **not**
  `√(المساحة)`. The radical symbol `√` only ever takes a numeric/symbolic radicand.
- **Units & scientific symbols stay standard SI**: `cm`, `m²`, `kg`, `g/mol`, `%`, `°C`, `km/h` —
  never transliterated, in any language.
- **A quantity is one left-to-right atom, in every language.** `1,5 kg`, `12 cm`, `60 km/h`,
  `37 °C`, `2 h 30 min` — a number, ONE space, an SI unit in Latin letters — keeps that order
  inside Arabic prose (engine, `QUANTITY` in `src/shared/lib/bidi.ts`, since 2026-11-15; before,
  a bare quantity was drawn `kg 1,5` and `37 °C` came out `C° 37`). Write it the natural way, no
  direction marks. The unit list is **closed** (SI prefix + base unit, `min`, `h`, `°C`, `bar`…):
  an invented or transliterated unit is not recognised. Arabic-script units (`12 صم²`) are
  untouched — see the bullet above on plain arithmetic. An angle (`90°`) is an atom too, since
  2026-12-26: before, it was drawn `°90` in every Arabic sentence.
- **An Arabic function name keeps its argument**: `جتا(30°) = √3/2`, `جا²(x) + جتا²(x) = 1`,
  `م.م.ق(8 ; 12) = 4` — name, argument, sign, value, in reading order. The list is closed (جا، جتا، ظا،
  م.م.ق، م.م.أ، ق.م.أ): glue the parenthesis to the name, never put a space before it.

## No LaTeX anywhere — the app typesets plain text

Since 2026-12-30 the app draws fractions, subscripts, exponents, radicals and vectors **from the
plain text you already write**, in lessons, summaries and questions, in French, English and Arabic.
The full table (what is typeset, what stays on one line on purpose) is the engine's
[`docs/notation-mathematique.md`](https://github.com/MBeji/yahia-quest-arena/blob/main/docs/notation-mathematique.md).
What an author must remember:

- **Parentheses around every numerator, denominator or exponent made of several terms**:
  `(x + 1)/2`, `1/(2x)`, `(ln x)/x`, `e^(−t/τ)`. An ambiguous form (`1/2x`, `ln x/x`, `e^2x`, `√x²`)
  is left on one line: the app never guesses.
- **`u_C`, `x_max`, `u_(n+1)`, `C_n^p`, `lim_{x→0}`** are drawn as subscripts and superscripts. Unicode
  signs (`x²`, `uₙ`) stay the first choice when they exist.
- **A vector carries its arrow**: the letter(s), then U+20D7 (`AB⃗`, `u⃗`). Bare `AB` reads as a length.
  Not inside an SVG `<text>`: there the arrow is a path (`course-figures.md`).
- Units (`m/s`), conditional probabilities (`p(A/B)`) and acid–base pairs (`NH₄⁺/NH₃`) stay on one line.
- Published content needs no rewriting for this: its text is typeset as it stands.

LaTeX itself is still **not** rendered. Any `\sqrt{…}`, `\frac{…}{…}`, `\overrightarrow{…}`, `\begin{pmatrix}`… displays as
raw markup to the student, and inline `$…$` shows its dollar signs literally. Therefore:

- **Everything is plain Unicode math** — cours.md, resume.md, question strings, SVG labels alike.
  `2x − 3 = 7`, `x ≥ −3`, `√(25 × 2) = 5√2`, `(xB − xA ; yB − yA)` all read fine as-is.
- **`$$ … $$` is allowed in cours.md only as a display-block marker** (the renderer turns it into
  a centered, LTR-isolated `lesson-math` block) — but its **content must be plain Unicode**, never
  LaTeX, and the **whole block must sit on a single line** (`$$ formula $$`): the renderer's regex
  doesn't span lines, so a multi-line block renders as literal `$$` paragraphs. One formula per
  block; stack several single-line blocks for a system of equations. Inline `$…$` is forbidden
  (not processed; dollars render).
- **Plain-Unicode equivalents** (match the production question conventions):
  `\sqrt{50}` → `√50`; `\sqrt{25 × 2}` → `√(25 × 2)` (parenthesize multi-term radicands);
  `\frac{a}{b}` → `a/b` with parentheses as needed (`(xA + xB)/2`); subscripts as plain letters
  (`xA`, `yB`) or with `_` (`x_A`), one form per chapter; `\overrightarrow{AB}` → `AB⃗`
  (e.g. `الشعاع AB⃗`); `\begin{pmatrix} x \\ y \end{pmatrix}` → `(x ; y)`; `\boxed{X}` → `**X**`;
  `\times` → `×`; `\le`/`\ge` → `≤`/`≥`; `\parallel` → `∥`; `\implies` → `⟹`; `\iff` → `⟺`;
  `\sin`/`\cos`/`\tan` → `sin`/`cos`/`tan`; `x^2` → `x²`.
- **SVG figures**: numbers and labels inside `<text>` use Western digits and standard symbols.

## Decimal separator & locale details

- `fr` and `ar` content: decimal **comma** (`3,5`) — the Tunisian school convention, in every
  subject and even where the textbook prints a point (owner's decision, 2026-12-30). `en` content:
  decimal **point** (`3.5`). A list of decimals is separated by `؛` or `;`, never by a Latin comma
  (`0,5 ؛ 1,5 ؛ 4,5`). A `numeric` `answerKey.value` stays a JSON number, so it keeps its point.
- **Thousands separator — bidi-critical in Arabic.** In `ar` content, group digits with a
  **NO-BREAK SPACE U+00A0** (`38 461`), **never a plain space**: in RTL text a plain space is
  bidi-neutral, so `38 461` renders as `461 38` (the groups swap) even though the source is
  correct. U+00A0 has bidi class CS (common number separator), which keeps the whole number a
  single LTR run. In `fr` (LTR) a plain or no-break space both render fine — prefer U+00A0 for
  consistency; in `en` use the comma (`12,500`).
- Intervals, set notation, function notation follow the official textbook convention of the
  subject's grade (e.g. `]−2 ; +∞[`); keep the notation itself standard/LTR even in Arabic prose.
- **`< > ≤ ≥` next to Arabic look broken and are NOT — do not "fix" them.** In RTL, `2 > 1` is drawn
  `1 < 2`: Unicode mirrors the operator (rule L4) _and_ swaps the operands, which composes back to
  the same true statement, phrased the other way round. Reading the glyph left-to-right while
  reading the digits right-to-left is what makes it look reversed — that is a reading error, not a
  rendering one. This has raised a false alarm before (2026-07-16: ~740 correct items were nearly
  "corrected"), so it is deliberately **not** flagged by `content:qa` and a test guards that.
  Digits, by contrast, are not mirrorable — which is exactly why the split-number rule above is
  real. If you want an expression to render verbatim as authored, give it its own LTR-isolated
  `<text>` node (no Arabic inside); that is a fidelity choice, not a correctness fix.
- **List/set/interval/tuple separator — bidi-critical, NEVER the Arabic comma `،` (U+060C).**
  Inside a bracketed math group — a set `{−4 ; 4}`, an interval `]−1 ; 4[`, a tuple `(3 ; 4 ; 5)`,
  coordinates `(x ; y)` — separate items with a **semicolon `;`** (preferred — unambiguous next to
  the decimal comma) or a Latin comma `,`. The Arabic comma `،` is an Arabic-script character, so in
  RTL it breaks the expression's LTR run and the renderer scrambles it (`{−4 ، 4}` → `4}،{−4`,
  `]−1 ، 4[` → `4[،]−1`). This applies in **every** subject's `ar` content (math, sciences,
  physics value lists like `(f = 20 cm ; OA = −30 cm)`). `content:qa` fails strict on an Arabic
  comma found inside a math bracket group. (An Arabic comma in ordinary prose is fine — the rule is
  only about comma-separated **notation** inside brackets.)
- Worked computations in explanations chain standard notation with `→` and end with the
  verification check: `2x = 8 → x = 4. تحقّق: 2(4) + 5 = 13 ✓`.
- **Arrows: the direction follows what the arrow links.** An arrow is drawn exactly as written; only
  its surroundings change direction.
  - **An Arabic word on either side → `←`** (`⟸`, `⇐`): `عشب ← أرنب ← ثعلب`, `كيف؟ ← مسرعًا`,
    `10 ← رقمٌ واحد`, `توازٍ ⟸ طاليس`. With `→` the arrow points back at the previous word: from the
    rabbit to the grass, when the lesson says the arrow goes to the eater.
  - **Numbers, Latin letters or formulas on both sides → `→`** (`⟹`, `⇒`): `1 → 2 → 4 → 8`,
    `3x − 2 = 19 → 3x = 21`, `2Al + 3Cl₂ → 2AlCl₃`. The renderer isolates that run left-to-right, so
    `1 ← 2 ← 4` would show 4 first.
  - **An arrow that introduces a formula glued to the previous one reads badly either way** — use a
    word: not `60 % من 70 ← 0,60 × 70 = 42` but `60 % من 70، أي 0,60 × 70 = 42`; not
    `80 km/h ⟸ 320 ÷ 80 = 4` but `80 km/h: الزمن = 320 ÷ 80 = 4`.
  - A chain stays on ONE source line: cut in two, its last arrow is judged as prose.
  - **Exception, the `$$ … $$` block**: its first LETTER decides. Latin first, or no letter at all: it
    is laid out left to right, so its `⇒`/`⟹` points right even beside an Arabic word
    (`$$ IA = BC/2 ⇒ المثلث ABC قائم الزاوية $$`). Arabic first (`$$ إذا كان a = b فإنّ … $$`,
    `$$ 1 د = 1000 مليم $$`): it reads right to left, like a sentence.
  - **In a French or English sentence**: `←` only between two Arabic words; `→` as soon as one side
    is Latin (`يسعى → fatha`).
  - Never paste an invisible direction mark (U+200E, U+200F) next to a formula: it reverses the rule.
    One use is legitimate: U+200F before a leading `...` (`‏... + 250 = 700`), never inside the
    formula (`(90 − ... = 70)` needs none).

## Self-check before running QA

Scan every file you wrote for `[٠-٩]` (must be zero matches), for hyphens used as minus signs in
formulas, for the letter `x` used as a multiplication sign, for **LaTeX residue** (regex
`\\[a-zA-Z]+` — zero matches in any content file) and **inline dollar math** (`$…$` outside
`$$ … $$` display blocks — zero matches), and — **in `ar` content** — for a plain space between
digit groups (regex `\d \d{3}` outside `<svg>` markup, must be zero: use U+00A0), for an
**Arabic radicand** (regex `[√∛∜](?:[؀-ۿ]|\([^)]*[؀-ۿ])` — must be zero: rewrite as a
number/symbol or the root in words), and for the **Arabic comma `،` (U+060C) inside a math bracket
group** (a set/interval/tuple separator — must be zero: use `;`), and for a **spaced signed
number** in `ar` prose (a sign flanked by spaces where a _signed number_ is meant, `= − 5` /
`إذن − 5`, rather than a subtraction — write it tight `−5`). The `content-audit` skill performs the
same scans on existing content, and `content:qa` fails strict on Arabic-Indic digits, LaTeX, the Arabic-radicand, the
Arabic-comma-in-math **and** the **split-number** patterns — the last one added 2026-07-16
(`auditRtlNotation`), after a `::: figure` caption shipped with a plain space and rendered
«العدد 758 3». The scan below is no longer the only net under this rule.

**A recurring U+00A0 trap** (seen authoring multi-digit Arabic content):

- **The file-write path can silently flatten U+00A0 → a plain space.** So re-run the `\d \d{3}` scan
  _after_ writing each file and re-inject U+00A0 (e.g. a byte-level rewrite) wherever a plain space
  reappeared — otherwise the bidi swap ships.

Grouped and ungrouped forms of one number (`308 000` / `308000`, `numeric` key included) count as
the same value for `content:qa`'s «answer value not echoed» check since 2026-12-30.
