# Audit — arabe-bac, missions d'examen des chapitres 14 et 15

Auditeur indépendant (contexte vierge), 2026-12-25. Six missions, 34 questions. Issue : 3 bloquants et des mineurs corrigés ; contre-vérification sans bloquant, ses 2 mineurs appliqués avec le texte exact de l'auditeur.

# Audit de 6 missions d'examen (ch14 et ch15) : les 6 sont À CORRIGER, aucune clé fausse

| Mission | Verdict | Questions résolues | Divergences | BLOQUANT | MINEUR |
|---|---|---|---|---|---|
| ch14/05 · 2010 principale | À CORRIGER | 5 | 0 | 0 | Q3, Q4 |
| ch14/06 · 2013 principale | À CORRIGER | 6 | 0 | 2 (Q5, Q6) | Q2, Q3 |
| ch14/07 · 2014 contrôle | À CORRIGER | 6 | 0 | 0 | Q2, Q3, Q6 |
| ch14/08 · 2016 principale | À CORRIGER | 6 | 0 | 1 (Q6) | Q1, Q2, Q4, Q5 |
| ch14/09 · 2018 principale | À CORRIGER | 6 | 0 | 0 | Q1 à Q6 |
| ch15/05 · 2017 principale | À CORRIGER | 5 | 0 | 0 | Q2, Q4, Q5 |

**Contrôles faits**
- **Aveugle** : 34 questions résolues. Deux entorses : un affichage m'a montré avant résolution la clé de 2010 Q1 et des étiquettes de distracteurs de 2017 Q5. Je les ai rejugées sur le texte.
- **Images** : les 18 pages des six sujets sont ouvertes. Titres, sessions, auteurs et ouvrages sont exacts.
- **Citations** : comparées par script aux transcriptions, tashkeel compris. Aucun écart.
- **Doublons** : aucun doublon net avec les quiz et exercices 01-04 des ch14 et ch15, d'après leurs énoncés.
- **Mes remplacements** : appliqués à une copie. Chaque ancien texte y est unique, les citations sont conformes, `lot-lint` donne 0 point.
- **Non fait** : `content:check`, `content:qa`, rendu Chromium. Rien n'est modifié dans le dépôt.

**Pour appliquer** :
- `python3 /tmp/claude-0/s/651986644415/scratchpad/audM5fix.py /home/user/yahia-quest-content/content/arabe-bac` écrit tous les remplacements ci-dessous dans les six fichiers.
- La copie déjà corrigée est dans `/tmp/claude-0/s/651986644415/scratchpad/audM5/` (sous-dossiers `14-…/exercices` et `15-…/exercices`, six fichiers seulement).

## Doutes de l'auteur
1. **2018 Q4 : honnête, une seule réponse.**
   - L'image confirme que « إدراكاً » est le seul accusatif du 3ᵉ paragraphe. Le sujet parle pourtant de « تواتر » et exige deux modèles ; il suppose donc la définition large du manuel (ch15, ص 244).
   - « مفردةً » (حال) et « بسياسةٍ » ne sont pas défendables.
   - Le manuel donne la fonction au « مركّب » entier, pas au nom au génitif : l'énoncé doit le dire (voir Q4).
2. **2018 Q5 : réunir التعريف et السلطة est juste.** Aucune option ne propose l'un des deux seul. En revanche, les distracteurs sont trop absurdes pour une d3 (voir Q5).
3. **2017 Q3 : validé tel quel.** Les quatre types sont définis dans l'énoncé et « المثال » n'est pas proposé : pas de seconde réponse.
4. **Lectures de l'auteur**
   - **2017 Q2** : bornes acceptables. Elles sont données, l'élève ne les devine pas. Il faut seulement écrire « يمكن تقسيم ».
   - **2016 Q6** : la formulation est bonne, mais un distracteur est aussi une thèse réfutée. BLOQUANT.
5. **2013 Q1 (official Q2) : validé.** La fonction de « مثلما » (expliquer ou persuader) se discute ; ne tester que le sens est prudent.

**Ressemblance des cinq missions du ch14 : acceptable.** Les cinq ouvrent par un appariement d1, trois demandent des unités à titrer, quatre finissent par une « وضعيّة للتّمرين ». Mais les textes et les idées diffèrent, et les appariements suivent les questions officielles. Seul « يقولُ مسؤول » (2013 Q6) rappelait l'exercice 02 Q1 ; je le change.

---

## ch14/05 · 2010 principale
**Q3 · MINEUR** : l'explication attribue au camp adverse deux idées absentes de l'énoncé.
- Explication : remplacer `ورفضُ الحدِّ من الحرّيّةِ وكفاحُ الإنسانِ من أجلِها حجّتانِ للموقفِ المقابلِ لا لهم.` par `ورفضُ الحدِّ من الحرّيّةِ وكفاحُ الإنسانِ من أجلِها لا يردانِ في كلامِهم، وهما يخدمانِ من يدافعُ عن البحثِ لا من يعترضُ عليه.`

**Q4 · MINEUR** : « تكامل » est contredit par « المتقابلين » dans l'énoncé ; b et d tombent à vue.
- b : `«اعتراضاتٍ»، «تُهدِّدُ»، «خطر»، «المعارضون»: العلاقةُ تباينٌ في الاختصاص`
- d : `«الطّبِّ»، «الهندسةِ»، «البُحوثِ»، «مورّثاتِ»: العلاقةُ تباينٌ في الاختصاص`
- Explication : remplacer `والتّكاملُ ينقضُه أنّ كلَّ طرفٍ يردُّ ما يطلبُه الآخر.` par `واختلافُ الاختصاصِ ليس ما يفرّقُهما، بل موقفُهما من مواصلةِ التّجارب.`

Q1, Q2, Q5 : RAS.

## ch14/06 · 2013 principale
**Q5 · BLOQUANT** : clé non prouvée. « مبدأٌ تغذّيه الممارسة » : le texte ne le dit pas, la pratique y est approfondie par les institutions. Et d répète mot pour mot ce que l'énoncé nie.
- b (clé) : `الديمقراطيّةُ في عصرِنا ضرورةٌ: مبدأً وممارسةً`
- d : `الديمقراطيّةُ من الماضي إلى الحاضر: تاريخُ فكرة`

**Q6 · BLOQUANT** : dans la clé, « وتقوّيها » n'est pas prouvé. « من قولِه » peut désigner le responsable. L'explication cite un passage absent.
- Énoncé : `يقولُ مسؤول: «` → `يقولُ متدخّلٌ في ندوة: «`
- Énoncé : `ما الرّدُّ المستنتَجُ من قولِه؟` → `ما الرّدُّ المستنتَجُ من قولَي الجابري؟`
- d (clé) : `إقرارُ الحقوقِ لا ينتظرُ الهيئات، لأنّ ممارسةَ الحقوقِ هي الّتي تُنشئُ الهيئات`
- Explication : `والاستغناءُ عنها يخالفُ قولَه إنّ قيامَها جزءٌ من الديمقراطيّةِ وإنّها تعمّقُ الممارسة.` → `والاستغناءُ عنها يخالفُ قولَه إنّ الديمقراطيّةَ تُمارَسُ فيها وبواسطتِها.`

**Q2 · MINEUR** : e est seule à porter des guillemets et cite un mot absent de l'énoncé ; l'explication livre Q4 (« توجّهُ المنافسة »).
- e : `تجعلُ الحكمَ للفئةِ الأكثرِ عددًا`
- Explication entière : `تمكينُ الأفرادِ وشرعيّةُ الحاكمين منفعتانِ مصرَّحٌ بهما في «من جهة (...) من جهة أخرى»، والسّلميّةُ في تنظيمِ العلاقاتِ مذكورةٌ في القولِ الثّاني. أمّا إنهاءُ كلِّ منافسةٍ فلا يقولُه: هي تنظّمُ العلاقاتِ ولا تمحو ما فيها. وغلبةُ الأكثرِ عددًا معنًى شائعٌ عن الديمقراطيّةِ لا يذكرُه القولان.`

**Q3 · MINEUR** : critère de tri non donné ; la citation d est coupée au milieu de sa construction.
- Énoncé : `يميّزُ الجابري بين الديمقراطيّةِ مبدأً والديمقراطيّةِ ممارسةً (د. محمد` → `يميّزُ الجابري بين الديمقراطيّةِ مبدأً، أي فكرةً يُنظَرُ إليها في ذاتِها، والديمقراطيّةِ ممارسةً، أي فعلًا يجري بين النّاس (د. محمد`
- d : `«تَنْشَأُ مؤسّساتُ المجتمع المدنيّ»`
- Explication : `الممارسةُ فعلٌ يقعُ في المجتمعِ وعبرَ مؤسّساتِه ويتعمّقُ بانتشارِها، ولذلك تخصُّها العباراتُ الثّلاثُ الّتي تذكرُ الإتمامَ ونشأةَ المؤسّساتِ وتغلغلَها.` → `الممارسةُ فعلٌ يقعُ في المجتمعِ وعبرَ مؤسّساتِه، ولذلك تخصُّها العباراتُ الّتي تذكرُ الإتمامَ ونشأةَ المؤسّسات.`

Q1, Q4 : RAS.

## ch14/07 · 2014 contrôle
**Q2 · MINEUR (typographie)** : `الأجورِ،وعلى` → `الأجورِ، وعلى` (espace manquante dans l'imprimé).

**Q3 · MINEUR** : « ذلك التغيير » sans antécédent ; le passage cité ne nomme pas la mondialisation, dont parlent trois options ; « و«فالتقدّمُ » est boiteux.
- Énoncé : `يقولُ الرشدان: «لذا وجبَ` → `يقولُ الرشدان: «تعيشُ الدولُ العربيّةُ بِسَبَبِ العولمةِ تحدّياتٍ اجتماعيةً كبيرةً خلالَ هذا القرنِ»، ثمّ: «لذا وجبَ`
- Énoncé : `بدورها»، و«فالتقدّمُ` → `بدورها»، ويضيف: «فالتقدّمُ`

**Q6 · MINEUR** : c et d parlent de la formation, absente de l'énoncé.
- Énoncé : `ويدعو الأنظمةَ التربويّةَ إلى وضعِ برامج «لمسايرةِ` → `ويدعو الأنظمةَ التربويّةَ إلى إعدادِ الأفرادِ والعمّالِ «وتأهيلهم عبر التدريبِ والتعليمِ الموجّهِ، لمسايرةِ`

Q1, Q4, Q5 : RAS.

## ch14/08 · 2016 principale
**Q6 · BLOQUANT : seconde réponse défendable.** c (« لا يُعرفُ من طاقاتِه شيءٌ يُذكر ») est aussi réfutée par le texte : « أثبتت الدراسات القليلة (...) وجود طاقات جادّة ». La question doit en outre porter sur le passage cité.
- Énoncé : `يدافعُ الكاتبُ عن أطروحةٍ صريحة، فما الأطروحةُ الّتي يدحضُها ضمنيًّا؟` → `أيُّ أطروحةٍ يدحضُها هذا الكلامُ ضمنيًّا؟`
- c : `مشكلاتُ العملِ والسّكنِ من أسبابِ رفضِ الشّبابِ تلك السّياسات، فلا لومَ عليه في رفضِها`
- Explication entière : `المدحوضةُ نقيضُ ما يثبتُه: يثبتُ أنّ الرّفضَ ليس غايةً وأنّ حمايةَ المجتمعِ تحتاجُ إلى العلمِ والعقل، فالمدحوضُ أنّ الرّفضَ يكفي. أمّا الجمعُ بين حقِّ الرّفضِ والبناءِ بالعلمِ فرأيُ الكاتبِ نفسِه، ورفعُ اللّومِ عن الشّبابِ يوافقُ قولَه إنّ الرّفضَ «حقٌّ مشروعٌ»، وما أعقبَ ثوراتِ الغربِ والشّرقِ يقوّي دعوتَه إلى العلمِ ولا يعارضُها.`

**Q2 · MINEUR (à faire)** : r1 inverse le sens (« ما تعقبُه الثّورات » = ce que les révolutions suivent). « سيرورة الحجاج » n'apparaît dans aucun cours d'arabe-bac.
- r1 : `سيرورةُ الحجاج: قدراتُ الشّبابِ وما أعقبَ الثّوراتِ في العالم`
- Énoncé : `إلى أطروحةٍ وسيرورةِ حجاجٍ واستنتاج.` → `إلى أطروحةٍ (الرّأيُ المدافَعُ عنه) وسيرورةِ حجاجٍ (ما يسندُه من أدلّةٍ وأمثلة) واستنتاج.`

**Q5 · MINEUR** : la clé est seule nuancée (« في الغالب ») ; b est une caricature (« أذكى »).
- b, avec l'étiquette `arabe.tafsir.sabab-nati2a-maqlub` : `إثباتُ أنّ الثّوراتِ العلميّةَ في هذه البلدانِ مهّدتْ لتغييرِ الحكمِ فيها`
- d (étiquette gardée) : `بيانُ أنّ تغييرَ الحكمِ يكفي غالبًا لنهضةِ البلادِ دونَ علم`
- Explication entière : `الأمثلةُ تسندُ قولَه إنّ الغالبيّةَ العظمى من الثّوراتِ أعقبتْها ثوراتٌ علميّة. والفعلُ «أعقبتها» يجعلُ العلميّةَ تاليةً للسّياسيّةِ لا ممهِّدةً لها، واقترانُ النّهوضِ بها ينقضُ القولَ بنهضةٍ دونَ علم. ولا دعوةَ في كلامِه إلى الهجرة.`

**Q4 · MINEUR** : c est seule à porter « (...) ».
- c : `«مطالبٌ اليومَ بتطوير قدراته العلميّة»`

**Q1 · MINEUR** : un nom n'est pas le « مرادف » d'un adjectif ou d'un verbe.
- Énoncé : `صِلْ كلَّ كلمةٍ بالمعنى الّذي يرادفُها في السّياق.` → `صِلْ كلَّ كلمةٍ بالمعنى الّذي تحملُه في السّياق.`

Q3 : RAS.

## ch14/09 · 2018 principale
**Q5 · MINEUR (à faire)** : distracteurs éliminables à vue (« حكاية », « حكمةٌ قديمةٌ تعظُ الحكّام ») ; le rôle du chiffre n'est pas prouvé par l'énoncé. Je propose un croisement types × rôles.
- Énoncé : `من نصِّ جريسات حجّتان، الأولى:` → `من نصِّ جريسات في الفسادِ حجّتان، الأولى:`
- Énoncé : `والثّانية: «ففي` → `والثّانية، بعدَ قولِه «وليست الدولُ العربيّةُ الحديثةُ بِمَنْأَى عن ذلك»: «ففي`
- a (étiquette gardée) : `الأولى حكمةٌ سائرةٌ تضبطُ المفهوم، والثّانيةُ تجربةٌ للكاتبِ تثبتُ أنّ الدّاءَ يصيبُ العربَ أيضًا`
- b (sans étiquette) : `الأولى تعريفٌ من هيئةٍ مختصّةٍ يعدّدُ نتائجَ الفساد، والثّانيةُ أرقامٌ تثبتُ أنّ الدّاءَ محصورٌ في العرب`
- c (**retirer** l'étiquette, deux erreurs) : `الأولى حكمةٌ سائرةٌ تعدّدُ نتائجَ الفساد، والثّانيةُ تجربةٌ للكاتبِ تثبتُ أنّ الدّاءَ محصورٌ في العرب`
- d (clé) : `الأولى تعريفٌ من هيئةٍ مختصّةٍ يضبطُ المفهوم، والثّانيةُ أرقامٌ تثبتُ أنّ الدّاءَ يصيبُ العربَ أيضًا`
- Explication entière : `الأولى تقولُ ما الفسادُ على لسانِ منظّمةٍ معنيّةٍ به، فقوّتُها من التّعريفِ ومن مكانةِ صاحبِه. والثّانيةُ أرقامٌ عن سنةٍ بعينِها تدعمُ قولَه إنّ الدولَ العربيّةَ ليستْ بمنأى. ولا حكمةَ متوارثةً في الأولى ولا تجربةً شخصيّةً في الثّانية، والتّعريفُ لا يذكرُ ما ينتجُ عن الفساد، ووجودُ ثلاثِ دولٍ عربيّةٍ في أدنى السّلّمِ لا يعني أنّ غيرَ العربِ سالمون.`

**Q2 · MINEUR** : la clé est la seule option à titres après « : » ; « سيرورة الحجاج » non glosée ; d date un chiffre absent de l'énoncé. La clé (a) ne change pas.
- Énoncé : `قامَ النّصُّ على أطروحةٍ وسيرورةِ حجاج.` → `قامَ النّصُّ على أطروحةٍ وسيرورةِ حجاج (مسارُ الشّرحِ والتّدليلِ عليها).`
- b : `الأطروحةُ التّعريف: معنى الفساد؛ والسّيرورةُ ما بعدَه مباشرةً: وجوهُه ونتائجُه وأرقامُه`
- c : `الأطروحةُ آخرُ النّصّ: سبلُ مقاومةِ الفساد؛ والسّيرورةُ الفقرةُ الأولى: إعلانُ خطرِه`
- d : `الأطروحةُ الأرقام: انتشارُ الفساد؛ والسّيرورةُ ما قبلَها: تعريفُه ثمّ وجوهُه ونتائجُه`

**Q4 · MINEUR** : définition à aligner sur le manuel.
- Énoncé : `المفعولُ لأجلِه يبيّنُ سببَ الفعلِ أو غايتَه، ويكونُ مصدرًا منصوبًا أو مصدرًا مجرورًا بحرفِ تعليلٍ كاللّام.` → `المفعولُ لأجلِه، كما يعرّفُه الكتابُ المدرسيّ، يبيّنُ سببَ الفعلِ أو غايتَه، ويكونُ مصدرًا منصوبًا أو مركّبًا بحرفِ جرٍّ يفيدُ التّعليلَ كاللّام.`

**Q6 · MINEUR** : c (« إلغاءُ القضاء ») s'élimine à vue.
- c : `ينقصُه تخفيفُ العقوبة، فالتّربيةُ والتّعاونُ يغنيانِ عن عملِ القضاءِ والإدارة`
- Explication : `أو إلغاءُ القضاءِ لصالحِ التّربية` → `أو الاستغناءُ عن القضاءِ والإدارة`

**Q3 · MINEUR** : « يشملُها » sans antécédent.
- Énoncé : `و«بميثاقٍ يشملُها جميعًا»` → `و«تتعهّدُ فيها الدولُ العربيّةُ بميثاقٍ يشملُها جميعًا»`

**Q1 · MINEUR** : même défaut que 2016 Q1.
- Énoncé : `صِلْ كلَّ كلمةٍ بالمعنى الّذي يرادفُها حسبَ السّياق.` → `صِلْ كلَّ كلمةٍ بالمعنى الّذي تحملُه في السّياق.`

## ch15/05 · 2017 principale
**Q2 · MINEUR** : les bornes sont une lecture, à annoncer comme telle.
- Énoncé : `يقومُ نصُّ مندور على ثلاثةِ مقاطعَ مطالعُها:` → `يمكنُ تقسيمُ نصِّ مندور إلى ثلاثةِ مقاطعَ مطالعُها:`

**Q4 · MINEUR** : r3 contient « قد » et paraphrase « آن الأوان » ; l'appariement se fait par le mot.
- r3 : `توكيدٌ لأمرٍ يراه الكاتبُ حاصلًا`

**Q5 · MINEUR** : l'explication s'appuie sur « الوهم », absent de l'énoncé.
- Explication : `أمّا الأخذُ بحجّةِ التراثِ فهو الوهمُ الّذي يرفضُه` → `أمّا الأخذُ بحجّةِ التراثِ فينفيه قولُه «ليس من الحقّ أو المصلحة»`

Q1, Q3 : RAS.

---

**Après application** : relancer les gates du moteur sur les six fichiers.
## Contre-vérification

# Contre-audit des 6 missions (commit 75e284e01) : aucun BLOQUANT restant, 2 MINEURS, tous deux manqués par moi au premier passage

| Mission | Verdict | Reste |
|---|---|---|
| ch14/05 · 2010 principale | **PASSE** | rien |
| ch14/06 · 2013 principale | **À CORRIGER** | 1 MINEUR (Q5) |
| ch14/07 · 2014 contrôle | **PASSE** | rien |
| ch14/08 · 2016 principale | **PASSE** | rien |
| ch14/09 · 2018 principale | **À CORRIGER** | 1 MINEUR (Q4) |
| ch15/05 · 2017 principale | **PASSE** | rien |

J'ai comparé les fichiers actuels champ par champ à mes textes. Les seules différences sont les deux que tu cites. Les citations sont conformes aux transcriptions, tashkeel compris, et `lot-lint` donne 0 point. J'ai relu surtout les questions modifiées, et je connaissais déjà les clés : ce n'est pas une seconde résolution à l'aveugle.

## Textes de l'auteur : je retiens les deux
- **2016 Q6, option c** : non réfutée. Le passage l'affirme même (« السياسات الفاشلة حقٌّ مشروعٌ »). Elle est meilleure que la mienne, qui invoquait le travail et le logement, absents de l'énoncé. L'explication lui convient sans retouche, et b reste la seule thèse contraire au passage.
- **2018 Q5, énoncé** : citation exacte et continue, points de suspension compris. Elle ne donne pas la clé : elle prouve le rôle du chiffre et réfute « محصورٌ في العرب » (b et c). Il reste à choisir le type de chaque preuve entre a et d. Ma version laissait cette réfutation à déduire ; celle-ci est meilleure.

## Bloquants et distracteurs neufs
- **2013 Q5 et Q6, 2016 Q6** : les trois bloquants sont levés, sans seconde réponse défendable.
- **2016 Q5** : b est réfutée par « أعقبتها ». « غالبًا » dans d fait que la clé n'est plus seule nuancée.
- **2018 Q2** : seule a couvre tout le texte. b et d laissent de côté le premier paragraphe et les solutions, c tout le milieu.
- **2018 Q5** : la clé n'est ni la plus longue ni la plus courte.

## Ce qui reste

**2013 Q5, énoncé · MINEUR** : a (« مؤسّسات المجتمع المدنيّ ») et c (« حقّ المريض ») reprennent deux passages que l'énoncé ne cite pas, et l'explication s'appuie dessus.
- Remplacer `ثمّ «إنّ الممارسةَ` par `ثمّ «تماما مثلما أنّ حقَّ المريض في الشفاء سابقٌ على توافر ما يتمّ به الشفاءُ»، ثمّ حديثٌ عن «مؤسّسات المجتمع المدنيّ»، ثمّ «إنّ الممارسةَ`

**2018 Q4, explication · MINEUR** : elle dit encore « مصدرٌ مجرور », alors que l'énoncé corrigé définit la seconde forme comme un « مركّب ».
- Remplacer `و«لمعالجةِ» مصدرٌ مجرورٌ باللّامِ يبيّنُ` par `و«لمعالجةِ المشكلةِ» مركّبٌ بلامِ التّعليلِ يبيّنُ`

Ces deux remplacements sont testés sur une copie : ancien texte unique, citations conformes, `lot-lint` à 0 point.
- Pour les appliquer : `python3 /tmp/claude-0/s/651986644415/scratchpad/audM5b.py /home/user/yahia-quest-content/content/arabe-bac`
- Copie à jour : `/tmp/claude-0/s/651986644415/scratchpad/audM5/`

Appliqués tels quels, les six missions **passent** sans nouvel audit. Je n'ai pas lancé `content:check`, `content:qa` ni le rendu Chromium. Je n'ai rien modifié dans le dépôt.