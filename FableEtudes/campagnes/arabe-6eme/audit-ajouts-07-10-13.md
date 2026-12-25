# Audit, lot 2 : chapitres 07, 08, 09, 10, 13 (commit 3ca1d498), puis recontrôle du lot 1 (commit 1b6661a7)
Lot 2. Critique : 0. Majeur : 6. Mineur : 8. Les 10 nouvelles questions sont résolues sans la clé : 10 clés justes, une seule réponse défendable pour chacune.
Pages ouvertes : 101612 p.43-44, 49-52, 55-56, 79-84, 117-118.
Forme : `texte avant` → `texte après`.

## Chapitre 07 : صَدَاهُ — à corriger (1 majeur, 1 mineur)
Règle juste. Le manuel p.43 n'a que le mot « صَدَاهُ » dans un texte, sans règle. Aucune phrase du cours contredite.

### 07-M1 MAJEUR, 02 Q7, tag de l'option d (مَأْوَهُ)
`arabe.maqsur.hadhf-al-alif-al-maqsura` affiche « الـ«ى» باقيةٌ في مكانِها: مَلْهًى ». La bonne réponse est « مَأْوَاهُ », où la ى devient ا : le message contredit la clé.
Retirer la ligne `"misconceptionTag": "arabe.maqsur.hadhf-al-alif-al-maqsura"` de 02 Q7 d (aucun autre tag ne convient).

### 07-m2 mineur, 02 Q7, explication
`وتسقطُ «ال» لأنّ الاسمَ صارَ معَ ضميرِه` → `وتسقطُ «ال» لأنّ الاسمَ المتّصلَ بضميرٍ لا تدخلُه «ال»`

## Chapitre 08 : معاني النّواسخ — à corriger (1 majeur, 2 mineurs)
Point demandé, exactitude : les 8 sens sont exacts. Sens demandés par le manuel : 7, p.49 (التّأكيد، التّشبيه، التّمنّي ; الماضي، التّحوّل par « بعد أن كان حارّا »، الاستمرار، النّفي). Le التّرجّي n'y est pas nommé, mais لعلَّ est à choisir p.49 et 51 : le garder.
Point demandé, longueur : 8 lignes courtes, acceptable. C'est la place qui gêne.

### 08-M1 MAJEUR, 02 Q7 (b, c, d) et Q8 (a, c, d) : tag `arabe.nawasikh.dalalat-al-nasikh-khalt`
Son message (« كينونة، صيرورة، ديمومة، مقاربة، شروع ») est de niveau lycée et ne dit rien de إنّ، كأنّ، ليت، لعلّ. Il sert au sujet `arabic` : ne pas le modifier, retirer les 6 misconceptionTag.

### 08-m2 mineur, cours.md : le tableau des sens coupe la question sur la حركة
« فما وظيفتُها؟ ولماذا تبدّلتْ حركتُها؟ » trouve sa réponse dans le second tableau (« العمودُ الأخيرُ يقولُ كلَّ شيء »). Deux tableaux se suivent, le second sans introduction.
Déplacer le bloc entier (de `ولكلِّ ناسخٍ **معنًى** يضيفُه إلى الجملة` à la ligne `| النّفي …`) après le `verifie` « ما زالَ الماءُ في الجرّةِ » et avant le `retenir` de la même section.

### 08-m3 mineur, exemple qui n'illustre pas « أمنيةٌ بعيدة »
`ليتَ العطلةَ طويلةٌ` → `ليتَ الأيّامَ الجميلةَ دائمةٌ`

## Chapitre 09 : « أن + فعل » ← مصدر — à corriger (1 majeur)
Conforme à p.56 ex.2-3. Q7 et Q8 : rien à changer.

### 09-M1 MAJEUR, cours.md et resume.md : l'exemple cache le changement enseigné
« المبارياتِ » (جمع مؤنّث سالم) porte une كسرة au نصب comme au جرّ : l'élève lit deux fois la même forme là où on lui dit qu'elle change.
- étape 1 : `«أحبُّ **أنْ أُشاهِدَ** المبارياتِ» ← «أحبُّ **مُشاهَدَةَ** المبارياتِ»` → `«أحبُّ **أنْ أُشاهِدَ** المباراةَ» ← «أحبُّ **مُشاهَدَةَ** المباراةِ»`
- étape 2 : `«المبارياتِ» كانت مفعولًا به، فصارتْ **مضافًا إليه** مجرورًا بعدَ المصدر` → `«المباراةَ» كانت مفعولًا به منصوبًا، فصارتْ «المباراةِ» **مضافًا إليه** مجرورًا بعدَ المصدر`
- resume : `أنْ أُشاهِدَ المبارياتِ ← مُشاهَدَةَ المبارياتِ` → `أنْ أُشاهِدَ المباراةَ ← مُشاهَدَةَ المباراةِ`

## Chapitre 10 : مُسْتَعِدٌّ — à corriger (0 majeur, 2 mineurs)
Juste, conforme à p.118 ex.2, cohérent avec « عينُ الفعلِ مكسورة لا يتغيّرُ إلّا أوّلُه ». Clé, distracteurs et tags de 05 Q7 : justes.

### 10-m1 mineur, cours.md : on annonce un mot, on donne une règle ; أَخَلَّ, demandé par le même exercice, manque
`**كلمةٌ نحفظُها**: إذا كانَ المزيدُ مضاعفًا بقيَتِ الشّدّةُ في اسمِ الفاعل: اِسْتَعَدَّ ← **مُسْتَعِدٌّ**.` → `**وإذا كانَ المزيدُ مضاعفًا** بقيَتِ الشّدّةُ في اسمِ الفاعل: يَسْتَعِدُّ ← **مُسْتَعِدٌّ** · يُخِلُّ ← **مُخِلٌّ**.`

### 10-m2 mineur, 05 Q7 : le mot est donné tel quel dans le cours et le resume
`"difficulty": 3` → `"difficulty": 2`

## Chapitre 13 : الهمزة — à corriger (3 majeurs, 3 mineurs)
Points demandés :
- Quiz Q1 : toujours juste (clé c), énoncé et explication cohérents avec p.82.
- « الياءُ السّاكنةُ كالكسرة » : juste pour la seule همزة متوسّطة. Pas de contre-exemple parmi les متوسّطات du chapitre ; mais شَيْءٌ (01 Q6), يَجِيءُ (02 Q5, cours, resume) et يُضِيءُ (05 Q1), en fin de mot, sont sur la ligne.
- Assez simple, si l'on dit « ياء (ي) » plutôt que « تُعامَلُ معاملةَ الكسرة ». Le manuel n'énonce pas la règle : son encadré p.82 ne couvre pas هَيْئَة (texte p.81).
- Longueur : acceptable (deux et trois lignes).
- المدّة : juste, répond à p.83 ex.3. Q7 et Q8 de 05 : justes.

### 13-M1 MAJEUR, cours.md et resume.md : la règle n'est pas limitée au milieu du mot
Le chapitre explique ailleurs que « يَجِيئُ » vient de ce qu'on « ظنَّ الياءَ كسرةً » (02 Q5) : sans la limite, l'élève lit deux règles opposées.
- cours : `**كلمةٌ نحفظُها**: **هَيْئَة**. قبلَ الهمزةِ ياءٌ ساكنة، والياءُ السّاكنةُ تُعامَلُ معاملةَ الكسرة، فتُرسَمُ` + ligne suivante `الهمزةُ على **النّبرة**.` → `**كلمةٌ نحفظُها**: **هَيْئَة**. إذا جاءَتْ ياءٌ (ي) قبلَ الهمزةِ **المتوسّطة** رُسِمَتِ الهمزةُ على **النّبرة**: هَيْئَة، بَرِيئَة. أمّا في آخرِ الكلمةِ فتبقى على السّطر: شَيْءٌ، يَجِيءُ.`
- resume : `ونحفظُ «هَيْئَة»: الياءُ السّاكنةُ قبلَها كالكسرة.` → `ونحفظُ «هَيْئَة»: المتوسّطةُ بعدَ الياءِ على النّبرة.`

### 13-M2 MAJEUR, cours.md, methode et retenir de « متى تُرسَمُ المتوسّطةُ على السّطر؟ » (texte ancien contredit)
Appliquée à هَيْئَة (سكون + فتحة), la methode donne l'alif.
- methode : `2. **وإلّا** ← الحركةُ الأقوى بينَ حركتِها وحركةِ ما قبلَها.` → `2. **هل قبلَها ياءٌ (ي)؟** نعم ← **النّبرة**.` puis, à la ligne, `3. **وإلّا** ← الحركةُ الأقوى بينَ حركتِها وحركةِ ما قبلَها.`
- retenir : `مفتوحةٌ بعدَ فتحةٍ طويلةٍ أو ضمّةٍ طويلة، وما عدا ذلك فالحركةُ الأقوى.` → `مفتوحةٌ بعدَ فتحةٍ طويلةٍ أو ضمّةٍ طويلة. وبعدَ الياءِ تُرسَمُ على النّبرة، وما عدا ذلك فالحركةُ الأقوى.`

### 13-M3 MAJEUR, 02 Q2, explication (texte ancien contredit)
Le cours dit maintenant que le سكون n'est pas une حركة ; cette explication le compte parmi elles.
`والسّكونُ أضعفُ الحركاتِ فلا يغلبُ شيئًا` → `والسّكونُ غيابُ الحركةِ فلا يغلبُ شيئًا`

### 13-m4 mineur, misconceptions.json, tag `arabe.hamza.sukun-aqwa` : même contradiction (tag utilisé dans ce seul chapitre)
- ar : `تجعلُ السّكونَ غالبًا: السّكونُ أضعفُ الحركاتِ فلا يغلبُ أبدًا` → `تجعلُ السّكونَ غالبًا: السّكونُ غيابُ الحركةِ فلا يغلبُ أبدًا`
- fr : `Tu fais gagner le soukoun : c'est la plus faible des voyelles, il ne l'emporte jamais` → `Tu fais gagner le soukoun : c'est l'absence de voyelle, il ne l'emporte jamais`
- en : `You let the sukun win: it is the weakest, it never wins` → `You let the sukun win: it is the absence of a vowel, it never wins`

### 13-m5 mineur, 02 Q7 : à accorder avec la règle limitée au milieu du mot
- option c : `لأنّ قبلَها ياءً ساكنةً كالكسرة` → `لأنّها متوسّطةٌ وقبلَها ياءٌ ساكنة`
- explication : `قبلَ الهمزةِ ياءٌ ساكنة، وهي تُعامَلُ معاملةَ الكسرة فتُرسَمُ الهمزةُ على النّبرة.` → `الهمزةُ في وسطِ الكلمةِ وقبلَها ياءٌ ساكنة، فتُرسَمُ على النّبرة.`

### 13-m6 mineur, 02 Q8 (شَيْئًا) : l'explication ne dit pas pourquoi شَيْءٌ est sur la ligne et شَيْئًا non
`قبلَ الهمزةِ ياءٌ ساكنةٌ كما في «هَيْئَة»، فتُرسَمُ على النّبرة: «شَيْئًا». أمّا السّطرُ «شَيْءًا» والألفُ «شَيْأً» فلا يراعيانِ الياءَ السّاكنة، و«شَيْؤًا» على الواوِ ولا ضمّةَ هنا.` → `جاءَتْ ألفُ التّنوينِ بعدَ الهمزةِ فصارَتْ متوسّطة، وقبلَها ياءٌ ساكنةٌ كما في «هَيْئَة»، فتُرسَمُ على النّبرة: «شَيْئًا». و«شَيْءًا» أبقَتْ صورةَ آخرِ الكلمةِ «شَيْء»، و«شَيْأً» لم تراعِ الياء، ولا ضمّةَ حتّى نكتبَ «شَيْؤًا».`

coursePitfalls des cinq chapitres : rien à ajouter (aucun bloc piège nouveau).

# Recontrôle du lot 1 (commit 1b6661a7) : 19 points sur 19 conformes
Méthode : diff du commit lu en entier, passages corrigés relus avec leur voisinage, JSON comparés champ par champ, questions modifiées résolues de nouveau.

| Point | Verdict |
| --- | --- |
| 12-M1 exemple « اختلفَ الأخوانِ رأيًا » | corrigé |
| 12-M2 libellés de `arabe.tamyiz.bila-mubham` | corrigé ; convient aux six options du chapitre qui portent le tag |
| 12-m3 07 Q6, explication | corrigé ; clé c juste |
| 12-m4 03 Q4, explication | corrigé ; clé d juste |
| 12-m5 « ولا مميَّزَ قبلَه » | corrigé ; cohérent avec le retenir |
| 12-m6 05 Q7, énoncé | corrigé ; clé d juste, seule défendable |
| 15-M1 exemple du استباق, propriete, resume | corrigé ; plus de « سيعود » dans la section |
| 15-m2 02 Q7 | corrigé ; clé a juste, seule défendable |
| 15-m3 « بينَ الاسترجاعِ والاستباق » | corrigé |
| 15-m4 02 Q8, difficulté 2 | corrigé ; clé d juste |
| 15-m5 « أو باستباق » | corrigé |
| 16-M1 02 Q8 | corrigé ; clé d juste, plus repérable à sa forme |
| 16-m2 02 Q7 et phrase « مثل » du cours | corrigé ; clé b juste, seule défendable |
| 16-m3 colonne « بمَ نشبّهُه؟ » | corrigé |
| 17-M1 « كما في القصّة » | corrigé |
| 17-M2 « بلا فعلِ قولٍ ولا عارضة », الرّكح | corrigé, cours et resume |
| 17-m3 « وقالَ » | corrigé |
| 17-m4 02 Q7 | corrigé ; clé a juste, seule défendable |
| 17-m5 02 Q8, explication | corrigé ; clé b juste |

misconceptions.json : seuls changent les libellés fr, ar et en de `arabe.tamyiz.bila-mubham`. Aucune clé (`correctOption`) modifiée dans le commit.

Non fait : content:check, lot-lint et prettier n'ont pas été lancés par l'auditeur, pour aucun des deux lots.

# Recontrôle du lot 2 (commit 306ddd91) : 14 points sur 14 corrigés
07-M1, 07-m2, 08-M1, 08-m2, 08-m3, 09-M1, 10-m1, 13-M2, 13-M3, 13-m4, 13-m5, 13-m6 : conformes. Questions modifiées ou déplacées résolues de nouveau : clés justes, une seule réponse défendable.
- 13-M1, adaptation « ياء ساكنة » : acceptée, meilleure que mon texte (« ياء » seule aurait donné la نبرة à يَؤُمُّ). Ligne et phrase de بَرِيئَة : cohérentes avec la methode.
- 10-m2, question passée à la fin de 02-revision, difficulté 2 : acceptée ; clé a, 05-entrainement garde 6 questions de niveau 3.
- misconceptions.json : seuls changent les trois libellés de `arabe.hamza.sukun-aqwa`.
- Chapitre 13 relu en entier (cours, résumé, quiz, exercices 01 à 05 ; il n'a pas de mission d'examen) : aucun mot ne contredit la règle. Après une ياء ساكنة, au milieu : هَيْئَة، بَرِيئَة، شَيْئًا ; en fin de mot, sur la ligne : شَيْء، يَجِيءُ، يُضِيءُ.

### 13-m7 mineur nouveau (texte ancien), cours.md, propriete de « حينَ تنتقلُ الهمزةُ »
La règle y est donnée sans l'exception : appliquée à شَيْء + ًا (02 Q8), elle mène à « شَيْأً ».
`في الوسطِ ← الحركةُ الأقوى.` → `في الوسطِ ← الحركةُ الأقوى، أو النّبرةُ بعدَ ياءٍ ساكنة.`

# Audit des trois sections complétées (commit 67c0cfd5) : 0 critique, 0 majeur, 3 mineurs
Point 13-m7 : corrigé dans 0a3d5c20 (diff relu).
- 15 الاستباق : juste, rien à changer. Verifie : une seule réponse (« ستصيرُ… ظلِّها »).
- 16 التّشبيه : juste, deux explications à ajuster (16-m4, 16-m5).
- 17 المشهد المسرحيّ : juste, exemple à terminer (17-m6). Verifie juste ; « (يدخلُ مرتجفًا) » serait la même réponse.
- Recherche des mots des exemples dans les quiz, exercices et missions des trois chapitres : aucun exemple ne reprend un énoncé ni ne livre une clé.

### 16-m4 mineur, exemple, étape 1 : Marwan décrit la pastèque à son ami, pas à nous
`**لأنّ** مروانَ يريدُ أن يُريَنا إيّاها.` → `**لأنّ** مروانَ يريدُ أن يصفَها لصديقِه.`

### 16-m5 mineur, verifie : la raison donnée (la vitesse) ne justifie pas « علوَّه »
`ترتدُّ عن الأرضِ بسرعة.` → `ترتدُّ عن الأرضِ خفيفةً وترتفعُ عاليًا.`

### 17-m6 mineur, exemple : la réplique complète n'est jamais montrée
`**لأنّ** الاسمَ يكفي لمعرفةِ القائل.` → `**لأنّ** الاسمَ يكفي لمعرفةِ القائل ← «البائعُ: (يرفعُ سلّتَه ويصيح) تينٌ طازج!»`
