# Audit — 12-libya-maghrib-jazair (H12, manuel 207422P00 p. 218-235)

Verdict : **ne part pas** en l'état. 2 BLOCKER, 11 MAJOR, 11 MINOR. 28/28 réponses à l'aveugle conformes aux clés ; l'appariement et la remise en ordre ont été résolus avec leur clé visible (défaut de mon script), puis revérifiés sur le manuel. Aucune clé fausse, mais une question a deux réponses vraies (B1).
Pages lues à l'image : 218 à 235, et 321 (فهرس الأعلام). Figure rendue : 1, sans débordement. Cours rendu à 390 px : 6 tableaux entiers, aucun `|`, `**` ou `:::` visible. `content:check` et `figures:check` : 0 erreur ; `qa:strict` : rien sur ce chapitre. `controle.py` : clé la plus longue 2/27, la plus courte 1/27 ; ses quatre « citations absentes » sont des sujets d'examen et des phrases d'élève, justifiées.
Tous les remplacements ci-dessous ont été appliqués ensemble sur une copie hors dépôt : ils s'insèrent, les tableaux se rendent, 60 lignes au plus par notion, clé la plus longue 2/27 et la plus courte 2/27. Les gates n'ont pas été relancés sur la copie.

## Les vérifications demandées

- **Définitions « شرح منّا ».** Justes et utiles : الإيالة، الظهير، المقيم العام، السيادة المزدوجة، تدويل القضية. À reprendre (M6) : le système fédéral (la définition convient aussi à un État unitaire), la الحماية (définie par sa seule date), تقرير المصير (employé dans la notion 2, défini dans la 4, et déjà défini au chapitre 11 d'après le manuel). Quand deux termes se suivent, on ne sait pas lequel la mention couvre.
- **حزب الشعب, mars 1937 / 1936 : les deux dates sont bien imprimées** (p. 220 et 228 ; p. 321). Mars 1937 est la bonne : le cours doit le dire au lieu de laisser le choix (m3). Aucune question n'interroge la date. Mais l'exemple résolu fait agir le parti « سنة 1936 » (M7).
- **Bilan de décembre 1952 : le cours cache le second chiffre** (« أكثر من ذلك بكثير »). Il faut donner les deux, attribués (M2). Jamais interrogé : bien.
- **بيان 1943, points 1, 3, 4 : conforme à la p. 226.** « يقفز » laisse croire à une faute ; le texte est un extrait (m2).
- **02-boss Q1 (trois pays) : ce n'est pas un raisonnement.** Trois indices donnent chacun un pays par simple rappel ; à remplacer (M5 a).
- **Appariement (quiz Q2), remise en ordre (03-revision Q2), choix multiple (03-revision Q5) : une seule solution chacun.** Ordre contrôlé au mois : 04/1947, 08/1953, 11/1955, 2/3/1956, 7/4/1956. Le choix multiple teste un fait non enseigné (M4).
- **Chiffres recoupés avec les autres leçons** : 1951, 1956, 1962, باندونغ 1955, assassinat de حشاد (5/12/1952) et 132 ans concordent. Deux dates du manuel sont inexactes (M3) ; « مكتب المغرب العربي » se date de 1947 par la leçon 14 (m6).
- **Consignes : pas toutes servies** (M8). **Personnages et organisations de la p. 234 : tous présents.** La leçon n'a pas de « نقطة منهجية » propre ; la p. 225 renvoie à celle de la p. 103.
- **Sujet sensible : tenu pour l'essentiel.** Mendès France, Mitterrand, المدني et عبّاس sont cités mot à mot et attribués ; aucun bilan n'est inventé pour Sétif et Guelma. Quelques termes forts du manuel ne sont pas signalés comme tels (m4).
- **Doublons avec 01 à 11 : aucune question en double.**
- **Fiche** : transcription juste. À ajouter à ses « Anomalies » : 12 ماي 1961 et le 15 سبتمبر 1947 (M3).

## BLOCKER

**B1 — 01-pratique Q1 : deux réponses vraies.** « ما الذي سبق » : les lois d'autonomie (1919-1921, option c) précèdent aussi l'effondrement. La p. 229 établit la cause (« فانهارت »). Options, clé et explication inchangées.

- 01-pratique.json Q1, énoncé :
```
ما الذي أدّى إلى انهيار الجمهورية الطرابلسية في المرحلة الثانية من المقاومة الليبية؟
```

**B2 — frise : le mois du traité de Fès n'est pas au manuel**, qui donne seulement 1912 (p. 220, 228, 229). Le mois est exact par ailleurs (30 mars) ; c'est l'absence de source qui le classe ici selon la grille.

`cours.md`, figure 1. Remplacer :
```
<text x="292" y="97">03/1912</text>
```
par :
```
<text x="292" y="97">1912</text>
```

## MAJOR

**M1 — deux explications contredisent le cours.** Quiz Q1 dit la presse des émigrés « شأن ليبي », alors que le نجم s'en servait aussi (p. 228). 03-revision Q1 dit les partis nés après la guerre, alors que نادي عمر المختار date de 1943 (p. 222).

- quiz.json Q1, explication :
```
يربط الكتاب رسوخ الوعي بمواجهة الاستعمار التوطيني وهيمنة الجاليات. أمّا الأحزاب والجامعة العربية (1945) فلاحقة، وصحافة المهاجرين وسيلة عمل لجأ إليها نجم شمال إفريقيا ثم الليبيون، لا سبب هذا الرسوخ.
```
- 03-revision.json Q1, explication :
```
هاجر عشرات الآلاف خاصّة إلى تونس ومصر وضغطوا بالصحافة. ولم يبدأ ظهور الأحزاب إلاّ سنة 1943 بنادي عمر المختار، ولم تقم الأمم المتحدة إلاّ سنة 1945.
```

**M2 — bilan de décembre 1952 (règle 38, p. 224 et 231).** Le remplacement dit aussi qui a décidé la grève, ce que demande la consigne 3 p. 225.

`cours.md`, notion 6, § التصلّب. Remplacer :
```
وفي ديسمبر 1952 احتجّ العمّال على اغتيال الزعيم النقابي التونسي **فرحات حشاد** بالإضراب تضامنا، فقُمعوا بالدار البيضاء : «مئات الضحايا» حسب خلاصة الكتاب، وأكثر من ذلك بكثير حسب علال الفاسي، مع اعتقال قادة وتحجير الصحف.
```
par :
```
وفي ديسمبر 1952 احتجّ العمّال على اغتيال الزعيم النقابي التونسي **فرحات حشاد** : قرّر حزب الاستقلال والاتحاد النقابي المغربي إضرابا عامّا تضامنا، فقُمع بالدار البيضاء واعتُقل القادة وحُجّرت الصحف. ويعطي الكتاب حصيلتين لا يفصل بينهما : «مئات الضحايا» في الخلاصة (ص 231)، و«قتل زهاء الأربعة آلاف» في نصّ علال الفاسي (ص 224)، وهو قول زعيم في حزب الاستقلال.
```

**M3 — deux dates imprimées à tort (règle 41).** La première conférence d'Évian s'est ouverte le 20 mai 1961 ([CVCE](https://www.cvce.eu/en/obj/the_algerian_delegation_to_the_first_evian_conference_20_may_to_13_june_1961-en-8ce085c0-bd3c-4293-99e9-148a48dd8879.html)). Le traité de paix avec l'Italie a été signé le 10 février 1947 ([ONU](https://treaties.un.org/doc/Publication/UNTS/Volume%2049/v49.pdf)) et est entré en vigueur le 15 septembre ([Parlement britannique](https://api.parliament.uk/uk-treaties/treaties/496)). Dates vérifiées dans des résultats de recherche, documents non ouverts.

(a) `cours.md`, notion 8, § التفاوض. Remplacer :
```
ثم **إيفيان** (12 ماي 1961 - 18 مارس 1962) مع
```
par :
```
ثم **إيفيان** (ماي 1961 - 18 مارس 1962 ؛ افتُتحت في 20 ماي، ويطبع الكتاب 12 ماي، ص 233) مع
```

(b) `cours.md`, notion 5, ouverture. Remplacer :
```
تحرّرت ليبيا رسميا من إيطاليا بمعاهدة الصلح (15 سبتمبر 1947)، لكنّ
```
par :
```
تحرّرت ليبيا رسميا من إيطاليا بمعاهدة الصلح (أُمضيت في 10 فيفري 1947 وبدأ العمل بها في 15 سبتمبر 1947، وهو التاريخ الذي يعطيه الكتاب للتوقيع، ص 230)، لكنّ
```

**M4 — 03-revision Q5 teste un fait non enseigné** : le contact de la délégation du Caire avec les pays communistes (p. 232-233) n'est pas dans le cours. La question reste, le cours se complète.

`cours.md`, notion 8, tableau, ligne « الدبلوماسي ». Remplacer :
```
خيضر، بوضياف)، ومساندة باندونغ
```
par :
```
خيضر، بوضياف) كثّف الاتصال بالدول العربية والإسلامية والشيوعية، خاصّة الاتحاد السوفياتي ؛ مساندة باندونغ
```

**M5 — six questions d3/d4 sont des rappels, une lecture directe ou une reprise du cours (règles 7, 9, 22).** Lettres de clé inchangées.

(a)
**02-boss.json Q1** : association de rappel, voir plus haut. Remplacer la question entière par :
> راهن إدريس السنوسي على بريطانيا أثناء الحرب، وحصل محمد بن يوسف على تأييد روزفلت (1943). ما الاستنتاج الذي ينطبق على ليبيا والمغرب معا؟

- a : منحت الحرب البلدين استقلالا فوريا، ثم أُلغي بعدها (`hist.chrono.succession-inversee`)
- b : أفادت الحرب الزعماء، لكنّها أوقفت نشاط الأحزاب (`hist.document.hors-document`)
- c (clé) : وفّرت الحرب سندا خارجيا، لكنّها لم تمنح الاستقلال
- d : أبقت الحرب القضيتين داخليتين، دون صدى في الخارج (`hist.donnees.lecture-erronee`)

> كسب كلّ منهما سندا زمن الحرب، ومع ذلك لم تستقلّ ليبيا إلاّ سنة 1951 والمغرب سنة 1956. ولم يتوقّف العمل الحزبي : تأسّس نادي عمر المختار وحزب الاستقلال سنة 1943.

(b)
**02-boss.json Q5** : « بأيّ الرغبتين » appelle une réponse et la clé en donne deux, déjà dans l'énoncé ; distracteurs absurdes (Tunisie, Égypte). Remplacer la question entière par :
> أراد الليبيون الاستقلال وتوحيد أقاليمهم، واقترح بيفن وسفورزا ثلاث إدارات أجنبية لعشر سنوات يليها الاستقلال. لماذا لا يكفي القول إنّ الخطّة أجّلت الاستقلال؟

- a (clé) : لأنّها توزّع الأقاليم بين ثلاث دول، فتمسّ الوحدة أيضا
- b : لأنّها تفرض النظام الجمهوري، فتبعد الزعامة السنوسية (`hist.acteurs.positions-interverties`)
- c : لأنّها تعيد البلاد كلّها إلى إيطاليا، فتلغي معاهدة الصلح (`hist.notions.generalisation-abusive`)
- d : لأنّها تنقل القرار إلى الأمم المتحدة، فتبعد الدول الكبرى (`hist.acteurs.camps-confondus`)

> برقة لبريطانيا وفزّان لفرنسا وطرابلس لإيطاليا : التقسيم يصطدم بالرغبة الثانية، وهي الوحدة (الاستنتاج منّا). وإيطاليا لا تنال إلاّ طرابلس، والخطّة لا تحسم نظام الحكم.

(c)
**02-boss.json Q6** : rejoue le `::: verifie` de la notion 1. La nouvelle question exploite le texte de بن طوبال (p. 227), ajouté au cours par M8 e. Remplacer la question entière par :
> يقول بن طوبال إنّ مجموعة «22» كانت أمام حلّين : التنظيم ثم الثورة، أو الثورة ثم التنظيم، فاختارت الثاني. أيّ معطى يطابق هذا الاختيار؟

- a : إعداد المنظّمة الخاصّة للمقاومة منذ 1947 (`hist.chrono.succession-inversee`)
- b : تكوين جمعية أصدقاء البيان سنة 1944 (`hist.chrono.phases-confondues`)
- c (clé) : إرساء مؤتمر الصومام هياكل مسيّرة
- d : تأسيس الاتحاد الديمقراطي سنة 1946 (`hist.chrono.phases-confondues`)

> نظّم مؤتمر الصومام ثورة كانت قد اندلعت، فأرسى المجلس الوطني للثورة ولجنة التنسيق والتنفيذ. أمّا المنظّمة الخاصّة فإعداد سابق للثورة، والتنظيمان الآخران من مرحلة العمل السياسي.

(d)
**04-defi.json Q1** : l'énoncé donne 90,75% et la clé dit « أغلبية واسعة » : la réponse s'y lit. Remplacer la question entière par :
> طلبت «كتلة العمل الوطني» المغربية (1936) «إلغاء الإدارة المباشرة وتطبيق الحماية». وقال بيان حزب الاستقلال (1944) إنّ الحماية بُدّلت بـ«الحكم المباشر والاستبداد». ما الذي تغيّر بين النصّين؟

- a : النقد : انتقل من الإدارة الفرنسية إلى الإدارة الإسبانية (`hist.acteurs.camps-confondus`)
- b : الموقف : صار قبولا بالحكم المباشر بعد رفضه (`hist.donnees.lecture-erronee`)
- c : الغاية : صارت إصلاح نظام الحماية بدل إلغائه (`hist.chrono.succession-inversee`)
- d (clé) : المطلب : صار الخروج من الحماية لا حسن تطبيقها

> ينتقد النصّان الحكم المباشر، لكنّ الأوّل يطلب تطبيق الحماية والثاني يستنتج منه المطالبة بالاستقلال. ويفسّر الكتاب ذلك بفشل الإصلاحات في نطاق الحماية.

(e)
**04-defi.json Q2** : la clé recopie le paragraphe « لماذا أسرعت فرنسا ؟ » du cours. Remplacer la question entière par :
> طُرحت القضيتان الليبية والجزائرية على الأمم المتحدة. ما الفرق بين دوريها فيهما؟

- a : أحالت الدول الكبرى إليها القضيتين، فحسمتهما بلائحة (`hist.notions.generalisation-abusive`)
- b (clé) : حدّدت لليبيا أجل الاستقلال، وكانت للجزائر منبر مساندة
- c : نظّمت مفاوضات إيفيان للجزائر، وتركت ليبيا لبريطانيا (`hist.document.hors-document`)
- d : ساندت الجزائر بلائحة سنة 1949، واكتفت باستفتاء الليبيين (`hist.acteurs.positions-interverties`)

> أصدرت الجمعية العامّة لائحة 1949 بأجل لاستقلال ليبيا. أمّا الجزائر فرفعت الجبهة قضيتها منذ 1956 لكسب المساندة، وجاء الاستقلال بعد مفاوضات مباشرة مع فرنسا. والاستفتاء الليبي من عمل اللجنة الرباعية.

(f)
**04-defi.json Q5** : la clé reprend la problématique d'ouverture et la dernière phrase du cours ; les distracteurs s'éliminent par la seule période. Remplacer la question entière par :
> موضوع المقال: «العوامل الخارجية في مسيرة ليبيا والجزائر نحو الاستقلال». أيّ إشكالية تغطّيه؟

- a : كيف تطوّرت مطالب الأحزاب الوطنية في ليبيا والجزائر بعد 1943؟ (`hist.methode.plan-hors-sujet`)
- b : لماذا أحالت الدول الكبرى المسألة الليبية إلى الأمم المتحدة؟ (`hist.methode.plan-hors-sujet`)
- c : كيف نظّمت جبهة التحرير الوطني عملها المسلّح داخل الجزائر؟ (`hist.methode.plan-hors-sujet`)
- d (clé) : كيف أثّرت الدول الكبرى والمنظمات والجوار في مسيرة البلدين؟

> يشترط الموضوع عاملا خارجيا وبلدين. مطالب الأحزاب والعمل المسلّح عاملان داخليان، وإحالة المسألة الليبية عامل خارجي لكنّه يخصّ بلدا واحدا.

**M6 — définitions vides, tronquées ou mal placées (règle 15).**

(a) `cours.md`, notion 3, définition. Remplacer :
```
**الحماية** نظام فُرض على المغرب سنة 1912. و**الحكم المباشر** تسيير سلطات الحماية للبلاد بنفسها.
```
par :
```
**الحماية** نظام تبقى فيه للبلد دولته وسلطانه تحت إشراف الدولة الحامية (شرح منّا) ؛ فُرض على المغرب سنة 1912. و**الحكم المباشر** تسيير سلطات الحماية للبلاد بنفسها (شرح منّا).
```

(b) `cours.md`, notion 5, définition. Remplacer :
```
**النظام الملكي الدستوري** نظام يرأسه ملك ويقيّده دستور. و**النظام الاتحادي** يجمع أقاليم في دولة واحدة (شرح منّا).
```
par :
```
**النظام الملكي الدستوري** نظام يرأسه ملك تحدّد سلطته أحكام دستور. و**النظام الاتحادي** دولة واحدة تحتفظ أقاليمها بصلاحيات خاصّة بها (الشرحان منّا).
```

(c) `cours.md`, notion 2, définition. Remplacer :
```
و**الحركة السلفية** حركة تهدف إلى الإصلاح الديني.
```
par :
```
و**الحركة السلفية** حركة تهدف إلى الإصلاح الديني وإلى مناهضة الاستعمار (ص 229). و**تقرير المصير** حقّ كلّ شعب في أن يحدّد مستقبله السياسي (انظر درس استقلال المستعمرات).
```

(d) `cours.md`, notion 4, définition. Remplacer :
```
 و**تقرير المصير** حقّ الشعب في تحديد مستقبله السياسي (شرح منّا).
```
par :
```

```

**M7 — anachronisme dans l'exemple résolu de la notion 2 (règles 24, 26).** Le titre place en 1936 le refus d'un parti que le cours fait naître en mars 1937.

(a) `cours.md`, notion 2, exemple, titre. Remplacer :
```
::: exemple كيف تغيّر موقف التيارات سنة 1936 ؟
```
par :
```
::: exemple كيف تغيّر موقف التيارات من الاندماج بعد 1936 ؟
```

(b) `cours.md`, notion 2, exemple, étape 1. Remplacer :
```
1. يقدّم المؤتمر الإسلامي مطلب
```
par :
```
1. يقدّم المؤتمر الإسلامي (1936) مطلب
```

(c) `cours.md`, notion 2, exemple, étape 3. Remplacer :
```
3. **فيرفضه** حزب الشعب، وتلتحق
```
par :
```
3. **فيرفضه** حزب الشعب، الذي خلف النجم في مارس 1937، وتلتحق
```

**M8 — consignes servies en partie (règles 25, 37).** (a) conséquences de la résistance d'عمر المختار, p. 234 ; (b) conditions de l'occupation du Maroc, p. 234 ; (c) divergences des courants algériens, p. 221 n° 2 ; (d) programme de l'استقلال et contexte de guerre, p. 225 n° 1 ; (e) qui déclenche la révolution, p. 227 n° 3 et p. 234 ; (f) évolution des « المنتخبين », p. 227 n° 1, avec une phrase à corriger (« سعى إلى أصدقاء البيان » n'a pas de sens) ; (g) carte des wilayas, p. 227 n° 3 ; (h) fondements de la position française, p. 227 n° 4, et fonction de Mendès France, jamais dite.

(a) `cours.md`, notion 1, Libye, point 2. Remplacer :
```
حتى أسره وإعدامه ببنغازي (16 سبتمبر 1931).
```
par :
```
حتى أسره وإعدامه ببنغازي (16 سبتمبر 1931). عندها قضى الإيطاليون على جيوب المقاومة وبسطوا سيطرتهم على كامل البلاد.
```

(b) `cours.md`, notion 1, § المغرب الأقصى. Remplacer :
```
فرضت فرنسا الحماية بمعاهدة فاس (1912)، وقاومها
```
par :
```
صمد أمام الأطماع الاستعمارية طيلة القرن 19، ثم احتلّت فرنسا أجزاء منه منذ 1911 وفرضت الحماية بمعاهدة فاس (1912). وقاومها
```

(c) `cours.md`, notion 2, § المنتخبون. Remplacer :
```
يختزل مطالب «النخبة» الرامية إلى الاندماج.
```
par :
```
يختزل مطالب «النخبة» الرامية إلى الاندماج، وكان بعضها ينفي وجود أمّة جزائرية حتى سنة 1936، على عكس العلماء.
```

(d) `cours.md`, notion 6, après la liste des quatre décisions. Remplacer :
```
وأسّس الوزاني «حزب الشورى
```
par :
```
**قراءة البرنامج (منّا) :** يقوم على حجّتين من ظرفية الحرب، المشاركة إلى جانب الحلفاء وميثاق الأطلسي، ولذلك يطلب الانضمام إلى الميثاق ومقعدا في مؤتمر الصلح. وهو موجّه إلى الملك والدول معا.

وأسّس الوزاني «حزب الشورى
```

(e) `cours.md`, notion 7, § انغلاق الآفاق. Remplacer :
```
إنّ «المخرج الوحيد» التعجيل بالعمل المسلّح دون انتظار دراسة معمّقة.
```
par :
```
إنّ «المخرج الوحيد» التعجيل بالعمل المسلّح : كان أمام مجموعة «22» حلاّن، التنظيم ثم الثورة أو الثورة ثم التنظيم، فاختارت الثاني. فأقدمت أقلية من المنظّمة الخاصّة على إعلان الثورة.
```

(f) `cours.md`, notion 7, § rejet du manifeste. Remplacer :
```
**فرحات عبّاس** (1899-1985)، المنتخب الذي كان من أنصار الاندماج، سعى مع العلماء وحزب الشعب السرّي إلى **أصدقاء البيان والحرية** (14 مارس 1944). ثم وقعت تحت تأثير حزب الشعب المنادي بالقوّة.
```
par :
```
و**فرحات عبّاس** (1899-1985)، من المنتخبين، يمثّل تحوّل تيّاره : من المساواة داخل فرنسا إلى إنهاء الإلحاق وتقرير المصير. فسعى مع العلماء وحزب الشعب السرّي إلى تكوين **جمعية أصدقاء البيان والحرية** (14 مارس 1944) لتقريب مفهومي الأمّة والجمهورية الجزائريتين إلى الرأي العام، وسرعان ما وقعت الجمعية تحت تأثير حزب الشعب المنادي بالقوّة.
```

(g) `cours.md`, notion 8, sous le tableau. Remplacer :
```
مقاتلي الجيش (قيادة بغار الدماء ووجدة).
```
par :
```
مقاتلي الجيش (قيادة بغار الدماء ووجدة). وتبيّن خريطة الكتاب (ص 227) ست ولايات : وهران، الجزائر العاصمة، القبائل، شمال قسنطينة، الأوراس، الصحراء، و«خطّ موريس» على الحدود التونسية.
```

(h) `cours.md`, notion 8, § موقف فرنسا. Remplacer :
```
أو مؤامرة في نطاق الحرب الباردة. وصرّح منداس فرانس (12 نوفمبر 1954) : «فالجزائر هي فرنسا وليست بلدا أجنبيا»، واعتبر ميتران، وزير الداخلية،
```
par :
```
أو مؤامرة في نطاق الحرب الباردة. فحاولت فرض الحلّ العسكري، وسعت في الآن نفسه إلى معالجة الأوضاع الاقتصادية والاجتماعية. وصرّح رئيس الحكومة منداس فرانس (12 نوفمبر 1954) : «فالجزائر هي فرنسا وليست بلدا أجنبيا»، واعتبر ميتران، وزير الداخلية في حكومته،
```

**M9 — le commentaire de la frise contredit la notion 1 (règle 32).** Il date « المقاومة » de 1930-1937, alors qu'elle commence en 1832 en Algérie avec عبد القادر, en 1911 en Libye et en 1912 au Maroc.

`cours.md`, sous la figure 1. Remplacer :
```
ثم المقاومة وبروز الحركات الوطنية (1930-1937)، ثم الحرب العالمية الثانية وما بعدها إلى الاستقلال (1943-1962).
```
par :
```
ثم بروز الحركات الوطنية مع نهاية المقاومة المسلّحة (1930-1937)، ثم الحرب العالمية الثانية وما بعدها إلى الاستقلال (1943-1962). أمّا المقاومة المسلّحة فبدأت مع الاحتلال نفسه. ونلاحظ أنّ الاستقلالات الثلاثة متباعدة : 1951 ثم 1956 ثم 1962.
```

**M10 — deux écarts avec le manuel passés sous silence (règles 38, 39).** Le tableau p. 221 met حزب الإصلاح en zone française ; la p. 232 annonce « مستويات أربعة ».

(a) `cours.md`, notion 3, fin du paragraphe avant le tableau. Remplacer :
```
والدعوة إلى عيد العرش (18 نوفمبر).
```
par :
```
والدعوة إلى عيد العرش (18 نوفمبر). ومن الأحزاب «حزب الإصلاح الوطني» : يضعه جدول الكتاب (ص 221) في المنطقة الفرنسية، وتذكر الخلاصة (ص 230) أنّه تأسّس بالمنطقة الإسبانية، وبه أخذنا.
```

(b) `cours.md`, notion 8, avant le tableau. Remplacer :
```
**المستويات الثلاثة :**
```
par :
```
**المستويات الثلاثة** (يعلن الكتاب أربعة، ص 232، ولا يفصّل إلاّ ثلاثة) :
```

**M11 — virgule décimale (règle 43), et « أجمع » sans les chiffres** : 16584 voix contre (p. 233). Les totaux sont arrondis, car la fiche demande de ne pas les interroger. L'autre « 90,75% » (04-defi Q1) disparaît avec M5 d.

`cours.md`, notion 8, § التفاوض. Remplacer :
```
في فرنسا (وافق 90,75%)، ثم في الجزائر (1 جويلية 1962) أجمع الشعب على الاستقلال.
```
par :
```
في فرنسا (وافق 90.75%)، ثم في الجزائر (1 جويلية 1962)، حيث أيّد الاستقلال قرابة 6 ملايين صوت مقابل أقلّ من 17 ألفا.
```

## MINOR

**m1** — « وقطع علاقته » peut se lire « et il rompit avec le parti », soit l'inverse de la p. 224.
`cours.md`, notion 6, § الخلع. Remplacer :
```
تكرّس السيادة المزدوجة وقطع علاقته بحزب الاستقلال، فعزله
```
par :
```
تكرّس السيادة المزدوجة، ورفض قطع علاقته بحزب الاستقلال، فعزله
```

**m2** — « استنكار » omis et numérotation mal expliquée (règle 28, p. 226).
`cours.md`, notion 7, point (أ). Remplacer :
```
- (أ) تصفية الاستعمار وإنهاء الإلحاق
```
par :
```
- (أ) استنكار الاستعمار وتصفيته، بمعنى إنهاء سياسة الإلحاق
```

`cours.md`, notion 7, point (ج). Remplacer :
```
(الترقيم في الكتاب يقفز من 1 إلى 3.)
```
par :
```
(النصّ مقتطفات : لا يورد الكتاب النقطة 2.)
```

**m3** — deux dates sans dire laquelle retenir (règle 41).
`cours.md`, notion 2, § النجم. Remplacer :
```
(مارس 1937 حسب الدرس، وفهرس الأعلام يذكر 1936)
```
par :
```
(مارس 1937 ؛ ويطبع فهرس الأعلام، ص 321، سنة 1936 : اعتمد 1937)
```

**m4** — termes forts ou appréciations du manuel non signalés comme tels (p. 223, 229, 232, 233). S'y ajoute l'énoncé de 04-defi Q4, qui fait dire l'appréciation au manuel ; options et clé inchangées.
`cours.md`, notion 1, Libye, point 2. Remplacer :
```
مارس «بادوليو» و«غرازياني» حرب إبادة ضدّ
```
par :
```
مارس «بادوليو» و«غرازياني» «حرب إبادة» (عبارة الكتاب) ضدّ
```

`cours.md`, notion 7, § سطيف. Remplacer :
```
وقمعها الاستعمار بمنتهى الوحشية.
```
par :
```
وقمعها الاستعمار «بمنتهى الوحشية» (عبارة الكتاب، ولا يذكر حصيلة).
```

`cours.md`, notion 8, § التفاوض. Remplacer :
```
وتحت «العمليات الإرهابية» (عبارة الكتاب) لمنظمة الجيش السرّي (O.A.S) من غلاة المستعمرين.
```
par :
```
وفي ظلّ «العمليات الإرهابية» لمنظمة الجيش السرّي (O.A.S) «المتكوّنة من غلاة المستعمرين» (العبارتان للكتاب).
```

`cours.md`, notion 5, § 1969. Remplacer :
```
ثم أمّموا النفط (1973) لاستكمال السيادة.
```
par :
```
ثم أمّموا النفط (1973). ويعدّ الكتاب ذلك استكمالا للسيادة على التراب والثروات.
```

- 04-defi.json Q4, énoncé :
```
بعد ثورة 1969 أجلى النظام الليبي الجديد القوات الأمريكية والبريطانية، ثم أمّم النفط (1973). ماذا يعني ذلك، حسب تحليل الكتاب، بالنسبة إلى استقلال 1951؟
```

**m5** — « لمصالي صلة بهما » est vague, et le troisième parti de مصالي (p. 232) manque.
`cours.md`, notion 7, ::: piege. Remplacer :
```
لا تخلط حزب الشعب (1937) وحركة انتصار الحريّات (1946) : لمصالي صلة بهما، لكنّهما تنظيمان مختلفان.
```
par :
```
لا تخلط ثلاثة تنظيمات أسّسها مصالي : حزب الشعب (1937)، وحركة انتصار الحريّات (1946)، والحركة الوطنية الجزائرية (1954) المناوئة لجبهة التحرير.
```

**m6** — bureau sans date, placé au milieu de faits de 1943-1944 ; la leçon 14 (p. 258 et 267) donne 1947. Le chapitre 11 écrit « مكتب تحرير المغرب العربي », comme le manuel dans cette leçon.
`cours.md`, notion 6, § الأحزاب. Remplacer :
```
أسّس مع الفاسي وبورقيبة «مكتب المغرب العربي».
```
par :
```
أسّس مع الفاسي وبورقيبة «مكتب المغرب العربي» (القاهرة، 1947).
```

**m7** — « الجنوب » désigne sur la carte p. 220 la bande intermédiaire, pas le Sud.
`cours.md`, notion 1, tableau. Remplacer :
```
فرنسا (الشمال 1830-1848، الجنوب 1848-1870، الصحراء حتى 1914)
```
par :
```
فرنسا (الشريط الشمالي 1830-1848، ما يليه جنوبا 1848-1870، الصحراء 1870-1914)
```

**m8** — ce paragraphe vient de la partie I du manuel (p. 229) (règle 39).
`cours.md`, notion 4, § قبل الحرب. Remplacer :
```
**قبل الحرب :** بعد
```
par :
```
**قبل الحرب (من الجزء I في الكتاب) :** بعد
```

**m9** — résumé : « وعد إيدن لبرقة » laisse croire à une promesse d'indépendance.
`resume.md`, puce « ليبيا والحرب ». Remplacer :
```
وعد إيدن لبرقة (1942)
```
par :
```
وعد إيدن بألاّ تعود برقة إلى إيطاليا (1942)
```

**m10** — index des noms utilisé (بن بلة, مصالي) mais non cité.
`chapter.json`, `sources`. Remplacer :
```
المركز الوطني البيداغوجي 207422P00، ص 218-235"
```
par :
```
المركز الوطني البيداغوجي 207422P00، ص 218-235 ؛ فهرس الأعلام، ص 318-321"
```

**m11** — ligne vide absente entre une liste et `:::` à la fin des 8 blocs `::: exemple` (consigne « Rendu »). Le rendu actuel est correct. Insérer une ligne vide avant chacun de ces 8 `:::` ; pour garder 60 lignes, la notion 7 fusionne ses deux lignes d'ouverture :
`cours.md`, notion 7, ouverture. Remplacer :
```
من المطالبة بالإصلاح إلى اختيار السلاح.
ما الذي أغلق الأبواب ؟
```
par :
```
من المطالبة بالإصلاح إلى اختيار السلاح : ما الذي أغلق الأبواب ؟
```
