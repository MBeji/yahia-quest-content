# Audit philosophie, Bac Lettres : chapitres 05 à 08 (22 missions neuves)

Périmètre : 05/09-12, 06/14-19, 07/11-19, 08/10-12, soit 138 questions. Chemins relatifs à `content/philosophie-bac-lettres/`.

## Bilan

| Mesure                               | Résultat           |
| ------------------------------------ | ------------------ |
| Questions résolues à l'aveugle       | 138                |
| Divergences avec la clé du fichier   | 0                  |
| Constats BLOCKER / MAJOR / MINOR     | 2 / 25 / 4         |
| Questions à reprendre                | 30, plus un titre  |
| Clé strictement la plus longue (QCM) | 15, sous le hasard |
| Écarts entre transcription et image  | 0 relevé           |
| Sujets mal rangés                    | 0                  |

## Point à trancher : 08/12 Q2 (Heidegger)

**La phrase « لكنّ الأثر الفنّي… ينبغي أيضا أن يقول شيئا آخر » est la position rapportée, pas la thèse de l'auteur.** Trois indices dans le sujet :

1. Le paragraphe s'ouvre sur « إنّ خطأ هذا التأويل », puis « فوفقا لهذا التأويل » commande la suite : d'abord une matière façonnée, puis « autre chose » qui s'y ajoute.
2. La phrase d'après en tire la conclusion du même raisonnement : « فمع الشيء الذي تمّ تشكيله يكون ثمّة إذن شيء آخر ».
3. La thèse propre vient après la coupure et s'y oppose : la vérité n'est pas une idée « représentée » dans l'œuvre, elle y advient.

La deuxième question imprimée dit « قول الكاتب » : la phrase est bien dans son texte, mais il y expose une opinion qu'il juge fausse. **La clé `a` reste.** L'option `b` est fausse dans les deux lectures, car Heidegger refuse que l'œuvre soit un symbole. L'énoncé est à compléter (M1).

## Constats et corrections

Chaque « avant » est une sous-chaîne présente une seule fois dans le champ indiqué (contrôlé par script). Après application simulée, aucune clé touchée n'est strictement la plus longue.

### BLOCKER

**B1 — `07-akhlaq-khayr-saada/exercices/19-examen-2026-principale-m3-spinoza-raghba-wa-khayr.json`, Q5.** Deux ordres se défendent. Le texte place les deux plus grands maux en dernier (« لا سِيّما إذا كان الشرّانِ… أعظميْنِ ») : b-d-c-a suit donc le sujet, alors que la clé est b-d-a-c.

- `option a`
  - avant : ويكون هذان الشرّان معا من أعظم ما يخشاه
  - après : فتعوق هذه الخشية الثانية رغبته الأولى ولا تتركها تمضي
- `option c`
  - avant : فيعجز عن تعيين ما يريده أفضلَ له من غيره
  - après : فينتهي، وقد تعطّلت رغبته، إلى أن لا يعرف أيّ الأمرين أفضل له
- `explanation`
  - avant : ثمّ يشتدّ الأمر حين يكون الخوفان عظيمين، فتكون النتيجة عجزا عن التعيين.
  - après : ثمّ يعوق الخوف الثاني الرغبة الأولى، فتكون النتيجة عجزا عن التعيين.

**B2 — `08-fann-jamal-haqiqa/exercices/12-examen-2025-principale-m3-heidegger-taayyun-al-haqiqa.json`, Q1.** Deux réponses défendables. « أيّ تصوّر يستبعده الكاتب؟ » : Heidegger écarte aussi la conception de l'option a (copie refusée, symbole admis) et celle de l'option c (retour à l'imitation). La question doit porter sur le reproche.

- `prompt`
  - avant : أيّ تصوّر يستبعده الكاتب؟
  - après : أيّ مأخذ يأخذه الكاتب على هذا التخلّي؟
- `option a`
  - avant : أنّ الأثر نسخة عن الأشياء، أمّا اعتباره مجرّد رمز لها فمقبول
  - après : أنّه خاطئ، فالأثر في حقيقته نسخة عن شيء قائم من قبله
- `option b`
  - avant : أنّ وظيفة الأثر تمثيل شيء ما، ولو تخلّينا عن معنى النسخ
  - après : أنّه ظاهريّ، فما زال الأثر في نظرنا تمثيلا لشيء ما
- `option c`
  - avant : أنّ الأثر لا يمثّل شيئا، وقد آن أن نعود به إلى المحاكاة
  - après : أنّه متأخّر، فلو سبق زمنه لبلغنا تصوّرا سليما للأثر
- `option d`
  - avant : أنّ الأثر زينة للمتعة، لا يُسأل فيه عن شيء غير الإعجاب
  - après : أنّه ضارّ، فقد أفقد الأثر متعة يجدها الناس في التشابه
- `explanation`
  - avant : وقبول الرمز يُبقي هذا التمثيل، وليس في الجملة دعوة إلى المحاكاة ولا حديث عن الزينة.
  - après : وليس في الجملة دفاع عن المحاكاة، ولا لوم على تأخّر التخلّي عنها، ولا أسف على متعة التشابه.

### MAJOR

**M1 — `08-fann-jamal-haqiqa/exercices/12-examen-2025-principale-m3-heidegger-taayyun-al-haqiqa.json`, Q2.** Point tranché : position rapportée (voir plus haut). La clé a est bonne, mais l'énoncé coupe la phrase qui le prouve (« إنّ خطأ هذا التأويل… ») et la remplace par « وهو يصف تأويلا », qui souffle la clé.

- `prompt`
  - avant : يقول هيدغر، وهو يصف تأويلا لكينونة الأثر: « فوفقا لهذا التأويل،
  - après : يقول هيدغر: « إنّ خطأ هذا التأويل لكينونة الأثر الفني يُردّ إلى التوصيف المنحاز والمتسرّع للأثر الفنّي كشيء مُتشكّل. فوفقا لهذا التأويل،
- `prompt`
  - avant : كيف تُقرأ الجملة الثانية في موضعها؟
  - après : كيف تُقرأ الجملة الأخيرة في موضعها؟
- `explanation`
  - avant : والكاتب يعدّ هذا التوصيف منحازا متسرّعا.
  - après : والكاتب يعدّ هذا التوصيف منحازا متسرّعا. ويسمّيها سؤال الامتحان « قول الكاتب » لأنّها من نصّه، لكنّه يعرض بها رأيا يخطّئه.

**M2 — `07-akhlaq-khayr-saada/exercices/16-examen-2024-principale-m3-rousseau-raghba-wa-wahm.json`, Q6.** « تصلح لمناقشة » admet aussi l'option b : défendre la nécessité de l'illusion, c'est encore la discuter. L'énoncé doit demander une objection.

- `prompt`
  - avant : أيّ الحجج تصلح لمناقشة ضرورة الوهم؟
  - après : أيّ الحجج تعترض على ضرورة الوهم؟
- `explanation`
  - avant : تناقش الحجج المقبولة كون الوهم شرطا لا بدّ منه:
  - après : تعترض الحجج المقبولة على أن يكون الوهم شرطا لا بدّ منه:
- `explanation`
  - avant : فيؤيّد الأطروحة ولا يناقشها
  - après : فيؤيّد الأطروحة ولا يعترض عليها

**M3 — `06-dawla-siyada-muwatana/exercices/16-examen-2021-principale-m1-muqtadayat-ikrahat.json`, Q6.** Les quatre conclusions gardent les deux termes : le critère « دون أن تلغي أحد الطرفين » n'élimine rien. L'option c (sécurité) et l'option a (majorité élue) se plaident.

- `prompt`
  - avant : أيّ خاتمة تجيب عن السؤال دون أن تلغي أحد الطرفين؟
  - après : أيّ خاتمة يصمد معيارها أمام ثلاث حالات: أغلبيّة تظلم أقلّيّة، ومستبدّ يحفظ الأمن، وضريبة عادلة تُثقل صاحبها؟
- `option b`
  - avant : لا تعارض في الأصل حين يكون ما تفرضه السلطة قانونا يشارك فيه المواطن، ويقع
  - après : لا تعارض حين يكون ما تفرضه السلطة قانونا يشارك فيه المواطن ويراجعه، ويقع

**M4 — `06-dawla-siyada-muwatana/exercices/18-examen-2023-principale-m1-siyada-daminat-al-haqq.json`, Q5.** La clé prête à Fichte une interdiction de reprise par l'État que ni le cours ni la fiche (السند 22) ne portent.

- `option b`
  - avant : أنّ للفرد وجها لا تستوعبه الدولة، فلا تملك أن تستردّ وحدها ما تعاقدت معه عليه
  - après : أنّ للفرد وجها لا تستوعبه الدولة، فلا يُختزل ما له من حقّ في صفة المواطن

**M5 — `05-amal-najaa-adala/exercices/10-examen-2023-controle-m1-tafawwuq-idmihlal.json`, Q5.** Faute de langue : « اضمحلّ » est intransitif (« تُضمحلّ الإنسانيّ » n'existe pas).

- `prompt`
  - avant : على القول بأنّ النجاعة تُضمحلّ الإنسانيّ حتما.
  - après : على القول بأنّ النجاعة تُفضي حتما إلى اضمحلال الإنسانيّ.

**M5b — `05-amal-najaa-adala/exercices/10-examen-2023-controle-m1-tafawwuq-idmihlal.json`, Q3.** Même faute dans l'explication.

- `explanation`
  - avant : لما أمكن أن تضمحلّه النجاعة.
  - après : لما أمكن أن يضمحلّ بفعل النجاعة.

**M6 — `05-amal-najaa-adala/exercices/10-examen-2023-controle-m1-tafawwuq-idmihlal.json`, Q6.** Même faute dans l'option c. L'option a se défend (l'humain se gagne dans le temps libéré).

- `option a`
  - avant : تنمّي النجاعة سلطان الإنسان على الأشياء، ولا تنمّي إنسانيّته إلّا إذا قصرت ساعات الشغل حتّى يجدها كلّها خارج الورشة
  - après : تنمّي النجاعة سلطان الإنسان على الأشياء، فتنمّي إنسانيّته بالقدر نفسه، لأنّ كلّ ربح في المردود ربح في كلّ ما عداه
- `option c`
  - avant : تضمحلّ النجاعة الإنسانيّ لأنّ الآلة
  - après : تُفني النجاعة الإنسانيّ لأنّ الآلة
- `explanation`
  - avant : وطلب الإنسانيّة خارج الورشة وحدها يسلّم بأنّ العمل نفسه لا إنسانيّة فيه، فلا يبحث في أثر النجاعة داخله.
  - après : والقول بأنّ كلّ ربح في المردود ربح في الإنسانيّة يمحو الفرق الذي يقوم عليه القول.

**M7 — `05-amal-najaa-adala/exercices/12-examen-2026-principale-m2-najaa-adala-fi-an.json`, Q5.** Doublon de 03-revision Q4 (Hume, abondance : « تفقد نفعها »). Question à remplacer.

- `prompt`
  - avant : يكتب مترشّح: « متى توفّرت الوفرة المطلقة زال التعارض، لأنّ العمل يصبح ناجعا وعادلا ». أيّ ملاحظة من موقف هيوم تصحّح هذا؟
  - après : يكتب مترشّح: « يجتمع المطلبان متى صلحت نيّة من يدير العمل ». أيّ حالة تبيّن أنّ النيّة لا تكفي؟
- `option a`
  - avant : في الوفرة المطلقة تشتدّ قواعد العدالة صرامة، لأنّ كثرة الخيرات تزيد النزاع بين الناس على قسمتها
  - après : مالك يقتطع من أجور عمّاله عمدا ليزيد ربحه، فيتركون ورشته واحدا بعد آخر حتّى تتوقّف
- `option b`
  - avant : في الوفرة المطلقة يبقى العدل كما هو، لأنّ قواعده لا تتوقّف على حال الناس ومواردهم
  - après : مدير يريد الإنصاف، فينال عمّاله حقوقهم كلّها، وتفي مؤسّسته بكلّ ما وعدت به
- `option c`
  - avant : في الوفرة المطلقة تحلّ الملكيّة محلّ العدالة، فيملك كلّ فرد ما ينتجه دون منازع
  - après : صاحب مصنع لا يعنيه الإنصاف، ولا يربح شيئا لأنّ آلاته قديمة كثيرة العطب
- `option d`
  - avant : في الوفرة المطلقة تفقد قواعد العدالة نفعها، فلا يصير العمل عادلا بل لا يبقى للعدل موضوع
  - après : مديرة تريد الإنصاف، فترفع الأجور دون حساب، فتعجز عن شراء الموادّ وتغلق
- `explanation`
  - avant : قواعد العدالة عند هيوم مشروطة بحال بين الوفرة والندرة. فإذا زالت الحاجة إلى القسمة لم يبق ما يُعدل فيه، وليس هذا حلّا لاجتماع المطلبين بل خروجا من المسألة. وزيادة الصرامة أو ثبات القواعد ينافي ربطه إيّاها بالحال. والملكيّة نفسها لا حاجة إليها حيث لا ندرة.
  - après : المثال المضادّ يحتاج إلى نيّة صالحة لا يتبعها اجتماع المطلبين، وهذه حال المديرة: قصدت العدل وأسقطت المردود لأنّها لم تنظّمه. أمّا المالك الذي يقتطع عمدا وصاحب المصنع الذي لا يعنيه الإنصاف فلا نيّة صالحة عندهما تُختبر. والمدير الذي نجح في الأمرين يوافق قول المترشّح ولا ينقضه.

**M8 — `05-amal-najaa-adala/exercices/12-examen-2026-principale-m2-najaa-adala-fi-an.json`, Q6.** Étiquetée 3, la question se lit dans « هل لا يمكن » et dans les énoncés de Q1 (« القول بالتنافي ») et Q3 (« حجّة تسند التنافي »).

- `difficulty`
  - avant : 3
  - après : 1

**M9 — `05-amal-najaa-adala/exercices/09-examen-2022-controle-m2-najaa-ightirab.json`, Q3.** L'étape b donne la clé de Q1 (« جعل المردود الغاية… »).

- `option b`
  - avant : يُجعل رفع المردود الغاية الأولى لتنظيم الورشة
  - après : يُطلب من الورشة أن تُخرج أكثر ما يمكن في أقلّ وقت

**M10 — `05-amal-najaa-adala/exercices/09-examen-2022-controle-m2-najaa-ightirab.json`, Q4.** L'énoncé donne la clé de Q2 (« لزوم الاغتراب »).

- `prompt`
  - avant : يريد مترشّح أن يختبر لزوم الاغتراب مستندا إلى أرفون.
  - après : يريد مترشّح أن يناقش الجواب بالإيجاب مستندا إلى أرفون.

**M11 — `07-akhlaq-khayr-saada/exercices/14-examen-2021-controle-m1-zuhd-wa-ladha.json`, Q4.** L'énoncé donne la clé de Q1 (« لا يكفي وحده »).

- `prompt`
  - avant : لإبطال «الشرط»، ولا تقف عند بيان أنّ الزهد غير كاف؟
  - après : لإبطال القول بأنّ الزهد «شرط إمكان»؟

**M12 — `07-akhlaq-khayr-saada/exercices/18-examen-2025-controle-m2-ishbaa-am-iraad.json`, Q5.** L'option b répète la clé de Q2 (désir sans fin).

- `option b`
  - avant : الرغبات لا تنتهي، فيستحيل على المرء أن يشبعها جميعا
  - après : من ترك المطالب الزائدة استراح من القلق على فقدها
- `explanation`
  - avant : أمّا لا نهاية الرغبات وخروج كثير منها عن قدرتنا
  - après : أمّا الراحة من القلق على المطالب الزائدة وخروج كثير من الرغبات عن قدرتنا

**M12b — `07-akhlaq-khayr-saada/exercices/18-examen-2025-controle-m2-ishbaa-am-iraad.json`, Q3.** L'option c répète la même clé de Q2.

- `option c`
  - avant : شابّ نال ما اشتهى مرّة بعد مرّة، ووجد نفسه يشتهي غيره بلا نهاية
  - après : شابّ نال كلّ ما اشتهى في سنة واحدة، ولم يجد الراحة التي انتظرها
- `explanation`
  - avant : ومن لم ينته اشتهاؤه مع الإشباع تسند شطره الأوّل.
  - après : ومن نال ما اشتهى ولم يسترح تسند حالته شطره الأوّل.

**M12c — `07-akhlaq-khayr-saada/exercices/18-examen-2025-controle-m2-ishbaa-am-iraad.json`, Q2.** « لما بقي سبب » est faux : Q5 d donne un autre motif de refus (ce qui ne dépend pas de nous).

- `prompt`
  - avant : ما الضمنيّة التي لو سقطت لما بقي سبب لرفض الإشباع؟
  - après : أيّ ضمنيّة تسند رفض الإشباع في هذا القول؟
- `explanation`
  - avant : فلا يُرفض إلاّ إذا افترضنا أنّه لا يبلغ نهاية.
  - après : فافتراض أنّه لا يبلغ نهاية يسند رفضه.

**M13 — `07-akhlaq-khayr-saada/exercices/17-examen-2024-controle-m2-mughalabat-al-alam.json`, Q4.** Doublon du quiz Q8 : même clé, mot pour mot (« الحزم اليقظ وثبات النفس »). Question à remplacer.

- `prompt`
  - avant : مريضة تبذل وسعها في العلاج، وتستعدّ لنتيجة لا تملكها. أيّ وصف لموقفها يوافق ما يطلبه أبيكتات؟
  - après : يعترض أحدهم: «من يصارع ألمه يبقى فكره مشدودا إليه، فلا يجد وقتا ليسعد». ما الذي يصيبه هذا الاعتراض؟
- `option a`
  - avant : تقف من مرضها موقف اللامبالاة، ما دام مآله لا يتوقّف عليها
  - après : نتيجة الصراع: يرى أنّ الألم لا يزول أبدا مهما بذل المرء
- `option b`
  - avant : تجمع بين الحزم اليقظ في ما تفعل وثبات النفس أمام ما يحصل
  - après : الصراع نفسه: يرى أنّه قد يأخذ من العيش ما أُريد به حفظه
- `option c`
  - avant : ترهن طمأنينتها كلّها بالشفاء، فإن لم يحصل سقط كلّ ما عندها
  - après : قيمة السعادة: يرى أنّها لا تستحقّ أن يتعب المرء في طلبها
- `option d`
  - avant : تترك العلاج وتنتظر، لأنّ ما يأتي من خارجنا لا يُدفع بفعل
  - après : معنى الألم: يرى أنّه لا يصيب غير الجسد ولا يبلغ النفس
- `explanation`
  - avant : يجمع أبيكتات بين العناية بما نفعله والهدوء تجاه ما ليس بأيدينا. أمّا اللامبالاة فيرفضها صراحة، وربط الطمأنينة بالنتيجة يسلّمها إلى ما لا تملكه، وترك الفعل يخلط بين ما لا يتوقّف علينا وما نقدر أن نبذله.
  - après : لا ينكر المعترض أنّ الألم قد يُغلب، بل ينبّه إلى ثمن الانشغال به: قد يصير الصراع شغل الحياة كلّه. ولم يقل إنّ الألم لا يزول، ولم يحطّ من قيمة السعادة، فهو يأسف على ضياعها، ولم يحصر الألم في الجسد.

**M14 — `08-fann-jamal-haqiqa/exercices/10-examen-2020-controle-m1-tahrir-min-al-sulta.json`, Q5.** Doublon de 02-boss Q6 : même clé (« في كلّ فنّ جميل عنصر آليّ »). Question à remplacer.

- `prompt`
  - avant : كتب تلميذ: «الفنّان عبقريّ، والعبقريّ لا يخضع لأيّ سلطة، فالفنّ حرّيّة مطلقة». بمَ يُردّ عليه من كانط؟
  - après : كتب تلميذ: «الفنّ يحرّر نظرتنا من العادة، فهو إذن يحرّرنا من كلّ سلطة». أين الخلل؟
- `option a`
  - avant : العبقريّة وهم، فالأثر ثمرة مسوّدات كثيرة وعمل متراكم لا غير
  - après : عدّ التحرّر من العادة أمرا حسنا، وهو يوقع الناس في الفوضى
- `option b`
  - avant : العبقريّ أكثر الناس خضوعا، فهو ينسخ النماذج السابقة كما وردت إليه
  - après : خلط بين الفنّان الذي يبدع الأثر والجمهور الذي يكتفي بالنظر
- `option c`
  - avant : الفنّ حرفة للارتزاق، فسلطة السوق هي التي تحكم كلّ ما ينتجه
  - après : نسب إلى العادة سلطة على النظر، وهي لا تؤثّر في ما نراه أبدا
- `option d`
  - avant : في كلّ فنّ جميل عنصر آليّ يُتعلَّم، فالعبقريّة لا تعني غياب القاعدة
  - après : عمّم ما يصحّ على سلطة واحدة على السلط كلّها دون دليل
- `explanation`
  - avant : كانط يجعل العبقريّة استعدادا يعطي القاعدة، ويشترط معه تعلّما وقواعد، ويصف من يتحرّر من كلّ قاعدة ليظهر عبقريّته بأنّه سطحيّ. أمّا ردّ العبقريّة إلى وهم فموقف نيتشه، والنسخ ينفيه كانط عن العبقريّ، والفنّ عنده غير حرفة الارتزاق.
  - après : مقدّمته مقبولة، لكنّ نتيجتها أوسع منها: من تحرّر من عادة قد يبقى خاضعا لسلطة أخرى، ولفظ «كلّ» في الموضوع هو ما ينبغي فحصه. ولم يتكلّم التلميذ عن الفنّان والجمهور، وليس في قوله ما يدعو إلى الفوضى، وتأثير العادة في النظر أمر يسلّم به الدرس.

**M15 — `08-fann-jamal-haqiqa/exercices/11-examen-2023-principale-m2-haqiqa-wa-ibdaa.json`, Q4.** Doublon d'exemple avec 05-examen-2010 Q4 (peintre novateur qui montre la ville).

- `option b`
  - avant : رسّام يجدّد في تشكيله، فيُظهر من وجع المدينة ما لم تُظهره الصور
  - après : روائيّ يبتكر شكلا للسرد، فيُظهر من الوحدة ما لم يُقل قبله
- `explanation`
  - avant : وذلك حال الرسّام المجدّد.
  - après : وذلك حال الروائيّ المبتكر.

**M16 — `08-fann-jamal-haqiqa/exercices/11-examen-2023-principale-m2-haqiqa-wa-ibdaa.json`, Q3.** L'étape a donne la clé de Q5 (« ينحلّ » l'opposition).

- `option a`
  - avant : ثمّ أسأل: ألا يوجد للحقيقة معنى آخر يسقط معه التعارض؟
  - après : ثمّ أسأل: أليس للحقيقة معنى آخر غير الذي انطلقت منه؟

**M17 — `07-akhlaq-khayr-saada/exercices/13-examen-2020-controle-m2-aql-wa-saada.json`, Q6.** Étiquetée 3, mais la clé (Popper) est la seule option sans bonheur ni plaisir : repérage d'un mot.

- `difficulty`
  - avant : 3
  - après : 1

**M18 — `07-akhlaq-khayr-saada/exercices/11-examen-2017-controle-m2-khayr-yughni.json`, Q6.** Distracteurs c et d hors de l'axe : la clé se trouve par élimination (règle dure 3).

- `option c`
  - avant : أتُلزم الدولةُ الأغنياء بالعطاء، أم تتركه لاختيار كلّ منهم؟
  - après : أتكون السعادة من ثمار الحظّ، أم من ثمار ما يبذله المرء؟
- `option d`
  - avant : أيكون الطفل أقرب إلى السعادة لأنّه يجهل معنى الواجب؟
  - après : أيسعد الإنسان بكثرة ما يملك، أم بقلّة ما يطلب؟
- `explanation`
  - avant : أمّا أصل معرفة الخير، وسياسة العطاء، وسعادة الطفل فأسئلة
  - après : أمّا أصل معرفة الخير، ونصيب الحظّ من السعادة، وصلتها بما نملك فأسئلة

**M19 — `07-akhlaq-khayr-saada/exercices/12-examen-2018-controle-m1-fadil-shaqi.json`, Q6.** Trois distracteurs hors sujet (État, langue, savant) : élimination immédiate.

- `option a`
  - avant : ما تربحه الدولة من المواطنين: أتفضّل طاعتهم لها أم وفرة إنتاجهم ومالهم؟
  - après : ما تعرفه الأخلاق عن الخير: أتستمدّه من العقل أم من الإحساس والضمير؟
- `option b`
  - avant : ما يميّز المجتمعات بعضها من بعض: أهو اختلاف اللغة أم العادات؟
  - après : ما تعد به السعادة طالبيها: أتدوم لهم أم تمرّ بهم لحظات عابرة؟
- `option d`
  - avant : ما يجنيه العلم من الأخلاق: أيحتاج العالِم إلى قيم أم إلى أدوات؟
  - après : ما تفرضه العادات على الفرد: أيتّبعها أم يستقلّ بحكمه عنها؟
- `explanation`
  - avant : أمّا طاعة المواطنين وإنتاجهم، واختلاف المجتمعات، وحاجة العالِم إلى القيم فرهانات مواضيع أخرى
  - après : أمّا أصل معرفة الخير، ودوام السعادة، واتّباع العادات فرهانات مواضيع أخرى

**M20 — `08-fann-jamal-haqiqa/exercices/11-examen-2023-principale-m2-haqiqa-wa-ibdaa.json`, Q6.** Distracteurs absurdes (précision des sciences, prix des tableaux).

- `option a`
  - avant : أن تفقد العلوم دقّتها، لأنّ العلماء سيقلّدون أهل الفنّ
  - après : أن يُمنع الفنّان من تصوير الطبيعة، فلا يبقى له غير الخيال
- `option b`
  - avant : أن يعجز الناس عن التمييز بين المرسوم والمصوَّر بالآلة
  - après : أن يتساوى الناس في الذوق، فلا يبقى للنقد الفنّيّ عمل
- `option d`
  - avant : أن ترتفع أثمان اللوحات القديمة على حساب الحديثة منها
  - après : أن تزول متعة الناس بالآثار التي ألفوها منذ زمن طويل
- `explanation`
  - avant : أمّا دقّة العلوم، وتمييز الرسم من التصوير، وأسعار اللوحات فلا تتوقّف على هذا القول.
  - après : أمّا منع تصوير الطبيعة، وتساوي الأذواق، وزوال المتعة بالقديم فلا يلزم شيء منها عن هذا القول.

**M21 — `08-fann-jamal-haqiqa/exercices/12-examen-2025-principale-m3-heidegger-taayyun-al-haqiqa.json`, Q7.** Distracteurs absurdes (salaire, musée, pierre ou bois).

- `option a`
  - avant : منزلة الفنّان: أيتقاضى أجرا على عمله، أم يقدّمه للناس بلا مقابل؟
  - après : منزلة الفنّان: أيبدع بموهبة وُلد بها، أم بعمل طويل تدرّب عليه؟
- `option b`
  - avant : منزلة المتحف: أيفتح أبوابه للعموم، أم يقتصر على أهل الاختصاص؟
  - après : منزلة المتلقّي: أيكفيه ذوقه ليحكم، أم يلزمه أن يتعلّم الحكم؟
- `option c`
  - avant : منزلة المادّة: أيدوم الحجر أكثر من الخشب، أم يفنى قبله بزمن؟
  - après : منزلة الجميل: أيوجد في الطبيعة أوّلا، أم لا يوجد إلاّ في ما نصنعه؟
- `explanation`
  - avant : أمّا أجر الفنّان، وسياسة المتاحف، ودوام المواد فلا تتوقّف على الجواب.
  - après : أمّا أصل الإبداع، وشروط الذوق، وموضع الجمال فلا تتوقّف على الجواب.

**M22 — `07-akhlaq-khayr-saada/exercices/19-examen-2026-principale-m3-spinoza-raghba-wa-khayr.json`, titre.** Le titre donne la clé de Q2 et oriente Q3 (le désir précède le jugement).

- `title`
  - avant : سبينوزا: الرغبة أصل الحكم بالخير
  - après : سبينوزا: الخير والرغبة والخشية

### MINOR

**m1 — `07-akhlaq-khayr-saada/exercices/15-examen-2022-principale-m1-rafah-wa-ghaya-mujarrada.json`, Q5.** « التسوية بين الخطرين » souffle la clé de Q1.

- `prompt`
  - avant : أيّ اعتراض وجيه على التسوية بين الخطرين؟
  - après : أيّ اعتراض وجيه على هذا الحكم؟

**m2 — `05-amal-najaa-adala/exercices/12-examen-2026-principale-m2-najaa-adala-fi-an.json`, Q2.** Une retenue proportionnelle au retard peut passer pour juste : rendre l'injustice nette.

- `option l1`
  - avant : وتقتطع من أجور عمّالها كلّما تأخّروا دقيقة
  - après : وتقتطع أجر يوم كامل ممّن تأخّر دقيقة

**m3 — `06-dawla-siyada-muwatana/exercices/15-examen-2020-principale-m3-muller-dimuqratiyya.json`, Q5.** L'option d rappelle la clé de Q3 et sa fin n'est pas claire.

- `option d`
  - avant : ولو كانت الانتخابات وحدها موضع رأيه
  - après : وقد احترموا كلّ إجراءات التصويت

**m4 — `06-dawla-siyada-muwatana/exercices/18-examen-2023-principale-m1-siyada-daminat-al-haqq.json`, Q4.** Même cas que 08-examen-2013 Q4 (confiscation sans jugement).

- `option b`
  - avant : مجلس يصادر باسم القانون أرض قرية بلا محاكمة ولا تعويض، وينفّذ قراره دون عائق
  - après : حكومة تغلق مدارس جهة عقابا لأهلها على تصويتهم، وتنفّذ قرارها دون عائق
- `explanation`
  - avant : وهما في سجن الرأي والمصادرة.
  - après : وهما في سجن صاحب الرأي وعقاب الناخبين.

## Réserves sans correction demandée

- 05/09 Q6, 05/10 Q6, 05/11 Q2 et Q6, 07/11 Q2 et Q6 : leurs options reprennent le vocabulaire du sujet et aident un peu à une question de niveau 1 ou 2 de la même mission. Une conclusion ne peut guère s'en passer.
- 06/19 Q6 et Q7 rappellent que l'État « produit la société », ce que dit déjà le passage cité en Q5.
- 07/13 Q5 est proche de 04-defi Q3 (Descartes, pas de regret), mais part d'un cas neuf. 05/12 Q1 est proche de 07-examen-2015 Q5.
- 07/19 Q7 ne redonne pas la définition de Spinoza : l'ajouter livrerait la clé de Q1. La question reste soluble par Kant seul.

## Méthode et limites

- Clés et explications retirées par script, réponses fixées, puis comparaison.
- Citations des énoncés comparées par script au sujet de la session : toutes exactes. Les 12 chaînes absentes du sujet sont des phrases d'élève, des formules abrégées et la thèse d'Éric Weil, présente dans le cours.
- Transcriptions comparées à l'œil avec les images, textes agrandis 1,8 fois, pour les 22 sujets du lot seulement.
- Thèses vérifiées dans le cours et, pour Arvon, Kawakibi, Foucault et Fichte, dans la fiche.
- Fuites entre sujets d'une même session : recherche par suites de trois mots, rien de significatif. Ce contrôle ne voit pas une fuite par synonymes.
- Non fait : rendu Chromium, et passage des gates sur les textes corrigés.

## Réponses à l'aveugle (identiques aux clés)

| Mission | Réponses, de Q1 à la dernière             |
| ------- | ----------------------------------------- |
| 05/9    | c · a · bdac · d · b · c                  |
| 05/10   | b · l1r2 l2r4 l3r1 l4r3 · d · a · ab · b  |
| 05/11   | d · a · ab · c · b · c                    |
| 05/12   | b · l1r3 l2r4 l3r1 l4r2 · c · a · d · b   |
| 06/14   | c · a · cbda · d · ab · b                 |
| 06/15   | b · a · c · d · b · ab · a                |
| 06/16   | d · b · l1r3 l2r1 l3r4 l4r2 · a · c · b   |
| 06/17   | c · a · d · b · ab · c · a                |
| 06/18   | a · c · bdac · ab · b · d                 |
| 06/19   | b · d · a · c · b · ab · d                |
| 07/11   | b · c · l1r2 l2r4 l3r1 l4r3 · d · a · b   |
| 07/12   | c · a · d · ace · b · c                   |
| 07/13   | a · d · bdac · b · c · d                  |
| 07/14   | b · l1r3 l2r4 l3r2 l4r1 · a · d · ac · c  |
| 07/15   | b · a · d · cadb · c · a                  |
| 07/16   | b · d · a · c · b · ace · d               |
| 07/17   | c · ace · a · b · l1r2 l2r4 l3r1 l4r3 · d |
| 07/18   | c · a · d · l1r3 l2r1 l3r4 l4r2 · ace · b |
| 07/19   | b · d · a · c · bdac · b · d              |
| 08/10   | b · l1r3 l2r4 l3r2 l4r1 · a · c · d · ace |
| 08/11   | c · a · bdac · b · d · c                  |
| 08/12   | b · a · c · d · ace · b · d               |

## Seconde lecture

Chaque question réécrite a été relue en entier (énoncé, options, clé, explication) dans son état actuel. Citations comparées par script aux sujets : aucune ne s'écarte de la transcription.

**Confirmés sans changement** : tous les points corrigés sauf les trois ci-dessous, dont 07/19 Q5, 08/12 Q1 et Q2, 05/10 Q6, et les trois questions neuves (05/12 Q5, 07/17 Q4, 08/10 Q5), sans doublon relevé dans leur chapitre.

**Repris** :

- 06/16 Q6, option b (clé) : le critère « participer et réviser » ne réglait pas le premier cas, une minorité lésée ayant pu voter.
  - avant : قانونا يشارك فيه المواطن ويراجعه، ويقع حين تفرض ما لا سبيل إلى مساءلته
  - après : قانونا يشارك فيه المواطن ويصون حقّ كلّ فرد، ويقع حين يغيب أحد الأمرين
  - explication, avant : أهو ممّا يشارك فيه المواطن ويسائله أم لا
  - explication, après : أهو قانون يشارك فيه المواطن ويصون حقّ كلّ فرد أم لا
- 07/16 Q6, énoncé : avec « تعترض » seul, l'option d (le bonheur par la possession) s'oppose aussi à la nécessité de l'illusion ; seule son attribution à l'auteur est fausse.
  - avant : أيّ الحجج تعترض على ضرورة الوهم؟
  - après : أيّ الحجج تعترض على ضرورة الوهم دون تحريف النصّ؟
- 06/18 Q5, explication : elle gardait la thèse que M4 retirait à Fichte.
  - avant : وبذلك يظهر حدّ لا تتخطّاه السيادة وحدها.
  - après : وبذلك يظهر من الفرد ما لا تستوعبه السيادة.
