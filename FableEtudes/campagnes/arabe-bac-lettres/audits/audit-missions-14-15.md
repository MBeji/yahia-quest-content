**VERDICT : PEUT PARTIR une fois `fix.py` appliqué ; NE PART PAS en l'état** (7 MAJOR, 0 BLOCKER).

- Script : `/tmp/claude-0/s/038429364870/scratchpad/audx14/fix.py <racine du corpus>`. Il pose 76 modifications sur 23 questions et 9 fichiers. Toutes les vérifications d'unicité passent avant l'écriture ; relancé une seconde fois, il s'arrête sans rien écrire.
- Essayé sur une copie, **pas exécuté sur le dépôt**. Il ne crée aucune étiquette et en retire trois.
- Sur la copie corrigée : Prettier OK ; `content:check` et `content:qa:strict` sortent en 0, sans avertissement sur les chapitres 14 et 15 ; `content:tranche --strict` donne 0 clé strictement la plus longue sur 91 et 0 paire proche. Seules deux phrases d'élève, annoncées comme telles, sont hors sources.
- Les textes exacts de remplacement sont dans `fix.py` (listes `SUB`, `SET`, `UNTAG`). Les principaux sont repris ci-dessous.

## Chiffres
47 questions résolues à l'aveugle, **0 clé fausse**, 23 questions retouchées, dont 7 pour un défaut majeur. 4 énoncés sont refaits sur un autre matériau : 2010 Q3, 2011-controle Q2 et Q3, 2014 Q2 en partie.

## Points signalés par l'auteur
- **Citations du manuel (p. 50, 56, 61, 66, 77, 86, 99, 131)** : relues à l'image, texte et locuteur exacts. Une coupure est fautive (2010 Q2, voir MINOR).
- **2015 Q3** : les deux fragments de la p. 56 sont liés et du même locuteur. Mais l'énoncé taisait la recherche du فناء, sans laquelle la clé ne se prouve pas. Refait.
- **2014 Q4** : la lecture de بنور est exacte (p. 86), mais l'énoncé ne prouvait pas la clé, car la distinction مقيس / معيش manquait. Refait.
- **2017 Q1 et Q5** : l'image confirme l'absence de tiret, « إنّني » et « نفسَكَ » au masculin. C'est bien عمر qui se parle.
- **2011-controle Q4** : le locuteur **est prouvé**. Trois personnages sont présents : عمر pose la question, et مصطفى reproche ensuite au locuteur ses « ألْفاظٍ مُدَبَّبَةٍ ». Reste عثمان. Question gardée ; l'énoncé et l'explication portent maintenant cette preuve.
- **2016 Q2** : la paraphrase est fidèle à la p. 39. Je l'ai remplacée par quatre citations.
- **Fins, symboles, séparation des romans** : rien à redire. Aucune clé ne tranche une fin ouverte, aucun renvoi d'un roman à l'autre.

## MAJOR (tous corrigés dans `fix.py`)
1. **2010-controle, Q3** : doublon inversé du quiz 14 Q5, avec la même citation « لم يبق إلاّ أن أطلب النهايةَ » et la même idée. Nouvelle question sur بنور p. 87, « وهو في أوج الفاجعة لا يتخاذل ولا يضعف ولا يخاف بل يضحك طوال الرّحلة وهذا من سمات البطل المأسوي ». Clé d : « ثبات أمام الفاجعة يواجهها به دون أن ينكسر ».
2. **2014-principale, Q4** : clé non prouvée par l'énoncé. Le nouvel énoncé donne la distinction des deux temps et demande comment l'employer pour l'aube et le couchant. Clé a : « أعدّهما طرفي عمر يُعاش في الباطن ولا تضبطه الساعات ».
3. **2015-controle, Q3** : contexte absent et options très inégales (de 19 à 64 caractères). Clé b : « فإذا هي حاضرةٌ لم تغبْ »، عن نفسه وقد ظنّها فنيت (ص 56). Le distracteur « إلى مغرب الشّمس » est remplacé par « وقد ارْتضتُ رياضَتَهم ».
4. **2011-controle, Q2** : même réplique que `03-revision` Q3 et presque la même réponse. Remplacée par عثمان à ses deux amis, « ولَكِنَّكُمَا تَطَوَّرْتُمَا إلى الوَرَاءِ » (p. 130). La fiche C16 confirme le locuteur. Clé c : « يقيّدها، إذ يرى مصطفى أيضا متراجعا عن ذلك الموقف ».
5. **2011-controle, Q3** : les trois paires recopiaient les tableaux du cours. Nouveau matériau, p. 113 et 119 : وصف الطبيعة، المقابلة « هِيَ تُحِبُّ وأنَا كارِه »، الاستفهام.
6. **2019-principale, Q4** : aucun passage cité, donc question insoluble hors du texte. Les trois répliques sont ajoutées et les attitudes reformulées sans reprise de mots.
7. **2019-principale, Q6** : même défaut. Le passage est ajouté. Clé d : « أصوات متعدّدة تتجاور في خطاب واحد يكشف باطن البطل ».

## MINOR (tous corrigés)
- **2009 Q3** (explication) : « ما تصنعه العنصر » → « ما يصنعه العنصر ».
- **2010 Q2** : la citation perdait « قليلا ». Rétablie en « وكان قليلا مَنْ يطرق علينا لمنعةِ الجبل ». Pages et locutrice ajoutées aux autres options.
- **2010 Q5** : « كتفتّت العزم » livrait la clé de Q2, et « أبدأ / وأخيرا » donnaient l'ordre. Retirés.
- **2014 Q2** : la paire du البيت rejouait l'exemple du chapitre 13. Remplacée par le الدير, « عُسْره وانفصاله عن الأرض » (p. 50).
- **2015 Q1** (option b) et **2011-controle Q1** (options b et c) : étiquette `arabe.maqal.mu3ta-matlub` inexacte. Retirée.
- **2015 Q4** : citation remise en syntaxe, avec la page 54.
- **2015 Q5** : la clé était la plus longue. Raccourcie.
- **2016 Q2** : « إعلانه » n'avait pas d'antécédent. L'énoncé nomme maintenant أبو هريرة.
- **2016 Q5** : l'énoncé annonce « رأي يقيّد الشطر الثاني » au lieu de donner un avis pour « le » bon avis.
- **2011-principale Q2** : « يقول عمر لنفسه » donnait la réponse « باطنيّ ». Devient « عمر وحده في الشرفة ».
- **2017 Q4** : « وصِّلْني من فضلِكَ » ajouté, car il réfute l'option d.
- **2017 Q5** : « بعد نشوة الليل » était faux, la scène est en cours. La citation va maintenant jusqu'à « بسرِّ أسرارِ الحياةِ », dont la clé dépendait, et la clé est reformulée pour ne pas répéter ces mots.
- **2019 Q3** : citation prolongée jusqu'à la phrase qui prouve la clé.
- **2019 Q5** (option a) : tournure corrigée.

## Bon, rien à changer
- Les textes des sujets sont fidèles aux transcriptions, les titres ne livrent rien, et `chapter.json` porte la seule source demandée dans les deux chapitres.
- Les cinq مقالات sur المسعدي ont des tâches distinctes. Des شواهد reviennent d'une mission à l'autre, mais pour des questions différentes.
- Chevauchements tolérés : 2009 Q2 reprend la citation du quiz 14 Q2 avec une autre tâche. Dans 2017-controle, « في سرّه » (Q3 à Q5) aide un peu pour Q1, ce qui est inévitable.
- Je n'ai pas vu le rapport de l'auteur sur ce qu'il a laissé de côté. Tous les sujets et questions-guides à réponse fermée du lot sont couverts, je n'ai relevé aucun oubli.

## Pour l'orchestrateur
Les missions des chapitres 16, 18, 19 et 20 bougeaient pendant l'audit. J'ai vérifié que mes nouvelles citations ne doublent pas celles du chapitre 16 telles qu'elles étaient alors ; à revérifier si ses auteurs ajoutent la p. 130.
