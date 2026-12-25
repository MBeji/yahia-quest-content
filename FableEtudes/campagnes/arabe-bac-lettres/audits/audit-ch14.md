# Audit : `14-riwaya-masadi-2`

**Verdict : ne part pas en l'état** (1 BLOCKER, 13 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues. Aucune clé ne désigne une réponse fausse, mais une question a deux réponses défendables (`03-revision` q6) et plusieurs clés ne sont pas prouvées par le passage cité.
- **Citations** : 117 passages entre « » contrôlés par script contre `txt/` et la fiche. Aucun inventé ni mal attribué ; un seul est coupé de sa réserve (p. 80). Quatre « exceptions » du script ne sont pas des citations du manuel.
- **Images relues** : p. 51, 52, 57, 60, 61, 62, 73, 74, 77, 80, 81, 86, 89. Les autres pages citées ont été lues dans `txt/` seulement.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud14/fix14_audit.py <racine du corpus>`
- Il est essayé sur une copie et **n'a pas été exécuté sur le dépôt**. Tout est vérifié par `assert` avant la première écriture ; relancé, il s'arrête sans rien écrire.
- Il modifie `cours.md`, `quiz.json`, les 4 fichiers d'exercices, et ajoute 1 étiquette à `content/misconceptions.json`, sous le même verrou qu'`addtag.py`.
- **Passer Prettier sur le chapitre juste après.**

**Moteur**
- Copie corrigée (sans le chapitre 19, retiré de la copie) : `content:check`, `qa:strict` et `figures:check` sortent en 0, rien sur le chapitre 14. `tranche --subject arabic-bac-lettres --chapters 14 --strict --strict-lessons` sort en 0 ; même résultat vert avec `--fresh`. Clé la plus longue : 0/25.
- Dépôt actuel : `qa:strict` sort en 0. `tranche --changed` échoue parce que `16-riwaya-shahhadh-2/quiz.json` manque : un chapitre en cours d'écriture, pas celui-ci.

## BLOCKER
**`03-revision` q6.** Le manuel demande de discuter « مؤيدا أو مفنّدا ». Défendre tout le jugement (option b) est donc une réponse recevable, contre la clé c. L'énoncé ne nommait pas non plus l'auteur.
- Énoncé : يقول محمود طرشونة: « لم تكن رحلة أبي هريرة الرّوحية عبثا : إنّما مكّنته من كشف الذّات ومعرفة الصّفات. » (ص 89). ويطلب الكتاب مناقشة الرأي « مؤيدا أو مفنّدا بالحجة والدليل ». ما المطلوب منك؟
- b أن تعيد الرأي بألفاظ أخرى وتعدّ إعادته برهانا عليه
- **c أن تتّخذ من الرأي موقفا وتسنده بشواهد من الأثر**

## MAJOR
Les explications refaites sont dans le script.

1. **`02-boss` q1 (الريح)** : « ينذر » n'est pas prouvé, et le manuel dit lui-même que cette « ريح » admet « العديد من التّأويلات » (ص 52). La question porte maintenant sur ce que la phrase dit de ظُلمة : ماذا تقول الجملة عن الراهبة نفسها؟ Clé d : « أنّ عزلتها في الدير لم تمحُ أثر الدنيا في نفسها ».
2. **`02-boss` q5 (« رحم اللّه »)** : la clé reposait sur « يحسبه هلك ». Elle s'appuie désormais sur « أعظمَ منَ الحياة » : « إكبار من صديق يرى أنّ الحياة كانت أضيق من صاحبه ». L'explication dit que la formule est la parole d'un témoin et ne tranche pas.
3. **`02-boss` q6 (الضيعة)** : le geste d'adieu n'est pas dans la phrase, et أبو هريرة vient d'annoncer qu'il a acheté une autre ضيعة (ص 73). La question porte maintenant sur la fonction du propos dans le dialogue. Clé d : « يخبر الصديق بأنّ أرضا هُيّئت لتثمر صارت ملكا له ».
4. **`04-defi` q1 (ملاحم / مآس)** : l'ancienne clé plaçait la p. 76 avant la p. 67, alors que بكّار parle de début puis de fin. L'explication citait en outre le rang des options.
   - Clé b : « لم يبقَ إلاّ أن أطلب ذاتي مُطلقًا » ثمّ « وانصرفت مُظلم العقل والقلب »
   - c : le même couple, inversé.
5. **`04-defi` q2 (بويير)** : lecture fondée, mais elle appartient à محمّد آيت ميهوب (ص 74). Elle lui est attribuée, et la tâche change : quel avis s'y oppose directement ?
   - **a** الحفناوي الماجري: البطل « لا يتقدّم ولَوْ خطوةً » (ص 83)
   - b الخبو (ص 74), c الجميل (ص 75), d طرشونة (ص 89).
6. **`04-defi` q4 (عصر)** : « رحلة الإنسان » n'est pas dans la citation. Celle-ci est prolongée jusqu'à أبو نواس، المعرّي، الغزالي. Clé c : « البطل يعبر عصورا متباعدة، فتتجاوز قصّته حياة رجل واحد ».
7. **`04-defi` q5 (مريم)** : « آخر ما يشدّه إلى الناس » est une interprétation ; le manuel pose la question (ص 78) sans y répondre. Clé b : « تُدخل في نشوة البلوغ ذكرى شخصيّة تجمع الولادة والفقد ».
8. **`04-defi` q6 (البعثان)** : symétrie fondée, à attribuer à عمر بنور, cité : « ينغلق النصّ على ذاته ويتّصل أوله بآخره » (ص 86). Clé d : « يُظهر مشهد دعوة وموعد يعود وقد انقلب الداعي والوقت ». « البطل تغيّر », non prouvé, est retiré.
9. **`03-revision` q3 (نسق)** : la phrase citée ne donne aucune durée, alors que le cours exige de comparer durée et longueur. Remplacée par « وبقيتُ كذلك أياما طِوالا لا أعلم ما أصنعُ حتّى كِدت أجنُّ » (ص 61) ; clé b : « سرد مجمل يطوي أيّاما كثيرة في جملة واحدة ».
10. **`03-revision` q5 (الوجوديّة)** : rejouait la définition et le `::: verifie`. Porte maintenant sur le texte d'المسعدي (ص 60) : « ... بما أودع فيها من إرادة حرّة » et « خالقا لمصيره بيده خلقا حرّا ». Clé c : « هبة من اللّه، يصنع بها الإنسان مصيره بيده هو ».
11. **`cours.md`, p. 80** : réserve coupée → « كأنّه وسطٌ بين الحياةِ وحياةٍ أخرى ». La fiche C14 a la même coupe.
12. **`cours.md`, أبو رغال** : le cours donnait l'échec comme un fait, alors que le تمهيد de la p. 72 dit qu'il « علّمه الحكمة وخلّصه من الضّياع ». Les deux sont maintenant confrontés dans le `::: piege`.
13. **`cours.md`, مقال** : l'exemple restait général, sans un seul شاهد. Remplacé par le sujet de juin 1985 (ص 90), avec trois شواهد de trois expériences (ص 50، 72، 61) rangés selon la problématique.

## MINOR (tous dans le script)
- `quiz` q1 : l'explication disait que la question d'أبو هريرة suit l'aveu de ظُلمة ; c'est l'inverse. Énoncé et explication refaits, clé resserrée sur « تحجب عن صاحبها ما حوله ».
- `01-pratique` q5 : « تفتح », au féminin, désignait ظُلمة ; les quatre rôles sont passés au مصدر. q4 : glose citée exactement (ص 67).
- `02-boss` q4 : « هلاكا متبادلا » était inexact → « يُهلك أحدهما ».
- `cours.md` :
  - fin du جهاد : le manuel laisse la question ouverte (ص 57), c'est dit ;
  - définition de وظيفة الإخبار mal introduite ;
  - « بلى » vaut après toute négation, pas seulement après une question ;
  - piège « خسارة ماليّة », artificiel, remplacé ;
  - « بدعوة صديق عند الفجر » : c'est le départ qui a lieu à l'aube ;
  - « ويجيب طرشونة » : il ne répond pas à الماجري ;
  - « إنكارا » retiré du piège sur Sartre.

## Réponses à tes autres points
- **Fin ouverte** : ni mort ni salut affirmés dans une clé, une explication ou le cours. J'ajoute la question du الخبو : « أين مضى أبو هريرة ؟ » (ص 81).
- **P. 57, 62, 89** : pages et citations exactes, vérifiées à l'image.
- **Étiquettes** : `ma3na-ghayr-madhkur` passe de 37 à 18 emplois.
  - Étiquette neuve `arabe.riwaya.qawl-maqlub` (« تقلب معنى الشاهد إلى ضدّه ») : 12 distracteurs.
  - Réemplois : `arabe.aqli.lafz-kharij-siyaq` (6), `arabe.ghufran.wazifat-hiwar` (1).
  - Les 18 restants prêtent bien au passage une idée absente.
- **الوجوديّة** : l'écart avec Sartre est exact et attribué à طرشونة (ص 85).
- **Soufisme** : seulement la définition de la p. 70 et le lexique du poème (ص 76-77), sans jugement.
- **Doublons** : aucun avec le chapitre 13 (0 paire proche). Le مقال n'apportait pas de geste vraiment montré par rapport au 12 ; avec le nouvel exemple, si : choisir des شواهد dans plusieurs expériences et les ranger par problématique.
- **Voix** : héros, narrateur, محدّث et auteur ne sont pas confondus ; aucun renvoi à l'autre roman.

**Reste ouvert** : dans la fiche C14, rétablir « كأنّه » (ص 80). Y ajouter aussi les passages que j'ai pris directement dans le manuel et qu'elle n'a pas (ص 50، 52، 60، 61، 72، 81، 86), sinon un contrôle fait contre la fiche seule les signalera.
