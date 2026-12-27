# Audit — 36-ia-majal (G17, manuel 206422P02 p. 195-206 ; glossaire p. 313 à 317)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 5 MAJOR, 10 MINOR ; tous les remplacements sont prêts et testés ensemble.
**Résolution à l'aveugle faite** : 30 questions résolues par écrit avant le cours, les clés et les explications ; 29 réponses sur 30 conformes. L'écart, quiz Q2, est un défaut de la question (B1).
Pages lues à l'image : tome 2, p. 170, 195 à 206, 213, 215, 242 et 313 à 317. Chapitres 30 à 35 et 37 : énoncés comparés, pas de relecture entière.
Chapitre livré (`controle.py`) : clé la plus longue 1/24 (4 %), la plus courte 2/24 (8 %).
Remplacements appliqués ensemble sur une copie hors dépôt : clé la plus longue 0/24, la plus courte 4/24 (17 %), lettres 6/6/6/6 ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict-lessons --strict`, `auditLesson` et `prettier --check` sans erreur ; à 390 px, page et onze tableaux sans débordement, aucune étiquette hors cadre ni superposée.

## Les vérifications demandées

- **Relief** (doc 1) : étiquettes testées dans leur couleur ; seul « سهل البو » est mal placé (m9).
- **Climats** (doc 2) : stations et flèches conformes ; m8.
- **Ports** (doc 10) : 39 cercles justes, un inventé (M1). Traits de rappel à 390 px : Rotterdam, Hambourg et Anvers touchent bien leur cercle.
- **Réseaux** (doc 14) : cinq classes conformes, la sixième oubliée (M2).
- **Métropoles** (doc 17) : toutes les positions sont justes ; une taille fausse (m9).
- **Schéma des deux modèles** : conforme au texte de la p. 206 ; lisibilité (m9).
- **Tableaux** (docs 3 à 6, 8, 9, 11), textes (docs 7, 13, 18 à 20), synthèse et glossaire : conformes.
- **Calculs refaits** : 27 - 22 = 5 ; 49 % ; 51.9 % ; 57.0, 61.9 et 61.7 % ; 79.7 % ; +9.6, +7.6 et +17.3 ; 99.5 ; 93.4 et 96.2 ; 7.5 % ; 17.9 %. Doc 4 : chaque colonne fait 100.
- **Dates et périmètres** : Royaume-Uni membre, dit en tête du cours ; projets dits « مبرمج » ; années présentes, sauf défi Q4 (m10).
- **Doublons** : un seul, avec le chapitre 37 (m10).
- **Neuf notions** pour un plafond de huit, comme aux chapitres 33 à 35 : pas de correction demandée.

## Les points à trancher

| Point | Avis |
| --- | --- |
| Poids de `cours.md` | 203 Ko, ramené à 130 Ko (M5) ; 100 Ko demanderait de déformer les côtes, le texte seul pesant 40 Ko |
| Contour partagé | impossible : le filtre SVG du moteur refuse `use` et `href` |
| 170 ou 179 M ha | pas un écart (m1) |
| Nucléaire et renouvelables | lignes inversées, « تصحيح منّا » (M3) |
| 60 % en 2008 | sans doute la ligne du gaz ; écrire 53.8 % en 2006 (m2) |
| Carte 12 | inexpliquée ; suivre le texte (m3) |
| Milan, Francfort, Luxembourg | la p. 215 confirme la carte pour les deux premières (m4) |
| Sonnblick, Elbe, Valentia | corrections justes, raccourcies (m6) |
| Discordance en question, retenir ou résumé | une question (défi Q5, aéroports) et un `retenir` (170 M ha) : retirés |

**À ajouter aux « Anomalies » de `parts/G17.md`** : (audit 36) n° 1, la p. 215 classe Francfort européenne et Milan nationale, comme la carte ; le Luxembourg reste sans arbitre ; n° 2, inversion à dire comme « تصحيح منّا » : nucléaire 24 puis 29 % de la production et 14 % de la consommation, renouvelables 9 puis 15 % et 5 puis 7 % ; n° 3, « 60 % » vient probablement de la ligne du gaz (60,8 % en 2006) : faire écrire 53,8 % en 2006 ; n° 7, classes de la carte 12 incompatibles avec la p. 213 (Heathrow 43 millions en 1990, 65,9 en 2009) : ne citer aucune valeur ; n° 8, deux mesures différentes (terres cultivables sans date, surface utilisée en 2008) ; p. 205, « الأعلى في العالم » pour l'urbanisation est contredit par la p. 242 (Brésil 83,5 % en 2008) ; doc 10, la Suisse a la couleur des membres, la Roumanie et la Bulgarie sont en gris ; doc 14, la légende a deux classes fluviales, l'axe multimodal étant le Danube après Budapest et la Save.

## BLOCKER

### B1 — quiz Q2

Deux réponses défendables. L'énoncé demande une plaine « رسوبي » ; la clé est « حوض لندن », mais la plaine du Pô, « فيضية », est aussi faite de sédiments, et la définition du cours (« تراكمت فيه طبقات من الرواسب ») lui convient. C'est la seule réponse manquée à l'aveugle. Nouvelle question sur le caractère côtier et étroit, qui n'a qu'une réponse ; définition resserrée.

`cours.md` — remplacer :

```
**سهل رسوبي** (شرح منّا) : سهل تراكمت فيه طبقات من الرواسب.
```

par :

```
**سهل رسوبي** (شرح منّا) : سهل في حوض منخفض ملأته رواسب قديمة متراكمة، لا فيضان النهر الحالي.
```

`quiz.json`, question 2 entière — remplacer par :

```json
{
  "prompt": "يميّز الدرس بين سهول فيضية وأخرى رسوبية وثالثة ساحلية. أيّ سهل يصفه بأنّه ساحلي خصب لكنّه ضيّق؟",
  "options": [
    {
      "id": "a",
      "text": "سهل البو",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "الحوض الباريسي",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "سهل الأندلس"
    },
    {
      "id": "d",
      "text": "سهل أوروبا الشمالية",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "c",
  "explanation": "سهل الأندلس مثال السهول الساحلية الضيّقة في المناطق المتوسّطية ؛ وسهل البو فيضي، والحوض الباريسي وسهل أوروبا الشمالية رسوبيان.",
  "difficulty": 1
}
```

## MAJOR

### M1 — carte des ports

**un port inventé**. Le livre (doc 10, vectoriel) a 24 ports de la classe 20-40, le croquis en a 25 : le cercle (199.1 ; 199.0) n'existe pas dans le PDF. Les 39 autres sont justes à 0.15 unité près. En plus, « البحر المتوسّط » couvre le port de Cagliari, l'Atlantique n'est pas nommé, et les couleurs des terres ne sont pas expliquées (Suisse coloriée comme un membre dans le livre).

`cours.md` — supprimer :

```
<circle cx="199.1" cy="199.0" r="3.8" fill="#fde047" stroke="#0f172a" stroke-width="0.7"/>
```

`cours.md` — remplacer :

```
<text direction="rtl" x="130" y="250" text-anchor="middle" font-size="11" fill="#0369a1" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">البحر المتوسّط</text>
```

par :

```
<text direction="rtl" x="112" y="254" text-anchor="middle" font-size="11" fill="#0369a1" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">البحر المتوسّط</text><text direction="rtl" x="44" y="163" text-anchor="middle" font-size="11" fill="#0369a1" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">المحيط الأطلنطي</text>
```

`cours.md` — remplacer :

```
ومن موانئ الجنوب مرسيليا وجنوة والخاسيراس.
```

par :

```
ومن موانئ الجنوب مرسيليا وجنوة والخاسيراس. اليابسة الملوّنة بالأصفر أقطار الاتحاد سنة 2004 (25)، ومعها سويسرا ملوّنة في الكتاب رغم أنّها ليست عضوا ؛ ورومانيا وبلغاريا بالرمادي لأنّهما انضمّتا سنة 2007.
```

### M2 — carte des réseaux (doc 14)

**axe Rhin-Danube coupé**. Le livre a une sixième classe, l'axe fluvial multimodal (Danube après Budapest et Save), que le croquis a oubliée ; la ligne s'arrête au sud de Budapest et reprend plus loin, alors que le texte dit « من هولندا إلى البحر الأسود ». Tracé extrait du PDF vectoriel, échelle vérifiée sur Budapest, Lisbonne et Rome (1.10).

`cours.md` — remplacer :

```
<path d="M310 324 L334 324" stroke="#9ca3af" stroke-width="2" fill="none"/>
```

par :

```
<path d="M310 324 L334 324" stroke="#9ca3af" stroke-width="2" fill="none"/><path d="M224 159 228 163 235 165 242 166 262 165 269 166 273 168 278 171M243 153 244 158 254 163 258 166" fill="none" stroke="#7c3aed" stroke-width="2.2"/><path d="M140 324 L164 324" stroke="#7c3aed" stroke-width="2.6" fill="none"/><text direction="rtl" x="74" y="328" text-anchor="middle" font-size="11" fill="#0f172a">محور نهري متعدّد الأنماط</text>
```

`cours.md` — remplacer :

```
ومحور نهري **الراين–الدانوب** من هولندا إلى البحر الأسود ؛
```

par :

```
ومحور نهري **الراين–الدانوب** من هولندا إلى البحر الأسود، جزؤه الأوسط (الدانوب بعد بودابست ورافده السافا) بلون آخر لأنّ مفتاح الكتاب يصنّفه محورا نهريا متعدّد الأنماط ؛
```

### M3 — doc 4, nucléaire et renouvelables

Le cours laisse l'élève devant deux lignes suspectes sans lui dire quoi écrire. L'inversion est à dire comme « تصحيح منّا » : en 2006 le nucléaire valait près de 29 % de la production et 14 % de la consommation de l'UE, les renouvelables près de 15 % et 7 % (connaissance extérieure au manuel, non vérifiée en ligne). Aucune question ne s'en sert.

`cours.md` — remplacer :

```
وتطبع أيضا للنووية 9 ثم 15 من الإنتاج و5 ثم 7 من الاستهلاك، وللمتجدّدة 24 ثم 29 من الإنتاج و14 و14 من الاستهلاك ؛ نرجّح (رأي منّا) أنّ السطرين متبادلان، فلا تبن عليهما حجّة.
```

par :

```
وفي الجدول المطبوع سطران تبادلا موضعيهما (تصحيح منّا) : **النووية** هي التي تمثّل 24 ثم 29% من الإنتاج و14% من الاستهلاك في السنتين، و**المتجدّدة** 9 ثم 15% من الإنتاج و5 ثم 7% من الاستهلاك. إن وجدت الجدول في اختبار فانقل أرقامه كما هي وأشر إلى هذا الشكّ.
```

### M4 — sept questions de boss et de défi où la clé se trouve sans raisonner

Règles 9, 10, 16 et 22. Boss Q1 refait l'exemple du cours ; boss Q3 : la clé est seule à porter des chiffres ; boss Q4 : la clé est la plus longue et seule à reprendre « المركز » et « الأطراف » ; boss Q6 : distracteurs absurdes, et centre/périphérie demandé quatre fois ; défi Q1 : l'énoncé dit « السلطة », la clé « حكومة » ; défi Q2 : distracteurs hors sujet ; défi Q5 : distracteurs absurdes, et l'énoncé s'appuie sur la carte des aéroports, que le texte contredit pour Paris.

`exercices/02-boss.json`, question 1 entière — remplacer par :

```json
{
  "prompt": "البضائع العابرة للآلب بملايين الأطنان في 1990 ثم 2000 ثم 2008 : بالطرقات 40.5 ثم 62.5 ثم 71 ؛ وبالسكك 30.5 ثم 38.5 ثم 44.1. أيّ وصف لتطوّر حصّة الطرقات سليم؟",
  "options": [
    {
      "id": "a",
      "text": "ارتفعت بنفس النسق طوال المدّة",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "ارتفعت لأنّ حمولة السكك تراجعت",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "c",
      "text": "ارتفعت حتى 2000 ثم استقرّت"
    },
    {
      "id": "d",
      "text": "ارتفعت ثم عادت إلى مستوى 1990",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "c",
  "explanation": "حصّة الطرقات قرابة 57% ثم 61.9% ثم 61.7% : صعدت ثم استقرّت، رغم أنّ حمولة النمطين زادت في كلّ مرّة.",
  "difficulty": 3
}
```

`exercices/02-boss.json`, question 3 entière — remplacer par :

```json
{
  "prompt": "يقول مسؤول (قول مفترض) : «بين 1996 و2006 حرّرنا تنويع المصادر من التبعية الطاقية». أيّ معطى من المدّة نفسها ينقض قوله مباشرة؟",
  "options": [
    {
      "id": "a",
      "text": "نسبة التبعية صعدت من 44.2% إلى 53.8%"
    },
    {
      "id": "b",
      "text": "حصّة الغاز من الاستهلاك صعدت من 21% إلى 24%",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "حصّة النفط من الاستهلاك نزلت من 39% إلى 37%",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "حصّة الفحم من الإنتاج نزلت من 17% إلى 11%",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    }
  ],
  "correctOption": "a",
  "explanation": "التبعية تقيس نصيب الواردات من الحاجة، وقد ارتفعت 9.6 نقاط ؛ أمّا حصص الغاز والنفط والفحم فتصف تركيبة الطاقة، لا مصدرها الداخلي أو الخارجي.",
  "difficulty": 3
}
```

`exercices/02-boss.json`, question 4 entière — remplacer par :

```json
{
  "prompt": "أمامك شهادة 2001 عن اختناق المركز وشلل الأطراف، ثم خريطة المشاريع ذات الأولوية. أيّ إشكالية تجمع الوثيقتين؟",
  "options": [
    {
      "id": "a",
      "text": "ما أسباب تزايد الطلب على النقل منذ التسعينات؟",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "b",
      "text": "كيف تنظّم الموانئ الكبرى مبادلات الاتحاد مع العالم؟",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "c",
      "text": "كيف تتقاسم الحواضر الكبرى تأطير المجال الأوروبي؟",
      "misconceptionTag": "hist.methode.plan-hors-sujet"
    },
    {
      "id": "d",
      "text": "كيف يسعى الاتحاد إلى معالجة اختلال شبكات نقله؟"
    }
  ],
  "correctOption": "d",
  "explanation": "الأولى تشخّص الاختلال (اختناق وعزلة) والثانية تعرض ما برمج لمعالجته ؛ أمّا أسباب الطلب والموانئ والحواضر فلا تجمع الوثيقتين معا.",
  "difficulty": 3
}
```

`exercices/02-boss.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "يقول تلميذ : «تنتج السويد أكثر من 90% من حديد الاتحاد، فلا حاجة له إلى التوريد». ما الخطأ في استدلاله؟",
  "options": [
    {
      "id": "a",
      "text": "إرلندا هي أكبر منتج للحديد في الاتحاد",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "النسبة تقيس توزّع الإنتاج لا كفايته"
    },
    {
      "id": "c",
      "text": "النسبة تخصّ الحديد المورّد لا المنتج",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "النسبة هي نصيب السويد من إنتاج العالم",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    }
  ],
  "correctOption": "b",
  "explanation": "90% حصّة من إنتاج الاتحاد وحده، ولا تقول هل يكفي هذا الإنتاج ؛ والنصّ يذكر أنّ الموارد دون الحاجة وأنّ الحديد يورّد.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 1 entière — remplacer par :

```json
{
  "prompt": "يرى الكاتب في الوثيقة 20 أنّ مركزية باريس صنعتها قرارات سياسية ولا دخل فيها للجغرافيا الطبيعية. أيّ معطى من الدرس يمكن أن يعترض به عليه؟",
  "options": [
    {
      "id": "a",
      "text": "شبكة نقل تنطلق من العاصمة نحو الحدود",
      "misconceptionTag": "hist.causalite.cause-consequence-inversees"
    },
    {
      "id": "b",
      "text": "باريس ميناء نهري وسط حوض رسوبي خصب"
    },
    {
      "id": "c",
      "text": "وحدة لغوية فرضت منذ القرن السادس عشر",
      "misconceptionTag": "hist.causalite.cause-consequence-inversees"
    },
    {
      "id": "d",
      "text": "دور إداري دعّمته الثورة ثم الإمبراطورية",
      "misconceptionTag": "hist.causalite.cause-consequence-inversees"
    }
  ],
  "correctOption": "b",
  "explanation": "النهر والسهل الخصب معطيان طبيعيان يفسّران جزءا من الموقع ؛ أمّا الشبكة الشعاعية واللغة والإدارة فهي حجج الكاتب نفسه.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 2 entière — remplacer par :

```json
{
  "type": "multi",
  "prompt": "في وثيقة 2001 أسباب للاكتظاظ ومظاهر تقيسه ونتائج له. اختر كلّ معطى يقيس الاكتظاظ نفسه، لا سببه ولا نتيجته.",
  "options": [
    {
      "id": "a",
      "text": "7500 كم من الطرقات مكتظّة يوميا"
    },
    {
      "id": "b",
      "text": "16 مطارا تتأخّر فيها الرحلات"
    },
    {
      "id": "c",
      "text": "أسطول السيارات تضاعف ثلاث مرّات"
    },
    {
      "id": "d",
      "text": "كلفة متوقّعة تبلغ 80 مليار يورو"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "b"
    ]
  },
  "explanation": "الطرقات المكتظّة وتأخّر الرحلات يقيسان الاكتظاظ ؛ وتضاعف السيارات سبب له، والكلفة نتيجة متوقّعة.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 5 entière — remplacer par :

```json
{
  "prompt": "تقيس خريطة موانئ 2004 حركة كلّ ميناء بملايين الأطنان، وأكبر دوائرها روتردام وأنفارس. أيّ خلاصة لا تتجاوز ما تقيسه الخريطة؟",
  "options": [
    {
      "id": "a",
      "text": "سلع بحر الشمال أغلى من سلع المتوسّط",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "b",
      "text": "موانئ الجنوب مخصّصة لنقل المسافرين",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "c",
      "text": "أثقل حركة للسلع بموانئ بحر الشمال"
    },
    {
      "id": "d",
      "text": "حركة بحر الشمال زادت منذ سنة 2000",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "c",
  "explanation": "الخريطة تقيس حمولة السلع في سنة واحدة ومواقعها ؛ ولا تقيس قيمتها ولا المسافرين ولا التطوّر.",
  "difficulty": 3
}
```

### M5 — poids

`cours.md` pèse 203 Ko, dont 163 Ko de SVG.

À faire **en dernier**, après tous les autres remplacements, car ceux-ci citent le SVG d'origine. Enregistrer ce script hors du dépôt, puis `python3 allege.py content/histoire-geo-bac/36-ia-majal/cours.md`. Il écrit les tracés en coordonnées relatives, regroupe les tracés de même style, met les attributs communs dans `<g>` et retire les points à moins de 0.75 unité du tracé.

```python
# Allège les SVG d'un cours.md : tracés relatifs entiers, points à moins de EPS unité du tracé retirés, styles communs en facteur dans <g>.
import re, sys
EPS = 0.75
D = re.compile(r' d="([^"]*)"')
def dp(p):
    if len(p) < 3: return p
    (a, b), (c, d) = p[0], p[-1]; L = ((c - a) ** 2 + (d - b) ** 2) ** .5
    e = [abs((c - a) * (b - y) - (a - x) * (d - b)) / L if L else ((x - a) ** 2 + (y - b) ** 2) ** .5 for x, y in p[1:-1]]
    m = max(e); k = e.index(m) + 1
    return [p[0], p[-1]] if m < EPS else dp(p[:k + 1])[:-1] + dp(p[k:])
def rel(d):
    o = ""; cx = cy = 0
    for s in re.findall(r"M[^M]*", d):
        n = [round(float(v)) for v in re.findall(r"-?\d+\.?\d*", s)]; z = "Z" in s
        p = dp(list(zip(n[::2], n[1::2])))
        if z and len(p) > 2 and p[0] == p[-1]: p.pop()
        for i, (x, y) in enumerate(p):
            a, b = x - cx, y - cy; cx, cy = x, y; t = f"{a}{b}" if b < 0 else f"{a} {b}"
            o += "m" + t if i == 0 else t if a < 0 else " " + t
        if z: o += "z"; cx, cy = p[0]
    return o
def leger(s):
    s = re.sub(r"(\d+\.\d)\d+", r"\1", s)
    head, corps = re.match(r"(<svg[^>]*>)(.*)</svg>$", s, re.S).groups()
    el = [list(e) for e in re.findall(r"<(\w+)([^>]*?)(?:/>|>([^<]*)</\w+>)", corps)]; out = []; i = 0
    commun = lambda a: [k for k in re.findall(r' [\w-]+="[^"]*"', a) if not re.match(r" (d|x|y|cx|cy|r|rx|width|height|direction|font-size)=", k)]
    def ecrit(t, a, x, ote=()):
        for k in ote: a = a.replace(k, "", 1)
        a = D.sub(lambda m: f' d="{rel(m[1])}"', a)
        return f"<text{a}>{x}</text>" if t == "text" else f"<{t}{a}/>"
    while i < len(el):
        c = commun(el[i][1]); g = []
        while i < len(el) and commun(el[i][1]) == c:
            t, a, x = el[i]; i += 1
            if g and t == g[-1][0] == "path": g[-1][1] = D.sub(lambda m: f' d="{m[1]}{D.search(a)[1]}"', g[-1][1])
            else: g.append([t, a, x])
        out.append(f"<g{''.join(c)}>" + "".join(ecrit(*e, c) for e in g) + "</g>" if len(g) > 1 and c else "".join(ecrit(*e) for e in g))
    return head + "".join(out) + "</svg>"
if __name__ == "__main__":
    p = sys.argv[1]; s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(re.sub(r"<svg.*?</svg>", lambda m: leger(m[0]), s, flags=re.S))
```

Résultat : 203 Ko → 130 Ko, les six SVG passant de 163 à 88 Ko. Au rendu 390 px agrandi 2.5 fois, moins de 0.6 % des pixels changent, tous sur des bords ; rien de visible à l'œil. Sans retrait de points (`EPS = 0.01`), le gain est presque le même (90 Ko de SVG). Avec `EPS = 2`, le cours descendrait vers 109 Ko, mais les côtes se déforment et des fentes blanches s'ouvrent entre les zones voisines (rendu regardé) : ne pas le faire.

## MINOR

### m1 — 170 et 179 millions d'hectares

Deux mesures différentes (terres « صالحة للزراعة » sans date, surface agricole utilisée en 2008), donc pas une contradiction. Une phrase suffit ; le chiffre sort du `retenir`.

`cours.md` — remplacer :

```
وتوفّر قرابة **170 مليون هكتار** صالحة للزراعة. (درس القوّة الإنتاجية يعطي 179 مليون هكتار زراعية مستعملة سنة 2008 : اذكر كلّ رقم مع درسه.)
```

par :

```
وتوفّر قرابة **170 مليون هكتار** صالحة للزراعة (دون ذكر السنة، وهو غير رقم المساحة المستعملة سنة 2008 في درس القوّة الإنتاجية).
```

`cours.md` — remplacer :

```
سهول وهضاب غالبة (170 مليون هكتار صالحة للزراعة) وأنهار
```

par :

```
سهول وهضاب غالبة وأنهار
```

### m2 — « 60 % » en 2008

Le doc 6, auquel la phrase renvoie, donne 60.8 % pour le **gaz** en 2006 et 53.8 % en tout ; la p. 170 dit « أكثر من نصف ». Explication probable, non certaine : confusion de lignes. L'élève sait maintenant quoi écrire.

`cours.md` — remplacer :

```
ويذكر النصّ أنّها بلغت 60% سنة 2008 (ولا تحمل هذا الرقم وثيقة، فآخر رقم فيها 53.8% سنة 2006).
```

par :

```
واكتب : «53.8% سنة 2006». أمّا «60% سنة 2008» في النصّ فلا تسندها الوثيقة 6 التي يحيل عليها، وفيها 60.8% للغاز وحده : لعلّه خلط (رأي منّا).
```

### m3 — carte 12 (aéroports)

Les classes ne s'expliquent pas. La p. 213 donne à Heathrow 43 millions en 1990 et 65.9 en 2009, donc jamais 15 à 35 en 2004 ; Paris est dans la classe la plus basse, contre le texte. Je n'ai pas trouvé d'explication. Réduit à une consigne.

`cours.md` — remplacer :

```
- **تنبيه :** ترسم الخريطة باريس في أدنى فئة (1 إلى 5 ملايين) خلافا للنصّ : اكتب ما يقوله النصّ. وقيم فئاتها لا توافق أرقام درس الميغالوبوليس (ص 213 : هيثرو وحده 43 مليونا سنة 1990 و65.9 سنة 2009) : اقرأ منها الترتيب لا القيم.
```

par :

```
- **تنبيه :** ترسم هذه الخريطة باريس في أدنى فئة، وقيم فئاتها أقلّ من أرقام درس الميغالوبوليس (ص 213). اكتب ما يقوله النصّ : مثلّث لندن–باريس–فرانكفورت، ولا تستشهد بقيم الخريطة.
```

### m4 — texte contre carte (doc 17)

La p. 215 départage. Elle classe Francfort européenne et Milan nationale, comme la carte. Le Luxembourg reste sans arbitre. L'élève reçoit une liste de villes sûres ; douze points sans nom du croquis sont nommés dans le texte (règle 132).

`cours.md` — remplacer :

```
**تنبيه :** يختلف النصّ عن الخريطة : ميلانو أوروبية في النصّ ووطنية على الخريطة ؛ وفرنكفورت ولكسمبورغ وطنيتان في النصّ ولونهما على الخريطة لون الأوروبية (وكذا ستراسبورغ التي لا يذكرها النصّ). وتعنون الوثيقة 19 مدريد «حاضرة وطنية». فانسب تصنيف هذه المدن إلى مصدره.
```

par :

```
ودون اسم على رسمنا : كوبنهاغن وبرمنغهام وهانوفر ودويسبورغ وكولونيا وبراغ وفيينا وبودابست (الصنف الثالث)، وبريمن ولاهاي وجنوة ونابولي (الرابع).
```

`cours.md` — remplacer :

```
وخريطة فروع المؤسّسات البنكية
```

par :

```
**ثلاث مدن يختلف فيها النصّ والخريطة :** ميلانو (أوروبية في النصّ، وطنية على الخريطة)، وفرنكفورت ولكسمبورغ (وطنيتان في النصّ، أوروبيتان على الخريطة). درس الميغالوبوليس (ص 215) يوافق الخريطة في ميلانو وفرنكفورت. في المقال مثّل بمدن لا خلاف فيها : لندن وباريس، ثم بروكسل وبرلين، ثم ليون وفرصوفيا.

وخريطة فروع المؤسّسات البنكية
```

### m5 — « الأعلى في العالم »

Faux, le même manuel donne 83.5 % au Brésil en 2008 (p. 242). « يتعدّى 80% » peut rester au `retenir` et au résumé.

`cours.md` — remplacer :

```
ونسبة تحضّر «هي الأعلى في العالم إذ تتعدى 80%» (دون ذكر السنة)، رغم
```

par :

```
ونسبة تحضّر تتعدّى 80% (دون ذكر السنة) ؛ اكتب «من أعلى النسب في العالم» لا «الأعلى» كما في النصّ، فالبرازيل بلغت 83.5% سنة 2008 (ص 242) ؛ وهذا رغم
```

### m6 — Sonnblick, Valentia, Elbe, groupe ACP

Corrections justes mais trop longues ; une phrase chacune.

`cours.md` — remplacer :

```
(تطبع الخريطة «فالنسيا» بإرلندا، وهي فالنتيا، تصحيح منّا. ومحطّة سونبليك الجبلية مطبوعة بقصوى 15 و495 مم : قيمتان غير معتادتين لقمّة جبل، رأي منّا، فلا تبن عليهما.)
```

par :

```
(«فالنسيا» المطبوعة بإرلندا هي فالنتيا، تصحيح منّا. ولا تستشهد بأرقام محطّة سونبليك الجبلية : غير معتادة لقمّة جبل، رأي منّا.)
```

`cours.md` — remplacer :

```
ومنها الراين و«الآلب» (هكذا يطبعه الكتاب، والمقصود نهر الإلبه، تصحيح منّا) في ألمانيا،
```

par :

```
ومنها الراين والإلبه (يطبعه الكتاب «الآلب» كاسم الجبال، تصحيح منّا) في ألمانيا،
```

`cours.md` — remplacer :

```
مجموعة إفريقيا والكاراييب (يكتبها النصّ «آسيا وافريقيا والكراييب» ؛ واسمها في مصطلحات الكتاب «إفريقيا والكاراييب والمحيط الهادي»)،
```

par :

```
مجموعة إفريقيا والكاراييب والمحيط الهادي (لا «آسيا» كما في النصّ، تصحيح منّا من مصطلحات الكتاب)،
```

### m7 — deux précisions du manuel manquantes

Le « 1/5 » de l'extérieur est une part de la **valeur** (17.9 % ; 10.3 % du tonnage), et les tunnels alpins du doc 11 ne sont pas nommés (règle 28).

`cours.md` — remplacer :

```
و1/5 الخارجي ؛
```

par :

```
و1/5 الخارجي (من القيمة : 16.3 + 1.6 = 17.9% سنة 2008) ؛
```

`cours.md` — remplacer :

```
أنفاق للسكك وللطرقات عبر الآلب ؛ وبرمج
```

par :

```
أنفاق للسكك عبر الآلب (برنّر 1867، مون سينيس 1872، سان غوتار 1882، سمبلون 1902، لوتشبرغ 1913) وأخرى للطرقات (غران سان برنار 1950، مون بلان 1965، سان برناردينو 1967، برنّر 1972، فريجوس وسان غوتار 1980) ؛ وبرمج
```

### m8 — carte des climats

Trait blanc en haut (contour d'eau mal fermé), « بحر الشمال » posé sur une flèche, cadre de Chypre disparu (règle 149).

`cours.md` — remplacer :

```
M337 4 337 2 1 3 1 332
```

par :

```
M215 3 1 3 1 332
```

`cours.md` — remplacer :

```
<text direction="rtl" x="152" y="116" text-anchor="middle" font-size="11" fill="#0369a1" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">بحر الشمال</text>
```

par :

```
<text direction="rtl" x="136" y="112" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">بحر</text><text direction="rtl" x="136" y="122" text-anchor="middle" font-size="9" fill="#0369a1" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">الشمال</text>
```

`cours.md` — remplacer :

```
<text direction="rtl" x="253" y="304" text-anchor="middle" font-size="11" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">أثينا</text>
```

par :

```
<text direction="rtl" x="253" y="304" text-anchor="middle" font-size="11" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">أثينا</text><rect x="311" y="311" width="28" height="21" fill="#dff3fd" stroke="#475569" stroke-width="0.8"/><path d="M330 321 326 323 322 324 322 326 320 327 318 329 320 331 324 331 326 329 327 327 329 327 330 326 329 325 330 321Z" fill="#7bafde"/><text direction="rtl" x="325" y="319" text-anchor="middle" font-size="8" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">قبرص</text>
```

### m9 — étiquettes

« سهل البو » à moitié sur les Alpes ; carte des métropoles : Francfort dessinée trop grande (même taille que Strasbourg et Luxembourg dans le livre), Irlande du Nord et Hébrides en blanc, Luxembourg et Strasbourg sans nom alors que le texte en parle ; schéma : « باريس » illisible sur le brun, titre collé au cercle.

`cours.md` — remplacer :

```
<text direction="rtl" x="167" y="322" text-anchor="middle" font-size="11" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">سهل البو</text>
```

par :

```
<text direction="rtl" x="178" y="320" text-anchor="middle" font-size="11" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">سهل البو</text>
```

`cours.md` — remplacer :

```
<path d="M0 322 339 322 339 1 0 1 0 322Z" fill="#ffffff"/>
```

par :

```
<path d="M0 322 339 322 339 1 0 1 0 322Z" fill="#fefce8"/>
```

`cours.md` — remplacer :

```
<circle cx="175.5" cy="149.7" r="5.5" fill="#db2777"
```

par :

```
<circle cx="175.5" cy="149.7" r="4" fill="#db2777"
```

`cours.md` — remplacer :

```
<text direction="rtl" x="202" y="162" text-anchor="middle" font-size="11" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">فرنكفورت</text>
```

par :

```
<text direction="rtl" x="204" y="162" text-anchor="middle" font-size="11" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">فرنكفورت</text><text direction="rtl" x="156" y="161" text-anchor="middle" font-size="8" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">لكسمبورغ</text><text direction="rtl" x="160" y="181" text-anchor="middle" font-size="8.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">ستراسبورغ</text>
```

`cours.md` — remplacer :

```
<text direction="rtl" x="170" y="108" text-anchor="middle" font-size="12" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">باريس</text>
```

par :

```
<text direction="rtl" x="170" y="108" text-anchor="middle" font-size="12" fill="#ffffff">باريس</text>
```

`cours.md` — remplacer :

```
<text direction="rtl" x="170" y="218" text-anchor="middle" font-size="13" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">النموذج الريناني</text>
```

par :

```
<text direction="rtl" x="170" y="214" text-anchor="middle" font-size="13" fill="#0f172a" stroke="#ffffff" stroke-width="2.5" paint-order="stroke">النموذج الريناني</text>
```

### m10 — quatre questions à préciser

Pratique Q1 : donnée absente de l'énoncé. Révision Q1 : « أكبر ميناء نهري » est déjà demandé au quiz Q6 du chapitre 37 et ressemble à r4. Défi Q4 : année absente. Défi Q6 : distracteur « شبكة أطلنطية » absurde.

`exercices/01-pratique.json`, question 1 entière — remplacer par :

```json
{
  "prompt": "يقول تلميذ : «كلّ أقطار الاتحاد الـ27 تنفتح على البحر، لأنّ 22 قطرا لها واجهة بحرية». ما الصواب؟",
  "options": [
    {
      "id": "a",
      "text": "22 قطرا منها منحبسة والباقي ساحلية",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "الواجهات البحرية تقتصر على أقطار الشمال",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "c",
      "text": "الأقطار المنحبسة هي التي تملك الموانئ",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "خمسة أقطار منها منحبسة لا واجهة لها"
    }
  ],
  "correctOption": "d",
  "explanation": "22 قطرا لها واجهة بحرية من 27، فالباقي 5 أقطار منحبسة.",
  "difficulty": 1
}
```

`exercices/03-revision.json`, question 1 entière — remplacer par :

```json
{
  "type": "matching",
  "prompt": "صِل كلّ معلم من معالم النقل بما يذكره الدرس عنه.",
  "options": [
    {
      "id": "l1",
      "text": "نهر الدانوب"
    },
    {
      "id": "l2",
      "text": "روتردام"
    },
    {
      "id": "l3",
      "text": "نفق المانش"
    },
    {
      "id": "l4",
      "text": "قنال كيال"
    },
    {
      "id": "r1",
      "text": "وصل البلطيق ببحر الشمال"
    },
    {
      "id": "r2",
      "text": "خطّان حديديّان فائقا السرعة"
    },
    {
      "id": "r3",
      "text": "ينتهي إلى البحر الأسود"
    },
    {
      "id": "r4",
      "text": "ثاني أكبر ميناء في العالم"
    }
  ],
  "answerKey": {
    "pairs": [
      [
        "l1",
        "r3"
      ],
      [
        "l2",
        "r4"
      ],
      [
        "l3",
        "r2"
      ],
      [
        "l4",
        "r1"
      ]
    ]
  },
  "explanation": "الدانوب يصبّ في البحر الأسود، وروتردام بوّابة الواجهة الشمالية، ونفق المانش يربط فرنسا بالمملكة المتحدة، وقنال كيال يصل البلطيق ببحر الشمال.",
  "difficulty": 2
}
```

`exercices/04-defi.json`, question 4 entière — remplacer par :

```json
{
  "prompt": "تريد أن تبرهن في مقال أنّ النقل يدعم القوّة التصديرية للاتحاد. أيّ دليل أقوى؟",
  "options": [
    {
      "id": "a",
      "text": "نقلت الموانئ سنة 2008 أكثر من ثلثي حجم مبادلاته"
    },
    {
      "id": "b",
      "text": "أسطول السيارات تضاعف ثلاث مرّات في ثلاثين سنة",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "c",
      "text": "10% من طرقات الشبكة عبر القطرية الأوروبية تكتظّ كلّ يوم",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "d",
      "text": "الهاتف القارّ منتشر بالمدن والأرياف على السواء",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    }
  ],
  "correctOption": "a",
  "explanation": "الدليل يجب أن يمسّ المبادلات مع الخارج ؛ والبقيّة تخصّ الطلب على النقل أو الاكتظاظ أو الاتصال الداخلي.",
  "difficulty": 3
}
```

`exercices/04-defi.json`, question 6 entière — remplacer par :

```json
{
  "prompt": "بلد افتراضي فيه خمس مدن متقاربة الحجم تتنافس وتتقاسم المال والصناعة والخدمات. يقرّر تركيز كلّ قيادته في إحداها حتى تهيمن. إلى أيّ تحوّل يتّجه؟",
  "options": [
    {
      "id": "a",
      "text": "من شبكة ذات طابع باريسي إلى طابع ريناني",
      "misconceptionTag": "hist.causalite.cause-consequence-inversees"
    },
    {
      "id": "b",
      "text": "من مجال غير مهيكل إلى شبكة متعدّدة المراكز",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "من حواضر إقليمية إلى حواضر عالمية النفوذ",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "من شبكة ذات طابع ريناني إلى طابع باريسي"
    }
  ],
  "correctOption": "d",
  "explanation": "تعدّد المراكز المتقاربة طابع ريناني، وهيمنة حاضرة واحدة طابع باريسي ؛ ولا شيء يقول إنّ نفوذها صار عالميا.",
  "difficulty": 3
}
```

## Règles nouvelles

- (audit 36) Sur une carte refaite, compter les symboles de chaque classe et comparer au PDF vectoriel : un symbole en trop est un lieu inventé.
- (audit 36) Compter aussi les classes de la légende du manuel : une classe oubliée peut couper une ligne que le texte décrit comme continue.
- (audit 36) Deux catégories dont l'une contient l'autre dans la langue courante (plaine alluviale, plaine sédimentaire) ne s'opposent pas dans une question.
- (audit 36) Un SVG de carte s'écrit en coordonnées relatives entières, avec les attributs communs dans un `<g>` : le poids baisse de près de moitié sans changer le dessin.
