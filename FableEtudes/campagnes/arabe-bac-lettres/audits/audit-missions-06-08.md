**Verdict : NE PART PAS en l'état. PEUT PARTIR une fois `fix.py` appliqué.** Aucun BLOCKER, aucune clé fausse.

Script : `/tmp/claude-0/s/038429364870/scratchpad/audx06/fix.py <racine du corpus>`. Il pose 81 remplacements sur 34 questions et 9 fichiers.
- Chaque fragment est vérifié unique dans sa question avant toute écriture.
- Il est essayé sur une copie et **n'est pas exécuté sur le dépôt**. Il porte tous les textes exacts ; je cite ici ceux qui comptent.
- Sur la copie corrigée : `content:check`, `qa:strict` et `tranche --strict` (06, 07, 08) sortent en 0, et Prettier est conforme. `lot-lint` ne signale rien (passé avant une dernière retouche de l'énoncé de 2011-controle Q4). 0 clé la plus longue sur 117.

## MAJOR (corrigés dans le script)
1. **2009-controle Q3** (`ordering`) : l'ordre est démontrable. Mais une étape, « ليست كلّ النتائج صحيحة », livre la clé de Q4, et l'exercice double celui de 2015-controle Q3. Remplacé par un choix unique : « أيّ شاهد من « الحيوان » يخدم هذا الرأي مباشرة؟ ». Clé c : « يفصل في خبر الكَلَب ما عاينه عمّا بلغه، فيُعرف مصدر كلّ كلام ».
2. **2016-controle Q3** (`matching`) : plusieurs appariements étaient défendables (استنبطوا ↔ كشفوا أغطية الجهل, وضعوا الكتب ↔ يحتذون). Les trois entrées de gauche portent maintenant « حقيقة العلم: », « طريقة العمل: », « الغاية: », et l'énoncé dit « من الجهة نفسها ». Citation de l3 prolongée jusqu'à « والأخلافِ من بعدِهم ».
3. **2016-controle Q5** : « فيصير التمييز بينهما ضرورة » n'est pas dans le passage. Clé : « يجعل وجود الصنفين معا أمرا دائما لا حالة عابرة في عصر بعينه ».
4. **2010-principale Q5** : la peur du sultan pousse à jurer, elle n'explique donc pas le refus. L'explication raisonnait à l'envers. Clé : « تبيّن أنّ امتناعه لا تثنيه الهيبة ولا يفسّره حبّ ولا جمال ولا نسب ».
5. **2011-principale Q2, Q3, Q5, Q6** : « يقول المجيب » ne nommait personne et l'échange était absent, donc la question ne se lisait pas seule. Le Vizir ابن سعدان et التوحيديّ sont nommés, avec l'objet de la discussion.
6. **2011-controle Q3** : rejouait 03-revision Q4 et le tableau du cours. Remplacé par un appariement entre trois paroles de التوحيدي et leur moyen de persuader (قياس, واقع, قول منقول). Citations vérifiées sur l'image de la p. 226. Celle de l2 et l'attaque de l3 (« وشيْخُنَا أبُو سُليْمانَ يَقولُ كثيرًا ») viennent du manuel : elles ne sont ni dans la fiche ni dans le cours.
7. **2011-controle Q5** : options de 87 et 89 signes contre 56, et cas grammatical fautif après « لأنّ ». Clé : « هو خاطئ، لأنّ نتائج العقول عنده تتفاوت صفاء وكدرا وكمالا ونقصا ». L'énoncé de Q4 livrait cette clé (« تفاوت نتائج العقول ») : reformulé.
8. **2013-controle Q3** (`multi`) : « أيّ الملاحظتين » annonçait le nombre de réponses et deux distracteurs s'éliminaient à vue. Énoncé et distracteurs c et d refaits.

## MINOR (corrigés dans le script)
- **2010-principale** : Q4, clé plus fidèle et lien avec « تُعشَقُ ». Q6, coupure rétablie (« ويَبخِسُونهنّ أكثرَ حُقوقهنّ ») et énoncé reformulé.
- **2014-principale** : Q3, attribution à الجاحظ. Q4, « منطلقا من قول عمر ». Q6, glose de « هذه الأمور » et clé « …ويجعل الإثم في ترك الفرض لا في المباح ».
- **2016-controle** : gloses ajoutées en Q1, Q2, Q5, Q6.
- **2009-controle** : Q4, « المقال المطلوب » explicité. Q5, « أبا الجهم » devient « رجلا », car le manuel alterne أبو الجهم et ابن الجهم.
- **2015-principale** : Q5, ajout de « فالتّدبيرُ في ذلك التَّثبّتُ », qui prouve la clé.
- **2015-controle** : Q3, sujet cité en entier, « ثمّ » retiré, étape qui annonçait Q4 reformulée. Q2, Q4 et Q5 retouchées.
- **2011-controle** : Q2, clé « فلا سبيل إلى رفعه ».
- **2013-controle** : Q4, fausse citation du sujet remplacée par la vraie, clé sans « معصوما ». Q5, opinion rappelée ; l'explication ne donne plus raison à un camp.

## Points signalés par l'auteur
- **2013-controle Q4 et Q5** : l'énoncé suffit. « ليس… في كلّ وقت » prouve la restriction, et la remarque de la p. 204 est exacte.
- **2009-controle Q2** : l'énoncé suffit. Phrase conforme à la fiche (تمهيد, p. 183).
- **2015-controle Q2**, شاهد du chapitre 06 : admis, c'est la même œuvre et le chapitre est antérieur.
- **`ordering` de méthode** : l'ordre est unique dans les deux cas, grâce aux renvois entre étapes. Je garde celui de 2015, je remplace celui de 2009 pour la fuite et le doublon.
- **2014-principale Q6** : la question d'ordre est en fait **Q4**. L'ordre b, d, a, c est celui du raisonnement du texte à partir de la parole de عمر, et il est unique.
- **2011-controle Q5** : les mots « التعصّب واللجاج » sont fidèles (p. 226), mais mal insérés dans la phrase. Reformulé sans guillemets.
- **النساء, الغناء, الطيرة** : aucune généralité ni avis religieux. J'ai renforcé les attributions, et l'explication de الغناء Q6 précise « لا حكم نقرّره ».
- **2015-principale 3** : pas de redite. La fin du texte n'apparaît que dans une étape de Q6, et brièvement en contexte de Q5.
- **Voix** (الجاحظ, celui qu'il rapporte, l'adversaire) : bien distinguées ; seul « المجيب » était flou.

**Laissé de côté par l'auteur**, à juste titre : avis personnels, audace de الجاحظ, limites de la « نزعة العقليّة », argument de la naissance du Christ. Aucun aspect fermé important n'est oublié.

**`chapter.json`** (06, 07, 08) : la source d'examen est ajoutée une seule fois, en dernière position. Je n'ai pas comparé ces fichiers à leur version antérieure.

**Limite** : les citations d'examen sont contrôlées par script contre les transcriptions, sans rouvrir les images des sujets, faute de mot décisif douteux.

**Chiffres : 49 questions, 0 clé fausse, 34 questions retouchées, dont 2 refaites (2009-controle Q3, 2011-controle Q3).** Je n'ajoute aucune étiquette et n'en retire aucune.
