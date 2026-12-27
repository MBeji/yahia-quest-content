# Audit — 41-barazil-tabayunat (G21, manuel 206422P02 p. 255-268 ; glossaire p. 313 et 316)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 13 MAJOR, 19 MINOR ; tous les remplacements sont prêts et testés ensemble.
**Résolution avec le cours seul** : 30 questions sur 30 conformes aux clés, aucune clé fausse. Limite : la fiche s'est affichée dans la même série de lectures que le cours ; les réponses ont été écrites avant l'ouverture des clés et des explications.
Pages lues à l'image : tome 2, p. 229, 233, 243, 252, 255 à 268, 277, 313 et 316. Vérifiée dans la fiche seulement : tome 1, p. 35.
Chapitre livré (`controle.py`) : clé la plus longue 2/23 (9 %), la plus courte 4/23 (17 %).
Remplacements appliqués ensemble sur une copie hors dépôt : mesures identiques, 2/23 et 4/23 ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons --strict` et `auditLesson` sans erreur ; notions de 43 à 60 lignes ; carte et schéma rendus et regardés. Les questions réécrites ont été relues et résolues par l'auditeur, qui les a aussi écrites : une seule réponse défendable chacune, mais ce n'est pas une résolution en aveugle.

## Les points à trancher

1. **Carte p. 261, contrôlée par calcul sur le PDF vectoriel.** Contour identique au caractère près à `bresil/contour.svg`. Une seule échelle ramène les 8 villes du livre sur celles du croquis, à 0.5 unité près. Surfaces jaune et rose : écart moyen 0.9 et 1.1 unité (maximum 5), dû au contour partagé, le livre dessinant le pays autrement p. 261. Flèches de migration 3 sur 3, front 1 ligne et 3 flèches, 11 hachures sur 11, extrémités à 1 unité près, sauf 4 hachures raccourcies de 3 à 6 unités pour rester dans le pays. Légende : 4 classes de surface, 3 de villes, 2 de dynamiques, toutes présentes ; 4 intertitres sur 5 (m18). Le centre des cinq noms de région tombe dans sa zone. Échelle omise à raison : le pays y ferait environ 6000 km de large.
2. **Schéma p. 262** : 2 flèches noires, 4 roses, 1 bleue, 4 orange, 9 entrées de légende : conforme ; deux étiquettes à déplacer (m19). Figures 1 et 2 : toutes les valeurs sont justes et les barres proportionnelles.
3. **Doc 2, source 2006 pour des données 2007** : à dire à l'élève (M3). Le défi Q1 s'en tient à 2001-2007 et le dit : accepté.
4. **13 % de la richesse ou 12.5 % du revenu** : bien traité dans le `::: piege`. Rien à changer.
5. **Le Sud, centre ou « طرفي مندمج »** : le cours donne les deux et la période du schéma (1930-1990). Correct ; une phrase à réécrire (m15).
6. **Doc 15** : la comparaison du journaliste avec des bandes criminelles n'est pas reprise ; bon choix, à garder. Le chiffre de 51 % est attribué au militant.
7. **Formules fortes (M13).** « فئة مهيمنة من البيض » et « عمليات إبادة » sont exactes (p. 264). La première porte l'explication du manuel, à garder entre guillemets avec sa portée. La seconde n'est pas indispensable à la réponse d'un élève : elle reste citée, avec une formulation factuelle à employer. Aucune question ne porte sur elles, et aucune ne fait choisir un propos dévalorisant sur un groupe.
8. **« شرح منّا »** : deux mentions fausses (M2), une à remplacer (m10). Les autres (الخوصصة, التهجين, الزراعة الأحادية, التهيئة الترابية, composantes de l'IDH) sont légitimes : aucune définition trouvée dans les fiches des deux tomes ni dans le glossaire.
9. **Calculs refaits** : 23.6 + 22.3 + 34 = 79.9 ; 8.5 + 1.8 + 0.4 = 10.7 ; doc 7 à 100 dans les deux séries ; 42.6 + 14.6 = 57.2 ; 56.8 + 16.3 = 73.1 ; 12.5 / 0.294 = 42.5 ; 100 - 49.4 = 50.6 ; 22.3 + 34 = 56.3 ; doc 12 à 100 pour la surface et le PIB, 99.9 pour la population. Tous justes.
10. **Citations listées par `controle.py`** : phrases d'élèves ou de méthode, sauf « اصطبغت بلون البشرة », dont l'ordre est modifié (m5). « أرض بلا سكّان » est au cas près dans le livre (M6).
11. **Cohérence et doublons** : aucun doublon avec les questions des chapitres 19 à 40 (comparaison automatique, puis lecture des énoncés de 39 et 40). Une contradiction avec le chapitre 40, sur la main-d'œuvre du café (M7).
12. **Acceptés** : neuf notions pour un plafond de huit, comme aux chapitres 33 à 40 ; le défi Q6, proche du cours.

**À ajouter aux « Anomalies » de `parts/G21.md`** : (audit 41) doc 2, la part du 1 % perd 16.6 points de 1990 à 2001 puis 1.4 de 2001 à 2007, alors que la p. 264 dit que le progrès n'a pas réduit la concentration du revenu : valeur de 1990 à ne pas interroger ; doc 8, la répression vise les dirigeants du MST, les assassinats des paysans pauvres ; doc 11, l'absence de services est décrite à Santa Marta, pas dans toutes les favelas ; doc 7, classes sans unité, l'hectare vient de la p. 265 ; p. 264, « عمليات إبادة » sans date ni source ; p. 268, « أرضا بلا سكّان » sans auteur, contredit par les terres des peuples autochtones citées dans la même page ; n° 18 (café et esclaves, p. 252), maintenant dit à l'élève ; القطاع غير المهيكل défini p. 277 et سوء التنمية expliqué p. 229 ; doc 16, échelle fausse (pays large d'environ 6000 km pour environ 4300, connaissance extérieure).

## BLOCKER

Aucun.

## MAJOR

### M1

`cours.md` — Fait déformé, p. 257 (doc 8). Le journal dit que les dirigeants du mouvement ont subi une répression, et que les assassinats ont visé des paysans pauvres. Le cours fait assassiner les dirigeants.

Remplacer :

```
وتعرّض قادتها للقمع والاغتيال.
```

par :

```
فتعرّض قادتها، حسب الصحيفة، إلى القمع، وتعرّض فلاحون فقراء إلى الطرد والاعتقال والاغتيال.
```

### M2

`cours.md` — « شرح منّا » alors que le manuel définit le terme : القطاع غير المهيكل, encadré p. 277 ; سوء التنمية, expliqué p. 229 et déjà attribué au manuel par le chapitre 39.

Remplacer :

```
**سوء التنمية** (شرح منّا) : نموّ لا تعمّ فائدته كلّ فئات المجتمع ولا كلّ الأقاليم.
```

par :

```
**سوء التنمية** (مقدّمة المحور، ص 229) : تنمية غير متوازنة، أي تطوّر اقتصادي لا تعمّ فائدته كلّ فئات المجتمع ولا كلّ الأقاليم.
```

Remplacer :

```
**القطاع غير المهيكل** (شرح منّا) : أنشطة تعمل خارج التنظيم والتصريح الرسميين.
```

par :

```
**القطاع غير المهيكل** (ص 277) : من تعاريفه في الكتاب «قطاع ينشط خارج الأطر القانونية»، ويسمّى أيضا القطاع غير الرسمي.
```

### M3

`cours.md` — Doc 2, p. 255 : ni numéro de document, ni page, ni source, et l'écart entre la source (2006) et la dernière colonne (2007) n'est pas dit à l'élève. Surtout, la part du 1 % passe de 30.5 à 13.9 % entre 1990 et 2001, alors que le texte p. 264 dit que le progrès n'a pas réduit la concentration du revenu : le cours donne la série sans un mot (règles 21, 31, 54).

Remplacer :

```
**توزّع الدخل** (الحصّة من الدخل الوطني) :
```

par :

```
**توزّع الدخل** (الوثيقة 2، ص 255 : الحصّة من إجمالي الدخل الوطني ؛ المعهد البرازيلي للجغرافيا والإحصاء. طُبعت سنة المصدر 2006 والعمود الأخير 2007 : انسب كلّ رقم إلى سنة عموده) :
```

Remplacer :

```
والدنمارك (24.7%).
```

par :

```
والدنمارك (24.7%). ونزلت حصّة 1% الأغنى (الوثيقة 2) كثيرا بين 1990 و2001، ثم ببطء. أمّا النصّ (ص 264) فيقول إنّ التحسّن «لم يخفّف من حدّة تركّز الدخل»، ولا يفسّر الفرق : اذكر الأمرين. والثابت أنّ التركّز بقي شديدا سنة 2007.
```

### M4

`cours.md` — Citation isolée, p. 256 (doc 6). Hors de son passage, la phrase sur la « couleur » de la pauvreté se lit comme une généralisation ; l'auteur critique l'État, qui n'a pas construit d'écoles pour les enfants d'esclaves (règle 29). Le passage exact qui porte l'argument suffit. Le manuel imprime « ك. بوارك » : le prénom est une connaissance extérieure.

Remplacer :

```
> «وإنّ لون الفقر لا يزال الأسود.»
```

par :

```
> «فلئن حصل أبناء العبيد على حقّ التعلّم فإنّنا لم نبن لهم المدارس، ولئن تركوا الأكواخ فإنهم انتقلوا للعيش داخل الفافيلاّت.»

يحمّل بوارك الدولة المسؤولية : فالقضاء على العبودية، في رأيه، لم يكتمل بعد إلغائها.
```

Remplacer :

```
(كريستوفام بوارك، وزير
```

par :

```
(ك. بوارك، وزير
```

### M5

`cours.md` — Violence urbaine, p. 266. Le manuel l'attribue à « حدّة الفوارق الاجتماعية داخل المدن ». Le cours la donne comme « résultat » du face-à-face favela / quartiers riches, sans la cause : l'élève peut l'attribuer aux habitants des favelas. Même correction dans le résumé (M5b).

Remplacer :

```
**الانعكاسات :** العنف الحضري : الإجرام وتجارة المخدّرات وأطفال الشوارع.
```

par :

```
**الانعكاسات :** يردّ الكتاب تنامي العنف الحضري (الإجرام وتجارة المخدّرات) وظاهرة أطفال الشوارع إلى **حدّة الفوارق** داخل المدن، ولا ينسبها إلى سكّان حيّ بعينه.
```

Remplacer :

```
تقابلها أحياء غنيّة ؛ والنتيجة عنف حضري.
```

par :

```
تقابلها أحياء غنيّة ؛ وحدّة الفوارق تغذّي العنف الحضري.
```

### M5b

`resume.md` — Suite de M5.

Remplacer :

```
تجاور أحياء غنيّة ؛ عنف حضري وأطفال شوارع.
```

par :

```
تجاور أحياء غنيّة ؛ حدّة الفوارق تغذّي العنف الحضري وظاهرة أطفال الشوارع.
```

### M6

`cours.md` — « أرض بلا سكّان », p. 268. La formule est donnée comme la fonction de l'Amazonie, sans attribution, alors que la même page parle des terres réservées aux peuples autochtones. L'élève doit savoir qu'elle ne décrit pas un espace vide.

Remplacer :

```
**وظيفة «المتنفّس» :** «أرض بلا سكّان لسكّان بلا أرض» : تستوعب بطالة
```

par :

```
**وظيفة «المتنفّس» :** يورد الكتاب (ص 268) عبارة «أرضا بلا سكّان لسكّان بلا أرض» دون ذكر صاحبها ؛ ولا تعني أنّ المجال كان خاليا، فالصفحة نفسها تذكر أراضي مخصّصة لقبائل الهنود. وأمازونيا، حسب الكتاب، تستوعب بطالة
```

### M7

`cours.md` — Contradiction interne du manuel et contradiction avec le chapitre 40 : p. 266 et doc 19, le café repose sur le travail salarié ; p. 252, les esclaves africains ont aussi fourni la main-d'œuvre des plantations de café (le chapitre 40 l'enseigne). Le cours n'en dit rien, et le défi Q2 date le « café au travail salarié » de 1850 à 1930 (voir M8). Dire aussi l'écart de dates entre le doc 19 et le texte.

Remplacer :

```
**في الجنوب الشرقي** (دورة القهوة 1850-1930) : عمل مأجور لمهاجرين أغلبهم إيطاليون،
```

par :

```
(النصّ، ص 266، يؤرّخ دورة القهوة بـ1850-1930، والوثيقة 19 بأواخر ق 19 ومطلع ق 20. ويذكر درس الدعائم، ص 252، أنّ العبيد الأفارقة اشتغلوا أيضا في مغارس البنّ : فقل إنّ القهوة اعتمدت **أساسا** على العمل المأجور.)

**في الجنوب الشرقي** : عمل مأجور لمهاجرين أغلبهم إيطاليون،
```

### M8

`exercices/04-defi.json` — Q2 : conséquence de M7 pour l'option c ; l'option a dit « على أيدي العبيد » là où le manuel nomme l'exploitation (« استغلال العبيد الأفارقة », p. 267). Les clés restent a et c.

Remplacer :

```
قصب السكّر على أيدي العبيد منذ القرن 16
```

par :

```
مغارس سكّر قامت على استغلال العبيد منذ القرن 16
```

Remplacer :

```
دورة القهوة بعمل مأجور بين 1850 و1930
```

par :

```
دورة القهوة وعمل المهاجرين المأجور قبل أزمة الثلاثينات
```

### M9

`exercices/01-pratique.json` — Q2 : l'option d « المؤشّرات الثلاثة معا » est du type « tout à la fois », exclu par les consignes, et la question réduit un écart entre deux groupes à une division. Remplacer par la lecture du périmètre du tableau (p. 256 : part DANS chaque groupe), qui est l'erreur la plus probable.

Remplacer :

```
التعليم سنة 2003 (البيض ثم غير البيض): الأمّية 7% و17%؛ المرسّمون بالمعاهد 64% و40%؛ الطلبة 46% و14%. في أيّ مؤشّر تكون النسبة الكبرى أكثر من ثلاثة أضعاف الصغرى؟
```

par :

```
في جدول التعليم لسنة 2003، نسبة الطلبة بين 18 و24 سنة 46% لدى البيض و14% لدى غير البيض. ماذا تعني 14%؟
```

Remplacer :

```
نسبة الطلبة 18-24 سنة
```

par :

```
14 طالبا من كلّ 100 من غير البيض في هذه السنّ
```

Remplacer :

```
نسبة الأمّية فوق 15 سنة
```

par :

```
14% من مجموع طلبة البرازيل هم من غير البيض سنة 2003
```

Remplacer :

```
نسبة المرسّمين 15-17 سنة
```

par :

```
14% من غير البيض يدرسون مهما كان سنّهم
```

Remplacer :

```
المؤشّرات الثلاثة معا
```

par :

```
14 نقطة تفصل بين نسبتي الفئتين
```

Remplacer :

```
46 ÷ 14 نحو 3.3، أمّا الأمّية فالنسبة 17 ÷ 7 نحو 2.4، والمعاهد 1.6.
```

par :

```
يحسب الجدول كلّ نسبة داخل الفئة نفسها ومن السنّ المذكورة: 14 من كلّ 100 من غير البيض بين 18 و24 سنة. فهي ليست حصّتهم من كلّ الطلبة ولا نسبة تخصّ كلّ الأعمار، والفارق بين الفئتين 32 نقطة.
```

Étiquettes : b, c et d → `hist.donnees.lecture-erronee`. Clé a, difficulté 1.

### M10

`exercices/03-revision.json` — Q5 : l'énoncé contient la clé (« ناشط », « زاد », « منذ تشغيل ميناء »). Garder le document (p. 260) et interroger le sens du pourcentage.

Remplacer :

```
تنقل صحيفة (2006) عن ناشط محلّي أنّ اجتثاث الغابة زاد بنسبة 51% منذ تشغيل ميناء كارغيل بسانتاريم. أيّ قراءة دقيقة؟
```

par :

```
تنقل صحيفة (2006) عن ناشط محلّي أنّ اجتثاث الغابة زاد بنسبة 51% منذ تشغيل ميناء كارغيل بسانتاريم. ما معنى هذه النسبة؟
```

Remplacer :

```
رأي ناشط في ارتفاع الاجتثاث منذ الميناء
```

par :

```
مقابل كلّ 100 هك كانت تُجتثّ صارت 151 هك
```

Remplacer :

```
الاجتثاث بلغ 51% قبل تشغيل الميناء
```

par :

```
الصوجا مسؤولة عن 51% من الاجتثاث الحاصل
```

Remplacer :

```
الرقم زيادة في الاجتثاث منذ تاريخ معيّن يقولها ناشط، لا حصّة الغابة المفقودة ولا مساحة الصوجا.
```

par :

```
الزيادة بنسبة 51% تنقل الاجتثاث من 100 إلى 151. وهي لا تقيس الغابة التي اختفت ولا مساحة الصوجا ولا نصيبها من الاجتثاث. والرقم قول ناشط، فيُنسب إليه.
```

Étiquette de d → `hist.donnees.lecture-erronee`. Clé c inchangée.

### M11

`exercices/04-defi.json` — Q3 : une seule division classée d3, troisième question du chapitre sur le PIB par habitant du doc 12 (règles 9 et 70). Remplacer par la critique d'une conclusion, p. 267 et p. 259.

Remplacer :

```
سنة 2006: ناتج الفرد 6960 دولارا بالجنوب الشرقي و2481 بالشمال الشرقي. يقول تلميذ: «ناتج الفرد بالشمال الشرقي ربع نظيره بالجنوب الشرقي». ما تصحيحه؟
```

par :

```
يضمّ الشمال الشرقي أكثر من نصف فقراء البرازيل. يستنتج تلميذ: «الفقر مشكلة الشمال الشرقي وحده». أيّ ردّ تسنده معطيات الدرس؟
```

Remplacer :

```
هو نصفه تقريبا
```

par :

```
صحيح، فالأقاليم الأخرى كلّها من المركز الغنيّ
```

Remplacer :

```
هو عُشره تقريبا
```

par :

```
خطأ، فالفقر المدقع بالبلاد نزل إلى 8% سنة 2007
```

Remplacer :

```
هو أكثر من ثلثه
```

par :

```
خطأ، فبقيّة الفقراء خارجه، ومنهم سكّان فافيلا بريو
```

Remplacer :

```
هو ثلثاه تقريبا
```

par :

```
صحيح، لأنّ ناتج الفرد فيه هو الأضعف: 2481 دولارا سنة 2006
```

Remplacer :

```
2481 ÷ 6960 نحو 0.36، أي أكثر من الثلث بقليل؛ فالربع لا يساوي سوى 1740 دولارا.
```

par :

```
أكثر من النصف لا يعني الكلّ: بقيّة الفقراء يعيشون في أقاليم أخرى، وتصف الوثيقة 11 الفقر في فافيلا بريو دي جانيرو بالجنوب الشرقي. وضعف ناتج الفرد يبيّن أنّ الإقليم أفقر، لا أنّه الفقير الوحيد. وتراجع الفقر المدقع وطنيا لا يحدّد مكان الفقراء.
```

Étiquettes : a et d → `hist.notions.generalisation-abusive`, b → `hist.donnees.lecture-erronee`. Clé c inchangée.

### M12

`exercices/02-boss.json` — Q5 : périmètre élargi, p. 259. L'absence de propreté et de santé est constatée dans la description de Santa Marta ; l'énoncé l'étend à toutes les favelas de Rio. Options et clé inchangées.

Remplacer :

```
وسنة 2002 كتبت صحيفة أنّ فافيلاّت ريو بلا نظافة ولا صحّة.
```

par :

```
وسنة 2002 كتبت صحيفة أنّ فافيلا سانتامارتا بريو بلا نظافة ولا صحّة.
```

Remplacer :

```
الوضع الموصوف جاء بعد القرار بسنوات طويلة: فالمرافق لم تعمّ.
```

par :

```
الوضع الموصوف في سانتامارتا جاء بعد القرار بسنوات طويلة، وحيّ واحد بلا مرافق يكفي لنقول إنّها لم تعمّ.
```

### M13

`cours.md` — Groupes d'origine et peuples autochtones, p. 264. Les formules sont exactes et placées sous « حسب نصّ الكتاب », mais (a) « فئة مهيمنة من البيض » peut se lire « les Blancs » : la garder entre guillemets et préciser qu'il s'agit d'une partie d'entre eux ; (b) « إبادة » est une accusation au présent, que le manuel ne date ni ne source : la citer, le dire, et donner une formulation factuelle ; (c) « الملوّنين » est inutile, le tableau dit « غير البيض ».

Remplacer :

```
- **فئة مهيمنة من البيض** استغلّت الروابط الموروثة عن عهدي **العبودية والإقطاع** وامتيازات نماذج التنمية منذ 1964 فاستأثرت بالنصيب الأكبر من ثمار القفزة.
```

par :

```
- يفسّر الكتاب ذلك بأنّ «فئة مهيمنة من البيض»، أي جزءا منهم لا كلّهم، استغلّت الروابط الموروثة عن عهدي **العبودية والإقطاع** وامتيازات نماذج التنمية منذ 1964، فاستأثرت بالنصيب الأكبر من ثمار القفزة.
```

Remplacer :

```
- ظروف العيش لدى البيض عموما أفضل ممّا هي لدى الملوّنين وخصوصا **السود والخلساء**، وهم أكثر من **ثلثي الفقراء**.
```

par :

```
- ظروف العيش لدى البيض عموما أفضل ممّا هي لدى غير البيض ؛ ويمثّل **السود والخلساء** (ذوو الأصول المختلطة، شرح منّا) أكثر من **ثلثي الفقراء** (دون ذكر السنة).
```

Remplacer :

```
- **الهنود الأمريكيون**، سكّان البلاد الأصليون (0.2% من البرازيليين)، يتعرّضون داخل **محميّاتهم** بأمازونيا لعمليات إبادة ينظّمها أحيانا بعض الروّاد والمغامرين.
```

par :

```
- **الهنود الأمريكيون**، سكّان البلاد الأصليون (0.2% من البرازيليين) : يتحدّث الكتاب، دون تاريخ ولا مصدر، عن «عمليات إبادة ينظّمها أحيانا بعض الروّاد والمغامرين» داخل **محميّاتهم** بأمازونيا. في إجابتك اكتب : «اعتداءات عنيفة على السكّان الأصليين داخل محميّاتهم»، وانسب لفظ «إبادة» إلى الكتاب.
```

## MINOR

### m1

`exercices/02-boss.json` — Q3 : « عمودين فقريين » n'est pas un terme de la méthode du bac ; l'explication désigne les options par leur rang (règle 53).

Remplacer :

```
أيّ عمودين فقريين للعرض يفيان بالمطلوب وحده؟
```

par :

```
أيّ تخطيط يفي بالمطلوب وحده؟
```

Remplacer :

```
الخطّة الأولى تعالج التباين الاجتماعي، والثانية تهمل الأطراف، والأخيرة تخرج إلى القفزة.
```

par :

```
فوارق الدخل والأرض والمدن تباين اجتماعي، والاقتصار على البرازيل المركزي يهمل الأطراف، والقفزة الصناعية ودعائمها موضوع آخر.
```

### m2

`exercices/04-defi.json` — Q5 : l'option b (« الغابة سليمة ») est absurde, l'énoncé décrit la fumée des feux (règle 16).

Remplacer :

```
الصورة تثبت أنّ الغابة الأمازونية سليمة لم تُمسّ
```

par :

```
الوثيقة 15 تنفي كلّ دور للصوجا في الاجتثاث
```

### m3

`exercices/02-boss.json` — Q2, clé : « المحصيّين » est mal formé ; le manuel dit « استقرّت » (p. 257).

Remplacer :

```
أغلب المستفيدين المحصيّين وُطّنوا بأراض غابية
```

par :

```
أغلب المستفيدين المحصَين استقرّوا بأراض غابية
```

### m4

`exercices/01-pratique.json` — Q6 : prénom absent du manuel (voir M4).

Remplacer :

```
كريستوفام بوارك (2005)
```

par :

```
ك. بوارك، وزير التربية الأسبق (2005)،
```

### m5

`cours.md` — Citation déplacée, p. 264 : le manuel écrit « اصطبغت اللامساواة بلون البشرة ».

Remplacer :

```
يقول الكتاب إنّ اللامساواة «اصطبغت بلون البشرة».
```

par :

```
يقول الكتاب : «اصطبغت اللامساواة بلون البشرة».
```

### m6

`cours.md` — Absolus, p. 265 : le manuel dit « كثير من صغار المعمّرين » et « أحيانا ».

Remplacer :

```
يحوز صغار المعمّرين أرضا ثم يطردهم كبار المالكين بالقوّة، فيصيرون **أجراء** في ضيعات جديدة، وتتجدّد النزاعات الدموية.
```

par :

```
يحوز كثير من صغار المعمّرين أرضا ثم يطردهم كبار المالكين بالقوّة، فيصيرون **أجراء** في ضيعات جديدة، وقد يفضي التوتّر أحيانا إلى نزاعات دموية.
```

### m7

`cours.md` — Rang de l'IDH : le manuel ne commente pas le recul (anomalie 2) ; dire que la lecture est la nôtre.

Remplacer :

```
3. **فالتحسّن حقيقي**، لكنّه
```

par :

```
3. **فالتحسّن حقيقي** (قراءة منّا، فالكتاب لا يعلّق على المرتبة)، لكنّه
```

### m8

`cours.md` — Commentaire de la figure : la Corée du Sud (31.6) manque (règle 55).

Remplacer :

```
وتونس (39.8%) والدنمارك
```

par :

```
وتونس (39.8%) وكوريا الجنوبية (31.6%) والدنمارك
```

### m9

`cours.md` — Faim, p. 256 : « يجوع بلد » généralise, et la cause que donne la FAO (faiblesse des revenus) manque.

Remplacer :

```
فلماذا يجوع بلد ينتج الكثير ؟
```

par :

```
فلماذا يستمرّ الجوع في بلد ينتج الكثير ؟
```

Remplacer :

```
وحسب المنظّمة (2003) الربع هو **44 مليون** شخص.
```

par :

```
وحسب المنظّمة (2003) الربع هو **44 مليون** شخص، وانخفاض الدخل سبب رئيسي للجوع المزمن.
```

### m10

`cours.md` — برنامج الإصلاح الهيكلي : définition différente de celle du chapitre 40 ; le tome 1, p. 35, dit qui l'impose.

Remplacer :

```
**برنامج الإصلاح الهيكلي** (شرح منّا) : إجراءات تقشّف وانفتاح وتفويت تُشترط على بلد مثقل بالديون.
```

par :

```
**برنامج الإصلاح الهيكلي** : برنامج فرضه صندوق النقد الدولي على عديد بلدان الجنوب (الجزء 1، ص 35)، ومنه هنا التقشّف والخوصصة.
```

### m11

`cours.md` — Deux « ::: verifie » font citer au lieu d'expliquer (règle 36).

Remplacer :

```
أيّ معطى من الجدول يقيس الوصول إلى التعليم العالي ؟

---

نسبة الطلبة بين 18 و24 سنة : 46% من البيض مقابل 14% من غير البيض (2003).
```

par :

```
كيف يفسّر الكتاب هذه الفوارق ؟

---

بروابط اجتماعية موروثة عن عهدي العبودية والإقطاع، وبامتيازات منحتها نماذج التنمية منذ 1964 لفئة محدودة.
```

Remplacer :

```
أيّ صورة من الدرس تُظهر التجاور المباشر بين الفقر والثراء ؟

---

صورة ساو باولو (الوثيقة 10) : مساكن الآجرّ المتراصّة تحت العمارات البيضاء، بينهما جدار.
```

par :

```
لماذا تصلح صورة ساو باولو (الوثيقة 10) شاهدا على التباين داخل المدينة ؟

---

لأنّها تجمع في مشهد واحد مساكن الآجرّ المتراصّة والعمارات العالية، ولا يفصل بينهما إلّا جدار ومساحة خضراء.
```

### m12

`cours.md` — Centre-Ouest « المعمور حديثا » : absent de la légende p. 261 (« نموّ عمليات الإعمار وتوسّع الزراعات التجارية »).

Remplacer :

```
الوسط الغربي المعمور حديثا، وأمازونيا
```

par :

```
الوسط الغربي حيث ينمو الإعمار والزراعات التجارية، وأمازونيا
```

### m13

`cours.md` — « 90 % » et « deux millions » : le manuel ne donne ni année ni durée (règle 66).

Remplacer :

```
و**90%** من قيمة الإنتاج الصناعي.
```

par :

```
و**90%** من قيمة الإنتاج الصناعي (النصّ، ص 266، دون ذكر السنة).
```

Remplacer :

```
غادره قرابة مليونين نحو الجنوب الشرقي ومناطق الريادة.
```

par :

```
غادره قرابة مليونين (دون ذكر المدّة) نحو الجنوب الشرقي ومناطق الريادة.
```

### m14

`cours.md` — « لأنّ العبيد لا يتقاضون أجرا يستهلكون به » : cause ajoutée ; le manuel (p. 267) donne la polarisation sociale et la concentration foncière.

Remplacer :

```
3. **فلم تنشأ** طبقة وسطى ولا سوق داخلية، **لأنّ** العبيد لا يتقاضون أجرا يستهلكون به.
```

par :

```
3. **فلم تنشأ** طبقة وسطى تسند اقتصاد الإقليم، **لأنّ** الاستقطاب الاجتماعي وتركّز الأرض حالا دونها.
```

### m15

`cours.md` — « اليوم المدروس » n'a pas de sens ; dire la conduite à tenir (anomalie 14).

Remplacer :

```
اتبعهما في وصف اليوم المدروس.
```

par :

```
اعتمدهما في المقال، واذكر «طرفي مندمج» عند شرح الوثيقة 17 وحدها.
```

### m16

`cours.md` — المينيفنديا sans page ; l'encadré de la p. 233 n'est pas la liste « مصطلحات الكتاب » (p. 313-317). المركوسور employé sans explication (glossaire p. 316).

Remplacer :

```
**اللاتيفنديا** (مصطلحات الكتاب، ص 233)
```

par :

```
**اللاتيفنديا** (إطار الكتاب، ص 233)
```

Remplacer :

```
**المينيفنديا** : مستغلّة
```

par :

```
**المينيفنديا** (ص 233) : مستغلّة
```

Remplacer :

```
ومنذ 1991 يزيد **المركوسور** تهميشه
```

par :

```
ومنذ 1991 يزيد **المركوسور** (سوق مشتركة تضمّ البرازيل والأرجنتين والأوروغواي والبراغواي، ص 316) تهميشه
```

### m17

`cours.md` — Doc 7, p. 257 : les classes sont imprimées sans unité ; l'hectare vient du texte p. 265.

Remplacer :

```
**قراءة الوثيقة 7** (المعهد البرازيلي للإحصاء، 2000) :
```

par :

```
**قراءة الوثيقة 7** (المعهد البرازيلي للجغرافيا والإحصاء، 2000 ؛ وحدة الأصناف غير مطبوعة، وهي الهكتار حسب النصّ ص 265) :
```

### m18

`cours.md` — Carte p. 261 : l'intertitre général « التباينات الإقليمية » manque dans la légende, et le symbole du triangle y est retourné (dans le livre : petit point en haut, grand point à droite, carré bleu en bas).

Remplacer :

```
<text direction="rtl" x="336" y="332" text-anchor="start" font-size="11.5" fill="#0f172a" font-weight="bold">المركز</text>
```

par :

```
<text direction="rtl" x="336" y="316" text-anchor="start" font-size="12" fill="#0f172a" font-weight="bold">التباينات الإقليمية</text><text direction="rtl" x="336" y="332" text-anchor="start" font-size="11.5" fill="#0f172a" font-weight="bold">المركز</text>
```

Remplacer :

```
<path d="M319 494l6-9 8 6z" fill="none" stroke="#111827" stroke-width="1.6"/><circle cx="319" cy="494" r="2" fill="#111827"/><circle cx="333" cy="491" r="3.5" fill="#111827"/><rect x="322" y="482" width="6" height="6" fill="#00abeb"/>
```

par :

```
<path d="M322 485l9 5-10 6z" fill="none" stroke="#111827" stroke-width="1.6"/><circle cx="322" cy="485" r="2" fill="#111827"/><circle cx="331" cy="490" r="3.5" fill="#111827"/><rect x="318" y="493" width="6" height="6" fill="#00abeb"/>
```

### m19

`cours.md` — Schéma p. 262 : une flèche coupe la dernière lettre de « الجنوب الشرقي » ; « ريو دي جانيرو » est écrit sous « ساو باولو », loin de son cercle (règle 132).

Remplacer :

```
<text direction="rtl" x="165" y="234" text-anchor="middle" font-size="11.5" fill="#0f172a" font-weight="bold">الجنوب الشرقي</text>
```

par :

```
<text direction="rtl" x="169" y="234" text-anchor="middle" font-size="10.5" fill="#0f172a" font-weight="bold">الجنوب الشرقي</text>
```

Remplacer :

```
<text direction="rtl" x="166" y="296" text-anchor="middle" font-size="9.5" fill="#0f172a">ريو دي جانيرو</text>
```

par :

```
<text direction="rtl" x="177" y="264" text-anchor="middle" font-size="9" fill="#0f172a">ريو دي جانيرو</text>
```

Remplacer :

```
<text direction="rtl" x="154" y="286" text-anchor="middle" font-size="10" fill="#0f172a">ساو باولو</text>
```

par :

```
<text direction="rtl" x="141" y="292" text-anchor="middle" font-size="10" fill="#0f172a">ساو باولو</text>
```

## Règles nouvelles

- (audit 41) Une violence rapportée par un document garde sa victime exacte : dirigeants réprimés et paysans assassinés ne se fondent pas en une seule phrase.
- (audit 41) Une conséquence sociale (violence, délinquance) s'écrit avec la cause que donne le manuel, jamais comme le simple résultat d'un quartier ou d'un groupe.
- (audit 41) Une formule qui nie la présence d'un peuple (« terre sans hommes ») se cite avec son statut et avec le passage du manuel qui la contredit.
- (audit 41) Une accusation grave sans date ni source dans le manuel se cite entre guillemets, le dit, et s'accompagne d'une formulation factuelle pour la copie.
- (audit 41) Une phrase sur la couleur ou l'origine ne se cite jamais seule : prendre le passage qui porte l'argument de l'auteur.
- (audit 41) Un pourcentage calculé dans chaque groupe s'interroge d'abord sur sa base (part du groupe, non part du total), pas par un rapport entre groupes.
- (audit 41) Une pente qui change brusquement entre deux colonnes d'un tableau se compare à la phrase du texte sur le même sujet avant d'être enseignée.
