# Audit `01-hamasa-madkhal` : **NE PART PAS** (0 BLOCKER, 9 MAJOR)

**Contrôles**
- 29 questions re-résolues, **0 clé fausse**, aucune double réponse défendable.
- Environ 90 citations « … » comparées par script (lettres et voyelles) à C01-C04. Aucun vers inventé, retouché ou mal attribué. Trois « absents » du script viennent seulement des appels de note de la fiche collés au mot.
- Pages 23, 53, 54, 97 et 98 du manuel vérifiées sur image : **un numéro de page faux** (m1).
- Moteur : dans le dépôt, les commandes échouent sur `04-hamasa-ibn-hani/resume.md`, qui manquait encore. Sur une copie qui ne contient que le ch. 01 :
  - `qa:strict` : 0 erreur, aucun avertissement sur ce chapitre ;
  - `tranche` : clé la plus longue 0/25, 0 paire proche, patron de notion sans recul.

**Correctifs prêts.** Tous les remplacements marqués ✔ ci-dessous sont appliqués sur une copie, où `content:check`, `qa:strict`, `tranche` et `prettier --check` passent (une clé n'y est la plus courte ou la plus longue que dans des cas à 1 ou 2 caractères près). Je n'ai modifié aucun fichier du dépôt.
- Chapitre corrigé, à comparer puis recopier : `/tmp/claude-0/s/038429364870/scratchpad/aud01/corpus/content/arabic-bac-lettres/01-hamasa-madkhal/`
- Script : `/tmp/claude-0/s/038429364870/scratchpad/aud01/fix.py`. Son chemin `D` vise la copie. Il s'arrête si un passage du cours a changé.

## BLOCKER
Aucun.

## MAJOR

**M1 ✔ `03-revision` q3 : notion testée non enseignée, et source mal rendue.**
- Le cours ne dit rien de l'explication de la حكمة par la philosophie grecque ou par le milieu.
- L'explication écrit « يفسّر اليعلاوي… يربط قلّتها ». Le manuel (p. 98) dit « فَسَّروا تفوُّقَ المتنبي في الحِكَم… وفسَّروا **برودة** الحِكَم » : l'avis est rapporté, et il n'est pas question de rareté.
- Par ailleurs, presque aucune question ne porte sur la notion 1 (الإطار).
- Remplacer toute la question (clé d) :
  - Énoncé : `قال أبو تمّام للمعتصم: « لَبَّيْتَ صَوْتًا زِبَطْرِيًّا هَرَقْتَ لَهُ ‖ كأْسَ الكَرَى ورُضَابَ الخُرَّد العُرُبِ » (ص 24). وفي التمهيد أنّ الروم استباحوا زِبَطْرَة فبلغ الخبر المعتصم. كيف تستثمر هذا الخبر في تحليل البيت؟`
  - a `أفتتح به عرضا لأدوار الخلافة من نشأتها إلى سقوطها` (tag `idhar-li-dhatih`)
  - b `أستدلّ به على أنّ البيت خبر لا صنعة فيه` (tag `shi3r-taqrir`)
  - c `أهمله لأنّ الشعر لا صلة له بما وقع في التاريخ`
  - d `أفسّر به النداء الذي ترك البطل من أجله نومه`
  - Explication : `الخبر يعيّن صاحب الصوت: أهل ثغر استباحه الروم، فيُفهم ترك المعتصم « الكَرَى » نجدة لهم. أمّا عرض أدوار الخلافة فيترك البيت، و« هَرَقْتَ … كأْسَ الكَرَى » صورة لا خبر دقيق، ومع ذلك فمنطلقها واقعة معلومة.`

**M2 ✔ `04-defi` q1 : la clé se voit sans lire.** C'est le seul vers. Les trois autres options sont de la prose, étiquetée « من التمهيد » ou « من التعريف ».
- Énoncé : remplacer `أيّ شاهد يدعم` par `أيّ شطر من شعر الحماسة يدعم`.
- Options (tag `shi3r-taqrir` sur a, b, c ; clé d) :
  - a `المتنبّي: « وفرّ من الفرسان مَنْ لا يصادم »`
  - b `المتنبّي: « بناها فأعلَى والْقَنَا يَقْرَعُ القَنَا »`
  - c `أبو تمّام: « أَجَبْتَهُ مُعْلنًا بِالسَّيْفِ مُنْصَلِتًا »`
  - d `أبو تمّام: « فَالشَمسُ طالِعةٌ مِن ذا وَقَد أَفَلَت »`
- Explication : `المطلوب قول لا يوافق ما جرى: شمس طالعة وآفلة معا صورة يصنعها حريق عمّوريّة في الخيال، ولا يثبتها مؤرّخ. أمّا فرار فرسان، وبناء قلعة تحت القتال، والخروج بالسيف مجرّدا، فأفعال يمكن أن تقع كما قيلت.`

**M3 ✔ Trois énoncés donnent la réponse.**
- `quiz` q3 : « في رثاء محمّد الطوسيّ » livre le غرض demandé et élimine فخر et هجاء. Remplacer par `قال أبو تمّام في قائد سقط في المعركة: « … »`.
- `01-pratique` q4 : « يصف شاعر **عبّاسيّ** » élimine b et d. Texte complet en M4.
- `03-revision` q4 : « دون مقدّمة تمهّد للغرض » paraphrase la clé « الدخول في الغرض مباشرة ». Supprimer ces mots.

**M4 ✔ Contraste جاهليّ/عبّاسيّ faussé** (`cours.md`, tableau, et `01-pratique` q4). Le manuel (p. 18) cite aussi les armes et **les chevaux** chez les Abbassides. Le cours les omet, et la question oppose « الخيل » aux Abbassides.
- Cellule du tableau : `تعبئة الجيوش وزحفها، السلاح والخيول، الأساطيل، النصر وفرار العدوّ`
- Phrase à ajouter avant « ويمثّل المحاسني » : `فالسلاح والخيل موضوعان مشتركان، والجديد خاصّة تعبئة الجيوش والأساطيل.`
- Énoncé de q4 : `يصف شاعر تعبئة الجيش وزحف الأسطول وفرار العدوّ. إلى أيّ عصر تنتمي هذه الموضوعات في مقارنة حنّا الفاخوري، وما الذي يقابلها في العصر الآخر؟`
- Clé a : `عبّاسيّة، ويقابلها وصف المعارك وأعمال البطولة والإبل`
- Explication : `الأساطيل وتعبئة الجيوش من موضوعات العبّاسيّين، وللجاهليّين المعارك وأعمال البطولة والإبل؛ أمّا الخيل والسلاح فمشتركان. ولم يسكت الجاهليّون عن المعارك، ولا اقتصروا على أدوات الحرب.`

**M5 ✔ `cours.md`, tableau des أغراض, ligne الهجاء.** Le texte p. 101 ne parle ni de lâcheté ni de fuite. Il reproche à أبو الجعفر le manque de raison et la parole mensongère : le شاهد ne prouve pas la ligne. Remplacer par :
`| الهجاء | نفي الخصال الحميدة عن الخصم: جبن وفرار، أو قصور عقل ورأي | ابن هانئ في أبي الجعفر: « لا بعقْلٍ رصينٍ » (ص 101) |`

**M6 ✔ `cours.md`, `::: verifie` du الحقل المعجميّ.** Il demande « الأمران » que la section n'a jamais donnés, et sa réponse est aussi celle de `01-pratique` q6.
- Ajouter à la fin de la définition : `ونبلغ بدراسته أمرين: تحديد موضوع النصّ، والوقوف على شواغل الكاتب.`
- Question du verifie : `في مرثيّة قائد يقوى حقلان: ألفاظ الموت وألفاظ المجد. ماذا تفعل حتّى لا يبقى تحليلك قائمتين؟`
- Réponse : `تقارن بين الحقلين وتحدّد الرئيسيّ منهما، ثمّ تقول ما يصنعه التقاؤهما: ألفاظ المجد تنقل الموت من الفناء إلى الخلود، فيصير الرثاء تمجيدا.`

**M7 ✔ `02-boss` q5 : la clé est la seule option nuancée (« لكنّها »).** Les trois autres sont absolues (كلّ ما، محض، وحده).
- a `القصيدة تحفظ البأس وتنقل ما جرى كما ينقله المؤرّخ` (tag `shi3r-taqrir`)
- b (clé, inchangée) `القصيدة تحفظ البأس لكنّها تنتقي وتهوّل لتؤثّر`
- c `القصيدة تذكر المعارك لكنّها خيال لا يحفظ للأمّة شيئا`
- d `القصيدة تصف البأس لكنّ السجلّ للتاريخ لا لها`
- Explication : `التعديل يقبل أنّ الشعر يخلّد البأس، ويضيف أنّ السجلّ شعريّ قائم على الاختيار والتهويل. القول بالنقل كما ينقل المؤرّخ يؤيّد بلا تعديل، وجعل القصيدة خيالا لا يحفظ شيئا أو إسناد السجلّ إلى التاريخ دونها ينقض القول.`

**M8 ✔ Étiquettes qui ne disent pas l'erreur commise** (l'élève lirait un diagnostic sans rapport). Conséquence : deux pièges déclarés dans `coursePitfalls`, `muqarana-mutajawira` et `idhar-li-dhatih`, ne sont portés par aucun vrai distracteur.
- **Retirer le tag** :
  - `quiz` : q1 a, q3 a, q5 b et c
  - `01-pratique` : q1 d, q6 c
  - `02-boss` : q1 d, q4 b
  - `03-revision` : q2 a
  - `04-defi` : q4 b et d, q5 c, q6 a et b
- **Changer ou ajouter** :
  - `quiz` q1 d → `shi3r-taqrir`
  - `01-pratique` q5 d → `wasf-jard`
  - `02-boss` q4 d → `hikma-munfasila`
- **`04-defi` q2 b** (« يتّفقان في الفرار », absurde) → `المنتصر مبتسم والقتيل كُسر سيفه، ولكلّ فقرته`, tag `muqarana-mutajawira`. Explication : `الجامع هو الإقدام، والفارق أنّ الأوّل واقف مبتسم بين أبطال جرحى والثاني قتيل لم يمت حتّى تكسّر حدّ سيفه. ومن أفرد لكلّ بطل فقرة وصف ولم يقارن، لأنّه لم يذكر ما يجمعهما. واختلاف الغرض لا يمنع المقارنة، والأوّل مدح والثاني رثاء لا العكس.`
- `idhar-li-dhatih` est porté par M1.

**M9 ✔ `cours.md` : piège Prettier.** J'ai lancé `prettier --write` sur le fichier actuel : **10 fermetures `:::` sont ré-indentées**, donc les blocs ne se ferment plus. La cause est l'absence de ligne vide entre une liste numérotée et `:::`.
- Mettre une ligne vide avant chaque `:::` qui suit un item numéroté.
- Mettre aussi une ligne vide avant « وحالة حدّيّة » après une liste : sinon la phrase est avalée par le dernier item (méthodes des أغراض et de la المقارنة).
- Ensuite seulement, lancer Prettier. `cours.md`, `01-pratique`, `02-boss` et `03-revision` échouent aujourd'hui à `--check`.

## MINOR

- **m1 ✔** `cours.md`, exemple « تحويل الحريق » : le vers « حَتّى كَأَنَّ جَلابيبَ… » est **p. 23**, pas 24 (vu sur l'image, v. 19). Même exemple, pas 2 : le vers dit « لَم تَغِبِ », donc `لا يقرّر أنّ الشمس لم تغب بل يخيّل ذلك`.
- **m2 ✔** `cours.md`, الإطار : la citation d'أحمد أمين est coupée et change de sujet (chez lui, c'est l'empire qui se partage entre les عصبيّات). Écrire : `ويرى أحمد أمين أنّه « بين العصبيّات الثلاث التركيّة والفارسيّة والعربيّة تقسّمت المملكة الإسلاميّة، ولأجلها وقعت الحروب » (ص 9).`
- **m3 ✔** Tableau du الإطار, أبو تمّام : الطوسيّ servait المأمون, pas المعتصم. Écrire : `المعتصم، وقوّاد من عهدي المأمون والمعتصم`.
- **m4 ✔** Exemple du الإطار, pas 3 : « العجز » se lit aussi « incapacité ». Écrire : `الشطر الثاني`.
- **m5 ✔** `خطّة مقال المقارنة` contredit le piège voisin (« مجال واحد في كلّ فقرة »). Écrire : `2. المؤتلف، مجالا مجالا، بشاهد من كلّ طرف.` et `3. المختلف في المجالات نفسها، بشاهد من كلّ طرف.`
- **m6 ✔** Tableau des critiques : le premier critique n'est pas nommé. Écrire : `خلف رشيد نعمان في المتنبّي وأبي تمّام (ص 96-97)`.
- **m7 ✔** Tableau du الحقل المعجميّ : l'exemple parle de « ثياب الموت الحمر », absents du demi-vers cité. Citer le vers entier : `« تَرَدّى ثِيابَ المَوت حُمراً فَما أَتى ‖ لَها اللَيلُ إِلاَّ وَهيَ مِن سُندُسٍ خُضْرُ »`.
- **m8 ✔** `03-revision` q2 : énoncé mal construit (« ينسب إلى… موقفه »). Écrire : `ما موقف زكي المحاسني من وجود الملحمة عند العرب؟`
- **m9 ✔** Le distracteur « compte ou nombre, بدقّة » revient dans quatre questions et finit par s'éliminer tout seul.
  - `03-revision` q5 d → `لأنّه يخبر بأنّ القتلى كثروا حول الأمير` ; dans l'explication, `ليس في البيت ساعة ولا خبر عن كثرة القتلى`.
  - `04-defi` q4 a → `أخبر بها عن هزيمة الروم كما يخبر المؤرّخ` ; dans l'explication, `وليس هذا خبر مؤرّخ` à la place de `لا عدد في البيت`.
- **m10 ✔** Rampe de difficulté qui redescend : intervertir q2 et q3 dans `quiz` et dans `02-boss`.
- **m11 ✔** `04-defi` q6 : poète non nommé. Remplacer `في محور الحماسة تقرأ` par `قال المتنبّي`.
- **m12** (non appliqué) Références manquantes : `03-revision` q1 → `(ص 17)` ; `04-defi` q3 → `(ص 101)` ; cours, tableau « أداة التحويل », ligne التوازي → `(المتنبّي)`.
- **m13** (non appliqué) `chapter.json`, `sources` : le texte 9 et la p. 64 sont utilisés mais absents. Écrire : `المتنبّي النصوص 6 و7 و9 (ص 49 و53-54 و61) وتنوير النصّ 9 (ص 64)`.
- **m14** (non appliqué) L'ancrage demande « من سيف الدولة؟ » et seul le tableau y répond. Ajouter après le tableau : `أخذ سيف الدولة حلب سنة 333 هـ، وانصرف إلى حرب الروم حتّى وفاته سنة 356 هـ (ص 11). أمّا الفاطميّون فقامت دولتهم بإفريقيّة، ثمّ فتحوا مصر سنة 358 هـ (ص 11).`
- **m15** (non appliqué) Titre du piège « مرادفة ليست مرادفة » obscur. Écrire : `كلمتان ليستا مترادفتين`.

**Bornes et doublons** : rien hors programme. Quelques vers communs avec les ch. 02 et 03 (« الرأي قبل شجاعة… », « فالشمس طالعة… », « فتى مات… »), mais la tâche change à chaque fois. Le vers proposé en M1 figure déjà dans un tableau du cours 02, pas dans ses questions.

**Verdict après correction** : une fois M1 à M9 appliqués, il ne reste que des MINOR et le chapitre peut partir.
