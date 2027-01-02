# Audit histoire-géographie, Bac : lot K (États-Unis), 17 missions 2009-2019 des chapitres 26 à 31

Périmètre : `exercices/` 05 à 19 des chapitres 26 (4 missions), 27 (5), 28 (3), 29 (1), 30 (3) et 31 (1). Chemins relatifs à `content/histoire-geo-bac/`. « 26/12 » désigne la mission 12 du chapitre 26.

## Bilan

| Mesure                                             | Résultat                                                        |
| -------------------------------------------------- | --------------------------------------------------------------- |
| Questions résolues avant de voir la clé            | 102                                                             |
| Concordances avec la clé                           | 100 ; les deux écarts (26/06 Q4, 27/13 Q4) viennent de l'énoncé |
| Clé fausse                                         | 0 ; une clé non démontrable avec le texte affiché (27/13 Q4)    |
| Constats B / M / m                                 | 0 / 14 / 6, un par question touchée                             |
| Clé changée (« multi »)                            | 1 : 27/13 Q4                                                    |
| Valeurs numériques changées                        | 2 : 29/05 Q2 (14,6 → 307) et 31/05 Q4 (66,8 → 3,2)              |
| Options au contenu changé, clé inchangée en lettre | 30/06 Q1                                                        |
| Option ajoutée ou retirée                          | 0                                                               |
| Bonnes réponses des 18 « multi »                   | avant : 6 × 2, 8 × 3, 4 × 4 ; après : 7 × 2, 7 × 3, 4 × 4       |
| Clé strictement la plus longue (QCM)               | 0 avant, 0 après                                                |
| Difficultés décroissantes                          | 0                                                               |
| Calculs refaits                                    | tous justes                                                     |
| Citations et tableaux                              | conformes, sauf 26/12 Q1 (raccord) et Q2 (mots cités)           |

**Verdict : non livrable avant les 14 M.** Les m sont conseillés.

**Méthode et limites.** Sujets comparés aux transcriptions ; aucune image regardée. Cours 26 à 31 lus en entier, avec les quiz, les exercices 01 à 04 et les missions 20 et plus. Le chapitre 45 a été fouillé par recherche de mots, pas lu en entier : aucun sujet du lot ni aucune clé n'y a été trouvé. Les remplacements ont été appliqués à une copie : chaque « avant » y est une seule fois, le JSON est valide, prettier passe. Personne n'a répondu à l'aveugle aux versions corrigées. Ni rendu dans l'application, ni gates du moteur.

## Points à trancher

1. **26/12 Q6 (recherche et haute technologie) : garder.** Les deux rangs sont imprimés dans les documents, avec leurs années (2013 et 2011). La réponse dit seulement qu'un premier rang n'entraîne pas l'autre ; elle ne conclut ni à une évolution ni à une cause.
2. **26/12 Q5 (question numérique entre deux estimations) : garder.** 180 ÷ 10 = 18, et 20 − 18 = 2. Les deux sources sont citées et l'explication dit que la comparaison est approximative. Difficulté 2 plutôt que 3.
3. **28/13 Q3 (85 % à New York) : corriger**, M-7. Le chiffre sans date est retiré.
4. **29/05 Q2 (population × PIB par habitant) : corriger**, M-10. Le produit contredit le PIB et la population du cours ; la question fait maintenant contrôler le chiffre.
5. **28/05 Q5 (voitures, 2010 au sujet et 2009 au cours) : garder.** Les deux sources sont nommées et concordent : 9,25 % puis 10 % du monde, troisième rang les deux fois.
6. **27/05 Q3 (part des Nobel) : garder.** Trois disciplines et la période 1901-2004 sont dans l'énoncé ; le cours ne calcule pas cette part. 27/22 Q2 donne les deux nombres, sans le pourcentage.
7. **Nombre de bonnes réponses : déjà varié**, aucun correctif pour ce motif.

## Laissé, sans correctif

- **28/12 (Q1, Q2, Q5, Q6)** s'appuie sur le cours 29, qui vient après : l'élève qui suit l'ordre ne l'a pas encore lu.
- **28/13 Q6** : l'énoncé dit « لسنة 2005 » alors que l'option c couvre 2000-2005.
- **Redites proches** : 30/05 Q3 refait le geste d'un exemple du cours avec un autre métal ; 27/12 Q5 suit une consigne du cours 27 ; 27/07 Q4 reprend des définitions du cours ; 27/13 Q4 et 27/21 Q4 exploitent deux textes voisins sur le dollar.
- **Calculs de variation en pourcentage** : 26/06, 27/07, 28/05 et 30/05, sur des données différentes.

## Bloquants

Aucun.

## Majeurs

### M-1 · `26-wm-quwwa-intajiyya/exercices/05-examen-2013-principale-eco-g1-filaha-daaim-wa-hudud.json` · Q6

**Fuite.** L'énoncé rappelle les deux faits (prix en baisse, aide concentrée) dont la bonne option est la conclusion : il ne reste qu'à reconnaître la paraphrase.

- avant : ` حسب الدرس: تدنّت الأسعار واستدان مزارعون، ويتركّز الدعم في قلّة. أيّ صياغة تعوّض جملته؟`
- après : ` أيّ صياغة تعوّض جملته وتوافق الدرس؟`
- avant : `المعطيان يبيّنان أنّ القوّة`
- après : `تدنّي الأسعار وتركّز الدعم في قلّة يبيّنان أنّ القوّة`

### M-2 · `26-wm-quwwa-intajiyya/exercices/06-examen-2013-controle-lettres-g1-thalathat-tahawwulat.json` · Q4

**Deux réponses défendables.** Racheter et fusionner (f) fait grandir une entreprise ; ce n'est pas « un réseau de partenaires ». L'énoncé reprend la définition donnée en Q1. Clé inchangée (a, b, c, f).

- avant : `أيّ المعطيات تبيّن أنّ المؤسّسة الصناعيّة صارت تنشط ضمن شبكة من الشركاء؟`
- après : `أيّ المعطيات تبيّن تحوّلا في تنظيم المؤسّسة الصناعيّة أو في علاقاتها؟`
- avant : `ومع مراكز البحث علاقات بين أطراف.`
- après : `ومع مراكز البحث تغيّر تنظيم المؤسّسة أو علاقاتها بغيرها.`

### M-3 · `26-wm-quwwa-intajiyya/exercices/12-examen-2015-controle-lettres-g2-quwwa-wa-hudud.json` · Q2

**Citation inexacte.** « المثير للجدل » est entre guillemets, mais le document imprime « اتّخذ قرارا مثيرا للجدل بإنقاذ صناعة السيّارات ».

- avant : `من إفلاسها، بعد قرار أوباما «المثير للجدل» بإنقاذ صناعة السيّارات، إذ ضخّت`
- après : `من إفلاسها. وكان الرئيس أوباما قد «اتّخذ قرارا مثيرا للجدل بإنقاذ صناعة السيّارات»، إذ ضخّت`

### M-4 · `26-wm-quwwa-intajiyya/exercices/13-examen-2019-controle-lettres-g1-sinaa-wa-majal.json` · Q2

**Explication par rang.** « الأولى، الثانية، الثالثة » ne désigne plus rien quand les options sont mélangées.

- avant : `الأولى من البدائل تعوّض التجارة بالبيئة، والثانية تترك الصناعة، والثالثة تقتصر على العنصر الثاني.`
- après : `تعويض التجارة بالبيئة، أو ترك الصناعة إلى الخدمات والفلاحة، أو الاقتصار على حزام الشمس: كلّ ذلك يترك عنصرا مطلوبا.`

### M-5 · `27-wm-nufudh-alami/exercices/06-examen-2014-principale-eco-g2-quwwa-tijariyya-maliyya.json` · Q3

**Fuite.** L'énoncé nomme les entreprises transnationales et le dollar, qui sont les deux bonnes réponses.

- avant : `تذكر الوثيقة 3 شركات أمريكيّة عبر قطريّة ضمن الثلاثين الأولى، وتذكر الوثيقة 4 مكانة الدولار. أيّ المعطيات الآتية`
- après : `أيّ المعطيات الآتية`

### M-6 · `27-wm-nufudh-alami/exercices/13-examen-2016-principale-lettres-g2-nufudh-wathaiq.json` · Q4

**Clé non démontrable.** L'option d repose sur une phrase du document (« ممّا يعكس تأثير الواردات الأمريكيّة على أسواق هذه المواد ») que l'énoncé n'affiche pas. Elle devient fausse. **Clé : a, b, d → a, b.**

- avant : `"text": "تسعير النفط بالدولار يعكس تأثير الواردات الأمريكيّة في سوقه"`
- après : `"text": "أغلب النفط المسعّر بالدولار تشتريه الولايات المتّحدة"`
- avant : `"correct": ["a", "b", "d"]`
- après : `"correct": ["a", "b"]`
- avant : `يبيّن أنّ العملة تتجاوز تجارة البلاد، والوثيقة تربط تسعير الموادّ الخام بالواردات الأمريكيّة. أمّا التسعير بالدولار فلا يعني أنّ البلاد طرف في العمليّة.`
- après : `يبيّن أنّ العملة تتجاوز تجارة البلاد. أمّا التسعير بالدولار فلا يعني أنّ البلاد طرف في العمليّة ولا أنّها المشتري.`

### M-7 · `28-wm-mawarid-bashariyya/exercices/13-examen-2016-controle-lettres-g1-harakiyya-wa-hawadir.json` · Q3

**Point à trancher : à corriger.** La mention « (دون ذكر السنة) » n'apparaît que dans cette option et la signale ; un pourcentage sans date ne sert pas l'élève dans sa copie. Le fait daté n'existe pas dans le livre : le chiffre est retiré. Clé inchangée (a, d).

- avant : `"text": "بورصة تستأثر بـ85% من رسملة البلاد (دون ذكر السنة)"`
- après : `"text": "أكبر بورصة في البلاد من حيث الرسملة"`

### M-8 · `28-wm-mawarid-bashariyya/exercices/13-examen-2016-controle-lettres-g1-harakiyya-wa-hawadir.json` · Q4

**Explication par rang.**

- avant : `التصميم الأوّل من البدائل يقف عند الهجرة، والثاني يترك الحركيّة، والثالث يعوّض الحواضر بالموارد.`
- après : `الوقوف عند الهجرة، أو إهمال الحركيّة، أو تعويض الحواضر بالموارد: كلّ تصميم من هذا النوع يترك جزءا من المطلوب.`

### M-9 · `29-wm-tanzim-iqtisadi/exercices/05-examen-2011-principale-eco-g2-daaim-haykaliyya.json` · Q1

**Fuites.** « نسيج المؤسّسات » répète le mot de la bonne option ; et l'explication (« المساحة معطى طبيعي ») donne la clé de Q5.

- avant : `أيّ مؤشّر من الوثيقة 3 دعامة هيكليّة تخصّ نسيج المؤسّسات؟`
- après : `أيّ مؤشّر من الوثيقة 3 دعامة هيكليّة؟`
- avant : `يصفان الرصيد البشري وقدرته، والمساحة معطى طبيعي.`
- après : `يصفان الرصيد البشري وقدرته، ولا تقول المساحة شيئا عن تنظيم الإنتاج.`

### M-10 · `29-wm-tanzim-iqtisadi/exercices/05-examen-2011-principale-eco-g2-daaim-haykaliyya.json` · Q2

**Point à trancher : à corriger.** 314,6 millions × 46443 dollars donne 14,6 mille milliards, alors que le cours 26 donne 14256 milliards et le cours 28 307 millions d'habitants pour la même année. Le calcul est juste, mais l'élève retiendrait un PIB contraire au cours. Or 14256 ÷ 46443 redonne 307 millions : la question fait contrôler le chiffre imprimé. **Valeur attendue : 14,6 → 307.**

- avant : `تثبت الدعامة البشريّة بثقل السوق. حسب الوثيقة 3 (2009): 314,6 مليون ساكن ونصيب للفرد من الناتج يبلغ 46443 دولارا. كم ألف مليار دولار يبلغ الناتج الداخلي الخام؟ (رقم واحد بعد الفاصل)`
- après : `تراجع عدد السكان المطبوع في الوثيقة 3 (314,6 مليونا سنة 2009). نصيب الفرد من الناتج في الوثيقة نفسها 46443 دولارا، والناتج الداخلي الخام في كتاب الجغرافيا 14256 مليار دولار سنة 2009. كم مليون ساكن تعطي قسمة الناتج على نصيب الفرد؟ (دون فاصل)`
- avant : `"value": 14.6`
- après : `"value": 307`
- avant : `"tolerance": 0.1`
- après : `"tolerance": 1`
- avant : `"unit": "ألف مليار دولار"`
- après : `"unit": "مليون ساكن"`
- avant : `الناتج = عدد السكان × نصيب الفرد: 314,6 مليونا × 46443 دولارا = نحو 14611 مليار دولار، أي 14,6 ألف مليار.`
- après : `14256 مليارا ÷ 46443 = نحو 307 ملايين، وهو عدد السكان في كتاب الجغرافيا. تعتمد الوثيقة عدّة مصادر فلا تتطابق أرقامها تماما: انسب كلّ رقم إلى مصدره.`

### M-11 · `30-wm-majal/exercices/05-examen-2010-principale-eco-g1-tharaa-wa-tahakkum.json` · Q4

**Deux lectures de l'option e.** Le Mississippi et les Grands Lacs sont d'abord des atouts naturels (cours 30, l. 84). Un aménagement ne laisse aucun doute (cours 30, l. 283). Clé inchangée (a, b, e, f).

- avant : `"text": "الميسيسيبي والبحيرات الكبرى تصلان الشمال بالجنوب"`
- après : `"text": "قنوات مائيّة تدخل السفن إلى الشمال الشرقي"`

### M-12 · `30-wm-majal/exercices/06-examen-2010-principale-lettres-g1-tanzim-wa-tahawwul.json` · Q1

**Redite du quiz 30, Q1** (même définition de l'aire métropolitaine), et l'énoncé (« حاضرة ») fait écho à la bonne option (« الحاضريّة »). La question définit maintenant l'espace polycentrique (cours 30, l. 218). L'option b est allongée pour que la clé ne soit pas la plus longue. **Contenu changé, clé inchangée en lettre (c).**

- avant : `إقليم حضري ممتدّ ينتظم حول حاضرة أو أكثر، ويضمّ المدن المرتبطة بها والأرياف المتاخمة. ماذا يسمّى؟`
- après : `تراب تتقاسم قيادته مدن قويّة في جهات مختلفة، ولا تنفرد بها واحدة. ماذا يسمّى؟`
- avant : `"text": "عقدة النقل"`
- après : `"text": "عقدة النقل المتعدّدة الوسائط"`
- avant : `"text": "المنطقة الحاضريّة"`
- après : `"text": "مجال متعدّد الأقطاب"`
- avant : `"text": "المجال المتعدّد الأقطاب"`
- après : `"text": "المنطقة الحاضريّة"`
- avant : `هذا تعريف المنطقة الحاضريّة. الحاضرة مدينة كبيرة بعينها، وعقدة`
- après : `هذا تعريف المجال المتعدّد الأقطاب. المنطقة الحاضريّة إقليم حضري واحد، وعقدة`

### M-13 · `30-wm-majal/exercices/12-examen-2019-controle-eco-g2-kharita-sinaiyya.json` · Q6

**Deux réponses défendables.** Garder 42 % de l'emploi industriel réfute aussi « زال وزنه ». Sans chiffre, l'option ne dit plus que le recul. Les 13 points ne sont pas donnés : c'est la clé de 31/20 Q2. Clé inchangée (a).

- avant : `"text": "42% من الشغل الصناعي في بداية القرن بعد 55% قبل ذلك"`
- après : `"text": "تراجع نصيبه من الشغل الصناعي منذ مطلع السبعينات"`

### M-14 · `31-mighalubulis-amrikiyya/exercices/05-examen-2011-controle-lettres-g1-araqa-wa-qiyada.json` · Q4

**Redite de `02-boss` Q5** : mêmes cinq aéroports, même rapport entre New York et les autres. La question passe aux ports (cours 31, l. 270). Le quiz Q5 et `03-revision` Q2 citent ces ports pour leur part extérieure, pas pour leur taille. **Valeur attendue : 66,8 → 3,2.**

- avant : `في عنصر القوّة تستشهد بمطارات 2004 (مسافرون بالمليون): نيويورك 100، واشنطن 16,6، فيلادلفيا 12,5، بسطن 11، بلتيمور 9,7. كم يمثّل مطار نيويورك من مجموع هذه المطارات الخمسة؟ (رقم واحد بعد الفاصل)`
- après : `في عنصر القوّة تستشهد بأحجام الموانئ سنة 2004 (بالمليون طنّ): نيويورك 152، بلتيمور 47، فيلادلفيا 35، بولسبورو 30، بسطن 26. كم مرّة يساوي حجم الميناء الأوّل حجم الميناء الثاني؟ (رقم واحد بعد الفاصل)`
- avant : `"value": 66.8`
- après : `"value": 3.2`
- avant : `"tolerance": 0.15`
- après : `"tolerance": 0.05`
- avant : `"unit": "%"`
- après : `"unit": "مرّة"`
- avant : `المجموع 149,8 مليون، و100 ÷ 149,8 = 66,8% تقريبا: ثلثا الحركة في مدينة واحدة من المدن الخمس.`
- après : `152 ÷ 47 = 3,2 مرّات تقريبا: نشاط الإقليم البحري كبير، وأوّل موانئه يتقدّم البقيّة بفارق واسع.`

## mineurs

### m-1 · `26-wm-quwwa-intajiyya/exercices/05-examen-2013-principale-eco-g1-filaha-daaim-wa-hudud.json` · Q1

L'énoncé annonce des données de 2008, mais une option est de 2009 et les 61 % ne sont pas datés au cours.

- avant : `أيّ مجموعة من معطيات 2008 تؤدّي ذلك؟`
- après : `أيّ مجموعة من المعطيات الآتية تؤدّي ذلك؟`

### m-2 · `26-wm-quwwa-intajiyya/exercices/06-examen-2013-controle-lettres-g1-thalathat-tahawwulat.json` · Q5

Une date dans une option de question à ordonner donne sa place.

- avant : `يحتلّ القطاع سنة 2009 المرتبة الثالثة عالميّا`
- après : `يحافظ القطاع على المرتبة الثالثة عالميّا`

### m-3 · `26-wm-quwwa-intajiyya/exercices/12-examen-2015-controle-lettres-g2-quwwa-wa-hudud.json` · Q1

La citation s'enchaîne mal (« على قانون «وضع هذا القانون »).

- avant : `على قانون «وضع هذا القانون`
- après : `على قانون جديد. وجاء فيها: «وضع هذا القانون`

### m-4 · `27-wm-nufudh-alami/exercices/12-examen-2016-principale-eco-g1-khadamat-nufudh.json` · Q3

5,85 arrondi donne 5,9 et non 5,8 : le quotient exact est 5,847.

- avant : `502,3 ÷ 85,9 = 5,85 أي نحو 5,8 مرّات.`
- après : `502,3 ÷ 85,9 = 5,847 تقريبا، أي نحو 5,8 مرّات.`

### m-5 · `28-wm-mawarid-bashariyya/exercices/05-examen-2012-controle-eco-g2-sinaa-daaim.json` · Q1

L'option parle de production de gaz, l'explication de réserves.

- avant : `ومخزون الطاقة وسائل`
- après : `وإنتاج الطاقة وسائل`

### m-6 · `30-wm-majal/exercices/12-examen-2019-controle-eco-g2-kharita-sinaiyya.json` · Q5

Deux leurres absurdes (la guerre froide crée du pétrole ; Seattle à la frontière mexicaine). Clé inchangée (a).

- avant : `"text": "ظروف الحرب الباردة هي التي أوجدت موارد الطاقة في تكساس"`
- après : `"text": "ظروف الحرب الباردة تفسّر توطّن صناعة النسيج قرب الحدود المكسيكيّة"`
- avant : `"text": "اليد العاملة المكسيكيّة تفسّر قيام الجوفضائيّة بسياتل على الحدود"`
- après : `"text": "اليد العاملة المكسيكيّة تفسّر قيام الصناعة الجوفضائيّة بسياتل"`
- avant : `سياتل ليست على الحدود المكسيكيّة، وهوستن لا تطلّ على الهادي، والحرب الباردة دفعت إلى اللامركزيّة ولا تنشئ موارد طبيعيّة.`
- après : `النسيج قرب الحدود تجذبه اليد العاملة المكسيكيّة الضعيفة الكلفة، وسياتل في أقصى الشمال الغربي بعيدة عن هذه الحدود، وهوستن لا تطلّ على الهادي.`

> Après l’audit : 28/12 est passée au chapitre 29 (29/12), et 28/13 est devenue 28/12.
