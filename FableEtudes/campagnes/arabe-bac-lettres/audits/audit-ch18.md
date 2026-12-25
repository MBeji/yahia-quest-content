# Audit : `18-masrahiya-shahrazad-2`

**Verdict : ne part pas en l'état** (0 BLOCKER, 14 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues, 0 clé fausse.
- **Citations** : 116 passages entre « » contrôlés par script contre le manuel, aucun inventé, aucune page fausse. Quatre absents sont des phrases d'élève. Le cinquième, « هذا السجن الذي يدور », est coupé en colonnes dans le texte extrait ; l'image p. 237 le confirme.
- **Images relues** : p. 213, 218, 231, 232, 235, 237, 238, 243. Le reste a été relu dans `txt/` seulement.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud18/fix18_audit.py <racine du corpus>`
- Essayé sur une copie, **non exécuté sur le dépôt**. Il vérifie tout par `assert` avant d'écrire et s'arrête si on le relance.
- Il modifie les 8 fichiers du chapitre et `misconceptions.json` (même verrou qu'`addtag.py`) : 1 étiquette ajoutée, 1 mot corrigé dans un libellé.
- **Passer Prettier sur le chapitre juste après.**

**Moteur**
- **Dépôt actuel** : `content:check`, `qa:strict`, `figures:check` et `tranche --changed --fresh --strict-lessons` sont verts, sans avertissement sur ce chapitre.
- **Copie corrigée** : les trois premiers sont verts, ainsi que `tranche --subject arabic-bac-lettres --chapters 18 --fresh --strict --strict-lessons` (clé la plus longue 0/29, positions 8/7/7/7).
- `--changed` n'a pas été relancé sur la copie. J'y ai retiré les missions `*-examen*` de la matière : une mission du chapitre 01 en cours d'écriture faisait échouer `content:check`. Ce n'est pas un défaut du 18.

## MAJOR

**Cours**
1. **Exemple du البطل contredit la définition.** Il prouve الكبرياء par « منزلة فوق الإنسان », alors que le cours la définit comme la poursuite de l'action malgré les obstacles. → « 3. ولا يكفي القول لإثبات الكبرياء، **لأنّ** الكبرياء مواصلة للفعل رغم العوائق، وهذا إعلان لا فعل. فنطلب شاهدها في الأسفار. »
2. **Tableau du البطل donné comme un fait.** Il devient « الاختبار من وضعنا », avec une colonne d'objections :
   - الرفض : « لا أريد أن أشعر » / « ما أبعدَك عن الروح » (ص 213)
   - الكبرياء : يعود من السفر خائبا ثمّ يرحل من جديد (ص 237-238) / يرى معلوف في السفر « الهرب » (ص 244)
   - الصدق : « لا أريد العودة إلى الأرض » (ص 238) / يتّهمه قمر: « أنت تتصنّع الجمود » (ص 232)
3. **Exemple « نهاية دورة » : ordre des répliques inversé.** P. 238 (image), « شهريار آخر الذي يعود » précède « شعرة بيضاء ». Exemple refait dans l'ordre du texte.
4. **غالي شكري tronqué** (p. 243) : sa réserve sur la mort et le بعث manquait. → « لا يتخلّى عن التفكير في الموت والبعث، لكنّه يجعله إطارا لتوقّف الإنسان العاجز عن إدراك كنه الوجود »
5. **طرابيشي coupé, phrase incorrecte** (« أنّهم وجوها ») → « ليسُوا إلاّ وجوها ثلاثة لإنسان واحدٍ أو مراحلَ ثلاثا من تطور إنسان واحد » (ص 223).
6. **Il manque le jugement d'al-Hakim sur sa pièce** (p. 218), notion 3 de la fiche et citation du bac 2019. Ajout : « الفكر المطلق » (شهريار), « الإيمان العاطفي » (قمر), « في إطار مشكلة المكان ودورته ».
7. **المقال** :
   - le piège interdit de suivre l'ordre des scènes, alors que le plan modèle le suit : phrase d'explication ajoutée ;
   - le geste (preuves prises à plusieurs endroits) était déjà celui des chapitres 14 et 16. Geste propre au théâtre ajouté : « سمّ قائل الشاهد ومخاطَبه، وقابله بالإشارة الركحيّة أو بردّ الطرف الآخر: قد يكذّبان ما يدّعيه. »

**Questions**

8. **`04-defi` q1** : l'application est légitime, mais n'était annoncée ni dans l'énoncé ni dans l'explication (détail plus bas).
9. **`01-pratique` q3** : clé non prouvée par la citation, et éloge de قمر après son suicide. Remplacée :
   - Énoncé : يسمع قمر في الخان خبرا عن الملكة، فيثور ويشتم الحاضرين. فيقول شهريار لصاحب الخان: « رفيقي ضاقَ صدرُه انتظارا يا أبا ميسور » (ص 231). ما غاية الملك من هذا القول؟
   - a أن يلوم صاحب الخان على بطء خدمته / b أن يعلن أنّه لم يلحظ ثورة رفيقه / **c أن يستر السبب الحقيقيّ لثورة قمر** / d أن يطلب من الجلّاد إعادة الخبر
10. **`02-boss` q4** : même clé que `04-defi` q5 (الترتّب), et la mort de قمر servait encore d'exemple. Remplacée :
    - Énoncé : مسرحيّة (من وضعنا): يجمع قاض أدلّة عن سارق مجهول. وتقوده الأدلّة إلى أن يكتشف أنّ السارق ابنه، فينقلب من طالب عقاب إلى مدافع. ما نوع الحبكة عند أرسطو، ولماذا؟
    - a بسيطة: بطلها واحد وقضيّتها واحدة / b بسيطة: الكشف فيها مترتّب على ما سبق / c مركّبة: شخصيّاتها كثيرة ومتخاصمة / **d مركّبة: كشف ولّده البحث وقلب مجراه**
    - Le cours définit maintenant الحبكة et الكشف.
11. **`02-boss` q2** : « جسمه » ambigu, clé vague. → « يشير إلى جسم قمر » ; clé a : « أنّ قمرا يجهل من أين يأتي حبّه ».
12. **`03-revision` q5** : l'énoncé disait « بقلبه / بعقله » et la clé « القلب / العقل ». Remplacée : « بمَ تنبّه شهريار؟ »
    - **a أنّ وزيره قد يسبقه إلى ما يطلب** / b أنّ سفره قد يبلغه ما يعجز عنه قمر / c أنّ وزيره قد ينازعه على الحكم / d أنّ القلب والعقل قد يضلّان معا
13. **`03-revision` q6** : répétait `quiz` q5 (إنّ + اللام), distracteurs absurdes. Remplacée par اسم الفعل, enseigné mais jamais testé :
    - Énoncé : يسأل قمر: أهنا خاتمة رحلتنا؟ فيردّ شهريار: « رحلتنا ؟ صهْ أيها الأبلهُ ! » (ص 225). ماذا يفعل الملك باسم الفعل « صه »؟
    - a يحثّ قمرا على الإسراع في السفر / b يتضجّر من طول الرحلة ومشقّتها / **c يقطع كلام قمر لأنّه لا يقبله** / d يقرّ بأنّ الرحلة بلغت نهايتها
    - « هيّا » et « أفّ » ajoutés au cours (ص 227).
14. **`quiz` q4** : la métaphore n'était pas démontrable et deux distracteurs contredisaient la pièce. L'énoncé cite maintenant « بكل ضعفها البشري » (ص 229). Distracteurs refaits.

## MINOR (tous dans le script)
- **Tableau du بناء** : « التقسيم من وضعنا », colonne « ما يسنده » ajoutée.
- **Définitions** : الذروة précisée ; الرفض complété (« ويأبى الهزيمة ») ; القصر : « من طرقه » au lieu d'une règle absolue ; الإغراء et العودة الخالدة expliqués.
- **`quiz` q2** : contexte ajouté. `quiz` q1, q3 et q5 : distracteurs retouchés.
- **`01-pratique` q6** : « قد كان رجلا » remplacé par « ومع ذلك أحبّك يا قمر » (ص 232).
- **`02-boss` q3, q5 et q6** : distracteurs ou explications retouchés.
- **`04-defi`** : q2, deux distracteurs disaient la même chose ; q3, citations de شكري et طنوسي resserrées ; q4, « نطبّق المعيار » annoncé ; q6, voyelle présente dans la seule clé.
- **Ordre** : `02-boss` et `04-defi` commencent par leur question d2.
- **Étiquettes inadaptées** corrigées, dont العرض → `aard-khalt` et sens inversé → `qawl-maqlub`.
- **Sujet 2001** : « يسعي » (coquille du manuel) → « يسعى ».

## Réponses à tes points
- **`04-defi` q1** : application **légitime**. بن يحيى parle de « مختلف أعماله الذهنية » (p. 235), et le chapitre 17 range شهرزاد parmi elles (p. 175). Le cours, l'énoncé et l'explication le disent maintenant. Clé : « طبيعة مأسوية تنتهي بهزيمة الإنسان بعد مقاومة » (بن يحيى، ص 235).
- **الكبرياء et الصدق** : à garder, mais attribués et discutés (MAJOR 2).
- **خبر الجلّاد, « تغيّر فجئي »** : fondé. Il répond à la définition p. 234 : قمر explose et le roi dit « إنّا ذاهبان » (p. 231). La p. 233 lui donne une fonction dramatique. Le manuel ne le classe pas lui-même : attribué, pas retiré.
- **Héros tragique et fin du cycle** : aucune clé ne tranche ; les lectures sont attribuées.
- **Suicide de قمر** : le mot n'apparaît qu'une fois, sans moyen ni détail. Trois passages retirés (`01` q3, `01` q6, `02` q4). Restent `03` q2 et q3, sobres et utiles à l'intrigue.
- **العبد** : aucun jugement racial. Le piège attribué à طنوسي (p. 247) est juste.
- **Foi, retour, résurrection** : attribués, sans jugement. Les locuteurs sont justes partout.
- **Citations de la pièce** : toutes prises dans les extraits, aucune chez le critique des p. 245-246. Les quatre hors fiche sont exactes, image à l'appui : « لا أريد أن أشعر » (213), « ولا شيء يعنيني وراء الستار » (237), « نعم قد كان رجلا » et « أما أنت يا شهريار » (238).
- **Ordre** : aucune question sur l'ordre d'un plan. La seule question d'ordre (`03` q2) est chronologique et n'a qu'une solution ; énoncé rendu plus explicite.
- **Chapitre 17** : aucun doublon de question. Aucun renvoi à l'autre pièce.
- **Étiquettes neuves** : justes dans les trois langues. Un seul mot changé, fr « sommet » → « point culminant ». J'ajoute `arabe.masrah.uslub-tasmiya-khalt` : `uslub-bila-athar` parle d'effet mal vu, alors que ces distracteurs se trompent de procédé.
