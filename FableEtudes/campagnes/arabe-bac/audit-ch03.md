# Audit — arabe-bac, chapitre 03

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : tous les points corrigés ; la contre-vérification a laissé 1 bloquant et 4 mineurs, appliqués avec le texte exact fourni par l'auditeur, sans troisième passage.

**Chapitre 03 : À CORRIGER.** 6 bloquants, 27 mineurs.

- **Citations** : 179 passages entre « » comparés par script à la fiche (lettres, puis tashkeel). 157 sont conformes à la lettre. Les 22 autres ne sont pas des citations du manuel : ce sont des phrases de l'auteur, des mots d'options repris ou des paraphrases. Un seul écart de vocalisation, B1. Aucun auteur, ouvrage ni verset absent de la fiche.
- **Questions** : 32 résolues à l'aveugle (quiz 8, missions 24). **Aucune clé fausse.** Les défauts portent sur la preuve, la formulation et l'enseignement.
- **Gates** : `content:check` est vert. `qa:strict` et `figures:check` ne nomment pas le chapitre. `content:tranche` : 0 clé la plus longue, 0 paire proche.

## BLOQUANTS

**B1. cours.md l.151 (التّضادّ), vocalisation fausse d'une citation.** « تضادٌّ بين «جَدُ» و«هَزْلٌ» ». Le manuel dit « جِدّ » ; « جَدّ » est un autre mot (aïeul, chance). → «جِدّ».

**B2. 02-boss Q4, preuve coupée.** L'énoncé s'arrête à « فَقِيرَةٌ فِي إنْشَاءِ الكُتُبِ », sans marque de coupure. La phrase qui prouve la clé manque : « بَلْ لاَ سَبِيلَ لَهُمْ إلَى العَمَلِ إلاّ بَعْدَ تَقْدِمَةِ هَذِهِ الكُتُبِ ».
- L'explication s'appuie sur ce passage absent (« لا يعملون إلّا بعد كتبٍ مدارُها الإفهامُ البليغ »).
- Seul, « فقيرة في إنشاء الكتب » peut se lire « ils n'écrivent pas », ce qui rend défendable « أهلَ الحسابِ يستغنون عن الكتابة ».
- → Citer « (...) فَقِيرَةٌ فِي إنْشَاءِ الكُتُبِ (...) بَلْ لاَ سَبِيلَ لَهُمْ إلَى العَمَلِ إلاّ بَعْدَ تَقْدِمَةِ هَذِهِ الكُتُبِ التِي مَدَارُهَا عَلَى الإفْهَامِ البَلِيغِ ».

**B3. 04-defi Q4, énoncé qui ne se lit pas seul.** « مع ما قبلَه عن المستعربين » renvoie à un passage non cité, le seul qui prouve « حتّى نحوَ الخطأ ». → Citer « تَغَيّرَتْ تِلْكَ المَلَكَةُ بِمَا أَلْقَى إلَيْهَا السّمْعُ مِنَ المخَالَفَاتِ الّتي للمسْتَعْرِبينَ. والسّمْعُ أبُو المَلَكَاتِ اللّسَانِيّةِ » et gloser المخالفات (الأخطاء) et المستعربين.

**B4. 02-boss Q6, notion testée et non enseignée.** « أَحْسَنَ الملَكاتِ » est un تفضيل بالإضافة. Le cours annonce « ثلاثُ صور » (أفعل من / الأفعل / أفعل + مصدر + من) et celle-ci n'y figure pas.
- L'énoncé demande « ما صورةُ التّفضيلِ وما وظيفتُه؟ », mais la clé ne nomme aucune صورة (« دون من ») : question double, réponse à moitié.
- « تعريفٌ بماهية… » et « تضادّ… » s'éliminent à vue ; il ne reste que deux options en miroir.
- → Remplacer par une phrase relevant d'une des trois formes. Ou garder la phrase et demander seulement : « أيُّ ملكةٍ هي المفضَّلة، وعلى ماذا؟ ».

**B5. 03-revision Q2, explication au mauvais rang.** « في الأولى الصّغارُ/الكبار، وفي الثّانية العدلُ/الظّلم، وفي الثّالثة العلية/السّفلة ». Dans le fichier, الصّغار est la 5ᵉ option, العدل la 1ʳᵉ, العلية la 2ᵉ, et l'affichage est mélangé. → Citer chaque phrase par son texte.

**B6. quiz Q8, même défaut.** « «هي» في الأولى تربطُ المعرَّف » : la clé est la 3ᵉ option. → « في «المذاكرةُ هي نقاشٌ غايتُه الفائدة» تربطُ «هي»… ».

## MINEURS : cours et résumé

1. **Cohérence avec le ch01 (الخطاطة).** Le ch01 distingue الضّمان (règle du cas : « كلُّ متجاوزٍ للقانونِ يعاقَب ») et الموضع (idée plus abstraite : « الأكثرُ هو الأفضل »). Ici :
   - الضّمان a disparu sans un mot.
   - « ما يسعُ أكثرَ أصلحُ للحمل », dit vrai de « كلِّ حقيبة », est un ضمان au sens du ch01.
   - الدّعم y « يسندُ الضّمان » ; ici il « يقوّي ذلك », sans dire quoi.
   - → Donner « الأوسعُ أفضل » comme موضع. Ajouter : « عرفتَ في الفصلِ الأوّلِ الضّمانَ والموضع؛ والورقةُ المنهجيّةُ هنا تكتفي بالموضعِ جسرًا ».
2. **Tableau de la خطاطة.** « الأطروحةُ الأولى » y est celle d'التّوحيديّ, alors que le piège de la section 1 dit que l'avis d'ابن عبيد vient « أوّلًا ». → Écrire « الأولى (التّوحيديّ) » et « الثّانية (ابنُ عبيد) », dans le cours et au quiz Q5.
3. **المناظرة, retenir** : « من يردُّ على رأيٍ يجعلُه أطروحةً مدحوضة ». Or, selon la définition, chaque camp cherche à réfuter l'autre. → « الأطروحةُ الّتي يردُّها صاحبُ النّصِّ هي المدحوضة ».
4. **الحجاج** : la question d'ouverture (publicité ou professeur) n'est jamais refermée. → Relier الإعلان à Persuader et الأستاذ à Convaincre. L'ajouter au retenir et au résumé, car pratique Q2 le teste.
5. **التّضادّ, ouverture** : « الأساتذةُ والتّلاميذ » n'est pas un couple « إيجاب / سلب » ; l'élève le prendra pour un طباق. → Garder « القريبُ والبعيد » seul.
6. **التّفضيل, piège « قلبُ الطّرفين »** : la phrase citée (« وَلَيْسَ كَذَلِكَ الحِسَابُ ») ne contient aucun اسم تفضيل. → Citer aussi « فِيهَا أَكْثَرُ », ou prendre « العوامّ أقلّ شكوكًا ».
7. **علوم اللّسان, sens de « اللّغة »** : le cours dit que اللّسان est « ما نسمّيه اليومَ اللّغة », puis fait de اللّغة un des quatre piliers, moins important que le نحو. → Ajouter le sens donné p. 55 : l'اللّغة comme pilier désigne « المفرَدات المكوّنة للمعجَم ».
8. **علوم اللّسان, exemple, étape 1** : « بالنّحوِ «فَيُعْرَفُ الفَاعِلُ…» », le فـ casse la syntaxe. → « بالنّحوِ «تُتَبَيّنُ أُصُولُ المقَاصِدِ» ».
9. **Mots non glosés** : المستعربين et رأسًا.
10. **Renvois** : « (ص 45) », « (ص 47) », « (ص 51) », « (ص 52) », « (ص 54) », « (ص 56) », et pratique Q2. → « ص … من الكتاب المدرسيّ », comme au ch01.
11. **chapter.json** : `arabe.tafsir.sabab-nati2a-maqlub` est déclaré, mais le cours n'a aucun piège sur l'inversion cause / conséquence, seulement un tableau. → Ajouter une ligne dans علوم اللّسان (« فلذلك تُدخلُ النّتيجة، وإذْ تُدخلُ السّبب »), ce qui prépare aussi boss Q5.

## MINEURS : questions

12. **Questions qui récitent le cours** (défaut déjà listé au brief). → Changer d'exemple ou de passage.
    - quiz Q5 et boss Q3 : cellules du tableau de la خطاطة.
    - quiz Q6 : trois des quatre citations sont dans le tableau du cours, avec leur étiquette.
    - pratique Q3 : c'est l'`::: exemple` du تفضيل, déjà résolu.
    - pratique Q4 : les trois lignes du tableau des صور.
    - défi Q3 : tableaux des sections 6 et 8.
13. **Boss Q3** refait aussi la tâche du ch01 pratique Q2 (associer معطى / نتيجة / règle / دعم). → Demander de trouver le maillon manquant d'un argument inédit.
14. **quiz Q3 et révision Q2** testent le même savoir avec le même distracteur (« حاضرُ الجدوى سريعُ المنفعة »). → En changer une.
15. **quiz Q1** : l'énoncé annonce trois أنماط et propose quatre options ; « المشاورة » s'élimine. → « أيُّ نمطٍ من النّقاشِ ينشأُ… » et retirer « ثلاثةُ أنماط ».
16. **quiz Q3** : « جِدٌّ… هَزْلٌ » est la seule option vocalisée de l'intérieur. → Alléger, ou vocaliser aussi un distracteur.
17. **quiz Q6** : la clé est la seule option avec « ... ». → Couper aussi un distracteur, ou raccourcir la clé.
18. **quiz Q5, étiquette `arkan-khalt`** sur « الحسابُ داخلٌ في جملةِ البلاغة » : le libellé ne parle que de الأطروحة / الحجّة / المثال / الاستنتاج, pas de معطى / موضع. → La retirer.
19. **quiz Q7, étiquette `tafsil-ka-fikra-amma`** : inexacte sur « فضلُ السّمعِ على سائرِ الحواسّ » et « …في عاداتِ العرب ». Le texte ne dit ni l'un ni l'autre, et l'explication le reconnaît. → La garder seulement sur « تمييزُ الفاعلِ من المفعول ».
20. **pratique Q1** : « الحبيب بيدة » est étranger au texte. → « أهلُ الحزمِ والتّجارب ».
21. **pratique Q2** : « منافسة… » et « تصوير… » sont hors sujet, et la clé reprend « اقتناع ذاتيّ » de l'énoncé. → Retirer le terme de l'énoncé et rapprocher les distracteurs.
22. **pratique Q6** : la clé est la seule option avec « هو ». → « الماءُ هو أثمنُ ما يملكُه المسافر » comme distracteur.
23. **boss Q2** : « هذا » et « الأخرى » ne sont pas identifiés. → Ajouter (هذا: الحساب؛ الأخرى: كتابةُ البلاغة).
24. **boss Q5** :
    - « جهلُ الإفادةِ سببُ تقديمِ النّحو » n'est vrai que lu généreusement. → « ضياعُ الإفادةِ لولا النّحو… ».
    - La clé réunit les deux moitiés les plus fréquentes des options (repérable au vote).
    - L'explication écarte les distracteurs en bloc (« وباقي التّحاليلِ إمّا… ») sans les citer.
25. **révision Q3** :
    - « العبارةُ كنايةٌ » est contestable : « هو سلّةُ الخبز » a la forme d'un تشبيه بليغ. → « تربطُ العبارةُ الحسابَ بالرّزق ».
    - « وصفٌ لهيئةِ أدواتِ الخبّازين » est invraisemblable.
    - L'énoncé répète « به… بهذا القول ».
    - L'exemple est déjà traité dans le cours.
26. **révision Q4** : « لا قيمةَ لأيِّ كلامٍ لا يخلو من اللّحن », double négation. → « لا قيمةَ لكلامٍ فيه لحن ».
27. **révision Q6** : l'explication réfute par « لأنّها متّصلةٌ بالحساب », absent de l'énoncé. → S'appuyer sur « لو », ou citer « فَأَمّا وَهْيَ مُتّصِلَةٌ بِهَا ».

**Défi (04-defi.json), compté dans les 27 :**
- **Q1, à traiter en premier** :
  - « قولُه » désigne tantôt ابن عبيد, tantôt التّوحيديّ. → Donner les citations nues.
  - « سَمِعْتُ صِيَاحَكَ » suggère déjà un désaccord, donc une seconde réponse à demi défendable. → « فَفِيمَ كُنْتُمَا؟ ».
  - L'explication appelle « سؤال » une phrase déclarative.
  - L'étiquette posée sur « وَلَيْسَ كَذَلِكَ الحِسَابُ » conseille de chercher « ليس », c'est-à-dire le leurre lui-même. → La retirer.
- **Q2** :
  - « والحسابَ «حَاضِرَةُ الجَدْوَى» », accord rompu. → « وصناعةَ الحسابِ ».
  - La clé est la seule option sans « على أنّ », et les distracteurs ne sont pas des thèses d'ابن عبيد. → Uniformiser en « على قولِه إنّ… ».
- **Q5** :
  - « حكمٌ عليها لا تحديدٌ لماهيتِه » → « لماهيتِها ».
  - L'explication ne justifie pas les trois bonnes réponses une à une.
  - « هي الأفضلُ » (texte du manuel) contredit la forme « هي الفُعْلى » enseignée. → Ne pas citer cette partie.
- **Q1 à Q6** : aucune explication ne nomme « الخطأ الشائع », obligatoire en d4 (`expert-exercises.md`).

Je n'ai rien modifié dans le dépôt.
## Contre-vérification

**Chapitre 03 : À CORRIGER.** Il reste 1 bloquant (défi Q2, dû à ma propre proposition) et 4 mineurs. Le chapitre passe dès que défi Q2 est corrigé.

**Contrôles sur les fichiers actuels**
- Questions : les 32 résolues à l'aveugle, 32 clés conformes.
- Citations : 209 passages entre « » comparés à la fiche. 138 sont conformes (lettres et tashkeel). Les 71 autres sont des phrases de l'auteur ou des mots d'options repris, et aucune n'est attribuée au manuel.
- Gates : `content:check` et `content:tranche` sont verts. `qa:strict` et `figures:check` ne nomment pas le chapitre.
- Premier rapport : les 6 bloquants sont levés. Les étiquettes restantes sont exactes, y compris `dahd-bila-dalil` (boss Q3).
- التّفضيل بالإضافة ajouté au cours : règle et exemple justes (« أسرعُ العدّائين » أي أسرعُ من سائرِهم). Il suffit pour boss Q6 et défi Q3.
- الضّمان / الموضع / الدّعم : cohérents avec le ch01.

## BLOQUANT

**04-defi Q2, propos attribué à ابن عبيد qu'il ne tient pas.** L'énoncé demande « على أيِّ قولٍ لابنِ عبيد » et la clé répond « على قولِه إنّ البلاغةَ والحسابَ صناعتان منفصلتان ». Il ne le dit nulle part : c'est le présupposé qu'التّوحيديّ lui oppose (« لَوْ كَانَ… بَائِنَةً »). Les trois distracteurs, eux, sont de vrais propos d'ابن عبيد : un élève rigoureux écarte donc la clé. La tournure « على قولِه إنّ… » venait de mon premier rapport ; elle était mauvaise.
- Remplacer la question finale par : « أيُّ فكرةٍ، صريحةٍ أو مضمرةٍ، في كلامِ ابنِ عبيد يُبطلُها هذا الرّدُّ مباشرةً؟ »
- Options, même ordre, clé d inchangée :
  - a « أنّ المملكةَ الواسعةَ يكفيها منشئٌ واحد »
  - b « أنّ مصالحَ النّاسِ معلّقةٌ كلُّها بالحساب »
  - c « أنّ الإفهامَ يكفي ولو جاءَ بلفظٍ ملحون »
  - d « أنّ البلاغةَ والحسابَ صناعتان منفصلتان »
- Explication : remplacer « وهو انفصالُ الصّناعتين: » par « وهو انفصالُ الصّناعتين، وقد أضمرَه ابنُ عبيد ولم يصرّحْ به: ». Le reste convient.

## MINEURS

1. **01-pratique Q1 recopie bien le cours.** Même passage (« كِتَابَةَ الحِسَابِ أَنْفَعُ وَأَفْضَلُ ») et réponse déjà écrite dans la section 1 (« قال ابنُ عبيد إنّ… »). Garder options, clé et étiquette, et remplacer :
   - Énoncé : « ينقلُ التّوحيديُّ مناظرتَه مع ابنِ عبيد فيقول: «قَالَ: وَبَعْدَ هَذَا فَتِلْكَ صِنَاعَةٌ مَعْرُوفَة بِالمَبْدَإ، مَوْصُولَةٌ بِالغَايَةِ» (التّوحيديّ، الإمتاع والمؤانسة؛ تلك: كتابةُ الحساب). من يمدحُ كتابةَ الحسابِ هنا؟ »
   - Explication : « الفعلُ «قَالَ» يعودُ على ابنِ عبيد الّذي ينقلُ التّوحيديُّ كلامَه، فالمدحُ لابنِ عبيد. والتّوحيديُّ ناقلٌ لا صاحبُ الرّأي، وابنُ سعدان هو الوزيرُ الّذي يسمعُ الحكاية، وأهلُ الحزمِ والتّجاربِ ليسوا طرفًا في المناظرة. »

2. **04-defi Q3, options a et c.** Dans « ترفعُ اللّغةَ عليها », le pronom est sans référent clair ; en a, il renvoie à اللّغة elle-même.
   - Dans a et c, écrire « و«أحسن» ترفعُ اللّغةَ على البلاغة ».
   - Dans l'explication, remplacer « «ترفعُ اللّغةَ عليها» » par « «ترفعُ اللّغةَ على البلاغة» ».

3. **cours.md, piège du التّفضيل.** « فِيهَا » n'est pas expliqué, alors que le conseil est justement de lire « مرجعَ الضّمير ». Remplacer « (التّفيهق: الافتخارُ والتّفخيم) » par « (فيها: في كتابةِ البلاغة؛ التّفيهق: الافتخارُ والتّفخيم) ».

4. **cours.md, التّفضيل.** Le cours annonce « ثلاثُ صور (ص 52…) », puis ajoute la forme بالإضافة sans dire qu'elle s'y ajoute. Remplacer « وقد يُضافُ اسمُ التّفضيلِ » par « وقد يُضافُ اسمُ التّفضيلِ، زيادةً على الصّورِ الثّلاث، ».

Je n'ai rien modifié dans le dépôt.