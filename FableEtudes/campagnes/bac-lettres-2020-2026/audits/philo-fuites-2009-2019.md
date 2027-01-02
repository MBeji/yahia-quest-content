# Philosophie bac lettres : fuites entre questions, missions d'examen 2009-2019

Relecture des 54 missions (298 questions), d'abord par mission, puis par session avec ses trois sujets. Les sessions 2017, 2018 et 2019 de contrôle et 2020 et suivantes ne sont pas couvertes.

**Bilan** : 14 fuites corrigées dans 13 fichiers (23 remplacements). Toutes sont internes à une mission ; aucune entre deux sujets d'une même session. Aucune clé, aucun appariement, aucun ordre, aucun titre ni `displayOrder` ne change. Aucune clé fausse ni seconde réponse défendable relevée, mais ce n'était pas l'objet principal : les explications n'ont été relues que pour les questions touchées. Citations entre « » comparées par script au texte des sujets officiels (lettres seules, sans voyelles ni ponctuation) : aucun écart ; les seules phrases absentes des sujets sont des propos d'élève fictif et une citation de Heidegger attribuée au cours.

Critère : une fuite permet à un élève qui ne sait pas de répondre juste. Le texte d'auteur cité dans plusieurs questions d'une même mission n'en est pas une, puisque l'élève l'a sous les yeux à l'examen.

Application : script `fix_philo_fuites.py` (remplacement exact, unicité vérifiée avant toute écriture), essayé sur une copie, non exécuté sur le dépôt.

## Corrections

### 1. `07-akhlaq-khayr-saada/exercices/05-examen-2009-controle-m2-saada-asas.json`

- **Question corrigée** : Q4 ; **clé protégée** : Q1
- **Pourquoi** : La consigne de Q4 glose « fondement » par « ce par quoi on examine la valeur de l'acte » : c'est la clé b de Q1.
- **Avant** : بالسؤال الذي يفحص به قيمة الفعل.
  **Après** : بالسؤال الذي يوافق موقفه.

### 2. `02-tawasul-anzima-ramziyya/exercices/05-examen-2009-principale-m1-azmat-al-tawasul.json`

- **Question corrigée** : Q2 ; **clé protégée** : Q1
- **Pourquoi** : L'énoncé de Q2 affirme que l'abondance des médias accompagne la crise : il écarte c et d de Q1 et désigne b.
- **Avant** : أيّ مسلّمة يقوم عليها هذا الإقرار، بحيث يمكن أن توصف كثرة الوسائط بأنّها تصحب أزمة؟
  **Après** : أيّ مسلّمة يقوم عليها هذا الإقرار؟

### 3. `02-tawasul-anzima-ramziyya/exercices/08-examen-2011-principale-m2-ufuq-wa-haymana.json`

- **Question corrigée** : Q2 et Q5 ; **clé protégée** : Q3
- **Pourquoi** : Q3 demande l'objection de Barthes et de Bourdieu. Q2 d nomme Barthes et sa thèse (la langue contraint), Q5 c donne celle de Bourdieu (reconnaissance du locuteur) : réunies, elles forment la clé a.
- **Avant** : اللغة عند بارط تصنيف يُجبر المتكلّم على الاختيار قبل أن يقول ما يريد
  **Après** : الفرجة عند ديبور علاقة اجتماعيّة تتوسّطها الصور فتُفسد الحوار بين الذوات
- **Avant** : وإلزام بارط للمتكلّم بالاختيار، فيصفان وجه الإكراه لا وجه اللقاء
  **Après** : وفرجة ديبور التي تُفسد الحوار، فيصفان وجه السيطرة لا وجه اللقاء
- **Avant** : المتكلّم المفوَّض يؤثّر في رؤية الناس للعالم لأنّهم يعترفون بشرعيّة كلماته
  **Après** : الإشهار يعرض المنتَج في أحسن صفاته فيوجّه رغبات الناس دون أن يحاورهم
- **Avant** : وسلطة المتكلّم المفوَّض عند بورديو هي لبّ الوجه الثاني
  **Après** : وتوجيه الإشهار لرغبات الناس دون حوار مثال على الوجه الثاني

### 4. `07-akhlaq-khayr-saada/exercices/07-examen-2013-controle-m2-saada-fadila.json`

- **Question corrigée** : Q5 ; **clé protégée** : Q1
- **Pourquoi** : L'énoncé de Q5 dit qu'Aristote lie les deux « sans les égaler tout à fait », par opposition à la formule : il donne le sens de « عينها », clé c de Q1.
- **Avant** : السعادة بالفضيلة دون أن يسوّي بينهما تماما. أيّ فرق
  **Après** : السعادة بالفضيلة. أيّ فرق

### 5. `03-khususiyya-kawniyya/exercices/08-examen-2013-controle-m3-serres-mahalli-awlami.json`

- **Question corrigée** : Q6 ; **clé protégée** : Q2
- **Pourquoi** : L'étiquette r2 de Q6 (« témoin d'un usage local d'un moyen universel ») est mot pour mot la fonction du téléphone demandée par Q2, clé b.
- **Avant** : شاهد على استعمال محلّيّ لوسيلة كونيّة
  **Après** : وسيلة كونيّة ظهر أثرها في نطاق العائلة

### 6. `02-tawasul-anzima-ramziyya/exercices/10-examen-2013-principale-m1-ittisal-wa-ghurba.json`

- **Question corrigée** : Q4 ; **clé protégée** : Q2
- **Pourquoi** : Le dernier maillon de Q4, donné pour vrai, répète la clé a de Q2 (étranger à l'autre malgré un lien constant).
- **Avant** : ومن ثَمّ يحسّ كلّ منهما بأنّه غريب عن الآخر رغم دوام الصلة بينهما
  **Après** : ومن ثَمّ يزداد كلّ منهما إحساسا بالغربة مع أنّ الوسائل تيسّرت

### 7. `06-dawla-siyada-muwatana/exercices/08-examen-2013-principale-m2-qawanin-istibdad.json`

- **Question corrigée** : Q3 ; **clé protégée** : Q1
- **Pourquoi** : Q1 demande le sens de « conditions de possibilité » ; la consigne de Q3 le donne (« condition qui rend les lois capables de protéger »), clé b.
- **Avant** : اختر كلّ شرط يجعل القوانين قادرة على هذا التحصين.
  **Après** : اختر كلّ ما يسند هذا القول لو تحقّق.

### 8. `06-dawla-siyada-muwatana/exercices/09-examen-2014-controle-m3-tocqueville-aghlabiyya.json`

- **Question corrigée** : Q6 ; **clé protégée** : Q4
- **Pourquoi** : Q6 annonce que l'auteur « étaie sa position par une comparaison » et parle de « قياس » : c'est la fonction demandée par Q4, clé a.
- **Avant** : ثمّ يدعم موقفه بمقارنة. رتّب
  **Après** : ثمّ يلتفت إلى حال الفرد والجماعة. رتّب
- **Avant** : قياس حال الأغلبيّة على حال الرجل الواحد بمفرده
  **Après** : النظر في قوّة الأغلبيّة وقوّة الرجل الواحد معا

### 9. `03-khususiyya-kawniyya/exercices/09-examen-2014-principale-m1-insani-mahamma.json`

- **Question corrigée** : Q4 ; **clé protégée** : Q1
- **Pourquoi** : L'énoncé de Q4 glose « مَهمّة » par « horizon commun pour lequel on œuvre » : clé a de Q1.
- **Avant** : لا تسند اعتبار الإنسانيّ أفقا مشتركا يُعمل له، في موضوع
  **Après** : لا تسند القول بأنّ الإنسانيّ مَهمّة، في موضوع

### 10. `04-ilm-haqiqa-namdhaja/exercices/08-examen-2014-principale-m2-qimat-al-namdhaja.json`

- **Question corrigée** : Q3 ; **clé protégée** : Q1
- **Pourquoi** : L'énoncé de Q3 traduit « réussites » par « fruit pratique de la science » : clé b de Q1.
- **Avant** : يصلح لمعارضة من يجعل ثمرة العلم العمليّة مقياس قيمته الوحيد؟
  **Après** : يصلح لمعارضة هذا القول؟

### 11. `03-khususiyya-kawniyya/exercices/11-examen-2015-controle-m1-tazannun-kawni.json`

- **Question corrigée** : Q2 et Q4 ; **clé protégée** : Q1
- **Pourquoi** : Q1 demande le sens de « التظنّن » ; Q2 et Q4 le remplacent par « الشكّ », mot de la clé a.
- **Avant** : لماذا قد يبدو الشكّ في العولمة يأسا من الكونيّ
  **Après** : لماذا قد يبدو هذا التظنّن يأسا من الكونيّ
- **Avant** : فنسأل إذن: علام يقع الشكّ، على
  **Après** : فنسأل إذن: علام يقع التظنّن، على
- **Avant** : فإن كان الشكّ في العمليّة وحدها، لم يلزم
  **Après** : فإن وقع التظنّن على العمليّة وحدها، لم يلزم

### 12. `03-khususiyya-kawniyya/exercices/11-examen-2015-controle-m1-tazannun-kawni.json`

- **Question corrigée** : Q4 ; **clé protégée** : Q5
- **Pourquoi** : Q5 cherche la condition mise à l'espoir ; l'étape d de Q4 l'énonce (préserver le droit à la différence), et seule la clé b de Q5 la contient.
- **Avant** : على أنّ هذا المبدأ الذي سلم من اليأس لا يبلغ كونيّته إلاّ إذا حفظ حقّ الاختلاف
  **Après** : على أنّ سلامة هذا المبدأ من اليأس لا تعني أنّه تحقّق، فننظر في ما يقتضيه
- **Avant** : والختم بالشرط يقيّد المبدأ الذي أبقاه الاستنتاج
  **Après** : والختم بالنظر في ما يقتضيه المبدأ يأتي بعد الاستنتاج الذي أبقاه
- **Avant** : ثمّ الجواب عنه، ثمّ الشرط، وكلّ
  **Après** : ثمّ الجواب عنه، ثمّ ما يقتضيه المبدأ، وكلّ

### 13. `01-aniyya-ghayriyya/exercices/09-examen-2016-principale-m1-inniyya-ghayriyya.json`

- **Question corrigée** : Q3 ; **clé protégée** : Q2
- **Pourquoi** : L'option c de Q3 nomme Berger et sa thèse (on ne partage pas ma douleur) : la paire Berger → r1 de Q2 se lit.
- **Avant** : غير لا يقدر أن يقتسم معي ألمي كلّه مهما بلغ قربه منّي عند برجيه
  **Après** : غير يكتشفه الكوجيتو حرّيّة تفكّر وتريد أمامي عند سارتر
- **Avant** : أمّا العدوان وتعذّر اقتسام الألم والعداوة داخل الصداقة فمواقف
  **Après** : أمّا العدوان ولقاء حرّيّة أخرى والعداوة داخل الصداقة فمواقف

### 14. `01-aniyya-ghayriyya/exercices/10-examen-2017-principale-m2-rafd-inniyya.json`

- **Question corrigée** : Q1 ; **clé protégée** : Q1
- **Pourquoi** : Q2, Q3, Q4 et Q5 désignent « ما أنا عليه » par « حالي / حالها » : le mot « الحال » suffit à repérer la clé c de Q1. On change le mot de la clé, pas les quatre autres questions.
- **Avant** : الحال الراهنة بطباعها وعاداتها وانتماءاتها وما ألصقه الناس بي
  **Après** : ما أتّصف به الآن من طباع وعادات وانتماءات وما ألصقه الناس بي

## Vu et laissé en l'état

Ces indices aident sans donner la réponse à eux seuls, ou ne se corrigent pas sans réécrire la question.

- **2012 principale, sujet 1 (`07-…-tamathul-ikhtilaf`), Q1** : le plan remis en ordre en Q4 relie les deux termes, comme la clé a de Q1, et l'énoncé de Q3 dit l'opposition insuffisante. C'est l'indice le plus fort qui reste ; l'ôter demanderait de refaire Q4.
- **2010 contrôle, sujet 2 (`07-…-al-sura-wa-ruyat-al-alam`), Q1** : l'énoncé de Q4 (« même quand les images ne mentent pas ») écarte le distracteur b.
- **2014 contrôle, sujet 1 (`10-…-awlama-ghayriyya`), Q1 et Q4** : l'erreur d'élève de Q5 repose sur la même idée (ressemblance des modes de vie, fin de l'altérité).
- **2014 contrôle, sujet 2 (`09-…-rafah-saada`), Q1** : l'étape c de Q3 rappelle que le bien-être tient aux possessions.
- **2016 contrôle, sujet 2 (`12-…-intima-mashruu`), Q1** : les étiquettes de Q2 (« donné avant le choix », « projet qui construit ») recoupent la clé a.
- **2018 principale, sujet 1 (`13-…-aysh-maan`), Q1** : l'énoncé de Q3 parle de la « nécessité de la ressemblance ».
- **2009 principale, sujet 2 (`05-…-siyada-unf`), Q2 et Q5** : la clé de Q5 (contrainte réglée par la loi) éclaire l'exemple de Q2, mais c'est une option parmi quatre.
- **2011 principale, sujet 2, Q2 b** : Bourdieu y reste nommé, sans la reconnaissance du locuteur qui fait la clé de Q3.
