# Audit `05-manzaa-aqli-madkhal` : **NE PART PAS** (0 BLOCKER, 7 MAJOR)

- **Questions** : 29 re-résolues (5 quiz, 24 exercices). Aucune clé fausse.
- **Citations** : 119 passages entre « » passés au script contre la fiche et contre le texte des pages 104-120 et 129. Aucune n'est inventée ni mal attribuée, et les pages sont justes. Une restriction est coupée (M6). Images relues : p. 116 et 129 seulement.
- **Moteur, dépôt réel** : `content:check` et `content:qa:strict` sortent en 0, sans constat sur ce chapitre. `content:tranche` sort en 1, à cause du cours 06 (8 constats de patron). Ce chapitre n'y a aucun constat.
- **Corrections ci-dessous** : toutes appliquées sur une copie.
  - `content:qa:strict` y sort en 0.
  - `content:check` y sort en 1 uniquement parce que la copie n'a pas les autres matières (`mock-exams.json`).
  - Aucune clé remplacée n'est la plus longue.
  - `content:tranche` n'a pas été relancé sur les nouveaux textes.
- **Pour appliquer** : `python3 /tmp/claude-0/s/038429364870/scratchpad/aud05/patch.py /home/user/yahia-quest-content/content/arabic-bac-lettres` pose toutes les corrections. Il s'arrête si une chaîne de `cours.md` ne correspond plus. Il faut ensuite lancer **Prettier** (tableau du cours, JSON).

## Tes six points
1. **« شاهد ديني / لغوي »** : ces deux noms ne sont pas dans le manuel. L'image p. 116 donne « الشّاهد القولي أو القياس المنطقيّ », phrase absente de la fiche. Employer « شاهد قوليّ » (M4).
2. **`02-boss` q3** : une seule bijection se tient, donc pas de BLOCKER. l2/l3 est fragile, car صليبا dit aussi ses مبادئ « ضروريّة », et l1/r1 fuit par مجاري/مجريات (m1).
3. **`04-defi` q5** : à réécrire (M1).
4. **`quiz` q1** : juste, rien à changer. الجابري range « اعتقل لسانه » dans « المعنى الابتدائي/ الفرع », avant « ثمّ ترتفع بنا المعاجم درجة أخرى على سلّم التعميم والتجريد ».
5. **`quwa-tartib`** : à employer. La hiérarchie des قوى est enseignée mais jamais testée (M3).
6. **`arabe.aqli.ma3na-ghayr-madhkur`** : à garder. Le libellé de `arabe.hamasa.*` dit « au vers / البيت », faux pour de la prose. L'étiquette sert toutefois de fourre-tout à deux endroits (m2).

## MAJOR

**M1. `04-defi` q5 : notion testée non enseignée, clé non prouvée par l'énoncé.** Le cours ne parle pas de ذو الرأي, et la citation donnée ne dit rien de l'expérience.
- prompt : `شابّ ذكيّ لم يمارس التجارة قطّ، يطالبه الناس ببرهان على كلّ نصيحة يقدّمها فيها. يقول الفارابي إنّ ذا الرأي يُقبل رأيه « مِنْ غيْرِ أن يُطالبَ بالبرهان عليه »، ويردّ ذلك إلى « طول التّجارب » (ص 109). ما الحكم على الشابّ في التجارة؟`
- a (`fitri-muktasab`) : `هو من ذوي الرأي، لأنّ ذكاءه الفطريّ يغنيه عن الممارسة`
- **b (clé)** : `ليس من ذوي الرأي، لأنّ خبرته لا تغني سامعه عن البرهان`
- c (`maana-aql`) : `هو من ذوي الرأي، لأنّ من يقدّم برهانا سليما يُقبل رأيه`
- d (`ma3na-ghayr-madhkur`) : `ليس من ذوي الرأي، لأنّ نصائحه تخالف المشهور بين الناس`
- explanation : `ذو الرأي عند الفارابي من طالت تجربته في أمر حتّى صار قوله فيه مقبولا بلا برهان. والشابّ لم يمارس التجارة وما زال يُطالب بالبرهان. أمّا الذكاء فلا يقوم مقام التجربة، وتقديم البرهان دليل على أنّ رأيه لا يُقبل وحده، والموقف لا يذكر مخالفة المشهور.`
- `cours.md`, notion 3, ligne الفارابي. Remplacer `عقل كتاب البرهان، عقل كتاب الأخلاق، عقل كتاب النّفس، عقل ما بعد الطّبيعة` par `عقل كتاب البرهان (يقين فطريّ بالمقدّمات الضروريّة)، عقل كتاب الأخلاق (تجربة طويلة تجعل صاحبها ذا رأي في أمر بعينه)، عقل كتاب النّفس، عقل ما بعد الطّبيعة`. Cela enseigne aussi les distracteurs de `01-pratique` q2.

**M2. `04-defi` q6 (d3) : rejoue le `::: piege` du cours, notion 8, qui commente déjà « ولعلّ » et le sens de l'emprunt.** L'explication de `01-pratique` q6 donne aussi la réponse. La question reste, on change les deux autres textes.
- `cours.md` : remplacer `أحمد أمين يتكلّم عن **المنهج**، ويقول « ولعلّ » حين يفترض أنّ أصحاب النقليّة اقتبسوا من تنظيمها.` par `أحمد أمين يتكلّم عن **المنهج**: وصلت هذه العلوم مرتّبة. وهذا لا يحكم على قيمة ما فيها.`
- `01-pratique` q6, explanation : `يعلّل الكاتب بأنّ طور الأبحاث الجزئيّة قُطع عند اليونان والهند والفرس، ثمّ نُقلت هذه العلوم كاملة. فهي منقولة لا من وضع العرب وحدهم، ولم تأخذ ترتيبها عن علوم الدين واللغة.`

**M3. `04-defi` q1 : rejoue le `::: verifie` de la notion 4** (fumée → feu, « من الحدث الظاهر إلى علّته »), même tâche et même formule. Remplacer par la notion non testée. Clé `c`, d2 inchangés.
- prompt : `يرتّب الفلاسفة المسلمون قوى الإدراك « حسَب قدرتها على تجريد المادّة » (الروبي، ص 111). قوّة أولى ترى لون ثمرة أمامها، وقوّة ثانية تدرك معنى الثمرة دون صورة. أيّتهما أعلى منزلة؟`
- a (`quwa-tartib`) : `الأولى، لأنّ ما يُرى أوثق ممّا يُفهم`
- b (`quwa-tartib`) : `الأولى، لأنّ السلّم يبدأ بها قبل غيرها`
- **c (clé)** : `الثانية، لأنّها أبعد عن المادّة والحسّ`
- d (`quwa-tartib`) : `لا فرق، لأنّ كلتيهما تدرك الثمرة نفسها`
- explanation : `المعيار هو التجريد، وإدراك المعنى دون صورة أبعد عن المادّة من رؤية لون حاضر. وأن يبدأ السلّم بالحسّ يعني أنّ الحسّ أدناه لا أرفعه، والاشتراك في الموضوع لا يسوّي بين القوّتين.`

**M4. `01-pratique` q5 : type de حجّة jamais enseigné, et nom étranger au manuel.** La typologie détaillée relève du chapitre 6 ; il suffit ici de nommer les deux types de p. 116.
- option c (clé) : `شاهد قوليّ مأخوذ من نصّ القرآن`
- explanation : `الآية قول يستشهد به الكاتب على دعواه، فهي شاهد قوليّ. وشواهد المعاجم وردت في النصّ، لكنّ المذكور هنا آية.`
- `02-boss` q5, option b : `شاهد قرآنيّ يقطع الخلاف في فضل المدن على البدو`
- `cours.md`, الأنشطة الستّة, point 4 : `4. استخرج الحجج وتعرّف إلى أنواعها، ومنها « الشّاهد القولي » و« القياس المنطقيّ » (ص 116).`
- Ajouter à `parts/C05.md` et à `arabe.md` (p. 116) la phrase du manuel : « وفي استخراج الحجج إذا كانت من الشّاهد القولي أو القياس المنطقيّ ». Sinon le contrôle des citations la signalera.

**M5. `04-defi` q2 : citations sans sujet et étiquettes fausses.** « انبثقت لهم » et « فقد بدأتْ » ne disent pas de quoi on parle.
- a (clé) : `المشكلة الأولى « انبثقت لهم انبثاقا من أرض الحوادث » (محمود، ص 112)`
- c : `العلوم العقليّة « بدأتْ في الأمّة الإسلاميّة منظّمة » (أحمد أمين، ص 118)`
- étiquettes de c et d : `arabe.aqli.hujja-bila-sila` (existe déjà).

**M6. `cours.md`, notion 6, exemple, pas 3 : restriction coupée.** Le manuel p. 114 dit « لا يختلف في الجوهر… على الأقلّ في وظيفته التسويغيّة والجداليّة ».
- Remplacer `المعنيان لا يختلفان « في الجوهر »، **لأنّ** الوظيفة التسويغيّة والجداليّة مشتركة.` par `المعنيان لا يختلفان « في الجوهر »، « على الأقلّ في وظيفته التسويغيّة والجداليّة »، **لأنّ** كليهما يدافع عن قول بحجّة.`
- La fiche ne donne que « في الجوهر » : la compléter aussi.

**M7. `cours.md`, notion 5, exemple الجاحظ, pas 4 : raison absente du texte.** Mahmoud ne dit pas qu'un jugement suit ; il souligne au contraire la même ardeur des deux côtés.
- Remplacer `**لأنّ** الحكم يأتي بعد سماعهما.` par `**لأنّ** الفكرة ونقيضها يُعرضان معا « أمام عقله ».`

## MINOR

**m1. `02-boss` q3**, colonne de droite et explication (clé inchangée) :
- r1 `خبرة تتراكم مع الأيّام فيقال لصاحبها عاقل`
- r2 `حكم بديهيّ بعينه يدركه الطفل المميّز`
- r3 `قواعد سابقة للتجربة تنظّم المعرفة كلّها`
- r4 `تمييز مباشر للحقّ من الباطل`
- explanation : `تجارب مجاري الأحوال خبرة يوصف صاحبها بالعقل؛ وأنّ الاثنين أكثر من الواحد حكم بعينه يدركه الطفل المميّز؛ وعدم التناقض والسببيّة قاعدتان من المبادئ القبليّة تنظّمان كلّ معرفة، لا حكمان في شيء معيّن؛ وإصابة الحكم تمييز للحقّ من الباطل بلا قياس ولا فكر.`

**m2. `02-boss` q2** : صليبا admet aussi « العاقل هو النّاطق », il faut donc fixer le sens.
- Fin du prompt : `كيف يُسمّى هذا الرجل بهذا المعنى؟`
- Étiquettes : c → `arabe.aqli.maana-aql`, d → `arabe.aqli.ma3na-ghayr-madhkur`. L'autre fourre-tout était `04-defi` q2, réglé en M5.
- `cours.md`, notion 3, avant `::: exemple أيّ عقل هذا؟`, ajouter ce paragraphe suivi d'une ligne vide : `ولا يكفي الذكاء عند صليبا: من يستعمل فكره في الشرّ « يسمّى داهيا أو ماكرا » (ص 108).`

**m3. `02-boss` q5**, option d : étiquette → `arabe.aqli.naw3-hujja` (l'erreur porte sur le rôle de l'exemple).

**m4. `02-boss` q6**, clé d, phrase bancale : `حجاج، لأنّ الرجل فيه خصم نفسه وحَكَمها`

**m5. `04-defi` q3** : « تُؤوَّل بأكثر من وجه » donne l'option c. Prompt : `يترافع محامٍ أمام محكمة ليبرّئ متّهما، ويردّ خصمه على كلّ قرينة يقدّمها. اختر كلّ ما ينطبق على خطابه بحسب التفريق الذي عرضه صولة (ص 113).`

**m6. `04-defi` q4** : « هذا الاسم » n'a pas de référent. Le début devient `قال الغزالي عن لفظ « العقل »: « وذهل…`, le reste est inchangé.

**m7. `cours.md`**, remplacements exacts :
- Notion 2, exemple, pas 1 : `القلب مصدر العلم والجهل معا، **لأنّ** « أو » تجعلهما منه.` → `القلب مصدر العلم كما هو مصدر الجهل، **لأنّ** الثاني معطوف على الأوّل.`
- Notion 2, exemple, pas 2 (« لكنّ » est un استدراك, pas un حصر) : `**لأنّها** تحصر فهما قد يتبادر` → `**لأنّها** تستدرك على فهم قد يتبادر`
- Notion 2, verifie : `قال الجابري إنّ العقل في الأصل « عَرَضٌ ولَيْسَ جوهرا ».` → `يقول الجابري عن العقل، بعبارة المتكلّمين، إنّه « عَرَضٌ ولَيْسَ جوهرا ».`
- Notion 4 : `ومعيار الترتيب عندها «` → `ومعيار الترتيب عند الفلاسفة المسلمين، كما تنقله الروبي، «`
- Notion 6, ancrage : `"كلّ مثلّث زواياه 180 درجة"` → `"مجموع زوايا كلّ مثلّث 180 درجة"`
- Notion 7, titre du piège, sans rapport avec son contenu : `::: piege التسليم بوجود الخصم` → `::: piege ليس كلّ ما يُذكر رأيا للكاتب`
- Notion 8, exemple, pas 3 (le لأنّ ne justifiait rien) : `**لأنّ** لكلّ منها بلاطا يزخر بالعلماء.` → `**لأنّ** النصّ يجعل ازدهار العلم « نتيجة لذلك ».`
- Notion 8, méthode (le manuel dit « وخاصة في القرن الرّابع ») : `عوامل ص 119 تخصّ القرن الرابع،` → `عوامل ص 119 تخصّ القرن الرابع قبل غيره،`

Une fois M1 à M7 appliqués, plus rien ne retient ce chapitre. Aucun fichier du dépôt n'a été modifié.
