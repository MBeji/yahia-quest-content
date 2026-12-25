# Audit — arabe-bac, chapitre 01

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : tous les points corrigés, puis revérifiés par le même auditeur → PASSE.

# Audit du chapitre 01 : `content/arabe-bac/01-nass-tafsiri-shakk/`

**Verdict : À CORRIGER.** 6 BLOQUANTS, 18 MINEURS. Aucun fichier modifié, gates non relancés.

- **Citations** : 163 segments entre « » (cours, résumé, énoncés, options, explications) comparés à la fiche par script, tashkeel et tatweel retirés. 137 sont retrouvés. Les 26 autres sont des phrases d'exercice ou des formes de langue (« افعل », « عسى »…), aucune n'est une fausse citation du manuel. Les exemples des tableaux, sans guillemets, ont été lus à l'œil. Auteurs, ouvrages et vers sont conformes.
- **Questions** : 32 résolues à l'aveugle (8 + 4 × 6). Aucune divergence avec les clés ; une seconde option est défendable (quiz Q4).

## Le point « بل »
- **Le cours se contredit.** La section « تقوية التّوجيه » (p. 15) dit que « هُو شُجاعٌ بَلْ هُوَ أسَدٌ » monte du plus faible au plus fort, et « شجاع » reste vrai. La section « نسبيّة المعرفة » (p. 21) pose sans réserve « المثبتُ يصيرُ كالمنفيّ ». Un élève en déduit que l'homme n'est pas courageux. Voir B1.
- **Les questions sont compatibles avec les deux emplois** : quiz Q3 (option « إبطال… وإحلال »), pratique Q6 (première phrase niée, « بل » confirme la négation), défi Q2 (« بل » redescend l'échelle).

## BLOQUANTS

**B1. cours.md, section « نسبيّة المعرفة », tableau, ligne بل**
- Texte : « إضرابٌ يعدُّ ما قبلَه مبطَلًا: المنفيُّ يتأكّدُ نفيُه، والمثبتُ يصيرُ كالمنفيّ ».
- Défaut : contredit la section précédente, sans conciliation.
- Correction : ajouter sous le tableau « وإذا كان الطّرفانِ من سُلّمٍ حجاجيٍّ واحد، كما في «هُو شُجاعٌ بَلْ هُوَ أسَدٌ»، فالمتكلّمُ لا يكذّبُ الأوّلَ، بل يتركُه إلى ما هو أقوى منه ».
- Le label du tag `arabe.rabt.bal-bila-nazar-fil-ula` distingue déjà ces cas (إضراب / تقرير / تأكيد).

**B2. cours.md, même section**
- Texte : « وأبطلَ النّصُّ الرّأيَ المضادَّ برابطينِ: » (بل et لكن).
- Défaut : faux. Le texte p. 19 ne contient que « بَلْ » ; la version avec « لَكِنْ » est une phrase de la نافذة لغويّة p. 21.
- Correction : « وأبطلَ النّصُّ الرّأيَ المضادَّ بـ«بَلْ». وتقارنُ النّافذةُ اللّغويّةُ (ص 21) بينها وبين «لَكِنْ»: ».

**B3. quiz.json Q4 : seconde option défendable**
- Option d : « لا أحدَ يصيبُ من الحقِّ شيئًا ». Le passage la rejette aussi (« بَلْ أَصَابَ مِنْهُ كلّ إنسَانٍ جِهَةً »), et révision Q5 fait justement de cette idée celle que la phrase annule.
- L'explication ne l'écarte pas : « نفيُ الإصابةِ مطلقًا لا يقولُه النّصُّ » vaut pour toute thèse réfutée.
- Correction : remplacer d par « للحقِّ وجوهٌ كثيرةٌ لا وجهٌ واحد » (admis par le texte, donc non réfuté) et réécrire la fin de l'explication.

**B4. 02-boss.json Q5 : l'énoncé attribue mal la première réplique**
- Texte : « «أَنَا لاَ أَكَادُ أشُكّ»، قَالَ المَكّيّ: «وَأَنَا لاَ أَكَادُ أُوقِنُ» ». Le début est coupé : la première phrase semble dite par المكّيّ, et ابن الجهم n'apparaît que dans les options.
- Correction : citer en entier « وَلَمّا قَالَ ابن الجَهْم لِلْمَكّيّ: «أَنَا لاَ أَكَادُ أشُكّ»، قَالَ المَكّيّ: «وَأَنَا لاَ أَكَادُ أُوقِنُ» ».

**B5. 03-revision.json Q3 : clé non prouvée par le passage cité**
- L'extrait dit seulement que l'origine de la connaissance est sensible. Le regroupement d'images semblables et l'استقراء viennent de la phrase suivante du manuel, absente de l'énoncé comme du cours. « بحفظِ كلِّ صورةٍ وحدَها » n'est donc pas réfuté.
- Correction : citer la suite, « والكلّيّات تنشأ في النّفس عندما تتوافر الاختبارات المتشابهة، فتجتمع في الذّهن الصّور المتشابهة (...) ».

**B6. 04-defi.json Q3 : ne se lit pas seule**
- Elle porte sur tout le texte p. 22 (« يبدأُ… », « يختمُ… ») sans rien citer. Le cours ne dit pas que la comparaison العوامّ / الخواصّ clôt le texte (il écrit « وقال أيضًا »).
- Correction : donner dans l'énoncé trois courts extraits (début, milieu, fin), ou dire dans le cours comment le texte s'ouvre et se ferme.

## MINEURS : cours.md
1. **Section الشّكّ, définition** : « استوى طرفاهما أو رجحَ أحدُهما ». Le manuel dit « سواء استوى طرفاه » (les deux côtés du doute). Correction : « استوى طرفاه أو رجحَ أحدُهما على الآخر ».
2. **Section لا أكاد, ⚠️** : « هي قربٌ لم يتحقّقْ ». Inexact : le rapprochement a eu lieu, pas la chute. Correction : « هي قربٌ لم يتبعْه وقوع ».
3. **Section الخبر, verifie** : « «ليس» تنفي الهوانَ ». الهوان signifie l'humiliation, alors que هيّن signifie ici facile. Correction : « تنفي السّهولة ».
4. **Section الأمر, exemple 3** : « ويوجّهُ المحاجَّ ». Le mot désigne ici le destinataire, sans être défini ; le titre de 01-pratique (« أدواتُ المفسِّرِ والمحاجّ ») l'emploie pour celui qui argumente. Correction : « ويوجّهُ المخاطَبَ ».
5. **Section بنية الحجاج** : « عنصرانِ غالبًا ما يُسكَتُ عنهما », suivi d'un tableau à trois lignes. Correction : « والجسرُ… ضمانٌ أو موضع، والدّعمُ يسندُ الضّمان ».
6. **Section تقوية التّوجيه, tableau** : « هُوَ أسَدٌ ← هو شجاعٌ فاحذرْه » fusionne deux exemples. Le manuel a « هُوَ أسَدٌ ← إذَنْ هوَ شُجَاعٌ » ; « فاحذره » vient de l'autre phrase. Correction : supprimer « فاحذرْه ».

## MINEURS : questions
7. **Renvois de page, tous les fichiers** : « (المقابسات، ص 19) », « (كتاب الحيوان، ص 22) », « (الوافي…، ص 21) » se lisent comme la page de l'ouvrage, alors que les vraies sont 220, 33-37 et 45. Correction : « ص 19 من الكتاب المدرسيّ ».
8. **quiz Q1** : la clé reprend les mots de l'énoncé (« نظريّةً جديدةً… علمًا » → « لنظريّةٍ أو علمٍ جديد »), et b et d sont hors du discours explicatif. Correction : énoncé sans ces mots (« باحثٌ يعلنُ اكتشافًا لم يسبقْه إليه أحد ») et un distracteur « الشّرحُ والتّدقيقُ ومراجعةُ السّائد ».
9. **quiz Q3 → défi Q2** : l'énoncé du quiz donne mot pour mot la clé du défi (« هو حاصلٌ على البكالوريا وحتّى على الإجازة »), déjà dans le tableau du cours. Correction : autre situation dans le défi, par exemple بطولةٌ جهويّة / بطولةٌ وطنيّة.
10. **quiz Q2 et pratique Q2** : même exemple, même réponse (« كلُّ متجاوزٍ للقانونِ يعاقَب »), déjà au tableau du cours. Correction : changer l'exemple de l'une des deux.
11. **pratique Q4** : « أن يهملَ الخبرَ… » est écarté dans l'explication par « الدّعوةُ إلى معرفةِ مواضعِ الشّكِّ », qui n'est pas dans le passage cité. Correction : l'écarter par « لِيَكُنْ قَلْبُكَ إِلَى إِنْكَارِهِ أَمْيَلَ », qui demande une position.
12. **pratique Q5** : option « رابطُ الحِجاج ». Le terme enseigné est « الرّابطُ الحِجاجيّ ».
13. **boss Q1, explication** : « الأولى… والثّالثة » désigne les options par leur rang, or le moteur a une fonction de mélange des options. Correction : citer les phrases elles-mêmes, et ajouter la لام de « لقد » aux مؤكّدات.
14. **boss Q2** : clé « لِتَتَعَلَّمْ الشّكَّ » avec sukun devant « الـ ». La règle veut la kasra (التقاء السّاكنين), et pratique Q1 écrit « تعلَّمِ الشّكَّ ». Correction : « لِتَتَعَلَّمِ الشّكَّ » et « لِيَتَعَلَّمِ الشّكَّ », avec une phrase d'explication.
15. **boss Q6, explication** : « ودفترُ الغيابِ دعمٌ للمعطى » contredit le cours, où الدّعم soutient الضّمان. Correction : « ودفترُ الغيابِ يثبتُ صحّةَ المعطى، ولا يصلُه بالنّتيجة ».
16. **révision Q2** : les deux bonnes réponses sont les seules à commencer par « رؤيةُ ». Correction : « الظّلُّ واقفٌ لا يتحرّك » et « الكوكبُ في مقدارِ دينار ».
17. **défi Q1 et Q6**
    - Q1 : clé trouvable par vote. « بأداتينِ » figure en b et c, « دونَ تغييرِ مضمونِها » en a et b, et seule b réunit les deux. Correction : a → « …بأداةٍ واحدةٍ يغيّرُ مضمونَ الجملة ».
    - Q6 : l'étape d « دونَ المسارعةِ إلى تصديقِه أو تكذيبِه » est déjà le توقّف de l'étape c (« تعليقُ الحكم »). Correction : d → « وصولُ الخبرِ إلى السّامع ».
18. **Étiquettes d'erreur inexactes**
    - `arabe.hijaj.arkan-khalt` parle de الأطروحة / الحجّة / المثال / الاستنتاج, pas de المعطى / الضّمان / الدّعم / الموضع. À retirer de quiz Q2 (b, c, d), boss Q4 (b, d) et boss Q6 (a, b, c). Elle reste juste en quiz Q4 c.
    - `arabe.nawasikh.muqaraba-shuru3-raja2-khalt` ne nomme pas l'erreur sur la négation de كاد. À retirer de boss Q5 b et défi Q5 a, b.
    - `arabe.rabt.bal-bila-nazar-fil-ula` (pratique Q6 a, b) appelle « تقرير » le cas nié, que le cours nomme « إضراب ». À garder seulement si B1 introduit ce mot.
