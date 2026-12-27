# Audit — 33-ia-makana-alamiyya (G14, manuel 206422P02 p. 164-172 ; glossaire p. 314-316)

Verdict : **ne part pas** en l'état. 2 BLOCKER, 5 MAJOR, 9 MINOR ; tous les remplacements sont prêts.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant toute clé et avant d'ouvrir le cours ; 30 réponses sur 30 conformes, aucune double réponse défendable.
Pages lues à l'image : tome 2, p. 164 à 172, 179 à 181, 314 à 316 ; tome 1, p. 6, 32, 35, 88, 104, 109 et 113. Dans la fiche seulement : G17 (dépendance énergétique).
Chapitre livré : `content:check`, `qa:strict` et `figures:check` sans erreur ; clé la plus longue 2/23 (9 %), la plus courte 4/23 (17 %).
Remplacements appliqués ensemble sur une copie hors dépôt (chaque ancien texte figure une seule fois) : clé la plus longue 2/23 (9 %), la plus courte 3/23 (13 %) ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons` et `prettier --check` sans erreur ; 390 px : page et tableaux sans débordement.
Non fait : `check-overflow.mjs` ne se lance pas ici (navigateur Playwright attendu absent) ; les quatre SVG ont été contrôlés à l'œil dans un rendu à 390 px.

## Les vérifications demandées

- **Tableaux et graphiques** : docs 1 à 11, 14 et 15, toutes les valeurs, années, unités et sources reprises sont conformes à l'image. Le `*` « دون المبادلات بين الأعضاء » porte sur les docs 1, 2 et 3 ; les docs 4 et 5 ne l'impriment pas (échanges « الخارجية »).
- **SVG** : barres recalculées et justes (2282 = 130 unités, 917 = 52.2 ; 22.3 % = 245.3) ; parts de monnaies et ordre des facteurs conformes au doc 8 et à la p. 172. La leçon n'a aucune carte.
- **Calculs refaits, justes** : déficits 132, 43, 93, 241, 357 ; +1365 et +1140 ; 9.1 et 2.7 points ; 1334 et 1067 ; 254.5 / 548.5 = 46 %. À corriger : B1, m9.
- **Citations** : Hulsman, Dehove, « تأبيد الانقسام », « ملحّة », « هزيلة » verbatim ; « السياسة المشتركة » ne l'est pas (m8).
- **Chapitres 19 à 32** : un doublon (M4). Avec le 27 : aucune question commune, chiffres communs identiques (548.5 et 44.7 %, 60 % des réserves, 28.8 contre 67.5). Pas d'empiètement sur G13, G15, G16 ni G17.
- **Neuf notions** pour un plafond de huit : même nombre qu'aux chapitres 20, 22 à 25 et 27, notions de 40 à 54 lignes ; pas de correction demandée.

## Les points à trancher

| Discordance | Réelle ? | Conduite |
| --- | --- | --- |
| Deux tiers des recettes (p. 171) | oui, même année et même source p. 6 : 132.7 / 320 = 41.5 % | garder, dire quoi écrire (m9) |
| Déficit « stable » (p. 170) | en partie : durable oui, constant non | reformuler (m2), distracteur retiré (M3) |
| Flux entrants « 1/2 » (p. 171) | oui ; 458.8 / 1141 (tome 1 p. 32) = 40.2 %, proche de 41.6 % | garder tel quel |
| Énergie « خمس » (p. 170) | oui, petit écart : 24.2 % | une parenthèse (m2) |
| Parts d'aide | oui, mais le chiffre faux est 50.2 %, pas 24 % ni 8 % | **B1** |
| Parts militaires du PIB | oui, inversion démontrée par la p. 88 | m3 |
| Rang des importations | oui, et il se tranche : UE première en bloc | m2 |

Trop nombreuses ? Non, une fois allégées : chacune tient en une phrase dans sa notion, avec quoi écrire. Après correction, aucune n'est dans un retenir, dans le résumé ni dans une question.

**Quiz Q3 (caricature)** : à garder. La clé est la seule défendable : titre du doc 16 (« للحدّ من الخطر الأوروبي »), encadré (« فك الارتباط ») et p. 172 (« تأبيد الانقسام ») vont dans le même sens. À corriger (m4) : le drapeau américain est planté au milieu de l'aimant, non peint dessus ; les étoiles ne partent pas « واحدة واحدة », huit sont déjà détachées et huit restent ; la seconde main (« أوروبا ») manque au cours ; l'idée s'attribue au dessinateur, avec la source.

**À ajouter aux « Anomalies » de `parts/G14.md`** : (audit 33) n° 2, à corriger : c'est 50.2 % qui est faux, non 24 % ni 8 % ; l'aide mondiale de 2009 est de 120 milliards (t. 1 p. 35, doc 9), donc États-Unis 24 %, Japon 7.9 %, UE 56.3 % ; le t. 1 p. 109 imprime aussi 24 % ; n° 1, inversion démontrée : 548.5 = 1.73 % donnerait un PIB américain de 31 705 milliards, contre 14 256 en 2009 (t. 1 p. 88) ; n° 3, confirmé par le t. 1 p. 32 (458.8 sur 1141 = 40.2 %) ; n° 5, « استقراره » peut signifier durable ; doc 1, rang 2 des importations impossible avec 18.3 % puisque les États-Unis sont 2ᵉ avec 17.4 % (t. 1 p. 104) : l'UE est première en bloc ; p. 170, « خمس » du déficit américain ne se vérifie pas en 2008 (357 sur environ 886, calculé des parts p. 104 et 164, soit 40 %) ; p. 171, deux tiers des recettes pour l'Espagne, l'Italie et la France contre 132.7 sur 320 (41.5 %, t. 1 p. 6) ; doc 6, totaux mondiaux implicites (1334 sortants en 2000) différents de ceux de la CNUCED (1244, t. 1 p. 32) ; doc 16, huit étoiles détachées à la fois et huit restantes, drapeau américain planté entre les branches de l'aimant ; p. 172, « أوروبا الجديدة / العجوز » sans auteur : ne pas l'attribuer aux Européens.

## BLOCKER

### B1 — l'élève apprend à rejeter les deux parts justes et à retenir la seule fausse. Le cours dit que 24 % (États-Unis) et 8 % (Japon) « ne concordent pas » et garde 50.2 % pour l'UE, repris dans l'exemple résolu, le retenir et le résumé. Le troisième chiffre qui départage existe et le chapitre renvoie déjà à cette page : tome 1, p. 35, doc 9, aide mondiale 2009 = **120 milliards**. 28.8 / 120 = 24 % ; 9.5 / 120 = 7.9 % ; 67.5 / 120 = 56.25 %. Le chiffre contredit est donc 50.2 % (p. 167). « بما يفوق نصف » (p. 171) reste vrai.

`cours.md` — remplacer :
```
**المساعدة (2009)** : الاتحاد 67.5 مليار دولار (50.2% من مساعدات المانحين، 0.44% من ناتجه القومي)، والولايات المتحدة 28.8 (0.21%)، واليابان 9.5 (0.18%). وحصّتا البلدين المطبوعتان (24% و8%) لا تتوافقان مع هذه القيم (حسابنا : نحو 21% و7%) : اكتب المبالغ.
```
par :
```
**المساعدة (2009)** : الاتحاد 67.5 مليار دولار (0.44% من ناتجه القومي)، والولايات المتحدة 28.8 (0.21%)، واليابان 9.5 (0.18%). ومجموع المساعدة في العالم 120 مليارا (درس الأدفاق المالية، ص 35) : فحصّة الولايات المتحدة 24% وحصّة اليابان 8%، كما في الجدول. أمّا حصّة الاتحاد فتساوي بالحساب نفسه 56.3%، لا 50.2% المطبوعة : اكتب «أكثر من نصف المساعدات»، كما يقول النصّ.
```

`cours.md` — remplacer :
```
2. أذكر الحصّة : 50.2% من مساعدات المانحين.
```
par :
```
2. أذكر الحصّة : أكثر من نصف مساعدات العالم (67.5 من 120).
```

`cours.md` — remplacer :
```
مساعدة 67.5 مليار، نصف مساعدات المانحين.
```
par :
```
مساعدة 67.5 مليار، أكثر من نصف مساعدات العالم.
```

`resume.md` — remplacer :
```
مساعدة 67.5 مليار دولار، أي 50.2% من مساعدات المانحين.
```
par :
```
مساعدة 67.5 مليار دولار، أي أكثر من نصف مساعدات العالم.
```

`exercices/04-defi.json` — remplacer :
```
37.5% من عائدات السياحة العالمية، ونصف مساعدات المانحين
```
par :
```
37.5% من عائدات السياحة، وأكثر من نصف مساعدات العالم
```

### B2 — quiz Q6 : « وصف الأوروبيون انقساما بينهم بـ… » attribue les deux expressions aux Européens. Le manuel (p. 172) dit seulement que la division « خلق أزمة سياسية بين "أوروبا الجديدة" و"أوروبا العجوز" », sans auteur. Attribution absente de la page, et inexacte dans les faits. La clé dit aussi « في العراق والخليج » ; la page : « حربي الخليج الثانية (1991) والثالثة (2003) ».

`quiz.json` — remplacer :
```
وصف الأوروبيون انقساما بينهم بـ«أوروبا الجديدة» و«أوروبا العجوز». على ماذا اختلفوا؟
```
par :
```
يتحدّث الكتاب عن أزمة سياسية بين «أوروبا الجديدة» و«أوروبا العجوز». على ماذا انقسمت أقطار الاتحاد؟
```

`quiz.json` — remplacer :
```
على مساندة السياسة الأمريكية في العراق والخليج
```
par :
```
على مساندة السياسة الأمريكية في حربي الخليج
```

## MAJOR

### M1 — boss Q1 : la clé est la phrase de méthode du cours (« أبدأ بالقوة… ثم الحدود… ثم العوامل »), règle 128. Sujet changé : il suit les deux consignes de la p. 169, et chaque plan faux a un défaut nommable.

`exercices/02-boss.json` — remplacer :
```
موضوع المقال: «الاتحاد الأوروبي قوة غير مكتملة». أيّ تخطيط يعالجه كاملا؟
```
par :
```
موضوع المقال: «محدودية الحضور الجغراسياسي للاتحاد الأوروبي: مظاهرها وعواملها». أيّ تخطيط يعالجه كاملا؟
```

`exercices/02-boss.json` — remplacer :
```
مظاهر قوته الاقتصادية، ثم حدوده الجغراسياسية وأسبابها
```
par :
```
ضعف التأثير السياسي والعسكري، ثم أسبابه داخليا وخارجيا
```

`exercices/02-boss.json` — remplacer :
```
مظاهر قوته التجارية، ثم قوته المالية والسياحية وفي المساعدة
```
par :
```
انقسام الأعضاء في حربي الخليج، ثم محدودية المهامّ العسكرية
```

`exercices/02-boss.json` — remplacer :
```
ضعفه السياسي والعسكري، ثم أسبابه الداخلية والخارجية
```
par :
```
المصالح القطرية وتقاليد الحياد، ثم السعي الأمريكي إلى الانقسام
```

`exercices/02-boss.json` — remplacer :
```
قدرته الصناعية والفلاحية، ثم مراحل توسّعه المتتالية
```
par :
```
قوّته التجارية والمالية، ثم ضعف تأثيره السياسي والعسكري
```

`exercices/02-boss.json` — remplacer :
```
العبارة تفترض قوة ونقصا معا. من يقتصر على التجارة والمال يترك النقص، ومن يبدأ بالضعف وأسبابه يهمل القوة، والإنتاج والتوسّع موضوع آخر.
```
par :
```
يطلب الموضوع المظاهر ثم العوامل. تخطيط الانقسام والمهامّ يقف عند المظاهر، وتخطيط المصالح والسعي الأمريكي يقف عند العوامل، وتخطيط القوّة التجارية يخرج عن الموضوع في قسمه الأوّل ولا يذكر العوامل.
```

### M2 — défi Q4 : interroge l'opinion de Hulsman sur la politique étrangère, que ni le cours ni l'énoncé ne donnent (le cours ne reprend que son volet militaire). Et l'opinion de Dehove (« ديهوف ») est tronquée : les raisons des « أطلنطيين » et de la minorité, que la p. 167 donne toutes deux, manquent (règle 50) ; la division concerne « بقية الدول الأعضاء », non la force européenne.

`cours.md` — remplacer :
```
على حملة في أيّ نقطة من العالم دون النقل الأمريكي.
```
par :
```
على حملة في أيّ نقطة من العالم دون النقل الأمريكي. وسياسيا يرى أنّ مسألة الحرب والسلام تكشف «الغياب المطلق للتنسيق بين الأوروبيين».
```

`cours.md` — remplacer :
```
؛ ويرى أنّ قوّته في السياسة الخارجية قوة بعض أقطاره، وأنّها منقسمة بين «أطلنطيين» وأقلية تقودها فرنسا.
```
par :
```
؛ ويرى أنّ القوّة الأوروبية في السياسة الخارجية تكمن في بعض الأقطار، وأنّ بقية الأعضاء منقسمون : «أطلنطيون» كثر تقودهم المملكة المتحدة ويخشون انكشافا أمنيا إن ابتعدوا عن الولايات المتحدة، وأقلية تقودها فرنسا ترفض التبعية الأمنية لها وترغب في قطب دفاعي أوروبي داخل الحلف الأطلسي.
```

`exercices/04-defi.json` — remplacer :
```
رأيان: هولسمان (2003) عن الدفاع والسياسة الخارجية، وديهوف (2005) عن الديبلوماسية. ما المشترك بينهما؟
```
par :
```
يرى هولسمان (2003) في مسألة الحرب والسلام «الغياب المطلق للتنسيق بين الأوروبيين»، ويكتب ديهوف (2005): «أمّا على المستوى الديبلوماسي فإن الاتحاد الأوروبي لا وجود له!». على أيّ حكم يلتقيان؟
```

`exercices/04-defi.json` — remplacer :
```
الثقة ببروز أوروبا قوة عظمى في الأمد القريب
```
par :
```
للاتحاد ديبلوماسية موحّدة ينقصها السلاح فقط
```

`exercices/04-defi.json` — remplacer :
```
ردّ الضعف كلّه إلى عجز الميزان التجاري
```
par :
```
الولايات المتحدة وحدها سبب الضعف الأوروبي
```

`exercices/04-defi.json` — remplacer :
```
الإشادة بنجاح السياسة الخارجية المشتركة
```
par :
```
وزن الأقطار الكبرى يغني عن سياسة مشتركة
```

`exercices/04-defi.json` — remplacer :
```
ضعف التنسيق والتأثير الأوروبي في القضايا الدولية
```
par :
```
لا يتصرّف الاتحاد طرفا موحّدا في السياسة الدولية
```

`exercices/04-defi.json` — remplacer :
```
يتحدّث هولسمان عن غياب التنسيق في مسألة الحرب والسلام، وديهوف عن ضعف التأثير الديبلوماسي. ولا يثق أيّ منهما ببروز قريب، ولا يردّ الضعف إلى التجارة.
```
par :
```
الأوّل ينفي التنسيق والثاني ينفي الوجود الديبلوماسي، فكلاهما ينفي الفعل الموحّد. ولا يذكر المقتطفان سببا أمريكيا، ولا يقولان إنّ الأقطار الكبرى تعوّض السياسة المشتركة. وهما رأيان ينسبان إلى صاحبيهما.
```

### M3 — pratique Q1 : le distracteur « استقرار العجز » est la phrase même du manuel (p. 170) que le cours signale comme discordante (règle 126) : l'élève qui a lu son livre est puni. En part des importations, 14.4 % en 2000 et 15.6 % en 2008, il aurait même un argument.

`exercices/01-pratique.json` — remplacer :
```
استقرار العجز رغم نموّ المبادلات
```
par :
```
نموّ الصادرات مع تراجع الواردات
```

`exercices/01-pratique.json` — remplacer :
```
فلا فائض ولا استقرار بين السنتين.
```
par :
```
فلا فائض، ولا تراجع في أيّ من الاتجاهين.
```

### M4 — quiz Q2 : trois des quatre paires (دفق صادر، دفق وارد، رصيد) rejouent l'appariement du quiz du chapitre 21, la quatrième (احتياطي الصرف) une question du quiz du chapitre 24. Nouvel appariement, propre à la leçon.

`quiz.json` — remplacer :
```
صِل كلّ مفهوم مالي بمعناه.
```
par :
```
صِل كلّ معطى بوجه المكانة العالمية الذي يقيسه.
```

`quiz.json` — remplacer :
```
"text": "الأدفاق الصادرة"
```
par :
```
"text": "26.9% من صادرات الخدمات في العالم سنة 2008"
```

`quiz.json` — remplacer :
```
"text": "الأدفاق الواردة"
```
par :
```
"text": "رصيد صادر قدره 9689.6 مليار دولار سنة 2009"
```

`quiz.json` — remplacer :
```
"text": "الرصيد"
```
par :
```
"text": "30% من احتياطي الصرف في العالم سنة 2003"
```

`quiz.json` — remplacer :
```
"text": "احتياطي الصرف"
```
par :
```
"text": "7000 عسكري في البوسنة والهرسك سنة 2004"
```

`quiz.json` — remplacer :
```
"text": "ما تراكم من استثمارات إلى تاريخ معيّن"
```
par :
```
"text": "وزن اليورو بين العملات"
```

`quiz.json` — remplacer :
```
"text": "استثمارات تغادر الاتحاد خلال فترة"
```
par :
```
"text": "مكانة تجارية"
```

`quiz.json` — remplacer :
```
"text": "عملات أجنبية تخزنها البنوك المركزية"
```
par :
```
"text": "حضور عسكري خارج حدوده"
```

`quiz.json` — remplacer :
```
"text": "استثمارات تدخل الاتحاد خلال فترة"
```
par :
```
"text": "ملكية شركاته بالخارج"
```

`quiz.json` — remplacer :
```
الدفق حركة خلال فترة، ويكون صادرا أو واردا، والرصيد تراكم في تاريخ معيّن، أمّا احتياطي الصرف فمخزون البنوك المركزية من العملات الصعبة.
```
par :
```
الرصيد الصادر ما تراكم من استثمارات الشركات الأوروبية بالخارج، لا ما خرج في سنة. واحتياطي الصرف مخزون البنوك المركزية من العملات، فيقيس وزن اليورو. وصادرات الخدمات مبادلات تجارية، وعدد الجنود يخصّ الحضور العسكري.
```

### M5 — dernière notion : « العملاق الاقتصادي قزما في السياسة والسلاح ؟ (صياغة منّا) » est un jugement de notre main sur un sujet politique, absent du manuel, et contredit le `::: piege` de la même notion (« لا تعني ضعيفة »).

`cours.md` — remplacer :
```
لماذا يبقى العملاق الاقتصادي قزما في السياسة والسلاح ؟ (صياغة منّا)
```
par :
```
لماذا يبقى حضور الاتحاد الجغراسياسي محدودا رغم قوّته الاقتصادية ؟
```

## MINOR

### m1 — « الاتحاد هنا هو اتحاد الكتاب : 27 قطرا » s'étend à toutes les séries, alors qu'elles partent de 1990 et que les 27 datent de 2007 (p. 181) ; aucun document ne dit l'ensemble retenu.

`cours.md` — remplacer :
```
الاتحاد هنا هو اتحاد الكتاب : 27 قطرا (درس البناء الأوروبي المشترك، ص 181)، والمملكة المتحدة من أعضائه.
```
par :
```
الاتحاد في الكتاب 27 قطرا منذ 2007 (درس البناء الأوروبي المشترك، ص 181)، والمملكة المتحدة من أعضائه. ولا تذكر وثائق الدرس عدد الأقطار المعتمد في أرقام ما قبل 2007.
```

### m2 — trois discordances allégées, une phrase retirée. Rang des importations : il se tranche (18.3 % > 17.4 %, le chapitre 27 donne la même lecture). Énergie : une parenthèse suffit. « استقراره » peut vouloir dire durable : dire les deux. « خمس عجز الولايات المتحدة » : à retirer, car d'après les parts p. 104 et 164 le déficit américain de 2008 vaut environ 886 milliards, et 357 en font 40 %, non 20 % ; une discordance de plus n'apporterait rien à l'élève.

`cours.md` — remplacer :
```
**رتبة الواردات :** يضع الجدول الاتحاد ثانيا بـ18.3%، ويعطي جدول درس النفوذ الأمريكي (ص 104) الولايات المتحدة المرتبة 2 أيضا بـ17.4% (2008). اذكر الحصة 18.3% ولا تبن حجّتك على هذه الرتبة.
```
par :
```
**رتبة الواردات :** يطبع الجدول المرتبة 2 للاتحاد بـ18.3%، ويطبع جدول النفوذ الأمريكي (ص 104) المرتبة 2 للولايات المتحدة بـ17.4% (2008). وبما أنّ 18.3% أكبر، فالاتحاد أوّل مورّد إذا عُدّ كتلة واحدة : اكتب «18.3%، قبل الولايات المتحدة».
```

`cours.md` — remplacer :
```
يقول النصّ «قرابة خمس» ؛ اكتب 24.2% كما في الجدول.
```
par :
```
(ويقرّبها النصّ إلى الخمس.)
```

`cours.md` — remplacer :
```
 ؛ ولا يمثّل سوى خمس عجز الولايات المتحدة حسبه، وتغطّيه
```
par :
```
 ؛ وتغطّيه
```

`cours.md` — remplacer :
```
ويطبع النصّ أنّه مستقرّ، لكنّ الرسم يبيّنه يتّسع من 2002 إلى 2008 : اكتب أنّه اتّسع.
```
par :
```
ويتحدّث النصّ عن «استقراره» : هو موجود في كلّ سنوات الرسم، لكنّ قيمته ليست ثابتة. اكتب «عجز متواصل، اتّسع من 2002 إلى 2008».
```

### m3 — parts militaires du PIB : l'inversion se démontre (PIB américain 14256 milliards en 2009, tome 1 p. 88), il faut le dire (règle 109).

`cours.md` — remplacer :
```
**رقمان لا تعتمدهما :** حصة النفقات من الناتج مطبوعة 4.21% للاتحاد و1.73% للولايات المتحدة، وتبدوان مقلوبتين : فاذكر المبالغ والحصص العالمية.
```
par :
```
**رقمان لا تعتمدهما :** حصة النفقات من الناتج مطبوعة 4.21% للاتحاد و1.73% للولايات المتحدة، والأرجح أنّهما مقلوبتان : لو كانت 548.5 مليارا 1.73% من الناتج الأمريكي لفاق هذا الناتج 31 ألف مليار، وهو 14256 مليارا سنة 2009 (درس القوة الإنتاجية الأمريكية، ص 88). اذكر المبالغ والحصص العالمية.
```

`chapter.json` — remplacer :
```
206422P01 ص 6 و32 و35 و104
```
par :
```
206422P01 ص 6 و32 و35 و88 و104
```

### m4 — quiz Q3 et cours, caricature : voir plus bas.

`quiz.json` — remplacer :
```
يصوّر رسم كاريكاتوري (2003) يدا تمسك مغناطيسا بعلم أمريكي يجذب نجوم علم الاتحاد الأوروبي فتنفصل واحدة واحدة. أيّ فكرة يعبّر عنها؟
```
par :
```
رسم كاريكاتوري (كوريي أنترناسيونال، 2003): يد تمسك مغناطيسا كبيرا في وسطه العلم الأمريكي، ونجوم علم الاتحاد الأوروبي تنفصل عنه وتنجذب إليه. أيّ فكرة ينقلها الرسّام؟
```

`quiz.json` — remplacer :
```
الأقطار تُجتذب واحدا واحدا فيضعف تماسك المجموعة، لا يتعمّق.
```
par :
```
النجوم التي تغادر العلم ترمز إلى أقطار تُجتذب فيضعف تماسك المجموعة. وهذا رأي الرسّام، يُنسب إليه.
```

`cours.md` — remplacer :
```
ويصوّرها رسم كاريكاتوري (2003) : يد تمسك مغناطيسا بعلم أمريكي يجذب نجوم علم الاتحاد فتنفصل واحدة واحدة.
```
par :
```
ويصوّرها رسم كاريكاتوري (كوريي أنترناسيونال، 2003) : يد تمسك مغناطيسا كبيرا في وسطه العلم الأمريكي، ويد كُتب على كمّها «أوروبا» تمسك علم الاتحاد، ونصف نجومه تقريبا انفصل نحو المغناطيس.
```

### m5 — boss Q5 (d3) : la seule option en % du PNB répond à « قياسا بثروته », lecture directe. La question corrige maintenant un raisonnement.

`exercices/02-boss.json` — remplacer :
```
مساعدات التنمية سنة 2009: الاتحاد 67.5 مليار دولار (0.44% من ناتجه القومي)، الولايات المتحدة 28.8 (0.21%)، اليابان 9.5 (0.18%). أيّ معطى يثبت أنّ جهده أكبر قياسا بثروته؟
```
par :
```
مساعدات التنمية سنة 2009: الاتحاد 67.5 مليار دولار (0.44% من ناتجه القومي)، الولايات المتحدة 28.8 (0.21%)، اليابان 9.5 (0.18%). يقول طالب: «الولايات المتحدة تبذل ثلاثة أمثال جهد اليابان». أيّ ردّ يقيس الجهد بالثروة؟
```

`exercices/02-boss.json` — remplacer :
```
مبلغ 67.5 مقابل 28.8 و9.5 مليار دولار
```
par :
```
الجهدان متباعدان: بين المبلغين 19.3 مليار دولار
```

`exercices/02-boss.json` — remplacer :
```
نسبة 0.44% مقابل 0.21% و0.18%
```
par :
```
الجهدان متقاربان: 0.21% و0.18% من الناتج القومي
```

`exercices/02-boss.json` — remplacer :
```
مجموع ما قدّمه يفوق مبلغي البلدين معا
```
par :
```
الجهدان ضعيفان: مجموعهما دون ما يقدّمه الاتحاد
```

`exercices/02-boss.json` — remplacer :
```
مرتبته الأولى في قائمة المانحين بالعالم
```
par :
```
الجهد الأمريكي أكبر: هي أوّل بلد مانح منفرد بالعالم
```

`exercices/02-boss.json` — remplacer :
```
قياس الجهد بالثروة يقتضي نسبة المساعدة من الناتج القومي. أمّا المبالغ والمرتبة فتقيس الحجم المطلق، وقد يكبر المبلغ لمجرّد كبر الاقتصاد.
```
par :
```
المبلغ الأمريكي نحو ثلاثة أمثال الياباني، لكنّ الاقتصاد الأمريكي أكبر أيضا. وقياس الجهد بالثروة يقتضي النسبة من الناتج القومي، وهي متقاربة. أمّا الفارق بالمليارات والمرتبة ومبلغ الاتحاد فتقيس الحجم لا الجهد.
```

### m6 — boss Q3 : les totaux 1334 et 1067 sortent des parts de l'OCDE (p. 165) ; le chapitre 21 enseigne 1244 pour 2000 (CNUCED, tome 1 p. 32). La clé tient dans les deux cas.

`exercices/02-boss.json` — remplacer :
```
فالمجموع العالمي قلّ بنسبة أكبر (من نحو 1334 إلى 1067 مليارا).
```
par :
```
فالمجموع العالمي قلّ بنسبة أكبر (من نحو 1334 إلى 1067 مليارا، حسابا من نسب هذه الوثيقة وحدها).
```

### m7 — deux manques : le gros du **stock** européen reste aux États-Unis (p. 171), et « قوّة عالمية عظمى », terme de la conclusion, a une définition officielle (p. 315).

`cours.md` — remplacer :
```
والوثيقة لا تعطي إلا «أمريكا» كلّها.
```
par :
```
والوثيقة لا تعطي إلا «أمريكا» كلّها. ويضيف أنّ القسط الأوفر من رصيد الاستثمار الأوروبي الصادر ما زال في الولايات المتحدة.
```

`cours.md` — remplacer :
```
**سياسة الجني الانتقائي** (الكتاب، ص 169، باختصار)
```
par :
```
**قوّة عالمية عظمى** (مصطلحات الكتاب، ص 315، باختصار) : بلد يملك كلّ مقوّمات القوّة، ومظاهر القوّة الاقتصادية والنفوذ المالي والنقدي والجغراسياسي (الثقافي والإيديولوجي والعسكري).
**سياسة الجني الانتقائي** (الكتاب، ص 169، باختصار)
```

### m8 — langue, guillemets non verbatim, en-têtes ambigus du premier tableau.

`cours.md` — remplacer :
```
يبيع أقطار الاتحاد بعضها لبعض كثيرا.
```
par :
```
تبيع أقطار الاتحاد بعضها لبعض كثيرا.
```

`cours.md` — remplacer :
```
داخل الاتحاد تتقدّم بقية الأعضاء، وبين
```
par :
```
داخل الاتحاد تتقدّم على بقية الأعضاء، وبين
```

`cours.md` — remplacer :
```
لكنّ «السياسة المشتركة» أعطت نتائج «هزيلة».
```
par :
```
لكنّ «السياسة الخارجية والأمنية المشتركة» أفضت إلى نتائج «هزيلة» حسب النصّ.
```

`cours.md` — remplacer :
```
| 2008 (دون المبادلات الداخلية) | من الصادرات | الرتبة | من الواردات | الرتبة |
```
par :
```
| 2008 (دون المبادلات الداخلية) | من صادرات العالم | الرتبة | من وارداته | الرتبة |
```

### m9 — 132.7 / 320 = 41.5 % (règle 18), et dire quoi écrire.

`cours.md` — remplacer :
```
أي 132.7 من 320 (قرابة 41%) : لا تكتب «الثلثين».
```
par :
```
أي 132.7 من 320 (41.5%) : اكتب «أكثر من خُمسي العائدات»، لا «الثلثين».
```

## Chapitre 27

**Aucune erreur, rien à remplacer.** Lu à l'image : tome 1 p. 109, doc 16 : 10 milliards et 18.5 % en 2000, 28.8 et 24 % en 2009 (OECD) ; tome 2 p. 167, doc 11 : 28.8 et 24 % aussi. Les deux pages concordent, et le tome 1 p. 35 donne l'aide mondiale : 120 milliards en 2009, donc 28.8 / 120 = 24 % exactement. Les « environ 21 % » viennent de 67.5 = 50.2 %, et c'est cette part de l'UE qui est fausse.

- Défi Q1 (`04-defi.json`) : fondée sur des chiffres justes. Son explication (« نحو 54 مليارا سنة 2000 و120 سنة 2009 ») retrouve le total de la p. 35 ; pour 2000, 54 est cohérent avec les 52 de 2001. La clé tient, même dans l'hypothèse contraire : avec 134.5 milliards, le reste passerait de 44 à 106 milliards, toujours en hausse.
- Cours, tableau de l'aide et « المانح الأوّل » : justes ; 67.5 y est donné sans la part de 50.2 %.

## Règles nouvelles

- Quand plusieurs parts d'un même tableau ne concordent pas, calculer le total que chacune implique : les parts qui donnent le même total se confirment, et celle qui est seule est la suspecte, même si c'est celle du sujet de la leçon.
- Avant de soupçonner un chapitre publié à cause d'un chiffre d'une autre leçon, chercher le total mondial dans la leçon générale (أدفاق) : il départage les deux.
- Une expression que le manuel cite sans auteur ne reçoit pas d'auteur dans l'énoncé.
- Une question sur l'avis d'un auteur donne l'extrait dans l'énoncé, ou le cours donne la partie de l'avis qu'elle interroge, pas seulement une autre partie du même texte.
