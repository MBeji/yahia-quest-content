# Audit — 22-adfaq-ilam (G04, manuel 206422P01 p. 44-55 ; glossaire 206422P02 p. 313-317)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 7 MAJOR, 8 MINOR (plus un constat sans remplacement). À l'aveugle, 30 réponses sur 30 conformes aux clés, notées avant de voir les clés, les explications et le cours ; la fiche était affichée en même temps que les énoncés.
Pages lues à l'image : tome 1, p. 44 à 55, toutes ; tome 2, p. 313 à 317. Docs 8, 10 et 16 agrandis, 8 et 16 mesurés. Aucune erreur de chiffre trouvée dans la fiche.
Chapitre livré : sur une copie du corpus sans le chapitre 23, `build --check`, `qa --strict`, `check-figures` et `tranche --strict-lessons` sont verts. Dans le dépôt, `content:check`, `qa:strict` et `content:tranche` s'arrêtent sur le **chapitre 23, en cours d'écriture** (`difficulty` supérieure à 3), pas sur celui-ci. `controle.py` : clé la plus longue 3/22 (14 %), la plus courte 4/22 (18 %).
Tous les remplacements ont été appliqués ensemble sur une copie hors dépôt : chaque ancien texte y figure une seule fois ; clé la plus longue 2/22 (9 %), la plus courte 4/22 (18 %) ; notions de 42 à 58 lignes ; chaque `coursePitfalls` encore porté ; les quatre contrôles verts ; 3 figures et 5 tableaux rendus de nouveau à 390 px, sans débordement ni chevauchement. Passer `prettier` sur les JSON après application.

Réponses à l'aveugle : quiz 1b ; 2 l1-r3 l2-r1 l3-r4 l4-r2 ; 3d ; 4 b-d-c-a ; 5c 6b. Pratique 1 l1-r4 l2-r2 l3-r3 l4-r1 ; 2d 3a ; 4 a-c-e ; 5b 6c. Boss 1a 2c 3d 4b 5c 6d. Révision 1 l1-r3 l2-r4 l3-r1 l4-r2 ; 2b 3b 4c 5d ; 6 a-c-d. Défi 1b 2c ; 3 a-c-e ; 4d ; 5 b-a-e-d-c ; 6b.

## Les vérifications demandées

- **Calculs refaits, justes** : 207 / 21 = 9.9 ; 74 / 21 = 3.5 ; 207 / 74 = 2.8 ; 133 et 53 ; 8.8 / 0.6 = 14.7 ; 60 / 10 = 6 ; 32 / 7 = 4.6 ; 700 / 2.5 = 280 ; 48.5 + 28.5 = 77 et 97.9 pour les quatre navigateurs ; 517, 920, 1800 : +78 % et +96 % ; 51 / 12 = 4.25 ; 116 / 67 = 1.7 ; 38.7 / 3 = 12.9.
- **Câbles** : M1. **« 80 % »** : m1. **Données écartées** : M2, M3, M4.
- **Données anciennes** : l'avertissement d'ouverture et les années suffisent, sauf m7.
- **Flèches de texte** : aucune. **Sens de lecture** : « 116/67 » (M5).
- **Contradictions du manuel** : aucune dans une question ni dans le résumé ; `::: retenir` : m1.
- **Consignes** : p. 46, 1 et 2 servies, 3 à compléter (m8) ; p. 48, 1 à compléter (M1, M3), 2 (M4) ; p. 51, 1 (M3), 2 (M2), 3 servie.
- **390 px** : rien ne déborde ; les échelles des deux graphiques sont exactes.
- **Chapitres 19 à 21** : aucune question en double. فكّ التقنين : même définition du glossaire qu'au 19. الثالوث : « أوروبا الغربية » ici, « الاتحاد الأوروبي » aux 20 et 21 ; le cours le rattache bien à la carte. FTN et IDE compatibles avec les 20 et 21.

**À ajouter aux « Anomalies » de `parts/G04.md`** : doc 8, la légende laisse un vide entre 15000 et 25000 et plusieurs traits tombent entre deux symboles (Méditerranée 19.2, Japon - Asie du Sud 15.3, pour 30.7 et 11.5 en légende) ; la carte est centrée sur le pôle, et les arcs épais d'Amérique latine longent l'Argentine et le Brésil, pas la pointe sud ; doc 16, le cercle des États-Unis est plus grand que le plus grand cercle de légende (106193000), dont la surface n'est que 9.9 fois celle du cercle 7200000 au lieu de 14.7 ; p. 55, « سبعة محرّكات » alors que les trois du doc 17 font déjà 98.4 % ; p. 55, 37 % des internautes au Sud vaut au mieux pour 2006, car les taux du doc 19 (71 et 21) appliqués à 20 % et 80 % de la population donneraient environ 54 % en 2009 ; doc 1, « plus de 80 % » vient d'un rapport de 2003 qui ne dit pas l'année de la mesure, et la p. 54 dit « ثمانين بالمائة » ; doc 11, 90 % vaut pour les Quinze, alors que l'Union compte plus de membres en 2004 ; doc 4, Internet daté des années 1990, alors que ses réseaux d'origine sont antérieurs.

## MAJOR

### M1 — Carte des câbles, doc 8 (notion II-2, figure et lecture ; manuel p. 47). Épaisseurs lues dans le tracé vectoriel de la page. Légende : 76.7 / 30.7 / 11.5 / 5.8. États-Unis - Europe 76.7 (classe 1) ; États-Unis - Japon 26.9 et arcs sud-américains 30.7 et 24.9 (classe 2) ; Méditerranée 19.2, Japon - Asie du Sud 15.3, Afrique ouest et est 11.5, États-Unis - Asie du Sud 11.5 (classe 3) ; États-Unis - Australie et Afrique - Asie environ 6 (classe 4). (a) Le cours place la classe 2 « حول جنوب أمريكا اللاتينية » et la figure en fait un anneau autour du continent. La carte est centrée sur le pôle : la pointe sud est à gauche, et ces arcs longent l'Argentine et le Brésil. (b) L'axe Europe - Moyen-Orient, l'Australie, le Japon - Asie et l'Amérique latine - Nord manquent, et le cours dit seulement « لم تُرسم كلّ الخطوط » (règles 63, 75, 81, 82). (c) L'avertissement octets / bits est juste, mais il n'explique pas la différence. Le rapprochement avec la classe la plus voisine est un choix de notre part, dit à l'élève.

`cours.md` — remplacer :
```
::: figure أبرز كابلات الألياف الضوئية تحت البحر سنة 2003 (خطاطة من خريطة الكتاب) : سُمك الخطّ حسب أصناف المفتاح ؛ لم تُرسم كلّ الخطوط
<svg viewBox="0 0 340 274">
<path d="M170 46 L62 134" fill="none" stroke="#0f172a" stroke-width="18"/><path d="M170 46 L280 134" fill="none" stroke="#0f172a" stroke-width="7"/><ellipse cx="172" cy="166" rx="52" ry="34" fill="none" stroke="#0f172a" stroke-width="7"/><path d="M40 140 C-4 180 10 250 62 232 M84 232 C130 214 128 170 84 140" fill="none" stroke="#0f172a" stroke-width="3"/><path d="M84 240 C160 270 230 262 280 232" fill="none" stroke="#0f172a" stroke-width="1"/><rect x="122" y="19" width="96" height="30" rx="8" fill="#bae6fd" stroke="#0f172a"/><rect x="19" y="123" width="86" height="30" rx="8" fill="#bae6fd" stroke="#0f172a"/><rect x="242" y="123" width="76" height="30" rx="8" fill="#bae6fd" stroke="#0f172a"/><rect x="137" y="146" width="70" height="40" rx="8" fill="#f1f5f9" stroke="#0f172a"/><rect x="38" y="217" width="70" height="30" rx="8" fill="#f1f5f9" stroke="#0f172a"/><rect x="255" y="209" width="62" height="30" rx="8" fill="#f1f5f9" stroke="#0f172a"/><g font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl"><text x="170" y="38">الولايات المتحدة</text><text x="62" y="142">أوروبا الغربية</text><text x="280" y="142">اليابان</text><text x="172" y="163">أمريكا</text><text x="172" y="178">اللاتينية</text><text x="73" y="236">إفريقيا</text><text x="286" y="228">آسيا</text><text x="255" y="24">أزرق: الثالوث</text></g>
</svg>
:::

نقرأ على خريطة الكتاب :

- الأغلظ بفارق كبير بين **الولايات المتحدة وأوروبا الغربية**.
- ثم صنف دونه : بين الولايات المتحدة واليابان، وكذلك حول جنوب **أمريكا اللاتينية**.
- خطوط أرقّ حول **إفريقيا**، وأرقّها منها نحو آسيا.

**المفتاح** : حدود أصناف السُّمك 25000+ و15000 و3000 و1000 و100. وهو يسمّي الوحدة بالجيغابايت ويكتب بين قوسين Gigabits، وهما وحدتان مختلفتان، فنقارن الأسماك ولا نحسب بالقيم. وبقياسنا، الخطّ الأطلسي في الصنف الأعلى، وخطّا اليابان وجنوب أمريكا اللاتينية في الثاني (15000-3000).
```
par :
```
::: figure أبرز كابلات الألياف الضوئية تحت البحر سنة 2003 (خطاطة من خريطة الكتاب) : سُمك الخطّ حسب أصناف المفتاح الأربعة ؛ القوس الغليظ أمام سواحل البرازيل والأرجنتين
<svg viewBox="0 0 340 300">
<path d="M150 46 L66 112" fill="none" stroke="#0f172a" stroke-width="18"/><path d="M200 46 L286 112" fill="none" stroke="#0f172a" stroke-width="7"/><path d="M146 138 C134 180 210 180 198 138" fill="none" stroke="#0f172a" stroke-width="7"/><path d="M172 46 V106 M70 136 L112 196 M28 136 C4 176 6 216 28 246 M126 222 C132 246 118 258 94 260 M290 136 L262 202 M256 226 L284 262" fill="none" stroke="#0f172a" stroke-width="3"/><path d="M218 28 C346 24 350 190 318 262 M94 268 C150 292 206 276 228 228" fill="none" stroke="#0f172a" stroke-width="1"/><rect x="122" y="16" width="96" height="30" rx="8" fill="#bae6fd" stroke="#0f172a"/><rect x="12" y="106" width="86" height="30" rx="8" fill="#bae6fd" stroke="#0f172a"/><rect x="250" y="106" width="76" height="30" rx="8" fill="#bae6fd" stroke="#0f172a"/><rect x="134" y="104" width="76" height="38" rx="8" fill="#f1f5f9" stroke="#0f172a"/><rect x="78" y="194" width="92" height="28" rx="8" fill="#f1f5f9" stroke="#0f172a"/><rect x="18" y="246" width="76" height="28" rx="8" fill="#f1f5f9" stroke="#0f172a"/><rect x="204" y="200" width="104" height="28" rx="8" fill="#f1f5f9" stroke="#0f172a"/><rect x="262" y="260" width="68" height="28" rx="8" fill="#f1f5f9" stroke="#0f172a"/><g font-size="12" fill="#0f172a" text-anchor="middle" direction="rtl"><text x="170" y="35">الولايات المتحدة</text><text x="55" y="125">أوروبا الغربية</text><text x="288" y="125">اليابان</text><text x="172" y="120">أمريكا</text><text x="172" y="135">اللاتينية</text><text x="124" y="212">الشرق الأوسط</text><text x="56" y="264">إفريقيا</text><text x="256" y="218">جنوب آسيا وشرقها</text><text x="296" y="278">أستراليا</text><text x="60" y="30">أزرق: الثالوث</text></g>
</svg>
:::

نقرأ على خريطة الكتاب، بعد قياس الخطوط على رموز المفتاح :

- **الصنف الأوّل** (أكثر من 25000) : بين **الولايات المتحدة وأوروبا الغربية**.
- **الثاني** (بين 3000 و15000) : بين الولايات المتحدة واليابان، وأمام سواحل البرازيل والأرجنتين.
- **الثالث** (بين 1000 و3000) : من أوروبا الغربية إلى **الشرق الأوسط** عبر المتوسّط، وحول إفريقيا، ومن اليابان إلى جنوب آسيا وأستراليا، ومن أمريكا اللاتينية شمالا.
- **الرابع** (بين 100 و1000) : من إفريقيا إلى آسيا، ومن الولايات المتحدة إلى أستراليا.

بعض الخطوط سُمكها بين رمزين (كخطّ المتوسّط)، فأخذنا الصنف الأقرب. ولم نرسم الخطّ المباشر من الولايات المتحدة إلى جنوب آسيا (الصنف الثالث)، ولا كلّ الفروع الرقيقة.

**الوحدة** : يسمّيها المفتاح الجيغابايت ويكتب بين قوسين Gigabits. والبايت ثمانية بتات (Bits)، فهما وحدتان مختلفتان : نقارن الأسماك ولا نحسب بالقيم.
```

### M2 — Données de la p. 55 écartées sans un mot (règles 38, 54, 64). L'élève lit dans son livre : Sud 80 % de la population (2006) mais 37 % des internautes ; Afrique sous 3 % ; croissance rapide du téléphone **fixe** au Sud ; « سبعة محرّكات ». Le cours n'en dit rien. 37 % reste plausible avec le doc 10 (2006), mais aucun document ne le porte ; il se donne donc attribué au texte, sans question. Le doc 17 ne nomme que trois moteurs (90.5 + 4.2 + 3.7 = 98.4 %).

`cours.md` — remplacer :
```
**بعد نوعي** : الاستفادة محدودة
```
par :
```
**أرقام النصّ (ص 55)** : يعدّ الجنوب زهاء 80% من سكان العالم سنة 2006، ولا يضمّ سوى 37% من مستعملي الأنترنات ؛ ونسبة النفاذ بإفريقيا لم تصل إلى 3% (دون ذكر السنة). ولا تسند أيّ وثيقة 37% و3% : انسبهما إلى النصّ، ولا تقارنهما بأعمدة 2009. ويقول النصّ أيضا إنّ المرتبطين بالهاتف **القارّ** نما عددهم بسرعة بالجنوب، لكنّ أعمدة 2009 تبيّن فيه 12 خطّا قارّا مقابل 67 جوّالا.

**بعد نوعي** : الاستفادة محدودة
```

`cours.md` — remplacer :
```
غوغل 90.5%، وياهو 4.2%، وبنغ 3.7%. ومتصفّحات
```
par :
```
غوغل 90.5%، وياهو 4.2%، وبنغ 3.7%، أي 98.4% معا (حسابنا). ويتحدّث النصّ (ص 55) عن سبعة محرّكات مسيطرة، والوثيقة لا تسمّي غير هذه الثلاثة. ومتصفّحات
```

### M3 — Docs 7, 10 et 16 lus à moitié (règles 55, 63, 82). Doc 7 : les ordinateurs personnels manquent et la colonne « mobile 1990 » (environ 470 millions, presque autant que le fixe) est tue. Doc 10 : ni départ ni arrivée de la courbe. Doc 16 : légende absente (106193000 / 7200000 / 2500000 / 500000). Diamètres mesurés : États-Unis 1.13 fois le plus grand cercle de légende, Japon égal au deuxième ; ce plus grand cercle est trop petit pour sa valeur (surface 9.9 fois celle du deuxième, contre 14.7 attendu).

`cours.md` — remplacer :
```
ويبيّن رسم للكتاب ارتفاع **عدد المستعملين** و**نسبة النفاذ** معا بين 1995 و2009. ولا يطبع أرقامه، ولا يمثّل سنتي 2007 و2008، فتبدو القفزة الأخيرة مفاجئة.
```
par :
```
ويبيّن رسم للكتاب (الوثيقة 10) ارتفاع **عدد المستعملين** و**نسبة النفاذ** معا : من عدد ضئيل سنة 1995 إلى نحو 2000 مليون سنة 2009، ومن نسبة تقارب الصفر إلى ما دون 30% بقليل. هذه قراءة بالعين، لأنّ الرسم لا يطبع قيمه. ولا يمثّل سنتي 2007 و2008، فتبدو القفزة الأخيرة مفاجئة.
```

`cours.md` — remplacer :
```
ويبيّن رسم للكتاب (دون قيم مطبوعة) أنّ خطوط القارّ كانت أكثر من الجوّال سنة 2000، ثم فاقها الجوّال سنة 2006.
```
par :
```
ويبيّن رسم للكتاب (الوثيقة 7، دون قيم مطبوعة) أنّ القارّ والجوّال والحواسيب الشخصية ارتفعت كلّها بين 1990 و2006 ؛ وكان القارّ أكثر من الجوّال سنة 2000، ثم فاقه الجوّال سنة 2006. ولا تعتمد عمود الجوّال لسنة 1990 : يكاد يساوي القارّ، وهذا مستبعد لأنّ الجوّال كان في بداياته (ملاحظة منّا).
```

`cours.md` — remplacer :
```
دائرة الولايات المتحدة الأكبر بفارق واسع، ثم دوائر أصغر لليابان وبلدان أوروبا الغربية وكندا وأستراليا وتايوان والبرازيل، ونقاط صغيرة جدّا في إفريقيا وأغلب الجنوب.
```
par :
```
دوائر المفتاح تمثّل 106.2 و7.2 و2.5 و0.5 مليون خادم. وبقياسنا، دائرة الولايات المتحدة أكبر من الأولى، ودائرة اليابان في حجم الثانية ؛ ثم دوائر أصغر لبلدان أوروبا الغربية وكندا وأستراليا وتايوان والبرازيل، ونقاط صغيرة جدّا في إفريقيا وأغلب الجنوب. ودوائر المفتاح ليست متناسبة تماما، فنقارن ولا نحسب.
```

### M4 — Périmètres (règles 8, 62, 80). Doc 11 (p. 48) : 90 % vaut pour « الخمسة عشر », non pour « الاتحاد الأوروبي » ; 14 pays seulement sont énumérés, l'Autriche manque. Nord et Sud sont définis sans un seul pays : le glossaire (p. 313, 314, 317) range Corée, Singapour, Taïwan et Thaïlande au Sud, et la p. 55 met l'agence russe parmi celles des pays développés.

`cours.md` — remplacer :
```
**الشمال والجنوب** : **الشمال** البلدان المتقدّمة، و**الجنوب** البلدان النامية. وعلى خريطة
```
par :
```
**الشمال والجنوب** : **الشمال** البلدان المتقدّمة، مثل الولايات المتحدة وكندا وبلدان أوروبا الغربية واليابان وأستراليا ؛ ويضع نصّ هذا الدرس وكالة روسيا ضمن وكالات البلدان المتقدّمة. و**الجنوب** البلدان النامية : بلدان إفريقيا وأمريكا اللاتينية، والصين، و«بلدان صناعية جديدة» بآسيا مثل كوريا الجنوبية وسنغفورة وتايوان وتايلندا (مصطلحات الكتاب). وعلى خريطة
```

`cours.md` — remplacer :
```
| الاتحاد الأوروبي | 90 |
```
par :
```
| الاتحاد الأوروبي («الخمسة عشر») | 90 |
```

`cours.md` — remplacer :
```
النسب من مؤسّسات كلّ بلد، لا من سكانه. والفارق كبير حتى داخل آسيا : من 94% إلى 9%.
```
par :
```
النسب من مؤسّسات كلّ بلد، لا من سكانه. ونسبة 90% تخصّ «الخمسة عشر» لا الاتحاد كلّه، ولا يعدّد الكتاب منها إلا 14 بلدا (تنقص النمسا). والفارق كبير حتى بين بلدان آسيوية من الجنوب : من 94% بكوريا الجنوبية إلى 9% بتايلندا.
```

### M5 — Boss Q3 : la clé « الفارق أوسع بكثير في استعمال الأنترنات » est fausse en points (71 - 21 = 50 contre 116 - 67 = 49) et vraie seulement en rapport (3.4 contre 1.7), distinction que le défi Q1 sanctionne justement. De plus, « 116/67 » reste écrit de gauche à droite sous un intitulé « متقدّم / نام » lu de droite à gauche : l'élève peut inverser les deux mondes. La clé reste la meilleure des quatre, d'où MAJOR et non BLOCKER. Question remplacée en entier.

`exercices/02-boss.json` Q3 — remplacer toute la question par :
```json
{
  "prompt": "سنة 2009، لكلّ 100 ساكن بالعالم النامي: 67 خطّا جوّالا، و21 مستعملا للأنترنات، و3 مستعملين للأنترنات عبر الجوّال. أطروحة: «انتشار الجوّال حلّ مشكلة النفاذ إلى الأنترنات». ما أقوى ردّ؟",
  "options": [
    {
      "id": "a",
      "text": "الجوّال لم ينتشر بالجنوب، فخطوطه أقلّ من خطوط القارّ",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "الأرقام حصص من سكان العالم فلا تسمح بأيّ حكم",
      "misconceptionTag": "hist.donnees.part-prise-pour-volume"
    },
    {
      "id": "c",
      "text": "الأطروحة سليمة، فالخطوط تفوق عدد المستعملين",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "امتلاك خطّ جوّال لا يعني دخول الأنترنات بواسطته"
    }
  ],
  "correctOption": "d",
  "explanation": "من 67 خطّا جوّالا لكلّ 100 ساكن لا يقابلها إلا 3 مستعملين للأنترنات عبر الجوّال: الخطّ وسيلة اتصال، والنفاذ إلى الشبكة أمر آخر. والأرقام معدّلات لكلّ 100 ساكن بالعالم النامي، لا حصص من سكان العالم.",
  "difficulty": 3
}
```

### M6 — Défi Q3 : rejoue le `::: verifie` de la dernière notion (« التمكّن التقني واللغة والدخل والأمّية ») et la clé du boss Q4 (règles 10, 55). Question remplacée en entier ; elle demande M4, qui donne les pays du Sud asiatiques.

`exercices/04-defi.json` Q3 — remplacer toute la question par :
```json
{
  "type": "multi",
  "prompt": "أيّ المعطيات تدعم أطروحة: «الشمال والجنوب ليسا كتلتين متجانستين في ميدان الإعلام»؟",
  "options": [
    {
      "id": "a",
      "text": "اختلاف الاتحاد الأوروبي والولايات المتحدة حول إدارة الأنترنات"
    },
    {
      "id": "b",
      "text": "مؤسّسات مرتبطة بالأنترنات (2004): 94% بكوريا الجنوبية و9% بتايلندا"
    },
    {
      "id": "c",
      "text": "انتماء الوكالات الثلاث الكبرى كلّها إلى بلدان متقدّمة"
    },
    {
      "id": "d",
      "text": "سعي وكالتي روسيا واليابان إلى الإشعاع أمام الوكالات الغربية"
    },
    {
      "id": "e",
      "text": "مستعملو الأنترنات لكلّ 100 ساكن (2009): 71 بالعالم المتقدّم و21 بالنامي"
    }
  ],
  "answerKey": {
    "correct": [
      "a",
      "b",
      "d"
    ]
  },
  "explanation": "الخلاف حول الإدارة وسعي وكالتي روسيا واليابان تفاوت داخل البلدان المتقدّمة، وكوريا الجنوبية وتايلندا كلتاهما من الجنوب. أمّا انتماء الوكالات الكبرى ومعدّلا 71 و21 فتبيّن الفارق بين الكتلتين، لا داخل كلّ منهما.",
  "difficulty": 3
}
```

### M7 — Deux questions rejouent le cours. Quiz Q3 reprend le tableau des agences et la phrase « ترتيب الوكالات يتغيّر بتغيّر المعيار ». Boss Q2 refait l'exemple résolu de la notion I-3 (deux périodes égales, rythme jugé au rapport), après la pratique Q2 et avant le défi Q1 (règles 7, 70). Questions remplacées en entier.

`quiz.json` Q3 — remplacer toute la question par :
```json
{
  "prompt": "حالة افتراضية: صحيفة محلّية تنشر خبرا عن زلزال في قارّة أخرى، ولا مراسل لها هناك. من أين جاءها الخبر على الأرجح حسب الدرس؟",
  "options": [
    {
      "id": "a",
      "text": "من مكتبة افتراضية تابعة لجامعة",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "من إيكان التي تسند أسماء الميادين",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "c",
      "text": "من بنك معطيات خاصّ بالبورصات",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "من برقيّة لوكالة أنباء عالمية"
    }
  ],
  "correctOption": "d",
  "explanation": "تستند الصحف إلى وكالات الأنباء لأنّ مراسليها ومكاتبها منتشرون في بلدان كثيرة. أمّا المكتبة الافتراضية وبنك المعطيات فرصيد وثائق، وإيكان تسند عناوين الخوادم ولا تنقل أخبارا.",
  "difficulty": 1
}
```

`exercices/02-boss.json` Q2 — remplacer toute la question par :
```json
{
  "prompt": "حاولت اليونسكو بين 1975 و1985 إرساء نظام إعلامي عالمي جديد بوكالة أنباء لبلدان الجنوب، وأنشأت أربعة بلدان من أمريكا اللاتينية قناة تليسور سنة 2005. أيّ مقارنة يسندها الدرس؟",
  "options": [
    {
      "id": "a",
      "text": "كلتاهما وكالة أنباء تزوّد صحف الجنوب بالبرقيّات",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "b",
      "text": "كلتاهما مبادرة من منظّمات الأمم المتحدة",
      "misconceptionTag": "hist.acteurs.camps-confondus"
    },
    {
      "id": "c",
      "text": "كلتاهما ضدّ الهيمنة، والأولى وحدها لم تُنجز"
    },
    {
      "id": "d",
      "text": "كلتاهما ألغيت لأسباب سياسية ومالية معا",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "correctOption": "c",
  "explanation": "تلتقي المبادرتان في الهدف، أي الحدّ من هيمنة الشمال على الإعلام. لكنّ مشروع اليونسكو لم يَر النور لأسباب سياسية ومالية، أمّا تليسور فأُنشئت فعلا، وهي قناة تلفزية أسّستها أربعة بلدان لا منظّمة أممية.",
  "difficulty": 3
}
```

## MINOR

### m1 — « 80 % » : 2003 est la date du rapport, pas celle de la mesure ; et `::: retenir` colle « 80% » à la « وثيقة 2003 », qui dit « أكثر من 80% ». Dans la révision, c'est la question 1.

`cours.md` — remplacer :
```
(لا يذكر النصّ السنة، ووثيقة 2003 تقول : أكثر من 80%)
```
par :
```
(لا يذكر النصّ السنة ؛ ووثيقة 2003 تقول «أكثر من 80%» ولا تحدّد سنة القياس)
```

`cours.md` — remplacer :
```
80% من الأنباء لثلاث وكالات غربية (وثيقة 2003)
```
par :
```
أكثر من 80% من الأنباء لثلاث وكالات غربية (وثيقة 2003)
```

`resume.md` — remplacer :
```
أكثر من 80% لثلاث وكالات غربية (2003)
```
par :
```
أكثر من 80% لثلاث وكالات غربية (وثيقة 2003)
```

`exercices/03-revision.json` — remplacer :
```
ثلاث وكالات تبثّ أكثر من 80% من الأنباء (2003)
```
par :
```
ثلاث وكالات تبثّ أكثر من 80% من الأنباء (وثيقة 2003)
```

### m2 — Apparition d'Internet « خلال تسعينات القرن العشرين » : le manuel le dit, mais les réseaux d'origine sont plus anciens (règle 41). Dans le quiz Q4, un élève qui connaît cette histoire placerait Internet avant 1975.

`cours.md` — remplacer :
```
ظهرت **الأنترنات** خلال تسعينات القرن العشرين، ويعدّها
```
par :
```
يؤرّخ الكتاب ظهور **الأنترنات** بتسعينات القرن العشرين، أي حين انتشرت لدى الجمهور (الشبكات التي مهّدت لها أقدم، إضافة منّا). ويعدّها
```

`quiz.json` — remplacer :
```
"ظهور الأنترنات"
```
par :
```
"انتشار الأنترنات لدى الجمهور"
```

`quiz.json` — remplacer :
```
وظهرت الأنترنات خلال التسعينات
```
par :
```
وانتشرت الأنترنات خلال التسعينات
```

### m3 — Accroche : l'article est daté 2005 puis août 2006 par le manuel ; la phrase est coupée avant les « deux tiers » (règle 29).

`cours.md` — remplacer :
```
(مقال يعود إلى 2005) أنّ العالم «يعدّ أكثر من مليار مستعمل لشبكة الأنترنات وحوالي ملياري منخرط في الهاتف».
```
par :
```
(مقال يؤرّخه الكتاب بسنة 2005 ثم بأوت 2006) أنّ العالم «يعدّ أكثر من مليار مستعمل لشبكة الأنترنات وحوالي ملياري منخرط في الهاتف، كما يمكن لثلثي سكّانه التخاطب بفضل هاتف جوّال».
```

### m4 — Pratique Q4 : Reuters et CNN appelés « مبادرات ». Pratique Q6 : trois options sur quatre désignent le camp américain, et la réponse tentante (l'Union européenne) manque.

`exercices/01-pratique.json` — remplacer :
```
أيّ هذه المبادرات تندرج في مساعي الحدّ من الهيمنة الغربية على الإعلام؟
```
par :
```
أيّ وسائل الإعلام هذه يذكرها الكتاب ضمن مساعي الحدّ من الهيمنة الغربية؟
```

`exercices/01-pratique.json` — remplacer :
```
"وزارة التجارة الأمريكية"
```
par :
```
"الاتحاد الأوروبي"
```

`exercices/01-pratique.json` — remplacer :
```
طالبت بلدان نامية بهيكل أممي يراقب الإدارة، بينما حرصت الولايات المتحدة على مواصلة إدارة الشبكة، وإيكان هي المتعاقدة مع وزارة التجارة الأمريكية.
```
par :
```
طالبت بلدان نامية بهيكل أممي يراقب الإدارة، بينما حرصت الولايات المتحدة على مواصلة إدارة الشبكة، ورغب الاتحاد الأوروبي في شبكة أكثر انفتاحا. أمّا إيكان فهي المؤسّسة التي دار النقاش حول مراقبتها.
```

### m5 — Pratique Q5 : l'énoncé ne donne pas ce que montre la carte ; il faut réciter le cours. Question remplacée en entier.

`exercices/01-pratique.json` Q5 — remplacer toute la question par :
```json
{
  "prompt": "على خريطة الخوادم لسنة 2001: دائرة الولايات المتحدة أكبر من دائرة المفتاح التي تمثّل 106 ملايين خادم، ودائرة اليابان في حجم دائرة 7.2 ملايين. ماذا نستنتج؟",
  "options": [
    {
      "id": "a",
      "text": "تفوق اليابان الولايات المتحدة بعدد خوادمها",
      "misconceptionTag": "hist.donnees.lecture-erronee"
    },
    {
      "id": "b",
      "text": "تفوق الولايات المتحدة اليابان بفارق واسع"
    },
    {
      "id": "c",
      "text": "عدد مستعملي الأنترنات باليابان 7.2 ملايين",
      "misconceptionTag": "hist.notions.notions-voisines-confondues"
    },
    {
      "id": "d",
      "text": "خوادم البلدين متقاربة لأنّهما من الثالوث",
      "misconceptionTag": "hist.notions.generalisation-abusive"
    }
  ],
  "explanation": "كلّما كبرت الدائرة زاد عدد الخوادم، والفارق بين 106 ملايين و7.2 ملايين واسع. والخادم حاسوب يوفّر المعلومات، فعدده لا يساوي عدد المستعملين.",
  "difficulty": 1,
  "correctOption": "b"
}
```

### m6 — Révision Q4 : montant sans devise.

`exercices/03-revision.json` — remplacer :
```
بلغت مداخيل خدمات الاتصال 1800 مليار سنة 2006
```
par :
```
بلغت مداخيل خدمات الاتصال 1800 مليار دولار سنة 2006
```

### m7 — `::: piege` de la notion « السيطرة على البنية والشبكة » : « مازالت » présente le différend comme actuel.

`cours.md` — remplacer :
```
يقول نصّ الكتاب إنّ المسألة مازالت تثير الخلاف رغم سعي القمّة منذ 2003.
```
par :
```
يقول نصّ الكتاب إنّ المسألة كانت، وقت تأليفه، لا تزال تثير الخلاف رغم سعي القمّة منذ 2003.
```

### m8 — Doc 3 (p. 45), visé par la consigne 3 p. 46, n'est pas exploité ; doc 15 (p. 49), rangé autrement que dans le manuel sans le dire.

`cours.md` — remplacer :
```
وتنقّل رؤوس الأموال والاستثمارات الأجنبية المباشرة. وصار
```
par :
```
وتنقّل رؤوس الأموال والاستثمارات الأجنبية المباشرة. ويرى لودوفيك بيناي (2005) أنّه لولا التحكّم الآني في الإعلام لما تكوّنت سوق عالمية شاملة. وصار
```

`cours.md` — remplacer :
```
كلّها في بلدان متقدّمة : NTT
```
par :
```
كلّها في بلدان متقدّمة (الترتيب منّا، فجدول الكتاب يضع 55 قبل 57) : NTT
```

### m9 — Moules répétés, sans remplacement. « موضوع… أيّ تخطيط / أيّ إشكالية يغطّيه كلّه ؟ » (boss Q6, défi Q6) existe déjà aux chapitres 19, 20 et 21, et une parole d'élève à corriger ouvre encore quatre questions (boss Q1 et Q5, défi Q1 et Q2). Le contenu change, la tâche reste valable : à varier dans les chapitres suivants (règle 27).

## Règles nouvelles

- (géographie, audit 22) Deux valeurs à comparer ne s'écrivent jamais « 116/67 » : la barre garde l'ordre de gauche à droite sous un intitulé lu de droite à gauche. Écrire « 116 بالعالم المتقدّم و67 بالنامي ».
- (géographie, audit 22) « الفارق أوسع » précise toujours en points ou en rapport ; vérifier que la clé reste vraie dans l'autre lecture, ou changer la formule.
- (géographie, audit 22) Avant de dire « nord », « sud » ou « autour de » d'après une carte, repérer sa projection et le contour des pays : sur une carte centrée sur le pôle, le sud n'est pas en bas.
- (géographie, audit 22) Cercles proportionnels : donner les valeurs de la légende et vérifier que leurs surfaces suivent ces valeurs avant d'en tirer un rapport.
- (géographie, audit 22) Un chiffre du texte que ne porte aucun document de la leçon se donne à l'élève attribué au texte, avec cette précision ; il ne disparaît pas en silence.
