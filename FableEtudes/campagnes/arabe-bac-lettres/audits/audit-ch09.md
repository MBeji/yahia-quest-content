# Audit `09-tawhidi-marifa-lugha` : **ne part pas en l'état** (1 BLOCKER, 12 MAJOR). Peut partir une fois le script posé.

**Script** : `python3 /tmp/claude-0/s/038429364870/scratchpad/aud09/fix09.py <dossier du chapitre> [<chemin de parts/C09.md>]`, puis Prettier.
- Il contient le texte exact de **toutes** les corrections. Il vérifie l'unicité des remplacements dans `cours.md`, `resume.md` et la fiche, et le début de presque tous les énoncés touchés. Il n'écrit rien si un texte attendu a changé.
- Essayé seulement sur une copie, sans les chapitres 11, 12 et 13 en cours d'écriture : `content:check`, `content:qa:strict` et `content:tranche --chapters 09 --strict-lessons` sortent en 0. Aucun avertissement ne vise ce chapitre et aucune clé n'est la plus longue. `figures:check` est OK, lancé juste avant une dernière retouche de deux options.
- Chaque `coursePitfalls` a encore son option.

⚠️ **Un écart de ma part** : j'ai lancé `assembler.py --help`. Il ignore l'argument et a donc réécrit `arabe.md` dans le dépôt. `git status` et `git diff` ne montrent aucun changement sur ce fichier : le contenu est identique. Rien à réparer.

**Contrôles**
- 29 questions re-résolues, 0 clé fausse. Une question a deux réponses défendables.
- 154 passages entre « » comparés par script à la fiche et au texte des pages. Images relues : p. 238, 239, 242, 246, 247, 250, 251, 254, 255, 256, 260, 261, 262.
- Aucune citation inventée, toutes les pages indiquées sont justes. Deux citations ont des voyelles retouchées.

## Réponses à tes points
1. **Pages : l'auteur a raison trois fois.**
   - « الذَّوْقُ وإنْ كانَ » : **p. 255**, l. 20-21.
   - « أحْسنُ الكلامِ » : **p. 256**, l. 49-50.
   - « وإنْ كانَ هذا لا يكونُ » : **p. 262**, l. 51.

   À corriger dans `parts/C09.md` (le script le fait si tu passes le second argument ; relancer ensuite `assembler.py`) :
   - `قيلَ في الجوابِ : الذَّوْقُ وإنْ كانَ طِباعيًّا` → `قيلَ في الجوابِ [p.255] : الذَّوْقُ وإنْ كانَ طِباعيًّا`
   - `(p.255–256) — question 7.` → `(p.256) — question 7.`
   - `ثمّ العربيّة ; والتسليم جدلا` → `ثمّ العربيّة (p.261) ; والتسليم جدلا`
   - `(p.261–262) — question 6.` → `(p.262) — question 6.`
2. **`02-boss` q6 et q3** : oui, deux rappels déguisés. Remplacés (M1, M2).
3. **`04-defi` q4** : un seul ordre, mais trop évident (« أعرض / أردّ / أقيّد / أختم »). Refait (M3).
4. **الفلسفة والشريعة** : laisser ouvert est conforme. La question 4, p. 243, demande « التوفيق… أم الفصل ؟ علّل », et le تمهيد, p. 242, range le texte dans le توفيق. Mais la phrase du cours n'aide pas l'élève : corrigé (M9).
5. **السيرافي / متّى** : le locuteur est nommé partout, sauf dans `01-pratique` q4, où l'énoncé ne situait pas la discussion (corrigé). Aucune clé ne tranche au fond. Le cours, lui, prenait parti deux fois et tronquait la thèse d'السيرافي (M8).
6. **Autonomie** : oui, aucune question n'a besoin d'الجاحظ. L'introduction y renvoyait et « الحجّة بالخلف » n'était pas défini ; le renvoi est retiré et le terme défini.
   **Recoupements** : aucune question en double avec 05, 06 et 08. Le piège « الناقل ليس صاحب كلّ رأي » reprend celui du 08 sur un autre texte ; je le laisse.

## BLOCKER
**`03-revision` q6, deux réponses défendables.** Pour « لا يُعدّ علم نافعا **إلّا** إذا أثمر », un professeur peut défendre b : une science exacte qui ne change rien. L'option a est coupée juste avant « أنَّ هذه العلومَ كثيرةُ المنافعِ », qui soutient la thèse. Et la clé ne prouve pas le « إلّا ».
- Sujet : `"تُقاس قيمة العلم بما يثمره في حياة الناس"`
- a : `« والهيْئةِ في عُلوِّ رُتْبتِها » في تعداد العلوم والصناعات (ص 251)`
- b : `« وكانَ منَ المُعَقَّلِينَ الأفاضلِ » في أنوشروان (ص 251)`
- c : inchangée
- **d (clé)** : `« لَتَبَدَّدَ نظامُهُمْ » لو خلا الناس من العلوم (ص 251)`

## MAJOR
**M1. `02-boss` q6 : rappel.** Tous les maillons sont dans les tableaux ou le `verifie` des notions 7 et 8. Nouvelle chaîne, non commentée en cours :
- prompt : `يعلّل عيسى الوزير، في ما ينقله التوحيدي، نقص النظم عن النثر (ص 255). رتّب حلقات تعليله، علما أنّ كلّ حلقة تنشأ عن التي قبلها.`
- a : `« واحْتيجَ إلى الإغْضاءِ عمَّا لا يَجُوزُ مثْلُهُ في الأصْلِ »`
- b : `« ولِدُخولِ النَّظْمِ في طَيِّ الحِسِّ دَخَلَتْ إليْهِ الآفَةُ »`
- c : `« والنَّظْمُ مِنْ قِبَلِ الحِسِّ »`
- d : `« وغلَبَتْ عليْهِ الضَّرورَةُ »`
- ordre : c, b, d, a

**M2. `02-boss` q3 : rappel** du piège de la notion 4 (même « لو », même verdict). Remplacée par l'exception « فحينذاكَ إنْ قالَ قالَ الصَّوابَ… » (ص 246). Clé : `أنّ السداد يشمل قوله وفعله واعتقاده معا`.

**M3. `04-defi` q4** : cinq phrases, dont chacune nomme la précédente.
- a : `وهذا الاختلاط ليس على قدر واحد، فالإنسان يخفّفه بجهده في تسكين أهوائه.`
- b : `وما دام بلوغ الغاية مقصورا على هؤلاء، فالعقل شرط للحقيقة وليس ضمانا لها عند كلّ الناس.`
- c : `لو تميّز المعلوم من المجهول في ذهن الإنسان لظهرت له الأشياء على حقيقتها.`
- d : `على أنّ هذا الجهد لا يبلغ غايته عند الجميع، بل عند كبار الفلاسفة والأبرار ومن خصّه الله.`
- e : `غير أنّ هذا التميّز لا يتمّ له، لأنّ الظنّ والهوى يخالطان معارفه.`
- ordre : c, e, a, d, b

**M4. `04-defi` q1, q2 et q3 rejouent le cours** (piège 3, piège 8, propriété 4).
- **q1** → comparer les deux preuves de la p. 238. Clé : `الأوّل يُرى في الهيئة مباشرة، والثاني يحصل بتتبّع الجزئيّات`.
- **q2** → « ولِهذَا غَلَبَ عِلْمٌ في مَكانٍ دُونَ عِلْمٍ » (ص 262). Clé : `حجّة عنده تفسّر غلبة علم في مكان دون أن تحصر العلم كلّه فيه`.
- **q3** → ce que la réponse d'أبو سليمان accepte et refuse dans la remarque de l'auditeur (clés a et b). L'ancien énoncé ne citait pas de quoi prouver b.

**M5. Deux `::: verifie` donnent la réponse d'une question de `01-pratique`** : « كادح » (q2) et « شوب » (q6). Ce sont les `verifie` qui changent :
- notion 2 : « نُورُ العقْلِ أهْتدي بِهِ » ;
- notion 4 : « وتتراءَى مرَّةً وتتوارَى مرَّةً ».

Les distracteurs absurdes de q6 (الثواب، الشيب، الثوب) sont remplacés.

**M6. `04-defi` q6 : voix.** « أنصار النثر » est en réalité الكرخي. Énoncé : `يردّ أبو عابد الكرخي، وهو يفضّل النثر، على من يحتجّ بأنّ النظم سبق العروض بالذوق: « الذَّوْقُ وإنْ كانَ طِباعيًّا فإنَّهُ مخْدومُ الفِكْرِ، والفِكْرُ مفْتاحُ الصَّنائِعِ البشَرِيَّةِ » (ص 255). كيف تعمل العبارة في الحجاج؟`

**M7. `02-boss` q1, q2, q4 et q5.**
- **q1** : la preuve de la clé n'était pas dans l'énoncé. Les trois membres de phrase sont maintenant cités. Clé : `يردّ عيوبهم إلى نقص في ما يعدّونه عقلا`.
- **q2** : l'énoncé (« ليعلّل نهيه ») soufflait la clé (« تعلّل النهي »). Énoncé et options refaits.
- **q4** : « رجل صالح » n'est pas dans le texte, et certains distracteurs étaient absurdes. Clé : `يقابل التعلّق بالكوكب بالتعلّق بخالقه`.
- **q5** : « تعصّبه » n'était pas prouvé par la phrase citée. Clé : `ينسب إليه لازما لم يصرّح به ليحرجه`.

**M8. `cours.md`, notion 7 : thèse d'السيرافي tronquée**, comme s'il refusait la raison. → `ويردّ السيرافي بأنّ صحيح الكلام يُعرف في العربيّة « بالنَّظْمِ المألوفِ والإعْرابِ المعروفِ »، وأنّ فاسد المعنى يُعرف « بالعقْلِ » (ص 261). فهو لا يرفض العقل، بل ينازع في حاجته إلى منطق اليونان.`
De plus, « المنطق وحده لا يكفيه » et la réponse du `verifie` de la notion 8 étaient dits par la voix du cours : « في رأيه » ajouté.

**M9. `cours.md`, notion 2, توفيق ou فصل** (« المسألة تُناقش ولا تُحسم بكلمة » n'apprend rien). → `فهل يوفّق بين الفلسفة والشريعة أم يفصل بينهما؟ يطرح الكتاب السؤال ويطلب التعليل (ص 243)، ولكلّ قراءة سند:`
- `**التوفيق**: كلتاهما « حقٌّ »، ويجوز أن يتحلّى بهما الشخص الواحد، والتمهيد يعدّ الموقف وسطيّا يوفّق بين العقل والوحي (ص 242).`
- `**الفصل**: ليست إحداهما من الأخرى « في شيْءٍ »، ولا تجتمعان إلّا « مُفْترِقيْنِ في مكانيْنِ » (ص 242).`
- `في المقال اختر قراءة، وعلّلها بشاهد، ثمّ اذكر الشاهد الذي يقيّدها.`

`resume.md` est aligné.

**M10. `cours.md`, notion 1 : contradiction apparente.** La raison « تدرك الأشياء بحقيقتها دفعة واحدة », puis nul ne la possède entière. La p. 268 applique cette définition au العقل الكلّي, et la phrase de liaison était incompréhensible. Réécrite.

**M11. `01-pratique` q1 et q5 recopient l'exemple du cours** (même citation, même effet). q1 a aussi un distracteur sans aucune trace dans le texte (المبني للمجهول).
- q1 → « ألاَ تَرى » (ص 238).
- q5 → l'argument d'antériorité d'الكرخي (ص 254).

**M12. `01-pratique` q3** : très proche du `verifie` de la notion 5, avec des distracteurs absurdes (المريض). → les trois qualités du الحساب (ص 250).

## MINOR (tous dans le script)
- `cours.md` :
  - voyelles retouchées : `يُوجدُ منْه قِسْطٌ` et `مُضارَعةً مُختلفَةً منْ وجْهٍ` ;
  - « صَرْفُ العِلَّةِ » est [sic] dans la fiche, donc paraphrasé ;
  - accroche coupée avant son verbe, remplacée par « العقْلَ بِأسْرِهِ لاَ يوجدُ في شخْصٍ إنْسِيٍّ » ;
  - page 251 ajoutée au piège 5 ;
  - المناظرة est définie p. 260 (la p. 265 ne vaut que pour السجال) ;
  - التبكيت expliqué.
- `01-pratique` q4 : l'énoncé rappelle maintenant l'image du ميزان.
- `03-revision` q4 : « في الذاكرة » allait au-delà de « محفوظة » → `بقاء صورته ثابتة على هيئتها` ; étiquette de b corrigée en `sawt-khalt`.
- `04-defi` q5 : distracteur b absurde remplacé, étiquette de c corrigée, « النصّ » → « الآية ».
- `quiz` q4 : explication bancale (« ولا يقول القول ») réécrite.
- Laissé tel quel : `03-revision` q1 (d2) reste proche de la première ligne du tableau de la notion 1.
