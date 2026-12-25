# Audit — missions d'examen des chapitres 09, 10 et 11 (2011p, 2009p, 2013c, 2017c)

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 5 bloquants et les mineurs de 17 questions corrigés ; la contre-vérification a laissé 6 mineurs, appliqués avec le texte exact de l'auditeur → les quatre PASSENT.

# Audit de 4 missions d'examen (arabe-bac) : les 4 sont À CORRIGER, aucune clé fausse

| Mission | Verdict | Questions résolues | Divergences | BLOQUANT | Questions avec MINEUR |
|---|---|---|---|---|---|
| ch09/05 · 2011 principale | À CORRIGER | 6 | 0 | 1 (Q2) | 4 |
| ch10/05 · 2009 principale | À CORRIGER | 6 | 0 | 0 | 5 |
| ch10/06 · 2013 contrôle | À CORRIGER | 6 | 0 | 2 (Q4, Q6) | 2 |
| ch11/05 · 2017 contrôle | À CORRIGER | 7 | 0 | 2 (Q1, Q5) | 5 |

**Contrôles faits**
- **Images** : les 10 pages des quatre sujets ont été ouvertes. Titres, sessions, auteurs et ouvrages sont exacts.
- **Citations** : comparées par script aux transcriptions, lettres et tashkeel. Aucun écart, hors guillemets internes de 2009 Q3.
- **Doublons** : aucun doublon net avec les exercices et quiz 01-04, d'après leurs énoncés. Pour ch10 et ch11, je n'ai fait qu'une recherche par mots-clés.
- **Mes remplacements** : appliqués à une copie hors dépôt, citations et longueurs recontrôlées, `lot-lint` à 0 point.
- **Non fait** : `content:check`, `content:qa` et rendu Chromium. Rien n'est modifié dans le dépôt.

**Pour appliquer** : `/tmp/claude-0/s/651986644415/scratchpad/audM3fix.py` contient tous les remplacements ci-dessous. Il écrit dans la copie `/tmp/claude-0/s/651986644415/scratchpad/audM3/arabe-bac/`, à comparer au dépôt.

## Les trois doutes de l'auteur
- **2017 Q4 officielle** : choix validé. Les deux voies sont explicites (« بواسطة الحروب أحيانا (...) بواسطة انتقال التكنولوجيا والعلوم أحيانا أخرى »). La « نتيجة » admet plusieurs réponses ; mieux vaut la laisser.
- **2013, « سيف ذو حدّين »** : il est juste de bâtir la question sur le texte, qui le dit du danger. La clé contredit pourtant le texte (voir Q6).
- **2013 Q1 officielle, thèse** : confirmée. Danger ou défi, puis renaissance culturelle comme première condition de la riposte. L'énoncé doit seulement relier la révolution informatique à la mondialisation (voir Q5).

---

## ch09/05 · 2011 principale

**Q2 · BLOQUANT : « عائق » n'est pas prouvé.** L'énoncé coupe « تُقدِّمُ صورةً مُشوَّهَةً », que l'explication invoque.
Autres défauts :
- « النّديُّ » sans chadda sur le د se lit « humide ».
- « يأتي من الآخر » recopie « آتِيَةٍ من الغيْرِ ».
- La phrase sur la « خطّة » donne la clé de Q4.

Remplacements :
- Énoncé : remplacer `«ولنا في هذا المَجَال قصّةٌ طويلةٌ معَ وسائل الإعلامِ الغرْبيَّةِ» ثمّ «ينبغي أن يستنِدَ إلى خطَّةٍ مدْروسَةٍ»` par `«وسائل الإعلامِ الغرْبيَّةِ الَّتي ما فَتِئَتْ تُقدِّمُ صورةً مُشوَّهَةً عن العربِ»`
- l2 : `«وسائل الإعلامِ الغرْبيَّةِ»`
- r1 : `التزامٌ تجاهَ أنفسِنا يقتضي الاستفادةَ ممّا عندَ الآخر`
- r2 : `ما يقومُ عليه اللّقاءُ بين نِدَّين`
- r3 : `عائقٌ خارجيٌّ يفسدُ نظرةَ النّاسِ إلينا`
- Explication : `المقطعُ الّذي يعرّفُ الحوارَ المتكافئَ بالتّجاوزِ يضبطُ أساسَه. والحديثُ عن إعلامٍ يشوّهُ الصّورةَ يعرضُ عائقًا يأتي من خارجِنا. وجعلُ الحوارِ مسؤوليّةً إزاءَ الذّاتِ يجعلُه التزامًا غايتُه إغناءُ معرفتِنا بما عندَ غيرِنا.`

**Q1 · MINEUR : « الغيريّة » non glosée, et accusatif cité en position de génitif.**
- Énoncé : remplacer `بتصرّف). في النّصِّ مقابلةٌ` par `بتصرّف) (الغيريّة: كونُ الآخرِ مختلفًا عنّا). في النّصِّ مقابلةٌ`
- Explication : remplacer `يُرادُ نقلُ «الغيْرِيَّةَ» إليه` par `يُرادُ نقلُ الغيريّةِ إليه`

**Q3 · MINEUR : l'explication donne la clé de Q5** (« لا تنكرُ أنّ التّفتّحَ شرط… »).
- Explication : `«إذن» تستنتجُ ممّا سبقَها. و«لا (...) فَحَسْب» تنفي الاقتصارَ على ما ذُكر. و«بلْ» تأتي بعدَ هذا النّفيِ بوجهٍ مضاف.`

**Q4 · MINEUR : la clé ajoute « صبورٍ طويلِ الأمدِ يقصدُ الإقناع », absent du passage cité.**
- c (clé) : `أن يُمهَّدَ له بإعدادٍ يراعي أنّ الآخرَ قد لا يفهمُنا`

**Q6 · MINEUR (à faire) : distracteurs trop faibles pour une d3.**
- a contredit tout le texte.
- b porte une étiquette mais cumule deux erreurs, et « عمدًا » n'est pas cité.
- c invoque « التّاريخ », absent de l'énoncé.
- « تُقدِّمُ صورةً » a perdu son sujet.

Remplacements :
- Énoncé : remplacer `«الإعلامَ يلعبُ دوْرًا خطيرًا»، «تُقدِّمُ صورةً مُشوَّهَةً عن العربِ»` par `«وسائل الإعلامِ الغرْبيَّةِ الَّتي ما فَتِئَتْ تُقدِّمُ صورةً مُشوَّهَةً عن العربِ»`
- a : `الحوارُ المتكافئُ تجاوزٌ ونظرةٌ إيجابيّةٌ للآخر، تكفيه العفويّةُ أمامَ التّشويه، وهو مسؤوليّةٌ توجبُ التّفتّح`
- b (étiquette gardée) : `الإعلامُ الغربيُّ يشوّهُ صورةَ العرب، وهذا لبُّ النّصّ، وما ذُكرَ من مفهومِ الحوارِ ومسؤوليّتِه تمهيدٌ له`
- c : `الحوارُ مسؤوليّةٌ توجبُ قبولَ كلِّ ما يأتي من الآخر، ثمّ هو خطّةٌ أمامَ التّشويه، وآخرُه نظرةٌ إيجابيّةٌ إليه`
- Explication : `التّلخيصُ الأمينُ يحفظُ المراحلَ بترتيبِها دونَ زيادة. والاكتفاءُ بالعفويّةِ ينقضُه قولُه «لا يُمكنُ أن يكونَ مُرْتَجَلاً». وجعلُ الإعلامِ لبَّ الكلامِ يرفعُ عائقًا واحدًا إلى منزلةِ الفكرةِ العامّة. وقبولُ كلِّ ما يأتي من الآخرِ يخالفُ «ما يمكِنُ قَبُولُه»، والبدءُ بالمسؤوليّةِ يقلبُ ترتيبَ النّصّ.`

**Q5 : RAS.**

---

## ch10/05 · 2009 principale

**Q2 · MINEUR : l'explication s'appuie sur un passage non cité et livre une étape de l'ordre de Q5.**
- Explication : `السّببُ مصرّحٌ به بعدَ اللّام في «لاكتشافها». أمّا زوالُ الموروثِ فلا يقولُه المقطع: الّذي تزعزعَ هو الاعتزازُ بما عندَ الشّعوب، لا ما عندَها. وتقليدُ الغربِ ورفضُه أن يُؤخذَ من علومِه لا ذكرَ لهما في المقطع.`

**Q3 · MINEUR : « الصّدمةَ » sans référent.**
- Énoncé : remplacer `يقولُ القليبي إنّ الصّدمةَ انقلبتْ إعجابًا: «وهل` par `يرى القليبي أنّ صدمةَ العربِ أمامَ قوّةِ ثقافةِ الغربِ انقلبتْ إعجابًا، ثمّ يقول: «وهل`

**Q4 · MINEUR : trois défauts.** « المأزقَين » n'est pas défini. r1 et l'explication parlent de « الجواب », non cité. « الخلاص » (r3) a la racine de « التخلّص » dans l'énoncé.
- Énoncé : remplacer `كيفيّةَ الخروجِ من المأزقَين بأساليبَ عديدة، منها:` par `كيفيّةَ الخروجِ من مأزقَين، الافتتانِ بنماذجَ أجنبيّةٍ والاحتماءِ بأمجادِ الماضي، بأساليبَ عديدة، منها:`
- Énoncé : remplacer `«لأنّ الأمر يتعلّق بثقتنا بأنفسنا»، «إنّ المصلحة تقتضي»` par `«والجواب صعْبُ المنال لأنّ الأمر يتعلّق بثقتنا بأنفسنا»، «إنّ المصلحة تقتضي أن لا نَخلد إلى العزلة الثّقافيّة»`
- r1 : `بيانُ علّةِ العُسر`
- r3 : `قصرُ النّجاةِ على سبيلٍ واحدة`

**Q5 · MINEUR : « هذه الصّدمة » sans référent, fragment a amputé, et « انحرافٍ في السّلوك » est un jugement étranger au texte.**
- Énoncé : remplacer `يعرضُ القليبي خطّةً حجاجيّةً تنتهي بأطروحتِه.` par `اكتشفَ العربُ فجأةً قوّةَ ثقافةِ الغربِ فصُدموا. من هنا يبني القليبي خطّةً حجاجيّةً تنتهي بأطروحتِه.`
- a : `«والسؤال الذي يقوم عندئذ هو : كيف يمكن الخروج»`
- Explication : `يبدأُ بانقلابِ الصّدمةِ إعجابًا، ثمّ بما لجأَ إليه بعضُهم من تقليد، ثمّ يطرحُ السّؤالَ عن المخرج، ويختمُ بموقفِه الّذي يجيبُ عنه.`

**Q6 · MINEUR (à faire) : clé repérable.** C'est la seule option sans « لكنّ », et la plus courte. De plus, « يُخرجُها » a perdu son antécédent.
- d (clé) : `كلاهما يستعيضُ عن الإبداعِ بجاهز، لكنّ مصدرَه يختلف`
- Énoncé : remplacer `ويدعو إلى ما «يُخرجُها من حالة السّلبيّة` par `ويدعو إلى فعلٍ «يَرُجّ مجتمعاتنا فيُخرجُها من حالة السّلبيّة`

**Q1 : RAS.** La nature des mots (verbe, adjectif) aide à relier deux paires, mais cela vient de la question officielle.

---

## ch10/06 · 2013 contrôle

**Q4 · BLOQUANT : une seconde lecture est défendable, et des titres ne sont pas prouvés.** Le 3ᵉ paragraphe du texte parle lui aussi de « تهديد الذاتيّات الثقافيّة » : r3 lui convient donc également. « ومَن يقودُه » et « واللّغات » ne sont pas dans l'énoncé.
- Énoncé entier : `يقومُ نصُّ ريتا عوض على أربعةِ مقاطع، هذه مطالعُها وبعضُ ما فيها: «إنّ العوْلَمةَ وما أفرزتْهُ» وفيه «وهما ظاهرتان مترابطتان» و«المُمْسِكُ بزِمَامِهَا»؛ «مِنْ هنا أدركتْ دُوَلُ العالمِ» وفيه «فَرْضِ نَمَطٍ واحدٍ مِنَ الحَيَاةِ ومِنَ القِيَمِ»؛ «إنّ التحدّياتِ الّتي حملها» وفيه «بإشْعَالِ الحروبِ» و«على العالم بأَسْرِهِ»؛ «ولعلّ أوّلَ شروطِ الاستجابة» وفيه «نهضةٍ ثقافيّةٍ عربيّةٍ» (د. ريتا عوض، نحو نهضة ثقافيّة عربيّة في عصر العولمة، بتصرّف). المعيارُ: مراحلُ التّفكير. صِلْ كلَّ مطلعٍ بعنوانِ مقطعِه.`
- r1 : `عنفٌ يُخشى ألّا ينجوَ منه أحد`
- r2 : `وصفُ الوضعِ القائمِ ومَن يقودُه`
- r3 : `طمسُ ما يميّزُ الشّعوبَ بعضَها من بعض`
- Explication : `المطلعُ الأوّلُ يقدّمُ الظّاهرتَين ومَن يمسكُ بزمامِهما، وما بعدَ «مِنْ هنا» يعرضُ فرضَ نمطٍ واحدٍ يمحو الفوارقَ بين الشّعوب، ثمّ تأتي التّحدّياتُ وما تنذرُ به من حروبٍ تشملُ العالم، ويُختمُ بشروطِ الاستجابة.`

**Q6 · BLOQUANT : la clé tombe sous le critère qui élimine d.** Elle dit « ثمّ يرتدُّ », donc une succession, alors que l'explication écarte d par « في وقتٍ واحدٍ ».
- b (clé) : `الخطرُ يؤذي المستضعَفين، ويولّدُ عنفًا يطالُ الأقوياءَ معهم`
- Explication : remplacer `وجعلُ أحدِ الحدَّين نافعًا لا يصحُّ في وصفِ خطر` par `وجعلُ أحدِ الحدَّين نافعًا، وإن كان معنًى شائعًا لهذا التّعبير، لا يصحُّ هنا لأنّ الموصوفَ خطرٌ مسلّطٌ على الجميع`

**Q3 · MINEUR : « إنّ » appelé « رابط », alors que le cours du ch11 le classe parmi les « عوامل ».**
- Énoncé : remplacer `صِلْ كلَّ رابطٍ بمعناه الحجاجيّ` par `صِلْ كلَّ أداةٍ بمعناها الحجاجيّ`

**Q5 · MINEUR : les options parlent de « العولمة », le passage seulement de « الثورة المعلوماتيّة ».** L'étiquette de a est inexacte : a inverse la position, elle ne change ni la portée ni n'ajoute une idée.
- Énoncé : remplacer `من نصِّ ريتا عوض: «هذه الثورةَ` par `تعدُّ ريتا عوض العولمةَ والثّورةَ المعلوماتيّةَ ظاهرتَين مترابطتَين، ثمّ تقول: «هذه الثورةَ`
- a : retirer le `misconceptionTag`. Celui de d est juste.

**Q1 et Q2 : RAS.** Q1 n'est pas une question officielle, alors que cinq questions officielles sont testables. C'est un écart à la consigne, sans danger ; je la garderais pour la rampe.

---

## ch11/05 · 2017 contrôle

**Q1 · BLOQUANT : r2 et r4 sont interchangeables.** « الاقتصارُ على المحيطِ الضّيّق » est aussi un contraire défendable de « الانفتاح ». Le sujet demande en outre « مفردة ».
- r2 : `التّقوقع`
- r4 : `النّطاقُ المحلّيّ` (j'évite « المحلّيّة », dont la finale « ـيّة » relierait les deux colonnes)
- Explication : remplacer `فيقابلُها ما ينحصرُ في محيطٍ ضيّق` par `فيقابلُها ما ينحصرُ في نطاقٍ محلّيّ`

**Q5 · BLOQUANT : l'opposition de « في حين » n'est pas prouvée.** Le premier effet (l'ignorance, cause de conflits) est absent, et « بها » n'a pas d'antécédent. La graphie « كـالحروب » est aussi à normaliser.
- Énoncé : remplacer `«كـالحروب الاستعماريّة أو احتلال نابليون لمصر»، «في حين` par `«تثاقفا في المجتمعات يكونُ بواسطة الحروب أحيانا، كالحروب الاستعماريّة أو احتلال نابليون لمصر»، «عدم المعرفة بالثقافات الأخرى يمكن أن يكون سببا في الصّراعات، في حين`
- l1 : `الكافُ في «كالحروب»`

**Q2 · MINEUR : glose de « التثاقف » différente de celle de Q1.**
- Énoncé : remplacer `(التثاقف: تبادلُ التّأثيرِ بين الثّقافات)` par `(التثاقف: تبادلُ الثّقافاتِ وتأثّرُ بعضِها ببعض)`

**Q3 · MINEUR : la coupure « أخطأت (...) لم تنتبهْ » casse la construction.**
- Énoncé : remplacer `أخطأت (...) لم تنتبهْ` par `أخطأت في تناول ظاهرة التثاقف. وخطؤُها الأساسيّ يتمثّل في كونها لم تنتبهْ`

**Q4 · MINEUR : « التثاقف » non glosé, alors que r2 en est la définition.**
- Énoncé : remplacer `والتحالف الثقافيّ). صِلْ` par `والتحالف الثقافيّ) (التثاقف: تبادلُ الثّقافاتِ وتأثّرُ بعضِها ببعض). صِلْ`

**Q6 · MINEUR (à faire) : clé repérable.** Les trois distracteurs portent un absolu (« خالص », « تامّ ») et « لأنّ » ; la clé n'a ni l'un ni l'autre.
- a : `صدام، لأنّ نقضَ بعضِ الآراءِ يُبطلُ ما سبقَ أخذُه من البلدِ الآخر`
- b : `تقليد، لأنّ التّرجمةَ تُبقي المتعلّمَ أسيرًا لما في الأصل`
- c : `استقلال، لأنّ العلاجَ الجديدَ لا يدينُ بشيءٍ لمؤلّفاتِ غيرِهم`
- d (clé) : `تفاعل، لأنّ الأخذَ عن الآخرِ ومخالفتَه اشتركا في صنعِ الجديد`

**Q7 · MINEUR (à faire) : quatre défauts.**
- La clé est la plus longue option.
- a invoque les guerres, non citées, avec une étiquette inexacte.
- « لوجدنا » est séparé de « فلو ».
- « إنسانيًّا » n'est pas prouvé par l'énoncé.

Remplacements :
- Énoncé : remplacer `«أطروحة صدام الحضارات، لوجدنا` par `«فلو تعمّقنا نظريّا في أطروحة صدام الحضارات، لوجدنا`
- Énoncé : remplacer `«التحالف الثقافيّ» (فتحي التّريكي، حوار الثقافات والحضارات: التنوّع والتثاقف والتحالف الثقافيّ).` par `«هكذا تكون الرؤية الجديدة للتحالف الثقافيّ قاعدةً لكلّ فعلٍ يُعِيدُ للكونيّة طَابَعها الإنسانيّ» (فتحي التّريكي، حوار الثقافات والحضارات: التنوّع والتثاقف والتحالف الثقافيّ) (التثاقف: تبادلُ الثّقافاتِ وتأثّرُ بعضِها ببعض).`
- a (étiquette gardée, désormais exacte) : `الجهلُ بالثّقافاتِ الأخرى يولّدُ الصّراعات، وهذا لبُّ النّصّ؛ أمّا نقدُ القولِ بالصّدامِ فتفصيلٌ تابعٌ له`
- b (clé) : `التّثاقفُ سبيلُ تجاوزِ العنف؛ فالحضاراتُ متداخلةٌ خلافًا للقولِ بالصّدام، ومعرفةُ الآخرِ تمهّدُ لتحالفٍ إنسانيّ`
- Explication : remplacer `وجعلُ الحروبِ صانعةً وحيدةً يضخّمُ مثالًا واحدًا` par `وجعلُ الجهلِ بالآخرِ لبَّ النّصِّ يرفعُ حجّةً واحدةً إلى منزلةِ الفكرةِ العامّة`

---

**Après application** : relancer les gates du moteur sur les quatre fichiers.
## Contre-vérification

# Contre-audit des 4 missions (517af1f5c) : aucun BLOQUANT restant, 6 MINEURS, dont 5 viennent de mes remplacements ou de mon premier passage

| Mission | Verdict | Questions re-résolues | Divergences | Reste |
|---|---|---|---|---|
| ch09/05 · 2011 principale | **PASSE** | 6 | 0 | rien |
| ch10/05 · 2009 principale | **À CORRIGER** | 6 | 0 | 2 MINEURS (Q6) |
| ch10/06 · 2013 contrôle | **À CORRIGER** | 6 | 0 | 2 MINEURS (Q4, Q5) |
| ch11/05 · 2017 contrôle | **À CORRIGER** | 7 | 0 | 2 MINEURS (Q3, Q5) |

J'ai extrait les fichiers du commit, je les ai comparés champ par champ à mes textes, puis relus en entier. Les seules différences avec mes textes sont les trois que tu cites. Les cinq BLOQUANTS du premier passage sont levés. Les citations sont conformes aux transcriptions : le seul écart est la graphie « كالحروب », voulue.

## Textes de l'auteur : je retiens les trois
- **2009 Q3**, « أمامَ ثقافةِ الغربِ » : meilleur que le mien, dont « قوّةِ » soufflait le mot « القوّة » de la clé.
- **2009 Q5**, « صُدمَ العربُ أمامَ ثقافةِ الغربِ. » : meilleur que le mien, qui donnait la clé de Q2 (découverte soudaine de la force de l'Occident). « هذه الصّدمة » garde son référent.
- **2013 Q4 r1**, « إنذارٌ باقتتالٍ واسعِ المدى » : meilleur que le mien, qui préparait la clé de Q6. Il est prouvé par « بإشْعَالِ الحروبِ » et « على العالم بأَسْرِهِ », et ne convient à aucun autre passage.

## Ce qui reste (tout est MINEUR)

**2009 Q6, option d (clé) : nettement la plus courte** (51 signes contre 59 à 62). Défaut de mon remplacement.
- Remplacer par : `كلاهما يستعيضُ عن الإبداعِ بشيءٍ جاهز، لكنّ المصدرَ يختلف`

**2009 Q6, énoncé : « الموقفَين » est ambigu.** Le passage cité parle de « مأزقيْن » et emploie « موقف » pour l'attitude souhaitée. Défaut manqué au premier passage.
- Remplacer `ما الّذي يجمعُ الموقفَين على تعارضِهما؟` par `ما الّذي يجمعُ المأزقَين على تعارضِهما؟`

**2013 Q4, explication : inexactitude dans mon texte.** « بزمامِهما » attribue au pôle unique les rênes des deux phénomènes ; le texte ne le dit que de la révolution informatique.
- Remplacer `ومَن يمسكُ بزمامِهما` par `ومَن يمسكُ بزمامِ الثّورةِ المعلوماتيّة`

**2013 Q5, énoncé : accusatif sans son « أنّ ».** Après « ثمّ تقول: », « هذه الثورةَ » se lit comme une faute.
- Remplacer `ثمّ تقول: «هذه الثورةَ` par `ثمّ تقول: «أدركتْ دُوَلُ العالمِ وأدرك مُثَقَّفُوهُ أنّ هذه الثورةَ`

**2017 Q3, énoncé : ma citation rétablie introduit « التثاقف » sans glose.**
- Remplacer `والتحالف الثقافيّ). أيُّ جملةٍ` par `والتحالف الثقافيّ) (التثاقف: تبادلُ الثّقافاتِ وتأثّرُ بعضِها ببعض). أيُّ جملةٍ`

**2017 Q5, énoncé : même défaut, même cause.**
- Remplacer `والتحالف الثقافيّ). صِلْ` par `والتحالف الثقافيّ) (التثاقف: تبادلُ الثّقافاتِ وتأثّرُ بعضِها ببعض). صِلْ`

Ces six remplacements sont testés sur une copie hors dépôt : chaque ancien texte y est unique, les citations sont conformes, et `lot-lint` est à 0 point. Script : `/tmp/claude-0/s/651986644415/scratchpad/audM3b.py` ; copie : `/tmp/claude-0/s/651986644415/scratchpad/audM3new/arabe-bac/`. Une fois appliqués tels quels, les quatre missions **passent** sans nouvel audit.

Je n'ai pas lancé `content:check`, `content:qa` ni le rendu Chromium. Rien n'est modifié dans le dépôt.