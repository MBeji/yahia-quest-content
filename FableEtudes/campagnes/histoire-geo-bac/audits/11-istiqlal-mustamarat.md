# Audit — 11-istiqlal-mustamarat (H11, manuel 207422P00 p. 200-217)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 9 MAJOR, 14 MINOR. 30/30 clés retrouvées à l'aveugle, aucune clé fausse. Une question a un distracteur qu'un professeur pourrait défendre (M8).
Pages lues à l'image : 200 à 217, et 268 pour la Tunisie. La p. 207 est abîmée : les couleurs se lisent sur le PNG, la légende et les dates sur le rendu récupéré du même PDF.
Figures rendues : 2 (un libellé sort du cadre, m1). Cours rendu à 390 px : 6 tableaux entiers, aucun `|`, `**` ou `:::` visible. `content:check`, `figures:check` : 0 erreur ; `qa:strict` : rien sur ce chapitre.
Tous les remplacements ci-dessous ont été appliqués ensemble sur une copie hors dépôt : ils s'insèrent, tableaux et figures se rendent, 60 lignes au plus par notion ; `controle.py` y donne 3/30 clés les plus longues (10 %) et 1/30 la plus courte (3 %). Les autres gates n'ont pas été relancés sur la copie.

## Les vérifications demandées

- **Carte p. 207, Tunisie : lecture exacte.** Jaune = « مواجهات عنيفة مع السلط الاستعمارية », et la Tunisie est jaune. Ce n'est pas une contradiction : la خلاصة (p. 212) classe des moyens de lutte (parti, syndicat), et le manuel décrit lui-même p. 268 une résistance armée apparue au printemps 1952. Le cours laisse l'élève devant une fausse contradiction et tronque la légende (M3).
- **Bandung : 29 (p. 214) et 24 (p. 208), exact**, et jamais interrogé. Les deux chiffres sont du manuel : « وثيقة أخرى » est imprécis (M5 e). Les dates du congrès divergent aussi (18-24 et 15-24) ; « أفريل 1955 » suffit.
- **OUA : date omise en silence.** Le manuel l'imprime une seule fois (1960, p. 214). Hors manuel, l'organisation est de 1963. Il faut prévenir l'élève, qui a le livre sous les yeux (M5 g).
- **17 pays en 1960 : compte juste**, mais le manuel n'imprime pas ce nombre, et le filet de son tableau place cinq pays (الكامرون، الطوغو، مدغشقر، الكنغو البلجيكي، الصومال) dans la case de 1957-1958 : l'élève en compte 12. La question tombe aussi pour une autre raison (M6 a).
- **Graphique 70 % / 30 % : juste.** Barres 154/220 et 66/220 ; compléments 30 % et 70 % exacts ; (70/30) / (30/70) = 5.44, donc « حوالي 5.4 » ; année et source dans l'énoncé, « حسابنا » dans l'explication. Seul le distracteur 2.3 n'est pas expliqué (m14).
- **Tableau des voies d'indépendance : chaque pays cité est de la bonne couleur**, mais la catégorie « guerre » n'a qu'un exemple alors que les p. 212 et 216 donnent l'Algérie et l'Angola (M3).
- **Clés trop courtes** : 9/30, corrigé (M9).
- **Consignes et « نقاط منهجية » : pas toutes servies** (M4, M5).
- **Sujet sensible : tenu.** Opinions attribuées (Dulles, Jdanov, Césaire, Giap, Nasser), noms conformes, Palestine dans les mots du manuel. Un verbe de jugement (m10), une atténuation du manuel omise (m5).
- **Doublons avec 05 à 10 : aucune question en double.** Le Pacte atlantique de 1941 (ch. 05) et Jdanov (ch. 09) reviennent sous un autre angle ; le choc pétrolier de 1973 (ch. 10) n'est que cité.
- **Fiche** : aucune donnée fausse trouvée. À compléter dans ses « Anomalies » : le classement de la Tunisie p. 207 s'éclaire par la p. 268.

## MAJOR

**M1 — cause inventée : la concentration des terres appauvrirait les petits paysans (règle 4).** Le manuel (p. 211) lie « تجمّع الملكيات » à « احتداد التفاوت », et « تفقير الفلاحين » à la crise mondiale. Le corps du cours est juste, sa définition et une question ne le sont pas.

(a) `cours.md`, notion 3, définition. Remplacer :
```
**بروليتاريا ريفية** فئة من الأرياف أفقرتها تجمّعات الملكية فصار بعضها أجراء فلاحيين، وزوّدت الأحياء القصديرية بالنازحين.
```
par :
```
**بروليتاريا ريفية** فلاحون صغار افتقروا، بمفعول الأزمة العالمية، فصار بعضهم أجراء، وزوّدوا الأحياء القصديرية في المدن بالنازحين.
```

(b) La clé et l'explication ne changent pas.
- 02-boss.json Q5, énoncé :
```
في مستعمرة افتقر صغار الفلاحين بمفعول الأزمة الاقتصادية العالمية. أيّ سلسلة تنتظرها وفق تحليل الكتاب؟
```

**M2 — la frise dit le contraire du piège de la notion 5.** Elle affiche « استقلال فيتنام وأندونيسيا » en 1945 quand le cours enseigne 1949 et 1954 et distingue « إعلان » et « اعتراف ». Le manuel parle de « إعلان استقلالها » (p. 202). Les étapes de la carte p. 216 manquent aussi sous la figure.

(a) `cours.md`, figure 1. Remplacer :
```
<text x="112" y="63">استقلال فيتنام وأندونيسيا</text>
```
par :
```
<text x="112" y="63">إعلان استقلال فيتنام وأندونيسيا</text>
```

(b) `cours.md`, sous la figure 1. Remplacer :
```
في اللوحة : استقلال آسيا أوّلا، ثم معظم إفريقيا بعد باندونغ، ثم استقلالات متأخّرة، ويتخلّلها بروز العالم الثالث.
```
par :
```
في اللوحة ثلاث مراحل تحدّدها خريطة الكتاب (ص 216) : 1945-1955 (آسيا خاصّة)، 1955-1965 (أغلب إفريقيا)، 1965-1990 (استقلالات متأخّرة)، ويتخلّلها بروز العالم الثالث. وتاريخ 1945 لفيتنام وأندونيسيا هو تاريخ **الإعلان** : اعترفت هولندا بأندونيسيا سنة 1949، وأقرّ مؤتمر جينيف استقلال الفيتنام سنة 1954.
```

**M3 — voies d'indépendance : légende tronquée, note sur la Tunisie sans explication, « ما يُقرأ لونه » incompréhensible pour l'élève** (p. 207, 212, 216, 268).

`cours.md`, notion 6, tableau des voies. Remplacer :
```
وتصنّف خريطة الكتاب (ص 207) بلدانا حسب طريقة الحصول على الاستقلال، ونذكر منها ما يُقرأ لونه :

| الطريقة في الخريطة | أمثلة |
| --- | --- |
| حرب تحرير | الموزمبيق |
| مواجهات عنيفة | تونس، الزايير، مدغشقر |
| مفاوضات | ليبيا، مالي، بوركينا فاسو، غينيا، دجيبوتي |

انتبه : تونس في الخريطة ضمن المواجهات العنيفة، وتمثّل بها الخلاصة للنضال السياسي.
```
par :
```
وهذه أمثلة من تصنيف الكتاب للبلدان حسب طريقة الحصول على الاستقلال (خريطتا ص 207 و216) :

| الطريقة | أمثلة |
| --- | --- |
| حرب تحرير | الموزمبيق، الجزائر، أنغولا |
| مواجهات عنيفة مع السلط الاستعمارية | تونس، الزايير، مدغشقر |
| مفاوضات من أجل الاستقلال | ليبيا، مالي، بوركينا فاسو، غينيا، دجيبوتي |

**تونس :** تضعها الخريطة ضمن المواجهات العنيفة، وتمثّل بها الخلاصة للنضال السياسي والنقابي (ص 212). ولا تعارض بينهما : يذكر درس تونس (ص 268) مقاومة مسلّحة ظهرت في ربيع 1952 إلى جانب عمل الحزب.
```

**M4 — consignes p. 207 et « نقطة منهجية » p. 206 à moitié servies (règles 25, 37).** La carte d'Asie (p. 206) est à classer par empire et par vague : Philippines, Malaisie, Corée et Taïwan sont absents du cours. La consigne 2 demande une فقرة croisant les trois critères : elle n'y est pas.

(a) `cours.md`, notion 5, ouverture. Remplacer :
```
حسب خلاصة الكتاب انطلقت الموجة أثناء الحرب لتشرف على نهايتها سنة 1958 (وتحمل خريطته تواريخ لاحقة، منها 1963 و1975).

الحرب انتهت، وبلد مستعمَر يطالب باستقلاله، والمستعمِر يريد البقاء.
```
par :
```
الحرب انتهت، وبلد مستعمَر يطالب باستقلاله، والمستعمِر يريد البقاء.
```

(b) `cours.md`, notion 5, après le paragraphe « الهند الصينية ». Remplacer :
```
فدخل دائرة الحرب الباردة.

::: exemple متى
```
par :
```
فدخل دائرة الحرب الباردة.

**حسب الامبراطوريات**، بتواريخ خريطة الكتاب (ص 206) :

| الامبراطورية | الاستقلال |
| --- | --- |
| البريطانية | الهند وباكستان 1947، برمانيا 1948، ماليزيا 1957 و1963 |
| الفرنسية | اللاوس وكمبوديا والفيتنام 1954 |
| الهولندية | أندونيسيا 1949 |
| الأمريكية | الفيليبين 1946 |
| اليابانية | كوريا الشمالية والجنوبية وتايوان 1945 |

تنهي الخلاصة موجة آسيا سنة 1958 (ص 212)، وتحمل الخريطة تواريخ لاحقة مثل 1963 و1975.

::: exemple متى
```

(c) `cours.md`, notion 6, exemple. Remplacer :
```
::: exemple كيف نبني تخطيطا لمقال مرفق بجدول زمني لتواريخ الاستقلال ؟

1. **زمني :** موجات (الخمسينات، الستينات، قبل 1960 وبعدها).
2. **مجالي :** حسب الامبراطوريات (فرنسية، بريطانية...)، **لأنّ** سياسة كلّ منها مختلفة.
3. **محوري :** حسب الطريقة (مفاوضات، كفاح مسلّح، استقلال ممنوح). ونختار ما يجيب عن الإشكالية.
```
par :
```
::: exemple كيف نعالج مقالا مرفقا بجدول زمني لتواريخ الاستقلال ؟

1. لا ننقل الجدول، بل نعيد ترتيب أحداثه في محاور : **زمني** (الخمسينات، الستينات، قبل 1960 أو بعدها)، **مجالي** (حسب الامبراطوريات)، **محوري** (مفاوضات، كفاح مسلّح، استقلال ممنوح).
2. نختار المقياس الذي يجيب عن الإشكالية، **لأنّ** الجدول يحتمل أكثر من تخطيط. أمّا المقدّمة والخاتمة فكأيّ مقال.
3. فقرة تؤلّف بين المقاييس الثلاثة (من تحريرنا) : بدأت الموجة بآسيا، فاستقلّت الهند البريطانية بالمفاوضات (1947) والهند الصينية الفرنسية بالحرب (1954). ثم بلغت إفريقيا : تدرّج بريطاني في غانا (1957)، واستقلال المستعمرات الفرنسية جنوب الصحراء (1960)، وثورة مسلّحة في أنغولا البرتغالية (1975).
```

(d) `cours.md`, notion 6, ouverture. Remplacer :
```
انتقلت الموجة إلى إفريقيا بعد باندونغ (1955) وتدفّق المدّ التضامني، ويحدّد الكتاب الموجة بين 1956 و1990، مع أنّ ليبيا استقلّت قبلها (1951).

وعدت فرنسا سكان مستعمراتها بحقوق الفرنسيين، فطلبوا الاستقلال. فهل سلكت القوى الأخرى الطريق نفسها ؟
```
par :
```
انتقلت الموجة إلى إفريقيا بعد باندونغ (1955) وتدفّق المدّ التضامني. يحدّدها الكتاب بين 1956 و1990، وتخرج عنها في خريطته ليبيا (1951) وأريتريا (1993). فهل سلكت كلّ القوى الاستعمارية الطريق نفسها ؟
```

**M5 — autres consignes servies en partie (règles 15, 20, 25, 38)** : p. 203 (1, 2 et 4), p. 209 (1, 2 et 4).

(a) `cours.md`, notion 1, fin du § أ. Remplacer :
```
وصاروا أكثر جرأة على المطالبة بحقوقهم.

**ب ـ
```
par :
```
وصاروا أكثر جرأة على المطالبة بحقوقهم. وشجّع الغزو الياباني الحركات الوطنية على إعلان الاستقلال (الهند الصينية، أندونيسيا)، وأصبحت القوى الأوروبية المفلسة عاجزة عن تحمّل أعباء مستعمراتها (ص 202).

**ب ـ
```

(b) `cours.md`, notion 2, § ONU. Remplacer :
```
وفي 14 ديسمبر 1960 أقرّت «بضرورة التصفية العاجلة واللامشروطة لجميع أشكال الاستعمار ومظاهره».
```
par :
```
ويذكر الكتاب قرارين لها، آخرهما في 14 ديسمبر 1960، يتعلّقان «بضرورة التصفية العاجلة واللامشروطة لجميع أشكال الاستعمار ومظاهره». وأصبحت الدول الإفريقية والآسيوية غالبية أعضائها (ص 216).
```

(c) `cours.md`, notion 2, § التضامن. Remplacer :
```
ولا سيما المغرب العربي والشعب الفلسطيني.

::: exemple
```
par :
```
ولا سيما المغرب العربي والشعب الفلسطيني. وطلب البلاغ النهائي من الحكومة الفرنسية إيجاد حلّ سلمي لقضية الجزائر وتونس والمغرب.

::: exemple
```

(d) `cours.md`, notion 3, § ج. Remplacer :
```
وبيان ندوة مانشستر الإفريقية (أكتوبر 1945) المطالب بالحكم الذاتي والاستقلال.
```
par :
```
وبيان ندوة مانشستر الإفريقية (أكتوبر 1945) المطالب بالحكم الذاتي والاستقلال، وقد أدان احتكار رأس المال والسلطة، ونبّه إلى أنّ الأفارقة قد يجبرون على القوّة إن أصرّ العالم الغربي على الحكم بها.
```

(e) `cours.md`, notion 7, § باندونغ, début. Remplacer :
```
**باندونغ (أفريل 1955) :** نظّمها خاصّة نهرو وسوكارنو، وحضرتها دول آسيوية وإفريقية مستقلّة (29 حسب الخلاصة، وتذكر وثيقة أخرى 24) وحركات تحرّر من المغرب العربي وقبرص.
```
par :
```
**باندونغ (أفريل 1955) :** نُظّمت باسم **التضامن الأفروآسيوي**، وهو يقوم حسب الكتاب على ثلاثة عناصر : الانتماء إلى النصف الجنوبي من الأرض، وتجربة الاستعمار، ووضع التخلف. سهر عليها خاصّة نهرو وسوكارنو، وحضرتها دول آسيوية وإفريقية مستقلّة (يذكر الكتاب 29 في الخلاصة، ص 214، و24 في نصّ النشاط الرابع، ص 208) وحركات تحرّر من المغرب العربي وقبرص.
```

(f) `cours.md`, notion 7, § السويس. Remplacer :
```
وقال إنّ مداخيلها، وتقدّر بـ«35 مليون جنيه»، ستكون لمصر. فشنّت إسرائيل وأنقلترا وفرنسا عدوانا ثلاثيا (أكتوبر). وأدّى الإنذار السوفياتي إلى ضغط أمريكي على الحلفاء، فانسحب المعتدون.
```
par :
```
وقدّم التأميم على أنّه استرجاع حقّ : «هذا القنال هو ملك مصر»، ومداخيله («35 مليون جنيه») ستكون لها. فشنّت إسرائيل وأنقلترا وفرنسا عدوانا ثلاثيا (أكتوبر). ودفع الإنذار السوفياتي بالتدخّل العسكري الولايات المتحدة إلى الضغط على حلفائها، فانسحب المعتدون.
```

(g) `cours.md`, notion 8, § مواجهة التخلّف. Remplacer :
```
منظمة الوحدة الإفريقية ؛ ندوة الأمم المتحدة للتجارة والتنمية (C.N.U.C.E.D) بطلب «77» بلدا (1964) التي طرحت **حوار شمال-جنوب** ؛ قمّة الجزائر (1973) التي طالبت «بنظام اقتصادي عالمي جديد» يضع حدّا لتقسيم العالم إلى وفرة وفقر ؛ منظمة البلدان المصدّرة للنفط (O.P.E.P، أُسّست سنة 1960) لحماية المصالح.
```
par :
```
منظمة الوحدة الإفريقية (يؤرّخ الكتاب إعلانها بسنة 1960 في موضع واحد، ص 214 : لا تبن حجّة على هذا التاريخ) ؛ ندوة الأمم المتحدة للتجارة والتنمية (C.N.U.C.E.D)، وقد حصل «77» بلدا على الموافقة عليها (1964)، وطرحت **حوار شمال-جنوب** ؛ قمّة الجزائر (1973) التي طالبت «بنظام اقتصادي عالمي جديد» يضع حدّا لتقسيم العالم إلى وفرة وفقر، وبميثاق لحقوق الدول وواجباتها الاقتصادية، وبدورة للجمعية العامّة تهتمّ بالتنمية ؛ منظمة البلدان المصدّرة للنفط (O.P.E.P، أُسّست سنة 1960) للتأثير دوليا وحماية المصالح.
```

(h) `cours.md`, notion 8, § السبل. Remplacer :
```
من مبادئ إعلان الأمم المتحدة (1 ماي 1974) بأرقامها في الكتاب :
```
par :
```
من إعلان الأمم المتحدة (1 ماي 1974)، بعد الصدمة النفطية الأولى (1973). يورد الكتاب أربعة مبادئ منه بأرقامها :
```

(i) `cours.md`, notion 8, après la liste. Remplacer :
```
والمصنّعة التي تستوردها.

وجاء الإعلان بعد الصدمة النفطية الأولى (1973).
```
par :
```
والمصنّعة التي تستوردها.
```

**M6 — trois questions d3/d4 sont des rappels ou une lecture directe (règle 9).** De plus, 01-pratique et 02-boss ont la même suite de clés (a b c d a b) : les lettres ci-dessous et celle de M7 la cassent.

(a)
**02-boss.json Q1** : l'énoncé donne lui-même des pays de 1961 à 1975, la réponse se lit ; le nombre 17 ne se retrouve pas dans la case du manuel. Remplacer la question entière par :
> نيجيريا بلد متعدّد الإثنيات، وعرف الكونغو صراعات بين مجموعات إثنية، واستقلّ كلاهما سنة 1960. يقول تلميذ : «تعدّد الإثنيات وحده يفسّر فوضى الكونغو». أيّ ردّ يطابق الكتاب؟

- a : صحيح، ففي نيجيريا فشلت بريطانيا في خلق توازن (`hist.donnees.lecture-erronee`)
- b : صحيح، فبلجيكا كوّنت نخبا تؤطّر السكان (`hist.acteurs.positions-interverties`)
- c : خطأ، ففوضى الكونغو سببها ثورة «الماوماو» (`hist.notions.notions-voisines-confondues`)
- d (clé) : خطأ، فقد غابت في الكونغو نخب تؤطّر السكان

> التعدّد موجود في البلدين، لكنّ بريطانيا توصّلت إلى توازن بين مكوّنات نيجيريا، وحالت السياسة البلجيكية دون تكوّن نخب، فجرى التحرّر في فوضى. أمّا «الماوماو» فثورة في كينيا.

Le `::: verifie` de la notion 6 donnerait alors la réponse, il change donc aussi :
`cours.md`, notion 6, ::: verifie. Remplacer :
```
لماذا كان تحرّر الكونغو أكثر اضطرابا من تحرّر غانا ؟

---

لأنّ بلجيكا حالت دون تكوّن نخب تؤطّر السكان فتلته صراعات وانفصال، أمّا غانا فتدرّجت في الحكم مع بريطانيا.
```
par :
```
لماذا تأخّر استقلال المستعمرات البرتغالية إلى 1974-1975 ؟

---

لأنّ سياسة البرتغال بقيت متحجّرة أثناء حكم «سالازار» وبعده، فلم تستقلّ هذه المستعمرات إلّا بعد ثورة مسلّحة في أنغولا.
```

(b)
**02-boss.json Q4** : une seule option est un acte de l'ONU, et elle contient « بتصفيته ». Remplacer la question entière par :
> قال دالس (1953) إنّ «التهديد الشيوعي» قد يبرّر التريّث في التحرّر، وعدّ جدانوف (1947) نموّ حركات التحرّر مظهرا لأزمة النظام الرأسمالي. ماذا يجمع القولين؟

- a (clé) : ربط قضية المستعمرات بالصراع بين المعسكرين
- b : رفض استقلال المستعمرات مهما كانت الظروف (`hist.donnees.lecture-erronee`)
- c : الدفاع عن مصالح القوى الاستعمارية الأوروبية (`hist.acteurs.camps-confondus`)
- d : الدعوة إلى ترك القضية لمنظمة الأمم المتحدة (`hist.document.hors-document`)

> كلّ منهما ينظر إلى التحرّر من زاوية خصمه : الأوّل يخشى الشيوعية، والثاني يرى فيه ضعف الرأسمالية. ولم يرفض أيّ منهما الاستقلال رفضا مطلقا : يقول دالس إنّ حالات أخرى لا تستوجب التريّث.

(c)
**04-defi.json Q5** : recopie la conclusion du cours (« يتعثّر في التنمية »). La phrase de Nasser est ajoutée au cours par M5 f. Remplacer la question entière par :
> قال عبد الناصر عن السويس (جويلية 1956) : «هذا القنال هو ملك مصر». أيّ فكرة من إعلان الأمم المتحدة (1 ماي 1974) تلتقي مع حجّته؟

- a : أسعار عادلة للمواد التي تصدّرها البلدان النامية (`hist.notions.notions-voisines-confondues`)
- b : التعايش السلمي سبيلا للخروج من الحرب الباردة (`hist.document.hors-document`)
- c : رفض التحالف مع القوى العظمى شرقية أو غربية (`hist.document.hors-document`)
- d (clé) : سيادة الدول على ثرواتها وأنشطتها الاقتصادية

> حجّته ملكية المورد ومداخيله، وهو معنى المبدأ 5 (والتقريب بين النصّين منّا). الأسعار العادلة مبدأ آخر في الإعلان يخصّ التبادل لا الملكية، والتعايش ورفض التحالف من ندوة بلغراد (1961).

**M7 — l'énoncé contient la clé (règle 22).**

**01-pratique.json Q1** : la citation dit « الاشتراكية والشيوعية » et la clé « الأفكار الاشتراكية والشيوعية ». Autre phrase du même témoignage (p. 203). Remplacer la question entière par :
> قال هوشي منه عن «لينين» : «أحترمه لا لشيء إلاّ لأنّه كان وطنيا عظيما اضطلع بتحرير مواطنيه». ما الذي جذبه إليه أوّلا حسب العبارة؟

- a : نظريته الاقتصادية (`hist.document.hors-document`)
- b : تحالفه مع القوى الغربية (`hist.document.hors-document`)
- c (clé) : التزامه بقضية شعبه
- d : دعوته إلى التعايش السلمي (`hist.document.hors-document`)

> العبارة تحصر سبب الاحترام في الوطنية وتحرير المواطنين. أمّا اقتناعه بالاشتراكية والشيوعية فجاء بعد ذلك «شيئا فشيئا»، إثر قراءة أطروحات «لينين».

**M8 — 04-defi Q1 : l'option d se défend aussi.** L'UGTT est un exemple de lutte syndicale et les Oulémas de lutte culturelle et religieuse (p. 212) : deux moyens différents, qui réfutent eux aussi « الوسائل نفسها ». « متقابلين » fait préférer b sans exclure d. Lettre de clé inchangée.

- 04-defi.json Q1, option d :
```
مقاطعة البضائع والعصيان المدني بالهند
```
- 04-defi.json Q1, explication :
```
نقض القول يقتضي طريقتين مختلفتين : سلمية بالهند ومسلّحة بالفيتنام. الأزواج الأخرى متشابهة : ثورتان مسلّحتان، أو حزبان سياسيان، أو شكلان سلميان في بلد واحد.
```

**M9 — clé la plus courte dans 9 questions sur 30.** Avec M6 à M8 et m13, ces retouches ramènent à 1/30. Lettres de clé inchangées.

- quiz.json Q4, option d :
```
تقسيمها إلى دولتين، مع أحداث دامية
```
- quiz.json Q5, option a :
```
تهديد أمريكي بالتدخّل دفاعا عن مصر
```
- quiz.json Q6, option b :
```
عضو في حلف
```
- quiz.json Q1, option b :
```
احتلال ألمانيا لبلدان استعمارية
```
- 02-boss.json Q5, option c :
```
غضب بالمدن ثم تجميع الأراضي
```
- 03-revision.json Q6, option d :
```
ضمّ الدول الفقيرة إلى الغرب
```
- 01-pratique.json Q3, option b :
```
بانتزاع الاستقلال زمن الحرب العالمية
```

## MINOR

**m1** — libellé qui sort du cadre à droite et touche la barre ; le titre de la figure dit déjà « العالمي ».
`cours.md`, figure 2. Remplacer :
```
<text x="290" y="128">من الدخل العالمي</text>
```
par :
```
<text x="290" y="128">من الدخل</text>
```

**m2** — tableau des deux Grands : les moyens soviétiques sont dans la ligne « المنطلق » et le motif dans « الموقف » (p. 210).
`cours.md`, notion 1, tableau. Remplacer :
```
مساندة حركات التحرّر من منطلق صراعه ضدّ الامبريالية، وهو شعار «لينين» |
```
par :
```
مساندة حركات التحرّر : دعم تكوين حركات شيوعية (الفيتنام، أنغولا) ومساندة حركات وطنية أخرى |
```

`cours.md`, notion 1, tableau, ligne « المنطلق ». Remplacer :
```
دعم حركات شيوعية (الفيتنام، أنغولا)، ومساندة حركات أخرى في صراعه مع الغرب |
```
par :
```
الصراع ضدّ الامبريالية، وهو شعار «لينين»، ثم الصراع مع المعسكر الغربي أثناء الحرب الباردة |
```

**m3** — Dulles répond à ceux qui l'accusent de freiner la libération ; la phrase qui le montre manque (p. 202).
`cours.md`, notion 1, exemple, étape 3. Remplacer :
```
«أوّل مستعمرة انتزعت استقلالها».
```
par :
```
«أوّل مستعمرة انتزعت استقلالها»، وبأنّه لم يسلّم «صكا على بياض لأيّة قوّة استعمارية».
```

**m4** — « القانون الدولي » n'est pas au manuel, qui dit « على المستوى الدولي » (p. 210).
`cours.md`, notion 2, définition. Remplacer :
```
قبوله على أنّه أمر جائز في القانون الدولي ؛
```
par :
```
قبوله على أنّه أمر جائز على المستوى الدولي ؛
```

**m5** — « رغم كل التضييقات الاستعمارية » omis (p. 211) : la phrase paraît créditer la colonisation.
`cours.md`, notion 3, § أ. Remplacer :
```
وانتشار التعليم نسبيا ساعد على بروز نخب
```
par :
```
وانتشار التعليم نسبيا، رغم التضييقات الاستعمارية، ساعد على بروز نخب
```

**m6** — citation coupée avant sa conclusion (règle 29, p. 200).
`cours.md`, notion 4, citation de Nkrumah. Remplacer :
```
لأي بلد مستعمر على طبق من فضّة».
```
par :
```
لأي بلد مستعمر على طبق من فضّة بل لا بدّ للحصول عليها من صراعات مريرة». وهو يقرّ مع ذلك بطريق ثانية، «بالطرق الدستورية والشرعية»، مثالها الهند : فالصراع لا يعني السلاح دائما.
```

**m7** — « parce que le livre le dit » n'est pas une raison.
`cours.md`, notion 4, exemple, étape 2. Remplacer :
```
الهند من الصنف الليبرالي، **لأنّ** الكتاب يمثّل به.
```
par :
```
يضع الكتاب حركة الهند في الصنف الليبرالي، **لأنّ** مقوّمات هذا الصنف من الفكر الليبرالي الغربي.
```

**m8** — on ne sait pas qui sont les réfugiés ; Commonwealth omis ; Ceylan daté de 1947 sur la carte p. 206 (p. 204, 212).
`cours.md`, notion 5, § الهند. Remplacer :
```
وتنقّل لاجئون بالملايين (في الغرب 6 و3 ملايين، وفي الشرق مليونان ومليون، حسب خريطة 1947)، وصارت كشمير محلّ نزاع. واستقلّت سيلان وبرمانيا سنة 1948.
```
par :
```
وتنقّل لاجئون بالملايين حسب خريطة 1947 : هندوس نحو الهند (6 في الغرب و2 في الشرق)، ومسلمون نحو باكستان (3 في الغرب و1 في الشرق). وصارت كشمير محلّ نزاع. والدولتان عضوان في الكومونولث. واستقلّت برمانيا سنة 1948، وكذلك سيلان حسب الخلاصة (1947 في الخريطة).
```

**m9** — « الإتحاد » mal orthographié ; la définition de « الميز العنصري » dit qui, pas quoi (la première moitié est une aide de rédaction, le manuel ne définit pas le terme).
`cours.md`, notion 6, définitions. Remplacer :
```
**الإتحاد الفرنسي** إطار
```
par :
```
**الاتحاد الفرنسي** إطار
```

`cours.md`, notion 6, définitions. Remplacer :
```
سياسة تمسّكت بها أقلّية بيضاء في جنوب إفريقيا وروديسيا الجنوبية.
```
par :
```
التفرقة بين الناس حسب العرق ؛ تمسّكت به جنوب إفريقيا وروديسيا الجنوبية، حيث توجد أقلّيات هامّة من البيض.
```

**m10** — « يفضح » est un jugement ; le manuel écrit « بيّنت » (p. 208).
`cours.md`, notion 7, ::: retenir. Remplacer :
```
انتصار يفضح تراجع القوى القديمة.
```
par :
```
انتصار يبيّن تراجع القوى التقليدية.
```

**m11** — « ليسا كتلة ثالثة » appliqué à une revendication n'a pas de sens.
`cours.md`, notion 8, ::: retenir. Remplacer :
```
بلغراد 1961 حركة، والجزائر 1973 مطلب اقتصادي جديد ؛ ليسا كتلة ثالثة.
```
par :
```
بلغراد 1961 : ميلاد حركة ترفض أن تكون كتلة ؛ الجزائر 1973 : مطلب نظام اقتصادي جديد.
```

**m12** — ordre des dates inversé (1963 avant 1962), Tunisie et Maroc absents.
`resume.md`, puce « إفريقيا ». Remplacer :
```
غانا (1957)، غينيا (1958)، موجة 1960، كينيا (1963)، الجزائر (1962)،
```
par :
```
تونس والمغرب (1956)، غانا (1957)، غينيا (1958)، موجة 1960، الجزائر (1962)، كينيا (1963)،
```

**m13** —
**quiz.json Q3** : rejoue le tableau de la notion 4 (« بأيّ بلد يمثّل لها »). Suppose M5 d, qui enseigne ce passage (p. 203). Remplacer la question entière par :
> جاء في بيان ندوة مانشستر الإفريقية (1945) : «نُدين احتكار رأس المال والسّلطة... ونرحّب بالديمقراطية الاقتصادية». ماذا يضيف ذلك إلى المطالبة بالاستقلال؟

- a (clé) : مطلبا اقتصاديا يكمّل السياسي
- b : تخلّيا عن المطلب السياسي كلّه (`hist.donnees.lecture-erronee`)
- c : قبولا بالبقاء تحت الاستعمار (`hist.donnees.lecture-erronee`)
- d : دعوة إلى حلف مع الدول الغنية (`hist.document.hors-document`)

> البيان يطلب الحكم الذاتي والاستقلال، ويدين مع ذلك احتكار رأس المال والسلطة : مطلب اقتصادي ينضاف إلى السياسي ولا يعوّضه.

**m14** — le distracteur 2.3 n'est pas expliqué.
- 04-defi.json Q2, explication :
```
حسابنا : البقيّة 30% من البشرية و70% من الدخل. إذا كان متوسط العالم 1، فمتوسط الفرد في البقيّة 70/30 = 2.33 وفي العالم النامي 30/70 = 0.43، والنسبة بينهما 5.4. أمّا 3/7 فنسبة حصّتي الدخل، و2.3 مقارنة بمتوسط العالم لا بالعالم النامي.
```
