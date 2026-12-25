# Audit : `16-riwaya-shahhadh-2`

**Verdict : ne part pas en l'état** (1 BLOCKER, 9 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues. Une clé n'est pas prouvée (`04-defi` q3), aucune autre n'est fausse. Aucune lettre de clé ne change.
- **Citations** : 125 passages entre « » comparés par script au texte du manuel, page comprise. Aucun n'est inventé ni mal paginé. Le script en signale 4 :
  - 2 sont des phrases d'élève fautives, voulues ;
  - 2 sont coupées par un saut de ligne ou de page, et justes à la relecture.
  - Une citation perdait sa réserve (`03-revision` q5).
- **Images relues** : p. 148, 153 et 163 seulement. Les autres pages ont été lues dans `txt/`.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud16/fix16_audit.py <racine du corpus>`
- Essayé sur une copie, **pas exécuté sur le dépôt**. Les `assert` passent avant toute écriture ; relancé, il s'arrête sans rien écrire.
- Il écrit 9 fichiers : `cours.md`, `resume.md`, `quiz.json`, les 4 exercices, `parts/C16.md` et la fiche assemblée `arabe.md`. `misconceptions.json` n'est pas modifié : toutes les étiquettes employées existent.
- **Passer Prettier sur le chapitre ensuite** (tableaux à réaligner).

**Moteur**
- Dans le dépôt, `content:check`, `qa:strict` et `tranche` échouent à cause du `quiz.json` manquant du chapitre 20, pas de ce chapitre.
- Sur ma copie sans les chapitres 18 et 20, les quatre commandes sortent en 0 avant et après correction, sans constat sur ce chapitre. `tranche` a été lancé avec `--subject arabic-bac-lettres --chapters 16 --fresh --strict-lessons`.
- Après correction : clé strictement la plus longue 0/26.

## Tes points à trancher

**1. p. 163, « لغة القلب » / « إنّه مضخّة » : locuteur non prouvé.**
- Seules les deux premières répliques sont attribuées (« وقالت وردة », « فقال بفتور »). Ensuite, il n'y a que des tirets.
- L'alternance imprimée donne « لغة القلب » à عمر et « مضخّة » à **وردة**, l'inverse de la fiche.
- Le sens favorise plutôt la fiche, si la ligne « أهلا وردة ...ألا تزورنا » a fondu deux répliques. C'est une hypothèse. La question est réécrite (BLOCKER) et la fiche corrigée.

**2. Clés appuyées sur un « (déduit) »**
- `02-boss` q1 : prouvée par les vers seuls.
- `04-defi` q6 : le passage de « أنا » à « هو » est prouvé (« شعرت » / « خامره »), mais « من خارج » est faux (MAJOR 7).
- `quiz` q5 : non prouvée par l'extrait seul. L'appel vise bien عثمان (« سلّم نفسك يا عثمان », p. 152), mais l'énoncé ne le disait pas (MAJOR 6).

**3. Texte 10** : le tableau restait prudent, mais l'exemple tranchait (« يخبر عثمان بوقائع… من زمن الأحداث »). Corrigé (MAJOR 4).

**4. `04-defi` q5** : la clé c se défend et aucune autre option ne traite les deux côtés du sujet. Mais elle était la seule à nommer « الرؤية », et l'option a était absurde. Deux options refaites.

**5. La fin et le dernier vers** : la lecture de طرابيشي était donnée comme un fait (MAJOR 3).

**6. Engagement, foi, وردة et مارجريت** : aucun jugement. Je retire « جبلاوي » de la citation de طرابيشي, nom d'une autre œuvre que le cours n'explique pas.

**7. Doublons** : rien de gênant avec le chapitre 15, aucun renvoi à l'autre roman. La méthode du مقال répétait le chapitre 12 (MAJOR 5).

**8. `hulm-waqi3-khalt`** : libellé juste en fr, en et ar. J'ai précisé une douzaine d'étiquettes, surtout vers `arabe.riwaya.qawl-maqlub`, quand l'option dit le contraire du passage.

## BLOCKER
**`04-defi` q3** (clé d inchangée)
- Énoncé : « في السهرة قال عثمان: « القلب مضخّة تعمل بواسطة الشّرايين والأوردة، ومن الخرافة أن نتصوّره وسيلةً إلى الحقيقة » (ص 136). وفي مكالمة لاحقة بين عمر ووردة يقول أحد الطرفين: « أنا أحدّثك بلغة القلب »، فيجيبه الآخر: « القلب ؟.. إنّه مضخّة » (ص 163). ماذا يصنع رجوع اللفظ؟ »
- a يثبت أنّ الطرفين اتّفقا على أنّ القلب طريق إلى الحقيقة
- b يشرح للقارئ عمل القلب تمهيدا لمرض سيصيب عمر
- c يجعل عثمان طرفا ثالثا في المكالمة يردّ على وردة
- **d يقابل لغة العاطفة بتعريف آليّ سُمع من قبل في الجدال**
- Fiche : « ثمّ يقول أحدهما « أنا أحدّثك بلغة القلب » فيجيب الآخر « القلب ؟.. إنّه مضخّة » [لفظ عثمان، cf. p.136 ؛ المتكلّمان غير مسمّيين…] », avec la consigne de ne pas en faire une question d'attribution.

## MAJOR
1. **`cours.md`, الحوار, `::: piege`** : « هو ينسحب من النقاش » est faux. Après « اعتبره مرضا », عمر pose l'objection la plus forte du texte, citée dans le tableau juste au-dessus. → « هو يحاول أن يغلق الكلام في حاله، ثمّ يعود بعد قليل **ليعترض** بسؤاله عن دولة الملايين. » Résumé et fiche alignés.
2. **`cours.md`, الرؤى** : « العبث » donné comme le sens de la dernière vision, alors que قسومة y voit l'harmonie (p. 158). → « المشهد الأخير تختلف قراءته: ظاهره هزل تنقلب فيه الأدوار، ويرى قسومة أنّ الكائنات تتناغم فيه « في تآلف عجيب » (ص 158). » `01-pratique` q4, clé a → « يعود فيها موضوع العلم في صورة عجيبة ».
3. **`cours.md`, المآل** : « الطالب هو الذي يُتّهم بالهجر » était donné comme un fait. → « ينتهي النصّ بسؤال لا يسمّي قائله ولا مخاطَبه ولا يجيب عنه. من يهجر من؟ يختار كلّ قارئ جوابا، فانسبه إليه. »
   - « عودة إلى الدنيا » → « **شعورا** بالرجوع ».
   - طرابيشي → « يعدّ الجملة الأخيرة « حكم نجيب محفوظ الأخير »: أن ننتمي إلى العالم « ونشارك في صياغة الحياة » (ص 155) ».
   - Résumé, `::: retenir`, `02-boss` q6 et fiche alignés.
4. **`cours.md`, texte 10** : ajout avant l'exemple → « هذه **قرائن لا حكم**: يطلب الكتاب من التلميذ أن يميّز عالم الواقع من عالم الحلم (ص 149)، ولا يعطي الجواب. » Étape 1 → « يقدّم عثمان كلامه أخبارا… ». « يدان تهزّانه » n'est pas dans le texte → « فهزّني » (ص 148).
5. **`cours.md`, المقال** : `::: methode` remplacée par « من المشهد إلى الحجّة », avec quatre gestes neufs : deux scènes éloignées par idée, situer la scène, dire ce qu'elle prouve, vérifier si elle sert l'avis opposé. Renvoi au chapitre 12 pour le plan.
6. **`quiz` q5** (clé b) : « يطالب صوت أمام الدار عثمانَ المختبئ بأن يستسلم: … »
   - a يضمّ صوت عمر إلى الداعين إلى الاستسلام
   - **b ينقل النداء من أمر عمليّ إلى مسألة المعنى التي تشغل عمر**
   - c يدلّ على أنّ عمر يشجّع عثمان بصوت عال على مواصلة المقاومة
   - d inchangée
7. **`04-defi` q6 et `cours.md`** : « يُروى من خارج » contredit le passage, qui donne le sentiment intérieur de عمر, et le `::: piege` du chapitre 15. Clé a → « انتقل القصّ من صوت عمر إلى سارد يتكلّم عنه ».
8. **Énoncés**
   - `04-defi` q2 commençait par « ثمّ يقول » et dépendait de q1. → « في « خرس الفجر » يطيل عمر التطلّع إلى أعلى ولا يجيبه الفجر، ثمّ يقول: … » ; clé a → « يجد راحته في انتظار الهدم لا في جواب الفجر ».
   - `03-revision` q6 : personne ne soigne عمر dans la voiture (« سيراك الطبيب فورا »). → « يطمئن من في السيّارة عمرَ على جرحه ». Même erreur corrigée dans le `::: verifie` du cours.
9. **« قصيدة قديمة » / « هي ماضيه »** (`cours.md`, `03-revision` q2, fiche) : le texte dit « في الفترة الأخيرة قبل أن ينبذ الشّعر نهائيّا » (p. 136). → « قصيدة كتبها عمر قبل أن ينبذ الشعر ».

## MINOR (tous dans le script)
- `03-revision` q5 : citation complétée par « أو فيهما معا ».
- `04-defi` q5 : a → « موقف الكاتب من الواقع، ثمّ سيرته، ثمّ منزلته بين الروائيّين » ; d → « حداثة الرؤية إلى الفنّ، ثمّ إلى العلم، ثمّ إلى الموت ». Énoncé : « أيّ تخطيط يعالج القول بطرفيه؟ »
- `04-defi` q1 : difficulté 2 → 3, comme le reste de la mission.
- `01-pratique` q5 : « اليقين بالرجوع » → « الشعور ». q1 : l'explication citait un rang.
- `02-boss` q2 : « ينكر على الواقع وجوده » dépassait le texte. → « يقلب التهمة ولا يبرهن على وجود ما يطلبه ».
- `cours.md`
  - « أنا آسف » n'adoucit rien (la suite est « وأخشى أن أظلّ آسفا إلى الأبد »). → « يعاني صديقنا ألما حقيقيّا ».
  - Le commentaire « لم يشهد الفجر » est attribué au سارد, comme le fait le manuel p. 138.
  - La définition du رمز est attribuée à تودوروف.
  - « ولا بأسرة » n'était pas prouvé ; deux « لأنّ » de l'exemple sur la لازمة sont reformulés.
