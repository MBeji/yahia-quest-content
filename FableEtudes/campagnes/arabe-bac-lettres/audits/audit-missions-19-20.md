**VERDICT : NE PART PAS en l'état. PEUT PARTIR une fois `/tmp/claude-0/s/038429364870/scratchpad/audx19/fix.py <racine du corpus>` passé.**

Script essayé sur une copie, puis copie supprimée. Je n'ai rien écrit dans le dépôt. Pendant l'audit, des missions des ch. 16 et 18 y ont changé, mais pas de mon fait.

Le script vérifie chaque passage avant toute écriture, et une seconde exécution s'arrête sans rien écrire. Il écrit du JSON indenté à 2 : **passer Prettier ensuite**.

## Chiffres
- 37 questions auditées en aveugle, **0 clé fausse**.
- 27 questions retouchées : 18 dans le texte, 9 par simple retrait d'étiquettes. En tout, 36 étiquettes retirées et aucune ajoutée.
- 0 BLOCKER, 8 MAJOR.
- Seul 2015-principale Q2 change d'ordre de réponse : `b,d,c,a`. Les autres clés gardent leur lettre.
- Sur la copie corrigée :
  - `content:check` passe ; `content:qa --strict` donne 0 erreur sur tout le corpus ; `lot-lint` donne 0 point.
  - Aucune clé n'est strictement la plus longue.
  - Toutes les références de page tombent juste.
  - Je n'ai pas lancé les autres étages de `content:gates`.

Les textes de remplacement exacts et complets, explications comprises, sont dans les tables `SET` et `SUB` de `fix.py`. Les MAJOR sont résumés ci-dessous.

## MAJOR
**Ch. 19**
1. **`06-examen-2010-principale` Q4.** La citation « مِنْ ليْلِ بغْدادَ العميقِ نُحدِّثُكُمْ » avait déjà la même tâche au ch. 20 (`01-pratique` Q6).
   - Nouvelle question : le commentaire dans le dialogue (ص 287), avec un jugement porté de l'extérieur de l'action.
   - Clé c : « زبون عن الوزير: « مُنْذُ قليلٍ كان يبْدُو كفأْرٍ في مِصْيدةٍ. » (ص 298) ».
   - Distracteurs : ص 276, 260, 290.
2. **`09-examen-2016-controle` Q4 (بدوي, ص 338) : usage détourné.** Sur la même page, il appelle la pièce « عمل تغريبي من طراز خاصّ ».
   - L'énoncé cite maintenant les deux phrases.
   - Clé a : « أنّ التغريب حاضر ومعه حدث متنام يشدّ المتلقّي، فيُسلَّم بالحكم بقدر ».
   - L'explication dit que la limite est déduite par l'élève (tableau ص 266), et non par بدوي.

**Ch. 20**

3. **`05-examen-2014-controle` Q2.** Même gabarit que 2009 Q2.
   - Nouvelle question : « ما الذي تضيفه عبارة « والتحاورَ معها » إلى عبارة « الدخولَ في التجربة »؟ »
   - Clé c : « أنّ المتفرّج طرف يسأل التجربة ويردّ عليها برأيه ».
4. **`05-examen-2014-controle` Q3.** l1 reprenait le tableau du cours 19, et l2 avait la même citation et la même tâche que 2009 Q3.
   - l1 devient le calife, « تنازلاتُنا التي ستُجرِّدُنا… » (ص 303).
   - l2 devient ونّوس, « إنّي أقترح شكل "سهرة المنوّعات"… » (ص 258).
   - r2 et r3 sont ajustés.
5. **`06-examen-2015-principale` Q2.** La 4ᵉ étape (effet après la sortie de la salle) n'est pas dans le sujet.
   - Nouvelle chaîne : immobilité → moyens → prise de conscience → position.
6. **`06-examen-2015-principale` Q3.** Reprenait l'exemple du proverbe du cours 20.
   - Nouvelle question sur العجيمي (ص 337), « فطن… دون أن يستخلصوا ».
   - Clé d : « بعد الإدراك: يرون الشبه ولا يبنون عليه موقفا ».
7. **`06-examen-2015-principale` Q5.** Redisait la Q1 (vouloir n'est pas obtenir).
   - Nouvelle question sur ونّوس (ص 321).
   - Clé c : « يجعله مسؤوليّة يمتدّ أثرها إلى ما هو خارج المسرح ».

**Ch. 19 encore**

8. **`07-examen-2015-controle` Q5.** Une seule réplique ne prouvait pas l'indifférence au contenu de la lettre.
   - L'énoncé ajoute la seconde réplique (« … بمعرفة الجهة… »).
   - Clé a : « اهتمامه بألمه ووجهته دون سؤال عمّا كُتب على رأسه ».

## MINOR
- **2009 Q4** : chaque citation porte son objet. L'option b, coupée et défendable comme limite, est remplacée par le passage sur l'atmosphère du café (ص 257).
- **2010 Q2** : l'origine « سيرة الظاهر بيبرس » est attribuée à ونّوس (ص 335), et le distracteur d est réfuté.
- **2015-controle Q3** : parenthèse orpheline retirée, question reformulée. **Q6** : répétition de « فيقول ».
- **2016-principale Q2** : distracteurs c et d refaits, avec leurs citations dans l'énoncé.
- **2016-principale Q4** : la clé généralisait à partir d'un seul homme → « أنّه يتسلّل حتّى إلى الحديث عن القوت اليوميّ ». La réplique du prix du pain est ajoutée à l'énoncé, d est refait.
- **2016-controle Q2** : la source de la définition est nommée.
- **2016-controle Q5** : le distracteur « الحكم صحيح » contredisait l'énoncé, il est remplacé.
- **2014 Q4** : la citation est étendue (« لا تأخذ سياقها إلا إذا نمت… »), car « ناميا » n'était pas prouvé.
- **2015-principale Q4** : la citation est étendue (« يتحمّل نتيجته المخرجُ والممثّل… »).

## Points signalés par l'auteur
- **« هذه الوسائل » (ص 257)** : il s'agit de la Q4 de 2009, non de la Q3. L'expression désigne les spectateurs joués par des acteurs, pas tous les choix artistiques. La clé tient, et l'énoncé comme l'explication le précisent.
- **بدوي ص 338** : détournement, corrigé (MAJOR 2).
- **2015-controle Q5** : doute fondé, corrigé (MAJOR 8).
- **2016-principale Q2** : deux distracteurs faibles, refaits.
- **2014 Q4 et `04-defi` Q3 du ch. 20** : pas un doublon. Autre phrase de la même page, autre conclusion : à garder.
- **Étiquettes** : 36 retirées, car leur libellé ne décrivait pas l'erreur. Pour 2016-principale Q6 (a et d), `arabe.masrah.takrar-khalt` semblerait exacte. Je ne l'ai pas posée, c'est à vous de voir.
- **Images** : j'ai relu les pages d'examen utiles (2015-controle, 2016-principale) et les pages du manuel qui portent les nouvelles citations. Tout est conforme, sans appel de note restant.
- **Sensibilité** : fin ouverte respectée, aucun camp, aucun jugement sur les gens du peuple, violence sobre. الصفدي n'est jamais donné comme source, et rien ne renvoie à شهرزاد.

## Laissé de côté
- La rédaction (plan, introduction) et l'avis personnel ne se testent pas en QCM.
- L'alternance récit/dialogue (2015-controle) n'est couverte qu'en partie, par la Q2.
- 2016-controle Q3, l3 (« إذا عضَّكُمْ الجُوعُ ») est proche d'une vérification du cours 20 : écho toléré.
