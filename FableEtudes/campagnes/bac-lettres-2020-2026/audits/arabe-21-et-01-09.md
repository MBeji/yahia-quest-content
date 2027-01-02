# Audit arabe, Bac Lettres : chapitre 21 en entier, 17 missions neuves des chapitres 01 à 09

Périmètre : `21-tahrir-waraqat-al-imtihan` (cours, résumé, quiz, 4 exercices) et les missions 01/13-16, 02/07, 03/08-11, 04/07, 06/08, 07/08-10, 08/08, 09/10-11. Chemins relatifs à `content/arabic-bac-lettres/`.

## Bilan

| Mesure                                  | Résultat |
| --------------------------------------- | -------- |
| Questions résolues avant de voir la clé | 135      |
| Concordances avec la clé                | 133      |
| Divergences                             | 2 (06/08 Q3, 21/03 Q6) |
| Constats B / M / m                      | 2 / 10 / 11 |
| Clé à changer                           | 0        |
| Option à ajouter ou à retirer           | 0        |
| Clé strictement la plus longue (QCM)    | 0        |
| Clé strictement la plus courte (QCM)    | 9, écarts faibles |
| Citation absente des sources            | 0 ; 2 attributions fausses (B-1, B-2) |

**Verdict : livrable après B-1, B-2 et les 10 M.** Les m sont conseillés.

**Méthode et limites.** Pour 01/13 Q1 à Q5, j'ai vu le JSON brut avant de répondre : ces cinq réponses ne sont pas strictement aveugles. Les citations ont été confrontées aux transcriptions des sujets, à la fiche et aux cours, pas aux images. Ni rendu dans l'application, ni gates du moteur. Chaque « avant » est présent une seule fois dans son fichier ; les 48 remplacements ont été appliqués à une copie : JSON valide, clés inchangées, aucune clé strictement la plus longue.

## Points à trancher

1. **12/04-defi Q5 et 21/04-defi Q6 : pas un doublon.** La première juge une présentation de sujet tronquée (2018, principale) ; la seconde juge un plan par éléments (2020, principale). Seul le moule « مقبولة / مرفوضة » est commun. La voisine réelle de 21/04 Q6 est 12/04 **Q3** (mettre en ordre la même façon de bâtir le plan) : même savoir, tâche différente. À garder.
2. **01/16 Q3 : non, l'énoncé ne suffit pas.** Le vers ne dit pas la défaite ; on n'arrive à b que par élimination. Correctif : M-2.
3. **01/16 et le modèle du cours 21 : une clé est donnée**, celle de Q1 (rôle de la « فاء »). Correctif : M-1. Les autres clés de la mission n'y sont pas : le modèle annonce l'idée « قيم علت بلا نصر » sans le vers attendu en Q3, et ses vers servent de leurres en Q3 et Q6.
4. **Fuites entre missions d'une même session : aucune** entre les 17 missions et celles des chapitres 10 à 16 (sessions 2020 à 2026). Les fuites trouvées sont internes à une mission (M-5, M-8, M-9, M-10) ou viennent du chapitre 21 (M-1, m-10, m-11).

## Constats et corrections

### B-1 · `01-hamasa-madkhal/exercices/15-examen-2025-controle-m1-al-aduww.json` · Q2

L'option a attribue à Abu Tammam un vers d'Ibn Hani (النصّ 15 de la fiche, cours 04 l. 259). C'est aussi la seule option attribuée, donc un indice : les quatre vers reçoivent leur poète. Clé inchangée (d).

- avant : `ضاعَ أو دِينٍ عَفا؟ » (أبو تمّام)`
- après : `ضاعَ أو دِينٍ عَفا؟ » (ابن هانئ الأندلسيّ)`
- avant : `كما أَثْرَى من العَدَم »`
- après : `كما أَثْرَى من العَدَم » (المتنبّي)`
- avant : `وَتَسْلَمُ في مَسالِكِها الحَجيجُ »`
- après : `وَتَسْلَمُ في مَسالِكِها الحَجيجُ » (المتنبّي)`
- avant : `الحُدّاثَ إلاّ التَّراجِمُ »`
- après : `الحُدّاثَ إلاّ التَّراجِمُ » (المتنبّي)`

### B-2 · `09-tawhidi-marifa-lugha/exercices/10-examen-2023-principale-m1-al-multazim.json` · Q4

L'énoncé demande un témoin d'al-Tawhidi et l'option c cite Ibn Hani (« يا وَيْلَكُمْ », النصّ 15). De plus les gloses des leurres (« لا أثر فيها للحجّة ») désignent la clé. Citation de remplacement : النصّ 8 de la fiche, l. 4481. L'énoncé précisé rend la clé démontrable par la construction de la phrase. Clé inchangée (d).

- avant : `أيّ شاهد يبيّن أنّ العقل صاغ الكتابة أيضا، لا التفكير وحده؟`
- après : `أيّ شاهد يبيّن أنّ العقل صاغ الكتابة أيضا، فجاء ترتيب الجملة على ترتيب الفكرة؟`
- avant : `« واعْلَمْ أنَّ العامَّةَ » (نصيحة لا أثر فيها للحجّة)`
- après : `« واعْلَمْ أنَّ العامَّةَ » (أمر ينبّه السامع إلى ما سيقال)`
- avant : `« يا وَيْلَكُمْ » (نداء يثير الانفعال ويهزّ النفس)`
- après : `« وسمِعْتُ البَصْرِيَّ يقولُ » (إسناد الكلام إلى قائله)`
- avant : `لَيْسَتْ مِنَ الشّريعةِ في شيْءٍ » (توازن وتقسيم)`
- après : `لَيْسَتْ مِنَ الشّريعةِ في شيْءٍ » (إثبات فاستدراك)`

### M-1 · `21-tahrir-waraqat-al-imtihan/cours.md` · cours, « خطّة موضوعنا على المسودّة », point 2

Le modèle donne en substance la clé d de la mission 01/16 Q1, qui porte sur le même sujet (2026, principale, n° 1). Le correctif garde la démarche et laisse la réponse à l'élève.

- avant : `الفاء في « فَسجَّلَ » تجعل التسجيل والإعلاء نتيجة للتصوير. _يُبحث عن: رابط مسمّى._`
- après : `أضع خطّا تحت الفاء في « فَسجَّلَ »، وأكتب أمامها: ماذا رُتّب على ماذا؟ _يُبحث عن: رابط مسمّى ومشروح._`

### M-2 · `01-hamasa-madkhal/exercices/16-examen-2026-principale-m1-tasjil-i3la2.json` · Q3

Point à trancher : **l'énoncé ne suffit pas**. Le vers b dit seulement qu'un moment difficile ne déshonore pas le prince ; la défaite de خرشنة n'est connue que par le manuel (تمهيد, p. 65). La clé b est juste, mais on ne l'atteint que par élimination. Le correctif met la situation dans l'énoncé. Clé inchangée (b).

- avant : `تريد أن تناقش الاقتصار على « انْتصارَاتِ الأبْطَالِ ». أيّ بيت يمدح بطلا في يوم لم يتمّ له فيه نصر؟`
- après : `تريد أن تناقش الاقتصار على « انْتصارَاتِ الأبْطَالِ ». انتهت معركة خرشنة بهزيمة جيش سيف الدولة، ثمّ مدحه المتنبّي. أيّ بيت يناسب هذا المقام؟`
- avant : `يبرّئ البيت ممدوحه من يوم عجز فيه غيره. والأبيات الأخرى تحتفي بظفر.`
- après : `ينفي البيت أن تعيب الممدوحَ ساعةٌ صعبة ثبت فيها وعجز غيره: هذا مدح بعد هزيمة. والأبيات الأخرى تحتفي بظفر.`

### M-3 · `06-jahiz-aql-hijaj/exercices/08-examen-2020-controle-m3-al-hakim.json` · Q3

Ma réponse à l'aveugle diffère de la clé (c e d a b contre c e a d b). Le texte coordonne par « و » la pente vers le mal et la peur : l'ordre a/d ne se démontre pas. Le correctif fait dépendre d de a. Clé inchangée. L'énoncé annonce aussi « يقول... : رتّب » sans rien citer.

- avant : `يقول الجاحظ في مسألة الحكم: رتّب حلقات استدلاله،`
- après : `يستدلّ الجاحظ على أنّ الحكم لا يتولّاه أكثر من واحد. رتّب حلقات استدلاله،`
- avant : `فيشتدّ الخوف عليهم ويقربون من المفسد`
- après : `فيجعلهم هذا الميل أقرب إلى المفسد، فيُخاف عليهم`

### M-4 · `21-tahrir-waraqat-al-imtihan/exercices/03-revision.json` · Q6

Ma réponse à l'aveugle diffère de la clé (a c e contre a c). Dans e, « الشاعر » et « القائد » sont deux masculins singuliers : seul le sens écarte le poète, alors que l'explication fonde la règle sur la forme. Clé inchangée (a, c).

- avant : `مدح الشاعر القائد حين اتّسع ملكه.`
- après : `مدحت الشاعرة القائد حين اتّسع ملكه.`
- avant : `أمّا التأنيث والجمع فيرفعان اللبس، والملك لا يكون إلّا للقائد. والحلّ`
- après : `أمّا التأنيث والجمع فيرفعان اللبس. والحلّ`

### M-5 · `03-hamasa-mutanabbi/exercices/09-examen-2021-controle-m3-abu-al-ashair.json` · Q6

La question juge « باقي القصيدة », que l'élève n'a pas : d et l'exclusion de b, c ne se prouvent pas. L'option e reprend aussi la bonne réponse r1 de Q4 (« قبل أن يلتقي »). Le correctif ajoute deux vers du sujet (2021-controle) et limite le jugement à ce qui est cité. Clé inchangée (a, d, e).

- avant : ` يَقْـ ◆ ـدِرُ أَمْرٌ لَهُ عَلى إِقْلاقِ » ومدحه ومدح قومه في باقي القصيدة. أيّ الملاحظات تصدق في الحكم بأنّ هذه المدحيّة نموذج لقصيدة الحماسة عند المتنبّي؟`
- après : ` يَقْـ ◆ ـدِرُ أَمْرٌ لَهُ عَلى إِقْلاقِ »\n« هَمُّهُ في ذَوي الأَسِنَّةِ لا فيـ ◆ ـها وَأَطرافُها لَهُ كالنِّطاقِ »\nثمّ قال في قومه:\n« وَإِذا أَشْفَقَ الفَوارِسُ مِنْ وَقْـ ◆ ـعِ القَنا أَشْفَقُوا مِنَ الإِشْفاقِ »\n(ذوو الأسنّة: حملة الرماح، النطاق: الحزام، أشفق: خاف)\nأيّ الملاحظات تصدق على هذه الأبيات؟`
- avant : `البطل يجمع إلى الضرب والطعن رأيا وحلما`
- après : `البطل يجمع إلى الإقدام رأيا وحلما`
- avant : `المدح يشمل الفرد وعشيرته وما تعوّدت عليه من البأس`
- après : `المدح يشمل الفرد وقومه في مواجهة الخطر`
- avant : `الصور تبالغ في أثر الفعل الحربيّ حتّى يسبق اللقاء`
- après : `الصورة تبالغ فتجعل الرماح حول البطل كالحزام`
- avant : `القصيدة تبني صورة بطل وقوم بقيم وصور. ولا نجد فيها وقعة مسمّاة ولا قائدا للعدوّ.`
- après : `للبطل رأي وحلم، والرماح حوله كالنطاق، وقومه يخافون الخوف نفسه. ولا نجد في الأبيات وقعة مسمّاة ولا قائدا للعدوّ.`

### M-6 · `03-hamasa-mutanabbi/exercices/11-examen-2023-principale-m3-risalat-al-khudu3.json` · Q3

Le premier maillon de la clé (المكاتبة) n'est dans aucun des vers cités, et les vers sont donnés dans l'ordre de la réponse. Le correctif ajoute le vers 3 du sujet (2023-principale), mélange les vers et le dit. Les options b et d perdent « ثمّ », qui trahissait leur place. Clé inchangée (a c b d).

- avant : `طالبا الأمان: أبيات تصف وصول رسالة الأمان:\n« وَقَد سارَ في مَسْراكَ مِنها رَسولُهُ ◆ فَما سارَ إِلّا فَوقَ هامٍ مُفَلَّقِ »\n« فلمّا دنا أخفى عليه مكانَه ◆ شُعاعُ الحديدِ البارق المتألّق »\n« وأقبل يمشي في البساط فما درى ◆ إلى البحر يمشي، أم إلى البدر يرتقي »\nرتّب أطوار ما جرى.`
- après : `طالبا الأمان. هذه أبيات منها، لم تُذكر بترتيبها:\n« وأقبل يمشي في البساط فما درى ◆ إلى البحر يمشي، أم إلى البدر يرتقي »\n« وَقَد سارَ في مَسْراكَ مِنها رَسولُهُ ◆ فَما سارَ إِلّا فَوقَ هامٍ مُفَلَّقِ »\n« وَكاتَبَ مِن أَرضٍ بَعيدٍ مَرامُها ◆ قَريبٍ عَلى خَيلٍ حَوالَيْكَ سُبَّقِ »\n« فلمّا دنا أخفى عليه مكانَه ◆ شُعاعُ الحديدِ البارق المتألّق »\n(هام: رؤوس، مرامها: بلوغها)\nرتّب أطوار ما جرى.`
- avant : `يخلّي ملك الروم رماحه ويلجأ إلى المكاتبة`
- après : `يكاتب ملك الروم سيف الدولة من أرضه البعيدة`
- avant : `ثمّ يقترب فيحجب عنه بريق الحديد موضع الممدوح`
- après : `يقترب الرسول فيحجب عنه بريق الحديد موضع الممدوح`
- avant : `يسلك رسوله طريقا تملؤه رؤوس القتلى`
- après : `يسلك الرسول طريقا تملؤه رؤوس القتلى`
- avant : `ثمّ يبلغ المجلس فيمشي على البساط حائرا`
- après : `يبلغ الرسول المجلس فيمشي على البساط حائرا`
- avant : `التسلسل: قرار المكاتبة، فمسير`
- après : `التسلسل: الكتابة من بعيد، فمسير`

### M-7 · `04-hamasa-ibn-hani/exercices/07-examen-2020-principale-m3-al-muizz.json` · Q3

Sept mots rares décident de l'appariement ; le sujet imprimé les explique (2020-principale, شرح المفردات), la question ne le fait pas. Le deux-points avant la consigne est aussi corrigé. Clé inchangée.

- avant : `بعد انتصاره على الروم: صِلْ كلّ بيت بما يثبته للممدوح من فعل حربيّ.`
- après : `بعد انتصاره على الروم. صِلْ كلّ بيت بما يثبته للممدوح من فعل حربيّ.\n(العوالي: الرماح، البطارق والدماسق: قوّاد جيش الروم، الوريد: عرق في العنق، الهبرزيّ: الأسد، المنعفر: المتمرّغ في التراب، الجاثليق: السيّد، المصفود: المقيّد)`

### M-8 · `02-hamasa-abu-tammam/exercices/07-examen-2024-controle-m3-ijmal-tafsil.json` · Q6

La question reprend le vers des hyènes de Q2 et son option d (« إقدام الممدوح واضطراب خصومه ») donne la réponse de Q4. Le correctif prend le vers 11 du sujet (2024-controle) et reformule d. Clé inchangée (c, d, e, f).

- avant : `هذه الأبيات؟\n« أَضحَكتَ مِنهُم ضِباعَ القاعِ ضاحِيَةً ◆ بَعدَ العُبوسِ وأَبكَيتَ العُيونَ دَمَا »\n`
- après : `هذه الأبيات؟\n« تَرَكتَهُمْ جَزَرًا في يَومِ مَعرَكَةٍ ◆ أَقْمَرْتَ فيها وَكانَتْ فِيهِمُ ظُلَمَا » (جزرا: قطعا من اللحم)\n`
- avant : `المقابلة بين إقدام الممدوح واضطراب خصومه`
- après : `استعمال فعل المشي للطرفين في معنيين متقابلين`
- avant : `الضباع والقلوب المضطربة والسيف والحرمات تمثّل المبالغة والإسناد والمقابلة وتعليل القتال.`
- après : `« جَزَرًا » مبالغة، و« مَشَتْ » للقلوب و« تَمشي » للممدوح تقابل، و« تَرَكتَهُمْ » خطاب، و« جَزاءَ » تعليل.`

### M-9 · `08-tawhidi-siyasa-mujtamaa/exercices/08-examen-2025-controle-m3-mufadala-arab-ajam.json` · Q6

L'option d dit la réponse de Q3 (l'argument par ses conséquences). Le correctif cite une autre marque du même texte (2025-controle). Clé inchangée (a, c, d).

- avant : `يختبر مقياس الخصم بلوازمه فيكشف فساده`
- après : `يعلن نتيجة ما سبق: « فقَدْ بانَ الآن »`
- avant : `العقل معيار، والتقسيم أداة، وكشف اللوازم دحض.`
- après : `العقل معيار، والتقسيم أداة، و« فقَدْ بانَ » تعلن نتيجة لا انطباعا.`

### M-10 · `07-jahiz-shakk-tajriba/exercices/09-examen-2022-principale-m1-jam-naql.json` · Q5

Les options a et d répètent r2 et r1 de Q3 : chaque question confirme l'autre. Clé inchangée (a, b, d, e).

- avant : `يمتحن الخبر بالمعاينة أو التجربة`
- après : `يعود إلى الشيء نفسه لينظر فيه قبل أن يقبل القول`
- avant : `يفرز ما شهده بنفسه عمّا بلغه عن غيره`
- après : `يقترح تعليلا لما يلاحظه من ظواهر`
- avant : `التفنيد والامتحان ووزن الدليل وتمييز المصدر أعمال على المادّة المجموعة.`
- après : `التفنيد والامتحان ووزن الدليل والتعليل أعمال على المادّة المجموعة.`

### m-1 · `03-hamasa-mutanabbi/exercices/10-examen-2022-principale-m3-rasul-al-rum.json` · Q4

Trois mots expliqués sur le sujet imprimé (notes 14 à 16) manquent ici.

- avant : `وَشَبَّ غُلاَمُ ».\nكيف يصوّر`
- après : `وَشَبَّ غُلاَمُ ».\n(الجالون: الروم الذين تركوا ديارهم، هام: رؤوس، كعبت: بلغت سنّ النضج)\nكيف يصوّر`

### m-2 · `03-hamasa-mutanabbi/exercices/10-examen-2022-principale-m3-rasul-al-rum.json` · Q6

« لُهام » est expliqué sur le sujet imprimé (note 11) ; deux-points avant la consigne.

- avant : `يطلب هدنة: أيّ الملاحظات`
- après : `يطلب هدنة. أيّ الملاحظات`
- avant : `(خام: جبن، السمر: الرماح)`
- après : `(خام: جبن، السمر: الرماح، لهام: كثير يلتهم كلّ شيء)`

### m-3 · `03-hamasa-mutanabbi/exercices/11-examen-2023-principale-m3-risalat-al-khudu3.json` · Q6

Le vers c se lit mal sans les notes 6 à 10 du sujet ; deux-points avant la consigne.

- avant : `طالبا الأمان: أيّ المقاطع تُحضر معنى القتال في قصيدة لا تصف معركة تدور أمامنا؟`
- après : `طالبا الأمان. أيّ المقاطع تُحضر معنى القتال في قصيدة لا تصف معركة تدور أمامنا؟\n(القطا: طير يرد الماء جماعات، الشفرات: حدود السيوف، الزردق: الصفّ، الرقيق: العبد)`

### m-4 · `03-hamasa-mutanabbi/exercices/09-examen-2021-controle-m3-abu-al-ashair.json` · Q4

Phrase de gabarit cassée (« يمدح... العدويّ: ثمّ مدح عشيرته »).

- avant : `قال المتنبّي يمدح أبا العشائر الحسين بن عليّ العدويّ: ثمّ مدح عشيرته. صِلْ`
- après : `مدح المتنبّي أبا العشائر الحسين بن عليّ العدويّ، ثمّ مدح عشيرته. صِلْ`

### m-5 · `03-hamasa-mutanabbi/exercices/09-examen-2021-controle-m3-abu-al-ashair.json` · Q5

Même phrase cassée (« العدويّ: وختم: »).

- avant : `قال المتنبّي يمدح أبا العشائر الحسين بن عليّ العدويّ: وختم: «`
- après : `مدح المتنبّي أبا العشائر الحسين بن عليّ العدويّ، وختم قصيدته بقوله: «`

### m-6 · `02-hamasa-abu-tammam/exercices/07-examen-2024-controle-m3-ijmal-tafsil.json` · Q3

Deux-points suivis d'une consigne, sans citation.

- avant : `قال أبو تمّام يمدح إسحاق بن إبراهيم: صِلْ كلّ بيت من قصيدته بما تحقّقه صورته.`
- après : `هذه أبيات من قصيدة لأبي تمّام في مدح إسحاق بن إبراهيم. صِلْ كلّ بيت بما تحقّقه صورته.`

### m-7 · `02-hamasa-abu-tammam/exercices/07-examen-2024-controle-m3-ijmal-tafsil.json` · Q5

Phrase de gabarit cassée (« إبراهيم: خاتما »).

- avant : `يمدح إسحاق بن إبراهيم: خاتما وصف انتصاره: «`
- après : `يمدح إسحاق بن إبراهيم خاتما وصف انتصاره: «`

### m-8 · `06-jahiz-aql-hijaj/exercices/08-examen-2020-controle-m3-al-hakim.json` · Q1

La clé dit « ثمّ يأخذ في تعليلها », mais la citation s'arrête avant « لأنَّ » : la preuve n'est que dans l'explication.

- avant : `والحيطة أكثرُ من واحدٍ ».`
- après : `والحيطة أكثرُ من واحدٍ، لأنَّ الحكّامَ والسّادةَ إذا تقاربتْ أقدارُهمْ [...] ».`

### m-9 · `08-tawhidi-siyasa-mujtamaa/exercices/08-examen-2025-controle-m3-mufadala-arab-ajam.json` · Q1

« يقول... أنّ » est fautif en arabe (après القول, إنّ) ; et « قومه » reste vague alors que l'option d parle des Perses. Le sujet précise « وزير فارسيّ ».

- avant : `يقول الجيهاني: « أنّ اللّهَ`
- après : `يستدلّ الجيهاني، وهو وزير فارسيّ، على شرف قومه بـ« أنّ اللّهَ`

### m-10 · `21-tahrir-waraqat-al-imtihan/exercices/04-defi.json` · Q4

La phrase l3 résume la réponse de 02/07 Q4 (même poème, session 2024 contrôle).

- avant : `يمشي القائد إلى أعدائه ثابتا، فيما تزول كتائبهم خوفا.`
- après : `يتقدّم القائد، ويتراجع الذين أمامه.`
- avant : `والثبات والزوال طرفا مقابلة.`
- après : `والتقدّم والتراجع طرفا مقابلة.`

### m-11 · `21-tahrir-waraqat-al-imtihan/exercices/01-pratique.json` · Q4

L'explication donne la lecture demandée par 02/07 Q2 (même vers).

- avant : `ينبغي أن نقرأ أضحكت وأبكيت: نصر واحد صار وليمة للضباع ومأتما للعدوّ.`
- après : `ينبغي أن نقرأ أضحكت وأبكيت: من يضحك؟ ومن يبكي؟ وماذا يقول ذلك عن النصر؟`

## Signalé, sans correctif proposé

- **21/04-defi Q2 et 02/07 Q5** : le paragraphe de l'élève (« يجمع ما تفرّق ») dit la réponse de 02/07 Q5. Le paragraphe est l'objet même de la question ; chapitres différents, acceptable.
- **Chapitre 21 et missions d'autres chapitres** : le cours traite 2023 contrôle n° 1 (proche de 10/09 Q1, Q5, Q6), 2026 contrôle n° 2 (proche de 14/13 Q1) et 2025 contrôle n° 1 (proche de 01/15 Q1, Q5) ; 21/01 Q1 est proche de 11/11 Q2, 21/02 Q4 de 11/13 Q2. Ce sont des modèles de rédaction, pas des clés recopiées.
- **Chapitres 18, 19 et 20** : leurs missions 2020-2026 n'existaient pas au moment de l'audit, le croisement reste à faire. Le cours 21 contient un plan pour 2026 principale n° 2 et une analyse complète de 2026 contrôle n° 3 : leurs auteurs doivent éviter ces réponses.
- **Leurres trop absolus** dans les questions à réponses multiples (« دون أيّ », « وحده », « يكتفي ») : 01/14, 07/08, 07/09, 08/08, 09/10, 09/11. Tendance à corriger dans les prochains lots.
- **09/11 Q6** : la glose « أمر يدلّ على غلبة العاطفة » aide à écarter un leurre. **04/07 Q2** : « فوق السياسة » est un peu fort. Clés justes.

## Réponses, question par question

Verdict : « ok » ou le numéro du constat.

### `01-hamasa-madkhal/exercices/13-examen-2020-controle-m1-waqai3.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | b | b | ok |
| 2 | a | a | ok |
| 3 | b | b | ok |
| 4 | b | b | ok |
| 5 | a d c b | a d c b | ok |
| 6 | b c e | b c e | ok |

### `01-hamasa-madkhal/exercices/14-examen-2022-controle-m1-takhyil.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | b | b | ok |
| 2 | a | a | ok |
| 3 | d | d | ok |
| 4 | l1-r2 l2-r3 l3-r1 | l1-r2 l2-r3 l3-r1 | ok |
| 5 | d | d | ok |
| 6 | a c d | a c d | ok |

### `01-hamasa-madkhal/exercices/15-examen-2025-controle-m1-al-aduww.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | a | a | ok |
| 2 | d | d | B-1 |
| 3 | c | c | ok |
| 4 | l1-r3 l2-r1 l3-r2 | l1-r3 l2-r1 l3-r2 | ok |
| 5 | d | d | ok |
| 6 | b | b | ok |

### `01-hamasa-madkhal/exercices/16-examen-2026-principale-m1-tasjil-i3la2.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | d | d | ok |
| 2 | l1-r1 l2-r3 l3-r2 | l1-r1 l2-r3 l3-r2 | ok |
| 3 | b | b | M-2 |
| 4 | b | b | ok |
| 5 | a | a | ok |
| 6 | c d | c d | ok |

### `02-hamasa-abu-tammam/exercices/07-examen-2024-controle-m3-ijmal-tafsil.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | d | d | ok |
| 2 | b | b | ok |
| 3 | l1-r3 l2-r1 l3-r2 | l1-r3 l2-r1 l3-r2 | m-6 |
| 4 | a | a | ok |
| 5 | c | c | m-7 |
| 6 | c d e f | c d e f | M-8 |

### `03-hamasa-mutanabbi/exercices/08-examen-2021-principale-m1-namudhaj.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | c | c | ok |
| 2 | l1-r1 l2-r3 l3-r2 | l1-r1 l2-r3 l3-r2 | ok |
| 3 | d | d | ok |
| 4 | c | c | ok |
| 5 | a | a | ok |
| 6 | a b e | a b e | ok |

### `03-hamasa-mutanabbi/exercices/09-examen-2021-controle-m3-abu-al-ashair.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | c | c | ok |
| 2 | d | d | ok |
| 3 | d | d | ok |
| 4 | l1-r1 l2-r3 l3-r2 | l1-r1 l2-r3 l3-r2 | m-4 |
| 5 | b | b | m-5 |
| 6 | a d e | a d e | M-5 |

### `03-hamasa-mutanabbi/exercices/10-examen-2022-principale-m3-rasul-al-rum.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | c | c | ok |
| 2 | c | c | ok |
| 3 | c | c | ok |
| 4 | b | b | m-1 |
| 5 | d | d | ok |
| 6 | c d | c d | m-2 |

### `03-hamasa-mutanabbi/exercices/11-examen-2023-principale-m3-risalat-al-khudu3.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | b | b | ok |
| 2 | c | c | ok |
| 3 | a c b d | a c b d | M-6 |
| 4 | d | d | ok |
| 5 | d | d | ok |
| 6 | a c d | a c d | m-3 |

### `04-hamasa-ibn-hani/exercices/07-examen-2020-principale-m3-al-muizz.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | a | a | ok |
| 2 | d | d | ok |
| 3 | l1-r3 l2-r1 l3-r2 | l1-r3 l2-r1 l3-r2 | M-7 |
| 4 | d | d | ok |
| 5 | a | a | ok |
| 6 | c | c | ok |

### `06-jahiz-aql-hijaj/exercices/08-examen-2020-controle-m3-al-hakim.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | c | c | m-8 |
| 2 | d | d | ok |
| 3 | c e d a b | c e a d b | M-3 (divergence) |
| 4 | a | a | ok |
| 5 | c | c | ok |
| 6 | d e | d e | ok |

### `07-jahiz-shakk-tajriba/exercices/08-examen-2020-principale-m1-aql-mawdu-adat.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | b | b | ok |
| 2 | b | b | ok |
| 3 | b | b | ok |
| 4 | a | a | ok |
| 5 | d | d | ok |
| 6 | b d e | b d e | ok |

### `07-jahiz-shakk-tajriba/exercices/09-examen-2022-principale-m1-jam-naql.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | c | c | ok |
| 2 | b | b | ok |
| 3 | l1-r2 l2-r1 l3-r3 | l1-r2 l2-r1 l3-r3 | ok |
| 4 | c | c | ok |
| 5 | a b d e | a b d e | M-10 |
| 6 | b | b | ok |

### `07-jahiz-shakk-tajriba/exercices/10-examen-2026-controle-m1-tabia-insan.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | b | b | ok |
| 2 | d | d | ok |
| 3 | c | c | ok |
| 4 | d | d | ok |
| 5 | a | a | ok |
| 6 | c a d b | c a d b | ok |

### `08-tawhidi-siyasa-mujtamaa/exercices/08-examen-2025-controle-m3-mufadala-arab-ajam.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | a | a | m-9 |
| 2 | c | c | ok |
| 3 | a | a | ok |
| 4 | l1-r2 l2-r3 l3-r1 | l1-r2 l2-r3 l3-r1 | ok |
| 5 | c | c | ok |
| 6 | a c d | a c d | M-9 |

### `09-tawhidi-marifa-lugha/exercices/10-examen-2023-principale-m1-al-multazim.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | d | d | ok |
| 2 | l1-r2 l2-r1 l3-r3 | l1-r2 l2-r1 l3-r3 | ok |
| 3 | c | c | ok |
| 4 | d | d | B-2 |
| 5 | c | c | ok |
| 6 | a c | a c | ok |

### `09-tawhidi-marifa-lugha/exercices/11-examen-2024-controle-m1-khasais-adabiya.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | a | a | ok |
| 2 | l1-r2 l2-r1 l3-r3 | l1-r2 l2-r1 l3-r3 | ok |
| 3 | c | c | ok |
| 4 | c | c | ok |
| 5 | b | b | ok |
| 6 | b d e | b d e | ok |

### `21-tahrir-waraqat-al-imtihan/quiz.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | b | b | ok |
| 2 | b | b | ok |
| 3 | d | d | ok |
| 4 | d | d | ok |
| 5 | a | a | ok |
| 6 | c | c | ok |

### `21-tahrir-waraqat-al-imtihan/exercices/01-pratique.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | a c e | a c e | ok |
| 2 | b d a c | b d a c | ok |
| 3 | l1-r3 l2-r2 l3-r4 l4-r1 | l1-r3 l2-r2 l3-r4 l4-r1 | ok |
| 4 | b | b | m-11 |
| 5 | a | a | ok |
| 6 | c | c | ok |
| 7 | a d e | a d e | ok |
| 8 | d | d | ok |

### `21-tahrir-waraqat-al-imtihan/exercices/02-boss.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | c a d b | c a d b | ok |
| 2 | l1-r4 l2-r3 l3-r1 l4-r2 | l1-r4 l2-r3 l3-r1 l4-r2 | ok |
| 3 | d | d | ok |
| 4 | b e | b e | ok |
| 5 | b | b | ok |
| 6 | a | a | ok |

### `21-tahrir-waraqat-al-imtihan/exercices/03-revision.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | c | c | ok |
| 2 | b c | b c | ok |
| 3 | l1-r2 l2-r4 l3-r3 l4-r1 | l1-r2 l2-r4 l3-r3 l4-r1 | ok |
| 4 | b | b | ok |
| 5 | d | d | ok |
| 6 | a c e | a c | M-4 (divergence) |
| 7 | c | c | ok |

### `21-tahrir-waraqat-al-imtihan/exercices/04-defi.json`

| Q | Ma réponse | Clé | Verdict |
| - | - | - | - |
| 1 | d e b c a | d e b c a | ok |
| 2 | a b d | a b d | ok |
| 3 | c | c | ok |
| 4 | l1-r3 l2-r1 l3-r4 l4-r2 | l1-r3 l2-r1 l3-r4 l4-r2 | m-10 |
| 5 | a | a | ok |
| 6 | b | b | ok |
