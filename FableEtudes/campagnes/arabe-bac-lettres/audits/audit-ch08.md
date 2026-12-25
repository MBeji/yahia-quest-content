# Audit `08-tawhidi-siyasa-mujtamaa` : **ne part pas en l'état** (1 BLOCKER, 9 MAJOR)

**Script de correction** : `/tmp/claude-0/s/038429364870/scratchpad/aud08/fix08.py <dossier du chapitre>`. Il vérifie l'unicité de chaque remplacement et le début de chaque énoncé. Il contient le texte exact de toutes les corrections ci-dessous. Lancer Prettier ensuite.

**État** : je ne l'ai pas exécuté sur le dépôt, seulement sur une copie temporaire (supprimée depuis). Sur cette copie :
- `content:check` valide et `content:qa:strict` sans erreur ; aucun avertissement sur ce chapitre ;
- `figures:check` OK (lancé avant deux retouches de longueur d'options) ;
- `content:tranche` : aucune clé la plus longue dans ce chapitre.

**Le chapitre peut partir une fois le script posé.**

**Contrôles**
- 29 questions re-résolues, 0 clé fausse. Une question avait deux réponses défendables (`03-revision` q6).
- 98 passages entre « » comparés par script à la fiche et au texte des pages. Pages 203, 204, 208, 209, 213, 214, 217, 218, 222, 226, 227, 230, 231 et 234 relues à l'image.
- **Toutes les pages citées sont justes, aucune citation retouchée.** Les alertes restantes du script sont des voyelles, des titres ou un numéro de ligne imprimé au milieu de la phrase (p. 222).

## BLOCKER
**`02-boss` q5, voix fausse.** L'énoncé dit « بعد أن رأى التوحيدي… قال ». Or p. 226-227 c'est أبو سليمان qui parle (« وشيخنا أبو سليمان يقول… قال : وهذا لا يخصّ… »), et la phrase est introduite par « وقد قيل ».
→ « يقول أبو سليمان، فيما ينقله التوحيدي، إنّ من أراد رفع ما هو من فطرة الناس وطباعهم طلب أمرا غير ممكن، ثمّ يُستشهد بقول مأثور: « إذا لمْ يَكُنْ ما تُريدُ فَأَرِدْ ما يَكونُ » (ص 227). ما وظيفة القول في هذا الموضع؟ » (explication réécrite).

## MAJOR
1. **`03-revision` q6, deux réponses défendables.** « العلم قوام المعقول والعمل قوام المحسوس » soutient aussi la complémentarité (la fiche le dit), et la clé ne prouvait que la moitié de la thèse. Nouvelle clé : « …كَخابِطِ عشْواءَ » ثمّ « ومَنْ لَزِمَ العِلْمَ وخَلاَ مِنَ العَمَلِ، كانَ كَلاَبِسِ ثَوْبَيْ زُورٍ ». Distracteurs refaits, dont un « demi-soutien ».
2. **`04-defi` q6 rejoue le piège de la notion 8** : même citation « جهْلِ جاهلِهِمْ », même verdict. Remplacée par un multi sur la harangue de la العامّة (p. 217, « تعَدَّى ضُعفاءَنا إلَى أقْوِيائِنا… »), non commentée dans le cours.
3. **`03-revision` q5 rejoue le même piège** (« خُلُوقةٌ »). La citation est retirée du piège du cours, la question reste.
4. **`quiz` q2 rejoue le `::: verifie` de la notion 2** : même phrase de أبو سليمان, même « كيف تنسب ». Remplacée par la رقعة du vizir de كسرى (p. 208) ; le piège est de confondre les deux vizirs. Clé : « قول لوزير كسرى، ينقله التوحيدي في خبر ».
5. **`04-defi` q1, étapes trop évidentes** (« أعرض / أردّ / أستنتج / في الخاتمة »). Cinq étapes sans mot de position : ضيق الوزير والعقوبة ← الملك كالوالد فواجبه الرفق ← « هذه الأبوّة لا تكفي وحدها » فالتلازم ← حقّ السؤال ← تقييد « هذا الحقّ ». Ordre unique, chaque étape nomme la précédente.
6. **`02-boss` q2, clé recopiée de l'énoncé.** Seule la phrase « تهاون… الدين » était citée. L'énoncé donne maintenant les trois sentences d'ابن المقفّع, et « إهمالا » (synonyme de la clé) disparaît.
7. **`02-boss` q1, rappel et doublon.** l1 est la phrase de `03-revision` q3, qui en donne le locuteur ; l4 est déjà attribuée dans le cours (« وافر الحظّ »).
   - l1 → « وتتبُّعِها لأسرارِنا، وتَنْقيرِهَا عنْ مكنونِ أحوالِنا » (ص 213).
   - l4 → « فَفَعَلَ ذلكَ - أحْسَنَ اللهُ جزاءَهُ - على ما عرفتُ وشاهدْتُ » (ص 209), r4 « التوحيدي يشهد بما رآه من فعل الوزير ».
   - ⚠️ La citation l4 est vérifiée à l'image mais **absente de la fiche** : l'y ajouter (C8, texte 1, fin du récit de la rumeur).
8. **Cours, tableau « المثال والخبر » : jugement d'époque donné pour vrai.** « الأشخاص الذين لا قدر لهم » → « التعصّب يتعلّق حتّى بمن لا يراه المتكلّم أهلا له ».
9. **Cours, tableau « البعد السياسي » : voix fausse.** « التوحيدي ينقل ويحتجّ » alors que l'argument est d'أبو سليمان et la plainte de la foule → « التوحيدي ناقلا عن أبي سليمان وعن العامّة ».

## MINOR (tous dans le script)
- `quiz` q4, clé la plus courte → « علاقة متبادلة يحتاج فيها كلّ طرف إلى الآخر ».
- `03-revision` q2, clé la plus courte → « الزمن ثمين فلا يليق أن يُصرف في اللذّات » ; explication alignée.
- `03-revision` q3 : « يطلب الهيبة » n'est pas prouvé par la phrase citée → « الحكم ردع يُسكت الناس بالعقوبة » ; situation ajoutée à l'énoncé.
- `03-revision` q4 : l'énoncé soufflait « قاس » ; option c absurde → « وقوع الاختلاف بين الأديان نفسها ».
- `03-revision` q1 : l'explication dit « الموت مجاز عن الجهل » → « الجهل مشبّه هنا بالموت ».
- `02-boss` q4 : la clé « فيكثر الباطل » n'est pas dans la phrase citée → contexte ajouté, clé « تجعل العقل ضعيف النفوذ حيث تحكم الطبيعة », options parallèles.
- `02-boss` q6 : « وتكرّر هذه الاستهانة حديثا » est bancal, et « ترفع الحشمة » se lit comme « augmente » → « وتتكرّر هذه الاستهانة فتصير حديثا… », « تزيل الحشمة », « وزوال الحشمة ». Glose ajoutée à l'explication.
- `04-defi` q3 : option d absurde (« صحّة نسبه ») remplacée.
- `04-defi` q4 : l'énoncé donnait la clé (الشريعة) → énoncé et clé refaits.
- `04-defi` q5 : clé seule nuancée → option b nuancée aussi (« تقدير للكتاب مع رفض انحياز صاحبه إلى القول بالجبر »).
- `01-pratique` :
  - q3 : page 227 ajoutée ;
  - q4 : option d absurde remplacée ;
  - q5 : appel de note « (6) » retiré, situation ajoutée ;
  - q6 : « حمّل الوفد رسالة » ambigu, réécrit.
- `03-revision` q5 : appel « (6) » retiré, glose de خلوقة ajoutée.
- Cours :
  - الصيمري nommé pour « ولولا الحسّ » ;
  - « كما تكونون » signalé comme parole attribuée à صاحب الشريعة (argument d'autorité) ;
  - `::: verifie` de la notion 8 reformulé (question obscure, syntaxe fautive) ;
  - rôle d'أبو الوفاء ajouté (ص 203) ;
  - précision que les المقابسات ne sont pas toutes des dialogues (ص 204).

## Réponses à tes points
- **Pages** : toutes justes.
- **Attributions** : deux fautes, `02-boss` q5 et le tableau « البعد السياسي » du cours. Le « فقيل » impersonnel de la p. 226, donné à التوحيدي (`04-defi` q2), est correct : le manuel fait de même (p. 227, questions 3-4).
- **`02-boss` q6** : un seul ordre défendable ; seule la langue est à corriger.
- **`04-defi` q1** : oui, trop évidente. **`04-defi` q6** : oui, elle rejoue le piège.
- **`quiz` q4 et `03-revision` q2** : oui, clé la plus courte. Après correction, il ne reste que `quiz` q3, plus courte d'un seul caractère ; je l'ai laissée.
- **`02-boss` q1 et `03-revision` q3** : même citation, tâches différentes, mais la seconde révèle une paire de la première. Corrigé.
- **Autonomie** : oui. Aucun renvoi à الجاحظ ; قياس، خلف et مماثلة sont définis sur place ; le seul prérequis est le chapitre 05, commun aux deux auteurs.
- **Jugements d'époque** : un seul donné pour vrai (فضل ومرعوش), corrigé.
