# Audit — 24-tarkibat-majal-alami (G06, manuel 206422P01 p. 72-80 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 7 MAJOR, 6 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de voir clés, explications et cours.
Pages lues à l'image : tome 1, p. 56 et 72 à 80 ; tome 2, p. 271 et 313 à 317. Carte p. 72 agrandie en cinq vues. Aucun chiffre faux dans la fiche.
Chapitre livré : `content:check`, `qa:strict`, `figures:check` et `content:tranche` sans erreur (relancés). `controle.py` : clé la plus longue 2/24 (8 %), la plus courte 3/24 (12 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 1/23 (4 %), la plus courte 1/23 (4 %) ; 9 notions de 43 à 59 lignes ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict` et le patron de leçon sans erreur ; cours et tableaux rendus à 390 px, rien ne déborde. Après application : `prettier` sur les JSON.

Réponses à l'aveugle : quiz 1b ; 2 l1-r3 l2-r4 l3-r2 l4-r1 ; 3a ; 4 a, c, e ; 5 c-d-a-b ; 6d. Pratique 1b 2c ; 3 b-d-a-c ; 4 l1-r4 l2-r3 l3-r2 l4-r1 ; 5d 6a. Boss 1b 2c 3d 4a 5b 6c. Révision 1d ; 2 l1-r3 l2-r4 l3-r1 l4-r2 ; 3a 4b 5c 6d. Défi 1b 2c 3d 4a 5b 6c.

## Les vérifications demandées

- **Critères PMA** : B1. Le manuel ne les dit pas cumulatifs, et la p. 271 contredit cette lecture ; question remplacée.
- **Chiffres, années, unités** : conformes à l'image. Définitions : m2.
- **Calculs refaits, justes** : 14.5 × 50 × 365 = 264.6 milliards, donc la valeur de **toutes** les ventes, non un excédent (bien dit) ; 277 / 615 = 45 % ; 277 + 327 + 11 = 615 ; 3.7 / 6.2 = 0.60 ; 14 % ≈ 1/7 ; 4600 milliards / 36575 = 126 millions d'habitants. Nouvelles questions : 500 millions / 5 milliards = 10 %, / 100 milliards = 0.5 % ; 615 / 3 = 205 ; 338 / 615 = 55 % (Union européenne et Japon).
- **Discordances** : bien dites avec les deux valeurs : 3/4 contre 63 %, 55.3 % contre 40 %, 33 et 34 PMA, 2856 et 3107, Inde, Thaïlande. 93 % : bien écarté. Barres du doc 3 : bien signalées, figure tracée sur les nombres. À corriger : « 41/1 » (M1), PIB (M2), 1989 en question (M7).
- **Carte p. 72** : 7 classes, 6 symboles et la ligne sont fidèles dans le croquis ; carte cylindrique, nord en haut ; aucune frontière dessinée. Commentaire à préciser : m1.
- **Consignes** : p. 72 et p. 74 servies ; p. 77 : 1 incomplète (M3), 2 et 4 servies, 3 à compléter (m4).
- **Ton** : neutre, thèses attribuées, sauf révision Q6 (m5).
- **390 px** : 3 SVG et 5 tableaux rendus, lisibles, sans débordement. Figure 1 : m6.
- **Chapitres 19 à 23 et 25** : aucune question en double. Nord/Sud, triade, PMA, émergents et IDH : définitions compatibles. Le 25 classe aussi l'Allemagne et le Japon (défi Q3) et fait trier les groupes du Sud (pratique Q2), sous un angle de méthode ; il était en cours de modification pendant l'audit.

**À ajouter aux « Anomalies » de `parts/G06.md`** : doc 15, 639 et 3107 dits en parité de pouvoir d'achat, mais le doc 13 donne 3107 en « دولار » et la p. 271 des valeurs de 2008 en dollars simples (364 à 1087) du même ordre que 639 ; doc 13, moyenne du Sud (3107) très probablement calculée sur une autre base que les pays, l'Inde (3337) la dépassant avec un IDH inférieur ; doc 8, « 41/1 » peut être 1/14 inversé ; doc 3 et p. 78, 67 % du PIB mondial pour la triade (2009) contre 59 % pour tous les pays développés (2004-2005, p. 56) ; doc 6, 7803 dollars par habitant avec 6.2 % des habitants et 3.7 % du PIB supposeraient une moyenne mondiale de 13100 dollars, contre 7300 d'après les PMA (639 dollars en 2008, 11.5 % et 1 % en 2009) ; critères PMA, rien ne dit s'ils sont cumulatifs, et la p. 271 classe le Sénégal (1087) et le Tchad (770) parmi les PMA, avec un seuil de 900 dollars ; carte, Kenya et Soudan en jaune, « شرق إفريقيا » de la fiche est trop large ; glossaire p. 313, « عشرين بلدا » émergents mais 21 énumérés (9 + 4 + 6 + Russie + Afrique du Sud).

## BLOCKER

### B1 — PMA, critères « cumulatifs » (cours, notion 9, et défi Q6). Cherché dans toutes les leçons des deux tomes et le glossaire : le manuel ne dit nulle part que les trois critères sont exigés ensemble, et ses propres données démentent cette lecture. P. 271 (relue à l'image), le Sénégal (1087 dollars par habitant en 2008) et le Tchad (770) figurent parmi les PMA, au-dessus de 750 ; la même page donne un autre seuil, 900 dollars. « ونقرأ المقاييس على أنّها تُعتمد معا » est donc une règle inventée, et la clé du défi en dépend. La nouvelle Q6 applique la définition imprimée de la « هشاشة » (p. 77) à un cas neuf.

`cours.md` — remplacer :
```
 ؛ وقائمة المصطلحات (ص 313) تقول 33. وهي تعطف الصفات بالواو، ونقرأ المقاييس على أنّها تُعتمد معا.
```
par :
```
 ؛ وقائمة المصطلحات (ص 313) تقول 33. ولا يقول الكتاب إنّ المقاييس تُشترط كلّها معا : يذكر جدول بدرس الساحل الإفريقي (ص 271) السنغال بـ1087 دولارا للفرد وتشاد بـ770 سنة 2008 ضمن هذه البلدان، ويطبع عتبة أخرى للدخل، 900 دولار. فاذكر المقاييس الثلاثة وسنتها (2003)، ولا تحكم على بلد بمقياس واحد.
```

`exercices/04-defi.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : بلد افتراضي من الأقلّ تقدّما ضاعف قيمة صادراته في خمس سنوات بفضل ارتفاع سعر معدن يصدّره. أيّ معطى إضافي يثبت أنّ هشاشته الاقتصادية تراجعت؟
- option `a` : تجاوز ناتجه للفرد عتبة 750 دولارا بفضل عائدات المعدن — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `b` : ارتفعت حصّة المعدن من مجموع صادراته — `misconceptionTag` : `hist.causalite.cause-consequence-inversees`
- option `c` (clé) : توسّعت صناعاته التحويلية وتنوّعت صادراته
- option `d` : نال قروضا وأفضليات تجارية جديدة من الخارج — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- `explanation` : الهشاشة تتجلّى في ضعف تنوّع الأنشطة وتركّز الصادرات على منتجات قليلة : فالتنويع هو الذي يثبت تراجعها. وتجاوز عتبة الدخل مقياس آخر، وهو هنا ثمرة السعر نفسه. وارتفاع حصّة المعدن يزيد التركّز، والقروض والأفضليات تزيد التعلّق بالخارج.

## MAJOR

### M1 — doc 8 (p. 75) : le cours dit la valeur de 1975 « ملتبسة » sans la donner (règles 38 et 54). Le manuel imprime « 41/1 », peut-être 1/14 inversé ; dans les deux lectures l'écart se réduit à 6 (règle 74).

`cours.md` — remplacer :
```
حتّى صار الدخل الفردي 1 إلى 6 سنة 2000 (رقم 1975 مطبوع بصيغة ملتبسة فلا تعتمده).
```
par :
```
حتّى صار الدخل الفردي في المتقدّمة 6 مرّات مثيله بآسيا الشرقية سنة 2000. أمّا نسبة 1975 فمطبوعة «41/1» : قد تعني 41 مرّة، وقد تكون 14 مرّة كُتبت معكوسة. وفي القراءتين تقلّص الفارق إلى 6 ؛ فاذكر الاتّجاه ونسبة 2000 فقط.
```

### M2 — PIB : le cours oppose bien 75 % à 63 % pour la valeur ajoutée industrielle, mais tait la même discordance, au même document (p. 56), pour le PIB : 59 % pour **tous** les pays développés (2004-2005), 67 % ici pour la seule triade (2009). La valeur discutée est pourtant dans le `::: retenir` et le résumé (règle 64). 13.5 % n'était pas dans le résumé.

`cours.md` — remplacer :
```
63% لكلّ البلدان المتقدّمة (2004-2005) : فلا تعتمد رقم النصّ.
```
par :
```
63% لكلّ البلدان المتقدّمة (2004-2005) : فلا تعتمد رقم النصّ. والناتج نفسه فيه تباعد : 67% للثالوث وحده هنا (2009)، و59% لكلّ البلدان المتقدّمة هناك (2004-2005). والثابت في الحالتين أنّ حصّة الثالوث من الناتج تفوق كثيرا حصّته من السكّان (13.5%).
```

`cours.md` — remplacer :
```
الثالوث (2009) : قرابة ثلثي الناتج، 95% من احتياطي الصرف، 86% من البراءات، 81% من رصيد الاستثمار الصادر، رغم وزن ديمغرافي متواضع.
```
par :
```
الثالوث (2009) : 95% من احتياطي الصرف، 86% من البراءات، 81% من رصيد الاستثمار الصادر، وحصّة من الناتج تفوق كثيرا حصّته من السكّان (13.5%).
```

`resume.md` — remplacer :
```
- **الثالوث (2009) :** قرابة ثلثي الناتج العالمي، 95% من احتياطي الصرف، 86% من البراءات، 81% من رصيد الاستثمار المباشر الصادر.
```
par :
```
- **الثالوث (2009) :** 13.5% من سكّان العالم، لكن 95% من احتياطي الصرف، 86% من البراءات، 81% من رصيد الاستثمار المباشر الصادر.
```

### M3 — consigne 1 de la p. 77 (« أبرز مظاهر عدم تجانسها ») : une seule ligne de rubriques, sans aucune preuve (règles 25 et 37), et la thèse de Nicolas, que l'entrée de leçon demande de vérifier, n'est jamais reprise.

`cours.md` — remplacer :
```
**مظاهر عدم تجانس الجنوب :** في الديناميّة الاقتصادية، ومستوى الدخل والتنمية البشرية، والتخصّص والإسهام في العولمة.

**أصناف الجنوب الأربعة** (تعليمة الكتاب) : صناعية جديدة، ونفطية، ونامية ذات مؤشّر متوسّط، وأقلّ تقدّما.
```
par :
```
**أصناف الجنوب أربعة** (تعليمة الكتاب) : صناعية جديدة، ونفطية، ونامية ذات مؤشّر متوسّط، وأقلّ تقدّما. و**مظاهر عدم تجانسها** تؤيّد قول فرنسواز نيكولا في المدخل :

- **الديناميّة الاقتصادية :** آسيا الشرقية تقترب من البلدان المتقدّمة، وإفريقيا جنوب الصحراء تبتعد عنها.
- **التنمية البشرية :** مؤشّر 0.775 بالأرجنتين و0.386 بالبلدان الأقلّ تقدّما (تقرير 2010).
- **التخصّص :** مصنوعات بالصناعية الجديدة، ومحروقات بالنفطية، ومنتجات أوّلية غالبا بالأقلّ تقدّما.
- **الإسهام في العولمة :** 35% من الاستثمار المباشر الوارد على الجنوب للصناعية الجديدة (2005)، ومساهمة ضعيفة للأقلّ تقدّما في التجارة.
```

### M4 — PIB par habitant : l'élève est invité à lire dans un même tableau la moyenne du Sud (3107) et les valeurs des pays. Le doc 13 donne 3107 en « دولار », le doc 15 le même 3107 en parité de pouvoir d'achat ; l'Inde (3337) dépasse la moyenne avec un IDH inférieur ; et 639, dit en parité, a l'ordre de grandeur des valeurs de 2008 en dollars simples de la p. 271 (364 à 1087). Les bases sont très probablement différentes : l'élève doit être prévenu.

`cours.md` — remplacer :
```
ولا يذكر الجدول فترة النموّ الاقتصادي.
```
par :
```
ولا يذكر الجدول فترة النموّ الاقتصادي.

**انتبه :** لا تقارن ناتج بلد بمعدّل الجنوب (3107). فالكتاب يقدّم هذا المعدّل بالدولار هنا، وبمعادل القدرة الشرائية في جدول الأقلّ تقدّما (ص 77)، والهند نفسها تفوقه (3337) رغم مؤشّر دون معدّل الجنوب : يبدو أنّ القيم لم تُحسب بالطريقة نفسها. قارن البلدان فيما بينها، أو قارن المؤشّر.
```

`cours.md` — remplacer :
```
**معادل القدرة الشرائية** (شرح منّا) : تحويل الدخل بما يراعي اختلاف الأسعار بين البلدان.
```
par :
```
**معادل القدرة الشرائية** (شرح منّا) : تحويل الدخل بما يراعي اختلاف الأسعار بين البلدان. هكذا يصف الجدول قيمتي الناتج، لكنّ 639 دولارا قريبة من قيم سنة 2008 المطبوعة بالدولار فقط لبلدان الساحل (ص 271 : من 364 إلى 1087). فقارن القيمتين بينهما، ولا تقارنهما بجدول آخر.
```

### M5 — quatre questions qui refont le cours. Quiz Q3 est l'exemple résolu « ماذا تبيّن وثيقة الأطلنطي » (même document, même conclusion, même piège) ; boss Q3 l'exemple résolu de la notion 6 (14 % du monde, 37 % du Sud, bases différentes) et sa clé est la plus longue ; boss Q6 le `::: verifie` de la notion 9 ; boss Q4 a pour clé une phrase du cours et des distracteurs sans rapport avec les emplois réels cités par le doc 12. Au boss, ce sont des rappels classés d3 (règles 7, 9, 55).

`quiz.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يحتفظ بنك مركزي لبلد افتراضي بدولارات ويوروات وسندات أجنبية. كيف نسمّي هذا الرصيد؟
- option `a` (clé) : احتياطي صرف
- option `b` : استثمار مباشر صادر — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `c` : قيمة مضافة — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- option `d` : فائض ميزان تجاري — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- `explanation` : احتياطي الصرف هو رصيد البنك المركزي من العملات الصعبة، أوراقا نقدية وسندات. أمّا الاستثمار المباشر فتقوم به الشركات بالخارج، والفائض التجاري فارق بين الصادرات والواردات، والقيمة المضافة تخصّ الإنتاج.

`exercices/02-boss.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : سنة 2004 حقّقت البلدان النفطية 46.5% من إنتاج النفط في العالم و4.6% من الصادرات العالمية للسلع. ماذا نستنتج؟
- option `a` : 46.5% من صادرات هذه البلدان نفط والباقي سلع أخرى — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- option `b` : النفط يمثّل قرابة نصف صادرات السلع في العالم — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- option `c` : هذه البلدان تصدّر عُشر ما تنتجه من النفط — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `d` (clé) : ثقلها كبير في النفط ومحدود في مجمل تجارة السلع
- `explanation` : لكلّ نسبة قاعدتها : الأولى من إنتاج النفط العالمي، والثانية من صادرات العالم من كلّ السلع. فمكانة هذه البلدان قائمة على مادّة واحدة. ولا تقول النسبتان شيئا عن تركيبة صادراتها، ولا تصحّ قسمة إحداهما على الأخرى.

`exercices/02-boss.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : دولة خليجية افتراضية تريد أن تستجيب مباشرة لنقد المحلّلين في وثيقة 2005. أيّ سياسة تختار؟
- option `a` (clé) : إنشاء صناعات تصدّر منتجات غير نفطية
- option `b` : تنمية الاحتياطي النقدي للبنك المركزي — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- option `c` : رفع طاقة إنتاج النفط الخام وتصديره — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- option `d` : التعجيل بتسديد الدين العامّ للدولة — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- `explanation` : نقدهم أنّ العائدات لم توظّف في قطاعات لا يرتبط مصيرها بالنفط. وتسديد الدين وتنمية الاحتياطي استعمالان تذكرهما الوثيقة، لكنّهما لا ينشئان نشاطا بديلا، ورفع إنتاج النفط يزيد الارتباط به.

`exercices/02-boss.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : بلدان افتراضيان ينال كلّ منهما مساعدة بـ500 مليون دولار. ناتج الأوّل 5 مليارات دولار، وناتج الثاني 100 مليار. أيّ قراءة سليمة؟
- option `a` : المساعدة المقدّمة إلى الأوّل أكبر قيمة — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- option `b` : الثاني أشدّ تبعية للمساعدة لأنّ اقتصاده أكبر — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` (clé) : المساعدة أثقل وزنا في اقتصاد الأوّل
- option `d` : للمساعدة الوزن نفسه في الاقتصادين لتساوي المبلغين — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- `explanation` : المبلغان متساويان، لكنّه 10% من ناتج الأوّل و0.5% من ناتج الثاني : فالأوّل أشدّ ارتباطا بالمساعدة. وارتفاع النسبة لا يعني مبلغا أكبر، وتساوي المبلغين لا يعني تساوي الوزن.

### M6 — défi. Q1 : le plan est donné mot pour mot par « في الامتحان » en fin de cours. Q2 : la clé est le titre du paragraphe « تباين المسارات ». Q3 : c'est le `::: piege` de la notion 5. Q5 : les trois autres couples parlent du Nord, on répond sans lire ; et deux instantanés ne prouvent pas que la mondialisation « عمّقت » l'écart (règles 9, 16, 55, 67).

`exercices/04-defi.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : موضوع مقال: «بلدان الجنوب في النظام-العالم: تمايز متزايد وتبعية مستمرّة». أيّ تخطيط يغطّيه دون نقص ولا خروج عنه؟
- option `a` : تفاوت مستويات التنمية بين أصناف الجنوب، ثم اختلاف تخصّصاتها — `misconceptionTag` : `hist.methode.plan-hors-sujet`
- option `b` (clé) : تمايز أصناف الجنوب، ثم ما يربطها بأسواق الشمال وتمويله
- option `c` : تبعية النفطية لسوق النفط، ثم تبعية الأقلّ تقدّما للتمويل الخارجي — `misconceptionTag` : `hist.methode.plan-hors-sujet`
- option `d` : تمايز أصناف الجنوب، ثم تفاوت النفوذ بين أقطاب الثالوث — `misconceptionTag` : `hist.methode.plan-hors-sujet`
- `explanation` : للموضوع طرفان : التمايز والتبعية. تخطيط مستويات التنمية والتخصّصات يعالج التمايز وحده، وتخطيط النفطية والأقلّ تقدّما يعالج التبعية وحدها، وقسم الثالوث يخرج من الجنوب.

`exercices/04-defi.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : دوروسي (2005): كان دخل الفرد ببلدان منظمة التعاون المتقدّمة 6 مرّات مثيله بإفريقيا جنوب الصحراء سنة 1975، ثم 14 مرّة سنة 2000. استنتج تلميذ: «انخفض دخل الفرد بإفريقيا». ما النقد السليم؟
- option `a` : الفارق تقلّص، فدخل الفرد بإفريقيا ارتفع أسرع — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `b` : النسبة تخصّ حجم السكّان لا دخل الفرد — `misconceptionTag` : `hist.document.hors-document`
- option `c` (clé) : اتّساع الفارق لا يكفي لإثبات انخفاض الدخل
- option `d` : النسبة لا تصحّ لأنّ آسيا الشرقية قلّصت فارقها في الفترة نفسها — `misconceptionTag` : `hist.notions.generalisation-abusive`
- `explanation` : الانتقال من 6 إلى 14 يثبت اتّساع الفارق النسبي فقط : يحدث ذلك إذا انخفض الدخل بإفريقيا، ويحدث أيضا إذا ارتفع أبطأ من دخل المتقدّمة. ومسار آسيا الشرقية المختلف لا يلغي هذه النسبة، بل يبيّن تباين الجنوب.

`exercices/04-defi.json` Q3 — remplacer l'objet entier par (type `multi`) :
```json
{
  "type": "multi",
  "prompt": "أطروحة: «الانتماء إلى الشمال لا يضمن نفوذا سياسيا عالميا». اختر كلّ معطى يدعمها.",
  "options": [
    {
      "id": "a",
      "text": "اليابان ليست طرفا فاعلا في مجلس الأمن رغم 11% من ناتج العالم (2004)"
    },
    {
      "id": "b",
      "text": "للولايات المتحدة نفوذ اقتصادي بأمريكا اللاتينية وإشعاع ثقافي"
    },
    {
      "id": "c",
      "text": "ألمانيا قوّة اقتصادية عالمية كبرى محدودة الدور سياسيا"
    },
    {
      "id": "d",
      "text": "البرازيل تطالب بتعديل تركيبة مجلس الأمن"
    },
    {
      "id": "e",
      "text": "تقلّص نفوذ بلدان من الشمال نتيجة الانتقال الاقتصادي"
    },
    {
      "id": "f",
      "text": "الهند قوّة إقليمية على خريطة الكتاب"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "c",
      "e"
    ]
  },
  "explanation": "اليابان وألمانيا وبلدان الانتقال من الشمال، ونفوذها السياسي محدود أو تقلّص. أمّا نفوذ الولايات المتحدة فيسير في الاتّجاه المعاكس للأطروحة، والبرازيل والهند من الجنوب فلا تصلحان دليلا على الشمال.",
  "difficulty": 3
}
```

`exercices/04-defi.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : أيّ زوج من المعطيات يدعم أطروحة: «لم يعد الجنوب مجموعة متجانسة»؟
- option `b` (clé) : للصناعية الجديدة 61% من رصيد استثمار الجنوب (2005)، وللأقلّ تقدّما 1% من ناتج العالم (2009)
- option `c` : معدّل الجنوب سنة 2008: مؤشّر تنمية بشرية 0.589، وأمل حياة عند الميلاد 67 سنة — `misconceptionTag` : `hist.notions.generalisation-abusive`
- `explanation` : يلزم معطيان عن صنفين مختلفين من الجنوب : ثقل كبير للصناعية الجديدة، وحصّة ضئيلة للأقلّ تقدّما. أمّا معدّل الجنوب فيجمع كلّ البلدان في رقم واحد ويخفي الفوارق بينها. والزوجان الباقيان يخصّان بلدان الشمال.

### M7 — quiz Q5 : l'étape « انهيار الروبل » est celle que le manuel date de 1989 [sic]. Qui suit la date imprimée la place en premier : pas de question sur un élément discordant (règle 38). Remplacée par une étape datée de 2004.

`quiz.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` : بداية تثبيت أسس اقتصاد السوق
- option `b` : تجاوز الاستثمار الأجنبي المباشر 40 مليار دولار
- option `c` : انهيار النظام المالي إثر العدول عن التخطيط
- option `d` : نيل ثقة المستثمرين الأجانب
- `answerKey` : `{"order": ["c", "a", "d", "b"]}`
- `explanation` : بدأ الأمر بالعدول عن التخطيط وما تلاه من انهيار، ثم انطلق تثبيت أسس السوق مع نهاية التسعينات، وجاءت ثقة المستثمرين بداية من 2003، وتجاوز الاستثمار المباشر 40 مليار دولار سنة 2004 بعد 11 مليارا سنة 2000.

## MINOR

### m1 — carte p. 72, relue agrandie : le Kenya et le Soudan sont jaunes, « شرق إفريقيا » est donc trop large ; Suisse, Taïwan, Gabon et Angola omis ; tracé de la ligne incomplet (Atlantique, nord de la Turquie, de l'Iran et de la Mongolie). L'Inde « إقليمية » ne vaut que pour la carte (le texte p. 80 la rapproche de la Chine) : l'attribuer dans le `::: retenir` et le résumé.

`cours.md` — remplacer :
```
ومن «الأقلّ تقدّما» الساحل وشرق إفريقيا ومدغشقر واليمن وأفغانستان والبنغلادش
```
par :
```
ومن «الأقلّ تقدّما» جلّ بلدان الساحل، وبلدان من شرق إفريقيا مثل إثيوبيا والصومال وتنزانيا (أمّا كينيا والسودان فبلون «المؤشّر المتوسّط»)، ومدغشقر واليمن وأفغانستان والبنغلادش
```

`cours.md` — remplacer :
```
كندا وأستراليا وزيلندا الجديدة والنرويج ؛
```
par :
```
كندا وأستراليا وزيلندا الجديدة والنرويج وسويسرا ؛
```

`cours.md` — remplacer :
```
وكوريا الجنوبية وأندونيسيا وماليزيا والفيليبين ؛ ومن «النفطية» الجزائر وليبيا ونيجيريا وفنزويلا وبلدان
```
par :
```
وكوريا الجنوبية وتايوان وأندونيسيا وماليزيا والفيليبين ؛ ومن «النفطية» الجزائر وليبيا ونيجيريا والغابون وأنغولا وفنزويلا وبلدان
```

`cours.md` — remplacer :
```
بين الولايات المتحدة والمكسيك، ثم عبر البحر المتوسّط، ثم جنوب روسيا وآسيا الوسطى وشمال الصين ؛
```
par :
```
بين الولايات المتحدة والمكسيك، ثم عبر المحيط الأطلنطي والبحر المتوسّط، ثم شمال تركيا وإيران، ثم جنوب آسيا الوسطى وروسيا وشمال منغوليا والصين ؛
```

`cours.md` — remplacer :
```
::: retenir
عظمى (الولايات المتحدة)،
```
par :
```
::: retenir
حسب خريطة الكتاب : عظمى (الولايات المتحدة)،
```

`resume.md` — remplacer :
```
- **خريطة القوى :** عظمى
```
par :
```
- **أصناف القوى (حسب الخريطة) :** عظمى
```

### m2 — définitions : le manuel en donne une pour القيمة المضافة (p. 56), رصيد الاستثمار (p. 32), التضخّم المالي (p. 314) et فكّ التقنين (p. 315), remplacées par « شرح منّا » ou absentes (règles 68 et 83) ; حوضرة, distracteur et explication de la pratique Q2, n'est pas enseignée. Doc 9 : « بالخارج » est ajouté au titre de colonne du manuel.

`cours.md` — remplacer :
```
ولها وظائف تقريرية وإشعاع عالمي.
```
par :
```
ولها وظائف تقريرية وإشعاع عالمي. و**الحوضرة** (ص 314) : عملية تركّز هذه الوظائف بالحواضر.
```

`cours.md` — remplacer :
```
**القيمة المضافة** (شرح منّا) : قيمة المنتَج بعد طرح ما استُعمل لإنتاجه. **رصيد الاستثمار المباشر الصادر** (شرح منّا) : مجموع ما تملكه شركات بلد من استثمارات أنشأتها أو اشترتها بالخارج.
```
par :
```
**القيمة المضافة** (ص 56) : قيمة المواد والخدمات المنتَجة بعد طرح قيمة المواد والخدمات الوسيطة التي استُعملت لإنتاجها. **رصيد الاستثمار المباشر** (درس الأدفاق المالية، ص 32) : القيمة التراكمية للاستثمارات المباشرة في تاريخ معيّن ؛ والصادر منه ما يملكه البلد بالخارج.
```

`cours.md` — remplacer :
```
**الخوصصة** (شرح منّا) : بيع مؤسّسات عمومية للخواصّ.
```
par :
```
**الخوصصة** (شرح منّا) : بيع مؤسّسات عمومية للخواصّ. **التضخّم المالي** (ص 314) : ارتفاع الأسعار ببلد وانخفاض قيمة عملته بالنسبة إلى غيرها. **فكّ التقنين** (ص 315) : تخفيف أو إزالة الضوابط القانونية والاحتكار العمومي في نشاط ما، فتنفتح السوق للمنافسة.
```

`cours.md` — remplacer :
```
| من رصيد استثمار الجنوب بالخارج | 61% |
```
par :
```
| من رصيد الاستثمار المباشر لبلدان الجنوب | 61% |
```

### m3 — « اندماج » du Canada : le manuel dit « ارتباط » ; اليابان tantôt masculin, tantôt féminin dans la même notion.

`cours.md` — remplacer :
```
واندماج مع الولايات المتحدة)
```
par :
```
وارتباط بالولايات المتحدة ضمن منطقة التبادل الحرّ)
```

`cours.md` — remplacer :
```
أمّا نفوذها الجغراسياسي فضعيف «إذ أنّه لا يملك
```
par :
```
أمّا نفوذ اليابان الجغراسياسي فضعيف «إذ أنّه لا يملك
```

`cours.md` — remplacer :
```
وآسيا 45% من مبادلاته وثلثا فائضه التجاري.
```
par :
```
وآسيا 45% من مبادلات اليابان وثلثا فائضها التجاري.
```

`cours.md` — remplacer :
```
لأنّه لا يملك مقوّمات القوّة العسكرية وليس أحد الأطراف الفاعلة في مجلس الأمن.
```
par :
```
لأنّ اليابان لا تملك مقوّمات القوّة العسكرية وليست أحد الأطراف الفاعلة في مجلس الأمن.
```

### m4 — notion 7 : le « لأنّ » du pas 2 n'explique pas le pas ; le piège gagne à citer le glossaire (p. 317). Doc 14 : échanges, communautés installées et questions soulevées par le sommet omis (consigne 3, p. 77).

`cours.md` — remplacer :
```
2. أنظر في مصدر الدخل : النفط ركيزة أساسية، **لأنّ** سعره يتقلّب فتتقلّب معه الموارد.
```
par :
```
2. أنظر في مصدر الدخل : النفط ركيزة أساسية، وهذا موطن ضعف **لأنّ** تقلّبات السوق النفطية تجعل الموارد تتقلّب معها.
```

`cours.md` — remplacer :
```
ارتفاع الناتج للفرد أو العائدات ليس هو التنمية : الكتاب يميّز بين توفّر المال وطريقة توظيفه.
```
par :
```
ارتفاع الناتج للفرد أو العائدات ليس هو التنمية : تقول قائمة المصطلحات (ص 317) إنّ النموّ الاقتصادي السريع والمنتظم شرط من شروط التنمية «لكنّه ليس الشرط الوحيد».
```

`cours.md` — remplacer :
```
وتضاعف استثمارات الصين بإفريقيا عشر مرّات.
```
par :
```
وتضاعف استثمارات الصين بإفريقيا عشر مرّات، ونموّ المبادلات، واستقرار جاليات صينية بالقارّة، ويقول إنّ القمّة تطرح تساؤلات حول أهداف الصين وطرقها.
```

### m5 — questions : « اندماج » (pratique Q6) ; explication qui n'écarte aucun distracteur (révision Q1) ; distracteurs absurdes (révision Q4 d, Q5 d) ; révision Q6 a prête à la Chine d'« anciennes colonies », et l'explication ajoute « الأوروبية », absent du doc 14.

`exercices/01-pratique.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` (clé) : موارد طبيعية وبشرية، وارتباط بجارتها

`exercices/03-revision.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `explanation` : بعد تفكّك الاتحاد السوفياتي وتأخّر روسيا في تجاوز صعوبات الانتقال سعت الولايات المتحدة إلى الانفراد بالزعامة. أمّا توسّع الاتحاد الأوروبي فيربطه النصّ بقوّته الاقتصادية، وصعود الصين يذكره لبيان مكانتها هي.

`exercices/03-revision.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `d` : هي ثلث الجوائز، والثلثان للاتحاد الأوروبي واليابان — `misconceptionTag` : `hist.donnees.lecture-erronee`
- `explanation` : 277 من 615 أقلّ من النصف (نصف المجموع نحو 308) وأكثر من الثلث (205)، والاتحاد الأوروبي حاز 327. ومقارنتها باليابان وحدها لا تجعلها أغلبية.

`exercices/03-revision.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `d` : تغيير العملة والانضمام إلى الاتحاد الأوروبي — `misconceptionTag` : `hist.document.hors-document`
- `explanation` : تذكر الوثيقة تحرير الأسعار وعمليات الخوصصة. أمّا التخطيط فهو النظام الذي عدلت عنه روسيا، وهي من بلدان الانتقال غير الأعضاء في الاتحاد الأوروبي.

`exercices/03-revision.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` : رغبتها في نشر نمط استهلاكها بأنحاء القارّة — `misconceptionTag` : `hist.notions.notions-voisines-confondues`
- `explanation` : يربط الصحفي هذا الزحف باقتصاد ينمو بسرعة ويطلب الطاقة والأسواق. أمّا نشر نمط الاستهلاك فيذكره الكتاب للولايات المتحدة، ولا يحصر الصحفي الأمر في رأس المال.

### m6 — figure 1 : le texte des sept cases est collé en haut de la case (reste d'une seconde ligne supprimée).

`cours.md`, premier `<svg viewBox="0 0 340 232">` seulement : dans les `<text>` en `font-size="12"`, remplacer `y="84"` par `y="90"`, `y="124"` par `y="130"`, `y="164"` par `y="170"`, `y="204"` par `y="210"`. Rendu vérifié.

## Règles nouvelles

- Une règle de lecture ajoutée au manuel (« critères cumulatifs », « à partir de », « au moins un ») se confronte aux données des autres leçons avant d'être enseignée : un seul contre-exemple imprimé l'interdit, même sous « نقرأ ».
- Une moyenne de groupe et des valeurs de pays dans un même tableau : vérifier qu'elles ont la même base (dollar courant ou parité de pouvoir d'achat) avant toute comparaison ; sinon le dire à l'élève.
- Un graphique contredit sur une de ses valeurs par une autre leçon se compare en entier : toutes les grandeurs communes aux deux documents, pas seulement celle déjà signalée.
- Une question d'ordre ne contient aucune étape que le manuel date mal, même si le cours corrige la date.
- Un défi « quelle preuve pour cette thèse » : au moins un distracteur porte sur le bon ensemble de pays et échoue pour une autre raison (moyenne qui cache les écarts, mauvaise grandeur).
