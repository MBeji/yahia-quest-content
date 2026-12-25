# Audit `02-hamasa-abu-tammam` : **NE PART PAS** (5 BLOCKER, 8 MAJOR)

**Contrôles**
- **Questions** : 29 re-résolues (quiz 5, exercices 24). Une clé est fausse (defi q4) et une autre contredit la règle du cours (revision q4).
- **Citations** : 204 passages « … » comparés à la fiche par script, puis à l'œil. Pages 38, 41 et 42 vues en image, 29 et 44 relues en couche texte. Aucun vers inventé ni mal attribué ; une citation revocalisée (B5).
- **Moteur** : `content:qa:strict` 0 erreur, rien sur ce chapitre. `content:tranche` passe, mais relève deux clés strictement les plus longues (boss q2, revision q2).
- **Longueurs** : celles des clés de remplacement sont mesurées en caractères ; aucune n'est strictement la plus longue. Aucun fichier modifié.

**Les points que tu avais désignés**

| Point | Résultat |
|---|---|
| تصدير, texte 5 v.9 | La figure est juste, la position annoncée est fausse : B1 |
| الصفائح/الصحائف | Rien à corriger : l'effet est marqué « (قراءة) » et n'est pas testé |
| Texte 5 v.5 | M1 |
| Texte 5 v.10 | Clé prouvée par « مدبرا » et « سوء ظنّ » ; seulement m1 |
| Texte 3 v.16 | M2 |
| Texte 4 v.10 | M3 |

## BLOCKER

**B1. `cours.md`, tableau « الجناس والتكرار », ligne تصدير.** « الكَرْب » n'est pas « في آخر الصدر » : le صدر finit par « قَلبَهُ ». Remplacer la 3ᵉ cellule par :
> « الكَرْب » في حشو الصدر يعود في القافية

**B2. `04-defi.json` q4 (الدهر).** La clé fait du Temps celui qui hait après avoir aimé.
- Tel qu'il est vocalisé p.41 (« أَبْغَضَ الدَّهْرُ »), le verbe n'a pas de complément, et « لفَقْدِهِ » veut dire « à cause de sa perte ».
- La construction ne tient qu'au passif : on hait le Temps parce qu'il a pris le mort, on l'aimait de son vivant.
- C'est mon analyse grammaticale. Je n'ai pas trouvé de commentaire en ligne pour la confirmer. Dans le doute, le vers n'est pas interrogeable.

Remplacer toute la question par le vers suivant de la même page (difficulty 3, clé d) :
- prompt : `يقول في رثاء الطوسيّ بيتا من خارج الأبيات المختارة: « وكَيْفَ احْتِمالِي للسَّحَابِ صَنِيعَةً ‖ بإسْقَائِهِ قَبْرًا وفي لحْدِهِ البَحْر ». كيف ترفع صورة البحر منزلة المرثيّ؟`
- a : `المدفون غرق في البحر، فلا يبلغ المطر موضع قبره` (`arabe.hamasa.lafz-kharij-al-bayt`)
- b : `المدفون بخل بمائه، فصار السحاب أكرم منه وأنفع` (`arabe.hamasa.ma3na-ghayr-madhkur`)
- c : `المدفون نسيه أهله، فلا يسقي قبره إلاّ ماء السحاب` (`arabe.hamasa.ritha-tafajju3`)
- d : `المدفون نفسه بحر، فلا فضل لمطر السحاب على قبره`
- explication : `الشاعر يستنكر أن يكون للسحاب جميل على قبر في لحده بحر: فالبحر استعارة للمرثيّ، يوحي بسعة عطائه. ومن يحمل البحر على الماء الحقيقيّ يجعله غريقا، والطوسيّ قُتل في الحرب.`

**B3. `03-revision.json` q4 (أديم الدين).** L'explication dit que la peau « لم يُذكر », alors que « أديم » EST la peau. Et la clé « تجعل الدين جلدا » cite les deux termes : selon le `::: piege` du cours (« إذا ذُكر الطرفان معا فأنت أمام تشبيه »), ce serait un تشبيه.
- clé b : `استعارة تجعل الدين كائنا حيّا شُفي جلده من الجرب`
- explication : `« أديم » هو الجلد و« جُرْبُ » وصف بمرض يصيب الجلد: فالدين صُوّر كائنا حيّا، ولم يُذكر هذا الكائن بل ذُكرت لوازمه، فهي استعارة. ولا يصحّ التشبيه لأنّ المشبّه به غائب ولا أداة في البيت. والمعنى أنّ النصر أزال ما أصاب الدين من أذى.`

**B4. `04-defi.json` q1, explication.** « يجعله ساعة سابقة للفتح » place la maturation avant la prise de la ville. C'est la thèse des astrologues, l'inverse de la clé. Remplacer la 1ʳᵉ phrase par :
> « قَبلَ نُضجِ التّينِ وَالعِنَبِ » يأخذ موعد المنجّمين ويجعل الفتح سابقا له، فيكذّبهم بالوقائع.

**B5. `03-revision.json` q5, explication.** Citation retouchée : « الحِصارُ حِصارُ ». Le vers (p.29) porte « الحِصارِ حِصارُ ». Remplacer par `« الحِصارِ حِصارُ »`.

## MAJOR

**M1. `quiz.json` q3 (texte 5 v.5).** Le vers isolé ne prouve pas la peur : rien n'y exclut une « صيحة فرح » (option b). L'explication ignore aussi « السَقْبُ ».
- prompt : `في وصف بلاد الروم بعد فرار قائدها أمام خالد يقول: « كَأَنَّ بِلادَ الرُّومِ عُمَّت بِصَيْحَةٍ ‖ فَضَمَّت حَشاها أَو رَغا وَسْطَها السَقْبُ ». ما أثر الصورة في المعنى الحماسيّ؟`
- explication : `القائد فارّ، والصيحة تعمّ البلاد فتضمّ حشاها كمن يفزع فينكمش، و« السَقْبُ » ولد الناقة يزيد رغاؤه المشهد صياحا. فالأرض كلّها تشارك في الرعب، وبذلك تعظم هيبة الجيش. ولا يستقيم معنى الترحيب مع فرار القائد، ولا ذكر لتراجع المسلمين.`

**M2. `quiz.json` q4 (texte 3 v.16).** La clé attribue au جناس ce que fait la comparaison. « الجِمالَ » et « الجَمّال » sont tous deux dans le second hémistiche : ils relient le chamelier à ses bêtes, pas بابك au chamelier. « الصوت يشدّ طرفي المقارنة » est donc faux. L'énoncé ne dit pas non plus de qui on parle.
- prompt : `في « يوم أرشق » يقول عن بابك وأتباعه: « بَرَزَتْ بِهِم هَفَواتُ عِلْجِهِمُ وَقَدْ ‖ يُردي الجِمالَ تَعَسُّفُ الجَمّال ». كيف يخدم الشطر الثاني، بجناسه بين « الجِمالَ » و« الجَمّال »، معنى البيت؟`
- options inchangées ; explication : `الشطر الثاني مثَل يفسّر الأوّل: كما يُهلك تعسّف الجمّال إبله أهلكت هفوات العلج أصحابه. والجناس يصل لفظ السائق بلفظ ما يسوقه، فيبرز أنّ الهلاك جاء من القائد نفسه. فليس نغمة زائدة، ولا مدح للقائد في البيت.`

**M3. `quiz.json` q5 (texte 4 v.10).** La clé « وعاد بالأجر » est fausse au sens littéral : il est mort. L'énoncé dit « قائده » (الطوسيّ n'est pas le chef d'أبو تمّام) et ne parle pas de combat, sur lequel repose la clé.
- début du prompt : `يقول أبو تمّام في رثاء الطوسيّ الذي قُتل في الحرب: « … »` (vers inchangé)
- clé b : `يجعل موته في القتال كسبا: خرج محمودا ونال الأجر بعده`

**M4. `cours.md`, même tableau, ligne ترديد.** L'hémistiche cité ne contient qu'une fois « نفس » : la répétition annoncée ne se voit pas. Citer le vers entier :
> « مَضى مُدبِراً شَطرَ الدَّبُورِ وَنَفسُهُ ‖ عَلى نَفسِهِ مِن سوءِ ظَنٍّ بِها إِلْبُ »

**M5. `02-boss.json` q6.** L'explication nie l'opposition الأرض/السماء, qu'un professeur défendrait comme طباق. L'étiquette `did-ma3ruf-ghayr-madhkur` est fausse, car les deux mots sont dans le vers.
- option a : étiquette `arabe.hamasa.ma3na-ghayr-madhkur`
- dernière phrase de l'explication : `والأرض والسماء متقابلتان في المعنى، لكنّ الشاعر يضمّهما معا إلى ملكه ولا يصوّر بهما معركة ولا معسكرين، ولا يشبّه إحداهما بالأخرى.`

**M6. `03-revision.json` q6 (ضَرْب).** La clé exige la glose « خفيف اللحم », absente du cours et de l'énoncé.
- prompt : ajouter après le vers `(ضَرُبَ الرجل: خفّ لحمه)`
- a : `تكرار لمعنى واحد هو ضرب السيف يؤكّد به كثرة القتل`
- clé c : `جناس: الأوّل وصف لخفّة جسم الفتى والثاني فعل السيف`
- b : étiquette `arabe.hamasa.ma3na-ghayr-madhkur` ; difficulty 2

**M7. Clés strictement les plus longues.**
- boss q2, c : `أنّه ثبت ولم يمت حتّى استنفد سيفه ورماحه في ساحة القتال`
- revision q2, c : `انتقال من رواية الأحداث إلى مخاطبة الخليفة وأثر نصره`

**M8. `cours.md`, section 1.** « المنجّمون » revient deux fois (tableau et `::: verifie`) sans que le cours dise qui ils sont. Ajouter à l'ancrage, avant « أين تبدأ المقاطع » :
> قبل فتح عمّوريّة قال المنجّمون إنّ الزمان غير موافق، فلم يلتفت المعتصم إلى قولهم وفتحها (ص 23).

## MINOR

- **m1. quiz q2** : « إِلْبُ » n'est pas expliqué. Ajouter à l'explication : `و« إِلْبُ » أي مجتمعة عليه بالعداوة.`
- **m2. quiz q1** : deux distracteurs faibles.
  - a → `لأنّ عدد الأبيات قبله يساوي عدد الأبيات التي تأتي بعده`
  - c → `لأنّ البيت الثاني ينقلنا إلى معركة أخرى غير حرب الروم` (étiquette `arabe.hamasa.marahil-khalt`)
  - fin de l'explication → `أمّا تساوي عدد الأبيات فليس معيارا، والحرب هي نفسها، ولا حديث فيه عن الشاعر.`
- **m3. boss q1** : « نقلها » est faux, il en est l'auteur. → `من الأبيات التي قالها أبو تمّام في واقعة عمّوريّة`
- **m4. boss q3** : dans la clé, le sujet de « فيمضي » est ambigu. → `القائد الروميّ يطلب الصلح بالكتب فيمضي خالد ولا ينثني`
- **m5. boss q4** : « تزداد كلّ منهما بالأخرى رونقا » va un peu au-delà du vers, qui dit le mélange. Défendable ; à garder ou à resserrer.
- **m6. revision q1**
  - a : faute de langue → `نجاة بابك من الخيل بعد أن كادت تدركه`
  - e : ambiguïté → `خروج بابك من الحَزْن (الأرض الغليظة) إلى السهل`
- **m7. revision q5** : « في بيت آخر » n'est pas autonome. → `في مدحيّة أبي سعيد الثغريّ يقول عن القسطنطينيّة:`
- **m8. pratique q2, q3, q5** : elles reprennent des vers déjà commentés dans le cours. Tolérable en d1. Pour q2, clarifier la fin de l'explication → `ولو كان خالد هو الفارّ لناقض البيت غرض المدح.`
- **m9. pratique q6** : dans l'énoncé, remplacer les deux « أو » par « و ».
- **m10. defi q1-q3, boss q6** : séparateur `**` au lieu de `‖`, à uniformiser (risque d'être lu comme du gras).
- **m11. defi q5** : d2 après quatre d3, la rampe redescend. La placer en tête du fichier.
- **m12. cours, `verifie` 1** : « السيف ورمحه » → `السيوف والأرماح`
- **m13. cours, رثاء, `propriete`** : « ويبقى خبره » est donné comme le sens du vers. → `أي إنّ الكريم لا يطول عمره؛ ويقرأ الكتاب في البيتين الأخيرين صفة الخلود (ص 40).`
- **m14. cours, `propriete` du الطباق** : ajouter `(ص 45)` après « سامي سويدان », et dans celle du الإيقاع `(ص 44)` après « درويش ».

**À reporter dans la fiche C02 (hors chapitre)** : signaler comme vocalisations douteuses, à ne pas interroger, « أَبْغَضَ / يُحِبُّ » (p.41) et « غَدًا غَدوَةً » (p.38 v.10, imprimé ainsi, attendu غَدا).
