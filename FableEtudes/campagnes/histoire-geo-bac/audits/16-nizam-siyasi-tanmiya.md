# Audit — 16-nizam-siyasi-tanmiya (H16, manuel 207422P00 p. 286-304)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 8 MAJOR, 15 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de voir clés et explications. Aucune clé fausse, aucune question à deux réponses défendables.
Pages lues à l'image : 286 à 303. Notices des p. 318-321 et p. 304 : fiche et couche texte seulement. Aucune erreur trouvée dans la transcription de la fiche.
Chapitre livré : `content:check`, `figures:check`, `qa:strict` à 0 erreur (relancés). `controle.py` : clé la plus longue 4/26, la plus courte 3/26. Rendu à 390 px : 7 tableaux entiers, aucun `|`, `**` ou `:::` visible ; frise rendue à part, 15 dates dans l'ordre, aucun débordement.
Tous les remplacements ci-dessous ont été appliqués ensemble sur une copie hors dépôt : chaque texte à remplacer y figure une seule fois, lettres de clé inchangées, clé la plus longue 3/26, la plus courte 2/26, étiquettes toutes existantes, chaque `coursePitfalls` encore porté, notions de 60 lignes au plus, rendu propre, patron de leçon sans alerte. **`content:check`, `qa:strict` et la tranche n'ont pas été relancés sur la copie : à faire après application.**

## Les vérifications demandées

- **Chiffres, dates, noms, articles** : ceux du cours, des questions et des explications sont conformes à l'image. Art. 40 et 51, 19 mars 1975, 6 novembre 1970, 27 avril 1972, 31 décembre 1973, août 1974 : justes. Réserve de fidélité : la loi de 1973 (m5).
- **Sujet sensible** : البلهوان et التليلي sont présentés à longueur comparable, chacun sous son nom. « الخدمات الجليلة » est donné comme texte de l'amendement, « نموذجا متفرّدا » comme conclusion du livre, « محاولة فاشلة لزعزعة النظام » comme propos de مزالي, l'accusation contre بن صالح comme chef d'inculpation. Restent deux formules de l'auteur et trois reprises non attribuées (M5).
- **Personne n'est présenté comme en fonction aujourd'hui.** La limite de 1987 est dite, mais pas que chiffres et éloges sont ceux du livre (m1).
- **نويرة, 114 mois** : aucune question, bien. Mais l'écart est constaté sans être expliqué. Les six durées de la p. 290 font 379 mois, soit d'avril 1956 à novembre 1987 sans trou : le tableau compte نويرة jusqu'à l'arrivée de مزالي (avril 1980), le texte l'arrête en janvier 1980, environ 110 mois. Expliqué dans M1.
- **Balances et dette** : chaque question porte ses données, l'élève peut donc répondre à toutes. Le cours, lui, ne sert pas la consigne n° 1 de la p. 294 et n'explique pas نسبة التداين. Ajout rédigé en M2 : la balance commerciale entre au cours (et sa question est remplacée), la balance agricole et la dette restent les documents neufs du défi.
- **ناتج داخلي / ناتج قومي** : la mention est exacte et loyale ; elle porte sur le sens de deux termes, la règle 52 n'est pas enfreinte. Mais elle ne dit pas en quoi ils diffèrent, et défi Q4 la répète. Définition et question réécrites (M2).
- **450 ألف** : absent du chapitre, bien écarté ; 22 % (1956) aussi. **40.3 % contre 28 %** : écartés des questions à raison, mais en silence. Ce ne sont pas deux mesures de la même chose : part des investissements *inscrits au plan décennal* contre part du *volume des investissements* 1962-1972 (m7).
- **Statistiques datées** : toutes le sont dans l'énoncé.
- **Consignes du manuel mal servies** : p. 291 n° 1, p. 293 n° 1, p. 302, p. 303 (constitution, objectifs) : M1 et m1 ; p. 294 n° 1 : M2. La méthode de lecture d'un tableau (p. 293) est complète.
- **Rubriques p. 303** : les 6 événements, 7 personnalités et 6 termes y sont. Le manuel n'a de notice ni pour صفر ni pour بن علي : ne rien ajouter ; le tableau de M1 complète.
- **Doublons avec 14 et 15** : aucune question en double (énoncés relus un à un). Le cours rappelle l'art. 40 et la constitution, déjà au chapitre 15, sans les rejouer.

**À ajouter aux « Anomalies » de `parts/H16.md`** : somme des durées = 379 mois, ce qui explique les 114 ; 40.3 % (inscrit au plan) et 28 % (volume 1962-1972) n'ont pas la même base.

## MAJOR

### M1 — consignes du manuel mal servies : documents visés absents du cours

`cours.md` — consigne p. 303 (« خصائص دستور 1959 في علاقة بشخصية بورقيبة وتحدّيات المرحلة ») : les défis ne sont pas dits ; « وعزّز مكانته » mal accordé. Remplacer :
```
وعزّز مكانته، حسب الكتاب، شخصيته «الكاريزمية» والصلاحيات الواسعة التي منحها له دستور 1 جوان 1959. ونصّ الفصل 40 منه على انتخاب رئيس الجمهورية لمدّة 5 أعوام.
```
par :
```
ويفسّر الكتاب قوّة مكانته بشخصيته «الكاريزمية» وبالصلاحيات الواسعة التي منحها له دستور 1 جوان 1959 لمواجهة تحدّيات المرحلة : تثبيت مؤسّسات الدولة، وتدعيم المسار الديمقراطي، وترسيخ «الوحدة القومية». ونصّ الفصل 40 منه على انتخاب رئيس الجمهورية لمدّة 5 أعوام انتخابا حرّا مباشرا سرّيا.
```

`cours.md` — consigne n° 1 p. 291 (documents 1 et 2) : le tableau des gouvernements n'est pas donné ; l'écart 114 mois / janvier 1980 est constaté sans être expliqué (règle 54). Remplacer :
```
**تعاقب الحكومات :** بورقيبة، فالأدغم، فنويرة، فمزالي، فصفر، فبن علي. وفي حكومة نويرة لا يتّفق الكتاب مع نفسه : جدول تعاقب الحكومات يعطيها 114 شهرا، ونصّ الخلاصة يضعها بين نوفمبر 1970 وجانفي 1980، وهي مدّة أقصر من ذلك.
```
par :
```
**تعاقب الحكومات (1956-1987) :**

| الحكومة | مدّتها بالأشهر | عدد أعضائها |
| --- | --- | --- |
| الحبيب بورقيبة | 16 | 17 |
| الباهي الأدغم | 159 | 48 |
| الهادي نويرة | 114 | 69 |
| محمد مزالي | 74 | 52 |
| رشيد صفر | 15 | 35 |
| زين العابدين بن علي | 1 | 31 |

في الجدول حكومتان طويلتان، الأدغم ونويرة، ثم تعاقب أسرع في آخر العهد. وتمتدّ الأشهر الـ114 لحكومة نويرة إلى ربيع 1980، أي إلى بداية حكومة مزالي تقريبا ؛ أمّا نصّ الخلاصة فيوقفها في جانفي 1980، أي بعد نحو 110 أشهر.
```

`cours.md` — consigne n° 1 p. 293 (documents 1 à 5) : la série industrielle est annoncée sans une seule valeur. Remplacer :
```
تطوّر أيضا عدد المشتغلين بالصناعة وقيمتها المضافة، والمداخيل الخارجية من النفط والسياحة والمهاجرين، التي مثّلت من مداخيل الدولة 44.1% (1974) و58% (1981) و49.1% (1985) و37.2% (1986).
```
par :
```
وارتفع عدد المشتغلين بالصناعة من 40000 (1960) إلى 90000 (1970) ثم 210000 (1980) ثم 330000 (1989)، وقيمتها المضافة من 7% من الدخل القومي الخام إلى 8% ثم 12% ثم 18% في السنوات نفسها.

أمّا المداخيل الخارجية من النفط والسياحة والمهاجرين فمثّلت من مداخيل الدولة 44.1% (1974) و58% (1981) و49.1% (1985) و37.2% (1986) : ارتفاع ثم تراجع.
```

`cours.md` — consigne p. 302 (« حدودها المجالية ») : ni région ni chiffre, et « الحصيلة الهجرية », testée en 04-defi Q5, n'est pas définie. Le remplacement ouvre un **nouveau paragraphe** : laisser une ligne vide avant. Remplacer :
```
ويعرض الكتاب توزّعا غير متساو للاستثمارات العمومية بين الأقاليم، وحصيلة هجرية سلبية لأقاليم عديدة (1969-1975).
```
par :
```
**الفوارق بين الأقاليم :** في المخطّط السادس (1982-1986) نال إقليم تونس والشمال الشرقي 46.94% من الاستثمارات العمومية، مقابل 7.19% للوسط الغربي. و**الحصيلة الهجرية** لإقليم هي عدد الوافدين إليه ناقص عدد المغادرين (شرح منّا) : كانت بين 1969 و1975 إيجابية في إقليم تونس (40100) والوسط الشرقي (6110) والجنوب الشرقي (1830)، وسلبية في الأقاليم الأربعة الأخرى.
```

### M2 — crise économique : données et termes manquants, deux défis qui n'en sont pas

`cours.md` — le cours ne donne pas les chiffres de la crise (consigne n° 1 p. 294, documents 1 à 5) et « نسبة التداين » n'est jamais expliquée ; « نموّ الناتج » pour « نسبة نموّ ». Remplacer :
```
**مؤشّرات الأزمة :** نموّ الناتج القومي الخام من 7.3% (1978-1981) إلى 3.9% (1982-1985). وحسب عزّام محجوب، بين 1981 و1986 : ضعف النموّ وتباطؤ الصادرات وارتفاع التضخّم وثقل الدين. وظلّ الميزان التجاري، والفلاحي أيضا، عاجزا، وزاد الدين الخارجي.
```
par :
```
**مؤشّرات الأزمة :** تراجعت نسبة نموّ الناتج القومي الخام من 7.3% (1978-1981) إلى 3.9% (1982-1985). ويقدّم عزّام محجوب أرقام الفترة 1981-1986 : نموّ الناتج الداخلي الخام 2.3%، ونموّ الصادرات 0.7%، والتضخّم 9.2%، ونسبة التداين 41.1%، وخدمة الدين 21.9%. ويذكر نصّ الخلاصة أنّ نسبة التداين انتقلت من 38% إلى 46% بين 1981 و1985.

وفي الميزان التجاري (1981 ثم 1984 ثم 1987)، كانت الواردات 1884 ثم 2509 ثم 2510 مليون دينار، والصادرات 1229 ثم 1399 ثم 1771، ونسبة التغطية 65.25% ثم 55.76% ثم 70.57%. فالعجز قائم في السنوات الثلاث : اتّسع العجز سنة 1984، ثم خفّ سنة 1987 دون أن يزول. وكان الميزان الفلاحي عاجزا أيضا (1985 و1988)، وزاد الدين الخارجي بين السنتين نفسيهما : ستقرأ أرقامهما في التحدّي.
```

`cours.md` — définitions : le cours dit que les deux produits diffèrent sans dire en quoi ; ajoute نسبة التداين et خدمة الدين. Remplacer :
```
و**الناتج الداخلي الخام** و**الناتج القومي الخام** مقياسان مختلفان للإنتاج، فلا يقارن رقم أحدهما برقم الآخر مباشرة (شرح منّا).
```
par :
```
و**الناتج الداخلي الخام** قيمة ما يُنتج داخل البلاد، و**الناتج القومي الخام** يضيف إليه صافي المداخيل المتبادلة مع الخارج (شرح منّا). و**نسبة التداين** ما يمثّله الدين الخارجي من الدخل القومي الخام، و**خدمة الدين** ما يُدفع لتسديده مع فوائده (شرح منّا).
```

`exercices/04-defi.json` **Q2** — simple lecture (46.5 puis 56.9) : pas un défi (règles 9 et 55). Le remplacement croise valeur et part. Base de la نسبة : p. 300. Remplacer la question entière par :
> الدين الخارجي حسب كتاب التاريخ: 3180 مليون دينار سنة 1985 و4975 سنة 1988، أي أنّه ضُرب في نحو 1.56. ونسبة التداين من الدخل القومي الخام: 46.5% ثم 56.9%، أي أنّها ضُربت في نحو 1.22. ما الذي يفسّر الفارق؟

- a : انخفض الدخل القومي بين السنتين (`hist.donnees.lecture-erronee`)
- b : النسبة تقيس خدمة الدين لا قيمته (`hist.notions.notions-voisines-confondues`)
- c (clé) : نما الدخل القومي أيضا، لكن أبطأ من الدين
- d : أحد الرقمين خاطئ، فالقيمة والنسبة تتطوّران دائما بالقدر نفسه (`hist.donnees.part-prise-pour-volume`)

Explication :
> النسبة حاصل قسمة الدين على الدخل القومي. لو بقي الدخل ثابتا لضُربت النسبة في 1.56 مثل الدين، ولو انخفض لارتفعت أكثر. فقد نما الدخل، لكنّ الدين نما أسرع منه، ولذلك ثقل عبؤه.

`exercices/04-defi.json` **Q4** — la clé répète la définition du cours, et les distracteurs b et c se rejettent à la seule lecture. Remplacer la question entière par :
> يذكر عزّام محجوب نموّا للناتج الداخلي الخام بـ2.3% (1981-1986)، ويذكر عبد الستّار قريسة نموّا للناتج القومي الخام بـ3.9% (1982-1985). يقول قارئ: «أحد الرقمين خاطئ حتما». ما الردّ؟

- a : هو محقّ، فالفترتان تشتركان في أربع سنوات كاملة (`hist.donnees.lecture-erronee`)
- b : هو مخطئ، فالناتج القومي ينمو دائما أسرع من الداخلي (`hist.notions.generalisation-abusive`)
- c : هو محقّ، إذ لا يصف الرقمان معا نموّا ضعيفا (`hist.donnees.lecture-erronee`)
- d (clé) : هو مخطئ، فالمقياسان والفترتان غير متطابقين

Explication :
> الناتج القومي يضيف إلى الداخلي صافي المداخيل المتبادلة مع الخارج، ورقم محجوب يشمل أيضا 1981 و1986. فاشتراك الفترتين في أربع سنوات لا يكفي للحكم بالخطأ. والرقمان متّفقان في الاتجاه: 3.9% أقلّ من 7.3% (1978-1981)، ومحجوب يصف 2.3% بالنموّ الضعيف.

### M3 — contradiction interne sur l'abandon du تعاضد

`cours.md` — « حكومته تخلّت عن التعاضد » contredit le `::: piege` de la notion précédente et quiz Q3 (abandon en septembre 1969, avant نويرة). Le manuel (p. 299) parle de « تصفية آثار التّعاضد ». Remplacer :
```
حكومته تخلّت عن التعاضد وانفتحت على القطاع الخاصّ، وتمسّكت سياسيا بالنظام الأحادي.
```
par :
```
اقتصاديا، انفتحت حكومته على القطاع الخاصّ وعملت على تصفية آثار التعاضد، بعد التخلّي عن تجربته في سبتمبر 1969. وسياسيا، تمسّكت بالنظام الأحادي.
```

### M4 — lien de cause absent du manuel dans un exemple résolu

`cours.md` — exemple résolu : le pas 2 et son « لأنّ » (revenu moindre du producteur) ne sont pas dans le manuel (règles 3 et 4). Remplacer :
```
::: exemple كيف تحوّل هذه السياسة فائض الفلاحة إلى قطاعات أخرى ؟

1. تحدّد الدولة أسعارا متدنّية للمواد الفلاحية الأساسية عند الإنتاج.
2. فيحصل المنتج على دخل أقلّ، **لأنّ** السعر لا يرتفع مع السوق.
3. والغاية التي يذكرها الكتاب : تحويل الفائض الفلاحي إلى القطاعات الأخرى لتمويلها.
```
par :
```
::: exemple من أين موّلت الدولة سياسة الستينات ؟

1. من الداخل : رفع الضرائب والضغط على الأجور.
2. ومن الفلاحة : أسعار متدنّية عند الإنتاج، **لأنّ** الهدف، حسب الكتاب، تحويل الفائض الفلاحي إلى القطاعات الأخرى.
3. ومن الخارج : قروض، منها 180 مليون دينار في ديسمبر 1961. **فالتمويل** جمع بين موارد داخلية وخارجية.
```

### M5 — formules de l'auteur et mots du manuel non attribués

`cours.md` — mots du manuel servis comme ceux du cours (règle 30) : « الانفراج المحدود » est un jugement ajouté. Remplacer :
```
**الانفراج المحدود (1977) :** السماح
```
par :
```
**قرارات 1977 :** السماح
```

`cours.md` — « قمع » (p. 290) est le mot du manuel : l'attribuer. Remplacer :
```
وقُمع الإضراب العام واعتُقل العشرات من النقابيين وحوكموا.
```
par :
```
ويذكر جدول الكتاب «قمع الإضراب العام» واعتقال العشرات من النقابيين ومحاكمتهم.
```

`cours.md` — idem pour 1985. Remplacer :
```
ومن ذلك، في أواخر 1985، قمع اتحاد الشغل
```
par :
```
ومن ذلك، حسب جدول الكتاب، في أواخر 1985، قمع اتحاد الشغل
```

`cours.md` — « تنامي المدّ الأصولي » (p. 295), repris sans guillemets ni attribution. Remplacer :
```
واحتجاجات طلابية وتنامي المدّ الأصولي.
```
par :
```
واحتجاجات طلابية، وما يسمّيه الكتاب «تنامي المدّ الأصولي».
```

`cours.md` — accroche de III-1 : « كبيرة » et « حقيقية » sont des adjectifs de l'auteur, sans attribution. Remplacer :
```
مكاسب كبيرة واختلالات حقيقية.
```
par :
```
مكاسب واختلالات، كما يعرضها الكتاب.
```

### M6 — questions de plan et de problématique trop faciles, clé incomplète

`exercices/04-defi.json` **Q6** — la clé « من التعاضد إلى الانفتاح » laisse de côté le départ libéral et le programme de 1986 (règle 19) ; b et d sont hors sujet au premier regard. Remplacer la question entière par :
> موضوع: «التجارب التنموية في العهد البورقيبي: الاختيارات والنتائج». أيّ إشكالية تغطّيه كلّه؟

- a : كيف دفع ضعف رأس المال الخاصّ الدولة إلى الاقتصاد الموجّه؟ (`hist.methode.plan-hors-sujet`)
- b : كيف انتقلت الدولة من التعاضد إلى الانفتاح ثم إلى الإصلاح الهيكلي؟ (`hist.methode.plan-hors-sujet`)
- c (clé) : كيف تعاقبت الاختيارات التنموية وما حصيلتها وما حدودها؟
- d : ما المكاسب والاختلالات التي خلّفتها التجارب التنموية؟ (`hist.methode.plan-hors-sujet`)

Explication :
> للموضوع طرفان: الاختيارات والنتائج. سؤال رأس المال الخاصّ يخصّ اختيارا واحدا، وسؤال الانتقال إلى الإصلاح الهيكلي يتتبّع الاختيارات دون نتائجها، وسؤال المكاسب والاختلالات يقتصر على النتائج.

`exercices/02-boss.json` **Q4** — trois distracteurs hors sujet au premier regard : pas un d3 (règle 9). Remplacer la question entière par :
> موضوع المقال: «الحياة السياسية في تونس (1959-1987): بين الانغلاق ومحاولات الانفتاح». أيّ تخطيط يطابقه؟

- a (clé) : تركيز الحزب الواحد، ثم تواصل الانغلاق، ثم انفتاح نسبي لم يدم
- b : التجربة الاشتراكية، ثم الانفتاح الاقتصادي، ثم الإصلاح الهيكلي (`hist.methode.plan-hors-sujet`)
- c : محاولة 1962، ثم مؤتمر بنزرت، ثم الرئاسة مدى الحياة سنة 1975 (`hist.methode.plan-hors-sujet`)
- d : انفتاح في عهد نويرة، ثم انغلاق في بداية عهد مزالي، ثم نهاية العهد (`hist.chrono.phases-confondues`)

Explication :
> التخطيط المطابق يغطّي الفترة وطرفي الموضوع. تخطيط التجربة الاشتراكية والإصلاح الهيكلي اقتصادي. والوقوف عند 1975 يهمل محاولات الانفتاح. أمّا نسبة الانفتاح السياسي إلى نويرة والانغلاق إلى بداية عهد مزالي فتقلب ما في الدرس.

### M7 — trop de calcul, politique sous-interrogée

`exercices/02-boss.json` **Q6** — calcul de pourcentages sans histoire, classé d3 ; 11 questions sur 30 sont de l'arithmétique. Le remplacement croise les documents 7 et la الخلاصة (p. 295 et 301). Remplacer la question entière par :
> نقلت «الصباح» (4 جانفي 1984) عن مزالي أنّ أحداث الخبز «محاولة فاشلة لزعزعة النظام»، ويرى الكتاب أنّها «تعبير عن الشعور بالغضب والإحباط». بم تختلف القراءتان؟

- a : الأولى تفسّرها بانسداد الآفاق، والثانية بإرادة زعزعة النظام (`hist.acteurs.positions-interverties`)
- b : الأولى تنفي وقوع الأحداث، والثانية تثبت وقوعها (`hist.donnees.lecture-erronee`)
- c (clé) : الأولى تفسّرها بإرادة زعزعة النظام، والثانية بأوضاع البلاد
- d : الأولى تردّها إلى سعر الخبز وحده، والثانية إلى اتحاد الشغل (`hist.document.hors-document`)

Explication :
> قول مزالي موقف رئيس الحكومة أثناء الأحداث، وقراءة الكتاب تربطها بواقع انسدّت آفاقه الاقتصادية والاجتماعية والسياسية. ولا ينفي أيّ منهما وقوعها، ولا يذكر أيّ منهما اتحاد الشغل سببا لها.

`exercices/01-pratique.json` **Q1** — le tableau entre dans le cours (M2) ; remplacer par une lecture de texte, document 1 p. 288. Remplacer la question entière par :
> يبرّر علي البلهوان النظام الرئاسي: «لكي لا تتشتّت المسؤوليات ولا يتوزّع النّفوذ»، ويضيف: «وفي الوقت نفسه فرّقنا السّلطات». ماذا يريد أن يبيّن بالإضافة؟

- a (clé) : أنّ قوّة السلطة التنفيذية لا تعني جمع السلطات
- b : أنّ النفوذ موزّع بالتساوي بين أعضاء الحكومة (`hist.donnees.lecture-erronee`)
- c : أنّ الدستور تخلّى عن السلطة التنفيذية القويّة (`hist.donnees.lecture-erronee`)
- d : أنّ الحزب الحاكم يراقب السلطات الثلاث (`hist.document.hors-document`)

Explication :
> يدافع البلهوان عن سلطة تنفيذية قويّة، ثم يذكّر بأنّ الدستور فرّق السلطات. فهو لا يتخلّى عن قوّة التنفيذ، ولا يتحدّث هنا عن الحزب.

`exercices/01-pratique.json` **Q3** — la série entre dans le cours (M1) ; remplacer par une question politique (p. 298). Remplacer la question entière par :
> قاد أحمد بن صالح تجربة التعاضد في الستينات، ثم قاد حركة الوحدة الشعبية المعارضة. ماذا يبيّن هذا المسار؟

- a : أنّ الحركة نشأت قبل تجربة التعاضد (`hist.chrono.succession-inversee`)
- b (clé) : أنّ من قادة المعارضة من تولّى مهامّ في الدولة والحزب
- c : أنّ الحزب الحاكم قبل تعدّد المنابر داخله منذ سنة 1971 (`hist.donnees.lecture-erronee`)
- d : أنّ الحركة فرع من الحزب الشيوعي (`hist.notions.notions-voisines-confondues`)

Explication :
> يذكر الكتاب أنّ بن صالح والمستيري تولّيا مهامّ قيادية في الدولة والحزب قبل المعارضة. وقد رفض الحزب سنة 1971 تعدّد المنابر، والحركة انبعثت منه لا من الحزب الشيوعي.

### M8 — questions qui rejouent le cours

`exercices/03-revision.json` **Q6** — rejoue mot pour mot la `::: definition` « وقفة تأمّل ». Remplacer la question entière par :
> من بين ما يذكره الدرس عن أزمة التعاضد، ما الذي يعود إلى طريقة تطبيق السياسة نفسها؟

- a : توالي سنوات الجفاف (`hist.causalite.facteur-mal-rattache`)
- b : تراجع أسعار النفط في السوق العالمية (`hist.chrono.phases-confondues`)
- c : الإجراءات الحمائية الأوروبية (`hist.chrono.phases-confondues`)
- d (clé) : التعميم دون دراسات مسبقة

Explication :
> يرى حافظ ستهم أنّ التعميم دون دراسات مسبقة سبّب أخطاء وإجراءات اعتباطية. أمّا الجفاف فعامل طبيعي، وأسعار النفط والحماية الأوروبية من عوامل أزمة الثمانينات.

`quiz.json` **Q5** (`matching`) — rejoue le tableau des lois et le `::: piege`. Remplacer la question entière par :
> اربط كلّ حالة مفترضة بالقانون الذي يناسبها.

- l1 : مصنع برأس مال أجنبي يصدّر إنتاجه
- l2 : باعث مؤسّسة صغيرة يستقرّ بمنطقة ريفية
- l3 : معمل تحويلي يبيع إنتاجه داخل تونس
- r1 : قانون أوت 1974
- r2 : قانون أفريل 1972
- r3 : قانون ديسمبر 1973

Paires : l1-r2, l2-r3, l3-r1

Explication :
> قانون 1972 يشجّع التصدير والاستثمار الأجنبي، وقانون 1973 المؤسّسات الصغرى والتوطّن بالمناطق الداخلية والريفية، وقانون 1974 الصناعات التحويلية للسوق الداخلية.

`exercices/03-revision.json` **Q5** (`matching`) — rejoue la liste « هياكل لفائدة الخواصّ ». Remplacer la question entière par :
> اربط كلّ حاجة مفترضة بالهيكل الذي يستجيب لها.

- l1 : تخفيف ثمن مادّة أساسية على المستهلك
- l2 : إعداد ملفّ فنّي لمشروع خاصّ
- l3 : إيجاد قطعة أرض مهيّأة لمصنع
- l4 : تشجيع باعث يستقرّ بعيدا عن العاصمة
- r1 : الوكالة العقارية الصناعية
- r2 : صندوق التعويض
- r3 : صندوق النهوض باللامركزية الصناعية
- r4 : وكالة النهوض بالصناعات

Paires : l1-r2, l2-r4, l3-r1, l4-r3

Explication :
> صندوق التعويض يدعم الأسعار عند الاستهلاك، ووكالة النهوض بالصناعات تتكفّل بالدراسات، والوكالة العقارية تهيّئ الأراضي، وصندوق اللامركزية يحفّز الباعثين خارج محيط العاصمة.

## MINOR

**m1** — `cours.md` — limite temporelle : la phrase sur la date de parution n'aide pas l'élève ; rien ne lui dit que les chiffres et les éloges sont ceux du livre. Les objectifs de l'État (consigne « المقدّمة » p. 303) manquent. Remplacer :
```
يقف هذا الدرس عند 7 نوفمبر 1987، والكتاب لا يتجاوز تاريخ إصداره : ما جدّ بعد ذلك ليس من هذا الدرس.
```
par :
```
هدف التجارب التنموية كما يعرضه الكتاب : تجاوز مظاهر التخلّف الموروث عن الاستعمار، وتحقيق تنمية متوازنة بين القطاعات والجهات والفئات.

يقف هذا الدرس عند 7 نوفمبر 1987، وما جدّ بعد ذلك ليس منه. والأرقام والتقييمات الواردة هنا هي أرقام الكتاب وتقييماته لتلك الفترة، لا وصف للبلاد اليوم.
```

**m2** — `cours.md` — frise : elle commence en 1959, la leçon en 1956 ; l'orientation libérale des premières années n'y est pas. Remplacer :
```
في السلّم ثلاثة أطوار :
```
par :
```
قبل هذه المحطّات، تبنّت الدولة في السنوات الأولى للاستقلال توجّها اقتصاديا ليبراليا. ثم نقرأ في السلّم ثلاثة أطوار :
```

**m3** — `cours.md` — parti unique : le manuel donne janvier (p. 288) et le 2 mars 1963 (p. 296) ; le dire (règles 38 et 54). Remplacer :
```
| 1963 | إقرار نظام الحزب الواحد |
```
par :
```
| 1963 | إقرار نظام الحزب الواحد (في جانفي حسب جدول الكتاب، وبداية من 2 مارس حسب نصّ الخلاصة : احفظ السنة) |
```

**m4** — `cours.md` — document 6 p. 289 : trois plans, un seul est nommé. Remplacer :
```
أوّلها ثلاثي (1962-1964)، تقوم على التخطيط الشامل.
```
par :
```
أوّلها ثلاثي (1962-1964) يليه مخطّطان رباعيان، تقوم على التخطيط الشامل.
```

**m5** — `cours.md` — loi de 1973 : « خارج تونس والساحل » n'est pas ce que dit la p. 290 (« بالمناطق الدّاخليّة والرّيفيّة »). Remplacer :
```
المؤسّسات الصغرى والمتوسطة، والتمركز خارج تونس والساحل
```
par :
```
المؤسّسات الصغرى والمتوسطة، والتوطّن بالمناطق الداخلية والريفية
```

**m6** — `cours.md` — VIe plan : le manuel (p. 291) fait parler « الاشتراكية التّونسية », ce que l'élève doit voir. Remplacer :
```
ويقرّ المخطّط السادس بمكان فسيح للقطاع الخاصّ مع رفض
```
par :
```
ويقول المخطّط السادس إنّ «الاشتراكية التّونسية» تهيّئ مكانا فسيحا للقطاع الخاصّ وتشجّعه، وترفض
```

**m7** — `cours.md` — 40.3 % (p. 297) et 28 % (p. 291) : écartés sans un mot, alors que deux consignes portent sur l'industrialisation (règles 38 et 54). Remplacer :
```
ثم 42.4% (1977-1981). وأُنجز
```
par :
```
ثم 42.4% (1977-1981). ويذكر نصّ الخلاصة ما لا يقلّ عن 40.3% للستينات : هذه حصّة الصناعة من الاستثمارات المدرجة في المخطّط العشري، فلا تخلطها بنسبة 28% من حجم الاستثمارات (1962-1972). وأُنجز
```

**m8** — `cours.md` — médecins et pharmaciens : « تضاعف تقريبا » est la phrase du manuel (p. 300) ; son tableau (p. 292) donne 1079 puis 1861, soit 1.7 fois. Remplacer :
```
عدد الأطبّاء والصيادلة تضاعف تقريبا (1956-1982).
```
par :
```
عدد الأطبّاء والصيادلة «تضاعف تقريبا» حسب نصّ الكتاب، ومجموعهما في جدوله 1079 (1956) ثم 1861 (1982)، أي نحو 1.7 مرّة.
```

**m9** — `cours.md` — accroissement naturel (p. 302) : évoqué sans chiffre, interrogé en 01-pratique Q5. Remplacer :
```
أمام نموّ ديمغرافي هامّ رغم تراجعه النسبي ؛
```
par :
```
أمام نموّ ديمغرافي هامّ رغم تراجعه النسبي (النموّ الطبيعي 3.01% سنة 1966، و2.65% سنة 1975، و2.56% سنة 1984) ؛
```

**m10** — `cours.md` — date sans préposition. Remplacer :
```
رُفع سعر الخبز، و3 جانفي اندلعت الأحداث.
```
par :
```
رُفع سعر الخبز، وفي 3 جانفي اندلعت الأحداث.
```

**m11** — `cours.md` — consigne n° 4 p. 295 (le moyen employé) : préciser le document. Remplacer :
```
ويذكر الكتاب أنّه اعتمد تقريرا طبّيا يفيد بأنّ صحّة بورقيبة لم تعد تسمح له بمهامّه.
```
par :
```
ويذكر الكتاب أنّه اعتمد في ذلك تقريرا طبّيا مؤرّخا بـ7 نوفمبر 1987 وموقّعا من عدّة أطبّاء، جاء فيه أنّ صحّة بورقيبة لم تعد تسمح له بمهامّه.
```

**m12** — `cours.md` — ce `::: piege` donne la réponse de 03-revision Q2. Remplacer :
```
لا تخلط : انتخابات 1959 هي الأولى التعدّدية، وانتخابات 1981 هي الثانية.
```
par :
```
لا تخلط : السماح بجريدة «الرأي» (1977) من عهد نويرة، والاعتراف بأحزاب المعارضة من عهد مزالي.
```

**m13** — `quiz.json` Q1, explanation : l'explication réfute « الاعتراف بالأحزاب », qui n'est pas une option. Remplacer par :
> بعد مؤتمر بنزرت (1964) صارت المنظّمات تُعتبر امتدادا للحزب. أمّا إقصاء 1971 وتنقيح 1976 فجاءا بعد تاريخ الرسالة، وحظر 1963 يخصّ حزبا وجريدة لا المنظّمات.

**m14** — `exercices/03-revision.json` Q3, prompt : citation sans auteur ; le manuel (p. 299) dit par ailleurs que le secteur public garde son poids. Remplacer par :
> قارن: أقطاب الستينات تكون فيها الدولة الباعث والمموّل، ومنذ 1970 صار، حسب عمر بالهادي، «الاتّجاه كلّيا إلى القطاع الخاص». ما التحوّل؟

**m15** — `exercices/02-boss.json` Q3, option d : « فـ » fait de la lettre de 1966 la cause des mouvements : le manuel les rattache à l'exclusion de 1971. Remplacer par :
> مطلب التعدّد لم يُستجب له، وخرجت معارضة من داخل الحزب
