# Audit : `15-riwaya-shahhadh-1`

**Verdict : ne part pas en l'état** (0 BLOCKER, 9 MAJOR). Il peut partir une fois le script appliqué et Prettier passé.

- **Questions** : 29 re-résolues, aucune clé fausse. Aucune lettre de clé ne change ; 14 questions sont retouchées.
- **Citations** : 98 passages entre « » comparés par script au texte du manuel, page comprise. Aucun n'est inventé ni mal paginé. Les 2 que le script ne retrouve pas sont des phrases fautives d'élève, voulues, dans deux `::: piege`.
- **Images relues** : p. 104, 105, 113, 114, 119, 120, 124, 125 (113 agrandie à 300 dpi ; 104, 105, 114 et 125 en partie). Les autres pages ont été lues dans `txt/` seulement.

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud15/fix15_audit.py <racine du corpus>`
- Essayé sur une copie, **pas exécuté sur le dépôt**. Les `assert` passent avant toute écriture ; relancé, il s'arrête sans rien écrire.
- Il écrit 9 fichiers : `cours.md`, `resume.md`, `quiz.json`, les 4 exercices, `parts/C15.md` et la fiche assemblée `programme/bac-lettres/arabe.md`.
- **Passer Prettier sur le chapitre ensuite** (tableaux à réaligner).

**Moteur, sur une copie du corpus**
- Avant et après correction : `content:check`, `qa:strict`, `figures:check` et `tranche` sortent en 0, sans constat sur ce chapitre.
- `tranche` a été lancé avec `--subject arabic-bac-lettres --chapters 15 --fresh --strict-lessons`, car ma copie n'a pas de git pour `--changed`.
- Après correction : 115 citations contrôlées, clé strictement la plus longue 0/27.

## Tes points à trancher

**1. p. 113 : deuxième personne ; l'auteur a raison, la fiche a tort.**
- La fatḥa est nette à l'image sur « تَزَوَّجْتَ », « ارْتفعْتَ » et « وَجَدْتَ ».
- راغب le confirme p. 116 sur ce même passage : « يستعمل ضمير المخاطب في حديث البطل إلى نفسه ».
- Le reste de la notion est juste : أنت (« نفسك », « عقلك »), أنا (« فأنا أتقزّز »), هو (« ودخل ثمّ أغلق الباب »). Le cours cite maintenant « تزوّجتَ » avec sa voyelle et dit pourquoi.
- Texte pour `parts/C15.md`, posé par le script dans les deux fiches :
  - ق1 : `«تزوّجتَ قلبًا نابضًا لا حدود لحيويّته وشخصيّةً فاتنةً حقًّا وتلميذةً مثاليّةً للرّاهبات» (p.113) — ضمير المخاطب : فتحة التاء مقروءة في الصورة، وكذلك «ارتفعتَ» و«وجدتَ»`
  - (déduit) 3 : `Trois pronoms pour un seul homme : أنت (« تزوّجتَ », « ارتفعتَ », « وجدتَ », ق1 ; ق2), أنا (« فأنا أتقزّز من نفسي », ق4), هو (« ودخل ثمّ أغلق الباب », p.113)`
- Le script ajoute aussi à la fiche les phrases du manuel que mes corrections citent (p. 99, 104, 105, 109, 114, 119).

**2. « العقدة الكلاسيكيّة » : à retirer.** « حادثة تتأزّم ثمّ تنفرج » et « غاية الحكي » ne sont pas dans le manuel. Je les remplace par la comparaison qu'il fait vraiment (voir MAJOR 1).

**3. `04-defi` q5 (طمأنينة)** : la moitié vient du tableau, mais la p. 124 n'est pas dans le cours ; ce n'est donc pas un pur rappel. Le vrai défaut est ailleurs : deux distracteurs absurdes (« يصير راعيا »، « الأبقار كانت قلقة »). Question refaite (MAJOR 8).

**4. Locuteurs**
- **`04-defi` q6 : sûr.** Le manuel nomme « قول الموكّل » p. 114, et لطيفة الزيّات p. 122 parle d'« موكّل من موكّليه ». L'interlocuteur est l'avocat عمر (« تصوّر أن تكسب القضيّة »).
- **`02-boss` q5 : assez sûr si l'énoncé cite sa source.** Le chapeau dit « لا يقوى على مصارحتها », pas « يكذب » ; le mensonge est dans le texte (« كذبته »). L'énoncé cite maintenant les deux.

**5. السوابق واللواحق : une erreur.** La phrase « تجهّم وجه عمر. لطمته الذكرى » était donnée comme لاحقة, alors qu'elle se passe pendant la visite. La لاحقة est « تخرّجنا في عام واحد » (p. 105). L'ouverture comme سابقة, le dialogue avec مصطفى et la phrase du client sont bien qualifiés.

**6. La quête** : retenue suffisante, aucun jugement moral ou religieux.

**7. Bornes** : aucun renvoi à l'autre roman, rien du chapitre 16. Une généralisation sur tout le roman (« لا تحسمها الرواية ») est limitée au dialogue. « نعرف ماضي عمر كلّه تقريبا » n'était pas prouvé : corrigé.

## MAJOR
1. **`cours.md`, premier tableau** : colonne inventée. Nouveau tableau « قبل المرحلة الذهنيّة / في المرحلة الذهنيّة » :
   - ما يقود الرواية (التواتي، ص 95) : العقدة الكلاسيكيّة / الأطروحة الفلسفيّة
   - المجتمع (غالي شكري، ص 95–96) : الديكور الرئيسيّ / « توارى إلى الظلّ »
   - البطل (غالي شكري، ص 96) : كائن اجتماعيّ سياسيّ / « أصبح أيضا فكرة »
2. **`01-pratique` q1** rejouait le `::: verifie` sur الأطروحة, seul endroit où le terme était expliqué. L'explication passe dans la définition ; le `verifie` porte sur « زيادة على كونه كائنا اجتماعيا سياسيّا أصبح أيضا فكرة ».
3. **`quiz` q3** rejouait le `::: verifie` de الأزمة. Nouveau `verifie` sur « وكثيرًا ما أضيق بالدّنيا، بالنّاس، بالأسرة نفسها » (ص 99).
4. **`cours.md` et `resume.md`, الأزمة** : la phrase du client était la dernière étape, alors que الشطي (« بداية الاستيقاظ ») et la section 7 du même cours en font le départ. Elle ouvre maintenant le tableau, avec : « سبقت كلمة الموكّل الخمود في حياة عمر، ولا نقرؤها إلّا في النصّ 4: ترتيب السرد غير ترتيب الأزمة. » `::: retenir` et résumé alignés.
5. **`cours.md`, exemple de « بل »** : « فتزيد حجّة مصطفى ضيق عمر » contredisait le texte et le `verifie` voisin. → « ويقول عمر لنفسه بعد ذلك: « سرّني ذلك رغم الحزن والأسف »، **لأنّ** عواطفه متضاربة. »
6. **`cours.md`, exemple de عثمان** (point 5). → « 3. ثمّ يقول عمر: « تخرّجنا في عام واحد ». هذه هي **اللاحقة**، **لأنّها** تورد حدثا سابقا للزيارة. أمّا التجهّم فيقع أثناءها. »
7. **Distracteurs éliminés d'office par l'énoncé**
   - `02-boss` q2 a → « يرى أنّ الدولة الاشتراكيّة خانت ما ناضل من أجله » ; clé resserrée → « لا يرى من نضاله إلّا ما يسيء وقد تحقّق هدفه ».
   - `02-boss` q5 a → « يجعل فرحها عزاء يخفّف عنه ما فعله ».
8. **`04-defi` q5**, clé c inchangée. Fin de l'énoncé : « ماذا يبني رجوع لفظ الطمأنينة؟ »
   - a يثبت أنّ عمر كان مطمئنّا منذ زيارته للطبيب
   - b يجعل الصحراء لوحة أخرى يتأمّلها عمر من بعيد
   - **c ينقلها من صورة ينظر إليها إلى حال تغمره**
   - d يعلن أنّ أزمته زالت وأنّها لن تعود إليه
9. **`04-defi` q1 et q6**
   - q1 : la clé disait que « هو » nous montrait عمر « من خارج », contre le `::: piege` du cours et contre le texte, qui donne déjà ses pensées. → « يُسمعنا صوت عمر نفسه بعد أن كان السارد يتكلّم عنه ». Option b → « يجعل السارد شخصيّة تشارك في أحداث الليلة ».
   - q6 : « لازمة » n'est pas enseigné, le mot ضجر n'était pas prouvé, et l'option c était absurde. L'énoncé cite « فقد قتل الضّجر كلّ شيء » (ص 120) ; clé → « تذكير ملحّ يربط الضجر بسؤال الموت » ; c → « خاتمة تنهي الأزمة بقبول عمر للموت ».

## MINOR (tous dans le script)
- `quiz` q2 : l'énoncé soufflait la clé (« رمز لعمر وللإنسان ») ; la lecture de التواتي passe dans l'explication.
- `01-pratique` q6 : l'explication citait des rangs (« الأولى… »). q3 : étiquette de c → `iqa3-sard-khalt`.
- `02-boss` q4 : accord fautif (« ولا يذكر العبارة مصطفى »).
- `03-revision` q2 : le médecin rappelle le ديوان, il n'interroge pas ; clé → « جسده يفضح جرحا من الشعر يخفيه لسانه » ; pronom ambigu en c. q3 : « يدعو إلى التكيّف » n'était pas prouvé par la phrase citée → « يقرّ بنجاحه ويقرّ معه بحزن يستره ». q4 : étiquette de d.
- `04-defi` q2 : « يقول لنفسه » → « يقول » (il parle à voix haute, p. 125). q3 : « من قول عمر » → « من الرواية », car l'option de la p. 97 est du récit.
- `cours.md` : raison non prouvée (« الفحص ») remplacée par une citation de la p. 99 ; « كرهها » sans référent clair ; titre du `::: piege` sur le temps ; ligne « أماكن وسط » ; deux `::: verifie` de simple rappel remplacés (الشاعر، ضمير المخاطب). Le manuel imprime « ذاكرتك » p. 104 : le cours ne dit plus de quelle mémoire il s'agit.

**À surveiller** : `iqa3-sard-khalt` existe déjà dans `content/misconceptions.json`, et le chapitre 14, encore en cours d'écriture, l'utilise probablement. Si son auteur retire cette étiquette, `01-pratique` q3 casse.
