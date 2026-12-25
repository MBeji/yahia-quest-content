# Audit des ajouts, chapitres 12, 15, 16, 17 (commits 23d23328 et c40b44bb)
Critique : 0. Majeur : 6. Mineur : 13. Les 7 clés sont justes, une seule réponse défendable pour chacune.
Sources ouvertes : 101612 p.105-110 ; 101611 p.76-78, 86-88, 140-143 ; 501603 p.21.

## Chapitre 12 : تمييز الجملة — à corriger (2 majeurs, 4 mineurs)
La règle « لرفع الإبهام عن الاسم أو الجملة » est bien celle de l'encadré p.107, sans exemple imprimé.

### 12-M1 MAJEUR, cours.md, propriete : le second exemple ne répond pas à la question enseignée
Le cours enseigne « … في ماذا؟ ». « امتلأَ القلبُ في ماذا؟ » ne va pas (on dit « بماذا؟ »).
`ومثلُه: «امتلأَ القلبُ **فرحًا**».` → `ومثلُه: «اختلفَ الأخوانِ **رأيًا**» (اختلفا في ماذا؟).`

### 12-M2 MAJEUR, misconceptions.json : le message du tag `arabe.tamyiz.bila-mubham` contredit l'ajout et la clé de 05 Q7
Message actuel : « لا اسمَ مبهَمًا قبلَها… (عدد، مقدار)، فإن لم تجدْه فلا تمييز ». Or la clé « حَسُنَ الولدُ خُلُقًا » n'a ni nombre ni mesure avant elle : l'élève qui choisit a ou b reçoit une règle qui exclut la bonne réponse. Corriger les trois libellés (le tag peut alors rester sur Q7 a, b et sur 07 Q6 b) :
- ar : `تعدُّ تمييزًا كلمةً لا ترفعُ إبهامًا: ابحثْ أوّلًا عن الاسمِ المبهَم (عدد، مقدار) أو الجملةِ المبهَمة، فإن لم تجدْ إبهامًا فلا تمييز`
- fr : `Tu prends pour un تمييز un mot qui ne lève aucune ambiguïté : cherche d'abord un nom ambigu (nombre, mesure) ou une phrase ambiguë`
- en : `You take for a تمييز a word that clears up no vagueness: first look for a vague noun (number, measure) or a vague sentence`
À défaut, retirer les deux misconceptionTag de 05 Q7.

### 12-m3 mineur, 07-exams…wazaif Q6, explication (point demandé) : raison incomplète, à remplacer
`ولا مبهَمَ قبلَه ليكونَ تمييزًا، ولا ناسخَ في الجملةِ.` → `وليسَ تمييزًا، لأنّه من لفظِ الفعلِ نفسِه ويبيّنُ كيفَ رحّبوا، ولا يرفعُ إبهامًا عن اسمٍ ولا عن جملة. ولا ناسخَ في الجملةِ.`
La clé c reste juste.

### 12-m4 mineur, 03-boss Q4, fin de l'explication : même raison incomplète
`و«أثوابًا» بعدَه مفعولٌ به لا مبهَمَ قبلَه.` → `و«أثوابًا» بعدَه مفعولٌ به، لأنّه يبيّنُ ماذا باع.`

### 12-m5 mineur, cours.md : dire que ce cas n'est pas un مركّب تمييزيّ
La section et 04 Q6 / 05 Q6 font compter les مركّبات تمييزيّة ; la définition exige un مميَّز.
`وهو اسمٌ نكرةٌ منصوبٌ. ومثلُه` → `وهو اسمٌ نكرةٌ منصوبٌ. ولا مميَّزَ قبلَه، فلا مركّبَ تمييزيًّا هنا. ومثلُه`
(déduit de la définition du manuel ; le manuel ne le dit pas lui-même)

### 12-m6 mineur, 05 Q7, énoncé long qui désigne l'option c
`أيُّ جملةٍ فيها تمييزٌ يرفعُ الإبهامَ عن الجملةِ لا عن اسمِ مقدارٍ أو عدد؟` → `أيُّ جملةٍ فيها تمييزٌ يرفعُ الإبهامَ عن الجملةِ لا عن اسمٍ قبلَه؟`
Clé d, explication et difficulté 3 : justes.

Vérifié, sans contradiction : methode « من البيتِ… لا مبهَمَ قبلَها » et 04 Q4, 05 Q6 (cas avec « من », où il faut bien un nom ambigu) ; retenir ; 06 Q1-Q5 ; quiz Q1, Q2, Q5 ; 01 Q4. coursePitfalls : rien à ajouter.

## Chapitre 15 : الاستباق — à corriger (1 majeur, 4 mineurs)

### 15-M1 MAJEUR, cours.md + resume.md : l'exemple d'anticipation raconte un « retour »
Dans tout le chapitre, العودة / يعود désigne le retour en arrière (« روابطُ العودةِ إلى الماضي », « قرائن العودة »). L'exemple du استباق est « سيعودُ ماشيًا », et « سيعودُ » est donné comme indice du استباق. L'élève peut lire « سيعودُ » = استرجاع. Changer l'événement.
En outre « لم يكنْ يعلمُ أنّ… » seul n'est pas un indice (« لم يكنْ يعلمُ أنّ أخاه خرجَ » parle du passé) : garder le « س ».
- définition : `ثمّ يعودَ إلى ما كانَ يرويه.` → `ثمّ يتابعَ ما كانَ يرويه.`
- exemple : `**لم يكنْ يعلمُ أنّه سيعودُ ماشيًا وهو يدفعُها.**` → `**لم يكنْ يعلمُ أنّ المطرَ سيفاجئُه في منتصفِ الطّريق.**`
- étape 1 : `1. **العودةُ ماشيًا لم تقعْ بعدُ**، **لأنّ** أيمنَ ما زالَ ينطلقُ بدرّاجتِه.` → `1. **المطرُ لم ينزلْ بعدُ**، **لأنّ** أيمنَ ما زالَ في بدايةِ الطّريق.`
- étape 2 : `**الرّاوي أخبرَنا بها مسبقًا**` → `**الرّاوي أخبرَنا به مسبقًا**`
- propriete : `(«سيعودُ»، «لم يكنْ يعلمُ أنّ…»)` → `(«سيفاجئُه»، «لم يكنْ يعلمُ أنّه سـ…»)`
- resume.md : `(«لم يكنْ يعلمُ أنّه سيعودُ…»)` → `(«لم يكنْ يعلمُ أنّ المطرَ سيفاجئُه»)`

### 15-m2 mineur, 02-revision Q7 : clé reconnaissable à la formule du cours
« ولم يكنْ يعلمُ أنّ… ستـ » reprend la formule du cours ; aucun distracteur ne la porte.
- a (clé) : `وبعدَ ساعةٍ ستنقطعُ الكهرباءُ عن الحيِّ كلِّه.`
- c : `ولم يكنْ يعلمُ أنّ أخاه خرجَ من البيتِ قبلَ ساعة.`
- b et d inchangés.
- explanation : `«ستنقطعُ» حدثٌ لم يقعْ بعدُ أعلنَه الرّاوي مسبقًا، فهو استباق. «كانَ قد أنهى… قبلَ العشاء» رجوعٌ إلى ما مضى، أي استرجاع. وخروجُ الأخِ وقعَ «قبلَ ساعة»، فهو أيضًا ممّا مضى، ولو لم يعلمْ به سليم. و«في تلكَ اللّحظة» حدثٌ يقعُ في الوقتِ نفسِه لا بعدَه.`

### 15-m3 mineur, propriete : pronom sans antécédent
`**كيفَ أفرّقُ بينَهما؟**` → `**كيفَ أفرّقُ بينَ الاسترجاعِ والاستباق؟**`

### 15-m4 mineur, Q8 : difficulté 3 surestimée
« بعدَ أسبوع » donne l'ordre, trois événements seulement. `"difficulty": 3` → `"difficulty": 2`. Le misconceptionTag de l'option a (ordre du texte) est exact.

### 15-m5 mineur, methode de « أنتجُ نصّي », étape 4 (guide p.21 : مفارقة = استرجاع أو استباق)
`وتصرّفْتُ في ترتيبِ الزّمنِ بعودةٍ إلى الماضي؟` → `وتصرّفْتُ في ترتيبِ الزّمنِ بعودةٍ إلى الماضي أو باستباق؟`

Conforme : définition, « مفارقة سرديّة » (501603 p.21), cohérence avec le chapitre 14. coursePitfalls : rien à ajouter (tartib-an-nass-wal-waqi3 y est déjà).

## Chapitre 16 : التّشبيه — à corriger (1 majeur, 2 mineurs)

### 16-M1 MAJEUR, 02-revision Q8 : clé repérable à sa forme
a, b, c commencent par « أنّ » ; d est la seule sans « أنّ ». a et b sont en plus absurdes. Et « أباهُ / أبيهِ » alors que la phrase dit « أبي ». Options :
- a : `خفّةَ الأبِ وسرعتَه في صعودِ الدَّرَج`
- b : `ثقلَ القفّةِ وكثرةَ ما فيها من الخضر`
- c : `طولَ الأبِ وضخامةَ جسمِه أمامَ الدَّرَج`
- d (clé) : `شدّةَ تعبِ الأبِ وقوّةَ صوتِ أنفاسِه`
- explanation : `شُبِّهَ الأبُ وهو يلهثُ بقطارٍ قديمٍ يُصدرُ صوتًا قويًّا ويتقدّمُ بصعوبة، فالصّورةُ تُبرزُ التّعبَ وصوتَ الأنفاس. ومَن يلهثُ كقطارٍ «قديمٍ» ليسَ خفيفًا ولا سريعًا. وثقلُ القفّةِ تذكرُه كلمةُ «الثّقيلة»، لا التّشبيه. ولا كلمةَ في الجملةِ عن طولِ الأبِ أو ضخامةِ جسمِه.`

### 16-m2 mineur, Q7 : il suffit de repérer l'outil ; difficulté réelle 1
Au choix `"difficulty": 1`, ou (préférable) un distracteur où « مثل » donne un exemple :
- d : `أحبُّ الحيواناتِ الأليفةَ مثلَ القطِّ والأرنبِ والعصفور.` ; prompt : `أيُّ جملةٍ فيها تشبيه؟`
- fin de l'explication, à la place de « والرّابعةُ… بشيء » : `و«مثل» في الرّابعةِ تعطي أمثلةً من الحيواناتِ الأليفة، ولا تشبّهُ شيئًا بشيء.`
- dans ce cas, ajouter au cours après « لكي أفهمَ التّشبيهَ أسألُ… » : `وأنتبه: «مثل» قد تعطي أمثلةً فقط: «خضرٌ **مثلُ** الجزرِ واللّفت»، فلا تشبيهَ فيها.`

### 16-m3 mineur, tableau du cours : la réponse à « بمَ نشبّهُه؟ » demande la préposition
Colonne 3 : `الثّلج` → `بالثّلج` ; `الرّعد` → `بالرّعد` ; `العمود` → `بالعمود`.

Conforme : questions du manuel « بمَ شبّه… ؟ لماذا لجأ إلى هذا التّشبيه ؟ » (101611 p.78, 88) bien servies ; exemples originaux ; aucun exemple ne donne une clé. coursePitfalls : rien à ajouter.

## Chapitre 17 : المشهد المسرحيّ — à corriger (2 majeurs, 3 mineurs)

### 17-M1 MAJEUR, cours.md l.178-179 (texte ancien) contredit la nouvelle section
« لن تُعيدَ الكلامَ بالعارضاتِ كما في المسرح » : or la nouvelle section enseigne, à raison, qu'au théâtre il n'y a pas de عارضة.
Ligne 179 : `تُعيدَ الكلامَ بالعارضاتِ كما في المسرح، بل ترويه أنتَ.` → `تُعيدَ الكلامَ بالعارضاتِ كما في القصّة، بل ترويه أنتَ.`

### 17-M2 MAJEUR, définition : il manque l'absence de فعل القول
L'exercice du manuel (101611 p.142-143, q.5) fait trier cinq traits, dont « استعمال أفعال القول », à écarter. Le chapitre porte sur les أفعال القول et l'explication de Q7 s'appuie sur « قالَتْ », mais le cours ne le dit pas. « ركحيّة » n'est pas expliqué non plus.
- cours : `قولُها، بلا عارضة. وبينَ قوسَين **إشاراتٌ ركحيّة** تبيّنُ` → `قولُها، بلا فعلِ قولٍ ولا عارضة. وبينَ قوسَين **إشاراتٌ ركحيّة** (الرّكحُ خشبةُ المسرح) تبيّنُ`
- resume : `ثمّ قولُها بلا عارضة` → `ثمّ قولُها، بلا فعلِ قولٍ ولا عارضة`

### 17-m3 mineur, exemple « في قصّة » : حركة manquante
`> فضحكَ الجدُّ وقال:\` → `> فضحكَ الجدُّ وقالَ:\`

### 17-m4 mineur, Q7 option d : « (كما ترى أمّي) » obscur, distracteur faible
- d : `قالَتْ منى (وهي تبتسم): ما أجملَ هذا الصّباح!`
- fin de l'explication : `وفي الرّابعِ يقدّمُ الرّاوي القولَ بـ«قالَتْ».` → `وفي الرّابعِ قوسانِ أيضًا، لكنّ الرّاويَ هو الّذي يقدّمُ القولَ بـ«قالَتْ».`

### 17-m5 mineur, Q8 explication : tournure lourde, « وهي » ambigu
`فالممثّلُ لا ينطقُها، ولا يوجدُ راوٍ في المسرحيّةِ يحكي بها، وهي فعلٌ يدلُّ على طريقةِ الكلامِ لا اسمُ شخصيّة.` → `فالممثّلُ لا ينطقُها، ولا راويَ في المسرحيّةِ ليرويَ خبرًا، و«يهمس» فعلٌ يدلُّ على طريقةِ الكلامِ لا اسمُ شخصيّة.`

Conforme : absence de narrateur, nom avant chaque réplique, pas de مطّة, إشارات ركحيّة. coursePitfalls : rien à ajouter (aucun bloc piège nouveau, aucun tag du registre ne correspond).

Non fait : content:check et lot-lint n'ont pas été lancés par l'auditeur.
