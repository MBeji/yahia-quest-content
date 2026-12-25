# Audit des missions arabe bac lettres, chapitres 16 (05-08) et 18 (05-11)

## VERDICT : NE PART PAS en l'état. PEUT PARTIR une fois `fix.py` appliqué et les gates du moteur verts.

**Script :** `/tmp/claude-0/s/038429364870/scratchpad/audx18/fix.py <racine du corpus>`
- Il touche 36 champs, 15 questions et 9 fichiers. Toutes les vérifications d'unicité passent avant la première écriture.
- Essayé sur une copie, supprimée depuis. **Pas exécuté sur le dépôt**, que je n'ai pas modifié.
- Contrôles sur la copie :
  - prettier vert et `lot-lint` sans remarque ;
  - seuls `prompt`, `text` et `explanation` changent ; clés, étiquettes et structure sont identiques ;
  - une seconde exécution s'arrête avant toute écriture.
- **Pas lancés :** `content:check`, `content:qa:strict` et `content:tranche`. `engine/content` pointe sur le dépôt : à lancer après application.

## Chiffres
| | |
|---|---|
| Missions | 11 |
| Questions auditées | **57** (compte par script : 21 + 36 ; la commande disait 60) |
| Clés fausses | **0** |
| BLOCKER | 0 |
| MAJOR | 8 |
| MINOR | 7 |
| Questions retouchées | 15 |

J'avais les clés sous les yeux pour 16/* et 18/05-08. Seules 18/09-11 ont été résolues sans voir la clé, et mes réponses concordent.

## BLOCKER
Aucun.

## MAJOR (corrigés par le script)

**1. 16/07 Q2.** « أموت كلّ يوم… » est déjà dans 16/01 Q1, et c'est une hyperbole de personnage, pas un traitement du temps. Contenu neuf (p. 142, vu sur l'image), clé a :
- Prompt : يروي عمر ليلة رؤاه في الحديقة فيقول: « وتذكّرت الإحساس الباهر الّذي سبق الرّؤيا ساعة الفجر بالصّحراء ». أيّ تصرّف في الزمن يعبّر عن أزمته هنا؟
- a : لاحقة تردّه إلى نشوة مضت ما زال يطلب مثلها
- b : سابقة تخبر بنشوة ستقع له بعد خروجه من عزلته
- c : ترتيب طبيعيّ تُروى فيه النشوة لحظة وقوعها
- d : إيقاف للزمن يصف فيه السارد منظر الصحراء
- Explication : « تذكّرت » تعيد إلى السرد إحساسا سابقا لليلة الرؤيا، فهي لاحقة ذاتيّة. وعمر ينتظر أن تعود تلك اللحظة، ولا خبر هنا عن آت ولا وصف للمكان.

**2. 16/07 Q4.** Rejoue le chapitre 15 : cours §3, et citation déjà dans 15/04 Q6. Contenu neuf (p. 147-148), clé c :
- Prompt : في آخر الرواية يأتي عثمان إلى عمر في عزلته، فيخبره بأنّه تزوّج بثينة وبأنّها تنتظر مولودا وبأنّ الأسرة في خطر، فيجيبه عمر بصور من رؤياه. […] ماذا يكشف وصول هذه الأخبار مجتمعة عن أزمة البطل؟
- a : أنّ الأحداث المذكورة وقعت كلّها ساعة الزيارة نفسها
- b : أنّ الأخبار سوابق تبشّر بشفاء البطل ورجوعه إلى عمله
- c : أنّ زمن أهله مضى دونه، وهو مقيم في زمن رؤياه
- d : أنّ عمر تابع حياة أسرته يوما بيوم وهو بعيد عنها
- Explication : وقع الزواج والحمل في غيابه، ولم يعلم بهما إلاّ من زائره، فالزمن الخارجيّ سار دونه. وجوابه بألفاظ رؤياه يدلّ على أنّ زمنه الداخليّ انفصل عن زمن أهله.
- Réserve : le cours 16 commente la même scène (« حوار لا يلتقي »), avec une autre tâche.

**3. 16/08 Q5.** « خامره شعور… » : même citation et presque même tâche dans le cours 16 et dans 04 Q6. Nouvelle citation (p. 163), clé b inchangée :
- Prompt : يسأل عثمان عمر عمّا يدور في رأسه، فنقرأ قبل جوابه: « وكان الألم قد حرّره من الحرج والحياء والخوف ».
- c : أنّه رؤيا، لأنّ الألم لا يحرّر صاحبه في الواقع
- d : أنّه حوار خارجيّ، لأنّ عمر يصرّح لعثمان بهذا الإحساس
- Explication : « حرّره » بضمير الغائب، فالعبارة للسارد يخبر بها عن باطن الشخصيّة، ولا يسمعها عثمان ولا يقولها عمر لنفسه. فيتبيّن أنّ للسارد أداة ثالثة تكشف الباطن، غير الحلم والحوار الباطنيّ.

**4. 16/08 Q2, r1.** Citation déjà classée « parole intérieure » dans 01 Q1. Nouveau texte (p. 163) :
- يتساءل عمر دون أن يخاطب أحدا: « كيف أقبل بعد ذلك أن أنظر إلى ملف قضيّة »

**5. 16/05 Q6.** Renvoyait à une consigne jamais citée. La fin du prompt devient :
- يقول السؤال الموجّه: «النّصّ لحظةُ ولادةٍ يتهاوى فيها عالمٌ لينشأ آخرُ». كيف تقرأ هذه الولادة؟

**6. 18/10 Q3, d (clé).** S'appuyait sur le تمهيد, donc sur les mots du manuel et non sur la pièce. Nouveau texte (p. 214, didascalie vue sur l'image) :
- d : يتأثّر شهريار بالوداع، ثمّ « يتحرّك في عزم » طالبا السفر
- Début de l'explication : المقاومة فعل يواجه العائق: يغلب الملك أثر الفراق ويمضي في سعيه إلى تحرير جسده.

**7. 18/10 Q4.** La phrase de معلوف est la définition même du cours 17. Contenu neuf (الحكيم, p. 242, vu sur l'image), clé c :
- Prompt : ويقول الحكيم إنّ إرادة الإنسان عنده « حرّة في حدود خاصّة ». ماذا يضيء هذا الرأي من اجتماع الصمود والهزيمة في شهريار؟
- a : أنّه مسيّر في كلّ أمره، فلا معنى لمقاومة تصدر عنه
- b : أنّ إرادته مطلقة، فليست هزيمته إلاّ مصادفة طارئة
- c : أنّ حرّيّته تتيح له المقاومة، والحدود تفسّر هزيمته
- d : أنّه يعرف الحدود من البداية، فيستسلم لها دون كفاح
- Explication : « حرّة » تجعل التحدّي ممكنا، و« في حدود » تجعل له نهاية لا يتخطّاها. ويعدّ الحكيم شهريار ممّن لم يستسلموا إلاّ بعد « التحدِّي والنضال والكفاح »، فليس مسيّرا كلّه ولا مستسلما من البدء.

**8. 18/11 Q4.** « أحد طرفي التعادل » n'était ni expliqué ni cité. La fin du prompt devient :
- ويرى الحكيم أنّ موضوع مسرحيّته اختلال التعادل بين الفكر المطلق والإيمان العاطفيّ. كيف يخدم هذا الجواب تمثيل أحد هذين الطرفين؟

## MINOR (corrigés par le script)
- **16/05 Q3, d (clé)** : l'escalade n'est pas prouvée → تكشف توتّرا يلازم أجوبة عمر كلّما سأله أحدهما
- **16/06 Q5** :
  - c (clé), ambiguë → يبيّن أنّها ترضى بواقع يرفضه عمر، فلا تطابقه
  - d, accord : لم يسبقهم → لم يسبقها
- **16/08 Q4, b** : citation de قسومة tronquée et non attribuée → وصف الطبيعة وهي تتغيّر مع حاله، كما لاحظ قسومة
- **18/05 Q5** : la clé était la seule option à guillemets.
  - a → سافر الملك، ثمّ نزل خان أبي ميسور وجلس على « طير الرّخّ »، ثمّ عاد إلى قصره ورحل من جديد
  - b : « انتهى أمره » → « انتهى في نظرها » (la fin reste ouverte)
- **18/07 Q4, explication** : « لا تقتل إلاّ من… » était trop absolu → وتعلّقه بصورة المرأة حتّى صارت كلّ شيء عنده يفسّر شدّة الصدمة.
- **18/08 Q5, c (clé)** : le texte dit « صورتنا » → بوجود يردّ إليه صورة الذات، فلا ينفذ إلى ما وراءها
- **18/10 Q2, r2** : contexte vague → قول شهريار حين تسأله زوجته أن يهوّن على نفسه: « فات الأوان » (p. 237)

## Points à trancher
- **16/05 Q5** : garder. La transcription ne nomme pas le locuteur, et la question non plus (« يقال لعمر », « محاوره »).
- **16/08 Q4 et Q5, frontière avec القصّ النفسيّ** : saine. En Q4, la description de la nature n'est ni rêve ni monologue. En Q5, la troisième personne et l'absence d'auditeur décident.
- **18/06 Q5, « صهْ… »** : garder. Ce n'est qu'un distracteur, avec une autre tâche. Texte et locuteur exacts (شهريار, p. 225).
- **18/06 Q3** : « طيرُ الرُّخِّ » est bien dit par شهريار (vu sur l'image p. 225). La fiche laissait croire à أبو ميسور.
- **18/09 Q5** : garder, clé unique.
  - طه حسين (p. 229) dit « محاورة فلسفية » mais loue la forme dramatique, sans réserve sur la scène.
  - معلوف (p. 244) lie bien l'absence d'action à la séparation entre poésie et mouvement.
- **Étiquettes `arabe.riwaya.*` sur la pièce** : garder toutes. Aucun libellé employé ne dit « رواية ». Le seul qui serait faux (`ra2y-naqid-khalt`) n'est pas utilisé.
- **Fins ouvertes, symboles, stéréotypes, renvois entre œuvres** : rien à reprendre après les retouches ci-dessus.

## Citations
**Méthode.** Chaque citation a été cherchée par script dans le manuel et les transcriptions d'examen, puis comparée aux cours, quiz et exercices des chapitres 13 à 18. Aucune introuvable. Contrôle sur image : p. 142, 153, 214, 225, 238 et 242, plus une partie de la p. 163. La phrase de 16/08 Q5 et celle de Q2 r1 (p. 163) ne sont vérifiées que sur la couche texte.

**Pages vérifiées :**
- **16** : 102 (الروافد), 131, 134, 137, 142, 144, 147, 157 (« لا تظهر »), 158, 163.
- **18** : 177, 195, 196, 199, 201, 208, 213, 214, 217, 220, 222, 225, 226, 232, 234, 237, 238, 242, 243, 244, 245-247.

## Laissé tel quel, à votre appréciation
- **18/05 Q2 et 18/11 Q2** : quelques citations figurent déjà dans les cours 17 et 18, mais la tâche diffère.
- **Pages non imprimées** : les missions de 16 et 18 n'affichent pas « (ص N) », comme une partie des autres chapitres. Le brief ne l'exige pas dans l'énoncé, je n'ai rien ajouté.
- **Chapitres 13-14** : comparés par recherche de citations seulement, sans lecture intégrale. Aucun recoupement.

## Seconde résolution (session)

L'auditeur avait les clés sous les yeux pour 16/05 à 16/08 et 18/05 à 18/08. La session a donc résolu ces 8 missions sans voir la clé, après correction. Toutes les réponses concordent sauf 18/06 Q5 : l'option b (« هذه الأوتادُ تربطنا إلى الأرض », dite de ses jambes) reportait l'entrave sur le corps et se défendait. Elle est remplacée par « لا أريد العودة إلى الأرض ».
