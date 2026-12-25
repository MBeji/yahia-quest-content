# Audit — arabe-bac, missions d'examen des ch. 05, 06, 07

Sujets : contrôle 2019, contrôle 2015, contrôle 2011. Auditeur indépendant, 2026-12-25. Issue : 20 points corrigés, contre-vérifiés ; 2 mineurs restants appliqués avec le texte exact de l'auditeur → PASSE.

# Audit de 3 missions d'examen (arabe-bac) : les 3 sont À CORRIGER

| Mission | Verdict | Questions résolues | Divergences de clé | BLOQUANT | MINEUR |
|---|---|---|---|---|---|
| 05 · 2019 contrôle | À CORRIGER | 7 | 0 | 1 | 6 |
| 06 · 2015 contrôle | À CORRIGER | 7 | 0 | 1 | 6 |
| 07 · 2011 contrôle | À CORRIGER | 7 | 0 | 1 | 5 |

**Ce que j'ai contrôlé**
- **Citations** : toutes comparées par script aux transcriptions, lettres et tashkeel. Aucun écart dans les énoncés. Un seul écart, dans une explication (07 Q4).
- **Images** : la page du texte a été lue pour les trois sujets. Pour les questions, j'ai lu 2011 p. 2, 2019 p. 2 et 2015 p. 3. Je n'ai pas ouvert 2019 p. 3-4 ni 2015 p. 2 et 4 : pour ces questions, je me fie à la transcription.
- **`lot-lint`** : 0 point. Titres, sessions et ligne `sources[]` exacts. Aucun avis personnel déguisé en QCM.
- **Doublons** : aucun doublon net avec les quiz et exercices 01-04, d'après leurs énoncés (tronqués). Les trois textes ne servent dans aucun autre fichier d'arabe-bac.
- **Mes remplacements** : citations contrôlées par script, longueurs d'options recomptées. Je n'ai modifié aucun fichier du dépôt et je n'ai pas relancé les gates.

---

## 05 · `05-examen-2019-controle-adab-wazifa.json`

**Q7 · BLOQUANT : une option invoque un contenu absent de l'énoncé.** L'option a parle de « الأمّيّةَ والتّسليةَ », que l'énoncé ne cite pas. La coupure « فالأدبُ (...) هو تواصلٌ » retire aussi la moitié de « ليس… بلْ ». L'option d ajoute « وآليًّا », absent lui aussi.
- Option a :
  `يُقالُ إنّ الأديبَ معزول، والكاتبُ يوافقُ على ذلك لأنّ الواقعَ يدعو إلى اليأس، فيخلصُ إلى أنّ الأدبَ فقدَ كلَّ وظيفة`
- Option d :
  `يُقالُ إنّ الأديبَ معزول، لكنّ الأملَ أرجح: فالأدبُ يغيّرُ المجتمعَ تغييرًا مباشرًا، فوظيفتُه مضمونة`
- Énoncé : remplacer `«فالأدبُ (...) هو تواصلٌ بين وَعْيَيْنِ»` par
  `«فالأدبُ ليس كالحُلْمِ نشاطا فرديًّا، بلْ هو تواصلٌ بين وَعْيَيْنِ»`
- Explication : remplacer `ومَن قالَ بالأثرِ المباشرِ الآليِّ` par `ومَن قالَ بالأثرِ المباشرِ`
- Option b : retirer le `misconceptionTag`. Elle cumule deux erreurs (ordre inversé et thèse réfutée prêtée à l'auteur).

**Q2 · MINEUR : mot commun entre les colonnes.** « كلِّها » (r1) renvoie à « كُلِّه » (l3), et « ويختمُ » donne la réponse. « عليه » (r3) n'a son référent que dans r2. L'explication évoque « أخواتِها », non cités.
- r1 : `النّتيجةُ الّتي يصلُ إليها الكاتب`
- r3 : `ردٌّ على الرّأيِ الشّائعِ ودفاعٌ عن غيرِه`
- Énoncé : remplacer `، ويختمُ: «نخلص` par `، ثمّ: «نخلص`
- Explication : remplacer `فيبدأُ الردُّ مع «أظنّ» وأخواتِها` par `فيبدأُ الردُّ مع «أظنّ»`

**Q1 · MINEUR : l'explication cite « المشاركةِ في القرار », absent de l'énoncé.**
- Remplacer `الفاعليّةُ في سياقِ السّلطةِ والمشاركةِ في القرارِ قدرةٌ على التّأثير` par `الفاعليّةُ وقد قُرنتْ بالسّلطةِ قدرةٌ على التّأثير`

**Q3 · MINEUR : la clé est nettement l'option la plus courte** (61 signes contre 67 à 79). Longueurs après correction : 66, 73, **67**, 72.
- a : `شاهدُ سلطةٍ علميّة، يبرزُ ظرفًا تشتدُّ فيه الحاجةُ إلى دورِ الأديب`
- b : `واقعةٌ مدعومةٌ برقم، تثبتُ أنّ الأديبَ لا أثرَ له ما دام كثيرون لا يقرؤون`
- c (clé) : `واقعةٌ مدعومةٌ برقم، تبرزُ ظرفًا تشتدُّ فيه الحاجةُ إلى دورِ الأديب`
- d : `شاهدُ سلطةٍ علميّة، يثبتُ أنّ الأديبَ لا أثرَ له ما دام كثيرون لا يقرؤون`

**Q4 · MINEUR : l'explication invoque « وعيِ القارئ », coupé de l'énoncé.** Elle écarte aussi l'option c par une simple absence, alors que l'énoncé la réfute.
- Remplacer `فيصلُ بين وعيِ الأديبِ ووعيِ القارئ، و«بلْ» تثبتُ ذلك` par `فيصلُ بين وعيين، و«بلْ» تثبتُ ذلك`
- Remplacer `والإغناءُ عن الواقعِ لا يقولُه المقطع` par `وتشبيهُ الأدبِ بالأحلامِ في الإغناءِ عن الواقعِ يثبتُ شبهًا ينفيه المقطع`

**Q5 · MINEUR : difficulté malhonnête.** L'énoncé livre les mots déjà triés en deux citations. C'est un repérage d1, étiqueté d2.
- Énoncé :
  `يعرضُ الخرّاط للأديبِ صورةً موجودةً قاتمة، وصورةً منشودةً يدافعُ عنها. ومن عباراتِه: «معزولٌ عن المجتمعِ»، «وظيفةٍ فعّالةٍ ومؤثّرةٍ»، «لا فاعليّةَ له ولا سلطةَ»، «تواصلٍ جماعيٍّ» (إدوارد الخرّاط، وظيفة الأدب والرواية اليوم). اختر المفرداتِ الدّالّةَ على الصّورةِ المنشودة.`
- Explication :
  `«فعّالة» و«مؤثّرة» و«تواصل» تصفُ أديبًا يفعلُ في مجتمعِه ويتّصلُ به. أمّا «معزول» و«لا سلطة» فمن الصّورةِ الموجودة، وفيها يبدو الأديبُ خارجَ الحياةِ العامّةِ عاجزًا عن التّأثير.`
- `difficulty` : `1`, et placer la question en 3ᵉ position (rampe 1,1,1,2,2,3,3).

**Q6 · MINEUR : construction fautive, « المشاركة » non citée, mot rare non glosé.**
- Énoncé :
  `يعرضُ الخرّاط قولَ مَن يرى أنّ الأديبَ «معزولٌ عن المجتمعِ» لا فاعليّةَ له، ثمّ يقولُ: «أظنّ أنّ استقراءَ الواقعِ ينتهي بنا إلى تغليبِ الأملِ على اليأسِ. ولكنّ هذا يتوقّفُ على عواملَ كثيرةٍ جدّا»، ثمّ: «فالأديبُ العربيُّ الأصيلُ يستطيعُ أنْ يقومَ بوظيفةٍ فعّالةٍ ومؤثّرةٍ في المجتمعِ» (إدوارد الخرّاط، وظيفة الأدب والرواية اليوم) (استقراءُ الواقع: تتبّعُ وقائعِه لاستخلاصِ حكم). ما النّتيجةُ الحجاجيّةُ للتّقابلِ بين صورةِ الأديبِ المعزولِ وصورةِ الأديبِ الفاعل؟`
- Fin de l'explication : remplacer `فيناقضُ المشاركةَ الّتي يربطُ بها الكاتبُ دورَ الأديب` par `فيناقضُ قولَه «مؤثّرةٍ في المجتمعِ»`

---

## 06 · `05-examen-2015-controle-fadl-shir.json`

**Q6 · BLOQUANT : l'option a est défendable.** « ليس شيء أسْيَرَ من… » nie seulement qu'une chose dépasse la poésie, pas qu'elle l'égale. Le texte ajoute lui-même « وهو في ذلك نظير الأمثال ». L'explication concède d'ailleurs que « المساواةُ لا تكفي ».
- Option a : `التّفضيل، ويفيدُ أنّ المذكورَ دون غيرِه سبقًا وانتشارًا`
- Énoncé : insérer avant `ما الأسلوبُ البارزُ` la glose `(أسْيَر: من السّيرِ أي الانتشار، نادر: بديعٌ قليلُ النّظير)`
- Explication :
  `«أسْيَرَ» و«أسبقُ» على وزنِ «أفعل» للتّفضيل، ونفيُ أن يكونَ شيءٌ أسبقَ من المذكورِ يضعُه في أعلى المرتبة. ومَن جعلَ المذكورَ دون غيرِه أغفلَ النّفيَ فقلبَ المعنى. أمّا التّعجّبُ فصيغتُه «ما أفعلَه» و«أفعِلْ به»، ولا أثرَ لها هنا.`

**Q7 · MINEUR (à faire quand même) : d3 malhonnête.** La clé recopie « صنعةً » et « اللفظ » de l'énoncé. L'option c s'appuie sur « العطايا », non cités ici. C'est la seule question d3 : sans correction, le mode boss 120/30 ne tient pas.
- Énoncé, fin : remplacer `أيُّ تعليلٍ لحاجةِ المتأدّبِ إلى الشّعرِ يستقيمُ مع حجاجِ النّصّ؟` par
  `(ماسّة: شديدة، فاقتُه: حاجتُه، روايتُه: حفظُه ونقلُه). أيُّ تعليلٍ لحاجةِ المتأدّبِ إلى الشّعرِ يستقيمُ مع هذين القولين؟`
- b (clé) : `لأنّه أرقى نماذجِ اللّغة، فمنه يتزوّدُ المشتغلُ بعلومِها`
- c : `لأنّ صنعتَه أفضلُ الصّنعات، فعلى كلِّ كاتبٍ أن يصيرَ شاعرًا`
- Explication :
  `المشتغلُ بلغةِ العربِ يطلبُ أجودَ نماذجِها، والكاتبُ يجعلُ الشّعرَ أقواها لفظًا وأفضلَها صنعة، فالحاجةُ إليه حاجةُ متعلّمٍ إلى مثالٍ رفيع. ومَن أوجبَ على كلِّ كاتبٍ أن يصيرَ شاعرًا خلطَ بين النّظمِ والرّواية، والقولُ يذكرُ «روايته» لا نظمَه. أمّا الصّدقُ في الأخبارِ فلا يذكرُه القولان. والحاجةُ إلى الشّعرِ لا تعني الاستغناءَ عن العلوم، فالكاتبُ يعدُّ النّاظرَ فيها محتاجًا إليه.`

**Q5 · MINEUR : citation tronquée sans marque.** « فمن مراتب الشعر… من الكلام » s'arrête avant son sujet, « النظمُ ».
- Remplacer la première citation par
  `«فمن مراتب الشعر العالية التي لا يلحقه فيها شيء من الكلام النظمُ الذي به زِنَةُ الألفاظ وتمام حُسْنِها»`

**Q4 · MINEUR : l3 cite la condition sans ce qu'elle conditionne, « هيبة » ajoute au texte, et l'explication évoque « المجلسِ الحافل », non cité.**
- l3 et énoncé : remplacer `«إذا قام به مُنشد على رؤوس الأشهاد»` par
  `«ليس شيء يقوم مقامه (...) إذا قام به مُنشد على رؤوس الأشهاد»`
- Énoncé : après `(والضّمير في «صنعتها» للألحان)`, ajouter `(الأشهاد: الحاضرون)`
- r1 : `قوّةُ وقعِه في المحافل`
- Explication : remplacer `والمنشدُ أمام الأشهادِ صورةُ المجلسِ الحافل` par `والإنشادُ أمام الأشهادِ مقامٌ لا يسدُّ فيه غيرُه مسدَّه`

**Q2 · MINEUR : l'énoncé ne nomme jamais la poésie, d'où des pronoms sans référent.** L'explication emploie aussi « مَن » pour un non-humain.
- Énoncé, début : `يقولُ العسكريّ عن الشّعر (أبو هلال العسكريّ، كتاب الصناعتين: الكتابة والشعر): …` (suite inchangée)
- Explication : remplacer `ونظيرُ الأمثالِ مَن يشابهُها` par `ونظيرُ الأمثالِ ما يشابهُها`

**Q3 · MINEUR : l'explication réfute l'option c par « غرضَ النّصِّ », hors de l'énoncé.**
- Remplacer `والحكمُ بأنّ الشّعرَ كلَّه لا يستحقُّ المفاضلةَ يخالفُ غرضَ النّصِّ الّذي يقدّمُ الشّعر` par
  `والجوابُ لا يصفُ الشّعرَ كلَّه بالكذبِ ولا يُسقطُ منزلتَه، بل يعيّنُ ما يُطلبُ من صاحبِه`

**Q1 · MINEUR : « نادرة » est inexact** pour une réplique de philosophe, et le mot revient dans un autre sens en Q6.
- r3 : `تمهيدٌ بخبرٍ قصيرٍ قبلَ الشّروعِ في الحجج`
- Explication : remplacer `النّادرةُ الافتتاحيّةُ تمهّدُ` par `الخبرُ الافتتاحيُّ يمهّدُ`

---

## 07 · `05-examen-2011-controle-ghina-umran.json`

**Q6 · BLOQUANT : l'énoncé se contredit.** Il présente les cinq citations comme des « ثنائيّاتٍ متقابلة », puis demande lesquelles s'opposent. Pris à la lettre, il rend les cinq options justes.
- Énoncé :
  `في نصّ ابن خلدون (ابن خلدون، المقدّمة) أزواجٌ من الألفاظ، منها المتقابلُ ومنها المتقاربُ أو المقترن: «حَدَّ الضَّرُورِيِّ إلَى الكمَالِيِّ»، «المعَاشِ والمنْزِلِ»، «في بدَاوتِهِمْ (...) جَاءَهُمْ التَّرَفُ»، «نَضَارَةِ العَيْشِ ورِقَّةِ الحَاشِيَةِ»، «وظيفَةَ الفَرَاغِ والفَرحِ» (رقّةُ الحاشية: لطفُ العيشِ والطّباع). اختر ما يقومُ على التّقابل.`

**Q7 · MINEUR (à faire quand même) : d3 malhonnête.** L'énoncé cite « أوَّلُ مَا ينْقَطِعُ », qui est la réponse. La clé est aussi la plus courte (58 contre 65 à 72). C'est la seule d3 de la mission. Le remplacement oblige à inférer à partir du principe. Longueurs après correction : 69, 65, 72, **67**.
- Énoncé :
  `يقولُ ابن خلدون (ابن خلدون، المقدّمة) عن صناعةِ الغناء: «هذه الصِّنَاعَةَ لا يستَدْعِيهَا إلاّ منْ فَرَغَ من جَميعِ حَاجَاتِهِ الضَّرُورِيَّةِ»، ويقول: «وهَذهِ الصِّناعَةُ آخِرُ ما يَحْصُلُ فِي العُمْرَانِ من الصَّنائِعِ لأنَّهَا كمَاليَّةٌ» (العمران: الاجتماعُ البشريّ). مدينةٌ مترفةٌ ازدهرتْ فيها صناعةُ الغناء، ثمّ اضطربتْ أحوالُها حتّى عسرَ على أهلِها القوت (وضعيّةٌ للتّمرين). ما الّذي يُنتظرُ على منطقِ الكاتب؟`
- d (clé) : `تتراجعُ قبل سواها، لأنّها زيادةٌ يستغني عنها مَن شغلَه تحصيلُ القوت`
- Explication :
  `لا يطلبُ هذه الصّناعةَ إلّا مَن فرغَ من ضروراتِه، فإذا عسرَ القوتُ فقدتْ طالبيها قبل الصّنائعِ الّتي يقومُ بها المعاش. وبذلك يصرّحُ ابن خلدون في ختامِ نصِّه: «أوَّلُ مَا ينْقَطِعُ منَ العُمْرَانِ عنْدَ اختْلاَلِهِ». فالقولُ ببقائِها أو بازدهارِها في الشّدّةِ يُهملُ شرطَ الفراغِ من الضّرورات، وعدُّها من الضّروراتِ يناقضُ وصفَها بالكماليّة.`

**Q3 · MINEUR : distracteurs éliminés à vue, fuite et étiquette inexacte.** Les trois distracteurs sont littéraires alors que la question porte sur le caractère scientifique. L'énoncé donne « التَّلاحِينِ » et « النَّغَمَاتِ » comme mots du chant : ce sont deux des trois clés de Q2. L'étiquette `arabe.tafsir.infi3ali` (cause impressionniste) ne nomme pas l'erreur de l'option a.
- Énoncé :
  `في نصّ ابن خلدون (ابن خلدون، المقدّمة) مفرداتٌ من معجمِ الغناء، مثلُ: «الأَصْواتَ»، و«التَّرنُّمَ»، و«العِيدَانِ»، و«الطَّنَابِيرِ»، و«المزَامِيرِ». ما دورُ هذا المعجمِ في إكسابِ النّصِّ طابعَه العلميّ؟`
- a, sans étiquette : `يُثبتُ بكثرةِ ألفاظِه أنّ الكاتبَ يمارسُ العزفَ والتّلحين`
- b : `يُغني القارئَ عن التّعليل، لأنّ تسميةَ الشّيءِ تكفي وحدَها لتفسيرِه`
- c (clé) : inchangée
- d : `يجعلُ أحكامَ الكاتبِ قوانينَ ثابتةً لا تحتملُ النّقاش`
- Explication :
  `هذه ألفاظٌ من مجالِ الغناءِ تعيّنُ موضوعَ الشّرحِ وأجزاءَه بدقّة، وهي سمةٌ من سماتِ الخطابِ العلميّ. ومعرفةُ الألفاظِ لا تدلُّ على أنّ صاحبَها عازف. والتّسميةُ تعيّنُ الشّيءَ ولا تفسّرُ سببَه، فيبقى التّعليلُ لازمًا. ودقّةُ اللّفظِ لا تجعلُ الحكمَ قانونًا ثابتًا، فالأحكامُ تُناقَشُ بأدلّتِها.`

**Q1 · MINEUR : la coupure de l1 retire la condition (« إذا توفَّرَ… ») que r3 demande de reconnaître.** « أمّتين » (r1) n'est pas prouvé par l'énoncé, et l'explication désigne les extraits par leur rang.
- l1 garde son texte. Dans l'énoncé, remplacer `«اعْلَمْ أنّ الغنَاءَ يحْدُثُ في العُمْرَان»` par
  `«اعْلَمْ أنّ الغنَاءَ يحْدُثُ في العُمْرَان إذا توفَّرَ وتجَاوَزَ حَدَّ الضَّرُورِيِّ إلَى الكمَالِيِّ» (العمران: الاجتماعُ البشريّ)`
- r1 : `تتبّعٌ تاريخيٌّ لأحوالِه عند الأمم`
- Explication :
  `«اعْلَمْ أنّ الغنَاءَ» تفتحُ القاعدة: لا يظهرُ الغناءُ إلّا إذا جاوزَ العمرانُ الضّروريّ. و«وكَان في سُلطَانِ العَجَمِ» تنقلُنا إلى التّاريخِ وأحوالِ الأمم. و«وهَذهِ الصِّناعَةُ آخِرُ» تستنتجُ موقعَ هذه الصّناعةِ من العمران.`

**Q5 · MINEUR : l'option e est éliminable par « دائمًا », et son contenu n'est ni cité ni réfuté par le passage.** Le remplacement vise la confusion que le sujet demande d'éviter, entre الغناء et صناعة الغناء.
- e : `أخذَه العربُ عن مغنّي الفرسِ والرّوم`
- Explication, fin : remplacer `والعيدانُ والمزاميرُ ليست في وصفِ هذا الغناءِ البسيط` par
  `والقولُ بأخذِه عن الفرسِ والرّومِ يخلطُ بينه وبين صناعةِ الغناءِ الّتي جاءت بعدَه، فهذا البسيطُ تهتدي إليه الطّباعُ بنفسِها`

**Q4 · MINEUR : vocalisation de la citation dans l'explication.**
- Remplacer `«لأنّهم»` par `«لأنَّهُم»`

---

**Après application**
- Les trois BLOQUANTS suffisent à lever les fautes de fond.
- 06 Q7 et 07 Q7 conditionnent le mode boss (d3). Si vous ne les appliquez pas, passez ces deux missions en practice 75/15 (d2).
- À relancer : `content:check`, `content:qa:strict` et `lot-lint`.

Mes scripts de contrôle : `/tmp/claude-0/s/651986644415/scratchpad/mAcit.py` et `/tmp/claude-0/s/651986644415/scratchpad/mAfix.py`.
## Contre-vérification

# Contre-audit des 3 missions : 06 PASSE ; 05 et 07 À CORRIGER (1 MINEUR chacune, aucun BLOQUANT)

| Mission | Verdict | Questions re-résolues | Divergences | Reste |
|---|---|---|---|---|
| 05 · 2019 contrôle | À CORRIGER | 7 | 0 | 1 MINEUR |
| 06 · 2015 contrôle | **PASSE** | 7 | 0 | rien |
| 07 · 2011 contrôle | À CORRIGER | 7 | 0 | 1 MINEUR, venu de mon propre texte |

**Contrôles sur les fichiers actuels**
- **Corrections** : mes trois BLOQUANTS et mes MINEURS sont bien levés dans les fichiers.
- **Citations** : comparées de nouveau par script, aucun écart réel. Les signalements restants sont des noms de schèmes (« أفعل »), des couples repris sans voyelles dans une explication, et un numéro de ligne inséré dans la transcription.
- **Rampes** : 1,1,1,2,2,3,3 pour la 05 ; 1,1,2,2,2,2,3 pour la 06 et la 07. Les d3 sont honnêtes, le mode boss tient.
- **Options adaptées par l'auteur** : 05 Q4 a et b (devenue Q5), 06 Q6 c et 07 Q7 a sont bonnes. Aucune clé n'est la plus longue ni la plus courte. La clé de 05 Q7 garde un défaut, ci-dessous.
- **Pages restantes** : 2019 p. 3-4 et 2015 p. 2 et 4 lues, conformes à la transcription. Toutes les pages des trois sujets sont maintenant vues.
- **Gates** : `content:check` passe, `content:qa:strict` donne 0 erreur et rien sur les chapitres 05 à 07, `lot-lint` 0 point. Je n'ai pas lancé `content:figures:check` ni `content:tranche`.

## 05, Q7 · MINEUR : « القارئ » absent de l'énoncé
La clé dit « وتواصلٌ مع القارئ » et l'option b « لا سبيلَ له إلى القارئ ». L'énoncé ne cite que « تواصلٌ بين وَعْيَيْنِ ». Je l'avais manqué au premier passage. La clé reste la seule juste.
- c (clé) :
  `يُقالُ إنّ الأديبَ معزول، لكنّ الأملَ أرجح: فللأدبِ أثرٌ في القيمِ وتواصلٌ يتجاوزُ الفرد، ووظيفتُه لذلك باقية`
- b :
  `يبدأُ الكاتبُ بأنّ للأدبِ وظيفة، ثمّ يعرضُ مَن يشكُّ فيها، ويخلصُ إلى أنّ الأديبَ معزولٌ لا سبيلَ له إلى غيرِه`

La clé reste plus courte que a et b, et plus longue que d.

## 07, Q7 · MINEUR : ma coupure retire « لأَنَّ »
La citation commence par « هذه الصِّنَاعَةَ », à l'accusatif, sans la particule qui le commande.
- Remplacer `عن صناعةِ الغناء: «هذه الصِّنَاعَةَ لا يستَدْعِيهَا` par
  `معلّلًا ارتباطَ صناعةِ الغناءِ بالكماليّ: «لأَنَّ هذه الصِّنَاعَةَ لا يستَدْعِيهَا`

Le reste de l'énoncé, les options et l'explication ne changent pas.

Une fois ces deux textes appliqués tels quels, 05 et 07 passent sans nouvel audit. Je n'ai modifié aucun fichier du dépôt.