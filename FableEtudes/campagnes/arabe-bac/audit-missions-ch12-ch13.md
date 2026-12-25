# Audit — missions d'examen des chapitres 12 et 13 (2015p, 2016c, 2010c, 2012p)

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 4 bloquants et les mineurs de 10 questions corrigés ; la contre-vérification a laissé 3 mineurs, appliqués avec le texte exact de l'auditeur → les quatre PASSENT.

# Audit de 4 missions d'examen (ch12 et ch13) : les 4 sont À CORRIGER, aucune clé fausse

| Mission | Verdict | Questions résolues | Divergences | BLOQUANT | Questions avec MINEUR |
|---|---|---|---|---|---|
| ch12/05 · 2015 principale | À CORRIGER | 5 | 0 | 0 | 3 (Q3, Q4, Q5) |
| ch12/06 · 2016 contrôle | À CORRIGER | 7 | 0 | 1 (Q6) | 4 (Q2, Q3, Q4, Q7) |
| ch13/05 · 2010 contrôle | À CORRIGER | 5 | 0 | 1 (Q5) | 2 (Q2, Q4) |
| ch13/06 · 2012 principale | À CORRIGER | 7 | 0 | 2 (Q4, Q7) | 1 (Q5) |

**Contrôles faits**
- **Résolution à l'aveugle** : 23 questions sur 24. J'avais vu la clé de 2012 Q7 avant de la résoudre ; je l'ai rejugée sur le texte.
- **Images** : les 12 pages des quatre sujets ont été ouvertes. Titres, sessions, auteurs et ouvrages sont exacts.
- **Citations** : comparées par script aux transcriptions, tashkeel compris. Aucun écart de lettres. Seules différences : des mots isolés repris dans une explication (« لا مناص », « تنغّص »).
- **Étiquettes** : toutes justes.
- **Doublons** : aucun doublon net, d'après les énoncés du quiz et des exercices 01-04. 2015 Q4 est proche de ch12/04 Q3 : même تقرير sur l'apport arabe, mais autre texte, et la question est officielle. Je la garde.
- **Mes remplacements** : appliqués à une copie hors dépôt. Chaque ancien texte y est unique, les citations sont conformes, et `lot-lint` est à 0 point.
- **Non fait** : `content:check`, `content:qa` et rendu Chromium. Rien n'est modifié dans le dépôt.

**Pour appliquer** : `/tmp/claude-0/s/651986644415/scratchpad/audM4fix.py` contient tous les remplacements ci-dessous dans la liste `F`. Il écrit en chemin relatif dans `arabe-bac/` : **ne le lance pas depuis `content/`**, il y modifierait le dépôt. Résultat à comparer : `/tmp/claude-0/s/651986644415/scratchpad/audM4/arabe-bac/`. N'en recopie que les quatre missions : les autres fichiers du ch13 y sont un instantané pris pendant leur correction.

## Les doutes de l'auteur
1. **2015 Q4 : clé « تقرير » validée.** Ni « تعجيز » ni « نفي » ne figure dans les options, et le tableau du § 4 définit le تقرير comme « حملُ المخاطَبِ على الإقرار ». Il faut seulement que l'explication dise que la réponse attendue, « non », vaut aveu.
2. **2016 Q3 et Q4 :**
   - « نفي + إلّا » est la définition même du الحصر (ch07). La question officielle est un repérage : que seules les clés portent « إلاّ » est donc légitime en d1.
   - La seule autre phrase à « إلاّ » du texte (« وَلَمْ يَخْطُرْ لأحَدٍ مِنْهُمْ إلاَّ نَادِرًا ») serait un piège litigieux.
   - Je remplace plutôt le distracteur le plus faible par une négation sans « إلاّ ».
   - Q4 recite ces phrases après Q3 : sans gravité. La vraie fuite va de l'explication de Q3 vers la clé de Q4 ; elle est corrigée.
3. **2012 :**
   - « تهديدا » en Q2 puis en Q4 : ce n'est pas une fuite, la valeur négative du mot est évidente sans Q2. Je le garde.
   - Q7 : les trois clés sont les bonnes, mais l'énoncé ne prouve pas que b et d sont exclus (voir Q7).
4. **2010 Q5 : « مرآةُ الذّات » compte bien comme argument.** Le texte l'introduit par « ذلك لأنّ », pour justifier « لا مجالَ لوعي كامل بالهُويّةِ دون تكامل وتعاطٍ مع الآخر ». L'énoncé omet cette phrase ; il faut la citer.

---

## ch12/05 · 2015 principale

**Q3 · MINEUR : « حتّى يصيرَ مفهومًا عندَها » réduit le تمثّل/الهضم à une compréhension.**
- d : `استيعابُ المأخوذِ وهضمُه على مهل`

**Q4 · MINEUR : deux fautes de construction**, « أنّك » après deux-points et « من وجودِ «بعضا من ذاتك» », plus l'explication à compléter.
- Énoncé : remplacer `يخاطبُ شبيل قارئَه: «أنّك واجد` par `يبيّنُ شبيل لقارئِه «أنّك واجد`
- Explication : `الكاتبُ لا يجهلُ الجواب، وهو ينتظرُ من القارئِ أن يقول: لا، ليس ذلك بإمكاني. وهذا النّفيُ هو نفسُه الإقرارُ المطلوبُ بأنّ في منجزاتِ اليومِ وجهًا ممّا أنتجتْه حضارتُه. وليس سؤالًا عن معلومة، ولا حطًّا من الحاسوبِ والقمرِ الصناعيّ، ولا مجرّدَ دهشة، لأنّه مسوقٌ لإلزامِ القارئ.`

**Q5 · MINEUR (à faire) : distracteurs trop faibles pour la seule d3 du boss.** a est absurde ; b est la seule option à ouvrir autrement.
- a (étiquette gardée) : `بالأخذِ والإضافةِ تقدّمتِ الإنسانيّة؛ ولبُّ الكلامِ فضلُ ما اكتشفَه القدماءُ على علومِ اليوم، كعلمِ الاستنساخِ في عصرِنا`
- b : `بالأخذِ والإضافةِ تقدّمتِ الإنسانيّة؛ ثمّ تستقلُّ كلُّ أمّةٍ بحضارةٍ تخصُّها ولا يشاركُها فيها غيرُها`
- Explication : `التّلخيصُ الأمينُ يجمعُ طريقَ التّقدّمِ وكونيّةَ الحضارةِ وإسهامَ كلِّ طرفٍ «مهما صغر». وجعلُ فضلِ الاكتشافاتِ القديمةِ لبَّ الكلامِ يرفعُ مثالًا إلى منزلةِ الفكرةِ العامّة، واستقلالُ كلِّ أمّةٍ بحضارتِها ينقضُه قولُه «كونيّة أو لا تكون»، وحصرُ الشّعوبِ الصغيرةِ في الاستهلاكِ يقلبُ معنى «مهما صغر».`

**Q1 et Q2 : RAS.**

---

## ch12/06 · 2016 contrôle

**Q6 · BLOQUANT : l'énoncé fait dire au texte autre chose.** « إنّ ذلك «يُسْهِمُ» » rattache l'effet aux trois conditions. Dans le texte, « مِمَّا يُسْهِمُ » suit l'ouverture des portes du choix et le rejet de ce qui ferme la pensée. En outre, la clé est la plus courte.
- Énoncé : remplacer `بعدَ أن تذكرَ ماجدة حمّود الثّقةَ بالنّفسِ والوعيَ بالذّاتِ والاعتزازَ بالحضارةِ تقولُ إنّ ذلك «يُسْهِمُ` par `ترى ماجدة حمّود أنّ الثّقةَ بالنّفسِ والوعيَ بالذّاتِ والاعتزازَ بالحضارةِ شروطٌ تتيحُ لنا أن نفتحَ أبوابَ الاختيارِ على أسسٍ معرفيّةٍ وجماليّة، وأن نبتعدَ عمّا يُغلقُ الفكر، «مِمَّا يُسْهِمُ`
- b (clé) : `تجعلُ الذّاتَ تحاورُ مطمئنّةً، فتختارُ وتبدعُ دونَ أن تفقدَ تميّزَها`
- Explication : `الثّمرةُ المذكورةُ «أنَا» مبدعةٌ تصدُّ محاولةَ المسخ، أي تنفتحُ وتبقى هي. فالاستغناءُ عن الغيرِ يناقضُ فتحَ أبوابِ الاختيار، وقبولُ كلِّ وافدٍ دونَ تمييزٍ يناقضُ الاختيارَ على أسس، والغلبةُ على المحاورِ لا ذكرَ لها، فالمواجهةُ في النّصِّ دفاعٌ عن الخصوصيّةِ لا فرضٌ لها.`

**Q2 · MINEUR : « سَعَى » et « يَكُونُوا » n'ont pas de sujet identifiable.**
- Énoncé : remplacer `من نصِّ ماجدة حمّود: «وَكَيْ` par `من نصِّ ماجدة حمّود، وأوّلُه عن العرب: «وَكَيْ`
- Énoncé : remplacer `«سَعَى فِي الحُرُوبِ` par `«تَعَلَّمَ هَذَا الآخَرُ مِنَّا فِي المَاضِي، إذْ سَعَى فِي الحُرُوبِ`

**Q3 · MINEUR : trois défauts.** Le distracteur d est trop faible, le nom de l'autrice est répété, et l'explication prépare la clé de Q4.
- Énoncé entier : `(الحصر: قصرُ أمرٍ على أمرٍ آخر). هذه جملٌ من نصٍّ لماجدة حمّود (إشكاليّة الأنا والآخر (نماذج روائيّة عربيّة)). اختر كلَّ جملةٍ جاءَ فيها أسلوبُ الحصر.`
- a : remplacer `«مَعْرِفَةَ` par `«أنَّ مَعْرِفَةَ`
- d : `«لاَ يَخْشَوْنَ عَلَى أنْفُسِهِمْ لَفْحَةَ البَرْدِ أوْ ضَرَبَاتِ الصقِيعِ»`
- Explication : `يقومُ الحصرُ هنا على ركنينِ مجتمعَين: نفيٌ بـ«لَنْ» ثمّ «إلاَّ». أمّا الجملةُ المبدوءةُ بـ«إنَّ» فتؤكّدُ الحاجةَ إلى اللّقاءِ دونَ نفيٍ ولا «إلاَّ»، وأمّا «لاَ يَخْشَوْنَ» فنفيٌ لم تأتِ بعدَه «إلاَّ»، والنّفيُ وحدَه لا يكفي للحصر.`

**Q4 · MINEUR : « ذَلِكَ » et « لَنْ تَكُونَ » sans référent ; clé nettement la plus courte.**
- Énoncé : remplacer `«وَ لَنْ يَكُونَ ذَلِكَ إلاَّ بِالإبْدَاعِ»، «لَنْ تَكُونَ إلاَّ` par `«عَلَيْهِمْ أَنْ يَنْفَتِحُوا عَلَى الآخَرِ، وَيَتَمَثَّلُوا مَعَارِفَهُ دُون مَسْخِ هُوِيَّتِهِمْ، وَ لَنْ يَكُونَ ذَلِكَ إلاَّ بِالإبْدَاعِ»، «أنَّ مَعْرِفَةَ الذاتِ عَلَى حَقِيقَتِهَا لَنْ تَكُونَ إلاَّ`
- d (clé) : `التّشديدُ على أنّ السّبلَ المقترحةَ لازمةٌ لا يُغني عنها غيرُها`

**Q7 · MINEUR (à faire) : clé repérable et distracteurs faibles pour la seule d3.** Seule la clé parle à la première personne (« عنّا », « تُرينا », « غيرِنا »). b et d contredisent tout le passage.
- b : `إحداهما تجعلُ الأخذَ عن الآخرِ نافعًا، والأخرى تجعلُ القوّةَ سببًا في الاستغناءِ عن ثقافتِه`
- c (clé) : `إحداهما تُري الآخرَ متعلّمًا من العرب، والأخرى تُري العربَ آخذين عن سواهم، ولا ضررَ في الحالتين`
- d : `إحداهما تُري الآخرَ يتعلّمُ فلا تتضرّرُ هويّتُه، والأخرى تُري العربَ ينفتحون فيقعون في الغزوِ الثّقافيّ`
- Explication : `الحجّتانِ تنظرانِ إلى الأخذِ من جهتيه: متعلّمٌ من العربِ لم تتضرّرْ هويّتُه، وعربٌ أقوياءُ أخذوا عن غيرِهم دونَ خوف، فيصيرُ الانفتاحُ سلوكًا متبادلًا لا يهدّدُ صاحبَه. فالقولُ بأنّ العربَ لم يأخذوا عن أحدٍ ينقضُه فتحُ الثّغور، والقولُ بأنّ القوّةَ أغنتْهم عن ثقافةِ غيرِهم يعكسُ النّصّ: قوّتُهم هي الّتي جعلتْهم ينفتحون بلا خشية، والقولُ بوقوعِهم في الغزوِ الثّقافيِّ يخالفُ أنّ هذا الوصفَ لم يخطرْ لهم إلّا نادرًا.`

**Q1 et Q5 : RAS.**

---

## ch13/05 · 2010 contrôle

**Q5 · BLOQUANT : la clé e n'est pas prouvée comme argument d'ouverture**, la phrase qu'elle justifie manque. De plus, « فكما… » est coupé de sa seconde moitié « يُبْنَى ».
- Énoncé : remplacer `على الحسّ النقديِّ لمفهوم التّراث»، «الآخر هو` par `على الحسّ النقديِّ لمفهوم التّراث ونبذِ الجُمود والتّقليدِ يُبْنَى التّفتُّحُ أيضا على حسّ نقديّ ومناعةٍ ذاتيّة»، «لا مجالَ لوعي كامل بالهُويّةِ دون تكامل وتعاطٍ مع الآخر»، «الآخر هو`
- Explication : remplacer `ومعرفةُ الآخرِ تكشفُ خصوصيّتَنا.` par `والآخرُ مرآةٌ لا يكتملُ وعيُنا بهويّتِنا دونَ التّعاطي معه.`

**Q2 · MINEUR : même coupure de « فكما… » ; clé la plus courte.**
- Énoncé : remplacer `ونبذِ الجُمود»` par `ونبذِ الجُمود والتّقليدِ يُبْنَى التّفتُّحُ أيضا على حسّ نقديّ ومناعةٍ ذاتيّة»`
- b (clé) : `صلةُ الهويّةِ بالتّفتّحِ على الآخرِ وما يضعُه الكاتبُ له من حدود`

**Q4 · MINEUR : « هذا الإطار نفسِه » sans référent ; l'explication donne les clés a et e de Q5 et écarte b.**
- Énoncé : remplacer `تندرج في هذا الإطار نفسِه»` par `تندرج في هذا الإطار نفسِه من التفتُّح على الحضارات الأخرى»`
- Explication : `الأولى تقرُّ بما لا سبيلَ إلى إنكارِه وتجعلُه منطلقًا، والثّانيةُ تنقلُ الكلامَ ممّا تمَّ إلى جهودٍ قائمةٍ ومقبلة، و«لكنَّ» تستدركُ فتمنعُ استنتاجًا لا يريدُه الكاتب، و«وبناءً على ذلك» تعلنُ أنّ ما بعدَها حصيلةُ ما قبلَها.`

**Q1 et Q3 : RAS.**

---

## ch13/06 · 2012 principale

**Q4 · BLOQUANT : rien ne prouve que « استشراف » et « يسمو » sont exclus.** L'énoncé isole « واستشرافِ توقّعاته » : rien ne dit que c'est une tâche de l'artiste. « يسموَ بنفسه » n'a pas de sujet. L'explication (« المزاحمة… ») prépare aussi la clé de Q5.
- Énoncé : remplacer `«فهي تزاحمه»، «واستشرافِ توقّعاته»` par `«فهي تزاحمه في تَمْثِيلِ حقائق الواقع، وملاحظةِ دقائقه، ورصدِ تفاصيل أحداثه، ومتابعةِ متغيّراته، واستشرافِ توقّعاته»`
- Énoncé : remplacer `«في أن يسموَ بنفسه»، «لتُنغّصَ` par `وعن الفنّ: «ونجح –بشَقِّ الأنْفُسِ– في أن يسموَ بنفسه»، «وتأتى تكنولوجيا المعلومات لتُنغّصَ`
- Explication : `«تسلب» و«تزاحم» و«تهديد» و«تنغّص» تحملُ كلُّها معنى الأذى. أمّا «استشراف» فعملٌ من أعمالِ المبدعِ نفسِه، و«يسمو» يصفُ رفعةَ الفنّ.`

**Q7 · BLOQUANT : l'exclusion de b et d n'est pas prouvée, et ces deux options sont repérables.** L'énoncé ne dit pas que le « منتج جماعيّ » est l'effet de la technologie que l'auteur déplore, alors que l'explication l'invoque. De plus, « صار » ne figure que dans les deux distracteurs.
- Énoncé : remplacer `«جعلت العملَ الإبداعيّ مُنْتَجا جماعيّا»` par `«وتأتى تكنولوجيا المعلوماتِ لتطرحَ مقولةَ ”الفنّ هو هم“، بعد أن فَصَمَتْ عُرَى العلاقة التي دامت طويلا بين المبدع الفنّيّ وعمله، وبعد أن جعلت العملَ الإبداعيّ مُنْتَجا جماعيّا»`
- b : `لجمهورِ المتلقّينَ أن تكونَ له يدٌ في صنعِ العمل`
- d : `المنتَجُ الإبداعيُّ يُركَّبُ من إسهاماتِ أطرافٍ شتّى`
- Explication : remplacer `هو ما يشكوه الكاتبُ لا ما يثبتُ به نخبويّةَ الفنّ` par `أثرٌ ينسبُه الكاتبُ إلى تكنولوجيا المعلوماتِ الّتي قطعتْ صلةَ المبدعِ بعملِه، فلا يثبتُ به نخبويّةَ الفنّ`

**Q5 · MINEUR : « تنغّص » et « البرج العاجيّ » non glosés ; « هذا المقطع » désigne deux citations ; clé la plus courte.**
- Énoncé : remplacer `بتصرّف). ما ملامحُ أثرِها في الفنِّ من خلالِ هذا المقطع؟` par `بتصرّف). (تنغّص: تكدّر؛ البرج العاجيّ: عالمُ الفنّانِ المترفّعُ عن غيرِه). ما ملامحُ أثرِها في الفنِّ من خلالِ القولين؟`
- b (clé) : `منازعةُ المبدعِ دورَه وإنزالُ فنِّه من عليائِه إلى مرتبةِ المهنة`

**Q1, Q2, Q3 et Q6 : RAS.** La graphie « وتأتى » et l'absence d'espace dans « أنا“،وفي » sont celles du sujet imprimé.

---

**Après application** : relancer les gates du moteur sur les quatre fichiers. J'ai relu mes remplacements pour les secondes réponses, les longueurs de clé et les fuites ; un contre-audit par un autre regard reste utile sur les quatre BLOQUANTS et sur les distracteurs neufs (2015 Q5, 2016 Q7).
## Contre-vérification

# Contre-audit des 4 missions (ch12 et ch13) : aucun BLOQUANT restant, 3 MINEURS

| Mission | Verdict | Reste |
|---|---|---|
| ch12/05 · 2015 principale | **PASSE** | rien |
| ch12/06 · 2016 contrôle | **À CORRIGER** | 1 MINEUR (Q7) |
| ch13/05 · 2010 contrôle | **PASSE** | rien |
| ch13/06 · 2012 principale | **À CORRIGER** | 2 MINEURS (Q5, Q7) |

Les quatre fichiers actuels sont identiques, champ par champ, à ma copie corrigée. J'ai relu toutes les questions sauf les appariements, que je n'avais pas modifiés, plus 2010 Q4, dont je n'ai revérifié que la conformité à mon texte. Je ne vois aucune seconde réponse défendable parmi les clés. Les quatre bloquants sont levés. Les citations sont conformes, tashkeel compris, et `lot-lint` est à 0 point. Cette relecture porte sur mes propres textes : elle n'a pas la valeur d'un regard tiers.

**2015 Q5** : les distracteurs neufs tiennent. a prend un exemple pour l'idée centrale, b contredit « كونيّة أو لا تكون ». La clé n'est pas la plus longue.

## Ce qui reste

**2016 Q7, option c (clé) · MINEUR : la clé est repérable.** L'auteur a raison sur le défaut : c'est la seule option à troisième membre. En revanche, je refuse d'ajouter « فلا أخذَ في الحالتين » à a. L'option se contredirait, puisque si les Arabes sont « معلّمين », l'autre a bien appris d'eux. Mieux vaut ramener la clé à deux membres :
- c : `إحداهما تُري الآخرَ يأخذُ عن العربِ بلا ضرر، والأخرى تُري العربَ يأخذون عن سواهم بلا خوف`

L'explication actuelle convient sans changement. Longueurs : a 84, b 91, c 88, d 103.

**2012 Q7, option b · MINEUR : mon remplacement a trop raccourci les distracteurs.** b (48 signes) et d (52) sont devenus plus courts que les trois clés (56 à 77).
- b : `لجمهورِ المتلقّينَ أن تكونَ له يدٌ في صنعِ العملِ إلى جانبِ مبدعِه`

Longueurs : a 77, b 66, c 56, d 52, e 61.

**2012 Q5, explication · MINEUR : ma glose de « البرج العاجيّ » rend a plus tentant.** Troubler cette tour peut se lire comme sortir l'artiste de son isolement. L'explication n'y répond que par « تنغّص ». L'énoncé réfute pourtant a : la technologie ôte à l'artiste son rôle d'intermédiaire auprès du public.
- Remplacer `أمّا إخراجُه من عزلتِه إلى جمهورِه فقراءةٌ إيجابيّةٌ لا يحتملُها فعلُ «تنغّص»` par `أمّا تقريبُه من جمهورِه فينقضُه أنّها تسلبُه مهمّةً كانت تصلُه بالمتلقّي، وفعلُ «تنغّص» لا يحتملُ هذه القراءةَ الإيجابيّة`

Ces trois remplacements sont testés sur une copie hors dépôt, `/tmp/claude-0/s/651986644415/scratchpad/audM4b/` : `lot-lint` y est à 0 point. Une fois appliqués tels quels, les quatre missions **passent** sans nouvel audit.

Je n'ai pas lancé `content:check`, `content:qa` ni le rendu Chromium. Rien n'est modifié dans le dépôt.