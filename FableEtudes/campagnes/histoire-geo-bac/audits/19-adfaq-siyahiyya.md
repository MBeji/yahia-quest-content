# Audit — 19-adfaq-siyahiyya (G01, manuel 206422P01 p. 5-15 ; glossaire 206422P02 p. 314-315)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 13 MAJOR, 9 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de voir clés et explications.
Pages lues à l'image : tome 1, p. 5 à 15 (carte p. 5 agrandie) ; tome 2, p. 314 et 315 (les entrées utiles y sont). Aucune erreur de transcription trouvée dans la fiche.
Chapitre livré : `content:check`, `qa:strict`, `figures:check` à 0 erreur (relancés). `controle.py` : clé la plus longue 3/25, la plus courte 4/25.
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois, lettres de clé inchangées (défi Q3 passe de a-c-e à a-b-d), clé la plus longue 2/25, la plus courte 4/25, étiquettes toutes existantes, chaque `coursePitfalls` encore porté, notions de 60 lignes au plus ; `build --check`, `qa --strict` et `check-figures` à 0 erreur sur cette copie, figures rendues de nouveau à 390 px. **La tranche (`content:tranche`) n'a pas été lancée, ni sur le chapitre ni sur la copie : à faire après application.**

Réponses à l'aveugle : quiz 1c ; 2 l1-r3 l2-r4 l3-r1 l4-r2 ; 3 c-d-a-b ; 4b ; 5a ; 6d. Pratique 1b 2c 3a ; 4 l1-r2 l2-r1 l3-r4 l4-r3 ; 5d 6a. Boss 1c 2b 3d 4a 5c 6b. Révision 1d 2a ; 3 l1-r3 l2-r1 l3-r4 l4-r2 ; 4c 5b 6d. Défi 1c 2a 3ace 4b 5d 6c.

## Les vérifications demandées

- **Chiffres et noms contre l'image** : docs 1 à 6, 8, 10, 11, 14 et texte p. 11-15 conformes, sauf périmètres ou valeurs perdus (M4, m1, m5). Calculs des explications refaits : tous justes (58 % et 57 %, 73 % et 52 %, 84 et 145 chambres, 13.7 %, 1700 et 700 dollars).
- **Année, unité, source** : toutes les questions chiffrées datent leurs données. Restent dans le cours et le résumé des chiffres sans année non signalés (m1) et un taux annuel non dit annuel (M4).
- **Définitions du glossaire** : قرية مندمجة et عادلة fidèles ; مستديمة et جماهيرية amputées ; فكّ التقنين remplacée à tort par une définition maison ; عولمة absente (M13).
- **Sommes qui ne tombent pas juste** : doc 11, bien écarté et bien dit. « ثلثي » / 46 % : dit, mais 46 % reste enseigné et interrogé (M1, M5). Best Western et les 50 % des dix premiers : écartés en silence (M4). 6.5 % / 6.2 % : non dit (M4). « 52 % des touristes *partants* » (p. 11) : le chapitre donne à raison les *arrivants*, comme la carte ; rien à ajouter. « 93.8 % en 1960 » : invérifiable, bien omis.
- **Chiffres sans année** : traitement loyal pour la notion 4 et l'emploi ; à compléter ailleurs (m1).
- **Les 3 SVG** : échelles recalculées, exactes (courbe : 0.17 px par million, 4.61 px par an ; barres : 3.3 px par point). Titres, années, ordre : bons. Lisibles à 390 px, rien ne déborde ; seul « 25.3 » est barré par l'axe (m6). Le schéma des flux ne prétend à aucun tracé et ne place rien de faux, mais il omet les flux internes et le Moyen-Orient (M3). Le tableau des recettes défile dans son cadre.
- **Cartes et consignes** : consigne 1 p. 7 servie ; 2 p. 7 à compléter (M3) ; 3 p. 7 servie ; 1 et 2 p. 9 (m4) ; 3 p. 9 (m3) ; 1 et 2 p. 10 servies.
- **Étiquette `geo.flux.poles-inverses`** : **ne pas la créer ici.** Aucun distracteur du chapitre n'inverse les pôles : la seule question sur les pôles est une association (quiz Q2), qui ne porte pas d'étiquette. Les `hist.*` suffisent (leur sujet est `histoire-geo`). À créer dans le premier chapitre de flux où un distracteur commet vraiment cette erreur.
- **Trop facile ou rejoué** : M6 à M9, M12. **Une seule réponse défendable** : oui partout ; défi Q6 oppose toutefois la clé au texte du manuel (M10), et la clé de révision Q5 dépasse le document (M11).
- **Notions définies avant d'être interrogées** : oui, sauf الشمال et الجنوب (M2).
- **Tunisie et Sud** : sans cliché. Le Sud y est acteur (politiques, Chine, Malaisie, Dubaï), les gains et les inégalités sont tous deux dits, le « 10 % » est attribué à des estimations.
- **Doublons avec les chapitres 1 à 17** : sans objet, premier chapitre de géographie (non comparé question par question).

**À ajouter aux « Anomalies » de `parts/G01.md`** : 46 % est aussi hors de portée du doc 2 (Asie-Pacifique, Moyen-Orient, Amérique latine et Afrique font 37.2 %, Japon et Australie compris) ; le doc 4 est classé par touristes, donc « les dix premiers » de la p. 12 peuvent être une autre liste ; la légende du doc 2 n'explique pas l'épaisseur des flèches noires ; la p. 14 rattache « استنزاف مواردها » à la سياحة عادلة ; le glossaire (p. 315) définit فكّ التقنين et عولمة.

## MAJOR

### M1 — 46 % et « ثلثي » : la contradiction est signalée, mais 46 % reste affirmé dans le `::: retenir`, le résumé et le boss Q1 (règle 40). À côté de la figure 2, « أوروبا 52.2% … والجنوب 46% » ne laisse que 1.8 % à l'Amérique du Nord, que la même figure met à 10.5 %. L'explication donnée (« 66 و46 ») ne dit pas lequel des deux chiffres les documents appuient : 52.2 + 10.5 = 62.7 %, proche des deux tiers. La question du boss est remplacée (M5).

`cours.md` — remplacer :
```
- **حصّة الجنوب :** ارتفعت إلى 46% من الوافدين سنة 2009، على حساب أوروبا خاصّة. ويذكر الكتاب أيضا أنّ الشمال يستقبل «ثلثي» السيّاح دون سنة ؛ الرقمان لا يُجمعان (66 و46 يفوقان 100)، فاحفظ الاتّجاه : الشمال مهيمن والجنوب صاعد.
```
par :
```
- **حصّة الجنوب :** ترتفع على حساب أوروبا خاصّة، والشمال يبقى مهيمنا رغم تراجع حصّته منذ 1960. لكنّ رقمي الكتاب لا يستقيمان معا : يعطي الشمال «ثلثي» السيّاح (دون سنة)، ويعطي الجنوب 46% سنة 2009، والمجموع يفوق 100%. وحصّتا أوروبا وأمريكا الشمالية على الخريطة (52.2% + 10.5% = 62.7%) أقرب إلى الثلثين. فاعتمد الاتّجاه، وإن ذكرت 46% فانسبها إلى الكتاب.
```

`cours.md` — remplacer :
```
شمال ← شمال : رئيسية. شمال ← جنوب : ثانوية. سنة 2009 : أوروبا 52.2% من الوافدين، والجنوب 46%.
```
par :
```
الأدفاق الكبرى : شمال ← شمال. أغلب الثانوية : شمال ← جنوب. سنة 2009 : أوروبا 52.2% من الوافدين، وآسيا والهادي 20.6%.
```

`resume.md` — remplacer :
```
رئيسية بين بلدان الشمال، ثانوية نحو الجنوب ؛ سنة 2009 أوروبا 52.2% من الوافدين والجنوب 46%.
```
par :
```
رئيسية بين بلدان الشمال، وأغلب الثانوية نحو الجنوب ؛ سنة 2009 أوروبا 52.2% من الوافدين، وآسيا والهادي 20.6%، وحصّة الجنوب صاعدة.
```

### M2 — « الشمال » et « الجنوب » servent partout (cours, quiz Q2, boss, défi) sans être jamais définis, alors que la légende du doc 2 (p. 5) en trace la limite ; c'est la notion de base des 26 chapitres suivants. Et le cours se contredit : le `::: piege` de la notion 1 dit que رئيسي / ثانوي ne concernent que le volume, la notion 3 les définit par la direction. Le manuel (p. 5) classe « حسب حجمها ».

`cours.md` — remplacer :
```
لا تخلط بين **حجم** الدفق و**اتّجاهه** : «رئيسي» و«ثانوي» يخصّان الحجم، و«باثّ» و«استقبال» يخصّان جهة التنقّل.
```
par :
```
لا تخلط بين **حجم** الدفق و**اتّجاهه** : «رئيسي» و«ثانوي» يخصّان الحجم، و«باثّ» و«استقبال» يخصّان جهة التنقّل. أمّا أنّ أكبر الأدفاق تقع بين بلدان الشمال، فنتيجة نقرؤها على الخريطة لا تعريف.
```

`cours.md` — remplacer :
```
**الأدفاق الرئيسية** تنطلق من بلدان الشمال وتستقبلها بلدان الشمال أساسا، و**الأدفاق الثانوية** تنطلق من الشمال نحو الجنوب (مع أدفاق ثانوية أخرى بالشرق الأقصى). و**المجال السياحي المعولم** : مجال تربط فيه الأدفاق مختلف مناطق العالم.
```
par :
```
**الشمال والجنوب** على خريطة الكتاب : من الشمال الولايات المتحدة وكندا وبلدان أوروبية عديدة واليابان وأستراليا ؛ ومن الجنوب المكسيك والبرازيل وتركيا والصين. والمناطق الإحصائية الكبرى لا تطابق دائما هذا الحدّ.

**الأدفاق الرئيسية** هي الأكبر حجما، وتربط أساسا بين بلدان الشمال. و**الأدفاق الثانوية** أقلّ حجما، وينطلق أغلبها من الشمال نحو الجنوب. و**المجال السياحي المعولم** : مجال تربط فيه الأدفاق مختلف مناطق العالم.
```

`quiz.json` — remplacer :
```
والدفق بين بلدين من الشمال رئيسي، والدفق من الشمال نحو شرق آسيا يصنّفه الكتاب ثانويا.
```
par :
```
والدفق عبر الأطلسي بين أوروبا وأمريكا الشمالية رئيسي، والدفق من أوروبا نحو شرق آسيا يصنّفه الكتاب ثانويا.
```

### M3 — Doc 2 (carte, p. 5), support de la consigne n° 2 p. 7, mal servi (règle 56) : les flèches épaisses et fines ne sont pas dites ; la flèche épaisse Europe → Moyen-Orient et les flèches vers l'Afrique du Sud et l'Indonésie sont absentes ; le schéma tait les deux flux intra-régionaux, que la légende range parmi les flux principaux. La légende n'explique pas l'épaisseur : le remplacement le dit.

`cours.md` — remplacer :
```
- **ثانوية :** من أمريكا الشمالية نحو الكراييب وأمريكا اللاتينية (خاصّة المكسيك والبرازيل)، ومن أوروبا نحو جنوب المتوسّط (مصر وتونس والمغرب خاصّة) ونحو شرق آسيا، ومن اليابان نحو جزر المحيط الهادي (الفلبين خاصّة).
```
par :
```
- **ثانوية :** من أمريكا الشمالية نحو الكراييب وأمريكا اللاتينية (خاصّة المكسيك والبرازيل)، ومن أوروبا نحو جنوب المتوسّط (مصر وتونس والمغرب خاصّة) ونحو شرق آسيا، ومن اليابان نحو جزر المحيط الهادي (الفلبين خاصّة).
- **على خريطة الكتاب (2009) :** أسهم الأدفاق الثانوية غليظة أو رقيقة، ونفهم من ذلك تفاوت حجمها (المفتاح لا يشرحه). الغليظة : من أمريكا الشمالية نحو المكسيك والبرازيل، ومن أوروبا نحو جنوب المتوسّط والشرق الأوسط والصين. والرقيقة : من أوروبا نحو الكراييب والبرازيل وجنوب إفريقيا وجنوب شرق آسيا، ومن اليابان نحو جنوب شرق آسيا، ومن أستراليا نحو أندونيسيا.
```

`cours.md` — remplacer :
```
::: figure خطاطة غير مرسومة على خريطة : السهم المزدوج دفق رئيسي، والأسهم المتقطّعة أهمّ الأدفاق الثانوية من الشمال إلى الجنوب (دفق اليابان غير مرسوم)
```
par :
```
::: figure خطاطة غير مرسومة على خريطة : الأسهم المزدوجة أدفاق رئيسية (عبر الأطلسي وداخل كلّ منطقة)، والأسهم المتقطّعة أهمّ الأدفاق الثانوية من الشمال إلى الجنوب (دفقا اليابان وأستراليا غير مرسومين)
```

`cours.md` — remplacer :
```
<text x="265" y="39">أوروبا</text><text x="89" y="39">أمريكا الشمالية</text>
```
par :
```
<text x="265" y="32">أوروبا</text><text x="89" y="32">أمريكا الشمالية</text>
```

`cours.md` — remplacer :
```
<text x="171" y="199">جنوب المتوسّط</text>
```
par :
```
<text x="171" y="190">جنوب المتوسّط</text><text x="171" y="209">والشرق الأوسط</text>
```

`cours.md` — remplacer :
```
<path d="M6 108 H334"
```
par :
```
<path d="M250 44 H280 M74 44 H104" fill="none" stroke="#0f6e56" stroke-width="4"/><path d="M242 44 L251 38 V50 Z M288 44 L279 38 V50 Z M66 44 L75 38 V50 Z M112 44 L103 38 V50 Z" fill="#0f6e56"/><path d="M6 108 H334"
```

### M4 — Chiffres du manuel qui ne se recoupent pas, ou amputés, sans un mot à l'élève (règles 21, 37, 54, 56). 6.5 % est donné sans dire que c'est un taux **annuel** : l'élève peut lire 6.5 % sur 59 ans ; le calcul (25.3 → 880) donne 6.2 %. La série des recettes perd sa valeur de 1950 (2.1, doc 5). Le « 50 % » des dix premiers pays (p. 12) est omis en silence alors que le tableau donne 370.7 / 852 = 43.5 % ; ce n'est pas forcément une erreur : le doc 4 classe par nombre de touristes, pas par recettes. Best Western, 7ᵉ du doc 14, disparaît sans explication, comme la colonne « عدد النزل » que le boss Q6 utilise.

`cours.md` — remplacer :
```
وبلغ معدّل النموّ، حسب الكتاب، 6.5% مقابل حوالي 5% للتجارة العالمية.
```
par :
```
وبلغ معدّل النموّ السنوي، حسب الكتاب، 6.5% مقابل حوالي 5% للتجارة العالمية (1950-2009). والحساب من أوّل المنحنى إلى آخره يعطي نحو 6.2% سنويا : الفارق صغير، والنتيجة نفسها.
```

`cours.md` — remplacer :
```
| العائدات (مليار دولار) | 1960 | 1970 | 1980 | 1990 | 2000 | 2005 | بينهما (*) | 2009 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| العالم | 6.9 |
```
par :
```
| العائدات (مليار دولار) | 1950 | 1960 | 1970 | 1980 | 1990 | 2000 | 2005 | بينهما (*) | 2009 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| العالم | 2.1 | 6.9 |
```

`cours.md` — remplacer :
```
وأوروبا الأولى بحوالي النصف (2009) رغم تراجع نصيبها.
```
par :
```
وأوروبا الأولى بحوالي النصف (2009) رغم تراجع نصيبها. ويذكر الكتاب أنّ «البلدان العشرة الأولى» تحتكر حوالي 50% من العائدات ؛ أمّا جمع الجدول أعلاه فيعطي 370.7 من 852 مليارا، أي 43.5%. وقد يعود الفارق إلى أنّ هذا الجدول مرتّب حسب عدد السيّاح لا حسب العائدات.
```

`cours.md` — remplacer :
```
| أهمّ الشركات سنة 2010 | البلد | عدد الغرف |
| --- | --- | --- |
| إنتركونتيننتال | المملكة المتحدة | 643787 |
| وايندهام | الولايات المتحدة | 597674 |
| هيلتون | الولايات المتحدة | 587813 |
| ماريوت | الولايات المتحدة | 580876 |
| أكور | فرنسا | 492675 |
| شويس | الولايات المتحدة | 487810 |
```
par :
```
| أهمّ الشركات سنة 2010 | البلد | عدد النزل | عدد الغرف |
| --- | --- | --- | --- |
| إنتركونتيننتال | المملكة المتحدة | 4432 | 643787 |
| وايندهام | الولايات المتحدة | 7112 | 597674 |
| هيلتون | الولايات المتحدة | 3526 | 587813 |
| ماريوت | الولايات المتحدة | 3329 | 580876 |
| أكور | فرنسا | 4111 | 492675 |
| شويس | الولايات المتحدة | 6021 | 487810 |

وفي المرتبة السابعة «باست واسترن» الأمريكية (4048 نزلا) ؛ لم ننقل عدد غرفها لأنّ الرقم المطبوع في الكتاب صغير جدّا مقارنة بعدد نزلها.
```

### M5 — boss Q1 : l'énoncé s'appuie sur 46 %, chiffre contredit (M1) ; b se réfute elle-même (« الجنوب لا يستقبل إلا… بين بلدان الشمال »). Énoncé, options b et d, explication remplacés ; clé c inchangée.

`exercices/02-boss.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يقول تلميذ: «الجنوب هو المستفيد الأوّل من السياحة العالمية، لأنّ الصين وتركيا وماليزيا والمكسيك من البلدان العشرة الأولى بعدد السيّاح سنة 2009». ما أقوى ردّ من الدرس؟
- `b` : هذه البلدان الأربعة لا تستقبل سيّاحا من بلدان الشمال — étiquette `hist.donnees.lecture-erronee`
- `d` : القائمة مرتّبة حسب العائدات لا حسب عدد السيّاح — étiquette `hist.donnees.lecture-erronee`
- `explanation` : وجود أربعة بلدان من الجنوب في القائمة يثبت استقبالا هامّا، لا استفادة أولى: للشمال ثلثا العائدات، وتذهب بعض التقديرات إلى أنّ ما يبقى للبلدان النامية لا يتجاوز 10%. والقائمة مرتّبة فعلا حسب عدد السيّاح.

### M6 — quiz Q4 : rejoue l'exemple résolu « هل ترتيب العدد هو ترتيب العائدات ؟ » avec deux autres pays (règle 7) ; et la même idée (nombre ≠ recettes) revient en boss Q2 et défi Q4 (règles 10 et 49). Les grands espaces, eux, ne sont interrogés qu'une fois. Question entière remplacée, clé b.

`quiz.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يريد سائح أوّل ممارسة التزلّج في الشتاء، ويريد ثانٍ زيارة مدينة كبرى في إطار السياحة الثقافية. أيّ وجهتين تناسبانهما بالترتيب حسب الكتاب؟
- `a` : سواحل فلوريدا ثم مكّة — étiquette `hist.donnees.lecture-erronee`
- `b` : جبال الألب ثم روما — **clé**, sans étiquette
- `c` : لندن ثم جبال الألب — étiquette `hist.notions.notions-voisines-confondues`
- `d` : الساحل المكسيكي ثم مدريد — étiquette `hist.donnees.lecture-erronee`
- `explanation` : يربط الكتاب جبال الألب بالسياحة الشتوية ورياضة التزلّج، وروما ولندن ومدريد بالسياحة الثقافية. أمّا فلوريدا والساحل المكسيكي فمجال شاطئي، ومكّة مدينة دينية.

### M7 — défi Q4 : même calcul (recette par touriste) que le boss Q2. Remplacée par une critique de méthode propre à la géographie : région statistique ≠ Nord / Sud (enseigné par M2). Clé b.

`exercices/04-defi.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : سنة 2009، حسب خريطة الكتاب: آسيا والمحيط الهادي 20.6% من السيّاح الوافدين، والشرق الأوسط 6%، وأمريكا اللاتينية 5.4%، وإفريقيا 5.2%. جمعها تلميذ وكتب: «حصّة الجنوب 37.2%». ما الخلل في طريقته؟
- `a` : جمع حصصا تعود إلى سنوات مختلفة — étiquette `hist.donnees.lecture-erronee`
- `b` : إحدى هذه المناطق تضمّ أيضا بلدانا من الشمال — **clé**, sans étiquette
- `c` : خلط بين حصّة السيّاح وحصّة العائدات المالية — étiquette `hist.notions.notions-voisines-confondues`
- `d` : نسي أن يطرح السيّاح الذين تنقّلوا داخل بلدانهم — étiquette `hist.notions.notions-voisines-confondues`
- `explanation` : اليابان وأستراليا من الشمال على خريطة الكتاب، وهما ضمن منطقة آسيا والمحيط الهادي، فالمناطق الإحصائية لا تطابق حدّ الشمال والجنوب. والحصص كلّها لسنة 2009 وتخصّ السيّاح الوافدين من خارج بلد الإقامة، فلا سياحة داخلية تُطرح منها.

### M8 — défi Q3 : trier cinq phrases du cours déjà rangées sous le titre « علاقات غير متكافئة » est un rappel, pas un défi (règles 9 et 55) ; troisième retour sur « ce qui reste au Sud ». Remplacée par un tri de preuves transversal. Clés a, b, d.

`exercices/04-defi.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : أيّ المعطيات تدعم هذه الأطروحة: «نموّ السياحة العالمية ثمرة قرارات عمومية أيضا، لا ثمرة السوق وحدها»؟
- `a` : إحداث «صكوك العطل» بفرنسا بمرسوم سنة 1982
- `b` : فكّ التقنين على النقل الجوي بالولايات المتحدة منذ 1979
- `c` : توسّع الشركات السياحية الكبرى بالشراء والإدماج
- `d` : تكوين لجنة وزارية لساحل اللانكدوك - روسيون سنة 1963
- `e` : كثرة نزل شركة «وايندهام» سنة 2010
- `answerKey.correct` : ["a", "b", "d"]
- `explanation` : الصكوك تشريع اجتماعي، واللجنة الوزارية أداة تهيئة، وفكّ التقنين قرار عمومي أيضا وإن كان أثره فتح السوق للمنافسة. أمّا الشراء والإدماج وعدد النزل فمن عمل الشركات الخاصّة.

### M9 — défi Q5 : la clé reprend les deux mots de l'énoncé (« نموّ »، « استفادة متفاوتة ») et la problématique d'ouverture du cours : elle se trouve sans réfléchir. Sujet et options remplacés ; chaque option fausse a un défaut nommable (règles 57-58). Clé d.

`exercices/04-defi.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : موضوع: «بلدان الجنوب في السياحة العالمية: حضور متزايد ومكاسب محدودة». أيّ إشكالية تغطّيه كلّه؟
- `a` : لماذا تنطلق أكبر الأدفاق من بلدان الشمال وتنتهي أساسا إلى بلدان الشمال؟ — étiquette `hist.methode.plan-hors-sujet`
- `b` : بأيّ سياسات اجتذبت بلدان الجنوب عددا أكبر من السيّاح منذ ستينات القرن العشرين؟ — étiquette `hist.methode.plan-hors-sujet`
- `c` : كيف تُرحَّل مرابيح الشركات عبر القطرية، ومن يتحكّم في السوق السياحية العالمية؟ — étiquette `hist.methode.plan-hors-sujet`
- `d` : كيف اتّسع مكانها على خريطة الوجهات، ولماذا يقلّ ما يبقى لها من العائدات؟ — **clé**, sans étiquette
- `explanation` : للموضوع طرفان يخصّان الجنوب: صعوده وجهةً للسيّاح، وضعف ما يجنيه. سؤال أكبر الأدفاق يخصّ الشمال، وسؤال السياسات يهمل المكاسب، وسؤال المرابيح يهمل الحضور المتزايد.

### M10 — défi Q6 : « يستنزف ماء الجهة » mène, dans le manuel, à la **سياحة عادلة** (p. 14 : « سياحة عادلة تنصف شعوب بلدان الجنوب وتحدّ من استنزاف مواردها »), alors que la clé dit مستديمة. Un élève qui a lu la page est piégé. Le remplacement prend la pollution du littoral, que la p. 14 rattache sans ambiguïté à la مستديمة. Clé c.

`exercices/04-defi.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : مشروع محطّة سياحية كثيفة يخلّ بالبيئة الساحلية للجهة، ولا ينال سكّانها إلا القليل من مداخيله. أيّ مطلبين يردّان على المشكلتين بالترتيب؟
- `a` : السياحة العادلة للبيئة، ثم السياحة المستديمة للمداخيل — étiquette `hist.notions.notions-voisines-confondues`
- `b` : السياحة الجماهيرية للبيئة، ثم «الكلّ مدرج» للمداخيل — étiquette `hist.notions.notions-voisines-confondues`
- `c` : السياحة المستديمة للبيئة، ثم السياحة العادلة للمداخيل — **clé**, sans étiquette
- `d` : فكّ التقنين للبيئة، ثم القرى المندمجة للمداخيل — étiquette `hist.notions.notions-voisines-confondues`
- `explanation` : المستديمة تحافظ على البيئة وتحدّ من سلبيات السياحة الجماهيرية، والعادلة تمكّن البلد والجهة من نصيب عادل من المداخيل. و«الكلّ مدرج» والسياحة الجماهيرية جزء من المشكلة لا حلّ لها.

### M11 — révision Q5 : la clé (« الأمن يحدّ من **الأدفاق** ») conclut sur les flux touristiques à partir de chiffres du seul transport aérien ; or l'explication écarte a pour cette même raison. La clé doit s'en tenir au document.

`exercices/03-revision.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `b` : أثر الأحداث في النقل الجوي أشدّ ببلد وقوعها — **clé**, sans étiquette
- `explanation` : الأرقام تخصّ النقل الجوي وحده في منطقتين: 50% بالولايات المتحدة، حيث وقعت الأحداث، مقابل 20% بأوروبا. وهي لا تقيس عدد السيّاح في العالم، ولا تنفي بقيّة العوامل.

### M12 — boss Q4 : trop facile pour un d3, la clé est la seule option qui parle des habitants d'un pays. Trois distracteurs tirés du cours, chacun avec un défaut précis (dépense, arrivées de l'étranger, seuls riches). Clé a.

`exercices/02-boss.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يريد تلميذ أن يبرهن أنّ السفر للسياحة صار بفرنسا ظاهرة جماهيرية، أي أنّه يشمل فئات واسعة من سكّانها. أيّ معطى أنسب؟
- `a` : 62% من الأسر الفرنسية سافرت للسياحة (دراسة 1999) — **clé**, sans étiquette
- `b` : تخصّص الأسر الفرنسية للسياحة أكثر من 7% من دخلها (1999) — étiquette `hist.donnees.lecture-erronee`
- `c` : استقبلت فرنسا 74.2 مليون سائح من العالم سنة 2009 — étiquette `hist.notions.notions-voisines-confondues`
- `d` : سافر أكثر من 80% من الأسر ذات الدخل الأعلى (1999) — étiquette `hist.notions.generalisation-abusive`
- `explanation` : نسبة الأسر المسافرة من مجموع الأسر تقيس اتّساع الظاهرة مباشرة. حصّة 7% تقيس الإنفاق لا عدد المسافرين، و74.2 مليونا هم سيّاح قادمون إلى فرنسا لا سكّانها، ونسبة 80% لا تخصّ إلا الأغنى.

### M13 — Définitions officielles du glossaire (tome 2, p. 314-315) non reprises. فكّ التقنين a une entrée (p. 315), le cours en donne une de sa main « شرح منّا ». La مستديمة perd son principe, التنمية المستديمة. La جماهيرية perd la pression sur l'eau et l'énergie, donc la raison même du tourisme durable. Et العولمة, citée dans l'introduction, n'est définie nulle part (entrée p. 315).

`cours.md` — remplacer :
```
**فكّ التقنين** : رفع القيود التنظيمية عن النقل الجوي، و**طاقة الإيواء** : ما يتوفّر من غرف وأسرّة لاستقبال السيّاح (شرح منّا).
```
par :
```
**فكّ التقنين** : تخفيف أو إزالة الضوابط القانونية والتعريفية والاحتكار العمومي في نشاط أو قطاع اقتصادي، ممّا يحرّر السوق ويفتحها للمنافسة (مصطلحات الكتاب). و**طاقة الإيواء** : ما يتوفّر من غرف وأسرّة لاستقبال السيّاح (شرح منّا).
```

`cours.md` — remplacer :
```
**السياحة المستديمة** : نمط يحدّ من سلبيات السياحة الجماهيرية ويحترم إنسان المنطقة المضيفة ومحيطها وثقافتها وتاريخها واقتصادها. **السياحة العادلة** : تصوّر يقوم على مبادئ التجارة العادلة لتمكين البلدان المضيفة من نصيب عادل من المداخيل.
```
par :
```
**السياحة المستديمة** : نمط ظهر للحدّ من سلبيات السياحة الجماهيرية، ينمّي السياحة على أساس مبادئ التنمية المستديمة التي تحترم إنسان المنطقة المضيفة ومحيطها وثقافتها وتاريخها واقتصادها. **السياحة العادلة** : تصوّر يطبّق مبادئ التجارة العادلة، خاصّة بين البلدان الغنيّة والفقيرة، لتمكين البلدان والجهات المضيفة من نصيب عادل من المداخيل ؛ وتطبيقه محدود حسب الكتاب.
```

`cours.md` — remplacer :
```
ومن مميّزاته السفر بسعر اتّفاقي وكثرة الفنادق وتركّزها في مكان محدود (مصطلحات الكتاب).
```
par :
```
ومن مميّزاته السفر بسعر اتّفاقي وكثرة الفنادق وتركّزها في مكان محدود. ويُحدث ضغطا كبيرا على الماء والطاقة، وله انعكاسات سلبية على المجتمعات والثقافات المحلّية (مصطلحات الكتاب). ويؤرّخ الكتاب هذه الصبغة الجماهيرية في موضع آخر بالسبعينات.
```

`cours.md` — remplacer :
```
وتنامي هذه الأدفاق، حسب الكتاب، أحد مظاهر العولمة : يولّد أدفاقا مالية ويدعّم ترابط بلدان العالم.
```
par :
```
وتنامي هذه الأدفاق، حسب الكتاب، أحد مظاهر **العولمة**، وهي سياق تاريخي تدعّم خلال التسعينات، تندمج فيه اقتصاديات عدد متزايد من البلدان ضمن نظام عالمي شامل : فالأدفاق السياحية تولّد أدفاقا مالية وتدعّم ترابط بلدان العالم.
```

## MINOR

### m1 — Statistiques sans année non signalées comme telles (17 %, 10 %, 130 millions au résumé) et seuil de revenu perdu (p. 12 : plus de 7600 € par mois).

`cours.md` — remplacer :
```
كلفة السفر (حوالي 17% من الإنفاق السياحي).
```
par :
```
كلفة السفر (حوالي 17% من الإنفاق السياحي، دون ذكر السنة).
```

`cours.md` — remplacer :
```
وحسب بعض التقديرات لا يبقى للبلدان النامية أكثر من 10% من العائدات السياحية.
```
par :
```
وتذهب بعض التقديرات التي ينقلها الكتاب، دون سنة، إلى أنّ ما يبقى للبلدان النامية لا يتجاوز 10% من العائدات السياحية.
```

`cours.md` — remplacer :
```
(أكثر من 80% لدى أعلى المداخيل)
```
par :
```
(أكثر من 80% لدى من يفوق دخلهم 7600 يورو في الشهر)
```

`resume.md` — remplacer :
```
المتوسّط (أكثر من 130 مليون سائح سنويا)
```
par :
```
المتوسّط (أكثر من 130 مليون سائح سنويا، دون ذكر السنة)
```

### m2 — Localisation : la Méditerranée borde aussi l'Asie ; le Languedoc n'est situé nulle part ; « ثم خليج المكسيك » invente un deuxième rang que la p. 12 ne donne pas.

`cours.md` — remplacer :
```
البحر المتوسّط، بين أوروبا وشمال إفريقيا (شرح منّا).
```
par :
```
البحر المتوسّط، بين أوروبا شمالا وإفريقيا جنوبا وآسيا شرقا (شرح منّا).
```

`cours.md` — remplacer :
```
ومثالها ساحل اللانكدوك - روسيون (200 كم)
```
par :
```
ومثالها ساحل اللانكدوك - روسيون (200 كم على المتوسّط، بجنوب فرنسا)
```

`cours.md` — remplacer :
```
المتوسّط أوّلا، ثم خليج المكسيك، ومعهما الجبال والمدن الكبرى والدينية.
```
par :
```
المتوسّط في المقام الأوّل ؛ ومن المجالات الأخرى سواحل خليج المكسيك والجبال والمدن الكبرى والدينية.
```

### m3 — Doc 12 (p. 9), visé par la consigne n° 3 : la guerre du Golfe est tue sans explication. Sa date imprimée (1ᵉʳ février 1989) est fausse ; règle 41 : le dire. Et « زادت … السلبيات » est maladroit.

`cours.md` — remplacer :
```
حروب الشرق الأوسط الأخيرة أنقصت الوافدين على المنطقة.
```
par :
```
حروب الشرق الأوسط الأخيرة أنقصت الوافدين على المنطقة. ويذكر الكتاب أيضا حرب الخليج، لكنّه يطبع لإلغاء الحجوزات تاريخ 1989، وهو سابق لهذه الحرب (1990-1991)، فلا تنقله.
```

`cours.md` — remplacer :
```
مع تراجع الدولار، وزادت كارثة تشرنوبيل السلبيات.
```
par :
```
مع تراجع الدولار، وكان لكارثة تشرنوبيل أيضا تأثير سلبي.
```

### m4 — Consigne n° 1 p. 9 (« أستخرج عوامل… وأصنّفها ») : le classement complet des facteurs n'est écrit nulle part ; le `::: retenir` de la notion 7 s'y prête.

`cours.md` — remplacer :
```
شارتر، ثم فكّ التقنين (1979 ثم 1986)، والأنترنات. والأمن والاقتصاد يحدّان من النموّ.
```
par :
```
تصنيف العوامل : طلب (دخل، وقت فراغ، تشريعات)، وسياسات (تهيئة وحوافز)، ونقل واتصال (شارتر، فكّ التقنين 1979 ثم 1986، أنترنات)، وعرض (إيواء وأنواع سياحة). والأمن والاقتصاد يحدّان من النموّ.
```

### m5 — p. 10 : l'absorption de Thomson par TUI est placée par le texte après 2000 ; la phrase du cours la met en 1999. L'année exacte n'est pas imprimée : ne pas l'ajouter.

`cours.md` — remplacer :
```
من إدماج «فورست شويس»، وأدمجت TUI الألمانية
```
par :
```
من إدماج «فورست شويس» ؛ وفي مرحلة لاحقة أدمجت TUI الألمانية
```

### m6 — Figure 1 : « 25.3 » est barré par l'axe vertical au rendu à 390 px. Décaler l'étiquette.

`cours.md` — remplacer :
```
<text x="48.0" y="187.7" font-weight="700">25.3</text>
```
par :
```
<text x="62.0" y="186.0" font-weight="700">25.3</text>
```

### m7 — `chapter.json` : « عوائدها » alors que le manuel et le cours disent « عائدات ».

`chapter.json` — remplacer :
```
وعوائدها وعوامل نموّها
```
par :
```
وعائداتها وعوامل نموّها
```

### m8 — pratique Q6 : le manuel ne range pas les autorités européennes ; « طرف عمومي » peut se discuter (« دولي »). Formulation sans classement.

`exercices/01-pratique.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `a` : قد تعترض السلط تركّز الشركات الخاصّة — **clé**, sans étiquette
- `explanation` : تدخّلت السلط الأوروبية لمنع إدماج بين شركتين خاصّتين، فلم يتمّ. والمانع سلطة لا منظمة غير حكومية، والشركات هي التي كانت تسعى إلى الإدماج.

### m9 — révision Q4, énoncé : « أيّ مقارنة تسندها الدروس » n'a pas de sens ici ; une seule leçon.

`exercices/03-revision.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : تهيئة ساحل اللانكدوك بفرنسا ومراهنة دبيّ على السياحة: أيّ مقارنة يسندها الدرس؟

## Règles propres à la géographie, à ajouter à `brief-auteur.md` (audit 19)

60. « الشمال », « الجنوب » et toute limite ou région servant de cadre se définissent dans le cours, avec les pays que la carte du manuel y range. Une région statistique (آسيا والمحيط الهادي) n'est pas un bloc Nord ou Sud : ne jamais additionner des régions pour obtenir « le Sud ».
61. Une carte du manuel se lit en entier dans le cours : légende, couleurs, sens et épaisseur des flèches, limites. Ce que la légende n'explique pas est présenté comme une lecture de notre part. Texte et carte en désaccord : dire les deux.
62. Avant d'enseigner une part ou un total, refaire la somme et le pourcentage. Si le compte est faux : une phrase à l'élève, avec les deux valeurs et celle que les documents appuient ; jamais de question, ni de `::: retenir`, ni de résumé.
63. « Les dix premiers » : dire selon quel critère. Deux classements (nombre, valeur) ne sont pas la même liste.
64. Un taux dit s'il est annuel ou total, et sur quelle période. Un chiffre que le manuel ne date pas porte « دون ذكر السنة », dans le cours et dans le résumé.
65. Une question ne conclut pas au-delà de la grandeur mesurée (transport aérien ≠ touristes, arrivées ≠ départs, dépense ≠ participation, part ≠ effectif).
66. Avant d'écrire une définition « شرح منّا », chercher le terme dans `parts/GL.md` : l'entrée officielle prime. Vérifier aussi que le texte de la leçon n'emploie pas le terme autrement.
67. Un lieu cité est situé (pays, mer, façade) sans inventer de rang ni de limite ; une clé ne repose pas sur une localisation que le cours ne donne pas.
68. Un même calcul (valeur par tête, part, rang) ne sert qu'une fois par chapitre ; le défi critique une méthode ou une thèse plutôt que de refaire l'opération.
69. Figure : flèches principales et secondaires dans la hiérarchie de la légende, flux internes compris ; aucune étiquette de valeur sur un axe ; ce qui n'est pas dessiné est dit dans le titre.
