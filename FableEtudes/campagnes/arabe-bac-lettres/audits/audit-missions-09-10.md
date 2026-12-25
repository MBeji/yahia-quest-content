**VERDICT : NE PART PAS en l'état ; PEUT PARTIR une fois `fix.py` appliqué.**

Script : `/tmp/claude-0/s/038429364870/scratchpad/audx09/fix.py <racine du corpus>`. Il fait 59 remplacements de fragments et récrit 7 questions : 32 questions touchées, 9 fichiers. Tous les `assert` passent avant toute écriture, et un second passage s'arrête sans rien écrire. **Il n'a pas été exécuté sur le dépôt.** Copie corrigée : `audx09/copy` (217 Mo, supprimable).

**Résultats sur la copie corrigée**
- `content:check` : validé. `content:qa:strict` : 0 erreur (589 avertissements sur tout le corpus, non triés). Prettier : OK.
- `content:tranche --chapters 09,10 --strict` : clé la plus longue 0/83, 0 paire proche.
- « Candidat gabarit » : un groupe, 10/07 Q5, 11/05 Q3, 11/09 Q3. Seule la consigne « اختر كلّ ما يصحّ » est commune : à ignorer.
- `lot-lint` : rien à signaler (passé avant deux retouches finales : mise en forme JSON et numéro de page).
- Citations : chaque passage entre « » est retrouvé par script dans la transcription, le manuel ou la fiche. Pour celles suivies de leur page, la page est contrôlée aussi.
- Images relues : p. 208 et p. 314 seulement. Je n'ai pas rouvert les images des sujets, aucun mot décisif n'étant douteux.

## BLOCKER
Aucun. Les 48 clés concordent avec ma résolution à l'aveugle.

## MAJOR (textes exacts dans `fix.py`)
1. **09/06 Q2 et 09/08 Q2, page fausse** : « فلِمَ نُمْنَعُ… » et « الإِدْمانَ إفْراطٌ… » sont **p. 208**, pas 209 (vérifié sur l'image). Les locuteurs sont ajoutés :
   - 09/06 : « كسرى لوزيره الذي نبّهه إلى ضرر إدمانه » ; « الوزير للتوحيدي ».
   - 09/08 : « أبو سليمان معترضا على إدمان كسرى الشراب » ; « الكرخي » ; « عيسى بن عليّ ».
2. **10/06 Q2, tableau du cours rejoué** : l'appariement reprenait les trois lignes du tableau « النقد بالحكاية ». Il est récrit avec trois autres passages : البيت « بِرَفع الماء » (313), ورقة الصفصافة (323), زفر « إنما هو للْجان » (308).
3. **10/07 Q4, doublon de `03-revision` Q6** (l'histoire comme réponse à تميم). Question neuve : le retour de la توبة (307, 314, 319). Clé : « تصل بداية السعي بعقدته ثمّ بانفراجه ».
4. **10/08 Q4, « حدَدَا مُمْتَنِعا »** : le manuel ne dit que « ما أَلْتمسُ », sans préciser la demande. La fiche coupe avant cette phrase. Le texte tranche par la suite, désormais citée : « ولك أُسْوَةٌ بِوَلَد أبيك آدم ».
   - Clé : « تكشف أنّ البطل يطلب امتيازا دون سائر الناس ».
   - Le distracteur d, qui niait l'énoncé, devient « صار قدوة حسنة لسائر ولد آدم ».
5. **09/09 Q3** : la clé « وهو دونه » n'était pas prouvée, la citation étant coupée. Elle va maintenant jusqu'à « عَلَى سُقُوطِهَا دُونَهَا؟ ».
6. **09/09 Q4** : l'énoncé donnait la réponse, et la thèse demandée par la 2ᵉ question-guide n'était pas testée. Question neuve, clé : « واسطة يبلغ بها أثر النفس الطبيعة فتكمل ».
7. **09/05 Q4** : elle répétait Q2. Question neuve sur le passage de la partie au tout (celui qui touche le dos). Q2 est resserrée sur « الخطأ الذي يبرزه هذا القول ».
8. **10/08 Q1** : même tâche que 10/06 Q1 (nommer le حصر). Question neuve : ce qui suffit à montrer que le حصر est incomplet. Difficulté 1 → 2.

## MINOR
- **09/07 Q6** : remplacée par « فعلى ما ظهرَ لنَا، وخُيِّلَ إِليْنا », réserve que le lot ne testait pas. Clé : « تعرضه رأيا مقيَّدا بما بلغ صاحبه لا حكما نهائيّا ». La fuite dans l'explication de Q2 est retirée.
- **09/07 Q4** : distracteurs sans trace dans le texte (الكتب السماويّة, كثرة الناطقين) remplacés. **Q5** : gloses de السوس et النوس ajoutées, un distracteur allongé.
- **09/09 Q5** : l'énoncé soufflait la clé ; la phrase conditionnelle est citée jusqu'à son جواب. **Q2** : consigne corrigée (« ينشأ ممّا قبله »). **Q6** : distracteur absurde remplacé.
- **09/05 Q5** : clé ramenée à ce que dit la phrase. **09/08 Q4** : le locuteur أبو سليمان est nommé. **09/06 Q4 et Q5** : un distracteur chacun.
- **10/05** : p. 307 ajoutée (Q2), distracteurs plus tenables (Q3, Q5), « فقال : » retiré de la citation (Q4).
- **10/07** : Q2 précise que c'est حمزة qui s'excuse. Q3 : l'explication dit que ذات أنواط est citée pour nier la ressemblance. Q5 : l'option qui niait l'énoncé est remplacée.
- **10/08** : Q2 utilisait un passage marqué [sic] (« لاَ سَبيلِ ») et la جذبة déjà dans `02-boss` ; les deux sont remplacés. Q3 : la clé n'est plus la plus courte. Q5 : pages 294-295.
- Quatre étiquettes devenues inexactes sont retirées. Aucune étiquette n'est créée ; les questions récrites reprennent des étiquettes existantes.

## Points de l'auteur, tranchés
- **09/05 Q5 et Q6** : elles ne se soufflent pas (causes de chaque avis, puis hiérarchie entre les avis). Conservées.
- **10/06 Q4** : une seule option limite bien le حصر. Les trois autres exposent une قضيّة, donc soutiennent le sujet. L'énoncé dit maintenant « أيّ قراءة لمشهد », et l'explication s'appuie sur le تمهيد p. 323 (« تعقيدا وتشويقا »).
- **2018-principale 3** : thèse toujours attribuée à أبو سليمان, aucune clé ne classe langues ou peuples.
- **2012-principale 3** : aucun débat religieux tranché.
- **« استملى: طلب الامتلاء »** : ni reprise ni nécessaire. J'écris « تأخذ من النفس والعقل ».
- **Voix** : bien distinguées après correction.
- **Les quatre مقالات sur الغفران** : elles se distinguent maintenant.
- **`chapter.json`** : la source des examens figure une fois, en dernier, dans les deux chapitres.
- **Laissé de côté** (rédaction, avis personnel) : justifié.

## Doublons avec le chapitre 11 (pas dans mon script, à transmettre à son auteur)
- **MAJOR, 11/07 Q3** (« أَفِي مِثْل هذا الموْطِن تجيئُني بالمديح ؟ ») : même citation et même question que 10 `02-boss` Q6.
- **MAJOR, 11/09 Q4** (« بكُوز من ذَهَب ») : même effet que 10 `02-boss` Q5.
- **11/05 Q5** (خازن أبي المرجّى) : même citation et même lecture que 10 `04-defi` Q1.
- **11/10 Q2** (كثبان العنبر, عشا الأعشى) : exemples déjà analysés dans le cours du chapitre 10.
- **11/09 Q2, l1** (vers de علقمة) : exemple du même cours.
- **Voisinages acceptables, شاهد partagé mais tâche différente** :
  - المديح لرضوان : 11/09 Q3 et 10/05 Q2.
  - خلاص الأعشى : 11/08 Q2, 11/09 Q3 et 10/08 Q5.
  - الفارسي : 11/10 Q5 et 10/05 Q3.

## Chiffres
48 questions auditées, 0 clé fausse, 1 clé reformulée parce que mal prouvée par sa citation (10/08 Q4), 32 questions retouchées dont 7 récrites, 2 pages fausses.
