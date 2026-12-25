# Audit `07-jahiz-shakk-tajriba` : **NE PART PAS** (2 BLOCKER, 11 MAJOR). Peut partir une fois le script appliqué.

- **Questions** : 29 re-résolues (5 quiz, 24 exercices). Aucune clé fausse. Deux questions admettent une seconde réponse : `02-boss` q1 et q6.
- **Citations** : 132 fragments passés au script contre la fiche et contre le texte des p. 162-199. Aucune citation du Jahiz n'est inventée, et les pages des citations sont justes. Une définition paraphrasée porte une page fausse (M1).
- **Images relues** : p. 172, 173, 176, 183, 187, 198 en entier ; p. 165, 167, 168, 178, 189 en partie. Les autres pages sont contrôlées par la couche texte seulement.
- **Moteur** : sur le dépôt réel, `tranche` échouait à cause du chapitre 09 inachevé. Sur ma copie sans le 09, `content:check`, `qa:strict`, `figures:check` et `tranche --changed --fresh --strict-lessons` sortent en 0, avant et après correction.

**Script** : `python3 /tmp/claude-0/s/038429364870/scratchpad/aud07/patch.py /home/user/yahia-quest-content/content/arabic-bac-lettres/07-jahiz-shakk-tajriba`, puis Prettier.
- Il pose **toutes** les corrections ci-dessous (8 fichiers), avec `assert` d'unicité. Il n'écrit rien si un texte a changé.
- Je l'ai essayé sur une copie, jamais sur le dépôt. Après correction, aucune clé n'est strictement la plus longue ni la plus courte, et chaque `coursePitfalls` est porté par une option.

## Tes points
1. **`02-boss` q2, qui parle ?** Dans le texte imprimé (p. 183), la phrase suit « وأخبرني رجلٌ مِن ثَقيفٍ قال » : c'est l'homme de Thaqif, jusqu'à « وجرّبتُ أَنَا ». Mais اليعلاوي (p. 186) attribue le passage sur le جُعَل au Jahiz. L'énoncé peut dire « ينقل الجاحظ عن رجل من ثقيف », vrai dans les deux lectures (M4).
2. **`02-boss` q1, ابن الجهم** : à garder. La p. 178 imprime « وقال ابنُ الجهم », et la question ne porte pas sur son identité. Le défaut est l'option d (B2).
3. **`04-defi` q2** : oui, c'est la thèse combattue. « يزعمون » l'attribue aux mathématiciens, puis « فلو كان هذا المهندس… فكيف بِمَنْ… » la réfute. Seule l'explication est à corriger.
   **`04-defi` q5** : le manuel ne fait pas ce rapprochement, il vient de l'auteur. Question réécrite, avec les deux textes cités (M6).
4. **Ordre** : `03-revision` q6 a un seul ordre possible. `02-boss` q6 non (M5).
5. **Notion 6, Coran / أبو واثلة** : à retirer. « حيث يراها حجّة » prête au Jahiz un tri que rien ne prouve. Je m'appuie à la place sur la خطاطة p. 172, qui classe سليمان en « حجّة السلطة » (M7).
6. **Notion 4** : aucun fait faux affirmé, mais « يعود إلى الحياة في الروث » est ambigu et la réserve ne couvrait pas le جُعَل. Les deux sont corrigés.
7. **الأمر بالمعروف** : à exiger. Le manuel le définit (p. 176) et le questionne (p. 174, question 7), et le chapitre 06 dit que le cinquième principe manque dans ses textes. Je le place dans la notion 7, sans neuvième notion (M8). Il est enseigné mais pas testé.
8. **Recoupements avec le 06** : pas de doublon de question. `03-revision` q2 reprend l'idée du تواطؤ (06, notion 4), ce qui est acceptable en révision.

## BLOCKER
**B1. `cours.md`, retenir de la notion 2 : contresens.** « ولا يقين قبله شكّ » dit qu'aucune certitude n'est précédée d'un doute, l'inverse du texte (p. 178). Remplacer par :
`لا إقرار ولا إنكار بلا دليل؛ توقّف فتثبّت، فالشكّ يسبق اليقين.`

**B2. `02-boss` q1, option d défendable.** « اقتطعتْه عن اليقين » et « أوبة » supposent que le متحيّر avait la certitude avant.
- d : `لأنّ المتحيّر أوسع علما من صاحب اليقين`
- c (clé, qui était la plus courte) : `لأنّه يطلب البيان وسيُسرّ به حين يجده`
- a : étiquette `ma3na-ghayr-madhkur` ; explication complétée.

## MAJOR
**M1. `cours.md`, notion 4, page fausse.** Les définitions de الملاحظة et التجربة sont p. **187**, pas 188 (vu à l'image).

**M2. `cours.md`, notion 4, exemple, étape 4 : citation mal lue.** « ولم يبْلغْ كلَّ ذلك إلا لقرابةِ… » explique la ressemblance, elle ne la limite pas. Nouveau texte :
`ثمّ يعلّل النتيجة: « ولم يبْلغْ كلَّ ذلك إلا لقرابةِ ما بين الخنفساء والجُعَل » (ص 183)، لأنّ قرب الحشرتين يفسّر عنده قرب النتيجتين. وقوله « قريبًا » يمنع أن نفهم مطابقة تامّة.`

**M3. Notion 1 de la « Synthèse » absente** (les trois moyens de connaître), introuvable aussi dans les chapitres 01 à 08. Ajout à l'introduction :
`ويجمع محمد اليعلاوي وسائل المعرفة عنده في ثلاث: « الخبر القاهر والعيان الظاهر والعقل المستدلّ » (ص 165). فالخبر القاهر رواية لا شكّ في صحّتها، والعيان الظاهر معاينة وتجربة، والعقل المستدلّ يصحّح الاثنين ويناقش (ص 193).`

**M4. `02-boss` q2**
- prompt : `ينقل الجاحظ عن رجل من ثقيف خبر الجُعَل الذي يبدو ميّتا ثمّ يتحرّك، وفيه: « ولولا أنّ العِيان قهَرَ أهلهُ لَكانوا خُلَقاء أن يَدْفعوا الخبَرَ عنهُ » (النصّ 11، ص 183)، أي جديرين بأن يردّوه. ما الذي منعهم من ردّ الخبر؟`
- b (clé) : `رؤيتهم بأعينهم ما يستغربه السامع`
- Explication refaite ; option c étiquetée `ma3na-ghayr-madhkur`.

**M5. `02-boss` q6 : ordre non unique.** Le verdict final peut précéder la preuve, et l'argument de أبو واثلة était présenté comme une étape de la réponse du Jahiz, sans être nommé.
- prompt : `يردّ الجاحظ دعوى أنّ الشبّوط هجين لا يبيض. رتّب مراحل ردّه كما تتوالى في النصّ 12 (ص 189-190).`
- b : `حكم يفتتح الردّ على الزعم: « فمِنَ الباطِل زعمُهم »`
- d : `حجّة لأصحاب ذلك الزعم: « لم يجدوا … في جوفِها بيْضاً قطُّ »`
- a : `معاينة تنقض تلك الحجّة: « وقد رأيتُ بيْضَ الشَّبُّوط »`
- c : `خلاصة بعد تلك المعاينة: « ولم يصب أبو واثلة »`
- L'ordre b, d, a, c reste le même. L'explication ne fait plus de أمّ جعفر l'auteur du récit.

**M6. `04-defi` q5**
- prompt : `يرى الجاحظ أنّ صدق خبر الرجل والرجلين « إنَّما هو بحُسن الظَّنّ بالمخبرِ والثِّقة بعدالته » (النصّ 7، ص 162). ويقول في أخبار حيوانات مركّبة إنّها تُسمع من أفواه رجال « لا يُعْرفون بالتحصيل والتثبّتِ » (تنوير الكتاب، ص 192). إذا قرأت القول الثاني في ضوء الأوّل، فماذا تستنتج؟`
- a (`khabar-maji2-khalt`) : `خبرهم يبلغ اليقين لأنّ ناقليه أكثر من واحد`
- b (`shakk-inkar`) : `خبرهم كاذب قطعا لأنّهم لم يتثبّتوا فيه`
- **c (clé)** : `خبرهم يفقد الأساس الذي يُبنى عليه تصديقه`
- d (`riwaya-mu3ayana-khalt`) : `خبرهم مقبول لأنّ الجاحظ ذكره في كتابه`
- L'explication commence par « هذا ربط نجريه نحن بين نصّين ».

**M7. `cours.md`, notion 6, contraste retiré.** Nouveau texte :
`ولا يعني هذا أنّ الجاحظ يترك كلّ حجّة سلطة: في نصّ منطق الطير تعدّ خطاطة الكتاب ذكر النبيّ سليمان **حجّة سلطة** (ص 172). أمّا المنقود هنا فقول رجل في أمر تفصل فيه المعاينة: هل للشبّوط بيض؟`

**M8. `cours.md`, notion 7, ajout** (retenir, `resume.md` et `description` alignés) :
`ويسأل الكتاب أين تظهر في النصّ 9 الإشارة إلى مبدإ **الأمر بالمعروف والنهي عن المنكر** (ص 174). وهو من مبادئ المعتزلة الخمسة وإن شاركهم فيه غيرهم من المسلمين، ومعناه عندهم أنّ من واجب المؤمن أن يكون له فيه « موقفٌ إيجابي » (ص 176). ويذكر الكتاب أنّهم استعملوا له اللسان، والسيف إن لزم: هذا وصف لتاريخهم، لا توجيه لك.`
`الجاحظ لا يسمّي المبدأ في النصّ، لكن يمكنك أن تستدلّ عليه بقوله: « ولعلَّه أن يكون بكلمةٍ واحدةٍ نجاةُ خلقٍ وخلاصُ أمَّة » (ص 173)، لأنّ نفع الكلمة هنا يتعدّى قائلها إلى غيره.`
Le manuel pose la question sans donner la réponse : le passage cité est mon choix, présenté comme une inférence.

**M9. `cours.md`, notion 3, exemple, étape 5.** « فالحكم متروك للقارئ » tranche une question que le manuel laisse ouverte (p. 185). Nouveau texte :
`ولا يصرّح بحكم. فيسأل الكتاب: أهي أمانة علميّة، أم حثّ للقارئ على أن يحكم بنفسه (ص 185)؟ اختر قراءة وعلّلها، لأنّ النصّ لا يحسم بينهما.`

**M10. `03-revision` q4 : question non autonome.** Le ضبّ n'était pas nommé, et « وظيفتهما » portait sur un seul vers.
- prompt : `بعد كلامه على العقل ومعرفة الحاجة، يستشهد الجاحظ بأعرابيّ يقول في الضبّ: « بنى بيتَه منها على رأسِ كُدْيةٍ … وكلُّ امرئٍ في حِرْفة العَيش ذُو عقْلِ » (النصّ 8، ص 167). ما وظيفة هذا البيت في حجاجه؟`
- b (clé, qui était la plus courte) : `شاهد على عقل الحيوان في تدبير عيشه` ; explication refaite.

**M11. `03-revision` q3, l3.** « صار ذلك برهانا… وآية » ne nomme pas إسماعيل, et « آية » renvoie à سليمان dans la خطاطة. Remplacer par `« وقد علّم اللهُ إسماعيلَ منطق العَرب »` (p. 168, vu à l'image ; la fiche ne le donne qu'en résumé).

## MINOR (textes exacts dans le script)
- **`cours.md`**
  - Notion 2 : limite de la suspension (« ما تناقض واستحالَ », « ما امتنع في الطبيعة », p. 165) et شكّ مطلق / منهجي (p. 182).
  - Notion 3 : « ينبح » retiré, car les récits rapportés p. 183 n'en parlent pas.
  - Notion 4 : الدقّة et الموضوعيّة définies.
  - Notion 5 : raisonnement de حُريث rapproché du texte.
  - Notion 8 : phrase de شلحت plus fidèle ; « العقل » cohérent avec le tableau.
- **Quiz**
  - q1 : citation allongée jusqu'à la phrase qui prouve la clé.
  - q2 et q5 : voyelles mal placées (« غيِره », « مَنْطِقَها »).
  - q3 : la clé était la plus courte.
- **01-pratique**
  - q4 : r1 pouvait aussi convenir à l1.
  - q5 : « الحيوان، ص 181 » faisait croire à la page du livre du Jahiz.
  - q6 : étiquette de l'option d.
- **02-boss** q4 : clé plus claire.
- **03-revision**
  - q1 : options a et b en miroir, b exclue par l'énoncé.
  - q2 : la clé était la plus courte.
- **04-defi**
  - q1 : « لا يقبل علم الكلام » soufflait q2 ; étiquette `iftirad-waqi3`.
  - q2 : « الاضطراريّ » entre guillemets n'est pas dans le texte.
  - q3 : « له » sans référent ; « السابق إلى القلب » expliqué dans l'énoncé.
  - q6 : étiquette de l'option c.
