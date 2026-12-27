# Audit — 34-ia-bina-mushtarak (G15, manuel 206422P02 p. 173-183 ; glossaire p. 313 à 317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 4 MAJOR, 15 MINOR ; tous les remplacements sont prêts.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant toute clé et avant d'ouvrir le cours ; 30 réponses sur 30 conformes. Deux hésitations notées : boss Q5 (devenue M2) et révision Q4 (levée par la p. 181).
Pages lues à l'image : tome 2, p. 173 à 183, 189 et 313 à 317. Leçons G05 à G07, G13, G14, G16 à G18, H09 et H10 : recherche par mots dans la fiche, pas à l'image.
Chapitre livré (`controle.py`) : clé la plus longue 0/23, la plus courte 2/23 (9 %).
Remplacements appliqués ensemble sur une copie hors dépôt : clé la plus longue 0/24, la plus courte 3/24 (12 %) ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons` et `prettier --check` sans erreur ; à 390 px, page et six tableaux sans débordement, quatre SVG sans texte coupé ni superposé.

## Les vérifications demandées

- **Traités et dates** : les sept traités (jour, mois, année), 1954, 1962, 1990 à 2002, 1998 et 1999, 29 avril 2003, 19 septembre 1946 et 15 décembre 2006 sont conformes à l'image.
- **Listes de pays** : 6, 9, 10, 12, 15, 25, 27, recomptées ; six fondateurs, quatre signataires de 2003, trois candidats : conformes.
- **Cartes, pays par pays** : tracés et couleurs du PDF vectoriel comparés aux deux SVG. Les 27 membres, les candidats et les pays hors Union sont bien attribués. **Danemark** : p. 174, même couleur que le Royaume-Uni et l'Irlande (1973), sans nom ; p. 179, bleu absent de la légende, comme l'Irlande du Nord. Le classer hors zone euro est juste.
- **Schémas des p. 175 et 176** : flèches, liens et rôles conformes.
- **Chiffres** : docs 6, 9, 10, 11 et 12 conformes, avec année et unité. Calculs refaits : 22.7 et 21.4 mille euros ; +7.9 % et +1.9 % ; 52.1, reste 5.8 (10 %) ; 343.8 ; total 96 % ; 12 pays sur 21.
- **Glossaire** : « الصناديق الهيكلية », « نموذج إنتاجوي », « صندوق التضامن », أوربان et Interreg III conformes à l'image ; aucune entrée pour « الاندماج » ni « البناء الأوروبي », donc « شرح منّا » est juste. Un terme utile oublié : m15.
- **Citations** : verbatim, attribuées. Aucun jugement ajouté sur l'élargissement, la Turquie, la politique étrangère ou la Constitution.
- **Chapitres 01 à 33** : aucune date contraire ; les chapitres d'histoire ne datent pas la construction européenne. 27 membres et 1962 identiques en 32 et 33. La part de 31 % (2004) se recoupe avec G18 : deux tiers du PIB de l'Union = un cinquième du monde, soit 30 %. Aucune question en double avec 35 (tous les énoncés), ni avec 19 à 33 (énoncés et options filtrés par mots-clés : Europe, Union, euro, politiques communes, institutions, élargissement). Pas d'empiètement sur G13, G14, G16 à G18.
- **Neuf notions** pour un plafond de huit : comme au chapitre 33, notions de 43 à 54 lignes ; pas de correction demandée.

## Les points à trancher

| Écart | Réel ? | Conduite |
| --- | --- | --- |
| Refus de la Constitution « 2004 » (p. 182) | oui : signature le 29 octobre 2004 (p. 173), référendums français et néerlandais de 2005 | avertissement **juste**, à garder ; il n'est **pas marqué comme venant de nous** : m1 |
| 16 pays et « plus de la moitié hors zone » (p. 183) | oui pour une même année ; les deux nombres viennent de deux dates : 13 dedans et 14 dehors en 2007, 16 et 11 en 2009 (carte p. 179) | dire l'année au lieu de rejeter la phrase : m2 |
| 336 et 343.8 (p. 177, 178, 183) | non : proposition de 2004 contre tableau publié en 2010 | conduite claire, dite deux fois : m6 |
| 64.7 % et 80 % (p. 177, 189) | en partie : année, source et base différentes ; sur les deux seules rubriques de 2008, 37.5 / 52.1 = 72 % | garder, dire la base : m3 |

Aucun des quatre écarts ne sert de clé, ne figure dans un retenir ni dans le résumé. La révision Q6 emploie 57.9, 37.5 et 14.6, cohérents entre eux.

**À ajouter aux « Anomalies » de `parts/G15.md`** : (audit 34) n° 1, l'écart s'explique : d'après la carte p. 179, 13 membres sur 27 dans la zone en 2007 (14 dehors, « plus de la moitié » vrai), 15 en 2008, 16 en 2009, 17 en 2011 ; n° 2, les référendums français et néerlandais sont de 2005 (date extérieure au manuel, à signaler comme telle) ; n° 5, pas de contradiction : 336 proposé, 343.8 publié en 2010 ; n° 6, p. 189 (doc 15), la PAC 2007 est répartie 80 / 20, total 100, alors que la p. 177 laisse 10 % non détaillés en 2008 : bases différentes ; n° 7, le fonds du tableau p. 177 est très probablement صندوق التماسك ; n° 10, vérifié dans le PDF vectoriel : le bleu du Danemark et de l'Irlande du Nord (p. 179) n'est pas dans la légende, la Crète porte la couleur 1999, la Roumanie et la Bulgarie sont grises sans nom ; nom propre imprimé « كرييال » (p. 175), non « كرييل ».

## BLOCKER

Aucun.

## MAJOR

### M1 — les deux cartes : étiquettes et trait hors de leur pays (règles 110, 131, 132). Aucun pays n'est mal coloré, mais « إستونيا » est écrite en Russie, « سلوفينيا » sur l'Italie, « البحر المتوسّط » sur l'Afrique du Nord ; le trait de « لكسمبورغ » finit à la frontière franco-allemande (154, 256) alors que le Luxembourg est en 144-149 × 239-247 ; le cadre de Chypre (p. 174 et 179) a disparu, et l'île paraît voisine de la Crète. Chaque remplacement de SVG vaut **deux fois** (carte des élargissements et carte de l'euro). La dernière ligne nomme aussi la Norvège, distracteur du boss Q4 que le cours ne citait pas (règle 33).

`cours.md` (**2 occurrences**) — remplacer :

```
<text x="305" y="138" text-anchor="middle" font-size="10" fill="#0f172a">إستونيا</text>
```

par :

```
<text x="264" y="139" text-anchor="middle" font-size="9" fill="#0f172a">إستونيا</text>
```

`cours.md` (**2 occurrences**) — remplacer :

```
<text x="184" y="300" text-anchor="middle" font-size="9" fill="#0f172a">سلوفينيا</text>
```

par :

```
<path d="M199 294 L208 284" stroke="#0f172a" stroke-width="0.8" fill="none"/><text x="184" y="300" text-anchor="middle" font-size="9" fill="#0f172a">سلوفينيا</text>
```

`cours.md` (**2 occurrences**) — remplacer :

```
<text x="130" y="396" text-anchor="middle" font-size="10" fill="#0f172a">البحر المتوسّط</text>
```

par :

```
<text x="127" y="374" text-anchor="middle" font-size="10" fill="#0f172a">البحر المتوسّط</text>
```

`cours.md` (**2 occurrences**) — remplacer :

```
<path d="M68 268 L154 256" stroke="#0f172a" stroke-width="0.8" fill="none"/>
```

par :

```
<path d="M68 268 L146 244" stroke="#0f172a" stroke-width="0.8" fill="none"/>
```

`cours.md` (**2 occurrences**) — remplacer :

```
<text x="308" y="406" text-anchor="middle" font-size="10" fill="#0f172a">قبرص</text>
```

par :

```
<rect x="325.5" y="394" width="14" height="10.5" stroke="#0f172a" stroke-width="0.8" fill="none"/><text x="308" y="406" text-anchor="middle" font-size="10" fill="#0f172a">قبرص</text>
```

`cours.md` (**2 occurrences**) — remplacer :

```
<text x="128" y="150" text-anchor="middle" font-size="10" fill="#0f172a">بحر الشمال</text>
```

par :

```
<text x="121" y="150" text-anchor="middle" font-size="10" fill="#0f172a">بحر الشمال</text>
```

`cours.md` — remplacer :

```
- الدنمارك ملوّنة على خريطة الكتاب دون اسم، وأضفنا اسمها. والأعداد في العمود الأخير حسبناها من الخريطة.
```

par :

```
- الدنمارك ملوّنة على خريطة الكتاب دون اسم، وأضفنا اسمها. وقبرص داخل إطار لأنّ موقعها الحقيقي أبعد شرقا. والأعداد في العمود الأخير حسبناها من الخريطة.
- الأقطار الرمادية خارج الاتحاد، ومنها النرويج وسويسرا (مصطلحات الكتاب، ص 313).
```

### M2 — `02-boss.json` Q5 : deux ordres défendables. « التحوّلات الجغراسياسية للتسعينات » couvre toute la décennie, Maastricht est de février 1992 : la place de l'un par rapport à l'autre ne tient qu'à une phrase de la p. 183, et le cours ne donne pas de date au premier (règles 105, 137). De plus, le d3 se réduit à des dates. La question devient une réfutation, à une seule réponse.

`exercices/02-boss.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "يقول تلميذ: «لم يفكّر الأوروبيون في دفاع مشترك قبل ماستريخت». أيّ معطى ينقض قوله؟",
  "options": [
    {
      "id": "a",
      "text": "بيان بروكسال الذي أصدرته أربعة أقطار سنة 2003",
      "misconceptionTag": "hist.chrono.succession-inversee"
    },
    {
      "id": "b",
      "text": "مشروع المجموعة الأوروبية للدفاع الذي فشل سنة 1954"
    },
    {
      "id": "c",
      "text": "قبول المظلّة العسكرية الأمريكية في فترة الحرب الباردة",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "d",
      "text": "نصّ الفصل 17 على تحديد تدريجي لسياسة دفاعية مشتركة",
      "misconceptionTag": "hist.chrono.succession-inversee"
    }
  ],
  "correctOption": "b",
  "explanation": "فشل المشروع سنة 1954 يدلّ على أنّ الفكرة طُرحت قبل ماستريخت (1992). والفصل 17 من ماستريخت نفسها، وبيان 2003 بعدها، أمّا المظلّة الأمريكية فتفسّر التأخّر ولا تنقض القول.",
  "difficulty": 3
}
```

### M3 — `04-defi.json` Q1 : trois distracteurs tombent sans raisonner. « ناتج 2007 أصغر » contredit l'énoncé, « عدد الأقطار تضاعف 50 مرّة » est absurde, « مساحة » n'a pas de rapport (règles 16, 57). Même énoncé, même clé, distracteurs refaits. Calcul : 10500 / 205 = 51.2 ; par habitant, 1217 puis 21429 euros, soit 17.6 fois, ce qui mêle encore croissance et élargissement.

`exercices/04-defi.json`, question 1 entière — remplacer par :

```json
{
  "prompt": "يقول تلميذ: «ناتج المجموعة 205 مليار يورو سنة 1957 وناتج الاتحاد 10500 سنة 2007، فالتوسيع ضاعف الثروة أكثر من 50 مرّة». ما أدقّ نقد؟",
  "options": [
    {
      "id": "a",
      "text": "المقارنة تخلط أثر انضمام أقطار جديدة بنموّ خمسين سنة"
    },
    {
      "id": "b",
      "text": "الحساب خاطئ، فالناتج تضاعف نحو 5 مرّات فقط بين السنتين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "الاستنتاج سليم، لأنّ الناتج ارتفع في الجدول بعد كلّ توسيع",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "d",
      "text": "الاستنتاج يسلم لو قارنّا ناتج الفرد بدل الناتج الجملي للسنتين",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "a",
  "explanation": "10500 على 205 نحو 51 مرّة، فالحساب صحيح. لكنّ عدد الأعضاء تغيّر واقتصاد كلّ قطر نما أيضا، فلا يعزل الرقمان أثر التوسيع. وارتفاع الناتج بعد كلّ توسيع تزامن لا يكفي دليلا، وناتج الفرد يتأثّر هو أيضا بالنموّ.",
  "difficulty": 3
}
```

### M4 — `04-defi.json` Q6 : la clé est la seule option qui parle de monnaie ; les trois autres nomment d'autres politiques, donc rien à raisonner pour un d3 (règles 9, 16). Nouvelle question : marché unique et zone euro distingués. **À appliquer avec m4**, qui enseigne que le marché unique réunit tous les membres.

`exercices/04-defi.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "المملكة المتحدة سنة 2007 عضو في الاتحاد وخارج منطقة اليورو. يقول تلميذ: «إذن هي خارج السوق الموحّدة أيضا». أيّ ردّ أدقّ؟",
  "options": [
    {
      "id": "a",
      "text": "قوله سليم، فالسوق الموحّدة نشأت مع اعتماد اليورو سنة 1999",
      "misconceptionTag": "hist.chrono.phases-confondues"
    },
    {
      "id": "b",
      "text": "قوله سليم، فالسوق الموحّدة تقتصر على الأعضاء المؤسّسين",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "c",
      "text": "قوله خاطئ، فالسوق تجمع الأعضاء كلّهم والمنطقة بعضهم فقط"
    },
    {
      "id": "d",
      "text": "قوله خاطئ، فالسوق الموحّدة تخصّ المنتجات الفلاحية وحدها",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "c",
  "explanation": "السوق الموحّدة قامت منذ 1993 بين الأقطار الأعضاء، قبل اليورو بستّ سنوات، ومنطقة اليورو جزء من الأعضاء. وهي لا تخصّ المؤسّسين ولا الفلاحة وحدها، بل السلع والأفراد والخدمات ورؤوس الأموال.",
  "difficulty": 3
}
```

## MINOR

### m1 — date du refus de la Constitution (p. 182) : avertissement juste, mais rien ne dit que « 2005 » vient de nous.

`cours.md` — remplacer :

```
**انتبه للتاريخ :** يطبع النصّ أنّ الرفض كان «سنة 2004»، لكنّ 2004 سنة **التوقيع** على الدستور (الوثيقة 2)، والرفض جرى سنة **2005**. اكتب 2005.
```

par :

```
**انتبه للتاريخ (تصحيح منّا) :** يطبع النصّ أنّ الرفض كان «سنة 2004»، وهي سنة **التوقيع** على الدستور (29 أكتوبر 2004، الوثيقة 2). أمّا الاستفتاءان في فرنسا وهولندا فجريا سنة **2005** ؛ وهذا التاريخ معروف، لكنّ الكتاب لا يطبعه. اكتب : «وُقّع الدستور سنة 2004، ورُفض في فرنسا وهولندا سنة 2005».
```

### m2 — 16 pays et « plus de la moitié » (p. 183) : écart réel, mais explicable, et le cours fait rejeter une phrase vraie pour 2007.

`cours.md` — remplacer :

```
**رقمان لا يستقيمان (ص 183) :** يقول النصّ إنّ المنطقة «حاليا» 16 بلدا، ثم إنّ أكثر من نصف الأعضاء لم ينخرطوا ؛ و16 من 27 يعني أنّ 11 فقط خارجها (حسابنا). اكتب : «16 داخلها و11 خارجها» (قبل انضمام إستونيا)، ولا تكتب «أكثر من النصف».
```

par :

```
**رقمان من زمنين (ص 183) :** يقول النصّ إنّ المنطقة «حاليا» 16 بلدا، ثم إنّ أكثر من نصف الأعضاء لم ينخرطوا. حسب سنوات الخريطة (العدّ منّا) : 13 داخلها و14 خارجها سنة 2007، فالعبارة تصحّ لتلك السنة وحدها ؛ ثم 16 داخلها و11 خارجها سنة 2009، و17 و10 سنة 2011. اكتب العدد مع سنته : «16 من 27 سنة 2009». وينتظر الكتاب أن يلتحق بها الأعضاء الجدد من وسط أوروبا وشرقها بعد فترة انتقالية.
```

### m3 — 64.7 % et 80 % : dire que les bases diffèrent (p. 189 : deux rubriques, total 100 ; p. 177 : 89.9, reste non détaillé).

`cours.md` — remplacer :

```
(وثيقة 2005 في درس الدعائم البشرية والهيكلية، ص 189، تعطي دعم السوق 80% سنة 2007 : مصدر وسنة مختلفان، فاذكر دائما السنة.)
```

par :

```
ويبقى نحو عُشرها غير مفصّل. (وثيقة أخرى، ص 189 في درس الدعائم البشرية والهيكلية، تعطي لسنة 2007 دعم السوق 80% والتنمية الريفية 20% : تقسم الميزانية كلّها على بابين فقط، ومصدرها منشور سنة 2005. فلا تستنتج من 80 ثم 64.7 تراجعا في سنة واحدة، واذكر السنة والمصدر.)
```

### m4 — marché unique : la frise dit 1992, le retenir 1993, sans un mot pour les accorder (p. 173, 178, 181, 183).

`cours.md` — remplacer :

```
ثم **سوق موحّدة** (منذ 1993 ؛ تعزّز التضامن الاقتصادي)،
```

par :

```
ثم **سوق موحّدة** بين الأقطار الأعضاء كلّها (أُقرّت في ديسمبر 1992 وقامت منذ 1993 ؛ تعزّز التضامن الاقتصادي)،
```

### m5 — carte de l'euro : « بلا لون » est faux, Roumanie et Bulgarie sont grises comme la Pologne, seul leur nom manque ; Irlande du Nord et Crète ont été recolorées sans le dire (règle 63).

`cours.md` — remplacer :

```
ومثلها رومانيا وبلغاريا (بلا لون). والدنمارك لا تحمل لون أيّ سنة فرسمناها خارج المنطقة.
```

par :

```
ومثلها رومانيا وبلغاريا (دون اسم على الخريطة). والدنمارك وإرلندا الشمالية (من المملكة المتحدة) ملوّنتان بأزرق لا يفسّره المفتاح، فرسمناهما خارج المنطقة. وجزيرة كريت مطبوعة بلون 1999، ورسمناها بلون اليونان (2001) لأنّها منها.
```

### m6 — 336 et 343.8 : le paragraphe et l'exemple résolu disent deux fois la même chose. Le paragraphe pose les nombres, l'exemple conclut.

`cours.md` — remplacer :

```
**رقمان للاعتمادات :** يذكر النصّ والوثيقة 12 **336** مليار يورو (اقتراح المفوضيّة منذ 2004، بنسب 79 و13 و4%، ومجموعها 96%) ؛ ومجموع أعمدة الوثيقة 10 (2010) هو **343.8** (حسابنا). اكتب : «336 اقتُرحت، و343.8 في جدول 2010».
```

par :

```
**رقمان للاعتمادات :** يذكر النصّ والوثيقة 12 **336** مليار يورو (بنسب 79 و13 و4%، ومجموعها 96%) ؛ ومجموع أعمدة الوثيقة 10 هو **343.8** (حسابنا). المثال التالي يبيّن لماذا لا يتناقضان.
```

`cours.md` — remplacer :

```
3. **فلا نجمعهما** ولا نطرحهما دون ذكر المصدر، **لأنّهما** من تاريخين مختلفين.
```

par :

```
3. **فلا تناقض**، **لأنّ** الأوّل مقترح والثاني جدول لاحق. اكتب : «336 مليارا مقترحة، و343.8 في جدول 2010».
```

### m7 — « صندوق التضامن » : le cours l'associe au grand objectif de convergence (tableau p. 177), puis aux catastrophes (p. 313), sans relever l'écart. La question pratique Q1 reste juste.

`cours.md` — remplacer :

```
و**صندوق التضامن** يعرّفه الكتاب بأنّه يقدّم المساعدات العاجلة أثناء الكوارث.
```

par :

```
**انتبه للاسم :** يضع الجدول «صندوق التضامن» ضمن هدف التقارب، لكنّ مصطلحات الكتاب (ص 313) تعرّف **صندوق التضامن** بتقديم المساعدات العاجلة أثناء الكوارث، وتذكر إلى جانبه **صندوق التماسك** (1992). والأرجح عندنا أنّ المقصود في الجدول صندوق التماسك.
```

### m8 — consigne 3 de la p. 178 (rôle des deux politiques dans la puissance et l'intégration) non traitée (règle 25).

`cours.md` — remplacer :

```
**التحدّي** (الوثيقة 12) :
```

par :

```
**الدور في القوّة والاندماج** (تعليمة ص 178) : الفلاحية رفعت المردود والإنتاج، والإقليمية حسّنت النقل ودعمت المؤسّسات والتكوين ؛ وكلتاهما تستند إلى التضامن المالي وتقرّب بين الأعضاء.

**التحدّي** (الوثيقة 12) :
```

### m9 — frise : points rouge et gris sans légende ; « زوريخ » alors que le cours et la p. 173 écrivent « زيوريخ ».

`cours.md` — remplacer :

```
(الأزرق : معاهدات ونصوص ؛ الأخضر : سياسات وعملة)
```

par :

```
(الأزرق : معاهدات ونصوص ؛ الأخضر : سياسات وعملة ؛ الأحمر : مشروع فشل ؛ الرمادي : خطاب)
```

`cours.md` — remplacer :

```
خطاب تشرشل بزوريخ
```

par :

```
خطاب تشرشل بزيوريخ
```

### m10 — nom propre : le manuel imprime « كرييال » (p. 175), le chapitre « كرييل ». Le défi Q2 est couvert par m13.

`cours.md` — remplacer :

```
جيروم كرييل
```

par :

```
جيروم كرييال
```

`cours.md` — remplacer :

```
السابقة حسب كرييل
```

par :

```
السابقة حسب كرييال
```

### m11 — l'arrêt des élargissements se lit comme actuel ; et « قرّرت الأعضاء » est incorrect.

`cours.md` — remplacer :

```
- لذلك قرّرت الأعضاء **إيقاف التوسيع في السنوات القادمة**،
```

par :

```
- لذلك قرّرت الأقطار الأعضاء، زمن تأليف الكتاب، **إيقاف التوسيع في السنوات القادمة**،
```

### m12 — résumé : « دستور روما 2004 » laisse croire à une Constitution en vigueur.

`resume.md` — remplacer :

```
نيس 2001 ؛ دستور روما 2004.
```

par :

```
نيس 2001 ؛ التوقيع على الدستور بروما 2004.
```

### m13 — `04-defi.json` Q2 : « عضو فقير يطلب نصيبا أكبر » peut passer pour un intérêt national ; le distracteur devient un cas net de solidarité.

`exercices/04-defi.json`, question 2 entière — remplacer par :

```json
{
  "prompt": "يرى كرييال (2006) أنّ النزعة الذاتية عادت لدى أعضاء الاتحاد. أيّ موقف مفترض يجسّدها؟",
  "options": [
    {
      "id": "a",
      "text": "عضو جديد يهيّئ طريقا سريعة باعتمادات هدف التقارب من ميزانية الاتحاد",
      "misconceptionTag": "hist.acteurs.positions-interverties"
    },
    {
      "id": "b",
      "text": "مصرف أوروبي يمنح جماعة محلّية بالشرق قرضا بشروط ميسّرة",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "c",
      "text": "حكومة عضو قديم تعارض دعم أقطار الشرق خشية انتقال مصانعها إليها"
    },
    {
      "id": "d",
      "text": "أربعة أعضاء يبعثون نواة قوّة عسكرية مفتوحة لبقية الأقطار",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "c",
  "explanation": "يذكر كرييال القومية الاقتصادية والخشية من انتقال الأنشطة إلى الشرق، وتفضيل المنافسة على التعاون. أمّا اعتمادات التقارب والقرض والقوّة المشتركة فأشكال من التضامن أو التعاون.",
  "difficulty": 3
}
```

### m14 — `02-boss.json` Q2 : « المناخ والتضاريس » s'élimine d'office (règle 16).

`exercices/02-boss.json`, question 2 entière — remplacer par :

```json
{
  "prompt": "كتب تلميذ في «البناء الأوروبي دعامة لقوّة لم تكتمل»: الأهداف، ثم المراحل، ثم إسهام السياسات المشتركة، وتوقّف. أيّ فقرة تنقص عمله؟",
  "options": [
    {
      "id": "a",
      "text": "حدود البناء: كلفة التوسيع وما لم يكتمل من السياسات"
    },
    {
      "id": "b",
      "text": "سرد ثان للمعاهدات مع تاريخ كلّ معاهدة وأعضاء كلّ توسيع",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "c",
      "text": "عرض فروع الصناعة والخدمات الأوروبية وأرقام إنتاجها",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "d",
      "text": "تفصيل أدوار المؤسّسات وتركيبة كلّ مجلس من مجالسها",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    }
  ],
  "correctOption": "a",
  "explanation": "العبارة تقول «لم تكتمل»، والعمل وقف عند ما يقوّي. وسرد المعاهدات وأدوار المؤسّسات يزيدان المراحل تفصيلا دون تقييم، وفروع الإنتاج من درس القوّة الإنتاجية.",
  "difficulty": 2
}
```

### m15 — critères de convergence : « تضخّم » et « تداين عمومي » servent en pratique Q5 sans être expliqués ; le glossaire définit le premier p. 314 (règles 56, 68, 83).

`cours.md` — remplacer :

```
**وحدة النقد الأوروبية** (من نصّ الدرس) :
```

par :

```
**التضخّم المالي** (مصطلحات الكتاب، ص 314) : «ظاهرة ارتفاع الأسعار ببلد معيّن وانخفاض قيمة عملته بالنسبة إلى العملات الأجنبيّة». **التداين العمومي** (شرح منّا) : مجموع ديون الدولة والهيئات العمومية.

**وحدة النقد الأوروبية** (من نصّ الدرس) :
```

## Règles nouvelles

- Quand un nombre et une phrase du même paragraphe se contredisent, tester la phrase sur chaque année du document voisin : elle peut être restée juste pour une date antérieure, et la conduite est alors de dater, non de rejeter.
- Un pays éloigné que le manuel dessine dans un cadre garde ce cadre dans le croquis ; sans lui, sa position devient fausse.
- Sur une carte refaite, contrôler par calcul que chaque étiquette de pays, et chaque bout de trait, tombe dans son propre tracé ou touche son bord ; une étiquette de mer tombe dans l'eau.
- Une couleur corrigée par nous sur une carte (île, territoire absent de la légende) se dit à l'élève avec la couleur imprimée.
- Question d'ordre : une « transformation des années 90 » n'est pas une étape datable ; ne pas la placer à côté d'un événement de la même décennie.
- « Quels objectifs de telle politique » : les distracteurs viennent de la même politique ou du même thème, sinon le mot de l'énoncé désigne la clé.
- Une date juste ajoutée contre le manuel porte la mention « تصحيح منّا » et dit que le livre ne l'imprime pas.
