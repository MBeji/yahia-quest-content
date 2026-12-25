# Audit de `10-ghufran-rihla-1` : **ne part pas** (0 BLOCKER, 10 MAJOR, 11 MINOR)

**Contrôles**
- 29 questions sur 29 re-résolues, aucune clé fausse.
- Toutes les citations « … » du cours, du quiz et des missions ont été comparées à la fiche et à la couche texte du manuel par script. Aucune n'est inventée ni retouchée. Les quatre expressions absentes de la fiche sont des phrases d'élève fictives, sans prétention de citation.
- Pages vérifiées à l'image : 302, 307, 311, 312, 313, 314, 323. Les autres l'ont été dans la couche texte.
- Sur le dépôt : `qa:strict` 0 erreur, rien sur ce chapitre ; `tranche` 0 clé la plus longue et 0 paire proche.

**Script de correction, texte exact de tout ce qui suit** : `/tmp/claude-0/s/038429364870/scratchpad/aud10/fix10.py`
- Commande : `python3 fix10.py /home/user/yahia-quest-content`, puis Prettier sur le dossier.
- Il vérifie l'unicité ou le début de chaque texte remplacé. Il n'a pas été exécuté sur le dépôt, seulement sur une copie du corpus.
- Sur cette copie, après Prettier : `content:check` valide ; `qa:strict` 0 erreur et rien sur ce chapitre ; `figures:check` OK (lancé avant deux ultimes retouches de texte). `tranche --subject arabic-bac-lettres --chapters 10` : 0 clé la plus longue sur 25, positions a6 b7 c6 d6, 0 paire proche.
- Je n'ai pas pu lancer `--changed --fresh --strict-lessons` sur la copie, qui n'a pas de git. **À relancer après application.**

## Points à trancher
1. **Pages** : السماوي est exact p.311 (ديمومة) et p.312 (التنكّر للشعر). Une seule page est mal employée : p.317 ne donne pas « شعراء من عصور مختلفة في مجلس » (M3).
2. **Lecture ironique de la fin du صراط** : non, le passage cité ne la prouve pas seul.
   - `02-boss` q4 : il prouve seulement que l'entrée est l'acte d'un autre.
   - `04-defi` q1 : il prouve une plainte et une comparaison.
   - L'ironie reste possible (السماوي p.312, question 4 p.324). Elle passe dans l'explication, comme lecture possible (M7).
3. **Rappels et doublons**
   - `quiz` q2, q3 et q5 rejouent trois `::: exemple` : remplacés.
   - `quiz` q1 reprend aussi un exemple : gardé, une seule question d1 d'ouverture.
   - `03-revision` q2 double `quiz` q1 : refait.
   - `04-defi` q3 est un rappel classé d3 : remplacé.
   - `01-pratique` q2 reprend une ligne de tableau : acceptable en d1, distracteurs corrigés.
   - `04-defi` q6 n'est pas un doublon : le cours nomme « أغار » sans commenter l'excuse. Un distracteur absurde et la clé sont corrigés.
4. **Sujet sensible** : aucune scène n'est présentée comme un enseignement religieux et aucune accusation n'est portée contre المعرّي. Trois formulations à neutraliser : `02-boss` q3, `03-revision` q5 option b, et le piège « كافر أو مؤمن ». La distinction auteur / narrateur / personnage est juste, sauf un titre trop absolu (M2).
5. **Sujet de مقال** (`04-defi` q5) : non, les guillemets en font une citation. Il devient « موضوع للتدريب، من وضعنا: … » sans guillemets ; q4 devient « موضوع للتدريب ».
6. **Longueur des sections** : 44 à 49 lignes. C'est au-dessus de la cible (18–40) mais sous le seuil de défaut (60). Rien à couper.

## MAJOR
- **M1. `cours.md`, بنية, `verifie`** : « فَطَال عليَّ الأمدُ » est dit تلخيص, alors que السماوي (p.311) range cette formule sous الإضمار et donne « زهاء شهر أو شهرين » pour le تلخيص.
  - Question → `ماذا تصنع عبارة « فلمّا أقمتُ في الموقفِ زُهاءَ شَهْرٍ أو شَهريْن » (ص 307) بسرعة السرد؟`
  - Réponse → `تسرّعه: يعدّها السماوي تلخيصا (ص 311)، لأنّ أسابيع من الانتظار تُروى في جملة قصيرة.`
- **M2. `cours.md`, الترسّل, piège** : « السارد ليس ابن القارح » est posé en absolu, alors qu'il raconte lui-même les textes 4 à 7 (le cours le dit plus loin).
  - Titre → `السارد في النصّ 1 ليس ابن القارح`
  - Ajout → `أمّا في النصوص 4 إلى 7 فابن القارح يروي قصّته بنفسه.`
- **M3. `cours.md`, العجيب (accroche, tableau, `verifie`) et `03-revision` q1** : « شعراء من عصور مختلفة في مجلس (ص 317) » n'est pas à cette page. De plus, الأعشى et الجعدي sont presque contemporains, et q1 rejoue le `verifie`.
  - Tableau → `يزيد بن الحكم الأمويّ يخاصم أبا عليّ الفارسي، من القرن الرابع (ص 313–314)` | `لبس بين زمن تاريخيّ وزمن مطلق (ص 317)`
  - Nouveau `verifie` sur حمزة ; q1 l3 → `محشر يخاصم فيه شاعر أمويّ نحويّا من القرن الرابع`
- **M4. `cours.md`, السارد, exemple** : une suite de citations du critique القاضي, sans texte analysé, étapes 2 et 3 sans « لأنّ ». Remplacé par l'analyse de « كالنُّفإ في العامِ الأَرْمَلِ » et de sa glose (p.307, vue à l'image) ; القاضي vient en étape 4.
- **M5. `cours.md`, الترسّل, `verifie`** : « لموْلايَ » est appelé نداء, or c'est un جارّ ومجرور.
  - → `لقب التعظيم من لغة المراسلة: المتكلّم يذكر من راسله بعبارة التبجيل، …`
- **M6. `quiz` q2, q3, q5** : passages et réponses déjà donnés dans les exemples du cours. Nouvelles questions : « وكنتُ قد رأيتُ في المَحْشَرِ شيخًا » (p.313, استرجاع) ; « أَتُعَيِّرُنِي مَدْحَ المُلُوكِ ؟ » (p.302, حوار) ; رثاء كعب réemployé (p.313, تناصّ).
- **M7. Clé non prouvée par le passage cité seul**
  - `02-boss` q4 : le sujet de « فَرَجع » n'est pas nommé. L'énoncé nomme désormais إبراهيم et le refus de رضوان ; clé → `تجعل دخوله من فعل غيره، فلا يبقى له دور المنتصر`
  - `04-defi` q1 : clé → `شكوى من صرامة رضوان تقيس خازن الجنان بخازن أمير في الدنيا`. L'option b était en partie défendable (éloge implicite du prince) → `مدح لرضوان يشبّهه بخازن الأمير في سرعة العطاء لكلّ من يقصد بابه`
  - `02-boss` q1 : la « وشاية » n'était pas dans l'extrait. Ajout de `فيرفعُ حديثه إلى الجبَّار الأعظَم`.
  - `02-boss` q6 : « شغل كلّا بنفسه » vient du verset. Ajout de `وذكّره بالآية: « لكلِّ امرئٍ منهُم يَوْمئذ شأنٌ يُغنِيه »`.
  - `03-revision` q5 : « أيّ القراءتين » pour quatre options, et l'impuissance du héros n'est pas citée. Citation prolongée jusqu'à « لا أسْتَمْسِكُ » ; option b → `خلوّه خبر يراد به تعريف القارئ بالآخرة`
- **M8. `03-revision` q2** : doublon de `quiz` q1 et du premier exemple. Nouvelle clé → `المخاطَب بالرسالة يركب نجيبا من ياقوت في نزهة`, distracteurs réécrits.
- **M9. `04-defi` q3** : rappel classé d3. Nouvelle question sur le triple appel au قاضي حلب (p.314) ; clé → `يطيل الحكاية بإعادة الموقف فيؤخّر ما ينتظره البطل`
- **M10. `02-boss` q3** : une option porte sur la doctrine de la الشفاعة (borne ⛔), et l'énoncé appelle « بسيطة » et « حيلة » la prière sur le Prophète.
  - Option b → `حكم من المؤلّف على إيمان البطل وصدق توبته`
  - Clé → `تقديم عادة في ختم الكتب حجّةً يطلب بها العون`, explication réécrite.

## MINOR
- `quiz` q4 : clé incohérente (« من جنس ما أحبّه… بلا خمر ») → `شرط الدخول يحرمه داخل النعيم ممّا أحبّه في الدنيا` ; قريش, omise, est rétablie dans l'énoncé.
- `01-pratique` q2 : « خبرا طبيّا » est absurde → `وصفا لمرض الأعشى يفسّر للقارئ سبب موته` (étiquette `ma3na-ghayr-madhkur`). « أمام الهاتف » est faux, car الهاتف est الأعشى → `أمام ابن القارح`
- `01-pratique` q4 : calque « لصالح » → `الدعاء للمخاطَب في أثناء رواية الأحداث`
- `02-boss` q2 : « فضاع كتابه » est ambigu → `فسقط منه الكتاب الذي فيه ذكر توبته`
- `03-revision` q3 : paraphrase confuse, remplacée par la vraie réplique (p.301).
- `03-revision` q4 : c'est عليّ qui demande le témoin → `يعقّد الأزمة بضياع الحجّة فيؤخّر الفوز`
- `03-revision` q6 : تميم fait une remarque et non une question, et l'énoncé livrait la clé. Question refaite ; tableau du cours aligné (`لتردّ على ملاحظة`).
- `04-defi` q5 : outre le sujet, l'option d disait « في كلّ مرّة », contredit par le manuel p.297 → `يتوقّف السارد ليفسّر بعضها`
- `04-defi` q6 : clé → `السارد يشرح لقارئ مبتدئ ويسمّي كلامه هو هذيانا` ; option c → `السارد يوجّه الشرح إلى ابن القارح لأنّه يجهل معنى البيت`
- `cours.md`, النقد : titre → `حيلة الشعر عند رضوان` ; étape 3 → `ما يُعرض للنظر هو استعمال الشعر، **لأنّ** البطل جعله وسيلة لنيل الدخول.` ; tableau → `حتّى الإذن بالدخول`
- `cours.md`, piège final → `لا تحكم على إيمان المعرّي ولا على إيمان شخصيّاته، ولا تكتب أنّ القصّة تعلّم شيئا عن الآخرة.`

**Après application du script**, il ne reste à ma connaissance ni BLOCKER ni MAJOR : le chapitre peut partir si les commandes du moteur repassent sur le dépôt. Les énoncés neufs n'ont été relus que par moi ; une relecture de `quiz` q2, q3, q5, `03-revision` q2, q6 et `04-defi` q3 est conseillée.
