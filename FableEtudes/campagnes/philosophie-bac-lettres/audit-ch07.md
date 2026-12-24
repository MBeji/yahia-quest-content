# Audit ch07 الأخلاق: الخير والسعادة — missions d'examen 05 à 10

Auditeur indépendant, 2026-12-24. 32 questions, 6 missions. Aucun fichier du corpus modifié.
Méthode : version sans clé ni explication produite par script, les 32 réponses notées avant l'ouverture des clés.

**Bilan : 0 clé fausse (32/32 concordantes) · 0 BLOCKER · 11 MAJOR · 6 MINOR.**

## 1. Réponses par question

| Fichier | Q | Ma réponse | Clé | Verdict |
| --- | --- | --- | --- | --- |
| 05 | Q1 | b | b | OK |
| 05 | Q2 | d | d | OK |
| 05 | Q3 | a,c,e | a,c,e | OK |
| 05 | Q4 | l1r2 l2r4 l3r1 l4r3 | l1r2 l2r4 l3r1 l4r3 | MAJOR M1 |
| 05 | Q5 | c | c | OK |
| 06 | Q1 | a | a | OK |
| 06 | Q2 | b | b | OK |
| 06 | Q3 | b-d-a-c | b-d-a-c | MAJOR M2 |
| 06 | Q4 | a,c,e | a,c,e | MAJOR M3 (fuite vers Q5) |
| 06 | Q5 | d | d | MINOR m3 |
| 06 | Q6 | c | c | OK |
| 07 | Q1 | c | c | MAJOR M4 (fuite vers Q4) |
| 07 | Q2 | l1r2 l2r4 l3r1 l4r3 | l1r2 l2r4 l3r1 l4r3 | OK |
| 07 | Q3 | a | a | MAJOR M5 |
| 07 | Q4 | d | d | MINOR m4 |
| 07 | Q5 | b | b | MAJOR M6 |
| 08 | Q1 | d | d | OK |
| 08 | Q2 | a | a | OK |
| 08 | Q3 | b | b | MINOR m1 |
| 08 | Q4 | a,c,e | a,c,e | MAJOR M7 |
| 08 | Q5 | c | c | MAJOR M8 |
| 08 | Q6 | d | d | MAJOR M9 |
| 09 | Q1 | a | a | OK |
| 09 | Q2 | c | c | MINOR m5 |
| 09 | Q3 | c-a-d-b | c-a-d-b | OK |
| 09 | Q4 | b | b | OK |
| 09 | Q5 | d | d | MINOR m2 |
| 10 | Q1 | b | b | MINOR m6 |
| 10 | Q2 | a | a | OK |
| 10 | Q3 | a,c,e | a,c,e | MAJOR M10 |
| 10 | Q4 | d | d | OK |
| 10 | Q5 | c | c | MAJOR M11 |

## 2. Les points signalés par l'orchestrateur

- **07 Q3, réponse stoïcienne** : elle existe (le sage reste heureux dans l'épreuve), mais elle répond à l'objection, elle ne la supprime pas ; la clé reste celle qui vise « عينها ». Deux retouches : l'explication ne doit pas affirmer que le cas « تُظهر » la séparation, et l'option sur l'effort est, elle, défendable (M5).
- **07 Q5, Aristote** : fidèle au cours (l. 279) sur la définition, mais l'application est bancale. Dans le cours, le besoin de moyens sert à distinguer la vie active de la contemplation, pas à limiter le lien entre bonheur et vertu ; et la clé recopie les deux moitiés de l'énoncé (M6).
- **09 Q3, al-Kindi** : application correcte. Le cours (l. 246) dit que la tristesse naît de la perte de ce qui nous est extérieur et qu'on réduit ces biens pour s'en garder. La prémisse « الرفاه إكثار ممّا نملكه » vient du sujet et n'est pas prêtée à al-Kindi. Un seul ordre (c-a-d-b), assuré par « هذه », « وفقدانها », « إذن » : ces marques facilitent la question, mais les ôter rendrait plusieurs ordres défendables. À garder.
- **08 Q2/Q4** : recoupement réel. La clé de Q2 (un contentement qui suit le devoir sans en être le mobile) donne l'option c de Q4 et élimine d (M7).
- **Fuites vers 06 Q1** : aucune qui compte. Q3 et Q4 évoquent le choix entre gaieté et connaissance, mais Q1 donne déjà les deux branches dans son propre énoncé (d1). La vraie fuite de cette mission va de Q4 vers Q5 (M3).

## 3. Fidélité

Les deux textes (2010 contrôle, 2014 principale) et les quatre sujets courts ont été relus sur l'image et confrontés à la transcription : aucun écart.
Tous les passages cités existent dans la transcription (script) ; seules exceptions, normales : l'expression du sujet 05 Q1 reprise sans sa voyelle, et les propos d'élève de 09 Q5.
Thèses prêtées, retrouvées dans `cours.md` du chapitre : Kant l. 27 et 282, Épicure l. 278, Aristote l. 279, Rawls l. 280, Freud l. 281, al-Kindi l. 246, Descartes l. 254-260.

## 4. BLOCKER

Aucun.

## 5. MAJOR

Tous les textes de remplacement ont été appliqués à une copie hors dépôt et passés au `lot-lint` (0 point) : clé ni la plus longue ni la plus courte, citations vérifiées dans la transcription. `content:check` et `content:qa:strict` restent à lancer après application. Sauf mention, l'énoncé, la clé et la difficulté ne changent pas.

### M1 — 05 Q4 : récitation déjà publiée
Les quatre définitions sont déjà demandées (04 Q1 Freud, 03 Q7 Rawls, 02 Q6 et 04 Q4 Kant, quiz Q9 Épicure) et trois sur quatre ne disent rien du **fondement** de la valeur des actes, objet du sujet. Remplacement : le critère que chacun applique à l'acte (Rousseau l. 67, Mill l. 69).

Énoncé :
> يسأل الموضوع: « هل يمكن للسعادة أن تكون أساسَ أخلاقيّة أفعالنا ؟ » للنظر في الأسس الممكنة، صِلْ كلّ مفكّر من الدرس بالسؤال الذي يفحص به قيمة الفعل.

Options :
- l1) كانط
- l2) أبيقور
- l3) روسو
- l4) ميل
- r1) أيقرّ هذا الفعلَ مبدأ فطريّ في النفس؟
- r2) أصدر هذا الفعل عن احترام القانون أم عن ميل؟
- r3) أيوافق هذا الفعل قاعدة نافعة للجميع؟
- r4) أيقرّبنا هذا الفعل من سكينة الجسد والنفس؟

Clé : l1-r2, l2-r4, l3-r1, l4-r3 (inchangée)

Explication :
> كلّ مفكّر يفحص الفعل من الجهة التي يردّ إليها قيمته. فكانط ينظر إلى الدافع: احترام القانون لا الميل. وأبيقور يقيس الاختيار بلذّة هي غياب الألم والاضطراب، فهو الأقرب هنا إلى اتّخاذ السعادة مقياسا. وروسو يحتكم إلى الضمير الفطريّ. وميل يشترط أن يُضبط الإحساس على الخير العامّ. فالسعادة أساس ممكن تنافسه أسس أخرى.

### M2 — 06 Q3 : ordre à établir sans texte
L'énoncé n'affiche aucun extrait : la question ne se lit pas seule, et les options se rangent par leurs seules marques (« شكّ أوّل », « ذلك الافتراض », « الانتهاء »). Remplacement par un `mcq` sur la dernière phrase du texte, qu'aucune question n'exploite (la mission garde un `multi` en Q4). Supprimer `type` et `answerKey`, ajouter `correctOption`.

Énoncé :
> يقول ديكارت: « وهكذا أرفض سعي المرء إلى خداع نفسه متعلّلا بالأوهام الزّائفة، لأنّ كلّ ما يصيبه من اللذّة النّاجمة عنها لا يمكن أن يصيب غير سطح النّفس أمّا النّفس ذاتها فإنّها تشعر بغمّ دفين عندما يتبيّن لها أنّ تلك المتع وهميّة. » (ديكارت، رسالة إلى إليزابيت). على أيّ تقابل يقوم تعليله؟

Options :
- a) لذّة تمسّ النفس في ظاهرها، وحزن يبلغ عمقها حين ينكشف الوهم
- b) متع يطلبها الجسد فتزول، ومتع يطلبها الذهن فلا يلحقها حزن
- c) لذّة يندم عليها طالبها، وزهد في اللذّات يحمي صاحبه من الغمّ
- d) وهم يؤلم النفس حين تعيشه، وحقيقة تفرحها حين تنكشف لها

Clé : a

Explication :
> يفرّق الكاتب بين ما يقع على سطح النفس وما تشعر به في ذاتها: لذّة الوهم سطحيّة، والغمّ الذي يعقب انكشافه دفين. ولا يقابل المقطع بين متع الجسد ومتع الذهن، فالمعيار فيه صدق المتعة لا موضعها. ولا يدعو إلى الزهد في اللذّات جميعها، بل يردّ ما نشأ منها عن الوهم. ومن جعل الوهم مؤلما وانكشافه مفرحا قلب ترتيب التعليل.

### M3 — 06 Q4 : donne la clé de Q5
L'option e et l'explication énoncent la clé de Q5 (la connaissance vaut même contre notre intérêt), et l'extrait contient la phrase que Q5 fait expliquer. Extrait raccourci, options et clé modifiées.

Énoncé :
> يقول ديكارت: « تبيّن لي أنّه من الأفضل أن نكون أقلّ مرحا وأكثر معرفة. وأيضا ألا يكون لدينا دائما أكبر قدر من الفرح عندما يكون الذهن أكثر رضى. » (ديكارت، رسالة إلى إليزابيت). حدّد ما يوافق هذا المقطع.

Options :
- a) يبلغ الذهن رضاه أحيانا دون أن يكون الفرح في أقصاه
- b) عظم الفرح دليل على أنّ الذهن أكثر رضى
- c) نقص المرح مقبول إذا ربح المرء به مزيدا من المعرفة
- d) يخسر المرء من رضى ذهنه بقدر ما يزيد من معرفته
- e) على المرء أن يترك المرح جملة حتّى يصير أوسع معرفة

Clé : a, c

Explication :
> يفصل المقطع بين مقدار الفرح ورضى الذهن، ويفضّل زيادة المعرفة ولو نقص المرح. أمّا جعل عظم الفرح دليلا على الرضى فيلغي هذا الفصل. والقول بأنّ المعرفة تُنقص رضى الذهن يخلط بين المرح والرضى، والنقص هنا يصيب المرح. وترك المرح جملة يزيد على النصّ، فعبارته « أقلّ مرحا » لا تعني انعدامه.

### M4 — 07 Q1 : donne la clé de Q4
L'option b et l'explication (« السعادة مكافأة… يفترض شيئين متمايزين ») contiennent le raisonnement que Q4 demande de trouver.

Options :
- a) أنّ الفضيلة وسيلة تقود لاحقا إلى سعادة متميّزة عنها
- b) أنّ السعادة شرط لا يصير المرء فاضلا قبل أن يناله
- c) أنّهما أمر واحد، فالعيش الفاضل هو نفسه العيش السعيد
- d) أنّهما لا يتعارضان وإن ظلّت كلّ واحدة منهما قائمة بذاتها

Clé : c

Explication :
> لفظ « عينها » يقيم تطابقا لا مجرّد توافق: لا يبقى بين الطرفين مسافة تُقطع. أمّا جعل الفضيلة طريقا إلى السعادة، أو السعادة شرطا يسبق الفضيلة، فيرتّب أحد الطرفين قبل الآخر ولا يسوّي بينهما. ونفي التعارض مع بقاء كلّ منهما مستقلاّ يكتفي بالشطر الأوّل من القول ويغفل ما أضافه الشطر الثاني.

### M5 — 07 Q3 : l'option c est défendable
L'effort pénible qu'exige la vertu est une objection classique à son identité avec le bonheur. On ne garde que la rareté des vertueux, qui n'atteint pas l'identité. L'explication reconnaît la réplique possible.

Options :
- a) قد يثبت المرء على فضيلته وهو في محنة وألم، فلا يبدو سعيدا
- b) قد يطلب المرء اللذّة العابرة ويحسبها سعادة وهو بعيد عنها
- c) قد لا يبلغ الفضيلة إلاّ قليل من الناس بعد تدريب طويل
- d) قد تختلف أسماء الفضائل وترتيبها من مجتمع إلى آخر ومن عصر إلى عصر

Clé : a

Explication :
> لو كانت السعادة هي الفضيلة عينها لما وُجدت إحداهما دون الأخرى، وحالة الفاضل المتألّم توحي بإمكان ذلك، فتوجّه الاعتراض إلى الشطر الثاني، ولأنصار القول أن يردّوا بأنّ الألم لا يسلبه سعادته. أمّا الخلط بين اللذّة والسعادة فخطأ في التعريف. وقلّة الفاضلين واختلاف أسماء الفضائل لا يفصلان بين الفضيلة والسعادة عند من نالها.

### M6 — 07 Q5 : clé recopiée de l'énoncé, application bancale
Voir § 2. La clé est aussi la seule option nuancée. Le vrai écart entre Aristote et la formule est le mot « نشاط ».

Énoncé :
> قيل: « ليست السعادة أبدا نقيضا للفضيلة بل هي الفضيلة عينها ». يرى أرسطو، كما ورد في الدرس، أنّ السعادة نشاط مطابق للفضيلة. أيّ فرق دقيق يبقى بين رأيه وعبارة « هي الفضيلة عينها »؟

Options :
- a) السعادة عنده فعل يُمارس وفق الفضيلة، لا مجرّد امتلاك لها
- b) السعادة عنده شرط يسبق الفضيلة، فلا يفعل بها إلاّ من سعد قبلها
- c) السعادة عنده ثمرة تأتي بعد الفعل الفاضل وتبقى منفصلة عنه
- d) السعادة عنده تأمّل عقليّ يحلّ محلّ الفضيلة ويغني عنها

Clé : a

Explication :
> يقترب أرسطو من القول لأنّه يربط السعادة بالفضيلة، لكنّه يعرّفها بالنشاط: فالشجاع والمعتدل يحتاجان، كما ورد في الدرس، إلى وسائل ليفعلا، ولا يكفي أن تكون الفضيلة فيهما. وليست السعادة سابقة على الفضيلة ولا ثمرة منفصلة عن الفعل، فهي الفعل المطابق لها. والتأمّل عنده نشاط أعلى الفضائل، فضيلة العقل، ولا يغني عن الفضيلة.

### M7 — 08 Q4 : recoupement avec Q2 et explication tronquée
Voir § 2. De plus, l'explication publiée s'arrête sur une virgule (« بأنّها نتيجته، »). Clé réduite à a et e ; un distracteur vise le contresens sur « مجبرا ».

Options :
- a) إلزام الواجب سابق على حساب ما سيترتّب عليه
- b) لا يُلزم المرء بواجبه إلاّ بعد اطمئنانه إلى أنّه سيسعده
- c) التفكير في السعادة بعد أداء الواجب يُبطل قيمة ما أُدّي
- d) المرء مجبر بأمر غيره، فلا فضل له في أداء واجبه
- e) قد يؤدّي المرء واجبه دون أن تخطر السعادة بباله

Clé : a, e

Explication :
> تجعل الجملة الإلزام أوّلا، قبل كلّ حساب للنتائج، وتجيز ألاّ تخطر السعادة بالبال أصلا. أمّا تعليق الإلزام على الاطمئنان إلى السعادة فيعكس هذا الترتيب. ولا تقول الجملة شيئا عن التفكير فيها بعد أداء الواجب، فحديثها عمّا يسبقه. ولفظ « مجبرا » لا يعني إكراها من الغير، فالمرء هو الذي يجد نفسه ملزما بواجبه.

### M8 — 08 Q5 : « الدوْر » n'est ni enseigné ni défini
Le mot n'est dans aucun `cours.md` de la matière. La clé est en outre la seule option bâtie sur deux conditions réciproques. Définition donnée dans l'énoncé, quatre options de même structure.

Énoncé :
> يقول كانط عن صاحب مذهب السّعادة: « فلا يمكن أن يأمل في أن يكون سعيدا (ولا أن ينعم بسعادة باطنيّة) إلاّ متى كان واعيا بأنّه قد راعى واجبه. غير أنّه لا يمكنه أن ينقاد إلى مراعاة الواجب إلاّ إذا تبيّن له سلفا بأنّ ذلك سيجعله سعيدا. » (كانط، ميتافيزيقا الأخلاق II، مذهب الفضيلة). الدوْر أن يتوقّف كلّ من أمرين على الآخر. فبين أيّ أمرين يقع هنا؟

Options :
- a) قهر الرذيلة شرط للفضيلة، والفضيلة شرط لقهر الرذيلة
- b) معرفة الواجب شرط لأدائه، وأداؤه شرط لمعرفته
- c) أداء الواجب شرط للأمل في السعادة، وضمانها شرط لأدائه
- d) ألم الواجب شرط لنيل السعادة، والسعادة شرط لاحتمال ألم الواجب

Clé : c

Explication :
> في المقطع شرطان متعاكسان: لا أمل في السعادة قبل الوعي بأداء الواجب، ولا إقبال على الواجب قبل الاطمئنان إلى السعادة، فلا يمكن البدء بأيّ منهما. أمّا الرذيلة وقهرها فلا ذكر لهما فيه. ومعرفة الواجب ليست موضع الخلاف، فالمقطع يتحدّث عن الدافع إلى أدائه. والألم لا يرد فيه شرطا للسعادة، بل يرد الوعي بمراعاة الواجب.

### M9 — 08 Q6 : la clé répète l'extrait
« فكرة متناقضة » reprend « تخيّلا مناقضا لذاته », et deux distracteurs sont niés par l'extrait : repérage visuel noté 3. On demande où est la contradiction.

Énoncé :
> يقول كانط: « بحيث تخيّل البعض، في النّهاية، ضربا من السّعادة الأخلاقيّة لا تستند إلى دوافع خبريّة، ويُعدّ هذا الأمر تخيّلا مناقضا لذاته. » (كانط، ميتافيزيقا الأخلاق II، مذهب الفضيلة). إذا كان « الخبريّ » ما يأتي من التجربة، وكان يُفهم من النصّ أنّ السعادة لا تحرّك الإرادة إلاّ بدافع خبريّ، فأين التناقض في هذا التخيّل؟

Options :
- a) يخصّ السعادة بالفاضل وحده، مع أنّ من لا فضيلة له قد يسعد في الواقع
- b) يَعِد الإنسان برضى تامّ، وتجربة الناس تشهد أنّه لا يدوم لهم
- c) يأمر الإنسان بأن يسعد، ولا يصير أحد سعيدا بمجرّد الأمر
- d) يُبقي السعادة محرّكا للأخلاق، وينزع عنها ما به تكون محرّكا

Clé : d

Explication :
> يجمع هذا التخيّل بين أمرين يلغي أحدهما الآخر: أن تكون السعادة دافعا، وألاّ تستند إلى أيّ دافع خبريّ، مع أنّها لا تحرّك بغيره. أمّا سعادة غير الفاضل وعدم دوام الرضى فاعتراضان من الواقع، والتناقض المقصود داخل الفكرة نفسها. والأمر بالسعادة لا ذكر له في المقطع، فالحديث فيه عن الدوافع.

### M10 — 10 Q3 : les bonnes réponses sont les seules signées
Les trois options justes portent « كما عند … », les deux fausses n'ont pas d'auteur ; d est caricaturale. L'option e annonçait aussi la clé de Q5. Les auteurs passent dans l'explication.

Options :
- a) السعادة نشاط مطابق للفضيلة
- b) السعادة إشباع الرغبات جميعها، والخير كبح لها
- c) من أدّى ما أمر به العقل رضي عن نفسه ولم يندم
- d) الخير تضحية متواصلة لا يبقى معها للمرء رضى
- e) السعادة مشمولة في الخير الأسمى الممكن في العالم

Clé : a, c, e

Explication :
> كلّ موقف من الثلاثة يترك للخيّر نصيبا من السعادة: بالفعل الفاضل عند أرسطو، وبرضى النفس عند ديكارت، وبالخير الأسمى عند كانط، كما ورد في الدرس. أمّا جعل السعادة إشباعا لكلّ رغبة والخير كبحا لها فيجعلهما متنافيين. وعدّ الخير تضحية لا رضى معها يغلق السبيل نفسه، لأنّه يحرم الخيّر من السعادة بحكم خيره.

### M11 — 10 Q5 : réponse qui dépend d'une doctrine non dite
« معناها الأخلاقيّ » suppose la morale du devoir : pour une morale du plaisir, l'option b se défend. On rattache la question à Kant. Options et explication inchangées.

Énoncé :
> يسأل الموضوع: « هل يمكن للمرءِ أن يكون خيّرا وسعيدا؟ » أيّ جواب بالإيجاب يحفظ لفعل الخير قيمته الأخلاقيّة كما يحدّدها كانط في الدرس؟

Clé : c

## 6. MINOR

### m1 — 08 Q3 : « منفعة » réduit le sens de « مَرَضِيّ »
Le terme vise tout mobile sensible, pas le seul intérêt, que le cours distingue du penchant (l. 27).

Options (les autres inchangées) :
- b) مبدأ تحرّكه رغبة الذات في ما تجنيه، لا الواجب في ذاته

Clé : b

### m2 — 09 Q5 : deux distracteurs écartés à vue
b (« كلّ لذّة مذمومة ») et c (« لا شأن لها بها أصلا ») sont sans rapport avec la copie de l'élève.

Options (les autres inchangées) :
- b) يخلط بين السعادة واللذّة، والرفاه يجلب اللذّة وإن لم يجلب السعادة
- c) يقيس السعادة بالرفاه، والصواب أن يُقاس الرفاه بما يجلبه منها

Clé : d

Explication :
> ما لا يكفي لشيء قد يعين عليه أو يلزم له، فنفي الضمان لا يثبت العداوة. والسؤال لا يقرّ بأيّ ضمان، بل يطرحه للفحص. ولم يذكر التلميذ اللذّة في قوله حتّى يُنسب إليه خلطها بالسعادة. ولم يقس السعادة بالرفاه، بل فصل بينهما، وخطؤه في ما استنتجه من هذا الفصل.

### m3 — 06 Q5 : distracteur absurde
« لأنّه يحبّ الألم ». Dans l'explication, remplacer « وحبّ الألم » par « وجعل الكمال في تحمّله ».

Options (les autres inchangées) :
- a) المعرفة تضرّ صاحبها لا محالة، والكمال أن يتحمّل المرء ضررها صابرا

Clé : d

### m4 — 07 Q4 : mots absolus chez les seuls distracteurs
« كلّ », « وحده », « كلّما ».

Options (les autres inchangées) :
- a) يستغني الفاضل عن الفعل لأنّه سعيد من قبل أن يفعل
- b) تصير الفضيلة والسعادة معا رهينتين بالحظّ

Clé : d

### m5 — 09 Q2 : clé la plus courte

Options (les autres inchangées) :
- c) أيكفي بلوغ أقصى الرفاه حتّى تتحقّق السعادة له بالضرورة؟

Clé : c

### m6 — 10 Q1 : clé la plus courte

Options (les autres inchangées) :
- b) أيجتمع الأمران في شخص واحد دون أن يُبطل أحدهما الآخر فيه؟

Clé : b

## 7. Bilan de forme

Deux missions n'ont pas la même suite de tâches ; « كتب تلميذ » n'ouvre qu'une question (09 Q5). Aucun titre ne livre de résultat.
Trois questions de la mission 09 (Q2, Q4, Q5) tournent autour de la condition suffisante, avec des tâches distinctes (sens d'un terme, contre-exemple, faute de raisonnement) : acceptable.
