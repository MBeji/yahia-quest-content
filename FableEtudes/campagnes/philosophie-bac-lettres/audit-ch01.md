# Audit indépendant — chapitre 01 (الإنّيّة والغيريّة), missions d'examen 05 à 10

Philosophie, Bac Lettres. Audit du 2026-12-24, version des fichiers à cette date. Aucun fichier du corpus modifié.

## Bilan

34 questions résolues à l'aveugle, 0 divergence de clé. 2 BLOCKER, 8 MAJOR (dont 1 titre), 1 MINOR.

Fidélité : les six sujets ont été relus sur l'image du scan et concordent avec les transcriptions ; toutes les citations des énoncés sont exactes (script). Aucun philosophe n'est cité hors du cours ou du sujet.

Vérification des remplacements : copie corrigée passée à `lot-lint` (rien à signaler), longueurs (clé ni la plus longue ni la plus courte) et citations recontrôlées par script. Non rendus dans Chromium ; `content:check` et `content:qa:strict` n'ont pas été lancés sur la copie : à faire après application.

## Par question

| Fichier | Question | Type, étage | Ma réponse | Clé | Verdict | Appui dans cours.md |
|---|---|---|---|---|---|---|
| 05 | Q1 | mcq d1 | c | c | OK |  |
| 05 | Q2 | mcq d2 | a | a | OK |  |
| 05 | Q3 | multi d2 | a b d | a b d | BLOCKER |  |
| 05 | Q4 | ordering d2 | d b e a c | d b e a c | MAJOR |  |
| 05 | Q5 | mcq d3 | d | d | OK |  |
| 05 | Q6 | mcq d3 | b | b | MINOR |  |
| 05 | Q7 | mcq d3 | c | c | OK | Sartre l. 275, Hegel l. 284 |
| 06 | Q1 | mcq d1 | b | b | OK |  |
| 06 | Q2 | mcq d2 | d | d | OK |  |
| 06 | Q3 | matching d2 | l1-r3 l2-r1 l3-r2 | l1-r3 l2-r1 l3-r2 | MAJOR |  |
| 06 | Q4 | mcq d2 | a | a | OK |  |
| 06 | Q5 | mcq d3 | c | c | OK |  |
| 06 | Q6 | mcq d3 | b | b | MAJOR |  |
| 07 | Q1 | mcq d1 | b | b | OK |  |
| 07 | Q2 | mcq d2 | d | d | OK |  |
| 07 | Q3 | multi d2 | a c e | a c e | OK | Sartre l. 275, Hegel l. 284, Berger l. 278 |
| 07 | Q4 | mcq d2 | a | a | OK |  |
| 07 | Q5 | mcq d3 | c | c | BLOCKER |  |
| 08 | Q1 | mcq d1 | a | a | OK |  |
| 08 | Q2 | mcq d2 | c | c | OK |  |
| 08 | Q3 | multi d2 | a c e | a c e | MAJOR |  |
| 08 | Q4 | mcq d2 | d | d | OK |  |
| 08 | Q5 | mcq d3 | b | b | MAJOR |  |
| 08 | Q6 | mcq d3 | c | c | MAJOR | Sartre l. 275, Hegel l. 284 |
| 09 | Q1 | mcq d1 | d | d | OK |  |
| 09 | Q2 | matching d2 | l1-r4 l2-r3 l3-r1 l4-r2 | l1-r4 l2-r3 l3-r1 l4-r2 | OK | Ricœur l. 368, Hegel l. 284, Berger l. 278, Fichte l. 131 |
| 09 | Q3 | mcq d2 | b | b | OK | Ibn Sina l. 90, Freud l. 279, Berger l. 278, Nietzsche l. 331 |
| 09 | Q4 | mcq d3 | c | c | OK |  |
| 09 | Q5 | mcq d3 | a | a | MAJOR |  |
| 10 | Q1 | mcq d1 | c | c | OK |  |
| 10 | Q2 | mcq d2 | a | a | OK |  |
| 10 | Q3 | mcq d2 | d | d | OK |  |
| 10 | Q4 | mcq d2 | b | b | OK | Spinoza l. 224 (non nommé) |
| 10 | Q5 | mcq d3 | c | c | OK | Merleau-Ponty l. 147 |

## Défauts et remplacements

### BLOCKER — 05 Q3

L'option « a », donnée pour juste, dit « ما أحسّه يقع في داخلي » : ce que je sens. Or le texte place ce que je sens HORS du moi (« كلّ ما أحسّ به خارج الأنا ») ; seule la sensation est dedans. Un élève rigoureux rejette « a » à raison. De plus « c » et « e » sont niées presque mot pour mot par l'extrait.

Remplacement :
- a : `إحساسي يقع في داخلي، وبه أشعر بأنّني موجود`
- c : `وقوع الإحساس في داخلي دليل على أنّه من صنعي`
- e : `ما دام الإحساس داخليّا فلا يدلّ على شيء سواي`
- explanation : `يجمع المقطع بين أمرين: الإحساس داخليّ لأنّه يُشعر الأنا بوجوده، ومصدره غريب عنه، وأثره يقع عليه دون قدرة على إنتاجه أو إفنائه. فمن استنتج من وقوعه في الداخل أنّه من صنع الأنا خلط بين مكان الإحساس ومصدره. ومن رأى أنّه لا يدلّ على شيء آخر أسقط الشطر الذي ينسب مصدره إلى ما هو غريب عن الأنا.`
- clé inchangée.

### BLOCKER — 07 Q5

L'option « d » (les sciences savent décrire l'agressivité humaine) est défendable : que l'homme soit objet de science est une objection classique, qui limite « ليس موضوع معرفة » sans le détruire. Deux réponses possibles.

Remplacement :
- d : `الغير شيء كسائر الأشياء، فتكفي معرفته ولا معنى للإقرار به`
- explanation : `الاعتراض المناسب يحفظ أولويّة الاعتراف ويردّ على صيغة النفي: المعرفة لا تكفي لكنّها ليست غائبة عن اللقاء. أمّا جعل الجهل شرط صفاء الإقرار فيزيد القول إطلاقا ولا يحدّه. والاكتفاء بوعي الأنا يسقط الطرفين معا فيهدم القول. وردّ الغير إلى شيء تكفي معرفته يقلب القول إلى ضدّه بدل أن يحدّه.`
- clé inchangée.

### MAJOR — 05 Q4

Non autonome : ni le texte ni un extrait n'est donné, et la place du doute (« سؤال يعسر… ») ne se déduit pas sans lui. Remède : quatre étapes qui s'enchaînent logiquement, sans l'étape du doute.

Remplacement :
- prompt : `يسير استدلال روسو (ج.ج.روسو، إميل أو في التربية) من حقيقة أولى إلى تسمية ما هو خارج الأنا، وكلّ مرحلة فيه تعتمد على ما قبلها. رتّب هذه المراحل.`
- options (les cinq actuelles sont remplacées par ces quatre) :
- a : `الاستنتاج أنّ ذلك المصدر كائنات أخرى غير الأنا`
- b : `إطلاق اسمي المادّة والأجسام على تلك الكائنات`
- c : `الإقرار بأنّ الأنا موجود وله حواسّ يتأثّر بها`
- d : `التمييز بين هذا التأثّر الداخليّ ومصدره الغريب`
- answerKey : `{"order": ["c", "d", "a", "b"]}`
- explanation : `يبدأ الاستدلال بما يُضطرّ الكاتب إلى قبوله: وجوده وتأثّره بحواسّه. ثمّ يفرّق داخل هذا التأثّر بين ما يجري في الأنا ومصدره الغريب عنه، وهذا التفريق هو الذي يسمح له بإثبات كائنات أخرى غيره. ولا تأتي التسمية، مادّة وأجساما، إلاّ في الأخير، لأنّه لا يُسمّى ما لم يثبت بعد أنّه خارج الأنا.`

### MAJOR — 06 Q3

Se résout par synonymes (المهيمنة/تسود, المسجونة/محبوسة, تحجبها/تستر), sans comprendre ; le remplacement possible de la dominante est absent de l'extrait.

Remplacement :
- prompt : `يقول موران: « إنّ الشخصيّة المتكثّرة هي غير مرئية بالنسبة إلينا، لأنّ وحدة الذّات تحجبها. (…) الشّخصيّة المهيمنة تسود كهفا يعجّ بالسّجناء. ومن المحتمل أن تكون عرضة لاحتجابات فتحلّ محلّها إحدى الشخصيات التي تتبلور فعليا. » (إدغار موران، المنهج). صِلْ كلّ عنصر بما يترتّب عليه في فهم الفرد.`
- r1 : `وجوه معطّلة قد تقود السلوك يوما`
- r2 : `تجعلنا نحسب الفرد بسيطا لا تعدّد فيه`
- r3 : `تطبع السلوك الظاهر، ودورها غير مضمون`
- explanation : `يصوّر النصّ الداخل كهفا: شخصيّة مهيمنة تغلب على السلوك، لكنّها عرضة لأن تحتجب فلا تضمن مكانها؛ وأخرى حبيسة ليست معدومة، فقد تتبلور إحداها فتخلفها. أمّا وحدة الذّات فليست شخصيّة من هذه الشخصيّات، بل هي ما يخفي التعدّد عنّا فنظنّ الفرد شيئا بسيطا. ولذلك لا تعني الهيمنة أنّ الكثرة انتهت.`
- clé inchangée.

### MAJOR — 06 Q6

Notée 3, mais la clé recopie l'extrait affiché (« الأنوات… ذات واحدة ») : simple repérage.

Remplacement :
- b : `وجوه متباينة كلّها منها، يجمعها كيان لا ينقسم بتغيّرها`
- clé inchangée.

### MAJOR — 08 Q3

Non autonome : l'énoncé demande « ce que dit le texte » mais n'en cite que la première phrase ; c, d et e y sont indécidables, et d/e se contredisent.

Remplacement :
- prompt : `يقول لافال: « حين يدرك الأنا جسده الخاص ويدرك الناس الآخرين والطبيعة بأكملها فهو بذلك يدرك ذاته من خلال شواهد ما كان له أن يعرف شيئا عنها بدونها. لن يتوصّل الأنا أبدا إلى إدراك طبيعته الحقّة على نحو مباشر؛ غير أنّ أحقر الكائنات وأصغر الأشياء وأتفه الأحداث هي بمثابة علامات تكشف للأنا طبيعته الحقّة. » (لويس لافال، الوعي بالذات). حدّد ما يترتّب على هذا المقطع.`
- a : `معرفة الذات لا تحصل حدسا، بل تحتاج إلى وسائط`
- b : `الأنا يعرف طبيعته أوّلا ثمّ يسقطها على ما حوله`
- c : `الالتفات إلى العالم طريق إلى الذات لا هروب منها`
- d : `الجسد عائق ينبغي إبعاده حتّى تظهر حقيقة الأنا`
- e : `قيمة العلامة فيما تكشفه لا في عظمة الشيء نفسه`
- explanation : `ينفي المقطع أن يدرك الأنا طبيعته مباشرة، فلا بدّ له من شواهد، وهذه الشواهد يجدها حين يدرك جسده والناس والطبيعة، ولو كانت من أصغر الأشياء وأتفهها. أمّا القول بمعرفة سابقة تُسقَط على العالم فيقلب الترتيب، إذ لا يعرف الأنا عن نفسه شيئا دون تلك الشواهد. وإبعاد الجسد يحذف واحدا ممّا يدرك به الأنا ذاته.`
- clé inchangée.

### MAJOR — 08 Q5

La clé est la seule à énumérer les trois étapes que l'énoncé annonce (soi, univers, autre moi) : appariement de mots. « c » est aussi allongée par un remplissage.

Remplacement :
- b : `لا تبلغ الأنا ذاتها بمفردها، بل بغيريّة تلقاها في باطنها وخارجه`
- c : `الآخر ضجيج يغطّي صوتنا الباطنيّ، فيصدّ الأنا عن إدراك طبيعته الحقّة`
- clé inchangée.

### MAJOR — 08 Q6

Marqueur de forme : les trois distracteurs commencent par « الآخر مرآة », seule la clé s'en écarte. (Même tâche et même réponse que 05 Q7, toutes deux issues d'une question-guide officielle ; toléré.)

Remplacement :
- a : `الآخر أقلّ نفعا من الجمادات، فهي أصدق منه في الكشف عن طبيعة الأنا`
- b : `الآخر زائد عن الحاجة ما دام الأنا يعرف نفسه كاملة بلا وساطة`
- d : `الآخر نسخة منّي، فما أراه فيه هو أنا بعينه وليس بيننا فرق`
- clé inchangée.

### MAJOR — 09, titre

« وشرط الغيريّة » livre la clé de Q1 (« الغيريّة شرط لازم لقيام الإنّيّة »).
- titre : `🏛️ بكالوريا 2016 · الدورة الرئيسية · الموضوع الأوّل ⭐⭐⭐: الإنّيّة والغيريّة، أيّ علاقة؟`

### MAJOR — 09 Q5

« في الأنا نفسه … كالمكبوت » contredit le cours (cours.md, l. 250 : « الدوافع المكبوتة فلا تصل إلى الأنا »). Par ailleurs mots absolus chez les seuls distracteurs, clé seule nuancée.

Remplacement :
- a : `أنّ في الإنسان نفسه ما يغاير وعيه كالمكبوت، فالغيريّة باطنيّة أيضا`
- b : `أنّ الغير هو المختلف عنّي، فمن كان شبيها بي خرج بذلك عن معنى الغيريّة`
- c : `أنّ الغيريّة تخصّ من نبادلهم المودّة، أمّا الغريب فلا يدخل فيها`
- explanation : `توسيع المفهوم يفتح مستوى ثانيا: ما لا يصير شعوريّا من ذاته، كما ورد في الدرس عند فرويد، يغاير الوعي وهو مع ذلك في الإنسان نفسه. أمّا إخراج الشبيه فينسى أنّ الغير شبيه ومختلف معا عند موران. وقصر الغيريّة على الأحبّة أو إخراج الخصم منها يضيّقها عمّا كانت عليه في المحاولة بدل أن يثريها.`
- clé inchangée.

### MINOR — 05 Q6

« بما تحسّه » porte la même confusion que Q3 (la chose sentie est hors du moi).

Remplacement :
- b : `ذات تعي وجودها بإحساسها، وهي غير ما يُحدث فيها ذلك الإحساس`
- clé inchangée.

## Re-vérification

Dix questions et un titre relus après correction (2026-12-24), questions re-résolues avant relecture des clés : 05 Q3 a b d ; Q4 c d a b ; Q6 b · 06 Q3 l1-r3 l2-r1 l3-r2 ; Q6 b · 07 Q5 c · 08 Q3 a c e ; Q5 b ; Q6 c · 09 Q5 a. Toutes conformes aux clés. Ce n'est plus une lecture à l'aveugle : l'auditeur avait proposé une partie des textes.

**OK** : 05 Q3, 05 Q6, 06 Q3, 07 Q5, 08 Q3, 08 Q5, 08 Q6, 09 titre, 09 Q5.

**Restent deux points :**

### MAJOR — 05 Q4 : ordre pas tout à fait unique

Sans démonstratif, rien dans « a » ne dit qu'elle dépend de « d ». Un élève sans le texte peut défendre c, a, d, b : être affecté fait conclure à d'autres êtres, puis on distingue la sensation de sa source. Il faut remettre la dépendance dans le contenu, sans démonstratif. L'ordre c, d, a, b devient le seul défendable ; clé et explication inchangées.

- a : `الاستنتاج من غرابة المصدر أنّ ثمّة كائنات أخرى`

### MINOR — 06 Q6 : fin de la clé

Le remplacement proposé par l'audit (« كيان لا ينقسم ») contredisait bien Morin, dont le noyau est lui-même composé : erreur de l'audit. La nouvelle clé est juste, mais « يحفظ تعارضها » s'accorde mal avec « متآلفة » dans l'extrait affiché. Le texte dit que les moi ne se mélangent pas (« لا يخالط بعضُها البعضَ الآخر »). Clé et explication inchangées ; longueur 52, entre 45 et 58.

- b : `وجوه متباينة كلّها منها، يضمّها مركز واحد ولا يمزجها`
