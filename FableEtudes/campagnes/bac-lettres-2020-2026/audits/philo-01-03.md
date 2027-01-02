# Audit — philosophie, Bac Lettres, chapitres 01 à 03 (19 missions neuves)

Périmètre : `01-aniyya-ghayriyya` 11 à 19, `02-tawasul-anzima-ramziyya` 14 à 18, `03-khususiyya-kawniyya` 14 à 18, soit 120 questions. Aucun fichier de contenu modifié.

## Bilan

| Mesure                                      | Résultat                                                                                                                                       |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| Questions auditées                          | 120                                                                                                                                            |
| Réponse à l'aveugle = clé                   | 119                                                                                                                                            |
| Sans réponse à l'aveugle                    | 1 : 01/11 Q6, insoluble sans le texte (M-1) ; la clé est juste une fois le texte lu                                                            |
| Clés fausses                                | 0                                                                                                                                              |
| Constats avec correctif                     | 1 BLOCKER, 10 MAJOR, 16 MINOR                                                                                                                  |
| Citations des sujets                        | énoncés et options : toutes présentes dans les transcriptions (comparaison par script) ; une citation inexacte dans une explication (01/13 Q3) |
| Transcriptions contre images                | 19 sujets lus sur 17 images : aucun écart                                                                                                      |
| Chapitre adéquat                            | 19 sur 19                                                                                                                                      |
| Fuites entre les trois sujets d'une session | aucune trouvée (recherche de mots communs par script, missions des chapitres 04 à 08 comprises)                                                |
| Clé strictement la plus longue              | 2 sur 120, avec un caractère d'écart (01/11 Q4, 01/17 Q7) ; rien à signaler au `lot-lint`                                                      |

## Réponses à l'aveugle

Appariements notés dans l'ordre l1, l2, l3, l4.

| Mission | Mes réponses, Q1 à la dernière         | Écart avec la clé                                 |
| ------- | -------------------------------------- | ------------------------------------------------- |
| 01/11   | c · c · ace · a · b · sans réponse · c | Q6 : clé b e d a c, vérifiée ensuite sur le texte |
| 01/12   | b · d · 2413 · a · c · d               | aucun                                             |
| 01/13   | a · ace · c · d · dcab · b · c         | aucun                                             |
| 01/14   | d · b · ace · a · c · 312 · b          | aucun                                             |
| 01/15   | b · c · ace · d · cadb · c             | aucun                                             |
| 01/16   | d · dbeac · a · 3142 · b · c           | aucun                                             |
| 01/17   | a · b · ace · d · 231 · c · d          | aucun                                             |
| 01/18   | b · c · 231 · d · ace · a              | aucun                                             |
| 01/19   | c · b · ace · d · b · a                | aucun                                             |
| 02/14   | a · b · 1234 · c · acd · d · b         | aucun                                             |
| 02/15   | b · c · 1234 · d · a · c               | aucun                                             |
| 02/16   | b · d · ace · abcd · c · a             | aucun                                             |
| 02/17   | 1234 · c · b · a · ace · d · b         | aucun                                             |
| 02/18   | c · 1234 · a · ace · c · d             | aucun                                             |
| 03/14   | a · c · ace · 1234 · d · b             | aucun                                             |
| 03/15   | b · b · 1234 · abcd · d · a            | aucun                                             |
| 03/16   | b · c · ace · a · abcd · d             | aucun                                             |
| 03/17   | c · c · abcd · d · ace · a             | aucun                                             |
| 03/18   | b · c · abcd · d · a · b               | aucun                                             |

## Constats et correctifs

« Avant » est le texte exact du fichier. Les remplacements ont été appliqués à une copie de travail : `content:check` passe, `content:qa --strict` donne 0 erreur et `lot-lint` ne signale rien.

### B-1 · BLOCKER · `02-tawasul-anzima-ramziyya/exercices/14-examen-2019-controle-m3-burdyu-al-sulta-al-ramziyya.json` · Q6

Deux clés défendables : dévoiler les écarts (a) « لا يكفي وحده » non plus. La clé se dénonçait en outre par « مع بقاء تفاوتها على حاله », et l'énoncé ne redonnait pas le diagnostic du texte.

- énoncé
  - avant : `أيّ شرط مقترح لا يكفي وحده بالنظر إلى تشخيص النصّ؟`
  - après : `ويرى النصّ أنّ الثقافة السائدة تخفي التقسيم تحت قناع التواصل، وأنّ علاقات التواصل تتوقّف على رصيد كلّ طرف من السلطة.\nأيّ مقترح لا يمسّ أيّا من علل الهيمنة التي يشخّصها النصّ؟`
- option `d`
  - avant : `أن تتكاثر قنوات الاتصال بين الطبقات مع بقاء تفاوتها على حاله`
  - après : `أن تتكاثر قنوات الاتصال بين الطبقات فتبلغ الرسائل كلّ فرد`

### M-1 · MAJOR · `01-aniyya-ghayriyya/exercices/11-examen-2018-controle-m3-merleau-cogito-al-ghayr.json` · Q6

Énoncé non autonome : « كما تتعاقب في النصّ » sans le texte ; la place de (d) et de (e) ne se déduit pas. L'option (b) redonnait en plus la clé de Q1. Passer à quatre étapes reliées entre elles.

- énoncé
  - avant : `رتّب مراحل حجاج مارلوبونتي كما تتعاقب في النصّ المذيّل بـ(موريس مارلوبونتي، فينومينولوجيا الإدراك).`
  - après : `رتّب هذه المراحل من حجاج مارلوبونتي في إدراك الغير (موريس مارلوبونتي، فينومينولوجيا الإدراك) بحيث تستند كلّ مرحلة إلى ما قبلها.`
- option `a`
  - avant : `الاستعانة بدرس من الإدراك البصريّ لاستعادة التواصل بين وعي ووعي`
  - après : `الاستعانة، بعد رفع الصعوبة، بدرس من الإدراك البصريّ: رؤانا يتداخل بعضها في بعض`
- option `b`
  - avant : `معاينة أنّ الغير المرئيّ داخل مجالي لا يوجد لي أنا كما أوجد لنفسي`
  - après : `الانطلاق من صعوبة يضعها ظهور الغير داخل مجالي`
- option `c`
  - avant : `الانتهاء إلى أنّ المنظورين يجتمعان في عالم واحد يشترك فيه الجميع`
  - après : `نقل هذا الدرس إلى الوعيين: ينزلق كلّ منظور في الآخر داخل عالم واحد`
- option `d`
  - avant : `التنبيه إلى أنّ كوجيطو الغير يُفقد الوعي المنفرد ثقته في تفرّده`
  - après : `رفع هذه الصعوبة: إذا كان الجسمان سلوكين لم يختزل أحدنا الآخر موضوعا`
- option `e` à supprimer : `استبعاد أن يختزل أحدنا الآخر موضوعا متى كان الجسمان سلوكين`
- `answerKey`
  - avant : `{"order": ["b", "e", "d", "a", "c"]}`
  - après : `{"order": ["b", "d", "a", "c"]}`
- explication
  - avant : `ينطلق النصّ من صعوبة ظهور الغير ذاتا، ثمّ يبيّن أنّ النظر إلى الجسمين بوصفهما سلوكين يمنع اختزال كلّ طرف للآخر، ثمّ يعترف بأنّ وعيا آخر يزعزع ثقة الوعي المنفرد، فيجيب بدرس الإدراك الذي تتداخل فيه الرؤى، ويخلص منه إلى العالم المشترك بين ذوات تدرك.`
  - après : `ينطلق النصّ من صعوبة ظهور الغير ذاتا، ثمّ يبيّن أنّ النظر إلى الجسمين بوصفهما سلوكين يمنع اختزال كلّ طرف للآخر، ثمّ يستعين بدرس الإدراك الذي تتداخل فيه الرؤى، ويخلص منه إلى العالم المشترك بين ذوات تدرك. فلا تُرفع صعوبة قبل أن تُطرح، ولا يُنقل درس قبل أن يُذكر.`

### M-2 · MAJOR · `01-aniyya-ghayriyya/exercices/15-examen-2021-controle-m2-naskun-ajsadana.json` · Q2

Fuite : l'option (b) (« الإحساس بالألم شاهد » sur l'union) donne la clé de Q4 (« والألم يشهد باتّحاد أشدّ »).

- option `b`
  - avant : `القول بأنّ النفس متّحدة بالجسد، وأنّ الإحساس بالألم شاهد على ذلك`
  - après : `القول بأنّ الوعي قصديّ، وأنّ كلّ فعل من أفعاله يتّجه إلى موضوع`
- explication
  - avant : `أمّا الانخراط في العالم بالجسد، وشهادة الألم على الاتّحاد، فيسندان معنى السكنى. والقول في الرغبة`
  - après : `أمّا الانخراط في العالم بالجسد فيسند معنى السكنى. وقصديّة الوعي لا تقرّر شيئا في منزلة الجسد. والقول في الرغبة`

### M-3 · MAJOR · `01-aniyya-ghayriyya/exercices/18-examen-2025-principale-m2-ma-bihi-tataqawwam.json` · Q5

Fuite : l'énoncé (« غيريّة ما قد تعطّل الإنيّة بدل أن تقوّمها ») livre la clé de Q4 (« أيّ غير يبنيها وأيّ غير يهدم بناءها »).

- énoncé
  - avant : `عند المناقشة، أيّ الوضعيّات التالية تبيّن أنّ غيريّة ما قد تعطّل الإنيّة بدل أن تقوّمها؟`
  - après : `أيّ الوضعيّات التالية ينوب فيها الآخرون عن الأنا في تحديد ما يقدر عليه أو ما يكونه أو ما يساويه؟`

### M-4 · MAJOR · `02-tawasul-anzima-ramziyya/exercices/17-examen-2024-controle-m3-dubri-asr-al-shasha-wa-al-qiyam.json` · Q1

L'appariement se fait par la grammaire seule (« أين » ↔ « فيما », « على ما » ↔ « على ما », « ما حكم » ↔ « يُعدّ ») ; « على ما ينصبّ » est de plus fautif (« علامَ »). Tableau 2 × 2 à la place.

- énoncé
  - avant : `صِلْ كلّ سؤال بجوابه المستخرج من المقارنة بين العصرين.`
  - après : `صِلْ كلّ حال بالمنزلة التي تأخذها في المقطع.`
- option `l1`
  - avant : `أين يوجد الحقيقيّ في عصر الخطاب؟`
  - après : `الغائب عن العين في عصر الخطاب`
- option `l2`
  - avant : `ما الذي يثير الشكّ في عصر الخطاب؟`
  - après : `المعروض على العين في عصر الخطاب`
- option `l3`
  - avant : `على ما ينصبّ الشكّ في عصر الشاشة؟`
  - après : `الغائب عن العين في عصر الشاشة`
- option `l4`
  - avant : `ما حكم ما لا يظهر في عصر الشاشة؟`
  - après : `المعروض على العين في عصر الشاشة`
- option `r1`
  - avant : `فيما يغيب عن العين`
  - après : `موطن ما يوجد حقّا`
- option `r2`
  - avant : `ما تعرضه الأبصار`
  - après : `باعث على الحذر منه`
- option `r3`
  - avant : `على ما تتعذّر ملاحظته`
  - après : `متّهم إلى حدّ أن يُعدّ معدوما`
- option `r4`
  - avant : `يُعدّ معدوما`
  - après : `مقياس يُعترف به للوجود`
- explication
  - avant : `المقطع يعكس المنزلتين: كان الغائب هو الحقيقيّ والمرئيّ موضع ريبة، فصار ما لا يُلاحَظ موضع الريبة، بل لا يُعدّ موجودا.`
  - après : `المقطع يعكس المنزلتين: كان الغائب هو الحقيقيّ والمرئيّ موضع ريبة، فصار ما لا يُلاحَظ موضع الريبة، بل لا يُعدّ موجودا. ويلزم عن ذلك أنّ الظهور صار هو مقياس الوجود.`

### M-5 · MAJOR · `02-tawasul-anzima-ramziyya/exercices/17-examen-2024-controle-m3-dubri-asr-al-shasha-wa-al-qiyam.json` · Q5

Énoncé non autonome : la phrase citée n'annonce ni la langue du plus riche ni la loi du plus fort, qu'il faut pourtant cocher. Le passage est redonné, les options deviennent des situations, et deux réponses sont justes (voir le constat sur les multi).

- énoncé
  - avant : `« حين يغدو كلّ شيء مرئيّا فلا شيء يغدو ذا قيمة. »\nأيّ النتائج يربطها النصّ باختزال الصالح في المرئيّ؟ اختر كلّ ما ينطبق.`
  - après : `« فاللاّمبالاة بالاختلافات تتنامى عند اختزال الصالح في المرئيّ. »\nويرى أنّ ما ينتج عن سيادة المظهر هو أنّ « لغة الأغنى تصبح لغة كلّ الناس، وقانون الأقوى القاعدة المثلى. »\nأيّ الوضعيّات تجسّد هذا التشخيص؟ اختر كلّ ما ينطبق.`
- option `a`
  - avant : `تنتشر لغة الأغنى فتصير لسان الناس جميعا`
  - après : `مغنّون يهجرون لغاتهم إلى لغة السوق الأوسع حتّى تراهم الشاشات`
- option `b`
  - avant : `يزداد تمسّك كلّ جماعة بمثلها الخاصّة وتميّزها بها`
  - après : `قرية تتمسّك بحكاياتها القديمة وترويها لأطفالها بلهجتها`
- option `c`
  - avant : `يصير ما يفرضه الأقوى هو القاعدة التي يُحتذى بها`
  - après : `لجنة تعدّل قواعدها كلّما سمعت اعتراض الأقلّ نفوذا فيها`
- option `d`
  - avant : `تقوى الغيرة على الصالح العامّ ويشتدّ حضوره في النفوس`
  - après : `متطوّعون يخدمون حيّهم سنوات دون أن يعلم بهم أحد`
- option `e`
  - avant : `تنمو اللامبالاة بما يفرّق بين الأشياء من اختلاف`
  - après : `متابع تمرّ أمامه صورة مجاعة وصورة عرس فلا يفرّق بينهما`
- `answerKey`
  - avant : `{"correct": ["a", "c", "e"]}`
  - après : `{"correct": ["a", "e"]}`
- explication
  - avant : `النصّ يذكر اللامبالاة بالاختلافات، ولغة الأغنى، وقانون الأقوى قاعدة مثلى. أمّا تمسّك الجماعات بمثلها فيناقضه « فيروس التشابه »، وقوّة الصالح العامّ تناقض وضعه بين الكائنات التي تبخّرت.`
  - après : `هجر اللغة طلبا للظهور يجسّد صيرورة لغة الأغنى لغة للجميع، وتساوي المجاعة والعرس في عين المتابع يجسّد اللامبالاة بالاختلافات. أمّا تمسّك القرية بلهجتها فيقاوم هذا التشابه، واللجنة التي تسمع الأضعف لا تجعل قانون الأقوى قاعدة، والمتطوّعون لا يقيسون الصالح بما يُرى.`

### M-6 · MAJOR · `03-khususiyya-kawniyya/exercices/16-examen-2020-principale-m2-tahdid-al-awlama-lil-kawni.json` · Q5

Fuite : « هل يمكن أن يصاب أحدهما ويسلم الآخر؟ » donne l'idée qui est la clé de Q4 (les deux dangers sont inséparables).

- option `c`
  - avant : `مساءلة هذا الترتيب: هل يمكن أن يصاب أحدهما ويسلم الآخر؟`
  - après : `مساءلة هذا الترتيب: أيّ اعتراض يمكن أن يوجَّه إليه؟`

### M-7 · MAJOR · `03-khususiyya-kawniyya/exercices/18-examen-2025-controle-m1-al-taharrur-min-al-awlama-bil-inkhirat.json` · Q1

Fuite : « على من لم يشارك في وضعه » donne le critère qui est la clé de Q5 (« هل يشارك المنخرط في تحديد الغايات »).

- option `b`
  - avant : `من غلبة تفرض بها العولمة نموذجا على من لم يشارك في وضعه`
  - après : `من غلبة تفرض بها العولمة نموذجا واحدا على الشعوب وثقافاتها`

### M-8 · MAJOR · `01-aniyya-ghayriyya/exercices/15-examen-2021-controle-m2-naskun-ajsadana.json` · Q3

Les 14 « multi » du lot ont tous trois bonnes réponses sur cinq : l'élève coche toujours trois cases. Varier ici, comme à 01/17 Q3, 02/17 Q5 et 03/16 Q3 : deux bonnes réponses.

- option `e`
  - avant : `طفل يمدّ يده إلى الكرة وهو لا يعرف شيئا عن الأعصاب`
  - après : `رياضيّ يحسب على الورق ما يحتاج إليه جسده من طاقة`
- `answerKey`
  - avant : `{"correct": ["a", "c", "e"]}`
  - après : `{"correct": ["a", "c"]}`
- explication
  - avant : `في العزف وسحب اليد ومدّها نحو الكرة جسد يعمل ويتّجه إلى العالم دون أن يكون هو موضوع النظر، ودون علم سابق به. أمّا حفظ أسماء العضلات وقراءة الفحوص فهما تفكير في الجسد من خارج، أي الطرف الثاني من المقارنة لا الأوّل.`
  - après : `في العزف وسحب اليد جسد يعمل ويتّجه إلى العالم دون أن يكون هو موضوع النظر، ودون حكم سابق عليه. أمّا حفظ أسماء العضلات وقراءة الفحوص وحساب الطاقة فتفكير في الجسد من خارج، أي الطرف الثاني من المقارنة لا الأوّل.`

### M-9 · MAJOR · `01-aniyya-ghayriyya/exercices/17-examen-2023-principale-m3-schopenhauer-al-uzla.json` · Q3

Les 14 « multi » du lot ont tous trois bonnes réponses sur cinq : l'élève coche toujours trois cases. Varier ici, comme à 01/15 Q3 : quatre bonnes réponses sur six.

- option `f` à ajouter : `تلميذ يضحك من نكتة تجرحه خشية أن تستبعده المجموعة`
- `answerKey`
  - avant : `{"correct": ["a", "c", "e"]}`
  - après : `{"correct": ["a", "c", "e", "f"]}`
- explication
  - avant : `كتم الرأي والتظاهر وتبديل الطبع تنازل عن الذات ثمنا للانسجام.`
  - après : `كتم الرأي والتظاهر وتبديل الطبع والضحك ممّا يجرح تنازل عن الذات ثمنا للانسجام.`

### M-10 · MAJOR · `03-khususiyya-kawniyya/exercices/16-examen-2020-principale-m2-tahdid-al-awlama-lil-kawni.json` · Q3

Les 14 « multi » du lot ont tous trois bonnes réponses sur cinq : l'élève coche toujours trois cases. Varier ici, comme à 01/15 Q3 : deux bonnes réponses.

- option `c`
  - avant : `تُسحب حماية العمل من كلّ أجير بدعوى أنّها تعطّل حركة السوق`
  - après : `تُهجر حرفة قديمة في حيّ عتيق أمام منتوج المصانع الكبرى`
- `answerKey`
  - avant : `{"correct": ["a", "c", "e"]}`
  - après : `{"correct": ["a", "e"]}`
- explication
  - avant : `قياس الكرامة بالشراء، وحرمان كلّ أجير من الحماية، وربط العلاج بالثمن تمسّ ما يُفترض أنّه حقّ لكلّ إنسان. أمّا اندثار اللباس وتراجع اللهجة فخسارة`
  - après : `قياس الكرامة بالشراء وربط العلاج بالثمن يمسّان ما يُفترض أنّه حقّ لكلّ إنسان. أمّا اندثار اللباس وتراجع اللهجة وهجر الحرفة فخسارة`

### m-1 · MINOR · `01-aniyya-ghayriyya/exercices/14-examen-2021-principale-m3-sartre-al-wai-fi-al-kharij.json` · Q5

Explication fausse : le texte imprime « وسوف نبحث عبثا (...)، كطفلٍ يُقبِّل كتفه » ; « عبثا » précède l'image, il ne la suit pas.

- explication
  - avant : `وقبل القول إنّ البحث عنها عبث.`
  - après : `وفي الجملة نفسها التي تصف هذا البحث بأنّه عبث.`

### m-2 · MINOR · `01-aniyya-ghayriyya/exercices/13-examen-2020-controle-m3-baudrillard-ibadat-al-akhar.json` · Q5

La fin de la chaîne est annoncée par l'énoncé (« إلى أنّنا نلغي أنفسنا » = b) ; accord fautif « تصير الأفراد وأنظمتها ».

- énoncé
  - avant : `رتّب حلقات الحجّة التي ينتهي بها بودريار (جون بودريار) إلى أنّنا نلغي أنفسنا.`
  - après : `رتّب حلقات هذه الحجّة من نصّ بودريار (جون بودريار) بحيث تستند كلّ حلقة إلى ما قبلها.`
- option `a`
  - avant : `تصير الأفراد وأنظمتها مرجعا لنفسها لا منافس لها ولا محيط ولا خارج`
  - après : `بعد زوال هذا التعارض يصير الأفراد مرجعا لأنفسهم بلا منافس ولا محيط`

### m-3 · MINOR · `01-aniyya-ghayriyya/exercices/15-examen-2021-controle-m2-naskun-ajsadana.json` · Q5

L'énoncé donne la première et la dernière étape ; (d) dit que l'objection « réveille » la pensée du corps, alors que c'est la maladie ou le regard d'autrui.

- énoncé
  - avant : `رتّب مراحل فقرة تناقش القول، علما أنّها تبدأ بتسليم وتنتهي بموقف.`
  - après : `رتّب مراحل فقرة تناقش القول بحيث تستند كلّ مرحلة إلى ما قبلها.`
- option `d`
  - avant : `استخلاص أنّ ما يوقظه الاعتراض يغيّر طريقتنا اللاحقة في سكناه`
  - après : `استخلاص أنّ هذا التفكير، متى استيقظ، يغيّر طريقتنا اللاحقة في سكناه`

### m-4 · MINOR · `01-aniyya-ghayriyya/exercices/18-examen-2025-principale-m2-ma-bihi-tataqawwam.json` · Q3

Le troisième exemple (bus) n'est pas « وجه من الأطروحة » : la phrase d'annonce est fausse. L'explication numérote des options affichées dans un ordre mélangé.

- énoncé
  - avant : `لكلّ وجه من الأطروحة مثال. صِلْ كلّ مثال بما يبلغه من معنى التقوّم.`
  - après : `صِلْ كلّ وضعيّة بما تبلغه، أو لا تبلغه، من معنى التقوّم.`
- explication
  - avant : `المثال الأوّل يضع الآخر في أصل استعمال الضمير، وهو أقوى المعاني. والثاني يكشف أسلوبا سابقا على الوصف، فالغير فيه كاشف لا منشئ. والثالث حضور جنبا إلى جنب بلا علاقة.`
  - après : `مثال الطفل يضع الآخر في أصل استعمال الضمير، وهو أقوى المعاني. ومثال الرسّامة يكشف أسلوبا سابقا على الوصف، فالغير فيه كاشف لا منشئ. ومثال الراكب حضور جنبا إلى جنب بلا علاقة.`

### m-5 · MINOR · `01-aniyya-ghayriyya/exercices/19-examen-2026-principale-m1-taasil-al-wujud-maan.json` · Q5

« الترجيح الذي يقيمه القول » écarte d'avance (b) de Q1 (égalité des deux exigences).

- énoncé
  - avant : `كيف يمكن أن يُناقَش الترجيح الذي يقيمه القول دون الارتداد`
  - après : `كيف يمكن أن تُناقَش الصلة التي يقيمها القول بين طرفيه دون الارتداد`

### m-6 · MINOR · `02-tawasul-anzima-ramziyya/exercices/15-examen-2022-principale-m2-taaddud-al-wasait-wa-wahdat-al-insani.json` · Q1

Fin de phrase tronquée (« ونعبّر » sans complément).

- option `b`
  - avant : `اللغة والأسطورة والدين والفنّ والصورة وما به نلقى العالم ونعبّر`
  - après : `اللغة والأسطورة والدين والفنّ وكلّ ما به نلقى العالم ونعبّر عنه`

### m-7 · MINOR · `02-tawasul-anzima-ramziyya/exercices/15-examen-2022-principale-m2-taaddud-al-wasait-wa-wahdat-al-insani.json` · Q4

Distracteur obscur : « وليس العكس هو المطلوب » dit le contraire de ce qu'il faut.

- option `a`
  - avant : `يقلب السؤال فيجعل الوحدة هي التي تعيق التعدّد، وليس العكس هو المطلوب`
  - après : `يقلب السؤال فيجعل الوحدة هي التي تعيق التعدّد، والمطلوب عكس ذلك`

### m-8 · MINOR · `02-tawasul-anzima-ramziyya/exercices/16-examen-2023-controle-m2-al-hajja-ila-al-tawasul-wa-al-haymana.json` · Q3

Les guillemets ironiques (« حوارا », « التقارب ») ne marquent que des bonnes réponses.

- option `a`
  - avant : `مسؤول يفتح « حوارا » مع العمّال وقد حسم قراره، ليبدو القرار قرارهم`
  - après : `مسؤول يفتح حوارا مع العمّال وقد حسم قراره، ليبدو القرار قرارهم`
- option `c`
  - avant : `منصّة تدعو الناس إلى « التقارب » وتوجّه ما يرونه لتصنع آراءهم`
  - après : `منصّة تدعو الناس إلى التقارب وتوجّه ما يرونه لتصنع آراءهم`

### m-9 · MINOR · `02-tawasul-anzima-ramziyya/exercices/17-examen-2024-controle-m3-dubri-asr-al-shasha-wa-al-qiyam.json` · Q4

« اللامادّي الأوّل » n'existe pas dans la citation, qui dit « فقدت … طابعها المادّي ».

- option `a`
  - avant : `لأنّ « اللامادّي » الأوّل صفة لأداة النقل، والثاني صفة للقيم والمعاني`
  - après : `لأنّ فقدان المادّة يخصّ أداة النقل، والذي قلّ هو القيم والمعاني`

### m-10 · MINOR · `02-tawasul-anzima-ramziyya/exercices/18-examen-2026-controle-m2-al-ramz-wahm-wa-haymana-wa-yas.json` · Q2

Appariement par reprise de mots : « يوهم … ليقودهم » ↔ « وهم … لقيادة », « سوء تفاهم » ↔ « التفاهم ».

- option `l3`
  - avant : `إعلان يوهم الشباب أنّ السعادة في سلعة ليقودهم إلى شرائها`
  - après : `إعلان يصوّر السعادة في سلعة فيُقبل الشباب على شرائها`
- option `l4`
  - avant : `خصمان يزيلان سوء تفاهم بأن يشرح كلّ منهما ما قصد`
  - après : `خصمان يزول غضبهما بعد أن يشرح كلّ منهما ما قصد`

### m-11 · MINOR · `02-tawasul-anzima-ramziyya/exercices/18-examen-2026-controle-m2-al-ramz-wahm-wa-haymana-wa-yas.json` · titre

Le titre (« والأمل ») annonce la réponse au sujet, donc oriente Q1 et Q3.

- titre
  - avant : `الرمز بين الوهم والأمل في التواصل`
  - après : `الرمز بين الوهم والهيمنة والتواصل`

### m-12 · MINOR · `03-khususiyya-kawniyya/exercices/15-examen-2018-controle-m2-al-ikhtilaf-wa-al-unf-wa-al-huwiyya.json` · Q3

Genre et nombre suffisent pour apparier (« جماعة » ↔ « تُحرَم », « سكّان » ↔ « حياتهم », « امرئ » ↔ « منه »).

- option `r1`
  - avant : `تُحرَم ممّا به تعبّر عن نفسها وتنقل ذاكرتها`
  - après : `ضياع ما به يُعبَّر عن الذات وتُنقل الذاكرة`
- option `r2`
  - avant : `تُختزل ذات متعدّدة الأوجه في صفة واحدة`
  - après : `اختزال ذات متعدّدة الأوجه في صفة واحدة`
- option `r3`
  - avant : `تتفكّك الروابط التي تقوم عليها حياتهم المشتركة`
  - après : `تفكّك الروابط التي تقوم عليها الحياة المشتركة`
- option `r4`
  - avant : `يُنتزع منه حقّ القول من هو بنفسه`
  - après : `انتزاع حقّ المرء في أن يقول بنفسه من هو`

### m-13 · MINOR · `01-aniyya-ghayriyya/exercices/13-examen-2020-controle-m3-baudrillard-ibadat-al-akhar.json` · Q3

Citation inexacte entre guillemets : le sujet imprime « الشّيء نفسه دون الآخر ».

- explication
  - avant : `« شيء دون آخر »`
  - après : `« الشّيء نفسه دون الآخر »`

### m-14 · MINOR · `02-tawasul-anzima-ramziyya/exercices/16-examen-2023-controle-m2-al-hajja-ila-al-tawasul-wa-al-haymana.json` · Q2

L'explication cite un rang (« القول الأخير ») alors que les options sont mélangées à l'affichage.

- explication
  - avant : `والقول الأخير يعكس ما يميّز الحاجة التي تُقضى.`
  - après : `والقول بأنّ الحاجة لا تُقضى أبدا يعكس ما يميّزها، فهي التي تُقضى.`

### m-15 · MINOR · `03-khususiyya-kawniyya/exercices/17-examen-2024-principale-m1-al-dawa-ila-al-kawni-iddia.json` · Q1

Même défaut : « القول الأخير » dans des options mélangées.

- explication
  - avant : `والقول الأخير يقلب منزلة كلّ منهما.`
  - après : `وجعل الدعوة فعلا ماديّا والتحقّق فكرة يقلب منزلة كلّ منهما.`

### m-16 · MINOR · `03-khususiyya-kawniyya/exercices/18-examen-2025-controle-m1-al-taharrur-min-al-awlama-bil-inkhirat.json` · titre

Le titre résume le sujet en perdant « هيمنة », mot que l'énoncé fait analyser.

- titre
  - avant : `التحرّر من العولمة بالانخراط فيها؟`
  - après : `التحرّر من هيمنة العولمة بالانخراط فيها؟`

## Réserves sans correctif

- **02/14 Q3** : les quatre réponses se lisent dans le passage cité ; d1 serait plus honnête que d2, mais la rampe des difficultés du fichier interdit de baisser cette seule question.
- **01/16 Q4** : geste voisin de 01/09 Q2 (apparier un philosophe du cours à son usage dans le sujet ; هيغل et برجيه reviennent). Acceptable, car ici on demande la fonction (دعم، اعتراض، تحديد).
- **02/15 Q4** : même idée que les questions de 02/09 sur كاسيرر (l'unité est dans la capacité, pas dans les produits). Acceptable : ici, il faut trouver l'erreur d'un raisonnement.
- **01/17 Q5** : le texte n'est pas redonné, mais chaque justification se déduit du sens ; non bloquant.
- **01/11** écrit « مارلوبونتي » comme le sujet imprimé, le cours écrit « ميرلوبونتي » : fidèle au sujet, à garder.
- **02/14** écrit « بورديو » seul, comme le demande la consigne de routage ; 01/17 n'emploie pas la question imprimée au mot changé.
- **03/17 Q4** : l'énoncé (« لا يستغني عن الكونيّ ») oriente un peu vers la clé de Q6 ; **01/19 Q1** et **03/16 Q1** sont confirmées par les énoncés suivants. Indices faibles, laissés en l'état.
- Aucune option ne porte de `misconceptionTag` dans ces 19 missions ; c'est aussi le cas des autres exercices des trois chapitres.

## Seconde lecture

Les 27 corrections sont posées ; chaque question réécrite a été relue avec ses options, sa clé et son explication, et les citations comparées aux transcriptions.

- **Confirmés** : 25 points sur 27, dont 01/11 Q6 (ordre b d a c, seul possible), 02/17 Q1 (un seul appariement complet tient) et 02/17 Q5 (a et e seulement). Aucune clé changée.
- **Repris, 01/13 Q5 (m-2), explication** : elle parlait encore des « أنظمة », retirées de l'option a. Avant : `من أنظمة لا ترجع إلاّ إلى ذاتها` ; après : `من أفراد لا يرجعون إلاّ إلى أنفسهم`.
- **Repris, 03/15 Q3 (m-12), r4** : « امرئ » (l4) ↔ « المرء » (r4) laissait un indice de surface. Avant : `انتزاع حقّ المرء في أن يقول بنفسه من هو` ; après : `انتزاع الحقّ في أن تقول الذات بنفسها من هي`.
