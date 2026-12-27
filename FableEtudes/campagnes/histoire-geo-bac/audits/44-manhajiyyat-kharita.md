# Audit — 44-manhajiyyat-kharita (GM3, manuel 206422P02 p. 304-312 ; glossaire p. 313)

Verdict : **ne part pas** en l'état. 0 BLOCKER, 7 MAJOR, 11 MINOR ; remplacements prêts et testés ensemble.
**Résolution à l'aveugle avec le cours seul** : 30 questions sur 30 conformes aux clés, réponses notées avant l'ouverture des clés et de la fiche.
Pages lues à l'image : 259, 261, 263, 266, 267, 278, 283, 284, 287, 291, 300, 301, 304 à 313.
Clé strictement la plus longue 1/21 (5 %), la plus courte 2/21 (10 %), inchangées après correction.
Remplacements appliqués sur une copie hors dépôt : `build --check`, `qa --strict` et `check-figures` sans erreur ; figures corrigées regardées. La question réécrite a été résolue par l'auditeur qui l'a écrite : ce n'est pas une résolution en aveugle.

## Points contrôlés

1. **Méthode** : éléments, trois échelles, types, cinq étapes de lecture, préparation, six variables, ordre du dessin, habillage, commentaire et deux tiers du temps sont conformes aux p. 304 à 311 ; les ajouts portent « منّا ». Consignes des p. 307 et 311 exactes.
2. **Sahel, p. 307** : 7 capitales (écart maximal 0.4 unité), 7 centres industriels (0.8), 23 oasis (1.7), 5 classes de surface et 4 autres symboles : comptes exacts.
3. **Brésil, p. 311, sur le PDF vectoriel** : les 11 villes tombent à moins de 0.6 unité ; frontières régionales à 0.3 en moyenne, fleuves à 0.4 ; barre de 1000 km conforme. Le contour suit la p. 311, dont le dessin diffère de `bresil/contour.svg` (p. 231) : comparaison point par point sans objet, forme générale identique.
4. **Villes nommées** : les huit noms sont ceux de la p. 261 et chacun correspond au bon point ; trois points restent sans nom, à raison. Équateur et tropique : exacts et signalés « منّا ». Seuils 3000 et 6000 : signalés comme les nôtres, compatibles avec les cinq valeurs de la p. 259.
5. **Faits sur le Sahel** relus à l'image : pluies (p. 300), pastoralisme (p. 283), rizières irriguées (p. 301), plus de la moitié des unités industrielles dans les capitales (p. 284) : exacts, sauf m6 et m7.
6. **Calculs refaits** : 10 + 6 = 16 ; 42.6 + 14.6 = 57.2 ; 56.8 + 16.3 = 73.1 ; échelles et distances des questions : justes.
7. **Doublons** : comparaison automatique avec toutes les questions des chapitres 17 à 42, puis lecture des plus proches. Aucun avec le 38. Le tableau de la p. 259 sert aussi au 41, pour une autre tâche. Le 03-revision Q3 reprend la forme du 18 (01-pratique Q6), avec d'autres éléments : accepté.
8. **Page entière à 390 px** : aucun débordement, neuf tableaux dans la largeur ; défauts limités aux figures 1, 3, 4 et 5. Rendu fait avec une page de contrôle, pas avec l'application.
9. **Accepté** : neuf notions, comme aux chapitres 33 à 41.

**À ajouter aux « Anomalies » de `parts/GM3.md`** : (audit 44) p. 307, l'échelle « 50 كم » ne se corrige pas non plus en 500 : de la côte du Sénégal à l'est du Tchad, les échelles des p. 278 et 291 donnent environ 6900 et 4900 km, pour environ 4500 en réalité (connaissance extérieure) ; p. 307, du riz aussi près de l'embouchure du Sénégal ; p. 261, carte sans année, à ne pas dater de 2006 ; p. 266-267, le Nord et le Centre-Ouest forment ensemble « البرازيل الريادي », alors que la p. 261 classe le Nord parmi les « أطراف كامنة » ; p. 300, aucune zone pour 400 à 800 mm ; le fond du Brésil p. 311 n'est pas celui des p. 231 et 261, tout report de l'un à l'autre se calcule.

## BLOCKER

Aucun.

## MAJOR

### M1

`cours.md`, figure 1 (Sahel, p. 307). La frontière sud et est du Tchad et sa frontière avec la Libye manquent ; « السودان » tombe dans l'élevage tchadien (46 % de l'étiquette dans la zone), « بوركينا فاسو » hors du pays, « إفريقيا الوسطى » à moitié hors du cadre ; « داكار » est écrit sous le carré de Banjul, si bien que l'élève lit Banjul comme Dakar ; plusieurs noms sont barrés par les routes (نيامي, باماكو). Frontière reprise de l'agrandissement p. 307.

Remplacer :

```
M332 138l8 6
```

par :

```
M332 138l8 6M260 110l6 11 5 2 1 5 0 14 4 3-13 3 7 12 5 6 12-2 14-2 2-7 10-2 11-13 9-2-3-5-6-9 3-4 3-11-1-3 5-7 6 0M271 40l8-3 61 31
```

Remplacer :

```
<path d="M0 0h340v168h-340z" fill="#f8fafc"/>
```

par :

```
<path d="M0 0h340v179h-340z" fill="#f8fafc"/>
```

Remplacer :

```
<g font-size="10" fill="#0f172a" direction="rtl"><text x="87" y="59"
```

par :

```
<g font-size="10" fill="#0f172a" direction="rtl" stroke="#fff" stroke-width="2.5" paint-order="stroke"><text x="87" y="59"
```

Remplacer :

```
<text x="136" y="159" font-size="10" text-anchor="middle">بوركينا فاسو</text>
```

par :

```
<text x="150" y="137" font-size="9" text-anchor="middle">بوركينا فاسو</text>
```

Remplacer :

```
<text x="318" y="134" font-size="10" text-anchor="middle">السودان</text>
```

par :

```
<text transform="translate(335 122) rotate(90)" font-size="8" text-anchor="middle">السودان</text>
```

Remplacer :

```
<text x="305" y="171" font-size="10" text-anchor="middle">إفريقيا الوسطى</text>
```

par :

```
<text x="304" y="176" font-size="10" text-anchor="middle">إفريقيا الوسطى</text>
```

Remplacer :

```
<text x="19" y="135" font-size="9" text-anchor="middle">داكار</text>
```

par :

```
<text x="10" y="119" font-size="9" text-anchor="middle">داكار</text>
```

Remplacer :

```
<text x="28" y="146" font-size="9" text-anchor="middle">بنجول</text>
```

par :

```
<text x="13" y="131" font-size="9" text-anchor="middle">بنجول</text>
```

### M2

`cours.md`, figures 3 et 4 (Brésil). Comparaison avec la p. 261 (repères communs : trois extrémités du contour, quatre villes, Amapá ; écart moyen d'environ 4 unités) : le front est placé 20 à 30 unités trop à l'est, soit 250 à 400 km ; la flèche venue du Nord-Est le traverse et finit au-delà, alors que dans le livre elle s'arrête avant lui ; la flèche venue du Sud sort du pays par l'ouest et finit sur la frontière, alors que dans le livre elle reste à l'intérieur et finit dans le Centre-Ouest. Pointe de la première flèche laissée dans le Nord, comme la zone verte de la p. 261.

(3 occurrences, à remplacer toutes les trois : figure 3 deux fois, figure 4 une fois)

Remplacer :

```
<path d="M272 116Q220 90 158 106" fill="none" stroke="#475569" stroke-width="5"/><path d="M152 108L163 111L160 100z" fill="#475569"/>
```

par :

```
<path d="M268 113Q234 134 194 115" fill="none" stroke="#475569" stroke-width="5"/><path d="M184 110L197 110L191 120z" fill="#475569"/>
```

(3 occurrences, à remplacer toutes les trois : figure 3 deux fois, figure 4 une fois)

Remplacer :

```
<path d="M196 268Q138 240 131 186" fill="none" stroke="#475569" stroke-width="5"/><path d="M130 180L126 190L137 189z" fill="#475569"/>
```

par :

```
<path d="M188 270Q192 218 166 188" fill="none" stroke="#475569" stroke-width="5"/><path d="M158 179L170 183L161 191z" fill="#475569"/>
```

(3 occurrences, à remplacer toutes les trois : figure 3 deux fois, figure 4 une fois)

Remplacer :

```
<path d="M214 84Q198 122 142 137M201 108l-10-8M181 125l-7-12M156 134l-4-13" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M186 96l2 9 6-6zM170 106l0 9 8-4zM150 115l-2 9 9-2z" fill="#0f172a"/>
```

par :

```
<path d="M184 81C169 112 151 131 120 142M178 92l-7-8M157 119l-7-9M132 137l-6-9" fill="none" stroke="#0f172a" stroke-width="2"/><path d="M166 79L174 82L168 88zM146 104L154 108L148 113zM122 122L130 126L123 131z" fill="#0f172a"/>
```

### M3

`cours.md`, figure 4. La carte modèle enfreint les règles qu'elle illustre. « الجنوب » à moitié dans le pays voisin, « الشرقي » à 30 % dans la mer, « سلفادور » barré par une flèche, « ريو » loin de son cercle, « بيلو أوريزنتي » à cheval sur deux régions, noms barrés par les hachures ; légende : le symbole du front et celui du triangle ne sont pas ceux de la carte, le fleuve et les tirets n'y sont pas (« تتطابق تماما », p. 309).

Remplacer :

```
<g font-size="11" fill="#0f172a" direction="rtl"><text x="88" y="100"
```

par :

```
<g font-size="11" fill="#0f172a" direction="rtl" stroke="#fff" stroke-width="2.5" paint-order="stroke"><text x="88" y="100"
```

Remplacer :

```
<text x="178" y="197" font-size="11" text-anchor="middle">الوسط الغربي</text>
```

par :

```
<text x="164" y="157" font-size="11" text-anchor="middle">الوسط الغربي</text>
```

Remplacer :

```
<text x="271" y="221" font-size="10" text-anchor="middle">الجنوب</text><text x="271" y="232" font-size="10" text-anchor="middle">الشرقي</text>
```

par :

```
<text x="268" y="201" font-size="10" text-anchor="middle">الجنوب</text><text x="268" y="212" font-size="10" text-anchor="middle">الشرقي</text>
```

Remplacer :

```
<text x="171" y="284" font-size="11" text-anchor="middle">الجنوب</text>
```

par :

```
<text x="190" y="284" font-size="11" text-anchor="middle">الجنوب</text>
```

Remplacer :

```
<text x="276" y="162" font-size="10" text-anchor="middle">سلفادور</text>
```

par :

```
<text x="322" y="163" font-size="10" text-anchor="middle">سلفادور</text>
```

Remplacer :

```
<text x="280" y="246" font-size="10" text-anchor="middle">ريو</text>
```

par :

```
<text x="263" y="258" font-size="10" text-anchor="middle">ريو</text>
```

Remplacer :

```
<text x="213" y="215" font-size="9" text-anchor="middle">بيلو أوريزنتي</text>
```

par :

```
<text x="222" y="217" font-size="9" text-anchor="middle">بيلو أوريزنتي</text>
```

Remplacer :

```
<path d="M314 526h20" stroke="#0f172a" stroke-width="2"/><path d="M324 517l-4 7h8z"/>
```

par :

```
<path d="M314 528h20M324 528v-8" stroke="#0f172a" stroke-width="2"/><path d="M324 513l-4 8h8z"/>
```

Remplacer :

```
<path d="M316 604l8-12 10 12z" fill="none" stroke="#0f172a" stroke-width="1.5"/>
```

par :

```
<path d="M317 603l13-3-2-9z" fill="none" stroke="#0f172a" stroke-width="1.5"/><path d="M314 600h6v6h-6z" fill="#0ea5e9" stroke="#0f172a"/><circle cx="330" cy="600" r="4"/><circle cx="328" cy="591" r="2"/>
```

Remplacer :

```
<text x="142" y="586" text-anchor="start">مدينة</text>
```

par :

```
<text x="142" y="586" text-anchor="start">مدينة</text><path d="M144 504h16" stroke="#0284c7" stroke-width="1.6"/><text x="138" y="508" text-anchor="start">نهر</text><path d="M144 524h16" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="4 4"/><text x="138" y="528" text-anchor="start">الاستواء ومدار الجدي</text>
```

### M4

`cours.md`, figure 5. « الوسط الغربي 6400 » déborde de 16 % hors du pays, en blanc sur bleu clair : le 6 est illisible ; « الشمال الشرقي » coupe la côte ; le Sud-Est n'est pas nommé ; dégradé bleu pour un revenu à côté d'une mer bleue, contre la règle « الماء أزرق » du même cours. Dégradé orangé.

(dans la figure 5 seulement)

Remplacer :

```
<text x="160" y="185" fill="#fff" text-anchor="middle">الوسط الغربي 6400</text>
```

par :

```
<text x="172" y="170" fill="#fff" text-anchor="middle">الوسط الغربي</text><text x="172" y="185" fill="#fff" text-anchor="middle">6400</text>
```

(dans la figure 5 seulement)

Remplacer :

```
<text x="252" y="220" fill="#fff" text-anchor="middle">6960</text>
```

par :

```
<text x="244" y="210" font-size="11" fill="#fff" text-anchor="middle">الجنوب الشرقي</text><text x="244" y="225" fill="#fff" text-anchor="middle">6960</text>
```

(dans la figure 5 seulement)

Remplacer :

```
<text x="274" y="100" font-size="12" text-anchor="middle">2481</text>
```

par :

```
<text x="278" y="118" font-size="12" text-anchor="middle">2481</text>
```

(dans la figure 5 seulement)

Remplacer :

```
<text x="281" y="86" font-size="11" text-anchor="middle">الشمال الشرقي</text>
```

par :

```
<text x="278" y="104" font-size="11" text-anchor="middle">الشمال الشرقي</text>
```

(dans la figure 5 seulement, toutes les occurrences)

Remplacer :

```
#1d4ed8
```

par :

```
#9a3412
```

(dans la figure 5 seulement, toutes les occurrences)

Remplacer :

```
#60a5fa
```

par :

```
#fb923c
```

(dans la figure 5 seulement, toutes les occurrences)

Remplacer :

```
#dbeafe
```

par :

```
#ffedd5
```

### M5

`cours.md`, copie modèle sur le Brésil (p. 312). Elle ne respecte pas la méthode enseignée : la case du livre demande « المؤشّرات والعتبات » et aucune عتبة n'est donnée ; la description ne suit pas la légende (dynamiques absentes) ; « فغذّى هجرة » est une cause que les p. 263, 266 et 267 ne donnent pas ; la canne à sucre est p. 263 et 267, pas 266 ; la conclusion ne répond pas à la question posée.

Remplacer :

```
1. **التقديم :** خريطة تأليفيّة للتباينات المجاليّة بالبرازيل (مستوى وطني، معطيات 2006). فكيف يتفاوت المركز والأطراف ؟ نعرض المؤشّرات ثم الوحدات ثم أسبابها.
2. **المؤشّرات :** المركز (الجنوب الشرقي والجنوب) 16% من المساحة و57.2% من السكّان و73.1% من الناتج.
3. **الوصف :** مركز صناعي به ساو باولو والمثلّث مع ريو وبيلو أوريزنتي ؛ ووسط غربي ريادي بإعمار وزراعة تجاريّة ؛ وشمال كامن استغلاله مشتّت ؛ وشمال شرقي في أزمة (13.1% من الناتج مقابل 27.6% من السكّان).
4. **الشرح :** قام ازدهار الجنوب الشرقي على البنّ والعمل المأجور أساسا ثم التصنيع، بينما ورث الشمال الشرقي مغارس قصب السكّر التي قامت على استعباد الأفارقة (ص 263 و266) ؛ فغذّى هجرة نحو المركز وأمازونيا.
5. **الخاتمة :** الخريطة تجمع الأقاليم والديناميّات في نظرة واحدة ؛ ونقائصها : لا تعطي أرقاما، وتخفي التفاوت داخل كلّ إقليم ؛ وآفاقها : هل تقلّص الريادة هذا التفاوت ؟
```

par :

```
1. **التقديم :** خريطة تأليفيّة أنجزناها للتباينات المجاليّة بالبرازيل (مستوى وطني، تسندها أرقام 2006). فكيف يتفاوت المركز والأطراف ؟ نعرض المؤشّرات، ثم المركز فالأطراف فالديناميّات والأقطاب، ثم الأسباب.
2. **المؤشّرات والعتبات :** المركز (الجنوب الشرقي والجنوب) 16% من المساحة و57.2% من السكّان و73.1% من الناتج. وبعتبتي 3000 و6000 دولار للفرد، يقع الجنوب الشرقي والوسط الغربي في الفئة العليا والشمال الشرقي وحده في الدنيا.
3. **الوصف :** مركز كثيف السكّان كبير الإنتاج ؛ ثم وسط غربي ريادي بإعمار وزراعة تجاريّة، وشمال كامن استغلاله مشتّت، وشمال شرقي في أزمة (13.1% من الناتج مقابل 27.6% من السكّان). وتربط هذه الأقاليم هجرة من الشمال الشرقي نحو أمازونيا والجنوب الشرقي، ومن الجنوب نحو الوسط الغربي، وجبهة ريادة تتقدّم بأمازونيا. وتتركّز الأقطاب في مثلّث ساو باولو وريو وبيلو أوريزنتي.
4. **الشرح :** قام ازدهار الجنوب الشرقي على البنّ والعمل المأجور أساسا ثم التصنيع، بينما ورث الشمال الشرقي مغارس قصب السكّر التي قامت على استعباد الأفارقة وتركّز الدخل لدى أقلّيّة (ص 263 و266-267).
5. **الخاتمة :** الخريطة تجمع الأقاليم والديناميّات في نظرة واحدة، وتبيّن تفاوتا واضحا بين مركز مهيمن وأطراف غير متماثلة ؛ ونقائصها : لا تعطي أرقاما، وتخفي التفاوت داخل كلّ إقليم ؛ وآفاقها : هل تقلّص الريادة هذا التفاوت ؟
```

### M6

`cours.md`, lecture de la figure 4. Destination des migrations absente ; placement approximatif des flèches non dit ; et le livre range le Nord et le Centre-Ouest ensemble dans « البرازيل الريادي » (p. 267), ce que la légende seule contredit.

Remplacer :

```
مركز متّصل في الجنوب الشرقي والجنوب، تحيط به أطراف ثلاثة، وتخرج الهجرة من الشمال الشرقي ومن الجنوب. أقاليمنا إداريّة (خلفيّة ص 311)، وحدود الوثيقة 16 لا تتطابق معها تماما (منّا).
```

par :

```
مركز متّصل في الجنوب الشرقي والجنوب، ثم أطراف ثلاثة. وتتّجه الهجرة من الشمال الشرقي نحو أمازونيا والجنوب الشرقي، ومن الجنوب نحو الوسط الغربي. أقاليمنا إداريّة (خلفيّة ص 311)، وحدود الوثيقة 16 لا تتطابق معها تماما ؛ فمواضع الأسهم والجبهة تقريبيّة، ويمرّ طرف الجبهة الجنوبي بشمال الوسط الغربي (منّا). ويسمّي الكتاب الشمال والوسط الغربي معا «البرازيل الريادي» (ص 267) ؛ أمّا التمييز بين كامن وريادي فمن الوثيقة 16.
```

### M7

`exercices/02-boss.json`, question 5. L'option « الأزرق مخصّص للماء » est défendable avec le cours (« اللون يخضع للمنطق : الماء أزرق ») et l'explication n'en dit rien. Couleur changée ; clé inchangée (b, 32 caractères ; options de 28 à 40). Résolue à froid : seul l'ordre des teintes est faux, une réponse.

Remplacer :

```
أقلّ من 2000 دولار بأزرق داكن، ومن 2000 إلى 5000 بأزرق فاتح، وأكثر من 5000 بأزرق متوسّط.
```

par :

```
أقلّ من 2000 دولار ببرتقالي داكن، ومن 2000 إلى 5000 ببرتقالي فاتح، وأكثر من 5000 ببرتقالي متوسّط.
```

Remplacer :

```
الأزرق مخصّص للماء فلا يُستعمل للدخل
```

par :

```
البرتقالي لون حارّ فلا يناسب خريطة الدخل
```

Remplacer :

```
والألوان المختلفة تخفي الترتيب، وعدد الفئات لا تضبطه قاعدة ثابتة.
```

par :

```
واللون الحارّ مناسب لأنّ الدخل هو الظاهرة الأساسيّة هنا، والألوان المختلفة تخفي الترتيب، وعدد الفئات لا تضبطه قاعدة ثابتة.
```

## MINOR

### m1

`cours.md`. La carte p. 261 n'a pas d'année : « معطيات 2006 » ne vaut que pour le document 12.

Remplacer :

```
البرازيل، مستوى وطني، معطيات 2006 ؛ أين المركز
```

par :

```
البرازيل، مستوى وطني ؛ أرقام 2006 (الوثيقة 12)، والوثيقة 16 دون سنة ؛ أين المركز
```

### m2

`cours.md`. Trois éléments annoncés, quatre rubriques dans la légende dessinée.

Remplacer :

```
أ- المركز ؛ ب- الأطراف ؛ ج- الديناميّات (والأقطاب)
```

par :

```
أ- المركز ؛ ب- الأطراف ؛ ج- الديناميّات ؛ وأضفنا د- الأقطاب
```

### m3

`cours.md`. La flèche venue du Sud (p. 261) manque.

Remplacer :

```
هجرة من الشمال الشرقي، وريادة تتقدّم بأمازونيا
```

par :

```
هجرة من الشمال الشرقي ومن الجنوب، وريادة تتقدّم بأمازونيا
```

### m4

`cours.md`. Le symbole décrit n'est pas celui de la carte.

Remplacer :

```
أسهم وخطّ بمثلّثات
```

par :

```
أسهم غليظة، وخطّ تنطلق منه أسهم رقيقة
```

### m5

`cours.md`. « 500 كم » passe pour la bonne échelle. Mesure de la côte du Sénégal à l'est du Tchad : environ 6900 km avec l'échelle de la p. 278, 4900 avec celle de la p. 291, pour environ 4500 en réalité (connaissance extérieure).

Remplacer :

```
خرائط الساحل الأخرى بالكتاب (ص 278 و287) تحمل 500 كم لخطّ مماثل. ولا سهم شمال ولا مصدر ولا تاريخ.
```

par :

```
خرائط الساحل الأخرى بالكتاب (ص 278 و287 و291) تحمل 500 كم. لكن لا تكتب 500 مكان 50، فالمسافات المقيسة بمقاييس هذه الخرائط لا تتطابق (قياسنا). قل : «المقياس المطبوع غير صالح». ولا سهم شمال ولا مصدر ولا تاريخ.
```

### m6

`cours.md`. Taches de riz mal situées : la p. 307 en montre aussi au nord, près de l'embouchure du Sénégal, et en Gambie.

Remplacer :

```
أرز في بقع (جنوب السنغال وما حوله، وجنوب غربي تشاد)
```

par :

```
أرز في بقع (قرب مصبّ نهر السنغال، وفي غامبيا وجنوب السنغال، وجنوب غربي تشاد)
```

### m7

`cours.md`. Cause ajoutée par nous et non signalée (p. 283 : le livre situe le pastoralisme sans dire que la pluie limite la culture) ; trou entre 400 et 800 mm du livre à dire ; intervalles à écrire « من … إلى ».

Remplacer :

```
تليها سباسب (200-400 مم)، ثم سفانا جنوبا (800-1200 مم) (ص 300) ؛ **لأنّ** ذلك يحدّ الزراعة شمالا، يسود الرعي الترحالي (ص 283).
```

par :

```
تليها سباسب (من 200 إلى 400 مم)، ثم سفانا جنوبا (من 800 إلى 1200 مم) (ص 300، ولا يذكر النصّ ما بين 400 و800). ويسود الرعي الترحالي في الشمال (ص 283)، **لأنّ** قلّة المطر تحدّ الزراعة هناك (تعليلنا).
```

### m8

`cours.md`. Le livre emploie deux mots (p. 306 et 309) ; les questions disent « نقاطي ».

Remplacer :

```
الرموز** ثلاثة : **موضعيّة** (نقاط ودوائر)
```

par :

```
الرموز** ثلاثة : **موضعيّة** (نقاط ودوائر، وتسمّى ص 309 نقاطيّة)
```

### m9

`cours.md`. La figure montre un avion que la phrase de lecture ne cite pas, juste avant la règle qui le déconseille.

Remplacer :

```
**الشكل** مثلّث ودائرة ومربّع.
```

par :

```
**الشكل** مثلّث ودائرة ومربّع، أو رمز تصويري كالطائرة (وينصح الكتاب بتجنّبه).
```

### m10

`cours.md`. La même lecture du dénominateur vaut pour la remarque « دون 1/10000 ».

Remplacer :

```
مقام أكبر من 500000، مثل 1/5000000.
```

par :

```
مقام أكبر من 500000، مثل 1/5000000. وكذلك «دون 1/10000» : مقام أصغر من 10000، مثل 1/5000.
```

### m11

`cours.md`. Les cinq figures n'ont ni `role` ni `aria-label`, contrairement au chapitre 41.

Remplacer :

```
<svg viewBox="0 0 340 268">
```

par :

```
<svg role="img" aria-label="خريطة الساحل الإفريقي : الفلاحة والعواصم والمراكز الصناعية والطرق" viewBox="0 0 340 268">
```

Remplacer :

```
<svg viewBox="0 0 340 252">
```

par :

```
<svg role="img" aria-label="المتغيّرات البصريّة الستّة" viewBox="0 0 340 252">
```

Remplacer :

```
<svg viewBox="0 0 340 724">
```

par :

```
<svg role="img" aria-label="مرحلتا بناء خريطة البرازيل : الرموز ثم الألوان" viewBox="0 0 340 724">
```

Remplacer :

```
<svg viewBox="0 0 340 612">
```

par :

```
<svg role="img" aria-label="خريطة تأليفيّة للتباينات المجالية في البرازيل" viewBox="0 0 340 612">
```

Remplacer :

```
<svg viewBox="0 0 340 410">
```

par :

```
<svg role="img" aria-label="خريطة تحليليّة : الناتج للفرد حسب أقاليم البرازيل سنة 2006" viewBox="0 0 340 410">
```

## Règles nouvelles

- (audit 44) Reporter une flèche d'une carte à une autre se fait par calcul sur des repères communs (extrémités du contour, villes), puis on contrôle son rapport aux autres signes : ce qu'elle traverse, où elle s'arrête, si elle reste dans le pays.
- (audit 44) Une carte modèle d'un chapitre de méthode se contrôle avec les règles du chapitre lui-même : légende complète, symboles identiques, noms lisibles, couleur logique.
- (audit 44) Une échelle fausse ne se remplace pas par celle d'une carte voisine avant d'avoir mesuré la même distance sur les deux et sur une troisième.
- (audit 44) Un nom de ville placé plus près du symbole voisin que du sien est une erreur de localisation, pas un défaut de présentation.
- (audit 44) Une copie modèle remplit chaque case du tableau guide du manuel, seuils compris, et décrit les rubriques dans l'ordre de la légende.
- (audit 44) Une règle de couleur enseignée (« l'eau en bleu ») peut rendre défendable un distracteur : relire les questions de couleur avec cette règle.
