**VERDICT : NE PART PAS en l'état ; PEUT PARTIR une fois `fix.py` appliqué.**

Script : `/tmp/claude-0/s/038429364870/scratchpad/audx02/fix.py <racine du corpus>`. Il fait 65 remplacements dans 29 questions et 7 fichiers. Tous les `assert` d'unicité passent avant la moindre écriture. **Il n'a pas été exécuté sur le dépôt.** Un second passage s'arrête sur l'assert sans rien écrire.

Résultats sur une copie corrigée du corpus :
- `content:check` : validé.
- `content:qa:strict` : 0 erreur (589 avertissements sur tout le corpus, pas triés un par un).
- `content:tranche --chapters 02,03,04 --strict` : clé la plus longue 0/111, aucune paire proche, aucun gabarit.
- `lot-lint` : rien à signaler. Prettier : OK.

**Citations :** les 52 vers cités après correction sont identiques à la transcription, voyelles comprises. J'ai aussi relu les images des 7 sujets. Aucune coupure « (...) » n'est masquée et aucun auteur n'est faux.

## BLOCKER
Aucun. Une clé contredit pourtant la vocalisation imprimée : c'est le premier MAJOR.

## MAJOR (textes exacts dans `fix.py`)
1. **2017-principale Q4** : « المدرِكان » porte une kasra, vérifiée à l'agrandissement. C'est donc un actif : la victoire *atteint*, elle n'est pas « ce qui est atteint ».
   - Clé : « السلاح يطلب، والنصر والتمكين يبلغان ما طلبه ».
   - Distracteur b : « السلاح يبلغ الغاية، والنصر والتمكين يطلبانها ». Explication reprise.
2. **2012-controle Q6** : le vers du lâche, cité seul, ne prouve pas le lien avec l'ennemi.
   - J'ajoute le vers qui le précède sans coupure sur la page (« وَالعِيَانُ الجَلِيُّ… ») et le contexte « ذكر المتنبّي خيلا تحاول طعان سيف الدولة ».
   - Clé : « تجعل جرأة الخصم في غياب البطل ظنّا يزول حين يراه ».
3. **2012-controle Q5** : « دفعوا ثمنه » n'est pas dans le vers.
   - Clé : « ثباتهم الذي أجادوه قديما صار هو نفسه معلّما لهم الفرار ».
   - L'énoncé dit maintenant qu'il s'agit des Roum. L'idée du prix payé passe dans l'explication, sous « ويُفهَم ».
4. **2018-controle Q6** : le vers dit les أحساب défaites et les épées intactes, pas un déplacement de la brisure.
   - Clé : « انهزمت الأحساب والعقول بعده مع أنّ السيوف لم تنكسر ». Glose imprimée de « فلول » ajoutée.
5. **2014-controle Q2** : le vers isolé ne dit pas que les nuages sont les chevaux. L'énoncé le pose désormais, la question devient « ما الذي تضيفه الصورة إلى مشهد الغارة؟ », et les 4 options sont réécrites.
   - Clé : « تجعل السلاح مطرا غزيرا لا يسلم منه أيّ مكان ».
6. **2017-principale Q1** (appariement) : c'était un repérage de mots (« السلاح » ↔ « سجلّ السلاح »).
   - La question demande maintenant quelle image du Muʿizz dessine chaque vers, ce que vise la question-guide imprimée. Les registres passent dans l'explication. Difficulté 1 → 2.
7. **2010-controle Q6** : la clé « علاماته في الحياة » était vague.
   - Clé : « أنّ سلطانه ظاهر في الخطبة والنقد لا الحرب وحدها ».
8. **2010-controle Q5** : « كيف يعظّم » éliminait un distracteur.
   - Énoncé : « ما العلاقة التي يرسمها المطلع بين سيف الدولة والدهر؟ ». Options reformulées avec « الأمير ».

## MINOR
- **2011 Q2** : option a, qui niait « يفضّل », remplacée.
- **2011 Q5** : glose imprimée de Badr et Uhud ajoutée ; « في تعظيم » devient « في قراءة البيتين ».
- **2011 Q6** : distracteur d raccourci.
- **2018 Q1** : « باكيين » → « متفجّعين » ; le distracteur « استفهام », sans trace dans le vers, devient « قصر ».
- **2018 Q2** : glose de « الشلو ».
- **2018 Q3** : explication corrigée (c'est lui le « خليل », pas la mort).
- **2018 Q4 et 2014 Q3** (appariements) : gloses ajoutées, libellés moins calqués sur les vers.
- **2010 Q2, 2012 Q4, 2014 Q6, 2009 Q5** : gloses manquantes, dont « البيض » = casques en 2014.
- **2012 Q1** : explication resserrée.
- **2014 Q1 d** (« باع سهامه ») **, 2014 Q5 d et 2009 Q6 e** : distracteurs absurdes remplacés.
- **2014 Q4 b** : l'option niait l'énoncé.
- **2014 Q5** : l'explication s'appuie désormais sur la glose imprimée.
- **2009 Q2 a** : étiquette inexacte retirée. Aucune étiquette ajoutée.
- **2017 Q2, Q3, Q5** : grammaire (« يحجب الغمام »), ambiguïté de « الحزن », « باركت » → « مسّت ».

## Points de l'auteur, tranchés
- **2011 Q5** : aucune option ne dépend du sens de « ولم يُفضَحْ بهِ أُحُدُ ». L'option b est fausse par « زينتَه », « فخْرا » et la négation. Clé conservée.
- **2009 Q5** : la lecture au corps à corps est prouvée par « تعانقوا » et par l'opposition عطشى/رواء. Clé conservée pour le sens : « تلاصق المقاتلون فارتوت السيوف من الدم دون الرماح ».
- **2012 Q5, Q6 et 2018 Q6** : l'auteur avait raison de douter, les trois sont corrigées.
- **Q1 d'appariement** : seule 2017 en a une. Celles de 2011 et 2009 sont des choix uniques et restent. Les autres appariements sont 2018 Q4 et 2014 Q3.
- **« النضار: الغبار »** : absente, et son vers n'est pas utilisé.
- **Peuples et religions** : aucune généralité. L'opposition Arabes/Roum est toujours attribuée au poète.

**Doublons :** aucun avec le cours, le quiz ou les exercices 01 à 04 des trois chapitres, ni avec le chapitre 01.
**`chapter.json` :** la source d'examens figure une seule fois, en dernière position, dans les trois.
**Laissé de côté :** avis, valeur de l'œuvre et historien/poète, à juste titre. Les vers 4, 6 et 9 du thrène de 2018 seraient testables, mais les 6 questions sont prises.

**Chiffres :** 42 questions, 0 clé désignant une mauvaise option, 6 textes de clé à reprendre sur le fond (2017 Q4, 2012 Q5 et Q6, 2018 Q6, 2014 Q2, 2010 Q6), 29 questions retouchées, 13 inchangées.

**Réserve :** deux commandes au plus ont tourné avant la dernière retouche de clé (2010 Q6), mais toutes celles listées ci-dessus ont été relancées sur la version finale du script.
