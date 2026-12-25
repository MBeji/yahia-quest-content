**Verdict : NE PART PAS en l'état. PEUT PARTIR une fois `fix.py` appliqué.**

Script : `/tmp/claude-0/s/038429364870/scratchpad/audx11/fix.py <racine du corpus>`. Il pose toutes les corrections ci-dessous, avec leur texte exact. Je l'ai essayé sur une copie, pas exécuté sur le dépôt. Il vérifie que chaque passage visé est unique avant toute écriture.

Contrôles sur la copie corrigée :
- `content:check` : validé. `content:qa:strict` : 0 erreur, aucun avertissement sur ces missions.
- `content:tranche` (chapitres 10 et 11) : 0 clé strictement la plus longue, 0 paire proche.
- `lot-lint` : 0 point. Prettier : conforme.
- Citations contrôlées par script contre les sujets, les fiches et les pages. J'ai aussi regardé l'image des pages 338, 345, 350 et 355. Les seules exceptions sont des tournures abrégées par « … », une phrase d'élève et un mot mis en relief.
- Aucun appel de note « (8) » ne reste.

## BLOCKER
Aucun. Aucune clé fausse, aucune citation introuvable, aucun locuteur faux.

## MAJOR : doublons, remplacés par du contenu neuf
Tes quatre signalements sont confirmés et traités. J'en ai trouvé quatre autres.

| Mission, question | Doublon | Remplacement |
|---|---|---|
| 05 Q5 | 10 `04-defi` Q1, même citation et même lecture | « ليس لنا على أهلِ الجنّة سَبيلٌ » (ص 350). Clé b : « يمنح الانتماء إلى الجنّة البطل أمان من يلوم غيره » |
| 07 Q2 | exemple et `verifie` du cours 11, plus 11 `02-boss` Q1 | Trois citations neuves (ص 345, 350, 338) sur les réalités de la poésie |
| 07 Q3 | 10 `02-boss` Q6 | « ماذا أرَدْت بالبِكْر ؟ … » (ص 344). Clé a : « تعدّد الشروح للفظ واحد مع غياب ما يحسم بينها » |
| 08 Q5 | `verifie` du cours 11 sur le تسميط | « هلْ كانت غرائزُكم لا تُحسُّ بهذه الزِّيادة … » (ص 345). Clé a : « طلب تعليل نقديّ لظاهرة في وزن الشعر القديم » |
| 09 Q2 | l1 : cours 10 ; l2 : cours 11 ; l3 : 10 `03-revision` Q3 | Trois vers neufs (ص 294, 301, 350) |
| 09 Q4 | 10 `02-boss` Q5 | « إنّ امْرَأَ القيْس لَمِسْكينٌ ! … » (ص 332). Clé a : « يُبرز المفارقة بين نعيم المنشد وعذاب صاحب الشعر » |
| 10 Q2 | l2 et l3 : tableau et exemple du cours 10 ; l1 : exemple du cours 11 | Arbre qui asperge d'eau de rose (ص 355), monture de rubis (ص 294), dialogue avec امرؤ القيس (ص 344) |
| 10 Q3 | `quiz.json` du chapitre 11, Q4, même citation | « أَجَلْ، إذا خُففِّت صَارَتْ على حَرْفَيْن أحدهُما حَرْفُ علِّةٍ » (ص 345). Clé a : « يسند التفضيل إلى سبب في بنية اللفظ نفسه » |

Trois autres points MAJOR :
- **06 Q4 (ordre)** : deux ordres étaient défendables, car le visiteur récite aussi des vers de عنترة à la fin du passage. L'étape c devient « يرى الزائر عنترة متحيّرا فيبادره بالسؤال عمّا به ».
- **06 Q6 (عذابُكِ)** : « المحبوبة » et « عذاب العشق » ne sont pas dans le texte, et l'énoncé éliminait d'office l'option c. Nouvelle question : « كيف يُقرأ لفظ « عذابُكِ » في هذا المقام؟ ». Clé a : « يلتقي فيه عذاب تذكره الأبيات وعذاب الجحيم ». Le premier vers est cité en entier, et l'explication présente la clé comme une lecture que le texte n'énonce pas.
- **09 Q3** : la mission avait un `matching` et un `multi`, alors que la consigne n'admet qu'un seul format spécial. La question passe en choix unique, clé b, l'éloge du Prophète par الأعشى (ص 295). La page 294 était fausse. Le recoupement avec l'éloge de رضوان disparaît.

## MINOR
- **05 Q2** : option c mise au même patron que les autres. **05 Q3** : répétition de « المأدبة » retirée de l'explication.
- **06 Q2** : gloses du sujet ajoutées pour « متردَّم » et « ضباب ». **06 Q4** : l'option a disait « يعارض » et aidait à résoudre Q2, elle dit maintenant « يناقش ».
- **07 Q4** : question reformulée, « وتُضحك » (non prouvé) retiré. **07 Q5** : question précisée.
- **08 Q4** : la clé suit le même patron de phrase que les distracteurs.
- **10 Q5** : accord corrigé (« تُسكت غرابةُ »). « الخيال الشاعر » pouvait se lire « imagination poétique », clé reformulée.

## Autres points signalés par l'auteur
- **08 Q2** (récit d'الأعشى) et **10 Q5** (أبو عليّ الفارسي) : tâches vraiment différentes de celles des missions 10. J'ai comparé avec les versions corrigées de ces missions, elles restent.
- **07 et 08** : les questions dépendent bien de l'énoncé du sujet. 08 Q4 reprend la citation d'`01-pratique` Q4, mais la tâche est différente.
- **Voix** : auteur, narrateur, ابن القارح et personnage interrogé sont bien distingués. Aucun jugement sur la foi d'المعرّي ; les options de ce type sont des distracteurs.
- **`chapter.json`** : une seule source d'examen, conforme. Titres sans fuite.
- **Aspect laissé de côté** : dans 2009-controle 3, la querelle de l'emprunt (« المستعار ») n'apparaît que dans l'ordre de Q4. Acceptable avec six questions.

## Chiffres
31 questions auditées, 0 clé fausse, 19 retouchées : 9 au contenu neuf (05 Q5, 07 Q2 et Q3, 08 Q5, 09 Q2 à Q4, 10 Q2 et Q3) et 10 ajustées. Aucune étiquette créée, aucune commande git.
