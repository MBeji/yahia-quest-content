# Audit — 43-sahil-zuruf-tanmiya (G23, manuel 206422P02 p. 286-303)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 17 MAJOR, 29 MINOR ; tous les remplacements sont prêts et appliqués ensemble sur une copie hors dépôt. **Peut partir** une fois le BLOCKER et les MAJOR appliqués.
**Résolution à froid** : 30 questions sur 30 conformes aux clés.
Pages lues à l'image : tome 2, p. 286 à 303 (images 144 à 161). Tableaux des docs 1, 2, 7, 8, 15, 19, 20, 25 à 28, 32 : manuel = fiche = cours, sans erreur de recopie. Calculs refaits : justes.
Chapitre livré : clé la plus longue 3/27 (11 %), la plus courte 3/27 (11 %).
Copie corrigée : 4/27 (15 %) et 3/27 (11 %) en comptant les caractères ; `qa --strict`, `check-figures`, `check-overflow` et `tranche --strict-lessons --strict` sans erreur. `build --check` valide le chapitre et ses étiquettes d'erreur, mais s'arrête ensuite sur les examens blancs des autres matières, absentes de la copie : à relancer dans le dépôt. Les six figures ont été rendues, sans chevauchement d'étiquettes ; les cinq tableaux tiennent à 390 px (rendu approché, hors application).
Les questions réécrites ont été résolues par l'auditeur, qui les a aussi écrites : 03-revision Q1 (b, d, a, c), 04-defi Q6 (b), 01-pratique Q2 (a), 03-revision Q4 et Q6 (clés inchangées). Une seule réponse défendable chacune, mais ce n'est pas une résolution en aveugle.

## Les points à trancher

1. **Écarts racontés dans le cours.** Total de 1975 : à retirer, il n'apprend rien (le total est multiplié par 2.6 dans les deux cas). Énergie 80 ou 90 % : à garder. Coton américain : à garder en une ligne. Dates de Sankara : à garder, en une phrase courte.
2. **Chiffres douteux écartés (docs 25, 26, 27).** Bon choix pour les trois, vérifié par recoupement : Mauritanie, 6.4 % feraient environ 257 millions et non 1.88 ; Tunisie, 3055 dollars par touriste contre 380 au Sénégal ; Mali, produit de 2 milliards d'après le doc 27 et de 8.8 d'après le doc 25. Mais le cours doit dire qu'il les écarte. Il retirait aussi, sans raison, des lignes saines : Tchad, Niger, Burkina Faso.
3. **« الحدّ من الواردات ».** L'explication est utile, la « correction » ne l'est pas : « كلفة الواردات » peut désigner la facture totale. À présenter en « شرح منّا ».
4. **Généralisations.** Celle du doc 10 sur la culture africaine n'est reprise nulle part. Aucune autre généralisation sur un peuple. Trois formules restent à attribuer au livre : fécondité et traditions, mauvaise gestion et corruption, accroche sur l'âge au mariage.
5. **Notion IV 1-3.** Pas de découpage (déjà neuf notions). Un tableau pour la dette suffit.
6. **Phases de la politique, demandées deux fois.** Garder le quiz, remplacer la question 1 de 03-revision.
7. **« شرح منّا ».** Un seul terme est défini ailleurs dans le livre : les quartiers spontanés (p. 258). Recherche faite dans les fiches des deux tomes ; la couche texte du tome 1 est inexploitable.
8. **Poids du cours.** 89.8 Ko, dont 48 Ko de figures : comparable aux chapitres 30, 34 et 42. Alléger n'est pas nécessaire ; les corrections ajoutent environ 2.5 Ko.
9. **Figures.** Docs 4 et 14 : flèches, stations, classes et légendes comptées, conformes. Barres des figures 4 et 6 à l'échelle. Doc 23 : axes routiers et ferrés fidèles, tracé simplifié, ce que le titre ne disait pas ; trois avions en trop. Doc 13 : contour conforme, deux étiquettes hors de leur pays.
10. **Doublons.** Aucun avec les chapitres 19 à 42 ni 44. À harmoniser : واغادوغو ici, واقادوقو au chapitre 42.

**À ajouter aux « Anomalies » de `parts/G23.md`** : P. 287, doc 3 : la carte de 1972 montre environ 21 % de cultures permanentes, 56 % de temporaires et 23 % de terres non cultivées (mesure sur l'image), alors que l'encadré, daté de 1970, dit la culture permanente étendue à presque toutes les terres. P. 295, doc 25 : 6.4 % du produit mauritanien feraient environ 257 millions de dollars (d'après le doc 27), pas 1.88. P. 296, doc 27 : la ligne du Mali donne un produit de 2 milliards, contre 8.8 d'après le doc 25. P. 295, doc 26 : les recettes tunisiennes donnent 3055 dollars par touriste. P. 299 : programmes de population présentés comme postérieurs au Caire (1994), alors que le doc 9 cite le Niger dès 1978 et 1992. P. 294, doc 23 : 15 aéroports et 8 ports. P. 295, doc 24 : écoles et maisons sont dans les villages autour de Kayes. Connaissance extérieure, à vérifier avant usage : l'or du Mali (4550 kg en 2008) paraît environ dix fois trop faible ; le programme de Bruxelles courait jusqu'en 2010, non 2015.

## BLOCKER

### B1. `cours.md` (ص 294)

Figure « النقل والمواصلات » : 18 avions pour 15 dans le manuel. Trois aéroports inventés, aux points (246,542), (302,542) et (442,549), c'est-à-dire au sud-ouest du Burkina Faso, au nord du Togo et au nord du Cameroun. Contrôle fait par report sur l'agrandissement (points PDF) ; les 8 ports correspondent. Retirer les trois tracés.

**Actuel** :
```text
M246 539h1v3l4 3v1l-4-1v2l2 2h-5l2-2v-2l-4 1v-1l4-3zM302 539h1v3l4 3v1l-4-1v2l2 2h-5l2-2v-2l-4 1v-1l4-3zM442 546h1v3l4 3v1l-4-1v2l2 2h-5l2-2v-2l-4 1v-1l4-3z
```
**Remplacement** :
```text
(rien : supprimer)
```

## MAJOR

### M1. `cours.md` (ص 294)

Même figure : nom plus proche du symbole d'une autre ville que du sien, ou posé sur son propre symbole (distances calculées ; règle 200). Même figure : « نيجيريا » cache une ville et une voie ferrée ; trois villes du manuel ont perdu leur nom (فريتاون، مونروفيا، ياوندي).

**Actuel** :
```text
<text x="314" y="602" font-size="10" fill="#111827">أكرا</text>
```
**Remplacement** :
```text
<text x="306" y="608" font-size="10" fill="#111827">أكرا</text>
```

**Actuel** :
```text
<text x="237" y="590" font-size="10" fill="#111827">أبيدجان</text>
```
**Remplacement** :
```text
<text x="235" y="597" font-size="10" fill="#111827">أبيدجان</text>
```

**Actuel** :
```text
<text x="254" y="524" font-size="10" fill="#111827">واغادوغو</text>
```
**Remplacement** :
```text
<text x="302" y="533" font-size="10" fill="#111827">واغادوغو</text>
```

**Actuel** :
```text
<text x="177" y="414" font-size="10" fill="#111827">زويرات</text>
```
**Remplacement** :
```text
<text x="182" y="414" font-size="10" fill="#111827">زويرات</text>
```

**Actuel** :
```text
<text x="200" y="528" font-size="10" fill="#111827">باماكو</text>
```
**Remplacement** :
```text
<text x="196" y="529" font-size="10" fill="#111827">باماكو</text>
```

**Actuel** :
```text
<text x="102" y="511" font-size="10" fill="#111827">دكار</text>
```
**Remplacement** :
```text
<text x="101" y="513" font-size="10" fill="#111827">دكار</text>
```

**Actuel** :
```text
<text x="349" y="617" font-size="10" fill="#111827">بور هاركورت</text>
```
**Remplacement** :
```text
<text x="337" y="617" font-size="10" fill="#111827">بور هاركورت</text>
```

**Actuel** :
```text
<text x="397" y="624" font-size="10" fill="#111827">دووالا</text>
```
**Remplacement** :
```text
<text x="391" y="628" font-size="10" fill="#111827">دووالا</text>
```

**Actuel** :
```text
<text x="349" y="584" font-size="10" fill="#111827">لاغوس</text>
```
**Remplacement** :
```text
<text x="345" y="584" font-size="9" fill="#111827">لاغوس</text>
```

**Actuel** :
```text
<text x="384" y="561" font-size="11" fill="#64748b">نيجيريا</text>
```
**Remplacement** :
```text
<text x="403" y="574" font-size="11" fill="#64748b">نيجيريا</text><text x="138" y="571" font-size="10" fill="#111827">فريتاون</text><text x="161" y="602" font-size="10" fill="#111827">مونروفيا</text><text x="440" y="617" font-size="10" fill="#111827">ياوندي</text>
```

### M2. `cours.md` (ص 294)

Les routes sont redressées, parfois coupées : axes et raccordements sont ceux du manuel, mais rien ne le dit à l'élève.

**Actuel** :
```text
::: figure النقل والمواصلات (الوثيقة 23، ص 294، دون مصدر)
```
**Remplacement** :
```text
::: figure النقل والمواصلات (الوثيقة 23، ص 294، دون مصدر) ؛ رسم مبسّط : تعرّجات الطرقات غير منقولة بدقّة
```

### M3. `cours.md` (ص 291)

Figure « البلدان المنحبسة » : 35 % de l'étiquette « مالي » tombe en Mauritanie (calcul sur les tracés), et 19 % de « السنغال ». C'est la figure qui oppose les deux catégories.

**Actuel** :
```text
<text x="236" y="166" fill="#111827" font-weight="700">مالي</text>
```
**Remplacement** :
```text
<text x="262" y="180" fill="#111827" font-weight="700">مالي</text>
```

### M4. `cours.md` (ص 287)

La carte de 1972 montre surtout des cultures **temporaires** (environ 56 % des surfaces colorées, contre 21 % de cultures permanentes, mesuré sur l'agrandissement) ; le cours lui fait dire le contraire. C'est l'encadré, daté de 1970, qui parle de culture permanente partout.

**Actuel** :
```text
سنة 1930 قرية متجمّعة حولها ضيعات دائمة وأرض تتعاقب فيها الزراعة والبور ؛ وفي خريطة 1972 (والنصّ يقول سنة 1970) شمل الزرع الدائم أغلب المساحات وتشتّت السكن، فتقلّص البور وأُنهكت التربة وتراجع المردود.
```
**Remplacement** :
```text
سنة 1930 قرية متجمّعة حولها ضيعات دائمة وأرض تتعاقب فيها الزراعة والبور. وفي خريطة 1972 غطّت الزراعة المؤقّتة، ثم القارّة، أغلب الحوز وتشتّت السكن. ويقول النصّ المرافق (سنة 1970) إنّ التزايد السكّاني السريع وسّع الزراعة الدائمة إلى كلّ الترب الصالحة، فتقلّص البور وأُنهكت التربة وتراجع المردود.
```

### M5. `cours.md` (ص 298)

Cause inventée : le livre ne dit pas que les pays « ne peuvent contenir tous leurs habitants » ; il dit que l'accroissement rapide a nourri l'émigration (règle 4).

**Actuel** :
```text
1. قصد كثيرون أوروبا الغربية، **لأنّ** البلدان لا تستوعب كلّ سكّانها.
```
**Remplacement** :
```text
1. اشتدّت الهجرة الخارجية، ومنها الهجرة إلى أوروبا الغربية، **لأنّ** التزايد السريع للسكّان غذّاها.
```

### M6. `cours.md` (ص 288)

Même idée dans l'accroche, posée sur un naufrage : formule de l'auteur, sans appui dans le livre.

**Actuel** :
```text
إلى أين يذهب من لا تسعه الأرض، وبأيّ ثمن ؟
```
**Remplacement** :
```text
لماذا يغادر الناس، وإلى أين، وما الذي يجعل الطريق خطرا ؟
```

### M7. `cours.md` (ص 289، 302)

Cause inventée : le doc 7 décrit la politique, il ne dit pas pourquoi elle a été choisie. La seconde étape, elle, est au livre (p. 302).

**Actuel** :
```text
1. لجأت بلدان إلى الدولة والتخطيط في الستّينات، **لأنّها** أرادت بناء صناعة وفلاحة.
```
**Remplacement** :
```text
1. في الستّينات والسبعينات قادت الدولة التنمية في بعض البلدان : تخطيط مركزي ومصانع حكومية وتعاضديات.
```

### M8. `cours.md` (ص 295)

Trois lignes sur huit retirées du doc 25 sans le dire (règles 21 et 81). Le Tchad (0.2 %) et le Niger (1.6 %) changent la lecture : l'apport n'est lourd que dans trois pays. Mauritanie : l'omission est bonne, mais elle se dit ; 104.4 millions valant 2.6 % du produit (doc 27), 6.4 % feraient environ 257 millions, pas 1.88.

**Actuel** :
```text
| غينيا بساو | 47 | 11.7% |

(الوثيقة 25 : البنك العالمي 2010.) توظّف
```
**Remplacement** :
```text
| غينيا بساو | 47 | 11.7% |
| النيجر | 89 | 1.6% |
| تشاد | 23 | 0.2% |

(الوثيقة 25 : البنك العالمي 2010.) فالحصّة كبيرة في غينيا بساو والسنغال وغامبيا، وضعيفة في غيرها. ولا تستعمل سطر موريتانيا : مبلغه المطبوع (1.88 مليون) لا يتّفق مع نسبته (6.4%). وهي أموال توظّف
```

### M9. `cours.md` (ص 295)

Les constructions financées par les migrants sont dans les **villages autour** de Kayes, pas dans la ville ; la ville, elle, attire des ouvriers.

**Actuel** :
```text
ومثال **كايس** بمالي (الوثيقة 24، 2005) : منازل بالحجارة ومدارس وآبار ومراكز صحّة أكثر من بقية البلاد.
```
**Remplacement** :
```text
ومثال **كايس** بمالي (الوثيقة 24، 2005) : في القرى المحيطة بالمدينة منازل بالحجارة، ومدارس وآبار ومراكز صحّة أكثر من بقية البلاد.
```

### M10. `cours.md` (ص 295)

Même erreur dans l'accroche.

**Actuel** :
```text
في مدينة كايس بمالي منازل ومدارس من أموال المهاجرين.
```
**Remplacement** :
```text
في القرى المحيطة بكايس بمالي منازل ومدارس من أموال المهاجرين.
```

### M11. `cours.md` (ص 296، 302)

Mali et Burkina Faso retirés du doc 27 sans le dire ; mauvaise gestion et corruption données comme un fait, sans attribution (sujet sensible). Écarter le Mali est juste : 30.5 millions à 1.5 % donnent un produit de 2 milliards, contre 8.8 milliards d'après le doc 25.

**Actuel** :
```text
النيجر 145.8، موريتانيا 104.4 (الوثيقة 27). والأسباب : ضعف البنية التحتية، وسوء التصرّف، والفساد المالي، وعدم الاستقرار السياسي.
```
**Remplacement** :
```text
النيجر 145.8، بوركينا فاسو 134.3، موريتانيا 104.4 (الوثيقة 27 ؛ لا تستعمل سطر مالي، فمبلغه ونسبته لا يتّفقان). ويردّ الكتاب ذلك إلى ضعف البنية التحتية، وسوء التصرّف والتسيير، والفساد المالي، وعدم الاستقرار السياسي.
```

### M12. `cours.md` (ص 296)

Doc 28 : dix nombres dans une phrase, trois pays sur huit (règle 196). Un tableau complet allège la notion.

**Actuel** :
```text
الدين من الناتج الداخلي بين 2001 و2008 : موريتانيا 238.2% ثم 59.9%، وغينيا بساو 335.8% ثم 225.5%، وبوركينا فاسو 54.7% ثم 19.6% (الوثيقة 28)، وتراجع أيضا في البقية. كما تراجعت خدمة الدين من الصادرات بين 1990 و2008 في كلّ البلدان إلا غامبيا (من 21.8% إلى 31.0%).
```
**Remplacement** :
```text
| البلد | الدين من الناتج : 2001 ثم 2008 | خدمة الدين من الصادرات : 1990 ثم 2008 |
|---|---|---|
| موريتانيا | 238.2% ثم 59.9% | 28.8% ثم 8.8% |
| السنغال | 79.5% ثم 41.5% | 18.3% ثم 5.1% |
| غامبيا | 116.5% ثم 37.1% | 21.8% ثم 31.0% |
| مالي | 110.9% ثم 72.3% | 12.3% ثم 5.8% |
| بوركينا فاسو | 54.7% ثم 19.6% | 10.1% ثم 6.1% |
| تشاد | 66.4% ثم 18.3% | 3.8% ثم 3.2% |
| غينيا بساو | 335.8% ثم 225.5% | 22.1% ثم 3.0% |
| النيجر | 81.7% ثم 37.1% | 6.6% ثم 1.9% |

(الوثيقة 28.) تراجع الدين من الناتج في كلّ البلدان، وتراجعت خدمة الدين في كلّها إلا غامبيا. وتبقى غينيا بساو الأثقل دينا.
```

### M13. `cours.md` (ص 289)

« تصحيح منّا » accuse le livre à tort : « كلفة الواردات » peut désigner la **facture totale**, que la dévaluation réduit en renchérissant chaque produit. La notion est utile (doc 17, p. 63 : « خفض قيمة العملة »), mais comme explication, pas comme erreur.

**Actuel** :
```text
ويطبع الجدول أنّ التخفيض يقلّص «كلفة الواردات» ؛ **تصحيح منّا** : تخفيض العملة يغلّي الواردات، فاكتب «الحدّ من الواردات».
```
**Remplacement** :
```text
وهدف التخفيض في الجدول «تشجيع الصادرات والتقليص من كلفة الواردات» ؛ **شرح منّا** : تصير السلعة المستوردة أغلى، فيقلّ شراؤها وتنقص الفاتورة الجملية.
```

### M14. `cours.md` (ص 290)

Accroche sur l'âge au mariage de jeunes filles, sans source ni lien avec la question posée (sujet sensible). Le chiffre reste dans le corps, attribué à l'enquête de 1998.

**Actuel** :
```text
في النيجر سنة 1998 كان متوسّط سنّ الزواج الأوّل للفتيات 15 سنة.
```
**Remplacement** :
```text
في إفريقيا جنوب الصحراء، 5% فقط من العقارات لها وضع قانوني واضح (مجلّة SPORE، 1998).
```

### M15. `exercices/03-revision.json` question 1 (ص 301)

Mêmes phases que la question 6 du quiz (deux couples sur quatre identiques). À remplacer par une chaîne de causes du livre, que le cours ne présente pas comme une liste.

**Actuel** :
```text
{
  "type": "ordering",
  "prompt": "رتّب مراحل السياسات التنموية من الأقدم إلى الأحدث.",
  "options": [
    {
      "id": "a",
      "text": "برامج أهداف الألفية الثالثة"
    },
    {
      "id": "b",
      "text": "إصلاح هيكلي ليبرالي"
    },
    {
      "id": "c",
      "text": "توجّه اشتراكي وتخطيط مركزي في بعض البلدان"
    }
  ],
  "answerKey": {
    "order": [
      "c",
      "b",
      "a"
    ]
  },
  "explanation": "التوجّه الاشتراكي في الستّينات والسبعينات، ثم الإصلاح الهيكلي منذ الثمانينات، ثم برامج أهداف الألفية امتدادا له.",
  "difficulty": 2
}
```
**Remplacement** :
```text
{
  "type": "ordering",
  "prompt": "رتّب حلقات المشكل الطاقي بالساحل من السبب الأوّل إلى النتيجة الأخيرة.",
  "options": [
    {
      "id": "a",
      "text": "تراجع مساحة الغابات"
    },
    {
      "id": "b",
      "text": "تزايد السكّان وارتفاع نسبة التحضّر"
    },
    {
      "id": "c",
      "text": "تعرّض مناطق عديدة لخطر التصحّر"
    },
    {
      "id": "d",
      "text": "ارتفاع استهلاك الخشب والفحم"
    }
  ],
  "answerKey": {
    "order": [
      "b",
      "d",
      "a",
      "c"
    ]
  },
  "explanation": "يزيد عدد السكّان والمدن فيرتفع الطلب على الخشب والفحم، وهما أغلب الطاقة المستهلكة. ويشتدّ القطع فتتراجع الغابات، فتنكشف مناطق عديدة لخطر التصحّر.",
  "difficulty": 2
}
```

### M16. `exercices/03-revision.json` question 4 (ص 294)

Statistique sans date dans l'énoncé.

**Actuel** :
```text
تستوعب واردات المحروقات 20% من قيمة صادرات بوركينا فاسو و40% من قيمة صادرات غينيا بساو. ما الصحيح ؟
```
**Remplacement** :
```text
حسب مقال بتاريخ 2000، تستوعب واردات المحروقات 20% من قيمة صادرات بوركينا فاسو و40% من قيمة صادرات غينيا بساو. ما الصحيح ؟
```

### M17. `exercices/04-defi.json` question 6 (ص 286، 298)

Deux divisions simples classées d3, avec des distracteurs sans logique (« أسرع، لأنّ زيادتها… أقلّ »). À remplacer par une lecture croisée du texte et du tableau : même grandeur, deux points de départ.

**Actuel** :
```text
{
  "prompt": "السكّان (مليون، 1975 ثم 2010) : النيجر 5.3 ثم 15.9، موريتانيا 1.4 ثم 3.4. أيّ حكم سليم ؟",
  "options": [
    {
      "id": "a",
      "text": "تضاعفت موريتانيا أسرع، لأنّ زيادتها بمليونين أقلّ كثيرا من زيادة النيجر بالملايين",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "b",
      "text": "تضاعف النيجر 3 مرّات، وهو أسرع من موريتانيا التي تضاعفت نحو 2.4 مرّة"
    },
    {
      "id": "c",
      "text": "تضاعف البلدان بالنسبة نفسها، لأنّ كليهما زاد سكّانه بمرور الزمن",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "النيجر زاد بنحو 3 ملايين فقط، لأنّ 15.9 على 5.3 يساوي 3",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    }
  ],
  "correctOption": "b",
  "explanation": "15.9 ÷ 5.3 = 3 و3.4 ÷ 1.4 ≈ 2.4. النسبة تقيس سرعة التضاعف، والفارق (10.6 ملايين) يقيس الزيادة المطلقة.",
  "difficulty": 3
}
```
**Remplacement** :
```text
{
  "prompt": "يقول نصّ الكتاب إنّ سكّان بلدان الساحل تضاعفوا أكثر من 4 مرّات منذ 1950. وفي جدوله يمرّون من نحو 29 مليونا سنة 1975 إلى 76.7 سنة 2010، أي نحو 2.6 مرّة. كيف تفسّر الفارق ؟",
  "options": [
    {
      "id": "a",
      "text": "أخطأ الجدول، لأنّ عدد السكّان يتضاعف بالقدر نفسه في كلّ فترة مهما كان طولها",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "b",
      "text": "اختلفت نقطة الانطلاق : يشمل النصّ أيضا تزايد السكّان بين 1950 و1975"
    },
    {
      "id": "c",
      "text": "صار عدد السكّان يتراجع بعد 1975، فنزل المضاعف من 4 إلى 2.6",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "يقيس النصّ مؤشّر الخصوبة، أي 4 أطفال لكلّ امرأة، ويقيس الجدول السكّان",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "المضاعف يتبع مدّة القياس : نحو 60 سنة في النصّ و35 سنة في الجدول. وليس في ذلك تراجع، فالعدد زاد بأكثر من 45 مليونا بين 1975 و2010. والنصّ يتحدّث عن عدد السكّان لا عن عدد الأطفال لكلّ امرأة.",
  "difficulty": 3
}
```

## MINOR

### m1. `cours.md` (ص 294)

Même figure, légende : le manuel écrit « أهمّ » ; sans ce mot, la carte paraît complète.

**Actuel** :
```text
<text x="424" y="640" font-size="11" fill="#111827">طريق</text>
```
**Remplacement** :
```text
<text x="415" y="640" font-size="11" fill="#111827">أهمّ الطرقات</text>
```

**Actuel** :
```text
<text x="222" y="640" font-size="11" fill="#111827">مطار</text>
```
**Remplacement** :
```text
<text x="209" y="640" font-size="11" fill="#111827">أهمّ المطارات</text>
```

**Actuel** :
```text
<text x="138" y="640" font-size="11" fill="#111827">ميناء</text>
```
**Remplacement** :
```text
<text x="127" y="640" font-size="11" fill="#111827">أهمّ الموانئ</text>
```

### m2. `cours.md` (ص 294)

Lecture de carte : ports et désenclavement absents, alors que la figure les montre.

**Actuel** :
```text
قراءة الخريطة : شبكة متباعدة تتركّز جنوبا ويكاد يخلو منها الشمال ؛
```
**Remplacement** :
```text
قراءة الخريطة : شبكة متباعدة تتركّز جنوبا ويكاد يخلو منها الشمال ؛ للبلدان الساحلية موانئها (نواذيبو، نواكشوط، دكار)، والطرقات تصل البلدان المنحبسة بموانئ خليج غينيا ؛
```

### m3. `cours.md` (ص 291)

Même figure.

**Actuel** :
```text
<text x="150" y="195" font-size="11" fill="#111827">السنغال</text>
```
**Remplacement** :
```text
<text x="146" y="205" font-size="11" fill="#111827">السنغال</text>
```

### m4. `cours.md` (ص 287)

Figure des migrations : nom posé sur son propre symbole. Même figure, légende : le manuel dit « أهمّ محطّات الهجرة غير الشرعيّة ».

**Actuel** :
```text
<text x="300" y="480" font-size="11" fill="#111827">أدرار</text>
```
**Remplacement** :
```text
<text x="306" y="481" font-size="11" fill="#111827">أدرار</text>
```

**Actuel** :
```text
<text x="376" y="572" font-size="11" fill="#111827">أغاداس</text>
```
**Remplacement** :
```text
<text x="379" y="575" font-size="11" fill="#111827">أغاداس</text>
```

**Actuel** :
```text
<text x="378" y="488" font-size="11" fill="#111827">سبهة</text>
```
**Remplacement** :
```text
<text x="373" y="487" font-size="11" fill="#111827">سبهة</text>
```

**Actuel** :
```text
<text x="381" y="442" font-size="11" fill="#111827">قابس</text>
```
**Remplacement** :
```text
<text x="381" y="446" font-size="11" fill="#111827">قابس</text>
```

**Actuel** :
```text
<text x="326" y="442" font-size="11" fill="#111827">الواد</text>
```
**Remplacement** :
```text
<text x="322" y="441" font-size="11" fill="#111827">الواد</text>
```

**Actuel** :
```text
<text x="155" y="756" font-size="11" fill="#111827">أهمّ محطّات العبور</text>
```
**Remplacement** :
```text
<text x="153" y="756" font-size="11" fill="#111827">أهمّ محطّات الهجرة</text>
```

### m5. `cours.md` (ص 287)

Lecture incomplète : valeur des flèches (règle 63) et flèche de 300 mille Guinée-Sénégal oubliées ; « غاو » du texte s'écrit « غاوة » sur la carte.

**Actuel** :
```text
وأعرض الأسهم من بلدان الساحل نحو كوت ديفوار وغانا ونيجيريا ؛ والمسالك السرّية تمرّ بأغاداس وغاو نحو طرابلس وقابس ومليلة ثم أوروبا.
```
**Remplacement** :
```text
وأعرض الأسهم (300 ألف في المفتاح) من بلدان الساحل نحو كوت ديفوار وغانا ونيجيريا، ومن غينيا نحو السنغال ؛ والمسالك السرّية تمرّ بأغاداس وغاو (غاوة في الخريطة) نحو طرابلس وقابس ومليلة ثم أوروبا.
```

### m6. `cours.md` (ص 291)

Lecture de carte réduite à une phrase : classes extrêmes non dites.

**Actuel** :
```text
قراءة الخريطة : التساقطات تتزايد من الشمال إلى الجنوب في أشرطة متوازية.
```
**Remplacement** :
```text
قراءة الخريطة : التساقطات تتزايد من الشمال إلى الجنوب في أشرطة متوازية : أقلّ من 20 مم في أقصى الشمال، وأكثر من 2000 مم في غينيا بساو. وحدود أصناف الخريطة غير حدود النصّ.
```

### m7. `cours.md` (ص 286)

Écart sans utilité pour l'élève (29.6 ou 29.3 : le total est multiplié par 2.6 dans les deux cas). Retirer le total de 1975 supprime la phrase et l'erreur ; l'écart reste dans les « Anomalies ».

**Actuel** :
```text
| المجموع أو المعدّل | 29.3 ثم 76.7 | 2.8% ثم 2.5% |
```
**Remplacement** :
```text
| المجموع (2010) أو المعدّل | 76.7 | 2.8% ثم 2.5% |
```

### m8. `cours.md` (ص 286)

Suite du précédent.

**Actuel** :
```text
 ؛ 2010-2015 تقديرات. ومجموع أسطر 1975 يعطي 29.6 لا 29.3 المطبوع.)
```
**Remplacement** :
```text
 ؛ 2010-2015 تقديرات.)
```

### m9. `cours.md` (ص 303، 35)

Écart à garder (l'élève risque de recopier la phrase du livre), mais en une ligne.

**Actuel** :
```text
(ويساويه بمجموع مساعدتها للبلدان النامية ؛ لا تكتب ذلك : درس الأدفاق المالية يجعلها أكثر من ثلث مساعدة عالمية قدرها 103 مليارات سنة 2005.)
```
**Remplacement** :
```text
(لا تنقل مساواته بمجموع مساعدتها للبلدان النامية : هي أكبر بكثير حسب درس الأدفاق المالية.)
```

### m10. `cours.md` (ص 289)

Liste de mesures tronquée : la libération de la femme manque (règle 28) ; rangement du livre dit de façon plus claire. Les deux dates de l'expérience sont à garder.

**Actuel** :
```text
تلقيح ومستشفيات ومدارس وتشجير وإعادة توزيع الأراضي. (تضعها الوثيقة مع الستّينات والسبعينات، فاكتب تاريخيها هي.)
```
**Remplacement** :
```text
حملات تلقيح، ومستشفيات ومدارس، وإجراءات لتحرير المرأة، وتشجير، وإعادة توزيع الأراضي على الفلّاحين. (يضعها الجدول في خانة الستّينات والسبعينات ؛ اكتب 1983-1987.)
```

### m11. `cours.md` (ص 289)

Nom du président écrit autrement que dans le livre et que dans le quiz.

**Actuel** :
```text
مالي (كيتا ثم تراوري)
```
**Remplacement** :
```text
مالي (كايتا ثم تراوري)
```

### m12. `cours.md` (ص 289)

Les 40 usines couvrent les présidences de Keita et de Traoré, pas les seules années 60.

**Actuel** :
```text
أقامت مالي في الستّينات مصانع حكومية صغيرة، ثم صارت الخوصصة هي السياسة.
```
**Remplacement** :
```text
أقامت مالي في الستّينات والسبعينات مصانع حكومية صغيرة، ثم صارت الخوصصة هي السياسة.
```

### m13. `cours.md` (ص 299)

La partie 2 du livre est traitée avant la partie 1 sans que le titre le dise.

**Actuel** :
```text
## 🏛️ II ـ نماذج تنمية وتعاون دولي
```
**Remplacement** :
```text
## 🏛️ II ـ التمهيد و2 : نماذج تنمية وتعاون دولي
```

### m14. `cours.md` (ص 290، 299)

Le cours dit que les programmes commencent après Le Caire (1994), puis cite le Niger dès 1978 et 1992 sans relever l'écart.

**Actuel** :
```text
مثال النيجر (الوثيقة 9) : تنظيم عائلي
```
**Remplacement** :
```text
مثال النيجر (الوثيقة 9)، وقد سبق ندوة القاهرة : تنظيم عائلي
```

### m15. `cours.md` (ص 290، 299)

Le livre explique le marché foncier presque absent par le statut de la terre, pas par la confusion des droits.

**Actuel** :
```text
2. **لذلك** يتردّد في البناء والاستثمار وتندر السوق العقارية.
```
**Remplacement** :
```text
2. **لذلك** يتردّد في البناء والاستثمار.
```

### m16. `cours.md` (ص 298)

« لأنّ » circulaire : le nom de la phase n'est pas la cause du recul de la mortalité.

**Actuel** :
```text
1. تراجعت الوفيات بسرعة، **لأنّ** هذا ما يميّز الطور الانتقالي الأوّل، وبقيت الولادات مرتفعة.
```
**Remplacement** :
```text
1. تراجعت الوفيات بسرعة وبقيت الولادات مرتفعة : هذا هو الطور الانتقالي الأوّل.
```

### m17. `cours.md` (ص 298)

Cause de la **fécondité** donnée comme cause de la croissance, sans attribution.

**Actuel** :
```text
نموّ طبيعي فوق 2% ؛ أسبابه الزواج المبكّر والتقاليد الإنجابية.
```
**Remplacement** :
```text
نموّ طبيعي فوق 2% ؛ خصوبة مرتفعة يردّها الكتاب إلى الزواج المبكّر والتقاليد الإنجابية.
```

### m18. `resume.md` (ص 298)

Même défaut dans le résumé.

**Actuel** :
```text
نموّ طبيعي فوق 2% ؛ السبب الزواج المبكّر والتقاليد الإنجابية.
```
**Remplacement** :
```text
نموّ طبيعي فوق 2% ؛ خصوبة مرتفعة يردّها الكتاب إلى الزواج المبكّر والتقاليد الإنجابية.
```

### m19. `cours.md` (ص 299)

« ساحلية » se lit « du Sahel » dans ce chapitre.

**Actuel** :
```text
جانب كبير منها نحو بلدان إفريقية مجاورة، ساحلية خاصة.
```
**Remplacement** :
```text
جانب كبير منها نحو بلدان إفريقية مجاورة، خاصّة المطلّة على المحيط.
```

### m20. `cours.md` (ص 258)

« شرح منّا » à tort : le livre définit les quartiers spontanés (note sur la favela). Seul cas trouvé dans les fiches des deux tomes ; les autres mentions sont justes.

**Actuel** :
```text
**الأحياء العفوية** (شرح منّا) : أحياء تنشأ دون تخطيط، بمساكن هشّة.
```
**Remplacement** :
```text
**الأحياء العفوية** (عن تعريف الفافيلا، ص 258) : أحياء غير منظّمة وفقيرة يرتبط ظهورها بالنزوح الريفي وأزمة السكن.
```

### m21. `cours.md` (ص 292)

Deux auteurs (لايزنغر وشميت), et les seize pays comprennent la Corne de l'Afrique.

**Actuel** :
```text
أصاب 16 بلدا (الوثيقة 16). ويحمّل الكاتب **الإنسان**
```
**Remplacement** :
```text
أصاب 16 بلدا من الساحل والقرن الإفريقي (الوثيقة 16). ويحمّل الكاتبان **الإنسان**
```

### m22. `cours.md` (ص 293)

Coquille.

**Actuel** :
```text
ضعيفة الاحتزان
```
**Remplacement** :
```text
ضعيفة الاختزان
```

### m23. `cours.md` (ص 301)

Exemple circulaire (« les mines sont là où est le minerai ») et phrase mal construite.

**Actuel** :
```text
المناجم في الصحراء **لأنّها** حيث الخامات، بعيدا عن الموانئ، **فـ**تطول المسافة وترتفع كلفة الإنتاج والنقل ضعيف.
```
**Remplacement** :
```text
تُستخرج الخامات من مناطق صحراوية بعيدة عن الموانئ، وشبكة النقل ضعيفة، **لذلك** ترتفع كلفة إنتاجها.
```

### m24. `cours.md` (ص 301)

La question 5 de 01-pratique cite « مشجّعة » : le mot manque au cours.

**Actuel** :
```text
وتغيّر وضع **موريتانيا** (حقل تنقيت) و**تشاد** (حقل دوبا) منذ 2003.
```
**Remplacement** :
```text
وصارت الآفاق «مشجّعة» في **موريتانيا** (حقل تنقيت) و**تشاد** (حقل دوبا)، المنتجتين للنفط منذ 2003.
```

### m25. `cours.md` (ص 295)

Recettes tunisiennes : ne pas les citer est juste (20649 millions pour 6758 mille touristes = 3055 dollars chacun, contre 380 au Sénégal), mais cela se dit. Mali et Niger manquent aussi.

**Actuel** :
```text
السنغال 866 ألف وافد (2006) مقابل 6758 ألف بتونس (2007) ؛
```
**Remplacement** :
```text
السنغال 866 ألف وافد ومالي 164 والنيجر 48 (2006)، مقابل 6758 ألفا بتونس (2007) ؛ قارن الأعداد لا المداخيل، فرقم مداخيل تونس المطبوع غير معقول ؛
```

### m26. `cours.md` (ص 301)

Maillon manquant de la chaîne du livre (bois, forêt, désertification), utile à la question 1 réécrite de 03-revision.

**Actuel** :
```text
(قطع الخشب يقلّص الغابات ؛
```
**Remplacement** :
```text
(قطع الخشب يقلّص الغابات، فتتعرّض مناطق عديدة للتصحّر ؛
```

### m27. `cours.md` (ص 291)

Figure des pluies : le fond gris des pays voisins déborde de la carte sur la légende.

**Actuel** :
```text
<g stroke="#374151" stroke-width=".6"><path fill="#f4c3a4" d="M462 722h18v12h-18z"/>
```
**Remplacement** :
```text
<path fill="#fff" d="M64 691h436v69h-436z"/><g stroke="#374151" stroke-width=".6"><path fill="#f4c3a4" d="M462 722h18v12h-18z"/>
```

### m28. `exercices/01-pratique.json` question 2 (ص 286)

Deux distracteurs absurdes : une partie plus grande que le tout, et une majorité de plus de 65 ans. Ils tombent sans lire les chiffres.

**Actuel** :
```text
عدد صغار النيجر يفوق عدد صغار العالم كلّه
```
**Remplacement** :
```text
يعيش بالنيجر قرابة نصف صغار العالم
```

**Actuel** :
```text
أغلب سكّان النيجر تجاوزوا سنّ الخامسة والستّين
```
**Remplacement** :
```text
نسبة المسنّين في النيجر أعلى بكثير منها في العالم
```

### m29. `exercices/03-revision.json` question 6 (ص 288)

« الوثيقة 6 » ne dit rien à qui répond sans le livre : nommer l'auteur.

**Actuel** :
```text
بماذا يفسّر كاتب الوثيقة 6 (سنة 2004) تزايد حدّة الهجرة غير الشرعية منذ التسعينات ؟
```
**Remplacement** :
```text
بماذا يفسّر إدريس الكنبوري، في نصّ من سنة 2004 يورده الكتاب، تزايد حدّة الهجرة غير الشرعية منذ التسعينات ؟
```

## Règles nouvelles

- Après l'extraction d'une carte, compter les symboles de chaque classe (avions, ports, gares) dans la figure et dans le manuel : un nombre différent est un BLOCKER.
- Avant d'écrire « أغلب » à propos d'une carte, comparer les surfaces de chaque couleur ; si l'encadré dit autre chose, attribuer chaque information à sa source.
- Un nom de ville est plus proche de son point que de tout autre : calculer la distance à tous les points de la carte.
- Une ligne de tableau écartée est nommée avec sa raison ; une ligne saine ne se retire pas en silence.
- Quand deux documents donnent un montant et sa part du produit, comparer les produits qu'ils impliquent avant de citer l'un ou l'autre.
- Avant d'appeler « تصحيح » une phrase du livre, chercher la lecture qui la rend juste ; si elle existe, écrire « شرح منّا ».
- Une cause absente du livre ne se comble pas par « لأنّ » : énoncer le fait seul.
- Une définition donnée dans une autre leçon du livre se cite avec sa page : chercher le terme dans toutes les fiches avant d'écrire « شرح منّا ».
