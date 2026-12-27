# Audit — 28-wm-mawarid-bashariyya (G09, manuel 206422P01 p. 114-123 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 9 MAJOR, 2 MINOR.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant toute clé et avant d'ouvrir le chapitre ; 30 réponses sur 30 conformes. Une hésitation sans le cours : pratique Q3, capitaux ou entreprises (Européens ou Asiatiques), que le cours tranche.
Pages lues à l'image : tome 1, p. 46, 58, 79, 88, 114 à 123, 137, 139 et 142 ; tome 2, p. 286 et 313 à 317. La p. 56 (définition du PIB) n'a été lue que dans la fiche. Carte p. 118 agrandie à 300 dpi. Aucun chiffre du chapitre ne diffère de la page imprimée ; aucune erreur trouvée dans la fiche G09, sauf le départ de la flèche noire (voir anomalies).
Chapitre livré : `content:check`, `qa:strict`, `figures:check` et `tranche` sans erreur. `controle.py` : clé la plus longue 3/21 (14 %), la plus courte 2/21 (10 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 3/21 (14 %), la plus courte 2/21 (10 %) ; 9 notions de 47 à 60 lignes ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict` et le patron de leçon sans erreur ; cours rendu à 390 px, rien ne déborde. Après application : `prettier` sur les JSON.

## Les vérifications demandées

- **Formules dévalorisantes** (p. 122) : « الزنوج الأفارقة » et « قوّة عمل إضافية شبه مجانية » ne sont reprises nulle part. L'information reste donnée : « الأفارقة (وقد جُلبوا عبيدا) » et « لم تتحمّل البلاد نفقات تكوينهم ». Bon choix ; M6 ajoute le mot à employer.
- **Ton** : la vie séparée, les droits réclamés, la « فئة مهيمنة » et le comportement de natalité sont attribués au texte. Reste M6.
- **« أكبر سوق موحّدة »** : exact, p. 79, à propos de l'Union européenne. **« منها تكساس وكاليفورنيا »** : exact, p. 139, mais mal attribué (M5).
- **Discordances** : 28 et 26.6 millions, 10 et 19.6 millions, 2.62 et 2.63, chômage de 5.1 %, 7.7 et 7.1 tonnes, 286 millions en 2009 ou 2010 : bien dites et hors questions. À reprendre : 155, 101 % (M2) et 40 % (M3).
- **Calculs refaits, justes** : 20542 et 26573 milliers ; 77 fois ; 32.3 % ; origines à 100 ; parts à 100 (1970) et 101 (2010) ; 48 et 60.4 ; écarts 11.9, 1.3 et 4.1 ; +73 % et +11 % ; 11.5 % et 3.7 % ; +9.5 % de pauvres et 1.1 point ; 14 contre 6.
- **Statistiques** : l'avertissement d'ouverture suffit, aucune n'est présentée comme actuelle ; années à compléter (M4).
- **Consignes** p. 116, 119 et 120 : toutes servies ; une lecture à ajouter (m1).
- **390 px** : 4 SVG et 8 tableaux rendus, aucun débordement ; étiquettes de la carte à déplacer (M7).
- **Chapitres 19 à 27** : aucune question en double (énoncés comparés) ; définitions du حزام الشمس et des ماكيلادوراس conformes au 26 ; seuil de pauvreté à raccorder au 23 (M5). Fiches G10 et G11 : pas d'empiètement.

**À ajouter aux « Anomalies » de `parts/G09.md`** : doc 12, la flèche noire part de la limite Virginie / Virginie-Occidentale, à l'ouest de Washington, et non du cœur du Nord-Est ; Vermont et New Hampshire y sont en 10–25 % ; p. 121, « أكثر من 40 % » semble rapporter les arrivées (environ 1.05 million par an, doc 2) à la croissance de 2009 (2.63), alors que le doc 4 donne le solde (32 %) ; p. 122-123, mobilité de 14 %, urbanisation de 90 % et 17.5 millions d'étudiants sans année ; p. 123, revenu multiplié par six depuis 1975 sans dire si la hausse des prix est déduite ; p. 120, seuil de 22 000 dollars par an pour quatre personnes, sans rapport avec le seuil de deux dollars par jour de la p. 58 ; p. 122, « بوتقة احدة » pour « واحدة ».

## BLOCKER

Aucun.

## MAJOR

### M1 — pratique Q6, explication fausse. Elle dit que l'encadré p. 115 ne dit rien du nombre des immigrés légaux ; il en donne plus de 19.5 millions entre 1990 et 2010, et le cours le cite. L'option « أغلبهم من المكسيك » est en outre presque défendable, le cours disant que cette immigration a crû surtout depuis le Mexique.

`exercices/01-pratique.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `b` : عددهم بالبلاد يزداد أسرع ممّا بأوروبا — `misconceptionTag` : `hist.document.hors-document`
- `explanation` : 10 ملايين على الأقلّ تفوق 8. والمقارنة لا تذكر تطوّرا في الزمن ولا نسبا من السكّان. ويذكر الإطار نفسه أكثر من 19.5 مليون مهاجر شرعي، لكنّهم وافدون بين 1990 و2010 لا مقيمون في تاريخ واحد، فلا يصحّ القول إنّ الشرعيين أقلّ.

### M2 — discordances signalées, mais encore dans le retenir et le résumé (règle 64). (a) 155 millions d'actifs (p. 122, sans année) contre 145.14 en 2009 (p. 88). (b) Parts de 2010 (doc 8), dont le total imprimé fait 101 % ; dire aussi pourquoi la conclusion tient (règle 74).

`cours.md` — remplacer :
```
اذكر الرقم مع مصدره. ويأتي بالهجرة
```
par :
```
فلا تعتمد أحدهما وحده، واكتب : «155 مليونا حسب نصّ الدرس (دون ذكر السنة)، و145.14 مليونا سنة 2009 حسب درس القوّة الإنتاجية». قد يعود الفارق إلى تاريخ الرقم أو إلى طريقة العدّ، والكتاب لا يوضّح ذلك. ويأتي بالهجرة
```

`cours.md` — remplacer :
```
155 مليون نشيط (النصّ) ؛ 17.5 مليون طالب ؛ 14 من 20 جامعة أولى (2010) ؛ استقطاب أدمغة ومقاولون مهاجرون.
```
par :
```
وفرة بفضل البنية العمرية والهجرة ؛ 17.5 مليون طالب (دون ذكر السنة) ؛ 14 من 20 جامعة أولى (2010) ؛ استقطاب أدمغة ومقاولون مهاجرون.
```

`resume.md` — remplacer :
```
155 مليون نشيط (النصّ) ؛ 17.5 مليون طالب ؛
```
par :
```
وفيرة بفضل البنية العمرية والهجرة ؛ 17.5 مليون طالب (دون ذكر السنة) ؛
```

`cours.md` — remplacer :
```
مجموع 2010 المطبوع 101% لا 100 ؛ والاتّجاه واضح مع ذلك :
```
par :
```
مجموع 2010 المطبوع 101% لا 100، والكتاب لا يفسّر ذلك : اذكر حصّة كلّ مجموعة مع سنتها ولا تجمع الحصص. والاتّجاه يبقى صحيحا، ففارق نقطة واحدة لا يلغي تراجعا بـ19 نقطة عند البيض :
```

`cours.md` — remplacer :
```
2010 : بيض غير إسبان 63.7%، أصل إسباني 16.3%، سود 12.6%، آسيويون 4.8%. تنوّع نافع،
```
par :
```
بين 1970 و2010 تراجع وزن البيض من غير أصل إسباني، وارتفع وزن الأقلّيات، خاصّة ذوي الأصل الإسباني. تنوّع نافع،
```

`resume.md` — remplacer :
```
سنة 2010 بيض من غير أصل إسباني 63.7% وأصل إسباني 16.3% ؛ نافع
```
par :
```
بين 1970 و2010 تراجع وزن البيض من غير أصل إسباني وارتفع وزن الأقلّيات ؛ نافع
```

### M3 — « plus de 40 % » contre 32 % : les deux valeurs sont dites, sans leur contexte (règle 54). Le texte p. 121 parle de personnes amenées par l'immigration, plus d'un million par an, ce que le doc 2 confirme (10502 milliers en dix ans) ; 1.05 / 2.63 donne 40 %. Le doc 4 donne un solde, départs déduits. L'explication est de nous, donc formulée au conditionnel.

`cours.md` — remplacer :
```
حصّة الحاصل الهجري من نموّ 2009 نحو 32% فقط (0.85 من 2.63، حسابنا)، لا أكثر من 40% ؛ والنصّ لا يؤرّخ نسبته. ومجموع
```
par :
```
النصّ يقول «أكثر من 40%» دون ذكر السنة، والوثيقة 4 تعطي لسنة 2009 حصّة 32.3% (0.85 من 2.63، حسابنا). قد يعود الفارق إلى الأساس : يذكر النصّ أكثر من مليون نسمة **تأتي** بها الهجرة كلّ سنة، بينما **الحاصل** يطرح المغادرين. ومجموع
```

### M4 — chiffres sans année ou dont le périmètre n'est pas dit : 308 millions, 90 % d'urbanisation, 14 % de mobilité, 0.5 %, 36 milliards ; revenu multiplié par 6 depuis 1975, sans mention des prix, mis dans le retenir ; Royaume-Uni absent du doc 15 ; +23 % que le tableau des cartes ne porte pas, distinction interrogée en révision Q2 et jamais enseignée.

`cours.md` — remplacer :
```
- **الدخل :** 308 ملايين ساكن، ومعدّل دخل فردي سنوي مرتفع تضاعف 6 مرّات منذ 1975 ويفوق كثيرا مثيله بأقطار مثل ألمانيا والمملكة المتحدة وفرنسا، فيتحسّن مستوى العيش.
```
par :
```
- **الدخل :** 308 ملايين ساكن (308.7 سنة 2010 في الوثيقة 1)، ومعدّل دخل فردي سنوي مرتفع تضاعف حسب النصّ 6 مرّات منذ 1975 (لا يقول هل طُرح أثر ارتفاع الأسعار) ويفوق كثيرا مثيله بألمانيا والمملكة المتحدة وفرنسا (المملكة المتحدة غائبة عن جدول 2008)، فيتحسّن مستوى العيش.
```

`cours.md` — remplacer :
```
تفوق النسبة 90% في كاليفورنيا وكلّ ولايات الشمال الشرقي ؛
```
par :
```
تفوق النسبة 90% في كاليفورنيا وكلّ ولايات الشمال الشرقي (دون ذكر السنة) ؛
```

`cours.md` — remplacer :
```
نمت قيمتها أكثر من 23% بين 2005 و2006.
```
par :
```
نمت قيمتها أكثر من 23% بين 2005 و2006 (رقم النصّ ؛ أمّا جدول البطاقات فيحسب كلّ الشراءات بها، لا التجارة الإلكترونية وحدها).
```

`cours.md` — remplacer :
```
دخل عال (×6 منذ 1975)، قروض، إشهار، تجارة إلكترونية، تحضّر وضواح : سوق من 308 ملايين.
```
par :
```
دخل عال، قروض، إشهار، تجارة إلكترونية، تحضّر وضواح : سوق من 308.7 ملايين ساكن (2010).
```

`cours.md` — remplacer :
```
والنموّ الطبيعي لا يقلّ عن 0.5% سنويا.
```
par :
```
والنموّ الطبيعي لا يقلّ عن 0.5% سنويا (دون ذكر السنة).
```

`cours.md` — remplacer :
```
وتتصرّف هارفارد، أثرى الجامعات، في 36 مليار دولار من الأصول المالية على الأقلّ (20 مرّة
```
par :
```
وتتصرّف هارفارد، أثرى الجامعات حسب إطار بالكتاب، في 36 مليار دولار من الأصول المالية على الأقلّ (دون ذكر السنة ؛ 20 مرّة
```

`cours.md` — remplacer :
```
تحرّكية نحو 14% (ضعف الاتحاد الأوروبي) ؛
```
par :
```
تحرّكية نحو 14%، ضعف الاتحاد الأوروبي (دون ذكر السنة) ؛
```

`resume.md` — remplacer :
```
تحرّكية نحو 14% ؛
```
par :
```
تحرّكية نحو 14% (دون ذكر السنة) ؛
```

### M5 — définitions et sources. « ومنها تكساس وكاليفورنيا » est placé sous « مصطلحات الكتاب », alors que l'entrée p. 314 ne cite aucun État ; l'information est juste, elle vient de la carte p. 139. Indice de fécondité donné « شرح منّا », défini p. 286. « مجتمع الإعلام » en gras sans définition, défini p. 46. Seuil de pauvreté américain non distingué du seuil de deux dollars par jour (p. 58), que le chapitre 23 enseigne. « من أصل إسباني » jamais expliqué, et le tableau est dit suivre « تسمية الإحصاء الأمريكي », ce que la page n'affirme pas.

`cours.md` — remplacer :
```
والعبارة من مطلع السبعينات ؛ ومنها تكساس وكاليفورنيا.
```
par :
```
والعبارة من مطلع السبعينات. وتجعل خريطة درس المجال الأمريكي (ص 139) كاليفورنيا وتكساس أنشط أقاليمه.
```

`cours.md` — remplacer :
```
**مؤشّر الخصوبة** (شرح منّا) : متوسّط عدد الأطفال للمرأة الواحدة.
```
par :
```
**مؤشّر الخصوبة** (تعريف الكتاب، ص 286) : عدد الأطفال لكلّ امرأة في سنّ الإنجاب.
```

`cours.md` — remplacer :
```
يجسّد الانخراط في **مجتمع الإعلام** ؛
```
par :
```
يجسّد الانخراط في **مجتمع الإعلام** (تعريف الكتاب، ص 46 : مجتمع يمكن فيه لكلّ فرد إنتاج الإعلام والمعرفة والحصول عليها وتقاسمها وتوظيفها لتحسين عيشه) ؛
```

`cours.md` — remplacer :
```
- حدّ الفقر نحو 22 ألف دولار سنويا لأسرة من أربعة (يسمّيه الإطار «متوسط معدل الفقر»).
```
par :
```
- حدّ الفقر نحو 22 ألف دولار سنويا لأسرة من أربعة (يسمّيه الإطار «متوسط معدل الفقر»). هذا مقياس أمريكي، غير حدّ الدولارين في اليوم للفرد في درس التفاوت في التقدّم (ص 58) : لا تقارن نسبة محسوبة بأحدهما بنسبة محسوبة بالآخر.
```

`cours.md` — remplacer :
```
| المجموعة (تسمية الإحصاء الأمريكي) | 1970
```
par :
```
| المجموعة (تسمية الكتاب) | 1970
```

`cours.md` — remplacer :
```
تنمحي فيه الاختلافات الثقافية والدينية.
:::
```
par :
```
تنمحي فيه الاختلافات الثقافية والدينية. **من أصل إسباني** (شرح منّا) : من تنحدر أسرهم من بلدان ناطقة بالإسبانية، خاصّة بأمريكا اللاتينية.
:::
```

`chapter.json` — remplacer :
```
ومقارنات مع ص 79 و88 و137 و142 ؛ قائمة المصطلحات (206422P02، ص 313-317)
```
par :
```
ومقارنات مع ص 46 و56 و58 و79 و88 و137 و139 و142 ؛ والجزء الثاني 206422P02، ص 286 وقائمة المصطلحات ص 313-317
```

### M6 — sujet sensible. (a) Pratique Q2 propose le travail dans les champs de coton, donc l'esclavage, comme « avantage » de la diversité ; l'énoncé suppose aussi qu'une origine familiale suffit à connaître une langue. (b) Pratique Q3 et le cours donnent un rôle par groupe, sans dire qu'il est historique ; l'esclavage n'est dit que dans l'explication. (c) Boss Q2 : le distracteur d fait de la hausse du revenu la cause de la pauvreté d'un groupe, et l'option b compare des pauvres à tous les Blancs.

`cours.md` — remplacer :
```
**إسهام كلّ مجموعة (نصّ الكتاب)**، مضافا إلى السكّان الأصليين من الهنود الأمريكيين :
```
par :
```
**إسهام كلّ مجموعة (نصّ الكتاب)**، مضافا إلى السكّان الأصليين من الهنود الأمريكيين. هي أدوار في تاريخ تعمير البلاد، لا صفات لكلّ فرد من المجموعة ؛ واكتب «الأفارقة» أو «السود» كما في جدول الكتاب :
```

`exercices/01-pratique.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : شركة أمريكية تستعدّ لدخول سوق آسيوية، فتكلّف بها موظّفين تعلّموا في أسرهم لغات تلك البلدان. أيّ مزيّة للتنوّع العرقي توضّحها هذه الحالة؟
- option `b` : إبطاء تهرّم السكّان — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`

`exercices/01-pratique.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : صِل كلّ مجموعة بدورها في تعمير البلاد كما يذكره نصّ الكتاب.
- élément `l1` : المهاجرون البيض الأوائل
- élément `l2` : الأفارقة (جُلبوا عبيدا)

`exercices/02-boss.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `b` : فقراء الآسيويين أكثر عددا من فقراء البيض — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- option `d` : الفقر عند الآسيويين أقلّ لأنّ دخلهم أعلى — `misconceptionTag` : `hist.donnees.lecture-erronee`
- `explanation` : المتوسّط لا يبيّن توزيع الدخل داخل المجموعة : دخل الآسيويين أعلى، ونسبة الفقر عندهم أعلى قليلا (11.8% مقابل 11.2%). والنسبة لا تعطي عدد الفقراء، والمتوسّط لا يصف كلّ أسرة.

### M7 — carte p. 118. La flèche noire part de la limite Virginie / Virginie-Occidentale, à l'ouest de Washington, et finit en Alabama et au Nouveau-Mexique. Vermont et New Hampshire sont en 10–25 % : « أغلب الشمال الشرقي ». Légende des tailles de villes omise (règle 63). « -2.7 » s'affiche « 2.7- ». « بالحمر » est fautif. Sur la figure, la flèche rose barre « سان فرانسيسكو » et trois étiquettes se touchent. Boss Q5 : « دونها » compare trois classes d'États à quatre classes de villes.

`cours.md` — remplacer :
```
و0.5–10% (الشمال الشرقي وأوهايو
```
par :
```
و0.5–10% (أغلب الشمال الشرقي وأوهايو
```

`cours.md` — remplacer :
```
«السود» من الشمال الشرقي نحو الجنوب الشرقي والجنوب الغربي. وهي تسمّي
```
par :
```
«السود» من غرب واشنطن، عند الطرف الجنوبي للشمال الشرقي، نحو الجنوب الشرقي (ألاباما) والجنوب الغربي (نيومكسيكو). وهي تسمّي
```

`cours.md` — remplacer :
```
رسمنا مبسّط بلا حدود، والدوائر لا تبيّن حجم المدن.
```
par :
```
رسمنا مبسّط بلا حدود ولا أحجام. وفي خريطة الكتاب يتبع حجم الدائرة سكّان المدينة سنة 2004، من 1–2 إلى 9–20 مليونا ؛ وأكبر الدوائر نيويورك ولوس أنجلس وشيكاغو.
```

`cours.md` — remplacer :
```
من -2.7 إلى 2% كليفلاند وبيتسبورغ.
```
par :
```
من تراجع بـ2.7% إلى نموّ بـ2% كليفلاند وبيتسبورغ.
```

`cours.md` — remplacer :
```
النموّ الأسرع بالحمر، والركود
```
par :
```
النموّ الأسرع بالأحمر، والركود
```

`cours.md` — remplacer :
```
<text x="64" y="269" text-anchor="middle" font-size="11" fill="#0f172a">من -2.7 إلى 2</text>
```
par :
```
<text x="55" y="269" text-anchor="middle" font-size="11" fill="#0f172a">من ناقص 2.7 إلى 2</text>
```

`cours.md` — remplacer :
```
<text x="48" y="109" text-anchor="middle" font-size="11" fill="#0f172a">سان فرانسيسكو</text>
```
par :
```
<text x="50" y="142" text-anchor="middle" font-size="11" fill="#0f172a">سان فرانسيسكو</text>
```

`cours.md` — remplacer :
```
<text x="319" y="81" text-anchor="middle" font-size="11" fill="#0f172a">بسطن</text>
```
par :
```
<text x="318" y="76" text-anchor="middle" font-size="11" fill="#0f172a">بسطن</text>
```

`cours.md` — remplacer :
```
<text x="101" y="183" text-anchor="middle" font-size="11" fill="#0f172a">فونيكس</text>
```
par :
```
<text x="93" y="183" text-anchor="middle" font-size="11" fill="#0f172a">فونيكس</text>
```

`cours.md` — remplacer :
```
<text x="225" y="53" text-anchor="middle" font-size="11" fill="#1d4ed8">البحيرات الكبرى</text>
```
par :
```
<text x="213" y="53" text-anchor="middle" font-size="11" fill="#1d4ed8">البحيرات الكبرى</text>
```

`exercices/01-pratique.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : على خريطة المدن بين 1990 و2004، أيّ مدينتين من فئة الركود أو التراجع (من تراجع بـ2.7% إلى نموّ بـ2%)؟

`exercices/02-boss.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `b` (clé) : كاليفورنيا في ثاني فئات الولايات ولوس أنجلس في ثالث فئات المدن
- option `c` : أغلب ولايات الشمال الشرقي في أبطأ فئة من حيث نموّ سكّان الولايات — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`

### M8 — I-1 ب, `::: verifie` : « لماذا… لأنّ… استمرّ » explique le fait par lui-même ; le manuel constate et ne donne pas de cause (règles 4 et 97).

`cours.md` — remplacer :
```
لماذا لم يوقف نظام الحصص التنوّع ؟

---

لأنّ تدفّق الوافدين من آسيا وأمريكا اللاتينية استمرّ رغم الحصص والمقاييس الجديدة حسب النصّ.
```
par :
```
كيف يبيّن النصّ أنّ نظام الحصص لم يوقف تنوّع المصادر ؟

---

منذ منتصف القرن 20 تدفّق الوافدون من آسيا وأمريكا اللاتينية رغم الحصص والمقاييس الجديدة، فصاروا قرابة 80% من المهاجرين. والنصّ يعاين ذلك ولا يذكر سببه.
```

### M9 — révision Q2 : trois distracteurs s'éliminent sans savoir (le Japon, « البطاقات لا تُستعمل في أيّ شراء », une baisse que l'énoncé dément).

`exercices/03-revision.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` : الأوّل قيمة بالدولار والثاني نسبة نموّ — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` : الفترة واحدة لكنّ الأوّل يعدّ المشترين — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `d` : شراءات البطاقات زادت هي أيضا بـ23% — `misconceptionTag` : `hist.donnees.lecture-erronee`
- `explanation` : الأوّل نسبة نموّ قيمة التجارة الإلكترونية في سنة، والثاني قيمة كلّ الشراءات بالبطاقات سنتي 2000 و2008، وقد زادت بنحو 73%. فالظاهرة مختلفة والفترة مختلفة، ولا يعدّ أيّ منهما المشترين.

## MINOR

### m1 — cours : « 10502 آلاف » fautif ; doc 15 donné sans lecture alors que la consigne 1 p. 120 demande la comparaison ; figure des facteurs sans commentaire (règle 32).

`cours.md` — remplacer :
```
حتى 10502 آلاف في 2001–2010.
```
par :
```
حتى 10502 ألف في 2001–2010.
```

`cours.md` — remplacer :
```
لكنّ القيم **للفرد** كما تدلّ مقاديرها ؛
```
par :
```
لكنّ القيم **للفرد** كما تدلّ مقاديرها. وللولايات المتحدة أعلى ناتج للفرد وأدنى حصّة ادّخار في الجدول ؛
```

`cours.md` — remplacer :
```
::: exemple كيف أرتّب العوامل في فقرة ؟
```
par :
```
يقرأ الرسم من أعلى إلى أسفل : أربعة عوامل تغذّي السوق، ثم تدعم السوق الإنتاج وتزيد الاستيراد.

::: exemple كيف أرتّب العوامل في فقرة ؟
```

### m2 — explications : boss Q1, pourcentages à une décimale (règle 18) ; défi Q3, « جانب منها كُوّن قبل الهجرة » à appuyer sur le texte p. 122.

`exercices/02-boss.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `explanation` : 8.795 ملايين على 76.2 مليونا 11.5%، و10.502 على 282.2 مليونا 3.7%. العدد المطلق أكبر حديثا، لكنّ وزنه النسبي أصغر بكثير، وتساوي المدّتين لا يعني تساوي الثقل.

`exercices/04-defi.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `explanation` : الوافدون المؤهّلون وصلوا بمؤهّلاتهم، ويقول النصّ إنّ الهجرة توفّر عاملين لم تتحمّل البلاد نفقات تكوينهم. أمّا الدكاترة فنالوا شهادتهم داخل البلاد، وعدد الطلبة وأصول هارفارد يخصّان تكوينها هي.

## Règles nouvelles

- Une explication qui affirme « le document n'en dit rien » se vérifie sur le document entier, encadré compris.
- Un fait de contrainte (esclavage, travail forcé) n'est jamais proposé comme « avantage » ou « contribution », même en distracteur ; l'énoncé nomme la contrainte.
- Un rôle attribué à un groupe de population est daté et présenté comme historique ; une origine ne vaut jamais compétence.
- Deux pourcentages discordants sur les migrations : vérifier d'abord si l'un porte sur les arrivées et l'autre sur le solde.
- Un nombre négatif dans un texte ou une figure en arabe s'écrit en mots (« ناقص 2.7 », « تراجع بـ2.7% ») : le signe s'affiche du mauvais côté.
- Une précision ajoutée à une définition du glossaire porte sa propre page, hors de la mention « مصطلحات الكتاب ».
