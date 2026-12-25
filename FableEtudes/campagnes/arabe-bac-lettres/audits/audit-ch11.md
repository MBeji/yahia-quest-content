# Audit de `11-ghufran-rihla-2` : **ne part pas en l'état** (1 BLOCKER, 6 MAJOR, 17 MINOR)

Avec le script joint, il ne reste à ma connaissance ni BLOCKER ni MAJOR.

**Contrôles**
- **Questions** : 29 sur 29 re-résolues. Aucune clé fausse, mais une question a deux réponses défendables (B1).
- **Citations** : 101 expressions entre « … » comparées par script à la fiche et à la couche texte du manuel. Aucune n'est inventée ni mal paginée. Une seule est mal coupée (« الحدث الرئيسي فهو الكلام »).
- **Pages vues à l'image** : 331, 339, 343, 350, 355, 360 à 364, 367.
- **Dépôt, chapitre non corrigé** : `qa:strict` 0 erreur et rien sur ce chapitre. `tranche --changed --fresh --strict-lessons` : rien sur ce chapitre (le seul cours « en recul » est le 12).

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud11/fix11.py`
- Commande : `python3 fix11.py /home/user/yahia-quest-content`, puis Prettier sur le dossier.
- Il vérifie par `assert` l'unicité ou le texte exact de ce qu'il remplace, et n'écrit rien si un contrôle échoue.
- Il n'a pas été exécuté sur le dépôt, seulement sur une copie du corpus entier.
- Résultats sur la copie, après Prettier :
  - `content:check` valide, `qa:strict` 0 erreur et rien sur ce chapitre, `figures:check` OK ;
  - `tranche --subject arabic-bac-lettres --chapters 11` : 0 clé la plus longue sur 26, positions a6 b7 c7 d6, 0 paire proche.
- **À relancer après application** : `tranche --changed --fresh --strict-lessons`, impossible sur la copie sans git.

## Points à trancher
1. **`04-defi` q6** : l'ironie est appuyée par le manuel. الموسوي (p.343, vu à l'image) cite ce passage même et y lit du هزء. Mais la clé la donnait comme un fait et appelait « مدح » un دعاء. À resserrer (M1).
2. **`04-defi` q3** : oui, une lecture concurrente se défend (B1).
3. **`04-defi` q4** : non. « لا تعدو » exclut le plan qui ne fait que confirmer, pourvu que l'énoncé garde « مدى » (m8).
4. **`quiz` q3** : oui, rappel déguisé de la ligne « الرحى » du tableau. Remplacée (M3).
5. **`03-revision` q5** : non, ce n'est pas une ligne de tableau. La clé affirmait toutefois trop (« تقوم عليه اللوحة ») (m7).
6. **Fin du livre** : trois questions, pas quatre, car `04-defi` q6 porte sur p.339.
   - `02-boss` q5 (formule de durée) et `03-revision` q5 (rôle du vers) sont des tâches distinctes.
   - `04-defi` q5 est remplacée, non pour son passage mais pour sa tâche répétée (M2).
7. **Doublons avec le chapitre 10** : `04-defi` q3 et `04-defi` q5 du 10 demandent la même chose (thèse donnée, choisir l'appui). Ici la tâche est inversée : citation donnée, choisir l'idée. Pas d'autre doublon, hors l'ordre de paragraphe (M2).
8. **Qui parle** : toujours juste. Ironie prouvée partout, sauf `04-defi` q6 et `quiz` q5 (m1).
9. **Sujet sensible** : aucune scène donnée pour un enseignement religieux, aucun jugement de foi. Trois formulations à attribuer ou à adoucir (m10 à m12).
10. **Notion « من المشهد إلى المقال »** : exacte, mais trop maigre (M5).
    - Le sujet de l'exemple est bien le موضوع 3 p.367.
    - Deux sujets inventés étaient annoncés « للتدريب » sans « من وضعنا » : `03-revision` q6, complété, et `04-defi` q5, supprimé.
11. **موضوع 2 p.367** : recopié à la lettre, vérifié à l'image.

## BLOCKER
**B1. `04-defi` q3** : deux réponses défendables. ابن القارح est lui-même un أديب, et le cours relie la مأدبة aux désirs humains : l'option b (les أرحاء de perles) peut donc servir la thèse. De plus, la clé ne citait pas le texte. Remplacement :
- Énoncé : `يقول الشمّاخ في الجنّة: « أغترِفُ في مرافِدِ العَسْجدِ مِنْ أنْهار اللّبنِ »، ويذكر شياهه في الدنيا: « لا يمْتلئُ مِنْهُنَّ القَعْبُ » (ص 367)، والمرافد والقعب أقداح. أيّ فكرة في مقال يصلح هذا القول شاهدا عليها؟`
- a `العالم المتخيّل ينقل عيش الدنيا كما كان دون أن يغيّره`
- b `العالم المتخيّل ينقطع عن الدنيا فلا يذكر شيئا من أحوالها`
- c `الشاعر في العالم المتخيّل يؤثر حفظ شعره على كلّ نعيم`
- **d** `العالم المتخيّل يعوّض صاحبه عمّا ضاق عليه في الدنيا`

## MAJOR
- **M1. `04-defi` q6** : lecture critique donnée comme un fait.
  - Question → `ما أثر الدعاء المعترض حين يليه هذا الانصراف؟`
  - Clé → `يذكر علوّ الهمّة قبيل تركها، فتظهر مفارقة`
  - Option a → `يثبت أنّ البطل بقي ثابتا على طلب ما همّ به`
  - L'explication attribue le هزء à محسن جاسم الموسوي (ص 343).
- **M2. `04-defi` q5** : même ordre فكرة / شاهد / تحليل / استنتاج que `03-revision` q6, que `04-defi` q4 du chapitre 10 et que la `methode` du cours. C'est un rappel classé d3. Remplacée par une question sur l'indépendance des unités, que rien ne testait :
  - Énoncé : `يرى محمّد القاضي أنّ وحدات الرحلة « مستقلّ بعضها عن بعض » (ص 360). أيّ ملاحظة تؤيّد هذا الرأي؟`
  - **a** `محاورة الخيثعور في شعر الجنّ تُفهم دون الرجوع إلى محاورة الأخطل`
  - b `دخول ابن القارح الجنّة لا يأتي إلّا بعد وقوفه في المحشر وعبور الصراط`
  - c `ابن القارح حاضر في اللقاءات كلّها فيصل بين شخصيّاتها المختلفة`
  - d `الطهاة في المأدبة لا يُحضَرون إلّا بعد أن تُهيّأ اللحوم للطبخ`
- **M3. `quiz` q3** : rappel du tableau et doublon de `01-pratique` q2, alors que les trois termes de بنّور ne sont clé d'aucune question. Remplacement :
  - Énoncé : `يكتب تلميذ عن لقاء البطل بالحيّة: « هو من الغرائبيّ، لأنّ القارئ لا يدري أحقيقة هو أم وهم ». كيف تصحّح جملته اعتمادا على تعريفات عمر بنّور (ص 362)؟`
  - a `المصطلح صحيح، والخطأ في ذكر حال القارئ`
  - b `العلامة علامة العجائبيّ لأنّ القارئ يُعجب`
  - c `الجملة صحيحة لأنّ كلّ خارق للعادة غرائبيّ`
  - **d** `العلامة التي ذكرها علامة الفنطستيكيّ`
- **M4. `03-revision` q6** : l'استنتاج (« لا تقيّده صورة واحدة ») est contredit par la même page : « فمُنِعْنا التَّصَوُّر في الدار الآخرَةِ ».
  - Énoncé → `موضوع للتدريب، من وضعنا: كيف يصوّر المعرّي كائنا يخالف المألوف؟ رتّب فقرة تعتمد كلام الخيثعور عن الجنّ في الدنيا (ص 339).`
  - a → `استنتاج من هذا التحليل: ما يميّز الجنّيّ في الدنيا أنّ صورة واحدة لا تقيّده`
  - c → `إعلان الفكرة: يصوّر المعرّي جنّيّا كانت له في الدنيا قدرة ليست للبشر` (« يخلق » disparaît)
- **M5. `cours.md`, المقال** : l'exemple ne nomme aucun شاهد précis, omet la consigne du sujet, et une étape n'a pas de « لأنّ ».
  - L'exemple est refait en 5 étapes : consigne, deux دعويان, مشهد الحوريّتين (ص 332), زيادة الواو (ص 344), puis avis.
  - Deux lignes entrent au tableau, المكان et السؤال, thèmes tombés au bac d'après `ROUTAGE-EXAMENS.md` (2009 et 2011). Le script évite de dire que ce sont des sujets d'examen.
- **M6. `cours.md`, الوحدات, piège** : la thèse de حسين الواد est faussée. Selon p.364, il voit un passage du مقدَّر au فعلي.
  - → `هو يردّ على حسين الواد الذي يرى أنّ دخول الجنّة يتحوّل في بقيّة النصّ من مقدَّر إلى فعليّ (ص 364).`

## MINOR
- **m1. `quiz` q5** : « ثقة البشر » n'est pas dans le passage → `تحقّر معرفة البشر بالشعر بتشبيه ساخر`
- **m2. `quiz` q4** : question vague et الزحاف jamais expliqué. Glose et question précisées ; clé → `دافعهم اتّقاء تغيير لا يعدّه هو من العيوب`
- **m3. `01-pratique` q2** : l'explication « يقع فعلا » contredit la notion du شرط → `هو جدّ لأنّه ذبح لا تمثيل، ومثل اللعب لأنّه بلا ألم.`
- **m4. `02-boss` q2** : l'énoncé ne disait pas que الخيثعور est un djinn. Ajouté ; clé → `ينقض مصدرا بشريّا بشهادة واحد من الجنّ`
- **m5. `03-revision` q1** : le texte ne dit pas qu'il « sort » du paradis → `يسير ابن القارح على دابّة من دوابّ الجنّة`
- **m6. `03-revision` q3** : l'explication (« يحرّض ») n'était pas prouvée par la citation. Prolongée jusqu'à « فيَجْذِبَهُ إلى سَقَر », avec glose de نحيزة.
- **m7. `03-revision` q5** : poète nommé (إياس بن الأرتّ), « فيختار أن يَعْرِض له ذلك » ajouté ; clé → `يصوغ الإحساس الذي اشتهاه البطل لنفسه`
- **m8. `04-defi` q4** : « مدى وجاهتها » rétabli.
  - Clé → `بيان وجوه الوفاء للقصّ القديم، ثمّ اختبارها بما تضيفه الرحلة`
  - Option a → `قسم عن عجائب الرحلة، ثمّ قسم عن نقد المجتمع لا يتّصل بالأوّل`, qui mesure enfin le piège du cours
- **m9. Clé la plus courte** : 14 questions sur 25 avant correction, ex æquo compris. Clés de `01-pratique` q4 et q6, `03-revision` q1 et q3, `04-defi` q1 étoffées. Il en reste 9 sur 26 (ex æquo compris), à 3 caractères au plus.
- **m10. `cours.md`, توفيق السوداء** : « يعوّضها » présentait la couleur de peau comme un défaut. Reformulé : `وتغيّر اللون هنا من منطق القصّة وتصوّرات عصرها، وليس حكما على الناس بألوانهم.`
- **m11. `cours.md`, السخرية, `verifie`** : la منادمة n'était pas dans l'extrait, et le portrait de يزيد n'était pas attribué. Citation prolongée ; réponse → `علاقة منادمة وعطاء كما يصوّرها الأخطل في القصّة: الشاعر يمازح، والخليفة يحتمل ويكسو.`
- **m12. `cours.md`, exemple du ساجد** : « تكبر العجيزة » est inutilement cru → `يتغيّر جسدها، **لأنّ** الخاطرة تتحقّق في الحال.`
- **m13. `cours.md`, القاضي** : citation bancale → `« أمّا الحدث الرئيسي فهو الكلام »` (image p.360)
- **m14. `cours.md`, titre de piège obscur** → `التسمية ليست تحليلا`
- **m15. `cours.md`, piège du مقال** : « في كلّ فقرة » est trop absolu → `في فقرات التحليل، صِل المشهد بطريقة صنعه ثمّ بما يكشفه.`
- **m16. `02-boss` q4** : l'explication attribue désormais l'avis à ابن القارح, non à l'auteur.
- **m17. Étiquettes** ne nommant pas l'erreur : `01-pratique` q2c et q6c, `02-boss` q1a, q1c, q2b, q4d, q6d → `ma3na-ghayr-madhkur` ; `04-defi` q4d → `arabe.maqal.khutta-marhala`.

**Laissé tel quel** : la section المقال passe à 53 lignes, sous le seuil de défaut (60).

**À relire par un autre que moi** : `quiz` q3, `04-defi` q3 et q5, et l'exemple refait du مقال.
