# Audit — arabe-bac, chapitre 10

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 4 bloquants et 24 mineurs corrigés ; la contre-vérification a laissé 2 mineurs, appliqués avec le texte exact de l'auditeur → PASSE.

**Verdict ch. 10 : À CORRIGER** (4 bloquants, 21 mineurs).

**Contrôles**
- **Citations** : 247 fragments entre « » extraits par script, tashkeel compris. 174 sont identiques à la fiche. Les 73 autres sont des phrases d'entraînement ou des mots repris isolément, sauf un, à corriger (m9). Aucun auteur, ouvrage ni date hors fiche.
- **Questions** : 32 résolues à l'aveugle, 32 accords avec la clé. Une seconde réponse défendable (B4).
- **`content:qa:strict`** : aucune ligne ne nomme le chapitre 10.
- **Cohérence 01-09** : pas de doublon de question repéré (recherche par mots-clés dans 01-09, sans relecture intégrale). Un conflit de vocabulaire avec le ch07 (m2).
- **Mes remplacements** : citations vérifiées sur la fiche avec tashkeel. Je n'ai pas passé les gates dessus.

`*` = clé.

## BLOQUANTS

**B1. cours §4, tableau, ligne الاستقراء.** « ذابَ الثّلجُ، وسالَ الوادي، فحلَّ الرّبيع » n'est pas une induction : la fin n'est pas une idée générale et le فـ se lit comme une cause. Remplacer la cellule par :
> النّحاسُ يتمدّدُ بالحرارة، والحديدُ يتمدّد، والفضّةُ تتمدّد: فالمعادنُ تتمدّدُ بالحرارة

**B2. cours §6 : ce qui précède «إذنْ» n'est pas toujours la cause.** Contre-exemple : «الأرضُ مبتلّة، إذنْ نزلَ المطر», où l'effet sert d'indice. Le ch05 raisonne déjà ainsi (« فهي إذنْ أحدثُ ممّا قيل »).
- En-tête du tableau : « موقعُ السّبب (المعطى) » → `موقعُ المعطى (سببٌ أو دليل)`
- `::: propriete`, remplacer tout le texte par :
> اختبرِ الرّابطَ بقلبِه: ما يأتي بعدَ «لأنّ» يأتي قبلَ «إذنْ» إن حوّلتَ الجملة. لكنّ ما قبلَ «إذنْ» معطًى قد يكونُ سببًا وقد يكونُ دليلًا: في «الأرضُ مبتلّة، إذنْ نزلَ المطر» (للتّدريب) البللُ دليلٌ على المطرِ لا سببُه. والنّافذةُ اللّغويّةُ تقرأُ «لأنّ» وصلتَها (ما بعدَها من اسمٍ وخبر) في معنى المفعولِ لأجلِه. حالةٌ حدّيّة: ليس كلُّ «إذنْ» لزومًا صحيحًا، فقد يبني المتكلّمُ على مقدّمةٍ ضعيفةٍ فلا يلزمُ عنها شيء.
- Conséquence : retirer l'étiquette `sabab-nati2a-maqlub` de **quiz 6 b** et de **03-revision 4 b**. L'erreur y est un indice insuffisant, pas une inversion. L'étiquette reste portée par 01-pratique 3 a.

**B3. cours §8, ⚠️ : propos prêté à عمران.** Il nie seulement que «النّصّ الحضاريّ» soit un genre. Il parle lui-même de «النّصّ الأدبيّ», et la `propriete` du cours dit « نصٍّ أدبيٍّ خالص ». Remplacer par :
> ⚠️ لا تجعلْ «النّصَّ الحضاريَّ» جنسًا قائمًا إلى جانبِ الشّعرِ والقصّة: يرى عمران أنّه «لا وجود لنصّ حضاريّ من حيث الجنس أو الماهية»، فالقصيدةُ نفسُها قد تُقرأُ قراءةً حضاريّة.

**B4. 03-revision 3 : seconde réponse défendable.** « وجوبُ منعِ الهاتفِ داخلَ قاعةِ الدّرس » se lit très bien comme l'intitulé de la question débattue. Garder l'énoncé, remplacer les options (sans étiquette) :
- a كيف نتعلّمُ بالهاتفِ داخلَ القسم؟
- b هل نجحَ منعُ الهاتفِ في الأقسام؟
- c هل للهاتفِ مكانٌ داخلَ القسم؟ *
- d أيُّ تطبيقاتِ الهاتفِ أنفعُ للتّلميذ؟

> القضيّةُ الخلافيّةُ سؤالٌ يتركُ البابَ مفتوحًا للأطروحتين: القبولِ والمنع. السّؤالُ عن كيفيّةِ التّعلّمِ بالهاتفِ وعن أنفعِ تطبيقاتِه يفترضُ أنّه مقبول، والسّؤالُ عن نجاحِ المنعِ يفترضُ أنّ المنعَ قد تقرّر، فكلٌّ منها ينحازُ إلى مسارٍ قبلَ النّقاش.

## MINEURS — cours et résumé

**m1. §1, tableau, ligne العوامل.** La مرجعيّة عالميّة n'est pas un facteur : le texte dit que les facteurs « مَهّدَتْ لِقِيامِ » celle-ci. → `تقنيةٌ واقتصاديّةٌ مهّدتْ لمرجعيّةٍ عالميّة`

**m2. §2, conflit avec le ch07.** Le ch07 dit que le موصول « يزيدُ تخصيصًا » après un nom défini ; ici, défini = توضيح. Ajouter à la fin de la `propriete` :
> وفي الفصلِ السّابعِ قلنا إنّ الموصولَ يضيّقُ المنعوتَ ويزيدُه تخصيصًا: المقصودُ هناك المعنى العامّ، أي تعيينُ المراد. أمّا «التّخصيصُ» هنا فمصطلحٌ لنعتِ النّكرة.

**m3. §2 : le نعت-phrase est testé (01-pratique 6, 04-defi 2) sans aucun exemple.** Remplacer le ⚠️ par :
> ⚠️ لا تظنَّ النّعتَ لا يكونُ إلّا كلمةً واحدة. قد يكونُ جملةً بعدَ نكرة: في «قرأتُ قصّةً تُضحكُ الصّغار» (للتّدريب)، «تُضحكُ الصّغار» نعتٌ لـ«قصّةً». وقد يكونُ موصولًا مع صلتِه، كما عرفتَ في الفصلِ السّابع.

**m4. §2, tableau** : citations sans page. En-tête « التّركيب » → `التّركيب (ص 164 من الكتاب المدرسيّ)`.

**m5. §7 : وزن «عَوْلَمَ» contestable.** Le manuel le classe en فَعْلَلَ ; beaucoup le donnent en فَوْعَلَ (و ajouté à ع ل م). Aucune question n'en dépend. Dans la `propriete`, après « طواعيّةِ لسانِهم. », ajouter :
> ونتبعُ هنا تصنيفَ الكتابِ لـ«عَوْلَمَ» على فَعْلَلَ، وقد تجدُ مَن يزنُه على «فَوْعَلَ» لأنّ الواوَ زائدةٌ على جذرِ «ع ل م».

**m6. §7, exemple, étape 3** : justification circulaire. →
> ومصدرُه «عَوْلَمَةً»، **لأنّ** مصدرَ فَعْلَلَ يأتي على فَعْلَلَة.

**m7. §5** : « الواحديّة » (exemple, étape 3, et retenir) → `الوحدانيّة`, le mot du texte et du résumé. Dans le retenir, « ويُدحَضُ به رأيُ » → `ويدحضُ الكاتبُ رأيَ` (« به » n'a pas de référent clair).

**m8. resume.md** : deux puces ne reflètent pas leur `retenir`.
> - **حتميّةُ الحوار:** لأربعةِ أسباب: التّنوّع، والمرحلة، والثّقافة، ودروسِ التّاريخ؛ ويدحضُ الكاتبُ رأيَ الوحدانيّةِ والتّفاضل.
> - **تعريفان:** العولمةُ عندَ بن عثمان ما زالت تتشكّل، وأنموذجُها الجاهزُ محلُّ نقد؛ والنّصُّ الحضاريُّ عندَ عمران تعيّنُه المقاربةُ لا الجنس.

## MINEURS — questions

**m9. 01-pratique 1.** « آنِيّةُ الانتشار » entre guillemets n'est pas le texte → `ما معنى «آنِيّةُ انْتِشار المَعْلومَاتِ» هنا؟`. L'explication s'appuie sur un passage absent de l'énoncé. La remplacer :
> «آنيّة» من «الآن»: المعلومةُ تنتشرُ وقتَ حدوثِها. فاللّفظُ يتعلّقُ بلحظةِ الوصول، لا بالمكانِ الّذي تنتشرُ فيه، ولا بطولِ بقائِها متداولة، ولا بطريقةِ نقلِها مشافهةً أو كتابة.

**m10. 01-pratique 3.** La clé est seule à finir par « نتيجتُه ». → `الحيفُ سببٌ، واستمرارُ المجاعاتِ نتيجةٌ له`. Ajouter l'auteur dans l'énoncé : `يقولُ محمد نجيب بوطالب:`.

**m11. 01-pratique 4.** Deux distracteurs portent sur des mots absents du passage. Remplacer :
- a إلى الحاجةِ الشّديدةِ الّتي يشعرُ بها النّاس
- d إلى خوفِ العالمِ من فقدانِ أمنِه

> «ذلك» تحيلُ على ما سبق: السّلمُ العالميّةُ الّتي تحفظُ التّوازنَ والاستقرارَ والأمن. والالتزامُ بالحوارِ هو السّبيلُ إليها لا ما يشارُ إليه. والحاجةُ الشّديدةُ شعورٌ يدفعُ إلى طلبِ السّلم، ولا يُبحَثُ عن سبيلٍ إلى الحاجةِ نفسِها، والخوفُ لا يذكرُه القول.

**m12. 01-pratique 5.** « ما سبقَه » et « ما قبلَها » s'éliminent à vue pour une première phrase. Remplacer (étiquette `arkan-khalt` conservée sur les deux) :
- c نتيجةٌ عامّةٌ يخلصُ إليها الكلام
- d فكرةٌ حجّةٌ مجرّدةٌ تسندُ ما بعدَها

> إصلاحُ الجارِ غسّالتَه واقعةٌ ملموسةٌ تمهّدُ للفكرة، وهي أنّ الشّبكةَ صارتْ معلّمًا، فهي مثالٌ جاءَ منطلقًا. ليست الفكرةَ الرّئيسيّةَ لأنّ الفقرةَ لم تُبنَ لإخبارِنا بأمرِ الجار، وليست نتيجةً عامّةً ولا حجّةً مجرّدةً لأنّها حادثةٌ بعينِها.

**m13. quiz 1.** Le texte parle du « نفوذ » de la مرجعيّة. → `يقولُ الشّاذلي القليبي في نفوذِ المرجعيّةِ العالميّةِ إنّه يرغبُ في التّحكّمِ «إعْلاَنًا …`

**m14. quiz 2 et 03-revision 4** : provenance. Quiz 2, commencer par `يقولُ القليبي عن العواملِ التّقنيةِ إنّها`. 03-revision 4, commencer par `من تمارينِ النّافذةِ اللّغويّة:`.

**m15. quiz 4 (signalé par l'auteur).** Il rejoue le raisonnement du `verifie` «شَكْلَنَ». « اسم بلد » s'élimine à vue, puisque l'énoncé donne « رقم ». Remplacer (d1) :
> أفعالٌ مستحدثةٌ (للتّدريب): «تَلْفَنَ» من «تلفون»، و«رَقْمَنَ» من «رَقْم»، و«أَلْمَنَ» من «ألمانيا»، و«فَرْنَسَ» من «فرنسا». أيُّها على وزنِ فَعْلَنَ؟
- a «تَلْفَنَ»
- b «أَلْمَنَ»
- c «فَرْنَسَ»
- d «رَقْمَنَ» *

> حروفُ «رَقْم» ثلاثةٌ، فالنّونُ في «رَقْمَنَ» زائدةٌ للوزن: فَعْلَنَ. أمّا «تلفون» و«ألمانيا» و«فرنسا» فالنّونُ من حروفِها، فأفعالُها على فَعْلَلَ، ولو انتهى بعضُها بنون.

**m16. quiz 8.** La clé reprend trois mots du passage (الفقه، التّاريخ، الجغرافيا). Surtout, la notion du résumé (l'approche, pas le genre) n'est testée nulle part. Remplacer (d2) :
> يرى كمال عمران أنّ المقاربةَ الأدبيّةَ «تسعى إلى أدبيّة النّصّ جوهرا»، وأنّ الحضاريّةَ «تستطلع مواطن الأفكار فيه بوصفها تحيل على الواقع الإنسانيّ» (ص 171 من الكتاب المدرسيّ). أيُّ سؤالٍ عن مقامةٍ قديمةٍ يدخلُ في المقاربةِ الحضاريّة؟ (المقامة: حكايةٌ قصيرةٌ مسجوعة)
- a كيف يصنعُ السّجعُ إيقاعًا في جملِها؟
- b كيف كانت الأسواقُ تُدارُ في زمنِ كاتبِها؟ *
- c كيف يُشوَّقُ السّامعُ إلى آخرِ الحكاية؟
- d كيف تُصاغُ المفارقةُ المضحكةُ في خاتمتِها؟

> السّؤالُ عن إدارةِ الأسواقِ يتّخذُ النّصَّ طريقًا إلى واقعِ النّاس، وهذا شأنُ المقاربةِ الحضاريّة. أمّا السّجعُ والتّشويقُ وصياغةُ المفارقةِ فأسئلةٌ عن صنعةِ النّصّ، أي عن أدبيّتِه. والنّصُّ واحدٌ في الحالين.

**m17. 02-boss 2.** La glose « تعاونت » donne la réponse, et deux distracteurs en « وحدَها » s'opposent à la clé. Remplacer (d2, sans étiquette) :
> يقولُ القليبي عن عواملِ العولمة: «بَعْضهَا مُنْعِشٌ للحُلْمِ، وبَعْضها مُرْبكٌ للْواقِعِ؛ تَضَافَرتْ هَذِهِ وتلْكَ» (ص 164 من الكتاب المدرسيّ). (تضافرتْ: تعاونتْ) أيُّ خبرٍ (للتّدريب) يجتمعُ فيه الوجهان؟
- a شبكةٌ تقرّبُ الباحثينَ وتختصرُ أوقاتَهم
- b أزمةٌ ترفعُ الأسعارَ وتعطّلُ المصانعَ والموانئ
- c مصنعٌ يفتحُ أسواقًا بعيدةً ويُفلسُ ورشًا قريبة *
- d قريةٌ تبيعُ في سوقِها ما كانت تبيعُه قديمًا

> فتحُ الأسواقِ البعيدةِ ينعشُ الحلم، وإفلاسُ الورشِ القريبةِ يربكُ الواقع. الشّبكةُ نفعٌ خالص، والأزمةُ ضررٌ خالص، والقريةُ لم يتغيّرْ فيها شيء. والخطأُ الشّائعُ أن يُكتفى بوجهٍ واحد.

**m18. 02-boss 3, explication** : « «إلاّ أنّهَا تبْقَى... ضيّقةً» » → `«إلاّ أنّهَا تبْقَى (...) ضيّقةً»`.

**m19. 02-boss 5.** La coupure fait porter « أهيَ » sur « رِسَالَتُكمْ » alors que le texte parle de la culture, et l'option « ثقافةُ الأمّة » devient incompréhensible. Remplacer « (...) أهيَ رُوحيّةٌ أمْ عَقْليّةٌ؟ (...) » par :
> (...) مَا هِيَ أسُسُ ثَقَافَتِكمْ ومُقوّمَاتهَا؟ أهيَ رُوحيّةٌ أمْ عَقْليّةٌ؟ (...)

**m20. 02-boss 6.** Deux distracteurs absurdes. Remplacer :
- c أنّ الاقتباسَ من الغربِ هدمَ صناعةً عربيّةً مزدهرة
- d أنّ التّصنيعَ لم يُجدِّدْنا، خلافًا للاشتراكيّة

> «ظننّا» تكشفُ أنّ ما اعتقدْناه تجديدًا لم يكنْ كذلك، والخاتمةُ تبيّنُ السّبب: غيرُنا يبتكرُ ونحن نستهلك. قولُ «تحقّق» يقلبُ معنى الظّنّ، وهدمُ صناعةٍ مزدهرةٍ لا يذكرُه القول، واستثناءُ الاشتراكيّةِ يخالفُ النّصَّ الّذي يضمُّها إلى التّصنيعِ والتّكنولوجيا في الظّنِّ نفسِه.

**m21. 03-revision 4.** L'explication dit que « السّكنُ القريب » peut causer le besoin : c'est faux. La clé est aussi la seule à l'impératif. Options :
- a إذنْ فلتطلبْ منه العون
- b إذنْ فقدْ رسبَ في امتحانِه (sans étiquette)
- c إذنْ فهو يسكنُ قريبًا منك
- d إذنْ فلتقفْ إلى جانبِه *

> شدّةُ حاجتِه إليك تقتضي عونَه. طلبُ العونِ منه يقلبُ المحتاجَ والمعين، والرّسوبُ سببٌ ممكنٌ من أسبابٍ كثيرةٍ فلا يلزم، وقربُ السّكنِ لا صلةَ له بالحاجة.

**m22. 03-revision 5.** « مشتركة » et « معلنة » s'éliminent comme antonymes, la coupure ôte « لِمَبادِئَ مُعْلَنَةٍ », et c'est le passage de quiz 1. Remplacer (d2) :
> يقولُ بوطالب: «لكنّ الحروب الّتي يعرفها عالمنا المعاصر (...) أصبحت تمثّل وصمة عار في جبين الإنسانيّة المسلّحة بالتكنولوجيّات الحديثة» (ص 173 من الكتاب المدرسيّ). ما الّذي يضيفُه النّعتُ «المسلّحة بالتكنولوجيّات الحديثة»؟
- a يوضّحُ أنّ العارَ يلحقُ إنسانيّةً متقدّمةَ الوسائل *
- b يخصّصُ إنسانيّةً لم يعرفْها القارئُ من قبل
- c يقصرُ العارَ على الجيوشِ الّتي تملكُ سلاحًا حديثًا
- d يجعلُ التّكنولوجيا سببًا في نشوبِ تلك الحروب

> «الإنسانيّة» معرفةٌ، فنعتُها يوضّحُ حالَها: تملكُ وسائلَ متقدّمةً ومع ذلك تتحارب. التّخصيصُ يكونُ للنّكرة، والوصفُ للإنسانيّةِ لا للجيوش، ولا يجعلُ القولُ التّكنولوجيا سببًا للحروب.

**m23. 03-revision 6.** L'explication cite par rang (« الأوليين »), et un simple connecteur suffit à trouver. Remplacer d par `«صحيحٌ أنّ القراءةَ مفيدة، فلنجعلْ لها وقتًا كلَّ يوم»`.
> في جملتَي الدّرسِ والكتابِ قَبولٌ بأمرٍ (الطّول، الغلاء) يعقبُه تمسّكٌ برأيٍ يخالفُ ما يُنتظَرُ منه. أمّا تأخّرُ الأخِ فسببٌ ونتيجة، وجملةُ القراءةِ تبدأُ بـ«صحيحٌ أنّ» لكنّ ما بعدَها نتيجةٌ توافقُ القَبولَ ولا تستدركُ عليه.

**m24. 04-defi 6 (signalé par l'auteur).** La clé « خيرٌ خالص » reprend « تمنعُ أن نظنَّ النّفعَ خالصًا » (exemple §1), et la question juxtapose deux exemples du cours. Remplacer (d3, sans étiquette) :
> يقولُ القليبي إنّ العولمةَ «فُرْصَةٌ تَاريخيّةٌ أمامَ شُعوبِنَا» لكنّها «تَنْطوِي عَلَى مَخَاطرَ جَمّةٍ» (ص 164 من الكتاب المدرسيّ). ويقولُ بن عثمان إنّها «ما زالت في مراحل تشكّلها الأولى تبحث لنفسها عن معايير»، وينتقدُ مسلّماتٍ «جاهزة مستوحاة من الأنموذج الانجلوسكسونيّ رغم اختلاف السّياق والمعطيات» (ص 171 من الكتاب المدرسيّ). أيُّ رأيٍ (للتّدريب) يعترضُ عليه الكاتبانِ معًا؟
- a «العولمةُ لا نفعَ فيها لشعوبِنا، ومعاييرُها لم تكتمل»
- b «العولمةُ تصلحُ لكلِّ شعبٍ كما هي، ولا ضررَ منها» *
- c «العولمةُ اكتملتْ معاييرُها، وفيها نفعٌ وضررٌ معًا»
- d «العولمةُ قد تنفعُ شعوبَنا، ولم تستقرَّ معاييرُها»

> نفيُ الضّررِ يردُّه القليبي بـ«مَخَاطرَ جَمّةٍ»، وصلاحُها لكلِّ شعبٍ كما هي يردُّه بن عثمان بـ«اختلاف السّياق والمعطيات». أمّا نفيُ النّفعِ فيعترضُ عليه القليبي وحدَه، واكتمالُ المعاييرِ يعترضُ عليه بن عثمان وحدَه، والقولُ بنفعٍ ممكنٍ ومعاييرَ لم تستقرَّ لا يخالفُ أحدَهما. والخطأُ الشّائعُ أن يُكتفى باعتراضِ كاتبٍ واحد.

## Après application
- Les 5 `coursePitfalls` restent chacun portés par au moins un distracteur : `sigha-ghayr-amina` (quiz 1, boss 3, défi 3), `tafsil-ka-fikra-amma` (01-5, boss 5, 03-2, défi 3), `arkan-khalt` (01-5, boss 4), `i3adat-al-utruha-hujja` (boss 4), `sabab-nati2a-maqlub` (01-3).
- Les rampes de difficulté ne changent pas.
- Relancer les quatre gates du brief auteur.
- Je n'ai rien modifié dans le dépôt.
## Contre-vérification

**Verdict ch. 10 : À CORRIGER, pour 2 mineurs. Aucun bloquant.** Il passe dès que ces deux points sont appliqués, sans nouvel audit.

**Contrôles sur les fichiers actuels (hors missions 05 et 06)**
- J'ai relu tout le diff du cours et du résumé, ainsi que les 20 questions modifiées.
- B1 à B4 et m1 à m24 sont bien appliqués.
- J'ai relancé le script de citations sur la fiche, tashkeel compris : aucune citation du manuel altérée. Les écarts restants sont des mots repris isolément ou des phrases d'entraînement.
- `content:qa:strict` ne nomme pas le chapitre 10. Je n'ai pas relancé les autres gates.
- Je n'ai trouvé ni seconde réponse défendable, ni redite entre les phrases ajoutées au cours et les questions.

**Reste à corriger**

1. **MINEUR, `quiz.json` 1, option b.** Les trois distracteurs commencent par « دوافعُه » ; la clé est la seule à commencer par « تجتمعُ فيه ». Elle se repère donc à sa forme. Remplacer par :
   > دوافعُه مبادئُ معلنةٌ ومصالحُ لا يُصرَّحُ بها للنّاس

   L'explication ne change pas.

2. **MINEUR, `02-boss` 2, option c et explication (erreur de mon remplacement).** « يُفلسُ ورشًا » est fautif : أفلسَ est intransitif.
   - Option c : `مصنعٌ يفتحُ أسواقًا بعيدةً ويُغلقُ ورشًا قريبة`
   - Explication : « وإفلاسُ الورشِ القريبةِ » → `وإغلاقُ الورشِ القريبةِ`

**Quiz 8 : à garder tel quel.** Il est proche du `verifie` §8, mais ne le rejoue pas :
- le passage cité est différent ;
- la tâche est inversée : le `verifie` donne un but de lecture et demande l'approche, le quiz donne l'approche et fait trier quatre questions ;
- le cas est neuf (مقامة, gestion des marchés) et la clé n'est écrite nulle part dans le cours ;
- c'est la seule question qui teste l'idée « l'approche, pas le genre ».

**Adaptations de l'auteur : validées.** §8 ⚠️, 01-3 b, 03-3 clé, 03-4 clé, 04-6 clé b et explication. Pour quiz 1, le sujet « نفوذ », les distracteurs et l'explication sont bons ; seule la forme de la clé est à reprendre (point 1).

Je n'ai rien modifié dans le dépôt.