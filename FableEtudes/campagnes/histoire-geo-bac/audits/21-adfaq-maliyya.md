# Audit — 21-adfaq-maliyya (G03, manuel 206422P01 p. 31-43 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 11 MAJOR, 9 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de voir clés, explications et cours.
Pages lues à l'image : tome 1, p. 31 à 43, plus p. 56, 61 et 74 ; tome 2, p. 165 et 313 à 317. Cartes des docs 4, 15, 16 et 17 agrandies, celles des docs 15, 16 et 17 mesurées. Aucune erreur de chiffre trouvée dans la fiche.
Chapitre livré : `content:check`, `qa:strict`, `figures:check` et `content:tranche` sans erreur (relancés). `controle.py` : clé la plus longue 4/25 (16 %), la plus courte 4/25 (16 %). Notions : 43 à 54 lignes.
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 1/26 (4 %), la plus courte 4/26 (15 %) ; notions de 43 à 55 lignes ; `build --check`, `qa --strict` et `check-figures` sans erreur ; figures et tableaux rendus de nouveau à 390 px, rien ne déborde. **`content:tranche` n'a pas été lancée sur la copie : à faire après application**, avec `prettier` sur les JSON.

Réponses à l'aveugle : quiz 1a 2c ; 3 l1-r3 l2-r4 l3-r1 l4-r2 ; 4b ; 5 b-d-a-c ; 6d. Pratique 1c ; 2 l1-r2 l2-r4 l3-r3 l4-r1 ; 3 a-b-e ; 4b 5d 6c. Boss 1a 2a 3c 4b 5c 6a. Révision 1a 2d ; 3 l1-r3 l2-r4 l3-r1 l4-r2 ; 4b 5c 6a. Défi 1a 2b 3d 4a 5a 6b.

## Les vérifications demandées

- **Chiffres, années, unités** : valeurs du cours, des 5 figures et des questions conformes à l'image, sauf périmètre de la dette (M1) et lignes omises (M1, M3).
- **Calculs refaits, justes** : 239 / 53 = 4.5 ; 46281 / 8893 = 5.2 ; 82000 / 24000 = 3.4 ; 29000 / 6045 = 4.8 ; 14.3 + 8.5 = 22.8 ; 103 / 5300 = 1.9 % ; 281 / 120 = 2.3 ; 60 / 25 = 2.4. Ne se vérifie pas : 90 % (M3).
- **Flèches d'aide** : deux cases sur douze à corriger (M5). **Phrase p. 43** : M2.
- **Données écartées** : à raison pour les questions ; mais filiales, unité du doc 4 et « deux tiers » doivent être expliqués à l'élève (M2, M3, M6).
- **Contradictions du manuel** : aucune dans une question ; dans `::: retenir` et le résumé, seul le périmètre de 581 est à corriger (M1).
- **Consignes** : p. 35, 1, 2 et 4 servies, 3 incomplète (M1) ; p. 37, servies, avec le doc 11 à compléter (M3) ; p. 39, 1 et 2 servies, 3 incomplète (M6).
- **Notions financières** : M4. **390 px** : 5 SVG et tableaux lisibles, aucun débordement ; échelles des 3 graphiques exactes.
- **Chapitre 19** : aucune question en double. Mondialisation : même définition. فكّ التقنين : ici le sens financier du doc 10, compatible avec le glossaire. Nord et Sud : m1. Le chapitre 20, en audit ailleurs, n'a pas été comparé.

**À ajouter aux « Anomalies » de `parts/G03.md`** : p. 41, 286 milliards « en 2001 » est la valeur de 2000 pour les pays du Sud dans G05 doc 12 (p. 61), et le doc 8 (443, 581) couvre aussi l'Europe centrale et orientale et la CEI ; doc 8, les prêts reculent de 148.5 à 86 entre 2003 et 2005 sous le titre « تنامي أدفاق القروض » ; p. 42, la part des fusions « plus de 90 % en 2005 » ne se vérifie pas (716 sur environ 1151 déduits de G14 doc 6 font 62 %, et 250 / 1141 = 21.9 % en 2009) ; p. 43, l'UE « نصف الصادر » et « ثلثي الوارد منها » s'opposent à G14 doc 6, p. 165 (2005 : 73.7 % et 57.7 %), et deux tiers du وارد mondial égaleraient la part de tout le Nord ; doc 15, l'ovale de 80 % correspond aux sorties (82 % des surfaces mesurées, contre 51 % des entrées) ; doc 11, seule la valeur 79000 (2009) est manifestement tronquée, car inférieure aux 82000 sociétés mères ; doc 17, États-Unis → Amérique latine et Royaume-Uni → Inde sont sous 500 millions de dollars ; p. 41, « إجمالي الديون التي سدّدتها » (5300) ne dit pas si les intérêts sont compris ; G05 (p. 71) donne 301 milliards d'aide en 2006, contre 103 en 2005 et 120 en 2009 ici ; نادي باريس détient « ثلث » de la dette p. 43 et 30 % au glossaire (p. 316).

## MAJOR

### M1 — Dette (cours l. 217-219, `::: retenir`, résumé ; manuel p. 34 et 41). (a) Le doc 8, visé par la consigne 3 p. 35, n'est pas dans le cours (règles 21, 31, 56) : 106 / 148.5 / 86 et 443 / 498 / 581 manquent, donc la baisse des prêts de 2005 aussi, alors que la partie s'appelle « تنامي أدفاق القروض ». (b) 581 est attribué au « الجنوب » seul : le doc 8 couvre aussi l'Europe centrale et orientale et la CEI (périmètre faux, règle 8). (c) 286 / 443 est dit sans contexte (règle 54) : la p. 61, doc 12, donne 286 pour les pays du Sud en **2000**.

`cours.md` — remplacer :
```
ومنها تنطلق أدفاق معاكسة نحو دائنيه. ارتفعت خدمة الدين إلى 581 مليار دولار سنة 2005، وبلغ مجموع ما سدّدته البلدان النامية 5300 مليار دولار بين 1980 و2004.
```
par :
```
ومنها تنطلق أدفاق معاكسة نحو دائنيه. وبلغ مجموع ما سدّدته البلدان النامية 5300 مليار دولار بين 1980 و2004.

| مليار دولار | 2001 | 2003 | 2005 |
| --- | --- | --- | --- |
| قروض الهياكل الدولية والبنوك الإقليمية | 106 | 148.5 | 86 |
| خدمة الدين المسدّدة للدائنين | 443 | 498 | 581 |

يخصّ هذا الجدول البلدان النامية وبلدان أوروبا الوسطى والشرقية ومجموعة البلدان المستقلّة معا. القروض ارتفعت ثم انخفضت، وخدمة الدين ارتفعت باستمرار. ولا نطرح سطرا من آخر : الأوّل لا يحسب قروض البنوك الخاصّة، والثاني يحسب السداد.
```

`cours.md` — remplacer :
```
خدمة الدين سنة 2001 هي 286 مليارا في النصّ و443 في الجدول.
```
par :
```
خدمة الدين سنة 2001 هي 286 مليارا في النصّ و443 في الجدول ؛ ودرس آخر من الكتاب (ص 61) يعطي 286 مليارا لبلدان الجنوب سنة 2000، فالأقرب أن نعتمد الجدول.
```

`cours.md` — remplacer :
```
خواصّ وهياكل دولية وإقليمية ونادي باريس تُقرض ؛ والجنوب يسدّد 581 مليار دولار خدمة دين (2005).
```
par :
```
خواصّ وهياكل دولية وإقليمية ونادي باريس تُقرض ؛ وخدمة الدين تعود إلى الدائنين : 581 مليار دولار سنة 2005 من البلدان النامية وبلدان الانتقال.
```

`resume.md` — remplacer :
```
خدمة الدين 581 مليار دولار (2005).
```
par :
```
خدمة الدين 581 مليار دولار (2005، البلدان النامية وبلدان الانتقال).
```

### M2 — Phrase de la p. 43 sur la triade : les « deux tiers » de l'UE sont écartés sans un mot à l'élève (règles 38, 54, 64), alors que « نصف الصادر » de la même phrase est enseigné. Image relue : « باستئثاره بنصف أدفاق الاستثمار الأجنبي المباشر الصادر في العالم وبثلثي الوارد منها ». Lu « du monde », l'UE égalerait tout le Nord (deux tiers du وارد, p. 42) et laisserait 0 aux États-Unis et au Japon. La p. 165, doc 6, donne pour 2005 : 73.7 % du صادر et 57.7 % du وارد ; « la moitié » n'est donc pas sûre non plus.

`cours.md` — remplacer :
```
وتتبادل بلدانه ثلثي الأدفاق الصادرة والواردة ؛ الاتحاد الأوروبي أوّلا (نصف الصادر في العالم، دون ذكر السنة)، ثم الولايات المتحدة ثم اليابان. ولا يستقطب
```
par :
```
وتتبادل بلدانه ثلثي الأدفاق الصادرة والواردة ؛ الاتحاد الأوروبي أوّلا، ثم الولايات المتحدة ثم اليابان. ولا يستقطب
```

`cours.md` — remplacer :
```
1.5% من الوارد (2004).
```
par :
```
1.5% من الوارد (2004).

**نسبتان لا تستقيمان في الكتاب :** يعطي النصّ (ص 43، دون ذكر السنة) الاتحاد الأوروبي نصف الصادر في العالم «وبثلثي الوارد منها». لو كان المقصود ثلثي الوارد في العالم، لساوى نصيب الشمال كلّه ولم يبق شيء للولايات المتحدة واليابان ؛ فالأرجح أنّه ثلثا الوارد على الثالوث. ويعطي درس الاتحاد الأوروبي (ص 165) أرقاما أخرى لسنة 2005 : 73.7% من الصادر و57.7% من الوارد. فاحفظ الترتيب لا النسبة.
```

### M3 — Doc 11 et part des fusions (notion II ; manuel p. 36 et 42). (a) Le cours dit n'avoir omis que la ligne des filiales ; la ligne des عائدات (120, 608, 644) manque aussi. (b) « قيمه المطبوعة تبدو مبتورة » est faux pour trois valeurs sur quatre : seule 79000 l'est ; l'élève doit voir les valeurs et la raison. (c) « plus de 90 % en 2005 » ne se vérifie pas : 716 rapporté au total mondial 2005 déduit de la p. 165 (664 / 57.7 % = 1151) donne 62 % ; pour 2009, 250 / 1141 = 21.9 %. Les deux tiers de 1990 tiennent (151 / 239 = 63 % ; 151 / 208 = 73 %).

`cours.md` — remplacer :
```
| رقم معاملات الفروع (مليار دولار) | 6045 | 17580 | 22171 | 29000 |
```
par :
```
| رقم معاملات الفروع (مليار دولار) | 6045 | 17580 | 22171 | 29000 |
| عائدات الشركات من استثمارها المباشر بالخارج (مليار دولار) | 120 | 608 | 644 | — |
```

`cours.md` — remplacer :
```
(رقم المعاملات : قيمة المبيعات في سنة. ولم ننقل سطر عدد الفروع لأنّ قيمه المطبوعة تبدو مبتورة.)
```
par :
```
(رقم المعاملات : قيمة المبيعات في سنة ؛ والعائدات : ما تجنيه الشركات من استثمارها. ولم ننقل سطر عدد الفروع : يطبع الكتاب 820000 (1990) و870000 (2002) و773019 (2005)، ثم 79000 سنة 2009، أي أقلّ من عدد الشركات الأمّ نفسها. فالرقم الأخير خطأ طباعة على الأرجح.)
```

`cours.md` — remplacer :
```
من الاستثمار المباشر ارتفعت من الثلثين (1990) إلى أكثر من 90% (2005).
```
par :
```
من الاستثمار المباشر ارتفعت من الثلثين (1990) إلى أكثر من 90% (2005) ؛ لكنّ الدرس لا يعطي أدفاق سنة 2005 للتحقّق من النسبة الثانية، وأرقامه لسنة 2009 (250 من 1141 مليارا واردة) لا تعطي سوى 21.9%.
```

### M4 — Vocabulaire financier (règles 15, 42, 68). Un élève de Lettres rencontre البورصة, الأوراق المالية, أصل الدين, الفائدة, سعر الصرف, إعادة الجدولة, الناتج الداخلي الخام sans explication. صناديق التقاعد et شركات توظيف المال, marqués d'un astérisque p. 41, définis p. 314, sont **interrogés** (quiz Q4, pratique Q4 et Q6) et jamais définis. La « définition » des pays en transition n'en est pas une ; celle du manuel est p. 74.

`cours.md` — remplacer :
```
وتنامي الأدفاق المالية، حسب الكتاب، أحد تجلّيات العولمة : يشمل كلّ بلدان العالم، لكنّه يظلّ متركّزا جغرافيا.
```
par :
```
وتنامي الأدفاق المالية، حسب الكتاب، أحد تجلّيات العولمة : يشمل كلّ بلدان العالم، لكنّه يظلّ متركّزا جغرافيا.

**كلمات مالية نحتاجها في الدرس :**

- **البورصة** (شرح منّا) : سوق تُباع فيها الأسهم والسندات وتُشترى. و**الأوراق المالية** : الأسهم والسندات معا.
- **أصل الدين** و**الفائدة** (شرح منّا) : المبلغ المقترض، وما يدفعه المقترض زيادة عليه. و**إعادة جدولة الدين** : اتّفاق مع الدائنين على آجال جديدة للتسديد.
- **نسبة الصرف** (مصطلحات الكتاب) : كمّية العملة (الدينار مثلا) اللازمة للحصول على وحدة من عملة أخرى (الدولار مثلا) ؛ تتغيّر من حين إلى آخر، وهو ما يستفيد منه المضاربون.
- **الناتج الداخلي الخام** (ص 56) : مؤشّر يقيس الثروة التي يحقّقها بلد خلال سنة.
```

`cours.md` — remplacer :
```
لتمويل مشاريعها ونفقاتها أو تغطية عجزها.
:::
```
par :
```
لتمويل مشاريعها ونفقاتها أو تغطية عجزها.

**شركات توظيف المال** (أو شركات الاستثمار) : توظّف أرصدتها من الأموال لاقتناء الأسهم والسندات. **صناديق التقاعد** : هياكل تجمع انخراطات النشيطين لتمويل تقاعدهم، وتوظّف هذه الأموال في الأسواق المالية لتحقيق مرابيح.
:::
```

`cours.md` — remplacer :
```
**البلدان في طور الانتقال الاقتصادي** : يذكر الكتاب أنّها سعت خلال التسعينات إلى اجتذاب الاستثمارات لإعادة هيكلة اقتصاداتها.
```
par :
```
**البلدان في طور الانتقال الاقتصادي** (ص 74) : تنتقل منذ بداية التسعينات من الاقتصاد الاشتراكي إلى اقتصاد السوق ؛ هي مجموعة البلدان المستقلّة (روسيا وأكرانيا...) وبلدان أوروبا الوسطى والشرقية غير الأعضاء في الاتحاد الأوروبي. وقد اجتذبت الاستثمارات خلال التسعينات لإعادة هيكلة اقتصاداتها.
```

`chapter.json` — remplacer :
```
المركز الوطني البيداغوجي 206422P01، ص 31-43 ؛ قائمة
```
par :
```
المركز الوطني البيداغوجي 206422P01، ص 31-43 (وللمقارنة والتعريفات ص 56 و61 و74 ؛ 206422P02، ص 165) ؛ قائمة
```

### M5 — Tableau des flèches d'aide (doc 17, p. 39) : la lecture de l'auteur surestime deux cases. Épaisseurs mesurées à 500 dpi, légende 1300 = 75 px, 500 = 28 px, 100 = 5 px : États-Unis → Égypte et RDC 28 à 35, → Moyen-Orient et Pakistan 26 à 30 ; France → RDC 35, → Côte d'Ivoire 22 ; Japon → Chine 57, → Indonésie 40, → Inde 34. Mais **Royaume-Uni → Inde 19 au plus** et **États-Unis → Amérique latine 18**, bien sous 500 : dessinés « غليظ », ils paraissent égaux à Japon → Chine. La légende (1300 / 500 / 100) n'est pas donnée, le Moyen-Orient est rangé en Asie et l'Europe du Sud-Est omise sans le dire (règles 63, 71). Reste incertain : la fin d'une flèche japonaise fine vers la Méditerranée ; la case Japon → Afrique garde le cercle vide.

`cours.md` — remplacer :
```
::: figure وجهات مساعدة كبار المانحين سنة 2003 : جدول رمزي مبسّط لأسهم خريطة الكتاب (غلظ السهم بقدر القيمة) ؛ قراءة منّا، والخانة الفارغة لا سهم ظاهرا فيها
```
par :
```
::: figure وجهات مساعدة كبار المانحين سنة 2003 : أغلظ سهم نحو كلّ قارّة على خريطة الكتاب، مقيسا بمفتاحها (قراءة منّا) ؛ الشرق الأوسط ضمن آسيا، والأسهم نحو جنوب شرق أوروبا غير مدرجة، والخانة الفارغة لا سهم ظاهرا فيها
```

`cours.md` — remplacer :
```
<circle cx="44" cy="52" r="11" fill="#0f6e56"/>
```
par :
```
<circle cx="44" cy="52" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="2.5"/>
```

`cours.md` — remplacer :
```
<circle cx="120" cy="90" r="11" fill="#0f6e56"/>
```
par :
```
<circle cx="120" cy="90" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="2.5"/>
```

`cours.md` — remplacer :
```
<circle cx="172" cy="204" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="2.5"/><text x="254" y="208" font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl">فيها سهم غليظ</text><text x="90" y="208" font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl">أسهم رقيقة فقط</text>
```
par :
```
<circle cx="126" cy="204" r="7" fill="#ffffff" stroke="#0f6e56" stroke-width="2.5"/><text x="226" y="208" font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl">نحو 500 مليون دولار أو أكثر</text><text x="66" y="208" font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl">أقلّ من ذلك بوضوح</text>
```

`cours.md` — remplacer :
```
فرنسا نحو إفريقيا أساسا، واليابان نحو آسيا، والأمريكية موزّعة على قارّات أكثر، والبريطانية نحو إفريقيا وجنوب آسيا ؛ ويرى الكتاب أنّها تطابق مجالات نفوذ المانحين.
```
par :
```
مفتاح الخريطة ثلاثة أسهم : 1300 و500 و100 مليون دولار. المساعدة الفرنسية تتّجه نحو إفريقيا أساسا. واليابانية نحو آسيا، وأغلظ أسهم الخريطة سهمها نحو الصين. والأمريكية موزّعة على قارّات أكثر، بأسهم غليظة نحو إفريقيا والشرق الأوسط. والبريطانية نحو إفريقيا وجنوب آسيا بأسهم أرقّ. ويرى الكتاب أنّ توزيع المساعدة يطابق مجالات نفوذ المانحين.
```

### M6 — Cartes des places financières (docs 4 et 16, p. 33 et 39). Consigne 3 p. 39 (« أقارن حجم الصفقات ») servie sans aucun ordre de grandeur ; la légende du doc 16 est en milliards : 13000, 4500, 1000, 500, 100. Diamètres mesurés : New York 136 px pour 140 à 13000 ; Tokyo 84 pour 82 à 4500 ; Londres 66, entre 42 (1000) et 82. Doc 4 : « مطبوعة خطأ » est affirmé sans la raison. « هنغ كنغ » et « هونغ كونغ » coexistent dans la même notion.

`cours.md` — remplacer :
```
(وحدة المفتاح مطبوعة خطأ، فلا ننقل قيمه.)
```
par :
```
(مفتاح هذه الخريطة «بالألف دولار»، ومفتاح خريطة 2004 بالمليار : فالأوّل خطأ طباعة على الأرجح، ولا ننقل قيمه.)
```

`cours.md` — remplacer :
```
- **2004 :** دائرة نيويورك الأكبر بوضوح، ثم طوكيو ولندن ؛ ودوائر أصغر في ساحات مثل هنغ كنغ وساو باولو وسنغفورة، ودائرة صغيرة جدّا بالقاهرة.
```
par :
```
- **2004 (بالمليار دولار، والقيم مقدّرة منّا بمقارنة الدوائر بالمفتاح) :** نيويورك الأكبر بوضوح، قرب دائرة 13000 ؛ ثم طوكيو، قرب دائرة 4500 ؛ ثم لندن، بين 1000 و4500. فصفقات نيويورك تفوق ضعف صفقات طوكيو. ودوائر أصغر في ساحات مثل هونغ كونغ وساو باولو وسنغفورة، ودائرة صغيرة جدّا بالقاهرة.
```

### M7 — Deux questions rejouent le cours. Quiz Q5 remet dans l'ordre la colonne « المدّة » du premier tableau, les mots « متوسّط » et « طويل » donnant la réponse, et reprend le moule que la règle 27 cite. Pratique Q1 reprend le graphique 1 et la phrase qui le commente. Questions remplacées en entier.

`quiz.json` Q5 — remplacer toute la question par :
```json
{
  "prompt": "منطقة تستثمر شركاتها بالخارج أكثر ممّا تستقطب من استثمارات أجنبية. أيّ منطقة تطابق هذا الوصف سنة 2005 حسب خريطة الكتاب؟",
  "options": [
    {
      "id": "a",
      "text": "أمريكا اللاتينية والكراييب",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "إفريقيا",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "أوروبا الغربية"
    },
    {
      "id": "d",
      "text": "بقية بلدان آسيا",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "c",
  "explanation": "«تستثمر أكثر ممّا تستقطب» تعني أنّ الصادر أكبر من الوارد، وهذه حال أوروبا الغربية. أمّا آسيا دون اليابان فتستقطب كثيرا، لكنّ واردها يفوق صادرها، مثل إفريقيا وأمريكا اللاتينية.",
  "difficulty": 1
}
```

`exercices/01-pratique.json` Q1 — remplacer toute la question par :
```json
{
  "prompt": "عائدات الشركات عبر القطرية من استثمارها المباشر بالخارج (مليار دولار): 120 سنة 1990، و608 سنة 2002، و644 سنة 2005. أيّ وصف يطابقها؟",
  "options": [
    {
      "id": "a",
      "text": "صعود بالنسق نفسه في الفترتين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "صعود إلى سنة 2002 ثم تراجع بعدها",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "صعود سريع، ثم صعود أبطأ بعد 2002"
    },
    {
      "id": "d",
      "text": "استقرار إلى سنة 2002 ثم صعود سريع",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "c",
  "explanation": "زادت العائدات 488 مليارا في 12 سنة، أي نحو 41 في السنة، ثم 36 مليارا في 3 سنوات، أي 12 في السنة. فالصعود تواصل دون تراجع، لكنّه صار أبطأ.",
  "difficulty": 1
}
```

### M8 — Boss Q1 : la clé dit « بدل أن تتموّل منها », que les auteurs ne disent pas (règles 60, 67), et le reste paraphrase la citation (règle 22) : ce n'est pas un d3. Question remplacée en entier.

`exercices/02-boss.json` Q1 — remplacer toute la question par :
```json
{
  "prompt": "يقول توسان وميليي (2006) في نصّ بالكتاب عن رقاع الخزينة الأمريكية: «البلدان النامية تسهم بهذه الشراءات في استمرار قوّة الولايات المتّحدة الأمريكيّة التي هي في حاجة ماسّة إلى الموارد الخارجيّة لتمويل عجز موازينها». أيّ قول يكذّبه هذا النصّ؟",
  "options": [
    {
      "id": "a",
      "text": "رؤوس الأموال تتّجه دائما من الشمال إلى الجنوب"
    },
    {
      "id": "b",
      "text": "الخزينة الأمريكية تقترض بإصدار سندات خاصّة بها",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "خدمة الدين تنقل أموالا من الجنوب إلى دائنيه",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "بعض البلدان النامية تملك احتياطيا من العملة الأجنبية",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "a",
  "explanation": "في النصّ أموال تخرج من بلدان نامية لتموّل عجز قوّة متقدّمة، فالاتّجاه ليس واحدا. واقتراض الخزينة الأمريكية يفترضه النصّ نفسه، وخدمة الدين دفق آخر من الجنوب لا يتناوله النصّ، وشراء الرقاع يحتاج إلى احتياطي من العملة.",
  "difficulty": 3
}
```

### M9 — Distracteurs absurdes (règle 16) : boss Q2 « الاستثمار المباشر اختفى سنة 2009 » ; défi Q5 « لا يستقطب أيّ شيء », contredit par l'énoncé, et « محسوبة مرّتين ». Remplacer les questions en entier.

`exercices/02-boss.json` Q2 — remplacer toute la question par :
```json
{
  "prompt": "قيمة إدماج وشراء الشركات (مليار دولار): 1141 سنة 2000، و297 سنة 2003، و716 سنة 2005، و250 سنة 2009. يقول تلميذ: «القيمة ترتفع كلّ سنة منذ 2000». ما أدقّ تصويب؟",
  "options": [
    {
      "id": "a",
      "text": "القيمة تتذبذب بقوّة ولم تعد إلى مستوى 2000 في هذه السنوات"
    },
    {
      "id": "b",
      "text": "القيمة تنخفض كلّ سنة دون انقطاع منذ بلغت ذروتها سنة 2000",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "القيمة انخفضت إلى سنة 2005 ثم عادت إلى الارتفاع سنة 2009",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "القيمة استقرّت بعد 2003 لأنّ الفارق بين السنوات صار محدودا",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "a",
  "explanation": "هبوط (297) ثم صعود (716) ثم هبوط (250): لا ارتفاع متواصل ولا انخفاض متواصل، ورقم 2000 هو الأعلى في هذه السلسلة. والفارق بين 2005 و2009 يبلغ 466 مليارا، فلا استقرار.",
  "difficulty": 3
}
```

`exercices/04-defi.json` Q5 — remplacer toute la question par :
```json
{
  "prompt": "يقول تلميذ: «الجنوب يستقطب ثلث الاستثمار المباشر الوارد، فهو يملك إذن نصيبا مماثلا من القدرة على الاستثمار في العالم». ما أقوى ردّ؟",
  "options": [
    {
      "id": "a",
      "text": "الوارد يقيس الجاذبية، أمّا القدرة فيقيسها الصادر ورصيده"
    },
    {
      "id": "b",
      "text": "الوارد قروض تسدّدها بلدان الجنوب، فهو يقيس مديونيتها فقط",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "الوارد دفق سنة واحدة، والقدرة يقيسها رصيد الوارد المتراكم",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "الوارد يقيس القدرة، لكنّ الثلث يشمل تحويلات المهاجرين",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "a",
  "explanation": "الاستقطاب لا يعني امتلاك شركات تستثمر خارجا: حصّة الجنوب من الصادر ومن رصيده محدودة، وللشمال 85% من الصادر (دون ذكر السنة). ورصيد الوارد يقيس هو أيضا الاستقطاب، لا القدرة على الاستثمار بالخارج.",
  "difficulty": 3
}
```

### M10 — Défi Q6 : rappel classé d4 (règles 9, 55) ; le cours dit mot pour mot que l'investissement direct transfère la technologie et ouvre les marchés, et l'opposition direct / indirect sert déjà au quiz Q1 et à la pratique Q4 (règle 10). Remplacée par une critique de thèse qui croise la définition de l'investissement direct et les fusions de 2000 (docs 2 et 12).

`exercices/04-defi.json` Q6 — remplacer toute la question par :
```json
{
  "prompt": "سنة 2000 بلغ الاستثمار المباشر الوارد في العالم 1309 مليارات دولار، وبلغت قيمة إدماج وشراء الشركات 1141 مليارا. يستنتج تلميذ من الرقم الأوّل: «بُعثت في العالم مصانع جديدة بقيمة 1309 مليارات». ما أقوى ردّ؟",
  "options": [
    {
      "id": "a",
      "text": "المبلغ دفق سنة، ولا تُقاس المصانع الجديدة إلا بالرصيد المتراكم",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "معظم المبلغ يقابله شراء شركات قائمة، لا بعث وحدات جديدة"
    },
    {
      "id": "c",
      "text": "المبلغ وارد، والمصانع الجديدة لا تُحسب إلا ضمن الصادر",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "المبلغ أسهم وسندات للمضاربة، ولا صلة له بالمؤسّسات",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "الاستثمار المباشر يضمّ شراء مؤسّسة قائمة كما يضمّ بعث وحدات جديدة. ويحسب الكتاب الإدماج والشراء ضمنه، وقيمتهما سنة 2000 قريبة من كامل الوارد. والوارد والصادر وجهان للعملية نفسها، فليس أحدهما خاصّا بالمصانع.",
  "difficulty": 3
}
```

### M11 — Défi Q2 : le distracteur « يخلط بين خدمة الدين وأصل الدين » se défend. Le manuel (p. 41) écrit « إجمالي **الديون** التي سدّدتها البلدان النامية 5300 مليار », quand l'énoncé fait dire « خدمة دين » à l'élève. La clé reste la meilleure, d'où MAJOR et non BLOCKER.

`exercices/04-defi.json` Q2 — remplacer toute la question par :
```json
{
  "prompt": "يقول تلميذ: «سدّدت البلدان النامية 5300 مليار دولار من ديونها (1980-2004)، ونالت 103 مليارات مساعدة (2005)، فالمساعدة لا تمثّل إلا 2% ممّا تدفع». ما أخطر خلل؟",
  "options": [
    {
      "id": "a",
      "text": "يخطئ في القسمة، فالنسبة نحو 20%",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "يقارن مجموع سنوات بمبلغ سنة واحدة"
    },
    {
      "id": "c",
      "text": "يعدّ المساعدة قرضا يجب تسديده كلّه",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "يقارن مبالغ مقيسة بعملتين مختلفتين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "b",
  "explanation": "5300 مليار تجمع تسديدات 1980-2004، و103 مليارات تخصّ 2005 وحدها، فالنسبة بينهما لا معنى لها وإن كانت القسمة صحيحة (1.9%). المقارنة السليمة تأخذ الفترة نفسها، والمبلغان بالدولار.",
  "difficulty": 3
}
```

## MINOR

### m1 — Sud : « الهند » seule, alors que la leçon nomme aussi le Mexique et le Brésil (p. 40) et la Chine (p. 43) ; le chapitre 19 y range المكسيك والبرازيل وتركيا والصين (règle 62).

`cours.md` — remplacer :
```
ومن بلدان الجنوب التي يسمّيها الدرس : الهند. والأقاليم
```
par :
```
ومن بلدان الجنوب التي يسمّيها الدرس : المكسيك والبرازيل والهند والصين. والأقاليم
```

### m2 — Doc 5 (p. 33) : le cours ne donne que l'argument des pays acheteurs (règle 39).

`cours.md` — remplacer :
```
وحجّتها أنّ إعادة بيعها سهلة وأنّها غير معرّضة للخطر.
```
par :
```
وحجّتها أنّ إعادة بيعها سهلة وأنّها غير معرّضة للخطر. ويردّ توسان وميليي (2006) بأنّ قيمة الدولار تنزع إلى الانخفاض.
```

### m3 — Doc 15 (p. 38) : les surfaces des carrés permettent de lire l'ovale. Mesure : Canada, États-Unis et Europe occidentale font 82 % du صادر et 51 % du وارد. Dire aussi que la taille des cases du schéma ne vaut rien.

`cours.md` — remplacer :
```
خطاطة لخريطة الكتاب (ليست برسم جغرافي دقيق)، والخطّ المتقطّع
```
par :
```
خطاطة لخريطة الكتاب (ليست برسم جغرافي دقيق، وحجم الخانات لا يمثّل القيم) ؛ والخطّ المتقطّع
```

`cours.md` — remplacer :
```
ولا يحدّد المفتاح هل تخصّ 80% الصادر أم الوارد.
```
par :
```
ولا يحدّد المفتاح هل تخصّ 80% الصادر أم الوارد ؛ ومساحات المربّعات ترجّح الصادر (قياس منّا : نحو 82% من الصادر، ونحو نصف الوارد فقط).
```

### m4 — FMI (p. 35) : « كما يموّل مشاريع التنمية » est omis, et le `::: piege` en fait un critère de distinction.

`cours.md` — remplacer :
```
ويراقب منذ الثمانينات برامج الإصلاح الهيكلي المفروضة على بلدان من الجنوب.
```
par :
```
ويراقب منذ الثمانينات برامج الإصلاح الهيكلي التي فرضها على بلدان عديدة من الجنوب، ويموّل بها مشاريع تنمية.
```

`cours.md` — remplacer :
```
لا تخلط بين **البنك العالمي** (تمويل التنمية والإصلاح) و**صندوق النقد الدولي** (استقرار العملات ومراقبة برامج الإصلاح) ؛ وكلاهما يقرض.
```
par :
```
لا تخلط بين **البنك العالمي** و**صندوق النقد الدولي** : كلاهما يقرض ويموّل التنمية، لكنّ استقرار العملات ومراقبة برامج الإصلاح من مهامّ الصندوق.
```

### m5 — Effets de l'investissement : le manuel les traite en I-2 (p. 40) ; le dire (règle 39) et ajouter « موارد حفّزت النموّ ».

`cours.md` — remplacer :
```
**أثر الاستثمار على المضيّف :** **إيجابا :** شغل
```
par :
```
**أثر الاستثمار على المضيّف** (يعرضه الكتاب في الجزء I) : **إيجابا :** موارد حفّزت النموّ، وشغل
```

### m6 — Accord : « المرسل عاملة ».

`cours.md` — remplacer :
```
المرسل عاملة مهاجرة والوجهة بلدها الأصلي
```
par :
```
المرسلة عاملة مهاجرة والوجهة بلدها الأصلي
```

### m7 — Boss Q5 : clé seule nuancée (« أيضا ») face à « وحدها » ; France et Japon sans année ; « ليس إنسانيا خالصا » est un jugement absent du manuel. Question remplacée en entier.

`exercices/02-boss.json` Q5 — remplacer toute la question par :
```json
{
  "prompt": "على خريطة 2003 تتّجه المساعدة الفرنسية إلى إفريقيا أساسا، واليابانية إلى آسيا، والأمريكية إلى قارّات عديدة. أيّ أطروحة تدعمها هذه المعطيات معا؟",
  "options": [
    {
      "id": "a",
      "text": "المساعدة يتبع توزيعها درجة فقر البلدان المتلقّية",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "b",
      "text": "المساعدة يقسّمها المانحون بالتساوي بين القارّات",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "المساعدة يوافق توزيعها مجالات نفوذ المانحين"
    },
    {
      "id": "d",
      "text": "المساعدة صارت أكبر مورد خارجي لبلدان الجنوب",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "correctOption": "c",
  "explanation": "لكلّ مانح وجهات تميّزه، ولو كان الفقر وحده يحدّد التوزيع لتشابهت الوجهات. ويرى الكتاب أنّ هذا التوزيع يطابق مجالات نفوذ المانحين. والخريطة لا تقارن المساعدة بموارد أخرى، وتركّز كلّ مانح على جهة ينفي التساوي.",
  "difficulty": 3
}
```

### m8 — Boss Q6 : « العددان » désigne un nombre et une valeur ; le distracteur des profits « خمس مرّات » deviendrait presque vrai une fois la ligne 120 → 644 rétablie (M3). À appliquer avec M3.

`exercices/02-boss.json` Q6 — remplacer toute la question par :
```json
{
  "prompt": "الشركات عبر القطرية: 24000 شركة أمّ ورقم معاملات فروع 6045 مليار دولار سنة 1990، مقابل 82000 و29000 مليار سنة 2009. أيّ استنتاج سليم؟",
  "options": [
    {
      "id": "a",
      "text": "رقم معاملات الفروع نما أسرع بوضوح من عدد الشركات الأمّ"
    },
    {
      "id": "b",
      "text": "تضاعف المؤشّران بالنسق نفسه تقريبا بين السنتين المذكورتين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "كلّ شركة أمّ صارت تملك عددا أكبر من الفروع بالخارج",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "الشركات الأمّ الجديدة أغلبها من بلدان الجنوب في الفترة",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "a",
  "explanation": "عدد الشركات الأمّ تضاعف نحو 3.4 مرّات، ورقم المعاملات نحو 4.8 مرّات. ورقم المعاملات قيمة المبيعات لا عدد الفروع، والمعطى لا يذكر جنسية الشركات.",
  "difficulty": 3
}
```

### m9 — Révision Q2 : clé la plus longue. Boss Q4 : part sans année. Défi Q1 : l'explication annonce une preuve sans la donner (10130 / 551 = 18.4).

`exercices/03-revision.json` — remplacer :
```
"text": "فرط تحرّك الأموال قصيرة المدى والمضاربات بها"
```
par :
```
"text": "فرط تحرّك الأموال القصيرة والمضاربات"
```

`exercices/02-boss.json` — remplacer :
```
"text": "لا يستقطب الجنوب سوى ثلث الاستثمار المباشر الوارد في العالم"
```
par :
```
"text": "لا يستقطب الجنوب سوى ثلث الاستثمار المباشر الوارد (دون سنة)"
```

`exercices/04-defi.json` — remplacer :
```
تضاعفت قيمة الرصيد أكثر بكثير من نسبة 24 إلى 9. وجدول الرصيد يؤكّد ذلك.
```
par :
```
تضاعفت قيمة الرصيد أكثر بكثير من نسبة 24 إلى 9. فرصيد الوارد مرّ من 551 إلى 10130 مليار دولار، أي نحو 18 مرّة.
```

## Règles proposées pour `brief-auteur.md` (sans numéro)

- (géographie, audit 21) Un chiffre se donne avec l'ensemble de pays que son document nomme : « البلدان النامية وبلدان أوروبا الوسطى والشرقية » n'est pas « الجنوب ».
- (géographie, audit 21) Quand le cours dit avoir omis une ligne d'un tableau, il cite les valeurs, la raison, et toutes les lignes omises.
- (géographie, audit 21) L'épaisseur d'une flèche ou la taille d'un cercle se mesure contre la légende agrandie avant d'être classée ; le cours donne les valeurs de la légende.
- (géographie, audit 21) Tout terme économique dont une question ou un document a besoin (البورصة, الفائدة, نسبة الصرف) s'explique en une ligne à un élève de Lettres, avec la définition du manuel si une autre leçon la donne.
- (géographie, audit 21) Une ligne ajoutée au cours peut rendre vrai un distracteur : relire les questions après chaque ajout.
