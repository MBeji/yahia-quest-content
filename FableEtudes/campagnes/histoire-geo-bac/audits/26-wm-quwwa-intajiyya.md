# Audit — 26-wm-quwwa-intajiyya (G07, manuel 206422P01 p. 88-103 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 8 MAJOR, 6 MINOR. À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de voir clés, explications et cours. La fiche G07 avait été lue avant.
Pages lues à l'image : tome 1, p. 56, 88 à 103, 104, 106, 112, 115 et 127 ; tome 2, p. 313 à 317. Cartes p. 89, 90, 94 et 96 agrandies. Aucun chiffre du chapitre ne diffère de la page imprimée ; aucun chiffre faux dans la fiche.
Chapitre livré, testé seul : `build --check`, `qa --strict` et `tranche` sans erreur, ainsi que `check-figures` sur le corpus. Dans le dépôt, `content:check`, `qa:strict` et `tranche` s'arrêtaient pendant l'audit sur le chapitre 27, en cours d'écriture (`04-defi.json`, `difficulty` supérieure à 3). `controle.py` : clé la plus longue 1/24 (4 %), la plus courte 4/24 (17 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 0/24, la plus courte 3/24 (12 %) ; 9 notions de 49 à 58 lignes ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict` et le patron de leçon sans erreur ; cours rendu à 390 px, rien ne déborde. Après application : `prettier` sur les JSON.

Réponses à l'aveugle : quiz 1 l1-r3 l2-r2 l3-r4 l4-r1 ; 2b 3c ; 4 c-d-a-b ; 5d 6a. Pratique 1c 2a 3d ; 4 l1-r4 l2-r3 l3-r2 l4-r1 ; 5b 6c. Boss 1b 2d 3a ; 4 a, c ; 5c 6b. Révision 1a 2d ; 3 l1-r4 l2-r3 l3-r2 l4-r1 ; 4c 5b ; 6 a, c. Défi 1c 2a 3d 4b 5c 6a.

## Les vérifications demandées

- **Revenu par actif, aérospatiale** : inférence juste, à limiter (m1). **Défi Q5** : à remplacer (M8). **« شرح منّا »** : M4. **Boeing 1997** : M5.
- **Calculs refaits, justes** : 575 / 1079 = 53.3 % ; 147 / 257.3 = 57.1 % ; Union européenne 76.7 / 257.3 = 29.8 % ; automobile −53.7 % ; informatique −31.6 % ; 502.3 / 198.3 = 2.53 et 370.2 / 132.9 = 2.79 ; colonnes 100.4, 100.1, 93 et 58.4 ; 1.5 % de 14256 = 214 ; transgéniques +33, +25, +18 points. Nouvelles questions : 6460 − 5708 = 752 ; 1.94 / 2.22 = 0.87 ; 9 / 12 = 75 %, 10 / 12 = 83 %, 9 / 10 = 90 %.
- **Discordances déjà bien dites, avec les deux valeurs** : 65.4 %, 58.4 % contre trois quarts, 93 %, 27.5 % contre 31.6 %, 10 % contre 9 %, coton, volailles, riz, siège de Microsoft. À ajouter : M1, M2, M3.
- **Schéma industriel** : trois flèches et limite du Sun Belt fidèles à la p. 94 (deux flèches y partent du bord extérieur du Nord-Est). Repères ajoutés : M3.
- **Statistiques** : datées et attribuées ; l'avertissement d'ouverture suffit.
- **Consignes** : p. 89 servie ; p. 94 : 1 et 2 servies, 3 et 4 à compléter (M6) ; p. 97 : 1 et 2 servies, 3 à compléter (m3).
- **Ton** : neutre ; deux jugements du manuel à attribuer (M6, m3).
- **390 px** : 4 SVG et 6 tableaux rendus, lisibles, sans débordement.
- **Chapitres 19 à 25** : aucune question en double ; triade, Nord, valeur ajoutée et bourse compatibles. Chapitre 27 (en écriture) : plus de recouvrement une fois le quiz Q3 remplacé. Sections G08 à G11 : pas d'empiètement ; quelques renvois avec leur page.

**À ajouter aux « Anomalies » de `parts/G07.md`** : p. 99, films un quart de la production mondiale contre « قرابة ثلث » p. 112 et 30.5 % en 2001 p. 106 ; p. 99, premier exportateur de services avec un sixième contre 2e rang et 18.8 % en 2008 p. 104 ; p. 99, Lockheed Martin dite achetée par Boeing en 1997 mais citée en activité p. 112 (la société achetée est McDonnell Douglas) ; doc 4, « الشمال الشرقي » limité à la façade atlantique, Grands Lacs dans « الوسط الغربي », contre 19 États Grands Lacs compris p. 101 ; doc 2, transport 7.3 sur 111.4 millions = 6.6 % et non 6.3 % ; doc 24, aucun coton dessiné à l'Ouest et parcs d'engraissement dans la zone du maïs, contre le texte p. 103 (coton surtout à l'Ouest, parcs dans les Grandes Plaines) ; doc 20, 12 villes bénéficiaires dont 9 dans le Sun Belt, Denver au nord de la limite et 2 dans la ceinture industrielle ; doc 20, deux des trois flèches partent du bord extérieur de la ceinture ; doc 15, « فولسكفاغن » pour فولكسفاغن ; part de l'agriculture dans le PIB : 1.3 % en 2007 (doc 1), 1.5 % en 2009 (p. 102), 0.8 % en 2002 (p. 133).

## BLOCKER

Aucun.

## MAJOR

### M1 — deux chiffres du manuel démentis par la leçon suivante, et enseignés ou interrogés comme sûrs (règle 40). (a) Films : un quart de la production mondiale (p. 99) ; « قرابة ثلث » (p. 112) et 30.5 % en 2001 (p. 106). Le quiz Q3 repose sur ce quart. (b) Services : premier exportateur avec un sixième (p. 99) ; **deuxième** avec 18.8 % en 2008 (p. 104). Le rang est la réponse du `::: verifie`, le sixième est dans le `::: retenir` et le résumé. Le quiz Q3 est remplacé : le chapitre 27 interroge déjà la part des films.

`cours.md` — remplacer :
```
- **هوليوود** مصدر هامّ للعملة الصعبة : إنتاج البلاد من الأشرطة السينمائية والتلفزية ربع الإنتاج العالمي، ويحتلّ 50% من وقت البثّ (دون ذكر السنة).
```
par :
```
- **هوليوود** مصدر هامّ للعملة الصعبة : لا تنتج البلاد سوى جزء من أشرطة العالم، ومع ذلك تحتلّ نصف وقت البثّ أو أكثر. وحصّتها من الإنتاج ربع في نصّ هذا الدرس (سينما وتلفزة، دون سنة)، وقرابة ثلث في درس النفوذ العالمي (الأفلام، ص 112 ؛ و30.5% سنة 2001، ص 106) : اذكر الرقم مع درسه.
```

`cours.md` — remplacer :
```
- أكبر مصدّر للخدمات : بمفردها سدس الصادرات العالمية، رغم منافسة قويّة من بقيّة الثالوث. وحقّقت
```
par :
```
- من أكبر مصدّري الخدمات رغم منافسة قويّة من بقيّة الثالوث : يضعها نصّ الدرس في المرتبة الأولى بسدس الصادرات العالمية (دون سنة)، ويضعها جدول درس النفوذ العالمي في المرتبة الثانية بـ18.8% سنة 2008 (ص 104). وحقّقت
```

`cours.md` — remplacer :
```
لأنّها أكبر مصدّر وتستفيد من هذه المبادلات مرابيح كبيرة.
```
par :
```
لأنّها من أكبر المصدّرين، وتحقّق من هذه المبادلات فائضا كبيرا (132.1 مليار دولار سنة 2009).
```

`cours.md` — remplacer :
```
2009 : فائض خدمات 132.1 مليار ؛ سدس صادرات العالم ؛ سياحة 93.9 مليار.
```
par :
```
2009 : فائض خدمات 132.1 مليار دولار ؛ المرتبة الأولى عالميا في المداخيل السياحية (93.9 مليارا).
```

`resume.md` — remplacer :
```
فائض 132.1 مليار دولار (2009)، سدس صادرات العالم، سياحة 93.9 مليار، هوليوود وشركات عالمية.
```
par :
```
فائض 132.1 مليار دولار (2009)، المرتبة الأولى في المداخيل السياحية (93.9 مليارا، 2009)، هوليوود وشركات عالمية.
```

`quiz.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : أيّ إجراء من إجراءات الخروج من أزمة السيارات اتّخذته الدولة لا الشركات؟
- option `a` : اعتماد الروبوطية والمقاولة الساندة — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- option `b` : التحالف مع شركات السيارات اليابانية — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- option `c` (clé) : فرض إجراءات حمائية في الثمانينات
- option `d` : الاستثمار بأسواق البلدان الصاعدة — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- `explanation` : تدخّلت الدولة في الثمانينات وفرضت إجراءات حمائية. أمّا الروبوطية والمقاولة الساندة والتحالفات والاستثمار بالخارج فقرارات اتّخذتها الشركات نفسها لتجديد إنتاجها.

### M2 — « الشمال الشرقي » désigne deux ensembles (règle 76). Sur la carte p. 89 c'est la seule façade atlantique nord, les Grands Lacs étant dans « الوسط الغربي » ; dans le texte (p. 101), ce sont 19 États, Grands Lacs compris. Rien ne le dit à l'élève. Et « 43 % (أوّل) » voisine avec « 47 % » dans le `::: retenir` et le résumé, sans explication : l'élève y lit une contradiction.

`cours.md` — remplacer :
```
حتّى لو عادت الـ7 الباقية كلّها إلى الإقليم الثاني (28%).
```
par :
```
حتّى لو عادت الـ7 الباقية كلّها إلى الإقليم الثاني (28%). **انتبه لحدود الإقليم :** «الشمال الشرقي» في هذه الخريطة هو الواجهة الأطلنطية الشمالية وحدها، والبحيرات الكبرى فيها من «الوسط الغربي» ؛ أمّا في نصّ الكتاب (الحزام الصناعي، 19 ولاية) فالشمال الشرقي يضمّ البحيرات الكبرى.
```

`cours.md` — remplacer :
```
الحزام يبقى أوّل إقليم صناعي، وحزام الشمس نحو 47% (31 + 16). ونصيب
```
par :
```
**لا تناقض بين «أوّل إقليم» و47% :** الشمال الشرقي أوّل إقليم **منفرد** (43%)، أمّا 47% فمجموع الجنوب (31) وواجهة المحيط الهادي (16). ولا يرسم الكتاب حدود أقاليم هذا الجدول. ونصيب
```

`cours.md` — remplacer :
```
2000 : الشمال الشرقي 43% من الإنتاج (أوّل)، وحزام الشمس 47%.
```
par :
```
2000 : الشمال الشرقي 43% من الإنتاج (أوّل إقليم منفرد) ؛ حزام الشمس 47% بجمع الجنوب (31) والساحل الغربي (16).
```

`resume.md` — remplacer :
```
الشمال الشرقي 43% من الإنتاج (2000) وأوّل رغم «حزام الصدأ» ؛ حزام الشمس 47%.
```
par :
```
سنة 2000، الشمال الشرقي 43% من الإنتاج، أوّل إقليم منفرد رغم «حزام الصدأ» ؛ حزام الشمس 47% بجمع الجنوب (31) والساحل الغربي (16).
```

### M3 — les trois grandes cartes sont lues en partie (règle 63) et le schéma ne permet pas de se situer. P. 90 : aéronautique, sièges informatiques, façades maritimes et position des zones manquent. P. 94 : villes bénéficiaires, armement et ports manquent. P. 96 : élevage extensif, zones irriguées, désert, forêts, maïs et coton du Texas, flèches d'exportation manquent. Deux désaccords entre texte et carte sont tus : coton de l'Ouest et parcs d'engraissement. Le nouveau SVG garde les flèches et la limite, fidèles, et ajoute océans, golfe, Mexique et Grands Lacs.

`cours.md` — remplacer :
```
خريطة الأقطاب التكنولوجية (دون سنة) : أربع مناطق تكنولوجيا عالية : من البحيرات الكبرى إلى بسطن ونيويورك، وسياتل، وساحل كاليفورنيا، وتكساس (دالاس–هوستن) ؛ مع أقطاب منفردة (مينيابوليس، دنفر، فونيكس...) ومواقع لوكالة الفضاء (نازا).
```
par :
```
خريطة الأقطاب التكنولوجية (دون سنة) ترسم أربع **مناطق تكنولوجيا عالية** : من البحيرات الكبرى إلى بسطن ونيويورك ؛ وسياتل، أقصى الشمال الغربي على المحيط الهادي ؛ وساحل كاليفورنيا من سان فرانسيسكو إلى لوس انجلس، على الهادي أيضا ؛ وتكساس بين دالاس وهوستن، قرب خليج المكسيك. وخارجها **أقطاب منفردة** : مينيابوليس، سالت لايك سيتي، دنفر، فونيكس، ميامي. و**الصناعة الجوفضائية** بسياتل ولوس انجلس وكنساس سيتي ودالاس وسان لويس وأطلنطا ونيويورك وبسطن ؛ و**مقرّات شركات الإعلامية** خاصّة بكاليفورنيا وتكساس ؛ ووكالة الفضاء (**نازا**) قرب هوستن وبفلوريدا وشرق لوس انجلس. والواجهات البحرية النشيطة ثلاث : الهادي وخليج المكسيك والأطلنطي.
```

`cours.md` — remplacer :
```
<svg viewBox="0 0 340 250"><rect x="200" y="20" width="130" height="70" rx="6" fill="#0f6e56" opacity="0.12"/><rect x="200" y="20" width="130" height="70" rx="6" fill="none" stroke="#0f6e56" stroke-width="2"/><text x="265" y="50" text-anchor="middle" font-size="12" fill="#0f172a">الشمال الشرقي</text><text x="265" y="68" text-anchor="middle" font-size="11" fill="#0f172a">الحزام الصناعي</text><rect x="10" y="20" width="70" height="36" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="45" y="43" text-anchor="middle" font-size="12" fill="#0f172a">سياتل</text><rect x="10" y="125" width="88" height="40" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="54" y="150" text-anchor="middle" font-size="12" fill="#0f172a">كاليفورنيا</text><rect x="125" y="160" width="80" height="40" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="165" y="185" text-anchor="middle" font-size="12" fill="#0f172a">تكساس</text><rect x="240" y="140" width="88" height="40" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="284" y="165" text-anchor="middle" font-size="12" fill="#0f172a">أطلنطا</text><path d="M200 60 L98 125" stroke="#0f172a" stroke-width="2" fill="none"/><path d="M98 125 l12 -2 l-6 -9 z" fill="#0f172a"/><path d="M230 90 L180 158" stroke="#0f172a" stroke-width="2" fill="none"/><path d="M180 158 l12 -7 l-9 -6 z" fill="#0f172a"/><path d="M275 90 L283 138" stroke="#0f172a" stroke-width="2" fill="none"/><path d="M283 138 l3 -12 l-10 2 z" fill="#0f172a"/><path d="M95 20 C90 70 100 100 130 120 C190 135 260 120 330 108" stroke="#0f6e56" stroke-width="2" stroke-dasharray="6 5" fill="none"/><text x="170" y="222" text-anchor="middle" font-size="11" fill="#0f172a">الخطّ المتقطّع : الحدّ الشمالي لحزام الشمس</text><text x="170" y="240" text-anchor="middle" font-size="11" fill="#0f172a">تحت الخطّ وغربه : حزام الشمس</text></svg>
```
par :
```
<svg viewBox="0 0 340 262"><rect x="200" y="20" width="130" height="70" rx="6" fill="#0f6e56" opacity="0.12"/><rect x="200" y="20" width="130" height="70" rx="6" fill="none" stroke="#0f6e56" stroke-width="2"/><text x="265" y="50" text-anchor="middle" font-size="12" fill="#0f172a">الشمال الشرقي</text><text x="265" y="68" text-anchor="middle" font-size="11" fill="#0f172a">الحزام الصناعي</text><text x="150" y="36" text-anchor="middle" font-size="11" fill="#1d4ed8">البحيرات الكبرى</text><rect x="10" y="20" width="70" height="36" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="45" y="43" text-anchor="middle" font-size="12" fill="#0f172a">سياتل</text><text x="44" y="94" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط الهادي</text><rect x="10" y="125" width="88" height="40" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="54" y="150" text-anchor="middle" font-size="12" fill="#0f172a">كاليفورنيا</text><rect x="125" y="160" width="80" height="40" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="165" y="185" text-anchor="middle" font-size="12" fill="#0f172a">تكساس</text><rect x="240" y="140" width="88" height="40" rx="6" fill="#ffffff" stroke="#94a3b8"/><text x="284" y="165" text-anchor="middle" font-size="12" fill="#0f172a">أطلنطا</text><text x="60" y="206" text-anchor="middle" font-size="11" fill="#0f172a">المكسيك</text><text x="190" y="218" text-anchor="middle" font-size="11" fill="#1d4ed8">خليج المكسيك</text><text x="288" y="202" text-anchor="middle" font-size="11" fill="#1d4ed8">المحيط الأطلنطي</text><path d="M200 60 L98 125" stroke="#0f172a" stroke-width="2" fill="none"/><path d="M98 125 l12 -2 l-6 -9 z" fill="#0f172a"/><path d="M230 90 L180 158" stroke="#0f172a" stroke-width="2" fill="none"/><path d="M180 158 l12 -7 l-9 -6 z" fill="#0f172a"/><path d="M275 90 L283 138" stroke="#0f172a" stroke-width="2" fill="none"/><path d="M283 138 l3 -12 l-10 2 z" fill="#0f172a"/><path d="M95 20 C90 70 100 100 130 120 C190 135 260 120 330 108" stroke="#0f6e56" stroke-width="2" stroke-dasharray="6 5" fill="none"/><text x="170" y="238" text-anchor="middle" font-size="11" fill="#0f172a">الخطّ المتقطّع : الحدّ الشمالي لحزام الشمس</text><text x="170" y="254" text-anchor="middle" font-size="11" fill="#0f172a">تحت الخطّ وغربه : حزام الشمس</text></svg>
```

`cours.md` — remplacer :
```
خريطة الكتاب ترسم أيضا مدنا عريقة متجدّدة (بسطن، نيويورك)، ومدنا في تحوّل (ديترويت، بيتسبورغ)، وأقطابا تكنولوجية وموانئ، والماكيلادوراس على الحدود وأسهم اليد العاملة المكسيكية. وفيها لون أصفر لا يفسّره المفتاح.
```
par :
```
خريطة الكتاب (دون سنة) تميّز **مدنا مستفيدة** من تحويل الصناعات القديمة : سياتل وسان فرانسيسكو ولوس انجلس وفونيكس وإلبازو ودالاس وهوستن وأطلنطا، ودنفر شمال الخطّ، ودائرتين داخل الحزام الصناعي قرب شيكاغو وشنشيناتي ؛ و**مدنا عريقة متجدّدة** (بسطن، نيويورك) ؛ و**مدنا بصدد التحوّل** (ديترويت، بيتسبورغ). وصناعة **الأسلحة والطائرات ومعدّات الفضاء** بسياتل وسان فرانسيسكو ولوس انجلس ؛ و**الماكيلادوراس** وأسهم اليد العاملة المكسيكية على الحدود، من كاليفورنيا إلى تكساس ؛ والموانئ على الهادي وخليج المكسيك والأطلنطي. ولا يفسّر المفتاح اللون الأصفر الذي يغطّي كاليفورنيا وجلّ ولايات الجنوب.
```

`cours.md` — remplacer :
```
خريطة الكتاب (دون سنة) : البقر الحلوب والخضر بالشمال الشرقي وحول البحيرات ؛ الذرة والصوجا جنوب غربيها وبها التسمين ؛ القمح بالسهول ؛ الزراعات المتعدّدة والقطن بالجنوب الشرقي الداخلي ؛ القوارص والغراسات المدارية على سواحل الخليج والأطلنطي الجنوبي ؛ بورصة شيكاغو ؛ ويد عاملة أجنبية من الجنوب.
```
par :
```
خريطة المجال الفلاحي (دون سنة) : بقر حلوب وخضر بالشمال الشرقي وحول البحيرات الكبرى ؛ ذرة وصوجا جنوب غربي البحيرات ومعها ضيعات التسمين ؛ قمح وعلف بالسهول الكبرى ؛ زراعات متعدّدة وتبغ وقطن بالجنوب الشرقي الداخلي ؛ ذرة وقطن مروي بتكساس ؛ قوارص وغراسات مدارية على سواحل خليج المكسيك والأطلنطي الجنوبي ؛ تربية ماشية غير جاهدة بالغرب، تتخلّلها مناطق سقوية وصحراء ؛ غابات بالجبال. وعليها بورصة الحبوب بشيكاغو، وأسهم اليد العاملة الأجنبية من المكسيك ومن الجنوب نحو فلوريدا، وأسهم التصدير نحو المحيطين وخليج المكسيك والبحيرات الكبرى.

**النصّ والخريطة لا يتطابقان :** يجعل النصّ الغرب المنطقة الرئيسية للقطن، وينسب ضيعات التسمين إلى السهول الكبرى ؛ أمّا الخريطة فلا ترسم قطنا بالغرب، وتضع التسمين في نطاق الذرة جنوب غربي البحيرات. فقل «حسب النصّ» أو «حسب الخريطة».
```

### M4 — cinq notions définies par le manuel : « شرح منّا » à tort pour القيمة المضافة (p. 56), رقم المعاملات (p. 314) et المركّب العسكري الصناعي (p. 127) ; القطب التكنولوجي (p. 315) et الناتج الداخلي الخام (p. 56) employés sans définition (règles 68 et 83).

`cours.md` — remplacer :
```
**ثولثة الاقتصاد** (شرح منّا) : تزايد وزن القطاع الثالث، أي الخدمات.
```
par :
```
**ثولثة الاقتصاد** (شرح منّا) : تزايد وزن القطاع الثالث، أي الخدمات. **الناتج الداخلي الخام** (ص 56) : الثروة التي يحقّقها البلد خلال سنة، أي مجموع القيم المضافة التي يحقّقها المقيمون به دون اعتبار جنسيّتهم.
```

`cours.md` — remplacer :
```
**رقم المعاملات** (شرح منّا) : قيمة مبيعات الشركة في سنة.
```
par :
```
**رقم المعاملات** (مصطلحات الكتاب) : مجموع قيمة مبيعات المؤسّسة خلال سنة واحدة ؛ وتُطرح منه في الشركات الكبرى المبيعات الداخلية بين الشركة الأمّ وفروعها.
```

`cours.md` — remplacer :
```
وقد استفادت البلاد من أسبقيتها في الثورة الصناعية الثالثة.
```
par :
```
وقد استفادت البلاد من أسبقيتها في الثورة الصناعية الثالثة. **القطب التكنولوجي** (مصطلحات الكتاب) : منطقة مهيّأة تجمع مؤسّسات من صناعات التكنولوجيا العالية ومراكز بحث وتدريس جامعي ومحاضن للمؤسّسات الناشئة.
```

`cours.md` — remplacer :
```
**المركّب العسكري الصناعي** (شرح منّا) : ترابط الجيش والدولة والشركات المنتجة للسلاح.
```
par :
```
**المركّب العسكري الصناعي** (تعريف الكتاب، ص 127) : يتكوّن من وزارة الدفاع ووكالاتها، وهياكل البحث والتطوير، وشركات خاصّة للعتاد العسكري والتكنولوجيا العالية تنجز طلبيات الوزارة.
```

`cours.md` — remplacer :
```
**القيمة المضافة** (شرح منّا) : ما يزيده النشاط على قيمة ما استهلكه لينتج.
```
par :
```
**القيمة المضافة** (ص 56) : قيمة المواد والخدمات المنتَجة خلال سنة، بعد طرح قيمة المواد والخدمات الوسيطة التي استُعملت لإنتاجها.
```

### M5 — Boeing : l'élève apprend qu'un nom est faux, sans savoir lequel ni quoi écrire (règles 41 et 93). Le manuel dit Lockheed Martin ; la société achetée en 1997 est McDonnell Douglas (fait établi, hors manuel). Le manuel se dément lui-même p. 112, où Lockheed Martin est une entreprise en activité.

`cours.md` — remplacer :
```
(مثال الشراء الذي يذكره الكتاب، بوينغ سنة 1997، لا تستعمله : اسم الشركة المشتراة فيه غير صحيح.)
```
par :
```
**خطأ في الكتاب :** يذكر مثالا أنّ بوينغ اشترت منافستها لوكيد مارتان سنة 1997. والصحيح أنّ الشركة المشتراة هي ماكدونال دوغلاس ؛ ولوكهيد مارتن يعدّها الكتاب نفسه شركة قائمة في درس النفوذ العالمي (ص 112). فاكتب المثال مصحّحا.
```

### M6 — documents visés par les consignes 3 et 4 de la p. 94, absents ou tronqués (règle 56). Doc 17 : seul 7.5 % est repris ; manquent les hausses de 2005 et la base juridique invoquée (clauses de l'OMC), sans laquelle seul le reproche du manuel est donné (règle 50). Doc 18 : aucune valeur. Doc 13 : caoutchouc et séries omis.

`cours.md` — remplacer :
```
وصارت البلاد مستوردا كبيرا، ففرضت سنة 2005 حصصا على النسيج الصيني (حدّدت نموّ الواردات منه بـ7.5%)، «مناقضة في ذلك مبدأ الاقتصاد الحرّ الذي تعتمده وتنادي به».
```
par :
```
وصارت البلاد مستوردا كبيرا للنسيج، خاصّة من الصين.

**وثيقة عن المنافسة الصينية (ifm-Paris، سبتمبر 2005) :** خلال الأشهر السبعة الأولى من 2005 زادت الواردات الأمريكية من الملابس الجاهزة بـ10%، مقابل 2% لبلدان الاتحاد الأوروبي. وأكبر المستفيدين الهند (+34% في قيمة صادراتها) وخاصّة الصين (+94% في القيمة و+122% في الحجم). فأعادت الحكومة سنة 2005 نظام الحصص، وحدّدت نموّ وارداتها من النسيج الصيني بـ7.5%. وتقول الوثيقة إنّها استعملت بنود حماية تنصّ عليها قوانين المنظمة العالمية للتجارة، ويرى نصّ الكتاب أنّها «مناقضة في ذلك مبدأ الاقتصاد الحرّ الذي تعتمده وتنادي به».
```

`cours.md` — remplacer :
```
منتشرة في كامل المجال وخاصّة بالسهول الكبرى لوفرة المنتجات الفلاحية.
```
par :
```
منتشرة في كامل المجال وخاصّة بالسهول الكبرى لوفرة المنتجات الفلاحية. ومن كبرى الشركات سنة 2006 (رقم المعاملات بمليار الدولار) : أركر دنيال مدلاند 35.9، ببسي كولا 32.5، كوكاكولا 23.1، أنهوسر–بوش 15، جنرال ميلز 11.2، كيلوغ 10.1.
```

`cours.md` — remplacer :
```
**مكانة 2009 (الوثيقة 13) :** النفط المكرّر 20.2% من العالم (المرتبة 1)، والألومنيوم 10.5% (3)، والسيارات 9.25% (3).
```
par :
```
**فروع أخرى (الوثيقة 13) :** النفط المكرّر من 778 مليون طنّ (1990) إلى 835 (2003) ثم 860 (2009)، أي 20.2% من العالم والمرتبة 1 ؛ الألومنيوم من 4.0 إلى 2.7 ثم 3.49، أي 10.5% والمرتبة 3 ؛ المطّاط الاصطناعي في المرتبة 1 (2.15 مليون طنّ سنة 2003، ولا يذكر الجدول إنتاج 2009). والسيارات في المرتبة 3.
```

### M7 — cinq pas « لأنّ » d'exemples résolus qui ne tiennent pas, dans quatre exemples (règles 24 et 26). Acier : le titre dit « منذ 1990 », la preuve porte sur 1975–1985. Automobile : la chute depuis 2003 est attribuée à la seule crise de 2009, alors que le doc 14 décrit une crise dès 2005. Services : « الصادرات أكبر أصلا » n'explique pas la hausse de l'excédent. Maïs : le titre demande pourquoi, et la réponse est que les deux taux mesurent deux choses.

`cours.md` — remplacer :
```
::: exemple هل تغيّر الفولاذ منذ 1990 ؟

1. الإنتاج : 88.7 مليون طنّ (1990)، ثم 91.6 (2003)، ثم 80.6 (2009)، أي 5.7% من العالم.
2. العمّال (الأزمة 1975–1985) : من 500 ألف إلى أقلّ من 200 ألف.
3. **فالصمود** نسبي، **لأنّ** الرتبة 3 بقيت بينما تراجع التشغيل واستمرّ الاستيراد.
```
par :
```
::: exemple هل يعني «الصمود» أنّ الفولاذ لم يتراجع ؟

1. العمّال : من 500 ألف إلى أقلّ من 200 ألف خلال أزمة 1975–1985.
2. الإنتاج بعد الأزمة : 88.7 مليون طنّ (1990)، ثم 91.6 (2003)، ثم 80.6 (2009)، أي 5.7% من العالم والمرتبة 3.
3. **فالصمود** محافظة على مكانة عالمية لا على الحجم والتشغيل، **لأنّ** القطاع ما زال ثالثا رغم فقدان أكثر من نصف عمّاله ونزول إنتاج 2009 دون مستوى 1990.
```

`cours.md` — remplacer :
```
3. **فالزيادة** بين 1990 و2003 لم تدم، **لأنّ** الأزمة المالية لسنة 2009 أصابت الصناعة من جديد.
```
par :
```
3. **فالانتعاش** لم يدم، **لأنّ** الشركات كانت في صعوبات قبل 2009 (وثيقة 2006 أدناه)، ثم زادتها الأزمة المالية.
```

`cours.md` — remplacer :
```
3. **فالفائض** كبر بالقيمة (65.4 إلى 132.1) رغم أنّ الواردات نمت أسرع قليلا، **لأنّ** الصادرات أكبر أصلا.
```
par :
```
3. **فالفائض** كبر بالقيمة (من 65.4 إلى 132.1) رغم أنّ الواردات نمت أسرع نسبيا، **لأنّ** الصادرات زادت بـ304 مليارات والواردات بـ237.3 فقط.
```

`cours.md` — remplacer :
```
::: exemple لماذا حصّة التصدير أكبر من حصّة الإنتاج ؟
```
par :
```
::: exemple أين تثقل البلاد أكثر : في الإنتاج أم في التصدير ؟
```

`cours.md` — remplacer :
```
3. **فالبلاد** أثقل في السوق العالمية منها في الإنتاج، **لأنّ** النسبتين تقيسان شيئين : الإنتاج والتصدير. (ولا تقارن السنتين بدقّة : النصّ لا يؤرّخ التصدير.)
```
par :
```
3. **فوزنها** في السوق العالمية أكبر من وزنها في الإنتاج، **لأنّ** حصّتها من الصادرات تفوق حصّتها من الإنتاج في المنتوجين. (الجدول لسنة 2008، والنصّ لا يؤرّخ التصدير : فالمقارنة تقريبية.)
```

### M8 — boss et défi trop près du cours, ou résolus par la forme (règles 9, 16, 55, 57). Boss Q1 : réponse écrite mot pour mot dans la notion 5. Boss Q3 : `::: piege` et résultat de la notion 6. Boss Q2 : la clé répète « واجهة » de l'énoncé, les autres raisons n'ont aucun rapport. Défi Q1 : addition 31 + 16 déjà faite dans le cours. Défi Q2 : la clé s'arrête à 105 (2008) et tait 92.5, pour une thèse sur 2009. **Défi Q5 (longueur des flèches)** : l'énoncé dit « دون قيم », ce qui donne la clé, et affirme déjà la source et les directions, donc deux distracteurs ; il ne dit rien des longueurs. Défi Q6 : « وحدها » et « الخدمات » éliminent à la lecture.

`exercices/02-boss.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : سنة 2009 بلغ إنتاج السيارات داخل الولايات المتحدة 5708 آلاف، وأنتجت شركة جنرال موتورز بكلّ مصانعها في العالم 6460 ألفا. ما الذي يُستنتج يقينا من الرقمين؟
- option `a` : نصف سيارات الشركة على الأقلّ صُنع خارج البلاد — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `b` (clé) : 752 ألف سيارة على الأقلّ صنعتها الشركة خارج البلاد
- option `c` : كلّ السيارات المنتجة داخل البلاد من صنع هذه الشركة — `misconceptionTag` : `hist.notions.generalisation-abusive`
- option `d` : 752 ألف سيارة استوردتها البلاد من مصانع الشركة — `misconceptionTag` : `hist.document.hors-document`
- `explanation` : حتّى لو صنعت الشركة كلّ سيارات البلاد (5708 آلاف)، يبقى 752 ألفا صُنعت خارجها. والعدد الحقيقي أكبر لأنّ فورد وغيرها تنتج بالبلاد أيضا، لكنّ الرقمين لا يحدّدانه : فلا يثبتان النصف، ولا يقولان شيئا عن الاستيراد.

`exercices/02-boss.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : تبحث صناعة عن موقع يطلّ على أسواق آسيا الشرقية ويسهل فيه تشغيل يد عاملة مكسيكية منخفضة الكلفة. أيّ ولاية تجمع المزيّتين حسب الدرس وخرائطه؟
- option `a` : تكساس، لأنّ أسهم اليد العاملة المكسيكية تبلغ حدودها — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- option `b` : فلوريدا، لأنّها من ولايات حزام الشمس — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- option `c` : واشنطن، لأنّها على الهادي وتضمّ سياتل — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- option `d` (clé) : كاليفورنيا، لأنّها على الهادي وعلى حدود المكسيك
- `explanation` : كاليفورنيا وحدها تجمع الواجهة الهادية والحدود المكسيكية. تكساس على الحدود لكنّها على خليج المكسيك، وواشنطن على الهادي لكنّها في أقصى الشمال، وفلوريدا على الأطلنطي وخليج المكسيك.

`exercices/02-boss.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : خلال الأشهر السبعة الأولى من 2005 زادت صادرات الصين من الملابس الجاهزة إلى الولايات المتحدة بـ94% في القيمة و122% في الحجم. ماذا يُستنتج عن متوسّط سعرها؟
- option `a` (clé) : انخفض، لأنّ الحجم زاد أسرع من القيمة
- option `b` : ارتفع، لأنّ القيمة زادت بنسبة 94% — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` : بقي ثابتا، لأنّ القيمة والحجم زادا معا — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `d` : ارتفع بـ28%، وهو الفارق بين النسبتين — `misconceptionTag` : `hist.donnees.part-prise-pour-volume`
- `explanation` : متوسّط السعر هو القيمة مقسومة على الحجم : 1.94 على 2.22 تعطي نحو 0.87، أي انخفاضا بنحو 13%. زيادة القيمة وحدها لا تدلّ على السعر، والفارق بين النسبتين نقاط لا زيادة في السعر.

`exercices/04-defi.json` Q1 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : يقول تلميذ: «سنة 2000 حقّق حزام الشمس 47% من الإنتاج الصناعي، وهذا يثبت أنّ الصناعة انتقلت إليه من الشمال الشرقي». ما الذي ينقص برهانه؟
- option `a` : حصّة الوسط الغربي وجبال روكي سنة 2000 — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `b` : قيمة الإنتاج الصناعي بالدولار سنة 2000 — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` (clé) : حصّة الإقليمين في سنة سابقة للمقارنة
- option `d` : عدد الولايات التي يضمّها كلّ إقليم — `misconceptionTag` : `hist.causalite.facteur-mal-rattache`
- `explanation` : حصّة سنة واحدة صورة ثابتة، والانتقال تطوّر بين تاريخين. مثال ذلك نصيب الشمال الشرقي من الشغل الصناعي : من 55% في بداية السبعينات إلى 42% في بداية القرن الحالي. أمّا بقيّة المعطيات فتفصّل سنة 2000 ولا تبيّن أيّ تغيّر.

`exercices/04-defi.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` (clé) : مؤشّر الإنتاج 65 (1990) و92.5 (2009) رغم الأزمة، وثروتها 10 أضعاف ثروة الفلاحة

`exercices/04-defi.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : تضع خريطة المجال الصناعي رمز «مدن مستفيدة من تحويل توطّن الصناعات القديمة» على 12 مدينة : 9 بحزام الشمس، وواحدة شماله، واثنتان داخل الحزام الصناعي. يستنتج تلميذ: «75% من الصناعات المحوّلة ذهبت إلى حزام الشمس». ما الخلل في استنتاجه؟
- option `a` : المدينتان داخل الحزام لا تُحسبان، فالنسبة 90% — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `b` : الخريطة لا تبيّن أيّ وجهة لتحويل الصناعات — `misconceptionTag` : `hist.document.hors-document`
- option `c` (clé) : النسبة تعدّ المدن، ولا تقيس حجم ما حُوّل إلى كلّ منها
- option `d` : المدينة الواقعة شمال الخطّ تُحسب مع حزام الشمس، فالنسبة 83% — `misconceptionTag` : `hist.donnees.lecture-erronee`
- `explanation` : 9 من 12 نسبة صحيحة، لكنّها نسبة مدن : قد تستقبل مدينة واحدة أكثر من عدّة مدن، والخريطة لا تطبع أحجاما. أمّا الوجهات فتبيّنها الأسهم والدوائر، وتغيير عدد المدن المحسوبة لا يصلح الخلل.

`exercices/04-defi.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` (clé) : كيف أعيد توزيع الصناعة والفلاحة في المجال، وما عوامل ذلك؟
- option `b` : كيف تراجع الشمال الشرقي وبرز حزام الشمس صناعيا، وما عوامل ذلك؟ — `misconceptionTag` : `hist.methode.plan-hors-sujet`
- option `c` : ما مظاهر ضخامة إنتاج القطاعين، وما مكانته في العالم؟ — `misconceptionTag` : `hist.methode.plan-hors-sujet`
- option `d` : كيف تحوّلت الأحزمة الزراعية المتخصّصة، وما كلفة ذلك على البيئة؟ — `misconceptionTag` : `hist.methode.plan-hors-sujet`
- `explanation` : يطلب الموضوع التحوّل المجالي في القطاعين معا. إشكالية الشمال الشرقي وحزام الشمس تهمل الفلاحة، وإشكالية الأحزمة تهمل الصناعة، وإشكالية الضخامة تصف الإنتاج لا تحوّل المجال.

## MINOR

### m1 — aérospatiale. L'inférence de l'auteur est juste : 147 / 575 = 256 mille dollars par actif, contre 257.3 / 1079 = 238 pour le monde. Mais la France (308) et le Japon (378) font mieux, et un chiffre d'affaires par actif n'est ni un revenu ni une productivité : à dire. Les valeurs des autres pays (doc 10) manquaient.

`cours.md` — remplacer :
```
ونصيب الاتحاد الأوروبي مجتمعا 30% من رقم المعاملات.
```
par :
```
ونصيب الاتحاد الأوروبي مجتمعا 30% من رقم المعاملات. (بالألف نشيط ومليار الدولار : المملكة المتحدة 122 و30.5، فرنسا 102 و31.4، ألمانيا 70 و14.8، كندا 72 و11.8، اليابان 32 و12.1، بقيّة العالم 106 و9.7.)
```

`cours.md` — remplacer :
```
3. **فالعامل** الأمريكي يقابله رقم معاملات أعلى من المعدّل العالمي (استنتاج منّا)، **لأنّ** حصّة رقم المعاملات أكبر من حصّة العمّال.
```
par :
```
3. **فرقم المعاملات** للنشيط الواحد يفوق المعدّل العالمي (حسابنا : نحو 256 ألف دولار مقابل 238)، **لأنّ** 57% أكبر من 53%. لكنّه ليس الأعلى : فرنسا نحو 308 واليابان نحو 378. ولا يقيس هذا الرقم أجر العامل ولا إنتاجيّته.
```

### m2 — figures de l'indice industriel et des cultures transgéniques non commentées (règles 32 et 55).

`cours.md` — remplacer :
```
وتسهم بنسبة 50% في تنشيط الخدمات.
```
par :
```
وتسهم بنسبة 50% في تنشيط الخدمات. ويؤكّد الرسم التالي نموّا طويلا ثم تراجعا في سنة الأزمة المالية : 65 (1990)، 75 (1995)، 96.7 (2000)، 100 (2005)، 105 (2008)، ثم 92.5 (2009). ولا يطبع جدول الكتاب سنة الأساس 2002 ضمن أعمدته.
```

`cours.md` — remplacer :
```

**فلاحة مكلفة :**
```
par :
```

يقرأ الرسم : سنة 2005 غطّت المحاصيل المحوّرة نصف مساحة الذرة، وأكثر من ثلاثة أرباع مساحة الصوجا ومساحة القطن. وهي عامل من عوامل التحوّل، لا العامل الوحيد.

**فلاحة مكلفة :**
```

### m3 — Farm Bill (consigne 3, p. 97) : prix minimal garanti et critique de la presse américaine omis ; source non nommée ; « لفائدة الكبار » à attribuer.

`cours.md` — remplacer :
```
ويرى مختصّون أنّها ستتجاوزها (نصّ 2002).
```
par :
```
وتضيف وثيقة لألكس لوفابر (موقع World Socialist Web Site، جويلية 2002) أنّ القانون يضمن سعرا أدنى لمواد كثيرة، وأنّ مختصّين يتوقّعون كلفة أعلى، وأنّ الصحافة الأمريكية انتقدته لأنّه حمائي وقد يزيد فوائض الإنتاج.
```

`cours.md` — remplacer :
```
وتنال المزارع التي يتجاوز دخلها 250 ألف دولار ثلثيه (نصّ 2002).
```
par :
```
وتنال المزارع التي يتجاوز دخلها السنوي 250 ألف دولار ثلثيه (وثيقة 2002).
```

`cours.md` — remplacer :
```
دعم 2002 مكلف لفائدة الكبار (3% ينالون 66%).
```
par :
```
دعم 2002 مكلف، ويذهب أكثره إلى الكبار حسب الكتاب (3% ينالون 66%).
```

### m4 — doc 2 : l'écart n'est pas un arrondi. Transport 7.3 / 111.4 = 6.6 %, imprimé 6.3 %. « لبعض الوقت » marqué d'un astérisque par le manuel, sans définition.

`cours.md` — remplacer :
```
مجموع الأنصبة 100.1% بفعل التقريب.
```
par :
```
مجموع الأنصبة 100.1%، وبعضها لا يطابق الأعداد : للنقل (7.3 ملايين) والخدمات المنزلية (7.0) النسبة نفسها 6.3%، وحسابنا يعطي النقل نحو 6.6%.
```

`cours.md` — remplacer :
```
وعمل غير مستقرّ ولبعض الوقت.
```
par :
```
وعمل غير مستقرّ ولبعض الوقت (أي بساعات أقلّ من الدوام الكامل، شرح منّا).
```

### m5 — formes : فولسفاغن ; deux graphies de Pittsburgh et de Detroit dans la même notion ; « يدخّن » ; rang boursier cité dans le piège mais absent du tableau ; pages comparées absentes de `sources`.

`cours.md` — remplacer :
```
فولسفاغن
```
par :
```
فولكسفاغن
```

`cours.md` — remplacer :
```
فولاذ (بتزبورغ ومدن البحيرات)، ونسيج (إنكلترا الجديدة)، وسيارات (ديتروا).
```
par :
```
فولاذ (بيتسبورغ ومدن البحيرات)، ونسيج (إنكلترا الجديدة)، وسيارات (ديترويت).
```

`cours.md` — remplacer :
```
ومصنع فولاذ يدخّن في إنديانا.
```
par :
```
ومصنع فولاذ يتصاعد دخانه في إنديانا.
```

`cours.md` — remplacer :
```
| شركة (2006، مليار دولار) | القيمة التجارية | رقم المعاملات |
| --- | --- | --- |
| مايكروسوفت | 281.1 | 39.7 |
| آي.بي.آم | 129.2 | 91.1 |
| دال | 68.6 | 55.9 |
| أبل | 53.2 | 13.9 |
```
par :
```
| شركة (2006، مليار دولار) | القيمة التجارية | المرتبة العالمية حسبها | رقم المعاملات |
| --- | --- | --- | --- |
| مايكروسوفت | 281.1 | 3 | 39.7 |
| آي.بي.آم | 129.2 | 26 | 91.1 |
| دال | 68.6 | 81 | 55.9 |
| أبل | 53.2 | 154 | 13.9 |
```

`cours.md` — remplacer :
```
رتبة الوثيقة 11 حسب **القيمة التجارية** (مايكروسوفت 3) لا حسب رقم المعاملات (آي.بي.آم أكبر).
```
par :
```
المرتبة في هذا الجدول حسب **القيمة التجارية** لا حسب رقم المعاملات : آي.بي.آم تبيع أكثر من مايكروسوفت، وهي مع ذلك بعدها.
```

`chapter.json` — remplacer :
```
المركز الوطني البيداغوجي 206422P01، ص 88-103 ؛
```
par :
```
المركز الوطني البيداغوجي 206422P01، ص 88-103، ومقارنات مع ص 56 و104 و106 و112 و115 و127 ؛
```

### m6 — questions : quiz Q4, « والأزمات » alors que les quatre étapes sont des décisions ; quiz Q5, clé seule sans « صناعة » ; pratique Q3, aucun distracteur sur le Pacifique.

`quiz.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : رتّب هذه القرارات الحكومية من الأقدم إلى الأحدث.

`quiz.json` Q5 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `d` (clé) : صناعة المعلوماتية بكاليفورنيا

`exercices/01-pratique.json` Q3 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : على خريطة الأقطاب التكنولوجية، أيّ منطقة تكنولوجيا عالية تقع على المحيط الهادي في جنوب غرب البلاد؟
- option `a` : منطقة تكساس بين دالاس وهوستن — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `b` : من البحيرات الكبرى إلى بسطن ونيويورك — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `c` : منطقة سياتل بولاية واشنطن — `misconceptionTag` : `hist.donnees.lecture-erronee`
- option `d` (clé) : من سان فرانسيسكو إلى لوس انجلس
- `explanation` : ساحل كاليفورنيا، من سان فرانسيسكو إلى لوس انجلس، يطلّ على الهادي جنوبا. وسياتل على الهادي أيضا لكن في أقصى الشمال الغربي، وتكساس قرب خليج المكسيك، والمنطقة الرابعة بين البحيرات الكبرى والأطلنطي.

## Règles nouvelles

- Avant d'enseigner ou d'interroger un rang mondial ou une part, chercher la même grandeur dans la leçon suivante du même pays : un « premier » peut y devenir « deuxième ».
- Quand un groupe composé (47 %) dépasse le « premier » (43 %), le retenir et le résumé disent que le premier est un ensemble unique et l'autre une addition.
- Signaler une erreur du manuel, c'est dire ce qui est imprimé, ce qui est juste et quoi écrire ; « ne l'utilise pas » ne suffit pas.
- Un schéma tiré d'une carte porte les repères qui permettent de se situer (mers, pays voisins, grands lacs).
- Un nombre de villes ou de symboles sur une carte ne mesure ni un volume ni une production.
- Un rapport calculé par nous (chiffre d'affaires par actif) se compare aussi aux autres pays du document avant de conclure, et dit ce qu'il ne mesure pas.
