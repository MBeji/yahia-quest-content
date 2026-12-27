# Audit — 40-barazil-daaim (G20, manuel 206422P02 p. 241-254 ; glossaire p. 313, 316 et 317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 6 MAJOR, 8 MINOR ; tous les remplacements sont prêts et testés ensemble.
**Résolution avec le cours seul** : 30 réponses sur 30 conformes aux clés, aucune clé fausse. Limite : la fin du cours (IV-2) et les clés se sont affichées dans la même sortie, et les réponses ont été notées par écrit après ; la résolution n'est donc pas strictement aveugle.
Pages lues à l'image : tome 2, p. 241 à 254, 313, 316 et 317 ; tome 1, p. 32, 35, 62 et 69. Vérifiées dans les fiches seulement : tome 1, p. 34 et 63.
Chapitre livré (`controle.py`) : clé la plus longue 2/22 (9 %), la plus courte 1/22 (5 %).
Remplacements appliqués ensemble sur une copie hors dépôt : clé la plus longue 1/22 (5 %), la plus courte 3/22 (14 %), lettres a6 b5 c6 d5 ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons --strict` et `auditLesson` sans erreur ; notions de 43 à 59 lignes ; cinq cartes rendues par Playwright, aucune étiquette hors cadre ni superposée à une autre. La page entière n'a pas été rendue à 390 px. Les 12 questions réécrites ont été relues et résolues par l'auditeur, qui les a aussi écrites : une seule réponse chacune, mais ce n'est pas une résolution en aveugle.

## Les points à trancher

1. **Cartes, contrôle par calcul sur le PDF vectoriel.** Contours : chaque croquis suit celui de sa propre page (écart moyen 0.24 à 0.29 unité, maximum 0.83 pour les docs 9, 12, 16 et 20). Comparés à `bresil/contour.svg` : docs 16 et 20 à 0.33 et 0.44 en moyenne ; docs 9 et 12 à 1.95 et 4.66, parce que le livre dessine le pays autrement sur ces pages. Accepté.

| Carte | Symboles et classes comptés contre le livre | Défaut |
| --- | --- | --- |
| Doc 9, population | 9 villes, 9 flèches de migration, 4 flèches du front : tout conforme | légende du front (m1) |
| Doc 12, ressources | 12 classes sur 12 ; manganèse 3, bauxite 4, fer 2, hydroélectricité 7, charbon 4, pétrole 2, villes 3 | étiquettes (m1) |
| Doc 15, quatre siècles | sucre 6, or 8, caoutchouc 5, coton 3, café 1 ; élevage 9 et 7 flèches ; peuplement 3 et 2 | deux cercles ajoutés et mal placés, surfaces (M1) |
| Doc 16, transport | 8 avions (3 grands), 6 bateaux (2 grands) | étiquettes (m1) |
| Doc 20, villes | 102 cercles et 4 de légende, tous à moins de 1.2 unité | étiquettes (m1) |

   Doc 20 : São Paulo, Rio et la légende sont dessinés 6 % plus grands que les autres cercles ; écart invisible à l'œil, pas de correction demandée. L'étiquette « بيلو أوريزنتي » touche encore un petit cercle : aucune place libre à côté.
2. **« قراءتنا ».** Sens des flèches de la carte 9 : juste, mesuré sur le tracé, et précisé en M5. Quatrième unité de relief : la carte p. 244 porte bien « هضبة غوييانا » et l'encadré annonce quatre unités sans la nommer ; la mention est honnête.
3. **Défi Q6** (deuxième route et élevage) : retirée (M6).
4. **Quiz Q3** : gabarit d'énoncé seulement (m8). Comparaison automatique de toutes les questions avec les chapitres 01 à 39 et le chapitre 41 dans son état actuel : aucun autre doublon, avant comme après remplacement.
5. **« شرح منّا »** : deux mentions à retirer, le tome 1 dit la chose (m5) ; les autres sont légitimes, aucune définition trouvée dans la leçon ni dans le glossaire.
6. **Sujets délicats** : traite (M4) ; régime militaire, dette et peuplement sont dans les mots du manuel, attribués, avec une date à compléter (m4).
7. **Calculs refaits** : 22.9 / 3 = 7.6 ; 8.1 / 3 = 2.7 ; 236 / 120 = 1.97 ; 84.9 / 22.2 = 3.8 ; somme des flux 119.7 ; quatre firmes 79.47 ; doc 8 à 100 aux deux dates. Barres de la figure 6 proportionnelles.
8. **Cohérence** avec les chapitres 21, 23 et 39 : modèles, définitions et dates concordent.
9. **Acceptés** : révision Q1 et quiz Q5, rappels proches d'une ligne du cours ; défi Q2, proche de l'exemple de II-1 mais qui apporte la différence entre moyenne et répartition. Neuf notions pour un plafond de huit, comme aux chapitres 33 à 39.

**À ajouter aux « Anomalies » de `parts/G20.md`** : (audit 40) n° 15 (emprunts et nouvelle capitale), les deux phrases sont maintenant données à l'élève avec leur page ; doc 6, âges de 1980 et 1990 à 97,8 et 97,7 % ; doc 2, fin du régime militaire en 1984, doc 5 en 1985 ; p. 252, Vale « أوّل منتج » est l'entreprise, le pays est 2e en 2009 (doc 14) ; doc 14, manganèse 6,4 Mt en 1990 puis 1 Mt en 2009 pour 10,3 % du monde, sans doute deux unités différentes (minerai et métal, hypothèse de l'auditeur), ne pas interroger la baisse comme un fait économique ; docs 9, 15 et 16, échelles incompatibles : le pays ferait environ 5000 à 6000 km de large sur les docs 9 et 15, 2250 sur le doc 16, 3900 sur le doc 20, pour environ 4300 en réalité (connaissance extérieure), donc pas de question de distance sur ces cartes ; doc 16, « توباراو » imprimé près de Porto Alegre, alors que le port minéralier de ce nom est près de Vitória, au nord de Rio (connaissance extérieure) ; doc 15, Manaus au XIXe siècle et Recife au XVIIe sont nommées sans cercle ; doc 15, le vert des terres du XIXe siècle n'est pas celui des autres panneaux.

## BLOCKER

Aucun.

## MAJOR

### M1

figure « الدورات الاقتصادية » (doc 15, p. 246), quatre fautes. **(a)** XIXe siècle : Manaus est marquée d'un cercle que le livre n'imprime pas, et 18 unités trop à l'ouest (environ 500 km), d'après sa place au panneau du XXe siècle. **(b)** XVIIe siècle : cercle de Recife ajouté, 9 unités trop au nord ; l'étiquette cache les flèches de l'élevage. **(c)** XVIIe et XVIIIe siècles : le vert « exploité » est fait de morceaux ; toute la côte est du XVIIIe siècle paraît « non exploitée » alors que le livre la peint en vert, et le vert déborde hors du pays au sud. Les surfaces sont redessinées d'après la page et collées au contour. **(d)** XIXe siècle : le vert des terres n'est pas celui de la légende (règle 163). L'étiquette « ريسيف » du XIXe siècle était coupée par le bord.

`cours.md`, panneau du XVIIIe siècle : dans la balise `<path>` qui commence par `<path d="m48 89l-7-3` et finit par `fill="#fff9b3"/>` — remplacer `#fff9b3` par `#c9e097` (rien d'autre dans la balise).

`cours.md` — remplacer :

```
viewBox="0 0 340 416"
```

par :

```
viewBox="0 0 366 416"
```

`cours.md` — la balise entière, unique, qui commence par `<path d="m235 55l1-2` (jusqu'à son `/>`) — remplacer par :

```
<path d="M290 43l-7-3-1 1-9-3-2 1 0-3 2-3-6 3-4 2-8 4-16 4-9 0-7-2-3 2 4 5 1 3-2 2 7 0 15-4 14-3 16 2 M270 162l-2 6 9-13 1-3 0-10 11-7 2 0 4-4 11-1 0-1 4-2 0-3 4-6 1-6 2-3 1-18 1-3 1 2 4-5 0-3 3-1 5-5 2-5 0-7-3-5-5-1-8-6-5-2-7 0 4 12 0 6-7-3-6 0-6 3-3 3 2 5 4 6 1 5-3 10-7 14-3 14-3 0-3-5-2 2 1 5-2 11-3 4-4 10 0 5" fill="#c9e097"/>
```

`cours.md` — la balise entière, unique, qui commence par `<path d="m291 126l-1 0` (jusqu'à son `/>`) — remplacer par :

```
<path d="M304 91l5 1-1 13-3 12-5 5-10 3 4-11 3-15" fill="#fff9b3"/>
```

`cours.md` — supprimer :

```
<path d="m295 53l-1 1-1 1-1-1-1-1 1-1 1-1 1 1 1 1"/>
```

`cours.md` — la balise entière, unique, qui commence par `<circle cx="331" cy="68"` (jusqu'à son `/>`) — supprimer.

`cours.md` — remplacer :

```
<text x="299" y="42">
```

par :

```
<text x="316" y="46">
```

`cours.md` — remplacer :

```
<text x="314" y="79">
```

par :

```
<text x="349" y="80">
```

`cours.md` — remplacer :

```
<text x="308" y="113">
```

par :

```
<text x="341" y="101">
```

`cours.md` — remplacer :

```
<text x="301" y="142">
```

par :

```
<text x="304" y="144">
```

`cours.md` — la balise entière, unique, qui commence par `<path d="m83 177l2-4` (jusqu'à son `/>`) — remplacer par :

```
<path d="M90 173l-10-8-2 1-1-2-3-2-1 1-1-1 6-8 9-5 1-3-2-3-3 0 2-7-5-1-2-6-9-2 2-4-2-3 1-1-1-2 3-6-4-4 1-3-7 0-2-9-3-3-3 1-1-2-5-2-7-3-2-3 0-6-3 0-5 4-2 0-2 2-9-1 0-5-2 1-4 0-1-1-4-1 1-2-4-6 1-2 3-2-1-2 4-5 5-1 2-1 3 0 2-10-2-8 3-1-3-2 0-1 10-3 1 5 7 0 7-5-2-6-2-2 8 2 1-2 8-3-1-1 4 0-1 3 3 1-2 4 0 3 4 4 7-2 5 0 0-2 4-1 3 2 6-1 6-8 1 4 0 4 5 4-8 5-4 3-8 2-7 2-8 2-5-1-3-2-2-5-12 0-15-2-6 1 3 3 9 0 10 3 9 5-4 2-9-2-11-1-6 4-4 3 7 0 11-2 7 3 3 7 11-7 0 5 10-6 7-2-3 4 4 0 6-4 9-1 13 0 8 4 4 7 0 8-1 13-3 5-5 1-13-2-14 1-6-2-6-3-9-2-11 2 5 7 9 4 8 8 8 18 6 14 2 9-2 4-5 6-1 4 4 6 1 3" fill="#fff9b3"/>
```

`cours.md` — remplacer :

```
<text x="146" y="71">
```

par :

```
<text x="148" y="69">
```

`cours.md` — remplacer :

```
fill="#d0e072"
```

par :

```
fill="#c9e097"
```

`cours.md` — la balise entière, unique, qui commence par `<circle cx="209" cy="231"` (jusqu'à son `/>`) — supprimer.

`cours.md` — remplacer :

```
<text x="214" y="223">
```

par :

```
<text x="236" y="225">
```

`cours.md` — remplacer :

```
<text x="328" y="251">
```

par :

```
<text x="350" y="261">
```

### M2

quatre cartes sur cinq n'ont aucune lecture (docs 12, 15, 16 et 20) : l'élève voit des symboles sans savoir quoi en tirer (règles 32 et 63). Une phrase par carte, dans les limites de longueur des notions.

`cours.md` — remplacer :

```
- **الثمن :** رحابة البلاد وكثرة
```

par :

```
قراءة الخريطة (قراءتنا) : الخشب والمطّاط في الشمال، والسهول الخصبة على الساحل الشرقي وفي الجنوب، ومضلع الجفاف في الشمال الشرقي. الحديد في كراخاس وميناس غرايس، والمنغنيز في أمازونيا، والنفط قرب سلفادور وريو دي جانيرو، ومحطّات الكهرماء خاصّة على نهري بارانا وساو فرنسيسكو.

- **الثمن :** رحابة البلاد وكثرة
```

`cours.md` — remplacer :

```
- بانتهاء كلّ دورة يدخل الإقليم في **أزمة** (ص 246).
```

par :

```
- بانتهاء كلّ دورة يدخل الإقليم في **أزمة** (ص 246). وتبيّن الخرائط الأربع (قراءتنا) أنّ المجال المستغلّ كان في القرن 17 شرقي البلاد وضفّتي الأمازون الأدنى، ثم شمل في 18 أغلب الوسط والشرق، ولم تبق في 20 سوى جيوب غير مستغلّة.
```

`cours.md` — remplacer :

```
ثم بُرمجت طريق ثانية بطول **4000 كم** غايتها استيطان فلّاحين وافدين.
```

par :

```
ثم بُرمجت طريق ثانية بطول **4000 كم** غايتها استيطان فلّاحين وافدين. وعلى خريطة النقل (قراءتنا) : طرقات كثيفة في الجنوب الشرقي والجنوب والشمال الشرقي، متباعدة في أمازونيا ؛ وأكبر المطارات في برازيليا وريو دي جانيرو وساو باولو. رموز بعض المطارات والموانئ دون اسم في الكتاب.
```

`cours.md` — remplacer :

```
**العوائق** (ص 253) : 
```

par :

```
في خريطة المدن (قراءتنا) تكبر الدوائر في ساو باولو ثم ريو دي جانيرو، وتقلّ المدن في الشمال والوسط الغربي. **العوائق** (ص 253) : 
```

### M3

contradiction du manuel tue à l'élève (anomalie 15 de la fiche). P. 251 : le premier modèle, jusqu'en 1964, se fait « دون التعويل على الموارد المالية الأجنبية ». P. 254 : les emprunts extérieurs ont financé « بناء العاصمة الجديدة », chantier de 1958 à 1960. Le quiz Q1 s'appuyait sur la première phrase et la révision Q3 sur la seconde. Le cours donne les deux ; la révision Q3 porte maintenant sur le doc 6.

`cours.md` — remplacer :

```
ودعم المؤسّسات ومنح الامتيازات للمستثمرين والمصدّرين.
```

par :

```
ودعم المؤسّسات ومنح الامتيازات للمستثمرين والمصدّرين (ص 254). **انتبه :** العاصمة بُنيت بين 1958 و1960، والكتاب يقول (ص 251) إنّ نموذج ما قبل 1964 لم يعوّل على الموارد المالية الأجنبية. قولان لا يوفّق الكتاب بينهما : انسب كلّا منهما إلى صفحته.
```

`quiz.json` — remplacer :

```
ما الذي موّل التصنيع في النموذج القائم على القومية الاقتصادية (إلى 1964) ؟
```

par :

```
حسب النصّ التأليفي (ص 251)، ما الذي موّل التصنيع في نموذج القومية الاقتصادية (إلى 1964) ؟
```

`exercices/03-revision.json`, question 3 entière — remplacer par :

```json
{
  "prompt": "بين 1980 و2008 نزلت حصّة من هم دون 15 سنة من 38.1% إلى 26.3% من سكّان البرازيل، وارتفعت حصّة فئة 15–64 سنة من 55.6% إلى 67.2%. ماذا يترتّب على ذلك ؟",
  "options": [
    {
      "id": "a",
      "text": "صار كلّ من بلغ 15 سنة يعمل فعلا",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "b",
      "text": "تكبر فئة سنّ العمل فتزداد الحاجة إلى الشغل"
    },
    {
      "id": "c",
      "text": "تراجع عدد سكّان البلاد لأنّ حصّة الأطفال نزلت",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "d",
      "text": "صار كبار السنّ أغلب السكّان بدل الأطفال",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "b",
  "explanation": "ارتفعت حصّة من هم في سنّ العمل، وهم رصيد للإنتاج وطلب على مواطن الشغل. والحصّة لا تقول كم يعمل منهم فعلا، ونزول حصّة الأطفال لا يعني تراجع عدد السكّان.",
  "difficulty": 2
}
```

### M4

traite des esclaves présentée comme un apport : sous la question « ماذا أضافت للاقتصاد », le cours écrit que « هجرة العبيد الأفارقة » a « fourni » la main-d'œuvre, puis le bilan et le résumé la fondent dans « وافدة منذ القرن 16 » (p. 252, règle 119). Les mots du manuel restent, attribués ; la contrainte est nommée comme ajout de notre part.

`cours.md` — remplacer :

```
ووفّرت **«هجرة العبيد الأفارقة»** (عبارة الكتاب) اليد العاملة لمغارس قصب السكّر والبنّ وضيعات القطن والتبغ.
```

par :

```
وفي مغارس قصب السكّر والبنّ وضيعات القطن والتبغ اشتغل أفارقة **مستعبَدون** : يسمّي الكتاب ذلك «هجرة العبيد الأفارقة»، وهو **نقل قسري وعمل بالإكراه** لا هجرة اختيارية (توضيح منّا).
```

`cours.md` — remplacer :

```
وافدة منذ القرن 16، وداخلية منذ 17
```

par :

```
وافدة منذ القرن 16، ومعها نقل قسري لأفارقة مستعبَدين ؛ وداخلية منذ 17
```

`resume.md` — remplacer :

```
هجرات وافدة منذ القرن 16 وداخلية منذ 17
```

par :

```
هجرات وافدة منذ القرن 16 (ومعها نقل قسري لأفارقة مستعبَدين) وداخلية منذ 17
```

### M5

questions d'entraînement qui rejouent mot pour mot un encadré du cours (règles 7 et 55) : pratique Q1 (« verifie » de I-3), Q3 (« verifie » de III-2), Q5 (piège de III-1, avec deux options qui ne sont que l'inverse l'une de l'autre), Q6 (« verifie » de IV-2) ; boss Q3 (exemple de II-2) ; révision Q5 (exemple de IV-1) et Q6 (piège de III-2). Nouvelles tâches sur les docs 1, 2, 9, 11, 13, 19, 23 et 25. La lecture de la carte 9 précise l'origine des flèches, mesurée sur le tracé.

`cours.md` — remplacer :

```
الأسهم تتّجه نحو الداخل والوسط الغربي وأعالي الأمازون ومصبّه ؛ جبهة الريادة على الحدّ الشرقي للأمازون.
```

par :

```
الأسهم تنطلق من داخل الشمال الشرقي غربا وجنوبا، ومن ساو باولو نحو الوسط الغربي، ومن مناوس نحو أعالي الأمازون ومصبّه ؛ جبهة الريادة على الحدّ الشرقي للأمازون وتتقدّم غربا.
```

`exercices/01-pratique.json`, question 1 entière — remplacer par :

```json
{
  "prompt": "كتبت مجلّة العالم الثالث (1998) عن الفترة بين 1964 و1990 أنّ الدولة موّلت الاقتصاد «بالاستثمار في البنية التحتية والمؤسسات العمومية والخاصة». أيّ دور للدولة يصفه هذا القول ؟",
  "options": [
    {
      "id": "a",
      "text": "دولة تكتفي بالتنظيم وتترك الإنتاج للخواصّ",
      "misconceptionTag": "hist.chrono.phases-confondues"
    },
    {
      "id": "b",
      "text": "دولة تمنع نشاط الخواصّ وتحتكر كلّ الإنتاج",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "c",
      "text": "دولة تستثمر بنفسها وتدعم الخواصّ"
    },
    {
      "id": "d",
      "text": "دولة تبيع مؤسّساتها لتسدّد ديونها الخارجية",
      "misconceptionTag": "hist.chrono.phases-confondues"
    }
  ],
  "correctOption": "c",
  "explanation": "الاستثمار في المؤسسات العمومية والخاصة معا يعني دولة حاضرة في الاقتصاد دون إقصاء الخواصّ. أمّا الاكتفاء بالتنظيم وبيع المؤسّسات فمن النموذج الثالث، منذ التسعينات.",
  "difficulty": 1
}
```

`exercices/01-pratique.json`, question 3 entière — remplacer par :

```json
{
  "prompt": "مدينة أولى دُشّنت سنة 1960 على بعد 900 كم من الساحل، وثانية تبلغها السفن الكبرى على بعد 1200 كم من المحيط. ما المدينتان على الترتيب ؟",
  "options": [
    {
      "id": "a",
      "text": "برازيليا ثم مناوس"
    },
    {
      "id": "b",
      "text": "سلفادور ثم بليم",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "برازيليا ثم بليم",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "ريو دي جانيرو ثم مناوس",
      "misconceptionTag": "hist.chrono.phases-confondues"
    }
  ],
  "correctOption": "a",
  "explanation": "برازيليا عاصمة بُنيت في الداخل ودُشّنت سنة 1960. ومناوس في قلب الأمازون تصلها السفن الكبرى عبر النهر. أمّا بليم وريو دي جانيرو فساحليتان.",
  "difficulty": 1
}
```

`exercices/01-pratique.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "أيّ جمع بين الإقليم والمناخ والمنتجات يصحّ في البرازيل ؟",
  "options": [
    {
      "id": "a",
      "text": "الجنوب : استوائي، مطّاط وكاكاو",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "b",
      "text": "الساحل الشرقي : شبه مداري، صوجا وأرزّ",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "c",
      "text": "الشمال : مداري رطب، قطن وبنّ",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "d",
      "text": "الجنوب : شبه مداري، صوجا وقوارص"
    }
  ],
  "correctOption": "d",
  "explanation": "الجنوب شبه مداري تناسبه الصوجا والأرزّ والقوارص. والمطّاط والكاكاو في الشمال الاستوائي، والقطن والبنّ وقصب السكّر على الساحل الشرقي المداري الرطب.",
  "difficulty": 1
}
```

`exercices/01-pratique.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "سدّد البرازيل قبل الأجل 15.5 مليار دولار لصندوق النقد الدولي، فوفّر 900 مليون دولار من خدمة الدين. من أين يأتي هذا التوفير ؟",
  "options": [
    {
      "id": "a",
      "text": "من تخفيض منحه الصندوق في أصل الدين",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "b",
      "text": "من فوائد لم يعد عليه دفعها"
    },
    {
      "id": "c",
      "text": "من بيع مؤسّسات عمومية في السنة نفسها",
      "misconceptionTag": "hist.chrono.phases-confondues"
    },
    {
      "id": "d",
      "text": "من قرض جديد حلّ محلّ القديم",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "خدمة الدين أصل وفوائد. من يعيد الأصل قبل أجله لا يدفع فوائد السنوات الباقية. والوثيقة ترجع التسديد إلى مدّخرات البنك المركزي، لا إلى تخفيض ولا إلى قرض جديد.",
  "difficulty": 2
}
```

`exercices/02-boss.json`, question 3 entière — remplacer par :

```json
{
  "prompt": "يقول تلميذ : «كلّ الهجرات الداخلية في البرازيل تنطلق من جهة الشرق». أيّ معطى من خريطة تحرّكية السكّان (الوثيقة 9) ينقض قوله ؟",
  "options": [
    {
      "id": "a",
      "text": "تيّارات تخرج من مناوس نحو أعالي الأمازون"
    },
    {
      "id": "b",
      "text": "كثافة تفوق 50 ساكنا في الكم² على الساحل الشرقي",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "c",
      "text": "تيّار يخرج من ساو باولو نحو الوسط الغربي",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "حاضرتان تتجاوز كلّ منهما 10 ملايين ساكن",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    }
  ],
  "correctOption": "a",
  "explanation": "مناوس في قلب الأمازون، غربا، ومنها تخرج تيّارات : يكفي هذا لنقض «كلّ». أمّا تيّار ساو باولو فينطلق من الشرق ويوافق القول، والكثافة وحجم الحواضر لا يبيّنان اتّجاه الهجرة.",
  "difficulty": 2
}
```

`exercices/03-revision.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "سوق السيارات بالبرازيل سنة 2005 (ANFAVEA) : فيات الإيطالية 20.78% ؛ واليابانية هوندا 3.60% وطويوطا 1.74% وميتسوبيشي 1.03% ونيسان 0.49%. أيّ حكم يصحّ ؟",
  "options": [
    {
      "id": "a",
      "text": "كثرة الشركات اليابانية تجعل اليابان في الصدارة",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "b",
      "text": "نصيب نيسان من السوق يفوق نصيب ميتسوبيشي",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "الأربع اليابانية معا دون نصف حصّة فيات"
    },
    {
      "id": "d",
      "text": "تنتج فيات خُمس سيارات العالم",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    }
  ],
  "correctOption": "c",
  "explanation": "مجموع الشركات اليابانية 6.86%، ونصف حصّة فيات 10.39%. عدد الشركات لا يدلّ على وزنها، والنسب تخصّ سوق البرازيل لا العالم.",
  "difficulty": 2
}
```

`exercices/03-revision.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "يكتب تلميذ : «لم تكن للبرازيل صناعة قبل أزمة 1929». بمَ تصحّح قوله اعتمادا على لولانو (1976) ؟",
  "options": [
    {
      "id": "a",
      "text": "كانت له صناعات نسيج وغذاء تقليدية"
    },
    {
      "id": "b",
      "text": "كان يصنع كلّ ما يستهلكه سكّانه",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "c",
      "text": "كان يصدّر معدّات النقل والمواد الكيميائية",
      "misconceptionTag": "hist.chrono.phases-confondues"
    },
    {
      "id": "d",
      "text": "كانت شركاته العمومية تنتج الفولاذ والنفط",
      "misconceptionTag": "hist.chrono.phases-confondues"
    }
  ],
  "correctOption": "a",
  "explanation": "كان التصنيع محدودا لا معدوما : نسيج وصناعات غذائية تقليدية، والباقي مورَّد. ومعدّات النقل والكيمياء والشركات العمومية الكبرى جاءت بعد الأزمة.",
  "difficulty": 2
}
```

### M6

défi : quatre questions sur six ne demandent rien de neuf (règles 7, 9 et 55). Q1 rejoue le piège de IV-1, Q3 celui de IV-2 ; Q5 est un rappel du doc 18. Q6 rapproche la deuxième route (doc 17, 1982, route seulement « programmée ») de l'élevage (p. 253), que le livre ne relie jamais : la clé « الغاية المعلنة… لا تضمن من يجني ثماره » est une conclusion de l'auteur. Remplacées ; la nouvelle Q6 garde le doc 17 et demande ce qu'il ne prouve pas.

`exercices/04-defi.json`, question 1 entière — remplacer par :

```json
{
  "prompt": "سنة 2008 بلغ رصيد الاستثمار الأجنبي المباشر في البرازيل 288 مليار دولار، وبلغ دينه الخارجي 198.4 مليارا. جمعهما تلميذ وكتب : «على البلاد أن تسدّد 486.4 مليارا». ما الخطأ ؟",
  "options": [
    {
      "id": "a",
      "text": "المبلغان من سنتين مختلفتين فلا يجمعان",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "الدين جزء من رصيد الاستثمار فلا يضاف إليه",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "الاستثمار مشاريع تملكها شركات، لا قرض تسدّده البلاد"
    },
    {
      "id": "d",
      "text": "الرصيد يقيس ما يستثمره البرازيل في الخارج",
      "misconceptionTag": "hist.acteurs.positions-interverties"
    }
  ],
  "correctOption": "c",
  "explanation": "الرصيد قيمة ما تملكه شركات أجنبية من مشاريع في البلاد : كلفته أرباح ترحَّل، لا أقساط تُسدَّد. أمّا الدين فيُسدَّد أصله وفوائده. والمبلغان من سنة 2008.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 3 entière — remplacer par :

```json
{
  "prompt": "سنة 2002 عادلت خدمة الدين الخارجي البرازيلي 9.7% من الناتج الداخلي الخام و84.9% من الصادرات. ماذا نستخرج من النسبتين معا ؟",
  "options": [
    {
      "id": "a",
      "text": "قيمة الصادرات تفوق قيمة الناتج",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "الدين كلّه يساوي 9.7% من الناتج",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "الصادرات نحو 85% من الناتج",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "الصادرات نحو 11% من الناتج"
    }
  ],
  "correctOption": "d",
  "explanation": "المبلغ المدفوع واحد : 9.7 من 100 من الناتج تساوي 84.9% من الصادرات، فالصادرات 9.7 ÷ 0.849 أي نحو 11.4% من الناتج. لذلك يثقل الدين على الصادرات أكثر ممّا يبدو من نسبته إلى الناتج.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "كلفة ساعة العمل الصناعي سنة 2001 : 3.0 دولارات بالبرازيل و8.1 بكوريا الجنوبية. تريد شركة إلكترونيات أن تختار مناوس لهذا السبب وحده. أيّ اعتراض تسنده الوثيقة 18 (2006) ؟",
  "options": [
    {
      "id": "a",
      "text": "نقص المؤهّلين وبطء الشحن قد يستهلكان فارق الكلفة"
    },
    {
      "id": "b",
      "text": "المنطقة الحرّة مخصّصة للشركات البرازيلية دون غيرها",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "c",
      "text": "ساعة العمل بالبرازيل أغلى منها في كوريا الجنوبية",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "مناوس مدينة صغيرة لا صناعة فيها ولا شركات عالمية",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "a",
  "explanation": "الأجر جزء من الكلفة. وتشتكي شركات مناوس من نقص اليد العاملة المؤهّلة ومن النقل والميناء. وفي المنطقة الحرّة شركات عالمية وبرازيلية معا.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "يذكر هـ. تيري (1982) أنّ الطريق عبر الأمازونية الأولى انطلقت أشغالها سنة 1970 وأُنجزت سنة 1973، وأنّ طريقا ثانية بُرمجت لتنشأ على طولها مراكز لاستيطان الفلّاحين. أيّ جملة لا يثبتها هذا النصّ ؟",
  "options": [
    {
      "id": "a",
      "text": "أُنجزت الطريق الأولى في السبعينات",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "كانت للطريق الثانية غاية اجتماعية معلنة",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "استقرّ الفلّاحون فعلا على طول الطريق الثانية"
    },
    {
      "id": "d",
      "text": "بُرمج للطريق الثانية أن تنشأ عليها مراكز استيطان",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "c",
  "explanation": "البرمجة إعلان نيّة، لا نتيجة. النصّ يقول ما خُطّط له ولا يقول من استقرّ ولا كم عددهم : لإثبات ذلك يلزم شاهد آخر.",
  "difficulty": 3
}
```

## MINOR

### m1

figures 1, 2, 4 et 5, étiquettes et légende. Carte 9 : la légende de « جبهة ريادة » a perdu sa flèche. Doc 12 : « الأمازون » est posé sur l'affluent du nord, « البارا » cache l'embouchure, et la ligne de l'équateur n'a pas de nom. Doc 16 : « رسيف » est plus proche de l'avion sans nom de Salvador que du sien, « ساو باولو » chevauche « باراناغوا », deux lignes sans nom. Doc 20 : cinq étiquettes cachent des cercles ou s'en éloignent, « ساو باولو » couvre celui de Curitiba.

`cours.md` — remplacer :

```
<path d="M180 410h24" stroke="#111" stroke-width="4" stroke-dasharray="3 3"/>
```

par :

```
<path d="M180 412h24" stroke="#111" stroke-width="4" stroke-dasharray="3 3"/><path d="M188 409l4-6 4 6z" fill="#111"/>
```

`cours.md` — remplacer :

```
<text x="66" y="56">
```

par :

```
<text x="62" y="69">
```

`cours.md` — remplacer :

```
<text x="195" y="66">
```

par :

```
<text x="181" y="80">
```

`cours.md` — remplacer :

```
<text x="295" y="177">
```

par :

```
<text x="306" y="46">خط الاستواء</text><text x="295" y="177">
```

`cours.md` — remplacer :

```
<text x="324" y="143">
```

par :

```
<text x="326" y="133">
```

`cours.md` — remplacer :

```
<text x="267" y="257">
```

par :

```
<text x="256" y="250">
```

`cours.md` — remplacer :

```
<text x="249" y="266">
```

par :

```
<text x="249" y="268">
```

`cours.md` — remplacer :

```
<text x="118" y="52">
```

par :

```
<text x="312" y="42">خط الاستواء</text><text x="314" y="254">مدار الجدي</text><text x="118" y="52">
```

`cours.md` — remplacer :

```
viewBox="0 0 345 352"
```

par :

```
viewBox="0 0 362 352"
```

`cours.md` — remplacer :

```
<text x="221" y="261">
```

par :

```
<text x="243" y="262">
```

`cours.md` — remplacer :

```
<text x="170" y="254">
```

par :

```
<text x="229" y="276">
```

`cours.md` — remplacer :

```
<text x="298" y="117">
```

par :

```
<text x="343" y="118">
```

`cours.md` — remplacer :

```
<text x="264" y="159">
```

par :

```
<text x="321" y="161">
```

`cours.md` — remplacer :

```
<text x="277" y="252">
```

par :

```
<text x="297" y="239">
```

`cours.md` — remplacer :

```
<text x="146" y="292">
```

par :

```
<text x="222" y="298">
```

### m2

chiffre du texte retiré sans le dire : p. 252, « أكثر من نصف مليون مهاجر سنويا ». Aucun document ne l'appuie, mais l'élève le lit dans son livre : l'attribuer (règle 91). Le doc 8 perd aussi deux lignes sans avertissement (règle 81).

`cours.md` — remplacer :

```
ويرى الكتاب أنّها ما زالت تسهم في توسيع السوق وتوفير الكفاءات.
```

par :

```
ويقول الكتاب (ص 252) إنّ البلاد ما زالت تستقبل «أكثر من نصف مليون مهاجر سنويّا» يوسّعون السوق ويوفّرون الكفاءات : لا وثيقة تسند هذا العدد، فانسبه إلى النصّ.
```

`cours.md` — remplacer :

```
و«سود» 5% ثم 7.4% (1991 و2007).
```

par :

```
و«سود» 5% ثم 7.4% (1991 و2007) ؛ والباقي 1.6% ثم 0.9% («هنود أمريكيون وصفر» و«أُخر»).
```

### m3

« البنية العمرية الفتيّة » n'est pas confrontée au tableau placé dessous, où les moins de 15 ans reculent de 38.1 à 26.3 % ; les âges de 1980 et 1990 font 97.8 et 97.7 % et non 100 (p. 242), sans que le cours le dise.

`cours.md` — remplacer :

```
- **البنية العمرية الفتيّة** (حسب الكتاب) :
```

par :

```
- **البنية العمرية الفتيّة** (حسب الكتاب ؛ والجدول يبيّن أنّ حصّة من هم دون 15 سنة تتراجع) :
```

`cours.md` — remplacer :

```
اكتبها «في سنّ النشاط».
```

par :

```
اكتبها «في سنّ النشاط». وأعمار 1980 و1990 مجموعها في الكتاب 97.8% و97.7% لا 100%.
```

### m4

écarts de dates et de rangs du manuel non dits : fin du régime militaire en 1984 (doc 2) ou 1985 (doc 5) ; Vale « أوّل منتج » (l'entreprise, p. 252) et le Brésil 2e producteur (doc 14) ; dette de 183 milliards en mars 2006 et « أكثر بلدان العالم استدانة » (doc 25) contre « العالم النامي » (p. 254).

`cours.md` — remplacer :

```
ويحتكر السلطة، حسب الكتاب (ص 241)، إلى سنة 1984.
```

par :

```
ويحتكر السلطة، حسب الكتاب، إلى سنة 1984 (الوثيقة 2) أو 1985 (نهاية المرحلة في جدول ص 242).
```

`cours.md` — remplacer :

```
وهي، حسب الكتاب، أوّل منتج ومصدّر للحديد في العالم.
```

par :

```
وهي، حسب الكتاب، أوّل منتج ومصدّر للحديد في العالم (الشركة ؛ أمّا البلد فالثاني إنتاجا سنة 2009، الوثيقة 14).
```

`cours.md` — remplacer :

```
أكثر من **60 مرّة** منذ بداية الستّينات.
```

par :

```
أكثر من **60 مرّة** منذ بداية الستّينات (ص 254). وفي مارس 2006 كان 183 مليارا، وتسمّيه الوثيقة 25 «أكثر بلدان العالم استدانة» : اكتب «العالم النامي» كما في النصّ التأليفي.
```

### m5

« شرح منّا » là où le livre dit la chose : « التصنيع المعوّض للتوريد » (tome 1, p. 62) et « الإصلاح الهيكلي » (tome 1, p. 63, déjà enseigné au chapitre 23). « خدمة الدين » n'a pas de page (tome 1, p. 34, règle 92). « نادي باريس » est abrégé au point de perdre ses 19 pays et sa date (p. 316).

`cours.md` — remplacer :

```
**التصنيع المعوّض للتوريد** (شرح منّا) : صناعة محلّية تنتج ما كان يُورَّد.
```

par :

```
**التصنيع المعوّض للتوريد** (درس التفاوت في التقدّم، ص 62) : تعويض واردات المنتجات الاستهلاكية بالإنتاج الوطني.
```

`cours.md` — remplacer :

```
**برنامج الإصلاح الهيكلي** (شرح منّا) : حزمة إصلاحات ليبرالية يلتزم بها البلد، ويقضي، حسب الكتاب، بإزالة
```

par :

```
**برنامج الإصلاح الهيكلي** (درس التفاوت في التقدّم، ص 63) : شروط يلتزم بها البلد المقترض مقابل قروض صندوق النقد الدولي ؛ ويقضي هنا (ص 251–252) بإزالة
```

`cours.md` — remplacer :

```
**خدمة الدين** (درس الأدفاق المالية) :
```

par :

```
**خدمة الدين** (درس الأدفاق المالية، ص 34) :
```

`cours.md` — remplacer :

```
مجموعة بلدان دائنة متقدّمة تعيد جدولة ديون البلدان النامية.
```

par :

```
مجمّع 19 بلدا متقدّما دائنا أُنشئ سنة 1956، يتدخّل لإعادة جدولة ديون البلدان النامية العاجزة عن التسديد.
```

### m6

carte des climats (doc 11, p. 244) réduite à trois climats sur cinq : manquent le tropical à savane et le tropical sec, qui explique le « مضلع الجفاف ».

`cours.md` — remplacer :

```
شبه مداري بالجنوب (صوجا وأرزّ وقوارص).
```

par :

```
شبه مداري بالجنوب (صوجا وأرزّ وقوارص). وتضيف الخريطة (ص 244) المداري بالوسط (سافانا) والمداري الجاف بالشمال الشرقي (أحراش).
```

### m7

chiffres sans année dans le manuel, donnés comme datés ou intemporels : 480 millions d'hectares, 18 milliards de tonnes, 85 %, parts de marché des médicaments et de l'informatique.

`cours.md` — remplacer :

```
أراض صالحة للزراعة نحو **480 مليون هكتار**،
```

par :

```
أراض صالحة للزراعة نحو **480 مليون هكتار** (دون سنة في الكتاب، كأرقام كراخاس والسدود أسفله)،
```

`cours.md` — remplacer :

```
و**ثلثا** مبيعات المعلوماتية ؛
```

par :

```
و**ثلثا** مبيعات المعلوماتية (دون سنة) ؛
```

### m8

quiz Q3 : même énoncé, au mot près, que `01-harb-alamiyya-ula/02-boss` Q4 (« رتّب هذه الأحداث من الأقدم إلى الأحدث »). Les événements diffèrent, ce n'est pas un gabarit de fond ; l'énoncé dit maintenant de quoi il s'agit.

`quiz.json` — remplacer :

```
رتّب هذه الأحداث من الأقدم إلى الأحدث.
```

par :

```
رتّب محطّات تدخّل الدولة البرازيلية في الحكم والمجال والاقتصاد، من الأقدم إلى الأحدث.
```

## Règles nouvelles

- (audit 40) Sur une carte refaite, une surface se trace en suivant les points du contour, jamais par morceaux posés dessus : un liseré oublié sur la côte se lit comme une classe de la légende.
- (audit 40) Un lieu que le livre nomme sans point reste sans point ; s'il en faut un, le prendre sur un autre panneau de la même figure, au même contour.
- (audit 40) Chaque carte du cours a sa phrase de lecture : contrôler carte par carte, une seule carte commentée ne vaut pas pour les autres.
- (audit 40) Un texte qui programme ou annonce ne prouve pas un résultat : la clé d'une question ne conclut pas à l'effet, elle peut au contraire demander ce que le texte ne prouve pas.
- (audit 40) Deux ratios au même numérateur (service de la dette sur le PIB et sur les exportations) donnent le rapport des dénominateurs : bonne question de défi, à calcul unique.
- (audit 40) Avant « شرح منّا », chercher aussi dans les tableaux du tome 1, pas seulement dans ses encadrés de définition.
