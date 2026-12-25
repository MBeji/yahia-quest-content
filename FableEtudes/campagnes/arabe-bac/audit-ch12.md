# Audit — arabe-bac, chapitre 12

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 5 bloquants et 26 mineurs corrigés ; contre-vérification PASSE sans reste.

**Verdict ch. 12 : À CORRIGER** (5 bloquants, 26 mineurs).

**Contrôles**
- **Citations** : 269 fragments entre « » extraits par script, tashkeel compris, et 132 identiques à la fiche. J'ai relu les 137 autres : phrases d'entraînement, titres, mots repris isolément, et le vers d'المتنبّي (identique à la fiche ; le script bute sur les `***`). Aucun auteur, ouvrage ni date hors fiche. Écarts réels : B3, m18, m21, m23.
- **Questions** : 32 résolues à l'aveugle, 32 accords avec la clé. Aucune seconde réponse défendable, mais la graphie de `02-boss` 2 est fautive (B1).
- **Gates** : `content:check` passe ; `content:qa:strict` ne nomme pas le chapitre 12.
- **Cohérence 01-13** : comparaison par mots-clés, pas de relecture intégrale. Aucune contradiction de règle ; deux redites du ch04 (m4, m20).
- **Mes remplacements** : citations nouvelles vérifiées sur la fiche avec tashkeel, longueurs mesurées pour les jeux d'options refaits. Je n'ai pas passé les gates dessus.

`*` = clé. « Énoncé » = `prompt`.

## BLOQUANTS

**B1. 02-boss 2 : arabe fautif et énoncé contraire à la règle testée.**
- « أَاليومَ » et « أَالرّسالةَ » sont fautifs : la hamza devant « الـ » s'écrit « آليومَ », « آلرّسالةَ ».
- L'énoncé demande « أكتبَها اليومَ أم أمسِ؟ », c'est-à-dire la structure que la question déclare fausse.

Énoncé :
> (للتّدريب) تعلمُ أنّ مرادًا كتبَ رسالة، وتجهلُ مكانَ كتابتِها: البيتُ هو أمِ المكتب. أيُّ صيغةٍ توافقُ القاعدةَ الّتي يقرّرُها الكتابُ للتّعيينِ بـ«أم»؟

- a «أَكتبَ مرادٌ رسالةً في البيتِ أم في المكتبِ؟»
- b «أَفي البيتِ كتبَ مرادٌ رسالةً أم في المكتبِ؟» *
- c «أَمرادٌ كتبَ رسالةً في البيتِ أم في المكتبِ؟»
- d «أَرسالةً كتبَ مرادٌ في البيتِ أم في المكتبِ؟»

Explication :
> المجهولُ هو المكان، فيلي الهمزةَ «في البيت»، ويأتي بعدَ «أم» معادِلٌ من جنسِه: «في المكتب». الخطأ الشّائعُ أن يليَها الفعلُ «كتبَ» وهو معلوم. وإن وليَها «مرادٌ» صارَ المسؤولُ عنه الفاعل، وإن وليَها «رسالةً» صارَ المفعول، ولا يعادلُ أيًّا منهما «في المكتب».

**B2. 04-defi 5 : doublon de 01-pratique 4 et du tableau du §7.** « سخرَ الفتى من الخوف » et « ارتعشتْ يدُه من الخوف » rejouent « سخرَ الطّفلُ من البرد » et « ارتعدَ الطّفلُ من البرد ». « عُوقِبَ السّائقُ في مخالفة » rejoue « عُوتِبَ الموظّفُ في تأخّرِه ». Garder l'énoncé, remplacer les options (corrects : a, c) :
- a «نجا الغريقُ بشجاعةِ المنقذِ» *
- b «استعانَ الغريقُ بالمنقذِ»
- c «بُحَّ صوتُ المنقذِ من الصّياحِ» *
- d «اقتربَ المنقذُ من الغريقِ»

> لماذا نجا؟ بشجاعةِ المنقذ. ولماذا بُحَّ صوتُه؟ من الصّياح. فالمجرورُ في الجملتين سبب. أمّا «استعانَ بالمنقذ» و«اقتربَ من الغريق» فالحرفُ فيهما يوصلُ الفعلَ إلى ما يقعُ عليه: تعدية. الخطأ الشّائعُ أن يُحكمَ على المعنى من الحرفِ وحدَه، والباءُ و«من» وردتا هنا في المعنيين.

**B3. 04-defi 6 : citation tronquée sans `(...)`, et le sens change.** « حينَ يُدْعَوْنَ » a disparu : les Français paraissent bellicistes, et l'idée que tout dépend de la circonstance se perd. De plus, l'option d n'est réfutée que par un passage absent de l'énoncé.

Énoncé :
> من نصِّ طه حسين: «هم أبْغضُ النّاسِ للحَربِ، وهم أسْرعُ النّاسِ إليها حينَ يُدْعَوْنَ»، ثمّ «ولذَلكَ تَعَوّدْتُ أنْ لاَ أسْمعَ للفرَنسيّينَ في مصرَ إلاّ بِنصْفِ أذُنِي فَإذَا كُنتُ في بِلادِهمْ فَأنَا أسْمعُ لهمْ بنَفْسِي كُلّها» (ص 192-193 من الكتاب المدرسيّ). أيُّ فكرةٍ عامّةٍ تجمعُ القولين؟

- a, b : inchangées
- c حالُ الفرنسيّ تتبدّلُ بالمقام، ومعها موقفُ الكاتب *
- d الكاتبُ يعرضُ عن الفرنسيّينَ أينما لقيَهم وخالطَهم (étiquette `arabe.hijaj.sigha-ghayr-amina`)

> القولانِ يربطانِ الحالَ بالمقام: بغضُ الحربِ ثمّ الإسراعُ إليها «حينَ يُدْعَوْنَ»، ونصفُ الأذنِ في مصرَ والإصغاءُ التّامُّ في فرنسا. الخطأ الشّائعُ أن يُؤخذَ أحدُ القولين فكرةً عامّة: الحربُ مثالٌ واحد، ونصفُ الأذنِ تفصيل. والقولُ بأنّه يعرضُ عنهم أينما لقيَهم يناقضُه أنّه يسمعُ لهم في بلادِهم بنفسِه كلِّها.

**B4. cours §4, tableau : مقاصد non définis, exemples à plusieurs lectures.**
- « مَنْ يقدرُ أن يعدَّ رملَ الصّحراء؟ » (« لا أحدَ يقدر ») relève du النّفي, pas du التّعجيز, qui vise l'interlocuteur.
- « كيف حفظتَ كلَّ هذا في ليلةٍ؟ » peut être une vraie question.
- « التّقرير » manque au tableau.

Remplacer tout le tableau par :

| المقصد | معناه | جملةٌ للتّدريب ومقامُها |
| --- | --- | --- |
| الإنكار | رفضُ الفعلِ ولومُ صاحبِه | أَبعدَ كلِّ هذا الجهدِ تستسلمُ؟ (مدرّبٌ يلومُ لاعبَه) |
| التّقرير | حملُ المخاطَبِ على الإقرار | أَلَمْ أقلْ لك إنّ الطّريقَ مقطوعة؟ (مَن سبقَ أن نبّهَ صاحبَه) |
| التّعجّب | إظهارُ الدّهشة | كيف حفظتَ كلَّ هذا في ليلةٍ؟! (صديقٌ مبهورٌ لا ينتظرُ شرحًا) |
| التّحقير | استصغارُ الشّيءِ أو الشّخص | أَهذا الّذي تسمّيه قصرًا؟ (أمامَ كوخ) |
| التّعجيز | إظهارُ عجزِ المخاطَب | أَتقدرُ أن تعدَّ رملَ الصّحراء؟ (لمن يدّعي أنّه يقدرُ على كلِّ شيء) |

**B5. cours §8, `::: verifie` : insoluble avec le cours.** La réponse s'appuie sur « المرأةِ والطّفلِ والمُسِنّ », jamais cités. « عمَّ تُطلَبُ: عن... أم عن... » est mal construit. Remplacer la question (garder « --- ») :
> يختمُ فنطر أحدَ شروطِه بقولِه: «والوقوف إلى جانب المرأة والطّفل والشّابّ والمُسِنّ. فلا إقصاء ولا تهميش» (ص 200 من الكتاب المدرسيّ). أَعنِ العلاقةِ بينَ الدّولِ يتحدّثُ هنا أم عن داخلِ المجتمع؟

Réponse :
> عن داخلِ المجتمع، لأنّ المرأةَ والطّفلَ والشّابَّ والمُسِنَّ أفرادٌ من مجتمعٍ واحد، والمطلوبُ ألّا يُقصى منهم أحد.

## MINEURS : cours et résumé

**m1. §1, exemple.**
- Étape 1, coupure non signalée → `«هلْ صحيحٌ أنّهمْ لا يتزوّجونَ (...)»`
- Étape 3, « لم يعشْ هناك » n'est pas dans le texte →
> فصورةُ الغربِ هنا حكمٌ جاهزٌ ينتظرُ التّثبّت، **لأنّ** السّائلَ ينقلُ ما بلغَه ولا يذكرُ أنّه رآه.

**m2. §3 : citation sans page.** Après « أَ سلْمى جاءتْ أمْ أسماءُ؟» », ajouter `(ص 190 من الكتاب المدرسيّ)`.

**m3. §3, `propriete` : « هل... أم » n'est pas propre à l'usage moderne.** « تجدُ في الاستعمالِ المعاصرِ » → `قد تجدُ في الاستعمالِ`.

**m4. §4, exemple : redite du ch04.** « ألم أحذّرْك؟ » (un père à son fils) et « ألم أُعِرْك؟ » y sont déjà, et « ألم أنصحْك؟ » est au ch06.
- Avant l'exemple, compléter la phrase sur le نفي : « ...في الغالب » → `في الغالب، كما رأيتَ مع «ألم» في الفصلِ الرّابع.`
- Remplacer l'exemple par :
> ::: exemple سؤالٌ واحدٌ في مقامين: «مَنْ أنتَ؟» (للتّدريب)
>
> 1. يقولُه حارسٌ لزائرٍ لا يعرفُه: سؤالٌ حقيقيّ، **لأنّ** الحارسَ يجهلُ الجوابَ وينتظرُه.
> 2. ويقولُه متكبّرٌ لجارٍ يعرفُه وقد خالفَه الرّأي: خرجَ السّؤالُ عن طلبِ المعرفة، **لأنّ** السّائلَ يعرفُ جارَه.
> 3. فالغرضُ في المقامِ الثّاني التّحقير، **لأنّ** المتكلّمَ يستصغرُ مَن يخاطبُه.
>
> :::

**m5. §5, tableau.** Citation du manuel sans page, sous l'en-tête « جملة » → `سارتْ زينبُ سيْرًا حَثيثًا (ص 188 من الكتاب المدرسيّ؛ حثيثًا: سريعًا)`.

**m6. §5, ⚠️ : raison insuffisante.** Ne pas être du radical du verbe ne suffit pas à faire un مفعول به. « **لأنّه** ليس من لفظِ الفعلِ «أحبّ» » → `**لأنّه** ما وقعَ عليه الحبّ، وليس مصدرَ الفعلِ «أحبّ».`

**m7. §6, `propriete` : faute d'إعراب** (« أيَّ الأجزاءِ يصفُ » : « أيّ » est مبتدأ). Première phrase →
> لفهمِ النّصِّ قسّمْه بهذه الأسئلة: أيُّ الأجزاءِ يصفُ الشّعبَ؟ وأيُّها يقارنُ بين مقامين؟ وأيُّها يحكي تجربةَ الكاتب؟

**m8. §6, ⚠️ : ton.** Ajouter à la fin :
> وما يقولُه رأيُ كاتبٍ في مَن خالطَهم، لا حكمٌ يُعمَّمُ على شعبٍ بأكملِه.

**m9. §6, `retenir` : fidélité.** Le texte dit « بَعْدَ طُولِ الدّرْسِ والاخْتِبارِ ». « ولا يُفهمُ إلّا بالمخالطة » → `ولا يُفهمُ إلّا بعدَ طولِ الدّرسِ والاختبار`.

**m10. resume.md, puce « حيطةُ الفرنسيّ » : jugement non attribué à l'auteur.** →
> - **حيطةُ الفرنسيّ:** يراه طه حسين متناقضَ الظّاهر، يختلفُ سلوكُه في بلادِه عنه في مصر، ولا يُفهمُ إلّا بعدَ طولِ الدّرسِ والاختبار.

**m11. §7, accroche.** « فرحتُ بالهديّة » passe le test « لماذا؟ » du cours, donc le contraste ne tient pas. Et la Bā' de « بالأمس » est temporelle, valeur non enseignée. → `تقولُ: «مررتُ بالبائعِ»، و«نجحتُ بالصّبرِ».`

**m12. §7 : السّببيّة et التّعليل jamais distinguées**, alors que quiz 7 repose sur « الغاية ». De plus, l'élève voit « لـ » devant un verbe sans explication. Dans la `propriete`, avant « حالةٌ حدّيّة », ajouter :
> والسّببُ في الجدولِ أمرٌ أدّى إلى الفعل، أمّا التّعليلُ باللّامِ فيبيّنُ الغايةَ الّتي يُفعَلُ الفعلُ من أجلِها. واللّامُ في «ليتعلّمَ» حرفُ جرٍّ يجرُّ المصدرَ المؤوّل: سافرَ للتّعلّم.

**m13. §7, `retenir` : phrase bancale** →
> في التّعديةِ يوصلُ الحرفُ الفعلَ إلى ما يقعُ عليه، وفي التّوسعةِ يضيفُ سببًا أو تعليلًا.

**m14. §8.**
- « خمسةَ أسبابٍ للحوار: » → `خمسةَ أسبابٍ للحوار (ص 199-200 من الكتاب المدرسيّ):`
- ⚠️ : « قناعةٌ تسبقُ الحوار » contredit بن عامر, pour qui certaines conditions ne se réalisent que par le dialogue (02-boss 6). « الأوّلُ قناعةٌ تسبقُ الحوار » → `الأوّلُ قاعدةٌ يقومُ عليها الحوار`

## MINEURS : questions

**m15. quiz 3 d.** « أَيْنَ رجعَ » n'est pas idiomatique → `«مِنْ أَيْنَ رجعَ سعيدٌ؟»`. Explication : « و«أين» عن المكان » → `و«من أين» عن المكان`.

**m16. quiz 4.** Options lourdes :
- a `استخبارُ القيّمِ عن وقوعِ الصّياح`
- b `تعجيزُ التّلميذِ عن أمرٍ لا يقدرُ عليه`

Explication illogique : « لو كان يستخبرُ لما سمعَ الصّوتَ » → `ومَن سمعَ الصّوتَ بأذنِه لا يستخبرُ عن وقوعِه`.

**m17. quiz 8 c.** « الحداثة » n'est pas dans l'énoncé, et l'explication s'appuie sur ce passage absent. c → `على أنّ بعضَ الثّقافاتِ أرفعُ منزلةً من بعض`. Dernière phrase de l'explication → `وتفضيلُ بعضِها على بعضٍ هو فكرةُ التّفاضلِ الّتي يدعو إلى استبدالِها.`

**m18. 01-pratique.**
- **1** : « ماذا يدلُّ لفظُ... على » est incorrect → `علامَ يدلُّ لفظُ «يقولونَ» في مصدرِ هذه الصّورة؟`
- **5**, explication : « بل يقول إنّه يقدّرُها » renvoie à un passage absent. « والقولُ لا ينفي... يقدّرُها. ولا مللَ في النّصّ. » → `وقلّةُ الآراءِ لا يذكرُها القول: ما يمسكُه هو طبيعتُه لا أفكارُه. ولا ذكرَ للملل.`
- **6 b** : verbe fautif, « نعرفَه بنا » → `أن نعرفَ الآخرَ قبلَ أن نعرّفَه بنا`. Gloser dans l'énoncé, après la source : `(الأنا: الذّات)`.

**m19. 03-revision 1 : phrase du manuel donnée comme « للتّدريب »**, et retouchée. Énoncé :
> يطرحُ صحافيٌّ خمسةَ أسئلةٍ عن جملةِ الكتاب: «اشْتَرتْ أُميْمةُ كِتابًا يومَ الخَميسِ منَ المعْرِضِ بعشرينَ دينارًا» (ص 191 من الكتاب المدرسيّ). رتّبِ الأسئلةَ بحسبِ ورودِ العنصرِ المسؤولِ عنه في الجملةِ من أوّلِها إلى آخرِها.

Option c → `«مَنِ اشترى كتابًا؟»` : qui ignore l'agent ne met pas le féminin.

**m20. 03-revision 2.** b reprend « ألم يصلِ البريد؟ من منتظرٍ لا يعلم » (ch04). c recoupe « رمل الصّحراء » du §4.
- b `«أَلَيْسَ هذا مكتبَ التّسجيل؟» (زائرٌ يدخلُ المبنى أوّلَ مرّة)`
- c `«كيف ترمي القمامةَ في النّهر؟!» (مَن رأى الفعلَ واستقبحَه)` *

> الخطيبُ يعلمُ الجوابَ فيقرّرُه، ومَن رأى القمامةَ تُرمى لا يسألُ عن الطّريقةِ بل ينكرُ الفعل. أمّا الزّائرُ فيجهلُ المكانَ ويريدُ أن يتثبّت، والباحثُ عن المفاتيحِ يجهلُ موضعَها، فسؤالاهما حقيقيّانِ وإن دخلتِ الهمزةُ على النّفيِ في سؤالِ الزّائر.

**m21. 03-revision 4, explication.** Fin confuse, « وليس الشّقاءُ هدفًا... من أجلِه » → `والعقلُ ليس غايةً يشقى العاقلُ ليبلغَها، فهو يملكُه.`

**m22. 02-boss 1.** L'énoncé ne dit pas qui interroge, et l'explication cite des rangs (« الأوّلُ... والثّالثُ ») alors que les options sont mélangées à l'affichage.

Énoncé :
> (أسئلةٌ للتّدريب) يسألُ موظّفٌ في محطّةِ النّقلِ مسافرًا. اخترْ كلَّ سؤالٍ يطلبُ تعيينَ شيءٍ لا إثباتَ الحكمِ أو نفيَه.

Explication :
> «أقطارًا ركبتَ أم حافلة» تصوّرٌ بالهمزةِ و«أم» يعيّنُ الوسيلة، و«كم دفعتَ» يعيّنُ المبلغ. أمّا «هل حجزت» و«أوصلتِ الحافلة» فسؤالانِ عن وقوعِ الحدثِ يُجابانِ بـ«نعم» أو «لا».

**m23. 02-boss 3.** La coupure ampute « وترْبِطُهُ » → `سلسِلةٍ (...) وترْبِطُهُ بهِ ربْطًا قوِيّا`. Explication : « كلُّ مصدرٍ موصوفٌ يبيّنُ النّوع » → `كلا المصدرينِ موصوفٌ فيبيّنُ النّوع`.

**m24. 02-boss 5 : ne se lit pas seule** (rien n'est dit des Français), et mots rares non glosés. Énoncé :
> بعدَ أن وصفَ طه حسين الفرنسيَّ في بلادِه بغيرِ ما هو عليه في مصر، نقلَ عن أصحابٍ له أنّ «ثِقَلَ الانجليزيّ في البلادِ الأجنبيّةِ لا يَعدِلُه إلاّ ظُرفُ الانجليز في بريطانيا العُظمَى»، ثمّ قال: «ومنْ يدْري لَعَلّ الأمْرَ كذلكَ بالقياسِ إلى الأجَانبِ جَميعًا» (ص 192-193 من الكتاب المدرسيّ). (ظُرف: خفّةُ الرّوح، وضدُّه الثِّقَل) ما الّذي يصنعُه مثالُ الإنجليز؟

Explication, dernière phrase (elle cite un passage absent) → `والكاتبُ ينقلُ الخبرَ عن أصحابِه، فلا يثبتُ أنّه أقامَ هناك.`

**m25. 02-boss 6, explication.** « «بعضُ الشّروط» لا يعني... » met entre guillemets une expression qui n'est ni dans le texte ni dans les options → `وكونُ بعضِ الشّروطِ ثمرةً للحوارِ لا يعني الاستغناءَ عنها جميعًا.`

**m26. 04-defi.**
- **2 : pas un vrai d3.** Le ⚠️ du §3 donne déjà la réponse (« يعلمُ أنّ إحداهما جاءتْ ويريدُ تعيينَها »). Énoncé :
> سؤالانِ للتّدريبِ يطرحُهما عليك صديقٌ واحد: «أَسألتَ أهلَ القرية؟»، ثمّ «أَأهلَ القريةِ سألتَ أم مصطفى؟». ما الّذي تغيّرَ في علمِه بينَ السّؤالين؟

  - a كانَ يجهلُ مَن سُئلَ ثمّ علمَه وجهلَ وقوعَ السّؤال
  - b كانَ يجهلُ وقوعَ السّؤالِ ثمّ علمَه وجهلَ مَن سُئل *
  - c لم يتغيّرْ شيءٌ ففي الحالينِ يكفيه الجوابُ بـ«نعم» (`arabe.rabt.am-jawab-na3am-la`)
  - d كانَ يستخبرُ في الأوّلِ ثمّ صارَ يستنكرُ أن تسأل (`arabe.istifham.haqiqi-balaghi-khalt`)

> في «أسألتَ» وليَ الهمزةَ الفعل، فالمجهولُ وقوعُ السّؤال: تصديق. وفي «أأهلَ القريةِ سألتَ أم مصطفى» وليَها المفعولُ وجاء معادلُه بعدَ «أم»، فالسّؤالُ واقعٌ والمجهولُ مَن سُئل: تصوّر. مَن عكسَ التّرتيبَ قلبَ الصّيغتين. الخطأ الشّائعُ أن يُجابَ عن سؤالِ «أم» بـ«نعم»، وهي لا تعيّنُ أحدًا. ولا قرينةَ على الاستنكار.

- **3** : deux demandes en une, et la clé s'appuie sur le thème du dialogue, absent de l'énoncé. Début → `يختمُ محمّد حسين فنطر نصًّا يدعو فيه إلى الحوارِ بينَ الحضاراتِ بقولِه:` (citation et page inchangées). Fin → `ما الغرضُ من سؤالِه؟`
- **« الخطأ الشّائع » absent des explications d4** (exigé par le brief ; 2, 5 et 6 sont réglées ci-dessus). Ajouter à la fin :
  - 1 : `الخطأ الشّائعُ أن يُكتفى بـ«نعم» ويُهمَلَ ما أضافَه الرّاوي بعدَها.`
  - 3 : `الخطأ الشّائعُ أن تُقرأَ «لم» نفيًا، والهمزةُ قبلَها قلبتِ المعنى إلى الإثبات.`
  - 4 : `الخطأ الشّائعُ أن يُعدَّ كلُّ مصدرٍ منصوبٍ مفعولًا مطلقًا دونَ النّظرِ إلى فعلِه.`

## Points vérifiés sans défaut
- Règles de l'استفهام (تصديق / تصوّر، «أم»), du مفعول مطلق et de la تعدية / توسعة : conformes à la fiche et aux ch01, 04 et 08.
- Points de la section « (d) Anomalies » : aucun n'est utilisé (« أحلامًا بعضُها... », « أفازَ أسامةُ أم لم يفز », versets, phrase attribuée à ابن عامر).
- Les 8 `coursePitfalls` sont chacun portés par au moins un distracteur, y compris après mes remplacements.
- Ton sur les Français et l'Occident : propos attribués à l'auteur dans le cours. Seuls m8, m10 et B3 sont à corriger.
## Contre-vérification

**Verdict ch. 12 après correction : PASSE.** Aucun défaut restant, ni BLOQUANT ni MINEUR.

**Contrôles refaits sur les fichiers actuels** (les missions 05/06-examen n'ont pas été relues)
- **Corrections** : B1 à B5 et m1 à m26 relues dans le diff et dans les fichiers. Toutes sont en place, avec les variantes de l'auteur tranchées ci-dessous.
- **Citations** : 271 fragments repassés au script, tashkeel compris. Aucune citation du manuel n'est altérée ; les écarts sont des phrases d'entraînement, des titres ou des mots isolés.
- **Questions** : les 32 relues avec leur clé et leur explication, sans seconde réponse défendable.
- **Gates** : `content:check` et `content:figures:check` passent. `content:qa:strict` ne nomme pas le chapitre. `content:tranche` : 0 clé strictement la plus longue, 0 paire proche.

**Textes de l'auteur**
- **02-boss 2, énoncé** : accepté, et meilleur que le mien. « ولا ثالثَ للبيتِ والمكتب » pose l'alternative sans employer « أم » ni montrer la structure à trouver.
- **quiz 7** : accepté. L'auteur a raison, ma phrase ajoutée en m12 donnait l'ancienne clé. Les quatre options ont maintenant la même forme, la clé n'est pas dans le cours, et « ما وقعَ عليه النّظر » est réfuté par « إلى وجْهِ المِسْتَرْ بْلاكْ ».
- **01-pratique 1, énoncé** : accepté. « علامَ يدلُّ... من جهةِ مصدرِ هذه الصّورة؟ » est correct et plus clair que ma version.
- **04-defi 3, clé** : acceptée. « تقريرُ إسهامِها الفعليِّ في بناءِ المتوسّطِ » est prouvée par la citation, répond à une seule demande et n'est pas la plus longue.
- **04-defi 2, a et b en miroir** : à garder. L'option a est l'erreur réelle, celle qui intervertit تصديق et تصوّر, et l'explication la nomme. Les options c et d portent deux autres erreurs plausibles, de même longueur, donc le miroir ne désigne pas la clé.

**Mes propres remplacements, relus**
- **04-defi 6** : la clé (« تتبدّلُ بالمقام ») est proche d'une phrase de l'exemple du §6 (« الموقفَ يتبدّلُ بتبدّلِ المقام »). Cet exemple porte sur la Jumhūriyya, pas sur les deux passages cités, et la clé ajoute la position de l'auteur : c'est un transfert, pas une redite.
- **Tableau du §4** : les définitions ajoutées ne donnent la clé d'aucune question. Le quiz 4 et 03-revision 2 demandent de les appliquer à des situations neuves.
- **04-defi 5** : pas de recoupement avec la nouvelle accroche du §7 (« نجحتُ بالصّبرِ »), autre phrase et autre verbe.