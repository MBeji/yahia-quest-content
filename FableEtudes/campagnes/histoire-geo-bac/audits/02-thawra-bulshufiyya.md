# Audit — 02-thawra-bulshufiyya (H02, manuel 207422P00 p. 24-39)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 5 MAJOR, 16 MINOR. Les 30 clés sont justes (30/30 à l'aveugle), aucune seconde réponse défendable.
Pages relues à l'image : 24 à 37 et 324 (p. 38-39 : fiche seulement ; p. 325 : couche texte). Figures rendues : 2, rien ne déborde ; la seconde est fausse sur le fond (M1).

## Les trois vérifications demandées

- **Acier ×6 (cours, notion 6, exemple) : juste.** P. 28, doc. 4 « حصيلة السياسة الاقتصادية الجديدة » : 0.6 (1923) et 3.6 (1927) million de tonnes, 3.6 / 0.6 = 6.
  Années, unité et rattachement à la NEP sont ceux du manuel. Limite : 1923 est la première ligne du tableau, pas le début de la NEP (1921), et 3.6 reste sous
  les 4.5 de la Russie de 1913 (p. 26). « ×6 » mesure une progression depuis 1923, pas un dépassement de l'avant-guerre : le dire (MINOR 9).
- **Électricité « قرابة 10 مرّات » (02-boss Q6) : juste.** P. 31, doc. 6 : 5 (1928) et 48.3 (1940) milliards de kWh, 48.3 / 5 = 9.66. L'énoncé donne les deux
  années. Le terme de comparaison est bien 1928, pas les 2 millions de kW de 1913 (p. 26), autre unité. Bovins : 73.3 → 77.9, soit +6.3 %, « زيادة طفيفة » est exact.
- **Guerre civile 1918-1921 : à garder.** Titre de la leçon « الحرب الأهليّة و«شيوعية الحرب» (1918-1921) » et « انتهت الحرب الأهلية في بداية 1921 » (p. 34), frise (p. 25).
  Seul le titre de la carte (p. 28) porte 1918-1920, et sa légende date l'intervention étrangère de 1918-1921. Aucune question ne porte sur la date de fin : c'est bien.
  **Erreur de la fiche** : la p. 324 (« بين أفريل 1918 ونهاية 1920 ») date le **communisme de guerre**, pas la guerre civile. La contradiction du manuel porte donc surtout
  sur lui. Conséquence dans le chapitre : MINOR 3.

## MAJOR

**M1 — cours.md, notion 7, figure « هرم السوفياتات ».** P. 35 : la base est faite des soviets locaux et « مؤتمر سوفياتات الاتحاد قمّته ». La figure place le congrès au milieu
et met les organes élus au sommet ; elle contredit aussi sa propre légende. Remplacer légende et SVG (rendu vérifié) :

```
::: figure القاعدة سوفياتات محلية، والقمّة مؤتمر سوفياتات الاتحاد الذي ينتخب هيئات الحكم
<svg viewBox="0 0 340 180">
<g fill="#0f6e56" opacity="0.12"><rect x="20" y="116" width="300" height="50" rx="8"/><rect x="180" y="14" width="140" height="62" rx="8"/></g>
<g fill="none" stroke="#0f172a" stroke-width="2"><rect x="20" y="116" width="300" height="50" rx="8"/><rect x="180" y="14" width="140" height="62" rx="8"/><rect x="20" y="14" width="116" height="62" rx="8" stroke-dasharray="5 4"/><path d="M250 116 V76 M180 45 H138 M146 39 L138 45 L146 51"/></g>
<g font-size="14" fill="#0f172a" text-anchor="middle" direction="rtl"><text x="170" y="138">القاعدة : سوفياتات محلية</text><text x="170" y="157">في الأرياف والمدن</text><text x="250" y="41">القمّة : مؤتمر</text><text x="250" y="61">سوفياتات الاتحاد</text><text x="78" y="41">هيئات ينتخبها</text><text x="78" y="61">المؤتمر</text></g>
</svg>
:::
```

**M2 — cours.md, notion 3, tableau « ما خلّفته الحرب », ligne السياسي.** Le refus du tsar est présenté comme un effet de la guerre. P. 33 : « **بينما** تمادى القيصر
نيكولا الثاني في رفض نداءات الليبراليين », attitude simultanée, dans la ligne de l'autocratie. Supprimer la ligne, et remplacer la phrase qui suit le tableau par :
> وفي الأثناء تمادى نيكولا الثاني في رفض نداءات الليبراليين بتكوين مجلس تأسيسي وحكومة ائتلافية، وفضّل الالتحاق بالجبهة تاركا إدارة البلاد إلى زوجته ألكسندرا و«رسبوتين».

**M3 — rappels du cours classés d3, dans le boss et le défi.** `quality-bar.md` : une d3 combine deux notions ou plusieurs étapes. Trois questions recopient une phrase du cours.

(a) **02-boss Q4** = notion 5, « إذ تضرّروا من صلح براست ليتوفسك وتخوّفوا من تسرّب الثورة ». Remplacer par (p. 28 et 34) :
> تبيّن خريطة كتاب التاريخ (1918-1920) تدخّل قوّات بريطانية وفرنسية في روسيا، وانتفاضات شيوعية في ألمانيا والمجر. أيّ ربط بين المعطيين سليم في فقرة عن دوافع الحلفاء؟

- a : شجّع تدخّل الحلفاء في روسيا قيام الانتفاضات في البلدين (`hist.causalite.cause-consequence-inversees`)
- b : تثبت الانتفاضات أنّ البلاشفة حكموا المجر (`hist.document.hors-document`)
- c (clé) : تدعم الانتفاضات فكرة تخوّفهم من انتقال الثورة
- d : يثبت التدخّل أنّ الحلفاء ساندوا الثورة أينما اندلعت (`hist.acteurs.camps-confondus`)

Explication :
> يذكر الكتاب أنّ الحلفاء تخوّفوا من تسرّب الثورة إلى أوروبا، خاصّة بعد ثورات ألمانيا والمجر. فالانتفاضات تغذّي الخوف ولا تنتج عن التدخّل، والحلفاء ساندوا الجيوش البيضاء.

(b) **04-defi Q1** = les « ثلاثة أسئلة توجّه الدرس » en tête du cours, reformulées. Remplacer par (p. 34-35) :
> أنهيت القسم الثاني من المقال بالتخلّي عن السياسة الاقتصادية الجديدة في نهاية 1927. أيّ جملة تصلح انتقالا إلى القسم الثالث؟

- a : وكان القيصر قد اضطهد القوميات، فكيف تأزّم نظامه؟ (`hist.methode.plan-hors-sujet`)
- b (clé) : واتّجه الحكم إلى بناء مجتمع اشتراكي، فما ملامحه؟
- c : ثم أقرّ المؤتمر العاشر ضريبة عينية، فكيف طُبّقت؟ (`hist.chrono.succession-inversee`)
- d : وهكذا عادت الرأسمالية نهائيا، فما آثارها في الأرياف؟ (`hist.notions.generalisation-abusive`)

Explication :
> الانتقال يختم قسما ويفتح ما بعده: بعد 1927 انصرف النظام نحو بناء المجتمع الاشتراكي، وهو موضوع القسم الثالث. الضريبة العينية أقرّت سنة 1921، والرجوع إلى الرأسمالية كان مؤقّتا، واضطهاد القوميات من القسم الأول.

À enseigner, notion 6, fin de la phrase sur 1927 : « وأعلن في نهاية 1927 التخلّي عن هذه السياسة والانصراف نحو بناء المجتمع الاشتراكي. »

(c) **04-defi Q4** = notion 6, « ستالين يريد مواصلتها وتركيز الثورة في روسيا أوّلا ». Remplacer par (p. 28 doc. 3, p. 30 doc. 4) :
> قال لينين في أفريل 1921: «يمكن أن نسخّر الرأسمال الخاصّ لبناء الاشتراكيّة». ومن أهداف المخطّط الخماسي عند ستالين: «منع عودة الرأسمالية من جديد». ماذا تكشف المقارنة؟

- a : تبنّى الزعيمان السياسة نفسها في المرحلتين (`hist.notions.generalisation-abusive`)
- b : دعا ستالين إلى رأسمال خاصّ رفضه لينين (`hist.acteurs.positions-interverties`)
- c (clé) : رأسمالية مسخّرة وقتيا، ثم منع لعودتها
- d : سبق منع الرأسمالية السماح بها سنة 1921 (`hist.chrono.succession-inversee`)

Explication :
> في السياسة الاقتصادية الجديدة رجوع مؤقّت ومحدود إلى الرأسمالية، ثم جاء التخطيط بعد التخلّي عنها ليمنع عودتها. الهدف المعلن هو الاشتراكية في الحالتين، لكنّ الوسيلة تغيّرت.

**M4 — testé, jamais enseigné.** (a) Notion 5, `::: verifie` : la révolte de Cronstadt n'est racontée nulle part avant la question. (b) 04-defi Q5, option a et explication :
« عطل خالصة الأجر » est absent du cours. Ajouts :
- notion 5, après l'exemple (p. 34) :
> وانتهت الحرب الأهلية في بداية 1921، لكنّ بعض الجنود تمرّدوا بدورهم : ففي مارس 1921 نادى جنود قاعدة كرونشتادت البحرية، قرب بتروغراد، بسقوط البلاشفة.
- même `::: verifie`, question (« بحّارة » n'est pas au manuel, qui écrit « تمرّد الجنود ») :
> ما دلالة تمرّد جنود قاعدة كرونشتادت في مارس 1921 ؟
- notion 8, paragraphe « وفي المجتمع » (p. 36), à remplacer en entier :
> وفي المجتمع : تحسين أجور العمال، و8 ساعات عمل في اليوم، وضمانات ضدّ البطالة والمرض وحوادث الشغل، وعلاج مجاني وعطل خالصة الأجر، ومساواة بين الرجل والمرأة، وتعليم مجاني في كلّ المستويات وإجباري في الابتدائي. والحدود : رقابة العمال على المصانع تحوّلت إلى جهاز بيروقراطي ذي امتيازات، ومستوى عيش متواضع مقارنة بالدول الغربية، وحريات متقلّصة وفرض «الواقعية الاشتراكية» في الثقافة.

**M5 — même fait interrogé trois fois, une fois avec la réponse dans le cours.** Le passage de la réquisition à l'impôt et à la vente libre : quiz Q4, 03-revision Q3, 02-boss Q2.
Pour 02-boss Q2, l'ancrage de la notion 6 cite la phrase du même discours qui donne la clé (« يمكن أن نقبل في حدود حرية المبادلات المحليّة »).
Nouvel ancrage (p. 28, doc. 2) :
> بعد المصادرة والمجاعة، أقرّ لينين في مارس 1921 بأنّ «الفلاّحين غاضبون من العلاقات الّتي أقمناها معهم».
> كيف يهدّئهم دون أن يتخلّى عن الاشتراكية ؟

03-revision Q3, à remplacer par (p. 36) :
> في ظلّ تعميم الملكية الاشتراكية في الأرياف كان الفلاح السوفياتي يبيع بأسعار منخفضة ويشتري المواد الصناعية بأسعار مرتفعة. من استفاد من هذا الفارق؟

- a : الكولاك الذين يحتكرون بيع الحبوب (`hist.chrono.phases-confondues`)
- b : المستثمرون الأجانب أصحاب البنوك (`hist.chrono.phases-confondues`)
- c : الفلاحون الذين ارتفعت مداخيلهم (`hist.donnees.lecture-erronee`)
- d (clé) : القطاع الصناعي الذي موّله الفلاحون

Explication :
> يذكر الكتاب أنّ الفلاحين كانوا يموّلون القطاع الصناعي بواسطة هذا الفارق. أمّا البنوك فمؤمّمة، والبيع بسعر منخفض والشراء بسعر مرتفع لا يرفعان دخل الفلاح.

## MINOR

1. **Famine de la collectivisation absente** (notion 8). P. 31, note 1, et frise p. 25. Après « أودى بحياة الملايين » : « منهم، وبقي الإنتاج الفلاحي متواضعا وعرفت البلاد المجاعة في بداية الثلاثينات. »
   Ne pas donner l'année : 1931/1932 p. 31, 1932-1933 p. 25.
2. **Frise arrêtée à 1936** alors que la leçon va jusqu'à 1939 ; manquent 1928 (p. 35) et les procès de Moscou, 1936-1938 (p. 25). Le cours ne date pas non plus les procès : écrire
   « بمحاكمات صورية، خاصّة بين 1936 و1938، طالت… » (p. 31). Légende : « محطّات الدرس من ثورة 1905 إلى محاكمات موسكو، تقرأ من الأعلى إلى الأسفل ». SVG de remplacement (rendu vérifié) en fin de rapport.
3. **resume.md, puce 5** : « شيوعية الحرب (1918-1921) » date la seule politique, que le lexique borne à fin 1920 (p. 324) ; et le manuel parle du spectre de la famine. Remplacer par :
   > - **الحرب الأهلية و«شيوعية الحرب» (1918-1921) :** الجيش الأحمر، مصادرة الفوائض، التشيكا ؛ انتصار، ثم عودة شبح المجاعة وتمرّد كرونشتادت.
4. **Notion 4, décrets** : « كبار الملاكين والكنيسة وعائلة القيصر » oublie la noblesse (p. 34) → « تأميم أراضي كبار الفلاحين والكنيسة والنبلاء وعائلة القيصر ».
5. **Notion 5** : « قامت على أنصار القيصر والمعارضين… «الجيوش البيضاء» » se lit « se sont levées contre ». → « كوّن أنصار القيصر والمعارضون من ليبراليين واشتراكيين «الجيوش البيضاء» بقيادة ضبّاط قيصريين سابقين. »
6. **Notion 5, `::: methode`, exemple** : l'affiche montre Trotski, pas l'armée (p. 29 ; p. 25 : « قائد الجيش الأحمر ومنقذ الثورة ») → « تقدّم تروتسكي، قائد الجيش الأحمر، منقذا للثورة ».
7. **« لأنّ » forcés.** Notion 2, pas 1, tautologie → « انهزمت روسيا أمام اليابان سنة 1905 فاندلعت الثورة، وأجبرت القيصر على بعث **الدّوما** (مجلس النواب). »
   Notion 7, pas 1, cause que le manuel ne donne pas → « في نظر البلاشفة يجسّد هذا التنظيم الديمقراطية المباشرة، بديلا عن الديمقراطية الغربية «البورجوازية». »
8. **Termes exigés p. 38, non expliqués.** « التشيكا » → « جهاز «التشيكا» (الشرطة السياسية) » ; « الغوسبلان » → « «الغوسبلان» (اللجنة الحكومية للتخطيط) » (p. 36) ; soviets, notion 4 → « مجالس منتخبة
   تضمّ العمال والجنود والفلاحين » (p. 27, 35), dont l'explication de quiz Q5 a besoin.
9. **Notion 6, exemple, pas 3** : préciser ce que mesure le calcul → « نربط ذلك بتحسّن الوضع الاقتصادي، **لأنّ** الكتاب يجعله من نتائج هذه السياسة. وهو تطوّر منذ 1923، لا مقارنة بسنة 1913. »
10. **Notion 4, citation** : « وكل السلطة للسوفياتات » garde dans les guillemets le « و » de liaison → « و«كلّ السلطة للسوفياتات» ».
11. **quiz Q6, option d** : « تعاونية سوفياتية » est la définition du kolkhoze, option a : deux options synonymes → « في ملك أحد النبلاء » (18 caractères ; `hist.chrono.phases-confondues`).
12. **02-boss Q1** : « بماذا يفسّر هذا الموقف ضعفها » est incorrect → « كيف يفسّر هذا الموقف ضعفها اللاحق؟ ».
13. **Étiquettes de difficulté** : 02-boss Q1 et Q3 (une phrase du cours, une lecture de série) et 04-defi Q3 valent `difficulty: 2` ; les placer en tête de leur exercice pour garder la rampe.
14. **04-defi Q6, option b** : « ثلاث شخصيات » compte trois personnages, l'affiche en montre d'autres à l'arrière-plan (p. 37) → « في صدارة الرسم ثلاث شخصيات، وتحتها نجمة حمراء » (l'explication reste valable).
15. **Décimales** : « 1,7 مليون » (notion 3, résumé) contre 0.6, 3.6, 1.7 %, 61.5 % ailleurs → « 1.7 مليون ».
16. **chapter.json, sources** : « التجار والصناعيين » (النيبمان) vient du lexique, p. 325, hors des pages 24-39 citées → « ص 24-39، والمعجم ص 324-325 ».

## Erreurs de la fiche (parts/H02.md)

- Anomalie « Guerre civile » : la citation de la p. 324 concerne شيوعيّة الحرب. Écrire : « Communisme de guerre : 1918-1921 au titre p. 34, entre avril 1918 et fin 1920 au lexique p. 324. »
- Les tableaux et citations repris par le chapitre sont conformes à l'image.

## Leçons de l'audit du chapitre 01

| Leçon | État |
|---|---|
| 1. Plan du manuel | respectée |
| 2. Termes du manuel | un écart : « بحّارة » (M4) |
| 3. Pas de typologie ajoutée | respectée |
| 4. Causes établies | M2, MINOR 7 |
| 5. Tout fait testé enseigné | M4 |
| 6. Pas de vocabulaire du patron | respectée |
| 7. Pas de piège répété ni d'exemple rejoué | M3, M5 |
| 8. Périmètre des chiffres, 60 lignes | respectée (47 lignes au plus) ; précision en MINOR 9 |

## Nombres contrôlés

- 01-pratique Q1 : 159 / 68 = 2.3 ; 2 / 8 = un quart ; 65 %, 29 %, 5 % et 15.7 % conformes p. 26 (1913).
- 02-boss Q3 : 57.4, 74.7, 72.8 et 13, 17, 32 conformes p. 28 ; seule baisse, céréales 1925-1927. Q6 : voir plus haut.
- Kolkhozes : 1.7, 61.5 et 93 % conformes p. 31. Sovkhozes 1937 (douteux) : non utilisés, à raison.
- 800 000 km², un quart de la population, 3/4 du territoire, 300 000 → 1,5 million de soldats, 60 000 → 2,5 millions d'adhérents, 11 et 15 républiques : conformes p. 34-35.

## Forme

- Clé la plus longue 6/30 (20 %, au plafond), la plus courte 6/30. Après les remplacements ci-dessus : 5/30 et 6/30.
- « Citations absentes » de `controle.py` : trois énoncés de sujet ou d'élève fictif, sans problème. Aucun doublon avec le chapitre 01.

## Annexe — frise de remplacement (MINOR 2)

```
<svg viewBox="0 0 340 420">
<path d="M236 24 V398" fill="none" stroke="#0f172a" stroke-width="2"/>
<g fill="#0f6e56"><circle cx="236" cy="24" r="5"/><circle cx="236" cy="58" r="5"/><circle cx="236" cy="92" r="5"/><circle cx="236" cy="126" r="5"/><circle cx="236" cy="160" r="5"/><circle cx="236" cy="194" r="5"/><circle cx="236" cy="228" r="5"/><circle cx="236" cy="262" r="5"/><circle cx="236" cy="296" r="5"/><circle cx="236" cy="330" r="5"/><circle cx="236" cy="364" r="5"/><circle cx="236" cy="398" r="5"/></g>
<g font-size="13" font-weight="700" fill="#0f172a" text-anchor="middle" direction="ltr">
<text x="292" y="29">1905</text>
<text x="292" y="63">02/1917</text>
<text x="292" y="97">10/1917</text>
<text x="292" y="131">03/1918</text>
<text x="292" y="165">1918-1921</text>
<text x="292" y="199">03/1921</text>
<text x="292" y="233">12/1922</text>
<text x="292" y="267">01/1924</text>
<text x="292" y="301">1927</text>
<text x="292" y="335">1928</text>
<text x="292" y="369">1936</text>
<text x="292" y="403">1936-1938</text>
</g>
<g font-size="14" fill="#0f172a" text-anchor="middle" direction="rtl">
<text x="112" y="29">ثورة أولى وبعث الدوما</text>
<text x="112" y="63">ثورة فيفري</text>
<text x="112" y="97">ثورة أكتوبر</text>
<text x="112" y="131">صلح براست ليتوفسك</text>
<text x="112" y="165">الحرب الأهلية</text>
<text x="112" y="199">إقرار السياسة الاقتصادية الجديدة</text>
<text x="112" y="233">قيام الاتحاد السوفياتي</text>
<text x="112" y="267">وفاة لينين</text>
<text x="112" y="301">التخلّي عن السياسة الجديدة</text>
<text x="112" y="335">تعميم الاشتراكية في الأرياف</text>
<text x="112" y="369">دستور جديد</text>
<text x="112" y="403">محاكمات موسكو</text>
</g>
</svg>
```
