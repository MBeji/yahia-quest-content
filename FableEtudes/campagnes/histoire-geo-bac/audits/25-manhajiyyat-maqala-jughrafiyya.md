# Audit — 25-manhajiyyat-maqala-jughrafiyya (GM1, manuel 206422P01 p. 81-85)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 9 MAJOR, 5 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de lire le cours, les clés et les explications. Deux questions gardent pourtant une seconde réponse défendable (M7, M8) : classées MAJOR parce que la clé reste nettement la meilleure.
Pages lues à l'image : 81 à 85, toutes. Transcription de la fiche juste.
Chapitre livré : `content:check`, `qa:strict` (0 erreur), `figures:check` et `content:tranche --changed --fresh --strict-lessons` verts. `controle.py` : clé la plus longue 2/20 (10 %), la plus courte 4/20 (20 %) ; aucun nombre absent de la fiche ; les « citations absentes » sont des sujets et des phrases d'élève ou de modèle.
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 2/20 (10 %), la plus courte 3/20 (15 %) ; 9 notions de 41 à 60 lignes ; `build --check`, `qa --strict`, `check-figures` et le contrôle du patron de leçon sans erreur ; cours rendu à 390 px. **`content:tranche` n'a pas été lancée sur la copie : à faire après application**, avec `prettier` sur les JSON.

Réponses à l'aveugle : quiz 1a ; 2 l1-r3 l2-r4 l3-r2 l4-r1 ; 3c ; 4 b-d-c-a ; 5d ; 6 a,c. Pratique 1c 2d 3b ; 4 l1-r3 l2-r4 l3-r1 l4-r2 ; 5 b-d-a-c ; 6b. Boss 1a ; 2 a,c,e ; 3d 4c 5a 6c. Révision 1 l1-r2 l2-r3 l3-r1 ; 2a ; 3 a,c,e ; 4d 5b ; 6 c-d-a-b. Défi 1a 2d 3d ; 4 a,c,e ; 5b 6c.

## Les vérifications demandées

- **Méthode du manuel** : cinq types, quatre stations dans l'ordre, 30 / 60 / 10 minutes, trois parties, 2 à 4 éléments, erreurs à éviter : exacts. Écarts : M2 (tableau p. 85), M4 (étape 2), M5 (démarche de comparaison), m1, m3.
- **Place de l'introduction et de la conclusion** : juste (sur la copie, avant le développement, p. 83). La p. 85 les met dans la préparation : à dire (M2).
- **Ajouts « منّا »** : annoncés partout, sauf m2 et m3.
- **Une seule réponse défendable** : problématiques (quiz Q3, boss Q1), plans (pratique Q3, défi Q1) et hors-sujet (pratique Q1, boss Q3) tiennent, chaque option fausse ayant un défaut nommable. Restent M7 et M8.
- **Modèles** : paragraphe et transition justes ; introduction, conclusion et développement à reprendre (M2, M3).
- **Données d'exemple** recoupées dans G01 à G06 : 2424 et 15833, 28 %, 53 / 1244 / 1101, 25.3 et 880, 21 et 207, 40 % à 4 %, 63000 et deux tiers, 8893 et 46281, 85 %, plus de 80 %, 71 et 21, un cinquième (Atlantique, 2000), 40 % Sud-Sud (2004, chiffre du texte, sans document à l'appui : anomalie 7 de G02) : conformes à la fiche, avec leur année ou « دون ذكر السنة », et conformes aux chapitres 19 à 23. L'origine est donnée globalement (« دروس الأدفاق »), ce qui suffit pour un chapitre de méthode.
- **Consignes** : la p. 85 est servie en entier après M2.
- **Doublons avec 17 à 23** : aucune question identique. Tâches voisines, sujets différents : boss Q5 et 17/04-defi Q5 (transition), quiz Q6 et 17/quiz Q6 (conclusion). Chapitre 24 non comparé (en écriture).
- **Rendu** : 2 SVG sans texte hors cadre ; tableaux tenus dans 358 px (rendu Playwright avec une feuille de style proche, pas celle de l'application) ; aucun `|`, `**` ou `:::` visible.

**À ajouter aux « Anomalies » de `parts/GM1.md`** : p. 85, le tableau range « صياغة المقدّمة » et « صياغة الخاتمة » dans مرحلة الإعداد, alors que la p. 82 n'y compte que quatre stations et que la p. 83 les fait rédiger directement sur la copie pendant le تحرير ; p. 82, « ظاهرة وعواملها » figure dans le type علاقات et recouvre le type explicatif ; p. 81-83, ordre inverse de celui du manuel d'histoire (207422P00 p. 306), qui place les connaissances avant la problématique et fait rédiger introduction et conclusion en entier sur la مسودّة ; p. 82, titre du quatrième type imprimé « القائم عل دراسة ».

## MAJOR

**M1 — rien sur la différence avec le مقال d'histoire.** L'élève sort du chapitre 17 et le cours ne la mentionne pas. Or les deux manuels se contredisent sur des gestes d'examen : histoire (p. 306), introduction et conclusion rédigées en entier sur la مسودّة, connaissances avant la problématique ; géographie (p. 82-83), rédaction directe sur la copie, problématique avant les connaissances. Sans ce tableau, l'élève applique la mauvaise méthode ou croit à une erreur du cours.

`cours.md` — remplacer :
```
وما يأتي بعد «لأنّ» في الأمثلة شرح منّا.
```
par :
```
وما يأتي بعد «لأنّ» في الأمثلة شرح منّا.

**ما الذي يتغيّر عن مقال التاريخ ؟** (مقابلة منّا بين كتاب التاريخ، ص 306-310، وكتاب الجغرافيا، ص 81-85)

| ما نقارنه | مقال التاريخ | المقالة الجغرافية |
| --- | --- | --- |
| ما يحدّد التمشّي | التخطيط : زمني، أو محوري، أو زمني - محوري | صنف الموضوع : تحليلي، مقارنة، تصنيفي، علاقات، تفسيري |
| ترتيب الإعداد | المعارف ثم الإشكالية | الإشكالية ثم المعارف |
| المقدّمة والخاتمة | تُحرَّران كاملتين على المسودّة | تُحرَّران مباشرة على ورقة الامتحان، قبل الجوهر |
| ما يدعم الفكرة | شواهد ووقائع وتواريخ | أمثلة وأرقام، ورسوم أو خرائط مبسّطة |

والمشترك بينهما : إشكالية تسبق التخطيط، وعناصر متوازنة تصلها جمل انتقالية، وخاتمة تجيب ثم تفتح أفقا.
```

**M2 — application p. 85 : tableau amputé et modèle trop court.** Le manuel met « صياغة المقدّمة » et « صياغة الخاتمة » dans le tableau de préparation : les deux cases ont disparu sans un mot, alors que la p. 83 fait rédiger ces parties pendant le تحرير. Les cases du second tableau (المدخل التمهيدي, عصارة التحليل, فتح الآفاق…) ne se retrouvent pas dans le texte. Le développement empile des chiffres, une seule partie par élément, sans commentaire : c'est le « سرد المعلومات » de la p. 84, loin de 50 minutes d'écriture. L'accroche redit le sujet. Nouvelle notion : 60 lignes.

`cours.md` — remplacer :
```
| التخطيط | I المظاهر : المبادلات والاستثمار ؛ السكان والإعلام. II العوامل : تقنية ؛ تنظيمية واقتصادية واجتماعية |
```
par :
```
| التخطيط | I المظاهر : السلع والأموال ؛ الأشخاص والمعلومات. II العوامل : تقنية ؛ تنظيمية ؛ اقتصادية واجتماعية |
| صياغة المقدّمة | الإطار : العولمة ؛ ثم السؤالان ؛ ثم إعلان العنصرين |
| صياغة الخاتمة | الجواب : أدفاق تسندها تقنيات وقرارات وشركات ؛ والأفق : التفاوت |

يضع جدول الكتاب (ص 85) صياغة المقدّمة والخاتمة ضمن الإعداد، ويطلب نصّه (ص 83) تحريرهما مباشرة على ورقة الامتحان قبل الجوهر. للتوفيق (منّا) : جهّز أفكارهما على المسودّة، ثم حرّرهما على الورقة.
```

`cours.md` — remplacer :
```
الجدول المطلوب فارغ.
كيف تملؤه، ثم كيف تكتب ؟
```
par :
```
الجدول المطلوب فارغ : كيف تملؤه، ثم كيف تكتب ؟
```

`cours.md` — remplacer :
```
**المقدّمة.** أصبحت أقطار العالم تتبادل السلع والأموال والأشخاص والمعلومات على نطاق متزايد. فبمَ يتجلّى هذا الترابط ؟ وما الذي يفسّره ؟ نتناول مظاهره أوّلا، ثم عوامله.

**I ـ مظاهر الترابط.** ترتبط الأقطار أوّلا بالمال والسلع. فقيمة أدفاق السلع والخدمات مرّت من 2424 مليار دولار (1980) إلى 15833 (2009)، وبلغت حصّة الأدفاق التجارية 28% من الناتج العالمي (2005). وارتفع الاستثمار المباشر الصادر من 53 مليار دولار (1980) إلى 1244 (2000)، ثم سجّل 1101 (2009). وترتبط ثانيا بالأشخاص والمعلومات : من 25.3 مليون سائح (1950) إلى 880 مليونا (2009)، ومن 21 مليون موقع واب (2000) إلى 207 ملايين (2010).

**الانتقال.** هكذا تتعدّد الأدفاق التي تصل أجزاء المجال، فما العوامل التي يسّرتها ؟

**II ـ عوامل الترابط.** أوّلها تقني : الصندقة خفّضت تكاليف النقل، والرقمنة والألياف الضوئية والأقمار الصناعية يسّرت تنقّل المعلومات. وثانيها تنظيمي : فكّ التقنين، ثم تحرير التجارة من الغات (1947) إلى المنظمة العالمية للتجارة (1995)، فتراجع معدّل الرسوم على المنتجات غير الفلاحية من 40% إلى 4% (1948-2004). وثالثها اقتصادي واجتماعي : تقسيم عالمي للإنتاج تقوده الشركات عبر القطرية (63000 شركة أمّ تتحكّم في ثلثي التجارة سنة 2000)، وارتفاع الدخل والعطل خالصة الأجر الذي وسّع السياحة.

**الخاتمة.** يتجلّى الترابط في أدفاق متنامية ومتنوّعة، تسندها تقنية تقرّب المسافات وقرارات تفتح الأسواق. غير أنّ نصيب أجزاء العالم من هذه الأدفاق غير متساو، فهل يعمّق الترابط التفاوت بين الشمال والجنوب ؟
```
par :
```
**المقدّمة.** تندمج اقتصادات عدد متزايد من البلدان، منذ التسعينات خاصّة، في نظام عالمي واحد : تلك هي العولمة (المدخل التمهيدي). فبمَ يتجلّى ترابط أجزاء المجال العالمي ؟ وما العوامل التي تفسّره ؟ (الإشكالية) ندرس مظاهر هذا الترابط أوّلا، ثم عوامله (التخطيط).

**I ـ مظاهر الترابط : أدفاق متنوّعة ومتنامية. 1 ـ السلع والأموال.** يظهر الترابط أوّلا في التبادل. فقد مرّت قيمة أدفاق السلع والخدمات من 2424 مليار دولار سنة 1980 إلى 15833 سنة 2009. وبلغت حصّة الأدفاق التجارية 28% من الناتج الداخلي الخام العالمي سنة 2005، أي ما يعادل أكثر من ربعه. ويظهر أيضا في الاستثمار المباشر الصادر : 53 مليار دولار سنة 1980، ثم 1244 سنة 2000، ثم 1101 سنة 2009. فرغم التذبذب، صارت شركات كثيرة تنتج خارج بلدانها.

**2 ـ الأشخاص والمعلومات.** لا يقتصر الترابط على المال. فقد ارتفع عدد السيّاح في العالم من 25.3 مليونا سنة 1950 إلى 880 مليونا سنة 2009. ومرّ عدد مواقع الواب من 21 مليونا سنة 2000 إلى 207 ملايين سنة 2010. ومعنى ذلك أنّ السكان أيضا يتنقّلون ويتواصلون عبر المجال العالمي. هكذا يشمل الترابط السلع والأموال والأشخاص والمعلومات، فما العوامل التي يسّرته ؟ (جملة انتقالية)

**II ـ عوامل الترابط : تقنيات وقرارات وشركات. 1 ـ عوامل تقنية.** اختصرت الصندقة مدّة المناولة وخفّضت كلفة النقل، فسهل تبادل السلع. ويسّرت الرقمنة والألياف الضوئية والأقمار الصناعية تنقّل المعلومات، ومعها الصفقات والأموال.

**2 ـ عوامل تنظيمية.** حرّرت الدول المبادلات في إطار الغات (منذ 1947) ثم المنظمة العالمية للتجارة (منذ 1995). فتراجع معدّل الرسوم على المنتجات غير الفلاحية من 40% سنة 1948 إلى 4% سنة 2004. وأزال فكّ التقنين عراقيل أمام تنقّل رؤوس الأموال، وفتح النقل الجوي للمنافسة فانخفضت أسعار رحلات عديدة.

**3 ـ عوامل اقتصادية واجتماعية.** جزّأت الشركات عبر القطرية الإنتاج بين بلدان عديدة : كانت 63000 شركة أمّ سنة 2000، وهي تتحكّم في ثلثي الأدفاق التجارية. ووسّع ارتفاع الدخل والعطل خالصة الأجر الإقبال على السياحة. فالتقنية تيسّر، والقرارات تفتح، والشركات والسكان يستعملون ما أتيح لهم.

**الخاتمة.** يتجلّى الترابط في أدفاق متنامية ومتنوّعة، تسندها تقنيات تقرّب المسافات وقرارات تفتح الأسواق وشركات توزّع إنتاجها في العالم (عصارة التحليل). غير أنّ نصيب أجزاء العالم من هذه الأدفاق غير متساو، فهل يعمّق الترابط التفاوت بين الشمال والجنوب ؟ (فتح الآفاق)
```

**M3 — l'introduction et la conclusion modèles manquent leur propre consigne.** L'accroche « تتنقّل رؤوس الأموال اليوم بين أقطار العالم » répète le sujet « الأدفاق الماليّة في العالم » au lieu de le placer « في إطار أوسع » (p. 83). La conclusion laisse sans réponse la question des facteurs, alors que la méthode donnée juste après demande de vérifier que la عصارة répond aux questions posées.

`cours.md` — remplacer :
```
1. «تتنقّل رؤوس الأموال اليوم بين أقطار العالم على نطاق واسع.» جملة تمهيدية، **لأنّها** تضع الأدفاق المالية في إطار العالم.
```
par :
```
1. «تزيد العولمة ترابط اقتصادات العالم، ومن أبرز وجوهها تنقّل رؤوس الأموال بين أقطاره.» جملة تمهيدية، **لأنّها** تضع الأدفاق المالية في إطار أوسع منها، هو العولمة.
```

`cours.md` — remplacer :
```
1. العصارة : «يكشف تنامي الأدفاق المالية ترابط الأسواق، لكنّه ترابط يتحكّم فيه الشمال قبل غيره.»
```
par :
```
1. العصارة : «تنامت الأدفاق المالية لأنّ القوانين والتقنيات يسّرت تنقّلها ولأنّ الإنتاج تعولم. وقد زادت ترابط الأسواق، لكنّ الشمال يتحكّم فيها.» وهي تجيب عن أسئلة المقدّمة الثلاثة : المظاهر، والعوامل، والتأثيرات.
```

**M4 — la فكرة مركزيّة est absente.** La p. 82 définit l'étape 2 par « جمع وتأليف الأفكار… ضمن فكرة مركزيّة تكون بمثابة الخيط الرابط ». Le cours ne garde que les « أسئلة متضامنة ». La notion n'a pas non plus de règle pratique pour contrôler une problématique, ce que testent quiz Q3 et boss Q1. Nouvelle notion : 59 lignes.

`cours.md` — remplacer :
```
::: definition
**الإشكاليّة** : «مجموعة
```
par :
```
**تحديد الإشكالية :** نجمع ما استخلصناه من النصّ في **فكرة مركزيّة**، تكون خيطا رابطا بين الأفكار وموجّها للبرهنة. وبذلك نطرح الموضوع من الزاوية الصحيحة وضمن حدود نصّه.

::: definition
**الإشكاليّة** : «مجموعة
```

`cours.md` — remplacer :
```
يطرح موضوعا آخر.
:::
```
par :
```
يطرح موضوعا آخر.
:::

::: methode
(منّا) اختبر أسئلتك : هل تغطّي كلّ ما يطلبه النصّ ؟ وهل يقود كلّ سؤال إلى الذي يليه ؟
:::
```

`resume.md` — remplacer :
```
صنف ومصطلحات ومجال ؛ والإشكالية أسئلة متضامنة، لا مشكل منفرد.
```
par :
```
صنف ومصطلحات ومجال ؛ والإشكالية فكرة مركزيّة في أسئلة متضامنة، لا مشكل منفرد.
```

**M5 — plan modèle de comparaison infidèle à la démarche citée au-dessus.** Le manuel (p. 81) demande الوصف, التفسير et إبراز المشاكل, avec ressemblances et différences dans chaque partie. Le plan proposé oublie les problèmes et ne montre aucune ressemblance.

`cours.md` — remplacer :
```
1. **I ـ مظاهر التنمية :** الصحّة، ثم التعليم، ثم الدخل، وفي كلّ منها نقابل المتقدّم بالنامي.
2. **II ـ عواملها :** اقتصادية ثم بشرية، ونبيّن أثر كلّ عامل في المجموعتين.
3. نختار
```
par :
```
1. **I ـ مظاهر التنمية :** الصحّة، ثم التعليم، ثم الدخل. التشابه : تحسّن المؤشّر في أغلب البلدان ؛ والاختلاف : المستوى الذي بلغته كلّ مجموعة.
2. **II ـ عواملها :** اقتصادية ثم بشرية، ونبيّن في كلّ عامل ما يتشابه فيه الطرفان وما يختلفان.
3. **III ـ مشاكلها :** ما يعيق التنمية في المجموعتين، **لأنّ** تمشّي الكتاب وصف ثم تفسير ثم إبراز للمشاكل.
4. نختار
```

**M6 — aucun exemple résolu de classement, « عتبات » non expliqué.** L'exemple de la notion ne traite que de « و ». Or pratique Q2 et défi Q3 demandent de juger un classement. Exemple bâti sur les quatre groupes du texte (leçon du تفاوت, p. 67), sans les pays que la carte et le texte rangent différemment.

`cours.md` — remplacer :
```
::: exemple «و» تقارن أم «و» تربط ؟
```
par :
```
::: exemple «صنّف بلدان العالم حسب مستوى التنمية البشرية» (الموضوع والتخطيط منّا)

1. المقياس : مؤشّر التنمية البشرية سنة 2004، **لأنّ** الموضوع يسأل عن التنمية البشرية.
2. العتبات، أي القيم التي تفصل بين المجموعات : 0.900 و0.830 و0.500 (درس التفاوت في التقدّم، ص 67).
3. فللجوهر أربعة عناصر : عال جدّا (مثل كوريا الجنوبية) ؛ عال ؛ متوسّط (مثل البلاد التونسية) ؛ ضعيف وضعيف جدّا (مثل بلدان الساحل الإفريقي).
4. وفي كلّ عنصر : ما يجمع البلدان، ثم ما يميّزها عن المجموعة الموالية.

:::

::: exemple «و» تقارن أم «و» تربط ؟
```

**M7 — quiz Q5 : l'option a se défend.** « صار الإعلام يعبر القارّات » ne fait que nommer le sujet : un correcteur peut dire qu'aucune phrase ne le place « في إطار أوسع ». L'accroche doit être irréprochable pour que le seul défaut soit la réponse anticipée.

`quiz.json` Q5 — nouveaux textes (le reste, clé et étiquettes comprises, ne change pas) :

- `prompt` : موضوع : «أدفاق الإعلام في العالم : مظاهرها وعواملها». مقدّمة تلميذ : «قرّبت العولمة بين أجزاء العالم، وصار الإعلام يعبر القارّات. فما مظاهر أدفاقه وما عواملها؟ تتمثّل العوامل في فكّ التقنين الذي فتح المنافسة، وفي الرقمنة التي خفّضت الكلفة. ندرس المظاهر ثم العوامل». ما عيبها؟

**M8 — révision Q2 : l'option b se défend.** Un correcteur peut accepter un chiffre frappant en ouverture (p. 83 : « شدّ انتباه القارئ »), et l'option ne dit pas à qui se rapportent 71 et 21. Remplacée par un défaut que le manuel nomme : expliquer avant le développement.

`exercices/03-revision.json` Q2 — nouveaux textes (le reste, clé et étiquettes comprises, ne change pas) :

- option `b` : يعود هذا التفاوت إلى ضعف الدخل والتمكّن التقني ببلدان الجنوب.
- `explanation` : التمهيد يضع الموضوع في إطار أوسع ويقود إليه. الجملة عن الإنسان تصلح لأيّ موضوع، وذكر أسباب التفاوت تفسير مكانه الجوهر، وجملة السياحة تخصّ موضوعا آخر.

**M9 — trois questions rejouent un exemple résolu du cours (règle 7).** Boss Q5 reprend la transition « فما الذي يفسّره ؟ » ; révision Q1 reprend le plan des الأدفاق الماليّة (إطار قانوني, تحكّم الشمال) ; quiz Q6 demande la conclusion du même sujet. Nouveaux sujets, même tâche, clés inchangées.

`exercices/02-boss.json` Q5 — nouveaux textes (le reste, clé et étiquettes comprises, ne change pas) :

- `prompt` : موضوع : «السياحة العالمية : تناميها وحدود نموّها». أيّ جملة تصلح للانتقال من العنصر الأوّل إلى الثاني؟
- option `a` : تنامت السياحة إذن منذ 1950، لكن ما الذي يعطّل هذا التنامي أحيانا؟
- option `b` : ننتقل الآن إلى العنصر الثاني من المقال، وهو عنصر الحدود.
- option `c` : تنامت السياحة إذن منذ 1950، وقد أثبتنا ذلك بأرقام عديدة ومؤرّخة.
- option `d` : تنامت السياحة إذن منذ 1950، فما وسائل النقل التي يسّرت هذا التنامي؟
- `explanation` : الجملة الانتقالية تقدّم استنتاج العنصر وتعلن الموالي. الانتقال دون استنتاج لا يختم، والاستنتاج دون إعلان لا يصل، وسؤال وسائل النقل يعلن عاملا لا يطلبه الموضوع بدل الحدود.

`exercices/03-revision.json` Q1 — nouveaux textes (le reste, clé et étiquettes comprises, ne change pas) :

- `prompt` : موضوع : «الأدفاق التجارية : مظاهر تناميها وعوامله وأطراف التحكّم فيها». وزّع المعطيات على العناصر.
- option `l1` : مرّت أدفاق الخدمات من 389 (1980) إلى 3343 مليار دولار (2009)
- option `l2` : انخرط 148 بلدا في اتّفاقيات إقليمية لتحرير التجارة (دون ذكر السنة)
- option `l3` : تستأثر فروع الشركات عبر القطرية بثلث صادرات السلع (2005)
- `explanation` : تطوّر القيمة مظهر، واتّفاقيات التحرير إطار تنظيمي يفسّر التنامي، ونصيب فروع الشركات يبيّن من يتحكّم.

`quiz.json` Q6 — nouveaux textes (le reste, clé et étiquettes comprises, ne change pas) :

- `prompt` : موضوع : «نموّ الأدفاق التجارية العالمية وعوامله». اختر كلّ جملة تصلح ضمن خاتمته.
- option `a` : نمت التجارة العالمية بفضل تحرير المبادلات وتراجع كلفة النقل
- option `c` : فهل تصير التجارة بين بلدان الجنوب محرّكا جديدا لهذا النموّ؟
- option `d` : ومن أمثلة ذلك أنّ أدفاق السلع بلغت 12490 مليار دولار سنة 2009
- option `e` : سنبدأ بوصف الأدفاق التجارية، ثم نبحث في العوامل التي تفسّر نموّها
- `explanation` : الخاتمة استنتاج يجيب عن الإشكالية ثم أفق متّصل لم يُعالَج. تعداد العناصر ملخّص، ومثال أدفاق السلع معطى مكانه الجوهر، وإعلان ما سيُدرس مكانه المقدّمة.

## MINOR

**m1 — « ظاهرة وعواملها » est aussi dans le type علاقات (p. 82)** : le recouvrement avec le type explicatif n'est pas signalé.

`cours.md` — remplacer :
```
أم أدرس تأثير أحدهما في الآخر ؟
:::
```
par :
```
أم أدرس تأثير أحدهما في الآخر ؟
:::

يذكر الكتاب «ظاهرة وعواملها» ضمن العلاقات أيضا. للتمييز (منّا) : نصّ يطلب العوامل وحدها تفسيري ؛ ونصّ يطلب العلاقة، أو يربط الطرفين بـ«و»، موضوع علاقات.
```

**m2 — les durées ne sont pas attribuées au manuel dans la figure** ; l'élève peut les prendre pour celles de l'épreuve.

`cours.md` — remplacer :
```
::: figure توقيت المقالة بالدقائق : يقرأ
```
par :
```
::: figure توقيت المقالة بالدقائق حسب الكتاب : يقرأ
```

`cours.md` — remplacer :
```
تبقى 50 للكتابة (حسابنا).
```
par :
```
تبقى 50 للكتابة (حسابنا). فإن اختلفت مدّة اختبارك، فاحتفظ بالنسبة نفسها : الثلث للإعداد (نصيحة منّا).
```

**m3 — définition de المشكل** : « منفردة » vient de la définition de الإشكاليّة et non de celle-ci (p. 82) ; « يُحلّ بمعلومة » est une simplification à annoncer.

`cours.md` — remplacer :
```
أي غموض أو صعوبة أو سؤال ينتظر جوابا، يمكن الوصول إلى حلّها منفردة.
```
par :
```
أي غموض أو صعوبة تطبيقية أو سؤال ينتظر جوابا، «يمكن الوصول إلى حلّها». أمّا مشاكل الإشكالية فمترابطة، ولا تُحلّ منفردة.
```

`cours.md` — remplacer :
```
سؤال واحد يُحلّ بمعلومة هو مشكل، لا إشكالية.
```
par :
```
(تبسيط منّا) سؤال واحد يُحلّ بمعلومة هو مشكل، لا إشكالية.
```

**m4 — quiz Q1 : l'énoncé contient la réponse** (« العوامل المفسّرة » / « تفسيري »).

`quiz.json` Q1 — nouveaux textes (le reste, clé et étiquettes comprises, ne change pas) :

- `prompt` : ما صنف هذا الموضوع : «بيّن دور التقنيات وفكّ التقنين في تنامي أدفاق الإعلام في العالم»؟
- `explanation` : النصّ لا يسأل إلاّ عن دور عوامل معيّنة في ظاهرة، فهو تفسيري. التحليلي يبدأ بوصف الظاهرة ويمتدّ إلى تأثيراتها، والتصنيفي يطلب مجموعات، والمقارنة تطلب طرفين.

**m5 — pratique Q3 : la clé est seule à reprendre le mot de la comparaison** (« مقارنا », « مقارنين ») et l'option d est artificielle (deux « فقط »).

`exercices/01-pratique.json` Q3 — nouveaux textes (le reste, clé et étiquettes comprises, ne change pas) :

- option `b` : I نسق النموّ في الصنفين معا ؛ II أطراف التحكّم في الصنفين معا
- option `d` : I ما يجمع الصنفين في نموّهما ؛ II ما يجمعهما في أطراف التحكّم
- `explanation` : المقارنة تقوم على محاور يلتقي فيها الطرفان، فنبرز في كلّ محور التشابه والاختلاف. القسمان المنفصلان يؤجّلان المقارنة، ودراسة أسباب صنف ونتائج آخر لا تقابل شيئا، والاقتصار على ما يجمع يلغي الاختلاف.

## Règles nouvelles

- Chapitre de méthode : si une autre leçon ou l'autre matière enseigne le même exercice autrement (ordre des étapes, brouillon ou copie), un tableau court dit ce qui change et cite les deux manuels.
- Un modèle rédigé se contrôle avec les consignes du cours lui-même : l'accroche élargit le sujet, la conclusion répond à chaque question de l'introduction, le plan suit chaque étape de la démarche citée.
- Un tableau à remplir du manuel garde toutes ses cases ; si une case contredit le texte, le cours le dit et donne la conduite à tenir.
- Une question sur le défaut d'une introduction ne contient qu'un défaut : les autres parties sont irréprochables.
