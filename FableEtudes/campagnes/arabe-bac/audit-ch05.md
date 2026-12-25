# Audit — arabe-bac, chapitre 05

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 39 points corrigés ; la contre-vérification a laissé 4 mineurs, appliqués avec le texte exact de l'auditeur → PASSE.

## Audit ch05 `05-tumuh-adam-shir` : **À CORRIGER**

- **Citations** : 187 segments entre « » passés au script. 140 sont retrouvés tels quels dans la fiche. Les 47 autres ont été relus : 8 sont fidèles (seul un numéro de ligne [5], [15], [30] les coupait), et le reste est fait d'exemples inventés ou de paraphrases. Un second passage, tashkeel compris, ne trouve aucune citation d'énoncé mal vocalisée. Aucun vers, auteur ou ouvrage n'est étranger à la fiche.
- **Questions** : 32 résolues à l'aveugle (8 quiz + 24 missions), **0 divergence avec la clé**. Une question a une seconde réponse défendable (n° 2) et une a une clé grammaticalement fausse (n° 1).
- **Gates** : `qa:strict` ne nomme pas le chapitre. `content:tranche` donne 0 clé la plus longue et 0 paire proche. Je n'ai relancé ni `content:check` ni `figures:check`.
- **Doublons avec 01-04** : aucune question reprise. En revanche, il y a beaucoup de redites entre le cours et les questions du chapitre (n° 5 à 11).
- Ordre des options : je garde la clé à la même lettre, sauf mention contraire.

---
## BLOQUANT

**1. `03-revision` Q1 : la clé donne une phrase fautive.** « في حين أنّ … القريةُ » : le nom après « أنّ » est au نصب. L'élève qui connaît la règle écarte la bonne réponse. Retirer la voyelle finale :
> «المدينةُ تعجُّ بالضّجيج، ...... القرية تنعمُ بالهدوء» (جملةٌ للتّدريب). أيُّ رابطٍ يُبرزُ التّقابلَ بين الحالتين؟

**2. `03-revision` Q3 : seconde réponse défendable.** L'énoncé dit « التّركيزَ **شرطُ** الفهم ». En logique, « condition de » se dit aussi « مَنْ فَهِمَ الدّرسَ ركّزَ », c'est-à-dire le distracteur a. Énoncé :
> للتّمرين: صغْ من «الفهم / التّركيز» جملةً بـ«مَنْ» تعمّمُ أنّ التّركيزَ يؤدّي إلى الفهم، على مثالِ «مَنْ عَمِلَ (...) عُدّ».

Dans l'explication, « تقلبُ الشّرطَ والنّتيجة » devient « تجعلُ الفهمَ هو المؤدّيَ إلى التّركيز ».

**3. `cours.md`, آدم, `::: propriete` : raisonnement faux.** Le sens de « إليها نعود » convient à la vie sur Terre. C'est la langue qui exclut cette période, pas « دليلُ المعنى ». Remplacer par :
> قوّةُ استدلالِه أنّ دليلَيه يستوفيانِ معًا الأزمنةَ كلَّها: المعنى يُبطلُ زمنَ الجنّةِ قبلَ الخروجِ وبعدَ الرّجوع، واللّغةُ تُبطلُ زمنَ الأرض. حالةٌ حدّيّة: لو تُرك زمنٌ واحدٌ لبقي للخصمِ منفذ.

**4. `03-revision` Q6 : la coupure supprime la réponse.** Le texte continue par « لا يمكن أن يغيّرها أو يبدلها أو يتخلّص منها », sans `(...)`, et l'explication s'appuie sur cette suite absente. Remplacer (clé d) :
> يقولُ الحكيم: «إنّ أسلوبَ الفنّانِ ذي الشّخصيّةِ كملامحهِ، لا يمكن أن يغيّرها أو يبدلها أو يتخلّص منها» (فنّ الأدب، ص 82 من الكتاب المدرسيّ). أيُّ حالةٍ تجسّدُ هذا القول؟
> - a شاعرٌ يبدّلُ أسلوبَه كلّما بدّلَ موضوعَ قصيدتِه
> - b كاتبٌ يخفي أسلوبَه متى شاءَ فلا يعرفُه قرّاؤُه
> - c موسيقيٌّ تخلّى عن أسلوبِه لمّا ذاعَ صيتُه بين النّاس
> - d رسّامٌ غيّرَ موضوعاتِه فظلَّ النّاسُ يعرفون ريشتَه
>
> Explication : الملامحُ تلازمُ صاحبَها، وكذلك الأسلوب: قد يتغيّرُ الموضوعُ ويبقى الطّابع. الشّاعرُ الّذي يبدّلُ أسلوبَه، والكاتبُ الّذي يخفيه، والموسيقيُّ الّذي يتخلّى عنه، يفعلون ما ينفي القولُ إمكانَه.

**5. `quiz` Q1 : copie de l'`::: exemple`** (même passage, et la clé reprend l'étape 3). Remplacer (clé b). Garder l'étiquette `sigha-ghayr-amina` sur a et c, la retirer de d :
> يشبّهُ الحكيمُ الأدبَ برسولٍ والفنَّ بجوادِه، ثمّ يقول: «ولقد كان هَمّي دائمًا محاولة الجَمعِ بيْن الرّسولِ وجوادِهِ» (فنّ الأدب، ص 81 من الكتاب المدرسيّ). (همّي: ما يشغلُني) إلامَ يسعى؟
> - a أن يقدّمَ الأدبَ على الفنِّ في كلِّ ما يكتب
> - b أن يقترنَ الأدبُ بالفنِّ في العملِ الواحد
> - c أن يقدّمَ الفنَّ على الأدبِ في كلِّ ما يكتب
> - d أن يؤلّفَ قصصًا عن الرّسلِ والخيلِ والأسفار
>
> Explication : الرّسولُ هو الأدبُ والجوادُ هو الفنّ، و«الجمعُ» بينهما اقترانٌ لا تفضيل. تقديمُ أحدِهما على الآخرِ يضيفُ مفاضلةً لم يقلْها الكاتب، والقصصُ عن الخيلِ والرّسلِ أخذٌ للصّورةِ على ظاهرِها.

**6. `quiz` Q2 : copie du `::: propriete`** (« الثّوبُ هو الصّياغة »), et même passage que `04-defi` Q1. Remplacer (clé c) :
> (للتّدريب) روايتان عن عودةِ مهاجرٍ إلى قريتِه: الأولى يرويها المهاجرُ نفسُه، والثّانيةُ يرويها بيتُه القديمُ وهو ينتظرُه. يسمّي الحكيمُ موضوعَ العملِ «هيكلًا» وصياغتَه «ثوبًا». أيُّ عنصرٍ من «ثوبِ» الرّوايةِ الثّانية؟
> - a عودةُ المهاجرِ إلى قريتِه بعدَ غياب
> - b غربةُ المهاجرِ الطّويلةُ عن أهلِه
> - c جعلُ البيتِ القديمِ راويًا للأحداث
> - d تعلّقُ الإنسانِ بالمكانِ الّذي نشأَ فيه
>
> Explication : اختيارُ الرّاوي طريقةٌ في العرض، فهو من الثّوب. أمّا العودةُ والغربةُ والتّعلّقُ بالمكانِ فمن الموضوعِ الّذي يمكنُ أن تشتركَ فيه رواياتٌ كثيرة، أي من الهيكل.

**7. `quiz` Q3 : copie de l'exemple « كيف تستخرجُ العبرةَ من مثلِ القرد؟ ».** Remplacer (clé a, étiquette `zahir-batin-khalt` sur b, c, d) :
> (للتّدريب) أرادَ فتًى أن يقودَ السّيّارةَ قبلَ أن يتعلّم، فقالَ له أبوه: «طارَ فرخٌ من عشِّه قبلَ أن ينبتَ ريشُه، فسقط». ما الّذي يريدُه الأبُ من الحكاية؟
> - a تحذيرَ ابنِه من عملٍ لم يتهيّأْ له
> - b إمتاعَ ابنِه بخبرٍ طريفٍ عن فرخٍ صغير
> - c إخبارَ ابنِه بوقتِ نباتِ الرّيش
> - d تعليمَ ابنِه كيف تُبنى الأعشاشُ في الشّجر
>
> Explication : الفرخُ الّذي طارَ قبلَ أوانِه صورةٌ للفتى الّذي يقودُ قبلَ أن يتعلّم، والسّقوطُ صورةٌ للعاقبة. أمّا الإمتاعُ والإخبارُ عن الرّيشِ وبناءِ الأعشاشِ فوقوفٌ عند ظاهرِ الحكاية.

**8. `quiz` Q5 : rejoue l'exemple « كيف نكشفُ معنى الشّرط؟ »** (même phrase, clé = étape 3 « إطلاقٌ وتعميم »). Remplacer (clé d) :
> «فمَنْ عاشَ ذا مَالٍ وكانَ ذَا فَضْلٍ وَإفضَالٍ علىَ أهْلِهِ وَإخْوَانِهِ فهْوَ وَإنْ قَلّ عُمُرُهُ طويلُ العُمُرِ» (ابن المقفّع، كليلة ودمنة، ص 84 من الكتاب المدرسيّ). (الإفضال: الإحسان) على مَن يصدقُ هذا الحكم؟
> - a على رجلٍ بعينِه عرفَه دمنةُ وسمعَ بكرمِه
> - b على كلِّ ذي مالٍ ولو بخلَ به
> - c على كلِّ مَن امتدَّ به العمرُ سنينَ طويلة
> - d على كلِّ ذي مالٍ يحسنُ به إلى ذويه
>
> Explication : «مَنْ» لا تعيّنُ شخصًا، فيعمُّ الحكمُ كلَّ من تحقّقتْ فيه الصّلةُ كاملة: المالُ والإحسانُ معًا. البخيلُ ينقصُه الشّطرُ الثّاني، وطولُ العمرِ بالسّنينَ ليس شرطًا بدليلِ «وَإنْ قَلّ عُمُرُهُ».

**9. `quiz` Q6 : copie de l'exemple « ما المدحوضُ وما المثبت؟ »** ; de plus, l'option d est circulaire. Remplacer (clé c, `mahdhuda-muthbata-khalt` sur a, `arkan-khalt` sur b et d) :
> (للتّدريب) «يُقالُ إنّ هذه الصّورةَ التُقطتْ في القريةِ سنةَ 1950. لكنّ فيها أعمدةَ كهرباء، والكهرباءُ لم تصلِ القريةَ إلّا سنةَ 1970، فهي إذنْ أحدثُ ممّا قيل». ما الأطروحةُ المدحوضة؟
> - a أنّ الصّورةَ أحدثُ من التّاريخِ المذكور
> - b أنّ الكهرباءَ وصلتِ القريةَ سنةَ 1970
> - c أنّ الصّورةَ التُقطتْ في القريةِ سنةَ 1950
> - d أنّ في الصّورةِ أعمدةَ كهرباءَ ظاهرةً للعيان
>
> Explication : المدحوضةُ ما تنقضُه الحجج، وهو هنا التّاريخُ المنسوبُ إلى الصّورة. كونُها أحدثَ هو ما ينتهي إليه المتكلّمُ بعد «إذنْ»، ووصولُ الكهرباءِ ووجودُ الأعمدةِ حجّتان يُبطلُ بهما التّاريخ.

**10. `01-pratique` Q4 et Q6 : réponses déjà écrites dans le cours.**

*Q4* : « ما سمعتُ به » figure au `::: propriete` de النّفي. Remplacer (clé b) :
> عوّضْ «لم» بـ«ما» في قولِ آدم: «فَلَمْ أَنْطِقْ بِغَيْرِهَا إلى أنْ هَلَكْتُ» (رسالة الغفران، ص 91 من الكتاب المدرسيّ). (غيرُها: غيرُ السّريانيّة) أيُّ جملةٍ سليمةٍ تُبقي النّفيَ في الماضي؟
> - a فما أنطقْ بغيرِها إلى أنْ هلكتُ
> - b فما نطقتُ بغيرِها إلى أنْ هلكتُ
> - c فما أنطقَ بغيرِها إلى أنْ هلكتُ
> - d فما أنطقُ بغيرِها إلى أنْ هلكتُ
>
> Explication : «ما» لا تجزمُ ولا تنصب، ويُنقَلُ المضيُّ معها إلى الفعلِ نفسِه: «نطقتُ». السّكونُ في «أنطقْ» أثرٌ من «لم» بقي في غيرِ موضعِه، والفتحةُ في «أنطقَ» لا ناصبَ لها، و«ما أنطقُ» تنفي الحاضرَ والمتكلّمُ يخبرُ عمّا انقضى.

*Q6* : c'est la 3ᵉ ligne du tableau de « مَنْ », sur la même phrase. Remplacer (clé b, `wazifa-min-as-sila` sur a et c). Avec un مضارع مرفوع, seule la lecture موصولة est possible :
> «مَنْ يعملُ بإخلاصٍ محترَمٌ بين زملائِه» (جملةٌ للتّدريب). ما وظيفةُ المركّبِ الموصوليِّ «مَنْ يعملُ بإخلاصٍ»؟
> - a فاعلٌ للفعلِ «يعملُ»
> - b مبتدأٌ خبرُه «محترَمٌ»
> - c مفعولٌ به للفعلِ «يعملُ»
> - d خبرٌ مبتدؤُه «محترَمٌ»
>
> Explication : المركّبُ كلُّه هو ما يُحكَمُ عليه بـ«محترَمٌ»، فهو مبتدأ. «يعملُ» من داخلِ الصّلةِ فلا يعطي المركّبَ وظيفتَه، و«محترَمٌ» حكمٌ على المبتدإِ لا مبتدأ.

**11. `04-defi` Q4 : la clé « استقصاءُ الأزمنة » récite le `::: propriete`** et redouble `02-boss` Q5. Remplacer (clé c) :
> للتّمرين: وُجدتْ في القسمِ رسالةٌ كُتبتْ فيه بين الثّامنةِ والعاشرة، فاتُّهمتْ بها هدى. أيُّ ردٍّ يستوفي الاحتمالاتِ كما فعلَ آدمُ حين أبطلَ كلَّ زمنٍ كان يمكنُ أن يقولَ فيه الشّعر؟
> - a أقسمُ إنّي ما كتبتُها، وأنتم تعرفون صدقي منذُ سنين
> - b كنتُ في المكتبةِ من الثّامنةِ إلى التّاسعة، وقد رآني كثيرون
> - c كنتُ في المكتبةِ حتّى التّاسعة، ثمّ في الملعبِ حتّى العاشرة
> - d لعلَّ تلميذًا آخرَ كتبَها في تلك السّاعةِ ثمّ نسيَ أنّه كتبَها
>
> Explication : الرّدُّ المستوفي يغلقُ المدّةَ كلَّها، فلا يبقى وقتٌ يمكنُ أن تُكتبَ فيه الرّسالة. الخطأ الشّائع: الاكتفاءُ بالمكتبةِ إلى التّاسعةِ لأنّ عليها شهودًا، وساعةٌ كاملةٌ تبقى مفتوحة. والقسمُ وحدَه لا يردُّ التّهمة، ونسبةُ الرّسالةِ إلى غيرِها احتمالٌ بلا دليل.

**12. `04-defi` Q2 : simple repérage étiqueté d3.** La clé a et la clé c sont dans l'énoncé. La réfutation de d (« ودمنةُ ينفي… ») vient d'un passage absent. b redouble `02-boss` Q3, c et d redoublent `02-boss` Q4. Remplacer (d3, `correct`: **a, b, d**) :
> للتّمرين: قالتْ ليلى: «لا تشاركْ في السّباق، فمَن تكلّفَ ما لا يُحسنُه خسر، وقد شاركَ جارُنا فانسحبَ من أوّلِه». فأجابَ سامي: «صدقتِ، لقد انسحبَ جارُنا، لكنّه لم يتدرّب، أمّا أنا فأتدرّبُ منذُ سنة». اخترْ كلَّ حكمٍ صحيح.
> - a خبرُ الجارِ عند ليلى مثالٌ يدعمُ فكرتَها العامّة
> - b يسلّمُ سامي بالواقعةِ ولا يسلّمُ بأنّها تنطبقُ عليه
> - c يكذّبُ سامي ما روتْه ليلى عن انسحابِ الجار
> - d تنقلُ «لكنّ» كلامَ سامي من التّسليمِ إلى الاعتراض
> - e النّتيجةُ الّتي تريدُها ليلى هي أنّ الجارَ انسحبَ من السّباق
>
> Explication : الموضعُ عند ليلى «مَن تكلّفَ ما لا يُحسنُه خسر»، وخبرُ الجارِ مثالٌ يدعمُه، والنّتيجةُ «لا تشاركْ». وسامي يقولُ «صدقتِ» فلا يكذّبُ الخبر، ثمّ يستدركُ بفرقٍ بين الحالين. الخطأ الشّائع: عدُّ التّسليمِ بالواقعةِ تسليمًا بالنّتيجة، أو أخذُ المثالِ مكانَ النّتيجة.

**13. `cours.md` : le « الموضع » a deux rôles contradictoires.** Section الخطاطة : pont entre معطى et نتيجة, soutenu par l'exemple. Section الحجج : une حجّة داعمة parmi d'autres, définie comme « أحكامُ قيمةٍ عامّة ». Le ch01 dit « فكرةٌ أعمُّ وأكثرُ تجريدًا تُجمِعُ عليها جماعة ». Remplacer la phrase « المواضعُ أحكامُ قيمةٍ عامّة: … » par :
> الموضعُ، كما عرفتَه في الفصلِ الأوّل، فكرةٌ عامّةٌ مجرّدةٌ تُجمِعُ عليها جماعة، ومنه: «الكلّ أفضل من الجزء»، «الأكثر أفضل من الأقلّ»، «الأعلى أفضل من الأسفل»، «الموجود أفضل من المأمول». قد يكونُ هو الجسرَ نفسَه إلى النّتيجةِ كما في خطاطةِ الأخوين، وقد يُضافُ حجّةً تدعمُ ضمانًا قائمًا.

Dans le `⚠️` de la même section, « والموضعُ من قيمةٍ عامّةٍ يُسلَّمُ بها » devient « والموضعُ من فكرةٍ عامّةٍ يُسلَّمُ بها ».

---
## Grammaire : « مَنْ » et négation

La section « مَنْ » suit fidèlement le manuel : analyse, tableau et fonctions sont justes. Même chose pour la négation : جزم par لم et لمّا, نصب par لن, « لمّا أسمعْ », « أُفْشِ ». Restent quatre points MINEURS.

**14. « مَنْ » : incohérence à venir avec le ch06.** Le ch06 la classe « أداة شرط اسميّة جازمة » (« مَنْ يزرعْ يحصدْ »). Rien ne concilie les deux. Ajouter à la fin du `::: propriete` :
> وتحليلُ الكتابِ لـ«مَنْ» هنا موصولةً ممكنٌ لأنّ الفعلينِ ماضيانِ لا يظهرُ فيهما جزم، ويجيزُ النّحاةُ عدَّها اسمَ شرط. فإن تلاها مضارعانِ مجزومان («مَنْ يزرعْ يحصدْ») فهي اسمُ شرطٍ جازم، وتراه في الفصلِ القادم.

**15. « لمّا » : homonyme non signalé.** Le texte d'Adam contient « فَلَمّا هَبَطْتُ », et le ch06 enseigne « لمّا » de شرط. Ajouter au `⚠️` :
> ولا تخلطْ «لمّا» النّافيةَ، ويليها مضارعٌ مجزوم، بـ«لمّا» الّتي يليها ماضٍ ومعناها «حين»: «فَلَمّا هَبَطْتُ إلى الأرْضِ».

**16. Exemple « عوّضْ لم بـلمّا », étape 2 : faute de frappe.** « حتّى الساعةِ » → « حتّى السّاعةِ ».

**17. `::: retenir` de النّفي : « ما » manque, et le résumé est vague** (« «ما» و«لا» بحسبِ زمنِ التّكلّم »). Mettre dans les deux :
> «لم» للماضي، و«ما» لِما وقعَ أو انقضى زمانَ التّكلّم، و«لا» للحاضرِ وما بعدَه، و«لمّا» للمنتظَرِ إلى الآن، و«لن» للآتي.

---
## MINEUR : cours et résumé

**18. Tableau de المثل : contresens possible.** « الأسدُ يتركُ الأرنبَ للبعير » se lit « laisse le lapin au chameau ». → « الأسدُ يتركُ الأرنبَ طلبًا للبعير ».

**19. Section آدم : ni l'auteur ni le caractère fictif ne sont dits.** « في «رسالة الغفران» ينسبُ ابنُ القارح… » → « في «رسالة الغفران»، وهي رحلةٌ خياليّةٌ لأبي العلاء المعرّي، ينسبُ ابنُ القارح… ».

**20. `::: propriete` de المثل : « زَعمُوا أنّ » sans auteur, et moitié de la notion absente** alors que `01-pratique` Q2 la teste. →
> عبارةُ «زَعمُوا أنّ»، كما يرى عبد الفتّاح كيليطو، تعلنُ بدءَ السّردِ وتنسبُ الحكايةَ إلى أشخاصٍ لا يسمّيهم الرّاوي.

**21. Même section : glose inutile.** « يبصبصُ: يحرّكُ ذنبَه » n'apparaît nulle part dans le cours. La supprimer.

**22. `::: propriete` de الخطاطة.** « شرطُه الإيجازُ والوضوحُ والمحتمل » : le troisième terme n'est pas du même type. → « شروطُه الإيجازُ والوضوحُ وأن يكونَ محتملَ الوقوع ».

**23. Section الحجج : terme.** Le ch02 enseigne « الحصر ». → « تفيدانِ القصر (وهو الحصرُ الّذي عرفتَه في الفصلِ الثّاني)، أي تخصيصَ أمرٍ بأمر ».

**24. `resume.md`, puce الخطاطة** : « مقدّماتٌ فخبرٌ فخاتمة » n'est pas dans le `::: retenir`. Ajouter au `retenir` : « وأقسامُ النّصّ: مقدّماتٌ فخبرٌ فخاتمة. »

---
## MINEUR : questions

**25. `quiz` Q4** : « في ما مضى » → « فيما مضى » ; « في ما بعدَ » → « فيما بعدَ ».

**26. `01-pratique` Q1 : récitation du cours.** Garder les colonnes de gauche et la clé, remplacer celles de droite :
> Énoncé : يعرضُ حمّادي صمّود أقسامَ النّصِّ الحجاجيّ (ص 85 من الكتاب المدرسيّ). هذه جملٌ للتّدريبِ من خطابٍ عن الماء: صِلْ كلَّ قسمٍ بالجملةِ الّتي تناسبُه.
> - r1 «فقد بانَ أنّ الماءَ أمانة، فهبّوا جميعًا إلى صونِه»
> - r2 «أيّها السّادة، ما من بيتٍ بينكم إلّا عرفَ العطشَ يومًا»
> - r3 «في الصّيفِ الماضي انقطعَ الماءُ عن حيِّنا عشرةَ أيّام»
>
> Explication : النّداءُ واستحضارُ تجربةِ السّامعينَ يستميلانِهم فهما من المقدّمة، وانقطاعُ الماءِ واقعةٌ تُروى بإيجازٍ فهو خبر، و«بانَ» و«هبّوا» يلخّصانِ ويحرّكانِ الجمهورَ فهما من الخاتمة.

**27. `01-pratique` Q2 : l'énoncé donne la réponse.** « تبتدئُ بها كلُّ حكاية » révèle « بدءَ السّرد » et élimine « تختمُ ». Énoncé :
> «زَعَمُوا أنّ قِردًا رَأى نَجّارًا يَشُقّ خَشَبَةً» (ابن المقفّع، كليلة ودمنة، ص 83 من الكتاب المدرسيّ). ما الّذي تؤدّيه عبارةُ «زعموا أنّ» في رأيِ عبد الفتّاح كيليطو؟

**28. `01-pratique` Q3, option d** : « يصلُ… في هذه المحطّة » est fautif et « أبدًا » élimine l'option à vue. → « لا يصلُ القطارُ عادةً إلى هذه المحطّة ». Retirer son étiquette (l'erreur n'est pas dans le libellé). Dans l'explication, « ولا تنفي وصولَه نفيًا دائمًا » → « ولا تتحدّثُ عن عادةِ القطار ».

**29. `01-pratique` Q5 : a et c sont synonymes** (le ch01 dit que la نتيجة est la أطروحة), donc éliminables ensemble. a → « هو المعطى الّذي ينطلقُ منه دمنة ». Dans l'explication, « الأطروحةُ رأيٌ عن الإنسان » → « المعطى عنده أنّ القناعةَ بالقليلِ من شيمِ البهائم ».

**30. `02-boss` Q1 : aucun passage cité, et les options reprennent le tableau du cours.** Clé inchangée (a, c, e) :
> ينسبُ ابنُ القارح إلى آدمَ شعرًا منه «مِنْهَا خُلِقْنَا وَإلَيْهَا نَعُودْ»، ويدورُ بينهما سجال (المعرّي، رسالة الغفران، ص 91 من الكتاب المدرسيّ). اخترْ كلَّ قولٍ يصلحُ حجّةً على أنّ الشّعرَ ليس لآدم.
> - a «فَلَمّا هَبَطْتُ إلى الأرْضِ نُقِل لِسَانِي إلَى السّرْيَانِيّةِ»
> - b «وَقَدْ زَعَمَ بَعْضُ العُلَمَاءِ أنّكَ إنّمَا سُمّيتَ إنْسَانًا لِنِسْيَانِكَ»
> - c «وَأمّا الجَنّةُ قَبْلَ أنْ أَخْرُجَ مِنْهَا، فَلَمْ أكُنْ أدْرِي بِالمَوْتِ فِيهَا»
> - d «فَقَدْ عَلِمْتَ أنّ النّسْيَانَ مُتَسَرّع إلَيْكَ»
> - e «آلَيْتُ مَا نَطَقْتُ هَذَا النّظِيمَ وَلا نُطِقَ فِي عَصْرِي»
>
> Dans l'explication, « دليلُ اللّغةِ ودليلُ الخلودِ والقسمُ » → « دليلُ اللّغةِ وجهلُ الموتِ في الجنّةِ والقسمُ ».

**31. `02-boss` Q2 : second ordre possible.** « سمعتُكِ » → « كنتُ خارجَ البلاد » → « لعلّكِ نسيتِ » → « لم أقلْ » se tient aussi. Rendre d dépendant de c :
> d سلمى: ليس الأمرُ نسيانًا، فقد كنتُ يومَها خارجَ البلاد

**32. `02-boss` Q4 : b et d s'éliminent à vue** (aucun lion ni éléphant dans le passage ; « للطّعامِ وحدَه » contredit la citation).
> - b تعليلٌ لما قيلَ، فاستنتاجٌ، فتقابلٌ بين الصّديقِ والعدوّ
> - d رغميّةٌ تنفي الصّحبة، فترقٍّ من سرورِ الصّديقِ إلى كبتِ العدوّ
>
> Fin de l'explication, à partir de « لا قصّةَ ولا حيوانَ… » : ليس في القولِ تعليلٌ ولا استنتاج، ولا تراجعَ فيه عن الطّموح، وسرورُ الصّديقِ وكبتُ العدوِّ غايتان معطوفتان لا تقابلَ بينهما ولا ترقّي.

**33. `02-boss` Q5 : l'énoncé ne dit pas où la langue d'Adam était syriaque.** Remplacer « ويقول: «فَكَيْفَ… » par « ويقولُ، وقد كان لسانُه على الأرضِ سريانيًّا والبيتُ عربيّ: «فَكَيْفَ… ». Remplacer aussi « عن البيتِ » par « عن قولِ الشّاعر », car c'est un hémistiche.

**34. `02-boss` Q6 : l'explication s'appuie sur « الهيكل / الثّوب », absents de l'énoncé.** Première phrase →
> القولُ الأوّلُ يثبتُ أنّ الأديبَ يأخذُ عمّن سبقوه، والثّاني يثبتُ أنّ ذا الشّخصيّةِ يبتكرُ ولو قصدَ التّقليد، فالجديدُ ممّا يضيفُه هو إلى المأخوذ.

**35. `03-revision` Q2, énoncé** : la négation de « لن » ne « s'étend » pas, elle porte sur l'avenir. → « اخترْ كلَّ جملةٍ يشملُ نفيُها ما بعدَ زمنِ التّكلّم. »

**36. `03-revision` Q5 : clé repérable**, seule option à reprendre « ينفع » et « كلّ » de l'énoncé.
> - Énoncé : «هذا المشروعُ يخدمُ البلادَ من شمالِها إلى جنوبِها، وذاك يخدمُ حيًّا واحدًا، فالأوّلُ أولى»
> - c الكلُّ بمجموعِه أفضلُ من الجزء

**37. `04-defi` Q3** : « ...... الطّريقَ مقطوعة » : la fatha désigne à elle seule « ذلك أنّ ». → « ...... الطّريق مقطوعة ».

**38. `04-defi` Q5, option c** : « تُقرُّ بأنّه أفشى » est un aveu, pas une erreur de temps. Retirer l'étiquette.

**39. `02-boss` Q3, explication : citations altérées.** « لكلّ إنسان منزلة وقدرا » → « لكلّ إنسَانٍ مَنزْلَةً وَقَدْرًا » ; « عرفتُ مقالتَك » → « قَدْ عَرَفْتُ مَقالَتَكَ » ; « فراجع عقلك » → « فرَاجِعْ عَقلكَ ».

---
**Après correction** : `04-defi` Q1 peut rester, une fois `quiz` Q2 remplacé. Les sept pièges de `coursePitfalls` restent chacun portés par au moins un distracteur. J'ai mesuré la longueur des options proposées aux n° 4 à 11, 29, 32 et 36 : aucune clé n'y est la plus longue, sauf erreur sur les n° 8 et 36, dont j'ai retouché une option ensuite. Relancer `content:tranche` pour confirmer. Je n'ai rien modifié dans le dépôt.
## Contre-vérification

## Revérification ch05 `05-tumuh-adam-shir` : **À CORRIGER**, 0 BLOQUANT, 4 MINEURS

Les quatre défauts viennent de **mes propres remplacements**, pas de l'auteur.

- **Questions** : les 32 des fichiers actuels ont été relues. Pour les questions changées, ma réponse correspond à la clé. Ce n'est pas un vrai aveugle, puisque j'ai écrit la plupart de ces remplacements. Aucune seconde réponse défendable, aucune clé repérable, aucune nouvelle redite gênante.
- **Citations** : script relancé, 143 segments retrouvés dans la fiche. Les 57 restants sont des exemples inventés ou des paraphrases. Au contrôle du tashkeel, aucune citation d'énoncé altérée.
- **Adaptations de l'auteur** : `04-defi` Q4, `01-pratique` Q2 et `03-revision` Q3 sont bonnes. En Q4, la clé n'est pas la plus longue et « ثمّ » figure aussi dans l'option d.
- **Gates** : `content:check` est vert. `qa:strict` ne nomme pas le chapitre. `content:tranche` donne 0 clé la plus longue et 0 paire proche. La mission `05-examen` n'a pas été auditée.

## MINEUR

**1. `02-boss` Q4, explication : deux affirmations inexactes.**
- « لا تقابلَ بينهما » est faux pour l'élève : « يسرّ الصّديق / يكبت العدوّ » oppose des contraires, notion enseignée au ch03.
- « ليس في القولِ تعليلٌ » est trop absolu, car « ليَسُرّ » exprime un but.

La clé reste juste. Remplacer de « ليس في القولِ تعليلٌ… » jusqu'à la fin par :
> لا يبدأُ القولُ بتعليلِ ما سبقَه ولا ينتهي إلى استنتاج، ولا تراجعَ فيه عن الطّموح. والصّديقُ والعدوُّ ضدّان في اللّفظ، لكنّ سرورَ الأوّلِ وكبتَ الثّاني غايتان معطوفتان تخدمانِ فكرةً واحدة، فلا يقومُ بناءُ الرّدِّ على تقابلٍ ولا على ترقٍّ.

**2. `cours.md` (`::: retenir` de النّفي) et `resume.md` : la formule sur « ما » dit l'inverse de la règle.** « «ما» لِما وقعَ أو انقضى » se lit « pour ce qui a eu lieu », alors que « ما » le nie. Dans les deux fichiers, remplacer ce membre par :
> و«ما» لنفيِ وقوعِ الحدثِ أو انقضائِه زمانَ التّكلّم

**3. `cours.md`, `::: propriete` de النّفي : ajout nécessaire pour `01-pratique` Q4.** La clé « فما نطقتُ بغيرِها إلى أنْ هلكتُ » nie un passé révolu, alors que le tableau rattache « ما » au moment où l'on parle. Remplacer « «ما» تدخلُ على الماضي («ما سمعتُ به») وعلى المضارعِ («ما يفعلُ الآن») ولا تجزم. » par :
> «ما» لا تجزم: تدخلُ على الماضي فتنفي ما مضى، وقد يمتدُّ نفيُها إلى الآن («ما سمعتُ به إلى الآن»)، وتدخلُ على المضارعِ فتنفي الحاضر («ما يفعلُ الآن»).

**4. `cours.md`, `::: propriete` de « مَنْ » : mauvais nombre.** « لأنّ الفعلينِ ماضيانِ لا يظهرُ فيهما جزم » : la phrase analysée compte quatre verbes (عمل، قنع، ترك، عُدّ). Remplacer par :
> لأنّ الأفعالَ فيها ماضيةٌ لا يظهرُ عليها جزم

Une fois ces quatre textes appliqués tels quels, le chapitre **PASSE** pour moi, sans nouvel audit. Relancer seulement `content:check` et `content:tranche`. Je n'ai rien modifié dans le dépôt.