# Audit — 09-harb-barida (H09, manuel 207422P00 p. 152-175)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 7 MAJOR, 16 MINOR. 30/30 clés retrouvées à l'aveugle, une seule réponse défendable partout.
Pages relues à l'image : 152 à 174. Page 159 abîmée : le texte sur Cuba (doc. 4) et les consignes n'y sont pas visibles, je m'appuie là sur la fiche, qui les dit relus à l'image après récupération.
Figures rendues : 2, rien ne déborde. Cours rendu à 390 px : 5 tableaux entiers, aucun `|`, `**` ou `:::` visible. `content:check`, `figures:check` : 0 erreur ; `qa:strict` : rien sur ce chapitre.
Les remplacements du cours (M1 à M5) ont été appliqués sur une copie hors dépôt : ils s'insèrent, les tableaux se rendent, 60 lignes au plus par notion (avec MINOR 1 pour la notion 2).

## Les vérifications demandées

- **Décisions américaines, « ستارت 1 » : l'écart est justifié, mais il n'est pas dit.** Le manuel cite le refus du Congrès en premier (p. 171), puis fait signer le même traité en décembre 1987 (p. 165, 172, 174). Le cours l'omet sans un mot, et ne
  nomme jamais « ستارت 1 », que la consigne 3 (p. 165) demande de comparer à « سالت 1 » (M1).
- **Allemagne de l'Est hors du tableau : exclusion annoncée, mais sans la raison.** Le manuel dit mars 1990 dans le texte (p. 164) et février sur la carte (p. 173). Mieux vaut la ligne avec les deux dates (M5 h).
- **Plan Marshall : tout est exact.** 653+628+546+266+242+140+90+285 = 2850 ; 9624 + 2850 = 12474 ; 11296/12474 = 90.56, soit 90.6 % ; dons 11296 recomptés ; barres proportionnelles au dixième. Le total britannique 3166 est cohérent avec un prêt de 336,
  et la colonne des prêts ne fait 1178 qu'avec 336 : 366 est bien une coquille, à juste titre jamais citée. Deux réserves : la barre grise et l'écart 13 milliards / 12474 millions (MINOR 1, 2).
- **Consignes et « نقاط منهجية » : pas toutes servies** (M5). La méthode de la caricature est au cours, mais un seul des deux dessins est expliqué.
- **Tableaux et SVG : justes et lisibles.** Ordre de la frise vérifié au mois. Il y manque tout événement de III-2 (MINOR 3).
- **Sujet sensible : tenu dans l'ensemble.** « إمبراطورية الشرّ », « الامبريالية الأمريكية », « الشمولية », « إفلاس النظام الشيوعي » sont attribués ; noms exacts. Deux déséquilibres : une seule caricature, la soviétique ; le mur vu par Kennedy seul (M5 b, e).
- **Doublons avec 01-08 : aucune question en double.** Yalta est aussi dans 01-pratique du chapitre 05, mais pour citer deux décisions ; ici on confronte l'accord aux faits.

## MAJOR

**M1 — « ستارت 1 » écarté en silence (règles 20, 25, 28).**

(a) Notion 7 : première puce de la liste « ومن القرارات الأمريكية : » (p. 171, 165, 172) :
```
- ذكر الكتاب (ص 171) رفض الكونغرس التوقيع على «ستارت 1» لتخفيف الأسلحة النووية، لكنّه يؤرّخ توقيعها بديسمبر 1987 (ص 165 و172) : لا تبن حجّة على هذا المعطى.
```
(b) Notion 8, puce « سحب «س س 20» والتوقيع… » : remplacer jusqu'à « وتشمل » par :
```
سحب «س س 20» والتوقيع (ديسمبر 1987) على اتفاقية يسمّيها الكتاب «ستارت 1»، وهي **لتخفيض** الأسلحة الاستراتيجية، وتشمل
```
La suite (« سحب «برشينغ 2» أيضا، بينما كانت «سالت 1» للحدّ منها ») ne change pas.

(c) `resume.md`, puce « الانهيار » : après « غوربتشوف (1985) » ajouter « ، «ستارت 1» (1987) ».

**M2 — notion 1 : la cause de la rupture n'est pas dite (règle 5).** Le manuel écrit « حلّت القطيعة بين العملاقين لمّا تبنّى ترومان… سياسة الاحتواء », et fait de Jdanov une réponse (p. 166). Sous « القطيعة », le cours ne parle que de Churchill.
L'explication de 01-pratique Q1 s'appuie pourtant sur ce lien. Remplacer « وعدّ ذلك خرقا لمقرّرات يالطا. » par :
```
وعدّ ذلك خرقا لمقرّرات يالطا. ثم تبنّى ترومان سياسة الاحتواء **فحلّت القطيعة** بين العملاقين، وردّ السوفيات بنظرية جدانوف التي تعلن انقسام العالم إلى كتلتين.
```

**M3 — notion 4, `::: retenir` : causes postérieures à leur effet (règle 24).** « شروخ داخل المعسكرين… : فتعايش سلمي منذ منتصف الخمسينات » : ces fissures datent de 1962 et 1966. Le manuel les range parmi « الدوافع الأخرى » (p. 169), sans dater de 1955 leur effet.
Texte du `::: retenir` :
```
دعوة سوفياتية بعد وفاة ستالين، دافعها الأساسي الخوف من النووي، ثم دعّمتها شروخ المعسكرين وكلفة السباق.
```
Et après la dernière puce des mobiles :
```
انتبه إلى التواريخ (ملاحظة منّا) : انشقاق الصين (1962) وانسحاب فرنسا (1966) لاحقان لخطاب 1956، فهما يدعّمان التعايش ولا يفسّران انطلاقه.
```

**M4 — classement du manuel défait sans le dire (règle 17).** Le manuel range l'Afghanistan (د) et les missiles (ه) sous « 2 - الحروب الطرفية » (p. 171). Le cours en fait une rubrique « III ـ عودة التوتّر », absente du plan, et conclut
que les conflits périphériques n'ont pas mis fin à la détente. Garder la notion à part, en le disant. Notion 7, après l'ancrage :
```
يصنّف الكتاب غزو أفغانستان وأزمة الصواريخ مع الحروب الطرفية (III ـ 2). أفردناهما هنا لأنّهما أعادا التوتّر بين العملاقين.
```
Notion 6, `::: retenir` : « نزاعات طرفية لم تنه الانفراج، بخلاف غزو أفغانستان. »

**M5 — consignes du manuel sans réponse, ou à moitié (règles 20, 25, 28).**

(a) **Objectifs, moyens, acteurs** (p. 157, consignes 1-2 ; tableau p. 173). Le cours conseille de comparer « أطرافها وأهدافها ووسائلها », mais son tableau n'a ni acteurs ni objectifs. Notion 2, deux lignes en tête du tableau :
```
| الأطراف | الولايات المتحدة وحلفاؤها، ومنهم جلّ بلدان أوروبا الغربية | الاتحاد السوفياتي وبلدان أوروبا الشرقية الاشتراكية، دون يوغسلافيا |
| الأهداف | احتواء التوسّع السوفياتي ومنع انتشار الشيوعية | مواجهة «الامبريالية الأمريكية» والدفاع عن الماركسية ـ اللينينية |
```
et à la place de « قدّمت الولايات المتحدة حوالي 13 مليار دولار،  … » (p. 156, 167) :
```
**وسائل الاحتواء** المساعدة الاقتصادية والأحلاف. فتجسيما له قدّمت الولايات المتحدة حوالي 13 مليار دولار، إيمانا بأنّ الرخاء يستبعد خطر المدّ الشيوعي. وينتظر منه كينان أثرين : مقاومة التوسّع السوفياتي، وتخلّي الشيوعيين عن استراتيجيتهم التوسعية تحت الضغط الغربي.
```

(b) **Les deux caricatures** (p. 157, consigne 3). Remplacer l'exemple de la notion 2 :
```
::: exemple كيف نشرح رسمي الكتاب الكاريكاتوريين (ص 157) ؟

1. **التقديم :** رسمان من معسكرين متقابلين، أحدهما بعنوان فرنسي والآخر بكتابة روسية. لا يذكر الكتاب صاحبيهما ولا المصدر ولا التاريخ، **لذلك** نصرّح بهذا النقص.
2. **الشرح :** في الأوّل «ستالين بعد إصابة عدد من البلدان يستعدّ لطعن فرنسا» : الخناجر المغروزة في أسماء البلدان ترمز إلى السيطرة عليها. وفي الثاني «مارشال بأجنحة من الدولارات يطرد ملاك السلام من الجنّة» : الدولارات ترمز إلى المال، والملاك إلى السلم.
3. **النقد والخاتمة :** كلّ رسم يصوّر الخصم خطرا، **لأنّه** يعبّر عن موقف طرف. وقيمتهما أنّهما يكشفان البعد الإيديولوجي للصراع.

:::
```

(c) **Racines de la guerre de Corée** (p. 159, consigne 2 ; p. 168). Remplacer la première phrase de « كوريا : » (jusqu'à « (1948 و1949). ») :
```
**كوريا :** كانت مستعمرة يابانية منذ 1910. احتلّ الجيش الأحمر شمالها والأمريكي جنوبها، ثم انسحبا (1948 و1949) تاركين نظاما شيوعيا بزعامة كيم إيل سونغ في الشمال ونظاما مواليا لواشنطن في الجنوب. واجتاح الشمال الجنوب لتوحيد البلاد تحت الراية الشيوعية.
```

(d) **Effet de la crise de Cuba** (p. 159, consignes 3-4 ; p. 168) : le lien vers la coexistence, charnière de la partie II, manque. À la fin du paragraphe « كوبا : », ajouter :
```
وأقنعت العملاقين باستحالة المواجهة بينهما وضرورة القبول بالتعايش السلمي.
```

(e) **Le mur vu des deux côtés** (p. 158, doc. 2). Remplacer la phrase sur Kennedy :
```
**الجدار، موقفان :** برّرته ألمانيا الشرقية في مرسوم 12 أوت 1961 بـ«وضع حدّ للأنشطة المعادية»، وقال كيندي ببرلين (جوان 1963) إنّه دليل على «إفلاس النظام الشيوعي». أمّا الكتاب فيذكر أنّه شُيّد لمنع الهجرة.
```

(f) **Suites de la guerre d'Afghanistan** (p. 163, consigne 4). Notion 7, après « ودعمت واشنطن المجاهدين عسكريا. » :
```
وتكبّد السوفيات 13000 قتيل و50000 جريح، وانسحبوا سنة 1989.
```

(g) **Programme de Gorbatchev** (p. 165, consigne 4, doc. 7) : réduit à « أقلّ مركزية وتشجيع المبادرة ». Remplacer le paragraphe « برنامجه » (les trois puces restent) :
```
**برنامجه، حسب كتابه «البريسترويكا» (1987) :** اقتصاديا، كسر الجمود والتخلّي عن أساليب الأمر الإدارية وتشجيع المبادرة ؛ سياسيا، تطوير الديمقراطية والشفافية والنقد الذاتي ؛ اجتماعيا، أولوية التنمية (العيش والشغل والترفيه والصحّة) ؛ خارجيا، لا يمكن أن تكون الحرب النووية وسيلة لتحقيق أيّ هدف.

**ومن مظاهر عودته إلى الانفراج :**
```

(h) **Pologne, Hongrie, mur de Berlin et bloc de l'Est** (p. 164-165, consignes 1-2 ; p. 173, consigne 2). Le cours tait les revendications de « تضامن », le sens symbolique de la chute et Husák, que 02-boss Q6 cite. Un seul tableau remplace les quatre puces et le tableau des élections :
```
**انهيار أنظمة الشرق :** فقد جدار برلين معناه بهجرة الآلاف عبر المجر والنمسا. وقد كان رمزا للقطبية الثنائية، فآذن سقوطه بتوحيد ألمانيا، وهبّت رياح التغيير على بقيّة البلدان.

| البلد | كيف أزيح الشيوعيون | أوّل انتخابات حرّة |
| --- | --- | --- |
| بولونيا | «تضامن» بزعامة لاش فاليزا (1980) تطالب بانتخابات حرّة، ثم انقلاب يروجلسكي (1981)، ثم فاليزا رئيسا (1990) | جوان 1989 |
| المجر | إزاحة كدار (1988)، ثم التعدّدية وفتح الحدود مع النمسا (1989)، وحلّ الحزب نفسه | مارس 1990 |
| ألمانيا الشرقية | مظاهرات خريف 1989، انسحاب هونيكار، سقوط الجدار (9 نوفمبر 1989)، ثم التوحيد (3 أكتوبر 1990) | مارس 1990 في نصّ الكتاب (ص 164)، وفيفري في خريطته (ص 173) |
| بلغاريا | إزاحة جيفكوف (10 نوفمبر 1989) | جوان 1990 |
| تشيكسلوفاكيا | المظاهرات تزيح هوساك (ديسمبر 1989)، ووصول المعارض هافل إلى السلطة | جوان 1990 |
| رومانيا | تعاطف الجيش مع الجماهير، وإعدام شاوسيسكو (25 ديسمبر 1989) | ماي 1990 |
| ألبانيا | لا يفصّله الكتاب | مارس 1991 |
```

**M6 — quatre questions du boss classées d3 sont des rappels ou une lecture directe (règle 9).** Les lettres de clé ne changent pas.

(a) **02-boss Q1** : il suffit de lire 128 > 12. Remplacer par (p. 156) :
> حسب جدول الكتاب لمساعدات مارشال (1948-1952، مليون دولار، قروض / جملة): فرنسا 191 / 2629 ؛ إيرلندا 128 / 140. يقول تلميذ: «قروض فرنسا أكبر، فهي إذن أكثر اعتمادا على القروض من إيرلندا». أيّ ردّ صحيح؟

- a : صحيح، فالقروض 92.7 % من مساعدة فرنسا و8.6 % لإيرلندا (`hist.donnees.lecture-erronee`)
- b (clé) : خطأ، فالقروض 7.3 % من مساعدة فرنسا و91.4 % لإيرلندا
- c : صحيح، فقروض فرنسا 191 مليونا وقروض إيرلندا 128 مليونا فقط (`hist.donnees.part-prise-pour-volume`)
- d : خطأ، فقروض إيرلندا بالدولار تفوق قروض فرنسا (`hist.donnees.lecture-erronee`)

> حسب حسابنا 191 من 2629 هي 7.3 %، و128 من 140 هي 91.4 %. الاعتماد على القروض يقاس بحصّتها من الجملة لا بحجمها. أمّا 92.7 % و8.6 % فحصّتا الهبات.

(b) **02-boss Q2** : le cours écrit la réponse (« حدود سياسة الاحتواء إذ صمد نظام كاسترو »). Remplacer par (p. 159, doc. 4) :
> حسب الكتاب، اعتبر خروتشوف نهاية أزمة كوبا انتصارا مع أنّه فكّك صواريخه. أيّ قراءة تفسّر قوله؟

- a : أبقى جزءا من صواريخه في كوبا بعد الاتفاق (`hist.document.hors-document`)
- b : أجبر واشنطن على رفع الحصار قبل أيّ تنازل منه (`hist.chrono.succession-inversee`)
- c : ردّ على الأزمة بعدها ببناء جدار برلين (`hist.chrono.succession-inversee`)
- d (clé) : أنقذ نظاما حليفا مقابل التخلّي عن الصواريخ

> تعهّدت واشنطن بعدم مهاجمة الجزيرة فبقي نظام كاسترو : هذا ما يمكن أن يعدّه خروتشوف مكسبا. لكنّ الصواريخ سُحبت، والحصار رُفع مقابل ذلك، والجدار شُيّد قبل الأزمة سنة 1961.

(c) **02-boss Q3** : rejoue le `::: piege` de la notion 1. Remplacer par (p. 155, doc. 5) :
> يعتمد جدانوف على «المقاومين في حركات التحرير الوطني بالبلدان المستعمرة»، ويجعل في الكتلة المقابلة «كل البلدان المالكة لمستعمرات». أيّ غاية تخدمها هذه القسمة؟

- a (clé) : كسب الشعوب المستعمرة إلى صفّ موسكو
- b : دعوة هذه الشعوب إلى الحياد بين الكتلتين (`hist.notions.notions-voisines-confondues`)
- c : إقناع فرنسا وأنقلترا بدخول الكومنفورم (`hist.acteurs.camps-confondus`)
- d : تبرير تدخّل حلف فرصوفيا في براغ سنة 1968 (`hist.chrono.phases-confondues`)

> يقدّم التقرير موسكو حليفة للمستعمرات ضدّ مالكيها، وهذا من التسابق في كسب الأنصار. وهو لا يترك مكانا للحياد لأنّه يقسم العالم إلى كتلتين، وفرنسا وأنقلترا في الكتلة المقابلة، ونصّه من سنة 1947.

(d) **02-boss Q4** : rejoue le `::: piege` de la notion 6. Remplacer par (p. 162, 170-171 ; sert la consigne 2, p. 163) :
> بعد الانسحاب الأمريكي توحّدت فيتنام تحت الراية الشيوعية (1975)، وانتصبت أنظمة شيوعية في اللاوس وكمبوديا. بم تقيّم سياسة الاحتواء في هذه المنطقة؟

- a : بلغت هدفها، لأنّ الانفراج بين العملاقين تواصل (`hist.causalite.facteur-mal-rattache`)
- b : لم تطبّق فيها، فهي سياسة خاصّة بأوروبا وحدها (`hist.notions.generalisation-abusive`)
- c (clé) : أخفقت، لأنّ الشيوعية توسّعت بدل أن تتوقّف
- d : أخفقت، لأنّ السوفيات دخلوا الحرب بجيوشهم (`hist.document.hors-document`)

> يهدف الاحتواء إلى منع انتشار الشيوعية، فمقياسه ما آلت إليه المنطقة لا استمرار الانفراج. وقد امتدّ إلى آسيا منذ الحرب الكورية. أمّا السوفيات فدعموا فيتنام الشمالية، ولم يذكر الكتاب دخول جيوشهم.

**M7 — 04-defi Q4 : l'explication affirme un fait que le manuel ne donne pas.** « البقية مشتركة بين السياستين » vaut pour les options a (doc. 7 أ, p. 165, absent du cours : M5 g) et b, pas pour d : aucune page ne prête à Gorbatchev un appel à la coopération économique avec l'Ouest.
Option d : « توقيع إعلان هلسنكي حول الأمن والتعاون بأوروبا سنة 1975 » (`hist.chrono.phases-confondues`). Explication :
> رفض القوّة داخل الكتلة نفسها يخالف نظرية بريجنيف، ولم يشمله تعايش خروتشوف بين العملاقين. نبذ الحرب النووية والعلاقات السلمية مشتركان بين السياستين، وإعلان هلسنكي سابق لوصول غوربتشوف إلى السلطة.

## MINOR

1. **Graphique Marshall, barre grise.** Un agrégat de huit lignes à côté de cinq pays se lit comme un troisième bénéficiaire (règle 34). Supprimer la dernière ligne `<rect … 2850 …>`, mettre `viewBox="0 0 340 196"`, et remplacer « بريطانيا وفرنسا في الصدارة، و«بقيّة الجدول» مجموع باقي المستفيدين (الجمع منّا). » par :
   > بريطانيا وفرنسا في الصدارة. وتوزّعت 2850 مليونا على بقيّة المستفيدين (الجمع منّا).
2. **13 milliards et 12474 millions** (p. 167, 156) : l'élève voit deux totaux. Après « 12474 مليون دولار » ajouter « (ويقرّبها نصّ الكتاب إلى حوالي 13 مليارا) ».
3. **Frise : rien sur III-2.** Ajouter `08/1968` entre 1962 et 05/1972 : `<circle cx="236" cy="364" r="5"/>`, `<text x="292" y="369">08/1968</text>`, `<text x="112" y="369">إنهاء «ربيع براغ»</text>` ; décaler de 34 tout ce qui suit, axe `V602`, `viewBox="0 0 340 624"`.
4. **Dates du manuel contradictoires, tues à l'élève qui a le livre ouvert.** Fin de la notion 1, après le tableau (p. 154, 155, 166) :
   > انتبه : يؤرّخ الكتاب خطاب تشرشل بمارس 1947 في الوثيقة (ص 154) وبـ5 مارس 1946 في الخلاصة، ونعتمد 1946. ويؤرّخ خطاب ترومان بـ11 مارس 1945 (ص 155)، أي قبل نهاية الحرب، فلا تستشهد بهذا التاريخ.

   Notion 5, « زيارة نيكسون للصين » → « زيارة نيكسون للصين بعد اعتراف واشنطن بها (فيفري 1972) » (p. 160, 174 ; la p. 170 imprime 1971). 01-pratique Q5 cite cette reconnaissance, absente du cours.
5. **Origine du terme « الحرب الباردة »** : le manuel seul la donne (p. 156). « استعمل المصطلح أوّل مرّة » → « حسب الكتاب، استعمل المصطلح أوّل مرّة ».
6. **Yalta et la réalité** (p. 155, consigne 2) : après le paragraphe « في يالطا », ajouter (p. 154, doc. 2) :
   > لكنّ خريطة الكتاب تبيّن أنّ البلدان التي حرّرها الجيش الأحمر عرفت حكومات شيوعية (1945-1946) أو ائتلافات تضمّ الشيوعيين (1945).
7. **Notion 1, `::: piege`** : Truman ne parle pas de démocratie dans l'extrait, mais de « مؤسسات حرّة » (p. 155). « وكلّ منهما ينسب الديمقراطية إلى صفّه » → « ترومان ينسب الحرية إلى صفّه، وجدانوف ينسب إليه الديمقراطية ».
8. **Nom de l'organisation** (p. 167) : « منظمة التعاون الاقتصادي الأوروبية » → « المنظمة الأوروبية للتعاون الاقتصادي », comme dans quiz Q2.
9. **Notion 3, exemple** (p. 158, 168) : « دون موافقة السوفيات » → « دون استشارة السوفيات » ; « فصار الانقسام مؤسَّسا » (mot ajouté) → « فتعمّق انقسام أوروبا إلى كتلتين ».
10. **Notion 5, traité de 1963 jamais enseigné** : 03-revision Q3 en fait un distracteur et l'explique (règle 33). Ligne « التسلّح » : la commencer par « منع التجارب النووية في الجوّ وتحت البحر (أوت 1963)، ثم » (p. 161, 170).
11. **Notion 6, Vietnam** : le bombardement du Nord est au manuel (p. 162, 170) et manque. Après « قرابة 500000 » ajouter « وقصفت فيتنام الشمالية ». Plus bas, « **لأنّها** كانت تحت وقع » → « **لأنّ** واشنطن كانت تحت وقع » (pronom ambigu).
12. **Notion 7** : l'exemple répète le paragraphe qui le précède, sans pas de plus. Étape 3 → « رأى الكتاب في ذلك تذكيرا بالأزمات الكبرى، **لأنّ** خطر الحرب النووية عاد إلى الواجهة. » `::: retenir` : « عقوبات » n'est pas au manuel → « إيقاف الحبوب ».
13. **quiz Q5** : la clé est la seule nuancée (« عموما »), les trois autres sont absolues ; « وحدها دون غيرها » est un remplissage. Options :
    - a : « لأنّ العملاقين اتّفقا على عدم مساندة أطرافها » (`hist.document.hors-document`)
    - c : « لأنّها انتهت عموما بمفاوضات سريعة بين أطرافها » (`hist.notions.generalisation-abusive`)
    - d : « لأنّها سبقت في معظمها بداية مرحلة الانفراج بين العملاقين » (`hist.chrono.phases-confondues`)

    > جرت على أطراف مناطق النفوذ. ومع ذلك ساند العملاقان أطرافا فيها، وطالت حرب فيتنام عشر سنوات، وجدّت هذه النزاعات خلال الانفراج لا قبله.
14. **quiz Q3, citation** : le manuel porte « أنّنا لم نشعر » (p. 158), l'énoncé « إنّنا ». Ouvrir les guillemets plus loin :
    > قال كيندي ببرلين سنة 1963 عن بلاده : «لم نشعر أبدا بالحاجة إلى بناء جدار لمنع شعبنا من الفرار». بماذا يطعن في النظام الشيوعي؟
15. **03-revision Q5** : la suite est donnée dans l'ordre par le cours. Remplacer par (p. 164, 173 ; clé c inchangée) :
    > حسب خريطة الكتاب، نظّمت بولونيا أوّل انتخابات حرّة في جوان 1989، والمجر في مارس 1990، ورومانيا في ماي 1990. وسقط جدار برلين في 9 نوفمبر 1989. أيّ استنتاج صحيح؟

    - a : نظّمت البلدان الثلاثة انتخاباتها بعد سقوط الجدار (`hist.chrono.succession-inversee`)
    - b : نظّمت رومانيا انتخاباتها الحرّة قبل المجر بشهرين (`hist.chrono.succession-inversee`)
    - c (clé) : سبقت بولونيا سقوط الجدار إلى الانتخابات الحرّة
    - d : سبقت المجر سقوط الجدار إلى الانتخابات الحرّة (`hist.donnees.lecture-erronee`)

    > جوان 1989 سابق لنوفمبر 1989، فالتصدّع بدأ قبل الجدار. أمّا المجر ففتحت حدودها سنة 1989، لكنّ انتخاباتها جاءت في مارس 1990، قبل رومانيا بشهرين.
16. **03-revision Q6, explication** : « والثاني… والثالث » cite un rang. Remplacer par :
    > هذا التخطيط يمتدّ من البداية إلى 1991. أمّا تخطيط الأبعاد والفضاء فيقتصر على مجالات التنافس، وتخطيط كوبا يقف في الستينات، وتخطيط المستعمرات موضوعه التحرّر لا علاقة العملاقين.

Remarque de forme : un élève fictif (« يقول تلميذ », « استنتج تلميذ ») porte 7 énoncés sur 30, dont 4 des 6 du défi. M6 en retire 2. Ne pas en ajouter.

## Erreurs du manuel et de la fiche (parts/H09.md)

Aucune erreur de transcription sur les données reprises. À signaler :
- la « Synthèse » dit que les textes 4 et 5 (p. 155) « se disent chacun démocratiques » : faux pour l'extrait de Truman (MINOR 7) ;
- la fiche présente la caricature de Marshall comme soviétique ; le manuel n'imprime que la légende arabe, sur un dessin en russe ;
- hors source, pour la session : le traité de décembre 1987 sur les « س س 20 » et « برشينغ 2 » est connu sous le nom de traité FNI, et START 1 date de 1991. Le manuel les confond ; d'où « يسمّيها الكتاب » en M1 b.

## Règles 1 à 35

| Règle | État |
|---|---|
| 1. Plan du manuel | respectée en tête ; M4 |
| 2. Termes du manuel | MINOR 7, 8, 9, 12 |
| 3. Aide de méthode signée | respectée (« منّا ») |
| 4. Causes établies | M2 |
| 5. Tout fait testé enseigné | M2, M5 h (Husák), M7, MINOR 4 |
| 6. Pas de vocabulaire du patron | respectée |
| 7. Piège ou exemple non rejoué | M6 c, d |
| 8. Périmètre, 60 lignes | respectée ; tenir compte de MINOR 1 après M5 |
| 9. Défi honnête | M6 |
| 10. Même contenu deux fois au plus | respectée |
| 11. Schéma fidèle, période couverte | MINOR 3 |
| 12. Pas d'options synonymes | respectée |
| 13. Clé la plus longue 10-15 % | respectée (1/30) |
| 14. Pas de faux document | respectée |
| 15. Notions exigées | respectée |
| 16. Distracteurs non éliminables | MINOR 13 |
| 17. Classement du manuel | M4 |
| 18. Pourcentages | respectée |
| 19. Clé = sujet exact | respectée (03-revision Q6) |
| 20. Documents exigés | M1, M5 |
| 21. Série entière | M5 h |
| 22. Énoncé sans la clé | respectée |
| 23. Ordre mois par mois | respectée |
| 24. Cause antérieure à l'effet | M3 |
| 25. Consignes traitées | M5, MINOR 6 |
| 26. Titre d'exemple vrai | respectée |
| 27. Formes variées | remarque « يقول تلميذ » |
| 28. Programme point par point | M1, M5 g ; Helsinki respectée |
| 29. Citation coupée | respectée |
| 30. Qualificatif attribué | respectée ; M5 b, e |
| 31. Années utiles | respectée |
| 32. Figure commentée | respectée ; MINOR 1 |
| 33. Distracteur enseigné | M7, MINOR 10 |
| 34. Grandeurs de même nature | MINOR 1 |
| 35. Rapprochement signalé | respectée |

## Nombres contrôlés

- P. 154-157 : 11 février 1945, 1946 (Lippman), 22 septembre 1947, 13 lignes et 3 totaux du tableau Marshall. P. 158-159 : 1948-1949, 12 août 1961, 1910, 38°, juin 1950. P. 160-161 : 14 février 1956, 10 juin 1963, 12 décembre 1971, 26 mai 1972, 17 juillet 1975, 1er août 1975, articles 1, 2, 6, 7, 8.
- P. 162-165 : 1963-1973, avril 1975, décembre 1979, 1977, 100 milliards, 50 % en 15 ans, 9 novembre 1989, 3 octobre 1990, août 1991, 25 décembre 1991. P. 166-168 : 5 mars 1946, 1948, 13 milliards, avril 1949, 1952, 1955, mai 1955, 1er octobre 1949, 1950, mai et octobre 1949, juillet 1953, avril 1961.
- P. 169-172 : 5 mars 1953, 1962, mars 1966, octobre 1957, avril 1961, 1963, juillet 1968, décembre 1972, 500000, 50000, mars 1973, 1975, 1974, 1979, 1977-1981, 1981-1988, 1980, 1981, 1985, 1987, 1989, 1990. P. 173 : 7 dates d'élections.
- Bien évités : Suez, les légendes perdues (p. 159, 162), les ogives de la carte p. 163, le nombre d'États à Helsinki, la fin du régime du Nicaragua, l'année de la crise des missiles européens.

## Forme

Clé la plus longue 1/30 (02-boss Q4) ; après les remplacements, 0/30 (longueurs mesurées). Clé la plus courte 7/30. Lettres de clé : a 8, b 7, c 7, d 8, inchangées.
