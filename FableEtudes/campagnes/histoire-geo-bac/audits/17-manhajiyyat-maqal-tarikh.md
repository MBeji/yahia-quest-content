# Audit — 17-manhajiyyat-maqal-tarikh (HM1, manuel 207422P00 p. 306-310)

Verdict : **ne part pas** en l'état. 3 BLOCKER, 9 MAJOR, 8 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de lire le cours et les clés. Trois questions gardent pourtant un défaut de fond : deux ont une seconde réponse défendable, une a deux clés que le manuel ne porte pas.
Pages lues à l'image : 306 à 310, toutes. Transcription de la fiche juste (le signe de « 3.7 » est bien un point à l'image, p. 310).
Gates du chapitre livré : `content:check`, `figures:check`, `tranche --strict-lessons` verts ; `qa:strict` 0 erreur. `controle.py` : clé la plus longue 3/19, la plus courte 2/19 ; les seules « citations absentes » sont des énoncés de sujets et des phrases d'élève, pas des citations.
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque texte à remplacer y figure une seule fois, clé la plus longue 0/19, la plus courte 3/19, chaque `coursePitfalls` porté par un distracteur, `content:check`, `figures:check` et `qa:strict` verts sur la copie, cours rendu sans défaut, notion la plus longue 58 lignes. **`tranche --strict-lessons` n'a pas été lancé sur la copie : à faire après application.**

## Les vérifications demandées

- **Étapes du manuel** : les cinq étapes préparatoires et les trois parties de la rédaction sont là, avec leurs noms et dans l'ordre de la p. 306-307. Aucune étape inventée. Deux abrègements : « القطيعة / التواصل » du plan chronologique (M8) et la portée de « المسودّة » (m1).
- **Ajouts marqués (منّا)** : oui pour les conseils et les trois plans détaillés. Non pour les « لأنّ » des exemples (m1) et pour « في وقت معيّن » (m2).
- **Les « لأنّ » ajoutés** : justes, aucun ne contredit le manuel ni la chronologie. Un seul est du manuel (choix du plan chronologique, p. 308), les autres sont des explications de l'auteur.
- **Sujet « دور ألمانيا »** : juste, mais pas déroulé en entier. Limites, problématique, introduction et conclusion y sont ; le développement se réduit à un exemple et deux phrases, le plan perd ses sous-parties et le brouillon une partie de ses données (M1).
- **Une seule réponse défendable** : vérifié question par question. Problématiques, introductions et plans tiennent, sauf B1 (paragraphe), B2 (ouverture) et M4 (plan). La quiz Q5 (introduction) est renforcée (m5).
- **Faits supposés connus** : trois énoncés sont à compléter (M9), plus ستالينغراد et بيرل هاربور (M4). Acceptables tels quels : quiz Q2 et Q6, 01-pratique Q1, Q2 et Q6, 02-boss Q1 et Q2, 04-defi Q2, Q5 et Q6, où l'énoncé ou les options portent le fait.
- **Faits repris des leçons 01 à 16** : conformes aux chapitres publiés, sauf B3 (dollar et prêts), M2 (Palestine, 1939) et M7 (banques américaines). Contrôle fait par recherche des passages concernés (sans relecture intégrale) dans les cours 01, 03, 04, 05, 06, 07, 09, 10, 12, 13, 14, 15 et 16.
- **Doublons avec 01 à 16** : aucune question identique. Trois sujets voisins avec une tâche différente, à garder : 02-boss Q3 et 10/04-defi Q1 (capitalisme 1947-années 80) ; 03-revision Q4 et 15/02-boss Q3 (souveraineté) ; quiz Q5 et 12/02-boss Q3 (Libye).
- **Doublons internes** : « quel élément entre dans les limites du sujet ? » revient quatre fois (quiz Q1, 01-pratique Q1 et Q6, 04-defi Q1) : M6.
- **Rendu** : 2 figures sans débordement, 2 tableaux entiers à 390 px, aucun `|`, `**` ou `:::` visible.
- **Consignes du manuel** : toutes servies après M1 et M8. Les p. 306-310 ne donnent ni barème ni durée, et le cours n'en invente pas.
- **Difficulté** : les questions du défi sont notées 3, comme dans les autres chapitres. Rien à changer.

## BLOCKER

**B1 — 01-pratique Q5 : deux ordres défendables.** « ويظهر ذلك في تراجع… » s'enchaîne aussi bien après l'idée générale qu'après l'explication ; idée, chiffre, puis « وتفسير ذلك » est un paragraphe correct. Le chiffre doit renvoyer à l'explication. Le manuel (p. 128) porte ce lien : les sociétés ont réduit leur production.

- `01-pratique.json` Q5 (le reste ne change pas) :
  - a : ونتيجة هذا التقليص تراجع عدد عمّال المناجم من 18500 سنة 1930 إلى 6720 سنة 1935.
  - b : وتفسير ذلك أنّ الأزمة ضيّقت السوق، فقلّصت الشركات إنتاجها.
  - explication :
```
ننطلق من الفكرة العامّة (البطالة)، ثم نشرحها (ضيق السوق وتقليص الإنتاج)، ثم ندعمها بالشاهد الرقمي. وعبارة «هذا التقليص» تعود على الشرح، فلا يسبقه الرقم.
```

**B2 — 03-revision Q5 : l'option d est une ouverture défendable.** « فهل نال المغرب الأقصى استقلاله فعلا سنة 1956؟ » se lit comme une question sur les limites de l'indépendance (سبتة ومليلة, citées au chapitre 12). Un correcteur l'accepterait.

- `03-revision.json` Q5 (le reste ne change pas) :
  - d (`hist.methode.plan-hors-sujet`) : فما دور الحركة الوطنية في نيل المغرب استقلاله؟
  - explication :
```
الأفق سؤال جديد يتّجه إلى ما بعد الموضوع ويتّصل به : ما بعد الاستقلال. خلع السلطان ودور الحركة الوطنية من صلب الموضوع ومكانهما الجوهر، وأطوار حرب 1914 لا صلة لها به.
```

**B3 — 02-boss Q5 : deux clés non portées par le manuel.** « تصدّر الدولار العملات » : le manuel (p. 18) et le chapitre 01 disent qu'il « ينافس الجنيه الاسترليني ». « أوّل مقرض بعد الحرب » : ils disent « طيلة الحرب ». De plus, les distracteurs (بلجيكا, روسيا) s'écartent sans réfléchir pour un d3.

- `02-boss.json` Q5 (le reste ne change pas) :
  - énoncé :
```
تريد إثبات الفكرة : «تقدّمت الولايات المتحدة ماليا على حساب أوروبا إثر الحرب العالمية الأولى». اختر كلّ شاهد يدعمها.
```
  - a (clé) : كانت طيلة الحرب أوّل مقرض للحلفاء
  - b : دخلت الحرب في أفريل 1917 مع الحلفاء
  - c (clé) : صار الدولار ينافس الجنيه الاسترليني
  - d : قدّم رئيسها مبادئ للسلم في جانفي 1918
  - e (clé) : خلفت نيويورك «السيتي» مركزا ماليا أوّل
  - explication :
```
الإقراض ومنافسة الدولار للجنيه ومكانة نيويورك معطيات مالية تقارن بأوروبا. أمّا دخول الحرب ومبادئ ويلسن فيخصّان الولايات المتحدة أيضا، لكنّهما دور عسكري ودور دبلوماسي.
```

## MAJOR

**M1 — le sujet « دور ألمانيا » n'est pas déroulé en entier.** Un élève faible ne voit jamais un développement complet, alors que le manuel en donne la matière (p. 309-310). Quatre remplacements dans le cours ; la notion « الجوهر » passe à 49 lignes.

`cours.md`, notion « الجوهر ». Remplacer :
```
وفي العنصر الثاني شواهد دقيقة : خسرت ألمانيا أكثر من مليوني قتيل ؛ وأُجبرت على إمضاء معاهدة فرساي (28 جوان 1919) دون مناقشتها، فخسرت 15% من أراضيها وسبع سكّانها وجميع مستعمراتها.

إصلاح الكتاب معروض في شكل مطّات، أمّا القسم النظري فيطلب تحريرا مسترسلا : حوّل المطّات في امتحانك إلى فقرات (نصيحة منّا).
```
par :
```
إصلاح الكتاب معروض في شكل مطّات، أمّا القسم النظري فيطلب تحريرا مسترسلا. هذا هو الجوهر كاملا، والصياغة منّا من مطّات الكتاب (ص 309-310) :

**I ـ 1 : الأسباب.** برزت ألمانيا في أواخر القرن 19 قوّة امبرياليّة جديدة تنافس الدول الاستعماريّة. فقد انتهجت «السياسة العالميّة» منذ اعتلاء غليوم الثاني العرش، وتغلغلت اقتصاديا في المجال العثماني، وطالبت باقتسام جديد للمستعمرات، وهدّدت باستخدام القوّة لحماية مصالحها بالمغرب الأقصى (أزمتا 1905 و1911). وقامت بدور أساسي في نظام الأحلاف (الحلف الثلاثي) لعزل فرنسا ومنعها من استرجاع الألزاس واللورين. وانخرطت في السباق نحو التسلّح، فأثار تدعيم قوّتها البحريّة مخاوف أنقلترا. كما دعمت سياسة النمسا في البلقان في مواجهة روسيا.

**I ـ 2 : الأطوار.** ولم يقتصر دورها على الأسباب. ساندت النمسا إثر مقتل وليّ عهدها، وبادرت بإعلان الحرب على روسيا ثم على فرنسا، وغزت بلجيكا المحايدة، وهو ما أدّى إلى دخول أنقلترا الحرب. وأصرّت على مواصلة القتال رغم صعوبة إحراز نصر حاسم ورغم خسائر حرب الخنادق. ثم لجأت إلى حرب الغوّاصات، وكانت سببا مباشرا في دخول الولايات المتحدة الحرب. وأخيرا طالبت بالهدنة بسبب اختلال التوازن لصالح الحلفاء.

**التخلّص** : جملة الخطوة 3 أعلاه، ثم الرجوع إلى السطر.

**II ـ 1 : الحصيلة.** خرجت ألمانيا من الحرب بحصيلة ثقيلة : أكثر من مليوني قتيل، وملايين الجرحى والمشوّهين، وعجز في المواليد فاق 3.7 مليون بين 1914 و1918. وانتشرت البطالة في صفوف المسرّحين من الجيش، وتفاقم البؤس بسبب ارتفاع الأسعار وتراكم الديون. وتوتّر المناخ الاجتماعي والسياسي : إضرابات ومظاهرات، وتيّارات متطرّفة يمينا ويسارا (الثورة السبارتكية، ظهور الحزب النازي).

**II ـ 2 : معاهدة فرساي.** أُجبرت ألمانيا على إمضائها (28 جوان 1919) دون مناقشتها. فخسرت 15% من أراضيها وسبع سكّانها وجميع مستعمراتها، وفُرضت عليها تعويضات ثقيلة لاعتبارها مسؤولة عن اندلاع الحرب. ونشأت عن التسوية مشاكل الأقليّات الألمانيّة (مثل السودات) والممرّ البولوني وميناء دانتزيغ، وغذّت المشاعر القوميّة الساعية إلى نقضها.

لاحظ : كلّ فقرة تبدأ بفكرة، ثم تأتي الشواهد. ولتحصل على المقال كاملا ضع قبلها المقدّمة وبعدها الخاتمة.
```

`cours.md`, notion « تعبئة المعارف », tableau (données de la p. 308). Remplacer :
```
| التنافس الامبريالي، «السياسة العالميّة» | المبادرة بإعلان الحرب، غزو بلجيكا المحايدة | حصيلة بشريّة مروّعة، دمار اقتصادي |
| الحلف الثلاثي، التسلّح | حرب الخنادق، الإصرار على القتال | التداين والتضخّم |
| دعم النمسا في البلقان، حادثة سراييفو | حرب الغوّاصات والتدخّل الأمريكي، طلب الهدنة | معاهدة فرساي وما خلّفته من مشاكل |

:::
```
par :
```
| التنافس الامبريالي، «السياسة العالميّة» | المبادرة بإعلان الحرب، غزو بلجيكا المحايدة | حصيلة بشريّة مروّعة، دمار اقتصادي، تداين وتضخّم |
| الحلف الثلاثي، التسلّح | حرب الخنادق، الإصرار على القتال | معاهدة فرساي المفروضة : 15% من ترابها وسبع سكّانها، وتحديد قوّاتها |
| دعم النمسا في البلقان | حرب الغوّاصات والتدخّل الأمريكي | تحمّل المسؤوليّة، التعويضات، فقدان المستعمرات |
| حادثة سراييفو ودعم النمسا في مواجهة صربيا | طلب الهدنة وإيقاف القتال | مشاكل وخلافات جديدة (السودات، الممرّ البولوني، دانتزيغ) |

:::

يضع الكتاب حادثة سراييفو في خانة الأسباب على المسودّة (ص 308)، ثم يذكر مساندة النمسا فيها ضمن الأطوار (ص 309). اختر موضعا واحدا في مقالك ولا تكرّرها (نصيحة منّا).
```

`cours.md`, notion « بناء التخطيط », exemple (sous-parties de la p. 308). Remplacer :
```
- **I ـ علاقة ألمانيا بأسباب الحرب وأطوارها :** 1 ـ علاقتها بالأسباب ؛ 2 ـ علاقتها بالأطوار.
- **II ـ علاقة ألمانيا بنتائج الحرب :** 1 ـ الحصيلة البشريّة والماديّة ؛ 2 ـ معاهدة فرساي ومخلّفاتها.
```
par :
```
**I ـ علاقة ألمانيا بأسباب الحرب وأطوارها**

- 1 ـ الأسباب : التنافس الامبريالي ؛ الأحلاف والتسلّح ؛ دعم النمسا في البلقان وفي مواجهة صربيا.
- 2 ـ الأطوار : المبادرة بإعلان الحرب ؛ الإصرار على مواصلتها ؛ حرب الغوّاصات وتدخّل الولايات المتحدة ؛ طلب الهدنة.

**II ـ علاقة ألمانيا بنتائج الحرب**

- 1 ـ الحصيلة البشريّة والماديّة : خسائر بشريّة ؛ خراب عمراني ودمار اقتصادي.
- 2 ـ معاهدة فرساي ومخلّفاتها : شروط ترابيّة وعسكريّة ؛ تعويضات وفقدان المستعمرات ؛ خلافات ناجمة عن التسوية.
```

`cours.md`, notion « المقدّمة », exemple : trois questions pour deux parties, à expliquer. Remplacer :
```
3. فالقارئ يعرف منذ البداية ما سيُدرس وبأيّ ترتيب، **لأنّ** الأسئلة تتبع ترتيب التخطيط.
```
par :
```
3. فالقارئ يعرف منذ البداية ما سيُدرس وبأيّ ترتيب، **لأنّ** الأسئلة تتبع ترتيب التخطيط : السؤالان الأوّل والثاني للعنصر I، والثالث للعنصر II.
4. لا ترد عبارة المسودّة «إلى أيّ مدى» بلفظها : وزّعها الكتاب على الأسئلة الثلاثة، وأجابت عنها الخاتمة.
```

**M2 — 02-boss Q6 : la clé « سندا حاسما » oublie 1939.** Le chapitre 13 et le manuel disent que le Livre blanc de mai 1939 limite l'immigration juive et oppose les sionistes à la Grande-Bretagne. À une question « إلى أيّ مدى », la réponse doit le dire ; « حاسم » n'est pas un mot de cette leçon du manuel.

- `02-boss.json` Q6 (le reste ne change pas) :
  - a (clé) : كان سندا أساسيا، رغم تقييد الهجرة سنة 1939
  - explication :
```
السؤال عن مدى المساندة، فالجواب يقدّر هذا المدى ويذكر حدّه : الكتاب الأبيض الثالث (1939) حدّد الهجرة اليهودية. المقاومة والنكبة ونشأة الصهيونية وقائع صحيحة لكنّها لا تقيس دور التحالف.
```

**M3 — 03-revision Q1 : le sujet ne correspond pas aux colonnes.** « دور الحرب في تغيير العالم » appelle les effets de la guerre, pas ses causes ni ses phases. Un élève qui a bien lu le sujet refuserait la colonne « أسباب ».

- `03-revision.json` Q1 (le reste ne change pas) :
  - énoncé :
```
موضوع : «الحرب العالمية الثانية : أسبابها وأطوارها ونتائجها». وزّع المعطيات على خانات المسودّة.
```

**M4 — 04-defi Q3 : بيرل هاربور est contestable et les faits manquent.** Le chapitre 05 appelle « المنعرج » l'entrée en guerre des deux géants, que provoque justement بيرل هاربور. L'énoncé ne dit pas non plus qui a gagné à ستالينغراد. La nouvelle version donne le fait dans l'option et demande la raison.

- `04-defi.json` Q3 (le reste ne change pas) :
  - énoncé :
```
موضوع عن الحرب العالمية الثانية، تخطيطه : I انتصارات المحور (الحرب الخاطفة ؛ سقوط فرنسا ؛ احتلال اليونان ؛ ستالينغراد). II تفوّق الحلفاء («تورش» ؛ نورمنديا ؛ استسلام ألمانيا). أيّ عنصر تنقله من I إلى II، ولماذا؟
```
  - a (`hist.chrono.phases-confondues`) : احتلال اليونان، لأنّه وقع بعد سقوط فرنسا بمدّة
  - b (`hist.notions.notions-voisines-confondues`) : سقوط فرنسا، لأنّ إنزال نورمنديا كان على أرضها
  - c (`hist.notions.notions-voisines-confondues`) : الحرب الخاطفة، لأنّها أسلوب قتال وليست حدثا
  - d (clé) : ستالينغراد، لأنّ السوفيات هزموا فيها ألمانيا
  - explication :
```
يُنقل العنصر الذي يخالف عنوان قسمه : ستالينغراد هزيمة للمحور تنتمي إلى تفوّق الحلفاء. أمّا اليونان وفرنسا فاحتلّهما المحور، والحرب الخاطفة أسلوب حقّق به انتصاراته، فمكانها القسم الأوّل.
```

**M5 — 03-revision Q6 : trois distracteurs absurdes** (l'examen, l'URSS, la rédaction de l'introduction) : la clé se trouve sans rien savoir (règle 16). Le fait de 1962 est au chapitre 16, en cours d'audit : vérifier qu'il y reste.

- `03-revision.json` Q6 (le reste ne change pas) :
  - énoncé :
```
موضوع : «الحياة السياسية بتونس (1956-1987)». سجّل تلميذ : متى أُقرّ الحزب الواحد؟ من كان رئيس الجمهورية؟ أين انعقد مؤتمر 1964؟ أيّ سؤال يضيفه ليفسّر الوقائع؟
```
  - a (`hist.notions.notions-voisines-confondues`) : كيف سُمّي الحزب الحاكم بعد مؤتمر 1964؟
  - b (`hist.notions.notions-voisines-confondues`) : في أيّ شهر مُنع الحزب الشيوعي من النشاط؟
  - c (clé) : ما الذي دفع النظام إلى التشدّد بعد 1962؟
  - d (`hist.notions.notions-voisines-confondues`) : من وجّه إلى الرئيس رسالة نقدية سنة 1966؟
  - explication :
```
الأسئلة المسجّلة تعطي تاريخا واسما ومكانا، وينقصها سؤال عن الأسباب : المحاولة الانقلابية (1962) جعلت النظام يميل إلى التشدّد. والأسئلة الباقية تستحضر اسما أو تاريخا آخر دون تفسير.
```

**M6 — 04-defi Q1 : quatrième question sur les limites d'un sujet** (règles 10 et 55), au niveau d'un d1, et le خطّ أودر ـ نايس n'est pas expliqué. Nouvelle question : le manuel annonce la responsabilité « الأطراف الأخرى » (p. 307) mais son corrigé ne la démontre pas. Faits du chapitre 01. Remplacer la question entière (`type: "multi"`, difficulté 3) :

- `04-defi.json` Q1 (le reste ne change pas) :
  - énoncé :
```
تريد أن تثبت أنّ ألمانيا لم تكن مسؤولة وحدها عن اندلاع الحرب العالمية الأولى. اختر كلّ شاهد يخدم هذه الفكرة.
```
  - a (clé) : تزعّم روسيا توحيد السلاف حول صربيا
  - b (clé) : إعلان النمسا الحرب على صربيا (جويلية 1914)
  - c : انتهاج ألمانيا «السياسة العالمية»
  - d (clé) : إطالة فرنسا الخدمة العسكرية سنة 1913
  - e : إمضاء ألمانيا معاهدة فرساي سنة 1919
  - `answerKey` : `{"correct": ["a", "b", "d"]}`
  - explication :
```
سياسة روسيا في البلقان وقرار النمسا وتسلّح فرنسا تبيّن أدوار أطراف أخرى قبل الحرب. أمّا «السياسة العالمية» فتثبت دور ألمانيا نفسها، ومعاهدة فرساي من نتائج الحرب لا من أسبابها.
```

**M7 — 03-revision Q2 : périmètre perdu** (règles 8 et 37). Les 4000 banques sont américaines, et les trois séries viennent de l'analyse de l'économie américaine. « 18 % على الأكثر » est aussi mal placé.

- `03-revision.json` Q2 (le reste ne change pas) :
  - énoncé :
```
اربط كلّ فكرة بالشاهد الذي يدعمها في مقال عن جذور أزمة الثلاثينات بالولايات المتحدة.
```
  - r1 : بين 1920 و1929 زاد الإنتاج الصناعي من 100 إلى 178 ولم تتجاوز زيادة الأجور 18 %
  - r2 : أفلس أكثر من 4000 بنك أمريكي بين 1929 و1931
  - r3 : بين 1927 و1929 ارتفعت الأسهم 89 % ولم يتجاوز ارتفاع الإنتاج 13 %

**M8 — « القطيعة » est testée sans être enseignée** (02-boss Q3) : le cours coupe la définition du plan chronologique de la p. 306. L'énoncé ne donne pas non plus le fait nécessaire (croissance, puis crise).

`cours.md`, notion « بناء التخطيط », tableau. Remplacer :
```
| الزمني | المواضيع التطوّريّة : مراحل مميّزة ضمن فترة ممتدّة | الحزب الدستوري الجديد في الثلاثينات |
```
par :
```
| الزمني | المواضيع التطوّريّة : مراحل مميّزة ضمن فترة ممتدّة يتخلّلها التواصل، وتعبّر أطرافها عن القطيعة | الحزب الدستوري الجديد في الثلاثينات |
```

`cours.md`, même notion, après le tableau. Remplacer :
```
الكتاب يذكر هذه المواضيع أمثلة دون تفصيل تخطيطها، والتفصيل التالي اقتراح (منّا) من دروسها :
```
par :
```
**القطيعة** (شرح منّا) تغيّر يفصل مرحلة عن أخرى، و**التواصل** ما يستمرّ داخل المرحلة. والصنفان الأساسيان هما الزمني والمحوري، ويلتقيان في الثالث.

الكتاب يذكر هذه المواضيع أمثلة دون تفصيل تخطيطها، والتفصيل التالي اقتراح (منّا) من دروسها :
```

- `02-boss.json` Q3 (le reste ne change pas) :
  - énoncé :
```
موضوع : «الاقتصاد الرأسمالي من 1947 إلى أواسط الثمانينات» (نموّ سريع، ثم كساد منذ السبعينات). تخطيط تلميذ : I الإنتاج ؛ II الاستهلاك ؛ III دولة الرعاية. ما عيبه الأساسي؟
```
  - c (clé) : يخفي القطيعة بين مرحلتي الاقتصاد في هذه الفترة

**M9 — trois énoncés supposent un fait d'une autre leçon.** Quiz Q4 : ordre de quatre événements sans aucun indice. 01-pratique Q4 : quatre termes économiques non définis. 04-defi Q4 : ni « الانكماش » ni le contenu de « نيوديل » ne sont donnés.

- `quiz.json` Q4 (le reste ne change pas) :
  - a : الثورة الكبرى ضدّ سياسة الانتداب
  - b : وعد بلفور أثناء الحرب العالمية الأولى
  - c : قرار التقسيم الصادر عن الأمم المتحدة
  - d : صكّ الانتداب الصادر عن جمعية الأمم

- `01-pratique.json` Q4 (le reste ne change pas) :
  - énoncé :
```
يكتب تلميذ : «صار كلّ بلد يغلق سوقه أمام السلع الأجنبية». أيّ جملة تعبّر عن فكرته بمعجم المادّة؟
```
  - a (`hist.notions.notions-voisines-confondues`) : انتهجت الدول سياسة انكماش، فضغطت على نفقاتها
  - b (`hist.notions.notions-voisines-confondues`) : اعتمدت الدول المقايضة، فبادلت السلع بالسلع
  - c (`hist.notions.notions-voisines-confondues`) : لجأت الدول إلى الخوصصة، فباعت مؤسّساتها العمومية
  - d (clé) : انتهجت الدول سياسة حمائية، فحمت سوقها الداخلية
  - explication :
```
إغلاق السوق أمام السلع الأجنبية هو الحمائية. أمّا الانكماش فيخصّ النفقات والأجور، والمقايضة طريقة في التبادل، والخوصصة تفويت في مؤسّسات الدولة.
```

- `04-defi.json` Q4 (le reste ne change pas) :
  - énoncé :
```
فقرة تلميذ : «عمّقت سياسة الانكماش (الضغط على النفقات والأجور) الأزمة. ودليل ذلك المشاريع الكبرى التي موّلها «نيوديل» منذ 1933». ما الخلل في استدلاله؟
```
  - c (`hist.chrono.succession-inversee`) : الشاهد سابق لانهيار بورصة 1929 فلا يتّصل بالأزمة

## MINOR

**m1 — le cours étend « المسودّة » aux cinq étapes et ne signale pas ses propres « لأنّ ».** Le manuel n'écrit « المسودّة » qu'aux étapes 2 et 5.

`cours.md`, après la première figure. Remplacer :
```
في الرسم : خمس خطوات تحضيرية على المسودّة، ثم ثلاثة أقسام محرّرة. ونتبع فيها كلّها موضوع الكتاب : **«بيّن دور ألمانيا في الحرب العالميّة الأولى»**.
```
par :
```
في الرسم : خمس خطوات تحضيرية، ثم ثلاثة أقسام محرّرة. ويذكر الكتاب المسودّة صراحة في الخطوتين 2 و5. ونتبع فيها كلّها موضوع الكتاب : **«بيّن دور ألمانيا في الحرب العالميّة الأولى»**. وما يأتي بعد «لأنّ» في الأمثلة شرح منّا، إلاّ تعليل اختيار التخطيط الزمني فهو من الكتاب.
```

`cours.md`, première figure, titre de la partie I. Remplacer :
```
I ـ العمل التحضيري (على المسودّة)</text>
```
par :
```
I ـ العمل التحضيري</text>
```

**m2 — « في وقت معيّن » n'est pas dans le manuel** (p. 306 : « تفضي إلى تقديم حصيلة »).

`cours.md`, notion « بناء التخطيط », `::: verifie`. Remplacer :
```
التطوّري يتتبّع تغيّر مسألة عبر مراحل، أمّا اللوحة فتقدّم حصيلة وضع في وقت معيّن عبر محاور.
```
par :
```
التطوّري يبحث عن مراحل مميّزة ضمن فترة ممتدّة، أمّا اللوحة فتفضي إلى تقديم حصيلة عبر محاور، مثل وضع البلاد «غداة الحرب».
```

**m3 — le cours place la réponse dans la seule conclusion**, l'explication de la quiz Q5 dans le développement et la conclusion.

`cours.md`, notion « المقدّمة », `::: piege`. Remplacer :
```
مكان الأولى الجوهر، ومكان الثاني الخاتمة.
```
par :
```
مكان الأولى الجوهر، والجواب تبرهن عليه في الجوهر وتصوغه في الخاتمة.
```

**m4 — quiz Q1 : la clé est la seule option datée.**

- `quiz.json` Q1 (le reste ne change pas) :
  - a (clé) : الصدمة النفطية الثانية (1979)
  - b (`hist.chrono.phases-confondues`) : رخص النفط حتى سنة 1972
  - c (`hist.chrono.phases-confondues`) : نموّ الصادرات بين 1948 و1972
  - d (`hist.chrono.phases-confondues`) : تراجع الفلاحين في بداية السبعينات
  - explication :
```
حدود الموضوع 1947-1973، وصدمة 1979 لاحقة لها. أمّا رخص النفط ونموّ الصادرات وتراجع الفلاحين فتواريخها داخل الفترة، ومنها بداية السبعينات.
```

**m5 — quiz Q5 : « فكيف حصلت على استقلالها » peut passer pour une simple question de fait**, donc pour une problématique absente (option c).

- `quiz.json` Q5 (le reste ne change pas) :
  - énoncé :
```
موضوع عن مسيرة ليبيا نحو الاستقلال. مقدّمة تلميذ : «بعد الحرب العالمية الثانية خضعت ليبيا لإدارة بريطانية وفرنسية. فما العوامل التي قادتها إلى الاستقلال سنة 1951؟» ثم ينتقل إلى الجوهر. ماذا ينقصها؟
```

**m6 — quiz Q3 : la clé est la seule à reprendre « الانفراج » et « العملاقين »**, et aucun distracteur ne couvre la moitié du sujet.

- `quiz.json` Q3 (le reste ne change pas) :
  - b (`hist.methode.plan-hors-sujet`) : ما أبرز مجالات التقارب بين العملاقين في زمن الانفراج؟
  - explication :
```
السؤال المركزي يحتاج إلى المظاهر وإلى الحدود معا. سؤال «سالت 1» تكفيه سنة، وسؤال المجالات يترك الحدود، وانهيار الاتحاد السوفياتي مسألة لاحقة خارج الموضوع.
```

**m7 — 03-revision Q4 : « فما حقّقته » est incorrect pour poser une question**, et les deux phrases interrogatives commencent par « ف ».

- `03-revision.json` Q4 (le reste ne change pas) :
  - a : وماذا حقّقت على المستوى العسكري؟ وماذا حقّقت على مستوى الأرض؟

**m8 — trois formulations.** 04-defi Q2 : c affirme que les traités ont imposé leurs conditions à l'Italie, qui était dans le camp des vainqueurs ; a dit « بعد الحكم ». 02-boss Q4 : « فتكوّن » fait de la déposition la cause unique de l'armée de libération. 02-boss Q2 : guillemets doublés « ««نيوديل» ».

- `04-defi.json` Q2 (le reste ne change pas) :
  - a (`hist.chrono.phases-confondues`) : كيف أطّر النظامان الفاشي والنازي الشباب؟
  - c (`hist.methode.plan-hors-sujet`) : كيف أذكى سلم 1919 الشعور القومي في إيطاليا وألمانيا؟
  - explication :
```
التكليف والانتخابات وجه شرعي، والعنف وجه آخر، وكلّها تخصّ الوصول إلى السلطة. التأطير والاقتصاد يأتيان بعده، وسلم 1919 لا يذكره أيّ معطى.
```

- `02-boss.json` Q4 (le reste ne change pas) :
  - d (clé) : وفي 1953 خُلع السلطان، ثم ظهر جيش التحرير

- `02-boss.json` Q2 (le reste ne change pas) :
  - énoncé :
```
موضوع عن إجراءات «نيوديل» وحدودها. كتب تلميذ الإشكالية : «ما هي الإجراءات التي تضمّنها «نيوديل»؟». ما أدقّ نقد لها؟
```
