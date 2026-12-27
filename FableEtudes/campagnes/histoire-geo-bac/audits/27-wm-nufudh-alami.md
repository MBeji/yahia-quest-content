# Audit — 27-wm-nufudh-alami (G08, manuel 206422P01 p. 104-113 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 1 BLOCKER, 8 MAJOR, 3 MINOR.
**Résolution à l'aveugle manquée** : mon script d'extraction masquait les explications mais a laissé voir les clés. Les 30 questions ont été rejugées option par option contre le manuel, clé connue : 29 clés tiennent, le quiz Q6 a deux réponses défendables (B1). Ce contrôle est plus faible qu'une vraie résolution à l'aveugle, qui reste à faire si on la veut.
Pages lues à l'image : géographie, tome 1, p. 17, 28, 29, 32, 35, 73, 104 à 113 et 139 ; tome 2, p. 144, 164, 166 à 168, 171 et 313 à 317 ; histoire, p. 172. Cartes p. 106, 108 et 109 agrandies. Aucun chiffre du chapitre ne diffère de la page imprimée ; aucun chiffre faux dans la fiche G08.
Chapitre livré : `content:check`, `qa:strict`, `figures:check` et `tranche --strict` sans erreur. `controle.py` : clé la plus longue 0/23, la plus courte 3/23 (13 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 0/24, la plus courte 4/24 (17 %) ; 9 notions de 48 à 60 lignes ; `build --check`, `qa --strict`, `check-figures`, `tranche --strict` et le patron de leçon sans erreur ; cours rendu à 390 px, rien ne déborde. Après application : `prettier` sur les JSON.

## Les vérifications demandées

- **Doc 15, par position** : flottes (4 : Atlantique nord, Méditerranée, Pacifique est et ouest), 5 zones d'intervention et stations conformes ; bases à préciser (m1). Aucune flotte dessinée dans l'océan Indien, contre le texte p. 113.
- **Classement des cercles** : doc 9, mesuré : États-Unis, Japon (demi-diamètre, donc proche de 4000), Canada, Royaume-Uni, France, Allemagne, Australie, Chine, Brésil : le cours est juste. Doc 14 : États-Unis, Japon, Royaume-Uni, France, Chine : juste.
- **Importations** : bien traitées, explication à ajouter (M3). **Quiz Q5, boss Q2, défi Q5** : ils rejouent le cours, remplacés (M8), avec la révision Q2.
- **Calculs refaits, justes** : 80.6 et 84.5 (reste 19.4 et 15.5) ; compositions à 100 ; doc 5 à 100 ; Nobel 225, 164, 12, 8, 93, total 502 ; 142.5 / 314 = 45 % ; 1740 / 494 = 3.5 et 30.5 / 16 = 1.9 ; aide 10 / 0.185 = 54 et 28.8 / 0.24 = 120, ce dernier total confirmé p. 35. Nouvelle question : 4000 / 14000 = 29 %.
- **Statistiques** : datées et attribuées ; l'avertissement d'ouverture suffit. **Ton** : M6 ; le reste est attribué au manuel ou à l'auteur.
- **Consignes** : p. 105 (1 à 3) et p. 109 (1 à 3) servies ; p. 107 à compléter (M7).
- **390 px** : 3 SVG et 7 tableaux rendus ; un tableau trop large (m2).
- **Chapitres 19 à 26** : aucune question en double ; chiffres à raccorder au 24 (M2) et au 09 (M4). Sections G09 à G11 : pas d'empiètement.

**À ajouter aux « Anomalies » de `parts/G08.md`** : p. 113, « المانح الأوّل » pour les États-Unis, titre donné aussi à l'Union européenne p. 171 (2009 : 67.5 milliards contre 28.8, p. 167), et « المانح الرئيسيّ » avec plus d'un tiers en 2005 dans la fiche G03 ; p. 111, Wall Street « قرابة نصف » de la capitalisation mondiale contre 58 % p. 139 (2001) et 45 % p. 144 pour la seule bourse de New York ; doc 10, États-Unis en tête sur trois sciences mais Union européenne devant toutes disciplines (327 contre 277, p. 73) ; doc 1, importations de biens au 2e rang avec 17.4 %, alors que la p. 164 donne aussi le 2e rang à l'Union européenne avec 18.3 % ; doc 14, cercle des États-Unis plus grand que le cercle de 455000 de la légende ; p. 112, « نصف » du budget militaire mondial, à rapprocher de 44.7 % en 2005 (p. 168) ; doc 15, aucune flotte dans l'océan Indien et aucune base au Royaume-Uni, en Allemagne, en Corée du Sud, dans le Golfe, en Europe orientale ni en Asie centrale, contre le texte p. 113 ; doc 4, 314 milliards entrants en 2000 donnés pour 22 % du monde, soit 24 % du total de la p. 32 (1309) ; p. 112, fin de l'URSS : 1991 dans le manuel d'histoire (p. 172).

## BLOCKER

### B1 — quiz Q6, deux réponses défendables. « أيّ تكتّل يضمّ الولايات المتحدة وكندا والمكسيك حسب خريطة الكتاب » : sur la carte p. 109, le trait APEC entoure aussi ces trois pays. ALENA est la clé seulement si l'on demande le groupement limité à eux.

`quiz.json` Q6 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- `prompt` : أيّ تكتّل يقتصر على الولايات المتحدة وكندا والمكسيك وحدها حسب خريطة الكتاب؟
- `explanation` : ترسم الخريطة حدود ALENA حول هذه البلدان الثلاثة وحدها. أمّا APEC فتضمّها أيضا، لكن مع بلدان عديدة من ضفّتي الهادي مثل روسيا والصين وأستراليا. والمكسيك غير ملوّنة ضمن الحلف الأطلنطي.

## MAJOR

### M1 — « المانح الأوّل » enseigné sans réserve (cours, piège, retenir, boss Q4). Le manuel donne le même titre à l'Union européenne p. 171, et p. 167 (2009) 67.5 milliards pour l'Union contre 28.8 pour les États-Unis. Les deux tiennent si l'on distingue pays seul et ensemble (règles 107 et 108).

`cours.md` — remplacer :
```
وهي **المانح الأوّل** للمساعدة من أجل التنمية.
```
par :
```
وهي حسب النصّ **المانح الأوّل** للمساعدة من أجل التنمية، أي أوّل **بلد منفرد**. أمّا الاتحاد الأوروبي مجتمعا فقدّم أكثر منها سنة 2009 : 67.5 مليار دولار مقابل 28.8 (ص 167)، ويسمّيه الكتاب بدوره «المانح الأوّل» (ص 171).
```

`cours.md` — remplacer :
```
«المانح الأوّل» يخصّ المساعدة من أجل التنمية، لا كلّ أشكال تحرّك الأموال.
```
par :
```
لا تكتب «المانح الأوّل» دون تدقيق : الولايات المتحدة أوّل بلد مانح، والاتحاد الأوروبي أوّل إذا جمعنا بلدانه. والمساعدة ليست استثمارا.
```

`cours.md` — remplacer :
```
ثلاثة اتجاهات : ليبرالية اقتصادية، أحلاف، تدخّل مباشر ؛ والمانح الأوّل للمساعدة (28.8 مليار سنة 2009).
```
par :
```
ثلاثة اتجاهات : ليبرالية اقتصادية، أحلاف، تدخّل مباشر ؛ وأوّل بلد مانح منفرد للمساعدة (28.8 مليار دولار سنة 2009).
```

`resume.md` — remplacer :
```
المساعدة 28.8 مليار (2009).
```
par :
```
أوّل بلد مانح منفرد (28.8 مليار دولار سنة 2009، والاتحاد الأوروبي مجتمعا 67.5).
```

`exercices/02-boss.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `a` : أوّل بلد مانح للمساعدة من أجل التنمية

### M2 — deux grandeurs contredites ailleurs dans le manuel. (a) Wall Street « قرابة نصف » de la capitalisation mondiale, dans le cours, le retenir et le résumé : 58 % p. 139 (texte de 2001), 45 % pour la seule bourse de New York p. 144. (b) Nobel : le tableau p. 107 met les États-Unis en tête, sur trois sciences ; toutes disciplines et même période, p. 73, l'Union européenne en a 327 contre 277. Le chapitre 24 interroge ce chiffre : l'élève lirait deux vérités opposées.

`cours.md` — remplacer :
```
 وقرابة نصف الرسملة بالبورصة في العالم ؛ ومن مؤشّراتها داو جونس وناسداك.
```
par :
```
 ومن مؤشّراتها داو جونس وناسداك وستاندار أند بورز 500. ونصيبها من الرسملة العالمية يختلف من وثيقة إلى أخرى : قرابة النصف في هذا النصّ (دون سنة)، و58% في نصّ من 2001 (ص 139)، و45% لبورصة نيويورك وحدها (دون سنة، ص 144). فاذكر الرقم مع مصدره.
```

`cours.md` — remplacer :
```
وثقته من الجيش والاقتصاد ؛ وال ستريت قرابة نصف رسملة العالم.
```
par :
```
وثقته من الجيش والاقتصاد ؛ وال ستريت أبرز البورصات الأمريكية، ومداولاتها تؤثّر في بورصات العالم.
```

`resume.md` — remplacer :
```
وال ستريت قرابة نصف رسملة العالم.
```
par :
```
وال ستريت (نيويورك) تؤثّر في بورصات العالم، وشيكاغو للحبوب.
```

`cours.md` — remplacer :
```
والحصّة الأكبر من جوائز نوبل في عدد هامّ من المعارف.
```
par :
```
والحصّة الأكبر، حسب النصّ، من جوائز نوبل «في عدد هام من حقول المعرفة»، لا في كلّها.
```

`cours.md` — remplacer :
```
3. **الحدّ :** الجدول لا يقيس انتشار هذا العلم بين نخب العالم ؛ ذلك يقوله النصّ.
```
par :
```
3. **الحدّ :** هي ثلاثة علوم فقط. وفي مجموع جوائز نوبل للفترة نفسها يسبق الاتحاد الأوروبي بـ327 جائزة مقابل 277 (ص 73). والجدول لا يقيس انتشار هذا العلم بين نخب العالم ؛ ذلك يقوله النصّ.
```

### M3 — périmètre et rangs du commerce. Le titre de la figure 1 ajoute « السلع والخدمات » : le doc 3 (p. 104) dit seulement « مبادلات ». Pour les importations, les valeurs (13 %, 17.4 %, 12.7 %) et les rangs (2 et 1) sont bien dits, hors questions, retenir et résumé ; il manque l'explication (règle 54) : le tableau de 2008 compte l'Union européenne pour un bloc, sans ses échanges internes (note de la p. 164, même source).

`cours.md` — remplacer :
```
::: figure توزّع مبادلات السلع والخدمات حسب الشركاء سنة 2008 (ص 104)
```
par :
```
::: figure توزّع مبادلات الولايات المتحدة حسب الشركاء سنة 2008 (ص 104)
```

`cours.md` — remplacer :
```
فاكتب : «من كبار المورّدين»، وإن ذكرت رقما أو رتبة فاذكر معه مصدره وسنته.
```
par :
```
والأرجح أنّ الرتبة تتبع طريقة الحساب : جدول 2008 يرتّب الاتحاد الأوروبي كتلة واحدة دون مبادلات أعضائه (ص 164)، ودرس الأدفاق يرتّب البلدان واحدا واحدا. فاكتب «من كبار المورّدين»، وإن ذكرت رقما أو رتبة فاذكر معه مصدره وسنته.
```

### M4 — fin de l'URSS : le cours fait écrire « التسعينات » au lieu de la date établie (règles 41 et 109). Le manuel d'histoire donne 1991 (p. 172), comme le chapitre 09.

`cours.md` — remplacer :
```
يقول النصّ : بعد انهيار الاتحاد السوفياتي صارت الولايات المتحدة القوّة العظمى الوحيدة (ويؤرّخ ذلك في موضع بنهاية التسعينات وفي آخر بالتسعينات ؛ فقل «التسعينات»).
```
par :
```
يقول النصّ : بعد انهيار الاتحاد السوفياتي صارت الولايات المتحدة القوّة العظمى الوحيدة. **خطأ في التاريخ :** يطبع الكتاب هنا «نهاية تسعينات القرن الماضي» ؛ والصحيح **سنة 1991** (كتاب التاريخ، درس الحرب الباردة، ص 172). فاكتب 1991.
```

### M5 — définitions « شرح منّا » alors que le manuel en donne une : الشركة عبر القطرية (p. 17, reprise au chapitre 20) et حلف شمال الأطلسي (p. 168). « التنّينات » et « الأقطار الصناعية الجديدة » sont employés, jusque dans un `::: verifie`, sans définition (glossaire p. 313-314). Les autres « شرح منّا » (طاقة التوريد، البورصة، العملة الملجأ، الثقافة الشعبية، الأحادية، الحرب الوقائية، الليبرالية) sont légitimes : aucune définition trouvée dans la fiche.

`cours.md` — remplacer :
```
**الشركة عبر القطرية** (شرح منّا) : شركة تدير من بلدها فروعا في بلدان أخرى. **الرسملة بالبورصة** : عدد أسهم الشركة مضروبا في قيمة السهم.
```
par :
```
**الشركة عبر القطرية** (الكتاب، ص 17) : شركة كبرى تمارس أنشطتها مباشرة أو عن طريق فروعها في بلدين أو أكثر، مع احتفاظها بمقرّها الاجتماعي ببلدها الأصلي. **الرسملة بالبورصة** (درس الأدفاق المالية) : عدد أسهم الشركة مضروبا في قيمة السهم، في تاريخ معيّن.
```

`cours.md` — remplacer :
```
**الحلف الأطلنطي** أو **حلف شمال الأطلسي** (الناتو) : حلف سياسي وعسكري (شرح منّا)، وأعضاؤه ملوّنون على خريطة الكتاب.
```
par :
```
**الحلف الأطلنطي** أو **حلف شمال الأطلسي** (الناتو ؛ الكتاب، ص 168) : منظمة عسكرية دفاعية نشأت سنة 1949 في إطار الحرب الباردة بزعامة الولايات المتحدة. كانت تعدّ 12 عضوا، ثم انضمّ إليها عدد كبير من أقطار أوروبا الوسطى والشرقية بعد انهيار الاتحاد السوفياتي.
```

`cours.md` — remplacer :
```
**أمريكا الشمالية للتبادل الحرّ (ALENA)** : اتفاقية تضمّ الولايات المتحدة وكندا والمكسيك.
```
par :
```
**اتفاقية أمريكا الشمالية للتبادل الحرّ (ALENA)** : تضمّ الولايات المتحدة وكندا والمكسيك.

**الأقطار الصناعية الجديدة** (مصطلحات الكتاب، ص 313-314، باختصار) : بلدان من الجنوب نمت كثيرا في السبعينات وصارت تصدّر المصنوعات ؛ منها **التنّينات** (كوريا الجنوبية وسنغفورة وهونغ كونغ وتايوان) والنمور الآسيوية والبرازيل والمكسيك.
```

### M6 — sujet sensible. (a) « بدعوى » (sous prétexte de) dans la définition de la guerre préventive et au quiz Q2 : jugement ajouté, absent de la p. 113. (b) Défi Q2 : l'élève doit « prouver » que l'armée sert des intérêts économiques ; la thèse n'est pas attribuée et la clé est une phrase du cours. Remplacé par une critique de documents, sans polémique : texte p. 113 et carte p. 109 en désaccord sur les flottes.

`cours.md` — remplacer :
```
حرب تبدأ قبل وقوع هجوم بدعوى منع خطر منتظر.
```
par :
```
حرب تبادر إليها دولة لمنع خطر تتوقّعه، قبل أن يقع هجوم عليها.
```

`quiz.json` Q2 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `r2` : حرب تسبق هجوما لمنع خطر متوقّع
- `explanation` : الأمركة تخصّ القيم ونمط العيش، والأحادية طريقة اتّخاذ القرار، والحرب الوقائية مبادرة بالحرب قبل وقوع هجوم، وطاقة التوريد قدرة شرائية من الخارج.

`exercices/04-defi.json` Q2 — remplacer l'objet entier par :
```json
{
  "prompt": "يقول النصّ إنّ الأساطيل الأمريكية تتواجد «في كل المحيطات والبحار». وترسم خريطة الانتشار العسكري (دون سنة) أساطيل بالأطلنطي والمتوسّط والهادي، ولا ترسم أسطولا بالمحيط الهندي. كيف تستعمل الوثيقتين معا؟",
  "options": [
    {
      "id": "a",
      "text": "أنسب القول إلى النصّ، وأعدّد ما ترسمه الخريطة"
    },
    {
      "id": "b",
      "text": "أكذّب النصّ، لأنّ الخريطة ترسم الأساطيل كلّها",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    },
    {
      "id": "c",
      "text": "أستنتج أنّ الأسطول انسحب من المحيط الهندي",
      "misconceptionTag": "hist.document.hors-document"
    },
    {
      "id": "d",
      "text": "أستنتج أنّ البلاد لا حضور لها بالمحيط الهندي",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    }
  ],
  "correctOption": "a",
  "explanation": "تختلف الوثيقتان، فتنسب إلى كلّ واحدة ما تقوله. ولا شيء يضمن أنّ الخريطة ترسم كلّ الأساطيل، ولا سنة عليها تسمح بالحديث عن انسحاب. والحضور بالمحيط الهندي ثابت من وجه آخر: ترسم الخريطة فيه قاعدة ومحطّة مراقبة.",
  "difficulty": 3
}
```

### M7 — doc 7 (p. 106), visé par la consigne 1 de la p. 107, est tronqué et donné comme un fait : manquent l'auteur de l'opinion, le paysage urbain (bureaux, centres commerciaux) et les loisirs. La consigne 2 (rôle de la culture et des médias dans l'influence) n'a qu'une chaîne ; une phrase de méthode la complète.

`cours.md` — remplacer :
```
- **الصناعات الثقافية** تمادت في التصدير رغم تراجع أقسام من الصناعة المعملية (نصّ من 1993)، وتغرق الشاشات وشبكات المعطيات والأقمار الصناعية.
```
par :
```
- **وثيقة من 1993 (ص 106) :** يرى كاتبها أنّ **الصناعات الثقافية** تمادت في التصدير، رغم تراجع أقسام من الصناعة المعملية، وتسعى إلى إخضاع العالم لسيطرتها. ويذكر أوجها ثلاثة : مشهد كبرى المدن (مكاتب على نموذج ناطحات السحاب بنيويورك وشيكاغو، ومراكز تجارية تحاكي الأمريكية) ؛ والترفيه على الطريقة الأمريكية ؛ ومنتجات تغرق الشاشات وشبكات المعطيات والاتصال.
```

`cours.md` — remplacer :
```
صنّف كلّ دليل ثقافي : شعبي (سينما، موسيقى، موضة) أو نخبوي (بحث، جامعات، جوائز).
```
par :
```
صنّف كلّ دليل ثقافي : شعبي (سينما، موسيقى، موضة) أو نخبوي (بحث، جامعات، جوائز). ثم بيّن كيف يدعّم النفوذ : السينما والإعلام يؤثّران في الرأي العام، وينشران نمط العيش.
```

### M8 — questions qui rejouent le cours (règles 9 et 55). Quiz Q5 : les quatre étapes sont dans l'ordre du paragraphe de la notion 8. Boss Q2 (d3) : la clé est la phrase du cours sur les recettes d'exportation, tirée d'un passage que le cours déclare ambigu. Révision Q2 : la clé recopie le `::: propriete` de la notion 1. Défi Q5 : le cours compare déjà le texte et L'Express, et dit où ils divergent.

`quiz.json` Q5 — remplacer l'objet entier par :
```json
{
  "prompt": "في مدينة افتراضية بآسيا شُيّدت مكاتب على نموذج ناطحات السحاب بنيويورك، ومركز تجاري يحاكي المراكز الأمريكية، بأموال محلّية. أيّ وجه من النفوذ تمثّله هذه الحالة؟",
  "options": [
    {
      "id": "a",
      "text": "استثمار مباشر تديره شركة أمريكية",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "تأثير ثقافي يظهر في مشهد المدينة"
    },
    {
      "id": "c",
      "text": "نفوذ نقدي أساسه انتشار الدولار",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    },
    {
      "id": "d",
      "text": "نفوذ جغراسياسي أساسه الأحلاف",
      "misconceptionTag": "hist.causalite.facteur-mal-rattache"
    }
  ],
  "correctOption": "b",
  "explanation": "محاكاة العمارة والمراكز التجارية من أوجه التأثير الثقافي التي تذكرها وثيقة 1993. والأموال محلّية، فلا استثمار أمريكيا مباشرا هنا، ولا شيء في الحالة عن الدولار أو الأحلاف.",
  "difficulty": 2
}
```

`exercices/02-boss.json` Q2 — remplacer l'objet entier par :
```json
{
  "prompt": "على خريطة مطاعم ماكدونالد (2004) دائرة الولايات المتحدة في حجم دائرة المفتاح 14000 تقريبا، ودائرة اليابان في حجم دائرة 4000 تقريبا، وقطرها نحو نصف قطر الأولى. ماذا نستنتج؟",
  "options": [
    {
      "id": "a",
      "text": "لليابان نحو نصف عدد المطاعم الأمريكية، مثل نسبة القطرين",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "لليابان أقلّ من ثلث عدد مطاعم الولايات المتحدة"
    },
    {
      "id": "c",
      "text": "للبلدين معا نحو 14000 مطعم حسب أكبر دائرة بالمفتاح",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "d",
      "text": "لليابان مطاعم أكثر من الولايات المتحدة مقارنة بعدد السكّان",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "b",
  "explanation": "الدائرة المتناسبة تُقرأ بمساحتها وبالمفتاح: 4000 على 14000 نحو 29%، أي أقلّ من الثلث. من يقارن القطرين يجد النصف خطأ. والخريطة لا تعطي عدد السكّان.",
  "difficulty": 3
}
```

`exercices/03-revision.json` Q2 — remplacer l'objet entier par :
```json
{
  "prompt": "بلد افتراضي من الجنوب يبيع أغلب صادراته للولايات المتحدة. تراجع استهلاك الأسر الأمريكية بقوّة. ماذا نتوقّع له حسب منطق الدرس؟",
  "options": [
    {
      "id": "a",
      "text": "لا يتأثّر، لأنّ الولايات المتحدة ثالث مصدّر للسلع",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "تتراجع صادراته ويتضرّر نشاطه الاقتصادي"
    },
    {
      "id": "c",
      "text": "ترتفع صادراته، لأنّ المنافسة على تلك السوق تخفّ",
      "misconceptionTag": "hist.causalite.cause-consequence-inversees"
    },
    {
      "id": "d",
      "text": "يشتري سلعا أمريكية أكثر، فيعوّض خسارته",
      "misconceptionTag": "hist.document.hors-document"
    }
  ],
  "correctOption": "b",
  "explanation": "يربط الكتاب الواردات الأمريكية بالاستهلاك، ويرى أنّ أهمّيتها لاقتصاديات البلدان المصدّرة تمنح البلاد تأثيرا فيها: إن تراجع الاستهلاك تراجع ما تبيعه لها. ورتبتها في التصدير لا تخصّ مشترياتها.",
  "difficulty": 2
}
```

`exercices/04-defi.json` Q5 — remplacer l'objet entier par :
```json
{
  "prompt": "يذكّر مقال لكسبرس (2002) بأنّ الذهب المحفوظ في فورت كنوكس كان في البداية ضمان الدولار، ثم يختم: «وفي هذا العالم الافتراضي أصبحت هوليود هي فورت كنوكس». ماذا يقصد؟",
  "options": [
    {
      "id": "a",
      "text": "أنّ مداخيل الأفلام عوّضت ذهب الخزينة الفيدرالية",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "أنّ صناعة السينما صارت تحدّد سعر صرف الدولار",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "c",
      "text": "أنّ صورة القوّة صارت سندا للدولار كما كان الذهب"
    },
    {
      "id": "d",
      "text": "أنّ الدولار فقد كلّ سند له منذ تراجع دور الذهب",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "correctOption": "c",
  "explanation": "العبارة تشبيه: كان الذهب يضمن الثقة في العملة، وصارت صورة القوّة التي تعرضها الأفلام تؤدّي هذا الدور. فالكاتب يتحدّث عن الصورة والثقة، لا عن مداخيل السينما ولا عن تحديد سعر الصرف، ويقول إنّ الدولار ظلّ «العملة الملجأ».",
  "difficulty": 3
}
```

## MINOR

### m1 — cartes, lecture à compléter. Doc 15 : base près de Panama, pays européens hors OTAN, liste des lieux du texte sans base dessinée, États-Unis, Canada et Mexique dans l'APEC. Doc 14 : le cercle américain dépasse le plus grand cercle de la légende ; la part de 44.7 % en 2005 (p. 168) appuie « نصف ». Doc 9 : dire que l'on compare des surfaces.

`cours.md` — remplacer :
```
| دول الحلف الأطلنطي | الولايات المتحدة وكندا، وجلّ أوروبا، وتركيا |
```
par :
```
| دول الحلف الأطلنطي | الولايات المتحدة وكندا، وأغلب أوروبا الغربية والوسطى (دون السويد وفنلندا مثلا)، وتركيا |
```

`cours.md` — remplacer :
```
ألاسكا، الهادي، الكاراييب، إيسلندا،
```
par :
```
ألاسكا، الهادي، الكاراييب وقرب بنما، إيسلندا،
```

`cours.md` — remplacer :
```
والخريطة لا ترسم قواعد في كلّ هذه المواضع.
```
par :
```
والخريطة لا ترسم قواعد بالمملكة المتحدة وألمانيا وكوريا الجنوبية والخليج العربي وأوروبا الشرقية وآسيا الوسطى : انسب هذه إلى النصّ.
```

`cours.md` — remplacer :
```
تجمّع تحيط حدوده على الخريطة بضفّتي المحيط الهادي، وفيه روسيا والصين وأستراليا.
```
par :
```
تجمّع تحيط حدوده على الخريطة بضفّتي المحيط الهادي : فيه الولايات المتحدة وكندا والمكسيك، وروسيا والصين واليابان وأستراليا.
```

`cours.md` — remplacer :
```
دائرة الولايات المتحدة أكبر الدوائر بفارق كبير جدّا، وتليها دوائر مثل اليابان والمملكة المتحدة وفرنسا والصين أصغر منها كثيرا.
```
par :
```
دائرة الولايات المتحدة أكبر الدوائر بفارق كبير، وتتجاوز حتّى أكبر دوائر المفتاح، فلا تستخرج منها رقما. وتليها اليابان فالمملكة المتحدة ففرنسا فالصين، وكلّها أصغر منها كثيرا.
```

`cours.md` — remplacer :
```
- **ميزانية** تقارب حسب النصّ نصف الإنفاق العسكري العالمي.
```
par :
```
- **ميزانية** تقارب حسب النصّ نصف الإنفاق العسكري العالمي ؛ ويؤيّده جدول بدرس الاتحاد الأوروبي (ص 168) : 548.5 مليار دولار سنة 2005، أي 44.7% من العالم.
```

`cours.md` — remplacer :
```
دوائر متناسبة، ومفتاحها 14000 و4000 و1000 مطعم، دون قيم لكلّ بلد.
```
par :
```
دوائر متناسبة تُقارن **بمساحتها** لا بقطرها، ومفتاحها 14000 و4000 و1000 مطعم، دون قيم لكلّ بلد.
```

### m2 — tableau Nobel plus large que l'écran à 390 px (377 pour 358, il défile) ; « آكلت » fautif, dans un `::: verifie` qui ne fait que réciter (règle 36) ; « جنوبيين » ; raison de l'écart du doc 5 incomplète ; pages comparées absentes de `sources`.

`cours.md` — remplacer :
```
| الاختصاص | العالم | الولايات المتحدة | الاتحاد الأوروبي | روسيا (الاتحاد السوفياتي) | اليابان | أخرى |
```
par :
```
| الاختصاص | العالم | الولايات المتحدة | الاتحاد الأوروبي | روسيا | اليابان | أخرى |
```

`cours.md` — remplacer :
```
**نوبل (1901-2004)، ثلاثة اختصاصات فقط :**
```
par :
```
**نوبل (1901-2004)، ثلاثة اختصاصات فقط** (روسيا تشمل الاتحاد السوفياتي سابقا) **:**
```

`cours.md` — remplacer :
```
ماذا يقول الكتاب عن أثر الاستراتيجية في الأمم المتحدة ؟

---

إنّها أضعفت المنظمة وآكلت مصداقيتها.
```
par :
```
كيف يفسّر الكتاب أن تأتي المعارضة من حلفاء البلاد أيضا ؟

---

يردّها إلى نتائج هذه الاستراتيجية على الجميع : اضطراب الاقتصاد الدولي، وانعكاسات وخيمة على العلاقات الدولية، وإضعاف الأمم المتحدة وتآكل مصداقيتها.
```

`cours.md` — remplacer :
```
معارضة من جنوبيين وحلفاء ورأي عام ؛
```
par :
```
معارضة من بلدان بالجنوب ومن حلفاء ومن الرأي العام العالمي ؛
```

`cours.md` — remplacer :
```
أمّا بقيّة القطاعات (9.6%، 9.4%، 6%، 3.7%، 3.3%، و23.8% «أقطار أخرى») فلا تعتمدها بأسماء بلدانها : مفتاح الرسم يذكر أستراليا دون قطاع يقابلها.
```
par :
```
أمّا بقيّة القطاعات (9.6%، 9.4%، 6%، 3.7%، 3.3%، و23.8% «أقطار أخرى») فلا تعتمدها بأسماء بلدانها : مفتاح الرسم يضع إسبانيا (9.6%) قبل المملكة المتحدة (9.4%)، ويذكر أستراليا دون قطاع يقابلها، فالأرجح أنّ فيه خطأ.
```

`chapter.json` — remplacer :
```
(206422P02، ص 313-317)"
```
par :
```
(206422P02، ص 313-317)",
    "صفحات مقارنة: الجزء الأوّل، ص 17 و28-29 و32 و73 و98-99 و139 ؛ الجزء الثاني، ص 144 و164 و166-168 و171 ؛ كتاب التاريخ 207422P00، ص 172"
```

### m3 — défi Q4 : « قرابة 40% » et « 44.2% » sont sous la moitié, un élève peut les défendre comme des limites. Options sans ce défaut.

`exercices/04-defi.json` Q4 — nouveaux textes (ce qui n'est pas cité reste tel quel) :

- option `b` : المرتبة الأولى في تصدير السلاح (2008)
- option `d` : استقطاب وال ستريت للمدّخرات من كلّ أنحاء العالم
- `explanation` : المقيّدات: منافسة اليابان والاتحاد الأوروبي، واحتجاج الحلفاء، وتقدّم الاتحاد في الكيمياء. أمّا صدارة تصدير السلاح واستقطاب المدّخرات والأساطيل فأدلّة على التفوّق.

## Règles nouvelles

- « Premier » dans une leçon de pays : chercher si le manuel donne le même titre à un ensemble (Union européenne) ; écrire alors « أوّل بلد منفرد » et la valeur de l'ensemble.
- « Quel groupement comprend tels pays » : vérifier qu'aucun groupement plus large de la liste ne les comprend aussi ; sinon demander celui qui se limite à eux.
- Un titre de figure reprend le périmètre du document (biens, services ou « échanges » sans précision) sans rien y ajouter.
- Un mot qui met en doute l'intention (« بدعوى », « بحجّة ») est un jugement : seulement dans une citation attribuée.
- Une question ne demande pas de « prouver » une thèse politique : elle fait attribuer, comparer ou critiquer des documents.
