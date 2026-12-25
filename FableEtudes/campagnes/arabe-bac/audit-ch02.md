# Audit — arabe-bac, chapitre 02

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : tous les points corrigés ; la contre-vérification a trouvé 3 bloquants introduits par la correction, corrigés à leur tour → PASSE.

**Chapitre 02 : verdict À CORRIGER.** 10 bloquants, 17 mineurs. Je n'ai rien modifié.

**Contrôles**
- **Citations** : 181 segments entre « » ont été comparés à la fiche par script, sans tashkeel ni tatweel.
  - 141 sont conformes et 40 ne correspondent pas. J'ai relu ces 40 : ce sont des phrases d'exercice, des reprises d'options ou des abrègements. La seule vraie citation parmi eux (cours l. 286) enjambe p. 40-41 et elle est exacte.
  - Aucun auteur, ouvrage ou vers n'est absent de la fiche. Le verset الإنسان 3 est exact.
  - Trois infidélités de sens restent : B1, B2 et M10.
- **Questions** : les 32 ont été résolues à l'aveugle, sans divergence avec les clés. Certaines clés ne sont pourtant pas prouvées ou ne sont pas uniques, voir ci-dessous.
- **Gates** : `content:tranche` est vert (clé la plus longue 0/26, positions équilibrées). `content:qa:strict` ne signale rien sur ce chapitre.

## BLOQUANTS

**B1. `exercices/04-defi.json` q1 : la clé contredit la source.**
- Énoncé : « حين يؤدّي المذهبانِ إلى معنًى واحد، بمَ يفسّرُ النّصُّ ظهورَ خلافٍ؟ ». Clé : « باختلافِ طرقِ البحثِ لكلِّ فريق ».
- La coupure `(...)` supprime la vraie cause donnée pour ce cas (p. 31, l. 3-6) : « قد قصّر في البحث (...) فعرض الخلاف في ظاهر المذهبين ». « وقد يعرض الخلاف **أيضا** في المعنى المبحوث عنه » introduit un autre cas.
- Correction : citer « قد قصّرَ في البحثِ فلم يقدرْ على الوصولِ إلى الغايةِ (...) فعرضَ الخلافُ في ظاهرِ المذهبين، وتكونُ غايتُهما عند استقصاءِ البحثِ واحدة ». Clé : « بتقصيرٍ في البحثِ دون بلوغِ غايتِه ». Refaire les distracteurs et l'explication.

**B2. `cours.md`, section ⏳, tableau « ما يتبدّل / أين يقعُ التّبدّل » : correspondance inventée.**
- Le tableau attribue الأحوال à الأشخاص والأوقات والأمصار, العوائد à الآفاق والأقطار, النِّحَل à الأزمنة والدّول.
- Le texte (p. 41) ne répartit rien : « وكما يكون ذلك في الأشخاص والأوقات والأمصار، فكذلك يقع في الآفاق والأقطار والأزمنة والدّول ».
- Correction : deux lignes seulement. « ما يتبدّل : الأحوالُ والعوائدُ والنّحل » et « أين : في الأشخاصِ والأوقاتِ والأمصار، وكذلك في الآفاقِ والأقطارِ والأزمنةِ والدّول ».

**B3. `cours.md`, section ⚖️, ancrage et exemple du مسمار : exemple faux.**
- La rouille exige l'eau ET l'air ensemble, ce qu'un élève de bac scientifique sait. Aucun des trois cas listés (l'un ou l'autre seul ; une autre cause ; « القولان يصفان أمرًا واحدًا بعبارتين ») ne contient cette réponse.
- L'exemple censé illustrer « استقصاء » laisse donc échapper le cas réel.
- Correction : prendre une question à réponses réellement exclusives. Exemple inventé : deux élèves datent différemment un même manuscrit. L'un a raison ; ou les deux se trompent ; ou les deux dates désignent la même année dans deux calendriers.

**B4. `exercices/02-boss.json` q6 : deux réponses défendables.**
- Énoncé : « أيُّ الجملِ ضُبطتْ فيها «غير» ضبطًا صحيحًا ». L'option « لا يدركُ هذا الغلطَ غيرُ الآحادُ » porte aussi « غيرُ » correctement vocalisé ; seule « الآحادُ » est fausse.
- Correction : « أيُّ الجملِ سليمةُ الضّبطِ في «غير» وفي الاسمِ الّذي بعدها، مع بقاءِ معنى (...)؟ ».

**B5. `exercices/01-pratique.json` q5 : clé vraie seulement si on la lit généreusement.**
- Clé : « تصوّرَ أنّ الدّمَ يذهبُ ويعود ». Or Ibn an-Nafis affirme lui-même que le sang va au poumon puis « يعود من الرّئة » (p. 35).
- L'erreur corrigée est le va-et-vient, pas le retour.
- Correction : « تصوّرَ أنّ الدّمَ يتردّدُ جيئةً وذهابًا بلا اتّجاهٍ ثابت », ou plus court « تصوّرَ أنّ حركةَ الدّمِ متردّدة ». Aligner l'explication (« ذهابٌ وإيابٌ »).

**B6. `exercices/04-defi.json` q2 : deux options indiscernables sur le texte.**
- Les options « الأوّلُ يعلّلُ الغفلةَ والثّاني يعلّلُ قلّةَ المنتبهين » (clé) et « الأوّلُ يعلّلُ قلّةَ المنتبهين والثّاني يعلّلُ الغفلةَ » s'opposent par deux quasi-synonymes.
- Dans la phrase, « إذ لا يقع... فلا يكاد يتفطّن » fait du premier حصر la cause du petit nombre d'attentifs. Le distracteur est donc à moitié vrai.
- La clé ne tient que par l'autorité du manuel (p. 43), et elle est recopiée du tableau du cours. Les deux autres options, bien plus courtes, s'éliminent à vue.
- Correction : demander le lien entre les deux حصر. Clé : « الأوّلُ يبيّنُ سببَ الخفاء، والثّاني يبيّنُ نتيجتَه ». Distracteurs de même forme : rapport inversé, deux causes indépendantes, le second contredit le premier.

**B7. `exercices/03-revision.json` q5 (ordering) : insoluble avec l'énoncé et le cours.**
- « رتّبْ مراحلَ تمشّي ابن مراد كما ترِدُ في نصِّه » : le texte n'est pas donné. L'étape « نظريّةُ الدّورةِ الصّغرى » n'apparaît nulle part dans `cours.md`.
- Correction : donner dans l'énoncé les amorces dans le désordre (« إنّ أهمّ نظريّة... », « ولنا أن نتساءل... », « وأمّا الدّارسون المحدثون... », « وأمّا نحن فنذهب... ») et faire ordonner la logique. Ou ajouter la découverte (p. 35, l. 1-6) à la section 🫀.
- Au passage, l'option « يذكرُ رأيَه: النّفيُ تقيّةٌ ويستدلُّ » est bancale. Écrire « يعلنُ أنّ النّفيَ تقيّةٌ ويستدلُّ على ذلك ».

**B8. `exercices/03-revision.json` q4 : clé non prouvée par l'énoncé.**
- Le passage cité dit seulement « لم يبدعْه ابنُ خلدون ». Rien n'y établit « معنى التّساكنِ والاجتماع » ni ne réfute « معنى البناءِ وإصلاحِ الأرض ».
- أحمد عبد السّلام et cet ajout de sens sont absents du cours.
- Correction : citer aussi « فأصبح «العمران» مجالَ العلاقاتِ الإنسانيّةِ بمختلفِ مظاهرِها » (p. 44) et demander quel sens ajouté s'en déduit.

**B9. `quiz.json` q4 : l'énoncé ne se lit pas seul.**
- « ما قاله عن مباشرةِ التّشريحِ مجرّدُ تقيّة » : ni l'auteur du propos, ni son contenu (un déni), ni le sens de تقيّة ne sont donnés.
- Correction : ajouter avant la citation « قال ابنُ النّفيس: «وقد صدّنا عن مباشرةِ التّشريحِ وازعُ الشّريعة» » et gloser « (تقيّة: إخفاءُ الحقيقةِ تحرّزًا) ».

**B10. `exercices/04-defi.json` q4 : clé non prouvée par l'énoncé, et triplon.**
- L'énoncé ne donne que le déni d'Ibn an-Nafis, rien de la réponse d'Ibn Mourad. Le distracteur « يكذّبُ نسبةَ القولِ » n'est donc réfutable que de mémoire.
- Le même savoir (تقيّة + « التّشريحُ يكذّب ») est déjà testé en quiz q4 et révision q2.
- Le distracteur « يقرُّ المنعَ ويقولُ إنّ الأطبّاء العرب كلَّهم شرّحوا علنًا » se contredit lui-même.
- Correction : citer les deux propos d'Ibn an-Nafis et demander l'inférence, par exemple pourquoi le second affaiblit le premier.

## MINEURS

**Questions**
- **M1. Les `::: verifie` sont rejoués** :
  - quiz q2 = verifie 🔬 (d'où part l'استقراء) ;
  - quiz q6 = verifie 📜 (quand le خبر est accepté) ;
  - boss q1 et boss q5 (l4/r1) = verifie 🛡️ (« ولكنّا »).

  Changer la tâche d'un côté.
- **M2. Quasi-doublons** :
  - pratique q6 et révision q6 : même passage de « لا... إلّا » à l'affirmatif, mêmes types de distracteurs ;
  - boss q4 et défi q5 : même passage, même idée.

  Réécrire l'un de chaque paire.
- **M3. Notion testée, non enseignée (pratique q6, révision q6)** : l'équivalence avec « فحسب / فقط » manque au cours, alors que le manuel la donne (p. 44) : « يفهم الدّرس المنتبهون، والمنتبهون فقط ». L'ajouter à la section 🔒. Le terme « القصر » (pratique q6, quiz q8) n'est jamais présenté : écrire « الحصر » ou le gloser.
- **M4. Pratique q6** : l'énoncé exige un « أسلوبٍ مثبتٍ », donc « لا يقعُ التّبدّلُ بعد أحقابٍ من الزّمن » s'élimine à vue. La remplacer par une phrase affirmative.
- **M5. Quiz q1** : « تفصيلَ مجملٍ يتبعُها مبتدأٌ ثمّ فاءٌ » a un pronom « ها » sans antécédent, décrit une forme quand on demande une fonction, et s'élimine à vue (aucune فاء dans la citation). Proposer « عرضَ مواقفِ أصحابِ الآراءِ واحدًا بعد آخر ».
- **M6. Quiz q3, explication** : « «العدلُ لا اتّباعُ الهوى» » est une citation remaniée ; rétablir « استعمالَ العدلِ لا اتّباعَ الهوى ». « بل هي من وجوهِ الهوى » est abusif pour السّرعة : supprimer.
- **M7. Quiz q6** : « رفضُ كلِّ خبرٍ وصلَ بطريقِ النّقل » n'est pas un « معيارُ صحّة ». Proposer « وصولُه بغيرِ طريقِ النّقلِ أصلًا ».
- **M8. Quiz q7** : « ما الخطأُ الّذي يحذّرُ منه المؤرّخ؟ » est ambigu (المؤرّخ sujet ou objet). Écrire « ما الخطأُ الّذي ينبغي أن يتجنّبَه المؤرّخُ؟ ».
- **M9. Boss q1** : « المنهجَ يعصمُ من كلِّ خطأ » et « الباحثَ معصومٌ من الهوى » sont deux fois la même erreur ; en remplacer une. Explication : « ما نحن براءٌ » coupe la citation sans la marquer ; écrire « ما نحن (...) براءٌ ».
- **M10. Boss q5** : « (الجملُ للتّمرين) » est faux pour « ولكنّا نجتهدُ », qui est d'Ibn al-Haytham ; donner la source. « قصرُ الحكمِ على ما بعد «إلّا» » s'apparie par simple repérage de « إلّا » ; écrire « قصرُ الحكمِ على فئةٍ دون سواها ».
- **M11. Boss q2** : aucun texte n'est donné et « نبتدئُ » suggère à tort la première place. La question ne se résout qu'en récitant le tableau du cours. Citer les amorces ou faire justifier l'ordre.
- **M12. Boss q3** : « أمّا هو نفسُه » n'a pas d'antécédent. Écrire « هو نفسُه [ابنُ النّفيس] ».
- **M13. Révision q2, explication** : « تكذيبُ قولٍ في وصفِ القلبِ يقتضي رؤيةَ القلب » s'appuie sur un contexte (les trois بطون d'ابن سينا) absent de l'énoncé et du cours. L'ajouter à l'énoncé.
- **M14. Défi q5** : la clé est la seule option nuancée (« قد يوقعُ ») face à « حتمًا », « كلُّ » et « وحدَها ». Donner un « قد » à un distracteur, par exemple « كثرةُ النّاقلين قد تغني المؤرّخَ عن الأصول ». Ajouter aussi la référence « (المقدّمة) ».

**Cours**
- **M15. Section ⚖️** :
  - tableau, 3ᵉ ligne : la phrase est coupée entre deux colonnes (« مختلفان في الظّاهرِ ومتّفقان » | « في معناهما معًا »). Écrire « مختلفان في الظّاهرِ متّفقان في المعنى » | « عندهما معًا » ;
  - la distinction تفصيل / تخيير est enseignée et figure au résumé, mais aucune question ne la teste.
- **M16. Section 🔬** : la définition dit que le résultat de l'استقراء « ليست يقينيّة », alors que le titre et le verifie annoncent « اليقين ». Ajouter une phrase : l'استقراء seul ne donne pas la certitude ; Ibn al-Haytham l'espère (« فلعلّنا ننتهي ») du تدرّج et du نقد. Dans `::: methode`, la distinction مقدّمة / مبدأ / مسألة n'est pas un cas limite de la méthode énoncée ; la déplacer ou la retirer.
- **M17. Sections 📜 et ⏳** : « عزيزُ المذهب » n'est pas expliqué et sera lu « cher », alors que le manuel glose « ما قلّ وندر ». Ajouter aussi « أحقاب = أزمان ». « داءٌ دويّ » n'est pas glosé non plus ; le manuel ne l'explique pas.

Fichiers : `/home/user/yahia-quest-content/content/arabe-bac/02-manhaj-bahth-ilmi/` (`cours.md`, `quiz.json`, `exercices/01-pratique.json` à `04-defi.json`). `chapter.json` : aucun défaut. `resume.md` : aucun défaut propre, à resynchroniser si les retenir changent.
## Contre-vérification

**Chapitre 02, contre-vérification : À CORRIGER.** Il reste 3 bloquants, tous introduits par la correction, et 3 mineurs.

**Contrôles**
- J'ai lu en entier le diff du cours ; pour les questions, je les ai relues dans les fichiers actuels.
- J'ai résolu à l'aveugle les 21 questions retouchées. Aucune divergence avec les clés, mais trois admettent une autre réponse.
- J'ai repassé les citations au script contre la fiche. Aucun écart réel : les non-correspondances sont des phrases d'exercice, des abrègements ou la glose entre crochets de boss q3.
- `content:check` et `content:tranche` sont verts (clé la plus longue 0/26). `content:qa:strict` ne signale rien sur ce chapitre.
- Les 10 bloquants du premier rapport sont levés sur leur défaut d'origine, sauf révision q5, qui en a un nouveau. Les mineurs sont traités, sauf M11 (boss q2), aggravé. Je n'ai pas revérifié un par un ceux qui ne touchaient ni une question listée ni le cours.

## BLOQUANTS

**1. `exercices/02-boss.json` q2 (ordering) : deux ordres défendables.**
- L'énoncé demande maintenant l'ordre « حسبَ سيرِ البحثِ من منطلقِه إلى غايتِه » et non plus celui du texte.
- Or « ونبتدئُ في البحثِ باستقراءِ الموجودات » dit littéralement « nous commençons ». Un élève peut la placer avant « ونستأنفُ النّظرَ في مبادئِه ومقدّماتِه » ; rien dans l'énoncé ne le réfute.
- Correction : remplacer l'option `b` par « ونلتقطُ بالاستقراءِ ما يخصُّ البصرَ في حالِ الإبصار » (p. 31, l. 13). L'ordre devient نبتدئ، نلتقط، نرقى، نظفر, donc `d, b, a, c`. Reprendre l'explication.

**2. `exercices/03-revision.json` q5 (ordering) : deux ordres défendables.**
- La clé est `b, d, a, c`, avec la consigne « تمشٍّ حجاجيٍّ متماسك ». L'ordre `b, a, d, c` est tout aussi cohérent : la position des modernes, puis la question qui la met en doute, puis « وأمّا نحن ».
- Correction : retirer `b` (la découverte) et ajouter « أمّا هو نفسُه فيكادُ ينفي ذلك » (p. 35, l. 11). Chaque extrait s'accroche alors au précédent :
  1. « ولنا أن نتساءلَ... لو لم يعتمدِ التّشريحَ الحقيقيّ؟ »
  2. « أمّا هو نفسُه فيكادُ ينفي **ذلك** »
  3. « وأمّا الدّارسون المحدثون فقد اعتمدوا **هذا القولَ** له »
  4. « وأمّا نحن فنذهبُ... »
- Supprimer aussi la glose « وهو قولُه بالامتناعِ عن التّشريح », devenue inutile. Fonder l'explication sur « ذلك » et « هذا القول ».

**3. `exercices/02-boss.json` q4 (neuve) : un distracteur reprend une exigence d'Ibn Khaldoun.**
- Option `a` : « من ردَّ ما ينافي العمرانَ **وقاسَ زمنَهم على زمنِه** ». Or Ibn Khaldoun demande justement de « قياسُ الغائبِ بالشّاهد », et le cours l'enseigne dans le tableau de la section 📜. L'élève qui l'a retenu peut défendre `a`.
- « زمنَهم » n'a pas non plus d'antécédent.
- Correction :
  - dans `a` et `c`, remplacer par « وسوّى بين زمنِه وزمنِ الماضين » ;
  - dans `b` et `d`, par « وميّزَ زمنَه من زمنِ الماضين ».

## MINEURS

**1. `cours.md`, section ⚖️, ancrage.** « قال أحدُهما سنةً، وقال الآخرُ سنةً غيرَها » affirme deux années différentes, ce qui contredit le 3ᵉ cas de l'exemple (« يعنيان السّنةَ نفسَها في تقويمين مختلفين »). Écrire « ذكر أحدُهما رقمًا للسّنة، وذكر الآخرُ رقمًا غيرَه ».

**2. `exercices/03-revision.json` q6 (neuve).** La clé « لكَ إمّا أن تراجعَ... » est la seule option à la deuxième personne, donc repérable à la forme. Mettre toutes les options à la troisième personne, par exemple « للتّلميذِ إمّا أن يراجعَ الآنَ وإمّا أن يؤجّلَ إلى المساء ». Adapter l'explication, qui cite « لكَ إمّا... وإمّا » et « المخاطَب ».

**3. `quiz.json` q2, explication.** « أنّ الكيفيّةَ «غيرَ متيقَّنة» » est fautif : le خبر de أنّ est مرفوع. Écrire « أنّ الكيفيّةَ كانت «غيرَ متيقَّنة» ».

Je n'ai rien modifié et j'ai ignoré les fichiers 05 à 07.