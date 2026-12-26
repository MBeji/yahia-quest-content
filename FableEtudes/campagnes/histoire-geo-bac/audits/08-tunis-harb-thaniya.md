# Audit — 08-tunis-harb-thaniya (H08, manuel 207422P00 p. 138-149)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 4 MAJOR, 16 MINOR. 30/30 clés retrouvées à l'aveugle ; aucune clé fausse. Seul quiz Q3 a demandé une hésitation avant lecture du cours (il s'écarte avec le cours).
Pages relues à l'image : 138 à 149 (toutes), et 122, 126 pour les comparaisons. Rendus : la frise et les 3 tableaux. `content:check`, `figures:check` : 0 erreur ; `qa:strict` : un avertissement (02-boss Q5) ; `controle.py` : 4 « citations absentes », toutes des paroles d'élève ou une thèse à discuter annoncées comme telles.

## Les vérifications demandées

- **Ordre sud → nord : défendable en gros, trop net tel quel.** Les 7 dates sont exactes (p. 140). Mais Gafsa (17 mars) est au nord de Gabès (29 mars) sur la carte, et la 1re armée britannique attaque par l'ouest, à مجاز الباب : à nuancer (MINOR 1).
- **« ظرف الاعتلاء » : lecture légitime.** La consigne 1 p. 143 renvoie bien aux documents 1 et 2 (défaite et division de la France, propagande allemande), et la p. 148 repose la question. La phrase est à clarifier et à sortir de la définition (MINOR 2).
- **04-defi Q5 : oui, il rejoue le « piège » de la notion 8.** À remplacer (M1 d).
- **Comparaisons et classements de l'auteur :**
  - mémorandum / 1933 / 1936 : juste (p. 122, 126, 143), signé, utile, demandé deux fois par le manuel ; incomplet (MINOR 3) ;
  - mémorandum / ministère Chenik : juste, signé, bien borné (« ولا يعني ذلك أنّها تحقّقت كلّها ») ; à garder ;
  - dégâts, répression : justes et signés ; ils rangent sans rien expliquer, mais ils servent le plan ; à garder ;
  - 04-defi Q4 (de Montety / Qelibi) : signé, l'écart est dit dans l'explication ; distracteurs faibles (MINOR 10).
- **02-boss Q5 (`qa:strict`) :** l'avertissement est sans gravité, la clé est juste et l'explication donne les dates sans répéter les numéros. Le vrai défaut est ailleurs : la frise affiche ces quatre événements dans l'ordre. À remplacer (M1 c), l'avertissement disparaît.
- **Consignes et « الطريق إلى البكالوريا » : quatre documents demandés manquent** (M3). La leçon n'a pas d'encadré « نقطة منهجية ».
- **Tableaux et frise : rendu correct.** 3 tableaux de 3 colonnes, rien ne casse ni ne déborde ; ordre de la frise juste mois par mois.
- **Sujet sensible : tenu.** Mots du manuel ; noms exacts ; la collaboration avec l'Axe reste une « تهمة » ; استيفا, ماست, الماطري, القليبي, بن سليمان, دي مونتيتي sont nommés ; pronostic et soutien ne sont pas confondus chez Ben Slimane. Deux retouches (MINOR 4 et 5).
- **Doublons avec 01-07 : aucune question en double.** Deux moules répétés au même rang (MINOR 11).

## MAJOR

**M1 — cinq rappels ou questions livrées par l'énoncé, classés d3 (règles 7, 9, 22).** Les lettres de clé ne changent pas.

(a) **02-boss Q1** : l'énoncé dit deux fois « مشاركتهم », la clé dit « إشراك ». Remplacer par (p. 143, point 11) :
> تطلب مذكّرة أوت 1942 «رجوع المراقبين المدنيين إلى وضعهم الأصلي فيكون دورهم مقتصرا على الرّقابة». ماذا تفترض هذه الصياغة؟

- a : أنّ عددهم لا يكفي لمراقبة الإدارة (`hist.document.hors-document`)
- b (clé) : أنّهم تجاوزوا المراقبة إلى التسيير
- c : أنّ الباي يطلب إلغاء هذه الوظيفة (`hist.notions.generalisation-abusive`)
- d : أنّ مهمّتهم صارت بيد موظّفين تونسيين (`hist.document.hors-document`)

> من يطلب «الرجوع» إلى وضع أصلي يرى أنّ أصحابه خرجوا عنه. والنصّ يحصر دورهم في الرقابة، فهو يبقي الوظيفة ولا يلغيها، ولا يتحدّث عن عددهم ولا عن تعويضهم.

(b) **02-boss Q4** : trois actes de répression contre un allègement, la clé se voit. Remplacer par (p. 146-147) :
> يقول تلميذ: «خفّفت فرنسا قمعها بعد طرد المحور بمبادرة منها وحدها». أيّ معطى ينقض حكمه؟

- a : إغلاق المحتشدات في خريف 1943 (`hist.causalite.cause-consequence-inversees`)
- b : عودة «النهضة» و«الزهرة» إلى الصدور (`hist.causalite.cause-consequence-inversees`)
- c (clé) : تدخّل الأمريكيين لإيقاف تتبّعات
- d : الإفراج عن معتقلين بالسجون الجزائرية (`hist.causalite.cause-consequence-inversees`)

> يقول الكتاب إنّ فرنسا اضطرّت إلى التعديل تحت تأثير حلفائها. أمّا إغلاق المحتشدات وعودة الصحف والإفراج فمظاهر للتخفيف، تثبت حصوله ولا تقول من دفع إليه.

(c) **02-boss Q5** : ordre déjà affiché par la frise. Remplacer par (p. 146-148) :
> يزعم قارئ أنّ المنصف باي اعتلى العرش بفضل دخول جيوش المحور إلى تونس. أيّ مقارنة زمنية تنقض زعمه؟

- a : عزله في ماي 1943 واستسلام المحور في الشهر نفسه (`hist.chrono.phases-confondues`)
- b (clé) : اعتلاؤه في جوان 1942 وإنزال المحور في نوفمبر
- c : مذكّرته في أوت 1942 ووزارة شنيق في جانفي 1943 (`hist.chrono.phases-confondues`)
- d : إفراج عن ثامر في ديسمبر 1942 وعن بورقيبة في مارس 1943 (`hist.chrono.phases-confondues`)

> لا يمكن أن يكون الحدث اللاحق سببا لحدث سابق : اعتلى العرش يوم 19 جوان 1942، ودخل المحور بعد 8 نوفمبر 1942. التواريخ الأخرى صحيحة، لكنّها لا تخصّ لحظة الاعتلاء.

(d) **04-defi Q5** : rejoue le `::: piege` de la notion 8. Remplacer par (p. 139, texte absent du cours ; ne pas donner sa date, qui est une anomalie) :
> في كلمة إلى التونسيين إثر نقله من سجن مرسيليا إلى روما، دعا بورقيبة إلى «التكتّل في دائرة حزبكم المنظّم» وإلى الالتفاف «حول ملكنا المفدّى». علام يدلّ الجمع بين الدعوتين؟

- a : ذوبان الحزب الجديد في إدارة القصر (`hist.notions.generalisation-abusive`)
- b : رجوع الباي المخلوع إلى عرشه (`hist.chrono.phases-confondues`)
- c : تخلّي الحزب عن تنظيمه لفائدة الباي (`hist.donnees.lecture-erronee`)
- d (clé) : تقارب العرش والحركة الوطنية

> يدعو إلى الحزب وإلى الملك معا، وهذا وجه من المصالحة بين العرش والشعب. وعبارة «حزبكم المنظّم» تبقي الحزب قائما بتنظيمه، فلا ذوبان ولا تخلّ، ولا حديث في القول عن رجوع باي مخلوع.

Vérifier l'accord du verbatim : le manuel écrit « وتلتفّوا كلّكم حول ملكنا المفدّى » ; seule la fin est entre guillemets.

(e) **04-defi Q6** : la clé recopie la `::: propriete` de la notion 4, et deux distracteurs sont absurdes. Remplacer par (p. 141, doc. 7) :
> حسب جدول كتاب التاريخ، أسعار الكيلوغرام بالفرنك خلال الحرب العالمية الثانية (القانوني / السوق السوداء): الخبز 5.20 / 35-50 ؛ اللحم 77-85 / 125-200 ؛ الشاي 85 / 1200-1500 ؛ القهوة المخلوطة 19.80 / 90-120. أيّ استنتاج صحيح؟

- a : الخبز أقلّها تفاوتا، إذ لم يبلغ 5 أضعاف (`hist.donnees.lecture-erronee`)
- b (clé) : الشاي أشدّها تفاوتا، إذ فاق 14 ضعفا
- c : اللحم أشدّ تفاوتا من الخبز، إذ فاق 3 أضعاف (`hist.donnees.lecture-erronee`)
- d : القهوة أقلّ تفاوتا من اللحم، إذ لم تبلغ 4 أضعاف (`hist.donnees.lecture-erronee`)

> حسب حسابنا : 1200 على 85 تفوق 14. والخبز يتجاوز 6 أضعاف (35 على 5.20)، والقهوة 4 أضعاف (90 على 19.80)، أمّا اللحم فلا يبلغ 3 أضعاف (200 على 77). فالمادّة الأغلى قانونا ليست دائما الأشدّ تفاوتا.

Calculs : pain 6.7 à 9.6 ; viande 1.5 à 2.6 ; thé 14.1 à 17.6 ; café 4.5 à 6.1.

**M2 — trois statistiques sans période (règle « l'année est dans l'énoncé »).** Le manuel ne donne pas d'année mais une période : « خلال الحرب العالميّة الثّانية » (p. 141), « أثناء الحرب » (p. 140).
- **01-pratique Q1**, énoncé et options (« الموازي » n'est jamais employé dans le cours) :
  > حسب جدول كتاب التاريخ كان كيلوغرام السكّر خلال الحرب العالمية الثانية بـ9 فرنكات قانونا، وبين 40 و50 في السوق السوداء. أيّ وصف صحيح لسعر السوق السوداء؟

  a (clé) : يفوق أربعة أضعاف السعر القانوني ; b : ينخفض قليلا عن السعر القانوني ; c : يدلّ على وفرة السكّر في الأسواق ; d : حدّدته السلطة بخمسين فرنكا للكيلوغرام. Étiquettes inchangées. L'explication convient.
- **01-pratique Q2** : « علما أنّ الإحصاء يذكر » → « علما أنّ إحصاء أضرار القصف أثناء الحرب يذكر ». Option b, qui prend 120 ponts pour 80 %, → « عدّ النسبة خاصّة بالمباني السكنية والإدارية » ; dans l'explication, « والجسور وردت عددا (120) » → « والمباني والجسور وردت أعدادا لا نسبا ».
- **cours.md, notion 2** : avant le tableau des prix, ajouter
  > أسعار بعض المواد خلال الحرب العالمية الثانية (إحصائيات المصالح الإدارية بتونس) :

  et, dans « الأضرار », « أصاب القصف الجوّي : » → « أصاب القصف الجوّي أثناء الحرب : ».

**M3 — documents exigés par les consignes et absents du cours (règles 20 et 25).**

(a) **Courbe des céréales** (doc. 6 p. 141 ; consigne 1, « الوثائق من 1 إلى 7 »). Elle seule illustre « تراجع الإنتاج ». Sans valeur estimée, ajouter après « **التموين :** » :
> **إنتاج الحبوب :** يبيّن منحنى الكتاب أنّه هبط بحدّة سنة 1940، وارتفع سنة 1941، ثم تراجع كلّ سنة إلى 1944. كان بين 500 و600 ألف طن في 1936-1939، وصار بين 300 و400 ألف طن سنة 1944.

(b) **Carte des débarquements** (doc. 1 p. 140 ; même consigne). À la fin de « **البداية :** » :
> وحسب خريطة الكتاب قدم الحلفاء من الولايات المتحدة وبريطانيا، وقدمت قوات المحور من صقلية ثم من طرابلس.

(c) **Revendications des Tunisiens pendant la guerre** (consigne 2 p. 145, doc. 3 à 5). Notion 7, après « **من مرسيليا :** » :
> **مطالب التونسيين :** نشرت «إفريقيا الفتاة»، لسان الحزب الحرّ الدستوري التونسي، سنة 1943 عرائض من بني خيار ورادس حول رجوع الزعماء، وطالبت بإطلاق سراحهم.

(d) **Formes de lutte au début de la guerre** (consigne 1 p. 145 ; p. 148 ; frise p. 139). Notion 7, à la fin de « **زمن السرّية :** » :
> ويذكر السلّم الزمني في الكتاب وفدا دستوريا إلى الباي بقيادة الحبيب ثامر (1940)، ومظاهرات وطنية في الجنوب التونسي (1941).

**M4 — les huit `::: verifie` demandent un mot, une date ou un nom.** Le patron veut une réponse qui reprend le raisonnement (`course-explanation.md` T7, `course-quality.md`) ; le chapitre 07 le fait. Remplacements (question / réponse) :

| Notion | Question | Réponse |
|---|---|---|
| 1 | ماذا كان الحلفاء ينتظرون من النزول بشمال إفريقيا ؟ | «تطهيره» من المحور، وفتح جبهة جنوبية باتجاه أوروبا لاختراق «القلعة النازية». |
| 2 | لماذا لا يكفي السعر القانوني لمعرفة كلفة العيش زمن الحرب ؟ | لأنّ المواد كانت مقسّطة، وتباع في السوق السوداء بأسعار أعلى منه. |
| 3 | ما الفرق بين القمع في بداية الحرب والقمع بعد استرجاع الحلفاء للبلاد ؟ | في البداية أحكام عرفية ورقابة وإيقاف قيادات. وبعد الاسترجاع سياسة ترويع زجّت بأكثر من 10000 شخص بتهمة التعاون مع المحور. |
| 4 | كيف ظهر الانقسام بين الفرنسيين بعد الهدنة ؟ | ذهبت حكومة فيشي إلى حدّ «التعاون» مع المحور، ودعا ديغول من لندن إلى مواصلة المقاومة. |
| 5 | ما الذي يبيّن قرب المنصف باي من الحركة الوطنية ؟ | طالب بإلحاح بالإفراج عن زعمائها، وضمّن مذكّرته جملة من المطالب الوطنية. |
| 6 | ما الفرق بين التهمة التي عُزل بها وما يقوله الكتاب ؟ | التهمة هي التعاون مع المحور. والكتاب يذكر أنّه لزم الحياد، وأنّ السلط الفرنسية لم تقبل سياسته التحرّرية والوطنية. |
| 7 | ما الذي ساعد العمل الوطني على الخروج من السرّية ؟ | تولّي المنصف باي العرش، ثم دخول جيوش المحور وإطلاق سراح القيادات المعتقلة بتونس في ديسمبر 1942. |
| 8 | لماذا لم تضعف الحركة بعد خلع المنصف باي ؟ | لأنّ صفوف الوطنيين توحّدت حول المطالبة بعودة الباي الشرعي وعدم الاعتراف بالباي المنصّب. |

## MINOR

1. **Notion 1, tableau et exemple** (p. 140). « التاريخ المطبوع » est un mot de lecteur de fiche → « التاريخ على الخريطة ». Étapes de l'exemple :
   > 1. أقدم تاريخ لقفصة (17 مارس) وآخرها لتونس وبنزرت (7 ماي).
   > 2. قفصة وقابس في جنوب البلاد، وصفاقس وسوسة بعدهما نحو الشمال، ثم تونس وبنزرت.
   > 3. **فالاتجاه العامّ** من الجنوب نحو الشمال، لكنّه ليس الوحيد : تضع الخريطة الجيش البريطاني الأوّل في الغرب، جهة مجاز الباب.
2. **Notion 5, circonstances de l'avènement** (p. 142, 143, 145, 147). Dans la définition, supprimer « ، وهو المعروف بوطنيته، في ظرف دقيق وحرج تضع فيه وثائق الكتاب انكسار فرنسا ودعاية المحور » et ajouter dessous :
   > **ظروف الاعتلاء :** اعتلى العرش، وهو المعروف بوطنيته، «في ظرف دقيق وحرج». وتبرز وثائق الكتاب من هذا الظرف انكسار فرنسا وانقسامها ودعاية المحور. ويضيف دي مونتيتي أنّ النخبة التونسية بدأت تقتنع بأنّ ظروف الحرب قد تفتح طريق الاستقلال.
3. **Notion 5, exemple de comparaison** (p. 122, 126, 143) : la justice et la constitution manquent. Remplacer les trois étapes par :
   > 1. تقارب مع برنامج نهج الجبل (1933) : التعليم الإجباري (النقطة 14)، والقضاء التونسي (النقطة 15، و«عدالة تونسية» سنة 1933).
   > 2. تقارب مع مذكّرة الدستور الجديد (1936) : طلبت حذف الثلث الاستعماري، ويطلب الباي التساوي في الأجور (النقطة 3).
   > 3. واختلاف في الحكم : طلب برنامج 1933 دستورا وبرلمانا منتخبا وحكومة مسؤولة أمامه، ويطلب الباي مجلسا استشاريا تشريعيا. **فسقف** مذكّرته في هذا الباب أدنى.
4. **Notion 8, opinions à attribuer** (p. 145). L'exemple écrit « كان له وقع سيّئ في النفوس » sans auteur : c'est de Montety → « خلع المنصف باي (ماي 1943)، وكان له حسب دي مونتيتي «وقع سيّء في نفوس التونسيين». » L'ancrage « عزلوا الباي » (qui ?) → « عُزل الباي ».
5. **Notion 6, `::: retenir`** : « ووفاة بالمنفى (1948) » ; le manuel n'emploie pas ce mot et le cours ne parle pas d'exil → « ووفاة بمدينة «بو» بجنوب فرنسا (1948) » (p. 147).
6. **Notion 6, raison du renvoi selon Qelibi** (consigne 4 p. 143, « واشرح أسبابه » p. 148). Après « عدم وجود هذا التعاون. » ajouter :
   > ويرى أنّ الاستعماريين الفرنسيين نقموا عليه استنكاره لسياسة ابتلاع الذاتية التونسية.
7. **Notion 7 et résumé** : « دواوين سرّية (1940-1941) » donne les dates d'arrestation pour la période d'activité, alors que la notion 3 dit « بين 1938 و1941 » (p. 144, 146) → « دواوين سرّية أُوقفت قياداتها تباعا (1940-1941) », aux deux endroits.
8. **Notion 4, « الأثر »** : « فتمّ إطلاق سراح الدستوريين » laisse croire à un geste français, alors que la notion 7 l'attribue à l'Axe pour Marseille (p. 144). Ajouter : « (نفصّل من أُطلق سراحه ومتى في فقرة انتعاش العمل الوطني). »
9. **Notion 2, rations** : le cours définit « التقسيط » sans exemple. Ajouter après la phrase de lecture du tableau (p. 141) : « وكان القسط الفردي الشهري من السكّر 300 غرام ومن الشاي 20 غراما. » Ne pas citer le pain (anomalie de la fiche).
10. **Distracteurs faibles (règle 16).**
    - **02-boss Q2** : a → « إلحاحه في طلب الإفراج عن الزعماء » ; b → « إنشاؤه مجلس الشورى من مخلصين للوطن » ; c → « تشكيله وزارة وطنية زمن وجود المحور ». Étiquettes et clé inchangées. Explication :
      > التهمة تخصّ الموقف من طرفي الحرب، والحياد يعارضها مباشرة. طلب الإفراج ومجلس الشورى يخصّان علاقته بالحركة الوطنية، وتزامن الوزارة مع وجود المحور لا يقول شيئا عن حياده.
    - **01-pratique Q5** : b (« دارتا على التراب التونسي ») est absurde → « أنّ خسائر الحملة فاقت خسائر ستالينغراد » ; a (clé), seule sans « أنّ » → « أنّ الحملة أثّرت في مسار الحرب كلّها ». Explication, « ستالينغراد بالاتحاد السوفياتي » → « ولا يقارن تشرشل الخسائر ».
    - **04-defi Q4** : c → « إحاطة الزعماء بالأمراء في طليعة المظاهرة ». Ajouter à l'explication : « والزعماء كانوا في السياسة من قبل، فحضورهم لا يدلّ على اتّساع. »
11. **Moules répétés au même rang (règle 27).** 04-defi Q1 (« موضوع المقال… أيّ إشكالية تغطّيه ») est aussi 04-defi Q1 du chapitre 07 : l'échanger avec Q2. 02-boss Q3 (« يقول تلميذ… ») est au rang de 02-boss Q3 du chapitre 05 : l'échanger avec Q6.
12. **02-boss Q6** : l'énoncé contient « متباينين » et « جبهة متّحدة », c'est une reformulation → `difficulty: 2`. Situer l'auteur : « يقول الإداري الفرنسي دي مونتيتي (1946) إنّ… ».
13. **03-revision Q1** : le titre du manuel est « التسلّط الاستعماري », plus large que « القمع الفرنسي » (règle 19). Options (longueurs 41, 42, 42, 47) :
    a : انكسار فرنسا وانقسامها، ثم عهد المنصف باي ; b : انتعاش العمل الوطني، ثم تكتّل القوى الوطنية ; c (clé) : حملة تونس ومضاعفاتها، ثم التسلّط الاستعماري ; d : حملة تونس ومراحلها، ثم المنصفية والجبهة الوطنية.
14. **Commentaire de la frise** : « الفريزة » → « السلّم الزمني » (p. 139). « الهزيمة الفرنسية (1939-1940) » : 1939 est le début de la guerre → « اندلاع الحرب وهزيمة فرنسا (1939-1940) ».
15. **Notion 8, front national** (p. 145) : la teneur du بيان vient d'une note du manuel, pas de Ben Slimane → nouvelle phrase : « ويوضّح الكتاب أنّه ينصّ خاصّة على منح تونس الحكم الذاتي. » Ajouter aussi : « ومثّل صالح بن يوسف الحزب الجديد فيها. »
16. **quiz Q4** : seule la clé parle d'une cérémonie du palais, alors que l'énoncé dit « مراسم القصر ». Énoncé : « أيّ إجراء للمنصف باي أزال حاجزا رمزيا بينه وبين الناس؟ » Clé et options inchangées.

## Erreurs de la fiche (parts/H08.md)

Aucune erreur sur les données reprises. Toutes les anomalies listées se confirment à l'image, et le chapitre les évite : date du discours de Bourguiba, ration de pain, huile, « 1944 » de la frise pour le Front, lieu de la rencontre Pétain-Hitler, « تدويل ».

## Règles 1 à 35

| Règle | État |
|---|---|
| 1. Plan du manuel | respectée |
| 2. Termes du manuel | MINOR 1, 5, 13, 14 |
| 3. Aide de méthode signée | respectée |
| 4. Causes établies | respectée |
| 5. Tout fait testé enseigné | respectée |
| 6. Pas de vocabulaire du patron | respectée |
| 7. Piège ou exemple non rejoué | M1 d ; 01-pratique Q4 reprend le piège de la notion 7, une seule fois : admis |
| 8. Périmètre des chiffres, 60 lignes | M2 ; longueur respectée (notion 5 : 60 lignes, à surveiller avec MINOR 2) |
| 9. Défi honnête | M1, MINOR 12 |
| 10. Même contenu deux fois au plus | respectée |
| 11. Schéma fidèle | MINOR 14 |
| 12. Pas d'options synonymes | respectée |
| 13. Clé la plus longue 10-15 % | respectée (4/30, 13 %) |
| 14. Pas de faux document | respectée |
| 15. Notions exigées définies | respectée |
| 16. Distracteurs non éliminables | M1 b, e ; M2 ; MINOR 10, 16 |
| 17. Classement du manuel | respectée (صالح فرحات : vieux Destour) |
| 18. Pourcentages | respectée |
| 19. Clé = sujet exact | MINOR 13 |
| 20. Documents exigés | M3 |
| 21. Série entière | respectée ; huile écartée avec sa raison |
| 22. Énoncé sans la clé | M1 a |
| 23. Ordre mois par mois | respectée |
| 24. Cause antérieure à l'effet | respectée |
| 25. Consignes servies | M3, MINOR 6 |
| 26. Titre d'exemple vrai | respectée |
| 27. Formes variées | MINOR 11 |
| 28. Programme point par point | respectée : 16 points, ordre et texte conformes |
| 29. Citation non tronquée | respectée |
| 30. Qualificatif attribué | MINOR 4, 15 |
| 31. Années utiles | respectée (à garder pour M3 a : 1940 et 1941) |
| 32. Figure commentée | respectée ; MINOR 14 |
| 33. Distracteur vrai non enseigné | respectée |
| 34. Grandeurs de même nature | respectée |
| 35. Rapprochement signé, avec l'écart | respectée |

## Données contrôlées à l'image

- P. 140 : 7 dates de la carte ; 1300, 120, 16800, 500, 80 %, 530, 1520, 15 %, 180 ; citation de Mast. P. 141 : 5 lignes de prix ; citation de Qelibi.
- P. 142-143 : 2 février et 23 avril 1940 ; 19 juin 1942 ; 1881-1948 ; les 16 points ; lettre du 12 novembre 1942 et ses quatre destinataires ; enquêtes selon Qelibi.
- P. 144-145 : 4 bureaux politiques, 11 noms, 4 dates ; mars 1943 ; Ben Slimane ; de Montety (1946) ; 22 février 1945 ; cortège du 8 mai 1945.
- P. 146-149 : 8 novembre 1942, 12 et 13 mai 1943, 120000, 40000, 10000, automne 1943, août 1942, janvier 1943, décembre 1942, 1943 et 1944 (Zitouna), 1er et 10 septembre 1948 ; p. 139 : 11 janvier 1943.

## Forme

Clé la plus longue 4/30 (02-boss Q6, 03-revision Q5, 04-defi Q2 et Q3) ; après les remplacements, toujours 4/30, longueurs mesurées par script. Lettres de clé inchangées partout.
