# Audit — 39-barazil-mazahir (G19, manuel 206422P02 p. 228-240 ; glossaire p. 313 à 316)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 7 MAJOR, 8 MINOR ; tous les remplacements sont prêts et testés ensemble.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant le cours, les clés et les explications ; 29 réponses sur 30 conformes. L'écart, révision Q6, est un défaut de la question (B1). Hésitations notées avant les clés : quiz Q2 et Q4 (rappels sans données), révision Q5 (une option impossible à écarter avec l'énoncé seul).
Pages lues à l'image : tome 2, p. 163, 228 à 240, 313, 315 et 316 ; tome 1, p. 62 et 128. Vérifiées dans la fiche seulement : p. 314 ; tome 1, p. 17 et 32.
Chapitre livré (`controle.py`) : clé la plus longue 3/23 (13 %), la plus courte 2/23 (9 %).
Remplacements appliqués ensemble sur une copie hors dépôt : clé la plus longue 3/23 (13 %), la plus courte 1/23 (4 %), lettres a6 b7 c5 d5 ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons --strict`, `auditLesson` et `prettier --check` sans erreur ; notions de 42 à 56 lignes ; à 390 px, page et cinq tableaux sans débordement, aucune étiquette de figure hors cadre ni superposée (rendu Playwright avec une feuille de style proche, pas celle de l'application). Les sept questions réécrites ont été relues et résolues par l'auditeur, qui les a aussi écrites : une seule réponse chacune, mais ce n'est pas une résolution en aveugle.

## Les points à trancher

1. **Figures.**
   - Carte industrielle (vectorielle) : 12 cercles sur 12, carré, triangle, échelle et cinq classes conformes, à 1 unité près.
   - Carte agricole (raster) : 15 points et 8 villes retrouvés par détection de couleur, à moins de 1 unité ; 11 triangles comptés à l'œil, 10 retrouvés par détection ; 10 classes sur 10. Deux erreurs : légende et limite sud (M1). Les couleurs unies à la place des hachures sont dites à l'élève : accepté.
   - Structure et destination des exportations : valeurs et longueurs exactes ; m7.
2. **Contour partagé `bresil/contour.svg` : bon.** Comparé au tracé vectoriel de la p. 231 : écart moyen 0.28 unité, maximum 0.97 (à Recife), île de Marajó 0.5 ; pointe du Rio Grande do Sul, lagune et côte justes. À employer tel quel aux chapitres 40 et 41, sans version corrigée. Remplir l'île de la couleur de la terre sur une carte thématique.
3. **Écarts dits à l'élève.**

| Écart | Explication trouvée | Ce que l'élève écrit |
| --- | --- | --- |
| Autos 1970, « 416 » | milliers : le doc 3 encadre (30 000 en 1957, plus d'un million au début des années 1980) | la valeur de 2010 (m2) |
| 4e ou 6e rang | le texte n'est pas daté, le tableau l'est | « 6e en 2010 » : déjà bon |
| Plus de la moitié des exportations | vrai de 1990 à 2004, faux en 2008 et 2009 | la part avec son année : déjà bon |
| « مليون » du doc 11 | milliard, prouvé par 57.6 = 38 % de 153 | déjà bon |
| 6.4 % ou 4.4 / 134 | 4.4 donne 3.3 % ; 6.4 % donne 8.6. Rien dans le livre ne départage : le cours accusait à tort le seul pourcentage | exportations très supérieures aux importations (M7) |
| Viande et volaille, 1er ou 2e et 3e | Chazal (2006) parle sans doute d'exportation | « 1er exportateur en 2008 » (m2) |
| « ثاني مصدّر » | en 2008 l'Union, comptée en bloc, est 2e après les États-Unis (p. 163) | « من كبار المصدّرين » (M7) |
| « Environ la moitié » pour trois clients | non signalé, et repris dans le retenir et le résumé : 37.4 % en 2008 sans le Japon | 37.4 % en 2008 (M2) |

   Défi Q6 emploie les valeurs du doc 11 en milliards : l'unité corrigée est prouvée et l'énoncé la donne ; l'écart lui-même n'est pas interrogé. Accepté.
4. **« المركّب الفلاحي الغذائي »** : la leçon ne le définit pas, le glossaire non plus. Le livre définit, pour les États-Unis, le « مركّب فلاحي صناعي خدمي » (tome 1, p. 128). « شرح منّا » est donc légitime, à préciser (m1). En revanche « مفعول الحثّ » est défini par le livre (tome 1, p. 62) et ne doit pas porter cette mention.
5. **Questions** : B1, M2 à M6, m5, m6, m8.
6. **Calculs refaits** : 27.7 et 6.2 fois ; 74.3 % ; 39.3 et 4 fois ; soldes 1995, 2005 et 2009 et totaux 121, 232, 357 ; +1 en 2009 ; 37.4 ; 55 et 151.6 milliards (défi Q6) ; colonnes du doc 13 à 100 ; PIB mondial implicite 58300 milliards.
7. **Anticipation des leçons G20 et G21** : aucune à tort. **Doublons** : un seul, avec le chapitre 26 (m8), par comparaison automatique avec toutes les questions des autres chapitres. Après remplacement, aucun doublon, y compris avec les 30 questions du chapitre 40 déjà présentes dans le dossier (en cours d'écriture : à recontrôler à son audit).

Neuf notions pour un plafond de huit, comme aux chapitres 33 à 38 : pas de correction demandée.

**À ajouter aux « Anomalies » de `parts/G19.md`** : (audit 39) n° 1, 416 se lit en milliers, le doc 3 l'encadre (30 000 en 1957, plus d'un million au début des années 1980) ; n° 4, importations agricoles 2009 : 4,4 milliards font 3,3 % de 134 et 6,4 % en font 8,6, rien ne dit lequel des deux est faux ; n° 7, Chazal confond sans doute production et exportation ; n° 8, « environ la moitié » supposerait 12,6 % pour le Japon seul, soit les deux tiers de l'Asie : écrire 37,4 % en 2008 pour l'Union et les États-Unis ; p. 239, « ثاني مصدّر » n'est possible en 2008 que si les pays de l'Union sont comptés séparément, l'Union étant 2e p. 163 ; doc 16, IBSA « formé » en mars 2004 à New Delhi : la fondation est la déclaration de Brasilia du 6 juin 2003, donc avant le G20, mars 2004 étant une réunion : ne pas en faire une question d'ordre ; p. 237, industries anciennes autour de Belo Horizonte, que la carte p. 231 classe parmi les centres modernes ; agrumes « au sud » (p. 238), entre São Paulo et Rio sur la carte p. 233 ; doc 8, l'élevage bovin en vastes exploitations et l'avancée du soja sont dans la classe moderne d'exportation.

Source de la date d'IBSA, hors manuel : [IBSA](https://www.ibsa-trilateral.org/), [IBSA Dialogue Forum](https://en.wikipedia.org/wiki/IBSA_Dialogue_Forum) et [G20 des pays en développement](https://en.wikipedia.org/wiki/G20_developing_nations), par résultat de recherche ; les pages n'ont pas été ouvertes.

## BLOCKER

### B1

révision Q6 : ordre faux hors du manuel. La clé place IBSA (mars 2004) après le G20 (2003). Or IBSA a été fondé à Brasilia le 6 juin 2003, avant le G20 ; mars 2004 est la réunion de New Delhi. Le manuel (p. 236) date mal la fondation, et un professeur défendrait l'ordre inverse (règles 41 et 105). Étape remplacée par la livraison d'avions à la Colombie en 2005 (p. 232) ; le cours dit la correction.

`exercices/03-revision.json`, question 6 entière — remplacer par :

```json
{
  "type": "ordering",
  "prompt": "رتّب محطّات حضور البرازيل خارج حدوده حسب تعاقبها الزمني.",
  "options": [
    {
      "id": "a",
      "text": "بيتروبراز رابعة شركة نفطية بالرسملة"
    },
    {
      "id": "b",
      "text": "تأسيس المركوسور"
    },
    {
      "id": "c",
      "text": "شروع إمبرائر في تسليم كولومبيا طائرات عسكرية"
    },
    {
      "id": "d",
      "text": "تكوّن مجموعة العشرين في كنكون"
    }
  ],
  "answerKey": {
    "order": [
      "b",
      "d",
      "c",
      "a"
    ]
  },
  "explanation": "المركوسور سنة 1991، ثم مجموعة العشرين سنة 2003، ثم بداية تسليم الطائرات سنة 2005، ومرتبة بيتروبراز سنة 2010.",
  "difficulty": 2
}
```

`cours.md` — remplacer :

```
- دور قيادي في منتدى **إبسا** (الهند والبرازيل وجنوب إفريقيا، نيودلهي، مارس 2004) لتنسيق مطالب النامية في التجارة والطاقة والتنمية.
```

par :

```
- دور قيادي في منتدى **إبسا** (الهند والبرازيل وجنوب إفريقيا) لتنسيق مطالب النامية في التجارة والطاقة والتنمية. تؤرّخ الوثيقة 16 تشكّله بمارس 2004 في نيودلهي. **تصحيح منّا**، لا يطبعه الكتاب : أُعلن تأسيسه في برازيليا في جوان 2003، ومارس 2004 تاريخ اجتماعه بنيودلهي. اكتب «إبسا : 2003، ثم اجتماع نيودلهي 2004».
```

## MAJOR

### M1

carte agricole. La légende range l'élevage bovin en vastes exploitations et l'avancée du soja sous « فلاحة تقليدية معاشية » ; la p. 233 les met sous « فلاحة عصرية تصديرية », et l'élève apprendrait l'inverse. La zone verte du Sud est coupée à plat, alors qu'elle descend en arc 12 unités plus bas, environ 170 km. L'île de Marajó est blanche au lieu de grise.

`cours.md` — remplacer :

```
<path d="M166 220l6 0 4 7 9 3 21 4-1 5 3 4 0 9 1 7-5 2-11 0-25 0-2-2 4-2
```

par :

```
<path d="M166 220l6 0 4 7 9 3 21 4-1 5 3 4 0 9 1 7-6 4-9 6-10 2-9-2-7-8-2-2 4-2
```

`cours.md` — remplacer :

```
<path d="M166 259l2 1 36 0 6-1-4 9
```

par :

```
<path d="M166 259l2 2 7 8 9 2 10-2 9-6 7-4-4 9
```

`cours.md` — remplacer :

```
<path d="M210 46l-10 1-5 1 0 3 2 4 7 0 5-2z"/></g><g fill="#d6007f"
```

par :

```
<path d="M210 46l-10 1-5 1 0 3 2 4 7 0 5-2z" fill="#cbd0d4"/></g><g fill="#d6007f"
```

`cours.md` — remplacer :

```
<svg viewBox="0 0 340 490">
```

par :

```
<svg viewBox="0 0 340 518">
```

`cours.md` — remplacer :

```
<circle cx="120" cy="444" r="3.6" fill="#d6007f"/><text x="108" y="448">تربية البقر ضمن</text><text x="108" y="461">مستغلاّت شاسعة</text><path d="M116 474h8l-4 7z" fill="#4b5563"/><text x="108" y="481">توسّع زراعة الصوجا</text>
```

par :

```
<circle cx="325.5" cy="490" r="3.6" fill="#d6007f"/><text x="314" y="494">تربية البقر ضمن مستغلاّت شاسعة</text><path d="M321.5 505h8l-4 7z" fill="#4b5563"/><text x="314" y="512">توسّع زراعة الصوجا</text>
```

`cours.md` — remplacer :

```
ونقاط تربية البقر ضمن مستغلاّت شاسعة منتشرة خاصّة في الشمال، وتوسّع الصوجا داخل نطاق المعاشية بالوسط الغربي (قراءتنا).
```

par :

```
ونقاط تربية البقر ضمن مستغلاّت شاسعة منتشرة خاصّة في الشمال، وتوسّع الصوجا داخل نطاق المعاشية بالوسط الغربي (قراءتنا) : يضعهما مفتاح الكتاب ضمن الفلاحة **العصرية التصديرية**، ولو ظهرا فوق مجال تقليدي.
```

### M2

« نحو نصف الصادرات » (p. 239, sans année) devient un fait dans un exemple sur 2009, le retenir et le résumé, alors que le doc 15 donne 37.4 % en 2008 pour deux des trois clients. Révision Q5 : une option ne s'écarte qu'avec 25.3 %, absent de l'énoncé, et sa clé serait maintenant dans le cours ; question remplacée, sur le même document.

`exercices/03-revision.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "صادرات البرازيل سنة 2008: أمريكا اللاتينية والكراييب 25.3%، وآسيا 18.9%، وإفريقيا 5.1%، والشرق الأوسط 4.1%. جمعها تلميذ وكتب: «53.4% نحو بلدان الجنوب». ما الخطأ؟",
  "options": [
    {
      "id": "a",
      "text": "جمع نسبا تخصّ سنوات مختلفة",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "عدّ آسيا كلّها من الجنوب، وفيها اليابان"
    },
    {
      "id": "c",
      "text": "نسي حصّة الولايات المتحدة، وهي من الجنوب",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "عدّ أمريكا اللاتينية من الجنوب، وهي من الشمال",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "اليابان من بلدان الشمال، والوثيقة لا تفصل حصّته عن آسيا، فلا يُعرف نصيب الجنوب بدقّة. أمّا النسب فمن سنة واحدة ومجموع واحد، وجمعها ممكن.",
  "difficulty": 2
}
```

`cours.md` — remplacer :

```
تستوعب نحو **نصف** الصادرات، وتتحكّم
```

par :

```
تستوعب نحو **نصف** الصادرات (النصّ، دون سنة)، وتتحكّم
```

`cours.md` — remplacer :

```
ولا تفرد الوثيقة اليابان.
```

par :

```
ولا تفرد الوثيقة اليابان.

**نصف الصادرات ؟** للاتحاد الأوروبي والولايات المتحدة معا 37.4% سنة 2008. ولبلوغ النصف يجب أن تنال اليابان وحدها 12.6%، أي ثلثي حصّة آسيا، ولا وثيقة تبيّن ذلك. اكتب 37.4% مع السنة، وانسب «نحو نصف» إلى النصّ.
```

`cours.md` — remplacer :

```
2. لكنّ الغذاء الأساسي والآلات والخدمات الرفيعة تورَّد، ونحو نصف الصادرات لثلاثة أطراف.
```

par :

```
2. لكنّ الغذاء الأساسي والآلات والخدمات الرفيعة تورَّد، و37.4% من الصادرات (2008) لطرفين فقط : الاتحاد الأوروبي والولايات المتحدة.
```

`cours.md` — remplacer :

```
تبعية : ثلاثة أطراف شمالية نحو نصف الصادرات، وتوريد أساسيات
```

par :

```
تبعية : 37.4% من الصادرات للاتحاد الأوروبي والولايات المتحدة (2008)، وتوريد أساسيات
```

`resume.md` — remplacer :

```
نحو نصف الصادرات للولايات المتحدة والاتحاد الأوروبي واليابان ؛
```

par :

```
37.4% من الصادرات للاتحاد الأوروبي والولايات المتحدة (2008) ؛
```

### M3

défi Q2 : rejoue l'exemple résolu de II-2, répète le thème du défi Q1, et sa clé (« وجهان لفلاحة واحدة ») contredit le cours (« الفائض يأتي من فلاحة، وغذاء الفقراء يعتمد على أخرى »). Nouvelle question sur le doc 10. Le `::: piege` de II-2 donnait aussi la réponse du défi Q1 : remplacé par l'écart entre 28 % et « plus du tiers ».

`exercices/04-defi.json`, question 2 entière — remplacer par :

```json
{
  "prompt": "يكتب شازال (2006) أنّ الصادرات تمثّل 25% من الإنتاج الفلاحي البرازيلي، وأنّ 14% من السكّان يعانون نقص التغذية. يستنتج تلميذ: «يجوعون لأنّ البلد يصدّر أغلب غذائه». أيّ ردّ يستند إلى الرقمين؟",
  "options": [
    {
      "id": "a",
      "text": "14% أقلّ من 25%، فالمشكلة محلولة",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "ربع السكّان فقط يعملون في الإنتاج الفلاحي",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "c",
      "text": "ثلاثة أرباع الإنتاج لا تُصدَّر، فالحجّة ساقطة"
    },
    {
      "id": "d",
      "text": "بلد يصدّر الغذاء لا يمكن أن يعرف نقص التغذية",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "correctOption": "c",
  "explanation": "25% مصدّرة تعني أنّ 75% تبقى في الداخل، فليس «أغلب» الغذاء مصدّرا. ولا تُقارن نسبة من الإنتاج بنسبة من السكّان، والرقم 14% نفسه يثبت وجود النقص.",
  "difficulty": 3
}
```

`cours.md` — remplacer :

```
فائض **قيمة** في الميزان الغذائي لا يعني أنّ كلّ السكّان يأكلون كفايتهم.
```

par :

```
28% من الناتج (شازال، 2006) تخصّ **القطاع الفلاحي**، و«أكثر من ثلث» (النصّ، دون سنة) تخصّ **المركّب الفلاحي الغذائي** كلّه، بصناعاته وخدماته : مقداران مختلفان، لا تناقض.
```

### M4

quiz Q4 : trois questions sur le même classement des centres (quiz Q4, boss Q3, défi Q4), et celle-ci livre la réponse du boss Q3. Remplacée par le triangle industriel, jamais interrogé.

`quiz.json`, question 4 entière — remplacer par :

```json
{
  "prompt": "على خريطة المجال الصناعي البرازيلي، أيّ مجموعة تكوّن «المثلّث الصناعي»؟",
  "options": [
    {
      "id": "a",
      "text": "بليم وساو لويس وريسيف",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "بيلو أوريزنتي وريو دي جانيرو وساو باولو"
    },
    {
      "id": "c",
      "text": "مناوس وسلفادور وريو غراندي",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "بورتو أليغري وريو غراندي وريو دي جانيرو",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "b",
  "explanation": "يقع المثلّث في الجنوب الشرقي، وفيه ساو باولو أكبر مركز صناعي وتقريري. أمّا بورتو أليغري وريو غراندي ففي أقصى الجنوب، خارج المثلّث.",
  "difficulty": 1
}
```

### M5

questions qui rejouent le cours : quiz Q5 reprend le `::: piege` de II-1 ; pratique Q4 et révision Q1 reprennent le `::: verifie` de III-1. Quiz Q5 remplacée ; pour les deux autres, le `::: verifie` change.

`quiz.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "إنتاج القوارص بالبرازيل: 3.1 ملايين طن سنة 1970، و17.5 سنة 1990، و18.5 سنة 2008. ماذا نستنتج؟",
  "options": [
    {
      "id": "a",
      "text": "تحقّق جلّ الزيادة قبل سنة 1990"
    },
    {
      "id": "b",
      "text": "تسارعت الزيادة بعد سنة 1990",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "تراجع الإنتاج بين 1990 و2008",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "توزّعت الزيادة بالتساوي على الفترتين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "a",
  "explanation": "زاد الإنتاج 14.4 مليون طن بين 1970 و1990، ومليونا واحدا فقط بين 1990 و2008. فهو لم يتراجع، لكنّ نموّه تباطأ كثيرا.",
  "difficulty": 1
}
```

`cours.md` — remplacer :

```
كيف أثّر خفض الرسوم الجمركية في الواردات ؟

---

رفع قيمة واردات التجهيزات والغذاء ومواد الاستهلاك.
```

par :

```
كيف ساعد قطاع الخدمات على نموّ الصادرات ؟

---

تطوّر النقل الدولي والبنوك والتأمين لفائدة المؤسّسات، خاصّة بعد انفتاحها على رأس المال الأجنبي منذ 1990.
```

`cours.md` — remplacer :

```
لماذا لا يستطيع البرازيل التعويل كثيرا على سوقه الداخلية ؟

---

بسبب تركّز الدخل لدى أقلّية من السكّان.
```

par :

```
كيف يزيد تهميش الزراعات المعاشية تبعية البرازيل للخارج ؟

---

يجعله يواصل توريد المواد الغذائية الأساسية، رغم قوّة صادراته الفلاحية.
```

### M6

boss Q5 : rappel d'une phrase du cours classé d3. Remplacée par un raisonnement sur les taux d'aide de la p. 232 et la revendication du G20 (p. 316).

`exercices/02-boss.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "تطالب مجموعة العشرين بقيادة البرازيل بإزالة الدعم الفلاحي الأمريكي والأوروبي. ويقدّر شازال (2006) المساعدة العمومية بـ3% من المداخيل الفلاحية بالبرازيل و17% بالولايات المتحدة و30% بأوروبا. كيف يخدم المطلب مزارعي البرازيل؟",
  "options": [
    {
      "id": "a",
      "text": "يُفقد منافسيهم مساندة تفوق ما ينالونه هم"
    },
    {
      "id": "b",
      "text": "يمنحهم دعما يساوي ما يناله مزارعو أوروبا",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "c",
      "text": "يحمي نسبة دعمهم، وهي الأعلى بين الثلاثة",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "يلغي الرسم الأوروبي المفروض على لحومهم",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "a",
  "explanation": "الدعم أضعف بكثير في البرازيل، فإزالته عند منافسيه تقلّص أفضليتهم. ولا يطلب البرازيل دعما مماثلا، والرسم الجمركي حاجز آخر غير الدعم.",
  "difficulty": 3
}
```

### M7

deux écarts mal expliqués : le cours déclare faux le seul 6.4 %, sans preuve, et omet les importations agricoles du doc 11 ; pour « ثاني مصدّر », il ne dit pas quoi écrire.

`cours.md` — remplacer :

```
وحصّة 2009 المطبوعة لوارداتها (6.4%) لا توافق 4.4 من 134 : لا تعتمدها.
```

par :

```
أمّا الواردات الفلاحية فكانت 2.6 (1990) و5.1 (2000)، ورقما 2009 لا يتّفقان : 4.4 مليارات تساوي 3.3% من 134، و6.4% منها تساوي 8.6 مليارات. لا يبيّن الكتاب أيّهما الخطأ ؛ وفي الحالتين تفوق الصادرات الفلاحية الواردات بكثير : اكتب هذا، دون رقم واردات 2009.
```

`cours.md` — remplacer :

```
(ودرس الاتحاد الأوروبي، ص 163، يعطي المرتبة 2 سنة 2008 للاتحاد مجتمعا، وهو مجموعة أقطار لا بلد : لا تبن من الجملتين ترتيبا واحدا.)
```

par :

```
لكنّ درس الاتحاد الأوروبي (ص 163) يجعل الاتحاد مجتمعا ثانيا سنة 2008 بعد الولايات المتحدة : فلا تصحّ المرتبة 2 للبرازيل في تلك السنة إلّا إذا عُدّت أقطار الاتحاد كلّ على حدة. اكتب «من كبار المصدّرين».
```

## MINOR

### m1

définitions : « مفعول الحثّ » est du manuel (tome 1, p. 62) ; source du complexe agro-alimentaire à préciser ; pages ajoutées aux sources.

`cours.md` — remplacer :

```
**مفعول الحثّ** (شرح منّا) : صناعة تحرّك بحاجاتها وإنتاجها صناعات أخرى.
```

par :

```
**مفعول الحثّ** (درس التفاوت في التقدّم، ص 62) : قدرة نشاط معيّن على تيسير ظهور أنشطة وقطاعات أخرى أو دفع نموّها.
```

`cours.md` — remplacer :

```
**المركّب الفلاحي الغذائي** (شرح منّا، على تعريف الكتاب للمركّب بالولايات المتحدة، ص 128) : المستغلاّت مع الصناعات والخدمات التي تزوّدها وتحوّل إنتاجها وتوزّعه.
```

par :

```
**المركّب الفلاحي الغذائي** (لا يعرّفه هذا الدرس ؛ شرح منّا، قياسا على تعريف المركّب الفلاحي الصناعي الخدمي بالولايات المتحدة، ص 128) : المستغلاّت الفلاحية مع الصناعات والخدمات التي تزوّدها ثم تحوّل إنتاجها وتوزّعه.
```

`chapter.json` — remplacer :

```
206422P01 ص 17 و128
```

par :

```
206422P01 ص 17 و32 و62 و128
```

### m2

416 et Chazal : donner la raison et la conduite.

`cours.md` — remplacer :

```
الرقم 416 في سطر وحدته «مليون»، وهذا غير ممكن (نرجّح أنّها آلاف) : اكتب إنتاج 2010 وحده.
```

par :

```
الرقم 416 في سطر وحدته «مليون». نرجّح أنّه 416 **ألفا** : فالوثيقة 3 تذكر 30 ألفا سنة 1957 وأكثر من مليون في أوائل الثمانينات. اكتب إنتاج 2010 وحده.
```

`cours.md` — remplacer :

```
في جدول 2008 هو **2** و**3** إنتاجا و**1** تصديرا ؛ اعتمد الجدول بسنته.
```

par :

```
في جدول 2008 هو **2** و**3** إنتاجا و**1** تصديرا، ولعلّه قصد التصدير ؛ اكتب «أوّل مصدّر سنة 2008».
```

### m3

chiffres du texte sans année (Embraer) présentés sans le dire ; deux espaces avant une virgule.

`cours.md` — remplacer :

```
**III** طرف تجاري نشيط وبلد مشعّ في الجنوب.
```

par :

```
**III** طرف تجاري نشيط وبلد مشعّ في الجنوب.

**التواريخ :** أرقام كثيرة في النصّ التأليفي (ص 237-240) بلا سنة ؛ إذا لم نذكر السنة فاكتب «حسب الكتاب».
```

`cours.md` — remplacer :

```
(إمبرائر ثالثة مدنيا) ، مع
```

par :

```
(إمبرائر ثالثة في الطائرات المدنية حسب النصّ، دون سنة)، مع
```

`resume.md` — remplacer :

```
إمبرائر ثالثة في الطائرات المدنية ؛
```

par :

```
إمبرائر ثالثة في الطائرات المدنية (النصّ، دون سنة) ؛
```

`cours.md` — remplacer :

```
**دعائم متنوّعة لا تخلو من نقائص** ، وهي
```

par :

```
**دعائم متنوّعة لا تخلو من نقائص**، وهي
```

### m4

texte et cartes en désaccord, non signalé (règle 63).

`cours.md` — remplacer :

```
وقراءتنا : الداخل يكاد يخلو من المراكز، ما عدا مناوس.
```

par :

```
وقراءتنا : الداخل يكاد يخلو من المراكز، ما عدا مناوس. ويذكر النصّ الصناعات **القديمة** حول بيلو أوريزنتي، بينما تعدّها الخريطة مركزا **حديثا** : انسب كلّ وصف إلى مصدره.
```

`cours.md` — remplacer :

```
قوارص بين ساو باولو وريو ؛
```

par :

```
قوارص بين ساو باولو وريو (والنصّ يذكرها في جنوب البلاد) ؛
```

### m5

révision Q3 : option impossible à écarter avec l'énoncé seul.

`exercices/03-revision.json` — remplacer :

```
"text": "صارت تغلب أيضا على صادرات 2009"
```

par :

```
"text": "صار 76% من المصنوعات المستهلكة مستوردا"
```

`exercices/03-revision.json` — remplacer :

```
ولا تعطي قيمة بالدولار ولا تنفي الإنتاج المحلّي، وحصّة المصنوعات من صادرات 2009 لم تتجاوز 38%.
```

par :

```
ولا تعطي قيمة بالدولار ولا تنفي الإنتاج المحلّي، ولا تقيس نصيب المستورد من الاستهلاك.
```

### m6

défi Q1 : statistique sans son auteur.

`exercices/04-defi.json` — remplacer :

```
14% من البرازيليين يعانون نقص التغذية (2006)
```

par :

```
14% من البرازيليين يعانون نقص التغذية (شازال، 2006)
```

### m7

figure des destinations : les six valeurs n'ont pas `direction="ltr"`. L'application pose la figure en `dir="ltr"`, donc l'affichage y est juste ; dans une page en `rtl` elles mordent sur les barres. Les chapitres 23 à 29 l'écrivent.

`cours.md` — remplacer :

```
<text x="58.3" y="54" text-anchor="end" font-size="11" fill="#0f172a">25.3</text>
```

par :

```
<text x="58.3" y="54" text-anchor="end" direction="ltr" font-size="11" fill="#0f172a">25.3</text>
```

`cours.md` — remplacer :

```
<text x="78.3" y="89" text-anchor="end" font-size="11" fill="#0f172a">23.4</text>
```

par :

```
<text x="78.3" y="89" text-anchor="end" direction="ltr" font-size="11" fill="#0f172a">23.4</text>
```

`cours.md` — remplacer :

```
<text x="125.6" y="124" text-anchor="end" font-size="11" fill="#0f172a">18.9</text>
```

par :

```
<text x="125.6" y="124" text-anchor="end" direction="ltr" font-size="11" fill="#0f172a">18.9</text>
```

`cours.md` — remplacer :

```
<text x="177.0" y="159" text-anchor="end" font-size="11" fill="#0f172a">14</text>
```

par :

```
<text x="177.0" y="159" text-anchor="end" direction="ltr" font-size="11" fill="#0f172a">14</text>
```

`cours.md` — remplacer :

```
<text x="270.5" y="194" text-anchor="end" font-size="11" fill="#0f172a">5.1</text>
```

par :

```
<text x="270.5" y="194" text-anchor="end" direction="ltr" font-size="11" fill="#0f172a">5.1</text>
```

`cours.md` — remplacer :

```
<text x="281.0" y="229" text-anchor="end" font-size="11" fill="#0f172a">4.1</text>
```

par :

```
<text x="281.0" y="229" text-anchor="end" direction="ltr" font-size="11" fill="#0f172a">4.1</text>
```

### m8

pratique Q1 : presque la même question que révision Q6 du chapitre 26.

`exercices/01-pratique.json`, question 1 entière — remplacer par :

```json
{
  "type": "multi",
  "prompt": "اختر كلّ نشاط يعدّه الكتاب من التكنولوجيا العالية التي اقتحمها البرازيل.",
  "options": [
    {
      "id": "a",
      "text": "تخصيب اليورانيوم قرب ريو دي جانيرو"
    },
    {
      "id": "b",
      "text": "تعدين الفولاذ في ميناس غرايس"
    },
    {
      "id": "c",
      "text": "صناعة طائرات EMB 120"
    },
    {
      "id": "d",
      "text": "تركيب السيارات الشعبية"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "c"
    ]
  },
  "explanation": "النووية والطائرات من التكنولوجيا العالية. أمّا الفولاذ فمن الصناعات القديمة، والسيارات من صناعات الجيل الثاني.",
  "difficulty": 1
}
```

## Règles nouvelles

- (audit 39) Sur une carte refaite, chaque symbole de la légende reste sous l'intertitre du manuel : déplacé pour gagner de la place, il change de catégorie.
- (audit 39) Quand deux nombres du manuel se contredisent et que rien ne départage, le cours dit les deux valeurs et ce qui reste vrai dans les deux cas ; il n'en déclare aucun faux.
- (audit 39) Un article de presse qui dit qu'un forum « vient de se former » peut dater une réunion et non la fondation : vérifier avant toute question d'ordre.
- (audit 39) « La moitié pour trois partenaires » se teste en calculant la part que le partenaire non isolé devrait avoir.
