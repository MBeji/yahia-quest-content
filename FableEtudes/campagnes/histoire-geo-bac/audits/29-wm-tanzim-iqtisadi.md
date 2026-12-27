# Audit — 29-wm-tanzim-iqtisadi (G10, manuel 206422P01 p. 124-133 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 6 MAJOR, 3 MINOR.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant toute clé et avant d'ouvrir le chapitre ; 30 réponses sur 30 conformes. Trois hésitations sans le cours, qu'il tranche : quiz Q3 (ordre entre 1978 et les années 1980), quiz Q4 (banques et transport), révision Q4.
Pages lues à l'image : tome 1, p. 18, 19, 32, 36, 45, 57, 88, 102, 103, 105, 116 et 124 à 133 ; tome 2, p. 313 à 317. Lues dans la fiche seulement : p. 17 et 56 du tome 1 (définitions), p. 323 à 325 du livre d'histoire. Aucun chiffre du chapitre ne diffère de la page de la leçon ; aucune erreur trouvée dans la fiche G10. Une page citée est fausse (M2).
Chapitre livré : `content:check`, `qa:strict`, `figures:check` et `tranche` sans erreur sur ce chapitre. `controle.py` : clé la plus longue 2/22 (9 %), la plus courte 1/22 (5 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 0/22, la plus courte 2/22 (9 %) ; 9 notions de 46 à 59 lignes ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict` et le patron de leçon sans erreur ; cours rendu à 390 px, rien ne déborde. Après application : `prettier` sur les JSON.

## Les vérifications demandées

- **Discordances** : toutes réelles à l'image. Recherche de l'État, 26 % (texte) ou 7 % (doc 18, où 26 % va aux « أطراف أخرى ») : bien dite, avec quoi écrire. Loi de 1996 (p. 103, contre doc 6, p. 125) : bien dite. Les autres sont à reprendre (M2). Aucune n'est dans un retenir ; le résumé garde 320, et quatre questions en dépendent (M1).
- **Doc 7 mesuré au pixel** (aucune valeur imprimée) : grandes entreprises 48 % des actifs, 55 % du chiffre d'affaires, 71 % des exportations, 77 % des commandes. Le cours corrigé n'en donne que la tendance.
- **Calculs refaits, justes** : 13.3 ; 105.7 ; 3.4 ; parts de surface et de ventes à 100 ; 170 000 sur 2.2 millions, 7.7 % ; 56.2 et 43.8 ; camembert à 100 ; 67 + 7 + 26 = 100 ; 321 / 48.5 = 6.6 ; 61.9 / 6.2 = 10 ; ventes par hectare, 17 fois ; 4 - 3 = 1 milliard ; 25.8 millions × 4 millions = 103 200 milliards, soit 7.2 fois 14 256.
- **Thèses** : libéralisme, rôle de l'État et complexe militaro-industriel sont attribués, sans jugement ajouté ; les actifs en situation irrégulière sont cités « حسب النصّ ». Reste m2.
- **Statistiques** : l'avertissement d'ouverture suffit, aucune n'est présentée comme actuelle ; défi Q2 disait « اليوم » dans un distracteur (retiré, M1).
- **Consignes** p. 126, 128 et 130 : toutes servies, sauf le volet politique (M6) et la lecture du doc 7 (M2).
- **390 px** : 4 SVG et 3 tableaux rendus, plus le tableau ajouté : aucun débordement ; valeurs, longueurs des barres et sens des flèches conformes.
- **Chapitres 19 à 28** : aucune question en double. Le quiz Q5 proposé reste proche du quiz Q1 du chapitre 21 (qui demande de nommer le flux ; ici, de distinguer entrant, sortant et interne). Fiches G11 et G12 : pas d'empiètement.
- **Pour le chapitre 30, en cours d'écriture** : son boss Q4 a le même énoncé-cadre que le boss Q4 d'ici (« أطروحة… اختر كلّ معطى يثبت الكلفة », signalé par `content:tranche`) ; c'est à lui de changer de tâche.

**À ajouter aux « Anomalies » de `parts/G10.md`** : p. 133, 0.8 % du PIB pour l'agriculture en 2002, contre 1.7 % en 1997 et 1.3 % en 2007 (p. 88), et 1.5 % en 2009 (p. 102) ; doc 12, si les 3 points manquants (16.3 contre 13.3) vont à l'amont, il dépasse l'aval : ne pas comparer 5 et 7.5 ; doc 7 mesuré, grandes entreprises 48, 55, 71 et 77 % ; encadré p. 124, un chiffre d'affaires d'au moins 4 millions pour chacune des 25.8 millions de PME (p. 126) ferait plus de 7 fois le PIB de 2009 ; le tiers des marchés publics y est une garantie de l'État, non un constat ; p. 132, deux tiers des ventes, contre 61.9 % au doc 10 ; p. 132-133, 178 hectares et 40 % des commandes de la Défense sans année ; p. 124, le pays « s'appuie largement sur le crédit », alors que le doc 14 (p. 129) dit qu'il a quitté « l'économie d'endettement » ; termes étoilés ou employés ici et définis ailleurs : الأسهم et السندات p. 36, start up p. 116, منطقة التبادل الحرّ p. 19.

## BLOCKER

Aucun.

## MAJOR

### M1 — questions et résumé bâtis sur des chiffres que le manuel contredit (règles 40, 64, 74 et 107). Quiz Q5 et défi Q1 : 321, 320 et 324.6 (p. 129 contre p. 105) ; le défi Q1 fait même de la discordance sa réponse, et le résumé garde 320. Pratique Q5 compare l'amont (5 %) et l'aval (7.5 %) d'un schéma dont le total (13.3) est contredit par le texte (16.3) : si les 3 points manquent à l'amont, il passe à 8 et la clé devient fausse. Défi Q2 part de 0.8 % (2002), alors que le manuel donne 1.7 % en 1997, 1.3 % en 2007 (p. 88) et 1.5 % en 2009 (p. 102) ; le distracteur « حصّتها من الناتج تضاعفت منذ 2002 » devient presque vrai. L'énoncé proposé tient avec les quatre valeurs.

`resume.md` — remplacer :
```
استثمار أجنبي وارد 320 مليار دولار سنة 2008 (المرتبة 1)، مع مخاوف.
```
par :
```
استثمار أجنبي وارد كبير (المرتبة 1 في العالم سنة 2008)، مع مخاوف.
```

`quiz.json` Q5 — remplacer l'objet entier par :
```json
{
  "prompt": "أيّ عملية من هذه الحالات الافتراضية استثمار أجنبي مباشر وارد على الولايات المتحدة؟",
  "options": [
    {
      "id": "a",
      "text": "شركة ألمانية تبعث وحدة إنتاج بولاية أمريكية"
    },
    {
      "id": "b",
      "text": "شركة أمريكية تبعث وحدة إنتاج جديدة بالمكسيك",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "أسرة أمريكية توظّف ادّخارها في شراء السندات",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "شركة أمريكية توظّف أرباح فروعها في مخبر ببلادها",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "a",
  "explanation": "الوارد توظّفه في البلاد شركة من خارجها. وفرع الشركة الأمريكية بالمكسيك صادر، وادّخار الأسرة مورد داخلي، وأرباح الفروع مال شركة أمريكية يعود إلى بلادها.",
  "difficulty": 2
}
```

`exercices/01-pratique.json` Q5 — remplacer l'objet entier par :
```json
{
  "prompt": "شركة افتراضية تشتري القمح من الضيعات فتصنع منه العجين الغذائي وتوزّعه على المتاجر. أين تقع في المركّب الفلاحي الصناعي الخدمي؟",
  "options": [
    {
      "id": "a",
      "text": "في العالية، لأنّها تزوّد الضيعة بحاجاتها",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "في السافلة، لأنّها تحوّل الإنتاج وتوزّعه"
    },
    {
      "id": "c",
      "text": "في الحلقة المحورية، لأنّ مادّتها هي القمح",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "خارج المركّب، لأنّها مصنع لا ضيعة فلاحية",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "التحويل والتوزيع يأتيان بعد الإنتاج الفلاحي، أي في السافلة. والعالية توفّر المواد والتجهيزات قبل الإنتاج، والحلقة المحورية هي المستغلّات، والمركّب يضمّ الصناعة والخدمات المرتبطة بها.",
  "difficulty": 1
}
```

`exercices/04-defi.json` Q1 — remplacer l'objet entier par :
```json
{
  "prompt": "حسب نصّ الدرس، تضغط الدولة الأمريكية في الخارج ليعمّ التحرير، ولا تحجم عند الاقتضاء عن حماية سوقها الوطنية. أيّ هدف يذكره النصّ يجمع الموقفين؟",
  "options": [
    {
      "id": "a",
      "text": "التخلّي عن مبادئ الاقتصاد الليبرالي",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "b",
      "text": "رعاية مصالح الشركات الأمريكية"
    },
    {
      "id": "c",
      "text": "معاملة كلّ البلدان بالمثل",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "تقليص عجز ميزانية الدولة الفدرالية",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    }
  ],
  "correctOption": "b",
  "explanation": "يربط النصّ التحرير في الخارج برعاية مصالح الشركات، ويربط الحماية بمنتجات الشركات نفسها وبالسوق الوطنية. أمّا المعاملة بالمثل فقاعدة نظرية لاتفاقيات «السماء المفتوحة»، والعجز نتيجة للدعم لا هدف له، والدولة ترعى مبادئ الليبرالية ولا تتخلّى عنها.",
  "difficulty": 3
}
```

`exercices/04-defi.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يقول تلميذ: «حصّة الفلاحة من الناتج الأمريكي دون 2% في كلّ دروس الكتاب، فلا وزن لها في القوّة الأمريكية». أيّ ردّ من الدرس أقوى؟
- option `b` : تحقّق أغلب الصادرات الأمريكية من السلع — `misconceptionTag` : `hist.document.hors-document`
- option `d` : مستغلّاتها كلّها شركات فلاحية كبرى — `misconceptionTag` : `hist.notions.generalisation-abusive`
- `explanation` : حصّة الضيعة وحدها لا تقيس أثرها: هي الحلقة المحورية لمركّب يحثّ ما قبلها وما بعدها. ولا يقول الدرس إنّها تشغّل أغلب النشيطين أو تحقّق أغلب الصادرات، وأغلب مستغلّاتها صغيرة لا شركات كبرى.

### M2 — discordances réelles à l'image, mais dites à moitié : « لا تعتمد » sans quoi écrire (règles 54 et 109), page fausse, une discordance oubliée. (a) Le tableau des IDE de la leçon 2 est p. 105, pas p. 108. (b) Exportations : dire ce que montre le doc 7, que le cours ne présente nulle part alors que la consigne 2 p. 128 le vise. (c) Marchés publics : le tiers est ce que l'État garantit, les 80 % ce qui est constaté en 2004 ; le cours écrit « للصغرى ثلث ». (d) « لا يُعقل » est affirmé sans le calcul. (e) 9.1 % : donner 3.5 %. (f) 0.8 % contre 1.3, 1.5 et 1.7 %, que le chapitre 26 signale déjà. (g) Tableau 2002 écrit « 19.8% / 61.9% » en ligne (règle 87), sans les seuils des catégories : le mettre en tableau.

`cours.md` — remplacer :
```
يمنح النصّ الكبرى ثلاثة أرباع الصادرات والصغرى ثلثها، ومجموعهما يتجاوز الكلّ : لا تعتمد أيّا من النسبتين. ويقول إطار إنّ للصغرى ثلث عقود الأسواق العمومية، ونصيب الكبرى من الطلبيات قرابة 80% : انسب كلّ رقم إلى موضعه. ويضيف التعريف رقم معاملات بين 4 و30 مليون دولار، وهو لا يُعقل لملايين المؤسّسات : اكتف بعدد النشيطين.
```
par :
```
(1) الصادرات : يمنح النصّ الكبرى ثلاثة أرباعها والصغرى ثلثها، والمجموع يفوق 100%. ورسم 2004 (وثيقة 7، دون قيم مطبوعة) يجعل نصيب الكبرى دون ثلاثة الأرباع بقليل ونصيب الصغرى دون الثلث : اكتب أنّ الكبرى توفّر الجزء الأكبر من الصادرات. (2) الأسواق العمومية : يقول إطار إنّ الدولة **ضمنت** للصغرى ثلث قيمة العقود، لكنّ نصيب الكبرى من الطلبيات الفدرالية قرابة 80% سنة 2004 حسب النصّ : اذكر الأوّل على أنّه ما تضمنه الدولة، والثاني على أنّه ما سُجّل سنة 2004. (3) رقم معاملات الصغرى : يحصره التعريف بين 4 و30 مليون دولار ؛ ولو بلغت كلّ واحدة من الـ25.8 مليونا 4 ملايين فقط لفاق المجموع سبعة أمثال ناتج البلاد (14256 مليار دولار سنة 2009، ص 88) : عرّفها بعدد النشيطين.
```

`cours.md` — remplacer :
```
وتستأثر بقرابة 80% من الطلبيات الفدرالية. وتسيطر
```
par :
```
وتستأثر بقرابة 80% من الطلبيات الفدرالية. ويؤكّد رسم وثيقة 7 هذه الغلبة : أكثر من النصف بقليل من رقم المعاملات، وأكثر من ثلاثة أرباع الطلبيات ؛ أمّا التشغيل فمناصفة تقريبا بين الكبرى والصغرى. وتسيطر
```

`cours.md` — remplacer :
```
مجموعها 13.3% (حسابنا)، ونصّ الدرس يعطي المركّب 16.3% سنة 2002 وللفلاحة 0.8% : لا تعتمد المجموع.
```
par :
```
مجموعها 13.3% (حسابنا)، ونصّ الدرس يعطي المركّب 16.3% سنة 2002، منها 0.8% للفلاحة. والفارق 3 نقاط لا يفسّره الكتاب، وقد ينقص من العالية أو من السافلة : فلا تعتمد المجموع ولا تقارن بينهما، واكتب أنّ الجزء الأكبر من ثروة المركّب يأتي من خارج الضيعة. ونصيب الفلاحة نفسه يختلف في درس القوّة الإنتاجية : 1.7% سنة 1997 و1.3% سنة 2007 (ص 88)، و1.5% سنة 2009 (ص 102) : اذكره مع سنته ودرسه، وهو دون 2% في كلّ الحالات.
```

`cours.md` — remplacer :
```
حسب النصّ، بثلثي المبيعات وهي 3.5% من المستغلّات.
- **جدول 2002** (حصّة من المساحة المزروعة / من المبيعات) : شركات فلاحية (مبيعاتها 500 ألف دولار فأكثر) 19.8% / 61.9% ؛ عائلية كبيرة 15% / 14.2% ؛ متوسّطة 31.9% / 17.7% ؛ صغيرة هامشية 33.3% / 6.2%. أمّا عمود العدد (9.1 ؛ 3.8 ؛ 14 ؛ 78.8) فمجموعه 105.7 : لا تعتمد 9.1.

```
par :
```
حسب النصّ، بثلثي المبيعات (61.9% في الجدول الموالي) وهي 3.5% من المستغلّات.

```

`cours.md` — remplacer :
```
انتبه للاستعمالين.

```
par :
```
انتبه للاستعمالين.

| المستغلّات (2002) حسب مبيعاتها السنوية بالدولار | من العدد | من المساحة المزروعة | من المبيعات |
| --- | --- | --- | --- |
| شركات فلاحية : 500 ألف فأكثر | 9.1% (كما طُبع) | 19.8% | 61.9% |
| عائلية كبيرة : من 250 إلى 500 ألف | 3.8% | 15% | 14.2% |
| متوسّطة : من 50 إلى 250 ألفا | 14% | 31.9% | 17.7% |
| صغيرة هامشية : دون 50 ألفا | 78.8% | 33.3% | 6.2% |

مجموع عمود العدد 105.7% لا 100، والخطأ في 9.1% على الأرجح : يبقى للشركات الفلاحية 3.4% (حسابنا)، وهو قريب من 3.5% في النصّ. اكتب 3.5%.

```

`cours.md` — remplacer :
```
ودرس النفوذ العالمي (ص 108) يعطي 314 سنة 2000 و324.6 سنة 2008 : اذكر الرقم مع درسه.
```
par :
```
ودرس النفوذ العالمي (وثيقة 4، ص 105) يعطي 314 سنة 2000 و324.6 سنة 2008، ومصادر الوثيقتين غير متطابقة : لا تمزج السلسلتين في مقارنة واحدة. والثابت فيهما أنّ المبلغ فاق 300 مليار دولار في السنتين : اكتب ذلك.
```

`chapter.json` — remplacer :
```
الجزء الأوّل، ص 17 و32 و45 و108 ودرس التفاوت في التقدّم
```
par :
```
الجزء الأوّل، ص 17 و19 و32 و36 و45 و56 و57 و88 و102 و105 و116
```

### M3 — questions qui rejouent le cours, ou rappels classés d3 (règles 7, 9 et 55). Quiz Q1 est l'exemple résolu de I-1 أ. Boss Q3 a pour clé le `::: verifie` et le retenir de II-2 ب. Boss Q5 a pour clé la dernière phrase du cours, mot pour mot. Défi Q3 restitue l'avis de صرفاتي tel que le cours le résume. Boss Q6 associe des liens lus dans le cours : d2.

`quiz.json` Q1 — remplacer l'objet entier par :
```json
{
  "prompt": "شابّ أمريكي (حالة افتراضية) يقترض مالا فيبعث مؤسّسته الخاصّة ويديرها بنفسه. أيّ مبدأ من مبادئ النظام الليبرالي يمارس؟",
  "options": [
    {
      "id": "a",
      "text": "فكّ التقنين",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "المقاولة الساندة",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "حرية المقاولة"
    },
    {
      "id": "d",
      "text": "الأسواق العمومية",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "c",
  "explanation": "حرية المقاولة حقّ الأفراد في بعث المؤسّسات وإدارتها، ونظام الإقراض يحفّزها. أمّا فكّ التقنين فقرار عمومي يخفّف الضوابط، والمقاولة الساندة عقد مع شركة كبرى، والأسواق العمومية مشتريات الدولة.",
  "difficulty": 1
}
```

`exercices/02-boss.json` Q3 — remplacer l'objet entier par :
```json
{
  "prompt": "حسب نصّ الدرس، سنة 2004: أقلّ من 1% من المؤسّسات الأمريكية (الكبرى) تحقّق نصف رقم المعاملات، وتوفّر الصغرى والمتوسّطة (99%) قرابة نصف مواطن الشغل. أيّ حكم يحترم المعطيين معا؟",
  "options": [
    {
      "id": "a",
      "text": "الصغرى أهمّ من الكبرى، لأنّها 99% من المؤسّسات",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "b",
      "text": "تقوم القوّة على الصنفين، ولكلّ منهما وزنه"
    },
    {
      "id": "c",
      "text": "الكبرى وحدها تصنع القوّة، والصغرى هامشية",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "d",
      "text": "تبيع المؤسّسة الصغرى مثل ما تبيعه الكبرى",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "b",
  "explanation": "الكبرى قليلة العدد ثقيلة المبيعات، والصغرى كثيرة العدد ثقيلة في التشغيل، فلا يُلغي أحد المعطيين الآخر. العدد وحده لا يقيس الوزن، ونصف المبيعات موزّع على 99% من المؤسّسات، فمعدّل الواحدة منها أصغر بكثير.",
  "difficulty": 3
}
```

`exercices/02-boss.json` Q5 — remplacer l'objet entier par :
```json
{
  "prompt": "موضوع مقال: «دور الدولة في قوّة الاقتصاد الأمريكي وحدود هذا الدور». ما التصميم الذي يعالج طرفي الموضوع وحدهما؟",
  "options": [
    {
      "id": "a",
      "text": "رعاية المنافسة والتحرير، ثم الدعم المالي، ثم العجز والدين"
    },
    {
      "id": "b",
      "text": "رعاية المنافسة والتحرير، ثم الدعم المالي، ثم الفوردية والمرونة",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "c",
      "text": "المؤسّسات الكبرى، ثم الصغرى والمتوسّطة، ثم العجز والدين",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "d",
      "text": "فكّ التقنين، ثم دعم الفلاحة، ثم السلاح الأخضر أداة للنفوذ",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    }
  ],
  "correctOption": "a",
  "explanation": "للدولة دوران، رعاية المنافسة والتحرير ثم الدعم المالي، وللدعم حدّ يذكره النصّ: عجز الميزانية وتفاقم الدين. أمّا الفوردية والمرونة فمن تنظيم الإنتاج، وتصنيف المؤسّسات لا يبيّن دور الدولة، والوقوف عند السلاح الأخضر يترك الحدود.",
  "difficulty": 3
}
```

`exercices/04-defi.json` Q3 — remplacer l'objet entier par :
```json
{
  "prompt": "يستدلّ صرفاتي (2002) بارتفاع الميزانية العسكرية منذ 1999 على حيوية المركّب العسكري الصناعي. أيّ عنصر من تعريف الكتاب للمركّب يفسّر صلة هذه الميزانية به؟",
  "options": [
    {
      "id": "a",
      "text": "شركات خاصّة فيه تنجز طلبيات وزارة الدفاع"
    },
    {
      "id": "b",
      "text": "صناديق توظيف رأس المال تتحكّم في كبرى شركاته",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "c",
      "text": "تجذّره يعود إلى سباق التسلّح في الحرب الباردة",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "مصانعه كلّها ملك لوزارة الدفاع ووكالاتها",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "a",
  "explanation": "إذا ارتفعت الميزانية العسكرية أمكن أن تكثر طلبيات الوزارة، وهي التي تنجزها شركات المركّب الخاصّة. أمّا تحكّم الصناديق والتجذّر خلال الحرب الباردة فمن نصّ صرفاتي لا من التعريف، ولا يفسّران صلة الميزانية به ؛ والتعريف ينسب الصناعات إلى القطاع الخاصّ.",
  "difficulty": 3
}
```

`exercices/02-boss.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `difficulty` : 2

### M4 — définitions « شرح منّا » alors que le manuel les donne (règle 68) : المركّب (p. 132), السهم et السند (p. 36), الشركات الفتيّة (p. 116), منطقة التبادل الحرّ (p. 19). L'entrée الفورديّة p. 325 reçoit une parenthèse qui vient de l'entrée التيلرة, p. 323-324 (règle 123). كنغلوميرا est bien donnée d'après la p. 128.

`cours.md` — remplacer :
```
**المركّب** (شرح منّا) : قطاعات مترابطة تشتغل منظومة، يحثّ كلّ منها الأخرى.
```
par :
```
**المركّب** (نصّ الدرس، ص 132) : قطاعات مترابطة تشتغل في شكل منظومة، يؤمّن كلّ قطاع فيها مفعول حثّ لبقيّة القطاعات.
```

`cours.md` — remplacer :
```
**السهم** (شرح منّا) : حصّة في رأس مال شركة. **السند** (شرح منّا) : دين على من أصدره.
```
par :
```
**السهم** (الكتاب، ص 36) : رسم ملكية حصّة من رأس مال شركة، يعطي صاحبه حقّ التصويت في جلستها العامّة وربحا حسب نتائجها. **السند** (ص 36) : رسم تصدره الدولة أو شركة **مقترضة** ؛ يعطي صاحبه نسبة فائدة قارّة ويسترجع قيمته بعد خمس سنوات على الأقلّ.
```

`cours.md` — remplacer :
```
(start-up ؛ شرح منّا) : مؤسّسات حديثة صغيرة تقوم على فكرة مجدّدة.
```
par :
```
(start-up ؛ الكتاب، ص 116) : مؤسّسات قائمة على الابتكار والتجديد ومتخصّصة في التكنولوجيات الحديثة.
```

`cours.md` — remplacer :
```
**التبادل الحرّ** (شرح منّا) : تبادل السلع والخدمات بين البلدان دون حواجز أو بحواجز قليلة.
```
par :
```
**منطقة التبادل الحرّ** (الكتاب، درس الأدفاق التجارية، ص 19) : تُلغى داخلها الحواجز الجمركية وغير الجمركية أمام المبادلات، ويحافظ كلّ عضو على سياسته التجارية تجاه من هم خارجها.
```

`cours.md` — remplacer :
```
إلى جانب التيلرة (تكرار العامل نفس العملية) تحسين أجور العمّال لتعزيز القدرة الشرائية ودفع الاستهلاك.
```
par :
```
إلى جانب التيلرة تحسين أجور العمّال لتعزيز القدرة الشرائية ودفع الاستهلاك. و**التيلرة** (المسرد نفسه، ص 323-324) : تكليف العامل بتكرار نفس العملية.
```

### M5 — accroche fausse de I-2 ب : un agriculteur recevrait plus que la valeur produite par tout son secteur. Le manuel (p. 126) parle du secteur entier, en 2001.

`cours.md` — remplacer :
```
مزارع قطن يتلقّى من الدولة أكثر من قيمة ما ينتجه قطاعه.
```
par :
```
قطاع القطن تلقّى من الدولة سنة 2001 أكثر من قيمة إنتاجه.
```

### M6 — consigne 1 p. 126 : « مزايا النظام الاقتصادي **والسياسي** ». Le cours ne répond que sur l'économie (règle 25). La phrase ajoutée ne reprend que des faits de la p. 131.

`cours.md` — remplacer :
```
ودولة ترعى ذلك (نفصّلها في I ـ 2).
```
par :
```
ودولة ترعى ذلك (نفصّلها في I ـ 2). وفي الجانب **السياسي** الذي تسأل عنه التعليمة (ص 126) : دستور يضمن المنافسة، وتشريع يرعاها، وحكومة فدرالية تضبط الخيارات العامّة وتدعم المؤسّسات وترعى مصالحها في الخارج.
```

## MINOR

### m1 — boss Q1 : « طلبيات… تشتري » fautif, et clé la plus longue. Quiz Q2 : « مجتمع المعرفة » s'apparie par la seule répétition de « مجتمع » et « المعارف ».

`exercices/02-boss.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `c` (clé) : وزارة الدفاع تشتري من المؤسّسات الخاصّة

`quiz.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- élément `r3` : مرحلة تكثر فيها المعلومات على الشبكة وتصير موردا للتنمية

### m2 — chiffres sans date ou affirmations non attribuées : 40 % des commandes, 178 hectares, ventes d'armes. L'effort de recherche comparé au Japon et à l'Union européenne n'a pas de document dans la leçon (règle 91) ; la p. 57 le confirme.

`cours.md` — remplacer :
```
لتلبية 40% من طلبيات وزارة الدفاع.

```
par :
```
لتلبية 40% من طلبيات وزارة الدفاع (حسب النصّ، دون ذكر السنة).

```

`cours.md` — remplacer :
```
أحد أسس القوّة، ويضمن للبلاد الجزء الأكبر من مبيعات السلاح في العالم.
```
par :
```
أحد أسس القوّة، ويضمن للبلاد، حسب النصّ (دون رقم ولا سنة)، الجزء الأكبر من مبيعات السلاح في العالم.
```

`cours.md` — remplacer :
```
متوسّط مساحة المستغلّة 178 هكتارا،
```
par :
```
ارتفع متوسّط مساحة المستغلّة إلى 178 هكتارا (دون ذكر السنة)،
```

`cours.md` — remplacer :
```
وتفوق بكثير ما ينفقه الاتحاد الأوروبي.
```
par :
```
وتفوق بكثير ما ينفقه الاتحاد الأوروبي ؛ وليس في وثائق الدرس ما يقيس ذلك، لكنّ درس التفاوت في التقدّم (ص 57) يؤيّده : من نفقات العالم سنة 2007، للولايات المتحدة 32% وللاتحاد الأوروبي 23% ولليابان 12.9%.
```

### m3 — cours : « اقتصاد التداين » et « الأرصدة الذاتية » jamais expliqués ; « لأنّها تتحكّم » crée une cause que ديبار ne donne pas ; commentaire du graphique sans 9.3 et 9 (règle 55).

`cours.md` — remplacer :
```
وتخلّت البلاد عن اقتصاد التداين إلى «اقتصاد الأرصدة الذاتية».
```
par :
```
وتخلّت البلاد عن اقتصاد التداين (تمويل بالقروض) إلى «اقتصاد الأرصدة الذاتية» (تمويل بالأسهم والمدّخرات ؛ شرح منّا للعبارتين).
```

`cours.md` — remplacer :
```
هذه المجمّعات «كنغلوميرات» لأنّها تتحكّم في كامل السلسلة، وتعريف
```
par :
```
هذه المجمّعات «كنغلوميرات» ويقول إنّها تتحكّم في كامل سلسلة الإنتاج، وتعريف
```

`cours.md` — remplacer :
```
ثم الاتّصالات 13.7% وشبه الموصلات 11.8%. وأعمدة
```
par :
```
ثم الاتّصالات 13.7% وشبه الموصلات 11.8% وخدمات الإعلام والاتّصال 9.3% والشبكات والتجهيز 9% : كلّها فروع تكنولوجيا عالية. وأعمدة
```

## Règles nouvelles

- Une question qui compare deux parties d'un schéma dont le total est contredit se teste dans le cas le plus défavorable : si l'écart peut inverser l'ordre, pas de question.
- La part d'un secteur dans le PIB se compare avec toutes les leçons du même pays avant d'écrire un distracteur du type « elle a doublé depuis ».
- Une discordance signalée à l'élève ne devient jamais la réponse d'une question, même pour critiquer un élève fictif.
- Une part garantie par la loi et une part constatée une année donnée ne se présentent pas comme deux mesures de la même chose.
- La phrase de conclusion du cours (« dans la dissertation : A, puis B, puis C ») ne sert pas de clé à une question de plan : changer le sujet.
- Une page citée d'une autre leçon se vérifie à l'image : c'est la page du document, non celle du texte ou de la fiche voisine.
