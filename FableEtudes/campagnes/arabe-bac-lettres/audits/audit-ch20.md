# Audit : `20-masrahiya-jabir-2`

**Verdict : ne part pas en l'état** (0 BLOCKER, 14 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues, 0 clé fausse. Une prémisse est fausse (`04-defi` q6).
- **Citations** : les 82 passages entre « » ont été comparés à `txt/`, sans puis avec voyelles. Aucun n'est inventé. Il y a une voyelle fausse et une réserve de critique coupée.
- **Images relues (19)** : p. 304, 305, 308, 311, 312, 317, 318, 319, 321, 324, 325, 327 à 331, 339, 342, 343. Toutes les citations qui portent une clé y sont. Les p. 303, 306, 310, 323, 326, 335 et 337 ont été lues dans `txt/` seulement.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud20/fix20_audit.py <racine du corpus>`
- Essayé sur une copie, **non exécuté sur le dépôt**. Il vérifie tout par `assert` avant d'écrire et s'arrête si on le relance.
- Il modifie `cours.md`, `resume.md`, `quiz.json`, les 4 exercices et 1 libellé de `misconceptions.json` (même verrou qu'`addtag.py`).
- **Passer Prettier sur le chapitre juste après.**

**Moteur, sur la copie corrigée** (fichiers `*-examen*` de la matière retirés de la copie)
- `content:check`, `qa:strict` et `figures:check` : verts, aucun avertissement sur ce chapitre.
- `tranche --subject arabic-bac-lettres --chapters 20 --strict` : clé la plus longue 0/24, positions a6 b7 c6 d5.
- `tranche --changed --fresh --strict-lessons` n'a pas pu tourner. J'ai appelé la fonction du cliquet directement sur le cours : 0 constat avant et après. À relancer sur le dépôt.
- Pendant mon passage, `qa:strict` et `tranche` s'arrêtaient sur le dépôt à cause de `01-hamasa-madkhal/exercices/11-examen-2018-principale-m1-fann-sinaa.json` (Q3, 4ᵉ option : `misconceptionTag` non autorisé). Ce n'est pas ce chapitre.

## MAJOR
**Cours**
1. **Source de la pièce fausse.** « للحيلة أصل في خبر… الصفدي », alors que ونّوس dit avoir trouvé la حدوتة dans la سيرة الظاهر بيبرس (p. 335). → « وللحيلة نظير في خبر يورده الكتاب عن الصفدي: (…) أمّا ونّوس فيقول إنّه عثر على الحكاية صدفة في سيرة الظاهر بيبرس (ص 335). قارن الخبر بالمسرحيّة، ولا تقل إنّ ونّوس أخذ عن الصفدي. »
2. **Lecture de بدوي amputée de sa réserve** (« وكأنّ », p. 339) et contredite par le `verifie` (« متخاصمان »). → « ويقرأ محمّد بدوي تكرار الممثّلين والمواقف بهذه العبارة: « وكأنّ ونّوس هنا يؤكّد معنى فكريًّا يشير إلى عدم وجود خلاف بين المتصارعين على السّلطة. » (ص 339). فالخصمان يتنازعان الكرسيّ، لكنّ نظرتهما إلى العامّة واحدة: ودليله أنّ الوزير يسخر منها وأنّ عبد الله يسخر منها أيضا. »
3. **Ironie dramatique mal définie** : le spectateur manquait, et les exemples du tableau étaient des anticipations. → « أن يلمح المتفرّج في الكلام أو الموقف ما تجهله الشخصيّة: هي تفهم معنى، والقرائن أو الأحداث اللاحقة تكشف له معنى آخر. وليست استهزاء شخصيّة بأخرى. و**الاستباق** إشارة مبكّرة إلى ما سيقع، ويسمّى في درس السرد **السابقة**. المصطلحان من النقد العامّ، ولا يستعملهما الكتاب في هذه النصوص. »
   - Chaque ligne du tableau dit maintenant si c'est une سخرية ou un استباق.
   - « لن أدعه يفلت منّي… » (p. 311) parle du corps de زمرّد. Remplacé par « لستُ ذبابةً حمقاءَ تسقط في أيِّ فخٍّ. » (ص 312).
4. **Formulations de l'auteur non signalées** : « الرسم بالتقابل » et « خيط الإشكاليّة » portent maintenant « نسمّي بهذا الاسم (وهو من وضعنا) ». Pour سدّ الذرائع, la p. 306 donne le nom, pas la définition : c'est dit.

**Questions**

5. **`04-defi` q6** : prémisse fausse (MAJOR 1) et distracteurs absurdes.
   - Énoncé : ينقل الكتاب عن الصفدي خبر وزير كان يكاتب التتار: « أخذ رجلاً وحلق رأسه » وكتب عليه، وتركه حتّى طلع شعره ثمّ أرسله، وكان في آخر الكلام أمر بقتله (ص 327-328). قارن هذا الخبر بمسرحيّة ونّوس. ما الذي تنفرد به المسرحيّة؟
   - a يُقتل حامل الرسالة بأمر كُتب على رأسه / **b يعرض حامل الرسالة رأسه طمعا في مكافأة** / c ينتظر الوزير أن ينمو الشعر فيستر الكتابة / d يراسل الوزير سرّا قوّة من خارج البلاد
6. **`04-defi` q2** : « محور أوّل / ثانٍ / ثالث / خاتمة » donnaient l'ordre. Étiquettes retirées ; l'ordre reste unique grâce aux renvois (« ذلك السؤال », « تلك العاقبة », « ذلك الإنذار »).
7. **`04-defi` q1** : la clé était la seule avec des guillemets. Elle devient « إعراض امرأة عن سؤال الخلاف، ثمّ لامبالاة جابر به، ثمّ موت ناس لا يعلمون سببه ». b et d deviennent des preuves dispersées qui prouvent autre chose.
8. **`04-defi` q3** : ونّوس dit aussi « ربّما كان هناك خطأ في العمل أو في الحلم نفسه » (p. 328), et l'explication l'ignorait. Phrase ajoutée à l'énoncé. Clé a : « أقيّد به الحكم: شكل العرض الذي أراده لم يتحقّق ».
9. **`04-defi` q4** : la clé reprenait un `verifie`, avec des distracteurs absurdes. Clé d : « تنقضه، فما عدّه فهما للحياة قاد إلى الهلاك ».
10. **`02-boss` q5** : la clé était la phrase du cours sur le سجع. La question compare maintenant le سجع de la bataille (p. 329) et le ترديد de la المجموعة (p. 330). Clé c : « الأوّل سجع يروي حدثا، والثاني ترديد يخاطب السامع ».
11. **`02-boss` q3** : « بذكائه » recopiait « فطنته ». Nouvelle question : « ما الذي يغيب عن هذا الحكم؟ ». Clé a : « النظر في ما استُعمل فيه هذا الذكاء ».
12. **`02-boss` q4** : la parole de la العامّة n'était pas citée, et l'explication la jugeait (« ترك صاحبه أعمى »).
    - L'énoncé cite « وما علاقةُ أمْثالنَا في ذلكَ. » (الرجل الثالث, ص 342), puis p. 330. Clé d : « أنّ خلافا ظنّوه بعيدا عنهم بلغتهم عاقبته ».
    - L'explication ajoute : « ولا يحمّلها النصّ ذنب الغزو: الوزير هو الذي استدعى الجيش. »
13. **`03-revision` q1** : la citation ne prouvait pas la clé. Ajout de « حمايةُ الخليفةِ واجبٌ على كلِّ مُسْلمٍ. » Clé b : « يسأل ويجيب لينقل الكلام من المال إلى الواجب ».
14. **`01-pratique` q5 et q6** : la réponse était dans les mots de l'énoncé ou des options.
    - q5 porte sur « يُسِنُّ بهدوءٍ بَلْطةً كبيرَةً » (ص 324). Clé d : « تكشف خطرا يُهيَّأ بينما جابر يتكلّم ».
    - q6 propose quatre répliques citées, dont il faut trouver celles qui visent la salle.

## MINOR (tous dans le script)
- `01-pratique` q3 : l'image p. 305 porte « حارسٍ حتَّى », pas « حارس حِتَّى » (voyelle déplacée au décodage).
- `quiz` q1 : « ثمّ يبحث عن المال في مكان آخر » donnait la clé. `quiz` q5 passe en d1.
- Distracteurs trop faibles : `02-boss` q1 et q6, `03-revision` q3 et q6. Étiquette de `03-revision` q5 d corrigée.
- Langue : « يقرأها » → « يقرؤها » ; phrase bancale « إنّ المتفرّج ينبغي أن « تنتهي… » » refaite.
- Le سجع était donné comme un outil de l'adresse au public ; il est maintenant rattaché au récit du الحكواتي.
- التطهير : « من الخوف والشفقة », comme au chapitre 17.
- Exemple خطر الولاة : l'objection « مواثيق » du calife manquait.
- `verifie` sur le thé : il demandait « لماذا » sans y répondre. Refait avec la p. 326.

## Réponses à tes autres points
- **`quiz` q4** : le mot « الجلّاد » portait presque seul la preuve. L'énoncé ajoute « يسلّمه، بابتسامة تصفها الإشارة بالخبيثة، إلى لهب الجلّاد » (image p. 318). Une seule réponse tient.
- **`02-boss` q4** : rapprochement légitime, la المجموعة le fait elle-même p. 330 (« لا تنسوا أنّكم قلتم يوما… »).
- **Tableau de عبد الله** : analyse juste, les quatre couples suivent l'ordre du texte.
- **Répliques** : locuteurs, destinataires et plans justes partout. Le calife est bien المنتصر.
- **Violence** : ton sobre ; la violence sexuelle de la p. 330 n'apparaît nulle part.
- **Politique et religion** : aucune clé ne prend parti ; aucune lecture confessionnelle ou ethnique. L'argument religieux reste attribué à عبد الله.
- **Fin et tragédie** : fin laissée ouverte, tragédie discutée et non affirmée. Lectures attribuées, sauf la réserve du MAJOR 2.
- **مقال** : le chapitre 12 enseigne à bâtir le paragraphe, celui-ci à choisir des شواهد éloignés dans une œuvre entière. Geste nouveau ; une phrase fait le lien. Aucun renvoi à l'autre pièce.
- **Chapitre 19** : aucun doublon de question ni de notion.
- **Étiquettes** : `takrar-khalt`, `sukhriya-ilm-khalt` et `shahid-mutamarkiz` sont justes dans les trois langues. `risala-khalt` était trop étroite pour ses usages, élargie en fr, en et ar :
  - fr : « Tu confonds ce qui se dit à l'intérieur de l'histoire (comme la lettre du vizir) et ce que la pièce adresse au public, ou tu te trompes de destinataire. »
  - ar : « تخلط بين ما يقال داخل الحكاية (كرسالة الوزير) وما توجّهه المسرحيّة إلى الجمهور، أو تخطئ في تحديد المخاطَب. »

**Reste ouvert, hors de mon script** : la synthèse de la fiche C20 (notion 8) appelle « source » le texte de الصفدي. À nuancer avec la p. 335.
