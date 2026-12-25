# Audit — arabe-bac, chapitre 06

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 15 bloquants et 17 mineurs corrigés ; contre-vérification PASSE, 3 retouches facultatives appliquées avec le texte exact de l'auditeur.

## Audit ch06 `06-sadaqa-hadd-shir` : **À CORRIGER** (15 BLOQUANTS, 17 MINEURS, plus 2 étiquettes)

- **Questions** : 32 résolues à l'aveugle, et mes 32 réponses correspondent aux clés. Le défaut dominant n'est pas la justesse. Une dizaine de questions rejouent un passage déjà résolu dans le cours, ou donnent leur réponse dans l'énoncé.
- **Citations** : tous les segments « » de `cours.md`, `resume.md`, du quiz et des missions 01-04 ont été comparés à la fiche par script (plus de 200 segments, lettres puis tashkeel). Aucun vers ni passage du manuel n'est altéré, sauf deux reprises de détail (m8, m9).
- **Gates** : `content:check` est vert sur l'état actuel. Je n'ai pas lancé `qa:strict` ni `content:tranche`.
- **Mes remplacements** : citations passées au même script, longueurs mesurées. Ils ne sont pas passés par les gates. `*` = clé ; l'ordre des options est libre.
- La mission `05-examen-2015-…` n'est pas traitée. Je n'ai rien modifié dans le dépôt.

---

## BLOQUANTS

### Cours

**B1. § 2, tableau des outils : liste des جوازم incomplète, «إذا» et «لمّا» absentes.** «متى», «أيّ» et «أنّى» figurent parmi les noms, mais pas parmi les جازمة. L'élève en déduit qu'elles n'entraînent pas le جزم. Or le quiz Q8 («متى أخرجْ») et `01-pratique` Q3 («متى تأتِ») les emploient avec جزم. La fiche termine ces listes par « ... ». Remplacer les lignes « أسماء », « جازمة » et « غيرُ جازمة » par :
> | أسماء | مَنْ، مَا، مَهْمَا، مَتَى، أيّ، أَنّى، إذَا |
> | جازمة | إنْ، مَنْ، مَا، مَهْمَا، مَتَى، أيّ، أَنّى |
> | غيرُ جازمة | إذَا، لَوْ، لَوْلاَ، لَوْمَا، لَمّا |

**B2. § 3 : «لمّا» annoncée sans exemple, sans lien avec le ch05, jamais testée.** Le ch05 distingue «لمّا» النّافية de «لمّا» suivie d'un ماضٍ ; ici, rien. Ajouter après la phrase sur «لولا» :
> و«لمّا» تخبرُ بحدثينِ وقعا معًا: «لمّا انتهى الدّرسُ خرجَ التّلاميذ» (جملةٌ للتّدريب). يليها هنا ماضٍ ومعناها «حين»، فهي غيرُ «لمّا» النّافيةِ الّتي تجزمُ المضارعَ (الفصل 5).

Le test est ajouté en B10.

**B3. § 4, `::: verifie` : insoluble.** «إِبِلٌ نِهالٌ» est donné sans contexte, alors que la section enseigne que seul le contexte tranche. Remplacer question et réponse par :
> «وصلتْ إبلٌ نِهالٌ إلى البئر، فلم ترفعْ رؤوسَها حتّى ارتوتْ» (جملةٌ للتّدريب): أعطاشٌ هي أم شاربة؟
>
> ---
>
> عطاش: لم ترتوِ إلّا بعدَ وصولِها إلى البئر، فالسّياقُ يعيّنُ العطشَ لا الشّرب.

### Quiz

**B4. Q1 : rejoue le `::: verifie` et le `::: retenir` du § 1** (même vers, même réponse « القليلُ مقبول »). Remplacer (d1) :
> «فَدَعْ عَنْكَ الكَثيرَ، فَكمْ كَثيرٍ *** يُعافُ؛ وَكَمْ قَليلٍ مُسْتَطابِ» (ابن الرّوميّ، ص 98 من الكتاب المدرسيّ) (يُعافُ: يُكرَهُ ويُتْرَك). انتقلَ تلميذٌ إلى معهدٍ جديد (وضعيّةٌ للتّدريب). أيُّ نصيحةٍ توافقُ دعوةَ الشّاعر؟
- ابقَ وحدَك، فالعزلةُ أسلمُ من كلِّ صاحب (`arabe.hijaj.sigha-ghayr-amina`)
- جرّبْ رفاقَك، واحتفظْ باثنينِ ترتاحُ إليهما *
- صادقِ القسمَ كلَّه، ففي الكثرةِ سندٌ عند الشّدّة
- اقبلْ كلَّ من يأتيك، ولا تنظرْ في طبعِه أبدًا

> البيتُ يأمرُ بتركِ الكثيرِ ويمدحُ القليلَ المستطاب، فالنّصيحةُ الموافقةُ تختارُ قلّةً يُرتاحُ إليها. العزلةُ توسّعُ الكلامَ فوق ما قال، لأنّه يستبقي القليل. ومصادقةُ القسمِ كلِّه هي الكثرةُ الّتي نهى عنها، وقبولُ كلِّ آتٍ يُسقطُ شرطَ الاستطابة.

**B5. Q4 : la clé est dans l'énoncé** («لِعدَمِ القَصْدِ والنّيّة» → « لم يقصدْ »). C'est aussi l'accroche et le `::: verifie` du § 5. Remplacer (d1) :
> «الشّعْرُ يَقومُ بَعْدَ النِّيّةِ مِنْ أرْبَعةِ أشْيَاء، وهيَ: اللّفظُ، والوَزْنُ، والمعنَى، والقافِيةُ» (ابن رشيق، ص 106 من الكتاب المدرسيّ). أرادتْ تلميذةٌ أن تكتبَ قصيدة: ألفاظُها واضحةُ المعنى، وأبياتُها كلُّها على بحرٍ واحد، لكنّ كلَّ بيتٍ ينتهي بحرفٍ مختلف (وضعيّةٌ للتّدريب). ماذا ينقصُها على هذا الحدّ؟
- النّيّة
- الوزن
- القافية *
- المعنى

> القافيةُ اتّفاقُ أواخرِ الأبيات، وأبياتُها تختلفُ أواخرُها. النّيّةُ حاضرةٌ لأنّها أرادتِ الشّعر، والوزنُ حاضرٌ لأنّ الأبياتَ على بحرٍ واحد، والمعنى حاضرٌ لأنّ الألفاظَ واضحةُ المعنى.

Remplacer aussi le `::: verifie` du § 5, qui répète l'accroche et la citation :
> قال زميلُك: «الغضبُ جزءٌ من حدِّ الشّعر، لأنّ الهجاءَ يأتي معه». أين الخطأ؟
>
> ---
>
> الغضبُ باعثٌ يدفعُ إلى القول، لا جزءٌ يتكوّنُ منه الشّعر. أجزاءُ الحدِّ: النّيّةُ واللّفظُ والوزنُ والمعنى والقافية.

**B6. Q5 : la clé « طرفٌ لكلٍّ من المدحِ والهجاء » est écrite au § 6** (« طرفٌ لكلِّ واحدٍ منهما »), sur la même citation. Remplacer (d2) :
> «أخلفتَ موعدي مرّتين، وما زلتَ أقربَ النّاسِ إليّ» (جملةٌ للتّدريب). ينقلُ ابن رشيق أنّ الشّعرَ مدحٌ وهجاء، وأنّ العتابَ «حَالٌ بَيْنَ حَاليْنِ» (ص 106 من الكتاب المدرسيّ). أين تقعُ هذه الجملةُ من التّقسيم؟
- في الهجاءِ وحدَه، لأنّها تذكرُ عيبًا في المخاطَب
- بين النّوعين، لأنّها تلومُ المخاطَبَ وتحفظُ مكانتَه *
- في المدحِ وحدَه، لأنّها تعلنُ قربَ المخاطَبِ من القلب
- خارجَ النّوعين، لأنّها لا تمسُّ صفةً في المخاطَب

> «أخلفتَ موعدي» لوم، و«أقربَ النّاسِ إليّ» مودّة: هذا عتابٌ يأخذُ من الطّرفين. ردُّها إلى الهجاءِ يهملُ نصفَها الثّاني، وردُّها إلى المدحِ يهملُ نصفَها الأوّل، وإخراجُها من النّوعينِ ينسى أنّ إخلافَ الموعدِ صفةٌ تُذَمّ.

**B7. Q6 : rejoue l'accroche et le `::: verifie` du § 8** («أليسَ العلمُ نورًا؟» … « يريدُ منك الإقرار »). Le النّفي صدًى لموقفٍ مثبت, enseigné, n'est testé nulle part. Remplacer (d2) :
> ردَّ متكلّمٌ في نقاشٍ فقال: «ليسَ كلُّ ضاحكٍ سعيدًا» (جملةٌ للتّدريب). أيُّ موقفٍ يردُّه هذا النّفي؟
- «بعضُ الضّاحكين يخفون حزنًا»
- «السّعيدُ قليلًا ما يضحك»
- «من رأيتَه يضحكُ فهو سعيد» *
- «الحزينُ يضحكُ أحيانًا»

> النّفيُ في الحجاجِ صدًى لموقفٍ مثبَتٍ سبقَه، وهو هنا الحكمُ بالسّعادةِ على كلِّ من يضحك. القولُ بأنّ بعضَ الضّاحكين يخفون حزنًا، أو بأنّ الحزينَ يضحكُ أحيانًا، يوافقُ المتكلّمَ ولا يعارضُه. وقلّةُ ضحكِ السّعيدِ حكمٌ على السّعداءِ لا على الضّاحكين، فلا يردُّه هذا النّفي.

### Missions

**B8. `01-pratique` Q1 : deux paires sur quatre recopient l'`::: exemple` du § 5** (طمع في عطاء ← رغبة ; خوف من أمير ← رهبة). Garder r1-r4 et `answerKey` (l1-r3, l2-r2, l3-r4, l4-r1). Remplacer l'énoncé et la colonne de gauche :
> صِلْ كلَّ قصيدةٍ (وضعيّاتٌ للتّدريب) بالباعثِ الّذي تصدرُ عنه، على القواعدِ الأربعِ الّتي ينقلُها ابن رشيق.
- l1 : قصيدةٌ تُثني على من أجزلَ العطاء
- l2 : قصيدةٌ تسألُ الأميرَ العفوَ عن زلّة
- l3 : قصيدةٌ تحنُّ إلى أيّامِ الأحبّة
- l4 : قصيدةٌ تهدّدُ من خانَ العهد

> الثّناءُ على العطاءِ مدحٌ وشكر، وهما مع الرّغبة. وسؤالُ العفوِ استعطافٌ واعتذار، وهما مع الرّهبة. والحنينُ شوقٌ يكونُ مع الطّرب، والتّهديدُ توعّدٌ يكونُ مع الغضب.

**B9. `02-boss` Q1 : contredit la règle du manuel.** La fiche (p. 104) dit de la لام de «لو» : « يتَوجّب حذفها إذا كانت نواة الجزاء منفيّة ». L'énoncé écrit «لَما ندمْتُ». Remplacer l'énoncé par «لَوْ صحبْتُ العقلاءَ ما ندمْتُ», et dans l'explication «لَما ندمتُ» par «ما ندمتُ». Au § 2 du cours, remplacer la phrase « الرّابطُ بين التّركيبين (...) بلا حرف. » par :
> الرّابطُ بين التّركيبين لفظيٌّ (الفاءُ في «إنْ تعبتَ فارتحْ»، واللّامُ في «لو راجعتَ لَنجحتَ») أو مباشرٌ بلا حرف («إنْ تراجعْ تنجحْ»). وتصحبُ اللّامُ غالبًا جوابَ «لو» المثبت، وتُحذَفُ من المنفيّ: «لو راجعتَ ما رسبتَ» (القاعدةُ من ص 104 من الكتاب المدرسيّ).

Hors chapitre : le `::: verifie` du § 5 du ch07 (ligne 216) porte « لَما مرَّ », texte proposé par l'audit du ch07. Écrire « ما مرَّ » pour rester cohérent.

**B10. `02-boss` Q3 : reformuler pour tester «لمّا»**, absente de toutes les questions alors qu'elle est au résumé. L'énoncé actuel (« ممكنًا، لا ممتنعًا ») ne couvre pas ce cas. Remplacer l'énoncé, l'option e et l'explication (clés inchangées a, c, d) :
> أيُّ هذه الجملِ (للتّدريب) تتركُ وقوعَ الشّرطِ ممكنًا، فلا تقولُ إنّه وقعَ ولا إنّه امتنع؟ (اخترْ كلَّ الصّحيح)
- e : لمّا نزلَ المطرُ اخضرّتِ الأرضُ

> «إنْ» و«إذا» للإمكان، وكذلك «إنْ كنتَ أخطأتَ»: الفعلُ ماضي الصّيغة لكنّ «إنْ» لا تحسمُ وقوعَ الخطأ. أمّا «لو زرتَني» فتقولُ إنّك لم تزرْني. و«لمّا نزلَ المطرُ» تخبرُ بأنّ المطرَ نزلَ فعلًا، بخلافِ «إذا نزلَ المطرُ» الّتي تنتظرُ نزولَه.

**B11. `02-boss` Q4 : la réponse est écrite dans l'`::: exemple` du § 3**, sur le même vers (« الكثيرُ لا يطيب » puis « ليستْ من الصّواب »). Garder le vers et changer la tâche (d3) :
> «ولوْ كانَ الكَثيرُ يَطِيبُ، كَانتْ *** مُصَاحَبَةُ الكَثيرِ مِنَ الصّوَابِ» (ابن الرّوميّ، ص 98 من الكتاب المدرسيّ). ضعْ «إنْ» مكانَ «لوْ» في هذا البيت: ماذا يحدثُ لحجّةِ الشّاعر؟
- تبقى كما هي، لأنّ «إنْ» تنفي طيبَ الكثيرِ أيضًا (`arabe.shart.in-madi-ka-lau`)
- تضعف، لأنّ طيبَ الكثيرِ يصيرُ أمرًا ممكنًا *
- تقوى، لأنّ طيبَ الكثيرِ يصيرُ أمرًا ممتنعًا
- تسقط، لأنّ الجملةَ تصيرُ شرطًا بلا جزاء

> بـ«لو» يمتنعُ طيبُ الكثيرِ فيبطلُ القولُ بصوابِ مصاحبتِه. وبـ«إنْ» يصيرُ الطّيبُ ممكنًا، فيبقى لذلك القولِ وجهٌ وتضعفُ الحجّة. «إنْ» لا تنفي ما بعدَها ولو كانَ ماضيًا، والامتناعُ معنى «لو» الّتي حذفناها. والجزاءُ باقٍ: «كَانتْ مُصَاحَبَةُ الكَثيرِ مِنَ الصّوَابِ».

**B12. `03-revision` Q4 : la clé est la phrase du § 6** (« قيمُ المدحِ مستحسَنة، وقيمُ الهجاءِ مستقبَحة »), et les distracteurs (nombre de vers, mètre) tombent à vue. Remplacer (d2) :
> على التّقسيمِ الّذي ينقلُه ابن رشيق (الشّعرُ مدحٌ وهجاء)، أيُّ قصيدةٍ من هذه (وضعيّاتٌ للتّدريب) ترجعُ إلى الهجاء؟
- قصيدةٌ تبكي ميّتًا كانَ يُنصفُ المظلوم
- قصيدةٌ تزهّدُ سامعَها في مالِ الدّنيا
- قصيدةٌ تشيعُ أنّ قومًا يُفشون الأسرار *
- قصيدةٌ تعلنُ أنّ قومَ الشّاعرِ لا يخافون

> إفشاءُ السّرِّ قيمةٌ مستقبَحة، ونسبتُه إلى قومٍ ذمٌّ لهم. البكاءُ على الميّتِ بذكرِ عدلِه رثاء، والتّزهيدُ في المالِ من تحسينِ الأخلاق، ونفيُ الخوفِ عن القومِ افتخار: هذه الثّلاثةُ ترجعُ إلى المدحِ وإن كانَ فيها بكاءٌ أو نهيٌ أو نفي.

**B13. `04-defi` Q2 : étiquette qui enseigne l'inverse.** `arabe.shart.lau-3ala-zahiriha` dit « المثبتُ بعدَها لم يقعْ ». C'est vrai de «لو», mais faux de «لولا», où ce qui suit existe. L'élève qui répond « لا أصدقاءَ أوفياءَ » serait conforté dans son erreur. Retirer l'étiquette des trois distracteurs.

**B14. `04-defi` Q3 : les cinq options se lisent dans le tableau du § 7** (قرار/الطّبع، باب/الدّربة، سقف/الرّواية…). C'est du repérage, pas du d3. Garder la citation et ses gloses, ajouter aux gloses « الرّواية: حفظُ أشعارِ السّابقين، الدّربة: المِران », puis remplacer la demande et les options :
> أيُّ الأحكامِ يوافقُ هذا التّشبيه؟ (اخترْ كلَّ الصّحيح)
- a : من حفظَ الأشعارَ بلا سليقةٍ رفعَ سقفًا بلا قرار *
- b : من روى أشعارَ غيرِه ضمنَ لبيتِه ساكنًا
- c : من تعلّمَ ولم يتدرّبْ أقامَ دعائمَ ولم يفتحْ بابًا *
- d : من أحكمَ الوزنَ ولم يقلْ شيئًا بنى بيتًا مهجورًا *
- e : من مَلَكَ السّليقةَ استغنى عن الدّعائمِ والسّقف

`answerKey` : `{"correct": ["a", "c", "d"]}`

> الحفظُ روايةٌ وهي السّقف، والسّليقةُ هي القرار. والتّعلّمُ يقيمُ الدّعائم، والمِرانُ هو الباب. والكلامُ بلا معنًى بيتٌ بلا ساكن، و«لاَ خيْرَ فِي بَيْتٍ غَيْر مَسْكُونٍ». أمّا روايةُ أشعارِ الغيرِ فتعطي السّقفَ لا السّاكن، والقرارُ عنصرٌ من خمسةٍ لا يغني عن الدّعائمِ والسّقف. الخطأ الشّائع أن تُحفَظَ المقابلاتُ دون أن يُسألَ عمّا يحدثُ للبيتِ إذا غابَ أحدُها.

**B15. `01-pratique` Q6 et `04-defi` Q4 testent le même savoir sur le même mot «أسرَّ»** (sens « أظهر » fixé par la présence d'un public). Garder le défi, remplacer Q6 (d1) :
> «كانتِ الطّريقُ في ظلمةٍ شديدة، فأخفاها البرقُ لحظةً فرأيناها» (جملةٌ للتّدريب). ما معنى «أخفاها» هنا؟
- سترَها
- أظهرَها *
- قطعَها
- أحرقَها

> «أخفى» من الأضداد: قد تعني كتمَ وقد تعني أظهر. السّياقُ يحسم: كانتِ الطّريقُ في ظلمةٍ ثمّ رأيناها، فالبرقُ أظهرَها. السّترُ هو المعنى الأشهرُ لكنّه يناقضُ «فرأيناها»، ولا أثرَ في الجملةِ لقطعٍ ولا لاحتراق.

---

## MINEURS

### Cours

**m1. § 1, `::: verifie`.** « وختمَ بـ«وكَمْ قَليلٍ مُسْتَطابِ» » est faux : le poème finit par le vers des لجج, que l'`::: exemple` appelle « البيتَ الأخير ». Remplacer « وختمَ بـ » par « وقالَ أيضًا ».

**m2. § 1, tableau : les coupures ôtent ce qui justifie la colonne de droite**, et la glose de « يَحُولُ » porte sur un mot absent du cours. Citer en entier les vers 2, 5 et 6 :
> «فَإنّ الدّاءَ أكْثَرُ ما تَراهُ \*\*\* يَحُولُ مِنَ الطّعامِ أَو الشّرابِ»
> «ولَكِنْ قَلّمَا اسْتَكْثَرْتَ، إلاّ \*\*\* سَقَطْتَ علَى ذِئابٍ فِي ثِيَابِ»
> «فَدَعْ عَنْكَ الكَثيرَ، فَكمْ كَثيرٍ \*\*\* يُعافُ؛ وَكَمْ قَليلٍ مُسْتَطابِ»

**m3. § 1 : «كم» jamais expliquée**, alors qu'elle est dans le titre. Un élève peut la lire comme une question. Ajouter à la fin de la ligne des gloses, avant la parenthèse fermante : « ؛ كَمْ هنا للتّكثير، لا للسّؤال ».

**m4. § 3, `::: propriete`.** «من عَمِلَ لِبطْنهِ» est analysée au ch05 avec «مَنْ» موصولة, et ici comme شرط, sans phrase qui concilie. De plus, la coupure ôte une partie de la condition. Remplacer « «من عَمِلَ لِبطْنهِ (...) عُدّ منَ البَهائم»، فليس كلُّ من عُدَّ منها هذه حالُه. » par :
> «من عَمِلَ لِبطْنهِ وقَنِعَ وتَرَكَ مَا سِوى ذلك عُدّ منَ البَهائم»، فليس كلُّ من عُدَّ منها هذه حالُه. (قرأتَ «مَنْ» هنا موصولةً في الفصل 5؛ والوجهانِ جائزان لأنّ الأفعالَ ماضية.)

**m5. § 4, accroche.** Elle donne déjà la réponse du quiz Q3 («بعتُ» = اشترى chez « العربيُّ القديم »). Remplacer les trois lignes par :
> تجدُ في بيتٍ قديمٍ كلمةَ «النّاهل».
> يقولُ المعجم: العطشان. ويقولُ أيضًا: من شرب.
> فكيف تعرفُ المقصود؟

**m6. § 4, `::: exemple`.** Étape 1 circulaire et mots rares non glosés. Ajouter sous le titre « (الوغى: الحرب، الأسل: الرّماح، ينهلُ هنا: يرتوي) » et remplacer l'étape 1 par :
> 1. «النّاهلُ» وصفٌ للأسل، **لأنّه** نعتٌ يتبعُه في الرّفعِ والتّعريف.

**m7. § 7, `::: exemple`.** «للقصيدةِ ركنانِ: وزنٌ وقافيةٌ» contredit la définition du § 5 (نيّة، لفظ، وزن، معنى، قافية). Remplacer par «للكتابِ جزءانِ: نصوصٌ وتمارينُ». Puis, dans les étapes : « ركنانِ » → « جزءانِ », « وزنٌ وقافيةٌ » → « نصوصٌ وتمارينُ », « بالرّكنين » → « بالجزأين », « الرّكنين ذُكرا » → « الجزأين ذُكرا ».

**m8. § 7, ⚠️.** «البيتُ من الأبنية» n'est pas le texte. Écrire «كالبيْتِ منَ الأبْنِيَةِ».

**m9. § 7, texte.** Vocaliser comme la fiche : «الشّعرُ كُلّهُ نوْعانِ: مَدْحٌ وهِجاءٌ». Ajouter après « بدلٌ من «نوعانِ» » : « يتبعُه في الإعراب » (l'explication du quiz Q7 s'appuie sur le cas).

**m10. § 7, `::: retenir`.** « الإجمالُ يعدُ » (promet) se confond avec « يعدُّ دون أن يسمّي » de l'exemple. Remplacer par :
> المجملُ يعدُّ دون أن يسمّي، والتّفصيلُ يسمّي؛ والبدلُ يفسّرُ المبدلَ منه ويؤكّدُه.

**m11. Renvois de page sans « من الكتاب المدرسيّ »**, lisibles comme pages de l'ouvrage cité. Ajouter la mention aux lignes 120 (المبخوت), 140, 175, 233 (محمّد عبد الجليل), 255, 265 (ابن طباطبا), 352 (بيرلمان) et 357.

### Questions

**m12. `01-pratique` Q3, explication.** « الأولى (...) والثّانيةُ (...) والثّالثةُ » se lit comme un rang d'option. Remplacer par :
> «إنْ» حرفُ شرط. أمّا «مهما» فاسمُ شرطٍ لما لا يعقل، و«مَنْ» اسمُ شرطٍ للعاقل، و«متى» اسمُ شرطٍ للزّمان.

**m13. `01-pratique` Q4.** الهلع، العيّ، الجلد ne sont glosés que dans l'explication et ne figurent pas dans le tableau du § 6. Ajouter avant la demande : « (الهلَع: شدّةُ الجزع، العِيّ: العجزُ عن البيان، الجَلَد: الصّبرُ على الشّدّة) ».

**m14. `01-pratique` Q5 : même demande que le `::: verifie` du § 7** (« أين المجمل ؟ »). Remplacer (d1) :
> أيُّ جملةٍ من هذه (للتّدريب) تُجملُ ثمّ تفصّل؟
- «للرّاوي مهمّتانِ، الحفظُ والأداءُ» *
- «يشبهُ الشّعرُ بناءً، عاليَ السّقفِ»
- «النّهرُ طويلٌ، وماؤُه عذبٌ باردٌ»
- «كتبَ الشّاعرُ بيتًا، ثمّ نامَ ليلَه»

> «مهمّتانِ» تعدُّ دون أن تسمّي، ثمّ يأتي «الحفظُ والأداءُ» فيسمّيهما. تشبيهُ الشّعرِ ببناءٍ صورةٌ لا تعدّدُ أجزاء، ووصفُ النّهرِ يضيفُ صفةً إلى صفةٍ بلا قولٍ جامعٍ قبلَها، والكتابةُ ثمّ النّومُ حدثانِ متتابعان.

**m15. `02-boss` Q6 : l'énoncé donne la règle, puis un cas identique à la règle**, donc ce n'est pas du d3. Garder la citation et remplacer le cas et les options :
> شاعرٌ عاشقٌ أجادَ الغزلَ والهجاء، ثمّ صالحَ خصومَه فسكنَ غضبُه وبقيَ عشقُه (وضعيّةٌ للتّدريب). ماذا نتوقّعُ من شعرِه على هذا الرّأي؟
- يفترُ هجاؤُه ويبقى غزلُه جيّدًا *
- يبقى هجاؤُه جيّدًا ويفترُ غزلُه
- يفترُ هجاؤُه ويفترُ غزلُه معه
- يبقى هجاؤُه وغزلُه جيّدَينِ معًا

> الهجاءُ يبعثُ عليه الغضب، وقد سكن، فيضعفُ باعثُه. والغزلُ يبعثُ عليه العشق، وهو باقٍ. القولُ بفتورِ الغزلِ يقلبُ الباعثَين أو يجعلُهما باعثًا واحدًا، والقولُ ببقاءِ الهجاءِ جيّدًا يفصلُ الشّعرَ عن العاطفةِ الّتي تحرّكُه.

**m16. `03-revision` Q2 : « فسكتَ الخصم » donne « إفحام »** (glosé « إسكاتُ الخصم » au § 8), et deux distracteurs ne sont pas des fonctions du حجاج. Remplacer (d2) :
> في مناظرةٍ (وضعيّةٌ للتّدريب) قالَ أحدُهم لخصمِه: «قلتَ أمسِ إنّ الكثرةَ قوّة، وأنت اليومَ تشكو من كثرةِ أصحابِك: فبأيِّ قوليكَ نأخذ؟». أيُّ وظيفةٍ حجاجيّةٍ تغلبُ على كلامِه؟
- التّأثيرُ في الخصمِ بإثارةِ شفقتِه
- توجيهُ الخصمِ إلى عملٍ ينجزُه
- تبكيتُ الخصمِ وإفحامُه بكلامِه *
- حملُ الخصمِ على أطروحةٍ جديدة

> يضعُ المتكلّمُ خصمَه أمامَ قولينِ متناقضينِ له، فلا يجدُ مخرجًا: هذا تبكيتٌ وإفحام. لا شيءَ في كلامِه يستدرُّ الشّفقة، ولا عملَ يطلبُ إنجازَه، ولا أطروحةَ جديدةً يعرضُها: السّؤالُ يُحرجُ ولا يقترح.

**m17. `04-defi` Q5 : troisième question « بدل، لا نعت »** après le quiz Q7 et `02-boss` Q5. De plus, « ففصلٌ » dans l'explication est fautif (تفصيل). Remplacer (d3) :
> في أيِّ جملةٍ من هذه (للتّدريب) يكونُ ما بعدَ «ديوانانِ» بدلًا يفصّلُ المجمل؟
- «للشّاعرِ ديوانانِ في الغزلِ والهجاء»
- «للشّاعرِ ديوانانِ غزلٌ وهجاءٌ» *
- «للشّاعرِ ديوانانِ قديمانِ نادران»
- «للشّاعرِ ديوانانِ يذمّانِ البخل»

> «غزلٌ وهجاءٌ» يسمّي الدّيوانين واحدًا واحدًا ويتبعُ «ديوانانِ» في الرّفع، فهو بدل. «قديمانِ نادران» نعتٌ يصفُهما ولا يسمّيهما، و«يذمّانِ البخل» جملةٌ تصفُهما. الخطأ الشّائع أن يُعدَّ «في الغزلِ والهجاء» بدلًا لأنّ فيه الاسمينِ نفسَيهما، وهو جارٌّ ومجرورٌ يصفُ الدّيوانين ويذكرُ موضوعَهما.

### Étiquettes
- `03-revision` Q6, option « امتنعَ لوجودِ حضورِه » : l'erreur est celle de «لولا». Retirer `arabe.shart.in-madi-ka-lau`.
- `03-revision` Q3, option «إنْ تجتهدُ تنجحُ» : `arabe.shart.mudari3-marfu3-ba3d-adat` existe et nomme exactement l'erreur. On peut l'ajouter.
- Après toutes ces corrections, les six `coursePitfalls` restent portés par au moins un distracteur.

---

**Après application** : relancer `content:check`, `qa:strict` et `content:tranche`. Surveiller la longueur du § 2 du cours : il est à 54 lignes, le plafond est de 60.
## Contre-vérification

## Revérification ch06 `06-sadaqa-hadd-shir` : **PASSE** (0 BLOQUANT, 3 MINEURS)

Les corrections sont bien dans les fichiers actuels : B1–B15, m1–m17 et les étiquettes. Tes décisions sur la لام devant «ما» et sur «لولا المطرُ…» sont justes et cohérentes avec les questions. Les adaptations de l'auteur (quiz Q4, `01-pratique` Q5, `02-boss` Q4, `04-defi` Q5) sont bonnes.

### Ce qui reste (facultatif, pas de nouvel audit nécessaire)

**1. MINEUR : `cours.md` § 2, tableau des outils, ligne « غيرُ جازمة ».** Ce défaut vient de mon remplacement B1. «لَمّا» y figure sans précision, alors que le ch05 enseigne que «لمّا» النّافية est جازمة. La distinction n'arrive qu'au § 3. Remplacer « لَمّا » par :
> لَمّا (بمعنى «حين»)

**2. MINEUR : `cours.md` § 7, phrase sur le بدل.** Il manque une coordination après l'ajout de m9. Remplacer « يتبعُه في الإعراب، يفسّرُ المبدلَ منه ويؤكّدُه » par :
> يتبعُه في الإعراب، ويفسّرُ المبدلَ منه ويؤكّدُه

**3. MINEUR : `03-revision` Q4, fin de l'explication.** Ce défaut vient aussi de mon texte. « وإن كانَ فيها بكاءٌ أو نهيٌ أو نفي » parle d'un نهي qu'aucune option ne contient. Remplacer par :
> وإن كانَ فيها بكاءٌ أو تزهيدٌ أو نفي

### Contrôles
- **Questions** : les 32 ont été relues avec clés et explications. Ce n'est pas un vrai aveugle, puisque j'ai écrit une bonne partie des remplacements. Je ne vois ni seconde réponse défendable, ni réponse écrite mot à mot dans le cours. La rampe est non décroissante partout.
- **Longueurs** : `content:tranche` ne trouve aucune clé strictement la plus longue. Mon script donne trois clés plus courtes que toutes les autres options, mais d'une lettre au plus (`01-pratique` Q3, `03-revision` Q3, `04-defi` Q1), sans conséquence.
- **Citations** : script relancé sur la fiche, lettres et tashkeel. Aucune citation du manuel n'est altérée. Les écarts restants sont des phrases d'entraînement ou des reprises analysées.
- **Étiquettes** : les six `coursePitfalls` sont chacun portés par au moins un distracteur.
- **Gates** : `content:check` est vert. `content:qa:strict` donne 0 erreur et aucun avertissement sur `arabe-bac`. `content:tranche --strict-lessons` est vert. Le § le plus long du cours fait 54 lignes, pour un plafond de 60.

Je n'ai rien modifié dans le dépôt.