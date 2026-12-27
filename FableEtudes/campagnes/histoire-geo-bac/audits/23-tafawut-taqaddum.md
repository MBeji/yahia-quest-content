# Audit — 23-tafawut-taqaddum (G05, manuel 206422P01 p. 56-71 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 12 MAJOR, 6 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de voir clés, explications et cours.
Pages lues à l'image : tome 1, p. 56 à 71, plus p. 35 et 73 ; tome 2, p. 272, 274, 277, 282 et 313 à 317. Docs 3, 7 et 10 agrandis, doc 3 mesuré. Aucun chiffre faux dans la fiche ; sa lecture du doc 3 oublie les carrés sans nom.
Chapitre livré : `content:check`, `qa:strict`, `figures:check` et `content:tranche` sans erreur (relancés). `controle.py` : clé la plus longue 2/26 (8 %), la plus courte 2/26 (8 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 1/26 (4 %), la plus courte 4/26 (15 %) ; 9 notions de 46 à 57 lignes ; `build --check`, `qa --strict`, `check-figures` et le contrôle du patron de leçon sans erreur ; cours et tableaux rendus à 390 px, rien ne déborde. **`content:tranche` n'a pas été lancée sur la copie : à faire après application**, avec `prettier` sur les JSON.

Réponses à l'aveugle : quiz 1 l1-r3 l2-r1 l3-r4 l4-r2 ; 2b 3c 4d ; 5 d-b-a-c ; 6a. Pratique 1c 2d 3a ; 4 l1-r4 l2-r2 l3-r1 l4-r3 ; 5b 6c. Boss 1a 2b 3c 4d 5a 6b. Révision 1c 2d ; 3 l1-r2 l2-r4 l3-r1 l4-r3 ; 4a 5b 6c. Défi 1d 2a 3b 4c 5d 6a.

## Les vérifications demandées

- **Chiffres, années, unités, définitions** : conformes à l'image, sauf M4, M11 et m1.
- **Calculs refaits, justes** : 4330 / 838 = 5.17 ; 2873 / 552 = 5.20 ; 32 + 23 + 12.9 = 67.9, + 6.5 = 74.4, + 25.3 = 99.7 ; 3.9 + 24.5 = 28.4 ; 12.9 / 25.3 = 51 % ; 80 / 120 = 66.7 ; 1.2 million × 25000 = 30 milliards ; 50 / 20 = 250 % ; 80 / 160 = 50 % ; 26 à 103 ‰ sur 5 ‰ = 5.2 à 20.6 ; 34 + 5 + 3 = 42 ; 18 pays nommés p. 65.
- **IDH** : M1. **0.33 % et 301** : M4. **Colonne PMA** : M3. **G8** : M2.
- **Contradictions du manuel** : aucune dans une question, un `::: retenir` ou le résumé. Déjà bien dites : blé, valeur ajoutée, R-D, mortalité infantile, lancement de l'initiative PPTE, dates des crises et du modèle d'exportation. À compléter : M2, M12.
- **Carte et seuils** : 5 classes et 4 groupes exacts, bornes et couleurs justes.
- **Consignes** : p. 59, 1 et 2 servies, 3 à compléter (M12) ; p. 61, servies ; p. 65, 1 et 2 incomplètes (M7, M10), 3 servie.
- **Ton** : neutre, thèses attribuées, sauf M6 et m2.
- **390 px** : 5 SVG rendus, valeurs et échelles exactes, aucun texte hors cadre ; tableaux lisibles.
- **Chapitres 19 à 21** : aucune question en double. La triade (quiz du 20) et le rééchelonnement par le Club de Paris (quiz du 21) y sont déjà testés ; la nouvelle pratique Q4 évite le second. Nord/Sud, triade, PMA, PIB et service de la dette : définitions compatibles. Le chapitre 22, en audit ailleurs, n'a pas été comparé.

**À ajouter aux « Anomalies » de `parts/G05.md`** : p. 67, le Nord a « ثلثي » du PIB mondial, contre 59 % au doc 1 ; p. 71, 301 milliards à 0.33 % donneraient aux donateurs un PIB de 91200 milliards, plus de deux fois le PIB mondial déduit de la p. 73 (Japon : 4600 milliards, 11 %, 2004) ; la cible de 0.7 % porte sur le « الناتج القومي » p. 65 et sur le « الناتج الداخلي » p. 71 ; doc 2, 64.7 % ressemble à une part de l'emploi (p. 274, Sahel : 53 à 92 % de l'emploi, 17 à 62.6 % du PIB) ; doc 11, des réserves qui triplent « entre 2000 et 2006 » mais un montant de 2679 milliards rapporté au total mondial de 2005 ; doc 3, titre sur la répartition des firmes mais légende en « القيمة التجارية », et carrés sans nom (Mexique, Corée du Sud, Europe du Nord, Asie du Sud-Est) ; docs 21 et p. 65, « أمريكا الجنوبيّة » couvre aussi le Nicaragua et le Honduras, d'Amérique centrale ; doc 18 et p. 70, « النمور » désigne les dragons ; p. 64, l'ONU comptait 189 membres en 2000, non 198 ; l'IDH n'est défini dans aucun des deux tomes, et son calcul change entre les valeurs de 2004 (p. 59) et celles du rapport 2010 (p. 76, 77, 272) ; p. 68, la baisse du ratio dette / exportations « خلال السنوات الأخيرة » s'oppose à la remontée de 74 % (2000) à 82 % (2009) du doc 12.

## MAJOR

### M1 — IDH sans composantes. Cherché dans `parts/` (toutes les leçons des deux tomes, glossaire) et à l'image p. 59, 67, 272, 282, 313 à 317 : employé partout, défini nulle part. L'élève ne peut pas expliquer ce que la carte mesure. Ligne « شرح منّا » avec les trois composantes. Les tomes mêlent des valeurs de 2004 et du rapport 2010, dont le calcul a changé : l'élève est prévenu.

`cours.md` — remplacer :
```
ويُقرأ (شرح منّا) عددا دون وحدة : كلّما اقترب من 1 كان مستوى التنمية البشرية أعلى. ولا يعرّف هذا الدرس مكوّناته.
```
par :
```
ويُقرأ عددا دون وحدة : كلّما اقترب من 1 كان مستوى التنمية البشرية أعلى.

**مكوّناته** (شرح منّا، لأنّ الكتاب يستعمله ولا يعرّفها) : يجمع ثلاثة أبعاد : **الصحّة** (أمل الحياة عند الميلاد)، و**التعليم** (في حساب 2004 : نسبة الكبار الذين يقرؤون ويكتبون، ونسبة التمدرس)، و**الدخل** (الناتج الداخلي الخام للفرد حسب القدرة الشرائية). وقد غيّر تقرير 2010 بعض هذه المقاييس وأبقى الأبعاد الثلاثة، فلا تقارن قيمة من سنة 2004 بقيمة من تقرير 2010.
```

`resume.md` — remplacer :
```
- **مؤشّر التنمية البشرية (2004) :** خمسة
```
par :
```
- **مؤشّر التنمية البشرية (2004) :** يجمع الصحّة والتعليم والدخل (شرح منّا) ؛ خمسة
```

### M2 — p. 67 : l'idée centrale de « عالم تسوده اللامساواة » manque (un tiers des pays, près de deux tiers du PIB ; le Sud, quatre cinquièmes des habitants, un tiers de la richesse), et l'écart 59 % / « ثلثي » n'est pas dit. Le 24 % du G8 est omis **sans mention** (règle 81), alors que le G8 est défini, hors sujet, dans la notion 9. Les 0.7 % sont rapportés au « الناتج القومي » p. 65 et au « الناتج الداخلي » p. 71 : le premier terme n'est pas expliqué. « إعادة جدولة » est employé sans explication.

`cours.md` — remplacer :
```
تعادل ثروة أوّلهم (أكثر من 50 مليار دولار) الناتج الداخلي الخام للمغرب الأقصى.
```
par :
```
تعادل ثروة أوّلهم (أكثر من 50 مليار دولار) الناتج الداخلي الخام للمغرب الأقصى.

**بين البلدان (النصّ، 2005) :** ثلث بلدان العالم يستأثر بقرابة ثلثي الناتج العالمي ؛ أمّا الجنوب، وفيه حوالي أربعة أخماس السكان، فله ثلث الثروة. ويرى الكتاب أنّ هذا التركّز تعمّق خلال العشريّتين الأخيرتين في ظلّ العولمة.

**رقمان بحذر :** يقول النصّ «ثلثي» الناتج ويعطي الرسم 59% للمتقدّمة (2004-2005) ؛ والخلاصة واحدة : أقلّية السكان لها أغلب الناتج. ويطبع النصّ 24% لمجموعة الثمانية سنة 2005 ؛ لا نعتمده لأنّه يصعب توفيقه مع ص 73 : اليابان وحده 11% (2004)، والثالوث، وأغلب أعضاء المجموعة منه، 67% (2009).
```

`cours.md` — remplacer :
```
**مجموعة الثمانية** : مجموعة السبعة (الولايات المتحدة والمملكة المتحدة وألمانيا وإيطاليا وفرنسا واليابان وكندا) وروسيا.
```
par :
```
**الناتج القومي الخام** (مصطلحات الكتاب، ص 316) : مجموع القيم المضافة التي يحقّقها أعوان البلد الاقتصاديون داخل ترابه وخارجه خلال سنة. **إعادة جدولة الدين** (شرح منّا) : اتّفاق مع الدائنين على آجال جديدة للتسديد.
```

`cours.md` — remplacer :
```
حصّة المتمدرسين من الأطفال، وحصّة من لا يقرؤون ولا يكتبون.
```
par :
```
حصّة المتمدرسين من الأطفال في سنّ الدراسة، وحصّة من لا يقرؤون ولا يكتبون من السكان في سنّ 15 فأكثر.

**مجموعة الثمانية** : مجموعة السبعة (الولايات المتحدة والمملكة المتحدة وألمانيا وإيطاليا وفرنسا واليابان وكندا) وروسيا.
```

### M3 — doc 2 (p. 56) : colonne écartée pour une raison insuffisante, et formulée pour l'auteur (« لا نبني على هذا العمود سؤالا »). La vraie raison : 64.7 % ressemble à une part de l'emploi. La p. 274 (relue à l'image) le montre pour huit pays du Sahel.

`cours.md` — remplacer :
```
لا نبني على هذا العمود سؤالا لأنّ عنوان الوثيقة يذكر «النامية» لا «الأقلّ تقدّما».
```
par :
```
لا تعتمد هذا العمود. العنوان يعلن «البلدان النامية» والعمود يسمّي «الأقلّ تقدّما» ؛ و64.7% للقطاع الأوّل أقرب إلى نصيب الفلاحة من **التشغيل** لا من **الناتج** : يعطي جدول آخر (ص 274) لثمانية من هذه البلدان بالساحل الإفريقي من 53% إلى 92% من التشغيل (2000–2003)، ومن 17% إلى 62.6% من الناتج (2005). والثابت في النصّ أنّ الفلاحة هامّة في اقتصاد أغلب النامية.
```

### M4 — aide (p. 71) : 0.33 % est bien donné sans année ferme, mais la réserve n'est pas claire ; et « الفصل السابق » est **faux** (103 et 120 viennent du chapitre 21, p. 35 ; le précédent est le 22). La règle 74 demande l'épreuve du calcul : 301 / 0.0033 = 91212 milliards, contre 4600 / 0.11 = 41818 pour le PIB mondial tiré de la p. 73. Manquent aussi les trois comparaisons de la p. 71.

`cours.md` — remplacer :
```
يذكر النصّ، في سياق سنة 2006، أنّها 0.33% من الناتج الداخلي للمانحين، دون 0.70% التي حدّدتها الأمم المتحدة. أمّا رقم 301 مليار (2006) المطبوع فلا نعتمده : الفصل السابق يعطي 103 مليارات (2005) و120 (2009). وفعاليتها محدودة : تذبذب حجمها، وشروطها وقيودها، ومصالح المانحين الجغراسياسية.
```
par :
```
يذكر النصّ أنّها 0.33% من الناتج الداخلي للمانحين (دون سنة صريحة ؛ والجملة نفسها تذكر 2006)، دون 0.70% التي حدّدتها الأمم المتحدة. وهي دون خدمة الدين، وضعيفة أمام النفقات العسكرية وما ترحّله الشركات من مرابيح. وفعاليتها محدودة : تذبذب حجمها، وشروطها وقيودها، ومصالح المانحين الجغراسياسية.
- **رقم لا تعتمده :** يطبع الكتاب 301 مليار دولار مساعدة سنة 2006. لكنّ رسم درس الأدفاق المالية (ص 35) يعطي 103 مليارات سنة 2005 و120 سنة 2009. ولو كانت 301 مليار تساوي 0.33%، لكان ناتج المانحين نحو 91200 مليار، أي أكثر من ضعف ناتج العالم كما يُستنتج من ص 73 (اليابان : 4600 مليار، أي 11%، سنة 2004).
```

### M5 — `::: verifie` de la notion 9 : **cause inventée** (règle 4). Le doc 22 (p. 65) juxtapose « معظمهم يمنح مساعدة مشروطة » et « كما أنّ جزءا كبيرا… يعود » ; il ne dit pas « لأنّ », et n'écrit pas « مشروطة أو مقيّدة ». Ce `verifie` donne aussi la clé du défi Q3. Remplacé par la cause que la p. 71 établit ; la donnée du doc 22 passe dans le cours, attribuée.

`cours.md` — remplacer :
```
لماذا يعود جزء من المساعدة إلى البلدان المانحة حسب الوثيقة ؟

---

لأنّ معظم المانحين يقدّمون مساعدة مشروطة أو مقيّدة، وبعضها إعانات تستفيد منها شركاتهم الكبرى.
```
par :
```
لماذا يعدّ الكتاب فعالية المساعدة محدودة ؟

---

لأنّ حجمها متذبذب، وهي مشروطة أو مقيّدة، ولا يملك المتلقّون حرّية توظيفها وفق أولوياتهم.
```

`cours.md` — remplacer :
```
وتخسر النامية بسبب المساعدة المقيّدة ما بين 5 و7 مليارات دولار.
```
par :
```
وتضيف الوثيقة أنّ جزءا كبيرا من المساعدة يعود في النهاية إلى البلدان المانحة، وبعضه إعانات لشركاتها الكبرى، وأنّ النامية تخسر بسبب المساعدة المقيّدة ما بين 5 و7 مليارات دولار.
```

### M6 — notion 7, ancrage : « يجيب الكتاب : يتوقّف ذلك على وضع الاقتصاد ومؤهّلات الناس » ; le manuel (p. 69) ne dit pas cela. Même défaut dans le `::: piege` (« العبرة بقدرة الاقتصاد »). « السكان… عبء » n'est pas neutre.

`cours.md` — remplacer :
```
السكان ثروة، أم عبء ؟
يجيب الكتاب : يتوقّف ذلك على وضع الاقتصاد ومؤهّلات الناس.
```
par :
```
نموّ ديمغرافي سريع تزامن في الشمال مع نموّ اقتصادي خلال القرن 19، وهو يضغط على موارد الجنوب.
فما الفرق بين الوضعين ؟
```

`cours.md` — remplacer :
```
نموّ القرن 19 تزامن في المتقدّمة مع نموّ اقتصادي ؛ العبرة بقدرة الاقتصاد على التلبية.
```
par :
```
الكتاب يذكره عاملا ضمن عوامل اقتصادية وبشرية متضافرة، ويذكر أنّ نموّ القرن 19 تزامن في المتقدّمة مع نموّ اقتصادي.
```

### M7 — consigne 1 p. 65 (« أحرّر بالاعتماد على الوثيقة 15 فقرة ») : le doc 15 est amputé (objectifs, orientation libérale ou socialiste, réussites, dates 1964 et 1972), abrégé en « 30ات » et « آخر 70ات », et le paragraphe demandé n'est pas rédigé (règles 56 et 59).

`cours.md` — remplacer :
```
| النموذج | أين ومتى | آلياته | حدوده |
| --- | --- | --- | --- |
| المعوّض للتوريد | البرازيل (30ات)، التنّينات (1962–1972) | حماية ودعم صناعة الاستهلاك | تبعية للتجهيز، سوق ضيّقة |
| الصناعات المصنّعة | الصين (1949–آخر 70ات)، الجزائر (1966–1978) | تخطيط وصناعة ثقيلة عمومية | إهمال الاستهلاك، كلفة، تبعية |
| الحاثّ على التصدير | التنّينات، النمور، البرازيل، تونس (70ات) | استثمار خاصّ وأجنبي ودعم الدولة | نتائج متباينة، تداين وتبعية |
```
par :
```
| النموذج : أين ومتى | الهدف والآليات | الحصيلة والحدود |
| --- | --- | --- |
| **المعوّض للتوريد** : البرازيل منذ الثلاثينات، التنّينات من 1962 إلى 1972 | توجّه ليبرالي. تعويض الواردات الاستهلاكية بإنتاج وطني : سياسة حمائية، وتمويل الصناعة من عائدات الفلاحة | صناعات استهلاكية وطنية. لكن : توريد التجهيز من الخارج، سوق داخلية محدودة |
| **الصناعات المصنّعة** : الصين من 1949 إلى نهاية السبعينات، الجزائر من 1966 إلى 1978 | توجّه اشتراكي. تنمية ذاتية وقاعدة صناعية : مواد أولية وفيرة، تخطيط ممركز، مؤسّسات عمومية | صناعات ثقيلة ذات مفعول حثّ. لكن : تهميش الاستهلاك، كلفة عالية، تبعية مالية وتكنولوجية |
| **الحاثّ على التصدير** : التنّينات، النمور، البرازيل منذ 1964، البلاد التونسية منذ 1972 | توجّه ليبرالي. تطوير صادرات المصنوعات : استثمار خاصّ وأجنبي، يد عاملة ضعيفة الكلفة، ثم تسلّق عالية الإنتاج | قفزة صناعية، وبلدان صناعية جديدة. لكن : نتائج متباينة، تداين، تبعية للأسواق الخارجية |
```

`cours.md` — remplacer :
```
نموذج التصدير، حسب النصّ، تبنّته
```
par :
```
نموذج التصدير، حسب النصّ، قامت فيه الدولة «بدور رئيسيّ»، وتبنّته
```

`cours.md` — remplacer :
```
1. أرتّب النماذج : التوريد، ثم الصناعات المصنّعة أو التصدير، **لأنّ** بعضها تعاقب وبعضها تزامن.
2. أذكر لكلّ نموذج بلدا وآلية وحدّا، **لأنّ** الفقرة تقيّم لا تسرد.
3. أختم : لم تنجح أغلب البلدان النامية حتّى الثمانينات في تحقيق التنمية.
```
par :
```
1. أرتّب النماذج الثلاثة كما في الكتاب، **لأنّه** يقدّمها متعاقبة، وإن تداخلت تواريخها من بلد إلى آخر.
2. أذكر لكلّ نموذج بلدا وآلية وحدّا، **لأنّ** الفقرة تقيّم لا تسرد.

**الفقرة محرّرة :** عوّلت بلدان من الجنوب على التصنيع منذ ثلاثينات القرن العشرين. بدأ بعضها بالتصنيع المعوّض للتوريد، كالبرازيل ثم التنّينات : أنشأ صناعات استهلاكية في ظلّ سياسة حمائية، لكنّه اصطدم بمحدودية السوق وبتوريد التجهيز. واختارت الصين والجزائر الصناعات المصنّعة بتخطيط ممركز، فأنشأتا صناعات ثقيلة، مقابل تهميش الاستهلاك وارتفاع الكلفة. وراهنت بلدان أخرى، منها البلاد التونسية، على التصدير، فارتقى بعضها إلى بلدان صناعية جديدة وبقي أغلبها تابعا للأسواق الخارجية. وهكذا تحقّقت مكاسب صناعية، دون أن تبلغ أغلب البلدان النامية التنمية حتّى الثمانينات.
```

### M8 — « نموذج التوريد », « منطق التوريد » : contresens. توريد veut dire importation ; le modèle la **remplace**. Un élève apprendrait l'inverse. (La troisième occurrence, dans l'exemple résolu, est corrigée en M7.)

`cours.md` — remplacer :
```
ما الفرق بين منطق التوريد ومنطق التصدير ؟

---

الأوّل يعوّض الواردات بإنتاج وطني محميّ، والثاني يطوّر صادرات المصنوعات ويستقطب الأموال.
```
par :
```
ما الفرق بين التصنيع المعوّض للتوريد والتصنيع الحاثّ على التصدير ؟

---

الأوّل يوجّه الإنتاج إلى السوق الداخلية ليحلّ محلّ الواردات ويحميه من المنافسة، والثاني يوجّهه إلى الأسواق الخارجية ويستقطب الاستثمار الأجنبي.
```

`resume.md` — remplacer :
```
توريد ثم صناعات مصنّعة أو تصدير، ثورة خضراء
```
par :
```
تصنيع معوّض للتوريد، ثم صناعات مصنّعة، ثم تصنيع حاثّ على التصدير ؛ ثورة خضراء
```

### M9 — défi Q1 : « النمور الآسيوية الأربعة » désigne les quatre **dragons** (doc 18, p. 63), mais le cours définit النمور par Malaisie, Thaïlande, Indonésie, Philippines, qui sont aussi quatre. L'élève lit la question sur les mauvais pays. Le cours ne prévient pas.

`cours.md` — remplacer :
```
يحتجّ البنك العالمي بنجاح التنّينات ليدعو للانفتاح ؛
```
par :
```
يحتجّ البنك العالمي بنجاح التنّينات ليدعو للانفتاح (ويسمّيها نصّ المعهد «نمور شرقي آسيا الأربعة» : انتبه، المقصود التنّينات لا ماليزيا وأخواتها) ؛
```

`exercices/04-defi.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : لنفترض حكومة تريد نسخ تجربة التنّينات الآسيوية الأربعة: تفتح سوقها كلّها وترفع يد الدولة عن الصناعة، في ظرف لا حرب باردة فيه. بمَ يحذّرها نقد معهد البحوث في التنمية الدولية؟
- option `b` : يغيب الانغلاق التامّ على الخارج الذي اعتمدته التنّينات طوال تجربتها — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `d` (clé) : يغيب دور الدولة والظرف الاستراتيجي اللذان ساعدا التنّينات
- `explanation` : يرى النصّ أنّ المدافعين عن الانفتاح استنقصوا دور الدولة والتحكّم في التوريد وظرفية الحرب الباردة التي استقطبت الأموال، فيشكّ في إمكان النسخ. ولا يقول إنّ التنّينات انغلقت.

### M10 — consigne 2 p. 65 (parties intervenantes et formes de leur action) : réponses dispersées entre les notions 6, 8 et 9. Tableau de synthèse. Il rejouerait la pratique Q4 : la question passe à des cas.

`cours.md` — remplacer :
```
وفي **المقال** تبني المقدّمة
```
par :
```
**الأطراف الدولية ومظاهر تدخّلها (تعليمة الكتاب) :**

| الطرف | كيف يتدخّل | حدوده حسب الكتاب |
| --- | --- | --- |
| الأمم المتحدة | إعلان الألفية وأهدافه (2000) | تحقّق محدود (تقييم 2005) |
| البنك العالمي وصندوق النقد الدولي | قروض، إصلاح هيكلي، تخفيف ديون | شروط، والدين باقٍ |
| نادي باريس | إعادة جدولة الديون، والمشاركة في مبادرة تخفيفها | شروط أشدّ |
| لجنة المساعدة من أجل التنمية | تمويل تجهيزات وبنى تحتية | مشروطة ومقيّدة ومتذبذبة |
| المنظمات غير الحكومية | إغاثة، مطالبة بشطب الديون وبتجارة نزيهة، مشاريع | لا يقيّم الكتاب حصيلتها |

وفي **المقال** تبني المقدّمة
```

`exercices/01-pratique.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : اربط كلّ حالة مفترضة بالطرف الذي يوافق دوره في الدرس.
- option `l1` : حكومات بلدان متقدّمة تموّل شبكة طرقات ببلد نامٍ
- option `l2` : فرق طبّية تسعف السكان بعد زلزال
- option `l3` : تقرير يستشهد بنجاح التنّينات لإقناع بلد بالانفتاح
- option `l4` : ندوة تطالب بإلغاء ديون بلدان الجنوب
- option `r1` : البنك العالمي
- option `r2` : أطبّاء بلا حدود
- option `r3` : اللجنة من أجل شطب دين العالم الثالث
- option `r4` : لجنة المساعدة من أجل التنمية
- `answerKey` : `{"pairs":[["l1","r4"],["l2","r2"],["l3","r1"],["l4","r3"]]}` (inchangé)
- `explanation` : لجنة المساعدة تموّل التجهيزات والبنى التحتية، وأطبّاء بلا حدود للإغاثة، والبنك العالمي يدافع عن الانفتاح، ولجنة شطب الدين تعارض مواصلة التسديد.

### M11 — dette (doc 12, p. 61) : « انخفضت من 183% إلى 74% و82% » masque la remontée de 2000 à 2009 et le 90 % de 1980 (règle 31). Le piège dit « تضاعف » sans années : 4805 / 1832 = 2.6.

`cours.md` — remplacer :
```
أمّا النسبة من الصادرات فانخفضت من 183% إلى 74% و82% بفضل تسديد جزء ونموّ عائدات التصدير، لكنّ الخدمة
```
par :
```
أمّا النسبة من الصادرات فارتفعت من 90% (1980) إلى 183% (1990)، ثم انخفضت إلى 74% (2000)، ثم ارتفعت قليلا إلى 82% (2009). ويفسّر الكتاب انخفاضها بتسديد بعض البلدان جزءا من ديونها بفضل تنامي عائداتها من التصدير، لكنّ الخدمة
```

`cours.md` — remplacer :
```
انخفاض **النسبة** (183% ثم 82%) لا يعني انخفاض **الحجم** : تضاعف الدين في الوقت نفسه.
```
par :
```
انخفاض **النسبة** (من 183% سنة 1990 إلى 82% سنة 2009) لا يعني انخفاض **الحجم** : بلغ الدين في المدّة نفسها أكثر من ضعف ما كان (من 1832 إلى 4805 مليارات).
```

### M12 — IDH, carte contre texte : « فلا نسأل عن صنف هذه البلدان » s'adresse à l'auteur, et l'élève, à qui la consigne 3 p. 59 demande de classer, ne sait pas que faire. Classes et couleurs vérifiées sur l'agrandissement : justes. Le groupe « عال جدّا » perd ses exemples du Sud (Corée du Sud, Taïwan).

`cours.md` — remplacer :
```
بينما تضعها الخريطة في الأصفر والأزرق الفاتح. فلا نسأل عن صنف هذه البلدان.
```
par :
```
بينما تلوّن الخريطة روسيا والبرازيل والعربية السعودية بالأصفر (0.750–0.830)، والهند بالأزرق الفاتح (0.500–0.750). والخريطة أقرب إلى المصدر، لأنّها منقولة عن تقرير الأمم المتحدة (2006). فإذا صنّفت هذه البلدان، فاذكر هل تعتمد الخريطة أم النصّ. ويضع النصّ في «عال جدّا» أغلب المتقدّمة وبعض بلدان الجنوب ككوريا الجنوبية وتايوان.
```

## MINOR

### m1 — années et unités : 90 % sans année (p. 66) ; croissance démographique sans « annuel » (la p. 77 dit « متوسّط ») ; source de 2006 pour des données de 2007 (doc 4).

`cours.md` — remplacer :
```
للمتقدّمة 90% من المشتغلين في البحث.
```
par :
```
للمتقدّمة 90% من المشتغلين في البحث (دون ذكر السنة).
```

`resume.md` — remplacer :
```
90% من المشتغلين في البحث والتطوير.
```
par :
```
للمتقدّمة 90% من المشتغلين في البحث والتطوير (دون ذكر السنة).
```

`cours.md` — remplacer :
```
| النموّ الديمغرافي (2005–2010) |
```
par :
```
| النموّ الديمغرافي، معدّل سنوي (2005–2010) |
```

`cours.md` — remplacer :
```
أمّا النصّ فيقول إنّ المتقدّمة وعلى رأسها الثالوث تنفق «أكثر من ثلاثة أرباع».
```
par :
```
أمّا النصّ فيقول إنّ المتقدّمة وعلى رأسها الثالوث تنفق «أكثر من ثلاثة أرباع». (ويطبع الكتاب مصدرا من 2006 لأرقام 2007 ؛ اذكر السنة كما وردت.)
```

### m2 — ton : « رخص اليد العاملة » (manuel : « ضعف كلفة ») ; « أغلب البلدان متأخّرة » (manuel : pas sur la trajectoire voulue). Giraud : l'inégalité **interne** aux pays gagnants manque.

`cours.md` — remplacer :
```
تتيح لبعض النامية تدارك تأخّرها بفضل رخص اليد العاملة، وتعمّق الفوارق بينها وبين من تقصيهم.
```
par :
```
تتيح لبعض النامية تدارك تأخّرها باستغلال ضعف كلفة اليد العاملة، وتعمّق الفوارق بينها وبين من تقصيهم ؛ وحتّى في البلد المستفيد، ينتفع جزء من السكان ويتعرّض جزء آخر للبطالة.
```

`cours.md` — remplacer :
```
أمام الحدود (أغلب البلدان متأخّرة)
```
par :
```
أمام الحدود (معظم البلدان ليست على المسار المطلوب لمعظم الأهداف)
```

### m3 — définitions officielles ignorées (règle 68) : احتياطي الصرف p. 73, القطاع غير المهيكل p. 277 ; خوصصة, testée au quiz Q4, non expliquée ; « ويضمن لها » ambigu (glossaire p. 316 : la grande entreprise).

`cours.md` — remplacer :
```
**مدّخرات الصرف** (شرح منّا) : ما تحتفظ به البنوك المركزية من عملات أجنبية.
```
par :
```
**مدّخرات الصرف** أو احتياطي الصرف (الكتاب، ص 73) : رصيد البنك المركزي من العملات الصعبة، أوراقا نقدية وسندات.
```

`cours.md` — remplacer :
```
وقطاعها الخدمي يغلب عليه النشاط غير المهيكل.
```
par :
```
وقطاعها الخدمي يغلب عليه النشاط **غير المهيكل** (ينشط خارج الأطر القانونية، ص 277).
```

`cours.md` — remplacer :
```
6) خوصصة المؤسّسات العمومية.
```
par :
```
6) خوصصة المؤسّسات العمومية (بيعها للخواصّ، شرح منّا).
```

`cours.md` — remplacer :
```
ويضمن لها الضغط على الكلفة.
```
par :
```
ويضمن للشركة الكبرى الضغط على الكلفة.
```

### m4 — omissions des p. 64, 68 et 71 : sous-traitance définie mais jamais employée ; allègement des PMA inférieur au tiers ; action complète du CADTM ; 2015 vaut pour « معظمها » ; 198 membres de l'ONU, omis sans mention (189 en 2000).

`cours.md` — remplacer :
```
وصدّرت أغلب النامية منتجات متوسّطة وضعيفة،
```
par :
```
وطوّرت بعض بلدان الجنوب صادراتها من هذه المنتجات في إطار المقاولة الساندة ؛ وصدّرت أغلب النامية منتجات متوسّطة وضعيفة القيمة المضافة،
```

`cours.md` — remplacer :
```
أغلبهم من إفريقيا، بنحو 40 مليار دولار.
```
par :
```
أغلبهم من إفريقيا، بنحو 40 مليار دولار ؛ ولا يخفّف القرار ديون البلدان الأقلّ تقدّما إلا بنسبة تقلّ عن الثلث.
```

`cours.md` — remplacer :
```
تطالب بشطب الديون ؛ «التضامن
```
par :
```
تشجب تدخّل المنظمات المالية الدولية وتطالب بشطب الديون وبإلغاء برامج الإصلاح الهيكلي ؛ «التضامن
```

`cours.md` — remplacer :
```
سنة 2000 وقّع أعضاء الأمم المتحدة إعلانا لأهداف تبلغ سنة 2015.
```
par :
```
سنة 2000 وقّع أعضاء الأمم المتحدة إعلانا حدّد سنة 2015 موعدا لتحقيق معظم أهدافه.
```

`cours.md` — remplacer :
```
وأنّ اللامساواة تتّسع.
```
par :
```
وأنّ اللامساواة تتّسع. (يطبع الكتاب 198 عضوا للأمم المتحدة ؛ كانوا 189 سنة 2000.)
```

### m5 — carte des 500 firmes (p. 57), mesurée : États-Unis 207 px pour 207 à la classe 9500, Royaume-Uni 83 pour 82 à la classe 1600. Le rapport à la légende et les carrés sans nom ne sont pas dits.

`cours.md` — remplacer :
```
وفي إفريقيا مربّع صغير واحد في أقصى الجنوب.
```
par :
```
وفي إفريقيا مربّع صغير واحد في أقصى الجنوب. مربّع الولايات المتحدة بحجم مربّع 9500 في المفتاح، ومربّع المملكة المتحدة بحجم 1600 تقريبا. وترسم الخريطة مربّعات صغيرة أخرى دون أسماء، منها بالمكسيك وكوريا الجنوبية وشمال أوروبا.
```

### m6 — questions : boss Q5, clé seule nuancée et maladroite (« لا بعجز عن الإنفاق وحده ») ; révision Q2, rejoue le commentaire du graphique ; révision Q4, clé recopiée du cours ; défi Q5, l'énoncé donne le contenu de l'option a, et la sous-alimentation est de 2008, non de 2009.

`exercices/02-boss.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` (clé) : ضعف المساعدة يعود إلى ترتيب الأولويات لا إلى نقص في المال

`exercices/03-revision.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : حسب كريستينا لوم (2001)، غادر أمريكا اللاتينية نحو الولايات المتحدة أكثر من 1.2 مليون من ذوي التأهيل خلال أربعين سنة. لماذا تعدّ ذلك خسارة لبلدان المنشأ؟
- option `a` : لأنّ المهاجرين يحوّلون معهم احتياطي بلدانهم من العملة الصعبة — `misconceptionTag` : `hist.document.hors-document`
- option `b` : لأنّ بلد الاستقبال يفرض عليها شراء تجهيزاته مقابل قبولهم — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `c` : لأنّ رحيلهم يوقف النموّ الديمغرافي في بلدان المنشأ كلّها — `misconceptionTag` : `hist.notions.generalisation-abusive`
- option `d` (clé) : لأنّها تتحمّل كلفة التكوين وينتفع غيرها بالكفاءات
- `explanation` : تحسب الكاتبة كلفة التكوين الجامعي التي ضاعت على بلدان المنشأ، بينما تنتفع البلدان المتقدّمة بالكفاءات. أمّا فرض شراء التجهيزات فيخصّ المساعدة المقيّدة.

`exercices/03-revision.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : لنفترض بلدا ناميا انفتح على الخارج فتسارع نموّه، وانتفع بذلك جزء من سكّانه بينما فقد آخرون عملهم. أيّ فكرة من نصّ جيرو (2000) عن العولمة توضّحها هذه الحالة؟
- option `a` (clé) : وجها العولمة مترابطان، ويظهران حتّى داخل البلد المستفيد
- option `b` : العولمة تعمّم المكاسب على سكّان كلّ بلد ينفتح على الخارج — `misconceptionTag` : `hist.notions.generalisation-abusive`
- option `c` : العولمة تحرم كلّ البلدان النامية من النموّ مهما انفتحت — `misconceptionTag` : `hist.notions.generalisation-abusive`
- option `d` : العولمة تقلّص الفوارق بين البلدان حين تتنقّل الأموال بحرّية — `misconceptionTag` : `hist.document.hors-document`
- `explanation` : يقول جيرو إنّ الوجهين مترابطان: نموّ سريع بفضل الانفتاح، وجزء من السكّان يتعرّض للبطالة. ولا يرى أنّ نزعة تعمّق الفوارق بين البلدان سترتدّ على المدى المتوسّط.

`exercices/04-defi.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يقول تلميذ: «بلدان الجنوب كتلة واحدة متجانسة». أيّ معطى من جدول الكتاب (برنامج الأمم المتحدة للتنمية، 2009، ونقص التغذية لسنة 2008) ينقض قوله؟

## Règles nouvelles

- Un renvoi à une autre leçon nomme la leçon et la page (« درس الأدفاق المالية، ص 35 »), jamais « الفصل السابق » : l'ordre des chapitres trompe.
- Le texte de l'élève ne parle pas des choix de l'auteur (« لا نسأل », « لا نبني سؤالا ») : il dit quelle donnée ne pas employer, pourquoi, et quoi écrire à la place.
- Le nom abrégé d'un modèle garde son sens : « المعوّض للتوريد », jamais « نموذج التوريد ».
- Quand un document nomme un groupe de pays autrement que le glossaire (النمور pour les dragons), la question emploie le nom du cours et le cours signale l'écart.
- Un indicateur composite (IDH) se donne avec ses composantes, même si le manuel les tait ; deux éditions au calcul différent ne se comparent pas.
- Un « لأنّ » dans un `::: verifie` se contrôle comme une question : « كما أنّ » dans le document n'est pas une cause.
