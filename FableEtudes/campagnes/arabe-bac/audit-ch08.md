# Audit — arabe-bac, chapitre 08

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 12 bloquants et 16 mineurs corrigés ; la contre-vérification a laissé 1 bloquant (redite créée par une phrase ajoutée au cours) et 1 mineur, corrigés avec le texte exact de l'auditeur → PASSE.

## Audit ch08 `08-khatt-tajrid-jamal` : **À CORRIGER** (12 BLOQUANTS, 16 MINEURS)

**Contrôles**
- **Citations** : 168 segments entre « » passés au script, 129 identiques à la fiche, tashkeel compris. Les 39 autres sont des phrases d'entraînement ou des mots de l'auteur, sauf une citation altérée (B11).
- **Images** : j'ai relu les p. 126, 129, 130, 132, 135, 136 et 140 (1024×1382). Aucune citation employée n'est douteuse. « فـبعْض » sans tanwin est bien imprimé ainsi.
- **Questions** : 32 résolues avant lecture des clés, aucune clé fausse. Q4 du boss a toutefois une clé que son explication contredit (B3).
- **Gates** : `content:check` passe. `qa:strict` et `content:tranche` ne signalent rien sur le 08.
- **Remplacements** : citations revérifiées au script (toutes présentes dans la fiche). J'ai mesuré la longueur des options, puis allongé trois distracteurs après coup sans relancer la mesure.

---
## BLOQUANTS

**B1. `cours.md` § الفاء, `::: definition` : règle fausse.**
- « للعطف (فعلٌ يلي فعلًا) » exclut le عطف entre noms.
- Le cours oppose عطف et نتيجة, alors que la فاء de conséquence est elle-même عاطفة. Le manuel (p. 141, q. 6) ne fait barrer qu'UNE fonction sur trois, donc deux peuvent coexister.

Remplacer la définition :
> **الفاء** قد تكونُ **للعطف** (تعطفُ اسمًا على اسمٍ أو فعلًا على فعلٍ مع التّرتيب)، أو **للنّتيجة** (ما بعدَها مسبَّبٌ عمّا قبلَها)، أو **للاستئناف** (تفتتحُ كلامًا جديدًا لا يدخلُ في حكمِ ما قبلَه).

Ajouter à la fin du `> ⚠️` :
> وفاءُ النّتيجةِ عاطفةٌ أيضًا، غيرَ أنّها تزيدُ على التّرتيبِ معنى السّبب، فنسمّيها بهذا المعنى الأخصّ.

**B2. `cours.md` § «إنّ», `::: definition` : règle fausse.** « الخبرُ الخالي منه ابتدائيّ » signifie « sans إنّ ». Or le ch01 enseigne que « قد نجحَ أخوك » est طلبيّ. Remplacer la 2ᵉ phrase :
> فالخبرُ الخالي من كلِّ مؤكّدٍ **ابتدائيّ**، والخبرُ المؤكَّدُ بـ«إنّ» وحدَها **طلبيّ**.

**B3. `02-boss` Q4 : la clé dit la même chose qu'un distracteur.** « ما تفرّدَ به العرب » équivaut à « غيرَ العربِ لا بلاغةَ لهم », que l'explication rejette. Le texte dit « تميّزوا ». Options (clé b, étiquettes inchangées) :
- a) انتقالٌ من قصرِ تذوّقِ الجمالِ على العربِ إلى ذكرِ بلاغتِهم
- b) انتقالٌ من ميلٍ مشتركٍ بين النّاسِ إلى سمةٍ برزَ فيها العرب
- c) انتقالٌ من ميلٍ مشتركٍ بين النّاسِ إلى نفيِ البلاغةِ عن غيرِ العرب
- d) انتقالٌ من حكمٍ عامٍّ على القلوبِ إلى التّراجعِ عن ذلك الحكم

Explication :
> الشّطرُ الأوّلُ يقرّرُ أنّ «كلّ قلب» يستجيبُ للجمال، والثّاني يُبرزُ العربَ بسمةِ البلاغة: من العامِّ إلى الخاصّ. «كلّ قلب» تنفي أن يكونَ التّذوّقُ مقصورًا على العرب، و«تميّزوا» تعني برزوا، فلا تنفي البلاغةَ عن غيرِهم، ولا تراجعَ عن الحكمِ الأوّلِ بل يُبنى عليه الثّاني.

**B4. `cours.md` § الغناء, exemple, étape 4 : contresens.** « سهّلتْ ما كان مستصعبًا على غيرِه » fait dire que les livres facilitent la chose aux autres. Le texte dit « وسهل له فيها ما كان مستصعبا على غيره ». Remplacer :
> 4. النّتيجة: ألّفَ في ذلك كتبًا، وسهُلَ له فيها ما استصعبَ على غيرِه.

**B5. `02-boss` Q3 : la clé n'est pas prouvée par l'énoncé.** L'explication invoque une phrase absente de l'énoncé. Énoncé :
> بعدَ أن قالَ بيدة إنّ هندسةَ الخطِّ «مُسْتَمَدّةٌ مِن الهنْدَسَةِ الإلَهيّةِ لِصُورَةِ الإنْسَانِ»، أوردَ قولَ إخوانِ الصّفاء: «إنّ صُورَةَ الإنْسَانِ وبِنْيَةَ هيْكَلِهِ جَاءتْ علَى النّسْبَةِ الأفْضَلِ (...)» (ص 126 من الكتاب المدرسيّ). ما الصّحيحُ في نوعِ خبرِ إخوانِ الصّفاءِ ودورِه في النّصّ؟

**B6. `04-defi` Q1 : la clé parle d'une « مقارنة » dont le premier terme (خطّ القلم) manque dans l'énoncé.** Le propos est aussi donné à بيدة, alors qu'il le cite. Énoncé :
> يستشهدُ بيدة بهذا القول: «خطّ القلَم يُقرأُ بكلّ مَكانٍ وفي كلّ زمَانٍ (...)، ولفظُ اللّسَانِ لا يتجاوزُ الآذانَ ولا يعمّ النّاسَ بالبيَانِ، ولَوْلاَ الكُتّابُ أي الفَنّانُونَ لانْتَفَتْ أخْبارُ الماضينَ» (ص 126 من الكتاب المدرسيّ). كيف بُنيَ الحجاجُ على فضلِ الخطّ؟

Options (clé b, étiquettes inchangées) :
- a) إثباتُ غيابِ الكتّابِ في الماضي، ثمّ وصفُ ضياعِ أخبارِ السّابقين
- b) inchangée
- c) مقارنةٌ تُظهرُ فضلَ الخطّ، ثمّ جعلُ ضياعِ الأخبارِ سببًا في ظهورِ الكتّاب
- d) مقارنةٌ تقدّمُ السّمعَ على القراءة، ثمّ مثالٌ من كاتبٍ بعينِه

Explication, dernière phrase : « ولا يقدّمُ القولُ السّمعَ على القراءةِ ولا يسمّي كاتبًا. »

**B7. `quiz` Q2 : citation mal coupée, et réponse déjà écrite dans le cours.**
- La citation commence par « أنّ » et la coupure retire « وعندما نعلَمُ » : la phrase ne se construit plus.
- Le `::: propriete` de § 2 dit déjà « كانت تصويريّة (...) ومع ذلك فيها تجريدٌ لبعضِ الصّور ».

Énoncé :
> يقولُ بيدة: «وعندما نعلَمُ أنّ أوّلَ محاولاتِ الإنسانِ لِحِفْظِ المَعَانِي والدّلاَلاَتِ كانتْ تَصْوِيرِيّة هِيروُغْلِيفِيّةً (...) نُدْركُ أنّ أوّلَ مُحاوَلةٍ للكِتابَةِ كَانَتْ تَجْريدَ بعْضِ الصّوَرِ المَادّيّةِ المحْسُوسَةِ» (ص 126 من الكتاب المدرسيّ). ما الّذي يُفهَمُ من هذا؟

Dans le `::: propriete`, remplacer toute la « حالةٌ حدّيّة » par :
> حالةٌ حدّيّة: الخطُّ يُرى ولا يُسمَع، ومع ذلك يحفظُ ما قيل، لأنّ مادّتَه لفظٌ كان له صوت.

**B8. `03-revision` Q6 : même passage que la ligne « الدّيوانيّ » du tableau, réponse comprise.** Énoncé :
> «استخلصه حسن الفارسيّ (...) من أقلام النّسخ والرّقاع والثّلث، وطوّره الأمير علي التّبريزي» (عن الخطِّ الفارسيّ، ورقةُ نماذجِ الفنون، ص 132 من الكتاب المدرسيّ). (الأقلام هنا: أنواعُ الخطوط) ما الّذي تُخبرُ به العبارةُ عن نشأةِ هذا الخطّ؟

Options (clé a) :
- a) خطٌّ اشتُقَّ من خطوطٍ سابقةٍ ثمّ أُدخلَ عليه تحسين
- b) خطٌّ ابتُكرَ من غيرِ أصلٍ سابقٍ ثمّ شاعَ بينَ النّاس
- c) خطٌّ سبقَ النّسخَ والرّقاعَ والثّلثَ ثمّ تفرّعتْ منه
- d) خطٌّ أُخذَ من غيرِه ثمّ ثبتَ على صورتِه الأولى

Explication :
> «استخلصه من» تعني أنّه أُخذَ من خطوطٍ موجودةٍ قبلَه، و«طوّره» تعني أنّه تحسّنَ بعدَ نشأتِه. القولُ إنّه بلا أصلٍ يُهملُ «من أقلام»، وجعلُه أصلًا للنّسخِ والثّلثِ يقلبُ الاتّجاه، والقولُ بثباتِه ينقضُ «طوّره».

**B9. `03-revision` Q3 : réponse écrite mot pour mot dans le cours** (« التّأكيدُ لا يغيّرُ المعلومةَ بل قوّتَها »). C'est aussi la 3ᵉ question sur « إنّ = طلبيّ », après `quiz` Q3 et `01-pratique` Q3. Énoncé :
> «إنّ الإنسانَ الّذي خَطّ عنْ وَعْي أوّلَ نُقطةٍ لِتُصْبحَ خطّا أعْطى وُجُودًا حِسّيّا لشكْلٍ ذِهْنِيّ، إذ الطّبيعةُ لا تحتوي هذَا الشّكلَ الذّهنيّ مُستقِلاّ بذاتهِ» (بيدة، ص 126 من الكتاب المدرسيّ). ما صلةُ ما بعدَ «إذ» بالحكمِ المؤكَّدِ بـ«إنّ»؟

Options (clé d) :
- a) يذكرُ الزّمنَ الّذي وقعَ فيه الحكم
- b) يذكرُ النّتيجةَ الّتي تلزمُ عن الحكم [étiquette `arabe.tafsir.sabab-nati2a-maqlub`]
- c) يذكرُ استثناءً يُخرجُ بعضَ الأفرادِ من الحكم
- d) يذكرُ العلّةَ الّتي يستندُ إليها الحكم

Explication :
> «إذ» هنا للتّعليل: الخطُّ أعطى الشّكلَ وجودًا حسّيًّا لأنّ الطّبيعةَ لا تعرضُه مستقلًّا. ليست ظرفًا يحدّدُ زمنَ الحكم، وما بعدَها سببٌ لا نتيجة، ولا يُخرجُ أحدًا من الحكم. فـ«إنّ» تثبّتُ الحكمَ و«إذ» تفسّرُه.

**B10. `02-boss` Q5 : trois items calqués sur le cours.** « دخلَ… فحيّا » et « انتهى… فماذا عن » reprennent deux lignes du tableau, « فمنها… ومنها » reprend le `::: verifie`. Garder a et c, remplacer :
- b) وصلَ الوفدُ إلى المتحفِ فبدأَ بقاعةِ الخطّ
- d) عرفنا كيف يُبنى الحرف. فهل للّحنِ بناءٌ أيضًا؟
- e) اختلفتْ أدواتُ الخطّاطين: فبعضٌ بالقصبِ وبعضٌ بالرّيشة

Explication, 2ᵉ phrase :
> البدءُ بقاعةِ الخطِّ فعلٌ يلي الوصولَ دونَ أن يكونَ الوصولُ سببًا في اختيارِها، والسّؤالُ عن اللّحنِ استئناف، وفي جملةِ الأدواتِ تفصيلٌ للاختلافِ المجمل.

**B11. `04-defi` Q5, explication : citation altérée.** « هندسة روحيّة بآلة جسديّة » est entre guillemets, sans « ظَهَرتْ ». Remplacer par « «هنْدَسَةٌ رُوحيّةٌ ظَهَرتْ بآلةٍ جَسَدِيّةٍ» ». Plus loin, remplacer « لأنّ الخطَّ «ظهرت» هندستُه بآلة » par « لأنّ هندسةَ الخطِّ «ظَهَرتْ» بآلة ».

**B12. `cours.md` : deux citations au نصب placées là où il faut un رفع, et une faute d'orthographe.**
- § 1, `::: propriete` (« التّجريدُ عندَ الكاتبِ «أكبرَ خدْمةٍ…» ») → « بالتّجريدِ قدّمَ الإنسانُ، عندَ الكاتب، «للإنسَانيّةِ أكبرَ خدْمةٍ علميّةٍ»، فلولاهُ لَما كانتِ… »
- § 2, `::: definition` (« **الخطُّ** «صورَةً للّفظِ…» ») → « يعرّفُ الكاتبُ **الخطَّ** بقولِه: «وكانَ الخَطّ صورَةً للّفظِ المعبّرِ عن الفكرِ يحفَظُهُ ويصوّرهُ تصويرًا» (ص 126 من الكتاب المدرسيّ)، فهو يحفظُ المعنى ويجعلُه مرئيًّا. »
- § 3, `::: propriete` : « أالخطُّ » est fautif (on écrit « آلخطُّ »). → « يختمُ النّصُّ بسؤال: هل الخطُّ العربيُّ «مُجرّد عَلاماتٍ اصْطُلِحَ عَليْهَا» أم هو أعمقُ من ذلك؟ (ص 127 من الكتاب المدرسيّ) »

---
## MINEURS

**m1. `quiz`, ordre.** Les difficultés vont 1-2-1-2-1-1-2-2. Ordre non décroissant : Q1, Q3, Q5, Q6, Q2, Q4, Q7, Q8.

**m2. `quiz` Q1, option d** absurde et la plus longue. → « صنعُ طاولةٍ ثانيةٍ من الخشبِ نفسِه على مقاسِ الطّاولةِ الأولى ». Fin de l'explication : « وصنعُ طاولةٍ ثانيةٍ يُنتجُ شيئًا مادّيًّا آخرَ لا فكرة. »

**m3. `quiz` Q5.** « سيفصّلُه » n'est pas prouvé par la citation coupée. La prolonger : « ويمكن تمييز مرحلتيْن رئيسيّتيْن في دراسة الفكر الجماليّ في الأقطار العربيّة والإسلاميّة وهما: ». Explication : « «وهما:» تعدُ بذكرِ المرحلتين واحدةً بعدَ الأخرى، فالجملةُ مدخلٌ إلى التّفصيل. ليست خاتمةً، ولا تذكرُ رأيًا مخالفًا تردُّه، ولا تسمّي أثرًا بعينِه. »

**m4. `quiz` Q7.** « فهل » est celui de l'exemple du cours, et la lecture « نتيجة » reste plaidable (salle visitée, donc visite finie ?). Énoncé : « قالَ مرشدُ المتحف: «رأينا كيف نُقشَ هذا الإناء. فمن أينَ جاءَ طينُه؟» (جملةٌ للتّدريب). ما وجهُ الفاءِ في «فمن»؟ » Options (clé c, étiquettes inchangées) :
- a) نتيجة: مصدرُ الطّينِ مسبَّبٌ عن رؤيةِ النّقش
- b) عطف: السّؤالُ حدثٌ يلي الرّؤيةَ في الزّمن
- c) استئناف: تفتتحُ سؤالًا بعدَ كلامٍ تمَّ قبلَها
- d) تفصيل: توزّعُ الإناءَ على أجزائِه وأنواعِها المختلفة

Explication : « الكلامُ على النّقشِ تمَّ، ثمّ انتقلَ المرشدُ إلى استفهامٍ مستقلٍّ عن الطّين. لا تصحُّ «ولذلك» مكانَ الفاء، وليس السّؤالُ حدثًا يُرتَّبُ بعدَ الرّؤية، ولا مجملَ بعدَه أقسامٌ تُعدَّد. »

**m5. `01-pratique` Q2.** L'appariement se résout par la forme (verbe féminin, pluriel, verbe avec ـه). Énoncé : « صِلْ كلَّ كلمةٍ بمعناها في سياقِها: «بهاجس طبعهم»، «حذقه بالضّرب والإيقاع» (ص 140 من الكتاب المدرسيّ)، «وأقربها إلى وجدان العربيّ القديم»، «عصارة القرائح» (ص 136 من الكتاب المدرسيّ). »
- l1 هاجس ↔ r4 خاطرٌ يأتي بالسّليقةِ لا بالتّعلّم
- l2 حذق ↔ r2 مهارةٌ وإتقان
- l3 وجدان ↔ r1 باطنُ الإنسانِ وما فيه من شعور
- l4 عصارة ↔ r3 لُبٌّ مستخلَصٌ من الشّيء

`pairs` : l1-r4, l2-r2, l3-r1, l4-r3. Explication : « هاجسُ الطّبعِ ما يخطرُ دونَ قاعدةٍ متعلَّمة، والحذقُ بالضّربِ إتقانُه، والوجدانُ ما يحسُّه المرءُ في داخلِه، وعصارةُ الشّيءِ خلاصتُه. »

**m6. `01-pratique` Q4, option d** : « آخرَ غيرِه » est redondant → « تنتقلُ إلى موضوعٍ جديد ».

**m7. `01-pratique` Q5.** Énoncé encombré par « وقد قيل… », et explication fondée sur « لتحسين فنّ الكلام », absent de l'énoncé. Énoncé : « «المحسّنات اللّفظيّة استخدمت لتحسين فنّ الكلام وتزيينه، فكانت بمثابة النّقش من الدّار» (زهدي، ص 136 من الكتاب المدرسيّ). ما منزلةُ المحسّناتِ من الكلامِ في هذا التّشبيه؟ » Options (clé c), explication inchangée :
- a) أساسٌ لا يقومُ الكلامُ إلّا به
- b) عيبٌ يُثقلُ الكلامَ ويُفسدُه
- c) حِليةٌ تُضافُ إلى كلامٍ قائم
- d) بديلٌ يُغني عن معنى الكلام

**m8. `01-pratique` Q6, option b** éliminée par la glose de « دولة ». → « أنّ مغنّي كلِّ عصرٍ بدأوا الغناءَ من جديد ». Explication, 2ᵉ phrase : « و«يحملون الغناء عنهم» تنفي أن يبدأَ كلُّ عصرٍ من جديد، والمغنّونَ هم من «يطارحون به» الفتيان لا العكس. »

**m9. `02-boss` Q1, option d** bourrée (« أصلًا لكنْ ببطءٍ شديدٍ جدًّا »). → « التّجريدُ يسّرَ قيامَ الهندسةِ وكانت ستقومُ من دونِه ببطءٍ شديد » (même étiquette).

**m10. `02-boss` Q6, explication** : « ففعلٌ تامُّ المعنى » est bancal → « فهو فعلٌ تامّ ».

**m11. `03-revision` Q2** : simple division (16 ÷ 8), pas une compétence d'arabe. Énoncé : « ينقلُ إخوانُ الصّفاء عن محرّرٍ حاذقٍ أنّ على الكاتبِ «أن يخطّ الألف أوّلا وبأيّ قدر شاء (...) ثمّ يبني سائر الحروف مناسبة لطول الألف» (ص 130 من الكتاب المدرسيّ). ما الّذي تتركُه هذه القاعدةُ لاختيارِ الكاتب؟ » Options (clé b) :
- a) القدرُ الّذي يُخَطُّ به كلُّ حرف
- b) القدرُ الّذي تُخَطُّ به الألف
- c) الحرفُ الّذي يبدأُ به الخطّ
- d) النّسبةُ بينَ الألفِ وبقيّةِ الحروف

Explication : « «بأيّ قدر شاء» تخصُّ الألفَ دونَ غيرِها، فإذا خُطَّتْ صارتْ سائرُ الحروفِ مقيَّدةً بطولِها. و«أوّلا» تحدّدُ حرفَ البدء، و«مناسبة لطول الألف» تحدّدُ النّسبة، فلا اختيارَ فيهما. »

**m12. `03-revision` Q5, r1.** « رأيِ مختصٍّ » : la fiche ne dit pas que العوّا est spécialiste. → « استشهادٌ برأيِ غيرِ الكاتبِ في حدِّ المفهوم ».

**m13. `04-defi` Q3.** Le `> ⚠️` de § الغناء donne déjà « حكمٌ بالثّناءِ على إسحاق » sur la même phrase. Changer la phrase du cours : « > ⚠️ لا تخلطْ بينَ أركانِ النّصّ: «وألّف في ذلك كتبا معجبة» حكمٌ على كتبِ إسحاق، وليس الفكرةَ الّتي تنتظمُ مراحلَ النّصِّ كلَّها. »

**m14. `04-defi` Q6 et `::: propriete` de § الفاء : le 3ᵉ groupe est supprimé sans marque.**
- Dans les deux, citer « فـبعْض أصاب وجه صوابه، وبعْضٌ أخطأ وبعْضٌ قصّر في بعض ».
- Defi Q6, explication : « بين مصيبٍ ومخطئٍ ومقصّر ».
- Dans le `propriete`, remplacer la suite par : « وتكرارُ «بعض» يقسمُ المجملَ «كثير» أقسامًا، فيمنعُ الحكمَ الواحدَ على الجميع. حالةٌ حدّيّة: «بعض» الأخيرةُ في «قصّر في بعض» تعني بعضَ الأغاني، فليستْ قسمًا رابعًا من النّاس. »

**m15. `cours.md`, notions et `::: verifie`.**
- **§ التّفسير** : `quiz` Q4 teste « التّأويل », jamais défini (ni ici ni aux ch01-07). `> ⚠️` → « لا تخلطِ التّفسيرَ بالتّأويل: التّأويلُ يصرفُ الكلامَ إلى معنًى وراءَ معناه الحرفيّ، أمّا المفسِّرُ في هذا المستوى فمتأمّلٌ في بنيةِ النّصِّ ولغتِه، معرضٌ عمّا سوى ذلك. »
- **§ التّفسير, `verifie`** (réponse écrite juste au-dessus) → « شرحَ تلميذٌ ألفاظَ بيتٍ في وصفِ المطر، ثمّ قال: «الشّاعرُ يبكي أباه»، ولا ذكرَ للأبِ في البيت. أين غادرَ التّفسير؟ » / « حينَ ذكرَ بكاءَ الأب، لأنّه خرجَ عن المعنى الحرفيِّ إلى ما ليس في النّصّ. أمّا شرحُ الألفاظِ فتفسير. »
- **§ الخطّ, `verifie`** (idem) → « سمعتَ قصيدةً فكتبتَها على ورقة: ما المادّةُ وما الصّورةُ في عملِك؟ » / « المادّةُ لفظُ القصيدة، والصّورةُ حروفُها المرسومة، لأنّ الفنَّ إعطاءُ صورةٍ لمادّة. »
- **§ الغناء, `verifie`** (idem) → « احذفْ إسحاقَ من هذه المراحلِ وأبقِ الخليل: ما الّذي ينقصُ التّقعيد؟ » / « ينقصُه الاكتمال: يبقى الرّسمُ الّذي وضعَه الخليل، وتغيبُ خبرةُ السّماعِ والضّربِ الّتي جمعَها إسحاقُ إلى القاعدة. »
- **§ علم الجمال, `verifie`** : la réponse invoque un passage non cité → « في الفكرِ الجماليِّ قبلَ الإسلام، لأنّها بُنيتْ قبلَه بقرونٍ طويلة، والكاتبُ يذكرُها فعلًا ضمنَ روائعِ تلك المرحلة. »

**m16. `cours.md`, rédaction.**
- **§ الفاء, exemple** (étapes 1 à 3 mal justifiées) :
  1. ما قبلَها قولٌ لإخوانِ الصّفاءِ اكتملَ معناه، **لأنّ** وصفَ تناسبِ الأعضاءِ انتهى بانتهائِه.
  2. ما بعدَها استفهام، **لأنّ** الكاتبَ يفتحُ قضيّةً جديدةً هي حقيقةُ الخطِّ العربيّ.
  3. فالفاءُ للاستئناف، **لأنّ** «ولذلك» لا تصلحُ مكانَها، وليس ما بعدَها حدثًا يلي حدثًا.
- **§ «إنّ», exemple, étape 3** → « فالخبرُ طلبيّ، **لأنّ** فيه مؤكّدًا واحدًا يناسبُ من قد يتردّدُ في هذا الرّبط. »
- **§ الغناء** : « كان النّاسُ يعلمون الغناءَ «على الهاجس… » → « كان علمُ النّاسِ بالغناءِ «على الهاجس وعلى ما يسمعونه من الفارسيّة والهنديّة» (الهاجس: ما يخطرُ في النّفس). »
- **Renvois de page ambigus** : « في رسائلِهم (ص 130) » se lit comme la page des رسائل. Écrire « (ص N من الكتاب المدرسيّ) » pour ص 130, ص 132 (en-tête du tableau), ص 140 (`propriete` de الفاء) et ص 136 dans `04-defi` Q5.

---
## Cohérence avec les autres chapitres
- **ch06, `cours.md` l. 127 (pas à corriger ici)** : « لولا الكُتّابُ (...) لانتفتْ أخبارُ الماضين » y est attribué à منجي الشّملي (fiche du ch06). Au ch08, le manuel renvoie la même phrase au الجاحظ. L'élève verra deux auteurs pour une phrase, et le ch06 en donne déjà le décodage, donc le distracteur « لولا » de `04-defi` Q1 devient un rappel. Je propose de retirer le nom au ch06 ou d'y prendre une phrase d'entraînement.
- **Pages** : `chapter.json` dit 126-144, comme la fiche, mais la p. 144 est l'intercalaire de la partie suivante. « 126-143 » serait plus exact.
- Pas d'autre doublon trouvé avec les ch01-05 et 07. ابتدائيّ/طلبيّ/إنكاريّ suit le ch01 une fois B2 appliqué.

Je n'ai rien modifié dans le dépôt. Il faudra relancer les gates après application, surtout la mesure de clé la plus longue.
## Contre-vérification

## Revérification ch08 `08-khatt-tajrid-jamal` : **À CORRIGER** (1 BLOQUANT, 1 MINEUR)

**1. BLOQUANT : `cours.md` § 4 «إنّ», `::: propriete`, la phrase ajoutée donne la réponse de `03-revision` Q3.**
- Texte en cause : « وقد يأتي بعدَ الحكمِ المؤكَّدِ تعليلُه بـ«لأنّ» أو «إذ». »
- La question demande « ما صلةُ ما بعدَ «إذ» بالحكمِ المؤكَّدِ بـ«إنّ»؟ », avec pour clé « يذكرُ العلّةَ الّتي يستندُ إليها الحكم ». La réponse est donc écrite presque mot pour mot.
- Il reste utile d'enseigner « إذ ». La phrase suivante le fait sans trancher, et prépare le distracteur « الزّمن ». Remplacer par :
> و«إذ» قد تدلُّ على الزّمنِ الماضي وقد تفيدُ التّعليل، والسّياقُ هو الّذي يحدّدُ المعنى.

La question reste inchangée.

**2. MINEUR : `quiz` Q5, énoncé.** L'auteur est nommé deux fois (« يقولُ بيدة: … (بيدة، ص 126 من الكتاب المدرسيّ) »). Garder seulement « (ص 126 من الكتاب المدرسيّ) ».

**Adaptations de l'auteur : acceptées**
- `02-boss` Q5 e, `quiz` Q7 d, et les explications de `04-defi` Q1 et `03-revision` Q6.
- L'étape 1 de l'exemple du § 3, et « بعضَ ما صنعوه ».
- L'absence de glose de « الهاجس » : la donner dans le cours livrerait la réponse de `01-pratique` Q2. La définition du § 7 (« على الطّبعِ والسّماع ») suffit pour comprendre le passage.

**Contrôles**
- **Corrections** : B1 à B12 et m1 à m16 sont en place dans les fichiers actuels.
- **Questions** : les 32 ont été relues avec leurs clés et explications. Ce n'est pas un vrai aveugle, puisque j'ai écrit une bonne partie des remplacements. Je ne vois pas de seconde réponse défendable, et pas d'autre redite que le point 1. La difficulté est non décroissante dans les cinq fichiers.
- **Citations** : script relancé, 180 segments, dont 144 identiques à la fiche avec tashkeel. Les 36 autres sont des phrases d'entraînement, des mots isolés ou des paraphrases. Aucune citation altérée.
- **ch06** : la phrase « لولا الكُتّاب… » a bien disparu du cours, remplacée par une phrase d'entraînement.
- **Gates** : `content:check` passe, `qa:strict` ne signale rien sur le 08. `content:tranche` donne 0 clé la plus longue sur 165, 0 paire proche et 0 cours en recul sur la tranche.

Une fois ces deux textes appliqués tels quels, le chapitre **PASSE** pour moi sans nouvel audit. Je n'ai rien modifié dans le dépôt.