# Audit — 38-manhajiyyat-wathaiq-jughrafiyya (GM2, manuel 206422P02 p. 218-227)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 7 MAJOR, 7 MINOR ; tous les remplacements sont prêts et testés ensemble.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant le cours, les clés et les explications ; 30 réponses sur 30 conformes. Deux doutes notés à ce moment : défi Q5 (seconde réponse défendable, B1) et révision Q6 (ordre de l'introduction et du développement, levé par la remarque de la p. 225).
Pages lues à l'image : tome 2, p. 175, 181 et 218 à 227, toutes. Transcription de la fiche juste. Le reste (p. 11, 174, 197, méthode d'histoire p. 311-316, p. 81-85) est vérifié dans les fiches seulement.
Chapitre livré (`controle.py`) : clé la plus longue 0/20, la plus courte 2/20 (10 %).
Remplacements appliqués ensemble sur une copie hors dépôt : clé la plus longue 0/20, la plus courte 3/20 (15 %), lettres 5/5/5/5 ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons --strict` et `auditLesson` sans erreur ; notions de 48 à 60 lignes ; à 390 px, page et neuf tableaux sans débordement, deux figures lisibles (rendu Playwright avec une feuille de style proche, pas celle de l'application). Les quatre questions réécrites ont été résolues à froid : une seule réponse chacune, conforme à la clé.
Réserve de mesure : `controle.py` applique un seuil ; au caractère près, boss Q3 et Q6 ont une clé plus longue d'un seul caractère.

Réponses à l'aveugle : quiz 1c 2a ; 3 l1-r2 l2-r4 l3-r1 l4-r3 ; 4 b-d-a-c ; 5d ; 6 b,c. Pratique 1b 2a 3c ; 4 l1-r2 l2-r4 l3-r3 l4-r1 ; 5d 6b. Boss 1d ; 2 c,d ; 3a ; 4 b-d-a-c ; 5c 6b. Révision 1 l1-r2 l2-r3 l3-r1 ; 2d 3a ; 4 a,b,c ; 5c ; 6 d-c-a-e-b. Défi 1b 2a ; 3 a,b,c ; 4d 5c 6b.

## Les points à trancher

1. **Formules** : l'auteur a raison. ضارب, p. 221 : 1 + 1.5 × 100 = 151, alors que le livre écrit 2.5 ; la formule juste est 1 + 1.5 = 2.5. Taux annuel, p. 220 : le « 1 » est hors de la parenthèse ; la racine sixième de 2.5 est 1.165, soit 16.5 % par an. La méthode reste celle du manuel. Il manquait la conduite le jour de l'examen (M5).
2. **Document 3** : trois valeurs du même PIB, 9225 (somme), 9335 (imprimé) et 10300 (p. 175, année 2004, enseigné au chapitre 34). 23190 ne correspond à aucune : il demanderait 10551 milliards pour 455 millions d'habitants. Piste : 8826 / 23190 donne 380.6 millions d'habitants, presque la population des Quinze (379.4) ; 23190 pourrait être un PIB par habitant des Quinze venu d'une autre série. Le chômage de 9.1 % ne sort pas non plus de 7.6 et 13.1 pondérés par la population (8.5). La ligne vient donc probablement de plusieurs sources (« ومصادر أخرى »), sans preuve. Surface et population sont justes. Le cours ignorait 10300 (M3).
3. **Six membres en 1973** : lecture juste. Six avant l'élargissement, neuf après (carte p. 174). La note n'était pas citée, et le nom « الاتحاد الأوروبي » est anachronique (m2).
4. **Corrigé** : il suit les trois consignes, dans l'ordre. Les gains politiques y ont leur place, puisque la consigne 3 les demande et que seul le document 1 les effleure : l'apport du cours 34 est nécessaire. Mais la phrase attribuée à la p. 181 ne s'y trouve pas. La main-d'œuvre moins chère a sa place : c'est le document 3, avec « قراءة منّا » ; il faut dire à qui elle profite. Le coût net manquait (M4).
5. **Démarches** : étapes et verbes du manuel tous présents, dans l'ordre. Tableau et graphiques complets. Le texte n'avait pas d'erreur courante, et deux exemples sautaient la première étape (M6). La photographie n'a pas d'exemple dans le cours ; pratique Q6 la fait travailler. Rien sur la carte, renvoyée au GM3.
6. **Questions** : la méthode est appliquée et les données sont dans l'énoncé. Défauts : B1, M1, M2, m1. Calculs : 7 questions sur 30 avant, 6 après, sous le quart.
7. **Courbe** : points et valeurs exacts. Hausse par an : 4.4, 9.7, 11.2, 16, 24.9, 24.3 millions ; taux : 10.6, 9.1, 5.3, 4.7, 4.6, 3.3 %. Lecture juste ; détails en m3.
8. **390 px** : aucun débordement, avant comme après.

Doublons : aucun avec les chapitres 01 à 37 ; le chapitre 39 n'est pas comparé. Neuf notions pour un plafond de huit, comme aux chapitres 33 à 36 : pas de correction demandée.

**À ajouter aux « Anomalies » de `parts/GM2.md`** : (audit 38) n° 5, troisième valeur du PIB des Vingt-Cinq en 2004 : 10300 milliards d'euros (doc 6, p. 175) contre 9335 imprimé et 9225 par addition ; 23190 par habitant ne correspond à aucune des trois et le chômage de 9,1 % ne sort pas des deux autres lignes (8,5 % pondéré par la population) : ligne probablement composée de plusieurs sources ; n° 8, « six membres » est l'effectif d'avant l'élargissement de 1973 ; n° 9, sens à enseigner pour « تباطؤ » : la courbe monte encore mais se rapproche de l'horizontale ; n° 2, le manuel ne donne aucun exemple du taux annuel, 16,5 % est notre calcul.

## BLOCKER

### B1

défi Q5 : deux réponses défendables. « تباطأ النموّ » se juge aussi par le taux, et le cours enseigne lui-même cette distinction sur la courbe des touristes. Le taux annuel passe de 5.2 % (1980-1990) à 3.7 % (1990-1995) : la croissance a bien ralenti. La clé ne vaut que pour la hausse en milliards. En plus, la question rejoue la remarque du cours sur la dernière période de 5 ans.

`exercices/04-defi.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "مؤشّر إنتاج القمح سنة 2010 (100 = سنة 1990) : 300 بالبلد «أ» و150 بالبلد «ب». يقول تلميذ : «ينتج أ ضعف ما ينتجه ب». ما الحكم؟",
  "options": [
    {
      "id": "a",
      "text": "صحيح، لأنّ 300 ضعف 150 والأساس واحد للبلدين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "صحيح، لأنّ الإنتاج زاد بـ200% في «أ» و50% في «ب»",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "خطأ، فالمؤشّر يقيس نموّ كلّ بلد لا حجم إنتاجه"
    },
    {
      "id": "d",
      "text": "خطأ، لأنّ إنتاج «أ» ثلاثة أضعاف إنتاج «ب»",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "c",
  "explanation": "100 هي إنتاج كلّ بلد سنة 1990، لا قيمة مشتركة. فإذا مرّ «أ» من 1 إلى 3 ملايين طنّ و«ب» من 20 إلى 30 مليونا، صحّ المؤشّران وبقي «ب» أكبر منتج. الزيادة بـ200% و50% صحيحة، لكنّها تقيس النموّ لا الحجم.",
  "difficulty": 3
}
```

## MAJOR

### M1

révision Q3 : une erreur d'impression du manuel devient la réponse d'une question, par un élève fictif (règle 126). Remplacée par la lecture d'un vrai document de la p. 219 ; aucune question du chapitre n'en utilisait.

`exercices/03-revision.json`, question 3 entière — remplacer par :

```json
{
  "prompt": "عمود من كتاب الجغرافيا (ص 219)، مجموعه 100% : تأهيل عال 38.5%، متوسّط 27%، ضعيف 25%، ضعيف جدّا 9.5%. أيّ جملة يسمح بها؟",
  "options": [
    {
      "id": "a",
      "text": "يفوق العالي الضعيف والضعيف جدّا مجتمعين"
    },
    {
      "id": "b",
      "text": "ارتفع نصيب التأهيل العالي حتى صار الأوّل",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "عدد ذوي التأهيل العالي 38.5 مليون عامل",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "d",
      "text": "يمثّل العالي والمتوسّط معا نصف المجموع",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "a",
  "explanation": "25 + 9.5 = 34.5%، أقلّ من 38.5%. العمود الواحد يبيّن بنية لا تطوّرا، فلا نقول «ارتفع». والنسبة ليست عددا من العمّال. والعالي والمتوسّط معا 65.5%، أي قرابة الثلثين.",
  "difficulty": 2
}
```

### M2

défi Q4 : la question rejoue mot pour mot le `::: piege` de la notion « التركيبة » (un plan par document), ce que la règle 55 interdit en défi.

`exercices/04-defi.json`, question 4 entière — remplacer par :

```json
{
  "prompt": "تخطيطك : I المظاهر، II العوامل، III الانعكاسات. ونصّ مفترض يقول : «انتقلت مصانع النسيج إلى الداخل منذ 1995 لأنّ أجوره أقلّ، فتضاعف سكّان مدنه الصغرى». أين تستغلّه؟",
  "options": [
    {
      "id": "a",
      "text": "في المظاهر وحدها، فموضوعه انتقال المصانع",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "b",
      "text": "في العوامل وحدها، ففيه سبب صريح هو الأجور",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "c",
      "text": "في فقرة مستقلّة تلخّصه قبل العناصر الثلاثة",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "d",
      "text": "في العناصر كلّها، فكلّ جزء منه يخدم عنصرا"
    }
  ],
  "correctOption": "d",
  "explanation": "الانتقال مظهر، وانخفاض الأجور عامل، وتضاعف سكّان المدن انعكاس. حصر النصّ في عنصر واحد يضيّع جزأين منه، وتلخيصه على حدة استعراض لا استغلال.",
  "difficulty": 3
}
```

### M3

document 3 : le cours ne dit pas que la leçon du chapitre 34 donne 10300 pour la même grandeur et la même année. L'élève qui a appris 10300 ne sait que faire.

`cours.md` — remplacer :

```
**انتبه في الوثيقة 3 :** مجموع 8826 و399 هو 9225 لا 9335 ؛ و23190 للفرد لا يوافق قسمة 9335 على 455 (قرابة 20500). اعتمد عمودي 15 والعشرة، ولا تحتجّ بناتج عمود 25. ونسبة 40% (الدخل، الوثيقة 5، قياسا بأوروبا الغربية) و23% تقريبا (الناتج للفرد، 5315 من 23380، الوثيقة 3) مؤشّران مختلفان : اذكر كلّا بوثيقته.
```

par :

```
**انتبه لناتج «25 عضوا» في الوثيقة 3 :** يطبع الكتاب 9335، ومجموع 8826 و399 هو 9225 ؛ ودرس البناء الأوروبي (ص 175) يعطي 10300 لسنة 2004. و23190 للفرد لا يوافق أيّا من الثلاثة (9335 على 455 تعطي قرابة 20500). والأرجح أنّ الأرقام من مصادر أو سنوات مختلفة، فالمصدر يقول «ومصادر أخرى» (استنتاج منّا). فقارن الأعضاء الخمسة عشر بالعشرة، ولا تستعمل ناتج الـ25 ولا ناتج الفرد فيه.

ونسبة 40% (الدخل، الوثيقة 5، قياسا بأوروبا الغربية) و22.7% (الناتج للفرد، 5315 من 23380، الوثيقة 3) مؤشّران مختلفان : اذكر كلّا بوثيقته.
```

`cours.md` — remplacer :

```
2. ناتجهم 399 من 9225 أو 9335 مليار يورو، أي 4.3% في الحالتين.
```

par :

```
2. ناتجهم 399 من 9225 مليار يورو (مجموع العمودين)، أي 4.3% ؛ ولو أخذنا 10300 (ص 175) لكانت 3.9%، فالاستنتاج لا يتغيّر.
```

### M4

corrigé du sujet : phrase sur les institutions attribuée à tort à la p. 181 ; « منها » renvoie à la contribution des Dix et non aux engagements ; « ذهب » présente des engagements comme dépensés, ce que la conclusion dément ; coût net absent ; année du document 3 absente ; dates de la case « تقديم الوثائق » (2002-2006) contraires au texte rédigé (1989-2006).

`cours.md` — remplacer :

```
تتناوله خريطة وثلاثة جداول ونصّ صحفي (من التوثيق الفرنسي، وباسكال فونتان، و«ملامح العالم الاقتصادية»، و«كوريي أنترناسيونال»)، على المستوى الإقليمي، بمؤشّرات مساحة وسكّان وثروة وتمويل تمتدّ من 1989 إلى 2006.
```

par :

```
تتناوله خريطة وثلاثة جداول ونصّ صحفي (من التوثيق الفرنسي، وباسكال فونتان، و«ملامح العالم الاقتصادية»، و«كوريي أنترناسيونال»)، على المستوى الإقليمي، بمؤشّرات مساحة وسكّان وثروة وتمويل، وتواريخ تمتدّ من 1989 إلى 2006.
```

`cours.md` — remplacer :

```
3. **II ـ الكلفة :** تعهّد الاتحاد بـ40160 مليون يورو للجدد بين 2004 و2006، أي 12.7% من ميزانيته (316110)، ويساهم الجدد في ميزانية الاتحاد بـ11840 (الوثيقة 4). وذهب جزء منها للفلاحة (9577) وللسياسات الهيكلية (7067). وتبرّر الفوارق ثقل الكلفة : ناتج الفرد 5315 يورو مقابل 23380، وبطالة 13.1% مقابل 7.6% (الوثيقة 3). وتحذّر الوثيقة 5 من أنّ الثمن يرتفع إن ظلّت الأقطار الجديدة فقيرة وزراعيّة. لكن ماذا يربح الطرفان ؟
```

par :

```
3. **II ـ الكلفة :** هي أوّلا ماليّة. تعهّد الاتحاد بـ40160 مليون يورو للجدد بين 2004 و2006، أي 12.7% من ميزانيته (316110)، ويساهمون فيها بـ11840 (الوثيقة 4). فتبقى كلفة صافية بـ28320 مليون يورو، أي 9% من الميزانية (حسابنا). ومن هذه التعهّدات 9577 للفلاحة و7067 للسياسات الهيكلية، وهي إجراءات تؤهّل البنى التحتية والمؤسّسات الاقتصادية. وتفسّر الفوارق ثقل الكلفة : سنة 2004، ناتج الفرد 5315 يورو عند الجدد مقابل 23380 عند الخمسة عشر، والبطالة 13.1% مقابل 7.6% (الوثيقة 3). وتقول الوثيقة 5 إنّ تباين الدخل يجعل الكلفة «باهظة»، وإنّ الثمن يرتفع إن ظلّت الأقطار الجديدة فقيرة وزراعيّة. لكن ماذا يربح الطرفان ؟
```

`cours.md` — remplacer :

```
ويدًا عاملة أقلّ كلفة : 3.1 مقابل 23.6 يورو للساعة (الوثيقة 3، قراءة منّا). ويكسب الجدد تمويلا لتأهيل بناهم ومؤسّساتهم (الوثيقة 4) ودخول السوق الداخلية، مع لحاق بطيء (الوثيقة 5). وسياسيا، امتدّ الاتحاد شرقا وإلى المتوسّط (الوثيقة 1)، ومن المكتسبات : زاد التوسيع تأثيره السياسي في العالم، ويمنح الأعضاء الجدد مكانا في مؤسّسات أوروبا الموحّدة (درس البناء الأوروبي، ص 181).
```

par :

```
وتجد مؤسّساته يدا عاملة أقلّ كلفة : 3.1 مقابل 23.6 يورو للساعة (الوثيقة 3، قراءة منّا)، وإن أثار ذلك خشية من انتقال الأنشطة شرقا (درس البناء الأوروبي، ص 175). ويكسب الجدد تمويلا لتأهيل بناهم ومؤسّساتهم (الوثيقة 4) ودخول السوق الداخلية، مع لحاق بطيء (الوثيقة 5). وسياسيا، امتدّ الاتحاد شرقا وإلى المتوسّط (الوثيقة 1). ونضيف من المكتسبات (درس البناء الأوروبي، ص 181) : زادت عمليات التوسيع المتعاقبة تأثيره السياسي في العالم ؛ وتمنح مؤسّساته الشعوب، ومنها شعوب الأعضاء الجدد، دورا فاعلا عبر البرلمان الأوروبي.
```

`cours.md` — remplacer :

```
وعمود 25 عضوا في الوثيقة 3 لا يتّسق.
```

par :

```
وناتج الأعضاء الـ25 في الوثيقة 3 لا يساوي مجموع مكوّناته.
```

`cours.md` — remplacer :

```
حول المستوى الإقليمي (2002-2006)
```

par :

```
حول المستوى الإقليمي (1989-2006)
```

### M5

formules : le cours dit que le livre se trompe, mais ne montre ni le calcul du taux annuel, ni la touche de la calculatrice, ni que le résultat imprimé 2.5 est bon. L'erreur la plus tentante (150 ÷ 6 = 25 %) n'est pas signalée.

`cours.md` — remplacer :

```
- ضارب التغيّر : يطبع الكتاب (ص 221) «× 100» بعد الكسر، فتعطي 151 لا 2.5. اكتب : 1 + الكسر، دون ضرب في 100.
- النمو السنوي : يطبع (ص 220) «− 1» خارج القوس. اكتب : اطرح 1 من الجذر **أوّلا**، ثم اضرب في 100.
```

par :

```
- ضارب التغيّر (ص 221) : نتيجة الكتاب 2.5 صحيحة، لكنّه يطبع «× 100» بعد الكسر، وتطبيقها يعطي 151. اكتب في الامتحان : 1 + (300 ÷ 200) = 2.5.
- النمو السنوي (ص 220، دون مثال) : يضع الكتاب طرح العدد 1 خارج القوس. اطرحه من الجذر **أوّلا**، ثم اضرب في 100. وعلى المثال : الجذر السادس لـ2.5 يساوي 1.165 ؛ نطرح 1 فيبقى 0.165 ؛ أي 16.5% كلّ سنة.
- على الآلة الحاسبة، الجذر ن هو الرفع إلى القوّة (1 ÷ ن). ولا تقسم 150% على 6 : 25% ليست المعدّل السنوي، لأنّ زيادة كلّ سنة تُحسب على السنة التي قبلها.
- اكتب دائما الصيغة، ثم التعويض بالأرقام، ثم النتيجة : فيرى المصحّح كيف حسبت.
```

### M6

texte et caricature : aucune erreur courante pour le texte ; l'exemple du texte saute « نوعه وموضوعه » et celui de la caricature saute « تقديم الرسّام ». « أوّل الرموز » se lit « le premier des symboles ».

`cours.md` — remplacer :

```
1. الإطار : الاتّحاد الأوروبي، قبل توسّع 2004.
2. المصطلح : «نادي القدامى» هم الأعضاء الخمسة عشر (هامش النصّ).
3. الأفكار : كلفة باهظة بسبب تباين الدخل ؛ ورأي اقتصاديين بأنّ التوسّع إضافة ؛ وبطء لحاق الأقطار الجديدة.
4. المستويات : إقليمي (الاتّحاد)، وقطري (إيرلندا).
5. الأطراف : علماء الاقتصاد، الأعضاء القدامى والجدد.
```

par :

```
1. النوع والموضوع : مقال صحفي عن كلفة التوسّع ومكاسبه، **لأنّ** عنوانه يسأل هل هو صفقة جيّدة.
2. الإطار : الاتّحاد الأوروبي، قبل توسّع 2004.
3. المصطلح : «نادي القدامى» هم الأعضاء الخمسة عشر (هامش النصّ). والأفكار : كلفة باهظة بسبب تباين الدخل ؛ ورأي اقتصاديين بأنّ التوسّع إضافة ؛ وبطء لحاق الأقطار الجديدة.
4. المستويات : إقليمي (الاتّحاد)، وقطري (إيرلندا).
5. الأطراف : علماء الاقتصاد، الأعضاء القدامى والجدد.
```

`cours.md` — remplacer :

```
1. المكوّنات : سفينة كبيرة اسمها «العولمة»
```

par :

```
1. الرسّام : لا نعرّف به هنا **لأنّ** الرسم مفترض ؛ في الامتحان ابدأ به إن ذُكر اسمه. ثم المكوّنات : سفينة كبيرة اسمها «العولمة»
```

`cours.md` — remplacer :

```
في الكاريكاتور : لا تكتف بوصف ما ترى. أوّل الرموز وقل ما يريد الرسّام قوله، ثم حدوده.
```

par :

```
- في النصّ : أن تعيد كتابته بعبارات أخرى. استخرج الفكرة، وقل من يقولها، وهل هي واقع أم رأي أم توقّع (منّا).
- في الكاريكاتور : أن تكتفي بوصف ما ترى. فسّر الرموز وقل ما يريد الرسّام قوله، ثم حدوده.

```

### M7

comparaison incomplète (règle 98) : le même exercice existe en histoire (chapitre 18), avec d'autres gestes. Le tableau ne compare qu'avec la مقالة.

`cours.md` — remplacer :

```
| مقارنة | مقالة جغرافية (كتاب الجغرافيا، ص 81-85) | شرح وثائق (هنا) |
| --- | --- | --- |
| المصدر الرئيسي | المعارف | الوثائق، ثم المكتسبات للإثراء |
| التقديم | تمهيد وإشكالية وتخطيط | تقديم الوثائق ثم الإشكالية والتخطيط |
| الخاتمة | عصارة وفتح آفاق | حصيلة، وقيمة الوثائق وحدودها، ثم آفاق |
```

par :

```
| مقارنة منّا | مقالة جغرافية (ص 81-85) | وثائق التاريخ (كتاب التاريخ، ص 311-316) | وثائق الجغرافيا (هنا) |
| --- | --- | --- | --- |
| التقديم | تمهيد وإشكالية وتخطيط | الطبيعة والمصدر والمؤلّف، وإطار تاريخي محلّي وعالمي | الطبيعة والمصدر والمحتوى، ومستويات مجاليّة ومؤشّرات |
| الجوهر | مصدره المعارف | ينطلق من الوثيقة : شرح المقاصد، ثم تقييم | الوثائق مصدره الرئيسي : وصف وتفسير، ثم إثراء |
| الخاتمة | عصارة وآفاق | حوصلة، أهمّية الوثائق، آفاق | حصيلة، قيمة الوثائق وحدودها، آفاق |
| متى تصوغ المقدّمة والخاتمة ؟ | على الورقة، قبل الجوهر | على المسودّة أوّلا | قبل الشروع في التحرير |
```

## MINOR

### m1

pratique Q1 : la clé est la seule option à reprendre « النفطية » de l'énoncé.

`exercices/01-pratique.json`, question 1 entière — remplacer par :

```json
{
  "prompt": "تريد أن تعرف كم طنّا يأتي من الخارج من كلّ مائة طنّ نفط يستهلكها بلد. أيّ مؤشّر تحسب؟",
  "options": [
    {
      "id": "a",
      "text": "نسبة التغطية النفطيّة",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "نسبة التبعيّة النفطيّة"
    },
    {
      "id": "c",
      "text": "نسبة الاكتفاء النفطي",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "حاصل الميزان التجاري النفطي",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "التبعيّة تقسم حجم واردات النفط على الاستهلاك الوطني منه. الاكتفاء يقيس الإنتاج الوطني، والتغطية والميزان يقارنان الصادرات بالواردات.",
  "difficulty": 1
}
```

### m2

note du document 5 : citée de façon incompréhensible pour qui n'a pas le livre.

`cours.md` — remplacer :

```
؛ والستّة المذكورة عن 1973 هي العدد **قبل** دخول إيرلندا مع قطرين، فصار 9 (درس البناء الأوروبي، جدول التوسيعات).)
```

par :

```
؛ «انضمت إيرلندا إلى الاتحاد الأوروبي سنة 1973 و كان يعدّ آنذاك ستة أعضاء». الستّة هم أعضاء ما **قبل** التوسيع الأوّل ؛ وبدخول إيرلندا والمملكة المتحدة والدنمارك صاروا 9. واسمه يومها المجموعة الاقتصادية الأوروبية (درس البناء الأوروبي، ص 174).)
```

### m3

courbe et histogramme : 1980 est imprimé sous la barre, non dessus ; 2009 est hors de la courbe, qui finit en 2005 ; cause de la baisse du taux imprécise ; phrase ambiguë de la p. 223 sur le ralentissement passée sous silence.

`cours.md` — remplacer :

```
عمود 1990 مكتوب فوقه 1980 مرّة ثانية
```

par :

```
عمود 1990 مكتوب تحته 1980 مرّة ثانية
```

`cours.md` — remplacer :

```
4. التذبذب لا يظهر في محطّات متباعدة : درس الأدفاق السياحية (ص 11) يذكر نموّا سالبا في 2001 و2003 و2009.
```

par :

```
4. التذبذب لا يظهر في محطّات متباعدة : درس الأدفاق السياحية (ص 11) يذكر نموّا سالبا في 2001 و2003، والمنحنى يصل 2000 بـ2005 بخطّ صاعد.
```

`cours.md` — remplacer :

```
**لأنّ** الأساس الذي تُضاف إليه الزيادة كبر.
```

par :

```
**لأنّ** العدد الذي تُقاس عليه الزيادة كبر أسرع منها.
```

`cours.md` — remplacer :

```
ثم **النسق** (تسارع أو تباطؤ)،
```

par :

```
ثم **النسق** (تسارع : الخطّ يزداد ميلا ؛ تباطؤ : يواصل الصعود لكنّه يقترب من الأفقي. عبارة الكتاب ص 223 عن التباطؤ، «تزايد انحدار خطّ المنحنى»، ملتبسة، وهذه قراءتنا)،
```

### m4

langue : « خمس إجابات » alors que le sujet a trois consignes ; « تُبني » mal vocalisé.

`cours.md` — remplacer :

```
المطلوب ليس خمس إجابات منفصلة : المطلوب عمل واحد يربط بينها.
```

par :

```
ليس المطلوب أجوبة منفصلة، بل عمل واحد يربط بينها.
```

`cours.md` — remplacer :

```
أن تُبني التخطيط على عدد الوثائق
```

par :

```
أن تبني التخطيط على عدد الوثائق
```

### m5

tableau à remplir : les trois titres de groupe du manuel ont disparu (règle 100).

`cours.md` — remplacer :

```
| رصد الإشكالية | كيف
```

par :

```
| **استكشاف الوثائق ومعالجتها :** رصد الإشكالية | كيف
```

`cours.md` — remplacer :

```
| التقديم | توسّع الاتحاد محطّة
```

par :

```
| **التحرير :** التقديم | توسّع الاتحاد محطّة
```

`cours.md` — remplacer :

```
| العنصر الأول | مسار
```

par :

```
| **الجوهر :** العنصر الأول | مسار
```

### m6

boss Q1, l'explication dit hors dossier les barrages alors qu'une photo de barrage y figure ; boss Q3, taux arrondis sans décimale (règle 18).

`exercices/02-boss.json` — remplacer :

```
الإشكالية الصحيحة تجمع التطوّر (الجدول) والخلاف (النصّ) وتبقى في الحوض. السؤال عن رقم واحد معطى لا إشكالية، وأنواع السدود والعالم كلّه خارج الملفّ.
```

par :

```
الإشكالية الصحيحة تجمع التطوّر (الجدول) والخلاف (النصّ)، وتجد فيها صورة السدّ مكانها مثالا للتحكّم في الماء. السؤال عن رقم معطى ليس إشكالية، وطرق بناء السدود تهمل الجدول والنصّ، والعالم كلّه خارج الملفّ.
```

`exercices/02-boss.json` — remplacer :

```
قرابة 8% لـ«أ» و13% لـ«ب» (حسابنا)
```

par :

```
8.1% لـ«أ» و13.2% لـ«ب» (حسابنا)
```

### m7

résumé : l'élève qui révise avec le livre y retrouve les formules fausses sans avertissement.

`resume.md` — remplacer :

```
مؤشّر على أساس 100، ضارب التغيّر، معدّل سنوي.
```

par :

```
مؤشّر على أساس 100، ضارب التغيّر (1 + الكسر، دون × 100)، معدّل سنوي ((الجذر − 1) × 100).
```

## Règles nouvelles

- (audit 38) « La croissance ralentit » n'est jamais une phrase à juger sans dire si l'on parle de la hausse en unités ou du taux : les deux peuvent aller en sens contraire.
- (audit 38) Corriger une formule du manuel, c'est aussi dire si le résultat imprimé est bon, refaire le calcul entier et montrer comment l'obtenir sur la calculatrice.
- (audit 38) Un corrigé de coût financier distingue engagement, dépense et contribution versée, et donne le coût net quand le document permet de le calculer.
