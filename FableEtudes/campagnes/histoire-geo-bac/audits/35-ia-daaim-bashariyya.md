# Audit — 35-ia-daaim-bashariyya (G16, manuel 206422P02 p. 184-194 ; glossaire p. 313 à 317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 8 MAJOR, 14 MINOR ; tous les remplacements sont prêts.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant toute clé et avant d'ouvrir le cours ; 30 réponses sur 30 conformes. Hésitations notées : pratique Q5 et Q6, devinées faute de données dans l'énoncé (M7) ; quiz Q4, révision Q1 et boss Q6, levées par les p. 191 et 192 et le doc 17.
Pages lues à l'image : tome 2, p. 155, 171, 175, 177, 181, 184 à 194, 210, 286 et 313 à 317 ; tome 1, p. 17, 32, 33, 57, 127 et 128. Les autres leçons et les chapitres 19 à 34 : recherche par mots et comparaison des énoncés, pas de relecture entière.
Chapitre livré (`controle.py`) : clé la plus longue 1/23 (4 %), la plus courte 3/23 (13 %).
Remplacements appliqués ensemble sur une copie hors dépôt : clé la plus longue 1/23 (4 %) selon `tranche`, 3/23 (13 %) en comptant les écarts d'un à trois signes ; la plus courte 3/23 (13 %) ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons` et `prettier --check` sans erreur ; à 390 px, page et douze tableaux sans débordement, carte relue.

## Les vérifications demandées

- **Tableaux et graphiques** : docs 1 à 3, 7 à 10, 15 à 17 et 19 conformes à l'image, valeur par valeur ; années et unités justes. Docs 11, 13, 14 et 18 : faits conformes, sauf M6.
- **Pyramide** (doc 5) : rapports des barres mesurés sur cinq tranches (30-34, 35-39, 45-49, 50-54, 85+), conformes au dessin ; la lecture 20 à 49 ans est juste, le manuel n'imprime aucune valeur.
- **Carte** (doc 4) : classes conformes pour les pays présents au tableau ; cercles à l'échelle de la légende à 3 % près (Allemagne, France, Royaume-Uni, Italie, Espagne). Défauts : M2.
- **Airbus et Volkswagen** (docs 6 et 12) : flèches, sites et pourcentages conformes.
- **Calculs refaits** : 4.5, 8.5, 30.5 et 9.5 ; 35 et 5 points ; 0.28 ; 4.375 et 9.69, rapport 2.21 ; 9 % et 8.75 % ; 1.30 et 0.85 ; 221.8 / 499.5 = 44 %.
- **Citations** : verbatim et attribuées. Immigration, vieillissement, natalité : mots du manuel, aucun jugement ajouté dans le cours ; une seule généralisation, en distracteur (m6).
- **Doublons** : aucun énoncé en double avec les chapitres 19 à 34 (comparaison automatique, puis recherche par mots-clés). La sous-traitance (révision Q6) est déjà interrogée au chapitre 20, sur une autre tâche. Pas d'empiètement sur G15, G17, G18.
- **Neuf notions** pour un plafond de huit, comme aux chapitres 33 et 34 : pas de correction demandée.

## Les points à trancher

| Point | Avis |
| --- | --- |
| Origine des flèches | la légende ne nomme que « أهمّ تيارات الهجرة » ; les départs tracés (Afrique du Nord, Atlantique, Balkans, Turquie, est) correspondent au cours : « قراءتنا » est juste, à garder |
| Périmètre 1995-2010 | tranché par la p. 175 : 25 pays jusqu'en 2005, 27 à partir de 2007 (M4) ; déduction, présentée comme telle |
| PME | à corriger, pas à reprendre (M5) |
| « شرح منّا » : التركّز المالي, التحالف المالي, تحويل الأنشطة, البنية الثنائية | quatre définitions justes, absentes du glossaire et des encadrés consultés ; seul le piège qui suit est à reprendre (m8) |
| Francfort 1955 ou 1995 | réel, sans arbitre ; le classement ne change pas (m3) |
| 25 millions = 5.5 % | explicable (m1) |
| IDE ¾ ou ⅔ | pas un écart (m2) |
| R&D 1.85 ou 1.9 | pas un écart (m4) |
| Programmes de 4 ans | vrai pour les six premiers, faux pour le septième : conduite claire, à garder ; boss Q3 donne les deux durées |
| Trop d'écarts signalés ? | oui, une douzaine ; après correction, trois deviennent des explications (population, 5.5 %, IDE), un est réduit (R&D), un disparaît (99 %) |
| Questions avec calcul | boss Q1, Q3, Q4, révision Q5, pratique Q1 et Q2 (soustractions) : 6 sur 30, sous le quart (règle 57) ; opérations toutes différentes |

**À ajouter aux « Anomalies » de `parts/G16.md`** : (audit 35) n° 7, périmètre éclairci par la p. 175 : 454 millions à 25 en 2004 et 490 à 27 en 2007, donc doc 1 à 25 pays jusqu'en 2005 et à 27 ensuite (déduction) ; n° 6, 25 / 454 = 5.5 % : le pourcentage correspond à la population à 25 de 2004, non à celle de 2008 ; n° 5, pas de contradiction : p. 193 stock sortant seul, p. 171 stocks sortants et entrants ensemble ; n° 16, 1.85 % arrondi donne 1.9 %, et la p. 155 dit « استقرّت » ; doc 2, 24100 « دولار » par habitant en 2008 est douteux, la p. 175 donnant 21429 euros en 2007 (10500 / 490) : ne pas interroger ; encadré p. 186, le chiffre d'affaires de 50 millions d'euros est un plafond ; doc 10, Francfort 1955 ici et 1995 p. 210, même source ; doc 4, dans le PDF vectoriel, le Luxembourg est brun olive hors légende et sans nom, la Slovénie d'un jaune plus clair que la classe « moins de 5 % », Malte nommée sans couleur, la Croatie jaune sans nom.

## BLOCKER

Aucun.

## MAJOR

### M1 — quiz Q1 : « FEADER » est demandé comme « اسم ورد في الدرس », mais ni FEADER ni FEAGA n'apparaît dans le cours, qui ne donne que les noms arabes (règle 5). La p. 193 imprime les deux sigles : les ajouter suffit, la question reste telle quelle.

`cours.md` — remplacer :

```
**الصندوقُ الأوروبي الفلاحي للضمان** و**الصندوقُ الأوروبي الفلاحي للتنمية الريفية** صندوقَ
```

par :

```
**الصندوقُ الأوروبي الفلاحي للضمان** (FEAGA) و**الصندوقُ الأوروبي الفلاحي للتنمية الريفية** (FEADER) صندوقَ
```

### M2 — carte des étrangers (p. 185). **La Slovénie est absente** : son tracé manque et sa place a la couleur de la mer, alors que le tableau la classe « أقلّ من 5% » ; le Luxembourg manque aussi. « بلجيكا » est écrite en France, « بحر الشمال » sur la Norvège, « هولندا » sur « المملكة المتحدة » ; le cadre de Chypre a disparu (règle 149) ; quatre pays du tableau n'ont pas de nom, dont la Lituanie, citée au boss Q5. Le cours ne dit rien de la Croatie (coloriée, non membre), du Luxembourg (couleur hors légende), de Malte (sans couleur) (règles 63, 150, 151). Tracés ajoutés : extraits du PDF vectoriel, même échelle que le croquis (1.44).

`cours.md` — remplacer :

```
<text x="158" y="137" text-anchor="middle" font-size="10.5" fill="#0369a1">بحر الشمال</text>
```

par :

```
<path d="M211.7 274.2 212.4 274.7 213.1 273.9 214 273.6 214.4 274.2 215.4 273.7 217.6 271.9 218 273.2 220.3 273 221.8 273.9 223.2 273.5 222.6 270.7 223.9 269.6 225.4 269.4 225.5 267.4 224.6 265.6 227.7 263.6 229 263.5 229 261.8 230.1 261.5 229.8 260 229.2 259.4 228.9 258.5 228.2 258.3 227.5 259.4 226.9 259 226.7 260 227.1 260.6 227.2 261.1 225.9 260.6 224.2 261 223.5 261.9 220.1 261.7 217 264.6 210.6 263.8 210.6 264.6 208.7 265.6 208.4 266.9 210.5 267.3 209.1 269.4 210.6 269.6 210.3 270.7 210.5 271.3 211.9 271.8 212.6 272.8 211.7 273.4 210.6 274 209.6 274.6 210.9 274.4 211.7 274.2Z" fill="#fef9c3" stroke="#64748b" stroke-width="0.6"/><path d="M160.1 231.3 160.1 230.3 158.8 229.6 158 228.5 157.8 227 157 226.4 155.4 228.2 155.1 230.1 155.8 231.3 155.4 232.6 156.2 233.6 156.9 233.8 157.8 233.5 159 233.5 159.1 233 160.1 231.3Z" fill="#a87716" stroke="#64748b" stroke-width="0.6"/><text x="142" y="139" text-anchor="middle" font-size="9" fill="#0369a1">بحر</text><text x="142" y="149" text-anchor="middle" font-size="9" fill="#0369a1">الشمال</text>
```

`cours.md` — remplacer :

```
<text x="108" y="180" text-anchor="middle" font-size="10.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">المملكة المتحدة</text>
```

par :

```
<text x="104" y="167" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">المملكة المتحدة</text>
```

`cours.md` — remplacer :

```
<text x="238" y="120" text-anchor="middle" font-size="10.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">إستونيا</text>
```

par :

```
<path d="M252 118 L267 125" stroke="#0f172a" stroke-width="0.8" fill="none"/><text x="239" y="120" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">إستونيا</text>
```

`cours.md` — remplacer :

```
<text x="118" y="237" text-anchor="middle" font-size="10.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بلجيكا</text>
```

par :

```
<text x="146" y="226" text-anchor="middle" font-size="8.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">بلجيكا</text>
```

`cours.md` — remplacer :

```
<text x="140" y="187" text-anchor="middle" font-size="10.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">هولندا</text>
```

par :

```
<text x="147" y="189" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">هولندا</text>
```

`cours.md` — remplacer :

```
<text x="299" y="376" text-anchor="middle" font-size="10.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">قبرص</text>
```

par :

```
<text x="299" y="381" text-anchor="middle" font-size="10.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">قبرص</text><path d="M312 378 L329 378" stroke="#0f172a" stroke-width="0.8" fill="none"/><rect x="326" y="371" width="13.5" height="12" stroke="#0f172a" stroke-width="0.8" fill="none"/><text x="265" y="171" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">ليتوانيا</text><text x="220" y="233" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">تشيكيا</text><text x="253" y="242" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">سلوفاكيا</text><text x="264" y="263" text-anchor="middle" font-size="9" fill="#0f172a" stroke="#ffffff" stroke-width="2.6" paint-order="stroke">المجر</text>
```

`cours.md` — remplacer :

```
**انتبه للتاريخ :** الخريطة لسنة 2003
```

par :

```
**ما لا يشرحه مفتاح الخريطة :** الدنمارك وكرواتيا ملوّنتان دون اسم، وكرواتيا (أصفر) ليست من أعضاء اتحاد الكتاب ؛ واللكسمبورغ دون اسم، بلون بنّي مخضرّ غير موجود في المفتاح ؛ وسلوفينيا بأصفر أفتح قليلا من فئة «أقلّ من 5%» التي وضعناها فيها ؛ ومالطة مذكورة بالاسم دون لون. وقبرص داخل إطار لأنّ موقعها الحقيقي أبعد شرقا.

**انتبه للتاريخ :** الخريطة لسنة 2003
```

### M3 — `cours.md`, I ـ 3 : « الهجرة تعطي من النموّ أكثر من الولادات (0.1%) » est faux. 0.1 % est l'accroissement **naturel** (p. 184), naissances moins décès, comme le cours le définit dix lignes plus haut.

`cours.md` — remplacer :

```
الهجرة (0.18%) تعطي من النموّ أكثر من الولادات (0.1%).
```

par :

```
الحاصل الهجري (0.18%) يسهم في النموّ أكثر من النموّ الطبيعي (0.1%)، والنموّ الطبيعي ولادات ناقص وفيات لا ولادات فقط.
```

### M4 — série de population 1995-2010 (p. 184) : le cours dit de ne pas y lire un effet d'élargissement, alors que la p. 175 permet de trancher (règle 135) : 454 millions à 25 en 2004, bien placé entre 451 (2000) et 459.5 (2005), et 490 à 27 en 2007, chiffre identique au doc 1. Hausse de 2005 à 2007 : 30.5 millions, contre environ 1.7 million par an de 2000 à 2005. C'est ce saut que la pratique Q1 interroge.

`cours.md` — remplacer :

```
وهي لا تذكر عدد الأقطار المحسوبة : اتحاد 1995 كان بـ15 عضوا وسكّانه 371.5 مليونا (ص 175)، أقلّ من 446.5. فلا تقرأ الفارق بين السنتين على أنّه أثر التوسيع، واكتب كلّ عدد بسنته.
```

par :

```
وهي لا تذكر عدد الأقطار المحسوبة، لكنّ جدول التوسيع (ص 175) يساعد على فهمها : 454 مليونا في اتحاد الـ25 سنة 2004، و490 في اتحاد الـ27 سنة 2007، و371.5 فقط في اتحاد الـ15 سنة 1995. فأعداد 1995 إلى 2005 تخصّ على الأرجح الأقطار الـ25 نفسها، وأغلب القفزة بين 2005 و2007 يأتي من انضمام رومانيا وبلغاريا (استنتاج منّا).
```

`exercices/01-pratique.json` — remplacer :

```
والأرقام لا تقول سبب الزيادة، ولم يتضاعف العدد.
```

par :

```
والأرقام وحدها لا تقول السبب (يذكر الدرس انضمام رومانيا وبلغاريا سنة 2007)، ولم يتضاعف العدد.
```

### M5 — définition des PME : reprise telle quelle, elle enseigne qu'une PME fait 50 millions d'euros de chiffre d'affaires ; une entreprise de 2 millions n'en serait pas une. Il faut dire l'imprimé, le juste et quoi écrire (règle 109). Le plafond est celui de la recommandation de la Commission de 2003 (connaissance extérieure au manuel, donc « تصحيح منّا »).

`cours.md` — remplacer :

```
أقلّ من 250 عاملا، مع رقم معاملات سنوي قدره 50 مليون يورو كما يطبعه إطار الكتاب ؛ ويُعتمد
```

par :

```
أقلّ من 250 عاملا، ورقم معاملات سنوي لا يتجاوز 50 مليون يورو. ويطبع إطار الكتاب «ويبلغ رقم معاملاتها السنوي 50 مليون يورو» : المقصود سقف، لا مبلغ مضبوط (تصحيح منّا) ؛ ويُعتمد
```

### M6 — réformes de la PAC (doc 14, p. 189, visé par la consigne 2 de la p. 190) : liste abrégée (règle 28). Il manque les quotas laitiers, le plafond garanti, la santé animale, le paiement unique, et surtout la **protection de l'environnement dès 1992** : le `::: verifie` la présente comme ce qui distingue 2003.

`cours.md` — remplacer :

```
يبدأ الإصلاح بالكمّيات (1984)، ثم بالإنفاق (1988 : ارتفعت كلفته بحدّة بين 1970 و1985 بسبب اقتناء الفوائض)، ثم بنوع الدعم (1992 : دعم الدخل، تحدّده المساحة أو عدد المواشي)، ثم بالريف وسلامة المنتجات (1999)، وأخيرا بفصل المساعدة عن حجم الإنتاج وربطها بحماية البيئة (2003).
```

par :

```
- **1984 :** إزالة الفوائض برقابة كمّية : حصص لإنتاج الحليب، ومقدار أقصى مضمون في المنتجات الأخرى.
- **1988 :** التحكّم في الإنفاق، وقد ارتفعت كلفته بحدّة بين 1970 و1985 نتيجة اقتناء الفوائض.
- **1992 :** تعويض دعم الأسعار بدعم الدخل (حسب المساحة أو عدد المواشي)، والتركيز على حماية البيئة.
- **1999 :** تدعيم التنمية الريفية، وتدابير لسلامة المنتجات النباتية والصحّة الحيوانية.
- **2003 :** فصل المساعدات عن حجم الإنتاج، ومعلوم وحيد حسب المستغلّات، مشروط بالمحافظة على البيئة، وتدعيم التنمية الريفية.
```

`cours.md` — remplacer :

```
1992 عوّض دعم الأسعار بدعم الدخل، و2003 فصل قيمة المساعدة عن حجم الإنتاج وربطها بشروط بيئية.
```

par :

```
1992 عوّض دعم الأسعار بدعم الدخل، و2003 فصل قيمة المساعدة عن حجم الإنتاج. والبيئة حاضرة في الإصلاحين : هدف سنة 1992، وشرط للحصول على المساعدة سنة 2003.
```

### M7 — trois questions sans leurs données (pratique Q5 et Q6, révision Q4) : flèches et pourcentages à restituer de mémoire, contre la règle « l'énoncé contient toute donnée dont la question a besoin ». C'est là que la résolution à l'aveugle a dû deviner (pratique Q5 et Q6). Données ajoutées, tâche de lecture conservée.

`exercices/01-pratique.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "خطاطة آرباص : من براوتون إلى همبورغ، ومن برام إلى نانت ثم تولوز، ومن خيتافي إلى تولوز، ومن الولايات المتحدة إلى برام وتولوز، موقع التركيب النهائي. ماذا تبيّن؟",
  "options": [
    {
      "id": "a",
      "text": "يصنع كلّ قطر أوروبي طائرته الكاملة في مصانعه",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "تتوزّع المراحل على أقطار ثم تُجمع في موقع واحد"
    },
    {
      "id": "c",
      "text": "تتولّى همبورغ التركيب النهائي بعد براوتون",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "تُصنع المكوّنات كلّها داخل أقطار الاتحاد الأوروبي وحده",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "correctOption": "b",
  "explanation": "الأسهم تنطلق من عدّة مواقع ويصل أغلبها إلى تولوز، موقع التركيب النهائي. وهمبورغ مكان تركيب لا أكثر، وتأتي مكوّنات من الولايات المتحدة، وهي خارج الاتحاد.",
  "difficulty": 1
}
```

`exercices/01-pratique.json`, question 6 entière — remplacer par :

```json
{
  "type": "multi",
  "prompt": "حصص فلكسفاغن في شركات أخرى (الوثيقة 12) : سكانيا 18.7%، فلكسفاغن فاو 40%، س.ف.دابليو 50%، أودي 99%، سيات 100%. اختر كلّ شركة لا تملك فيها أغلبية رأس المال.",
  "options": [
    {
      "id": "a",
      "text": "سكانيا (السويد)"
    },
    {
      "id": "b",
      "text": "فلكسفاغن فاو (الصين)"
    },
    {
      "id": "c",
      "text": "سيات (إسبانيا)"
    },
    {
      "id": "d",
      "text": "س.ف.دابليو (الصين)"
    },
    {
      "id": "e",
      "text": "أودي (ألمانيا)"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "b",
      "d"
    ]
  },
  "explanation": "الأغلبية أكثر من النصف : سكانيا وفاو دونه، وس.ف.دابليو نصف بالضبط فلا أغلبية فيها. أمّا أودي (99%) وسيات (100%) فتملك فلكسفاغن أغلبية رأسمالهما أو كلّه.",
  "difficulty": 1
}
```

`exercices/03-revision.json`, question 4 entière — remplacer par :

```json
{
  "prompt": "رأسمال أيدس (الوثيقة 11) : 60.4% للفرنسيين والألمان مناصفة، و5.5% لإسبانيا، و34.1% في البورصات. أيّ قراءة صحيحة؟",
  "options": [
    {
      "id": "a",
      "text": "لا قطر يملك وحده أغلبية رأس المال"
    },
    {
      "id": "b",
      "text": "يملك الفرنسيون وحدهم 60.4% من رأس المال",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "أغلب رأس المال متداول في البورصات",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "حصّة إسبانيا تعادل حصّة الألمان",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "a",
  "explanation": "60.4% مناصفة تعني 30.2% لكلّ من الفرنسيين والألمان، فلا يبلغ أيّ قطر النصف وحده. و34.1% في البورصات ليست أغلبية، و5.5% لإسبانيا بعيدة عن حصّة الألمان.",
  "difficulty": 2
}
```

### M8 — `04-defi.json` Q4 et Q6 ne raisonnent pas (règles 9, 16, 22). Q4 : la thèse porte sur « التجديد » et la clé est la seule option à reprendre ce mot. Q6 : « أسباب داخلية محضة », et la clé est la seule option qui nomme un acteur extérieur. Deux nouvelles questions : liste partielle prise pour un tout, part prise pour un montant.

`exercices/04-defi.json`, question 4 entière — remplacer par :

```json
{
  "prompt": "يعرض جدول 2006 ستّة بنوك من الاتحاد، ثلاثة منها بريطانية، ويعدّ النصّ عشرة ضمن العشرين الأولى في العالم. يقول تلميذ: «إذن نصف هذه العشرة بريطاني». ما الحكم؟",
  "options": [
    {
      "id": "a",
      "text": "صحيح، فستّة بنوك من عشرة تكفي لتمثيلها كلّها",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "b",
      "text": "غير مثبت، فالجدول لا يعرض الأربعة الباقية"
    },
    {
      "id": "c",
      "text": "خاطئ، فمقرّ HSBC كان في هونغ كونغ",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "صحيح، فالبنوك البريطانية أعلى مرتبة في الجدول",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "b",
  "explanation": "الجدول قائمة جزئية : ثلاثة من ستّة معروفة، ولا نعلم بلد الأربعة الباقية، فالنسبة على العشرة مجهولة. وHSBC بنك بريطاني حسب الجدول نفسه، والمرتبة لا تدلّ على عدد البنوك.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "حصّة السياسة الفلاحية من ميزانية الاتحاد 45% سنة 2007 و35% سنة 2013 (تقدير). يقول تلميذ: «إذن ينخفض المبلغ المخصّص للفلاحة حتما». ما الردّ الأدقّ؟",
  "options": [
    {
      "id": "a",
      "text": "صحيح، فالحصّة والمبلغ يتغيّران دائما معا",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "b",
      "text": "لا يلزم ذلك، فالأمر مرتبط بحجم الميزانية"
    },
    {
      "id": "c",
      "text": "خاطئ، لأنّ نصيب الريف يرتفع من 20% إلى 25%",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "صحيح، لأنّ دعم السوق ينزل من 80% إلى 75%",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "b",
  "explanation": "45% و35% حصّتان لا مبلغان : إن كبرت الميزانية الجملية قد يثبت المبلغ أو يرتفع رغم تراجع الحصّة. أمّا نصيبا الريف ودعم السوق فيصفان توزيع المبلغ داخل السياسة الفلاحية، لا حجمه.",
  "difficulty": 3
}
```

## MINOR

### m1 — 25 millions et 5.5 % (p. 192) : l'écart s'explique. 25 / 454 = 5.5 %, soit la population à 25 de 2004 (p. 175) ; 25 / 499.5 = 5.0 %. Le cours laisse aussi confondre effectif présent et arrivées annuelles (règle 121).

`cours.md` — remplacer :

```
**الوافدون :** **25 مليونا** سنة 2008، يقول النصّ إنّهم 5.5% من السكّان (بحسابنا على قرابة 500 مليون نحو 5%، فاذكر العدد). وتستقطب الهجرة سنويا قرابة **مليوني** وافد (دون ذكر السنة) ؛ وهو عدد قادمين، أمّا الحاصل فيطرح المغادرين.
```

par :

```
**الوافدون :** يعدّ الاتحاد **25 مليون** مهاجر وافد سنة 2008، أي 5.5% من السكّان حسب النصّ. والنسبة توافق 454 مليونا، سكّان اتحاد الـ25 سنة 2004 (ص 175) ؛ أمّا على قرابة 500 مليون فهي نحو 5%. اذكر إذن العدد بسنته. وهذا عدد المقيمين ؛ أمّا القادمون كلّ سنة فقرابة **مليونين** (دون ذكر السنة)، والحاصل يطرح منهم المغادرين.
```

### m2 — IDE, ¾ ou ⅔ : pas de contradiction. P. 193 : stock **sortant** seul ; p. 171 : stocks sortants **et** entrants ensemble.

`cours.md` — remplacer :

```
أكبره في **الخدمات** (ثلاثة أرباع قيمته حسب النصّ، وقرابة الثلثين حسب درس المكانة العالمية ص 171 : اكتب «الجزء الأكبر»)
```

par :

```
ثلاثة أرباع قيمته في **الخدمات** (وقرابة الثلثين في درس المكانة العالمية، ص 171، لأنّه يجمع الصادر والوارد معا)
```

### m3 — capitalisation de Francfort, 1955 (p. 187) ou 1995 (p. 210) : écart réel, même source, sans troisième chiffre dans le manuel. La conclusion tient dans les deux cas (règle 74) : le dire vaut mieux que « لا تبن حجّتك عليها ». Une ligne vide sépare aussi la note de HSBC.

`cours.md` — remplacer :

```
**رقم يختلف :** رسملة فرنكفورت 1955 في الجدول الآتي و1995 في جدول درس الميغالوبوليس (ص 210)، من المصدر نفسه : لا تبن حجّتك عليها.
```

par :

```
**رقم يختلف :** رسملة فرنكفورت 1955 في الجدول الآتي و1995 في درس الميغالوبوليس (ص 210)، من المصدر نفسه. اكتب «قرابة 2000 مليار دولار» : ترتيبها لا يتغيّر، بعد لندن ومدريد وقبل ميلانو.
```

(Laisser une ligne vide avant ce paragraphe.)

### m4 — R&D 1.85 % (2007) et 1.9 % (2003) : pas d'écart, 1.85 arrondi donne 1.9, et la p. 155 parle elle-même de stabilité (« استقرّت »). « 99% » : remarque sans utilité, retirée.

`cours.md` — remplacer :

```
مجموع الحصص الثلاث 99%. ويقول النصّ إنّ حصّة النفقات من الناتج ارتفعت في السنوات الأخيرة، لكنّ درس القوّة الإنتاجية (ص 155) يعطي 1.9% سنة 2003 : اذكر القيمة بسنتها ولا تكتب أنّها ارتفعت بين السنتين.
```

par :

```
ويقول النصّ إنّ حصّة النفقات من الناتج ارتفعت في السنوات الأخيرة ؛ لكنّ 1.85% سنة 2007 تكاد تساوي 1.9% سنة 2003 (درس القوّة الإنتاجية، ص 155) : اكتب أنّها مستقرّة بين السنتين.
```

### m5 — 24100 dollars par habitant (p. 184), dans un retenir et dans le résumé : la p. 175 donne 10500 milliards d'euros pour 490 millions, soit 21429 **euros** en 2007 ; l'euro valant alors nettement plus qu'un dollar (connaissance extérieure), l'unité « دولار » est douteuse. Garder la valeur dans le tableau du doc 2, pas ailleurs (règle 40).

`cours.md` — remplacer :

```
80% حضر، دخل للفرد 24100 دولار (2008) : سوق استهلاكية ضخمة.
```

par :

```
80% حضر، ودخل مرتفع للفرد : سوق استهلاكية ضخمة.
```

`resume.md` — remplacer :

```
80% حضر ؛ 24100 دولار للفرد (2008) ؛ إشهار
```

par :

```
80% حضر ؛ ناتج مرتفع للفرد ؛ إشهار
```

### m6 — quiz Q2, option d : comparaison entre immigrés et autochtones que rien dans le cours ne permet d'écarter (règle 33), et généralisation sur un groupe.

`quiz.json` — remplacer :

```
المهاجرون أقلّ خصوبة من المحلّيين
```

par :

```
أغلب سكّان الاتحاد صاروا من المسنّين
```

### m7 — quiz Q4, explication : « الثلاثة الأولى » cite le rang des options (règle 53).

`quiz.json` — remplacer :

```
الثلاثة الأولى يعرضها النصّ مشاكل. أمّا
```

par :

```
الاندماج وغياب السياسة الموحّدة وكلفة المسنّين يعرضها النصّ مشاكل. أمّا
```

### m8 — `::: piege` de II ـ 3 : « شراء حصّة محدودة… تحالف » contredit l'exemple du manuel, Volkswagen, qui détient 100 % de Seat, Bentley et Skoda et reste rangé sous « تحالف مالي » (p. 188, 193).

`cours.md` — remplacer :

```
دمج شركتين في واحدة **تركّز مالي** ؛ وشراء حصّة محدودة من شركة أخرى، مثل سكانيا، **تحالف** لا اندماج.
```

par :

```
دمج شركات في واحدة، مثل أيدس، **تركّز مالي**. أمّا فلكسفاغن فيقدّمها الكتاب مثالا على **التحالف** وإن بلغت حصّتها 100% في بعض الشركات : اتبع تصنيفه.
```

### m9 — révision Q6 : « إلغاء منافسة الأجانب » et « دعم فلاحي » s'éliminent d'office (règle 16).

`exercices/03-revision.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "مؤسّسة صغرى بالاتحاد تنتج قطعا لشركة كبرى بعقد مقاولة ساندة. ما الذي تضمنه هذه العلاقة للشركة الكبرى؟",
  "options": [
    {
      "id": "a",
      "text": "امتلاك أغلب رأسمال المؤسّسة المورّدة",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "الضغط على كلفة الإنتاج"
    },
    {
      "id": "c",
      "text": "نقل مصانعها إلى خارج الاتحاد",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "دعم الصندوق الأوروبي للتنمية الإقليمية",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "b",
  "explanation": "تعرّف مصطلحات الكتاب المقاولة الساندة بأنّها إنتاج لحساب شركة كبرى بعقد، يضمن لها الضغط على الكلفة. وامتلاك رأس المال تركّز أو تحالف، ونقل المصانع إعادة توطين، ودعم الصندوق تنتفع به المؤسّسات الصغرى والمتوسّطة.",
  "difficulty": 2
}
```

### m10 — défi Q3 : l'appartenance à l'Union doit être datée, la Tchéquie et la Slovénie n'étant membres que depuis 2004.

`exercices/04-defi.json` — remplacer :

```
لا يقف عند حدود الاتحاد». اختر
```

par :

```
لا يقف عند حدود الاتحاد (27 عضوا سنة 2007)». اختر
```

`exercices/04-defi.json` — remplacer :

```
أمّا إسبانيا وتشيكيا وسلوفينيا فأعضاء، فترابطها
```

par :

```
أمّا إسبانيا وتشيكيا وسلوفينيا فأعضاء سنة 2007، فترابطها
```

### m11 — révision Q2 : l'explication parle des « موقّعي الاتفاقية », que le cours ne nomme pas (p. 313).

`cours.md` — remplacer :

```
أُبرمت في جوان 1985، وتلغي
```

par :

```
أُبرمت في جوان 1985 بين ألمانيا وفرنسا وهولندا وبلجيكا واللكسمبورغ، وتلغي
```

### m12 — tableau des banques : le manuel dit « القيمة التجارية » (p. 187).

`cours.md` — remplacer :

```
| بنك (2006) | البلد | القيمة (مليار دولار) |
```

par :

```
| بنك (2006) | البلد | القيمة التجارية (مليار دولار) |
```

### m13 — tableau du doc 17 collé au paragraphe : ligne vide.

`cours.md` — remplacer :

```
عن الولايات المتحدة واليابان.
| مؤشّرات 2007
```

par :

```
عن الولايات المتحدة واليابان.

| مؤشّرات 2007
```

### m14 — révision Q3 : « بحث » figure dans l4 et dans r2 et donne la paire ; le manuel dit « عدم التكافؤ بين الأقطار الأعضاء » (p. 194).

`exercices/03-revision.json` — remplacer :

```
تفاوت بين الأقطار في البحث
```

par :

```
عدم تكافؤ بين الأقطار الأعضاء
```

## Règles nouvelles

- (audit 35) Une série dont le périmètre n'est pas dit se compare, année par année, au tableau des élargissements ou des membres : une valeur commune ou bien encadrée révèle le nombre de pays, et un saut peut n'être qu'une entrée de membres.
- (audit 35) Un pourcentage qui ne tombe pas juste sur le total de son année se teste sur les totaux des années voisines et des autres périmètres avant d'être dit faux.
- (audit 35) Sur une carte refaite, contrôler que chaque pays du tableau a son propre tracé : un pays oublié prend la couleur de la mer sans qu'aucun contrôle ne le signale.
- (audit 35) Un taux d'accroissement naturel n'est jamais appelé « naissances » : c'est un solde, naissances moins décès.
- (audit 35) Un sigle employé dans une question figure dans le cours sous la même forme, à côté du nom arabe.
- (audit 35) Un seuil légal imprimé comme une valeur exacte (« يبلغ 50 مليون ») se rend comme un plafond, avec « تصحيح منّا ».
