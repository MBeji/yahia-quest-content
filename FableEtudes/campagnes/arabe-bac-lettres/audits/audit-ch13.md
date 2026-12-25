# Audit : `13-riwaya-masadi-1`

**Verdict : ne part pas en l'état** (1 BLOCKER, 9 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues, 1 clé contredite par le manuel (`02-boss` q5). Les autres clés sont justes, mais quatre d'entre elles étaient mal prouvées ou visibles.
- **Citations** : 82 passages entre « » contrôlés par script, aucun inventé ni mal paginé. Une seule est coupée sans « ... » (p. 15).
- **Images relues** : p. 16, 30, 32, 35, 39 et 45. Les autres pages ont été relues dans `txt/` seulement.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud13/fix13_audit.py <racine du corpus>`
- Il est essayé sur une copie et **n'a pas été exécuté sur le dépôt**. Il vérifie tout par `assert` avant la première écriture ; relancé une 2ᵉ fois, il s'arrête sans rien écrire.
- Il modifie `cours.md`, `quiz.json`, les 4 fichiers d'exercices et 2 libellés de `content/misconceptions.json` (sous le même verrou qu'`addtag.py`).
- **Passer Prettier sur le chapitre juste après** : les tableaux sont à réaligner.

**Moteur, sur la copie corrigée**
- `content:check` et `figures:check` : verts.
- `qa:strict` et `tranche` : code 1, uniquement à cause de `12-waraqat-manhajiya`, présent dans ma copie. Il a deux `::: exemple` jamais fermés (`cours.md` l. 225 et 325) et 8 constats de patron ; peut-être encore en cours d'écriture. Rien sur le chapitre 13.
- Après correction, 94 citations contrôlées. La seule que le script ne retrouve pas (`04-defi` q3) est coupée dans `txt/` par un numéro de ligne ; je l'ai vue sur l'image p. 30.

## BLOCKER
**`02-boss` q5.** La clé a dit « وإلّا اكتفى منها ومضى ». Le manuel (p. 32, image) glose cette même phrase à l'inverse : « حتّى وإن فنيت ريحانة في حبّ أبي هريرة فإنّه لا يرتوي ». Question remplacée :
- Énoncé : يقول أبو هريرة لمن أشفقوا عليه: « وحسِبت أنّ في العشرة سعةَ النفس واليمُنَ والنعمة، فما كان منه إلاّ خلاءُ الخيبة ووحشة الوِحدة » (ص 45). حدّد القراءتين الصحيحتين.
- a يتوقّع الخيبة من الناس قبل أن يعاشرهم
- **b يراجع ظنّا قديما نقضته معاشرة الناس**
- c يأسف على مال ونعمة سلبهما منه الناس
- **d ينتهي وحيدا من حيث طلب الأنس بالناس**

## MAJOR
1. **`04-defi` q1 (الطمع / اليأس)** : la citation seule ne prouve pas la clé. Le texte la prouve juste après (p. 30) : « ويخاف أن يستقرَّ الجهدُ وينقطع الشوقُ », absent de la fiche. Mais q1 et q3 testent alors la même idée. Je garde cette preuve pour q3 et remplace q1 par une question sur الخطاب المنقول, enseigné mais jamais testé :
   - Énoncé : في خطبته أمام أحياء أذلّها أمير مستبدّ، يورد أبو هريرة كلام سادتها: « وقالوا : ما يولد منكم اليوم غدا نأكلُ جهدَه ونمتصُّ دمه » (ص 39). ما أثر نقل هذا الكلام بلفظه؟
   - a يختصر موقف السادة في خبر موجز يبعده عن السامعين
   - **b يُسمع القوم احتقار سادتهم لهم فيستثير غضبهم**
   - c يُظهر أنّ الخطيب يوافق السادة على ما قالوه
   - d يترك القوم يشكّون في أنّ السادة قالوا ذلك حقّا
2. **`04-defi` q3 (الشمس)** : la clé reste d, désormais prouvée. L'énoncé cite « يخاف أن يستقرَّ الجهدُ وينقطع الشوقُ » (ص 30), puis la phrase de la p. 31. Option b, qui contredisait l'énoncé → « يئس من بلوغ ما يريد فكفّ عن طلبه وارتاح ». Explication refaite.
3. **`02-boss` q4 (« كأنّه »)** : une seule réponse tient, la clé a. Mais « يستدلّ بالظاهر » n'était pas prouvé par l'extrait. L'énoncé cite maintenant aussi « ولم يزل أبو هريرة من ذلك العهد كالنَّافِر من النّاس. لم نر له قطّ بَعدها عطفةً ».
4. **`quiz` q1** : l'énoncé donnait la réponse (« 22 حديثا يرويها 16 محدّثا… مراحل من حياة البطل »). → تتصفّح « حدّث أبو هريرة قال... » فتجد قطعا كثيرة، لكلّ منها عنوان. ما أدقّ وصف لبنية الأثر كلّه؟
5. **`quiz` q2** : rejouait le `::: verifie` sur أبو سعد. Porte maintenant sur « حدّث هشامٌ بنُ حَارثةَ عن أبي عُبيْدةَ قال » (ص 45).
6. **`quiz` q3** : rejouait le `::: verifie` sur كهلان, et « خطبته » livrait la clé. Remplacée par le récit de la sœur : من صاحب الضمير في « لي »؟ La réplique de معن (p. 36) l'exclut. Clé d : « أبو هريرة، لأنّه يحكي هنا عن طفولته ».
7. **`cours.md`, exemple du تصدير** : « ما بدأ سؤالا في التصدير » est faux, la phrase d'إبسان n'est pas une question. Le cours taisait aussi l'avis de محمّد آية ميهوب (p. 23) : fonction de شرح العنوان, sans lien avec le contenu. Étape 3 refaite, étape 4 ajoutée ; `::: piege` et `::: methode` alignés (« في العنوان أو في المتن »).
8. **`04-defi` q4** : la clé était nettement la plus courte (52 contre 60 à 63). → « مظاهر الإخفاق وأسبابه، ثمّ حدود هذا الحكم، ثمّ تأليف للموقفين ».
9. **`03-revision` q5** : la clé reposait sur « منطق الحياة », non cité. La phrase de بكّار est maintenant entière ; clé : « أنّ أزمة البطل شملت نظرته إلى الحياة كلّها ».

## MINOR (tous dans le script)
**Questions**
- `quiz` q4 : ce n'est pas un rappel déguisé au sens du brief (d2, passage non commenté dans le cours), mais la clé recopiait le tableau. → « أحكام موروثة نقيم فيها دون أن نسائلها ». L'explication inversait aussi le texte (« آباءنا وجدوا فيه »).
- `02-boss` q3 : « قومه » est inexact, il parle à d'autres tribus. → « يخطب أبو هريرة في أحياء أذلّها أمير مستبدّ ».
- `02-boss` q2 : explication corrigée (« يبكي من القضاء ») et étiquette de b.
- `02-boss` q6 : l'ordre reprend le `::: retenir` ; difficulté 3 → 2.
- `03-revision` q6 : celui qui parle est l'ami, pas le محدّث ; l'énoncé le nomme. Étiquettes b et d → `uslub-bila-athar`.
- `04-defi` q5 : « كيانه » dans l'énoncé désignait « كياني » ; reformulé.
- `01-pratique` : q1 nomme le locuteur, q2 définition du تصدير, q4 étiquette de c.

**Cours**
- « كلّ تجربة » avait trois phases : faux selon le schéma p. 16 ; limité à الحسّ et الجماعة.
- « ناقش الرأيين » n'en donnait qu'un : ajout de celui d'المسعدي, « التخاذلَ والبغضاءَ والنهم » (ص 48).
- Le `::: verifie` de الجماعة répétait l'exemple du السراب : remplacé par « تكتفون بالصدقات وتنامون » (ص 39).
- « ومنه المرأة نفسها » → « ومنه إقامته عند ريحانة ».
- « لأنّه يمهّد للرحيل » : fausse cause, corrigée.
- Définition du التناصّ ajoutée ; « من أحاديثها » en tête du tableau, car il n'en cite que trois sur six ; « ... » ajouté à la citation de la p. 15.

## Réponses à tes autres points
- **« الكهف ليلا »** : « جماعة صامتة » était inexact, ils parlent. La ligne s'appuie maintenant sur le texte : صمت طويل، وريحانة « مطرِقةٌ كأنّها تصلّي » (ص 25)، ونشيد يذكر الصنمين أساف ونائلة (ص 29) ← مجلس طرب يتّخذ هيئة الطقس.
- **Texte 4** : le cours n'est pas faux, mais il faut prévenir l'élève, car le manuel pose la question p. 36. Paragraphe ajouté : وفي حديث الحقّ والباطل يقول الكتاب إنّ « الرّاوي عليم » (ص 36)، مع أنّ معنا شخصيّة حاضرة في المشهد. استشهد لهذا الوصف بقوله: « وقد أدركْنا فيه همّا باطنا » (ص 35). ثمّ بيّن حدّه: معن يسأل صاحبه ولا يفهم أسئلته، فعلمه بباطن البطل جزئيّ.
- **Voix et thèses** : pas de confusion entre auteur, محدّث et héros, hors `03-revision` q6. Les thèses critiques sont attribuées à la bonne personne.
- **Compagnon homonyme** : la phrase est exacte et utile, à garder ; le manuel n'en parle pas. La suite, « ولا نحكم على عقيدته », suggérait qu'il y aurait matière à juger. → « نحلّل أفعاله وأقواله بأدوات السرد، كأيّ شخصيّة في رواية. »
- **تجربة الحسّ** : traitée avec retenue.
- **Bornes** : aucun renvoi à l'autre roman. Le chapitre 14 n'est qu'annoncé ; ses expériences servent seulement de distracteurs et sont nommées dans l'explication de `quiz` q5.
- **Étiquettes** : les 11 libellés sont justes et réutilisables. Seul `binya-khalt` divergeait entre langues : fr « …celle d'un autre genre ou d'une autre forme », en « …another genre or form ». `sanad-matn-khalt` et `tasdir-bila-sila` ne serviront sans doute pas aux chapitres 15 et 16.

**Reste ouvert** : la fiche C13 n'a ni la phrase « ويخاف أن يستقرَّ الجهدُ وينقطع الشوقُ » (p. 30), ni la contradiction entre la glose de la p. 32 et une lecture littérale. Les y ajouter servirait au chapitre 14.
