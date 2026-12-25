# Audit — arabe-bac, chapitre 09

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 6 bloquants et 18 mineurs corrigés ; contre-vérification PASSE, 2 mineurs appliqués avec le texte exact de l'auditeur.

## Audit ch09 `09-tarjama-hiwar` : **À CORRIGER** (6 BLOQUANTS, 18 MINEURS)

- **Questions** : 32 résolues. Mes réponses donnent les 32 clés, mais les clés s'affichaient sous les options, donc ce n'est pas un vrai aveugle. Q4 du quiz et Q3 de `01-pratique` ont une seconde lecture défendable.
- **Citations** : 149 segments « » comparés à la fiche par script (lettres, puis tashkeel). **Aucune citation du manuel n'est altérée.** Les écarts restants sont des phrases d'entraînement, des gloses ou des mots isolés.
- **Gates** : `content:check` est vert, ch10 compris. `qa:strict` et `tranche`, filtrés sur le ch09, ne sortent aucun défaut.
- **Mes remplacements** : citations passées au même script et longueurs mesurées. Rien n'est passé par `content:check`.
- **Convention** : `*` = clé, l'ordre des options est libre. Sans étiquette indiquée, n'en mettre aucune.
- **Doublons avec 01-08 et 10** : rien de bloquant. «لم يتطوّرْ إلاّ بالتّرجمةِ» sert aussi au ch07 (`02-boss` Q1), mais pour un autre savoir.

---

## BLOQUANTS

**B1. `cours.md` § «على أنّ» : le test ne distingue pas les sens, et le mot « الإضراب » contredit le ch01.**
- «رغمَ أنّ» convient aussi aux phrases d'istidrak : «الرّحلةُ ممتعة، رغمَ أنّها متعبة», «المشروعُ طموح، رغمَ أنّ تمويلَه ضعيف». L'élève ne peut donc pas trancher en `03-revision` Q1.
- Le ch01 définit le إضراب de «بل» comme ce qui « يعدُّ ما قبلَه مبطَلًا ». Ici, « المكاسبُ باقية ».
- Le ⚠️ écrit « لا تقرأْ تعليلًا (...) دائمًا », alors que le sens «باعتبارِ أنّه» justifie bien l'acte.

Ligne 1 du tableau :
> | استدراكٌ وإضراب | حكمٌ ثانٍ يقيّدُ حكمًا تامًّا قبلَه: ضعْ «غيرَ أنّ» | الرّحلةُ ممتعة، على أنّها متعبة |

Étape 3 de l'`::: exemple` :
> 3. فالرّابطُ للاستدراكِ والإضراب، **لأنّه** ينتقلُ من المكاسبِ إلى ما يقيّدُها، دونَ أن يُبطلَها.

⚠️ :
> ⚠️ لا تحكمْ من شكلِ «على أنّ»: ضعْ مكانَها كلَّ بديلٍ في الجدول، واخترْ ما يستقيمُ به المعنى. ولا تجعلْها للنّتيجة، فما بعدَها لا ينشأُ عمّا قبلَها.

`::: propriete` :
> معنى «على أنّ» يحدّدُه السّياق. إن بيّنَ ما بعدَها ظرفَ الفعلِ ووجهَ وقوعِه فهي حاليّة، ثمّ اسألْ: أيبرّرُ الفعلَ أم يعارضُه؟ وإن جاءَ بعدَ حكمٍ تامٍّ حكمٌ ثانٍ يقيّدُه فهي استدراك، ولو صحَّ في اللّفظِ «رغمَ أنّ». والإضرابُ هنا انتقالٌ لا إبطال، بخلافِ «بل» الّتي قد تُبطلُ ما قبلَها. حالةٌ حدّيّة: في «يدلُّ على أنّه صادق» ليست «على أنّ» رابطًا حجاجيًّا، فـ«على» حرفٌ يطلبُه الفعلُ «يدلّ».

**B2. `quiz` Q4 : seconde réponse défendable.** «لن أقاطعَ صديقي على أنّه أخطأ» se lit aussi « je ne romprai pas *au motif qu'*il a eu tort », soit l'option « باعتبار ». Les deux étiquettes `istidrak-khalt` sont en outre inexactes, car la phrase n'est pas un istidrak. Remplacer (d2) :
> «أكملَ العدّاءُ السّباقَ على أنّ قدمَه تؤلمُه» (جملةٌ للتّدريب). ما معنى «على أنّ» هنا؟
- الحاليّةُ المبرِّرة: باعتبارِ أنّ قدمَه تؤلمُه
- الحاليّةُ الرّغميّة: رغمَ أنّ قدمَه تؤلمُه *
- النّتيجة: فلذلك صارتْ قدمُه تؤلمُه
- التّوكيد: حقًّا إنّ قدمَه تؤلمُه

> الألمُ حاصلٌ وقتَ الجري، وهو يعارضُ إكمالَ السّباقِ ولا يبرّرُه، فيصحُّ «رغمَ أنّ قدمَه تؤلمُه». و«باعتبارِ أنّ» تجعلُ الألمَ داعيًا إلى الإكمالِ وهو مانعٌ منه، و«على أنّ» لا تُدخلُ نتيجةَ ما قبلَها، ولا تقتصرُ على تقويةِ الخبر.

**B3. `quiz` Q5 : la réponse est écrite au § « الإعلام الجديد »** (« ويردُّ الانغلاقَ على الذّات »), et l'option clé reprend le mot de l'énoncé. Remplacer (d2) :
> نادٍ مدرسيٌّ قرّرَ أن يحجبَ كلَّ موقعٍ أجنبيٍّ ليحميَ التّراث (حالةٌ للتّدريب). ويقولُ المصمودي: «فالتّفتّحُ على الحضاراتِ والتّلاقُحُ معها هو من حَتميّاتِ التّاريخِ حتّى نُغْنِيَ تراثَنا» (ص 158 من الكتاب المدرسيّ). (التّلاقح: تبادلُ التّأثير) أيُّ نصيحةٍ للنّادي توافقُ هذا القول؟
- أصبتم، فكلُّ ما يأتي من غيرِنا يفسدُ التّراث (`arabe.hijaj.mahdhuda-muthbata-khalt`)
- خذوا من ثقافاتِ غيرِكم ما يغني تراثَكم *
- افتحوا كلَّ المواقع، فلا شيءَ يُخشى منه (`arabe.hijaj.sigha-ghayr-amina`)
- دعوا التّراث، فالتّفتّحُ يغني عنه

> «حتّى نُغْنِيَ تراثَنا» تجعلُ إغناءَ التّراثِ غايةَ التّفتّح، فالنّصيحةُ الموافقةُ تأخذُ من الغيرِ ما يغنيه. تأييدُ الحجبِ هو الموقفُ الّذي يردُّه القول، ونفيُ كلِّ خطرٍ زيادةٌ لم يقلْها، وتركُ التّراثِ يُسقطُ الغايةَ نفسَها.

**B4. `quiz` Q7 : la réponse est dans le tableau du § 1** (« احتكاكٌ فيه قوًى جاذبةٌ وقوًى دافعة »), sur le même passage, et la clé est la seule option nuancée. Remplacer (d2) :
> «مجموع الثّقافات يمثّل التّربة الضّروريّة لخصوبة الحضارة العالميّةِ» (لحبابي، ص 149 من الكتاب المدرسيّ). ماذا يحدثُ للحضارةِ، بحسبِ هذه الصّورة، إذا اندثرتْ ثقافاتٌ كثيرة؟
- تزدهرُ لأنّ ثقافةً واحدةً تكفيها
- تضعفُ لأنّها فقدتْ ما يغذّيها *
- لا تتأثّرُ لأنّها مستقلّة
- تضعفُ لأنّها أصلُ الثّقافاتِ لا ثمرتُها (`arabe.tafsir.sabab-nati2a-maqlub`)

> التّربةُ تغذّي ما ينبتُ فيها، والثّقافاتُ هنا هي التّربة، فإذا قلّتْ قلَّتْ خصوبةُ الحضارة. «مجموع» تنفي الاكتفاءَ بثقافةٍ واحدة، و«الضّروريّة» تنفي الاستقلال، وجعلُ الحضارةِ أصلًا للثّقافاتِ يقلبُ الصّورة.

**B5. `01-pratique` Q6 : rejoue le `::: verifie` du § 2** (« شاهدًا على أدبٍ أثّرَ في غيرِه بفضلِها »). De plus, l'extrait ne cite que « أهمّيّة », pas l'influence. C'est la seule porteuse de `tafsil-ka-fikra-amma`, donc l'étiquette est conservée. Remplacer (d2, dernière question) :
> يذكرُ الشّملي أثرَ «ألفِ ليلةٍ وليلةٍ» في الكاتبِ الفرنسيِّ «فولتير»، وأثرَ الأدبِ العربيِّ في «الحركةِ الرّومنطيقيّةِ الفَرنسيّة»، ثمّ يسألُ: لولا التّرجمةُ هل كان يوجدُ بيننا الرّوائيُّ «نجيب محفوظ»؟ (ص 151 من الكتاب المدرسيّ). أيُّ عنوانٍ يجمعُ هذه الأمثلةَ كلَّها؟
- أثرُ ألفِ ليلةٍ وليلةٍ في فولتير (`arabe.fahm.tafsil-ka-fikra-amma`)
- التّرجمةُ أخذٌ وعطاءٌ بين الآداب *
- أثرُ الأدبِ العربيِّ في أدبِ فرنسا (`arabe.fahm.tafsil-ka-fikra-amma`)
- شروطُ المترجمِ النّاجح

> المثالانِ الأوّلانِ عطاءٌ من الأدبِ العربيِّ إلى غيرِه، ومثالُ نجيب محفوظ أخذٌ عن غيرِه، فالعنوانُ الجامعُ يضمُّ الاتّجاهَين. أثرُ الكتابِ في فولتير مثالٌ واحد، وأثرُ الأدبِ العربيِّ في فرنسا يُسقطُ محفوظًا، ولا كلامَ هنا على شروطِ المترجم.

**B6. `01-pratique` Q3 : l'item e est contestable, et le critère « même sens » n'est jamais testé.** Dans «لا سلامَ بلا عدلٍ، ولا عدلَ بلا اعترافٍ», le second «عدل» ouvre un nouveau maillon : c'est un enchaînement autant qu'une insistance. Remplacer :
- b (faux) : قرأتُ الفصلَ الأوّلَ في فصلِ الرّبيعِ
- e (juste) : بالكلمةِ نتعارفُ، وبالكلمةِ نتصالحُ

La clé reste a, c, e. Explication :
> تعودُ «العلم» ثمّ «صدقًا» ثمّ «بالكلمة» بألفاظِها ومعانيها، وهي عودةٌ تؤكّد. أمّا «الفصل» فعادَ بمعنًى آخر: قسمٌ من كتاب، ثمّ وقتٌ من السّنة، و«جسرٌ ومعبر» لفظانِ متقاربانِ في المعنى دونَ إعادةِ لفظ.

Cela suppose que m1 soit appliqué au cours.

---

## MINEURS

### Cours

**m1. § التّوكيد, ⚠️ et `::: propriete`.** « أو مادّتِه » élargit la définition. Le cas du même mot à sens différent n'est pas enseigné. « قد يعودُ بضميرٍ » se lit « le mot revient sous forme de pronom ». « الإسناد الخبريّ » n'est pas glosé.

⚠️ :
> ⚠️ ليس كلُّ لفظَين متقاربَين في المعنى تكرارًا: «التّعاون والتّناصر» لفظان مختلفان. وليس منه لفظٌ عادَ بمعنًى آخر: «رأيتُ بعيني عينَ الماء» (جملةٌ للتّدريب). التّكرارُ عودةُ اللّفظِ نفسِه بمعناه، ولو تغيّرتْ صيغتُه أو لحقَه ضمير.

`::: propriete` :
> ترى النّافذةُ اللّغويّةُ أنّ التّكرارَ المضافَ إلى الإسنادِ الخبريِّ (أي إلى حكمٍ نخبرُ به عن شيء) تحصلُ به زيادةٌ في المعنى بلاغيًّا ودلاليًّا. وهو هنا أسلوبٌ بلاغيّ لا وظيفةٌ في الإعراب: فـ«الحقّ» نعتٌ في كلِّ مرّة. حالةٌ حدّيّة: قد يعودُ اللّفظُ مرّتين فقط، وقد يلحقُه ضميرٌ كما في «نهُوضِهِ».

**m2. § الإعلام, `::: verifie`.** La réponse s'appuie sur « الإنتاج », absent de l'extrait. Prolonger la citation et la référence :
> «في وَضْعٍ غيرِ متكَافئٍ من القُدْرةِ على الإنتاجِ والتّسويقِ» (ص 157-158 من الكتاب المدرسيّ)

### Quiz

**m3. Rampe : d1, d2, d1, d2, d2, d1, d2, d2.** Réordonner les questions actuelles ainsi : Q1, Q3, Q6, Q2, Q4, Q5, Q7, Q8.

**m4. Q1, option b.** « الصّناعة » est absente de l'extrait, et l'explication en fait « الرّأيُ الّذي تردُّه ». Remplacer l'option (même étiquette) par :
> الحضارةُ ملكُ شعبٍ واحدٍ يمنحُها غيرَه

Dans l'explication, remplacer « وحصرُ الحضارةِ في أصحابِ الصّناعةِ هو الرّأيُ الّذي تردُّه » par :
> وجعلُها ملكًا لشعبٍ واحدٍ هو الرّأيُ الّذي تردُّه

**m5. Q2, énoncé fautif** («إنّ بالتّرجمةِ «يَنجَحُ...»» : «إنّ» sans اسم). Début à remplacer par :
> يقولُ منجي الشّملي عن التّرجمة: «وبها يَنجَحُ حِوارُ الحَضاراتِ، فيشِيعُ السّلامُ الحَقّ» (ص 151 من الكتاب المدرسيّ).

**m6. Q3 : la clé est la plus courte.** Remplacer l'option « التّسوية » par :
> التّسويةُ بين ثقافةِ القومِ وغيرِها

### 01-pratique

**m7. Q1.** « شرطٌ سابق » est ambigu et « أبدًا » s'élimine à vue. Remplacer :
- c (même étiquette) : التّفتّحُ يأتي أوّلًا فتنشأُ عنه الأصالة
- d : الأصالةُ والتّفتّحُ ضدّانِ لا يجتمعان

**m8. Q5 : étiquette `istidrak-khalt` mal placée.** La retirer de l'option « نتيجة » et la mettre sur « استدراكٌ يبطلُ ظنَّ السّامعِ أنّك صديقي » : c'est l'erreur du libellé, voir un istidrak là où il n'y en a pas. Après B2, c'est la seule question qui porte ce piège déclaré : ne pas la perdre.

### 02-boss

**m9. Q4, item d.** «لا يؤدّي ذلك» n'a pas de complément. Remplacer l'item par :
> ولا يتمُّ ذلك إلّا إذا رُتّبتِ القطعُ وشُرحتْ شرحًا دقيقًا.

Dans l'explication, « ولا يؤدّي ذلك » devient « ولا يتمُّ ذلك ».

**m10. Q6 : la clé est la seule option sans « هي ».** L'explication invoque aussi la place dans le texte, absente de l'énoncé. Options (mêmes étiquettes) :
- أطروحةُ النّصِّ الّتي تُساقُ لها سائرُ الحجج
- الرّأيُ الّذي يدافعُ عنه القائلُ باحتكارِ الغرب
- خلاصةٌ تحكمُ بزوالِ دورِ الغرب
- حجّةٌ من التّاريخِ تُضعفُ دعوى احتكارِ الحضارة *

Fin de l'explication, à partir de « ولا تحكمُ » :
> ولا تحكمُ بزوالِ دورِ الغربِ لأنّها تتكلّمُ على ماضيه القريبِ لا على مستقبلِه.

### 03-revision

**m11. Q1 : l'explication désigne les phrases par leur rang.** Remplacer :
> ضعفُ التّمويلِ حكمٌ ثانٍ يقيّدُ الحكمَ بالطّموحِ دونَ سحبِه، فالمعنى «غيرَ أنّ». والتّخصّصُ يبرّرُ التّوظيف، فالمعنى «باعتبارِ أنّه». والإهانةُ السّابقةُ تعارضُ الابتسامَ وقتَ وقوعِه، فالمعنى «رغمَ أنّه».

**m12. Q2 : « ذوبان » et « بياض » s'éliminent à vue.** Options :
- نموٌّ متواصلٌ بما تأخذُه من غيرِها *
- سرعةٌ في الحركةِ دونَ زيادةٍ في الحجم
- بقاءُ الأصلِ نقيًّا ممّا يلقاه في طريقِه
- جمعٌ لكلِّ شيءٍ ثمّ تخلّصٌ منه

> الكرةُ تكبرُ بما تلتقطُه في طريقِها، كذلك الحضارةُ تتّسعُ بما تستوعبُه. الالتقاطُ يزيدُ الحجمَ ولا يتركُه على حالِه، والنّقاءُ المغلقُ نقيضُه، و«تستسيغه» تعني أنّها تقبلُ ما تلتقطُه ولا تتخلّصُ منه.

**m13. Q3 : simple repérage étiqueté d2**, la clé recopie l'extrait. Remplacer (d2) :
> «وكلّما تحقّقت الشّروط لوجود الكرامة لدى مواطنين بالتّساوي، تحضّر المجتمع» (لحبابي، ص 149 من الكتاب المدرسيّ). أيُّ هذه المجتمعاتِ أكثرُ تحضّرًا بهذا المقياس؟
- مجتمعٌ غنيٌّ يُكرَمُ فيه الأثرياءُ دونَ غيرِهم
- مجتمعٌ عريقٌ تُحفظُ فيه آثارُ الأجداد
- مجتمعٌ قليلُ المالِ لا يُهانُ فيه فقيرٌ ولا غريب *
- مجتمعٌ صناعيٌّ يُنتجُ أحدثَ الآلاتِ ويبيعُها للعالم

> المقياسُ كرامةٌ يتساوى فيها النّاس، وهي حاضرةٌ حيثُ لا يُهانُ أحدٌ مهما كان حالُه. إكرامُ الأثرياءِ وحدَهم يُسقطُ «بالتّساوي»، وحفظُ الآثارِ وتقدّمُ الصّناعةِ لا يدلّانِ وحدَهما على كرامةِ النّاس.

**m14. Q4 : portée changée.** La fiche dit « يمكن أن يكون وسيلة ». Remplacer « يقولُ المتفائلون إنّه يوصلُ » par « يقولُ المتفائلون إنّه يمكنُ أن يوصلَ ».

**m15. Q5.** «دِرايةٍ» au جرّ après « يشترطُ » est mal raccordé, et deux distracteurs sont invraisemblables. Remplacer la phrase par :
> يشترطُ الشّملي أن يكونَ المترجمُ العربيُّ «ذا دِرايةٍ بالنّصوصِ العربيّةِ» (ص 151 من الكتاب المدرسيّ).

Options, sans étiquette :
- عجزُه عن فهمِ النّصِّ الإنقليزيّ
- ميلُه إلى الإكثارِ من الألفاظِ العربيّةِ القديمة
- ضعفُ معرفتِه بتراكيبِ اللّغةِ المنقولِ منها
- ضعفُ صياغتِه العربيّةِ رغمَ فهمِه للمصدر *

> قلّةُ القراءةِ بالعربيّةِ تضعفُ تصرّفَه في ألفاظِها وتراكيبِها، وإن فهمَ الأصل. فهمُ النّصِّ الإنقليزيِّ وتراكيبِ لغتِه متوفّرٌ بإتقانِه لها، ومن لم يقرأْ كتبًا عربيّةً لا يُنتظَرُ منه الإكثارُ من ألفاظِها القديمة.

**m16. Q6 : la clé est la seule option nuancée (« قد »), les autres sont absolues.** Remplacer (d2) :
> «وإنّ لغة كلّ قوم تزخر (...) بفيض من المفردات والعبارات (...) ممّا ليس له دوما نظير في سائر اللّغات (...). غير أنّ ذلك الاختلاف بين الثّقافات وبين اللّغات، لا يقوم حائلا دون التّواصل الإنسانيّ» (محمّد قوبعة، ص 154 من الكتاب المدرسيّ). (تزخر: تمتلئ، حائلًا: مانعًا) أيُّ مترجمٍ يعملُ بهذا القولِ كلِّه؟
- يبتدعُ عبارةً تؤدّي المعنى حيثُ يغيبُ المقابل *
- يتركُ النّصَّ لأنّ اختلافَ اللّغاتِ يمنعُ نقلَه
- يضعُ لكلِّ لفظٍ نظيرَه الجاهزَ في المعجم
- يحذفُ من النّصِّ كلَّ عبارةٍ لا نظيرَ لها في لغتِه

> القولُ يجمعُ أمرين: قد يغيبُ النّظير، ومع ذلك يبقى التّواصلُ ممكنًا، فيبحثُ المترجمُ عن عبارةٍ تؤدّي المعنى. تركُ النّصِّ يجعلُ الاختلافَ مانعًا، والاكتفاءُ بالمعجمِ يفترضُ نظيرًا لكلِّ لفظ، والحذفُ يقطعُ وصولَ المعنى إلى القارئ.

### 04-defi

**m17. Q2 : même raisonnement que `02-boss` Q6 sur la phrase voisine.** Le mot « احتكار » porte déjà la clé de `02-boss` Q1 et Q6. Le تكرار, lui, n'est jamais testé au-delà de d1. Remplacer (d3) :
> يقولُ الشّملي عن التّرجمة: «بها ينشَأ التّفاهُمُ بين الشّعوبِ (...)، وبها كذلك تنشَأ «عَالميّةُ الأدبِ» (...)، وبها يَنجَحُ حِوارُ الحَضاراتِ» (ص 151 من الكتاب المدرسيّ). ما الّذي يؤكّدُه تكرارُ «بها» ثلاثَ مرّات؟
- أنّ التّفاهمَ والأدبَ والحوارَ أسماءٌ لشيءٍ واحد
- أنّ ثمارًا مختلفةً ترجعُ كلُّها إلى التّرجمة *
- أنّ التّرجمةَ ثمرةٌ لهذه الأمورِ الثّلاثة (`arabe.tafsir.sabab-nati2a-maqlub`)
- أنّ التّفاهمَ أهمُّ من الأدبِ والحوارِ لأنّه سبقَهما

> ما يعودُ هو «بها»، أي التّرجمة، وما يتغيّرُ في كلِّ مرّةٍ هو الثّمرة، فيتأكّدُ أنّ المصدرَ واحد. الخطأُ الشّائعُ أن يُنقلَ التّوكيدُ من اللّفظِ المكرَّرِ إلى ما يتغيّرُ بعدَه، فتُعدَّ الثّمارُ شيئًا واحدًا. والباءُ تجعلُ التّرجمةَ وسيلةً لهذه الأمورِ لا نتيجةً لها، وترتيبُ الذّكرِ لا يفاضلُ بينها.

**m18. Q5 : la clé reprend les mots du `::: propriete`** (« أيبرّرُ (...) أم يعارضُه »). Remplacer la question et les options (d3) :
> «احترمتُه على أنّه أستاذي» و«خاصمتُه على أنّه أستاذي» (جملتانِ للتّدريب). ماذا يحدثُ لمعنى «على أنّ» حين ننتقلُ من جملةِ الاحترامِ إلى جملةِ الخصومة؟
- انتقلَ من معنى «غيرَ أنّه» إلى معنى «رغمَ أنّه»
- بقيَ على معنى «باعتبارِ أنّه» في الجملتَين كلتَيهما
- انتقلَ من معنى «رغمَ أنّه» إلى معنى «باعتبارِ أنّه»
- انتقلَ من معنى «باعتبارِ أنّه» إلى معنى «رغمَ أنّه» *

> الأستاذيّةُ تبرّرُ الاحترامَ فالمعنى «باعتبارِ أنّه»، وتعارضُ الخصومةَ فالمعنى «رغمَ أنّه». الخطأُ الشّائعُ أن يُحكمَ بمعنًى واحدٍ لتطابقِ اللّفظ. وعكسُ الاتّجاهِ يجعلُ الأستاذيّةَ مانعًا من الاحترام، ولا استدراكَ في جملةِ الاحترامِ لأنّ ما بعدَ الرّابطِ لا يقيّدُ ما قبلَه.

**À corriger au passage :**
- `04-defi` Q1, option a : « الترجمةَ » → « التّرجمةَ ».
- `04-defi` Q6 : « ص 149 » → « ص 149 من الكتاب المدرسيّ ».

---

**Vérifié sans défaut :** la formation de «على أنّ» et ses trois sens sont conformes à la fiche p. 160 et à la grammaire admise. La définition du تكرار est conforme à la p. 153. `resume.md` est fidèle. Les six `coursePitfalls` restent portés après corrections. Aucune question ne s'appuie sur les anomalies de la fiche.

Je n'ai rien modifié dans le dépôt. Après application, relancer `content:check`, `qa:strict` et `tranche`.
## Contre-vérification

## Revérification ch09 `09-tarjama-hiwar` : **PASSE** (0 BLOQUANT, 2 MINEURS à appliquer)

B1–B6 et m1–m18 sont bien dans les fichiers actuels. Les 2 défauts restants viennent de l'ajout de l'auteur et de mes propres textes.

**1. MINEUR : le critère « وقتَ وقوعِه » ne tranche pas `03-revision` Q1.**
La phrase ajoutée au `::: verifie` («ظرفَ القبولِ وقتَ وقوعِه») est juste pour «أجرَه زهيد». Mais l'élève en tire la règle « le fait doit être présent au moment de l'acte ». Or dans l3, «ابتسمَ له على أنّه أهانَه **بالأمس**», l'offense est antérieure au sourire. Il peut donc écarter la حال, et mon explication répète le même critère.

`cours.md`, dernière phrase du `::: verifie`, à remplacer par :
> وليست استدراكًا، لأنّ ما بعدَها يبيّنُ في أيِّ حالٍ وقعَ القبول، ولا يأتي بحكمٍ ثانٍ مستقلّ.

`03-revision` Q1, item l3 :
> ابتسمَ لزميلِه على أنّه غاضبٌ منه

`03-revision` Q1, dernière phrase de l'explication :
> والغضبُ يعارضُ الابتسامَ الّذي وقعَ معه، فالمعنى «رغمَ أنّه».

**2. MINEUR : `04-defi` Q5, temps discordants.** L'énoncé demande « ماذا يحدثُ (...) حين ننتقلُ », les options répondent « انتقلَ / بقيَ ». Remplacer la question par :
> ماذا حدثَ لمعنى «على أنّ» حين انتقلنا من جملةِ الاحترامِ إلى جملةِ الخصومة؟

**Test du tableau, phrase par phrase**

| Phrase | Sens | Tranché ? |
|---|---|---|
| `quiz` Q5 «أكملَ العدّاءُ...» | رغميّة | oui |
| `01-pratique` Q5 «أودعْتُك سِرّي...» | باعتبار | oui |
| `02-boss` Q2 «التّرجمةُ تقرّبُ...» | استدراك | oui (second jugement qui limite le premier) |
| `03-revision` Q1, l1 et l2 | استدراك, باعتبار | oui |
| `03-revision` Q1, l3 | رغميّة | oui après la correction 1 |
| `04-defi` Q5, les deux phrases | باعتبار puis رغميّة | oui |

**Contrôles**
- **Questions** : les 32 ont été relues avec leurs clés et leurs explications, donc pas à l'aveugle. Je ne vois ni seconde réponse défendable, ni réponse écrite dans le cours, y compris dans les phrases qui y ont été ajoutées. La rampe est non décroissante dans les cinq fichiers.
- **Longueurs** : aucune clé n'est seule la plus longue. Une seule est la plus courte, `quiz` Q8, d'un caractère : sans conséquence.
- **Citations** : script relancé sur la fiche, tashkeel compris. Aucune citation du manuel n'est altérée.
- **Gates** : `content:check` est vert. `qa:strict` et `tranche`, filtrés sur le ch09, ne sortent aucun défaut.

Une fois ces deux textes appliqués tels quels, un nouvel audit n'est pas nécessaire. Je n'ai rien modifié dans le dépôt et je n'ai pas examiné la mission `05-examen-2011-principale`.