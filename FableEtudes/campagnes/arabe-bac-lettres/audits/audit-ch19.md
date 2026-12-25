# Audit : `19-masrahiya-jabir-1`

**Verdict : ne part pas en l'état** (1 BLOCKER, 13 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues, 0 clé fausse.
- **Citations** : tous les passages entre « » comparés par script au texte du manuel, page comprise. Aucun inventé ni retouché ; 1 mal attribué. Sur la version corrigée : 69 passages, 0 écart de texte ni de page.
- **Images relues** : p. 255, 259, 262, 272, 276, 281, 282, 283, 288, 290, 291, 293, 295, 296, 297. Les autres pages ont été relues dans `txt/` seulement.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud19/fix19_audit.py <racine du corpus>`
- Essayé sur une copie, **non exécuté sur le dépôt**. Il vérifie tout par `assert` avant d'écrire et s'arrête si on le relance.
- Il modifie `cours.md`, `resume.md`, `quiz.json`, les 4 exercices et 1 libellé de `misconceptions.json` (même verrou qu'`addtag.py`).
- **Passer Prettier sur le chapitre juste après.**

**Moteur, sur la copie corrigée** (sans les chapitres 16, 18 et 20)
- `content:check` et `qa:strict` : sortie 0, aucun avertissement sur ce chapitre. `figures:check` : vert ; je ne l'ai pas relancé après les dernières retouches de texte.
- `tranche --subject arabic-bac-lettres --chapters 19 --strict` : clé la plus longue **0/25** (8/25 avant), 0 paire proche.
- Sur le dépôt, `qa:strict` et `tranche --changed --fresh --strict-lessons` s'arrêtent sur le chapitre 20, sans `quiz.json`. J'ai donc appelé la fonction du cliquet directement sur le cours : 0 constat avant et après. **Les deux commandes sont à relancer quand le 20 sera complet.**

## BLOCKER
**`04-defi` q5 : citation mal attribuée.** « ضمن صيرورة تاريخيّة… » (p. 255, image) est une phrase du critique, pas de ونّوس. Le cours avait la même confusion.
- Énoncé : « …(ص 295)، ويقول محمّد المديوني إنّه يسعى إلى إدراج ممارسة المسرح « ضمن صيرورة تاريخيّة تعطي لتلك الممارسة معناها وتحدّد لها وظيفتها » (ص 255). أيّ حكم على المسرحيّة يوافق هذا الرأي؟ »
- Clé b : « هي أصيلة لأنّ حكايتها تثير نقاشا في حاضر جمهورها »
- Cours : « ويرى ونّوس أنّ استلهام حكاية من التراث لا يكفي وحده لتأصيل المسرح (ص 295). ويشرح محمّد المديوني رأيه: ليست الأصالة بحثا عن جذور قديمة، بل ممارسة لها معنى ووظيفة في زمنها (ص 255). »

## MAJOR
**Cours**
1. **التسييس / المسرح السياسيّ** : la différence était annoncée, jamais expliquée. Ajout : « يقول ونّوس: « بالتّسييس أردت أن أمضي خطوة أعمق في تعريف المسرح السياسي » (ص 272). فالمضمون السياسيّ وحده لا يكفي عنده. لذلك يقوم التسييس على زاويتين متكاملتين. »
2. **الملحميّ et الدراميّ** : jamais définis, et برشت jamais présenté. Ajout : « والتغريب وسيلة **المسرح الملحميّ**، مسرح بيرتولت برشت. فالشكل الملحميّ يضع المتفرّج أمام الأحداث ليدرسها، أمّا الشكل **الدراميّ** فيُدخله فيها ليعيشها. » Le tableau est attribué à المديوني, les طرق الممثّل à عدنان رشيد, la phrase p. 301 à « نظرية المسرح الحديث ». C'est cohérent avec le chapitre 17, sans y renvoyer.
3. **Exemple « رفض طلب الزبائن »** : la cause donnée était une interprétation. → « **لأنّ** « وقت الحكايات المفرحة لم يَحِنْ » (تمهيد النصّ 2، ص 267) ».
4. **`verifie` de الراعي والرعيّة** : il demandait un proverbe que le cours n'avait pas encore donné. Le proverbe est maintenant cité, et la question porte sur ce qu'il révèle.
5. **`verifie` des إشارات** : `01-pratique` q4 le rejouait. Remplacé par l'indication sur la durée des chansons (p. 259).

**Questions**

6. **`quiz` q5** rejouait l'exemple du cours (des clients commentent). Remplacée par quatre scènes imaginées. Clé b : « راو يوقف المشهد ويشرح للقاعة أسبابه ».
7. **`02-boss` q2** doublait `03-revision` q5 (même tirade p. 290, même idée). Remplacée :
   - Énoncé : منصور: « لو اندلعت النار فسنكونُ الحطبَ الذي يُغذِّيها. »، et جابر: « ولِمَ لا تتدفَّأْ بالنَّار بدلاً مِنْ أنْ تُحْرَقَ أصابعُكَ بها؟ » (ص 276). ماذا يفعل جابر بصورة النار؟
   - Clé c : « يقلبها من ضرر يُخشى إلى نفع يُطلب ».
8. **`02-boss` q3** : l'énoncé contenait les deux moitiés de la clé. Refaite sur « فيكون في حلّ مشكلةٍ ما مشكلةٌ جديدة » (ص 293). Clé b : « ضياع مهلة ثمينة حتّى ينمو الشعر ».
9. **`02-boss` q6** : « قلقا » n'était pas prouvé par l'extrait. J'ajoute « يخرج من المسرح مرتاحا » (ص 288). Clé c : « بناء يُقلق المتفرّج ويترك له الحكم ».
10. **`03-revision` q2** : l'explication affirmait que l'acteur joue deux rôles. La p. 281 (image) ne le dit pas : elle montre seulement que des clients le reconnaissent et qu'il coupe son jeu. Refaite sur « يقْطَعُ التَّمثيلَ مُلْتَفِتًا إلى الزبائن ». Clé c : « يرى ممثّلا وراء الدور فلا يذوب فيه ».
11. **`04-defi` q1** : elle éliminait une option de q4 et ses distracteurs n'étaient que du décor. Remplacée :
    - Énoncé : يقول تلميذ: ما دام الزبائن نموذجا لمتفرّج يتكلّم، فكلّ رأي يقولونه هو رأي ونّوس. أيّ مثال من المسرحيّة يضعف قوله؟
    - Clé b : « زبون يستحسن دعوة أهل بغداد إلى الصمت » (« عيْنُ الصَّواب », ص 283).
12. **`04-defi` q3** : rappel déguisé. Remplacée par « عند عبد الله جهازٌ مِنَ العُملاء والمُخْبرين لا يُسْتهان به. » (ص 291). Clé a : « يقرّب قصر الوزير من واقع المتفرّج ».
13. **`04-defi` q4** : la cause « peur » était dans le cours. Refaite sur deux passages cités (p. 282 et 283). Clés : « تجربته تُقلب حجّة على رأيه » et « الحاجة إلى القوت تقطع الجدل ».

## MINOR (tous dans le script)
- `04-defi` q6 : distracteurs caricaturaux, remplacés par trois plans plausibles. Clé c : « ما يبدو فيها ماضيا، ثمّ صلته بالمقهى، ثمّ أثره في المتفرّج ».
- Clés raccourcies : `quiz` q2, `01-pratique` q5, `02-boss` q5, `03-revision` q1, q4 et q5, `04-defi` q2.
- `03-revision` q3 : citation remise dans sa forme de la p. 296 (celle de la question de langue p. 300 en différait).
- `03-revision` q5 : ajout de « يَأْتونَ ليدْعَمُوا لنا السُّلْطةَ. », qui prouve la clé.
- `03-revision` q6 : « العامّيّ » → « المملوك ».
- Étiquettes : `quiz` q1 et q2, `01-pratique` q5, `02-boss` q4 (→ `arabe.aqli.naw3-hujja`) et q5, `04-defi` q6.
- Cours : pages des exemples الرسالة et الوعد ; citation des clients remplacée par « أيّام البطولاتِ والانتصاراتِ. » (ص 262) ; contexte ajouté à la réplique du الرجل الثالث ; neutralité du الحكواتي nuancée (ص 293).

## Réponses à tes autres points
- **`01-pratique` q5/q6 et `02-boss` q3** : pas de doublon. L'épisode du تدبير est en q6 (ordre des étapes), pas en q5. Seule sa première étape recoupe l'exemple « مساومة جابر », et l'ordre est unique.
- **`04-defi` q5 et q6** : une seule réponse défendable dans chacune ; seule l'attribution de q5 était fausse.
- **Répliques** : bon locuteur, bon destinataire, bon plan partout.
- **Politique et religion** : aucune clé ne prend parti. L'explication de `01-pratique` q3 est reformulée sobrement.
- **Suite de la pièce** : rien du voyage, de la mort de جابر ni de la chute de Bagdad ; rien de réclamé au chapitre 20.
- **Étiquettes neuves** : `tasyis-khalt` et `mustawa-rakhayn-khalt` sont justes en fr, en, ar. `shakhsiyya-mawqif-khalt` recoupait `arabe.riwaya.shakhsiyya-mawqif-khalt` et `arabe.masrah.qa2il-khalt` ; je la recentre sur l'attitude et le mobile, sans changer l'identifiant :
  - fr : « Tu te trompes sur l'attitude ou le mobile d'un personnage, faute de t'appuyer sur ce qu'il dit et fait. »
  - en : « You misjudge a character's stance or motive because you do not rely on what they say and do. »
  - ar : « تخطئ في موقف الشخصيّة أو دافعها، لأنّك لا تستند إلى ما تقوله وتفعله. »
  - Le chapitre 20 cite déjà au moins une des trois étiquettes neuves dans son `chapter.json` : préviens son auteur du nouveau libellé.

**Reste ouvert, dans la fiche C19** (hors de mon script)
- p. 255 : préciser que « ضمن صيرورة تاريخيّة… » est de المديوني.
- p. 272 : ajouter « بالتّسييس أردت أن أمضي خطوة أعمق في تعريف المسرح السياسي ». Le contrôle des citations par la fiche seule signalera ce passage et quelques autres (p. 262, 267, 276, 281, 282, 288, 290, 291, 298), tous exacts dans le manuel.
