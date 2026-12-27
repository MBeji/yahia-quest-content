# Audit — 42-sahil-hasilat-tanmiya (G22, manuel 206422P02 p. 270-285)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 19 MAJOR, 18 MINOR ; tous les remplacements sont prêts et testés ensemble. **Peut partir** une fois le BLOCKER et les MAJOR appliqués.
**Résolution avec le cours seul** : 30 questions sur 30 conformes aux clés. Une clé, conforme au cours, enseigne pourtant un fait que le manuel contredit (B1).
Pages lues à l'image : tome 2, p. 270 à 286 (images 128 à 144). Tableaux des docs 1 à 4, 6, 9, 11, 13, 14, 16 à 18, 20, 22, 23, 25 : manuel = fiche = cours, sans écart de recopie. Texte p. 281-285 lu en entier.
Chapitre livré (`controle.py`) : clé la plus longue 2/27 (7 %), la plus courte 3/27 (11 %).
Remplacements appliqués ensemble sur une copie hors dépôt : 1/27 (4 %) et 3/27 (11 %) ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons --strict` et `auditLesson` sans erreur ; 12 tableaux sans débordement à 390 px ; cinq figures rendues et regardées. Les trois questions réécrites ont été résolues par l'auditeur, qui les a aussi écrites : une seule réponse défendable chacune, mais ce n'est pas une résolution en aveugle.

## Les points à trancher

1. **Doc 9 ou doc 3 : produit total ou par habitant ?** Mêmes valeurs sous deux titres. Deux recoupements désignent le produit par habitant : la courbe du doc 10 (Mali, environ 3.3 % de moyenne sur 1980-2009, contre 1.4 %) et la population du Niger, triplée de 1975 à 2010 (p. 286). C'est une déduction, pas une phrase du livre ; les périodes comparées pour le Mali diffèrent (1970-2008 et 1980-2009). La conclusion « moins de 7 % » reste vraie.
2. **Écarts signalés par l'auteur.** À supprimer : industrie 30 % / 14.5 % (faux écart), « trente derniers ». À raccourcir : revenu le plus bas au Mali. À reformuler : analphabétisme 80 % (texte non daté), noix de Gambie, zone franc. À garder tels quels : urbanisation du Mali, 603 dollars en Mauritanie, couverture sous 50 %.
3. **Contour `sahel/contour.svg`, destiné au chapitre 43.** Pays, positions et échelle justes. Trois défauts de tracé : frontières communes dessinées deux fois, bord du cadre tracé en bleu comme une côte, petits retours de trait sur la côte. **Prendre `/tmp/claude-0/s/145414191837/scratchpad/aud42/contour.svg`** : mêmes coordonnées (points du PDF), aucun chevauchement entre pays, chaque limite tracée une fois, 3243 caractères.
4. **F2** relue sur le tracé vectoriel : 30 points, écart maximal 0.1 point. **F3** : 29 oasis, 8 classes. **F4** : symboles, voies et légende conformes. **F5** : quatre rapports 1995 et quatre 2008 recalculés, justes. La barre « 500 km » du doc 21 vaut environ 330 km : l'auteur a raison de ne pas la reprendre.
5. **Calculs refaits** : population 76.7 (somme exacte) ; couvertures 43.4, 33.2, 57.2, 57.4, 35.3, 25.2, 79.1, 40.3 ; déficits 1421 et 744 ; aide en part du produit, six baisses et une hausse ; aide par habitant, cinq hausses et une baisse. Tous justes.
6. **Sujets sensibles.** Peuls et Touaregs : à réécrire (cours et 01 Q3). Mortalité, faim, analphabétisme des femmes : chiffres datés et attribués, ton neutre ; rien à changer hors la date manquante. Colonisation : correction gardée, complétée.
7. **« شرح منّا »** : deux mentions fausses (البنية الثنائية, النقص النوعي). Les autres (نصيب الفرد, القدرة الشرائية, أمل الحياة, أزمة هيكلية, composantes de l'IDH) sont acceptées : aucune définition trouvée dans les fiches G01-G03, G05, G06 et le glossaire ; les autres fiches n'ont pas été fouillées pour ces termes. Le produit intérieur brut est défini p. 56 (G05).
8. **Cohérence** : pas de contradiction avec les chapitres 23 et 24. Le chapitre 24 explique déjà les deux seuils de revenu ; le 42 doit le rappeler. **Empiètement sur G23** : aucun. **Doublons** : aucun avec les questions des chapitres 19 à 41 (comparaison automatique des énoncés ; seules des consignes génériques se ressemblent).
9. **Citation listée par `controle.py`** : phrase d'élève (02), légitime. Nombres 1421 et 744 : calculés dans la question.

**À ajouter aux « Anomalies » de `parts/G22.md`** : (audit 42) docs 3 et 9, mêmes taux 1970-2008 imprimés comme croissance du produit par habitant (p. 271) et du produit total (p. 273) : la première lecture s'accorde seule avec le doc 10 (Mali, moyenne d'environ 3.3 % sur 1980-2009) et avec la population du Niger (5.3 puis 15.9 millions, p. 286), ne jamais écrire que le produit du Niger a baissé ; doc 3, Afrique subsaharienne 1640 (1999) puis 1233 (2008), bases très probablement différentes, ne pas interroger l'évolution ; doc 2, 30.4 milliards de dollars (2009) contre environ 50 milliards déduits du doc 3 et de la population, ne pas en tirer un produit par habitant ; doc 21, barre de 500 km fausse (environ 330 km à l'échelle de la carte), ne pas la reprendre ; doc 22, la Gambie n'y figure pas, il ne contredit donc pas la p. 284 ; p. 283, « لا تتعدّى 30% » est un plafond, compatible avec les 14.5 % du tableau ; p. 282, taux de scolarisation et d'analphabétisme sans année ; p. 271 et 313, deux seuils portant sur deux indicateurs (900 dollars de revenu national, 750 dollars de produit) ; p. 279, « كانت كلّها مستعمرات فرنسية » inexact pour la Guinée-Bissau (connaissance extérieure).

## BLOCKER

### B1. `exercices/03-revision.json` (p. 271, 273, 286)

Q4 : la question fait dire que le produit du Niger a baissé en moyenne chaque année de 1970 à 2008. La même valeur est imprimée au doc 3 (p. 271) pour le produit **par habitant**. Population multipliée par trois de 1975 à 2010 (5.3 à 15.9 millions, p. 286) : une baisse de 1.3 % par habitant va avec un produit total en hausse. Question à remplacer (libellés par identifiant, clé c inchangée).

**Q4, remplacement** (`misconceptionTag` à revoir sur les distracteurs) :

- énoncé : بلد مفترض من الساحل : نموّ ناتجه 8% في سنة ممطرة ثم 1% في سنة جفاف. كيف يصف الكتاب مثل هذا النموّ، وبمَ يفسّره خاصة ؟
- a : نموّ مطّرد، لأنّ النسبتين موجبتان معا
- b : نموّ متذبذب، سببه تقلّب المساعدات الخارجية
- c : نموّ متذبذب، سببه تأثّر الفلاحة بالأمطار
- d : نموّ كاف، لأنّه بلغ عتبة 7% في سنة
- explication : التذبذب تغيّر حادّ من سنة إلى أخرى، ويفسّره الكتاب خاصة بتأثّر الفلاحة بتقلّب الأمطار. النسبتان موجبتان لكنّ الفارق بينهما كبير، والعتبة مطلوبة بصفة متواصلة لا في سنة واحدة.

## MAJOR

### M1. `cours.md` (p. 271, 273, 286)

Doc 9 : les huit taux (sept lisibles des deux côtés) sont ceux du produit **par habitant** (doc 3). Recoupement interne : la courbe du doc 10 donne pour le Mali une moyenne d'environ 3.3 % de 1980 à 2009, contre 1.4 % au doc 9. Le cours renvoie au titre du document sans dire lequel est cohérent.

**Actuel** :

```text
**معدّل نموّ الناتج، الفترة 1970-2008** (الوثيقة 9، تقرير 2010) :
```

**Remplacement** :

```text
**معدّل النموّ السنوي، الفترة 1970-2008** (الوثيقتان 3 و9، تقرير 2010) :
```

### M2. `cours.md` (p. 271, 273, 286)

Même défaut, phrase sous le tableau.

**Actuel** :

```text
ويطبع الكتاب القيم ذاتها في الوثيقة 3 عن نصيب الفرد : انسب كلّ استشهاد إلى عنوان وثيقته.
```

**Remplacement** :

```text
يطبع الكتاب القيم نفسها مرّتين : لنموّ **نصيب الفرد** (الوثيقة 3) ولنموّ **الناتج** (الوثيقة 9). والقراءة المنسجمة هي نصيب الفرد : منحنى مالي أسفله يدور متوسّطه حول 3%، لا 1.4%. فاكتب «معدّل نموّ نصيب الفرد»، ولا تكتب أنّ ناتج النيجر تقلّص. وتبقى النتيجة صحيحة : حتى إن أضفت النموّ الطبيعي للسكّان (من 2.1% إلى 3.7%، ص 286) ظلّ النموّ دون 7%.
```

### M3. `cours.md` (p. 273)

Même défaut, exemple résolu.

**Actuel** :

```text
**لأنّ** معدّل 1970-2008 لا يتجاوز 2.0% في أيّ من البلدان الثمانية.
```

**Remplacement** :

```text
**لأنّ** معدّل نموّ نصيب الفرد (1970-2008) لا يتجاوز 2.0% في أيّ من البلدان الثمانية.
```

### M4. `cours.md` (p. 273)

Même défaut, `::: retenir`.

**Actuel** :

```text
نموّ متذبذب بفعل الأمطار، وضعيف : معدّل 1970-2008 أقصاه 2.0% (بوركينا)، دون عتبة 7%.
```

**Remplacement** :

```text
نموّ متذبذب بفعل الأمطار، وضعيف : معدّل نموّ نصيب الفرد (1970-2008) أقصاه 2.0% (بوركينا)، والنموّ دون عتبة 7%.
```

### M5. `resume.md` (p. 273)

Même défaut, résumé.

**Actuel** :

```text
متذبذب بفعل الأمطار وضعيف ؛ معدّل 1970-2008 أقصاه 2.0%، دون عتبة 7% (إعلان الألفية 2000).
```

**Remplacement** :

```text
متذبذب بفعل الأمطار وضعيف : نموّ نصيب الفرد (1970-2008) أقصاه 2.0%، والنموّ دون عتبة 7% (إعلان الألفية 2000 حسب الكتاب).
```

### M6. `cours.md` (p. 271)

Doc 3, Afrique subsaharienne : 1640 puis 1233 dans une colonne où les huit pays montent. Les deux valeurs n'ont très probablement pas la même base (règle 103). Le tableau les donne sans un mot.

**Actuel** :

```text
| إفريقيا جنوب الصحراء | 1640 ثم 1233 | دون معطى | دون معطى |
```

**Remplacement** :

```text
| إفريقيا جنوب الصحراء | 1233 (2008) | دون معطى | دون معطى |
```

### M7. `cours.md` (p. 271, 281)

Suite : phrase à ajouter sous le tableau.

**Actuel** :

```text
**النصّ التأليفي** (ص 281) :

- مجموع
```

**Remplacement** :

```text
يطبع الكتاب لإفريقيا جنوب الصحراء 1640 دولارا سنة 1999 : لا تستنتج منها تراجعا، فالقيم ارتفعت في كلّ بلدان الجدول، والأرجح أنّ 1640 محسوبة بالقدرة الشرائية (تنبيه منّا من خارج الكتاب). قارن سنة 2008 وحدها.

**النصّ التأليفي** (ص 281) :

- مجموع
```

### M8. `exercices/04-defi.json` (p. 271)

Q1 : l'énoncé et le distracteur b reposent sur cette baisse douteuse (« تراجع ») ; sans elle, la question se réduit à 1087 < 1233, un rappel. Remplacer (clé a inchangée).

**Q1, remplacement** (`misconceptionTag` à revoir sur les distracteurs) :

- énoncé : غينيا بساو والنيجر : الناتج للفرد 538 و364 دولارا (2008)، وحصّة 10% الأفقر من الدخل 2.9% و2.3%، وحصّة 10% الأغنى 28.0% و36.7% (تقرير 2010). ما الاستنتاج السليم ؟
- a : النيجر أدنى متوسّطا وأشدّ تفاوتا بين فئاته
- b : غينيا بساو أشدّ تفاوتا لأنّ متوسّطها أعلى
- c : النيجر أعلى متوسّطا لأنّ حصّة أغنيائه أكبر
- d : البلدان متماثلان لأنّ حصّتي الأفقر متقاربتان
- explication : ينال 10% الأغنى بالنيجر حوالي 16 ضعف ما يناله 10% الأفقر، مقابل حوالي 10 أضعاف بغينيا بساو. المتوسّط يقيس المستوى، والحصص تقيس التوزيع : لا يُستنتج أحدهما من الآخر.

### M9. `cours.md` (p. 279)

Zone franc : « تصحيح منّا » arrive sans dire ce que le livre imprime (« وقد كانت كلّها مستعمرات فرنسية »), et la correction, qui vient de l'extérieur, ne le dit pas. L'écart sert l'élève, qui a le livre sous les yeux : le garder, complet.

**Actuel** :

```text
(تصحيح منّا : غينيا بساو كانت مستعمرة برتغالية لا فرنسية.)
```

**Remplacement** :

```text
(يكتب الكتاب، ص 279، أنّ الستّة «كانت كلّها مستعمرات فرنسية». تصحيح منّا من خارج الكتاب : غينيا بساو كانت مستعمرة برتغالية ؛ فاكتب «أغلبها مستعمرات فرنسية سابقة».)
```

### M10. `cours.md` (p. 277, 283)

Industrie 30 % contre 14.5 % : fausse contradiction. « لا تتعدّى 30% » est un plafond, que 14.5 % respecte. Écart inutile, à supprimer (le distracteur 03 Q3 b reste bon : son explication dit déjà « سقف »).

**Actuel** :

```text
يقول النصّ إنّها لا تتعدّى 30% في جلّ هذه البلدان ؛ والجدول يعطي 14.5% على أقصى تقدير : استشهد بالجدول.
```

**Remplacement** :

```text
(supprimer)
```

### M11. `cours.md` (p. 282, 272)

Analphabétisme : le « 80 % » du texte n'est pas daté, le tableau l'est (2005-2008). Rien ne permet de les opposer (règle 148) : dater, non rejeter. Les parts d'enfants non scolarisés et les 90 % de femmes au Niger sont aussi sans année, ce que le cours ne dit pas.

**Actuel** :

```text
- يذكر النصّ أنّ أمّية النيجر ومالي وبوركينا فاسو تفوق 80% ؛ والجدول يعطي 71.3% و75.8% و71.3% : استشهد بأرقام الجدول مع سنتها.
```

**Remplacement** :

```text
- نسب التمدرس والأمّية في النصّ (ص 282) مذكورة دون سنة، ومنها «تفوق 80%» بالنيجر ومالي وبوركينا فاسو. أمّا أرقام الجدول فمؤرّخة (2005-2008) : استشهد بها.
```

### M12. `cours.md` (p. 282)

« البنية الثنائية » porte « شرح منّا » : le manuel l'explique p. 282 (« فهو يجمع بين فلاحة تقليدية مهيمنة وفلاحة عصرية محدودة الانتشار »).

**Actuel** :

```text
**البنية الثنائية** (شرح منّا) : تعايش فلاحة تقليدية مهيمنة مع فلاحة عصرية محدودة.
```

**Remplacement** :

```text
**البنية الثنائية** (ص 282) : قطاع يجمع بين فلاحة تقليدية مهيمنة وفلاحة عصرية محدودة الانتشار.
```

### M13. `cours.md` (p. 282)

« النقص النوعي » porte « شرح منّا » : le manuel le décrit p. 282.

**Actuel** :

```text
**سوء التغذية** أو النقص **النوعي** (شرح منّا) : غذاء غير متوازن.
```

**Remplacement** :

```text
**سوء التغذية** أو النقص **النوعي** (ص 282) : وجبة غير متوازنة، أغلبها حبوب ثانوية وجذور، وقليلة الحليب واللحوم.
```

### M14. `cours.md` (p. 282-283)

Peuls et Touaregs : la même puce lie les éleveurs nommés, les conflits, le troupeau et la désertification ; elle omet que le manuel dit les deux systèmes traditionnels **complémentaires** (p. 282). Séparer, et mettre la sécheresse en tête comme le fait le livre.

**Actuel** :

```text
- **الرحّل** (من البال والطوارق حسب الكتاب) ينزلون جنوبا إذا اشتدّ الجفاف بحثا عن المرعى، فتحدث نزاعات مع القرى. القطيع يزداد ؛ و**الرعي المفرط** يسهم في **التصحّر** وتقلّص المراعي.
```

**Remplacement** :

```text
- **النظامان التقليديان متكاملان** (ص 282). وكلّما اشتدّ الجفاف ارتحل **الرعاة الرحّل** (يذكر الكتاب البال Peuls والطوارق) إلى الجنوب بحثا عن المرعى، فتحدث نزاعات مع سكّان القرى (ص 283).
- **القطيع** يزداد فيشتدّ الضغط على الموارد ؛ و**الرعي المفرط** يسهم في **التصحّر** وتقلّص المراعي.
```

### M15. `exercices/01-pratique.json` (p. 283)

Q3 : la question ne retient des éleveurs nomades que le conflit. Interroger la cause que donne le manuel (clé d inchangée).

**Q3, remplacement** (`misconceptionTag` à revoir sur les distracteurs) :

- énoncé : لماذا يرتحل الرعاة الرحّل إلى الجنوب كلّما اشتدّ الجفاف، حسب الكتاب ؟
- a : للعمل أجراء في ضيعات القطن
- b : للاستقرار نهائيا في الزراعة المروية
- c : لبيع قطعانهم في موانئ التصدير
- d : للبحث عن مرعى لقطعانهم
- explication : الجفاف يقلّص المرعى في الشمال، فيرتحل الرعاة بقطعانهم بحثا عنه في الجنوب. اليد الأجيرة والأراضي المروية من سمات الفلاحة العصرية، ولا يذكر الكتاب بيعا في الموانئ.

### M16. `cours.md` (p. 276)

Docs 16 et 17 : 41 nombres dans un seul paragraphe, illisible à 390 px, alors que la consigne 3 (p. 276) demande d'en tirer le bilan. Mettre en deux tableaux.

**Actuel** :

```text
**القطيع** (ألف رأس، 1990 ثم 2008، الوثيقة 16) : **السنغال** أبقار 2465 ثم 3207، أغنام 3400 ثم 5241، خنازير 164 ثم 325 ؛ **مالي** 4996 ثم 8278، و6086 ثم 9500، و56 ثم 75 ؛ **بوركينا** 4040 ثم 9167، و5047 ثم 7482، و545 ثم 3039 ؛ **النيجر** 3061 ثم 8737، و5486 ثم 10192، و37 ثم 40 (بنفس الترتيب). **زراعات التصدير** (ألف طن، معدّل 1989-1991 ثم 2008، الوثيقة 17) : **القطن** : السنغال 11 ثم 47، مالي 109 ثم 239، بوركينا 70 ثم 210، تشاد 30 ثم 82. **الفول السوداني** : السنغال 757 ثم 731، غامبيا 96 ثم 136، مالي 180 ثم 325، بوركينا 134 ثم 300، تشاد 62 ثم 403. (قطن غامبيا : 200 سنة 2008 دون قيمة سابقة، فلا يقارن.)
```

**Remplacement** :

```text
**القطيع** (ألف رأس، 1990 ثم 2008، الوثيقة 16)، ثم **زراعات التصدير** (ألف طن، معدّل 1989-1991 ثم 2008، الوثيقة 17) :

| البلد | الأبقار | الأغنام | الخنازير |
|---|---|---|---|
| السنغال | 2465 ثم 3207 | 3400 ثم 5241 | 164 ثم 325 |
| مالي | 4996 ثم 8278 | 6086 ثم 9500 | 56 ثم 75 |
| بوركينا فاسو | 4040 ثم 9167 | 5047 ثم 7482 | 545 ثم 3039 |
| النيجر | 3061 ثم 8737 | 5486 ثم 10192 | 37 ثم 40 |

| البلد | القطن | الفول السوداني |
|---|---|---|
| السنغال | 11 ثم 47 | 757 ثم 731 |
| غامبيا | دون قيمة ثم 200 | 96 ثم 136 |
| مالي | 109 ثم 239 | 180 ثم 325 |
| بوركينا فاسو | 70 ثم 210 | 134 ثم 300 |
| تشاد | 30 ثم 82 | 62 ثم 403 |
```

### M17. `cours.md` (p. 270)

F1. « السودان » est écrit sur la République centrafricaine ; « مالي » est à cheval sur la frontière du Niger ; « المغرب » est posé sur la bande côtière du Sahara occidental, que le livre sépare par un pointillé (son étiquette est plus au nord, hors du cadre) ; frontières doublées ; le cadre de la mer est tracé en bleu comme une côte ; la légende chevauche la mer. Remplacer toute la balise `<svg>` par `n1.svg` (« المغرب » retiré).

**Remplacement** : contenu entier de `/tmp/claude-0/s/145414191837/scratchpad/aud42/n1.svg`, à la place de la 1ᵉ balise `<svg>` du cours.

### M18. `cours.md` (p. 274)

F3. « السودان » est à cheval sur la limite sud-est du Tchad ; l'étiquette du fleuve Sénégal cache une oasis. Le reste est conforme : 29 oasis sur 29, 8 classes de légende sur 8, 7 villes sur 7. Remplacer par `n3.svg`.

**Remplacement** : contenu entier de `/tmp/claude-0/s/145414191837/scratchpad/aud42/n3.svg`, à la place de la 3ᵉ balise `<svg>` du cours.

### M19. `cours.md` (p. 278)

F4. « السنغال » déborde au Mali ; غامبيا et غينيا بساو, écrits dans le livre, manquent ; mêmes traits doublés et même cadre bleu qu'en F1. Symboles conformes : 9 mines, 7 centres industriels, 2 champs de pétrole, 3 ports, 12 entrées de légende. Remplacer par `n4.svg`.

**Remplacement** : contenu entier de `/tmp/claude-0/s/145414191837/scratchpad/aud42/n4.svg`, à la place de la 4ᵉ balise `<svg>` du cours.

## MINOR

### m1. `cours.md` (p. 273)

F2 : la courbe est exacte (30 points, écart maximal 0.1 point avec le tracé du PDF), mais elle barre l'étiquette « عتبة 7% ». Remplacer par `n2.svg`.

**Remplacement** : contenu entier de `/tmp/claude-0/s/145414191837/scratchpad/aud42/n2.svg`, à la place de la 2ᵉ balise `<svg>` du cours.

### m2. `cours.md` (p. 279)

F5 : le trait de 50 % barre les valeurs 43.4 % et 40.3 %. Remplacer par `n5.svg`.

**Remplacement** : contenu entier de `/tmp/claude-0/s/145414191837/scratchpad/aud42/n5.svg`, à la place de la 5ᵉ balise `<svg>` du cours.

### m3. `cours.md` (p. 270, 271)

Produit total de 30.4 milliards (2009) : le doc 3 et la population donnent environ 50 milliards (2008) ; 30.4 ferait 396 dollars par habitant. L'élève qui divise se contredit. Prévenir en une phrase.

**Actuel** :

```text
ويذكر النصّ التأليفي (ص 281) أكثر من 5 ملايين كم²
```

**Remplacement** :

```text
لا تحسب نصيب الفرد من هذا المجموع : 30.4 مليارا على 76.7 مليونا تعطي حوالي 400 دولار، دون قيم سبعة من البلدان الثمانية في الوثيقة 3.

ويذكر النصّ التأليفي (ص 281) أكثر من 5 ملايين كم²
```

### m4. `cours.md` (p. 271, 313)

Deux seuils (750 dollars de PIB, 900 dollars de revenu national) sans explication, alors que le chapitre 24 l'explique.

**Actuel** :

```text
ولا عتبة الدخل المنخفض (900 دولار في السنة).
```

**Remplacement** :

```text
ولا عتبة الدخل المنخفض (900 دولار في السنة). وللدخل عتبتان في الكتاب : 750 دولارا من الناتج للفرد (2005، ص 313) و900 دولار من الدخل القومي للفرد (ص 271، دون ذكر السنة) ؛ اذكر المؤشّر مع العتبة.
```

### m5. `cours.md` (p. 281, 271)

Mali « revenu le plus bas » : l'écart est réel en 2008 comme en 1999 et sert l'élève ; phrase à raccourcir.

**Actuel** :

```text
- يذكر النصّ أنّ أدنى معدّلات الدخل في مالي والنيجر. وفي الوثيقة 3 (2008) النيجر هو الأدنى (364) أمّا مالي ففيها 688 : إن استشهدت بالوثيقة فاذكر النيجر.
```

**Remplacement** :

```text
- يذكر النصّ مالي والنيجر مثالين لأدنى الدخول ؛ وفي الوثيقة 3 النيجر وحده هو الأدنى سنة 2008 (364، ومالي 688) : استشهد بالنيجر.
```

### m6. `cours.md` (p. 272, 282)

« Les trente derniers » : exact pour sept pays sur huit, à deux rangs près. Le détail ne sert pas l'élève : garder la formule à écrire.

**Actuel** :

```text
يقول النصّ إنّ هذه البلدان ضمن الثلاثين الأخيرة من 167. يصحّ ذلك على سبعة منها ؛ أمّا موريتانيا (136) فقبلها بقليل. اكتب أنّها في مؤخّرة الترتيب، بين الرتبتين 136 و167.
```

**Remplacement** :

```text
البلدان الثمانية في مؤخّرة الترتيب، بين الرتبتين 136 و167 من 167 بلدا (2010).
```

### m7. `cours.md` (p. 284, 278)

Noix : le doc 22 ne contredit pas le texte, il ne cite pas la Gambie. Le dire ainsi.

**Actuel** :

```text
- يقول النصّ إنّ غامبيا تصدّر الجوز بصفة شبه كلّية ؛ والوثيقة تعطي الجوز لغينيا بساو : استشهد بالوثيقة.
```

**Remplacement** :

```text
- ينسب النصّ (ص 284) تصدير الجوز بصفة شبه كلّية إلى غامبيا، ولا ترد غامبيا في الوثيقة 22 ؛ والمعطى المرقّم يخصّ غينيا بساو (92%) : استشهد به.
```

### m8. `cours.md` (p. 271)

Exemple : « لأنّ المتوسّط يختلف من بلد إلى آخر » est une tautologie, pas une cause.

**Actuel** :

```text
أي قرابة ثلاثة أضعاف، **لأنّ** المتوسّط يختلف من بلد إلى آخر.
```

**Remplacement** :

```text
أي قرابة ثلاثة أضعاف : الفارق **بين** البلدان كبير.
```

### m9. `cours.md` (p. 283)

15 % de l'emploi industriel : pas d'année dans le livre.

**Actuel** :

```text
تشغّل 15% على أقصى تقدير،
```

**Remplacement** :

```text
تشغّل 15% على أقصى تقدير (دون ذكر السنة)،
```

### m10. `cours.md` (p. 273)

Seuil de 7 % : l'attribuer au manuel.

**Actuel** :

```text
**عتبة 7%** : ينصّ إعلان «التنمية للألفية الثالثة» (2000) على أنّ
```

**Remplacement** :

```text
**عتبة 7%** (ص 273) : ينصّ إعلان «التنمية للألفية الثالثة» (2000)، حسب الكتاب، على أنّ
```

### m11. `cours.md` (p. 278)

Lecture de F4 : le pétrole, son oléoduc, le manganèse et le zinc sont dessinés mais jamais lus ; graphie différente de F3.

**Actuel** :

```text
وواغادوغو ونيامي ؛ والمعادن : حديد زويرات، ويورانيوم آرليت، وذهب جنوب مالي وبوركينا، وفسفاط تياس وغاو ؛ والبلدان الحبيسة
```

**Remplacement** :

```text
وواقادوقو ونيامي ؛ والمعادن : حديد زويرات، ويورانيوم آرليت، وذهب جنوب مالي وبوركينا، وفسفاط تياس وغاو، ومنغنيز وزنك طمباوو ؛ والنفط قبالة نواكشوط وبجنوب تشاد، ومنه أنبوب إلى ميناء كريبي ؛ والبلدان الحبيسة
```

### m12. `cours.md` (p. 279)

Commerce : 16 nombres en une phrase, dont l'exemple résolu a besoin. Mettre en tableau.

**Actuel** :

```text
**قيمها** (مليون دولار، واردات ثم صادرات، 1995 ثم 2008) : السنغال 1224 و531 ثم 6528 و2170 ؛ مالي 774 و443 ثم 3339 و1918 ؛ بوركينا 484 و171 ثم 1749 و441 ؛ النيجر 345 و273 ثم 1247 و503.
```

**Remplacement** :

```text
**القيم** (مليون دولار، 1995 ثم 2008، الوثيقة 23) :

| البلد | الواردات | الصادرات |
|---|---|---|
| السنغال | 1224 ثم 6528 | 531 ثم 2170 |
| مالي | 774 ثم 3339 | 443 ثم 1918 |
| بوركينا فاسو | 484 ثم 1749 | 171 ثم 441 |
| النيجر | 345 ثم 1247 | 273 ثم 503 |
```

### m13. `cours.md` (p. 279)

« أكبر بثلاث مرّات » se lit « quatre fois ».

**Actuel** :

```text
**لأنّ** الواردات أكبر بثلاث مرّات.
```

**Remplacement** :

```text
**لأنّ** الواردات تساوي ثلاثة أمثال الصادرات.
```

### m14. `exercices/01-pratique.json` (p. 270)

Q2 : l'énoncé au pluriel attend deux pays.

**Actuel** :

```text
ما البلدان الأكبر مساحة بين بلدان الساحل الثمانية ؟
```

**Remplacement** :

```text
ما أكبر بلدين مساحة بين بلدان الساحل الثمانية ؟
```

### m15. `exercices/02-boss.json` (p. 271)

Q6 : « تتكرّر مع الجفاف » dépasse le doc 5, qui ne donne la cause que pour 2009 ; accord fautif dans l'explication.

**Actuel** :

```text
الأزمة حلقة من سلسلة تتكرّر مع الجفاف، لا حادثا معزولا
```

**Remplacement** :

```text
الأزمة حلقة من سلسلة أزمات بالنيجر، لا حادث معزول
```

### m16. `exercices/02-boss.json` (p. 271)

Q6, explication.

**Actuel** :

```text
وتذكّر بسوابق ثلاثة بالنيجر.
```

**Remplacement** :

```text
وتذكّر بثلاث سوابق بالنيجر دون ذكر أسبابها.
```

### m17. `exercices/02-boss.json` (p. 275)

Q4, explication : la surface n'est pas imprimée, mais elle se déduit (production sur rendement) et dément l'option c.

**Actuel** :

```text
ولا بسبب وحيد، ولا تذكر المساحة.
```

**Remplacement** :

```text
ولا بسبب وحيد. وقسمة الإنتاج على المردود تعطي بمالي مساحة أوسع من السنغال، لا العكس.
```

### m18. `exercices/04-defi.json` (p. 279)

Q3 : la clé est la seule option sans « لأنّ » (indice de forme) et « سنتين مختلفتين » est inexact, 2008 étant commune.

**Actuel** :

```text
المؤشّران يقارنان سنتين مختلفتين، فلا يُجمعان في حساب واحد
```

**Remplacement** :

```text
لأنّ المؤشّرين لا ينطلقان من السنة نفسها، فلا يُجمعان في حساب
```

## Règles nouvelles

- (audit 42) Deux tableaux qui portent les mêmes chiffres sous deux titres se départagent par une autre donnée de la leçon (courbe, population) avant d'écrire une question sur l'un d'eux.
- (audit 42) « لا يتعدّى » donne un plafond : une valeur plus basse dans un tableau ne le contredit pas.
- (audit 42) Un chiffre du texte sans année ne contredit pas un tableau daté : dire que l'année manque et citer le tableau.
- (audit 42) Une correction « منّا » cite d'abord ce que le livre imprime, avec la page, et dit si elle vient de l'extérieur.
- (audit 42) Le déplacement d'un peuple s'interroge par la cause que donne le manuel, jamais par le seul conflit.
- (audit 42) Sur une carte, une limite commune est tracée une fois, le bord du cadre n'est jamais tracé comme une côte, et le nom d'un voisin est posé dans son territoire ou retiré.
- (audit 42) Plus de dix nombres dans une phrase deviennent un tableau, vérifié à 390 px.
