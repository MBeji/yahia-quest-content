# Audit `06-jahiz-aql-hijaj` : **NE PART PAS** (0 BLOCKER, 11 MAJOR)

- **Questions** : 29 re-résolues (5 quiz, 24 exercices). Aucune clé fausse, aucune double réponse défendable.
- **Citations** : 133 fragments entre « » passés au script contre la fiche, et contre le texte des p. 121-161 pour la page. Aucun n'est inventé. Toutes les pages indiquées à côté d'une citation sont justes. Restent un verbe laissé sans son second sujet (M10), une voix mal attribuée (M5) et une voyelle (m5).
- **Images relues** : p. 130, 139, 144, 147, 148, 155, 157, 159. Les autres pages sont contrôlées par la couche texte seulement.
- **Moteur, dépôt réel** : `content:check`, `content:qa:strict` et `content:tranche --changed --fresh --strict-lessons` sortent en 0, sans constat sur ce chapitre.

**Script** : `python3 /tmp/claude-0/s/038429364870/scratchpad/aud06/patch.py /home/user/yahia-quest-content/content/arabic-bac-lettres/06-jahiz-aql-hijaj`
- Il pose **toutes** les corrections ci-dessous (7 fichiers). Des `assert` vérifient l'unicité dans `cours.md` et le début des énoncés. Il n'écrit rien si un texte a changé.
- Il faut lancer **Prettier** ensuite.
- Je l'ai essayé sur une copie du corpus, pas sur le dépôt. `content:check`, `qa:strict`, `figures:check` et `tranche --subject arabic-bac-lettres --chapters 06 --strict-lessons` y sortent en 0.
- Après correction, aucune clé n'est strictement la plus longue. Les citations se retrouvent toutes dans la fiche, et chaque `coursePitfalls` est porté par une option.

## Tes points
1. **« قالوا »** : ce sont les défenseurs des السودان. La p. 132 dit « يقول السودان » pour la même رسالة, et la p. 133 la classe comme مفاخرة « ذو صوت واحد ». Le cours l'explique, mais le quiz dit ensuite « الكاتب » (M4). « دحض الجاحظ » reste permis, car le manuel l'emploie (question 7). Aucune clé ne donne pour vrai un jugement sur un peuple ou une couleur de peau.
2. **`02-boss` q6** : un seul ordre défendable, mais trois passages sur quatre viennent, dans le même ordre, de l'exemple de la notion 8. À remplacer (M7).
3. **`04-defi` q4** : ne se suffit pas, à réécrire (M8). **q6** : se suffit, ordre unique ; il manque seulement le nom de l'auteur (m5).
4. **Théologie** : deux attributions à corriger (M5, M6). Aucun verset de la p. 132.
5. **Étiquettes** : les 8 `coursePitfalls` ont chacun une option, mais onze étiquettes d'options ne disent pas l'erreur (M11).

## MAJOR

**M1. `cours.md`, notion 6, tableau des degrés : interprétation inventée.** « ألّا يُعذر بالقَدَر » fait du قدر une excuse. Le texte (p. 147) dit « حتى يُعْيِينَا القدرُ بأنَّه سليمٌ من طريق المآثم ». La ligne « إثم ثمّ ضلال / صرف » est aussi inexacte. Remplacer les deux lignes par :
- `| خطيئة ثمّ إثم | ألّا نجد سبيلا إلى تبرئة العمل من المآثم |`
- `| ضلال | ألّا يحتمل العمل أن يبقى في حدّ الإثم |`

**M2. `cours.md`, notion 5, exemple de « الإحالة إلى الواقع ».** « عاينوا بمكةَ شيئًا » est un récit rapporté. La notion 4 enseigne que sa force vient de la concordance, pas de l'observation. Nouvel exemple : `« والنارُ والثلج وإنْ اختلفا في جهة البرودة والسُّخونة » (ص 136)`.

**M3. Deux notions testées sans être enseignées.**
- **السؤال الاقتضائيّ** (`03-revision` q5). Dans `cours.md`, notion 7 : `(كالسؤال البلاغيّ، والسؤال **الاقتضائيّ** الذي يُخفي معنى يسلّم به كلّ من يجيب)`.
- **المقابلة** (`03-revision` q2). Ajouter au tableau : `| المقابلة | تجمع معنيين متضادّين فتُبرز قيمة أحدهما | « ومُوقِنٌ يجد برْدَ اليقين وشاكٌّ يجد نقصَ الحيرةِ » (ص 135) |`. Le retenir et `resume.md` sont complétés de même.
- **`03-revision` q2** a en plus des distracteurs absurdes (« استفهام », « شرط » dans une phrase qui n'en contient pas) :
  - prompt : `يقول الجاحظ في الحيوان: « والمعرفة كلّها بصرٌ والجهلُ كلُّه عَمًى » (ص 155). ما أثر المقابلة في الإقناع؟`
  - a (`uslub-bila-athar`) : `تسوّي بين المعرفة والجهل لأنّهما في جملة واحدة`
  - b (`lafz-kharij-siyaq`) : `تجعل المعرفة وقفا على حاسّة البصر`
  - **c (clé)** : `ترغّب في المعرفة بما تنفّر به من ضدّها`
  - d (`ma3na-ghayr-madhkur`) : `تنفي أن يتعلّم الجاهل بعد جهله`
  - explanation : `المعرفة تقابل الجهل، والبصر يقابل العمى: يزيَّن طرف ويقبَّح آخر، فيميل السامع إلى الأوّل. فالمقابلة تفاضل ولا تسوّي، والبصر هنا استعارة للإدراك لا الحاسّة، ولا كلام في الجملة على عجز الجاهل عن التعلّم.`

**M4. Texte 1 : « الكاتب » contredit « قالوا ».**
- `quiz` q1, a (`khilaf-fi-al-amr-wal-ta3lil`, étiquette jusqu'ici inutilisée) : `نفي يردّ به المحاجّ على خصم ينكر سخاء القوم`
- `quiz` q1, b et d : « الكاتب » devient « المحاجّ »
- `quiz` q1, explanation : `« فهذا ما لاحُجَّةَ فيه لكم » ينفي حجّة الخصم، و« بل » تقيم البديل: الخصال هبة. والخصم لا ينكر السخاء، بل ينازع في سببه. والمتكلّم هنا هو المحاجّ المدافع عن السودان، لا الخصم.`
- `quiz` q2 : « رأي الكاتب » (option b) et « رأيا للكاتب » (explication) passent à « المحاجّ »
- `cours.md`, notion 2, accroche : `هل ينكر الخصم السخاء؟ أم تراه يقبله وينازع المتكلّمين في شيء آخر؟`
- `cours.md`, notion 2, fin du piège : `والردّ نفسه مصوغ بصوت المدافعين عن السودان (« قالوا »)، فاكتب: يردّ المحاجّ، أو يردّ الجاحظ بلسانهم.`
- `cours.md`, notion 3, piège : `على الأقوام والنساء والصبيان` (les femmes manquaient)

**M5. `02-boss` q4 : voix mal attribuée.** La phrase est dans la citation ouverte par « وقالت المعتزلة » (image p. 147), et القاذف n'est pas expliqué. Je le classe MAJOR et non BLOCKER, car الجاحظ se range lui-même à cette école. Prompt : `ينقل الجاحظ قول المعتزلة في القاذف، وهو من رمى غيره بالزنا: « ولا نقول : مؤمن، فيلزمنا ولايتُه ومدحه وإيجاب الثواب له » (النصّ 4، ص 147). ما طريقة هذا القول في رفض الوصف؟`

**M6. `01-pratique` q1, explication : position théologique donnée comme un fait.** De plus, ce sont les معتزلة qui nomment ce principe « عدلاً » ; الشهرستاني le rapporte. Texte : `ترى المعتزلة أنّ الإنسان مسؤول عن أفعاله لأنّه خالقها، وسمّت هذا الأصل « عدلاً » بحسب الشهرستاني. أمّا التوحيد عندهم فيخصّ الذات والصفات، والوعد والوعيد يخصّ الجزاء.`

**M7. `02-boss` q6 : rappel déguisé.** Remplacer par une chaîne de la p. 155 que le cours ne cite pas. Passer en d2 ; l'ordre c, d, a, b ne change pas.
- prompt : `يبني الجاحظ في كتاب حجج النبوّة استدلالا متسلسلا (ص 155) ينطلق من قلّة الاعتبار، وتبدأ كلّ حلقة فيه بما انتهت إليه السابقة، وتجمع الأخيرة ما تقدّم. رتّب الحلقات.`
- a : `« ومن قلَّ فضلُه كثر نقصُه »`
- b : `« ومن قلَّ علمُه وفضلُه وكثر نقصُه لم يُحْمَدْ على خير أتاه »`
- c : `« وَمَنْ قلَّ اعتباره قلَّ علمُه »`
- d : `« ومَنْ قلَّ علمُه قلَّ فضلُه »`
- explanation : `قلّة الاعتبار تُنقص العلم، وقلّة العلم تُنقص الفضل، وقلّة الفضل تُكثر النقص، ثمّ تجتمع النتائج الثلاث في الحكم الأخير. وكلّ نتيجة تصير سببا لما بعدها، فلا تتقدّم حلقة على التي تلدها.`

**M8. `04-defi` q4 : quatre défauts.** L'auteur n'est pas nommé. La citation s'arrête juste avant la phrase qui prouve la clé (« وما الحكمُ القاطعُ إلاّ للذهن »). La clé est la seule option nuancée. Elle reprend la `methode` de la notion 8. Réécriture :
- prompt : `قال الجاحظ في رسالة التربيع والتدوير: « إنّ العيونَ لتُخْطِئُ وإنّ الحواسَ لَتَكْذِبُ، وما الحكمُ القاطعُ إلاّ للذهن » (ص 139). فكتب تلميذ أنّه يدعو إلى ترك الحواسّ. أيّ حكم على قول التلميذ يستند إلى لفظ الشاهد؟`
- a (`hiss-3aql-ilgha2`) : `مصيب، لأنّ ما يخطئ مرّة لا يُنتفع به أبدا`
- b (`uslub-bila-athar`) : `مصيب، لأنّ القصر ينفي عن الحواسّ كلّ إدراك`
- **c (clé)** : `مخطئ، لأنّ القصر يخصّ الحكم القاطع وحده`
- d (`ma3na-ghayr-madhkur`) : `مخطئ، لأنّ الذهن يكذب أيضا كما تكذب الحواسّ`
- explanation : `« ما … إلاّ » تقصر الحكم القاطع على الذهن، فلا تنفي عن الحواسّ أن تدرك، بل أن تكون لها الكلمة الأخيرة. ونسبة الخطإ إليها لا تعني أنّها لا تنفع أبدا، ولم ينسب الشاهد كذبا إلى الذهن.`
- `cours.md`, tableau de la notion 7 : `القصر (إنّما، ما … إلّا)`

**M9. `04-defi` q5 : thèse de l'adversaire déformée.** Il ne limite pas la حجّة aux corps, il exige l'incapacité humaine (sa liste commence par إحياء الموتى). Clé inchangée.
- prompt : `رفض خصم الجاحظ أن تكون الأخبار حجّة لأنّها من أفعال العباد. فقال الجاحظ في ما تعجز عنه الخليقة: « ثم لا عليك جوهرا كان أو عرضًا أو موجودا أو متوهَّمًا » (النصّ 3، ص 142)، والجوهر ما قام بنفسه والعرض ما يقوم بغيره. ماذا يصنع بهذا التعداد؟`
- explanation : `« لا عليك » تُسقط كلّ شرط غير العجز: جوهرا كان الأمر أو عرضا أو متوهَّما. وبذلك يدخل المجيء، وهو معنى معقول لا جسم. فهو توسيع لا تضييق، ولا تسليم للخصم.`

**M10. `03-revision` q3 : citation coupée et distracteurs hors sujet.** La coupe retire « والكرمَ الغريزيَّ » : le duel « لا يبلغان » n'a plus son second sujet. Les trois distracteurs théologiques s'éliminent sans réfléchir.
- **a (clé)** : `« العقلَ المطبوعَ والكرمَ الغريزيَّ لا يبلغان غايةَ الكمال إلاّ بمعاونة العقل المكتسب » (ص 159)`
- b : `« فَلِمَ أَعْطاَهُ العقلَ إلاّ للاعتبار والتفكير؟ ولِمَ أَعطاه المعرفةَ إلاّ ليُؤْثِرَ الحقّ على هواه ؟! » (ص 139)`
- c : `« فلا تذهبْ إلى ما تريك العينُ واذهبْ إلى ما يريك العقل » (ص 136)`
- d : `« وعلى قدر صِحّة العقل يصِحّ الخاطرُ » (ص 157)`
- explanation : `الشاهد الأقوى ينصّ على أنّ المطبوع، أي الفطريّ، لا يكتمل إلّا بالمكتسب. أمّا الغاية من إعطاء العقل، وتقديم حكمه على العين، وأثر صحّته في الخاطر، فأقوال تُعلي العقل ولا تقول إنّ الفطريّ منه قاصر وحده.`

**M11. Étiquettes qui ne disent pas l'erreur** (préfixe `arabe.aqli.`) :

| Option | Nouvelle étiquette |
|---|---|
| `quiz` q1 b, q2 c | `sawt-khalt` |
| `quiz` q1 d | `naw3-hujja` |
| `01-pratique` q4 d | `ma3na-ghayr-madhkur` |
| `02-boss` q3 c | `qawl-al-khasm-lil-jahiz` |
| `02-boss` q3 d | `ma3na-ghayr-madhkur` |
| `03-revision` q1 a et c | `ma3na-ghayr-madhkur` |
| `03-revision` q6 d | `uslub-bila-athar` |
| `04-defi` q1 c, q5 b | `uslub-bila-athar` |
| `04-defi` q3 a et d | `qawl-al-khasm-lil-jahiz` |

`quiz` q3 c doit aussi porter vraiment `khabar-maji2-khalt` :
- option c : `الخبر الواحد حجّة ما دام ناقله لا يقصد الكذب`
- explanation : `الشرط يفترض أنّ المجيء اختيار، ولازمه أن يصنعوه في الباطل كما في الحقّ، وهذا ما ينكره الكاتب. فاللازم ليس رأيه، ومقصوده مجيء الأخبار لا خبر ناقل واحد، ولا هو حكم ببطلان كلّ خبر.`

## MINOR

**m1. `cours.md`**
- Notion 7, retenir : « والاعتراض يدعو أو يؤكّد » se confond avec le الاعتراض de la notion 4. Écrire `والمقابلة تُبرز، والقصر يحصر، والجملة الاعتراضيّة تدعو أو تؤكّد.`
- Notion 5, `verifie` : la réponse « المقارنة » n'est pas un des six types du tableau.
  - question : `يقول الجاحظ: « لولا مكانُ المتكلّمين لهلكتِ العوامُّ من جميع الأمم » (ص 147). ما نوع الحجّة، ومن أين تأتي قوّتها؟`
  - réponse : `حجّة **منطقيّة**: تربط سببا (غياب المتكلّمين) بنتيجة (هلاك العوامّ). وهي دعوى يدافع بها الجاحظ عن المتكلّمين، لا حقيقة تتبنّاها أنت.`
- Notion 8, exemple : `لأنّ العقل لا يُشحذ من تلقاء نفسه.`

**m2. `02-boss` q1** : la colonne de droite répète les mots de gauche.
- r2 : `تسوية في الدلالة بين مختلفين في المنظر`
- r4 : `إلزام المخاطَب بتعميم ما سلّم به في حالة`

**m3. `02-boss` q3** : les deux miracles ne sont pas présentés. Prompt : `قرّر الجاحظ أنّ ما تعجز عنه الخليقة حجّة، وكان خصمه قد مثّل لذلك بفلق البحر وإطعام الثمار في غير أوانها. ثمّ قال الجاحظ: « أَلاَ ترى أنَّ فلْق البحر ليس من جنس اختراع الثمار ؟ ! » (النصّ 3، ص 142). ما الذي يخدمه هذا القول في دفاعه عن مجيء الأخبار؟`

**m4. `02-boss` q5** : b et d sont synonymes.
- b : `كلّ ما تستحسنه العين نافع، وما تستقبحه ضارّ`
- explanation : `« لولا » تربط جعل العيون بحصول التمييز بها: لو لم يُقصد التمييز لما جُعلت. فهي حجّة على قيمة الإدراك، لا على العبث ولا على الاستغناء عن العقل. والنصّ يميّز الضارّ من النافع، ولا يجعل الحسن في العين هو النافع.`

**m5. Retouches de texte**
- `01-pratique` q2 d : `دعاءٌ عليهم بالبؤس` (« دعاء لهم » dit le contraire).
- `03-revision` q1, explanation : `الكلفة هي ما يُتحمّل من تكليف، وبانتفائها ينتفي الجزاء في نظر الجاحظ. فوجود الشرّ عنده يفتح باب الاختيار والمشقّة، ولذلك لا يكون الخير المحض أحسن: إنّه يُسقط المثوبة.`
- `03-revision` q4, explanation : `ومكان الولادة والوفاة` (la question donne un lieu, pas une date).
- `03-revision` q6 c (clé), phrase bancale : `إظهار أنّ الكثرة لا تغني عن تمييز الجيّد`
- `04-defi` q2 : « من غيره » trahit « عقلُ غيرِك », et la formule double celle de `03-revision` q3. Prompt : `موضوع مقال يقول إنّ الفرد يبني عقله بما تركه السابقون. أيّ شاهد يدعمه أقوى دعم؟` Dans b, voyelle du manuel : `« ومِنْ أكبرِ`.
- `04-defi` q6 c : `أفتتح بقول الجاحظ إنّ « كثرة السماع للأخبار العجيبة والمعاني الغريبة مَشْحَذَةٌ للأذهان » (ص 144)`
