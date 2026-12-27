# Audit — 20-adfaq-tijariyya (G02, manuel 206422P01 p. 16-30 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 15 MAJOR, 6 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, arrêtées avant de voir le cours, les clés et les explications (la fiche était lue).
Pages lues à l'image : tome 1, p. 16 à 30, toutes (cartes p. 18 et 22 agrandies) ; tome 2, p. 313 à 317.
Chapitre livré : `qa:strict --subject`, `figures:check` et `tranche --strict-lessons` verts. `content:check` et `qa:strict` sur tout le corpus s'arrêtaient, au moment de l'audit, sur le **chapitre 21, en cours d'écriture** (`misconceptionTag` refusé dans sa pratique), pas sur celui-ci. `controle.py` : clé la plus longue 2/23, la plus courte 3/23 ; les nombres « absents » sont des calculs justes, les citations absentes des paroles d'élève, une traduction et M14.
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 0/23, la plus courte 2/23 ; chaque `coursePitfalls` encore porté ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons` et `auditLesson` verts (aucune notion au-delà de 60 lignes de contenu) ; `controle.py` relancé. `content:overflow:check` n'a pas pu tourner (navigateur sans tête absent du poste) : débordement jugé à l'œil sur les rendus.

Réponses à l'aveugle : quiz 1b ; 2 l1-r2 l2-r3 l3-r1 ; 3 d-b-c-a ; 4c 5c 6b. Pratique 1 l1-r2 l2-r1 l3-r4 l4-r3 ; 2a 3c 4b 5d 6abc. Boss 1b 2c 3b 4d ; 5 b-d-a-c ; 6a. Révision 1 l1-r2 l2-r1 l3-r4 l4-r3 ; 2d 3b 4a 5c 6c. Défi 1a 2abc 3c 4d 5c 6b.

## Les vérifications demandées

- **Sommes et pourcentages refaits** : doc 1, les quatre totaux tombent juste ; doc 2, seul 2009 ne tombe pas juste (15261 / 15833) ; 437.3 %, 753.2 %, 7.9 % par an, 6440 et 51.6 %, 13.7 points, 63.7 %, 3.2 et 3.5 fois, 3817 et 1707 : justes. Doc 13 : 61 + 39 et 73.6 + 26.4 = 100. Services dans les flux du Nord : 24.4 %, « نحو الربع » est juste.
- **Doc 14** : épaisseurs mesurées, texte juste, figure fausse (M8). Pratique Q4 (flèche la plus épaisse) et révision Q5 (cercle) : sûrs.
- **Doc 6** : texte seul justifié, mais à compléter (M5).
- **Contradictions du manuel** : déjà bien dites : 3345 / 3343, 10 % / 7.9 %, 30 % / un tiers, « moins de 3 % » / 4 % et 2.3 %, « le tiers en 2009 » / 32 % en 2005, services « le tiers » / un quart. À compléter : M2, M3, M4. Aucune ne sert de question, de `::: retenir` ni de résumé ; « حوالي ثلثي » y reste, car il est approché et non faux (63.7 % en pondérant).
- **Consignes** : p. 16 n° 1 et 3 servies, n° 2 (M2) ; p. 19 n° 1 (doc 4, M7), n° 2 (M5, m4) ; p. 21 n° 1 servie, n° 2 et 3 (M7) ; p. 24 n° 1 (M8), n° 2 servie, n° 3 (M6), n° 4 (M7).
- **Lisibilité à 390 px** : les tableaux tiennent (le plus large fait 390 px), les textes des trois figures ne débordent pas. Un paragraphe trop dense, mis en liste (M7).
- **Cohérence avec le chapitre 19** : même définition de la mondialisation ; Nord et Sud compatibles (Chine et Brésil au Sud, Japon au Nord). Aucune question en double avec le 19 ; seul contact avec les chapitres 1 à 18 : la CNUCED au 11, sans doublon.

## MAJOR

### M1 — notion 1, exemple résolu : l'accélération est « prouvée » par la hausse en milliards (1886 contre 7858). C'est l'erreur que le boss Q1 sanctionne (« السرعة تقاس بالنسبة »). Une hausse absolue plus grande ne prouve pas un rythme plus rapide. Calcul par taux annuel ; le `::: verifie`, qui répète la phrase juste au-dessus, change aussi.

`cours.md` — remplacer :
```
1. من 1980 إلى 1990 زاد الإجمالي 1886 مليارا (4310 ناقص 2424).
2. من 2000 إلى 2009 زاد 7858 مليارا (15833 ناقص 7975).
3. **فالنسق** تسارع، **لأنّ** فترة قريبة الطول أعطت زيادة أكبر بكثير.
```
par :
```
1. النسق يقاس بالنسبة لا بالمليارات. من 1980 إلى 1990 زاد الإجمالي 77.8% في 10 سنوات، أي نحو 5.9% سنويا (حسابنا).
2. من 1990 إلى 2000 زاد 85% في 10 سنوات (نحو 6.3% سنويا)، ومن 2000 إلى 2009 زاد 98.5% في 9 سنوات (نحو 7.9% سنويا).
3. **فالنسق** تسارع، خاصّة بعد سنة 2000، **لأنّ** المعدّل السنوي نفسه ارتفع.
```

`cours.md` — remplacer :
```
لماذا لا نعتمد مجموع عمودي 2009 في الرسم ؟

---

لأنّ مجموعهما 15261، والعالم المطبوع 15833، فالأرقام الثلاثة لا تستقيم معا.
```
par :
```
لماذا لا تكفي الزيادة بالمليارات لقياس سرعة النموّ ؟

---

لأنّ نقطة الانطلاق تختلف : الزيادة نفسها نموّ سريع إذا كانت القيمة الأولى صغيرة، وبطيء إذا كانت كبيرة.
```

### M2 — doc 2 (p. 16), 2009 : 437.3 % et 753.2 % sont **justes** (9451/1759 et 5810/681) et l'écart est déjà dit. Manquent ce que la règle 64 exige : la valeur que les documents appuient (15833, confirmé par 12490 + 3343) et si la conclusion tient (oui : +469.8 % au plus pour les pays développés, si on leur donne tout l'écart). Les écarts de totaux de 1990 et 2000 sont tus.

`cours.md` — remplacer :
```
لكنّ عمودي 2009 لا يستقيمان مع المجموع : 9451 + 5810 = 15261، بينما يطبع الكتاب للعالم 15833. فاعتمد النزعة العامّة : ارتفاع في الجزأين، ونسق أسرع في الجنوب. ومجاميع العالم في الوثيقة 2 تختلف قليلا أيضا عن الجدول أعلاه (2440 مقابل 2424 سنة 1980).
```
par :
```
لكنّ عمودي 2009 لا يستقيمان مع المجموع : 9451 + 5810 = 15261، بينما يطبع الكتاب للعالم 15833، وهو الرقم الذي يؤكّده الجدول أعلاه (12490 + 3343). فالنقص (572 مليارا) في أحد الجزأين أو في كليهما، والنسبتان تقريبيتان.

والاستنتاج لا يتغيّر : لو أضفنا الفارق كلّه إلى البلدان المتقدّمة لبلغ نموّها 469.8% فقط. فالنزعة العامّة ارتفاع في الجزأين، ونسق أسرع في الجنوب.

ومجاميع العالم في الوثيقة 2 تختلف قليلا أيضا عن الجدول : 2440 مقابل 2424 (1980)، و4465 مقابل 4310 (1990)، و7964 مقابل 7975 (2000).
```

### M3 — doc 15 (p. 22) : « أرقام خدماته متضاربة » ne dit pas laquelle ni pourquoi (règle 54). Le manuel imprime 227 pour l'Allemagne et pour les États-Unis, sur des colonnes d'environ 100 et 450. Les « plus de la moitié » des dix premiers datent de 2005 dans le texte (p. 28) ; le 51.6 % de 2009 est un calcul à signaler.

`cours.md` — remplacer :
```
تحقّق أكثر من نصف مبادلات الخدمات ؛ لكنّ رسمه مرتّب حسب **السلع** وأرقام خدماته متضاربة، فلا تحسبها منه.
```
par :
```
تحقّق أكثر من نصف صادرات الخدمات ووارداتها (2009).
- لكنّ رسم الكتاب مرتّب حسب **السلع**، ويطبع لخدمات ألمانيا والولايات المتحدة الرقم نفسه : 227 مليارا، مع أنّ عمود الأولى يبلغ نحو 100 وعمود الثانية نحو 450 (تقدير بالعين). ورقم 227 يضع الولايات المتحدة بعد المملكة المتحدة (233)، خلافا للنصّ. فالنصّ يوافق ارتفاع عمودها، ولا يُعتمد الرقم 227 في أيّ حساب.
```

`cours.md` — remplacer :
```
مجموعها 6440 من 12490، أي 51.6%.
```
par :
```
مجموعها 6440 من 12490، أي 51.6% (حسابنا). ويقول النصّ : أكثر من نصف مبادلات السلع سنة 2005.
```

### M4 — deux désaccords du manuel tranchés en silence : ouverture de la Chine (« منذ التسعينات » p. 29, 1978 au doc 5 p. 18) ; « حوالي ثلثي » (p. 28) face à 61 % et 73.6 % (doc 13).

`cours.md` — remplacer :
```
(صادرات التنّينات والنمور المعملية، والصين المنفتحة منذ 1978).
```
par :
```
(صادرات التنّينات والنمور المعملية، وصادرات الصين بعد انفتاحها). ويضع النصّ هذا الانفتاح «منذ التسعينات»، بينما تذكر وثيقة أخرى تبنّي سياسة الانفتاح منذ 1978.
```

`cours.md` — remplacer :
```
فله حوالي **ثلثي** المبادلات (2009) رغم تراجع نسبي عن 1980.
```
par :
```
فله حوالي **ثلثي** المبادلات (2009) حسب النصّ، والجدول يفصّل : 61% من السلع و73.6% من الخدمات. وهذا رغم تراجع نسبي عن 1980.
```

### M5 — doc 6 (p. 18) : le choix du texte est bon (tracés faux, pas de carte de mémoire), mais UEMOA, COMESA, APEC, ASEAN et ALEAC ne sont pas développés, aucune conclusion n'est tirée, le tracé orange faux est tu, et le classement du texte p. 26 est perdu (zone de libre-échange : Amérique du Nord ; marché commun : Mercosur ; union : UE).

`cours.md` — remplacer :
```
| الشكل | ما يُلغى أو يُوحَّد |
| --- | --- |
| منطقة تبادل حرّ | تلغى الحواجز بين الأعضاء، ويحتفظ كلّ عضو بسياسته تجاه غيرهم |
| اتحاد جمركي وسوق مشتركة | فضلا عن ذلك تعريفة جمركية خارجية موحّدة |
| اتحاد اقتصادي | توحيد السياسات الاقتصادية مع تحرير التجارة |
```
par :
```
| الشكل | ما يُلغى أو يُوحَّد | مثال الكتاب |
| --- | --- | --- |
| منطقة تبادل حرّ | تلغى الحواجز بين الأعضاء، ويحتفظ كلّ عضو بسياسته تجاه غيرهم | اتفاقية أمريكا الشمالية |
| اتحاد جمركي وسوق مشتركة | فضلا عن ذلك تعريفة جمركية خارجية موحّدة | المركوسور (سوق مشتركة) |
| اتحاد اقتصادي | توحيد السياسات الاقتصادية مع تحرير التجارة | الاتحاد الأوروبي |
```

`cours.md` — remplacer :
```
- في الأمريكتين : **ALENA** (شمال أمريكا) و**ALEAC** (الأمريكيتين) واتفاقية أمريكا الوسطى و**المركوسور** (سوق مشتركة أنشئت سنة 1991 : البرازيل والأرجنتين والأوروغواي والبراغواي).
- حول المحيط الهادي : **APEC** يضمّ ضفّتيه (روسيا والصين واليابان وأستراليا وكندا والولايات المتحدة والمكسيك وغرب أمريكا الجنوبية) ؛ و**ASEAN** بجنوب شرق آسيا.
```
par :
```
- في الأمريكتين : اتفاقية التبادل الحرّ لشمال أمريكا (**ALENA**)، ومنطقة التبادل الحرّ للأمريكيتين (**ALEAC**)، واتفاقية التبادل الحرّ لأمريكا الوسطى، و**المركوسور** (أنشئ سنة 1991 : البرازيل والأرجنتين والأوروغواي والبراغواي).
- حول المحيط الهادي : منطقة التعاون الاقتصادي لآسيا والمحيط الهادي (**APEC**) تضمّ ضفّتيه (روسيا والصين واليابان وأستراليا وكندا والولايات المتحدة والمكسيك وغرب أمريكا الجنوبية) ؛ وجمعية دول جنوب شرق آسيا (**ASEAN**).
```

`cours.md` — remplacer :
```
- إفريقيا : **UEMOA** غربها (السنغال ومالي)، و**COMESA** من مصر إلى أنغولا.

رسم حدود تجمّعات الأمريكيتين على الخريطة لا يطابق أسماءها (خطّ ALENA لا يظهر، وخطّ ALEAC لا يحيط إلا بأمريكا الشمالية)، فلا تعتمد عليه في تحديد الأعضاء.
```
par :
```
- إفريقيا : الاتحاد الاقتصادي والمالي لغربي إفريقيا (**UEMOA**، ومنه السنغال ومالي)، والسوق المشتركة لشرق وجنوب دول إفريقيا (**COMESA**، من مصر إلى أنغولا).

**ماذا نستنتج ؟** (قراءة منّا) للتجمّعات حضور في كلّ القارّات وبعضها يتداخل، لكنّ بلدانا عديدة تبقى بالرمادي : التحرير الإقليمي واسع وغير شامل.

رسم حدود تجمّعات الأمريكيتين على الخريطة لا يطابق أسماءها : خطّ ALENA لا يظهر، وخطّ ALEAC لا يحيط إلا بأمريكا الشمالية، وخطّ أمريكا الوسطى يحيط أيضا بالولايات المتحدة. فلا تعتمد عليه في تحديد الأعضاء.
```

### M6 — doc 18 (p. 23), visé par la consigne n° 3 p. 24 : une phrase sans valeur, et l'Amérique latine manque alors qu'elle est le cas intermédiaire. Figure à valeurs estimées, annoncées comme telles, et comparaison.

`cours.md` — remplacer :
```
 وعلى رسم الكتاب (2004) تغلب المعمليّات في أمريكا الشمالية وأوروبا وآسيا، والخامات المنجمية والطاقية في إفريقيا والشرق الأوسط.
```
par rien (l'espace qui précède aussi).

`cours.md` — remplacer :
```
وهو ما يميّز أيضا خدمات بعض البلدان كالهند والصين، ويكرّس التبعية.
```
par :
```
وهو ما يميّز أيضا خدمات بعض البلدان كالهند والصين، ويكرّس التبعية.

::: figure بنية صادرات السلع حسب المنطقة سنة 2004 (% من صادرات كلّ منطقة) : قيم مقدّرة بالعين من أعمدة الكتاب، لأنّه لا يطبع أرقاما ؛ حصّة المنتجات الفلاحية بآسيا نحو 2%
<svg viewBox="0 0 340 202">
<rect x="62.7" y="8" width="173.3" height="20" fill="#0f6e56"/><rect x="39.9" y="8" width="22.8" height="20" fill="#fcd34d"/><rect x="8.0" y="8" width="31.9" height="20" fill="#cbd5e1"/><rect x="53.6" y="36" width="182.4" height="20" fill="#0f6e56"/><rect x="33.1" y="36" width="20.5" height="20" fill="#fcd34d"/><rect x="8.0" y="36" width="25.1" height="20" fill="#cbd5e1"/><rect x="44.5" y="64" width="191.5" height="20" fill="#0f6e56"/><rect x="39.9" y="64" width="4.6" height="20" fill="#fcd34d"/><rect x="8.0" y="64" width="31.9" height="20" fill="#cbd5e1"/><rect x="153.9" y="92" width="82.1" height="20" fill="#0f6e56"/><rect x="87.8" y="92" width="66.1" height="20" fill="#fcd34d"/><rect x="8.0" y="92" width="79.8" height="20" fill="#cbd5e1"/><rect x="179.0" y="120" width="57.0" height="20" fill="#0f6e56"/><rect x="158.5" y="120" width="20.5" height="20" fill="#fcd34d"/><rect x="8.0" y="120" width="150.5" height="20" fill="#cbd5e1"/><rect x="185.8" y="148" width="50.2" height="20" fill="#0f6e56"/><rect x="158.5" y="148" width="27.4" height="20" fill="#fcd34d"/><rect x="8.0" y="148" width="150.5" height="20" fill="#cbd5e1"/><rect x="322" y="182" width="12" height="12" fill="#0f6e56"/><rect x="236" y="182" width="12" height="12" fill="#fcd34d"/><rect x="150" y="182" width="12" height="12" fill="#cbd5e1"/><g font-size="11" text-anchor="middle" direction="ltr"><text x="149.4" y="22" fill="#ffffff">76</text><text x="51.3" y="22" fill="#0f172a">10</text><text x="24.0" y="22" fill="#0f172a">14</text><text x="144.8" y="50" fill="#ffffff">80</text><text x="43.3" y="50" fill="#0f172a">9</text><text x="20.5" y="50" fill="#0f172a">11</text><text x="140.2" y="78" fill="#ffffff">84</text><text x="24.0" y="78" fill="#0f172a">14</text><text x="195.0" y="106" fill="#ffffff">36</text><text x="120.9" y="106" fill="#0f172a">29</text><text x="47.9" y="106" fill="#0f172a">35</text><text x="207.5" y="134" fill="#ffffff">25</text><text x="168.7" y="134" fill="#0f172a">9</text><text x="83.2" y="134" fill="#0f172a">66</text><text x="210.9" y="162" fill="#ffffff">22</text><text x="172.2" y="162" fill="#0f172a">12</text><text x="83.2" y="162" fill="#0f172a">66</text></g><g font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl"><text x="289" y="23">أمريكا الشمالية</text><text x="289" y="51">أوروبا</text><text x="289" y="79">آسيا</text><text x="289" y="107">أمريكا اللاتينية</text><text x="289" y="135">إفريقيا</text><text x="289" y="163">الشرق الأوسط</text><text x="294" y="193">معمليّة</text><text x="210" y="193">فلاحية</text><text x="102" y="193">منجمية وطاقية</text></g>
</svg>
:::

نقارن فنجد ثلاث بنيات : غلبة المعمليّات (أمريكا الشمالية وأوروبا وآسيا)، وتقارب الأصناف الثلاثة (أمريكا اللاتينية)، وغلبة الخامات المنجمية والطاقية، نحو الثلثين (إفريقيا والشرق الأوسط). ولآسيا يذكر النصّ 80%، وعمودها يقارب 84%.
```

### M7 — documents visés par les consignes mais amputés (règle 25) : doc 20 (nature des produits manufacturés du Sud) ; doc 16 (avis du FMI, Afrique subsaharienne ; paragraphe illisible à 390 px, mis en liste) ; doc 3 (pression **protectionniste** des firmes : le cours n'en donne que la moitié) ; doc 8 (concurrence et entente) ; doc 11 (rôle des ONG à Cancún) ; doc 4 (166 filiales, études de marché).

`cours.md` — remplacer :
```
- أغلب معمليّاته ذات قيمة مضافة متوسّطة وضعيفة،
```
par :
```
- أغلب معمليّاته، كالنسيج والملابس واللعب والإلكترونيك الجماهيري والفولاذ (منتجات تتطلّب يدا عاملة وفيرة)، ذات قيمة مضافة متوسّطة وضعيفة،
```

`cours.md` — remplacer :
```
والتجارة جنوب-جنوب 40% من أدفاق الجنوب (2004). وتستفيد بلدانه قليلا من التحرير لأنّ البلدان المتقدّمة وشركاتها تتحكّم في النظام وتغرق الأسواق بمنتجات مدعومة، ولنقص الظروف الهيكلية والسياسية وهشاشة اتحاداته. وتذكر وثيقة : عدم الاستقرار السياسي، ونقص البنى التحتية والمواصلات، وارتفاع الحواجز، وضعف الإرادة السياسية، وعبء الدين.
```
par :
```
والتجارة جنوب-جنوب 40% من أدفاق الجنوب (2004).

لماذا يستفيد الجنوب قليلا من التحرير ؟

- **نظام يتحكّم فيه الشمال** : بلدانه المتقدّمة وشركاتها تغرق الأسواق بمنتجات مدعومة.
- **نقص الظروف الهيكلية والتنظيمية والسياسية**، وهشاشة الاتحادات الإقليمية أو ضعف نجاعتها.
- **تفصيل من وثيقة (2003)** : عدم استقرار العلاقات السياسية، ونقص البنى التحتية والمواصلات، وارتفاع الحواجز، وضعف الإرادة السياسية ؛ ويضاف بإفريقيا جنوب الصحراء صعوبة التمويل وعبء الدين.
- وفي الوثيقة نفسها يعتبر صندوق النقد الدولي أنّ عدم تكامل منتجات الجنوب **ليس** العامل المحدّد.
```

`cours.md` — remplacer :
```
- **استراتيجيتها** : تجزئة الإنتاج، والضغط على دولها وعلى المنتديات وعلى المنظمة العالمية للتجارة لمزيد التحرير.
```
par :
```
- **استراتيجيتها** : تجزئة الإنتاج، والضغط على دولها وعلى المنتديات وعلى المنظمة العالمية للتجارة لمزيد التحرير. لكنّ وثيقة أخرى تذكر أنّها تضغط على بلدانها لفرض إجراءات **حمائية** عندما تقتضي مصالحها ذلك.
- تتنافس على الأسواق، لكنّها تتّفق على الظروف الاقتصادية والقانونية والسياسية الملائمة لنشاطها.
```

`cours.md` — remplacer :
```
سنة 2003 بعد تكوّن مجموعة العشرين.
```
par :
```
سنة 2003 بعد تكوّن مجموعة العشرين. وتنسب وثيقة (2005) إلى المنظمات غير الحكومية دورا في تحرّك بلدان الجنوب الذي أفشل الندوة.
```

`cours.md` — remplacer :
```
والإشهار بالمملكة المتحدة، والتركيب بالبرازيل وكوريا الجنوبية.
```
par :
```
والإشهار ودراسة الأسواق بالمملكة المتحدة، والتركيب بالبرازيل وكوريا الجنوبية. ولها 166 فرعا خارج الولايات المتحدة يشتغل فيها ثلث ناشطيها (دون ذكر السنة).
```

### M8 — figure du doc 14 (p. 22) : épaisseurs fausses. Mesurées sur l'agrandissement et comparées à la légende : Asie → Amérique du Nord 500-600 ; Europe occ. ↔ Asie, Europe occ. ↔ Europe de l'Est-CEI, Europe occ. → Amérique du Nord 300-500 ; Amérique du Nord → Europe occ., Amérique du Nord → Asie, Moyen-Orient → Asie 150-300. Le schéma met cinq flèches à la même épaisseur, amincit Amérique du Nord → Asie, grossit les cercles d'Asie et d'Amérique du Nord, et omet deux flux que le cours dit épais. De plus « آسيا » y inclut le Japon, pas dans le tableau du doc 13 : à dire (règle 62).

`cours.md`, notion 2 : remplacer tout le bloc `::: figure أقطاب الأدفاق الكبرى للسلع سنة 2004 …` jusqu'à son `</svg>` (lignes 75 à 78 ; le `:::` de la ligne 79 reste) par :
```
::: figure أكبر أدفاق السلع سنة 2004 (خطاطة من خريطة الكتاب) : سُمك السهم حسب أصناف المفتاح، والدوائر (أدفاق ضمن إقليمية) أحجامها تقريبية ؛ لم تُرسم الأسهم دون 150 مليارا ولا إفريقيا وأمريكا اللاتينية
<svg viewBox="0 0 340 282">
<path d="M265.0 46.0 L82.8 46.0" fill="none" stroke="#0f6e56" stroke-width="12"/><path d="M69.0 46.0 L82.8 34.6 L82.8 57.4 Z" fill="#0f6e56"/><path d="M72.0 70.0 L251.2 70.0" fill="none" stroke="#0f6e56" stroke-width="6.8"/><path d="M259.0 70.0 L251.2 76.5 L251.2 63.5 Z" fill="#0f6e56"/><path d="M145.7 180.3 L74.7 89.4" fill="none" stroke="#0f6e56" stroke-width="8.5"/><path d="M68.7 81.7 L81.1 84.5 L68.4 94.4 Z" fill="#0f6e56"/><path d="M54.5 92.8 L126.7 185.2" fill="none" stroke="#0f6e56" stroke-width="6.8"/><path d="M131.5 191.4 L121.6 189.2 L131.8 181.2 Z" fill="#0f6e56"/><path d="M208.4 191.2 L273.7 106.9" fill="none" stroke="#0f6e56" stroke-width="8.5"/><path d="M279.7 99.2 L280.1 111.9 L267.3 102.0 Z" fill="#0f6e56"/><path d="M265.4 88.2 L200.1 172.4" fill="none" stroke="#0f6e56" stroke-width="8.5"/><path d="M194.1 180.2 L193.7 167.5 L206.5 177.4 Z" fill="#0f6e56"/><path d="M179.0 175.0 L179.0 141.8" fill="none" stroke="#0f6e56" stroke-width="8.5"/><path d="M179.0 132.0 L187.1 141.8 L170.9 141.8 Z" fill="#0f6e56"/><path d="M161.0 132.0 L161.0 165.2" fill="none" stroke="#0f6e56" stroke-width="8.5"/><path d="M161.0 175.0 L152.9 165.2 L169.1 165.2 Z" fill="#0f6e56"/><path d="M312.0 215.0 L312.0 107.8" fill="none" stroke="#0f6e56" stroke-width="6.8"/><path d="M312.0 100.0 L318.5 107.8 L305.5 107.8 Z" fill="#0f6e56"/><circle cx="45" cy="66" r="24" fill="#dbeafe" stroke="#0f172a"/><circle cx="294" cy="66" r="32" fill="#dbeafe" stroke="#0f172a"/><circle cx="170" cy="226" r="48" fill="#dbeafe" stroke="#0f172a"/><circle cx="170" cy="122" r="7" fill="#dbeafe" stroke="#0f172a"/><circle cx="312" cy="226" r="7" fill="#dbeafe" stroke="#0f172a"/><g font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl"><text x="45" y="63">أمريكا</text><text x="45" y="78">الشمالية</text><text x="294" y="71">آسيا</text><text x="170" y="223">أوروبا</text><text x="170" y="240">الغربية</text><text x="170" y="93">أوروبا الشرقية</text><text x="170" y="109">والبلدان المستقلّة</text><text x="296" y="250">الشرق الأوسط</text><text x="170" y="24">الأغلظ: 500-600 مليار دولار</text></g>
</svg>
```

`cours.md` — remplacer :
```
أغلظها من آسيا إلى أمريكا الشمالية. وغليظة أيضا بين أوروبا الغربية وكلّ من أمريكا الشمالية وآسيا وأوروبا الشرقية، ومن الشرق الأوسط إلى آسيا.
```
par :
```
أغلظها من آسيا إلى أمريكا الشمالية (500-600). ثم صنف 300-500 : بين أوروبا الغربية وآسيا في الاتّجاهين، وبينها وبين أوروبا الشرقية في الاتّجاهين، ومنها إلى أمريكا الشمالية. ثم صنف 150-300 : من أمريكا الشمالية إلى أوروبا الغربية وإلى آسيا، ومن الشرق الأوسط إلى آسيا.
- **انتبه إلى كلمة «آسيا»** : على الخريطة هي الإقليم كلّه، واليابان منه. أمّا في جدول الحصص سنة 2009 فهي آسيا النامية وحدها.
```

### M9 — notion 6 : « كتل الجنوب » range avec le Sud le groupe des Dix, fondé par la Suisse (glossaire p. 316). La p. 28 dit seulement « هذه الكتل ».

`cours.md` — remplacer :
```
لماذا اختلفت مصالح كتل الجنوب ومع ذلك التقت ؟
```
par :
```
لماذا اختلفت مصالح هذه الكتل ومع ذلك التقت ؟
```

`cours.md` — remplacer :
```
| مجموعة العشرة (أسّستها سويسرا) | مستورِدة تدعم صادراتها، وأكثر انتقادا لمقترحي الولايات المتحدة والعشرين |
```
par :
```
| مجموعة العشرة (أسّستها سويسرا، فليست كتلة من الجنوب) | مستورِدة تدعم صادراتها، والأكثر انتقادا لمقترحات الولايات المتحدة والعشرين |
```

### M10 — boss Q4 : la clé dit « أجّل دعم الصادرات » (« a reporté le *soutien* »), soit l'inverse du doc 10 (p. 20), qui en fixe la *suppression* à 2013. Elle est aussi la plus longue.

`exercices/02-boss.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `d` (clé) : استجاب جزئيا: خفض دعم وتأجيل إلغاء آخر
- `explanation` : الاتّفاق أجّل إلغاء دعم الصادرات الفلاحية إلى حدود 2013، بعد الأجل المطلوب (2010)، واكتفى بخفض دعم الفلاّحين، مع إلغاء دعم صادرات القطن. فهو استجابة جزئية لا كلّية، وهو يخفض الرسوم ولا يحدث رسوما جديدة.

### M11 — défi Q4 : « 61% من السلع (12490 مليارا) » se lit comme la valeur des pays développés, alors que c'est le total mondial. Distracteurs qui contredisent l'énoncé (« السنتين مختلفتان », « الجنوب لا الشمال ») : éliminés sans savoir (règle 16).

`exercices/04-defi.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : سنة 2009 كانت حصّة البلدان المتقدّمة 61% من سلع العالم (مجموعها 12490 مليارا) و73.6% من خدماته (مجموعها 3343 مليارا). يقول تلميذ: «حصّتها من الإجمالي 67.3%، وهو معدّل النسبتين». ما النقد؟
- option `a` : لا نقد، فالنسبتان تخصّان السنة نفسها — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `b` : الخدمات أسرع نموّا، فالنتيجة أقرب إلى 73.6% — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- option `c` : تُؤخذ نسبة الثلثين لأنّ نصّ الكتاب يذكرها — `misconceptionTag` : `hist.donnees.lecture-erronee`
- `explanation` : مجموع السلع نحو أربعة أضعاف مجموع الخدمات، فيجب الترجيح: (0.61×12490 + 0.736×3343) على 15833، أي حوالي 63.7%. واتّحاد السنة لا يكفي لحساب معدّل بسيط، وسرعة النموّ لا تغيّر الوزن سنة 2009، و«حوالي ثلثي» في الكتاب تقريب لا حساب.

### M12 — défi Q1 : l'énoncé ne dit pas ce que montre le graphique ; b et d ne s'écartent qu'avec le manuel sous les yeux (règle « l'énoncé contient toute donnée »).

`exercices/04-defi.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : رسم لسنة 2009 يعرض لعشرة بلدان عمودين: صادرات السلع، من 1202 مليارا (الصين) إلى 352 (المملكة المتحدة) بترتيب تنازلي، وصادرات الخدمات. يقول تلميذ: «هذه البلدان هي أيضا العشرة الأولى في تصدير الخدمات». ما أدقّ نقد؟
- option `a` (clé) : الرسم مرتّب حسب السلع، وقد يختلف ترتيب الخدمات
- option `b` : لا نقد، فالرسم يعرض خدمات كلّ بلد من العشرة — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` : الخدمات أقلّ قيمة من السلع، فلا معنى لترتيب البلدان حسبها — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- option `d` : القول خاطئ لأنّ بلدا ناميا لا يكون من كبار مصدّري الخدمات — `misconceptionTag` : `hist.notions.generalisation-abusive`
- `explanation` : البلدان في الرسم مختارة حسب صادرات السلع. وجود عمود للخدمات لكلّ منها لا يعني أنّها العشرة الأولى فيها، فقد يفوق بعضَها بلد غير مرسوم. وصغر قيمة الخدمات لا يمنع ترتيبها، والكتاب يذكر الصين بين الأوائل فيها.

### M13 — défi Q2 : « 28% من الناتج » peut se défendre comme une limite (72 % n'est pas échangé). La hausse de cette part ne le peut pas. Les bonnes réponses passent de a-b-c à a-c-d.

`exercices/04-defi.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` (clé) : الأدفاق ضمن الإقليمية هي الجزء الأكبر من القيمة
- option `b` : ارتفاع حصّة المبادلات من الناتج العالمي منذ الستّينات
- option `c` (clé) : ضعف البنى التحتية يعطّل اندماج بلدان في الجنوب
- option `d` (clé) : تعليق جولة الدوحة متعدّدة الأطراف سنة 2006
- `answerKey` : `{"correct": ["a", "c", "d"]}`
- `explanation` : غلبة المبادلات داخل الأقاليم، وضعف اندماج الجنوب، وتعثّر الاتفاقيات متعدّدة الأطراف حدود للعولمة. أمّا ارتفاع حصّة المبادلات من الناتج وهبوط كلفة الاتصال فيدلّان على تقدّمها.

### M14 — pratique Q1 : quatre fausses citations de délégations entre guillemets (règle 14).

`exercices/01-pratique.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : اربط كلّ وفد (افتراضي) بالمجموعة الأقرب إلى موقفه.
- option `l1` : وفد يطالب بتاريخ محدّد لإنهاء كلّ دعم فلاحي
- option `l2` : وفد بلد مصدّر يريد تحريرا فلاحيا كلّيا
- option `l3` : وفد بلد يستورد الغذاء ويدعم صادراته
- option `l4` : وفد فقير يطلب رسوما عالية على منتجات خصوصية

### M15 — boss Q6 (d3) : seule la clé donne une part du Nord ; elle se trouve sans raisonner. Trois distracteurs vrais mais qui ne prouvent pas la comparaison.

`exercices/02-boss.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `b` : للثالوث ثلثا صادرات الخدمات و70% من وارداتها — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` : الخدمات العالية أكثر من نصف صادراته من الخدمات — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- option `d` : له 68% من صادرات المعمليّات سنة 2005 — `misconceptionTag` : `hist.donnees.lecture-erronee`
- `explanation` : لإثبات أنّ الهيمنة «أشدّ» يلزم معطى يقارن حصّة الشمال نفسه في النوعين وفي السنة نفسها. حصّة الثالوث تخصّ الخدمات وحدها، والخدمات العالية تصف بنية صادراته لا وزنه في العالم، و68% تخصّ السلع المعمليّة في سنة أخرى.

## MINOR

### m1 — notion 8 : deux définitions du glossaire amputées (p. 313) : seuil de 750 dollars en 2005 et 33 pays africains ; composition des nouveaux pays industriels.

`cours.md` — remplacer :
```
**البلدان الصناعية الجديدة** : بلدان من الجنوب حقّقت خلال السبعينات نموّا كبيرا وصارت مصدّرة للمنتجات المعمليّة.

**البلدان الأقلّ تقدّما** : 50 بلدا من الجنوب تتّسم بضعف الدخل والتنمية البشرية وهشاشة الاقتصاد ومكانتها الهامشية في التجارة.
```
par :
```
**البلدان الصناعية الجديدة** : بلدان من الجنوب حقّقت خلال السبعينات نموّا كبيرا وصارت مصدّرة للمنتجات المعمليّة : التنّينات والنمور وبعض بلدان أمريكا اللاتينية (البرازيل والمكسيك خاصّة).

**البلدان الأقلّ تقدّما** : 50 بلدا من الجنوب، منها 33 إفريقيّا، ناتجها الداخلي للفرد دون 750 دولارا سنة 2005، وتتّسم بضعف التنمية البشرية وهشاشة الاقتصاد ومكانتها الهامشية في التجارة.
```

### m2 — langue et sens : phrase bancale sur la triade ; « تبعية لأسواق الشمال » pour « شدّة ارتباطها » (p. 29) ; « صاروا يُحسب لهم » ; « لكنّها تبعية » ; slogan du doc 12 mal rendu.

`cours.md` — remplacer :
```
وتبلغ الأدفاق ضمن الإقليمية فيه أهمّية بفضل تجمّعاته. وهو مصدر ثلثي صادرات الخدمات ووجهة 70% من وارداتها (دون ذكر السنة)، ونتيجة **ثولثة** اقتصاداته (تزايد وزن الخدمات، شرح منّا).
```
par :
```
وأدفاق الثالوث ضمن الإقليمية هامّة لاندماج أقطاره في تجمّعات. والثالوث مصدر ثلثي صادرات الخدمات ووجهة 70% من وارداتها (دون ذكر السنة)، نتيجة **ثولثة** اقتصاداته (تزايد وزن الخدمات، شرح منّا) وعولمة شركات خدماته.
```

`cours.md` — remplacer :
```
مع تبعية لأسواق الشمال
```
par :
```
مع شدّة ارتباط بأسواق الشمال
```

`cours.md` — remplacer :
```
: الجنوب والمنظمات غير الحكومية صاروا يُحسب لهم.
```
par :
```
: صار للجنوب وللمنظمات غير الحكومية وزن في المفاوضات.
```

`cours.md` — remplacer :
```
معمليّات متزايدة، لكنّها تبعية، وخامات
```
par :
```
معمليّات متزايدة لكنّها تابعة للشركات الغربية، وخامات
```

`cours.md` — remplacer :
```
معناه أنّ عشر سنوات من المنظمة تكفي (OMC 10 ans ça suffit).
```
par :
```
معناه «المنظمة : عشر سنوات، كفى !» (ترجمتنا).
```

### m3 — le résumé dit « الخدمات أسرع نموّا », le cours ne le montre pas.

`cours.md` — remplacer :
```
يقول النصّ إنّ قيمة الخدمات تضاعفت حوالي تسع مرّات،
```
par :
```
تضاعفت السلع 6.1 مرّة والخدمات 8.6 مرّة (حسابنا) : الخدمات أسرع نموّا. ويقول النصّ إنّ قيمة الخدمات تضاعفت حوالي تسع مرّات،
```

### m4 — le terme « تنظيمية » (consigne n° 2 p. 19, texte p. 25) n'est jamais écrit dans le cours, alors qu'une explication l'emploie.

`cours.md` — remplacer :
```
الغات (1947) ثم المنظمة (1995) ؛ رسوم من 40% إلى 4% (1948-2004) ؛ وتجمّعات
```
par :
```
العوامل **التنظيمية** : الغات (1947) ثم المنظمة (1995) ؛ رسوم من 40% إلى 4% (1948-2004) ؛ وتجمّعات
```

### m5 — défi Q3 : a et d contredisent l'énoncé ; défi Q5 : a est tout entier hors sujet (règle 57).

`exercices/04-defi.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` : الحواسيب سلع، والتبعية تقاس بالخدمات وحدها — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `d` : كلّ مصدّر للمعمليّات تتذبذب موارده الخارجية — `misconceptionTag` : `hist.notions.generalisation-abusive`
- `explanation` : يربط الكتاب التبعية بإنتاج الشركات الغربية وفروعها بمقاولة ساندة ومكوّنات مستوردة وقيمة مضافة متوسّطة وضعيفة. ولا يعني ذلك أنّ كلّ صادرات معمليّة تبعية. أمّا تذبذب الموارد فيربطه الكتاب بتصدير الخامات، والتبعية تظهر في السلع أيضا.

`exercices/04-defi.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` : الشركات والقوى الكبرى، ثم قيمة الأدفاق، ثم بنية السلع — `misconceptionTag` : `hist.methode.plan-hors-sujet`
- `explanation` : يجمع التخطيط أصحاب النفوذ الأقوى، ومؤسّسة التنظيم وخلافاتها، والأطراف الصاعدة. غيره ينتقل من الأطراف إلى قيمة الأدفاق وبنيتها، أو يغفل الجنوب والمنظمات غير الحكومية، أو يغفل الشركات والقوى الكبرى.

### m6 — pratique Q6 : les deux questions à choix multiple avaient les mêmes bonnes réponses a-b-c.

`exercices/01-pratique.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `c` : هبوط كلفة النقل الجوي بنسبة 85% (1945-2003)
- option `d` (clé) : ارتفاع قيمة الخدمات من 389 إلى 3343 مليارا (1980-2009)
- `answerKey` : `{"correct": ["a", "b", "d"]}`

## À reporter

**À ajouter aux « Anomalies » de `parts/G02.md`** : doc 2, le total 15833 de 2009 est confirmé par le doc 1 (12490 + 3343), l'écart de 572 est donc dans les deux composantes ou l'une d'elles ; doc 14, légende des cercles non proportionnelle (rayon du cercle 800 mesuré à 29 pixels pour 117 au cercle 2800, contre 63 attendus en surface), donc aucune valeur à lire pour l'Amérique du Nord ; doc 14, classes des flèches mesurées : Asie → Amérique du Nord 500-600, Europe occidentale ↔ Asie, Europe occidentale ↔ Europe de l'Est-CEI et Europe occidentale → Amérique du Nord 300-500, Amérique du Nord → Europe occidentale, Amérique du Nord → Asie et Moyen-Orient → Asie 150-300 ; doc 14, Amérique latine → Afrique est dessinée en 70-150, autant que Amérique latine → Amérique du Nord, et le retour en 3-10 : épaisseur douteuse, ne pas interroger ; « آسيا » comprend le Japon au doc 14, mais seulement l'Asie en développement au doc 13 ; doc 15, l'étiquette 227 placerait les États-Unis derrière le Royaume-Uni (233) alors que la p. 29 les met en tête des services ; p. 28, les dix premiers font plus de la moitié des échanges de marchandises en 2005, alors que le doc 15 cité est de 2009 ; doc 18, 84 % environ pour l'Asie contre 80 % dans le texte p. 30 ; glossaire p. 316, le groupe des Dix est fondé par la Suisse : ce n'est pas un bloc du Sud.

## Règles nouvelles pour `brief-auteur.md`

73. (géographie, audit 20) Un rythme se compare par un taux (annuel si les périodes n'ont pas la même durée), jamais par la hausse en valeur ; un exemple résolu ne commet pas l'erreur qu'une question du chapitre sanctionne.
74. (géographie, audit 20) Quand un total ne tombe pas juste, dire aussi si la conclusion tient malgré l'écart (refaire le calcul dans le cas le plus défavorable).
75. (géographie, audit 20) Schéma tiré d'une carte de flux : mesurer chaque flèche sur l'agrandissement et la ranger dans une classe de la légende ; deux flèches de classes différentes n'ont pas la même épaisseur.
76. (géographie, audit 20) Un même nom de région peut couvrir deux ensembles d'un document à l'autre (آسيا avec ou sans le Japon) : le dire à l'élève.
77. (géographie, audit 20) Un sigle d'organisation s'écrit une fois en toutes lettres en arabe ; chaque forme d'intégration porte l'exemple du manuel.
78. (géographie, audit 20) Dans un énoncé, un total mondial et la part d'un groupe ne se collent pas dans la même parenthèse : « 61% من السلع (المجموع العالمي 12490) ».
