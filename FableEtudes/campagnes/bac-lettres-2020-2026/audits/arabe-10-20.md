# Audit arabe, Bac Lettres : 25 missions neuves des chapitres 10 à 20

Périmètre : les missions 2020-2026 de 10/09, 11/11-13, 13/05-06, 14/10-13, 15/09-10, 16/09-12, 18/12-14, 19/10-12 et 20/07-09 ; le cours du chapitre 21 pour les sujets qu'il traite en modèle. Chemins relatifs à `content/arabic-bac-lettres/`.

## Bilan

| Mesure                                  | Résultat |
| --------------------------------------- | -------- |
| Questions résolues avant de voir la clé | 150      |
| Concordances avec la clé                | 149      |
| Divergence                              | 1 (16/10 Q3, texte absent de la question) |
| Constats B / M / m                      | 1 / 23 / 5 |
| Clé fausse                              | 0        |
| Clé à changer (réponse ajoutée, option réécrite) | 3 : 14/11 Q6, 16/12 Q6, 18/14 Q6 |
| Option à ajouter ou à retirer           | 0        |
| Clé strictement la plus longue (QCM)    | 9, écart de 1 à 3 caractères |
| Citation absente des sources            | 0        |

**Verdict : livrable après B-1 et les 23 M.** Les m sont conseillés.

**Méthode et limites.**

- Pour 10/09, le JSON brut (clés visibles) s'est affiché avant mes réponses : ces six réponses ne sont pas strictement aveugles.
- Citations confrontées aux transcriptions des sujets, à la fiche et aux cours, pas aux images. Ni rendu dans l'application, ni gates du moteur.
- Cours 11, 14, 18 et 21 lus presque en entier. Cours 10, 13, 15, 16, 19 et 20 consultés par recherche ciblée, sur les points et citations des missions. Exercices antérieurs des chapitres 11, 14, 16, 18, 19 et 20 : énoncés et bonnes réponses parcourus ; pour 10, 13 et 15, seule une recherche par citation a été faite.
- Les remplacements ont été appliqués à une copie : chaque « avant » est présent une seule fois, le JSON reste valide, et aucune question corrigée n'a une clé strictement la plus longue. Les questions réécrites n'ont pas été résolues par un tiers.

## Points à trancher

1. **Lectures interprétatives.** 14/12 Q3, 14/13 Q4, 18/13 Q2 et 11/12 Q4 : une seule réponse défendable, à garder (18/13 Q2 s'appuie sur le tableau instinct, cœur, raison du cours 18). **18/14 Q5 : non en l'état**, la citation dit une boucle qui se ferme, pas un recommencement. Correctif : M-17.
2. **Cadre « موضوع المقال … اختر كلّ ما يصحّ » : ce n'est pas un gabarit.** Le sujet doit être recité pour que la question se lise seule, et les tâches diffèrent (limites, preuves, outils, thèmes). Deux vrais défauts derrière ce cadre :
   - *Nombre de bonnes réponses devinable* : toutes les « multi » à 4 options en ont deux. Trois passent à trois (M-12, M-18, M-20).
   - *Moule « nuance »* : « أيّ … يحدّ القول دون أن ينفيه », où l'option nuancée gagne toujours. On le trouve en 11/11 Q6, 11/12 Q5, 14/10 Q5, 14/13 Q5, 16/09 Q5, 18/12 Q5, 18/13 Q5, 20/07 Q5, 20/08 Q5 et 20/09 Q4. Le chapitre 20 en avait trois : 20/08 Q5 change de tâche (M-21). Les autres sont recevables une à une ; ne plus en écrire.
3. **Chapitre 21 : oui, il donne des clés.** Le plan du sujet 2026 principale n° 2 donne 20/09 Q4 (M-1). Le modèle du sujet 2026 contrôle n° 3 donne 19/12 Q5 et Q6 (M-3, M-4 : la mission change, le modèle reste). En plus, le plan du sujet 2023 contrôle n° 1 donne 10/09 Q5 (M-2). Recoupement toléré : l'introduction modèle du sujet 2026 contrôle n° 2 glose « لم يحل دون » (14/13 Q1), et le plan de 2023 explique la restriction « لم يكن… إلّا » (10/09 Q1) ; c'est la leçon du chapitre.
4. **Fuites entre missions d'une même session, chapitres 01 à 09 compris : aucune.** Toutes les fuites trouvées sont internes à une mission ou viennent du chapitre 21.
5. **Doublons avec les exercices antérieurs.** 18/14 Q3 (déjà 18/01 Q6 et 18/11 Q2) et 18/14 Q4 (exemple du cours) : corrigés. 18/12 Q3 reprend « كنت أقتل لألهو… » (17/01 Q6, 18/09 Q4) et 18/13 Q4 reprend « أنت إنسان معلّق… » (18/05 Q2) avec une tâche différente : à garder.

## Signalés sans correctif

- 16/12 Q3 aide 16/12 Q6 (b, c) ; 19/10 Q5 et Q6, 20/07 Q5 et Q6 e, 20/08 Q2 (r2) et Q3, 16/11 Q5 et Q6 se recoupent en partie, sans donner la clé mot pour mot.
- 18/13 Q3 : la clé reprend « لإنسان واحد » de la citation ; les leurres restent réfutables par la citation.
- Le moule « رتّب خطّة / مراحل » revient huit fois : varier à l'avenir.

## Constats et corrections

### B-1 · `15-riwaya-shahhadh-1/exercices/10-examen-2025-principale-m3-umar-wa-mustafa.json` · Q5

Fait faux : l'énoncé place la réplique de Mustafa « قبل ذلك », or dans le texte il répond juste après Omar. De plus « يقترح بأنّ » est fautif. Clé inchangée (d).

- avant : `ويقترح مصطفى قبل ذلك بأنّ « ما بِكَ`
- après : `فيجيبه مصطفى بأنّ « ما بِكَ`

### M-1 · `21-tahrir-waraqat-al-imtihan/cours.md` · cours, verifie « مقال كامل في ثلاث ساعات » (2026, principale, n° 2)

Le plan donne en substance la clé d de 20/09 Q4 (l'outil dispose, l'effet dépend du spectateur). Le correctif garde la démarche et rend la question à l'élève.

- avant : `؛ ثمّ إنّ يقظة المتفرّج غاية يطلبها الكاتب ولا تضمنها الأداة.`
- après : `؛ ثمّ أسأل: ما الذي لا تقدر عليه الأداة وحدها؟`

### M-2 · `21-tahrir-waraqat-al-imtihan/cours.md` · cours, verifie sur le sujet « لم يكن لتنويع الرُّواةِ » (2023, contrôle, n° 1)

Le plan donne les deux bonnes réponses de 10/09 Q5 (plaisir du lecteur et conduite du récit ; satire).

- avant : `للرواة أيضا دور في إمتاع القارئ وتحريك القصّ والسخرية.`
- après : `أبحث في الرحلة عن وظائف أخرى يؤدّيها تعدّد الرواة.`

### M-3 · `19-masrahiya-jabir-1/exercices/12-examen-2026-controle-m3-lu3bat-al-qirsh.json` · Q5

Le modèle du chapitre 21 (2026, contrôle, n° 3) donne la clé : l'indifférence de Jabir se retrouve au café. Nouvelle tâche sur une réplique que le modèle ne cite pas. Clé toujours a, tags inchangés.

- avant : `يعلّق الزبائن بعد انصراف جابر: « لا شيء يشغلُ بالَه. » ثمّ: « لا خليفة ولا وزير. » ماذا يفعل هذا التعليق بمشهد اللعب؟`
- après : `بين تعليقين للزبائن على ما شاهدوه، نقرأ: « الخادم: (وهو يدورُ بالموْقِدِ) ناره. » ما أثر هذا القول في المشهد؟`
- avant : `يجعل اللامبالاة التي تُعرض في الحكاية محلّ تقييم في الحاضر`
- après : `يذكّر بأنّ الحديث عن الحكم يدور في مقهى منشغل بطلباته`
- avant : `يكمل اللعبة بأن يختار الزبائن وجها من القرش`
- après : `ينقل الخادم إلى بغداد فيصير مملوكا من مماليك الوزير`
- avant : `يقطع الصلة بين الحكاية وجلساء المقهى`
- après : `يعلن أنّ الحكاية انتهت وأنّ المقهى سيُغلق`
- avant : `يُنهي الخلاف بين الخليفة والوزير بحكم يصدره الزبائن في المقهى`
- après : `يُخبر الزبائن بأنّ نار الحرب اشتعلت بين الخليفة والوزير`
- avant : `يعلّق الجالسون على جابر من خارج بغداد، فيصير سلوكه موضوع رأي، ومنه يُدعى المتفرّج إلى رأيه هو.`
- après : `الخادم يعرض النار على الجالسين وهم يتكلّمون عن الحكاية، فيتجاور في الفضاء نفسه شأن الحكم وشأن المقهى اليوميّ.`

### M-4 · `19-masrahiya-jabir-1/exercices/12-examen-2026-controle-m3-lu3bat-al-qirsh.json` · Q6

Le modèle du chapitre 21 cite les trois didascalies des bonnes réponses avec leur effet. Trois autres didascalies du même texte les remplacent. Clé inchangée (a, b, d).

- avant : `تعلن انتقال جابر إلى الزبائن حين « فيلتفتُ جابر صوْبَ الزَّبائنِ »`
- après : `ترسم ضيق منصور حين يكون « مُرتبكًا وفي غاية الحَرَجِ والضِّيقِ »`
- avant : `تصف صوت جابر حين « يتّخذُ صوْتُه طابعًا مأساويًّا نادبًا »`
- après : `تصف تردّد جابر حين « يَتلكَّأ » قبل أن يختار`
- avant : `ترسم تسارع اللعبة حين « حركاتُهُ تتسارَعُ »`
- après : `تصحب انصراف جابر بحركة من جسده حين « يهُزّ كتفيه ويمضِي »`
- avant : `الإشارات تحدّد الإيقاع والوجهة والنبرة.`
- après : `الإشارات تحدّد حال الشخصيّات وحركتها وإيقاع كلامها.`

### M-5 · `16-riwaya-shahhadh-2/exercices/10-examen-2023-controle-m3-qarar-al-rahil.json` · Q3

L'ordre demandé est celui du texte, absent de la question : seule divergence de ma résolution (c, a, d, b). Les répliques entrent dans l'énoncé. Clé inchangée (a, c, d, b).

- avant : `رتّب ما تعرضه زينب لثنيه عن عزمه كما يتدرّج في النصّ.`
- après : `تتوالى أقوال زينب: « إذا كنت كرهت العمل فاهجُرْه، وإذا كان الحنين يراودك إلى الفنّ فاستجبْ له، ولكن لا تَهجُرنا »، « لقد حدّثني مصطفى طويلا [...] لماذا لا تعود إلى استشارة الطّبيب؟ »، « اذهب إلى أيّ مكان حتّى تستردّ راحتك النّفسيّة ثمّ عد إلينا. »، « بثينة ليست طفلة ويجب أن تسمع رأيها. » رتّب ما تعرضه لثنيه عن عزمه.`

### M-6 · `16-riwaya-shahhadh-2/exercices/10-examen-2023-controle-m3-qarar-al-rahil.json` · Q6

« أيّ القراءتين تصحّان؟ » annonce le nombre de bonnes réponses, et l'option b affirme un refus de Zaynab que la citation ne montre pas. Clé inchangée (a, b).

- avant : `أيّ القراءتين تصحّان؟ اختر كلّ ما يصحّ.`
- après : `ما الذي يصحّ في قراءة القولين؟ اختر كلّ ما يصحّ.`
- avant : `يقدّم قراره خيرا للأسرة، وهو حكم ترفضه زينب`
- après : `يقدّم قراره خيرا للأسرة كلّها، لا لنفسه وحده`
- avant : `فرأيه هو، ودموعها تدلّ على أنّها لا تراه.`
- après : `فيجعل القرار في صالح الأسرة أيضا، وهذا رأيه هو.`

### M-7 · `16-riwaya-shahhadh-2/exercices/09-examen-2023-principale-m2-al-wasf-wal-batin.json` · Q5

Le leurre a énumère les outils à trouver en Q6 (dialogue, rêves, pronoms). Clé inchangée (d).

- avant : `فيغني تماما عن الحوار والأحلام وتنوّع الضمائر`
- après : `فلا حاجة إلى النظر في أيّ أداة أخرى سواه`

### M-8 · `16-riwaya-shahhadh-2/exercices/11-examen-2024-controle-m2-al-nuzu3-ila-al-hurriya.json` · Q4

Indice de forme : l'énoncé demande un « رأي نقديّ » et une seule option cite un critique. Clé inchangée (c).

- avant : `أيّ رأي نقديّ يصلح حدّا`
- après : `أيّ قول يصلح حدّا`

### M-9 · `11-ghufran-rihla-2/exercices/13-examen-2026-principale-m3-al-sahaba-wa-um-amr.json` · Q4

L'énoncé paraphrase la clé (« شهدت المجلس »). La réplique est citée, l'élève l'interprète. Clé inchangée (a).

- avant : `وتجيب القينة بأنّها شهدت المجلس الذي قيل فيه البيتان. على أيّ أساس تبني جوابها؟`
- après : `وتقول القينة: « أنَا شَهِدْتُ نَدْمَانَيْ جَذِيمَةَ مَالِكاً وعَقِيلاً، [...] فَقَالَ هذيْن البَيْتَيْنِ، فَلَعلَّ عَمْرَو بنَ كلثومٍ حَسَّنَ بِهِمَا كَلَامَهُ ». على أيّ أساس تبني جوابها؟`
- avant : `على شهادة من حضر المجلس، ثمّ ترجّح ترجيحا`
- après : `على معاينة ما جرى، ثمّ ترجيح لا يقين`

### M-10 · `14-riwaya-masadi-2/exercices/13-examen-2026-controle-m2-al-turath-wal-taharrur.json` · Q6

L'option b donne les clés de Q4 et de Q5. Ordre inchangé (a, d, b, c).

- avant : `ثمّ حدّ ذلك: تصرّف المسعدي فيها، وتحرّر لا يكتمل`
- après : `ثمّ ما يحدّ كلّا من هذين الأمرين بشواهد من الأثر`

### M-11 · `14-riwaya-masadi-2/exercices/11-examen-2021-controle-m1-al-bathayn.json` · Q4

L'option a redit la clé de Q3 (buter sur des limites infranchissables). Ordre inchangé (d, c, a, b).

- avant : `كيف كشفت له تلك التجارب حدودا لا يتخطّاها`
- après : `ما كشفته له تلك التجارب عن منزلته`

### M-12 · `14-riwaya-masadi-2/exercices/11-examen-2021-controle-m1-al-bathayn.json` · Q6

**Changement de clé : a, d devient a, c, d.** Toutes les « multi » à 4 options de ce lot ont deux bonnes réponses : le nombre se devine. Le leurre absurde c devient une position recevable, appuyée sur le libellé même du sujet et sur les expériences qui suivent le premier réveil.

- avant : `البعث الأوّل لم يحرّر البطل لأنّه بقي في داره`
- après : `البعث الأوّل بداية تحرّر، فقد تلته تجارب أخرى`
- avant : `"correct": ["a", "d"]`
- après : `"correct": ["a", "c", "d"]`
- avant : `أمّا إنكار الخروج الأوّل أو ادّعاء العودة إلى الاستقرار فيخالفان مسار الأثر.`
- après : `والبعث الأوّل فاتحة طريق لا خاتمتها. أمّا ادّعاء العودة إلى الاستقرار فيخالف مسار الأثر.`

### M-13 · `19-masrahiya-jabir-1/exercices/11-examen-2022-controle-m2-al-furja-wal-waai.json` · Q6

L'option c donne la clé de Q5 (le public peut demander ce qui lui plaît). L'ordre d puis a ne se démontrait pas : a renvoie maintenant à d. Ordre inchangé (b, d, a, c).

- avant : `أخيرا حدود ذلك: جمهور قد يطلب المتعة ولا يتغيّر`
- après : `أخيرا تقدير ما بلغه ذلك من غايته وما يحدّه`
- avant : `ثمّ أيّ قضايا من واقعه يريد أن يعيها`
- après : `ثمّ القضايا التي يوقظه عليها هذا التوظيف`

### M-14 · `18-masrahiya-shahrazad-2/exercices/14-examen-2025-principale-m2-al-sira3-did-al-hudud.json` · Q2

La clé énumère lieu, corps et temps, donc les réponses de Q3, Q4 et Q6. Clé inchangée (c).

- avant : `شهريار من جهة، وما يحدّه من مكان وجسد وزمن من جهة`
- après : `شهريار من جهة، وما يحول بينه وبين ما يطلبه من جهة`

### M-15 · `18-masrahiya-shahrazad-2/exercices/14-examen-2025-principale-m2-al-sira3-did-al-hudud.json` · Q3

La réponse est dans la citation (« المكانيّة »), et 18/01 Q6 et 18/11 Q2 emploient déjà cette phrase pour la même idée. Nouvelle tâche : expliquer pourquoi la musique enchaîne. Clé inchangée (d), tags inchangés.

- avant : `أيّ حدّ يضيق به هنا؟`
- après : `لماذا يعدّ النغم قيدا له؟`
- avant : `الزمان الذي يقصّر عمره ويسرع به إلى الموت`
- après : `لأنّه يذكّره بأنّ عمره يمضي مسرعا إلى الموت`
- avant : `القانون الذي يمنعه من معاقبة رعاياه`
- après : `لأنّه يشغله عن معاقبة رعاياه`
- avant : `العشق الذي يلزمه بالبقاء قرب زوجته`
- après : `لأنّه يوقظ عشقه فيبقيه قرب زوجته`
- avant : `المكان الذي يحصر ذاته في موضع بعينه`
- après : `لأنّه يردّ ذاته إلى موضع يريد أن يتجاوزه`
- avant : `لفظ « المكانيّة » صريح: الذات تختنق بكونها في مكان.`
- après : `النغم يشدّ سامعه إلى حيث هو، والملك يريد ذاتا لا يحصرها مكان.`

### M-16 · `18-masrahiya-shahrazad-2/exercices/14-examen-2025-principale-m2-al-sira3-did-al-hudud.json` · Q4

Rejoue l'exemple du cours 18 (p. 225 : la jambe est le premier lien). La question passe du sens de l'image à ce qui rend le conflit tragique, mot du sujet. Clé inchangée (b), tags inchangés.

- avant : `يقول شهريار بعد السفر « ما تحركنا بعدُ »، لأنّ « الأوتادُ تربطنا إلى الأرض ». ماذا تعني صورة الأوتاد؟`
- après : `يقول شهريار بعد السفر: « ما تحركنا بعدُ »، ويسمّي ساقيه أوتادا: « الأوتادُ تربطنا إلى الأرض ». ما الذي يجعل صراعه هنا تراجيديّا؟`
- avant : `أنّه استقرّ راضيا بعد أن ملّ من التجوال`
- après : `أنّه استقرّ راضيا بعد أن ملّ من التجوال فلم يعد يطلب شيئا`
- avant : `أنّ الجسد نفسه قيد يبقيه حيث هو رغم سفره`
- après : `أنّه يسعى إلى الخلاص والقيد الذي يهرب منه يسير معه`
- avant : `أنّ أهل الخان قيّدوه حتّى لا يغادر المدينة`
- après : `أنّ أهل الخان غلبوه ومنعوه من مغادرة المدينة`
- avant : `أنّ خيمته ثبّتت بأوتاد تمنعه من مواصلة الطريق`
- après : `أنّ الطريق طال عليه فعجز عن بلوغ مدينة بعينها`
- avant : `الأوتاد هي ساقاه، كما يوضّح سياق القول. فالسفر لا ينقله من حدود الجسد، ومن ثَمّ « ما تحركنا ».`
- après : `القيد في جسده هو، فلا ينفعه السفر. يسعى ولا يفلت ممّا يحمله، وهذا وجه المأساة في صراعه.`

### M-17 · `18-masrahiya-shahrazad-2/exercices/14-examen-2025-principale-m2-al-sira3-did-al-hudud.json` · Q5

Lecture à trancher : « دورة » seule dit une boucle fermée, pas un recommencement possible. La réplique voisine (p. 238, cours 18) le fonde : elle entre dans l'énoncé, et la clé cesse d'en reprendre les mots. Clé inchangée (c).

- avant : `« دار وصار إلى نهاية دورة ». ما أثر هذه العبارة في دلالة صراعه؟`
- après : `« دار وصار إلى نهاية دورة »، ثمّ: « شهريار آخر الذي يعود. يُولد غَضًّا نَديًّا من جديد ». ما أثر القولين في دلالة صراعه؟`
- avant : `تجعل السعي لعبة لا شأن للبطل بها`
- après : `يجعلان السعي لعبة لا شأن للبطل بها`
- avant : `تجعل السعي حلما لم يبدأ أصلا`
- après : `يجعلان السعي حلما لم يبدأ أصلا`
- avant : `تجعل السعي دائرة تنتهي ثمّ يمكن أن تبدأ من جديد`
- après : `يجعلان السعي حلقة تُغلق ويبقى بعدها بدء آخر ممكنا`
- avant : `تجعل السعي خطّا مستقيما صاعدا ينتهي حتما بالظفر`
- après : `يجعلان السعي خطّا مستقيما صاعدا ينتهي حتما بالظفر`

### M-18 · `18-masrahiya-shahrazad-2/exercices/14-examen-2025-principale-m2-al-sira3-did-al-hudud.json` · Q6

**Changement de clé : b, c devient a, b, c.** Même motif que 14/11 Q6. Le leurre absurde a devient une question que porte la pièce (raison et cœur, cours 18, p. 245-247). L'explication désignait aussi les options par leur rang (« الأوليان »), faux après mélange.

- avant : `كيف تُوزَّع الثروة بين أهل المدينة؟`
- après : `أيستغني الإنسان بعقله عن قلبه؟`
- avant : `"correct": ["b", "c"]`
- après : `"correct": ["a", "b", "c"]`
- avant : `القضيّتان الأوليان تنبعان من صراع البطل مع حدوده. أمّا الاقتصاد وتاريخ المسرح فلا يطرحهما صراعه.`
- après : `تنبع قضايا العقل والقلب والمعرفة والتحرّر من صراع البطل مع حدوده. أمّا تاريخ المسرح فلا يطرحه صراعه.`

### M-19 · `18-masrahiya-shahrazad-2/exercices/13-examen-2024-principale-m2-azmat-al-shakhsiyyat.json` · Q6

L'option d donne la clé de Q3 et l'option b celle de Q5. L'option c renvoie maintenant à d. Ordre inchangé (a, d, c, b).

- avant : `ثمّ ما تلتقي فيه هذه الأزمات من انقسام الإنسان`
- après : `ثمّ وصل هذه الأزمات بعضها ببعض`
- avant : `ثمّ ما تقوله رؤية الحكيم عن توازن قوى الإنسان`
- après : `ثمّ ما يُستخلص من هذا الوصل عن رؤية الحكيم للإنسان`
- avant : `أخيرا حدود ذلك: ما يكشفه غير أزمة الشخصيّات`
- après : `أخيرا تقدير مدى هذا الكشف`

### M-20 · `16-riwaya-shahhadh-2/exercices/12-examen-2025-controle-m2-al-shakhsiyya-al-namiya.json` · Q6

**Changement de clé : b, c devient b, c, d.** Même motif que 14/11 Q6. Le leurre absurde d devient un vrai signe d'évolution (cours 16, p. 153 : un vers revient à sa conscience).

- avant : `لا يظهر في الرواية إلّا في مشهد واحد لا يتغيّر فيه`
- après : `يهجر الشعر زمنا ثمّ يعود إلى وعيه بيت منه في النهاية`
- avant : `"correct": ["b", "c"]`
- après : `"correct": ["b", "c", "d"]`
- avant : `أمّا الثبات أو الظهور العابر فضدّه.`
- après : `أمّا الثبات على الرضا الأوّل فضدّه.`

### M-21 · `20-masrahiya-jabir-2/exercices/08-examen-2021-controle-m2-al-fadaat.json` · Q5

Le moule « أيّ … دون أن تنفيه » revient dans trois missions du chapitre 20, et la nuance y est toujours la clé. Nouvelle tâche sur une réplique du cours 20 (p. 342). Clé inchangée (b).

- avant : `أيّ ملاحظة تدقّق قوله « بناءِ الوعيِ بتغييره » دون أن تنفيه؟`
- après : `يقول الرجل الرابع للناس: « من الضَّروري أنْ نسألَ عنْ سببِ الخلافِ، وأنْ يكونَ لنَا رأْيٌ فيهِ. » كيف يخدم هذا القول « بناءِ الوعيِ بتغييره »؟`
- avant : `يكشف العرض الواقع ليقنع المشاهد بأنّ تغييره ممتنع تماما`
- après : `يقنع السامعين بأنّ الخلاف شأن السادة ولا يمسّ حياتهم`
- avant : `يكشف العرض أسباب الخلل وعواقبه، ولا يقدّم وصفة جاهزة لإصلاحه`
- après : `يجعل بداية التغيير سؤالا عن السبب، لا حلاّ جاهزا`
- avant : `يقدّم العرض برنامجا مفصّلا للإصلاح يطبّقه المشاهد فور خروجه من القاعة`
- après : `يدعو السامعين إلى حمل السلاح في صفّ الخليفة على وزيره`
- avant : `يخلو العرض من كلّ نقد فلا يبقى فيه ما يُبنى عليه وعي`
- après : `يطلب من السامعين أن يتركوا الرأي لأصحاب الديوان`
- avant : `الوعي بالتغيير غاية، لكنّ المسرح المسيَّس لا يعطي حلّا جاهزا: يُظهر المآل ويترك للمشاهد أن يفكّر في الطريق.`
- après : `من يسأل عن السبب ويطلب رأيا يخرج من موقع المتفرّج على ما يقع له. والقول لا يعطي حلّا، بل يفتح الطريق إليه.`

### M-22 · `13-riwaya-masadi-1/exercices/06-examen-2022-controle-m3-al-nafs-al-fard.json` · Q4

L'option a est fautive (« لا يلعب فيه أحدا ») et rien dans l'énoncé ne la réfute : la phrase du texte y entre. Clé inchangée (d).

- avant : `ثمّ يقصّ ألعاب الحيّ.`
- après : `ثمّ يقول: « وكنتُ ألاعِبُ أتْرابِي في الحيّ [...] ونستَوْفي جميعَ ما خَلَقَ اللهُ ».`
- avant : `لا يلعب فيه أحدا`
- après : `لا يلاعب فيه أحدا`

### M-23 · `13-riwaya-masadi-1/exercices/06-examen-2022-controle-m3-al-nafs-al-fard.json` · Q6

L'option b redit la clé de Q3. Clé inchangée (b, c).

- avant : `لا يكتفي بما في نفسه ويطلب ما ليس عنده`
- après : `يراجع ما عاشه ليفهم ما صار إليه`
- avant : `يتشوّف إلى ما وراء حدوده، ويسأل`
- après : `يعود إلى صباه ليفهم حاله، ويسأل`

### m-1 · `19-masrahiya-jabir-1/exercices/12-examen-2026-controle-m3-lu3bat-al-qirsh.json` · Q4

Dans le texte, Jabir annonce les deux faces avant de lancer la pièce. Ordre inchangé.

- avant : `يرمي جابر القرش ويعلن ما يمثّله كلّ وجه منه`
- après : `يعلن جابر ما يمثّله كلّ وجه ثمّ يرمي القرش`

### m-2 · `15-riwaya-shahhadh-1/exercices/09-examen-2024-principale-m3-bayda-al-iyada.json` · Q5

« أمُّك » reste obscur hors du texte : dire qui parle et à qui. Un leurre est allongé, la clé étant la plus longue de deux caractères. Clé inchangée (b).

- avant : `بعد عودة عمر من عيادة الطّبيب: « ها هي أمُّك`
- après : `بعد عودة عمر من عيادة الطّبيب، يخاطب عمر ابنته في سرّه عن أمّها زينب: « ها هي أمُّك`
- avant : `تجعلان البحر والأفق ملجأ ينقذه من الزوجة`
- après : `تجعلان البحر والأفق ملجأ واسعا ينقذه من الزوجة`

### m-3 · `20-masrahiya-jabir-2/exercices/08-examen-2021-controle-m2-al-fadaat.json` · Q6

« في غير مكان » peut se lire « nulle part où il faut » : préférer « في أكثر من مكان ». Clé inchangée (b, c).

- avant : `في غير مكان يطلب`
- après : `في أكثر من مكان يطلب`
- avant : `في غير مكان يُقرَّر`
- après : `في أكثر من مكان يُقرَّر`

### m-4 · `16-riwaya-shahhadh-2/exercices/12-examen-2025-controle-m2-al-shakhsiyya-al-namiya.json` · Q3

Le pluriel s'impose : quatre étapes.

- avant : `رتّب طور عمر`
- après : `رتّب أطوار عمر`

### m-5 · `14-riwaya-masadi-2/exercices/10-examen-2020-controle-m2-nuzu3-al-muasara.json` · Q5

« لكنّها » n'apparaît que dans la clé, les trois autres options disent « لأنّ ». Clé inchangée (d).

- avant : `المعاصرة ثابتة، لكنّها تشتغل داخل أشكال موروثة تعيد تشكيلها`
- après : `المعاصرة قائمة، لأنّ الأثر يأخذ أشكالا موروثة ويعيد تشكيلها`

## Détail par fichier

Appariements et ordres sont écrits dans l'ordre de la clé. « conforme » : même réponse, aucun correctif.

### 10/09 · `10-ghufran-rihla-1/exercices/09-examen-2023-controle-m1-tanwi3-al-ruwat.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | c | c | conforme |
| 2 | d | d | conforme |
| 3 | a | a | conforme |
| 4 | b | b | conforme |
| 5 | b d | b d | conforme |
| 6 | b d c a | b d c a | conforme |

### 11/11 · `11-ghufran-rihla-2/exercices/11-examen-2024-principale-m1-al-wasf-wal-qadaya.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | c | c | conforme |
| 2 | l1-r4 l2-r2 l3-r3 l4-r1 | l1-r4 l2-r2 l3-r3 l4-r1 | conforme |
| 3 | d | d | conforme |
| 4 | a | a | conforme |
| 5 | b | b | conforme |
| 6 | c d | c d | conforme |

### 11/12 · `11-ghufran-rihla-2/exercices/12-examen-2025-principale-m1-al-hiwar-hazl-wa-aql.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | d | d | conforme |
| 2 | b | b | conforme |
| 3 | a | a | conforme |
| 4 | c | c | conforme |
| 5 | c | c | conforme |
| 6 | c d a b | c d a b | conforme |

### 11/13 · `11-ghufran-rihla-2/exercices/13-examen-2026-principale-m3-al-sahaba-wa-um-amr.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | b | b | conforme |
| 2 | c | c | conforme |
| 3 | d | d | conforme |
| 4 | a | a | M-9 |
| 5 | b | b | conforme |
| 6 | a d | a d | conforme |

### 13/05 · `13-riwaya-masadi-1/exercices/05-examen-2021-principale-m3-rayhana-tarwi.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | c | c | conforme |
| 3 | d | d | conforme |
| 4 | b | b | conforme |
| 5 | a | a | conforme |
| 6 | a c | a c | conforme |

### 13/06 · `13-riwaya-masadi-1/exercices/06-examen-2022-controle-m3-al-nafs-al-fard.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | b | b | conforme |
| 2 | a | a | conforme |
| 3 | c | c | conforme |
| 4 | d | d | M-22 |
| 5 | a | a | conforme |
| 6 | b c | b c | M-23 |

### 14/10 · `14-riwaya-masadi-2/exercices/10-examen-2020-controle-m2-nuzu3-al-muasara.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | d | d | conforme |
| 3 | b | b | conforme |
| 4 | c | c | conforme |
| 5 | d | d | m-5 |
| 6 | c d e | c d e | conforme |

### 14/11 · `14-riwaya-masadi-2/exercices/11-examen-2021-controle-m1-al-bathayn.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | b | b | conforme |
| 2 | d | d | conforme |
| 3 | c | c | conforme |
| 4 | d c a b | d c a b | M-11 |
| 5 | a | a | conforme |
| 6 | a d | a d | M-12 |

### 14/12 · `14-riwaya-masadi-2/exercices/12-examen-2022-principale-m2-al-kitaba-wal-ruya.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | c | c | conforme |
| 2 | b | b | conforme |
| 3 | l1-r3 l2-r1 l3-r2 l4-r4 | l1-r3 l2-r1 l3-r2 l4-r4 | conforme |
| 4 | a | a | conforme |
| 5 | d | d | conforme |
| 6 | b a d c | b a d c | conforme |

### 14/13 · `14-riwaya-masadi-2/exercices/13-examen-2026-controle-m2-al-turath-wal-taharrur.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | c | c | conforme |
| 2 | a | a | conforme |
| 3 | b | b | conforme |
| 4 | d | d | conforme |
| 5 | c | c | conforme |
| 6 | a d b c | a d b c | M-10 |

### 15/09 · `15-riwaya-shahhadh-1/exercices/09-examen-2024-principale-m3-bayda-al-iyada.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | b | b | conforme |
| 2 | a | a | conforme |
| 3 | d | d | conforme |
| 4 | c | c | conforme |
| 5 | b | b | m-2 |
| 6 | c d e | c d e | conforme |

### 15/10 · `15-riwaya-shahhadh-1/exercices/10-examen-2025-principale-m3-umar-wa-mustafa.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | c | c | conforme |
| 3 | b | b | conforme |
| 4 | d | d | conforme |
| 5 | d | d | B-1 |
| 6 | b c | b c | conforme |

### 16/09 · `16-riwaya-shahhadh-2/exercices/09-examen-2023-principale-m2-al-wasf-wal-batin.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | b | b | conforme |
| 2 | a | a | conforme |
| 3 | l1-r4 l2-r3 l3-r1 l4-r2 | l1-r4 l2-r3 l3-r1 l4-r2 | conforme |
| 4 | c | c | conforme |
| 5 | d | d | M-7 |
| 6 | a c d | a c d | conforme |

### 16/10 · `16-riwaya-shahhadh-2/exercices/10-examen-2023-controle-m3-qarar-al-rahil.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | b | b | conforme |
| 3 | c a d b | a c d b | divergence, M-5 |
| 4 | d | d | conforme |
| 5 | c | c | conforme |
| 6 | a b | a b | M-6 |

### 16/11 · `16-riwaya-shahhadh-2/exercices/11-examen-2024-controle-m2-al-nuzu3-ila-al-hurriya.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | b | b | conforme |
| 3 | d | d | conforme |
| 4 | c | c | M-8 |
| 5 | d c a b | d c a b | conforme |
| 6 | b c | b c | conforme |

### 16/12 · `16-riwaya-shahhadh-2/exercices/12-examen-2025-controle-m2-al-shakhsiyya-al-namiya.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | c | c | conforme |
| 2 | a | a | conforme |
| 3 | c a b d | c a b d | m-4 |
| 4 | l1-r3 l2-r1 l3-r2 | l1-r3 l2-r1 l3-r2 | conforme |
| 5 | d | d | conforme |
| 6 | b c | b c | M-20 |

### 18/12 · `18-masrahiya-shahrazad-2/exercices/12-examen-2023-controle-m2-muhawara-fikriyya.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | d | d | conforme |
| 3 | b | b | conforme |
| 4 | c | c | conforme |
| 5 | c | c | conforme |
| 6 | a d | a d | conforme |

### 18/13 · `18-masrahiya-shahrazad-2/exercices/13-examen-2024-principale-m2-azmat-al-shakhsiyyat.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | l1-r2 l2-r3 l3-r1 | l1-r2 l2-r3 l3-r1 | conforme |
| 3 | b | b | conforme |
| 4 | c | c | conforme |
| 5 | d | d | conforme |
| 6 | a d c b | a d c b | M-19 |

### 18/14 · `18-masrahiya-shahrazad-2/exercices/14-examen-2025-principale-m2-al-sira3-did-al-hudud.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | c | c | M-14 |
| 3 | d | d | M-15 |
| 4 | b | b | M-16 |
| 5 | c | c | M-17 |
| 6 | b c | b c | M-18 |

### 19/10 · `19-masrahiya-jabir-1/exercices/10-examen-2021-principale-m2-al-taghrib-ruya.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | c | c | conforme |
| 2 | l1-r2 l2-r1 l3-r4 l4-r3 | l1-r2 l2-r1 l3-r4 l4-r3 | conforme |
| 3 | d | d | conforme |
| 4 | b | b | conforme |
| 5 | a | a | conforme |
| 6 | c a d b | c a d b | conforme |

### 19/11 · `19-masrahiya-jabir-1/exercices/11-examen-2022-controle-m2-al-furja-wal-waai.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | b | b | conforme |
| 2 | b d e | b d e | conforme |
| 3 | a | a | conforme |
| 4 | d | d | conforme |
| 5 | c | c | conforme |
| 6 | b d a c | b d a c | M-13 |

### 19/12 · `19-masrahiya-jabir-1/exercices/12-examen-2026-controle-m3-lu3bat-al-qirsh.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | d | d | conforme |
| 2 | b | b | conforme |
| 3 | c | c | conforme |
| 4 | b a d c | b a d c | m-1 |
| 5 | a | a | M-3 |
| 6 | a b d | a b d | M-4 |

### 20/07 · `20-masrahiya-jabir-2/exercices/07-examen-2020-principale-m2-tasis-wa-dawa.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | d | d | conforme |
| 2 | a | a | conforme |
| 3 | c | c | conforme |
| 4 | b | b | conforme |
| 5 | a | a | conforme |
| 6 | b c e | b c e | conforme |

### 20/08 · `20-masrahiya-jabir-2/exercices/08-examen-2021-controle-m2-al-fadaat.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | a | a | conforme |
| 2 | l1-r1 l2-r4 l3-r2 l4-r3 | l1-r1 l2-r4 l3-r2 l4-r3 | conforme |
| 3 | d | d | conforme |
| 4 | c | c | conforme |
| 5 | b | b | M-21 |
| 6 | b c | b c | m-3 |

### 20/09 · `20-masrahiya-jabir-2/exercices/09-examen-2026-principale-m2-al-adawat-wa-wazifat-al-masrah.json`

| Q | Ma réponse | Clé | Verdict |
| - | ---------- | --- | ------- |
| 1 | b | b | conforme |
| 2 | l1-r4 l2-r1 l3-r2 l4-r3 | l1-r4 l2-r1 l3-r2 l4-r3 | conforme |
| 3 | a | a | conforme |
| 4 | d | d | conforme |
| 5 | c | c | conforme |
| 6 | d a c b | d a c b | conforme |
