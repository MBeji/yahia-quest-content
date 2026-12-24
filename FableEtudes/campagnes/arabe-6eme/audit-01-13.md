# Audit indépendant — arabic-6eme, chapitres 01-13 (arbre de travail contre origin/main, HEAD 0791775e)

Verdict : **publiable après corrections** (0 critique, 2 majeurs, 7 mineurs).

| fichier | passage exact | défaut | texte correct prêt à coller | gravité |
| --- | --- | --- | --- | --- |
| 01-…/cours.md (methode, « أعوّض المعرّف ») | وإذا كان الاسمُ مثنّى سقطتْ نونُه مع «ال»: «العينانِ» ← «عيناه»، «الرّجلانِ» ← «رِجلاه». | « سقطتْ نونُه مع «ال» » se lit « avec «ال», le ن tombe » : règle fausse (العينانِ garde les deux ; l'item 5 du quiz contient « قصّةَ الرّجُلَينِ »). La cause, l'إضافة, n'est pas dite. En plus « الرّجلان » sans حركة se lit الرَّجُلانِ. | وإذا كان الاسمُ مثنّى حذفنا «ال» وحذفنا معها النّونَ عندَ الإضافة: «العينانِ» ← «عيناه»، «الرِّجلانِ» ← «رِجلاه». | majeur |
| 01-…/resume.md (التّعويض) | والمثنّى تسقطُ نونُه مع «ال»: العينانِ ← عيناه. | même ambiguïté | والمثنّى تُحذَفُ نونُه أيضًا عندَ الإضافة: العينانِ ← عيناه. | majeur (même défaut) |
| 10-…/quiz.json q3 (explanation) | و«داعي» بالياءِ خطأٌ لأنّ الياءَ لا تبقى إلّا في النّصبِ أو مع «الـ» | contredit le cours corrigé (« تبقى الياءُ … في المضافِ (راعِي الغنمِ) ») | و«داعي» بالياءِ خطأٌ لأنّ الكلمةَ نكرةٌ مرفوعةٌ غيرُ مضافةٍ، والياءُ تبقى في النّصبِ («داعِيًا») ومع «الـ» («الدّاعِي») | majeur |
| 10-…/exercices/05-entrainement.json q1 (explanation) | والياءُ لا تبقى إلّا في النّصبِ («ساعِيًا») أو مع «الـ» («السّاعِي») | même contradiction | والياءُ تبقى في النّصبِ («ساعِيًا») ومع «الـ» («السّاعِي») | majeur (même défaut) |
| 10-…/exercices/05-entrainement.json q4 (explanation) | و«راضي» بلا «الـ» خطأٌ | trop général depuis la correction (المضاف garde sa ياء) | و«راضي» بالياءِ خطأٌ هنا لأنّ الكلمةَ نكرةٌ غيرُ مضافةٍ | mineur |
| 10-…/cours.md (propriete, النّاقص) | **وانتبِهْ**: تبقى الياءُ في المؤنّثِ (داعِيةٌ) وفي المضافِ (راعِي الغنمِ)، وتسقطُ في الجمعِ المذكّرِ السّالمِ (ساعٍ ← ساعونَ / ساعِينَ). | « تسقط » puis « ساعِينَ » : l'élève y voit une ياء. Le duel, demandé p.75 (طاهيَيْنِ) et p.77 (ناجيانِ), manque. | **وانتبِهْ**: تبقى الياءُ في المؤنّثِ (داعِيةٌ) وفي المثنّى (داعِيانِ) وفي المضافِ (راعِي الغنمِ)، وتسقطُ في الجمعِ المذكّرِ السّالمِ: ساعٍ ← ساعونَ / ساعِينَ (الياءُ في «ساعِينَ» علامةُ الجمعِ لا ياءُ الفعلِ). | mineur |
| 04-…/cours.md (propriete, أدوات النّصب) | وتنصبُ «لِـ» أيضًا: «سأقرضُ الحبلَ لِأَفُكَّ قيدَها» | « سأقرض » sans حركة se lit سأُقرِضُ (prêter) ; « ها » ne renvoie à rien | وتنصبُ «لِـ» أيضًا: قالَ الجُرَذُ: «سأَقْرِضُ الحبلَ لِأَفُكَّ قيدَ السّلحفاةِ» | mineur |
| 04-…/cours.md (definition, أدوات النّصب) | ومن أدواتِ النّصب: **أنْ · لنْ · كيْ · حتّى**. | la liste du même chapitre compte désormais لِـ (retenir, methode, résumé) | ومن أدواتِ النّصب: **أنْ · لنْ · كيْ · حتّى · لِـ**. | mineur |
| 04-…/cours.md (retenir, 1re section) | المضاعفُ ينتهي بحرفٍ مشدَّدٍ أصلُه حرفانِ متماثلان، مجرَّدًا كان (شَدَّ) أو مزيدًا (اِسْتَعَدَّ). | contredit مَرَّرَ / رَدَّدَ / تَمَدَّدَ, enseignés juste au-dessus | المضاعفُ حرفاه الأصليّانِ الأخيرانِ متماثلان: مُدغَمانِ في الغالب (شَدَّ، اِسْتَعَدَّ)، أو منفصلانِ (رَدَّدَ، تَمَدَّدَ). | mineur |
| 09-…/cours.md (propriete, أشكال المفعول المطلق) | وقد يبيّنُ المركّبُ الإضافيُّ العددَ: قفزَ الولدُ **ثلاثَ قفزاتٍ** (كم مرّة؟ ثلاثَ مرّات). | fidèle au manuel p.60 (ثلاث دورات = إضافيّ), mais la définition dit « مصدرًا مضافًا » : ici le premier mot est un nombre | وقد يبدأُ المركّبُ الإضافيُّ بعددٍ فيبيّنُ العددَ: قفزَ الولدُ **ثلاثَ قفزاتٍ** (كم مرّة؟ ثلاثَ مرّات). | mineur |
| 12-…/cours.md (retenir, أنواع المميَّز) | المميَّزُ مقدارٌ (وزنٌ، حجمٌ، مساحةٌ، عددٌ) | الطّول ajouté au tableau, à la propriete et au résumé, pas ici | المميَّزُ مقدارٌ (وزنٌ، حجمٌ، مساحةٌ، طولٌ، عددٌ) | mineur |

## Contrôlé sans défaut

- Items re-résolus : 03/01-pratique q0 (a) ; 07/02-revision q4 (a, جَدْوَى : conforme au manuel p.43, imprimé sans تنوين) ; 04/01-pratique q1 (b) ; 07/03-boss q0 (c) ; 07/04-defi q2 (a, رُؤْيَة) ; 12/04-defi q0 (a). Clé unique, distracteurs faux, aucune clé strictement plus longue due aux corrections.
- Le remplacement de l'item « جمع قَرْيَة » ne laisse pas de trou : le pluriel مقصور reste testé (04-defi q2, 05-entrainement q2).
- 06 : 12 lignes de conjugaison et أَعْطِ / سَوِّ (manuel p.39-41). 08 : منظرًا جميلًا (p.51 ex. 2). 09 : اِخْتِفَاء، اِنْحِنَاء، اِسْتِدَارَة (p.53, 56). 10 : مُتَقَبَّل (p.122), مُتَقاسَم (p.123). 11 : duel مضاف (p.86), نبات / مباراة (p.103-104). 13 : بَرِيئَةٌ sur النّبرة (tableau p.82).
- chapter.json 04, 07, 11, 13 : unités et pages conformes à la table p.35 et aux cartes (و1 38-39, و2 40-41, و3 42-43, و4 44-45, و5 46-47).

## Hors diff, signalé

- 13/cours.md : « السّكونُ لا يغلبُ أبدًا » donnerait هَيْأَة pour « هَيْئَة », mot du texte du manuel p.81 qu'aucune règle imprimée ne couvre. À ajouter éventuellement après le tableau : « ونحفظُ «هَيْئَةٌ»: همزةٌ مفتوحةٌ بعدَ ياءٍ ساكنةٍ تُرسَمُ على النّبرة. »
- subject.json (description) garde « علاماتُ الإعراب بالحروف », alors que le titre du chapitre 11 a changé.

Méthode : manuel vérifié par la fiche § 2 undecies ; à l'image, seulement les p.14 et 75. Les pages du guide sont vérifiées par la fiche, pas à l'image.

## Recontrôle après corrections (arbre de travail contre HEAD 0791775e)

Verdict : **publiable**. Les 2 majeurs et les 7 mineurs sont corrigés, aucune erreur nouvelle.

| point | état |
| --- | --- |
| 01 cours + résumé, نون المثنّى | corrigé |
| 10 quiz q3, 05-entrainement q1 et q4 | corrigé ; clés inchangées (داعٍ، ساعٍ، راضٍ), explications conformes au cours |
| 10 cours, المثنّى et الياء في «ساعِينَ» | corrigé |
| 04 cours : définition, exemple الجُرَذ, retenir | corrigé (3 points) |
| 09 cours, ثلاثَ قفزاتٍ | corrigé |
| 12 cours, retenir (طولٌ) | corrigé |
| subject.json ; H1 du ch. 11 (cours, résumé) | conformes au titre du chapitre |

Reste, hors diff et non bloquant : « هَيْئَة » n'est pas traitée au ch. 13.
