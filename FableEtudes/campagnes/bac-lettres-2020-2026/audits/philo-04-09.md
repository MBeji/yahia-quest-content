# Audit — philosophie, Bac Lettres, chapitre 04 (missions 11 à 20) et chapitre 09 (entier)

Périmètre : `04-ilm-haqiqa-namdhaja/exercices/` 11 à 20 et `09-kitabat-al-maqal/` (cours, résumé, quiz, 4 exercices, chapter.json), soit 98 questions. Aucun fichier de contenu modifié.

## Bilan

| Mesure                               | Résultat                                                                                                                                                                                               |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Questions auditées                   | 98 (65 dans les missions 11 à 20, 33 dans le chapitre 09)                                                                                                                                              |
| Réponse à l'aveugle = clé            | 91 sur 91                                                                                                                                                                                              |
| Clé vue avant de répondre            | 7 : toute la mission 11, affichée en entier par erreur. Clés relues ensuite, aucune à changer                                                                                                          |
| Clés fausses                         | 0 ; deux sont attaquables (M-6, M-7)                                                                                                                                                                   |
| Constats avec correctif              | 0 BLOCKER, 10 MAJOR, 12 MINOR ; plus 6 notes sans correctif                                                                                                                                            |
| Citations des sujets                 | missions 11 à 20 : toutes trouvées dans les transcriptions par script. Exercices du chapitre 09 : tous les sujets officiels trouvés ; le reste est de la copie d'élève inventée, présentée comme telle |
| Transcriptions contre images         | les 10 sujets des missions, 2023 principale, et 2026 principale en partie (les deux premiers sujets et le début du texte) : aucun écart. Les autres sujets des mêmes pages n'ont pas été comparés      |
| Chapitre adéquat                     | 10 missions sur 10                                                                                                                                                                                     |
| Fuites                               | dans une mission : 2 (M-3, m-7). Entre les trois sujets d'une session : non recherchées question par question                                                                                          |
| Clé la plus longue                   | 7 QCM, égalités comprises : 14 Q1, 16 Q4, 18 Q1, 18 Q5, 20 Q1, 09/02 Q5, 09/02 Q6, avec 2 caractères d'écart au plus                                                                                   |
| Cours 09 contre fiche et cours 01-08 | thèses prêtées aux auteurs conformes ; tableau des temps = 240 minutes ; aucun barème attribué au Ministère                                                                                            |

Non lancés : `content:check`, `content:qa`, lint (à faire après les corrections).

Chaque « avant » a été retrouvé une seule fois dans son fichier, et les JSON restent valides une fois les « après » posés. Dans les QCM modifiés (M-6, M-7, M-8, m-8, m-12), la clé n'est jamais la plus longue.

## MAJOR

### M-1 · `04-ilm-haqiqa-namdhaja/exercices/11-examen-2017-controle-m3-morin-jibal-al-jalid.json` · Q7

La question demande une réponse « qui vient du texte » sans donner de passage. Elle ne se lit pas seule.

- avant : `يعترض قارئ على موران: « ما دام العلم لا يعكس الواقع، فنظريّاته آراء كسائر الآراء ». أيّ ردّ يستمدّ من النصّ ويضع حدّا لهذا الاستنتاج؟`
- après : `يقول موران: « فإنّ شأن النظريات العلمية هو أن تمنح شكلاً وترتيباً وتنظيماً للمعطيات التي تمّ التحقّق منها والتي تتأسّس عليها. » ويقول: « ليس من جوهر علميّة العلم أن يعكس الواقع بل أن يترجمه في نظريات متغيّرة وقابلة للدحض. » (ادغار موران، علمٌ بضمير) — يعترض قارئ: « ما دام العلم لا يعكس الواقع، فنظريّاته آراء كسائر الآراء ». أيّ ردّ يضع حدّا لهذا الاستنتاج؟`

### M-2 · `04-ilm-haqiqa-namdhaja/exercices/14-examen-2021-controle-m3-frisal-al-daw.json` · Q7

Même défaut : « نقاش نصّ فريزال » est cité sans aucun passage, et l'élève ne sait pas ce que l'objection vise.

- avant : `يختم نقاش نصّ فريزال بالاعتراض: « لو لم يكن في الظواهر ما يوافق النموذج، فكيف ميّزنا بين نموذج ناجع وآخر فاشل؟ ». ما الذي يصيبه هذا الاعتراض؟`
- après : `يقول فريزال: « فالنموذج، من جهة الماهية، لا يمكن أن يكون حقيقيّا. » (سيلفستر فريزال، نماذج وقياسات) — يعترض قارئ: « لو لم يكن في الظواهر ما يوافق النموذج، فكيف ميّزنا بين نموذج ناجع وآخر فاشل؟ ». ما الذي يصيبه هذا الاعتراض؟`

### M-3 · `04-ilm-haqiqa-namdhaja/exercices/16-examen-2023-controle-m3-bouleau-al-qadariyya.json` · Q2

L'appariement renvoie à un paragraphe absent, et r1 (« تجديدات تُفرض أمرا واقعا دون إقرار ديمقراطيّ ») donne la clé de Q3 (b). Les paires l1-r3, l2-r2, l3-r4, l4-r1 et l'explication restent valables.

- avant : `يذكر بولو في فقرته الأولى أكثر من نظر إلى العلم (نيكولا بولو، المصادفة. النمذجة والتفكير النقدي). صِلْ كلّ طرف بما ينشغل به أو يقوله.`
- après : `صِلْ كلّ مقطع من الفقرة الأولى من نصّ بولو بنوع النظر إلى العلم الذي يعبّر عنه.\n(نيكولا بولو، المصادفة. النمذجة والتفكير النقدي)`

- avant : `العلماء في مسارهم الفرضيّ الاستنتاجيّ`
- après : `« إذ ينقد العلماء النمذجات التي يعتمدونها. »`

- avant : `الإبستمولوجيّون`
- après : `« أي هل تنتسب هذه المعرفة إلى حقل العلم؟ »`

- avant : `كثيرون من الناس`
- après : `« فالعلم، بالنسبة إلى الكثيرين، مفيد في جوهره ولا يحتاج إلى مزيد من التفكير فيه. »`

- avant : `بعض علماء الاجتماع المعاصرين`
- après : `« غير أنّ التفكير في الانعكاسات الاجتماعيّة للعلم لم يقطع بعدُ أشواطا كبيرة. »`

- avant : `تجديدات تُفرض أمرا واقعا دون إقرار ديمقراطيّ`
- après : `ملاحظة نقص في النظر إلى ما يفعله العلم بالناس`

- avant : `هل تنتسب المعرفة الناتجة عن ذلك إلى حقل العلم؟`
- après : `سؤال عن منزلة معرفة ما بين العلم وغيره`

- avant : `مراجعة النمذجات التي يعتمدونها هم أنفسهم`
- après : `مراجعة داخليّة يقوم بها أهل البحث أنفسهم`

- avant : `العلم نافع في جوهره ولا يستدعي مزيد تفكير`
- après : `اطمئنان شائع يعفي من المساءلة`

### M-4 · `04-ilm-haqiqa-namdhaja/exercices/17-examen-2024-principale-m2-al-tabie-al-iftiradhi.json` · Q4

Même geste et mêmes étapes que `09-examen-2016-controle-m3-schrodinger-mulaama.json` Q3 : supposer, déduire, comparer, garder ou réviser. Le nouvel ordre est `["b","d","a","c"]` (il remplace `["c","d","a","b"]`).

- avant : `رتّب خطوات حجّة تسنده، من نقطة الانطلاق إلى حصيلتها.`
- après : `رتّب جمل هذه الفقرة من لحظة التحليل.`

- avant : `نرصد تلك الحالة ونقابل ما وقع بما استنتجناه`
- après : `وما وقع لا يقول وحده لماذا وقع هو ولم يقع سواه.`

- avant : `نحتفظ بالافتراض أو نعدّله، وقد صرنا نعرف عن الظاهرة ما لم نكن نعرف`
- après : `يبدو الافتراض أوّلا نقيض المعرفة، لأنّها تقول ما هو قائم وهو يقول ما قد يكون.`

- avant : `نفترض علاقة بين متغيّرات ظاهرة لا نرى آليّتها`
- après : `فنحتاج إذن إلى افتراض ما لم يقع حتّى نفهم ما وقع.`

- avant : `نستنتج ممّا افترضناه ما ينبغي أن يقع في حالة لم تُرصد`
- après : `غير أنّ هذا التقابل يغفل أنّنا لا نرى من الظاهرة إلاّ ما وقع منها.`

- avant : `لا استنتاج قبل وجود فرض يُستنتج منه، ولا مقابلة قبل استنتاج ما يُقابَل، ولا حكم على الفرض قبل المقابلة. وبهذا المسار يصير الافتراض طريقا إلى المعرفة لا عائقا دونها.`
- après : `« هذا التقابل » يعود إلى المقابلة بين الافتراض والمعرفة، و« وما وقع » تلتقط آخر الجملة التي قبلها، و« إذن » تستخلص الحاجة إلى الافتراض. وبهذا المسار يصير الافتراض طريقا إلى المعرفة لا عائقا دونها.`

### M-5 · `04-ilm-haqiqa-namdhaja/exercices/20-examen-2026-controle-m1-al-buad-an-al-haqiqa.json` · Q4

L'appariement se résout par mots repris (« امتحان » / « للامتحان », « هذا الاتّساق » / « اتّساق »), sans comprendre. Paires inchangées.

- avant : `يضعف القول، فالنماذج من أدوات تعريض الأفكار للامتحان`
- après : `يضعف القول، فالنموذج يكشف خطأ الفكرة حين تُعرض على التجربة`

- avant : `يضعف القول من جهة أنّ الصورنة تضبط هذا الاتّساق`
- après : `يضعف القول، فبناء النموذج برموز وقواعد يمنع التناقض`

### M-6 · `09-kitabat-al-maqal/quiz.json` · Q5

La clé durcit la citation : « لا يهتمّ … قدر اهتمامه » est une affaire de degré, le savoir reste cherché. C'est ce que dit `07-examen-2012-principale-m2…` Q1 (chapitre 04), sur la même phrase. L'élève reçoit donc deux lectures contraires.

- avant : `لكنّ هذا يسلّم بأنّنا نتحكّم في شيء دون أن نعرفه.`
- après : `لكنّ هذا يسلّم بأنّ التحكّم ينفصل عن المعرفة.`

- avant : `يفصل القول بين التحكّم والمعرفة، فهو يفترض أنّ أحدهما يقوم دون الآخر، وهذا ما يستحقّ الفحص.`
- après : `يقارن القول بين مطلبين، فهو يفترض أنّ أحدهما ينفصل عن الآخر، وهذا ما يستحقّ الفحص.`

### M-7 · `09-kitabat-al-maqal/exercices/03-revision.json` · Q6

L'explication dit que la valeur scientifique « ne paraît dans aucun élément ». C'est faux : l'élément 2 (« كيف يعرّفنا نموذج مفترض بالواقع ») la montre, et la mission 17 Q1 la définit justement comme « ما تنتجه النمذجة من معرفة ». La clé se plaide mal. Après : un sujet où l'oubli est net (2018, contrôle).

- avant : `دورة 2024، الرئيسيّة: قيل: «لا يتعارض الطابع الافتراضي للنماذج العلميّة مع قدرتها على إنتاج معرفة بالواقع». حلّل هذا القول وناقشه مبرزا القيمة العلميّة للنّمذجة. خطّط مترشّح: «1. معنى الافتراضيّ. 2. كيف يعرّفنا نموذج مفترض بالواقع. 3. متى يعزلنا الافتراض عن الواقع. خاتمة: لا تعارض، متى راقبت التجربة النموذج.» ماذا أهمل من المطلوب؟`
- après : `دورة 2018، المراقبة: قيل: «ليس الاختلاف نقيض الهويّة بل العنف». حلّل هذا القول وناقشه مبيّنا كيف يكون العنف تهديدا للهويّة. خطّط مترشّح: «1. معنى الهويّة والاختلاف. 2. لماذا لا ينفي الاختلاف الهويّة. 3. متى يصعب على الهويّة أن تقبل الاختلاف. خاتمة: الاختلاف لا يناقض الهويّة، متى اعتُرف به.» ماذا أهمل من المطلوب؟`

- avant : `عنصرا يبيّن ما تضيفه النمذجة إلى العلم`
- après : `عنصرا يبيّن ما يفعله العنف بالهويّة`

- avant : `التعليمة تقول «مبرزا القيمة العلميّة للنّمذجة»، ولا يظهر هذا في أيّ عنصر.`
- après : `التعليمة تقول «مبيّنا كيف يكون العنف تهديدا للهويّة»، والعنف لا يظهر في أيّ عنصر.`

### M-8 · `09-kitabat-al-maqal/exercices/03-revision.json` · Q7

Doublon de `07-akhlaq-khayr-saada/exercices/19-examen-2026-principale-m3-spinoza-raghba-wa-khayr.json` Q2 : même phrase de Spinoza, même geste (l'opinion écartée), même clé. Après : même geste, autre texte. La clé reste a.

- avant : `دورة 2026، الرئيسيّة، نصّ سبينوزا: «إنّنا لا نرغبُ في أيّ شيءٍ لكوْننا نعتقدُه شيئًا طيّبًا، بل على العكسِ، نحن نُسمِّي الشيءَ الذي نرغَب فيه شيئًا طيّبًا». أيّ رأي يستبعده الكاتب؟`
- après : `دورة 2015، الرئيسيّة، نصّ لويس لافال: «لن يتوصّل الأنا أبدا إلى إدراك طبيعته الحقّة على نحو مباشر؛ غير أنّ أحقر الكائنات وأصغر الأشياء وأتفه الأحداث هي بمثابة علامات تكشف للأنا طبيعته الحقّة.» أيّ رأي يستبعده الكاتب؟`

- avant : `أنّ حكمنا على الشيء بأنّه طيّب يسبق رغبتنا فيه`
- après : `أنّ الأنا يكفيه أن ينظر في نفسه ليعرف طبيعته`

- avant : `أنّ رغبتنا في الشيء هي التي تجعلنا نسمّيه طيّبا`
- après : `أنّ أشياء صغيرة حوله قد تكشف للأنا من يكون`

- avant : `أنّ الناس يختلفون في ما يعدّونه طيّبا أو سيّئا بينهم`
- après : `أنّ الناس ينسون سريعا أتفه ما يقع لهم من الأحداث`

- avant : `أنّ الإنسان قد يرغب في أشياء كثيرة في وقت واحد`
- après : `أنّ بعض الكائنات أحقر من غيرها في نظر العلماء`

- avant : `ما يأتي بعد «لا» هو المستبعَد: أن نرغب في الشيء لأنّنا حكمنا عليه أوّلا. وما يأتي بعد «بل على العكس» هو الأطروحة. أمّا اختلاف الناس وكثرة الرغبات فلا يذكرهما المقطع ولا ينفيهما.`
- après : `ما يأتي بعد «لن» هو المستبعَد: أن يدرك الأنا طبيعته مباشرة. وما يأتي بعد «غير أنّ» هو الأطروحة: يعرفها بعلامات من حوله. أمّا نسيان الأحداث ونظر العلماء فلا يذكرهما المقطع ولا ينفيهما.`

### M-9 · `09-kitabat-al-maqal/cours.md` · § ⚖️, modèle « النقاش والخاتمة », étapes 1 et 2

La copie modèle ne respecte pas sa propre liste : « جملة الانتقال تذكر ما ثبت وما بقي يُسأل عنه » n'y figure pas. L'essai complet, lui, a la bonne phrase : elle est reprise ici telle quelle.

- avant : `في خدمة المصلحة العامّة دائما.» _يُبحث عن: مكسب نحتفظ به حتّى النهاية._`
- après : `في خدمة المصلحة العامّة دائما. لكن هل أثبتنا أنّ التنافي محتوم، أم أنّه كثير الوقوع فقط؟» _يُبحث عن: مكسب نحتفظ به حتّى النهاية، ثمّ جملة انتقال._`

- avant : `2. «غير أنّه يفترض أنّ النجاعة أكبر مردود`
- après : `2. «إنّه يفترض أنّ النجاعة أكبر مردود`

### M-10 · `09-kitabat-al-maqal/cours.md` · § 📖, modèle, étape 2

L'adverse (المستبعَدة) n'est jamais dite, alors que la liste et la définition l'exigent. Et la glose sur « le regard d'autrui » est prêtée à l'auteur, contre la règle de la même section (« أنسب إلى الكاتب ما في النصّ وحده »).

- avant : `يربط الكاتب العزلة بالحرّيّة، لأنّ من يعيش تحت نظر غيره يحسب حسابه قبل أن يفعل.`
- après : `يكتب شوبنهاور ضدّ من يظنّ أنّ الحياة بين الناس تحقّق ذواتنا. فهو يربط العزلة بالحرّيّة، ويمكن أن نفهم ذلك هكذا: من يعيش تحت نظر غيره يحسب حسابه قبل أن يفعل.`

## MINOR

### m-1 · `09-kitabat-al-maqal/cours.md` · § 📖, extrait de Schopenhauer

Le modèle dit que le texte « révèle » que la مسايرة est une fuite de soi ; la phrase qui le fonde a été coupée.

- avant : `كلّما كان الإنسان غنيّا بذاته، قلّت حاجته إلى الآخرين.`
- après : `كلّما كان الإنسان غنيّا بذاته، قلّت حاجته إلى الآخرين. […] إنّ الإحساس المضادّ هو الذي يجعل عامّة الناس أكثر اجتماعيّة ومسايرة، إذ من اليسير عليهم تحمّل الآخرين أكثر من تحمّل ذواتهم.`

### m-2 · `09-kitabat-al-maqal/cours.md` · § 📖, liste

Deux liens cités ne sont pas dans l'extrait donné.

- avant : `«ذلك أنّ»، «بل»، «وفي المحصّلة»، «وعلاوة على ذلك».`
- après : `«ذلك أنّ»، «لأنّ»، «وإنّما»، «بل».`

### m-3 · `09-kitabat-al-maqal/cours.md` · § 🕓, définition

La forme « ما رأيك؟ » n'est jamais expliquée, mais le quiz (Q3) l'utilise.

- avant : `وأبرز ما تسمّيه «مبرزا».`
- après : `وأبرز ما تسمّيه «مبرزا». وقد تُختصر التعليمة في «ما رأيك ؟»، والعمل المطلوب واحد.`

### m-4 · `09-kitabat-al-maqal/cours.md` · § ⚖️, verifie (2023, principale)

Consigne imprimée omise, alors que le cours vient de dire que « مبرزا… » commande une place visible.

- avant : `«بقدر ما ينشَدّ الفنّ إلى الحقيقة تتضاءل قيمة الإبداع فيه». اكتب`
- après : `«بقدر ما ينشَدّ الفنّ إلى الحقيقة تتضاءل قيمة الإبداع فيه». حلّل هذا القول وناقشه مبرزا قيمة الإبداع في الفن. اكتب`

### m-5 · `09-kitabat-al-maqal/cours.md` · § ✅, essai complet

Troisième condition affirmée, jamais argumentée.

- avant : `أن يكون للعامل نصيب ممّا ينتج، وأن يحمي القانون أجره وراحته، وأن يجد في ما يفعله معنى.`
- après : `أن يكون للعامل نصيب ممّا ينتج، وأن يحمي القانون أجره وراحته.`

### m-6 · `04-ilm-haqiqa-namdhaja/exercices/11-examen-2017-controle-m3-morin-jibal-al-jalid.json` · Q4 b

L'ellipse de Mars est déjà dans le cours, dans 03-revision Q1 et dans la mission 08 Q4.

- avant : `إحلال المدار الإهليلجيّ محلّ الدوائر في وصف حركة المرّيخ`
- après : `اعتبار الأرض كوكبا يدور بعد أن كانت مركز كلّ الحركات`

- avant : `شكل المدار أو المفاهيم المنظِّمة`
- après : `مركز الحركات أو المفاهيم المنظِّمة`

### m-7 · `04-ilm-haqiqa-namdhaja/exercices/13-examen-2021-principale-m2-thawra-wa-azma.json` · Q5

« تفكّ التلازم بين النمذجة والأزمة » souffle la clé de Q6 (lien nécessaire ou non).

- avant : `تصلح حدّا وجيها للقول، أي تفكّ التلازم بين النمذجة والأزمة دون إنكار الخطر؟`
- après : `تصلح حدّا وجيها للقول، دون إنكار الخطر؟`

### m-8 · `04-ilm-haqiqa-namdhaja/exercices/15-examen-2022-principale-m3-armat-al-fil.json` · Q2

L'auteur écrit « يكاد » ; l'énoncé et la clé en font un fait accompli.

- avant : `ما الذي يترتّب على انصهار زمن الفهم وزمن الفعل؟`
- après : `ما الذي يترتّب على هذا التقارب بين الزمنين؟`

- avant : `لا تبقى مهلة بين معرفة الظاهرة والتدخّل الذي يبدّلها`
- après : `تكاد تزول المهلة بين معرفة الظاهرة والتدخّل فيها`

### m-9 · `04-ilm-haqiqa-namdhaja/exercices/18-examen-2025-principale-m1-tashwih-wa-haja.json` · Q1

La consigne imprimée du sujet n'apparaît nulle part dans la mission.

- avant : `قيل: « قد تُشوّه النمذجة قيمة العلم ولكنّه يظّل دائما في حاجة إليها ». — ما الذي يلزم`
- après : `قيل: « قد تُشوّه النمذجة قيمة العلم ولكنّه يظّل دائما في حاجة إليها ». والتعليمة: « حلّل هذا القول وناقشه مبرزا قيمة النمذجة في العلم. » — ما الذي يلزم`

### m-10 · `04-ilm-haqiqa-namdhaja/exercices/19-examen-2025-controle-m3-lemoigne-al-tarkib.json` · Q4

L'option d n'est pas réfutable à partir de l'énoncé : le libre choix du système n'y est pas dit.

- avant : `مع دعوته إلى رفض تشويه الظاهرة.`
- après : `مع دعوته إلى أن يختار المُنمذج نسقه بحرّيّة وإلى رفض تشويه الظاهرة.`

### m-11 · `04-ilm-haqiqa-namdhaja/exercices/19-examen-2025-controle-m3-lemoigne-al-tarkib.json` · Q1, explication

L'épreuve imprime « لومانيو », le cours du chapitre écrit « لوموانيه » : même auteur, l'élève ne peut pas le savoir.

- avant : `فهي مواقف يتبنّاها الكاتب نفسه في نصّه.`
- après : `فهي مواقف يتبنّاها الكاتب نفسه في نصّه. (لومانيو في ورقة الامتحان هو لوموانيه في الدرس.)`

### m-12 · `04-ilm-haqiqa-namdhaja/exercices/20-examen-2026-controle-m1-al-buad-an-al-haqiqa.json` · Q3 c

Phrase ambiguë (qui est plus précis, la représentation ou la prévision ?).

- avant : `ظاهرة غامضة أتاح فيها تمثيل أدقّ توقّعا طابق الرصد`
- après : `ظاهرة غامضة طابق توقّعها الرصد بعد تحسين نموذجها`

## Notes sans correctif imposé

- n-1 · Missions 12 Q4 et 15 Q1 : même geste (situation ↔ fonction du modèle), avec توقّع et استكشاف dans les deux. Acceptable si on garde les deux ; sinon remplacer 12 Q4.
- n-2 · Mission 16 Q5 : d et e reprennent presque la citation. Sa difficulté est plutôt 1 que 2.
- n-3 · 09/01-pratique Q7 et mission 16 (après M-3) citent la même phrase de Bouleau, avec deux questions différentes.
- n-4 · 09/02-boss Q1 et `02-tawasul…/16` Q4 : deux mises en ordre sur le même sujet (2023, contrôle), aux phrases différentes. De même 09/04-defi Q3 et `03-khususiyya…/11` Q4 (2015, contrôle).
- n-5 · Dans le chapitre 09, la clé est souvent la plus courte ou à égalité (10 QCM sur 23). L'indice est faible, mais à surveiller.
- n-6 · Chapitre jumeau `philosophie-bac/06-kitabat-al-muhawala` : aucune suite de 7 mots commune hors sujets et métadonnées. Les gestes se ressemblent (repérer le défaut d'une copie), les sujets et les copies diffèrent.

## Réponses question par question

Appariements notés gauche-droite. « vue » : clé connue avant de répondre.

| Question   | Ma réponse          | Clé                 | Verdict                         |
| ---------- | ------------------- | ------------------- | ------------------------------- |
| 04/11 Q1   | vue                 | c                   | bonne                           |
| 04/11 Q2   | vue                 | d                   | bonne                           |
| 04/11 Q3   | vue                 | l1r4,l2r2,l3r3,l4r1 | bonne                           |
| 04/11 Q4   | vue                 | bc                  | m-6                             |
| 04/11 Q5   | vue                 | d                   | bonne                           |
| 04/11 Q6   | vue                 | c                   | bonne                           |
| 04/11 Q7   | vue                 | a                   | M-1                             |
| 04/12 Q1   | d                   | d                   | bonne                           |
| 04/12 Q2   | c                   | c                   | bonne                           |
| 04/12 Q3   | c                   | c                   | bonne                           |
| 04/12 Q4   | l1r2,l2r1,l3r3,l4r4 | l1r2,l2r1,l3r3,l4r4 | même geste que 15 Q1 (note n-1) |
| 04/12 Q5   | c                   | c                   | bonne                           |
| 04/12 Q6   | d                   | d                   | bonne                           |
| 04/13 Q1   | a                   | a                   | bonne                           |
| 04/13 Q2   | b                   | b                   | bonne                           |
| 04/13 Q3   | b                   | b                   | bonne                           |
| 04/13 Q4   | l1r4,l2r1,l3r2,l4r3 | l1r4,l2r1,l3r2,l4r3 | bonne                           |
| 04/13 Q5   | be                  | be                  | m-7                             |
| 04/13 Q6   | a                   | a                   | bonne                           |
| 04/14 Q1   | b                   | b                   | bonne                           |
| 04/14 Q2   | b                   | b                   | bonne                           |
| 04/14 Q3   | d                   | d                   | bonne                           |
| 04/14 Q4   | a                   | a                   | bonne                           |
| 04/14 Q5   | bc                  | bc                  | bonne                           |
| 04/14 Q6   | d                   | d                   | bonne                           |
| 04/14 Q7   | b                   | b                   | M-2                             |
| 04/15 Q1   | l1r3,l2r4,l3r2,l4r1 | l1r3,l2r4,l3r2,l4r1 | même geste que 12 Q4 (note n-1) |
| 04/15 Q2   | c                   | c                   | m-8                             |
| 04/15 Q3   | c                   | c                   | bonne                           |
| 04/15 Q4   | a                   | a                   | bonne                           |
| 04/15 Q5   | b                   | b                   | bonne                           |
| 04/15 Q6   | d                   | d                   | bonne                           |
| 04/15 Q7   | a                   | a                   | bonne                           |
| 04/16 Q1   | a                   | a                   | bonne                           |
| 04/16 Q2   | l1r3,l2r2,l3r4,l4r1 | l1r3,l2r2,l3r4,l4r1 | M-3                             |
| 04/16 Q3   | b                   | b                   | bonne                           |
| 04/16 Q4   | a                   | a                   | bonne                           |
| 04/16 Q5   | de                  | de                  | note n-2                        |
| 04/16 Q6   | b                   | b                   | bonne                           |
| 04/16 Q7   | c                   | c                   | bonne                           |
| 04/17 Q1   | b                   | b                   | bonne                           |
| 04/17 Q2   | c                   | c                   | bonne                           |
| 04/17 Q3   | a                   | a                   | bonne                           |
| 04/17 Q4   | cdab                | cdab                | M-4                             |
| 04/17 Q5   | a                   | a                   | bonne                           |
| 04/17 Q6   | b                   | b                   | bonne                           |
| 04/18 Q1   | d                   | d                   | m-9                             |
| 04/18 Q2   | be                  | be                  | bonne                           |
| 04/18 Q3   | b                   | b                   | bonne                           |
| 04/18 Q4   | d                   | d                   | bonne                           |
| 04/18 Q5   | b                   | b                   | bonne                           |
| 04/18 Q6   | b                   | b                   | bonne                           |
| 04/19 Q1   | a                   | a                   | m-11                            |
| 04/19 Q2   | d                   | d                   | bonne                           |
| 04/19 Q3   | c                   | c                   | bonne                           |
| 04/19 Q4   | bc                  | bc                  | m-10                            |
| 04/19 Q5   | b                   | b                   | bonne                           |
| 04/19 Q6   | c                   | c                   | bonne                           |
| 04/19 Q7   | b                   | b                   | bonne                           |
| 04/20 Q1   | c                   | c                   | bonne                           |
| 04/20 Q2   | d                   | d                   | bonne                           |
| 04/20 Q3   | c                   | c                   | m-12                            |
| 04/20 Q4   | l1r3,l2r1,l3r2      | l1r3,l2r1,l3r2      | M-5                             |
| 04/20 Q5   | b                   | b                   | bonne                           |
| 04/20 Q6   | d                   | d                   | bonne                           |
| 09/quiz Q1 | b                   | b                   | bonne                           |
| 09/quiz Q2 | c                   | c                   | bonne                           |
| 09/quiz Q3 | a                   | a                   | bonne                           |
| 09/quiz Q4 | d                   | d                   | bonne                           |
| 09/quiz Q5 | b                   | b                   | M-6                             |
| 09/quiz Q6 | c                   | c                   | bonne                           |
| 09/01 Q1   | l1r2,l2r4,l3r1,l4r3 | l1r2,l2r4,l3r1,l4r3 | bonne                           |
| 09/01 Q2   | a                   | a                   | bonne                           |
| 09/01 Q3   | bdac                | bdac                | bonne                           |
| 09/01 Q4   | d                   | d                   | bonne                           |
| 09/01 Q5   | bd                  | bd                  | bonne                           |
| 09/01 Q6   | b                   | b                   | bonne                           |
| 09/01 Q7   | c                   | c                   | note n-3                        |
| 09/01 Q8   | a                   | a                   | bonne                           |
| 09/02 Q1   | cadb                | cadb                | note n-4                        |
| 09/02 Q2   | ac                  | ac                  | bonne                           |
| 09/02 Q3   | l1r3,l2r2,l3r4,l4r1 | l1r3,l2r2,l3r4,l4r1 | bonne                           |
| 09/02 Q4   | b                   | b                   | bonne                           |
| 09/02 Q5   | d                   | d                   | bonne                           |
| 09/02 Q6   | c                   | c                   | bonne                           |
| 09/03 Q1   | a                   | a                   | bonne                           |
| 09/03 Q2   | d                   | d                   | bonne                           |
| 09/03 Q3   | ace                 | ace                 | bonne                           |
| 09/03 Q4   | b                   | b                   | bonne                           |
| 09/03 Q5   | dbca                | dbca                | bonne                           |
| 09/03 Q6   | c                   | c                   | M-7                             |
| 09/03 Q7   | a                   | a                   | M-8                             |
| 09/04 Q1   | acd                 | acd                 | bonne                           |
| 09/04 Q2   | c                   | c                   | bonne                           |
| 09/04 Q3   | bedac               | bedac               | bonne                           |
| 09/04 Q4   | b                   | b                   | bonne                           |
| 09/04 Q5   | d                   | d                   | bonne                           |
| 09/04 Q6   | a                   | a                   | bonne                           |

## Seconde lecture

Les 22 corrections sont posées ; chaque question réécrite a été relue avec ses options, sa clé et son explication, et les citations comparées aux transcriptions.

- **Confirmés** : 16 points sur 22, dont 04/16 Q2 (un seul appariement) et 09/03 Q7 (clé a). Aucune clé changée.
- **Repris, 04/17 Q4 (M-4)** : l'ordre b d c a se défendait aussi, car « وما وقع » pouvait suivre « حتّى نفهم ما وقع ». La clé b d a c est désormais la seule.
  - a, avant : `وما وقع لا يقول وحده…` ; après : `وهذا الذي وقع لا يقول وحده…`
  - c, avant : `فنحتاج إذن إلى افتراض ما لم يقع حتّى نفهم ما وقع.` ; après : `فلا جواب عن هذا السؤال إلاّ بافتراض ما لم يقع ومقارنته بما وقع.`
  - explication accordée à ces deux liens.
- **Repris, 09/quiz Q5 (M-6), clé et explication** : « ينفصل » affirmait encore une séparation réelle, alors que le sujet ne parle que de degré. Avant : `ينفصل عن` ; après : `يمكن فصله عن`.
- **Repris, 09/03 Q6 (M-7), option a et explication** : « المفهوم الأساسيّ » pouvait désigner la violence, jamais définie dans le plan, donc a se défendait. Avant : `تحديدا لمعنى المفهوم الأساسيّ في القول` ; après : `تحديدا لمعنى الهويّة ولمعنى الاختلاف`.
- **Repris, cours 09** :
  - M-9, étape 2, pronom sans antécédent clair après la phrase de transition. Avant : `إنّه يفترض` ; après : `إنّ القول به يفترض`, comme dans l'essai complet.
  - M-10, « فهو » pouvait renvoyer à l'adversaire. Avant : `فهو يربط` ; après : `فالكاتب يربط`.
  - m-5, il ne reste que deux conditions. Avant : `بشروط` ; après : `بشرطين`.
- **Réserve** : 09/03 Q7 cite la même phrase de Lavelle que `01-aniyya-ghayriyya/exercices/08-examen-2015-principale-m3-lavelle-miraa.json` Q3, avec une idée voisine (pas de connaissance directe de soi). Le geste diffère (opinion écartée, contre conséquences à cocher) : laissé en l'état.
