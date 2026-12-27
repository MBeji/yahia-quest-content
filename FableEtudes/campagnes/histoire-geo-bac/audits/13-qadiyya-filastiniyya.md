# Audit — 13-qadiyya-filastiniyya (H13, manuel 207422P00 p. 236-251)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 13 MAJOR, 15 MINOR. À l'aveugle, 29 réponses sur 30 trouvées et conformes aux clés ; la dernière (02-boss Q4, sommet de Bagdad) ne se tranche qu'avec le cours, qui donne une seule réponse possible. Aucune clé calculée faux, mais une question porte sur une grandeur que le manuel ne donne pas (B1).
Pages lues à l'image : 236 à 250, et 320, 322 à 325. Page 251 (bibliographie) : fiche seulement. Figure rendue : 1, ordre des dates juste au mois, rien ne déborde. Cours rendu à 390 px : 4 tableaux entiers, aucun `|`, `**` ou `:::` visible. `content:check` et `figures:check` : 0 erreur ; `qa:strict` : rien sur ce chapitre. `controle.py` : clé la plus longue 3/26, la plus courte 1/26.
Les nombres que `controle.py` dit absents de la fiche y sont, écrits avec un point de milliers (« 1.242.000 »), sauf 846000, 560000 et 0.64, qui sont des calculs. Les citations signalées sont des phrases d'élève et des sujets.
Tous les remplacements ci-dessous ont été appliqués ensemble sur une copie hors dépôt : ils s'insèrent, le cours se rend, 60 lignes au plus par notion, clé la plus longue 0/26 et la plus courte 3/26. Les gates n'ont pas été relancés sur la copie.

## Les vérifications demandées

- **« الصهيونية حركة سياسية : لا تجعلها مرادفا لليهود أو لديانتهم » : juste, bien placée, à garder.** Elle suit la définition du manuel (p. 324) et la distinction de la p. 247. Il lui manque la consigne d'écriture (m1). Deux endroits du chapitre la contredisent : le titre de la notion 2 porte un symbole religieux (M5), et 04-defi Q1 donne à « l'individu juif » la terre d'un État (B1).
- **Livre blanc de mai 1939 : traitement juste.** Le manuel l'explique par « ظروف الحرب العالمية الثانية » (p. 247), qui commence en septembre 1939 ; le cours écrit « قبيل الحرب » sans prévenir l'élève (m5).
- **Définitions « صياغة منّا ».** العمل الفدائي : juste et neutre, inchangée. الاستيطان : fausse, elle fait de tout immigré un colon (M4). الانتفاضة : neutre mais trop vague (m7). الشرعية الدولية : juste, et le manuel la donne lui-même p. 245, donc à citer (m7).
- **Écarts signalés.** Liban 104000 / 120 ألفا : bien dit dans le cours, mais interrogé (M8). كامب ديفيد 1978/1979 et فاس 1983 : phrases qui laissent l'élève sans réponse (M7).
- **Documents écartés : retraits fondés.** Toynbee (p. 241) compare aux crimes nazis : c'est une opinion, inutile à la consigne. مونيخ (p. 243) est rangé sous 1974-1982 alors que l'opération est de 1972 ; la consigne 4 demande les phases, qui sont toutes là. De même pour « رئيس الحكومة » (ماك دونالد), الكرامة « في الضفة الغربية », l'année de l'assassinat de صلاح خلف, « السيطرة اليهودية » (rapport بيرس), et « من طرف اليهود » (titre des cartes p. 236). **Une consigne en souffre** : le lien entre دير ياسين et le départ des réfugiés a disparu (M8).
- **اللاسامية p. 325 : ni reprise ni interrogée.** Le cours définit le terme par la p. 246.
- **Recalculs.** Réfugiés : 360 + 200 + 104 + 100 + 82 = 846 mille ; 560/846 = 66.2 %. 45/70 = 0.64, 55/31 = 1.77, rapport 2.76. Croissance 1922-1946 : 1.88 et 7.24. **Les pourcentages imprimés pour 1936 et 1946 ne correspondent pas aux effectifs** (M1). Superficies : 200000 هكتار exact, valeur de 1916 omise (m6).
- **Résolutions de l'ONU : exactes.** 181 (29/11/1947), 242 (22/11/1967), 338 (1973), 3236 (22/11/1974). L'extrait de la 3236 au manuel saute du point 1 au point 3 (m10).
- **Séparateur : aucune ambiguïté.** Milliers sans séparateur, comme dans les chapitres 01 à 12, point réservé aux décimales.
- **Notions, personnages et traités de la p. 250 : tous présents.**
- **Faits postérieurs au manuel : aucun.** Victimes nommées sobrement (صبرا وشاتيلا compris).
- **Doublons avec 01 à 12 : aucune question en double.** سايكس بيكو, بلفور et سان ريمو sont déjà au chapitre 01, vus côté monde arabe.
- **Fiche** : transcription juste sur les pages lues. À ajouter à ses « Anomalies » : pourcentages de 1936 et 1946 (p. 239) ; point 2 de la 3236 absent (p. 243) ; مدريد sous parrainage de « روسيا » (p. 245, 249).

Les dates suivantes ne viennent pas du manuel et n'ont pas été vérifiées en ligne (rien à télécharger) : فاس septembre 1982, accords de كامب ديفيد 1978 distincts du traité, مدريد octobre 1991, مونيخ 1972. La fin de l'URSS en décembre 1991 est au manuel (leçon 9).

## BLOCKER

**B1 — 04-defi Q1 attribue à des personnes la terre d'un État.** Le manuel (p. 240) donne la surface « المقرّرة للدّولة اليهودية ». La question en fait « حصّة الفرد اليهودي من الأرض », grandeur qui n'existe ni dans la résolution ni au manuel : la résolution partage un territoire entre deux États, pas entre des habitants. C'est la confusion entre État et peuple que le chapitre doit éviter, et le calcul de 2.8 n'a pas d'objet.

**04-defi.json Q1** : garde les données et teste ce qu'elles permettent de dire. Remplacer la question entière par :
> مشروع التقسيم (1947) : للدولة اليهودية المقترحة نحو 55 % من الأرض، واليهود نحو 31 % من السكان ؛ وللدولة العربية المقترحة 45 %، والعرب نحو 70 %. ماذا تثبت هذه المعطيات وحدها؟

- a : تفوق مساحة الدولة العربية مساحة الدولة اليهودية (`hist.donnees.lecture-erronee`)
- b : يسكن كلّ اليهود داخل حدود الدولة اليهودية (`hist.document.hors-document`)
- c (clé) : لا تتناسب مساحة كلّ دولة مع نسب السكان
- d : يحدّد القرار نصيب كلّ ساكن من الأرض (`hist.document.hors-document`)

> نسبة الأرض (55 و45 %) لا تتبع نسبة السكان (نحو 31 و70 %). لكنّ الأرض مقرّرة لدولتين لا لأفراد : لا تقول المعطيات ما يملكه كلّ ساكن، ولا كيف يتوزّع السكان داخل كلّ دولة.

## MAJOR

**M1 — pourcentages de population contredits par les effectifs (règles 18, 40).** P. 239 : 384000 sur 1300000 font 29.5 %, non 28 ; 608000 sur 1850000 font 32.9 %, non 31. 1917 et 1922 sont justes. 02-boss Q1 donne à l'élève les deux séries incompatibles.

(a) `cours.md`, notion 3, tableau des populations. Remplacer :
```
| 1946 | 1242000 (69 %) | 608000 (31 %) |
```
par :
```
| 1946 | 1242000 (69 %) | 608000 (31 %) |

النسب كما يطبعها الكتاب. أمّا حسابنا من الأعداد فيعطي لليهود 29.5 % سنة 1936 و32.9 % سنة 1946، وللعرب 70.5 % ثم 67.1 %.
```

(b) La clé et les autres options ne changent pas.
- 02-boss.json Q1, énoncé :
```
حسب جدول أورده سميح فرسون : سنة 1922 كان العرب 660000 واليهود 84000، وسنة 1946 صار العرب 1242000 واليهود 608000. يقول تلميذ : «تضاعف العرب تقريبا، فلا بدّ أنّ حصّتهم من السكان ارتفعت». أيّ ردّ صحيح؟
```
- 02-boss.json Q1, option d :
```
تقلّصت حصّتهم لأنّ عدد اليهود تزايد أسرع
```
- 02-boss.json Q1, explication :
```
حسابنا : كان العرب 660000 من 744000، أي 88.7 %، ثم 1242000 من 1850000، أي 67.1 % (يطبع الكتاب 69 %). تضاعف عددهم نحو 1.9 مرّة وعدد اليهود نحو 7.2 مرّات : يرتفع العدد وتنزل الحصّة.
```

(c) `resume.md`, 3ᵉ puce. Remplacer :
```
اليهود : 56000 (10 %) سنة 1917 و608000 (31 %) سنة 1946.
```
par :
```
اليهود : 56000 من 560000 ساكن سنة 1917، و608000 من 1850000 سنة 1946.
```

**M2 — quiz Q5 : deux distracteurs inacceptables.** « فالمقاومة امتداد للنازية » propose comme réponse l'accusation même que le manuel dénonce ; « اللاسامية لم تظهر قطّ بأوروبا » nie un fait grave.

**quiz.json Q5** : mêmes notions, distracteurs sobres. Remplacer la question entière par :
> يقول تلميذ : «مقاومة الصهيونية هي نفسها اللاسامية». أيّ ردّ يطابق تمييز الكتاب بينهما؟

- a : صحيح، لأنّ الصهيونية هي ديانة اليهود (`hist.notions.notions-voisines-confondues`)
- b (clé) : خطأ، فمعارضة حركة سياسية غير معاداة اليهود
- c : صحيح، لأنّ اللاسامية نشأت ردّا على الصهيونية (`hist.causalite.cause-consequence-inversees`)
- d : خطأ، لأنّ الصهيونية لا صلة لها باللاسامية (`hist.document.hors-document`)

> الصهيونية في تعريف الكتاب حركة سياسية، واللاسامية نزعة معادية لليهود : معارضة الأولى شيء والثانية شيء آخر. وبينهما صلة نشأة مع ذلك : ظهرت الصهيونية ردّا على اللاسامية، لا العكس.

**M3 — « واستفادت الحركة من السياسة العنصرية النازية », coupé de son explication.** Le manuel précise « المعادية لليهود » et « إذ تكثّفت الهجرة » (p. 246). Réduite ainsi, la phrase peut se lire comme une entente. L'énoncé de 01-pratique Q3 a le même défaut, et son explication cite la Pologne et l'Allemagne, absentes du cours.

(a) `cours.md`, notion 3, « الهجرة ». Remplacer :
```
**الهجرة :** من 8000 سنويا بين 1917 و1931 إلى 30000 بين 1932 و1938، واستفادت الحركة من السياسة العنصرية النازية.
```
par :
```
**الهجرة :** مرّ معدّلها من 8000 سنويا بين 1917 و1931 إلى 30000 بين 1932 و1938. ويفسّر الكتاب ذلك بالسياسة العنصرية النازية المعادية لليهود في الثلاثينات : تكثّفت الهجرة من أوروبا الوسطى، خاصّة من بولونيا وألمانيا، فاستفادت الحركة الصهيونية من هذه الهجرة.
```

(b) 01-pratique Q3 : les autres options et l'explication ne changent pas.
- 01-pratique.json Q3, énoncé :
```
ارتفع معدّل هجرة اليهود السنوي إلى فلسطين من 8000 (1917-1931) إلى 30000 (1932-1938). بأيّ عامل يفسّر الكتاب تكثّف هذه الهجرة في الثلاثينات؟
```
- 01-pratique.json Q3, option d :
```
السياسة النازية المعادية لليهود
```

**M4 — définition fausse de الاستيطان.** « إقامة وافدين في أرض البلد » convient à toute immigration. Et l'exemple de la notion 2 déduit le caractère colonial du mot « وطن », alors qu'il est écrit dans le premier moyen (p. 238).

(a) `cours.md`, notion 4, définition. Remplacer :
```
**الاستيطان** إقامة وافدين في أرض البلد ؛ والمشروع الصهيوني مشروع استيطاني (صياغة منّا انطلاقا من الكتاب).
```
par :
```
**الاستيطان** في هذا الدرس : إقامة مستعمرات لمهاجرين على أرض البلد بطرق منظّمة وضمن مشروع سياسي، لا مجرّد هجرة أفراد (صياغة منّا انطلاقا من مقرّرات 1897 ومن ص 247).
```

(b) `cours.md`, notion 2, exemple résolu, pas 1. Remplacer :
```
1. الغاية : وطن في فلسطين، إذن المشروع **استيطاني**.
```
par :
```
1. الغاية : وطن في فلسطين. والوسيلة الأولى «تشجيع الهجرة والاستيطان»، إذن المشروع **استيطاني**.
```

**M5 — symbole religieux dans le titre de la notion sur un mouvement politique.** ✡️ représente le judaïsme ; le `::: piege` de la même notion interdit cette confusion.

`cours.md`, titre de la notion 2. Remplacer :
```
## ✡️ I ـ 1 ـ الحركة الصهيونية
```
par :
```
## 📜 I ـ 1 ب ـ الحركة الصهيونية
```

**M6 — causes inventées ou inversées (règles 4, 24).** (a) la preuve est donnée pour cause ; (b) le manuel n'explique pas le passage de la grève aux armes ; (c) l'annonce britannique précède la résolution (« بعد أن أعلنت », p. 248), et les affrontements suivent la résolution ; (d) la défaite est une conséquence de la corruption dans le communiqué (p. 242), pas une cause au même rang.

(a) `cours.md`, notion 4, exemple résolu. Remplacer :
```
1. الهجرة تكثّفت في الثلاثينات، **لأنّ** معدّلها السنوي ارتفع إلى 30000.
```
par :
```
1. الهجرة تكثّفت في الثلاثينات، والدليل أنّ معدّلها السنوي ارتفع إلى 30000.
```

(b) `cours.md`, notion 4, exemple résolu. Remplacer :
```
3. اجتمع العاملان، **فتحوّل** الإضراب العامّ إلى ثورة مسلّحة.
```
par :
```
3. اجتمع العاملان، **فاندلعت** الثورة : إضراب عامّ أوّلا، ثم ثورة مسلّحة.
```

(c) `cours.md`, notion 5, exemple résolu. Remplacer :
```
1. القرار صدر في نوفمبر 1947 ورفضته الدول العربية في ديسمبر.
2. بريطانيا أعلنت إنهاء انتدابها، **فاندلعت** اشتباكات بين الفلسطينيين والصهاينة.
3. يوم انسحابها أُعلنت الدولة، **فكان ذلك إيذانا** بالحرب النظامية.
```
par :
```
1. بريطانيا أعلنت نيّتها إنهاء انتدابها، ثم صدر القرار في نوفمبر 1947 ورفضته الدول العربية في ديسمبر.
2. **فاندلعت** اشتباكات بين الفلسطينيين والصهاينة، وتألّف «جيش الإنقاذ» **لأنّ** المتطوّعين العرب أرادوا إحباط مشروع التقسيم.
3. يوم الانسحاب البريطاني أُعلنت الدولة، **فكان ذلك إيذانا** بالحرب : تدخّلت الجيوش العربية يوم 15 ماي.
```

(d) `cours.md`, notion 6, « التفاعل ». Remplacer :
```
ويعلّل بيان الثورة أسبابها بالفساد وعدم استقرار الحكم والهزيمة في حرب فلسطين.
```
par :
```
ويذكر بيان الثورة الرشوة والفساد وعدم استقرار الحكم، ويقول إنّ المرتشين والمغرضين تسبّبوا في الهزيمة في حرب فلسطين.
```

**M7 — dates que l'élève ne peut pas concilier (règles 24, 38, 41).** Le cours fait rejeter en 1978 un traité qu'il date de 1979, renvoie sèchement la date de فاس (« فلا تبن عليها تاريخا »), et place la fin de l'URSS avant مدريد.

(a) `cours.md`, notion 7, définition. Remplacer :
```
**معاهدة كامب ديفيد** صلح منفرد بين مصر وإسرائيل (26 مارس 1979) استرجعت به مصر سيناء.
```
par :
```
**كامب ديفيد** اتفاقيات بين مصر وإسرائيل (1978) مهّدت لمعاهدة صلح منفردة (26 مارس 1979) استرجعت بها مصر سيناء.
```

(b) `cours.md`, notion 7, « كامب ديفيد والقمّة ». Remplacer :
```
ورفضت قمّة بغداد (1978) الاتفاقيات لأنّها منفردة، ورأت أنّ السلام لا يتحقّق إلّا باستعادة الحقوق الوطنية. ويؤرّخ الكتاب الاتفاقيات تارة 1978 وتارة 1979.
```
par :
```
وعدّت قمّة بغداد (1978) فلسطين «قضية عربية مصيرية»، ورفضت الاتفاقيات لأنّها منفردة، ورأت أنّ السلام لا يتحقّق إلّا باستعادة الحقوق الوطنية. انتبه : يؤرّخ الكتاب كامب ديفيد تارة بسنة 1978 وتارة بسنة 1979، ويطلق الاسم على الاتفاقيات وعلى المعاهدة معا. وقد رفضت قمّة بغداد الاتفاقيات قبل توقيع المعاهدة.
```

(c) `cours.md`, notion 8, « فاس ». Remplacer :
```
**فاس :** صادقت قمّة فاس العربية على خطّة سلام بدولة فلسطينية في الضفّة وغزّة، وهو قبول بتقسيم 1947 واعتراف بإسرائيل (يطبع الكتاب سنة 1983، فلا تبن عليها تاريخا).
```
par :
```
**فاس (سبتمبر 1982) :** صادقت القمّة العربية على خطّة سلام تنصّ على دولة فلسطينية مستقلّة في الضفّة وغزّة. ويرى الكتاب أنّ ذلك يعني القبول بتقسيم 1947 والاعتراف بإسرائيل. انتبه : يطبع الكتاب سنة 1983، والقمّة انعقدت سنة 1982.
```

(d) `cours.md`, notion 8, « ظرفية التفاوض ». Remplacer :
```
فانعقد **مؤتمر مدريد** برعاية أمريكية روسية على أساس الأرض مقابل السلام.
```
par :
```
فانعقد **مؤتمر مدريد** (أكتوبر 1991) برعاية الولايات المتحدة و«روسيا» حسب الكتاب، على أساس الأرض مقابل السلام. وكان الاتحاد السوفياتي عندئذ في طور الانهيار، ولم يُحلّ رسميا إلّا في ديسمبر 1991.
```

(e) `cours.md`, notion 8, exemple résolu, pas 1. Remplacer :
```
1. عامل دولي : انهيار الاتحاد السوفياتي، **فتنفرد** واشنطن.
```
par :
```
1. عامل دولي : الاتحاد السوفياتي في طور الانهيار، **فهيمنت** الولايات المتحدة.
```

**M8 — réfugiés : chiffre contredit mis en question, cause du départ absente.** (a) La consigne 2 p. 241 demande les résultats de la guerre ; le manuel relie دير ياسين à l'afflux des réfugiés (p. 241), le cours non. La phrase sur la violence n'est pas non plus attribuée au manuel. (b) 03-revision Q6 utilise le chiffre du Liban, que la fiche interdit d'interroger (règle 38).

(a) `cours.md`, notion 5, « التقسيم ». Remplacer :
```
ثم عمد الصهاينة إلى العنف ضدّ السكان العزّل لحملهم على المغادرة وتغيير ميزان القوى الديمغرافي، منه مذبحة دير ياسين (أفريل 1948) على يد الأرغون (وشتيرن حسب هامش ص 241).
```
par :
```
ويقول الكتاب إنّ الصهاينة نظّموا بعد ذلك موجات عنف ضدّ السكان الفلسطينيين العزّل لحملهم على المغادرة وتغيير ميزان القوى الديمغرافي. ومنها مذبحة دير ياسين، في ضواحي القدس (أفريل 1948)، على يد الأرغون (وشتيرن حسب هامش ص 241). وكان بين القتلى نساء وأطفال وشيوخ، ويطبع الكتاب لهم عددين مختلفين (245 و254). ويفسّر الهامش تدفّق اللاجئين بالرعب الذي أحدثته المذبحة.
```

(b)
**03-revision.json Q6** : sans le Liban, et avec un constat plus utile. Remplacer la question entière par :
> حسب خريطة اللاجئين بعد حرب 1948 : الضفّة الغربية 360000، غزّة 200000، شرق الأردن 100000، سوريا 82000 (يعطي الكتاب للبنان رقمين مختلفين، فلم نعتمده). ماذا يتبيّن؟

- a : لجأ إلى سوريا أكثر ممّن لجأ إلى شرق الأردن (`hist.donnees.lecture-erronee`)
- b : توزّع اللاجئون بالتساوي على هذه الوجهات (`hist.donnees.lecture-erronee`)
- c : لجأ أغلبهم إلى بلدان عربية مجاورة لفلسطين (`hist.donnees.lecture-erronee`)
- d (clé) : لجأ أغلبهم إلى مناطق أخرى من فلسطين

> الضفّة وغزّة جزآن من فلسطين، ومجموعهما 560000 من 742000 في هذه الوجهات. أمّا شرق الأردن وسوريا فمجموعهما 182000. ولا يغيّر رقم لبنان، أيّا كان، هذه النتيجة.

**M9 — lettre de Balfour tronquée (règle 29, p. 238).** Manquent l'engagement (« وستبذل غاية جهدها ») et la fin de la réserve, qui protège les droits ou le statut politique des Juifs ailleurs. La contrepartie (« مقابل ») est une analyse du manuel, absente de la lettre : il faut le dire.

(a) `cours.md`, notion 3, définition. Remplacer :
```
تعلن أنّ الحكومة تنظر بعين العطف إلى تأسيس وطن قومي للشعب اليهودي بفلسطين.
```
par :
```
تعلن أنّ الحكومة تنظر بعين العطف إلى تأسيس وطن قومي للشعب اليهودي في فلسطين، «وستبذل غاية جهدها لتسهيل تحقيق هذه الغاية».
```

(b) `cours.md`, notion 3, « التحالف البريطاني الصهيوني ». Remplacer :
```
**التحالف البريطاني الصهيوني :** حسب الكتاب، ينصّ الوعد على وطن قومي لليهود **مقابل** حماية الصهاينة للمصالح البريطانية والحيلولة دون قيام أيّ وحدة عربية. ونصّ الرسالة يضيف ألّا يُؤتى بعمل يغيّر «الحقوق المدنية والدينية التي تتمتع بها الطوائف غير اليهودية». وأكّدت بريطانيا الوعد في سان ريمو (1920) ثم في صكّ الانتداب :
```
par :
```
**التحالف البريطاني الصهيوني :** حسب تحليل الكتاب، ينصّ الوعد على وطن قومي لليهود **مقابل** حماية الصهاينة للمصالح البريطانية والحيلولة دون قيام أيّ وحدة عربية ؛ وهذا المقابل لا يرد في نصّ الرسالة المنشور ص 238. وتضيف الرسالة أنّه لن يُؤتى بعمل يغيّر «الحقوق المدنية والدينية التي تتمتع بها الطوائف غير اليهودية المقيمة الآن في فلسطين ولا الحقوق أو الوضع السياسي الذي يتمتّع به اليهود في البلدان الأخرى». وأكّدت بريطانيا الوعد في سان ريمو (1920)، ثم في صكّ الانتداب الذي ينصّ حسب الكتاب على تنفيذ الوعد وتيسير هجرة اليهود :
```

**M10 — faits testés non enseignés (règles 5, 33).** (a) l'alliance ottomane-allemande, 01-pratique Q2 ; (b) l'accusation d'« امتداد للنازية », quiz Q5 ; (c) la raison d'accepter la 181, 02-boss Q5 ; (d) l'indépendance dans l'initiative de 1988, 03-revision Q3 ; (e) « مفاوضات الحلّ النهائي », quiz Q6. Le mandat facilitant l'immigration (02-boss Q2) est ajouté par M9 b.

(a) `cours.md`, notion 1, « من الاتفاق إلى التنفيذ ». Remplacer :
```
اتفاقية **سايكس بيكو** السرية بين أنقلترا وفرنسا وروسيا لاقتسام المقاطعات العربية العثمانية ؛
```
par :
```
اتفاقية **سايكس بيكو** السرية بين دول الوفاق (أنقلترا وفرنسا وروسيا) لاقتسام المقاطعات العربية للامبراطورية العثمانية، حليفة ألمانيا في الحرب العالمية الأولى ؛
```

(b) `cours.md`, notion 5, « ظرف ملائم ». Remplacer :
```
«بين العداء للسامية ومقاومة الصّهيونية، وبين حركة عنصرية وحركة تحرير وطنية».
```
par :
```
«بين العداء للسامية ومقاومة الصّهيونية، وبين حركة عنصرية وحركة تحرير وطنية»، لإظهار النضال الوطني الفلسطيني امتدادا للنازية.
```

(c) `cours.md`, notion 8, « نوفمبر 1988 ». Remplacer :
```
وعاصمتها القدس، وأقرّ القرار 181.
```
par :
```
وعاصمتها القدس، وأقرّ القرار 181 لأنّه في نظره «مازال يوفّر شروطا للشرعية الدّولية».
```

(d) `cours.md`, notion 8, « نوفمبر 1988 ». Remplacer :
```
بإشراف الأمم المتحدة وتسوية شاملة وفق القرارين
```
par :
```
بإشراف الأمم المتحدة، وتسوية سلمية شاملة تحقّق «حق شعبنا في التحرر والاستقلال الوطني» وفق القرارين
```

(e) `cours.md`, notion 8, « أوسلو ». Remplacer :
```
لمدّة خمس سنوات، مع قضايا مؤجّلة : القدس واللاجئون والمستوطنات والمياه.
```
par :
```
لمدّة خمس سنوات، في انتظار **مفاوضات الحلّ النهائي** حول القضايا المؤجّلة : القدس واللاجئون والمستوطنات والمياه.
```

**M11 — le tournant de 1988 est interrogé quatre fois (règle 10)** : 02-boss Q5, 03-revision Q3, 04-defi Q2 et Q4, cette dernière donnant la réponse de la deuxième. Le document de « هارتس » (p. 244) n'est jamais utilisé.

**04-defi.json Q2** : à changer. Remplacer la question entière par :
> كتب معلّق عسكري بصحيفة «هارتس» الإسرائيلية (فيفري 1988) عن الانتفاضة أنّ «لكلّ حرب ثمن»، في «السّاحة الدّولية» وفي «المجال السّياسي والرّأي العام أيضا». أيّ معطى يؤيّد تقديره؟

- a (clé) : أعادت الانتفاضة القضية إلى واجهة الأحداث
- b : شغلت حرب العراق وإيران الدول العربية (`hist.causalite.facteur-mal-rattache`)
- c : غادرت قيادة المنظمة لبنان إلى تونس سنة 1982 (`hist.chrono.succession-inversee`)
- d : تلاشت الانتفاضة في الأراضي المحتلّة سنة 1990 (`hist.chrono.phases-confondues`)

> الثمن الذي يعنيه سياسي ودولي، وعودة القضية إلى الواجهة أثر من هذا النوع. حرب العراق وإيران صرفت الاهتمام عنها، والخروج من لبنان سابق للانتفاضة، وتلاشيها سنة 1990 لاحق لكلامه. والرأي لصاحبه لا للكتاب.

**M12 — quiz Q1 s'appuie sur le « rapport Campbell-Bannerman » comme sur une source sûre.** Le manuel le cite de seconde main (أبو يسر, p. 238), et, à ma connaissance, des historiens en contestent l'authenticité. Le cours l'attribue, il peut le garder ; la question, elle, le présente comme un fait.

**quiz.json Q1** : porte sur la définition du mandat (p. 323). Remplacer la question entière par :
> وُصف نظام الانتداب بأنّه «تقسيم استعماري جديد». أيّ معطى من المشرق العربي سنة 1920 يفسّر هذا الوصف؟

- a : نالت بلدان المشرق استقلالها التامّ (`hist.notions.notions-voisines-confondues`)
- b : عادت بلدان المشرق إلى الحكم العثماني (`hist.chrono.succession-inversee`)
- c (clé) : توزّعت بلدان المشرق بين بريطانيا وفرنسا
- d : توحّدت بلدان المشرق في دولة عربية واحدة (`hist.acteurs.positions-interverties`)

> وضع مؤتمر سان ريمو سوريا ولبنان تحت الانتداب الفرنسي، والعراق وفلسطين وشرق الأردن تحت الانتداب البريطاني. والاستقلال في تعريف الانتداب غاية مؤجّلة، لا واقع سنة 1920.

**M13 — situation militaire de juin 1948 affirmée sans attribution.** « منتصرة على جميع الجبهات » est l'appréciation du manuel (p. 248), et 04-defi Q6 en fait une preuve.

(a) `cours.md`, notion 5, « الحرب ». Remplacer :
```
وفي هدنة جوان 1948 كانت الجيوش العربية منتصرة على كلّ الجبهات، ثم قلب
```
par :
```
ويقول الكتاب إنّ الجيوش العربية كانت منتصرة على جميع الجبهات عند هدنة جوان 1948، ثم قلب
```

(b) Les autres options et l'explication ne changent pas.
- 04-defi.json Q6, énoncé :
```
يقول تلميذ : «حُسمت موازين القوى منذ أوّل أيّام الحرب في ماي 1948». أيّ معطى ينقض قوله حسب رواية الكتاب؟
```
- 04-defi.json Q6, option a :
```
كانت الجيوش العربية منتصرة عند الهدنة
```

## MINOR

**m1 — piège de la notion 2 : à compléter par l'usage des mots.**

`cours.md`, notion 2, `::: piege`. Remplacer :
```
الصهيونية **حركة سياسية** : لا تجعلها مرادفا لليهود أو لديانتهم.
```
par :
```
الصهيونية **حركة سياسية** حسب تعريف الكتاب : لا تجعلها مرادفا لليهود ولا لديانتهم. فلا تكتب «اليهود» وأنت تقصد الحركة الصهيونية، ولا «الصهاينة» وأنت تقصد اليهود عامّة.
```

**m2 — mots ajoutés au manuel** : petite superficie, « بلا أرض ولا دولة », vente « دون علمه » (le manuel dit « دون اعتبار حقوقهم », p. 247), « حلف استيطاني ».

(a) `cours.md`, notion 1, ancrage. Remplacer :
```
بلد صغير المساحة على مفترق ثلاث قارّات.
```
par :
```
بلد في قلب المشرق العربي، على مفترق الطرق بين ثلاث قارّات.
```

(b) `cours.md`, notion 3, ancrage. Remplacer :
```
مشروع بلا أرض ولا دولة يبحث عن قوّة تسنده.
```
par :
```
تدعو مقرّرات 1897 إلى كسب تأييد الحكومات للمشروع الصهيوني.
```

(c) `cours.md`, notion 4, ancrage. Remplacer :
```
بعد أن بيعت دون علمه.
```
par :
```
بعد أن بيعت دون اعتبار حقّه في استغلالها.
```

(d) `cours.md`, dernière ligne. Remplacer :
```
أطماع وحلف استيطاني، فمقاومة،
```
par :
```
أطماع إمبريالية ومشروع صهيوني، فمقاومة،
```

**m3 — trois titres portent le même numéro** ; le manuel a أ، ب، ج (le ب est posé par M5).

(a) `cours.md`, plan d'ouverture. Remplacer :
```
(1 ـ فلسطين هدف للأطماع، 2 ـ
```
par :
```
(1 ـ فلسطين هدف للأطماع : أ ـ الأطماع الإمبريالية، ب ـ الحركة الصهيونية، ج ـ التحالف بين الصهيونية والإمبريالية ؛ 2 ـ
```

(b) `cours.md`, titre de la notion 1. Remplacer :
```
## 🗺️ I ـ 1 ـ الأطماع الإمبريالية
```
par :
```
## 🗺️ I ـ 1 أ ـ الأطماع الإمبريالية
```

(c) `cours.md`, titre de la notion 3. Remplacer :
```
## 🤝 I ـ 1 ـ التحالف مع الإمبريالية
```
par :
```
## 🤝 I ـ 1 ج ـ التحالف بين الصهيونية والإمبريالية
```

**m4 — phrases incorrectes dans trois exemples résolus.**

(a) `cours.md`, notion 1, exemple résolu, pas 1 et 2. Remplacer :
```
1. نرصد في الخريطة المضائق والقناة : هرمز، باب المندب، السويس. **لأنّها** ممرّات تجارية، تصير المنطقة هدفا استراتيجيا.
2. نرصد حقول النفط بالعراق والخليج : **لأنّ** الطاقة مصلحة اقتصادية.
```
par :
```
1. نرصد في الخريطة المضيقين والقناة : هرمز وباب المندب والسويس. المنطقة هدف استراتيجي **لأنّها** تتحكّم في المسالك التجارية البحرية.
2. نرصد حقول النفط بالعراق والخليج. والمنطقة هدف اقتصادي أيضا **لأنّ** فيها احتياطيا ضخما من النفط.
```

(b) `cours.md`, notion 2, exemple résolu, pas 2. Remplacer :
```
2. الوسائل الأولى والرابعة :
```
par :
```
2. الوسيلتان الأولى والرابعة :
```

(c) `cours.md`, notion 3, exemple résolu. Remplacer :
```
1. بريطانيا تحدّد الهجرة في 1939، **لذلك** تعطّل الحليف الأوّل مصلحتهم.
2. واشنطن تريد مكانا بالمنطقة، **فوجد** كلّ طرف منفعة عند الآخر.
```
par :
```
1. بريطانيا حدّدت الهجرة في 1939، **فدخل** الصهاينة في صراع معها وبحثوا عن سند بديل.
2. واشنطن تريد إزاحة بريطانيا من المنطقة، **فوجد** كلّ طرف منفعة عند الآخر.
```

**m5 — Livre blanc : prévenir l'élève de l'écart de date.**

`cours.md`, notion 3, « التحوّل ». Remplacer :
```
أصدرت بريطانيا الكتاب الأبيض الثالث (ماي 1939، قبيل الحرب) ؛ فدخل
```
par :
```
أصدرت بريطانيا الكتاب الأبيض الثالث (17 ماي 1939). ويربطه الكتاب بظروف الحرب العالمية الثانية، وهي لم تندلع إلّا في سبتمبر 1939 : المقصود إذن الظرف الذي سبق اندلاعها (ملاحظة منّا). فدخل
```

**m6 — points du manuel omis ou abrégés (règles 20, 21, 28, 29).** Pour (b), le manuel n'imprime l'unité qu'après 200000 ; la phrase la suppose commune. Pour (k), le tableau p. 243 dit « هجوم ».

(a) `cours.md`, notion 2, tableau. Remplacer :
```
ينادي بوطن قومي بفلسطين |
```
par :
```
ينادي بوطن قومي بفلسطين، ردّا على سياسة القيصر الاسكندر الثالث المعادية للسامية |
```

(b) `cours.md`, notion 3, « صموئيل ». Remplacer :
```
وبلغت مساحة المستعمرات الصهيونية 200000 هكتار سنة 1948.
```
par :
```
وانتقلت مساحة المستعمرات الصهيونية من 87835 هكتارا سنة 1916 (قبل الانتداب) إلى 200000 هكتار سنة 1948.
```

(c) `cours.md`, notion 3, « التحالف الأمريكي ». Remplacer :
```
تأييده للوطن القومي وفتح أبواب الهجرة.
```
par :
```
تأييده للوطن القومي وفتح أبواب الهجرة. وكان قد حبّذ هذا الوطن منذ 30 جوان 1922 (ص 239).
```

(d) `cours.md`, notion 4, « محطّات المقاومة ». Remplacer :
```
- أفريل 1920 : مظاهرات بالقدس ؛ ماي 1921 : اشتباكات في عدّة مدن ؛
```
par :
```
- أفريل 1920 : مظاهرات بالقدس ضدّ الانتداب والاستيطان ؛ ماي 1921 : اشتباكات في عدّة مدن بين الفلسطينيين من جهة والصهاينة والانقليز من جهة أخرى ؛
```

(e) `cours.md`, notion 4, « تقرير بيرس ». Remplacer :
```
عن مجموعات مسلّحة كبرت حجما «وهي
```
par :
```
عن مجموعات مسلّحة كانت الواحدة منها بين 15 و20 رجلا، فصارت بين 50 و70 رجلا، «وهي
```

(f) `cours.md`, notion 5, « ظرف ملائم ». Remplacer :
```
وقوّة **الهاغانا** (40000 رجل حسب الكتاب)
```
par :
```
وقوّة **الهاغانا**، الجناح العسكري للوكالة اليهودية (40000 رجل حسب الكتاب)،
```

(g) `cours.md`, notion 5, « التقسيم ». Remplacer :
```
ورفضته الدول العربية (8 ديسمبر 1947).
```
par :
```
ورفضته الدول العربية (8 ديسمبر 1947)، أمّا إعلان قيام دولة إسرائيل فاستند إليه.
```

(h) `cours.md`, notion 6, charte, article 1. Remplacer :
```
وجزء من الوطن العربي ؛
```
par :
```
وجزء من الوطن العربي، والشعب الفلسطيني جزء من الأمة العربية ؛
```

(i) `cours.md`, notion 6, charte, article 3. Remplacer :
```
- 3 : الشعب العربي الفلسطيني يقرّر مصيره بعد تحرير وطنه ؛
```
par :
```
- 3 : الشعب العربي الفلسطيني صاحب الحقّ الشرعي في وطنه، ويقرّر مصيره بعد تحريره وفق مشيئته ؛
```

(j) `cours.md`, notion 7, « حرب 1967 ». Remplacer :
```
معارك منها الكرامة (21 مارس 1968).
```
par :
```
معارك منها الكرامة (21 مارس 1968). لكنّ اتّساع الكفاح المسلّح وردود الفعل الإسرائيلية أزعجت بعض الدول العربية المجاورة، **فاندلعت** أحداث سبتمبر 1970 بالأردن.
```

(k) `cours.md`, notion 7, tableau, ligne 1970. Remplacer :
```
صدام مع الجيش الأردني وانسحاب إلى سوريا وجنوب لبنان
```
par :
```
هجوم الجيش الأردني على القوات الفلسطينية وانسحابها إلى سوريا وجنوب لبنان
```

(l) `cours.md`, notion 7, « الرباط ». Remplacer :
```
«الممثّل الشرعي الوحيد»، تساندها
```
par :
```
«الممثّل الشرعي الوحيد»، على أيّ أرض فلسطينية يتمّ تحريرها، تساندها
```

(m) `cours.md`, notion 8, « أوسلو ». Remplacer :
```
وأنشأت أوسلو 2 إدارات اقتصادية.
```
par :
```
وسمحت أوسلو 2 بإنشاء إدارات اقتصادية.
```

(n) `cours.md`, notion 8, « الحدود ». Remplacer :
```
بحقّ الفلسطينيين في دولة إلى جانب إسرائيل.
```
par :
```
بحقّ الفلسطينيين في دولة إلى جانب إسرائيل. ويختم الكتاب بأنّ القضية ظلّت «معضلة الشّرق الأوسط».
```

**m7 — deux définitions à préciser.**

(a) `cours.md`, notion 4, définition. Remplacer :
```
**الانتفاضة** هبّة شعبية على وضع قائم (صياغة منّا).
```
par :
```
**الانتفاضة** هبّة شعبية واسعة ضدّ سلطة قائمة (صياغة منّا) ؛ وفي الدرس خاصّة انتفاضتا 1987 و2000.
```

(b) `cours.md`, notion 7, définition. Remplacer :
```
**الشرعية الدولية** ما تقرّه قرارات الأمم المتحدة (صياغة منّا).
```
par :
```
**الشرعية الدولية** هي التي «تجسّدها قرارات الأمم المتحدّة منذ عام 1947» حسب إعلان قيام دولة فلسطين (ص 245).
```

**m8 — le `::: verifie` de la notion 7 a sa réponse dans le `::: piege` juste au-dessus.**

`cours.md`, notion 7, `::: verifie`. Remplacer :
```
لماذا نصف مكاسب 1974 بأنّها سياسية لا ترابية ؟

---

لأنّها اعتراف بالمنظمة ممثّلا وملاحظا وتأكيد للحقوق، دون استرجاع أيّ أرض.
```
par :
```
لماذا غادرت المقاومة الأردن سنة 1970، ثم لبنان سنة 1982 ؟

---

من الأردن بعد المواجهة مع الجيش الأردني، ومن لبنان بعد الغزو الإسرائيلي ؛ وفي المرّة الثانية ابتعدت القيادة عن ساحة الصراع (تونس).
```

**m9 — le résumé oublie la paix égypto-israélienne.**

`resume.md`, 7ᵉ puce. Remplacer :
```
الرباط والقرار 3236 (1974)، غزو لبنان (جوان 1982).
```
par :
```
الرباط والقرار 3236 (1974)، الصلح المصري الإسرائيلي (26 مارس 1979)، غزو لبنان (جوان 1982).
```

**m10 — l'explication laisse croire que la 3236 ignore le droit au retour**, alors que le manuel n'en donne qu'un extrait.
- 01-pratique.json Q6, explication :
```
العبارة تصف حقّ الشعب في تقرير مصيره بنفسه. أمّا العودة فحقّ آخر، تؤكّده مثلا قمّة الرباط (1974)، والمقتطف لا يذكر الثروات ولا عضوية مجلس الأمن.
```

**m11 — le distracteur 181 n'est pas expliqué.**
- quiz.json Q3, explication :
```
هذه المادة الأولى من صكّ الانتداب الصادر عن جمعية الأمم (24 جويلية 1922). وعد بلفور تصريح حكومة لا يضبط سلطة إدارة، وسايكس بيكو اتفاق سرّي سابق للانتداب، والقرار 181 (1947) ينشئ دولتين بعد انتهاء الانتداب.
```

**m12 — clé la plus longue sans raison.**
- 01-pratique.json Q4, option b :
```
حكم دولي بإشراف الأمم المتحدة
```

**m13 — deux distracteurs s'éliminent par leurs seules dates (règle 16).**
- 04-defi.json Q4, option c :
```
كيف أثّر الصلح المصري الإسرائيلي في المقاومة بلبنان بين 1979 و1982؟
```
- 04-defi.json Q4, option d :
```
ما مضمون اتفاقية أوسلو وما القضايا التي أجّلتها سنة 1993؟
```
- 04-defi.json Q4, explication :
```
الإشكالية تشمل الفترة كلّها والتحوّل وأسبابه. أمّا تأسيس فتح، وأثر الصلح المصري الإسرائيلي، ومضمون أوسلو، فكلّ منها جزء من الموضوع.
```

**m14 — un distracteur hors période (règle 16).**
- 02-boss.json Q6, option d :
```
مؤتمر بازل، ثم تأسيس المنظمة الصهيونية العالمية
```
- 02-boss.json Q6, explication :
```
الموضوع يسأل عن السند الخارجي للمشروع في فترته : بريطانيا حتى 1939، ثم الولايات المتحدة. بازل والمنظمة العالمية تنظيم داخلي للحركة سابق لسنة 1917، والتخطيطان الآخران عن المقاومة.
```

**m15 — les deux remises en ordre ont la même réponse (d, b, e, a, c).** 03-revision Q1 : mêmes textes, nouvel affichage.
- a : نشر الكتاب الأبيض الثالث
- b : إعلان دافيد بن غوريون قيام دولة إسرائيل
- c : رسالة بلفور إلى اللورد روتشيلد
- d : تأييد الكونغرس الأمريكي إنشاء وطن قومي وفتح أبواب الهجرة
- e : الاتفاقية السرّية لاقتسام المقاطعات العربية العثمانية

Clé : `{"order": ["e", "c", "a", "d", "b"]}`
