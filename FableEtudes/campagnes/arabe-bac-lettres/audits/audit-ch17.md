# Audit : `17-masrahiya-shahrazad-1`

**Verdict : ne part pas en l'état** (0 BLOCKER, 13 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues, 0 clé fausse.
- **Citations** : 104 passages entre « » contrôlés par script, aucun inventé. Les 3 absents du manuel sont des phrases d'élève dans les `piege` et `verifie`.
- **Images relues** : p. 171, 184, 187, 188, 195, 198, 201, 202, 208. Les autres pages ont été relues dans `txt/` seulement.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud17/fix17_audit.py <racine du corpus>`
- Essayé sur une copie, **non exécuté sur le dépôt**. Il vérifie tout par `assert` avant d'écrire et s'arrête si on le relance.
- Il modifie `cours.md`, `resume.md`, `quiz.json`, les 4 exercices et 1 libellé de `misconceptions.json` (même verrou qu'`addtag.py`).
- **Passer Prettier sur le chapitre juste après.**

**Moteur, sur la copie corrigée** (sans les chapitres 14, 16 et 18 à 20)
- `content:check`, `figures:check` et `qa:strict` : verts, aucun avertissement sur ce chapitre.
- `tranche --subject arabic-bac-lettres --chapters 17 --strict` : vert, clé la plus longue 0/29.
- `tranche --changed --fresh --strict-lessons` n'a rien mesuré sur la copie, qui n'a pas de base git. Sur le dépôt, il s'arrête sur `16-riwaya-shahhadh-2`, sans `quiz.json`. J'ai donc appelé la fonction du cliquet directement sur le cours : 0 constat avant et après. À relancer quand le 16 sera complet.

## MAJOR
**Cours**
1. **Exemple « فكرة تنمو في صراع » : dialogue inversé.** P. 201 (image), شهريار parle d'abord. → « 1. يقول شهريار لشهرزاد: « لا أريد أن أشعر. أريد أن أعرف ». 2. فتردّ: « تعرف ماذا ؟ ليس ثَمَّةَ ما يستحقّ المعرفة ». »
2. **Exemple « التراث » : « لم تعد القصص حيلة للنجاة فحسب » n'est pas prouvé** par la réplique, et le التمهيد p. 194 va contre. Exemple refait :
   - (1) بعث, puis « جسدًا بلا قلب » ;
   - (2) ثمّ يردّ هذا التحوّل إلى القصص نفسها، **لأنّه** يقول: « أليست قِصصُ شهرزاد قد فعلت بهذا الهمجيّ ما فعلته كتُب الأنبياء بالبشرية الأولى! » ;
   - (3) فالقصص في رأيه غيّرت سامعها. وهذا رأي الوزير وحده، **لأنّ** تمهيد النصّ الموالي يخبرنا بأنّ شهرزاد تعترف له بأنّ ما فعلته « إنقاذ لنفسها » (ص 194) ;
   - (4) الأثر: المادّة القديمة هي هي، والسؤال جديد: ماذا فعلت القصص بالملك؟
3. **« تداعي المعاني » prêté à أرسطو.** P. 187 (image), c'est l'explication du critique (« ولعلّنا نفسّر ذلك بقولنا »). Phrase refaite. **La fiche C17 porte la même erreur.**
4. **الجدار الرابع absent, التغريب jamais défini.** Ajouts :
   - « **الجدار الرابع** حدّ متخيَّل بين الخشبة والقاعة. يجعله عدنان رشيد جهة الجمهور، ويرى فيه مجالا للمشاهدين « لقطع الصلة بينهم وبين الممثّل » (ص 171). والمقصود صلة الاستسلام: لا يخضع المتفرّج لما يُعرض عليه، بل يناقشه. »
   - « والتغريب أن يُعرض المألوف في صورة غريبة تُدهش المتفرّج، فلا يذوب في الوهم. » C'est cohérent avec la définition du chapitre 19.
5. **Notions testées mais non enseignées** :
   - إيزيس et البعث, qui font la clé de `04-defi` q1 : ligne ajoutée au tableau des lectures, طرابيشي p. 191.
   - البطل المأسويّ, nécessaire à `04-defi` q4 : « يعاركون أقدارهم », « مجدُهم أنّهم حاولوا انتزاع مصيرهم من يد القدر » (ص 198).

**Questions**

6. **`quiz` q4** rejoue l'étape 3 de l'exemple « جسد / قلب ». Remplacée :
   - Énoncé : تسأل شهرزاد شهريار: « لِمَ لا تريد أن ترى فِيَّ امرأةً ككلّ النساء ذات أب وأُمّ وماضٍ معروف ؟ »، فيجيب: « أنتِ لست امرأة ككلّ النساء » (ص 201). ما الفرق بين نظرتيهما؟
   - **a تذكّره بوجهها الإنسانيّ، وهو يطلب ما وراءه** / b تقول إنّها لغز، وهو يراها امرأة عاديّة / c تقرّ بأنّها قلب كبير، وهو يراها جسدا جميلا / d تخفي عنه نسبها، وهو يسألها عن اسم أبيها
7. **`01-pratique` q3** : « ديكورا » dans l'énoncé donnait la clé « الديكور الرمزيّ ». Remplacée par un cas (أزمة موظّف في أيّامنا, dans un قصر خليفة).
8. **`01-pratique` q5** : l'extrait seul ne disait pas qui interroge. L'énoncé cite maintenant « يجيب من ؟ »، « الملك » et demande le سبيل. Clé b : « السحر الذي يلجأ إليه الملك ».
9. **`02-boss` q3** : la clé recopiait « لأنك تجهلني ». → « أنّ معرفته بسرّها قد تُذهب ما يحميها ».
10. **`02-boss` q5** : العلم et جمال étaient dans l'énoncé et dans la clé. Remplacée par « ثقْ أنّ منْ ملكَ في حجرته امرأة جميلة فقد ملك الدنيا كلّها في حجرته » (ص 208). Clé d : « يجعل السفر بلا داع لأنّ الجمال حاضر ».
11. **`03-revision` q2, q3 et q4** reprenaient les citations déjà commentées dans le cours. Remplacées :
    - q2 : السجاليّ sur la dispute de قمر et شهريار (p. 208-209) ;
    - q3 : un élève soumet le cœur à la preuve ;
    - q4 : « معنى التجديد عندي ليس الإلغاء ولكن الإضافة » (ص 184).
12. **`03-revision` q1** : « يطيل » donnait « طرادة », et الوعي المأسويّ n'était testé que par un plan. Nouvelle question sur « إنّي براءٌ من الآدميّة . براء من القلب » (ص 201). Clé c : « أنّه يرفض بإرادته ما تأسف لفقده ».
13. **`04-defi` q6** : distracteurs contraires au texte, énoncé trop indirect. Réécrite :
    - Énoncé : يقول معلوف إنّ شهريار « لم يكسر طَوْقَ العقل وينطلقْ في مغامرة من حبّ أو عمل » (ص 205). فيعترض تلميذ بأنّ الملك يسافر في المنظر الثالث. أيّ ردّ يدافع عن رأي معلوف، ويصدّقه كلام الملك هناك (ص 207-208)؟
    - a يسافر لأنّ حبّ امرأة بعيدة يدعوه / b يسافر ليجد ساحرا أقدر من ساحره / c يسافر ليستريح من عناء طلب العلم / **d يسافر طلبا للحقائق ويهجر محبّيه**

## MINOR (tous dans le script)
- `quiz` q1 : trop proche de l'exemple « تصنيف عرض », scénario changé.
- `01-pratique` q2 et q6, `02-boss` q1, q2 et q6 : clés courtes, distracteurs absurdes ou gonflés (« بكثير »، « جدّا »), étiquettes de `02-boss` q1 c et q2 d.
- `04-defi` q1, q3 et q4 : étiquettes inadaptées. Remplacées par `arabe.aqli.utruha-mudadda`, `hujja-bila-sila` et `khutta-ghayr-mutadarrija`, qui existent déjà.
- **Ordre des سبل** : « قتل، فسحر، فسؤال » n'est pas établi, puisqu'il dit « لقد أيِست منك » dès la p. 195. → « قتل وسحر وسؤال، ثمّ رحيل ».
- « خوف من يقترب من القصر » : la scène se passe devant la maison du sorcier. Corrigé, ainsi que l'ouverture (« يُرفع الستار على عبد وجلاّد »).
- « نقّاد يسألون: أهو بطل » : seul معلوف le dit. Corrigé dans le cours et le résumé.
- Types de dialogue ajoutés : ثنائيّ، فرديّ، سوء التفاهم، جدليّ، تعليميّ. Le manuel ne définit pas les trois derniers : j'ai mis une définition d'usage courant.

## Réponses à tes autres points
- **`02-boss` q4** : une seule réponse tient. Clé trop vague et la plus courte → « يجعله كاشفا عن قائله لا عنها ».
- **`04-defi` q3 et q5** : une seule réponse défendable dans les deux. Seules les étiquettes de q3 changent.
- **`04-defi` q4** : ce n'est pas un rappel, le cours ne donne pas ce plan. L'ordre était presque unique ; il l'est maintenant :
  - « أ) إثبات هذا الوعي، بعد تعريفه، بشاهد من كلام شهريار »
  - « ب) حكم تأليفيّ يستند إلى نتيجة الاختبار »
  - « د) اختبار ما ينقص الوعي الذي أثبتناه ليصير بطولة »
- **Classique / épique** : définitions exactes, تطهير et تغريب non confondus. Il manquait le lien entre « الدراميّ » (أرسطو) et « الكلاسيكيّ » : phrase ajoutée.
- **Élève qui étudie جابر** : paragraphe d'orientation ajouté, il indique les quatre sections utiles.
- **Répliques** : locuteurs et destinataires justes partout. L'erreur de la p. 204 n'est pas reprise.
- **Symboles et meurtres** : lectures attribuées, aucune équivalence absolue, ton sobre.
- **Chapitre 18** : rien du retour ni de la fin, rien de réclamé qui lui appartienne.
- **Étiquettes `arabe.masrah.*`** : les 11 sont justes dans les trois langues et réutilisables. Un seul mot changé : fr « purification » → « catharsis ».

**Reste ouvert, dans la fiche C17** (hors de mon script) :
- p. 187 : séparer ce que dit أرسطو de l'explication du critique ;
- p. 201 : « الأطروحتان » donne شهرزاد avant شهريار, d'où l'inversion du cours.
