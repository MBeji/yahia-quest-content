# Audit — 10-tahawwulat-iqtisadiyya (H10, manuel 207422P00 p. 176-199)

Verdict : **ne part pas** en l'état. 4 BLOCKER, 6 MAJOR, 18 MINOR. 30/30 clés retrouvées à l'aveugle, une seule réponse défendable partout.
Pages relues à l'image : 176 à 198, plus 31 et 86 pour recouper. Page 199 (bibliographie) : fiche seule.
Figures rendues : 2, rien ne déborde, barres proportionnelles. Cours rendu à 390 px : 5 tableaux entiers, aucun `|`, `**` ou `:::` visible.
`content:check`, `figures:check` : 0 erreur ; `qa:strict` : rien sur ce chapitre. `controle.py` : 3 citations « absentes » (04-defi), toutes des titres ou phrases fictives annoncés comme tels.
Tous les remplacements ci-dessous ont été appliqués ensemble sur une copie hors dépôt : chaque texte à remplacer s'y trouve une seule fois, les figures et tableaux se rendent, aucune notion ne dépasse 60 lignes, clé la plus longue 0/30, lettres de clé inchangées.

## Les vérifications demandées

- **ADN daté 1954 : à corriger (B1).** Le manuel l'imprime deux fois (p. 177, 195). La date établie, 1953, est celle de la **structure** ; la molécule était connue avant. D'où « بنية الحمض النووي ».
- **Autres données fausses trouvées : quatre.** Colonne « 1945 » de la production soviétique (B2), 89 % de l'or mondial (B3), ندوة الجماييك en mars (B4), rouble d'avril 1994 (M1). B2 et B3 sont démontrés par le manuel lui-même. B1, B4 et M1 reposent sur mes connaissances, sans recherche en ligne.
- **Contrôlés et justes** : سبوتنيك, قاقارين (1961), أبولو, فيكينغ, أريان, إينياك, ترانزستور, ناظم صغري, حبوب منع الحمل, رضيع الأنبوب, « دولي », les deux chocs pétroliers, 15 août 1971. Bien évités : « 12 أكتوبر 1961 », رواندا 1996, بوينغ 747, date de كونكورد, تاتشر 1980.
- **Définitions de l'auteur** : signalées en général, sauf deux. Deux sont à reprendre (M3) ; les autres sont justes.
- **Tendances tirées des graphiques** : aucune n'est à contresens ; six sont incomplètes ou absentes (M5 f, g, h, k ; MINOR 13, 14).
- **Japon écarté : dit, mais l'exclusion change la lecture** (M2). C'est la valeur la plus haute du graphique.
- **Plus de 60 lignes** : aucune (58, 46, 43, 54, 57, 60, 42, 59 avec la conclusion).
- **Consignes et نقاط منهجية** : la méthode du tableau est complète, mais son application à بولوك tient en trois lignes creuses. Onze autres documents ou consignes sont à moitié servis (M5).
- **Doublons** : aucune question en double avec 01 à 09. Voir « Doublons ».

## BLOCKER

**B1 — ADN : date fausse, et phrase cassée (p. 177, 195).** « ومعه والبذور المحوّرة… » ne se lit pas, et range la pilule avec la génétique. La résistance aux insectes (quiz Q5) et la promesse contre la faim manquent au cours.

`cours.md` (B1a), remplacer :
```
<text x="292" y="131">1954</text>
```
par :
```
<text x="292" y="131">1953</text>
```

`cours.md` (B1b), remplacer :
```
<text x="112" y="131">الحمض النووي</text>
```
par :
```
<text x="112" y="131">بنية الحمض النووي</text>
```

`cours.md` (B1c), remplacer :
```
**فالتحوّلان** سارا في الفترة نفسها.
```
par :
```
**فالتحوّلان** سارا في الفترة نفسها. وانتبه : يطبع الكتاب سنة 1954 لاكتشاف الحمض النووي (ص 177 و195)، والتاريخ الثابت لاكتشاف بنيته هو 1953، فاعتمده.
```

`cours.md` (B1d), remplacer :
```
واكتشاف الحمض النووي (ADN) مهّد لفكّ التركيبة الجينية وكشف الخارطة الجينية، ومعه والبذور المحوّرة جينيا (OGM)، وحبوب منع الحمل (1960)، ورضيع الأنبوب (1978)، واستنساخ «دولي» (1996).
```
par :
```
واكتُشفت بنية الحمض النووي (ADN) سنة 1953، فمهّدت لفكّ التركيبة الجينية وكشف الخارطة الجينية للإنسان، ثم لتحوير النباتات (البذور المحوّرة جينيا، OGM، المقاومة للأمراض والحشرات والعالية المردودية). وصار التحكّم في الإنجاب ممكنا بحبوب منع الحمل (1960) ورضيع الأنبوب (1978)، ثم استُنسخت النعجة «دولي» (1996).
```

`cours.md` (B1e), remplacer :
```
وتحدّث بعضهم عن «الثورة الخضراء الثانية»، وحذّر
```
par :
```
وتحدّث بعضهم عن «الثورة الخضراء الثانية» التي ستقضي على الجوع نهائيا، وحذّر
```

**B2 — production soviétique : la colonne « 1945 » porte des chiffres de 1940 (p. 182).** Le titre du tableau dit « بين 1940 و1953 ». La p. 31 du même manuel donne 48.3 (électricité) et 18.3 (acier) pour **1940** : mêmes valeurs. Le chapitre 02 emploie déjà 48.3 pour 1940
(02-boss Q6). 31.1 pour le pétrole semble aussi de 1940, et l'unité du coton est douteuse (hors source). La fiche classait déjà le tableau en anomalie. 02-boss Q1 calcule ses rythmes sur cette colonne : la question tombe, et le cours doit partir de 1950.

`cours.md` (B2a), remplacer :
```
ويشير جدول الكتاب (1945-1953) إلى ارتفاع الفحم من 149.3 إلى 320.4 مليون طن، وبقاء القطن شبه ثابت بين 1945 و1950 (3900 ثم 3899 ألف طن) قبل أن يبلغ 5285 سنة 1953.
```
par :
```
ويبيّن جدول الكتاب بين 1950 و1953 ارتفاع الفحم من 261.1 إلى 320.4 مليون طن، والكهرباء من 91.2 إلى 134.8 مليار كيلوواط/ساعة. ولا نستعمل عمود 1945 : رقما الكهرباء والفولاذ فيه هما رقما سنة 1940 في الكتاب نفسه (ص 31).
```

**02-boss Q1** (clé c, inchangée)

> حسب تقرير بريجنيف (1978)، بلغ المعدّل السنوي لمحصول الحبوب السوفياتي 128 مليون طن (1959-1965) ثم 190 (1971-1977)، وارتفع نصيب الفلاحة من الاستثمارات من 20 % سنة 1965 إلى 27 %. ومع ذلك تواصل توريد الحبوب. أيّ حكم يوفّق بين هذه المعطيات؟

- a : تراجع المحصول، فعوّضته البلاد بالتوريد (`hist.donnees.lecture-erronee`)
- b : تراجع الاستثمار الفلاحي، فتراجع المحصول معه (`hist.donnees.lecture-erronee`)
- c (clé) : زاد المحصول، لكنّه ظلّ دون حاجة البلاد
- d : زاد المحصول بفضل الحبوب المورَّدة من الخارج (`hist.causalite.cause-consequence-inversees`)

> زاد المحصول بنسبة 48,4 %، وزاد نصيب الاستثمار. فالتوريد لا يعني تراجع الإنتاج، بل حاجة تفوقه : يذكر غوربتشوف شراء الحبوب لتغذية الماشية. والحبوب المورَّدة لا تحتسب في المحصول.

**B3 — « 89 % de l'or mondial » en 1944 (p. 178).** Impossible d'après le graphique de la p. 86, repris au chapitre 05 : 14.6 sur 26.9 en 1938 (54,3 %), 20 sur 33.2 en 1945 (60,2 %). L'élève a les deux chapitres sous les yeux.

`cours.md` (B3), remplacer :
```
كانت تملك آنذاك 89 % من احتياطي الذهب في العالم.
```
par :
```
كانت تملك آنذاك القسم الأكبر من احتياطي الذهب في العالم.
```

**B4 — frise : ندوة الجماييك en « 03/1976 ».** Mars 1976 est la date de l'article de Vigier (p. 180) ; les accords de la Jamaïque sont de janvier (hors source). La synthèse (p. 191) ne donne que l'année, qui suffit. L'ordre de la frise ne change pas.

`cours.md` (B4), remplacer :
```
<text x="292" y="335">03/1976</text>
```
par :
```
<text x="292" y="335">1976</text>
```

## MAJOR

**M1 — rouble et inflation : dates incohérentes devenues exemple résolu et résumé (p. 183, 192).** 5000 roubles en avril 1994, alors que l'année 1994 est à 3500 : le manuel se contredit (hors source, 5000 correspond à avril 1995). Et 2300 % « سنة 1993 » vient d'un article de **juin 1993** qui parle d'« une seule année » : l'année civile n'est pas établie, la fiche le signalait.

`cours.md` (M1a), remplacer :
```
بطالة واسعة بسبب خوصصة مؤسّسات الدولة، وتضخّم بلغ 2300 % (1993)، وانهيار الروبل، وتدهور القدرة الشرائية.
```
par :
```
بطالة واسعة بسبب خوصصة مؤسّسات الدولة، وتضخّم مهول، وانهيار الروبل، وتدهور القدرة الشرائية.
```

`cours.md` (M1b), remplacer :
```
ويبيّن رسم الكتاب (1990-1995) تراجع الغاز والقمح والصناعة والتجارة الخارجية. وكتب رامونيه (جوان 1993) أنّ الأسعار تضاعفت 26 مرّة في سنة.
```
par :
```
ويبيّن رسم الكتاب تراجع أربعة مؤشّرات بين 1990 و1995 : التجارة الخارجية أكثرها تراجعا، ثم الصناعة فالقمح، والغاز أقلّها. وكتب رامونيه في جوان 1993 أنّ الأسعار تضاعفت 26 مرّة في سنة واحدة وأنّ التضخّم بلغ 2300 %.
```

`cours.md` (M1c), remplacer :
```
| روبل مقابل دولار واحد | 1987 | 1990 | 1991 | 1992 | 1993 | 1994 | أفريل 1994 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| القيمة | 1 | 6 | 27 | 450 | 1250 | 3500 | 5000 |
```
par :
```
| روبل مقابل دولار واحد | 1987 | 1990 | 1991 | 1992 | 1993 | 1994 |
| --- | --- | --- | --- | --- | --- | --- |
| القيمة | 1 | 6 | 27 | 450 | 1250 | 3500 |
```

`cours.md` (M1d), remplacer :
```
ثم خضعت للسوق منذ 1 جانفي 1992.
```
par :
```
ثم خضعت للسوق منذ 1 جانفي 1992. ويضيف الكتاب 5000 روبل لشهر أفريل 1994، وهو لا ينسجم مع 3500 لسنة 1994 : لا تبن عليه حجّة.
```

`cours.md` (M1e), remplacer :
```
::: exemple ماذا يعني الانتقال من 1 إلى 5000 روبل للدولار ؟
```
par :
```
::: exemple ماذا يعني الانتقال من 1 إلى 3500 روبل للدولار ؟
```

`cours.md` (M1f), remplacer :
```
2. أفريل 1994 يلزم 5000 روبل، **لأنّ** قيمة الروبل انهارت.
```
par :
```
2. سنة 1994 يلزم 3500 روبل : انهارت قيمة الروبل، **لأنّ** كلّ روبل صار يشتري جزءا ضئيلا من الدولار.
```

`resume.md` (M1g), remplacer :
```
تضخّم 2300 % (1993) وروبل منهار.
```
par :
```
تضخّم 2300 % في سنة (رامونيه، جوان 1993) وروبل منهار.
```

**M2 — Japon retiré du tableau des chercheurs (règle 21, p. 186).** Sans lui, les États-Unis paraissent premiers ; or le Japon passe de 54.5 à 97.2. Seule la date de la seconde valeur est douteuse, pas 1981. Donner la ligne avec sa réserve. M2c fusionne deux lignes du SVG pour rester à 60 lignes.

`cours.md` (M2a), remplacer :
```
(أهملنا اليابان لأنّ سنة عمودها غير واضحة) :
```
par :
```
(يطبع الكتاب «1997» تحت اسم اليابان، فقيمته الثانية قد لا تخصّ سنة 1991 : اذكر هذا التحفّظ إذا استعملتها) :
```

`cours.md` (M2b), remplacer :
```
| الولايات المتحدة | 61.7 | 80.9 |
```
par :
```
| الولايات المتحدة | 61.7 | 80.9 |
| اليابان | 54.5 | 97.2 (1997 ؟) |
```

`cours.md` (M2c), remplacer :
```
fill="#0f172a" text-anchor="middle" direction="ltr">
<text x="26.0"
```
par :
```
fill="#0f172a" text-anchor="middle" direction="ltr"><text x="26.0"
```

**M3 — deux définitions à reprendre.** (a) Le manuel écrit « التخفيض من الضرائب المفروضة على المؤسسات **ومن** الفوائض البنكية » (p. 191) : ce sont les taux d'intérêt qui baissent. Le cours se lit « impôts sur les entreprises et sur les intérêts ». (b) « تدهور » est une évolution : des prix qui « restent bas » en sont la cause selon le manuel (p. 193), pas la définition. (c) Les deux autres définitions sont aussi de l'auteur : le signaler.

`cours.md` (M3a), remplacer :
```
وتخفيض الضرائب على المؤسّسات والفوائض البنكية، وتجميد الأجور
```
par :
```
وتخفيض الضرائب على المؤسّسات، والتخفيض من الفوائض البنكية، وتجميد الأجور
```

`cours.md` (M3b), remplacer :
```
أن تبقى أسعار المواد المصدَّرة منخفضة مقارنة بالبضائع المصنّعة المورَّدة.
```
par :
```
أن تنخفض أسعار المواد المصدَّرة قياسا إلى أسعار البضائع المورَّدة، فيلزم تصدير كمّية أكبر لشراء البضاعة نفسها.
```

`cours.md` (M3c), remplacer :
```
(الشرح الأوّل صياغة منّا)
```
par :
```
(الشروح الثلاثة صياغة منّا)
```

**M4 — notions exigées p. 198 et non définies (règle 15).** التيلرة, التضخم المالي, الكساد, الحمض النووي, الخارطة الجينية, الدارة المندمجة, الروبوتية, السيدا, التلاقيح, الماركسية ; plus الفوردية et الثالوث, employés sans explication. Remplacer le dernier paragraphe par ce tableau (rendu vérifié, hors des notions). التيلرة, الفوردية et التضخم المالي viennent du glossaire du manuel (p. 323-325).

`cours.md` (M4), remplacer :
```
**مصطلحات الخلاصة التي تحتاج تدقيقا (شرح منّا) :** «ثولثة الاقتصاد» = تضخّم القطاع الثالث (الخدمات). «إعادة الهيكلة» = الإصلاح السوفياتي مع غوربتشوف. «المسابر» = مركبات تستكشف أجرام النظام الشمسي.
```
par :
```
**مصطلحات الدرس (ص 198) التي لم تعرّف أعلاه.** ما لا يحمل رقم صفحة صياغة منّا.

| المصطلح | الشرح |
| --- | --- |
| التيلرة | تكليف العامل بتكرار العملية نفسها لربح الوقت (ص 323-324) |
| الفوردية | التيلرة مع تحسين أجور العمّال لدفع الاستهلاك (ص 325) |
| ثولثة الاقتصاد | تضخّم القطاع الثالث، أي الخدمات |
| التضخّم المالي | زيادة سريعة في كمّية النقد المتداول تؤدّي إلى ارتفاع الأسعار (ص 323) |
| الكساد الاقتصادي | نموّ ضعيف مع تضخّم وبطالة منذ السبعينات |
| إعادة الهيكلة | إصلاح غوربتشوف للاقتصاد والمجتمع السوفياتيين |
| الثالوث | الولايات المتحدة وأوروبا الغربية واليابان |
| المسابر الفضائية | مركبات تستكشف أجرام النظام الشمسي |
| التلاقيح | إكساب الجسم مناعة ضدّ مرض معد قبل الإصابة به |
| السيدا | مرض معد يضعف مناعة الجسم |
| الحمض النووي (ADN) | حامل التاريخ الوراثي للأجناس (جاكار، ص 187) |
| الخارطة الجينية | تحديد مواقع الجينات عند كائن حيّ |
| الدارة المندمجة | مساحة شبه مجهرية تجمّع مئات الآلاف من القطع الإلكترونية (ص 195) |
| الروبوتية | تعويض عمل الإنسان في المصنع بآلات تشتغل آليا |
| الماركسية | فكر كارل ماركس الذي تستند إليه الشيوعية |
```

**M5 — documents et consignes à moitié servis (règles 20, 21, 25, 31, 37).**

(a) **بولوك** (p. 189, consigne 3) : « حلّل لوحة الفنّان بولوك » demande une analyse. L'exemple actuel ne dit rien de ce qu'on voit et saute la conclusion.

`cours.md` (M5a), remplacer :
```
1. نقدّم : لوحة للفنّان الأمريكي جاكسون بولوك، سنة 1950.
2. نحلّل الحركة والأشكال التلقائية، **لأنّها** من سمات التعبيرية التجريدية.
3. نشرح : تحرّر الفنّان من محاكاة الواقع.
```
par :
```
1. نقدّم : لوحة للأمريكي جاكسون بولوك (1950). لا يذكر الكتاب عنوانها ولا مقاساتها، **لذلك** نصرّح بهذا النقص.
2. نحلّل : خطوط وبقع سوداء وحمراء وصفراء وبيضاء متشابكة تملأ المساحة كلّها. تغلب الحركة والإيقاع، **لأنّ** اللوحة بلا مركز ولا شخص ولا منظر.
3. نشرح : هي من التعبيرية التجريدية، **لأنّ** بولوك جعل اللوحة ركحا يخطّ فوقه مباشرة أمام الجماهير، بحرية وعفوية.
4. نختم : تشهد على تحوّل الولايات المتحدة بعد الحرب إلى منبع للتيّارات الفنية الجديدة.
```

(b) **Signes de l'américanisation** (p. 189, consigne 4 ; p. 197) : seules les limites sont au cours.

`cours.md` (M5b), remplacer :
```
وتبقى الأمركة مسألة خلافية : تخوّف
```
par :
```
ومن مظاهر الأمركة علامات حاضرة في العالم بأسره (ماك دونالدز، كوكاكولا، ديزناي لاند، «سي آن آن»)، وسينما تهدّد الصناعات المنافسة، ولغة أنقلو-أمريكية توشك أن تصبح لغة العالم. لكنّها تبقى مسألة خلافية : تخوّف
```

(c) **Crise de l'acier** (p. 180, consigne 2) : « أزمة الفولاذ (1988) » date la crise de l'année de la revue, et tait deux causes sur trois.

`cours.md` (M5c), remplacer :
```
ويذكر الكتاب أزمة الفولاذ (1988) مع منافسة البلدان الصناعية الجديدة، ومثال «الديك الرياضي» (1988) :
```
par :
```
وتفسّر مجلّة «رمسيس» (1988) أزمة الفولاذ بقدم هذه الصناعة، وبخطأ في التقدير سنة 1974 (المراهنة على تزايد الاستهلاك بينما تراجع الطلب في البلدان الغنية)، وبمنافسة بلدان صناعية جديدة تنتج بأسعار رخيصة. ومثال إعادة التوطين «الديك الرياضي» (1988) :
```

(d) **Modèles de développement** (p. 184, consigne 1) : السنغال et الكوت ديفوار manquent au modèle ouvert ; les autres groupes n'ont aucun exemple. « Révolution verte » est un signe ajouté sur la carte, pas un cinquième groupe.

`cours.md` (M5d), remplacer :
```
تنمية ذاتية (الجزائر، الهند، الصين)، تنمية منفتحة على الخارج (المكسيك، البرازيل، «التنينات»)، اعتماد على النفط والغاز، «ثورة خضراء»، وبلدان لم تحقّق التنمية.
```
par :
```
تنمية ذاتية (الجزائر، الهند، الصين)، تنمية منفتحة على الخارج (المكسيك، البرازيل، السنغال، الكوت ديفوار، «التنينات»)، اعتماد على تصدير النفط والغاز (ليبيا، العراق، السعودية، نيجيريا وغيرها)، وبلدان لم تحقّق التنمية، معظمها في إفريقيا جنوب الصحراء. وتميّز بنجمة بلدان «الثورة الخضراء» (الهند، الباكستان، المكسيك، الفيليبين وغيرها).
```

(e) **Opposition aux réformes** (p. 182, doc. 3 ج ; consigne 1) : caricature absente.

`cours.md` (M5e), remplacer :
```
التي أفضت في النهاية إلى انهيار التجربة والتحوّل المتعجّل إلى الرأسمالية.
```
par :
```
التي أفضت في النهاية إلى انهيار التجربة والتحوّل المتعجّل إلى الرأسمالية. ويسخر كاريكاتور من هذه المقاومة : يُطلب من ثلاثة موظّفين تنظيم عملهم «حسب التعليمات الجديدة»، فيتبادلون التسالي ولا يعملون.
```

(f) **Importations de céréales** (p. 185, doc. 10) : le cours cite le document sans rien en dire, et change sans le dire « 66-1944 » en 1964. On s'en tient aux périodes sûres.

`cours.md` (M5f), remplacer :
```
وتعرض وثيقة للمنظمة العالمية للأغذية والزراعة توريد الحبوب في مناطق العالم النامي بين 1964 و1997.
```
par :
```
ويبيّن رسم لمنظمة الأغذية والزراعة ارتفاع توريد الحبوب بين 1974-1976 و1995-1997 في الشرق الأدنى وشمال إفريقيا وآسيا الشرقية، وتراجعه في آسيا الجنوبية.
```

(g) **Production mondiale** (p. 178, doc. 2 ; consigne 1) : absent.

`cours.md` (M5g), remplacer :
```
ويظهر في رسم الكتاب أنّ معدّل نموّ الناتج العالمي
```
par :
```
وترتفع في رسم الكتاب مؤشّرات المنتجات الصناعية والفلاحية المختارة بعد 1950 (مفتاح ألوانه غير موثوق، فلا تقارن بينها). ويظهر في رسم آخر أنّ معدّل نموّ الناتج العالمي
```

(h) **Natalité des pays riches** (p. 179, doc. 7 ; consigne 2) : absent, alors que la courbe nuance « انفجار الرضّع ».

`cours.md` (M5h), remplacer :
```
في زمن «انفجار الرضّع» (ارتفاع المواليد) وتحسّن الأجور والسياسة الكاينسية التي لا ترفض تدخّل الدولة.
```
par :
```
في زمن «انفجار الرضّع» (ارتفاع المواليد) وتحسّن الأجور والسياسة الكاينسية التي لا ترفض تدخّل الدولة. ويبيّن منحنى الكتاب (1945-1975) أنّ الولادات تراجعت بعد منتصف الخمسينات حتى كادت تساوي الوفيات سنة 1975.
```

(i) **Causes selon ألبار** (p. 180, doc. 1 ; consigne 1) : sa liste est réduite à « الهشاشة ».

`cours.md` (M5i), remplacer :
```
وأنّ النفط لم يكن وحده السبب لأنّ الوضع الاقتصادي كان شديد الهشاشة.
```
par :
```
وأنّ النفط لم يكن وحده السبب لأنّ الوضع الاقتصادي كان شديد الهشاشة : تراجع مردودية الاستثمارات، وبداية التضخّم، واضطراب نظام الدفوعات، وفصل الدولار عن الذهب، وتأرجح الصرف.
```

(j) **فيجيي** (p. 180, doc. 2) : la conséquence, qui relie la monnaie à l'inflation, est coupée.

`cours.md` (M5j), remplacer :
```
مكان الذهب وسيلة دفع عالمية.
```
par :
```
مكان الذهب وسيلة دفع عالمية، ففقد النظام النقدي القدرة على مراقبة التضخّم.
```

(k) **Courbes d'inflation et de chômage** (p. 180-181) : reprise vers 1990 omise ; les États-Unis ont déjà un chômage de 3 à 7 % avant 1973 ; l'Allemagne de l'Ouest est sous le Japon dans les années 1960.

`cours.md` (M5k), remplacer :
```
قمّتين حوالي 1974 و1980 ثم تراجعا، وتبيّن منحنيات البطالة ارتفاعها بعد بداية السبعينات مع بقاء اليابان الأدنى.
```
par :
```
قمّتين حوالي 1974 و1980، ثم تراجعا حتى حوالي 1986، ثم ارتفاعا أخفّ حوالي 1990. وتبيّن منحنيات البطالة ارتفاعا كبيرا بأوروبا بعد بداية السبعينات، بينما كانت مرتفعة نسبيّا بالولايات المتحدة من قبل، وبقي اليابان الأدنى منذ أواسط السبعينات.
```

(l) **Conclusion** (p. 198) : « بيّن تأثير هذه التحوّلات في الحياة اليومية… وعلى مستقبل كوكب الأرض » n'a pas de réponse.

`cours.md` (M5l), remplacer :
```
والعالم مقبل على تحوّلات أشدّ.
```
par :
```
والعالم مقبل على تحوّلات أشدّ. ففي الحياة اليومية تحسّن الرفاه المنزلي والعلاج والاتصال، وعلى مستقبل الكوكب تلقي النفايات النووية والبذور المحوّرة أسئلة لم تحسم.
```

**M6 — quatre questions d3/d4 qui sont des rappels ou une lecture directe (règles 7, 9).**

(a) 02-boss Q3 : la clé est la définition du cours, mot pour mot. Remplacer (p. 186) :

**02-boss Q3** (clé d, inchangée)

> عدد الباحثين لكلّ 10000 موطن شغل (كتاب التاريخ) : الولايات المتحدة 61.7 سنة 1981 و80.9 سنة 1991 ؛ الاتحاد الأوروبي 33.3 و53. ماذا تثبت الأرقام عن لحاق أوروبا بالولايات المتحدة؟

- a : تمّ اللحاق، فالفارق بينهما زال تقريبا (`hist.donnees.lecture-erronee`)
- b : ابتعدت أوروبا، فنموّها أبطأ من النموّ الأمريكي (`hist.donnees.lecture-erronee`)
- c : ابتعدت أوروبا، فالفارق بينهما تضاعف (`hist.donnees.lecture-erronee`)
- d (clé) : نموّ أوروبا أسرع، والفارق يكاد يكون ثابتا

> زاد العدد بنسبة 59,2 % بأوروبا و31,1 % بالولايات المتحدة. لكنّ الفارق كان 28,4 نقطة فصار 27,9. فسرعة النموّ لا تكفي للحكم باللحاق : الانطلاق كان من مستوى أدنى.

(b) 04-defi Q2 : il suffit de lire que 30 devient 8 et 55. Même cas, mais part et effectif se séparent :

**04-defi Q2** (clé c, inchangée)

> لنفترض بلدا رأسماليا به 20 مليون ناشط : 30 % في الفلاحة و40 % في الصناعة و30 % في الخدمات. بعد عشرين سنة صار به 30 مليون ناشط : 8 % و37 % و55 %. أيّ قراءة صحيحة؟

- a : تراجع عمّال الصناعة عددا وحصّة (`hist.donnees.part-prise-pour-volume`)
- b : تراجعت حصّة الفلاحة وثبت عدد ناشطيها (`hist.donnees.part-prise-pour-volume`)
- c (clé) : زاد عمّال الصناعة وتراجعت حصّتها
- d : تساوى ناشطو الصناعة والخدمات عددا (`hist.donnees.lecture-erronee`)

> الصناعة : 8 ملايين ثم 11,1 مليونا، مع أنّ حصّتها نزلت من 40 إلى 37 %. والفلاحة تراجعت حصّة وعددا (6 ملايين ثم 2,4)، كما في «نهاية الفلاحين». والخدمات بلغت 16,5 مليونا.

(c) 04-defi Q4 : « فقرة متوازنة » donne la réponse, les trois autres options sont visiblement unilatérales. Remplacer (p. 193, 195) ; suppose B1 :

**04-defi Q4** (clé d, inchangée)

> سمّى بعضهم البذور المحوّرة جينيا «الثورة الخضراء الثانية». أيّ تحفّظ على هذه المقارنة بـ«الثورة الخضراء» الهندية يسنده الدرس؟

- a : الأولى لم تستعمل بذورا ممتازة ولا أسمدة (`hist.donnees.lecture-erronee`)
- b : الأولى خصّت الصناعة الثقيلة لا الفلاحة (`hist.notions.notions-voisines-confondues`)
- c : الثانية هي التي أبعدت المجاعة عن الهند (`hist.chrono.phases-confondues`)
- d (clé) : حصيلة الأولى ثابتة، والثانية محلّ جدل

> حقّقت الأولى بالهند الاكتفاء من الحبوب في مطلع الثمانينات، بالريّ والأسمدة والبذور الممتازة. أمّا الثانية فوعد بالقضاء على الجوع، يقابله تحذير أنصار البيئة من خطرها على الصحّة والتوازنات.

(d) 04-defi Q5 : l'exemple résolu du cours classe déjà « الحركة والأشكال التلقائية » dans l'analyse. Remplacer (p. 189, doc. 6 et méthode) :

**04-defi Q5** (clé a, inchangée)

> كتب تلميذ في مرحلة «التحليل» من دراسة لوحة وارول «مارلين مونرو» (1962) : (1) تتكرّر صورة الممثّلة أربع مرّات. (2) تتغيّر الألوان من صورة إلى أخرى. (3) تصير النجمة سلعة تستهلك كغيرها. (4) يملأ الوجه كلّ إطار. ما التصويب المنهجي؟

- a (clé) : نقل الجملة 3 إلى مرحلة الشرح
- b : نقل الجملة 1 إلى مرحلة التقديم (`hist.notions.notions-voisines-confondues`)
- c : نقل الجملة 2 إلى مرحلة الخاتمة (`hist.notions.notions-voisines-confondues`)
- d : نقل الجملة 4 إلى مرحلة الشرح (`hist.notions.notions-voisines-confondues`)

> الجمل 1 و2 و4 تصف المضمون والألوان والأشكال، وهذا عمل التحليل. أمّا الجملة 3 فتؤوّل دلالة اللوحة على المجتمع الاستهلاكي، فمكانها الشرح. والتقديم يعرّف باللوحة وصاحبها، والخاتمة تبرز مكانتها.

## MINOR

1. **4,5 % (p. 192)** : le manuel donne ce taux pour l'URSS (« بما في ذلك الاتّحاد السّوفياتي حيث قارب… ») ; cours et résumé l'étendent à tous les pays socialistes (règle 8).

`cours.md` (m1a), remplacer :
```
نموّ غير متوازن :** شمل «النموّ الكبير» البلدان الاشتراكية الأوروبية حتى بداية السبعينات (قارب 4,5 % سنويّا حسب الإحصائيات الرسمية)،
```
par :
```
نموّ غير متوازن :** شمل «النموّ الكبير» البلدان الاشتراكية الأوروبية حتى بداية السبعينات (قارب 4,5 % سنويّا بالاتّحاد السوفياتي حسب الإحصائيات الرسمية)،
```

`resume.md` (m1b), remplacer :
```
4,5 % سنويّا حتى بداية السبعينات
```
par :
```
4,5 % سنويّا بالاتّحاد السوفياتي حتى بداية السبعينات
```

2. **O.C.D.E (p. 186)** : le manuel la dit « الأوروبية ». Elle compte les États-Unis et le Japon, et le chapitre 09 a une vraie « المنظمة الأوروبية للتعاون الاقتصادي ».

`cours.md` (m2), remplacer :
```
| منظمة التعاون والتنمية الأوروبية |
```
par :
```
| منظمة التعاون والتنمية الاقتصادية (O.C.D.E) |
```

3. **ريغن** : le manuel imprime 1980-1988 (p. 181, 191). 1980 est l'élection ; il gouverne de janvier 1981 à janvier 1989 (hors source).

`cours.md` (m3), remplacer :
```
ثم ريغن بالولايات المتحدة (1980-1988)،
```
par :
```
ثم ريغن بالولايات المتحدة (انتُخب سنة 1980، وحكم من 1981 إلى بداية 1989)،
```

4. **Deux ruptures dollar/or** : le chapitre 03 enseigne « فصل الدولار عن الذهب (أفريل 1933) ». Prévenir la confusion.

`cours.md` (m4), remplacer :
```
إيقاف مبادلة الدولار بالذهب، ثم اتّخذ
```
par :
```
إيقاف مبادلة الدولار بالذهب (لا تخلطه بفصل الدولار عن الذهب في أفريل 1933، أثناء أزمة الثلاثينات)، ثم اتّخذ
```

5. **« تواضع المستوى الثقافي »** (p. 194) sert de distracteur (03-revision Q5) sans être au cours (règle 33).

`cours.md` (m5), remplacer :
```
جمود الهياكل وسوء التصرّف.
```
par :
```
جمود الهياكل وسوء التصرّف وتواضع المستوى الثقافي.
```

6. **الأنترنات** : 1991 (p. 177) et 1995 (p. 195) ; le cours tait les deux dates (règle 38).

`cours.md` (m6), remplacer :
```
الأنترنات يوفّر المعلومات والخدمات بسرعة الضوء،
```
par :
```
الأنترنات (1991 في سلّم الكتاب الزمني، و1995 في خلاصته) يوفّر المعلومات والخدمات بسرعة الضوء،
```

7. **لوبوب** (p. 181) : le recul syndical est constaté, pas présenté comme un danger ; les 10 % manquent.

`cours.md` (m7), remplacer :
```
ويحذّر لوبوب (1988) من 2,5 مليون عاطل مدى الحياة بفرنسا، ومن تراجع العمل النقابي.
```
par :
```
ويحذّر لوبوب (1988) من 2,5 مليون عاطل مدى الحياة بفرنسا، أي إقصاء 10 % من العمّال، ويلاحظ تراجع العمل النقابي.
```

8. **Arabe** : « وتفاوتت الحضر والأرياف » est fautif.

`cours.md` (m8), remplacer :
```
وتفاوتت الحضر والأرياف،
```
par :
```
وتفاوت مستوى العيش بين الحضر والأرياف،
```

9. **« مقال (1995) 35 حربا »** : à l'affichage de droite à gauche, 1995 et 35 se touchent et se lisent mal.

`cours.md` (m9), remplacer :
```
ويذكر مقال (1995) 35 حربا منذ 1945 و10 ملايين قتيل و20 مليون لاجئ.
```
par :
```
وحسب مقال من سنة 1995 شهدت المنطقة منذ 1945 خمسا وثلاثين حربا، خلّفت 10 ملايين قتيل، ويهيم فيها 20 مليون لاجئ.
```

10. **0,9 (p. 193)** : vaut pour les quatre pays, pas pour la seule Corée ; valeur que je crois surestimée, donc à attribuer au manuel.

`cours.md` (m10), remplacer :
```
ومؤشّر التنمية البشرية تجاوز 0,9.
```
par :
```
وحسب الكتاب تجاوز مؤشّر التنمية البشرية بهذه البلدان 0,9 مع نهاية القرن.
```

11. **Marxisme** (p. 188, 196) : la raison de son rayonnement manque, ainsi que la position de سارتر et de أرون (consigne 1, doc. 1).

`cours.md` (m11), remplacer :
```
وأثّر الفكر الماركسي في جلّ الكتابات وتضاعف إشعاعه،
```
par :
```
وأثّر الفكر الماركسي في جلّ الكتابات، وتضاعف إشعاعه بعد الانتصارات السوفياتية ودور الشيوعيين في مقاومة النازية. ثم ابتعد سارتر عنه تدريجيا، وانتقده أرون.
```

`cours.md` (m11b), remplacer :
```
 ودافع مثقّفون عن الحرية
```
par :
```
 ودافع مثقّفون من أنصار العالم النامي عن الحرية
```

12. **Notion 1, `::: verifie`** : la réponse énumère sans expliquer (règle 36).

`cours.md` (m12), remplacer :
```
بالمنح والجرايات والتأمينات، وفي ظلّ تحسّن المداخيل وتنامي الاستهلاك المحفّز للإنتاج.
```
par :
```
المنح والجرايات والتأمينات تضمن مداخيل الأسر، فيتنامى استهلاكها، والاستهلاك الجماهيري يحفّز الإنتاج.
```

13. **Prix des exportations** (p. 184) : période absente, sommet de 1951 tu (règles 31, 37).

`cours.md` (m13), remplacer :
```
ارتفاع مؤشّر صادرات البلدان المتقدّمة وتراجع مؤشّر النامية.
```
par :
```
بين 1950 و1972 ارتفاع مؤشّر البلدان المتقدّمة، وتراجع مؤشّر النامية بعد منتصف الخمسينات رغم قمّة عابرة حوالي 1951.
```

14. **Natalité au Sahel** (p. 185) : 50, 49,5, 49 puis 42 ; la baisse ne commence qu'après 1980 (règle 31).

`cours.md` (m14), remplacer :
```
تراجع الولادات من 50 ‰ (1950) إلى 42 ‰ (1995) مع تراجع أكبر للوفيات.
```
par :
```
استقرارا شبه تامّ للولادات بين 1950 (50 ‰) و1980 (49 ‰)، ثم تراجعها إلى 42 ‰ سنة 1995، بينما تراجعت الوفيات أكثر، فاتّسع النموّ الطبيعي.
```

15. **01-pratique Q2** : la clé est la seule option à reprendre « الدولار » et « الذهب » de l'énoncé (règle 22).

**01-pratique Q2** (clé d, inchangée) : énoncé inchangé

- a : تأرجح سعر الدولار حسب السوق (`hist.chrono.phases-confondues`)
- b : ربط الذهب بعملات أوروبا (`hist.causalite.facteur-mal-rattache`)
- c : تخفيض قيمة الدولار أمام الذهب (`hist.notions.notions-voisines-confondues`)
- d (clé) : معادلة الدولار بالذهب

> بروتن وودس أخضع الدولار وحده للمعادلة بالذهب، والأمر يعطّل هذه المبادلة. أمّا التأرجح فجاء نتيجة التخلّي عنها. وتخفيض قيمة الدولار قرار من سنة 1934، لا قاعدة من هذا النظام.

16. **03-revision Q2** : « ترك السوق حرّة » et « تحرير النشاط » disent la même chose (règle 12), et s'éliminent ensemble.

**03-revision Q2** (clé b, inchangée) : énoncé inchangé

- a : حرية المبادرة الخاصّة في السوق (`hist.acteurs.positions-interverties`)
- b (clé) : تدخّل الدولة على النهج الكاينسي
- c : التخطيط المركزي على النمط السوفياتي (`hist.acteurs.camps-confondus`)
- d : تحرير المبادلات بين البلدان (`hist.causalite.facteur-mal-rattache`)

> يريد ريغن إبعاد الدولة عن التدخّل، مقابل ما جسّده «نيوديل» في الثلاثينات. والمبادرة الخاصّة هي ما تشجّعه الريغينية، وتحرير المبادلات من أسباب ظهورها حسب الكتاب لا من خصومها.

17. **03-revision Q5** : « مصالحه » ne peut renvoyer qu'à « الاستعمار » de l'énoncé : la grammaire désigne la clé.

**03-revision Q5** (clé d, inchangée) : énoncé inchangé

- a : النموّ الديمغرافي، وجمود الهياكل (`hist.donnees.lecture-erronee`)
- b : سوء التصرّف، وتواضع المستوى الثقافي (`hist.donnees.lecture-erronee`)
- c : انتشار السيدا، وتراجع أمل الحياة (`hist.causalite.cause-consequence-inversees`)
- d (clé) : الجفاف، ورسم الحدود بين البلدان

Explication inchangée.

18. **01-pratique Q4** : la clé est la seule à commencer par « أنّ ».

**01-pratique Q4** (clé c, inchangée) : énoncé inchangé

- a : اكتفاء الصناعة المحلّية بالخامات (`hist.donnees.lecture-erronee`)
- b : توقّف استخراج المعادن منذ الستّينات (`hist.donnees.lecture-erronee`)
- c (clé) : توجيه الإنتاج أساسا إلى الخارج
- d : استيراد العالم النامي للنفط الخام (`hist.document.hors-document`)

Explication inchangée.

## Doublons

- **03** : كاينس et « نيوديل » y sont enseignés ; ici le rappel reste court. Aucune question commune. Risque réel : les deux ruptures dollar/or (MINOR 4).
- **05** : le stock d'or. Aucune question commune, mais une contradiction de chiffres (B3).
- **09** : سبوتنيك, قاقارين, غوربتشوف. Dates concordantes. L'exemple du 09 « لماذا فشل برنامج غوربتشوف » et le `::: verifie` d'ici traitent le même échec, sous deux angles compatibles ; acceptable.
- **04** quiz Q6 (mark et dollar) et l'exemple du rouble : même lecture, tâche différente.
- **02** : 48.3 daté 1940 là-bas, 1945 ici (B2).
- **01, 06, 07, 08** : rien. Moule répété : 04-defi Q1 (question qui couvre tout le titre), déjà en 07 (04-defi Q1) ; à ne pas reprendre au chapitre 12.

## Erreurs de la fiche (parts/H10.md)

Données reprises : aucune erreur de transcription. À compléter dans les anomalies : le rapprochement avec la p. 31 (B2), avec la p. 86 (B3), la date de mars 1976 (B4), avril 1994 (M1), « O.C.D.E » dite européenne, et أرون « أفيون المثقفين » daté 1957 (paru en 1955, hors source ; non repris au cours).

## Règles 1 à 39

| Règle | État |
|---|---|
| 1-2. Plan et termes du manuel | respectées ; MINOR 2 |
| 3. Aide signée | M3 c |
| 4. Causes établies | respectée |
| 5. Tout fait testé enseigné | B1 (insectes), MINOR 5 |
| 6. Vocabulaire du patron | respectée |
| 7. Exemple non rejoué | M6 d |
| 8. Périmètre, 60 lignes | MINOR 1, 10 ; lignes respectées |
| 9. Défi honnête | M6 |
| 10. Même contenu deux fois au plus | respectée |
| 11. Schéma fidèle | B1, B4 |
| 12. Pas d'options synonymes | MINOR 16 |
| 13. Clé la plus longue | respectée (0/30) |
| 14. Pas de faux document | respectée |
| 15. Notions exigées | M4 |
| 16. Distracteurs non éliminables | M6 c, MINOR 17, 18 |
| 17. Classement du manuel | M5 d |
| 18. Pourcentages | respectée |
| 19. Clé = sujet exact | respectée (04-defi Q1) |
| 20. Documents exigés | M5 |
| 21. Série entière | M2 |
| 22. Énoncé sans la clé | M6 c, MINOR 15 |
| 23. Ordre de la frise | respectée |
| 24. Cause antérieure à l'effet | respectée |
| 25. Consignes traitées | M5 |
| 26. Titre d'exemple vrai | M1 |
| 27. Formes variées | respectée |
| 28. Listes point par point | respectée pour دولة الرعاية ; M5 i |
| 29. Citation coupée | M5 j |
| 30. Qualificatif attribué | respectée (ميلزا، مارشي، « المتوحّشة ») |
| 31. Années utiles | M5 k, MINOR 13, 14 |
| 32. Figure commentée | respectée |
| 33. Distracteur enseigné | MINOR 5 |
| 34. Grandeurs de même nature | respectée ; réserve sur le Japon (M2) |
| 35. Rapprochement signalé | respectée |
| 36. `::: verifie` explicatif | MINOR 12 |
| 37. Période et documents | M5, MINOR 13 |
| 38. Contradiction dite | M1, M2, MINOR 6 |
| 39. Deux points de vue | respectée (OGM, nucléaire, américanisation) |

## Nombres contrôlés à l'image

- P. 177 : 18 dates de la frise. P. 178-179 : six valeurs or/dollar, 89 %, 4 à 5 %, cinq objectifs de بيداريدا, sens des quatre graphiques sectoriels. P. 180-181 : 15 août 1971, 160, 70 %, 30 %, 2,5 millions, 10 %, 1979-1990.
- P. 182-183 : 128, 190, 27 %, 20 %, les 25 valeurs du tableau, sept cours du rouble, 26, 2300 %. P. 184-185 : 9 %, 85 %, 7 %, 8 %, les sept parts de 1972, 11,5 et 85,5 %, 50 à 42 ‰, 35, 10 et 20 millions, huit valeurs de la dette.
- P. 186-187 : huit valeurs de chercheurs, douze parts du nucléaire, 1000, 600, 18, 1996, 1999. P. 190-197 : 5 %, 40,6 et 56,5 %, 2,4, 12 et 5 ans, 10 %, 50 %, 11 et 9 %, 1 à 2 %, 36 millions, 4,5 %, 4 %, rang 13, 0,9, 1957, 1961, 1969, 1976, 1960, 1978, 1947, 1964, 1971.

## Forme

Clé la plus longue 0/30, la plus courte 5/30 ; après remplacements 0/30 et 6/30. Lettres de clé : a 8, b 7, c 8, d 7, inchangées.