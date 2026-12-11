# الرياضيّات (Mathématiques) — 5ème année de base · programme officiel CNP

> **Sources (corpus officiel, `suivi/corpus-cnp.json`)** :
> - guide enseignant `502503P00.pdf` — « رياضيّات — دليل المعلّم للسنة الخامسة من التعليم الأساسي » (الجمهوريّة التونسيّة · وزارة التربية والتكوين · المركز الوطني البيداغوجي). Auteurs : الباجي القروي، حسين المسلمي، البشير البرثاوي، توفيق البدوي ; التقييم : فتحي الفخفاخ، الطاهر الدرباع. 208 p. : **القسم النظري التربوي** (p.6–34, pédagogie générale), **القسم النظري العلمي** (p.35–87 : géométrie, التّناسب, الأعداد العشريّة — savoir du maître), **القسم العملي** (p.88→ : خارطة, توزيع, مذكّرات المراجعة, جذاذات التّنشيط, حلول أتسلّى, الاختبارات التقييميّة) ;
> - manuel élève `102511P00.pdf` — « رياضيّات — السنة الخامسة من التعليم الأساسي » (« كتابي في الرياضيات »), 168 p., **63 leçons** en 5 فترات, même équipe d'auteurs ;
> - cahier d'exercices `102509P00.pdf` — « كرّاس الرّياضيّات — السنة الخامسة », 30 p., supports (grilles, tableaux, figures) des exercices du manuel, numérotés comme lui.
>
> **Pages lues** : `502503` p.1–208 (tout le guide) ; `102511` p.1–168 (tout le manuel) ; `102509` p.1–30 (tout le cahier). Lecture au barreau L2 (couche texte décodée, polices AXt) **et** L3 (image de chaque page du manuel et du cahier, image de toutes les pages du guide lues le 2026-12-11) ; sondage image noté au §11. Première transcription (guide seul, 45 %) le 2026-06-28 ; **reprise complète le 2026-12-11** (`claude/project-thread-3be6u8`) — le §0 dit ce qui a changé.
> **Langue d'enseignement** : `ar` (monolingue — école TN). **gradeSlug** : `5eme-base`. **subject id** : `math-5eme`.
> **Notation** : chiffres **latins 0–9**, **virgule décimale « , »** (الفاصلة) — c'est la graphie des trois sources (manuel : « 0,150 كغ », « 27,250 د », « 3,015 × 4,207 » ; guide p.85–87 : « 2,45 × 1,2 = 2,940 », « 3,84 : 1,2 = 3,2 » ; épreuve de juin p.198 : « 85,2 و 66,25 ») ; **les citations à point de la première transcription (« 143.78 », « 6.275 », « 3.600 د ») étaient une normalisation du transcripteur, pas la graphie du guide**. Signe de la division : « : » (le manuel écrit « 133,1 : 5,324 »). Équations LTR dans la fiche ; ⚠️ dans le manuel, une écriture en ligne insérée dans une phrase arabe se lit souvent **de droite à gauche** (« 4 = …. + 3,4 » pour 3,4 + …. = 4) : les lecteurs donnent l'ordre logique, la forme imprimée entre guillemets quand c'est utile. Unités en lettres arabes (م، صم، كغ، ل، د، مي، هآ، آر، صآ، س، دق، ث).

## 0. Bilan de la reprise du 2026-12-11 — ce que la lecture du manuel a corrigé

La première transcription ne lisait que 45 % du guide et aucune page du manuel ni du cahier. La lecture intégrale **renverse six bornes** que les 12 chapitres publiés suivent encore :

| # | Borne de la 1ʳᵉ fiche | Ce que disent les sources | Preuve |
| --- | --- | --- | --- |
| 1 | ⛔ × décimal × décimal (« = 6ème ») | ✅ **au programme** : leçon 49 « أنجز عمليّة ضرب عدد عشريّ في آخر عشريّ », facteurs jusqu'à 3 décimales (« 3,015 × 4,207 », « 53,409 × 1,05 »), × 0,1 / 0,01 / 0,001 de tête | `102511` p.131–133 ; guide p.85–86 (« 2,45 × 1,2 = 2,940 ») ; leçon 50 p.134 (« 24,108 × 38,9 ») ; juin p.198 (85,2 × 66,25) |
| 2 | ⛔ division par un décimal | ✅ **au programme** : leçon 57 « أنجز عمليّة قسمة قاسمها عدد عشريّ », diviseur jusqu'à 3 décimales (« 133,1 : 5,324 », « 0,840 : 0,105 », « 9 : 0,4 »), quotients exacts, méthode : multiplier dividende et diviseur par un même nombre | `102511` p.152–153 ; guide p.86–87 (« 3,84 : 1,2 = 3,2 », « 174,54 : 1,5 = 116,36 ») ; جذاذة 57 « إنجاز العمليّات الأربع في مجموعة الأعداد العشريّة » |
| 3 | naturels « jusqu'aux millions, 7 chiffres » | ✅ **jusqu'aux milliards** : leçons 1, 3, 4 « الأعداد ذات 7 أرقام فأكثر », nombres à 12 chiffres (235 451 617 803), cahier p.5 tableau « قسم المليارات », jeu p.33 jusqu'à « مائة مليار » | `102511` p.4–16, p.33 ; `102509` p.5 |
| 4 | temps : conversions + « جمع/طرح » seulement | ✅ trois leçons : unités س/دق/ث (43), + et − de durées et d'horaires (44), **× d'une durée par un entier** (60) | `102511` p.118–123, p.162–163 |
| 5 | aires : cm², m², km² ; « conversions au-delà des trois unités » exclues | ✅ toute l'échelle **مم² · صم² · دسم² · م² · دكم² · هم² · كم²** (leçons 27–28) **et** les **unités agraires** هكتار/آر/صنتيآر (leçon 32) | `102511` p.76–82, p.90–92 ; juin p.199 (6,4 هآ ، 0,64 هآ ، 6,4 آر) |
| 6 | angles : degrés au rapporteur ; « somme des angles = 180° » exclue | ✅ en plus : angles **متمّمة/مكمّلة** (90°/180°), **متجاورتان**, l'unité **غراد** (angle droit = 100 غراد), la **bissectrice** (leçon 31, rapporteur et compas) ; la **somme des angles du triangle** se découvre par mesure (leçon 58 ex.5 « ما مجموع أقيسة زوايا المثلّث أ ب ج ؟ ») | `102511` p.84–89, p.154–157 |

Et dans l'autre sens, deux contenus publiés **dépassent** les sources : la **النسبة المئويّة** (chapitre 10 — aucune leçon, aucun exercice du manuel, aucune épreuve ; elle n'apparaît que dans la théorie du maître p.69) et la **comparaison / simplification formalisées des fractions** (chapitre 07 — la leçon 25 évoque des écritures égales sans règle ; la seule conversion est fraction décimale → écriture décimale, leçon 56). Enfin **huit notions du manuel n'ont aucun chapitre** (opérations sur les entiers, repérage sur quadrillage, angles et bissectrice, triangles et hauteurs, unités d'aire et agraires, division décimale, mesure du temps, organisation des données) : le §4 les codifie en chapitres `13` à `20`.

## 1. Cadre & compétences (الكفايات — خارطة البرنامج, guide p.89 ; manuel p.168 ; المقدّمة p.3–5)

Le guide imprime, en tête du **القسم العملي**, une **خارطة البرنامج** (p.89) qui formalise les compétences en grille **5 فترات × 3 مجالات** (la grille est rognée dans le PDF lui-même, colonne de la 1ʳᵉ période en marge). Les trois **مجالات** :

- **(ligne 1) الأنشطة العدديّة — توظيف العمليّات على الأعداد** : « إنجاز العمليّات الأربع في مجموعة الأعداد الصّحيحة الطّبيعيّة » puis « ... في مجموعة الأعداد العشريّة » (les quatre opérations dans les naturels puis dans les décimaux — sans restriction sur la nature du second facteur ou du diviseur : leçons 48–50, 52, 56, 57).
- **(ligne 2) معالجة المعطيات + الحساب الذّهني** : « بناء جداول وبيانات إحصائيّة واستثمارها » (construire et exploiter tableaux et graphiques statistiques) et « إجراء عمليّات ذهنيّة » (calcul mental, réparti leçon par leçon, guide p.91).
- **(ligne 3) الأنشطة الهندسيّة وأنشطة القيس** : « التّصرّف في وحدات قيس الكتل » (القنطار والطّنّ), « ... المساحة » (م² et ses parties, ses multiples, unités agraires), « ... الزّمن » ; « إنجاز عمليّات جمع وطرح في نطاق الأعداد الّتي تقيس الزّمن » (P4) puis, en P5, « إنجاز عمليّات جمع وطرح وضرب في نطاق الأعداد الّتي تقيس الزّمن » (le ضرب est dans la خارطة elle-même, R-7 ; leçon 60) ; constructions (cercle, médiatrice, perpendiculaires et parallèles, bissectrice, triangles et hauteurs, rectangle et carré par diagonales et axes) ; symétrie axiale sur quadrillage.

**Approche par situations-problèmes** (المقدّمة p.3–5) : chaque leçon suit **أستحضر → أستكشف → أتدرّب → أوظّف** (manuel) ; le guide parle d'**استكشاف → بناء → توظيف**, avec **التّقييم التّكويني** intégré. Chaque période se clôt par « أتدرّب على حلّ المسائل », « أوظّف مكتسباتي وأقيّمها » et « أتسلّى ».

**Plafond numérique du niveau** : naturels **jusqu'aux milliards** (leçons 1–4 : « ذات 7 أرقام فأكثر », jusqu'à 12 chiffres, 4 classes : الوحدات، الآلاف، الملايين، المليارات) ; décimaux jusqu'aux **millièmes** (une fois les dix-millièmes : « 0,0245 م », « 4,9715 كغ ») ; **les quatre opérations dans les décimaux**, quotients toujours **exacts** dans le manuel (aucun quotient approché). La grande nouveauté du niveau est l'**entrée dans les nombres décimaux** (période 4) et leurs opérations (période 5).

## 1 bis. La barre d'évaluation — les quatre épreuves du guide (p.167–206)

Le guide fournit quatre épreuves complètes (énoncés, critères, barème, corrigé) : **الاختبار التوجيهي** (septembre, p.168–176, acquis de 4ᵉ), **fin du 1ᵉʳ trimestre** (décembre, p.177–184), **fin du 2ᵉ trimestre** (mars, p.185–197), **fin de 5ᵉ** (juin, p.198–206). Modèle commun : 4 **معايير الحدّ الأدنى** (مع 1 التأويل الملائم · مع 2 صحّة الحساب · مع 3 الاستعمال الصحيح لوحدات القيس · مع 4 خاصيات الأشكال الهندسية) + 1 **معيار التميّز** (مع 5), 4 **مستويات التملّك**. Les énoncés, barèmes et corrigés sont transcrits au §9 ; ce qu'ils fixent pour le scope :

- **Décembre** : masses en écriture complexe (« 3 ط و 6 ق و 90 كغ = 3 690 كغ »), quatre opérations sur les entiers (dont division par 2 chiffres : « 3 690 : 18 = 205 »), prix en مي jusqu'à 7 chiffres, symétrie axiale sur quadrillage (serres symétrisées par rapport à une droite), lecture d'un tableau ; questions à **2 étapes** au plus (« الأداء المنتظر », p.180).
- **Mars** : aires en آر et م² avec décimaux (« 35,5 آر = 3550 م² »), + et − de décimaux, quintaux décimaux convertis (« 31,75 ق = 3175 كغ »), **+ et − de durées et d'horaires** (« 13 − 4 س و 45 دق = 8 س و 15 دق »), **bissectrices au compas** dans un triangle (p.189).
- **Juin** : produit de deux décimaux (« 85,2 × 66,25 »), fraction d'un prix (« 3/100 »), horaires et durées (journée de travail, pause de 45 دق), aires agraires décimales (« 6,4 هآ ، 0,64 هآ ، 6,4 آر »), rectangle et carré construits à partir d'une diagonale.

## 2. Plan annuel — 5 فترات, 63 leçons (guide p.89–92 ; manuel p.168)

> **Structure officielle** : 5 فترات datées par le calendrier scolaire (guide p.92) — **1** : rentrée → vacances de mi-1ᵉʳ trimestre ; **2** : → vacances d'hiver ; **3** : → vacances de mi-2ᵉ trimestre ; **4** : → vacances de printemps ; **5** : → fin d'année. **Volume** : 5 ساعات/أسبوع, ≈ 32 semaines ; chaque leçon = **3 حصص** (120 à 180 دق, guide p.93).
> **Manuel** : 63 leçons — P1 leçons 1–11 (p.4–34), P2 12–23 (p.35–65), P3 24–35 (p.66–97), P4 36–47 (p.98–127), P5 48–63 (p.128–167) ; p.168 « خارطة البرنامج » (table des matières en colonnes par période, rognée par le bord de page pour P1–P2 : la liste ci-dessous est reconstituée sur les bandeaux de chaque leçon).

| Leçon | Titre (bandeau du manuel) | p. | → chapitre |
| --- | --- | --- | --- |
| **P1** 1 | أكوّن الأعداد ذات 7 أرقام فأكثر وأكتبها وأقرؤها | 4–7 | `01` |
| 2 | أحدّد إحداثيّات عقدة على الشّبكة | 8–10 | `14` |
| 3 | أفكّك الأعداد ذات 7 أرقام فأكثر وأركّبها | 11–13 | `01` |
| 4 | أقارن الأعداد ذات 7 أرقام فأكثر وأرتّبها | 14–16 | `01` (+ `20`) |
| 5 | أتدرّب على حلّ المسائل | 17–18 | `01`, `20` |
| 6 | أرسم صورة شكل على الشّبكة باستعمال التّناظر المحوري | 19–22 | `12` (+ `14`) |
| 7 | أوظّف الجمع والطّرح والضّرب على الأعداد الصّحيحة الطّبيعيّة | 23–25 | `13` |
| 8 | أوظّف القسمة على الأعداد الصّحيحة الطّبيعيّة | 26–29 | `06` |
| 9 | أتدرّب على حلّ المسائل | 30 | `13`, `06` |
| 10 | أوظّف مكتسباتي وأقيّمها | 31–32 | transversal (`06`, `09`, `14`, `20`) |
| 11 | أتسلّى | 33–34 | `01` |
| **P2** 12 | أنجز عمليّة القسمة على عدد ذي رقمين | 35–38 | `06` |
| 13 | أتصرّف في وحدات قيس الكتل : القنطار والطّنّ | 39–41 | `08` |
| 14 | أتعرّف الدّائرة والقرص الدّائري | 42–46 | `11` |
| 15 | أتدرّب على حلّ المسائل | 47 | `08`, `20` |
| 16 | أرسم الموسّط العموديّ لقطعة مستقيم | 48–50 | `11` |
| 17 | أنجز عمليّة قسمة على عدد ذي 3 أرقام فأكثر | 51–53 | `06` |
| 18 | أتدرّب على حلّ المسائل | 54 | `06`, `09` |
| 19 | أوظّف الدّائرة في البناءات الهندسيّة | 55–56 | `11` |
| 20 | أرسم المستقيمات المتعامدة والمستقيمات المتوازية | 57–60 | `11` |
| 21 | أتدرّب على حلّ المسائل | 61–62 | `06`, `08` |
| 22 | أوظّف مكتسباتي وأقيّمها | 63–64 | transversal (`06`, `08`, `09`) |
| 23 | أتسلّى | 65 | `13` |
| **P3** 24 | أتعرّف سلسلتين من الأعداد الصّحيحة الطّبيعيّة المتناسبة طردًا | 66–69 | `10` |
| 25 | أكوّن الأعداد الكسريّة وأكتبها وأقرؤها | 70–74 | `07` |
| 26 | أتدرّب على حلّ المسائل | 75 | `10`, `07` |
| 27 | أتصرّف في وحدات قيس المساحة : المتر المربّع وأجزاؤه | 76–79 | `17` |
| 28 | أتصرّف في وحدات قيس المساحة : المتر المربّع ومضاعفاته | 80–82 | `17` |
| 29 | أتدرّب على حلّ المسائل | 83 | `09`, `17`, `07` |
| 30 | أرسم الزّوايا وأقيسها | 84–86 | `15` |
| 31 | أرسم منصّف الزّاوية | 87–89 | `15` |
| 32 | أتصرّف في وحدات القيس الفلاحيّة | 90–92 | `17` |
| 33 | أتدرّب على حلّ المسائل | 93–94 | `09`, `17`, `07` |
| 34 | أوظّف مكتسباتي وأقيّمها | 95–96 | transversal (`10`, `07`, `15`, `17`) |
| 35 | أتسلّى مع الأشكال الهندسيّة | 97 | `09` |
| **P4** 36 | أكوّن الأعداد العشريّة وأكتبها وأقرؤها | 98–101 | `02` |
| 37 | أفكّك الأعداد العشريّة وأركّبها | 102–104 | `02` |
| 38 | أقارن الأعداد العشريّة وأرتّبها | 105–107 | `03` (+ `20`) |
| 39 | أتدرّب على حلّ المسائل | 108–109 | `03`, `04`, `20` |
| 40 | أتصرّف في الأعداد العشريّة | 110–113 | `02`, `03` (+ `20`) |
| 41 | أجمع الأعداد العشريّة وأطرحها | 114–116 | `04` |
| 42 | أتدرّب على حلّ المسائل | 117 | `04`, `10` |
| 43 | أتصرّف في وحدات قيس الزّمن : السّاعة – الدّقيقة – الثّانية | 118–119 | `19` |
| 44 | أجمع وأطرح الأعداد الّتي تقيس الزّمن | 120–123 | `19` |
| 45 | أتدرّب على حلّ المسائل | 124 | `19`, `05`, `06` |
| 46 | أوظّف مكتسباتي وأقيّمها | 125–126 | transversal (`07`, `04`, `19`) |
| 47 | أتسلّى | 127 | `15`, `19` |
| **P5** 48 | أنجز عمليّة ضرب عدد عشري في آخر صحيح | 128–130 | `05` |
| 49 | أنجز عمليّة ضرب عدد عشريّ في آخر عشريّ | 131–133 | `05` |
| 50 | أنجز عمليات الجمع والطّرح والضّرب في مجموعة الأعداد العشريّة | 134–135 | `04`, `05` |
| 51 | أتدرّب على حلّ المسائل | 136–137 | `05`, `17`, `08` |
| 52 | أقسم عددًا عشريًا على عدد صحيح طبيعيّ | 138–140 | `18` |
| 53 | أرسم كلاًّ من المستطيل والمربّع استنادا إلى القطرين ومحاور التّناظر | 141–144 | `11`, `12` |
| 54 | أتدرّب على حلّ المسائل | 145–146 | `07`, `08`, `11`, `05` |
| 55 | أوظّف مكتسباتي وأقيّمها | 147–148 | transversal (`09`, `05`, `08`, `07`) |
| 56 | أقسم عددًا صحيحا طبيعيّا على عدد آخر صحيح طبيعيّ (يكون الخارج عددًا عشريًّا) | 149–151 | `18` (+ `07`) |
| 57 | أنجز عمليّة قسمة قاسمها عدد عشريّ | 152–153 | `18` |
| 58 | أتعرّف المثلّثات وأرسمها (table p.168 : « … بأنواعها … ») | 154–157 | `16` |
| 59 | أتعرّف ارتفاعات المثلّث وأرسمها | 158–161 | `16` |
| 60 | أنجز عمليّة الضّرب على الأعداد الّتي تقيس الزّمن | 162–163 | `19` |
| 61 | أتدرّب على حلّ المسائل | 164 | `07`, `19`, `10`, `09` |
| 62 | أوظّف مكتسباتي وأقيّمها | 165–166 | transversal (`09`, `16`, `08`, `07`) |
| 63 | أتسلّى | 167 | `12`, `11` |

Le détail de chaque leçon (activités, données, demandes, vocabulaire, bornes, renvois au كرّاس) est au **§7** ; les مذكّرات et جذاذات du guide au **§8**.

### Domaine **الأنشطة العدديّة** — bornes par thème

#### الأعداد الصّحيحة الطّبيعيّة الكبيرة (P1 ; leçons 1, 3, 4, 5, 9, 11) → `01`
- **Contenu** : lire, écrire (en chiffres et en lettres), décomposer/recomposer (additive et multiplicative : « 7 × 1 000 000 + … »), comparer, ranger les nombres « ذات 7 أرقام فأكثر » ; nombre de millions / de milliards contenus dans un nombre ; classes et rangs (الآحاد، العشرات، المئات de chaque صنف) ; multiplication par 10, 100, … 1 000 000. Contextes : populations, superficies, statistiques de 2001.
- **Vocabulaire** : عدد، رقم، رتبة، صنف (قسم), الوحدات، الآلاف، الملايين، المليارات، أفكّك، أركّب، أقارن، أرتّب تصاعديًّا/تنازليًّا، عدّاد.
- ✅ INCLUS : jusqu'à **12 chiffres** (centaines de milliards ; jeu p.33 « مائة مليار »). ⛔ EXCLU : nombres négatifs ; écriture en puissances de 10 (le jeu p.33 manipule 10, 100… sans notation d'exposant).

#### العمليّات على الأعداد الصّحيحة (P1–P2 ; leçons 7, 9, 23) → `13`
- **Contenu** : addition, soustraction, multiplication posées d'entiers jusqu'à 10 chiffres ; multiplication par un nombre de 3 chiffres (« 57 863 × 257 ») ; ordre de grandeur et contrôle d'un résultat (calculs à juger صواب/خطأ, ex. « 14 870 971 » volontairement faux, p.23) ; problèmes à plusieurs étapes ; jeu « أتسلّى » p.65 (atteindre un nombre avec les quatre opérations).
- ✅ INCLUS : + − × posés sur entiers ≤ 10 chiffres, estimation, parenthèses dans une expression à 2 opérations. ⛔ EXCLU : priorité des opérations sans parenthèses formalisée ; puissances.

#### القسمة (P1–P2 entiers → `06` ; P5 décimaux → `18`)
- **Entiers (leçons 8, 12, 17 ; guide p.112)** : vocabulaire **المقسوم، القاسم، الخارج، الباقي** ; relation **المقسوم = (القاسم × الخارج) + الباقي**, **الباقي < القاسم** ; nombre de chiffres du خارج avant de poser ; écriture horizontale. **P1 : diviseur à 1 chiffre** (dividende jusqu'à 8 chiffres : « 40 101 204 ») ; **P2 : diviseur à 2 chiffres** (24 à 90, dividende jusqu'à 7 chiffres en problème : « 7 880 650 : 20 ») **puis à 3 chiffres et plus** (217 → **4 028**, « 2500 », « 1 300 »). Moyenne (معدّل) comme application.
- **Décimaux (leçons 52, 56, 57 ; guide p.86–87)** : décimal : entier (dividende à 1–3 décimales, diviseur jusqu'à 3 chiffres : « 225 ») ; entier : entier **à quotient décimal** (« 45 : 12 », « 434 : 124 », « 9 : 60 ») et fraction décimale → écriture décimale (« 51701/10000 ») ; **division par un décimal** (diviseur jusqu'à 3 décimales) par **conservation du quotient** (« 28 : 4 = 2,8 : 0,4 ») ; : 10 / 100 / 1000 et : 0,1 / 0,01 / 0,001 / 0,0001 de tête.
- ✅ INCLUS : tout ce qui précède, **quotients exacts** (entiers, 1 ou 2 décimales). ⛔ EXCLU : quotient approché, quotient décimal illimité (périodique) ; arrondi d'un quotient.

#### الأعداد العشريّة — sens, comparaison (P4 ; leçons 36–40) → `02`, `03`
- **Contenu** : former, écrire, lire un décimal en contexte de mesure ; **الجزء الصّحيح / الجزء العشريّ**, **الأعشار، الأجزاء المائويّة، الأجزاء الألفيّة** (vocabulaire du manuel) ; fraction décimale ↔ écriture à virgule ; décomposer/recomposer (« أركّب الأجزاء الألفيّة مع الأجزاء المائويّة مع الأعشار مع الجزء الصّحيح ») ; comparer, ranger, encadrer, intercaler ; zéros inutiles ; « أتصرّف في الأعداد العشريّة » (leçon 40 : changer d'unité, lire des données statistiques réelles, « ألف هكتار », « مليون دينار »).
- ✅ INCLUS : jusqu'aux **millièmes** (dix-millièmes ponctuellement), jusqu'à 6 chiffres entiers (« 901 030,012 »). ⛔ EXCLU : nombres négatifs (les températures de la leçon 39 sont toutes positives) ; écriture scientifique ; arrondi formalisé.

#### العمليّات على الأعداد العشريّة — +, −, × (P4–P5 ; leçons 41, 48, 49, 50 ; guide p.84–86) → `04`, `05`
- **+ et −** : pose avec virgules alignées, compléter par des zéros, retenue et emprunt sur la partie décimale (« 20 − 19,9 », « 6,001 − 5,99 »), sommes de 2 à 3 termes, contrôle par estimation.
- **×** : décimal × entier (facteur entier jusqu'à 3 chiffres, décimal jusqu'à 3 décimales : « 8,947 », « 0,206 ») ; **décimal × décimal** posé (« 3,015 × 4,207 », 6 décimales au produit) ; × 10/100/1000 et **× 0,1 / 0,01 / 0,001** de tête (« 10000 × 0,0001 × 2,5 ») ; expressions à 2 opérations avec parenthèses (leçon 50) ; aires et prix décimaux.
- ✅ INCLUS : tout ce qui précède. ⛔ EXCLU : × par un décimal de plus de 3 décimales dans un calcul posé ; règles de priorité sans parenthèses.

#### الكسور (P3 ; leçon 25, + 26, 29, 33 ; leçon 56 pour fraction → décimal) → `07`
- **Contenu** : former, écrire, lire une fraction (« العدد الكسريّ » : بسط، مقام) ; fraction d'une figure (partie colorée), **fraction d'une quantité** (« 2/3 من … ») et relation partie/tout ; écritures égales **évoquées sur figure, sans règle** ; fraction décimale → écriture décimale (leçon 56 ex.4–5 : 1/2 ; 3/5 ; 3/4 ; 1/5 ; 1/4 ↔ 0,5 ; 0,6 ; 0,75 ; 0,2 ; 0,25).
- ✅ INCLUS : sens, lecture/écriture, fraction d'une quantité, fraction d'une aire, fractions usuelles ↔ décimaux. ◐ ÉVOQUÉ : égalité de deux écritures fractionnaires sur une figure. ⛔ EXCLU : **règle de simplification (اختزال)**, **comparaison formalisée**, addition/soustraction de fractions (la 6ème les introduit : `6eme-base/maths.md` §3).

#### التّناسب (P3 ; leçons 24, 26, 42 ; guide théorie p.55–72) → `10`
- **Contenu (manuel)** : reconnaître deux suites d'entiers **متناسبتين طردًا** dans un tableau ; compléter par **opérateur** (× / :), par les **propriétés additives** (« دون استعمال الضّرب والقسمة »), par le **معامل التّناسب** ; **produit en croix** pour tester (« 75 × 200 » comparé à « 50 × 300 ») ; quatrième proportionnelle « بطريقتين ».
- ✅ INCLUS : tableaux de proportionnalité à entiers (une écriture fractionnaire par km : « 8 ل في كلّ 100 كم »), coefficient, propriétés, produit en croix comme test. ⛔ EXCLU : **النسبة المائويّة** (aucune leçon, aucun exercice, aucune épreuve — seulement dans la théorie du maître p.69 « النّسبة المائويّة وسلّم القيس ») ; **سلّم الرسم** formalisé (le manuel donne une échelle « 10 م بـ 1 صم » comme donnée, leçon 16) ; règle de trois nommée.

#### الحساب الذّهني (continu ; guide p.91)
- Une rubrique par leçon (table « توزيع مواضيع الحساب الذّهني على دروس الرّياضيات », p.91 — rognée dans le PDF, lue à l'image au §8 E) : compléments, doubles et moitiés, × et : par 10/100/1000 puis par 0,1/0,01/0,001, ordres de grandeur. Pas d'algorithme écrit imposé.

### Domaine **معالجة المعطيات** (leçons 4, 5, 10, 15, 25 ex.8, 38–40, 52 ; cahier p.6–8) → `20`
- **Indicateur (خارطة p.89)** : « بناء جداول وبيانات إحصائيّة واستثمارها ».
- **Contenu** : lire et compléter des **tableaux statistiques** (« جدول إحصائيّ », données INS 2001) ; lire un **diagramme en barres** (carburants vendus, p.31 ; masses d'œufs, p.47), un **diagramme en bâtons** (pyramide des âges, p.73) ; **tracer une ligne brisée** (« أرسم الخطّ البيانيّ الّذي يرمز إلى تغيّر الإنتاج من سنة إلى أخرى », cahier p.8) ; plus grande / plus petite valeur, variation d'une année à l'autre ; **moyenne (معدّل)** comme application de la division (leçons 12, 15, 52, 57 : « معدّل كتلة الشّكّ », moyennes pondérées par coefficients au collège p.152).
- ✅ INCLUS : lecture et construction de tableaux, diagrammes en barres/bâtons, ligne brisée ; moyenne arithmétique (et pondérée en lecture, leçon 57). ⛔ EXCLU : fréquences et pourcentages ; diagrammes circulaires ; médiane, étendue nommées.

### Domaine **أنشطة القيس** — bornes par thème

#### الأطوال، الكتل، السّعات (leçon 13 ; problèmes) → `08`
- **Longueurs** : كم، هم، دكم، م، دسم، صم، مم ; **masses** : **الطّنّ (ط)**, **القنطار (ق)**, كغ، هغ، دكغ، غ (leçon 13 : écritures complexes « 3 ط و 7 ق و 25 كغ », **1 ق = 100 كغ**, **1 ط = 10 ق = 1000 كغ**, « كتلة 1000 ل من الماء » = 1 ط) ; **capacités** : هل، دكل، ل، دسل، صل، مل ; tableau de conversion, × et : par 10/100/1000, y compris pour des mesures décimales (P4–P5) ; monnaie د/مي (1 د = 1000 مي).
- ✅ INCLUS : ces unités et leurs conversions ; problèmes après **توحيد الوحدة**. ⛔ EXCLU : volumes (= 6ème) ; unités de temps ici (→ `19`).

#### قيس المساحة — unités, unités agraires (leçons 27, 28, 32 ; P5 en décimaux) → `17`
- **Contenu** : le **م²** et ses parties **دسم²، صم²، مم²** (leçon 27), ses multiples **دكم²، هم²، كم²** (leçon 28) ; rapport **100** entre deux unités voisines ; tableau de conversion à 2 colonnes par unité ; écritures complexes « … و … » ; comparer, ranger ; **unités agraires** (leçon 32) : **الهكتار (هآ) = هم²**, **الآر (آر) = دكم²**, **الصّنتيآر (صآ) = م²**, « نصف هآ », « هآ ونصف » ; problèmes de prix au م² et de rendement à l'آر. P5 : aires agraires décimales (« 6,4 هآ ، 0,64 هآ ، 6,4 آر », juin).
- ✅ INCLUS : toutes ces unités et conversions. ⛔ EXCLU : unités de volume.

#### المحيط والمساحة (leçons 18, 29, 33, 35 ; P5 en décimaux ; guide p.128) → `09`
- **Contenu** : périmètre du carré (الضّلع × 4), du rectangle ((الطّول + العرض) × 2), d'une figure composée de rectangles et de carrés ; **aire** du carré et du rectangle (pavage puis calcul : الطّول × العرض), aire d'une figure composée, aire restante ; problèmes inverses (côté connaissant le périmètre ; largeur connaissant l'aire et la longueur : « 405 : 18 = 22,5 », « 6755 : 96,5 = 70 ») ; **aire comptée en carreaux** sur quadrillage (leçon 2 ; cahier p.6 : aire d'un triangle rectangle tracé sur la grille, l'unité étant le carreau).
- ✅ INCLUS : périmètre et aire du carré, du rectangle, des figures composées ; aire en carreaux. ⛔ EXCLU : **formule** de l'aire du triangle ; aire et périmètre du disque (π absent ; p.54 ex.2 donne le nombre de plants sans calcul d'aire) ; volumes.

#### قيس الزّمن (leçons 43, 44, 45, 60 ; juin p.199) → `19`
- **Contenu** : **السّاعة، الدّقيقة، الثّانية** (+ اليوم) — 1 س = 60 دق, 1 دق = 60 ث, 1 يوم = 24 س ; fractions d'heure ½, ¼, ⅓ ; conversions (jusqu'à 21 600 ث) ; **addition et soustraction** de durées en écriture complexe (avec retenue de 60) ; **horaires** : heure de début/fin, durée écoulée, notation « السّاعة 16 و5 دق » et « hh:mm » (horaire SNCFT, p.120 ; p.122 : tableau Tunis–Sfax en « السّاعة … و … دق »), « صباحًا / مساءً / ليلاً » ; **multiplication d'une durée par un entier** (leçon 60, multiplicateur jusqu'à 19 : temps de relais de natation, trajets aller-retour).
- ✅ INCLUS : tout ce qui précède. ⛔ EXCLU : division d'une durée par un entier ; calendrier (mois, années) ; lecture d'horloge à aiguilles (aucune sur ces pages ; le cadran de la leçon 47 p.127 est sans aiguilles) ; vitesse comme grandeur à calculer (aucune formule d = v × t ni calcul d'une vitesse). ◐ ÉVOQUÉ (R-7) : une **vitesse moyenne donnée comme taux** — « معدّل سرعة التّنقّل ← 80 كم في السّاعة » (leçon 45 p.124, distance à déduire d'une durée par proportionnalité) ; « طائرة تطير بسرعة الصّوت » (leçon 43 ex.7 p.119, tableau durée ↔ distance).

### Domaine **الأنشطة الهندسيّة** — bornes par thème

#### Repérage sur quadrillage (leçon 2 ; réemplois leçons 6, 10) → `14`
- **Contenu** : **إحداثيّات عقدة على الشّبكة** — une origine (0,0), **4 directions verbales** **يمين / شمال / أمام / وراء**, graduées 0 à 9 ; coordonnées notées « (8ي ، 5و) » ; placer un nœud, lire ses coordonnées, décrire un chemin ; tracer une figure à partir de nœuds (triangle rectangle en un nœud donné, cahier p.6).
- ✅ INCLUS : coordonnées entières 0–9 dans les quatre directions. ⛔ EXCLU : nombres négatifs, repère cartésien à axes numérotés (la direction est un mot, pas un signe).

#### Cercle, médiatrice, droites, constructions (leçons 14, 16, 19, 20, 53) → `11`
- **Cercle et disque (14)** : ensemble des points à même distance d'un centre ; **المركز، الشّعاع، الحبل (corde), القطر = 2 × الشّعاع** ; appartenance au cercle / au disque ; tracé au compas ; angle inscrit dans un demi-cercle **découvert** droit (ex.10–11).
- **Médiatrice (16)** : الموسّط العموديّ d'un segment, ensemble des points équidistants des extrémités, construit au compas ; échelle donnée comme donnée.
- **Constructions au cercle (19)** : au compas et à la règle non graduée — quadrilatère « أضلاعه متوازية مثنى مثنى » (le mot متوازي الأضلاع n'est pas imprimé), quadrilatère dont chaque diagonale est portée par la médiatrice de l'autre (carré si les sommets sont équidistants du centre, losange sinon — nom absent), rectangle et carré et le centre du cercle passant par leurs sommets, plan à l'échelle (1 م → 1 صم), frise de cercles et de losanges.
- **Perpendiculaires et parallèles (20)** : tracer la perpendiculaire et la parallèle à une droite par un point, **à l'équerre et au compas** (sans équerre).
- **Rectangle et carré par diagonales et axes (53)** : rectangle — 2 axes (médiatrices des côtés), diagonales **de même longueur se coupant en leur milieu** ; carré — 4 axes dont les diagonales, diagonales **perpendiculaires** ; construire à partir d'une diagonale (juin p.200).
- **Vocabulaire** : دائرة، قرص دائريّ، مركز، شعاع، حبل، قطر، بركار، الموسّط العموديّ، مستقيمان متعامدان/متوازيان، الكوس، القطران، محور التّناظر، منتصف.
- ✅ INCLUS : tout ce qui précède. ⛔ EXCLU : longueur du cercle et aire du disque ; noms et propriétés formalisées du parallélogramme et du losange (construits, jamais nommés, leçon 19) ; trapèze.

#### Angles et bissectrice (leçons 30, 31, 47) → `15`
- **Contenu** : notation **[أب ، أج]** et « ب أ ج » (chapeau) ; types حادّة، قائمة، منفرجة ; mesurer et tracer au **rapporteur** en degrés entiers ; nécessité d'une unité commune (report sur calque) ; **angles adjacents** (متجاورتان), **complémentaires** (« الزّاوية المتمّمة », « متتامّتان », somme 90°) et **supplémentaires** (« الزّاوية المكمّلة », somme 180°) ; **le grade** (« الغراد ... قيس فتحة الزّاوية القائمة 100 غراد »), conversions degré ↔ grade (45° ↔ 50 غراد…) ; **bissectrice** (منصّف الزّاوية) au rapporteur et **au compas**, lien bissectrice ↔ médiatrice (ex.5 p.89), bissectrices de deux angles adjacents supplémentaires → 90°.
- ✅ INCLUS : tout ce qui précède. ⛔ EXCLU : angles opposés par le sommet, angles alternes-internes ; minutes d'angle.

#### Triangles et hauteurs (leçons 58, 59) → `16`
- **Contenu** : classer les triangles **par leurs côtés** (**متقايس الضّلعين، متقايس الأضلاع، عامّ**) et **par l'angle droit** (قائم الزّاوية) ; triangles superposables (متطابقان) ; construire au compas un triangle de côtés donnés, un triangle isocèle d'angle donné (« 74° », « 70° ») ; **somme des angles d'un triangle découverte par mesure** (ex.5 ; angles de l'équilatéral, angles à la base de l'isocèle) ; **triangle impossible** (« 7، 4، 2 », inégalité triangulaire non nommée) ; construire 60° et 30° au compas ; **hauteurs** : الارتفاع = plus court segment d'un sommet au côté opposé, perpendiculaire (ex.2 p.158), tracé à l'équerre et au compas, les trois hauteurs y compris dans le triangle rectangle et l'obtusangle (hauteurs extérieures) ; hauteur issue du sommet principal de l'isocèle et hauteurs de l'équilatéral (« لهذا الارتفاع أكثر من خاصّيّة », propriétés non nommées).
- ✅ INCLUS : tout ce qui précède. ◐ ÉVOQUÉ : somme des angles = 180° (constat de mesure, pas de démonstration). ⛔ EXCLU : formule d'aire du triangle ; médianes, centre de gravité, orthocentre nommés ; vocabulaire « حادّ/منفرج » pour le triangle (absent du manuel).

#### Symétrie axiale (leçons 6, 53, 63) → `12`
- **Contenu** : image d'une figure par symétrie axiale **sur quadrillage** (axes horizontaux et verticaux), axes de symétrie des figures usuelles par observation et pliage, axes du rectangle et du carré (leçon 53), figures-jeux (leçon 63).
- ✅ INCLUS : tout ce qui précède. ⛔ EXCLU : construction par rapport à un axe oblique aux instruments (non demandée dans le manuel), symétrie centrale.

## 3. Notes pédagogiques / méthode

- **Public ~10–11 ans**. La leçon du manuel est une suite d'activités **أستحضر** (rappel), **أستكشف** (situation de découverte), **أتدرّب** (entraînement), **أوظّف** (réinvestissement) ; les conclusions sont **à formuler par l'élève** (« ألاحظ وأستنتج », « أصوغ استنتاجا ») : **le manuel n'imprime presque aucun encadré de règle**. Les règles verbatim viennent du guide (théorie du maître p.35–87, objectifs des جذاذات p.138–157) ; le §7 le note leçon par leçon.
- **Structure d'un درس (guide p.93)** : 3 حصص — استحضار/استكشاف → تدريب → إدماج + تقييم ; 120 à 180 دق.
- **Contextes** : statistiques tunisiennes réelles (INS 2001), agriculture (oliviers, palmeraies, unités agraires), commerce en د/مي, sport scolaire, transport (horaires SNCFT). Les auteurs de chapitres peuvent reprendre ces cadres (corpus officiel, R-2) en citant `102511`.
- **Outils** : المسطرة المدرّجة, المنقلة, الكوس, البركار, ورقة شفّافة (calque) ; le compas sert aussi à construire perpendiculaires, parallèles, bissectrices et angles de 60°/30°.
- **Le كرّاس (`102509`)** porte les supports : quand un exercice du manuel renvoie « أنجز المطلوب على كرّاس الرّياضيات الصّفحة … التّمرين عدد … », le support est transcrit au §10.
- **Évaluation** : chaque période se clôt par « أوظّف مكتسباتي وأقيّمها » ; les quatre épreuves du guide (§1 bis, §9) fixent le niveau attendu : 4 critères minimaux + 1 d'excellence.

## 4. Chapitrage retenu (→ `manifest/5eme-base.json`)

> **Principe** : les 12 slugs publiés **gardent leur nom** (les élèves y ont une progression) ; leur notion est **recalée sur le manuel** ; les notions du manuel sans chapitre deviennent les chapitres `13` à `20`. Ordre pédagogique (le `displayOrder` des chapitres à écrire suivra cet ordre) : P1 `01` `14` `13` `06` `12` · P2 `08` `11` · P3 `10` `07` `17` `09` `15` · P4 `02` `03` `04` `19` `20` · P5 `05` `18` `16`. Chaque chapitre ≤ 8 notions.

| # | slug | notion (manuel) | leçons | période | manuel `102511` · pages |
| --- | --- | --- | --- | --- | --- |
| 1 | `01-grands-nombres` | الأعداد الكبيرة (حتى المليارات) : تكوين، قراءة، كتابة، تفكيك، تركيب، مقارنة، ترتيب | 1, 3, 4, 5, 11 | P1 | 4–7, 11–18, 33–34 |
| 2 | `02-nombres-decimaux` | الأعداد العشريّة : تكوين، قراءة، كتابة، تفكيك، تركيب، الكسر العشريّ، التّصرّف | 36, 37, 40 | P4 | 98–104, 110–113 |
| 3 | `03-comparaison-decimaux` | مقارنة الأعداد العشريّة وترتيبها وتأطيرها | 38, 39 | P4 | 105–109 |
| 4 | `04-addition-soustraction-decimaux` | جمع الأعداد العشريّة وطرحها | 41, 42, 50 | P4–P5 | 114–117, 134–135 |
| 5 | `05-multiplication-decimaux` | ضرب الأعداد العشريّة : عشريّ × صحيح، عشريّ × عشريّ، × 10/100/1000 و× 0,1/0,01/0,001 | 48, 49, 50, 51 | P5 | 128–137 |
| 6 | `06-division` | قسمة الأعداد الصّحيحة الطّبيعيّة : على رقم، على رقمين، على 3 أرقام فأكثر | 8, 9, 12, 17, 18, 21 | P1–P2 | 26–30, 35–38, 51–54, 61–62 |
| 7 | `07-fractions` | الأعداد الكسريّة : تكوين، قراءة، كتابة، الكسر من كمّية، الكسر العشريّ | 25, 26, 29, 33 | P3 | 70–75, 83, 93–94 |
| 8 | `08-mesure-grandeurs` | قيس الأطوال والكتل (القنطار والطّنّ) والسّعات وتحويلها | 13, 15, 21 | P2 | 39–41, 47, 61–62 |
| 9 | `09-perimetre-aire` | محيط ومساحة المربّع والمستطيل والأشكال المركّبة | 18, 29, 33, 35 | P2–P3 | 54, 83, 93–94, 97 |
| 10 | `10-proportionnalite-pourcentage` | التّناسب الطّرديّ : الجداول، معامل التّناسب، الخاصّيّات، الجداء المتقاطع | 24, 26, 42 | P3 | 66–69, 75, 117 |
| 11 | `11-geometrie` | الدّائرة والقرص، الموسّط العموديّ، المستقيمات المتعامدة والمتوازية، البناءات بالبركار، المستطيل والمربّع بالقطرين | 14, 16, 19, 20, 53 | P2, P5 | 42–46, 48–50, 55–60, 141–144 |
| 12 | `12-symetrie` | التّناظر المحوريّ على الشّبكة ومحاور تناظر الأشكال | 6, 53, 63 | P1, P5 | 19–22, 141–144, 167 |
| 13 | `13-operations-entiers` | الجمع والطّرح والضّرب على الأعداد الصّحيحة الطّبيعيّة | 7, 9, 23 | P1–P2 | 23–25, 30, 65 |
| 14 | `14-reperage-quadrillage` | إحداثيّات عقدة على الشّبكة | 2, 10 | P1 | 8–10, 31–32 |
| 15 | `15-angles-bissectrice` | الزّوايا : الرّسم، القيس بالدّرجة والغراد، المتمّمة والمكمّلة، المنصّف | 30, 31, 47 | P3 | 84–89, 127 |
| 16 | `16-triangles-hauteurs` | المثلّثات : أنواعها، رسمها، مجموع زواياها، ارتفاعاتها | 58, 59 | P5 | 154–161 |
| 17 | `17-unites-aire-agraires` | وحدات قيس المساحة (المتر المربّع وأجزاؤه ومضاعفاته) والوحدات الفلاحيّة | 27, 28, 32 | P3 | 76–82, 90–92 |
| 18 | `18-division-decimaux` | القسمة في مجموعة الأعداد العشريّة : عشريّ : صحيح، خارج عشريّ، القاسم عشريّ | 52, 56, 57 | P5 | 138–140, 149–153 |
| 19 | `19-mesure-temps` | قيس الزّمن : الوحدات، جمع المدد وطرحها، المواقيت، ضرب مدّة في عدد | 43, 44, 45, 60 | P4–P5 | 118–124, 162–163 |
| 20 | `20-donnees-statistiques` | تنظيم المعطيات : الجداول الإحصائيّة، المخطّطات، الخطّ البيانيّ، المعدّل | 4, 5, 15, 38–40 | P1–P4 | 14–18, 47, 105–113 |

> **Leçons transversales (R-7)** : les évaluations de fin de période **22, 34, 46, 55, 62** et les deux séances « أتدرّب على حلّ المسائل » **54** (p.145–146 → missions de `07`, `08`, `11`, `05`) et **61** (p.164 → missions de `07`, `19`, `10`, `09`) ne portent pas de notion propre : elles restent hors colonne « leçons » et alimentent les missions des chapitres indiqués au §2. R-7 a ajouté la leçon **9** à `06` (le §2 l'y envoie, sa p.30 y figurait déjà) et les p.**61–62** (leçon 21) à `08`.

> **Mise à niveau des chapitres publiés** (étape 4 du skill, après la validation de cette fiche) : `01` (milliards), `05` (× décimal × décimal, × 0,1…), `06` (retirer la division décimale, partie de `18` ; diviseurs jusqu'à 4 chiffres), `07` (retirer اختزال et comparaison formalisés), `08` (retirer la section temps, partie de `19` ; ajouter ق/ط en écriture complexe), `09` (retirer les unités d'aire, partie de `17`), `10` (retirer النسبة المئويّة), `11` (retirer angles et triangles, parties de `15` et `16` ; ajouter corde, constructions au compas, rectangle/carré par diagonales). Virgule « , » partout.

## 5. Sources croisées

- **Guide enseignant `502503`** : scope (خارطة p.89, objectifs des جذاذات), théorie du maître (p.35–87), épreuves et corrigés (p.167–206).
- **Manuel élève `102511`** : contenu, activités, données, bornes effectives — **source de vérité du scope élève** quand il dépasse ou restreint ce que la théorie du maître suggère (pourcentage : théorie seulement ; × et : décimaux : manuel + théorie p.85–87).
- **Cahier `102509`** : supports des exercices (§10).
- **Niveau suivant** `6eme-base/maths.md` (validée R-7 le 2026-10-19) : ⚠️ son § « Inflexions majeures de la 6ème » écrit « × décimal × décimal — nouveau (la 5ème se bornait à عشريّ × صحيح) » : c'est l'ancienne fiche 5ème qu'elle reprend ; le manuel 5ème enseigne déjà le produit de deux décimaux (leçon 49) et la division par un décimal (leçon 57). La 6ème les **consolide**. Constat à reporter dans la fiche 6ème à sa prochaine touche.
- **Niveau précédent** `4eme-base/maths.md` : l'épreuve d'orientation de septembre (§9 B1) mesure les acquis de 4ᵉ (entiers à 6 chiffres, + − × posés, division par 1 chiffre, périmètres).
- **Contenu publié** `content/math-5eme/` : 12 chapitres, écarts listés au §0 et au §4.

## 6. Incertitudes / à revérifier

- **p.168 du manuel et p.89/p.91 du guide rognés** par la CropBox du PDF : la liste des leçons P1–P2 est reconstituée depuis les bandeaux des leçons (fiable), la خارطة p.89 et la table du calcul mental p.91 sont lues sur ce qui est visible.
- **Titres en police non décodable** (AXtGIHaneLight / AXtAanjar, 3 948 caractères illisibles dans la couche texte du manuel) : tous lus à l'image.
- **Coquilles et [?] de la source** (à ne pas recopier dans le contenu) : listés au §11.3.
- **Leçon 49 ex.2** : « يفوقان من كلّ جهة بُعدَيْ الصّورة بـ 3 صم » — +3 cm de chaque côté (+6 cm par dimension) ou +3 cm par dimension : l'énoncé ne tranche pas. Ne pas reprendre tel quel.
- **Leçon 58 ex.5** : la longueur de [ب ج] n'est pas imprimée (le كرّاس p.28 — « ص 25 » dans le renvoi du manuel — donne la figure sans cote) ; R-7 : mesurée sur le PDF à l'échelle 1, [ب ج] ≈ 7,8 cm, **plus que 4 + 3 cm** : tel qu'imprimé, le triangle ne se construit pas [?] — ne pas reprendre le support tel quel (donner [ب ج] = 5 cm).

## 7. Manuel élève `102511` — les 63 leçons, page par page (lecture du 2026-12-11)



> Cinq lots de lecture (m1–m5). Chaque leçon : objectif, activités أستحضر / أستكشف / أتدرّب / أوظّف (énoncé, données, demande), encadrés, vocabulaire, bornes, renvois au كرّاس. ⚠️ Les flèches « → chapitre » de chaque titre sont celles des lecteurs, écrites contre l'**ancien** chapitrage (12 chapitres) : le rattachement retenu est celui du tableau du §2 et du §4 (une « lacune » signalée ici a désormais son chapitre `13`–`20`).

**Lot m1 — manuel élève `102511` « رياضيّات — السنة الخامسة من التعليم الأساسي », p.1–34**

Lecteur : m1. Plage : p.1–34 (pages liminaires + فترة 1 = **leçons 1 à 11**, la leçon 12 « أنجز عمليّة القسمة على عدد ذي رقمين » ouvre p.35 la 2ᵉ période — vérifié sur l'en-tête de p.35).
Méthode : chaque page lue **à l'image** (100 dpi, recadrages 200–250 dpi pour grilles, graphiques et calculs), texte décodé L2 en appui.
Convention : les nombres sont donnés dans leur **valeur logique**. ⚠️ Dans l'image, un nombre inséré dans une ligne arabe a souvent ses tranches inversées par le bidi (ex. p.6 l'image montre « 971 586 2 » pour 2 586 971 ; p.23 « 521 200 23 » pour 23 200 521) ; la valeur est confirmée par le contexte (suite de l'énoncé, résultats donnés) et par le texte décodé, qui, lui, sort les tranches dans l'ordre logique.
Les calculs en ligne sont parfois imprimés en ordre de lecture arabe (droite → gauche) : p.27 « 27 = 5 - 32 » se lit 32 − 5 = 27 ; p.23-24 cadres « 1 820 588 + 3 620 753 », « 4 835 602 − 9 580 937 » = 9 580 937 − 4 835 602. Recopiés tels qu'imprimés quand c'est signalé.

---

### Pages liminaires (p.1–3)

- **p.1** couverture intérieure : « الجمهوريّة التونسيّة — وزارة التربية — رياضيّات — السنة الخامسة من التعليم الأساسي ». التأليف : الباجي القروي، حسين المسلمي، البشير البرقاوي، توفيق البدوي. التقييم : فتحي الفخفاخ، الطاهر الدرّاع. المركز الوطني البيداغوجي.
- **p.2** « مرحبا بك في السنة الخامسة » — personnages récurrents de « مدرسة المنارة » : السيّد حازم (مدير المدرسة) ; العمّ «مسك» (عون التنظيف, n'a pas été à l'école, suit « دروس تعليم الكبار ») ; السيّدة نور (معلّمة السنة الخامسة) ; ses deux enfants : ضياء (تلميذ بالسنة السادسة) et أمل (تلميذة بالسنة الخامسة).
- **p.3** structure du livre (verbatim) : « يتكوّن كتابك من خمس فترات تتفرّع كل واحدة إلى مجموعة من مذكّرات الدّروس والتّمارين تتخلّلها حصص للتّدريب على حلّ المسائل وتنتهي كل فترة بمذكّرة لتوظيف المُكتسبات وتقييمها وبأخرى للتّسلية الفكريّة… ». Étapes d'une leçon (verbatim) :
  - « أستحضر : مرحلة الاستعداد للدّرس ومراجعة المُكتَسَبات الّتي ستساعدك على التعلّم الجديد. »
  - « أستكشف : مرحلة هامّة جدّا ستتعلّم فيها مفهوما جديدا لم تسبق لك مُخالطتُهُ. »
  - « أتدرّب : هي مرحلة تملّك المفهوم الجديد بما تتضمّنه من تدريبات قصيرة متتالية تُكْسِبُك مهاراتٍ جديدةً. »
  - « أوظّف : إنّها مرحلة التّدريب على حلّ المسائل، توظّف فيها كلّ المفاهيم الّتي اكتسبتها في الدّروس الماضية مع ما تعلّمته في الدّرس الجديد كما أنّه فرصة جديدة لتقييم مدى سيطرتك على هذه المفاهيم. »
  - Le كرّاس الرّياضيّات « يتضمّن تمارين التّعمير والتّكميل والرّسم » (pour ne pas écrire dans le livre et éviter la copie).

Constat général période 1 : **aucun encadré de règle / « ألاحظ وأستنتج » rédigé** dans le manuel ; les conclusions sont demandées à l'élève (« ألاحظ وأستنتج », « أصوغ استنتاجا ») sans texte de règle imprimé.

---

### Leçon 01 — أكوّن الأعداد ذات 7 أرقام فأكثر وأكتبها وأقرؤها · `102511` p.4–7 · فترة 1 · → chapitre `01-grands-nombres`
- **Objectif / مؤشّر** : former, écrire (chiffres et lettres), lire les nombres de 7 chiffres et plus, jusqu'à 12 chiffres (classes : الوحدات البسيطة، الآلاف، الملايين، المليارات) ; valeur d'un chiffre selon son rang (منزلة).
- **أستحضر** (p.4) :
  1. L'oncle مسك trouve dans la classe de 4ᵉ année un عدّاد (boulier) à 6 خانات ; il lit le nombre représenté : figure = **715 208** (disques 7-1-5-2-0-8). « أقرأ بدوري هذا العدد ».
  2. En bougeant les disques on obtient des nombres ; tableau المواصفات / العدد à compléter : أكبر عدد يتكوّن من 6 أرقام ; أصغر عدد يتكوّن من 6 أرقام ; « عددٌ ذو 6 أرقام عدد آلافه 437 ورقم آحاده 3 ورقما عشراته ومئاته على التّوالي : 4 وضعفه » (→ 437 843).
  3. « كيف يمكنني تكوين العدد 1 [?] مستعملا الخانات السّتّ لهذا العدّاد ؟ » — l'image montre « العدد 1 » suivi d'un blanc (probablement 1 000 000 tronqué à l'impression) ; « أساعد العمّ مسكا على تكوينه ».
- **أستكشف وأتدرّب** (p.4–7) :
  4. On accole au 1ᵉʳ عدّاد un 2ᵉ dont tous les disques sont sur 0 ; on bouge le disque de droite du 2ᵉ عدّاد (= 7ᵉ chiffre). Figure : 2ᵉ عدّاد « 0 0 0 0 0 2 » + 1ᵉʳ « 6 3 7 2 0 8 ». Tableau (العدد المثبت على العدّاد الأوّل / الرقم السّابع المضاف / العدد الجديد) : 637 208 / 2 ; 305 069 / 4 ; 500 102 / 5 ; 360 009 / 4 ; 980 006 / 5 ; 051 030 / 9. Demandes : lire, former, écrire et lire les nouveaux nombres ; « ماذا يمثّل الرّقم السّابع المضاف في كلّ مرّة ؟ إلى أيّ منزلة ينتمي ؟ ».
  5. Écrire en chiffres la population (سنة 2001) donnée en lettres : تونس « تسعة ملايين وسبعمائة ألف نسمة » ; البنغلاداش « مائة وثلاثة وثلاثون مليونا وخمسمائة ألف نسمة » ; الصّين « مليار ومائتان وثلاثة وسبعون مليونا وثلاثمائة ألف نسمة » ; الولايات المتّحدة الأمريكيّة « مائتان وأربعة وثمانون مليونا وخمسمائة ألف نسمة ». Puis (p.6) : « ما عدد سكّان الصّين بحساب المليون نسمة ؟ » ; « ما عدد سكّان تونس بحساب الألف نسمة ؟ » ; « … بحساب المائة ألف نسمة ؟ ».
  6. Sur le عدّاد : 2 586 971 ; مسك bouge les disques 8 et 9 → **342 586 971** et **452 586 971** ; lire ; « ما عدد الملايين في كلّ عدد ؟ » ; « ماذا يمثّل الرّقم أربعة في كلّ عدد ؟ ».
  7. أ- 3 étiquettes en papier portant chacune un nombre de 3 chiffres, accolées → nombre de 9 chiffres ; l'écrire, le lire. ب- permuter les étiquettes → autres nombres ; écrire, lire. ج- (p.7) les écrire dans le جدول المنازل du كرّاس (تمرين 8 ج ص 2) : tableau imprimé à 4 classes × (آ ع مآ) : قسم الوحدات البسيطة، قسم الآلاف، قسم الملايين، قسم المليارات.
  8. Sur le عدّاد : **451 617 803** ; on bouge le 10ᵉ disque à gauche, puis le 11ᵉ, puis le 12ᵉ → 5 451 617 803 ; 35 451 617 803 ; 235 451 617 803. أ- lire ; ب- « ما هو القسم الجديد في كلّ عدد ؟ » (→ المليارات).
  9. أ- reprendre le jeu des étiquettes avec une 4ᵉ étiquette (nombre de 3 chiffres) → nombres de 12 chiffres ; écrire, lire. ب- « ما عدد المليارات في كلّ عدد ؟ » ; ج- « ما عدد الملايين في كلّ عدد ؟ ».
- **أوظّف مكتسباتي** (p.7) : 10. « أتعرّف عدد سكّان قارّة إفريقيا » : « عدد سكّان قارّة إفريقيا هو عدد متكوّن من 9 أرقام مجموعها 20. مجموع أرقام قسم الملايين 20. لو أضفنا إلى رقم مئات الملايين 1 لأصبحت أرقام هذا القسم متساوية. » — « ما عدد سكّان قارّة إفريقيا ؟ » (→ 677 000 000, cohérent avec p.14).
- **Encadrés / règles** : aucun.
- **Vocabulaire officiel** : العدّاد، الخانة، القرص، الرّقم، العدد، المنزلة، القسم (قسم الوحدات البسيطة/الآلاف/الملايين/المليارات)، آحاد/عشرات/مئات (آ ع مآ)، مليون، مليار، الضِّعف، بحساب المليون/الألف/المائة ألف، جدول المنازل.
- **Bornes** : jusqu'à 12 chiffres (centaines de milliards) ; lecture/écriture en lettres des millions et milliards ; « nombre de millions / de milliards contenus » (troncature par classe). Contexte : populations 2001.
- **Renvois** : كرّاس تمرين 8 ج ص 2. Figures : bouliers à disques (6 خانات), tableau de numération à 4 classes.

### Leçon 02 — أحدّد إحداثيّات عقدة على الشّبكة · `102511` p.8–10 · فترة 1 · → chapitre `11-geometrie` (repérage sur quadrillage ; si 11 ne couvre pas le repérage → lacune partielle)
- **Objectif / مؤشّر** : repérer un nœud (عقدة) d'un quadrillage par ses إحداثيّات par rapport à une origine (الأصل), avec deux axes orientés : يمين / شمال (horizontal) et أمام / وراء (vertical). Notation : « (8ي ، 5و) », « (2أ…) » = nombre + initiale de direction ; p.32 en toutes lettres « (8 يمين، 6 أمام) ». Origine notée (0,0).
- **Mise en situation** (p.8) : l'oncle مسك raconte la légende « عليّ بن السّلطان » qui doit atteindre « قصر الغول » pour délivrer « الأميرة ».
- **أستحضر** : 1. « أنظر إلى الشّبكة بالتّمرين عدد 1 ص 2 من كرّاس الرّياضيات أذكر مكوّناتها ».
- **أستكشف** : 2. Grille à axes gradués 0–9 dans chaque direction (أمام en haut, وراء en bas, يمين à droite, شمال à gauche). « العقدة «ن» تمثّل موقع عليّ في الغابة » (ن = origine). Points relevés à l'image : أ (7ش ، 6أ) = position de la princesse ; ت (9ش ، 7أ) ; م (3ش ، 7أ) ; و (4ش ، 4أ) ; ع (8ش ، 3أ). أ- l'aider à atteindre la princesse « باتّباع أقصر مسلك » ; ب- présenter sa tentative ; ج- « أعبّر عن موقع الأميرة بزوج من الأعداد ».
- **أتدرّب** (p.9) :
  3. Dangers aux nœuds : م ← مارد ; ع ← عفريت ; و ← وحش ; ت ← تنّين. « أحدّد إحداثيّات كلّ عقدة من هذه العقد حتّى لا يمرّ بها الأمير ».
  4. Refuges : م1(8ي ، 5و)، م2(5ي ، 2أ)، م3(1ش ، 7و)، م4(8ش ، 0) — « أعيّن مواقع هذه الملاجئ على الشّبكة ».
  5. Le cheval caché au nœud (0,0) : « أذكر الحرف الّذي يرمز إلى هذه العقدة » ; « ماذا نسمّي هذه العقدة ؟ » ; « أصوغ استنتاجا على كرّاس المحاولات ».
- **أوظّف** :
  6. Lieu délimité par un polygone de sommets س(3ي ، 6و)، ص(3ي ، 9و)، ق(6ي ، 6و)، ك(6ي ، 9و) — « ما نوع هذا المضلّع ؟ أعلّل إجابتي » (carré 3×3).
  7. (p.10) Les lignes du كرّاس المحاولات forment une grille : fixer au milieu de la page un point «ن» origine ; tracer un rectangle de dimensions 5 et 3 (pas de grille) ; donner les coordonnées de ses sommets.
  8. Grille (كرّاس ex.8 ص 3) : أ (4ي ، 1أ), ب (2ش ، 1أ) (lus à l'image). Placer en rouge un nœud «ج» tel que le triangle أ ب ج soit « قائم الزّاوية في «أ» » ; calculer l'aire « متّخذا تربيعة الشّبكة وحدة قيس » ; déplacer ج pour obtenir « أصغر مساحة ممكنة » et la calculer.
- **Encadrés / règles** : aucun (conclusion demandée en 5).
- **Vocabulaire officiel** : الشّبكة، العقدة، الإحداثيّات، زوج من الأعداد، الأصل، يمين/شمال/أمام/وراء، المسلك (أقصر مسلك)، المضلّع، مثلّث قائم الزّاوية، تربيعة الشّبكة، وحدة قيس.
- **Bornes** : coordonnées entières de 0 à 9 dans les 4 directions (pas de nombres négatifs : la direction est un mot) ; aires comptées en carreaux.
- **Renvois** : كرّاس تمرين 1 ص 2 ; تمرين 8 ص 3. Figures : 2 grilles millimétrées roses avec axes.

### Leçon 03 — أفكّك الأعداد ذات 7 أرقام فأكثر وأركّبها · `102511` p.11–13 · فترة 1 · → chapitre `01-grands-nombres`
- **Objectif** : décomposer (تفكيك) un nombre de 7 chiffres et plus « وفقا للصّيغة القانونيّة » (somme de produits chiffre × puissance de 10) et recomposer (تركيب).
- **أستحضر** : absent.
- **أستكشف** (p.11) : 1. أ- « المسابقة الأولى » (jeu découvert par أمل sur ordinateur, joué avec ضياء) — « قانون اللّعبة » : partir de nombres de 7 chiffres et plus du tableau ; chaque joueur décompose le nombre proposé par l'adversaire « وفقا للصّيغة القانونيّة » ; gagne la manche le plus rapide sans erreur. Tableau : المرحلة الأولى : اللاعب 1 = 4 839 765, اللاعب 2 = 7 923 174 ; الثانية : 901 302 754 / 830 204 967 ; الثالثة : 54 809 120 304 / 76 980 201 403. ب- « المسابقة الثّانية » : chacun produit un nombre de 7 chiffres ou plus écrit selon sa forme canonique, l'adversaire recompose le nombre ; gagne le plus rapide sans erreur.
- **أتدرّب** (p.12) :
  2. Modèle : « 7 x 100 000 + 5 x 10 000 + 8 x 100 + 1 x 10 + 4 x 1 = 750 814 ». Même travail pour : 3 005 010 200 ; 98 000 217 305 ; 46 850 300 212.
  3. 3 clients retirent des sommes d'une banque ; tableau (الحريف / عدد الرّزم ذات مليون / عدد الأوراق المالية من فئة 10 دنانير / عدد الأوراق من فئة 5 دنانير) : 1 → 5 / 27 / (case grisée) ; 2 → 12 / (grisée) / 15 ; 3 → 21 / 56 / 12. « أحسب المبلغ المالي الّذي سحبه كلّ حريف ».
  4. Comptable d'un grand magasin : liasses (رزم) de 100 billets de même valeur. Tableau : فئة 5د → 5 رزم ; 10د → 2 ; 20د → 7 ; 30د → 4. « أحسب بالدّينار المبلغ الجمليّ لمقابيض هذا اليوم ».
- **أوظّف** (p.13) :
  5. السيّدة نور : « أتقاضى سنويّا سبعة ملايين وأربعمائة وثمانية وخمسين ألفا وتسعمائة وخمسة وسبعين مليما، أمّا أبوكما فيتقاضى سنويّا أكثر من دخلي بـ 1 350 000 مي ». « أبحث عن المداخيل السّنويّة لهذه العائلة ».
  6. « عدد سكّان البلاد التّونسيّة دون العشرة ملايين بثلاثمائة ألف ساكن ومساحتها تفوق 160 ألف كم2 بـ 2 155 كم2 (معطيات 2 001) ». Canada : population « بحساب المليون نسمة : 10 × 3 + 1 » ; aire « بحساب الألف كم2 : 9 × 1 000 + 97 × 10 ». Australie : population « 19 × 1 000 000 + 452 × 1 000 + 7 × 100 » ; aire « بحساب الألف كم2 : 7 × 1 000 + 741 ». « أعدّ جدولا أضبط فيه مساحة كلّ من هذه البلدان الثّلاثة وعدد سكّانه ».
  7. أ- tableau (البلد / المساحة بالكم2 / عدد السكّان) : الجزائر 2 381 741 / 32 500 000 ; المغرب 710 850 / 24 400 000 ; ليبيا 1 749 540 / 3 800 000 ; موريطانيا 1 032 455 / 2 000 000. ب- « أنسج على منوال التّمرين السّابق لأقدّم هذه المعطيات بكتابات أخرى ».
- **Encadrés** : aucun (la « صيغة قانونيّة » n'est définie que par le modèle de l'ex.2).
- **Vocabulaire officiel** : التّفكيك، التّركيب، الصّيغة القانونيّة، رزمة/رزم، فئة (ورقة نقديّة)، الأوراق الماليّة، المقابيض، المداخيل، المليم (مي)، كم2.
- **Bornes** : jusqu'à 11 chiffres (76 980 201 403) ; décomposition additive multiplicative ; multiplication par 10, 100, … 1 000 000 ; unités : دينار, مليم, كم2 (lecture seulement).
- **Renvois** : aucun renvoi au كرّاس.

### Leçon 04 — أقارن الأعداد ذات 7 أرقام فأكثر وأرتّبها · `102511` p.14–16 · فترة 1 · → chapitre `01-grands-nombres`
- **Objectif** : comparer et ranger (ترتيب تصاعديّ / تنازليّ) des nombres de 7 chiffres et plus ; critère du nombre de chiffres.
- **أستكشف** (p.14) : 1. Les 5 continents habités rangés par population décroissante : آسيا ← أمريكا ← أوروبّا ← إفريقيا ← أستراليا ; par aire décroissante : آسيا ← أمريكا ← إفريقيا ← أوروبّا ← أستراليا. Populations (non rangées) : 7 500 x 100 000 ; 17 x 1 000 000 + 500 x 1 000 ; 700 000 x 1 000 ; 34 x 100 000 000 ; 677 x 1 000 000. Aires en كم2 (non rangées) : 7 700 000 ; 30 330 000 ; 10 525 000 ; 42 000 000 ; 44 936 000. أ- « أعدّ جدولا إحصائيّا لعدد سكّان هذه القارّات ومساحاتها » ; ب- « ما عدد سكّان القارّات الخمس ؟ » ; ج- « ما مساحة القارّات الخمس ؟ ». Figure : globe terrestre.
- **أتدرّب** (p.15) : 2. Dépenses du « العنوان الأوّل » de ministères en 2001 (دينار) : التّربية 1 306 747 000 ; الصحّة العموميّة 529 329 000 ; التّجهيز والإسكان 69 997 000 ; الشّؤون الاجتماعيّة 111 917 000 ; الفلاحة 172 075 000. أ- classer selon le nombre de chiffres puis ranger par ordre croissant ; ب- le ministère qui dépense le plus (أعلّل) ; ج- le moins ; د- ranger par ordre croissant.
- **أوظّف** (p.15–16) :
  3. Répartition des eaux souterraines profondes (م3) par secteur, 2001 : الماء الصّالح للشّرب 183 900 000 ; السّياحة 4 800 000 ; الفلاحة 860 700 000 ; الصّناعة 69 100 000. أ- compléter (كرّاس ex.3 أ ص 3) « قطاع … يستهلك أكبر كمّيّة … لأنّ … » / « أصغر كمّيّة … » ; ب- ranger les 4 secteurs par ordre décroissant.
  4. Exportations / importations (دينار), 4 premiers mois 2001 : الصّادرات : جانفي 866 700 000 ; فيفري 739 000 000 ; مارس 790 100 000 ; أفريل 816 200 000. الواردات : جانفي 1 299 900 000 ; فيفري 1 090 500 000 ; مارس 1 028 200 000 ; أفريل 1 331 100 000. أ- compléter (كرّاس ex.4 أ ص 4) : mois de la plus grande / plus petite valeur des exportations et des importations, avec justification ; ب- comparer importations et exportations chaque mois et présenter ses observations.
- **Encadrés** : aucun.
- **Vocabulaire officiel** : أقارن، أرتّب، ترتيبا تصاعديّا / تنازليّا، أكبر/أصغر، جدول إحصائيّ، النّفقات، الصّادرات، الواردات، م3 (« المتر المكعّب » cité comme unité de lecture).
- **Bornes** : nombres jusqu'à 10 chiffres (1 331 100 000 ; 3 400 000 000) ; contexte statistique réel 2001.
- **Renvois** : كرّاس ex.3 أ ص 3 ; ex.4 أ ص 4.

### Leçon 05 — أتدرّب على حلّ المسائل · `102511` p.17–18 · فترة 1 · → chapitre `01-grands-nombres` (lecture de graphiques/tableaux : **aucun chapitre « données / statistique » → lacune partielle**)
- **Problème 1** (p.17) : une usine produit des comprimés contre la tension ; « الرّسم البيانيّ » (graphique en ligne brisée) donne la production annuelle « بحساب المليون قرص », années 1993 → 2003 (axe 1993…04, ordonnées 10…100). Valeurs lues sur l'image (points nommés أ…ل) : 1993 = 20 ; 94 = 30 ; 95 = 50 ; 96 = 50 ; 97 = 40 ; 98 = 30 ; 99 = 60 ; 2000 = 60 ; 01 = 40 ; 02 = 50 ; 03 = 50. Questions : أ- « متى بلغ الإنتاج أقصى حدّ له ؟ » ; ب- « … أدنى حدّ له ؟ » ; ج- (كرّاس ex.1 ج ص 4) « سجّل الإنتاج أكبر انحدار سنة … مقارنة بالسّنة السّابقة لها مباشرة وذلك بما قدره … قرص » ; « … أكبر تطوّر سنة … » ; د- (كرّاس ex.1 د ص 4) tableau : nombre de comprimés produits en 1995 et en 2000 « بحساب القرص / بحساب المائة قرص / بحساب الألف قرص ».
- **Problème 2** (p.18) : ضياء, pour un cours de géographie, relève la production de « الفسفاط الرّفيع » (بمليون الكغ) : 1995 = 16 ; 1996 = 19 ; 1997 = 17 ; 1998 = 13 ; 1999 = 14 ; 2000 = 12 ; 2001 = 9. أ- exprimer en kg la production max puis min ; ب- exprimer la production 2001 « بحساب الألف كغ ثمّ المائة كغ » ; ج- (كرّاس ex.2 ج ص 4) tableau « الإنتاج بحساب الكغ » + « التّرتيب » (rangs 1 à 7, ordre décroissant) ; د- année du plus fort recul par rapport à l'année précédente (أعلّل) ; هـ- année de la plus forte hausse, « ما قيمة هذا الانحدار ؟ » [sic] ; و- tracer « الخطّ البيانيّ » sur la grille (كرّاس ex.2 ص 5), noter ses observations.
- **Notions mobilisées** : grands nombres, conversion d'unité de compte (المليون/الألف/المائة), comparaison, différences, lecture et tracé de graphique en ligne.

### Leçon 06 — أرسم صورة شكل على الشّبكة باستعمال التّناظر المحوري · `102511` p.19–22 · فترة 1 · → chapitre `12-symetrie`
- **Objectif** : construire sur quadrillage l'image d'une figure par symétrie axiale (axes = axes de la grille, puis axe quelconque vertical/horizontal), reconnaître les axes de symétrie de figures usuelles et d'images.
- **أستحضر** (p.19) : 1. Le château du غول = triangle أ ب ج sur la grille ; « أحدّد إحداثيّات رؤوسه على كرّاس الرّياضيات التّمرين عدد 1 الصّفحة 5 ». Lu à l'image : أ (7ش ، 7أ), ب (7ش ، 3أ), ج (4ش ، 6أ).
- **أستكشف** (p.19–20) : 2. « قصر الغول مسحور يمكن أن يرى له الإنسان صورتين في موقعين آخرين على الشّبكة. إذا طوينا الشّبكة حسب المحور الأفقيّ ينطبق تمثيل القصر على إحدى الصّورتين ». أ- dessiner la 1ʳᵉ image, notée أ1ب1ج1 ; ب- coordonnées de ses sommets ; ج- comparer les deux figures ; د- compléter le tableau (كرّاس ex.2 د ص 5) « إحداثيّات رؤوس الأصل » أ( ، ) ب( ، ) ج( ، ) / « إحداثيّات رؤوس الصّورة » أ1 ب1 ج1 ; « ألاحظ وأستنتج » ; هـ- « الصّورة الثّانية للقصر مناظرة للأصل حسب المحور الثّاني للشّبكة » — la dessiner.
- **أتدرّب** (p.20) :
  3. (كرّاس ex.3 ص 6) dessiner « العقدة «ق1» المناظرة للعقدة «ق» وفق المحور الأفقيّ » ; dessiner « قطعة المستقيم [س1 ص1] المناظرة لقطعة المستقيم [س ص] وفق المحور العموديّ » ; expliquer la démarche.
  4. (كرّاس ex.4 ص 6) dessiner le symétrique de la 1ʳᵉ figure selon l'axe horizontal ; même travail pour la 2ᵉ.
  5. (كرّاس ex.5 ص 7) dessiner le symétrique du polygone أ ب د هـ selon l'axe vertical ; idem pour le polygone س ص و ق ف ن.
- **أوظّف** (p.21–22) :
  6. Formes géométriques dessinées : carré, triangle isocèle (pointe en bas), disque, rectangle, parallélogramme, losange. أ- chercher les axes de symétrie de chacune s'il y en a ; ب- ألاحظ وأستنتج.
  7. Trois dessins de tournesol (أ)(ب)(ج) avec une droite rouge : « رسم واحد يتوفّر فيه التّناظر وفقا للمحور الأحمر. أذكره » (à l'image : (ب) = axe au milieu de la fleur).
  8. Photo d'un édifice à coupole et son reflet (symétrie axe horizontal + vertical) : « أبحث عن محاور التّناظر فيها ».
  9. أمل veut continuer la broderie d'un couvre-bureau avec 3 autres motifs pour obtenir 4 motifs « كلّ منها مناظر لآخر حسب أحد محوريّ التّناظر في شكل الغطاء » ; compléter le dessin (كرّاس ex.9 ص 7). Figure : quadrillage avec motif rouge en coin haut-droit.
- **Encadrés** : aucun énoncé de propriété imprimé.
- **Vocabulaire officiel** : التّناظر المحوريّ، محور التّناظر، الصّورة، الأصل، مناظر/المناظرة، المحور الأفقيّ، المحور العموديّ، طيّ (طوينا… ينطبق)، قطعة المستقيم [س ص]، رأس/رؤوس، المضلّع.
- **Bornes** : symétrie sur quadrillage par rapport à des axes horizontaux/verticaux uniquement (pas d'axe oblique en construction) ; axes de symétrie des figures usuelles recherchés par observation.
- **Renvois** : كرّاس ex.1 ص 5 ; 2 د ص 5 ; 3 ص 6 ; 4 ص 6 ; 5 ص 7 ; 9 ص 7.

### Leçon 07 — أوظّف الجمع والطّرح والضّرب على الأعداد الصّحيحة الطّبيعيّة · `102511` p.23–25 · فترة 1 · → **AUCUN chapitre dédié (lacune)** : opérations sur les entiers naturels (les chapitres 04/05 sont « décimaux ») ; à rattacher à `01-grands-nombres` faute de mieux
- **Objectif** : addition, soustraction, multiplication d'entiers (grands nombres) ; contrôle d'un résultat (opération inverse, ordre de grandeur, chiffre des unités) ; recherche du terme manquant.
- **أستكشف** (p.23) : 1. أ- أمل utilise une calculatrice : 5 310 217 + 17 890 304 ; résultat affiché 23 200 521 ; elle refait l'opération sur le كرّاس المحاولات. « أتأكّد بدوري من صحّة النّتيجة ». ب- أمل soustrait un terme de la somme : donner le résultat sans calcul ; écrire l'opération qui vérifie. ج- ضياء calcule sur papier 57 863 x 257 et écrit **14 870 971** : « أتأكّد من صحّة عمل ضياء وأبحث عن الخطإ إن وجد وعن أسبابه » (produit exact 14 870 791 → erreur volontaire : chiffres permutés).
- **أتدرّب** (p.23–24) :
  2. Cadre : 3 620 753 + 1 820 588 ; choisir le résultat sans calculer parmi 5 441 341 – 6 054 341 – 4 013 741 ; vérifier.
  3. Cadre : 9 580 937 − 4 835 602 ; choisir parmi 4 745 335 – 4 755 335 – 5 745 335 ; أ- l'écrire sans calcul ; ب- vérifier ; ج- « أحدّد سبب الخطإ في كلّ من العددين الآخرين ».
  4. Compléter (كرّاس المحاولات) : « …… = 3 x 15 000 000 + 20 000 000 » ; « 40 270 000 = 2 x 30 000 000 − …… » ; « 100 500 000 = …… − 3 x 50 000 000 » ; « 70 000 000 = (…… − 65 000 000) + 35 000 000 ».
  5. Remplacer chaque point par le chiffre convenable (opérations à trous, tel qu'imprimé) : addition « 1 0 1 . 1 . 3 + 9 . 9 . 9 9 = . 0 1 0 1 0 2 » ; soustraction « 4 . 5 1 0 − . 8 . 3 7 = . 8 5 7 3 ».
  6. (كرّاس ex.6 أ ص 8) أ- écrire chaque fois le nombre de pièces/billets pour obtenir la somme ; ب- « هل يمكن الحصول على ألف دينار بأوراق من فئة 30 د فقط ؟ أعلّل » ; ج- obtenir 1 000 dinars avec le moins de billets possible.
- **أوظّف** (p.25) :
  7. Échanges commerciaux extérieurs 2001 (دينار) : المواد المنجميّة 236 600 000 ; الجلود والأحذية …… ; الفلاحة والصّناعات الغذائيّة …… ; الجملة 1 832 000 000. « قيمة مبادلات منتوج الفلاحة والصّناعات الغذائيّة أصغر من 5 أضعاف قيمة مبادلات المواد المنجميّة بـ 1 200 000 دينار ». أ- compléter le tableau ; ب- observer et conclure.
  8. Entreprise de 1250 personnes (عملة، إطارات فنّيّة، إداريّون) touchant ensemble 372 000 دينار par mois ; 150 cadres techniques à 650 د en moyenne, 75 administratifs à 380 د en moyenne. أ- salaire mensuel total des ouvriers ; ب- « أحدّد المعطى الدّخيل » (le 1250) ; ج- proposer une question qui l'exploite et y répondre.
- **Encadrés** : aucun.
- **Vocabulaire officiel** : الجمع، الطّرح، الضّرب، حدّا العمليّة، المجموع، النّتيجة، أتأكّد من صحّة، الخطأ، ضعف/أضعاف، المعطى الدّخيل، الآلة الحاسبة.
- **Bornes** : entiers jusqu'à 10 chiffres ; multiplication par un nombre de 3 chiffres (57 863 × 257) ; pas de division ici.
- **Renvois** : كرّاس ex.6 أ ص 8.

### Leçon 08 — أوظّف القسمة على الأعداد الصّحيحة الطّبيعيّة · `102511` p.26–29 · فترة 1 · → chapitre `06-division`
- **Objectif** : division euclidienne (قسمة إقليديّة) : dividende, diviseur, quotient, reste ; condition reste < diviseur ; écriture « المقسوم = القاسم × الخارج + الباقي » (وضع أفقيّ) ; nombre de chiffres du quotient.
- **أستحضر** (p.26) :
  1. Jeu ضياء / أمل : l'un donne dividende et diviseur (dividende ≤ 2 chiffres), l'autre donne quotient et reste. Couples : (9 ، 72) ; (8 ، 65) ; (7 ، 54) ; (9 ، 81) ; (8 ، 79) ; (3 ، 26) ; (6 ، 33) ; (4 ، 32). Classer en écritures à reste nul / non nul ; أ- « أعبّر عن كلّ عمليّة قسمة بالكتابة المناسبة » ; ب- ألاحظ وأستنتج.
  2. « أتأمّل الكتابات الرّياضيّة التّالية وأبدي رأيي في كلّ منها إن كانت تمثّل قسمة إقليديّة أم لا وأعلّل إجابتي » : « 1 + 6 x 8 = 49 » ; « 43 + 7 x 6 = 85 » ; « 0 + 5 x 5 = 25 » ; « 7 + 5 x 9 = 52 ».
- **أستكشف** (p.27) : 3. ضياء a 32 كجّة (billes) à partager équitablement entre lui et ses 4 amis (« الأصدقاء الخمسة »). Tableau (المرحلة / عدد الكجّات الموزّعة إلى حدّ هذه المرحلة / عدد الكجّات الباقية) : 1 : 5 x 1 / 27 = 5 - 32 ; 2 : 5 x 2 / 22 = 10 - 32 ; 3 : 5 x 3 / 17 = 15 - 32 ; 4 : 5 x 4 / 12 = 20 - 32 ; 5 : 5 x 5 / 7 = 25 - 32 ; 6 : 5 x 6 / 2 = 30 - 32. أ- a-t-il pu tout distribuer ? ب- « أذكر أقرب عددين إلى 32 يمكّنانني من ذلك » ; ج- compléter (كرّاس ex.3 ج ص 8) le tableau المقسوم / القاسم / خارج القسمة / باقي القسمة / الكتابة المناسبة ; د- calculer la part de chacun autrement.
  4. Transporter 977 caisses d'olives au pressoir ; le chauffeur veut le même nombre de caisses dans chacun des 3 voyages : « هل يمكنه ذلك ؟ أعلّل ».
- **أتدرّب** (p.28–29) :
  5. Équipement en ordinateurs de 7 écoles pour 9 863 350 مي : coût moyen par école.
  6. Effectuer et écrire « وفقا للوضع الأفقيّ » : أ- 371 ÷ 7 ; 28 010 ÷ 5 ; 341 210 ÷ 8 ; 40 101 204 ÷ 9. ب- 847 ÷ 5 ; 9 815 ÷ 8 ; 809 701 ÷ 6 ; 3 040 502 ÷ 3.
  7. أمل a épargné en une semaine une somme entre 4 200 مي et 4 210 مي ; divisée par le nombre de jours de la semaine, reste 5. « أبحث عن قيمة المبلغ المدّخر » ; « ما هو أصغر مبلغ ينقصها ليصير ما جمّعته مضاعفا لـ7 ؟ ».
  8. Donner le nombre de chiffres du quotient sans calculer : 7 538 ÷ 4 ; ÷ 6 ; ÷ 7 ; ÷ 8 ; ÷ 9.
  9. Division euclidienne à dividende de 4 chiffres et diviseur 6 : أ- valeurs possibles du chiffre des milliers pour un quotient de 4 chiffres ; ب- … pour un quotient de 3 chiffres.
- **أوظّف** (p.29) :
  10. أمل : « تمكّن والداي خلال سنة من ادّخار 3 960 د وكانت مساهمة أمّي أقلّ من مساهمة أبي بـ360 د » — contribution de chacun (« أستعين برسم بيانيّ »).
  11. السيّد حازم : terrain rectangulaire, périmètre 260 م, longueur dépasse largeur de 50 م ; 1/5 (خمس) de l'aire pour des fleurs, le reste gazonné. Chercher les dimensions et l'aire gazonnée.
  12. Promoteur : 9 immeubles, coût total 1 945 440 د ; chaque immeuble 4 étages × 2 appartements ; bénéfice total 504 360 د. Prix de vente d'un appartement « بطريقتين مختلفتين ».
- **Encadrés** : aucun.
- **Vocabulaire officiel** : القسمة الإقليديّة، المقسوم، القاسم، الخارج / خارج القسمة، الباقي / باقي القسمة، الوضع الأفقيّ، مضاعف لـ7، الكتابة المناسبة، رسم بيانيّ (schéma en barres), خمس (fraction unitaire en contexte).
- **Bornes** : diviseur à **1 chiffre** seulement (la division par un nombre de 2 chiffres vient p.35, leçon 12 ; par 3 chiffres p.51, période 2) ; dividende jusqu'à 8 chiffres (40 101 204).
- **Renvois** : كرّاس ex.3 ج ص 8.

### Leçon 09 — أتدرّب على حلّ المسائل · `102511` p.30 · فترة 1 · → `01-grands-nombres` / `06-division` (problèmes multi-étapes)
- **Problème 1** : touristes en hôtels tunisiens en 2001 : 957 000 ; séjour moyen 6 nuits par an ; nuits passées en juin, juillet, août seulement : 3 228 000. Dépense : 90 دينارا/nuit en moyenne l'été (جوان، جويلية، أوت), 65 دينارا/nuit le reste de l'année. أ- nombre de nuits le reste de l'année ; ب- recettes touristiques 2001 « بأكثر من طريقة ».
- **Problème 2** : avant l'عيد الفطر, budget 85 دينارا pour أمل et pour ضياء chacun. Tableau en مليم — robes : مطرّز 80 500 ; مخطّط 52 700 ; بنفسجيّ 63 700 ; أبيض 75 800 ; chaussures : أسود 35 780 ; بنّيّ 28 600 ; رياضيّ 79 500 ; أبيض 20 900. « ما هو أغلى فستان ؟ أعلّل إجابتي حسابيّا » ; « ما هو أغلى حذاء ؟ … » ; proposer toutes les solutions (robe + chaussures) compatibles avec son budget.
- **Notions** : multiplication, soustraction, addition de grands nombres ; dinar/millime (conversion 85 د = 85 000 مي) ; comparaison ; dénombrement de combinaisons.

### Leçon 10 — أوظّف مكتسباتي وأقيّمها · `102511` p.31–32 · فترة 1 · → évaluation de fin de période (01, 06, 09, 11)
- **Problème 1** (p.31) : champ de 20 rangées de 35 oliviers ; 75 كغ d'olives par arbre en moyenne ; transport en 3 voyages de quantités égales. Plaque du camion : « كتلة الشّاحنة فارغة 9 380 كغ » ; « كتلة الشّاحنة في حمولة قصوى 27 000 كغ ». أ- « هل تجاوز الفلاّح الحمولة القصوى للشّاحنة ؟ أعلّل » ; ب- autre méthode.
- **Problème 2** (p.31–32) : diagramme en barres des carburants vendus en 6 mois (سداسيّة), « بحساب اللّتر » ; graduation 1 000 000 → 7 000 000. Valeurs lues à l'image (≈) : مازوط ≈ 5 400 000 ; بنزين رفيع ≈ 6 100 000 ; بنزين عاديّ ≈ 5 700 000 ; بنزين بدون رصاص ≈ 7 300 000 ; نفط ≈ 3 700 000 (5 400 000 et 3 700 000 confirmés par le texte p.32). Questions : quantité dont les ventes de مازوط dépassent celles de نفط ; ضياء calcule la somme مازوط + نفط de deux façons : أ) « 3 700 000 + 5 400 000 » ; ب) « (3 700 000 − 5 400 000) − 2 x 3 700 000 » (tel qu'imprimé, ordre de lecture arabe) — « أجيب بصواب أو خطإ بالنّسبة إلى كلّ طريقة » ; ب- somme des ventes بنزين عاديّ + بنزين بدون رصاص par plusieurs méthodes ; ج) total des ventes de la سداسيّة « بحساب الألف لتر ».
- **Problème 3** (p.32) : (كرّاس ex.3 ص 9) représenter sur la grille le rectangle أ ب ج د avec أ(8 يمين، 6 أمام), ب(3 يمين، 6 أمام), ج(3 يمين، 3 أمام) ; « كلّ خطوة على الشّبكة تمثّل في الواقع 1 دكم و6م » ; vigne plantée à raison d'un arbre par bassin carré de côté 2 م. « أبحث عن عدد أشجار الكروم المغروسة بطريقتين مختلفتين ». Figure : grille 0–12 (يمين / أمام).
- **Auto-évaluation** : « أنجز المسألة الثّالثة تدريجيّا وأقيّم مستوى نجاحي بالجدول عدد 1 على كرّاس الرّياضيّات الصّفحة عدد 9 ».
- **Notions** : multiplication, division euclidienne, masse (كغ), litres, conversion دكم → م, aire du rectangle et pavage, repérage sur quadrillage, lecture de diagramme en barres.

### Leçon 11 — أتسلّى · `102511` p.33–34 · فترة 1 · → `01-grands-nombres` (puissances de 10)
- **Jeu** : « يرسم كلّ لاعب على ورقة 12 دائرة تتّفق في المركز ويزيد قيس شعاع كلّ دائرة عن سابقتها بـ5 مم ». Cible de 12 zones ; lettres sur la figure (de l'extérieur vers le centre) : ج ي ز أ ك د ب هـ ح و ل ط.
- **قانون اللّعبة** (verbatim) : « يرمز كلّ لاعب سرّا وبقلم الرّصاص إلى كلّ منطقة بأحد الحروف الأبجديّة التّالية دون ترتيب (أ،ب،ج،د،هـ،و،ز،ح،ط،ي،ك،ل) » ; « تكون قيمة المنطقة المحدودة بأصغر دائرة مائة مليار وقيمة المنطقة الّتي تليها مباشرة عُشُر قيمة سابقتها وهكذا … » ; « تكون قيمة المنطقة الدّاخليّة الأخيرة 1. » ; (p.34) chaque concurrent écrit 3 lettres (une lettre peut être répétée) ; calcule mentalement ses points ; gagne qui a le plus de points ; nouvelle répartition des lettres ; en plusieurs manches, gagne le plus grand total. « التّعليمة : أقوم بهذه اللّعبة مع أحد أصدقائي بعد أن أتّفق معه على قانونها وعدد أشواطها. »
- **Notions** : valeurs 10¹¹ à 1 (100 مليار, 10 مليار, …, 1), division par 10 (عُشر), addition mentale de grands nombres ; cercles concentriques, rayon (+5 mm).

---

**Lot m2 — Manuel élève `102511` « كتابي في الرياضيات » (5ᵉ année), p.35–65 = الفترة 2 (leçons 12 à 23)**

Lecture : texte décodé couche texte décodée + image de CHAQUE page (100 dpi ; recadrages 200 dpi
p.36, 39, 40, 52, 53). Les titres de leçon (police ▯) sont lus à l'image. Les numéros de leçon sont ceux imprimés
dans le bandeau (12 → 23) : la 2ᵉ période commence donc à la leçon **12** (p.35), pas 13 ; la leçon 24 (p.66) ouvre
la 3ᵉ période. Monnaie : د (dinar) / مي (millime) ; « 3 500 مي » ; séparateur de milliers = espace.

---

### Leçon 12 — أُنْجِزُ عَمَلِيَّةَ الْقِسْمَةِ عَلَى عَدَدٍ ذِي رَقْمَيْنِ · `102511` p.35–38 · فترة 2 · → chapitre `06-division`
- **Objectif / مؤشّر** : effectuer la division euclidienne d'un entier par un diviseur à 2 chiffres (estimation du chiffre du quotient, nombre de chiffres du quotient, écriture horizontale), et l'utiliser en situation (moyenne, partage).
- **أستحضر** (ex.1) : أ- « أختار على كرّاس المحاولات في كلّ مرّة خارج القسمة المناسب وأعلّل إجابتي » ; tableau المقسوم / القاسم / خارج القسمة (colonnes candidates 2, 3, 4, 5, 6, 7) / التعليل : 180 ÷ 30 ; 187 ÷ 45 ; 193 ÷ 62. ب- « أقدّم لأصدقائي الطّريقة التي اعتمدتها في كلّ مرّة ».
- **أستكشف** (ex.2) : stade avec 4 catégories de sièges ; tableau à compléter (عدد الصّفوف / عدد الكراسي بكلّ صفّ / عدد الكراسي الجمليّة بكلّ صفّ [sic, = total par catégorie]) :
  الصّنف الأوّل : … / 90 / 4 860 ; الثّاني : 35 / … / 4 515 ; الثّالث : 48 / … / 11 040 ; الرّابع : … / 69 / 7 107.
  Puis : « بهذا الملعب الرّياضيّ 18 بوّابة، امتلأت كلّ كراسيه بأصنافها الأربعة في إحدى المباريات » → « أحدّد معدّل عدد المتفرّجين الّذين دخلوا من كلّ بوّابة ؟ » (total 27 522 ÷ 18).
- **أتدرّب** :
  - ex.3 : أمل veut déterminer le nombre de chiffres du quotient **sans effectuer** : 70 040 على 50 ; 10 160 على 25 ; « 2 000 81 0 » على 40 [?] (3ᵉ dividende imprimé avec un espacement fautif « 2 000 81 0 », vérifié à 200 dpi — coquille de mise en page). أ- l'aider ; ب- vérifier en effectuant chaque opération.
  - ex.4 : effectuer sur كرّاس المحاولات : 985 ÷ 24 ; 46250 ÷ 35 ; 2 785 ÷ 46 ; 576 828 ÷ 28.
  - ex.5 : effectuer puis écrire « وفقا للوضع الأفقيّ » : 3 720 ÷ 60 ; 8 700 ÷ 80 ; 21 170 ÷ 90 ; 16 300 ÷ 40.
  - ex.6 : « ألاحظ الجدول على كرّاس الرّياضيّات وأتمّ تعميره (التّمرين عدد 6 صفحة 10) ».
  - ex.7 : صاحب مدجنة a récolté 7 880 650 بيضة mises dans 20 حاوية → capacité d'un conteneur ; commercialisation du 1ᵉʳ jour de رمضان jusqu'à la fin du 18ᵉ jour sans interruption → moyenne d'œufs vendus par jour.
  - ex.8 : statistiques 2001 : 2016 مستوصفا sur 24 ولاية → moyenne par ولاية ; chaque dispensaire rend en moyenne 196 خدمة صحّيّة par jour → nombre de services par jour de ces dispensaires.
- **أوظّف** :
  - ex.9 : sortie pour 56 تلميذا ; coût global 378 د (location du bus + petit-déjeuner), dont 70 د payés par la جمعيّة العمل التّنمويّ, le reste partagé à égalité ; location du bus 252 د [lu à l'image : « قُدّرت كلفتها الجمليّة (…) بـ 378 د تساهم منها جمعيّة العمل التّنمويّ بـ 70 د ويدفع التّلاميذ المبلغ الباقي بالتّساوي وحُدّد معلوم كراء الحافلة بـ 252 د »]. أ- montant payé par chaque participant ? ب- montant consacré au petit-déjeuner de chaque élève ?
  - ex.10 (p.38) : jeune emprunte ; à la fin du remboursement le montant devient 12000 د, payé en mensualités égales sur 5 ans. Un an après, son revenu mensuel = 5 fois la mensualité. Dépenses mensuelles : salaire de l'aide 240 د ; 46500 مي à la caisse de sécurité sociale ; dépenses personnelles 320 د ; il épargne le reste après la mensualité. أ- mensualité ? ب- revenu mensuel brut ? ج- épargne mensuelle moyenne ? د- l'épargne de 2 ans suffit-elle pour une machine à 4320 د ? (علّل).
- **Encadrés / règles** : aucun encadré de règle sur ces pages.
- **Vocabulaire officiel** : المقسوم، القاسم، خارج القسمة، الباقي (implicite), الوضع الأفقيّ، كرّاس المحاولات، معدّل.
- **Bornes** : diviseur à 2 chiffres (24 à 90) ; dividendes jusqu'à 6 chiffres (576 828) et 7 chiffres en problème (7 880 650 ÷ 20) ; entiers naturels uniquement ; argent en د et مي (46500 مي mêlé à des د).
- **Renvois** : كرّاس ex.6 p.10. Figures : aucune (tableaux seulement).

### Leçon 13 — أَتَصَرَّفُ فِي وَحَدَاتِ قَيْسِ الْكُتَلِ : الْقِنْطَارُ وَالطُّنُّ · `102511` p.39–41 · فترة 2 · → chapitre `08-mesure-grandeurs`
- **Objectif** : connaître et convertir القنطار (ق) et الطّنّ (ط) avec كغ ; tableau des unités ; comparer, ranger, encadrer des masses ; problèmes de transport.
- **أستحضر** (ex.1) : lapin pesé sur une balance Roberval : plateau gauche lapin + 2 هغ + 1 هغ ; plateau droit 2 كغ, 1 كغ, 2 هغ, 1 هغ (lu à 200 dpi) → « أبحث عن كتلة هذا الأرنب » (3 كغ).
- **أستكشف** (ex.2) : قاطرة tire 9 عربات ; dans chaque wagon 160 كيسا de ciment de 50 كغ ; une شاحنة fait 20 سفرة avec la même charge vers l'entrepôt. أ- nombre de sacs par voyage ? ب- lire لوحة الحمولة : « كتلة الشّاحنة فارغة : 1 ط و 800 كغ » ; « كتلة الشّاحنة في حمولة قصوى : 5 ط و 4 ق » et nommer les unités ; ج- écrire ces unités dans le tableau du كرّاس ص10 تمرين 2 ج ; د- le chauffeur a-t-il dépassé la charge maximale ? (علّل) [cas limite : égalité exacte 5 400 كغ].
- **أتدرّب** (lu à 200 dpi) :
  - ex.3 nombre manquant : 3ق + …ق = 2ط ; 480كغ + …كغ = 1ط = …ق ; 760 كغ + …كغ = 1ط ونصف الطّنّ.
  - ex.4 nommer la منزلة du chiffre 8 (entouré) : 4268 كغ ; 658 400 كغ ; 840 كغ ; 28 ط (lecture visuelle de l'ordre des chiffres).
  - ex.5 écrire l'unité manquante (le chiffre entouré pointe vers ق ou ط) : 16 750 … (7 → ق) ; 35 … (3 → ط) ; 7385 (7 → ط) [pas de pointillés visibles pour ce dernier].
  - ex.6 أ- encadrer par deux entiers consécutifs : …ق < 257كغ < …ق ; …ط < 38ق < …ط ; …ق < 4 708كغ < …ق ; …ط < 356كغ < …ط. ب- compléter par l'unité : 3… < 396كغ < 4… ; 178… < 1 789ق < 179… ; 68… < 685ق < 69…. ج- unité (كغ، ق، ط) : كتلة بقرة : 4… ; كتلة خروف : 36… ; كتلة شاحنة : 1… و 9… ; كتلة 1000ل من الماء : ….
  - ex.7 أ- أمل a rangé du plus lourd au plus léger : « 3ق و75كغ » → « 4ق » → « 80كغ و2ق » ; vérifier et corriger. ب- compléter : 587ق = …ط و…ق ; 72ط = …ق ; 75 400كغ = …ط و…ق.
- **أوظّف مكتسباتي** :
  - ex.8 : enduit d'un immeuble : 45 يوما ; 24 كيسا par jour ; sac de 50 كغ ; transport en 12 سفرة de même nombre de sacs. أ- masse de ciment en قنطار puis en طنّ ; ب- nombre de sacs par voyage par deux méthodes ; ج- comparer les méthodes.
  - ex.9 : camion vide 2ط و2ق ; chargé de 15 برميلا de زيت الزّيتون → 5ط و2ق ; fût vide 16كغ. أ- masse d'un fût plein ; ب- « أبحث بحساب الطّنّ » masse d'huile transportée, deux méthodes ; ج- comparer.
- **Encadrés** : لوحة الحمولة (ci-dessus). Pas de règle encadrée.
- **Vocabulaire officiel** : القنطار (ق)، الطّنّ (ط)، الكيلوغرام (كغ)، الهكتوغرام (هغ)، الحمولة القصوى، المنزلة، نصف الطّنّ.
- **Bornes** : masses en écriture complexe (ط و ق و كغ) — **aucune écriture décimale** ; 1 ق = 100 كغ, 1 ط = 10 ق = 1000 كغ ; « كتلة 1000 ل من الماء » (lien litre–masse).
- **Renvois** : كرّاس p.10 ex.2 ج. Figures : balance, train, camion avec plaque de charge.

### Leçon 14 — أَتَعَرَّفُ الدَّائِرَةَ وَالْقُرْصَ الدَّائِرِيَّ · `102511` p.42–46 · فترة 2 · → chapitre `11-geometrie`
- **Objectif** : définir le cercle (points à même distance d'un centre) et le disque ; centre, rayon (شعاع), corde (حبل), diamètre (قطر) ; appartenance ; usage du compas.
- **أستحضر** (ex.1) : place du drapeau de مدرسة المنارة : 4 bassins + قاعدة العلم ; quadrillage ; (س) axe de symétrie ; dessiner les bassins 2 et 4 symétriques des bassins 1 (hexagone) et 3 (triangle) — كرّاس ex.1 p.10. Points أ، ب، ج، د، هـ près de la base.
- **أستكشف** (ex.2) : 8 rosiers plantés sur le محيط de la base, chacun avec son symétrique par (س) ; أ- compléter la forme supposée et la nommer ; ب- si tous les points du pourtour sont à la même distance d'un point du segment [أهـ] : quelle forme ? la tracer ; « أصوغ تعريفا لهذا الشّكل ». ج- (p.43) العمّ مسك plante d'autres plantes ornementales ailleurs dans la base : colorier tous les emplacements possibles ; « ماذا تسمّى المنطقة الملوّنة ؟ » (→ القرص الدّائريّ).
- **أتدرّب** :
  - ex.3 (figure : cercle de centre م ; ب et و intérieurs, أ et د sur le cercle, ج extérieur) : compléter par « تنتمي » / « لا تنتمي » : النّقطة ب … إلى الدّائرة ; أ … إلى القرص الدّائريّ ; م … إلى القرص ; م … إلى الدّائرة ; ج … إلى الدّائرة.
  - ex.4 : reporter au compas la distance entre deux points أ et ب donnés, tracer le cercle de centre م, placer س et tracer [س م] ; d'autres points ; comparer les segments, « ماذا أسمّي كلّ قطعة ؟ » (شعاع).
  - ex.5 (p.44) : cercle «د» de rayon 4 صم ; segments joignant deux points du cercle (« ماذا أسمّي… ؟ » → حبل) ; « أحاول أن أرسم أطول حبل في هذه الدّائرة. لهذا الحبل خاصيّة… ماذا أسمّي هذا الحبل ؟ » (→ قطر).
- **أوظّف** :
  - ex.6 : cercle «د» de diamètre 6 صم ; vérifier par mesure.
  - ex.7 : points أ، ب، ج، د، هـ، ك à 3 صم de م ; expliquer ; peut-on en trouver d'autres ? combien ?
  - ex.8 (p.45) : cercle «ع» de diamètre [أ ج] = 5 صم ; tracer le diamètre [ب د] perpendiculaire à [أ ج] ; nature du quadrilatère أ ب ج د ? (علّل).
  - ex.9 : cercle «س» de rayon 35 مم ; diamètres [ن ق] et [ص و] non perpendiculaires ; أ- nature de ن ص ق و ? ب- pourquoi pas la même figure qu'en ex.8 ?
  - ex.10 : cercle «د», diamètre [أ ب], point ج du cercle, cordes [أ ج] et [ب ج] : nature de l'angle de sommet ج ? même nature si ج change ?
  - ex.11 : ضياء veut un angle droit avec seulement compas et règle — l'aider.
  - ex.12 : [أ ب] = 4 صم ; placer, si possible, ج (3 صم des deux extrémités), د (4 صم), هـ (1 صم), ك (2 صم) ; « ألاحظ وأستنتج ».
  - ex.13 (p.46) : م à 4 صم des extrémités de [أ ب] porté par (س) ; reproduire et placer أ et ب ; expliquer.
- **Figures** : p.46 anneaux olympiques (« الحلقات الأولمبيّة ») — illustration seule.
- **Vocabulaire officiel** : الدّائرة، القرص الدّائريّ، المركز، الشّعاع، الحبل، القطر، البركار، فتحة البركار، تنتمي / لا تنتمي، محور تناظر.
- **Bornes** : mesures en صم et مم ; pas de calcul de périmètre/aire du disque (π absent) ; angle inscrit dans un demi-cercle découvert expérimentalement (ex.10-11).
- **Renvois** : كرّاس ex.1 p.10.

### Leçon 15 — أَتَدَرَّبُ عَلَى حَلِّ الْمَسَائِلِ · `102511` p.47 · فترة 2 · → `08-mesure-grandeurs` (+ lecture d'un diagramme en barres → AUCUN (lacune statistique))
- ex.1 : أبو المعزّ, commerçant, stocke 3000 بيضة ; masse d'un œuf entre 70غ et 100غ. * masse minimale possible ? * maximale ? * moyenne (معدّل) ? — Il classe les œufs selon le **diagramme en barres** (التّمثيل البيانيّ ; axe horizontal « كتلة البيض بالغرام », axe vertical « عدد البيض », graduations 100 à 1000) : 70غ → 200 ; 75 → 400 ; 80 → 600 ; 85 → 800 ; 90 → 500 ; 95 → 300 ; 100 → 200 (total 3000, lu à l'image). * calculer la masse réelle ; * ألاحظ وأستنتج.
- ex.2 : entrepreneur, 2 voyages ; camion vide 3ط و8ق ; plein 1ᵉʳ voyage 11ط و6ق ; 2ᵉ voyage 10ط و7ق. * masse des matériaux transportés, deux méthodes.
- Notions : masses (غ، ط، ق), multiplication, moyenne, lecture de graphique.

### Leçon 16 — أَرْسُمُ الْمُوَسِّطَ الْعَمُودِيَّ لِقِطْعَةِ مُسْتَقِيمٍ · `102511` p.48–50 · فترة 2 · → chapitre `11-geometrie`
- **Objectif** : médiatrice d'un segment : ensemble des points équidistants des extrémités ; construction au compas (et sans compas) ; propriétés (perpendiculaire, passe par le milieu).
- **أستحضر** (ex.1) : [أ ب] = 6 صم ; placer au compas, si possible : ن (4 صم de أ, 3 de ب) ; م (2 ; 4) ; هـ (7 ; 3) ; ك (5 ; 5) ; ألاحظ وأستنتج (remarque m2 : م, 2+4 = 6, tombe sur le segment ; ك, 5 et 5, est équidistant → amorce de la médiatrice).
- **أستكشف** (ex.2) : en EPS, l'instituteur place أحمد et سامي aux points «أ» et «س» et demande à 5 élèves de se placer à la même distance des deux. أ- trouver une position pour chacun ; ب- expliquer ; ج- tracer la droite passant par deux de ces positions ; « ألاحظ وأستنتج » ; « أحدّد خاصّيّات هذا المستقيم في هذا الرّسم ».
- **أتدرّب** :
  - ex.3 : quatre figures numérotées 1–4 ; dire dans laquelle (م) est الموسّط العموديّ du segment et justifier (fig.2 et 3 : arcs issus des deux extrémités et droite par leurs intersections ; fig.1 : un seul cercle de centre ك ; fig.4 : droite oblique sur [س ص] sans tracé).
  - ex.4 : deux segments [أ ب] et [ج د] : médiatrice de [أ ب] **au compas**, de [ج د] **sans compas**.
  - ex.5 : médiatrice de [أ ب] ; point ن dessus ; cercle de centre ن et rayon [ن ب] ; recommencer ; « أحرّر استنتاجا ».
  - ex.6 : أمل a tracé [س ص] en bas de page — l'aider à tracer sa médiatrice.
- **أوظّف** :
  - ex.7 : droite «ع», point م = milieu de [أ ب] porté par «ع», [أ ب] = 6 صم ; construire la médiatrice.
  - ex.8 : (س) médiatrice de [أ ب] = 5 صم porté par (ع) (figure : deux droites perpendiculaires, angle droit marqué) ; reproduire et placer أ et ب.
  - ex.9 : rectangle أ ب ج د ; médiatrice d'une longueur et d'une largeur ; que représentent-elles pour le rectangle ? (→ axes de symétrie).
  - ex.10 : 3 points non alignés ; médiatrices de [أ ب] et [أ ج] se coupant en د ; cercle de centre د passant par أ ; conclure (cercle circonscrit, sans le nom).
  - ex.11 : terrain carré de côté 80 م partagé en 4 quadrilatères superposables, chacun adjacent à deux autres ; plan à l'échelle 10 م → 1 صم ; aire réelle de chaque partie, deux méthodes.
- **Vocabulaire officiel** : الموسّط العموديّ، منتصف قطعة المستقيم، عموديّ، ورقة بيضاء.
- **Bornes** : longueurs entières en صم ; échelle donnée sous forme « 10 م بـ 1 صم ».

### Leçon 17 — أُنْجِزُ عَمَلِيَّةَ قِسْمَةٍ عَلَى عَدَدٍ ذِي 3 أَرْقَامٍ فَأَكْثَرَ · `102511` p.51–53 · فترة 2 · → chapitre `06-division`
- **Objectif** : division euclidienne par un diviseur de 3 chiffres ou plus ; relation a = b×q + r ; propriétés (multiplier dividende et diviseur).
- **أستحضر** (ex.1) : عمليّة قسمة إقليديّة : مقسومها 3 739 وقاسمها 27 — nombre de chiffres du quotient ; le calculer ; « أحصر المقسوم بين مضاعفين متتاليين للقاسم ».
- **أستكشف** (ex.2) : جمعيّة خيريّة loue des bus pour 4 sorties au profit de معوقين ; tableau (معلوم كراء الحافلة بالمي / المسافة المقطوعة بالكم / كلفة الكيلومتر الواحد بالمي) :
  1ʳᵉ : 371 800 / 286 / … ; 2ᵉ : 596 480 / … / 1 280 ; 3ᵉ : 662 720 / 608 / … ; 4ᵉ : … / 1 080 / 1 050.
- **أتدرّب** :
  - ex.3 effectuer puis écrire « وفقا للوضع الأفقيّ » : 12 152 ÷ 217 ; 147 000 ÷ 420 ; 187 506 ÷ 250 ; 152 250 ÷ 1450 ; 13 600 ÷ 300 ; 28 300 ÷ 500 ; 270 000 ÷ 2500 ; 80 468 ÷ 975 ; 334 000 ÷ 750 (lu à 200 dpi).
  - ex.4 « في مجموعة الأعداد الصّحيحة الطّبيعيّة », tableau (المقسوم / القاسم / خارج القسمة / الباقي / الكتابة المناسبة للعمليّة) — كرّاس ص 11 تمرين 4 : 227 500 / 1 300 / … / … ; 31 889 / … / 107 / 3 ; … / 4 028 / 205 / 9 ; 49 689 / … / 903 / ….
  - ex.5 : entreprise (illustration « مصنع البلّور التّونسي ») : 405 عاملا perçoivent mensuellement 115 425 د et 110 فنّيّا 55 880 د → salaire moyen d'un ouvrier, d'un technicien.
  - ex.6 : observer le tableau et dégager les relations entre diviseur et dividende : 1 202 / 50 / 24 / 2 ; 3 606 / 150 / 24 / 6 ; 7 212 / 300 / 24 / 12 ; 14 424 / 600 / 24 / 24 (dividende et diviseur multipliés par 3, 2, 2 → quotient inchangé, reste multiplié).
- **أوظّف** :
  - ex.7 : contre l'érosion (الانجراف) au nord-ouest, 30 135 arbres en 287 صفّا à égalité ; 2009 arbres par mois. أ- arbres par rangée ? ب- durée du travail ?
  - ex.8 : restaurateur vend 240 repas par jour à une administration ; repas à 3 500 مي ; les agents paient 180 د, l'administration le reste ; montant payé par agent, deux méthodes.
  - ex.9 : vente d'un week-end : بطاطا 5 ق و 55 كغ → 233 100 مي ; بقدنوس 1ق ونصف → 112 500 مي ; تفّاح 1ط و2 ق و35كغ → 1 852 500 مي. Bénéfice par كغ (مي) : البطاطا 120 ; البقدنوس 250 ; التّفّاح 320. أ- « ما ثمن بيع هذا المنتوج ؟ » ; ب- bénéfice total.
- **Vocabulaire** : قسمة إقليديّة، مضاعف، الكتابة المناسبة للعمليّة، مجموعة الأعداد الصّحيحة الطّبيعيّة.
- **Bornes** : diviseurs à 3 et 4 chiffres (217 → 4 028) ; dividendes jusqu'à 6 chiffres ; entiers seulement.
- **Renvois** : كرّاس ص 11 تمرين 4.

### Leçon 18 — أَتَدَرَّبُ عَلَى حَلِّ الْمَسَائِلِ · `102511` p.54 · فترة 2 · → `06-division` + `09-perimetre-aire`
- ex.1 : citoyen emprunte à بنك الإسكان ; rembourse 34 280 100 مي en mensualités égales sur 15 سنة → mensualité ; 126د de chaque mensualité = principal (أصل الدّين) → intérêt total (الفائض الجمليّ), deux méthodes.
- ex.2 : jardin carré de côté 2 دكم ; bassin circulaire de rayon 10م centré à l'intersection des médiatrices des côtés ; 628 plantes à raison de 2 par m² (→ l'aire du disque est obtenue sans π : 314 م²) ; reste en gazon ; bordure de pavés de 25 صم. * plan à l'échelle 2 م → 1 صم ; * aire gazonnée ? * nombre de pavés, plusieurs méthodes.
- Notions : division, conversion دكم/م/صم, aire du carré, périmètre ; **dam (دكم)** utilisé.

### Leçon 19 — أُوَظِّفُ الدَّائِرَةَ فِي الْبِنَاءَاتِ الْهَنْدَسِيَّةِ · `102511` p.55–56 · فترة 2 · → chapitre `11-geometrie`
(Leçon entièrement de type « أوظّف مكتسباتي », sans أستحضر/أستكشف.)
- ex.1 : quadrilatère ع ك ن س « أضلاعه متوازية مثنى مثنى » ; figure : ضلع 1 [ك ع], ضلع 2 [س ع], قطر [ع ن] ; le construire sur papier blanc avec **compas et règle non graduée** ; propriétés ; figure analogue avec d'autres mesures (parallélogramme, le mot n'apparaît pas).
- ex.2 : quadrilatère أ ب ج د dont chaque diagonale est portée par la médiatrice de l'autre et dont les 4 sommets sont équidistants de l'intersection des diagonales → construire ; nature ? (→ carré) ; propriétés.
- ex.3 (p.56) : أ ب ج د, diagonales non superposables, chacune portée par la médiatrice de l'autre ; [أ ج] = 6 صم ; [ب د] = 4 صم → construire (→ losange, nom absent) ; propriétés.
- ex.4 : construire أ- un rectangle 6 et 4 صم ; ب- un carré de côté 5 صم ; chercher le centre du cercle passant par les 4 sommets ; propriété.
- ex.5 : plan de « notre maison » sur feuille 29 et 21 صم, échelle 1م → 1صم.
- ex.6 : frise de cercles et losanges (figure : cercles sécants de même rayon centrés sur un axe, losanges inscrits) ; continuer dans le كرّاس ex.6 ص 11 puis colorier.
- **Vocabulaire** : رباعيّ، أضلاع متوازية مثنى مثنى، قطر، الإفريز، المسطرة غير المدرّجة.
- **Renvois** : كرّاس ex.6 p.11.

### Leçon 20 — أَرْسُمُ الْمُسْتَقِيمَاتِ الْمُتَعَامِدَةَ وَالْمُسْتَقِيمَاتِ الْمُتَوَازِيَةَ · `102511` p.57–60 · فترة 2 · → chapitre `11-geometrie` (ex.9 → `12-symetrie`)
- **Objectif** : tracer perpendiculaires et parallèles **avec règle et compas, sans équerre (الكوس)**, puis vérifier à l'équerre.
- **أستحضر** (ex.1) : م à 5 صم des extrémités de [أ ب] porté par (ع) ; reproduire et placer أ et ب.
- **أستكشف** (ex.2) : أمل veut découper une bande de papier : premier bord (س) et un point «أ» du second bord (ع) [la figure marque ce point **«م»** — incohérence texte/figure] ; tracer le second bord avec règle et compas seulement (كرّاس ex.2 ص 12) ; expliquer la méthode.
- **أتدرّب** :
  - ex.3 : ضياء, sans équerre : I- (س) ⊥ (ع) ; II- (س) ⊥ (ع) et passe par «ج» (ج hors de (ع)) ; III- (س) ⊥ (ع) et passe par «ج» (ج sur (ع)) ; vérifier à l'équerre. كرّاس ex.3 ص 12.
  - ex.4 : أمل, sans équerre : I- (س) ∥ (ع) ; II- (س) ∥ (ع) passant par «ج» ; III- (س) ∥ (ع) à 3 صم de (ع) ; vérifier avec règle et équerre. كرّاس ex.4 ص 12.
  - ex.5 (p.59) : compléter le second côté de l'angle droit de sommet «ن» sans équerre ; vérifier.
- **أوظّف** :
  - ex.6 : plan d'un terrain carré : ضياء fixe «أ» et «ك» comme deux sommets ; أمل : « في هذه الحالة يمكن أن نجد أكثر من حلّ » → toutes les solutions à la règle et au compas.
  - ex.7 : terrain rectangulaire 36 et 20 م ; maison carrée à 4 م des longueurs et 12 م des largeurs ; plan échelle 4 م → 1 صم.
  - ex.8 : droite (س ص), points أ et ب ; arc de centre أ coupant [أ س) en ن ; même ouverture, arc de centre ب coupant [ب س) en ق ; même ouverture, arcs de centres ن et ق coupant respectivement le 1ᵉʳ et le 2ᵉ arc en ج et د ; tracer (ج د) ; « ماذا نقول في المستقيم (ج د) بالنّسبة إلى المستقيم (س ص) ؟ » (→ parallèle).
  - ex.9 (p.60) : « (س) محور تناظر لهذا الشّكل » : ligne brisée en créneaux ق ك ع ن أ ب ج د هـ symétrique par (س) ; la reproduire au plus vite sans règle graduée ni équerre.
- **Vocabulaire** : مستقيمات متعامدة، مستقيمات متوازية، الكوس، قوس دائرة، فتحة، نصف مستقيم [أ س).
- **Renvois** : كرّاس ex.2, 3, 4 p.12.

### Leçon 21 — أَتَدَرَّبُ عَلَى حَلِّ الْمَسَائِلِ · `102511` p.61–62 · فترة 2 · → `06-division` (+ `08-mesure-grandeurs`)
- ex.1 : أحمد, diplômé en coiffure ; son père transforme son garage en salon pour 3 900 د, remboursés par mensualités sur 5 سنوات. Mobilier (fauteuil, armoire, sièges d'attente) = 7 fois le prix des outils, qui coûtent 198 د ; il emprunte le prix « de ces fournitures » à son oncle, remboursable mensuellement sur 2 ans. — mensualité au père (2 méthodes) ; prix de tous les achats (2 méthodes) ; mensualité à l'oncle. Frais professionnels mensuels moyens 64 د (eau, électricité) ; un client paie en moyenne « دينارين ونصف » ; 22 jours de travail par mois. — revenu brut mensuel pour un revenu net de 300 د ? — nombre moyen de clients par jour ?
- ex.2 (p.62) : ferme du الساحل : 85 200 oliviers de deux variétés ; 1ʳᵉ variété : 42 600 arbres, production 7 668 طنّا ; 2ᵉ variété : 225 كغ par arbre en moyenne. * production totale ? * réserve familiale 1 طنّ و35 كغ ; reste en caisses de 45 كغ → nombre de caisses ; * camions de 38 طنّا → plus petit nombre de voyages ; masse du dernier voyage ; * la femme sale 9 كغ ; le fils met le reste en caisses de 57 كغ → nombre de caisses vers l'huilerie.
- Notions : division avec reste, nombre minimal de voyages (quotient par excès), ط/كغ, argent avec ½ dinar.

### Leçon 22 — أُوَظِّفُ مُكْتَسَبَاتِي وَأُقَيِّمُهَا · `102511` p.63–64 · فترة 2 · → `08-mesure-grandeurs` + `06-division` + `09-perimetre-aire`
- ex.1 : production de deux palmeraies (جهة الجريد) ; tableau (عدد الأشجار / النّوع / معدّل إنتاج الشّجرة الواحدة / كتلة الإنتاج الجمليّ) : الغابة الأولى : 584 / دقلة النّور / 1ق و4كغ / … ; الغابة الثّانية : … / عليق / 1ق و25كغ / 162ط و7ق و50كغ. * deux données manquantes. * consommation familiale : 1ق و36كغ de دقلة et نصف قنطار d'عليق ; ventes : دقلة النّور à l'étranger 40 ط و5 ق, le reste aux marchés intérieurs ; عليق : rien à l'étranger, le reste à l'intérieur. Export en caisses de 25 كغ vers ميناء سوسة, camion : 1ᵉʳ voyage 20ط و5ق, le reste au 2ᵉ. * nombre de caisses ; * caisses par voyage (2 méthodes). (p.64) Il encaisse 40 500 أورو (« 1أورو = 1500ملّيم ») ; دقلة intérieur à 180 دينارا le قنطار ; عليق à 60 د le قنطار → revenu total.
- ex.2 : ضياء : terrain carré partagé en deux parties superposables, l'une vendue ; plan échelle 10م → 1صم, [ج د] un côté (segment oblique dessiné) ; construire à la règle et au compas ; aire de la partie vendue, 2 méthodes [côté non chiffré : à mesurer sur la figure].
- Encadré : « أُنجزُ المسألة الأولى تدريجيًّا وأقيّم مستوى نجاحي بالجدول عدد 2 على كرّاس الرّياضيّات الصّفحة …… » (numéro de page laissé en pointillés).
- Notions : masses complexes, division, conversion de devises (euro → millimes), aire du carré, médiatrice/construction.

### Leçon 23 — أَتَسَلَّى · `102511` p.65 · فترة 2 · → AUCUN (lacune : jeu de calcul sur les quatre opérations, type « le compte est bon »)
- « اللّعبة » : cartons ; chaque élève écrit un nombre à 1 ou 2 chiffres sur un carton et un nombre à 3 ou 4 chiffres sur l'autre ; deux boîtes. Règle : on tire 6 cartes du 1ᵉʳ type et 1 du 2ᵉ ; utiliser chacun des 6 nombres au plus une fois et les 4 opérations (ou certaines) pour atteindre le nombre tiré ou le plus proche ; gagne la meilleure approche.
- Exemple (lu à l'image) : cartes 5, 11, 3, 6, 10, 8 ; cible 883 : 80 = 8 x 10 ; 11 = 5 + 6 ; ⇒ 880 = 11 x 80 ; ⇒ 883 = 3 + 880.
- التّعليمة : « ألعب هذه اللّعبة مع أصدقائي فرديًّا أو في نطاق أفرقة ».

---

**Lot m3 — Manuel élève `102511` « كتابي في الرياضيات » 5ᵉ, p.66–97 (فترة 3, leçons 24 à 35)**

Lecteur : m3. Méthode : chaque page lue **à l'image** (100 dpi, recadrages 200 dpi pour tous les tableaux
et lignes de nombres) ; texte décodé `dec2/102511P00/NNN.ar` utilisé pour les mots et pour le sondage.
Numéro de page PDF = numéro de page imprimé (vérifié p.66–97). Le manuel n'énonce pas d'« objectif /
مؤشّر » : seul le titre de leçon (lu à l'image, police non décodable `▯`) en tient lieu ; les مؤشّرات sont à
prendre dans le guide `502503`. Aucun encadré « règle » ni « ألاحظ وأستنتج » rédigé (texte de règle) dans
cette plage : « ألاحظ وأستنتج » n'apparaît que comme **consigne** (l'élève formule la conclusion), jamais
comme encadré de cours. Convention : tableaux lus de droite à gauche (première colonne de données = la plus
à droite) ; `....` = case vide à remplir ; `.` = case vide marquée d'un point.

---

### Leçon 24 — «أتعرّف سلسلتين من الأعداد الصّحيحة الطّبيعيّة المتناسبة طردًا» · `102511` p.66–69 · فترة 3 · → chapitre `10-proportionnalite-pourcentage`
- **Objectif (titre)** : reconnaître deux suites d'entiers naturels directement proportionnelles (متناسبة طردا).
- **أستحضر** — ex.1 (p.66) : « أتمّ الأعداد النّاقصة. أنجز المطلوب على كرّاس الرّياضيات (التّمرين عدد 1 ص13) ».
  Tableau à 2 lignes avec flèches d'opérateur (bulle « × ........... » de la ligne du bas vers le haut, bulle
  « ........... » du haut vers le bas). Ligne haute : 90 · 120 · . · 180 · 60 · . · 270 ; ligne basse : 30 · . · 70 · . · 20 · 50 · .
  (coefficient implicite 3 ; à trouver).
- **أستكشف** — ex.2 (p.66) : un chauffeur de taxi collectif (سيّارة أجرة) transporte des voyageurs entre deux
  délégations (معتمديّتين) à **2 د** par voyageur. Tableau « المداخيل المجنيّة من السّفرات بالدّينار » /
  « عدد المسافرين المنقولين في أيّام متعاقبة » : (30 ; 15) · (.... ; 45) · (60 ; ....) · (.... ; 50) · (120 ; ....) · (.... ; 40) · (0 ; ....).
  Consignes : « أتمّ تعمير الجدول بأكثر من طريقة على كرّاس الرّياضيات (التّمرين عدد 2 ص13) » ; « ألاحظ الجدول وأستنتج ».
  Ce qu'on fait découvrir : plusieurs procédures (opérateur multiplicatif ×2 / ÷2, propriétés additives,
  colonne 0↔0) pour compléter un tableau de proportionnalité.
- **أتدرّب** :
  - ex.3 (p.66–67) : « ثمن الأربع بيضات 380 مي ». أ- compléter (كرّاس التمرين 3أ ص13) : prix en millimes 190 · .... · .... · .... · 760 · .... ; nombre d'œufs .... · 6 · 4 · 3 · .... · 7. ب- « أعبّر عن ثمن البيضة الواحدة بأكثر من كتابة » (suite d'égalités de fractions `./. = ./. = … = [ . ]`) ; « ألاحظ وأستنتج ثمّ أعوّض النّقاط بما يناسب » ; ج- « ماذا أقول عن ثمن البيض وعدد البيضات ؟ ».
  - ex.4 (p.67) : « تستهلك سيّارتنا 8 ل من البنزين في كلّ 100 كم ». أ- exprimer la consommation moyenne pour 1 km « بحساب الصّل » par plusieurs écritures : 800/100 = ./200 = 2400/. = ./. = … = [ . ] ; ب- « أبني جدولا يتضمّن هذه الكتابات ».
  - ex.5 (p.67) : « ألاحظ سلسلتي الأعداد » : السّلسلة عدد1 : {15 ، 30 ، 60 ، 80 ، 100} ; السّلسلة عدد2 : {3 ، 6 ، 12 ، 80 ، 20}. « هل أنّ أعداد السّلسلة الأولى متناسبة طردًا وتباعًا مع أعداد السّلسلة الثّانية ؟ أعلّل إجابتي حسابيًّا » (contre-exemple : 4ᵉ couple 80↔80).
  - ex.6 (p.67–68) : أ- « أنسخ الجدول التّالي وأتمّ تعميره دون استعمال الضّرب والقسمة » : كتلة حبّ الزّيتون المعصور بالكغ 200 · 500 · 300 · ....... · 400 · 600 ; كمّية الزّيت المتحصّل عليه بالكغ 50 · ....... · 75 · 175 · ....... · ....... . ب- « أتحقّق من صحّة النّتائج الّتي توصّلت إليها باستعمال عمليّة القسمة فقط ». ج- schéma en croix 200/50 ↔ 300/75 : « أقارن [75 × 200] . [50 × 300] » (**produit en croix** introduit ici). د- « أعيد نفس العمل بأمثلة أخرى من الجدول السّابق ». هـ- « أبحث عن العدد المجهول بطريقتين مختلفتين » : 200/50 = 300/. ; 500/. = 300/75.
  - ex.7 (p.68) : fellah : « تأكّدت من جودة هذا القمح فقد أعطتني 3 قناطير من هذا النّوع 240 كغ من الدّقيق ». أ- compléter « باستعمال الضّرب والقسمة في كلّ مرّة » : كتلة هذا النّوع من القمح بالكغ 300 · 500 · 200 · . · 600 · (vide) ; كتلة الدّقيق الّذي يعطيه بالكغ . · . · . · 320 · . · 560. ب- vérifier par une autre méthode.
  - ex.8 (p.68) : pâtissier : « يستوجب صنع كعكة مرطّبات لخمسة أشخاص 300 غ من الدّقيق ». أ- compléter : كتلة الدّقيق المستعملة بالغرام 300 · . · 240 · . · 480 ; عدد الأشخاص . · 3 · . · 7 · . . ب- « ما هو عامل التّناسب بين أعداد هاتين القائمتين ؟ » ج- l'utiliser pour vérifier.
- **أوظّف** :
  - ex.9 (p.69) : Amal donne deux ensembles dont les nombres sont proportionnels « طردًا وتباعًا » mais non ordonnés : {60 ، 40 ، 20 ، 100 ، 80} et {4 ، 12 ، 20 ، 16 ، 8}. Ordonner chaque ensemble pour obtenir deux suites proportionnelles ; vérifier de plusieurs façons.
  - ex.10 (p.69) : le radiateur électrique (مدفأة) consomme **4800 واط** pour **4 ساعات** de fonctionnement ; prix du kilowatt **97 مي** ; (1 كيلواط = 1000 واط). Tableau hebdomadaire : الاثنين 4 · الثلاثاء 2 · الأربعاء 6 · الخميس 3 · الجمعة 5 · السّبت 7 · الأحد 8 (المدّة الزّمنيّة بالسّاعة) ; ligne « كمّية الكهرباء المستهلكة بالواط » vide. أ- remplir de plusieurs façons (على كرّاس المحاولات) ; ب- calculer le coût du chauffage de la semaine.
- **Vocabulaire officiel** : متناسبة طردًا ; متناسبة طردًا وتباعًا ; سلسلة/سلسلتا الأعداد ; عامل التّناسب ; تعمير الجدول ; أقارن (produit en croix sans nom).
- **Bornes** : entiers naturels dans les tableaux (sauf 8 l/100 km → écriture fractionnaire par km) ; unités mi/د, كغ, غ, ل, كم, صل, واط/كيلواط ; procédures : opérateur ×/÷, propriétés additives (« دون استعمال الضّرب والقسمة »), coefficient de proportionnalité, produit en croix (comparaison de produits) ; **pas** de pourcentage, pas de règle de trois nommée, pas de graphique.
- **Renvois كرّاس** : ex.1 → تمرين 1 ص13 ; ex.2 → تمرين 2 ص13 ; ex.3أ → تمرين 3أ ص13. Autres : كرّاس المحاولات.
- **Figures** : p.66 photo de taxis collectifs (louages) ; p.69 enfant assis près d'un radiateur.

### Leçon 25 — «أكوّن الأعداد الكسريّة وأكتبها وأقرؤها» · `102511` p.70–74 · فترة 3 · → chapitre `07-fractions`
- **Objectif (titre)** : former, écrire et lire des nombres fractionnaires (الأعداد الكسريّة).
- **أستحضر** — ex.1 (p.70) : « ألاحظ الكتابة التّالية : 3 × 18 = 6 × 9 = 2 × 27 = 1 × 54 = 54 » ; * « أقوم بتفكيك مماثل بالنّسبة إلى كلّ من الأعداد التّالية : 36 ، 63 ، 48 » ; * « أستعرض : – مضاعفات العدد 5 المحصورة بين 25 و 65 ; – مضاعفات العدد 6 المحصورة بين 25 و 65 » ; * « ما هي المضاعفات المشتركة لـ 5 و 6 المحصورة بين 25 و 65 ؟ » (multiples, décomposition en produits).
- **أستكشف** — ex.2 (p.70–71) : Dhia et Amal + trois amis organisent deux manches de basket : 1ʳᵉ manche **4 محاولات** par joueur, 2ᵉ manche **6 محاولات**. « ورقة التّحكيم » (colonnes : الجولة الأولى / الجولة الثّانية / النّتائج النّهائيّة, chacune عدد المحاولات الصّائبة / عدد المحاولات الخاطئة) — données présentes :
  أمل : J1 صائبة 1 ; J2 خاطئة 3 · زينب : J1 خاطئة 1 ; J2 صائبة 4 · فتحي : J1 صائبة 2 ; J2 خاطئة 1 · سامي : J1 خاطئة 4 ; J2 صائبة 1 · ضياء : J1 صائبة 1 ; J2 خاطئة 6 (toutes les autres cases vides).
  أ- copier et compléter (كرّاس الرّياضيات التّمرين عدد 2أ ص14) ; ب- « أعبّر عن عدد المحاولات الصّائبة لكلّ لاعب في هذه المباراة بالنّسبة إلى عدد المحاولات الّتي قام بها » ; présenter aux amis ; ج- compléter le tableau (كرّاس التّمرين عدد 2 ج الصّفحة 14) : lignes « نسبة عدد المحاولات الصّائبة إلى عدد المحاولات في الجولة الأولى / في الجولة الثّانية / في هذه المقابلة », colonnes أمل · زينب · فتحي · سامي · ضياء ; د- « أقرأ على أصدقائي الكتابات الّتي تحصّلت عليها » ; هـ- « ما هي مكوّنات كلّ كتابة ؟ » (schéma fraction ─ avec deux flèches vers « ....... » : numérateur / dénominateur).
  Découverte : la fraction comme rapport partie/tout (réussis / tentés), dénominateurs 4, 6, 10.
- **أتدرّب** :
  - ex.3 (p.71) : gâteau (خبزة مرطّبات) coupé en **10 قطع** ; la famille mange **5 قطع**, la voisine reçoit **قطعتين**. Exprimer par un nombre fractionnaire, par rapport au nombre total de parts : les parts mangées ; les parts données ; les parts restantes.
  - ex.4 (p.72) : « أعبّر في كلّ مرّة بعدد كسريّ عن المساحة الملوّنة بالنّسبة إلى مساحة الشّكل ». Fig.1 : rectangle 5 × 3 = 15 carreaux, 10 colorés (rangée haute 5, milieu 2, bas 3) ; Fig.2 : demi-disque coloré d'un disque partagé en 8 secteurs (4/8) ; Fig.3 : rectangle 7 × 3 = 21 carreaux, rangée du bas colorée (7). « يمكن أن نجد أكثر من كتابة بالنّسبة إلى الشّكلين (2) و (3) » — « أبحث عنها » (fractions égales).
  - ex.5 (p.72) : أ- tableau « العدد الكسريّ حرفيًّا / العدد الكسريّ رقميًّا » : ثلاثة أرباع → .... ; .... ← 9/9 ; .... ← 7/10 ; خمسة عشر على عشرين → .... ; .... ← 2/3 ; أربعة أسداس → .... ; .... ← 1/2 ; رُبُعٌ → .... . ب- choisir 3 fractions et représenter chacune par un dessin (parts d'un segment ou d'une figure) — كرّاس المحاولات.
  - ex.6 (p.72) : 3 groupes d'élèves : G1 : cinq fractions dont les numérateurs sont des **nombres pairs compris entre 1 et 11** et les dénominateurs des **multiples de 5 compris entre 10 et 40** ; G2 : quatre fractions dont les dénominateurs sont des multiples de 9 compris entre 35 et 65 **et égaux à leurs numérateurs** ; G3 : 4 fractions dont les dénominateurs sont des multiples de 3 compris entre 10 et 25 et les numérateurs des **nombres impairs plus petits que 8**.
  - ex.7 (p.73) : 100 élèves passent le bac dans un lycée : **52** reçus, **14** recalés (رسب), le reste ajournés (تأجّل). Former des fractions de dénominateur = effectif total.
  - ex.8 (p.73) : pyramide des âges d'une classe de 5ᵉ (diagramme en bâtons « هرم أعمار تلاميذ السّنة الخامسة ») : 10 سنة → 3 ; 11 سنة → 16 ; 12 سنة → 4 ; 13 سنة → 1 (total 24). Déterminer l'effectif ; fractions : élèves de 10 ans, de 11 ans, de plus de 11 ans par rapport à la classe ; « عدد البنات بهذا الفصل 14 » → fraction par sexe.
- **أوظّف** :
  - ex.9 (p.74) : un gouvernorat tunisien de **72 000 نسمة**, **8 معتمديّات** dont **2** dans la ville chef-lieu. Moyenne d'habitants par délégation ; fraction habitants d'une délégation / gouvernorat ; fraction habitants de la ville chef-lieu / gouvernorat ; famille moyenne **4 أفراد** → nombre de familles.
  - ex.10 (p.74) : champ rectangulaire, longueur **90 م**, périmètre **340 م** ; **4/9** semés en légumes de saison (خضرًا موسميّة), **2/9** en fèves (فولا), reste en figuiers. Représenter par un schéma ; calculer l'aire de chaque culture.
- **Vocabulaire officiel** : العدد الكسريّ ; حرفيًّا / رقميًّا ; المساحة الملوّنة ; مضاعفات ; المضاعفات المشتركة ; زوجيّة / فرديّة ; مكوّنات الكتابة ; (« بسط » / « مقام » : le mot « مقامه/مقاماتها » est employé ex.6–7 ; « بسوطها » ex.6).
- **Bornes** : fractions simples (dénominateurs ≤ 63, issus de 4, 6, 10, 15, 21, 8, 100, 24…) ; fraction d'une quantité et partie/tout ; écritures égales évoquées sans règle formelle ; **pas** de comparaison, d'addition ni de simplification formalisées ; lecture d'un diagramme en bâtons intégrée (ex.8).
- **Renvois كرّاس** : ex.2أ → تمرين 2أ ص14 ; ex.2ج → تمرين 2ج ص14.
- **Figures** : p.70 garçon avec ballon ; p.71 gâteau entamé ; p.72 trois figures colorées ; p.73 diagramme + élèves devant une porte ; p.74 champ irrigué.

### Leçon 26 — «أتدرّب على حلّ المسائل» · `102511` p.75 · فترة 3 · → chapitres `10-proportionnalite-pourcentage` + `07-fractions`
- ex.1 : Mme Nour trouve une recette « المقادير اللاّزمة لإعداد خبزة مرطّبات بالفواكه لـ 6 أفراد » : بيض 6 · سكّر 150 غ · فارينة 240 غ · زبدة 120 غ · يوغرت 3 · خميرة 3 · فواكه جافّة 270 غ. * Faire le tableau pour **4 أفراد**. Coût de ce gâteau **2 400 مي**, ce qui représente **2/5** du prix d'achat d'un gâteau tout prêt. * Chercher de plusieurs façons la somme qu'elle aurait ajoutée si elle l'avait acheté (« أستعين برسم بيانيّ »).
- ex.2 : un marchand ambulant achète **360 كأسا** à **400 مي** l'unité ; **2/3** des verres en boîtes de **6** vendues au total **160 800 مي** ; le reste en boîtes de **12** vendues au total **75 دينارا**. * Bénéfice par verre pour chaque type de boîte ; * bénéfice total par deux méthodes.
- **Notions** : proportionnalité (recette 6 → 4), fraction d'une quantité (2/5, 2/3), conversion mi/د, bénéfice = vente − achat.

### Leçon 27 — «أتصرّف في وحدات قيس المساحة : المتر المربّع وأجزاؤه» · `102511` p.76–79 · فترة 3 · → chapitre `09-perimetre-aire` (unités d'aire ; `08-mesure-grandeurs` ne traite pas l'aire) — **couverture partielle**
- **Objectif (titre)** : utiliser les unités d'aire : le m² et ses sous-multiples (دسم², صم², مم²).
- **أستحضر** — ex.1 (p.76) : « أبحث عن أقيسة المساحات المناسبة للأقيسة المعروضة » (كرّاس المحاولات). Tableau « قيس مساحة لوحات فسيفساء مربّعة الشّكل » selon « قيس الضّلع » : **50 صم**, **6 دسم**, **1 م** ; colonnes بالمم² · بالصّم² · بالدّسم² · بالم² (case m² grisée pour 50 cm et 6 dm).
- **أستكشف** — ex.2 (p.76–77) : en arts plastiques, mosaïques carrées superposables. Figure : « لوحة فسيفسائيّة » de côté **1 دسم** quadrillée ; « قطعة فسيفسائيّة » de côté **1 صم**, divisée en petits carrés de **1 مم²**. * Nombre de pièces pour couvrir un tableau ; * nombre de petits carrés dans une pièce puis dans le tableau. Fin d'année : les tableaux exposés dans un cadre carré de côté **1 م** qu'ils recouvrent entièrement. « ألاحظ وأستنتج » (consigne) : – مساحة وجه القطعة الفسيفسائيّة بالصّم² …… بالمم² …… ; – مساحة اللّوحة بالدّسم² / بالصّم² / بالمم² ; – عدد اللّوحات المعروضة …… ; – مساحة الإطار بالم² / بالدّسم² / بالصّم² / بالمم² ; – reporter dans le tableau م² | دسم² | صم² | مم² (كرّاس المحاولات).
  Découverte : 1 صم² = 100 مم², 1 دسم² = 100 صم², 1 م² = 100 دسم² ; tableau de conversion à 2 colonnes par unité.
- **أتدرّب** :
  - ex.3 (p.77) : « أكتب القيس في كلّ مرّة بالجدول أو خارجه » (كرّاس الرّياضيات التّمرين عدد 3 ص 14). Tableau م² | دسم² | صم² | مم², chacune en ع (عشرات) | آ (آحاد) : ligne 1 : صم² ع=3, آ=7 → ....... ; ligne 2 : 84 م² → à placer ; ligne 3 : صم² آ=2, مم² ع=3, آ=7 → ....... ; ligne 4 : 385 دسم² → à placer ; ligne 5 : م² آ=2, دسم² 1 0, صم² 0 0 → ....... .
  - ex.4 (p.78) : convertir dans l'unité indiquée : 25 م² = …… دسم² = …… صم² ; 3 دسم² = …… صم² = …… مم² ; 4 600 مم² = …… صم² ; 4 785 دسم² = …… م² و …… صم² [sic, unité telle qu'imprimée] ; 356 صم² = …… دسم² و …… صم² ; 2 100 صم² = …… م² و …… دسم².
  - ex.5 (p.78) : compléter : 2 دسم² = 150 صم² + …… صم² ; 4 صم² = 300 مم² + …… مم² ; 1 دسم² = 100 صم² = …… مم² ; 9 دسم² + …… دسم² = 1 م² ; 15 م² = …… دسم² ; 2 صم² + 6 مم² = …… مم².
  - ex.6 (p.78) : écrire l'unité manquante : 3 م² = 290 دسم² + 10 …… ; 6 دسم² = 360 …… + 240 …… ; [unité/nombre manquant à l'impression : « م² = 800 …… = 80 000 …… = 8 000 000 …… » — `[?]` aucun nombre avant م², ni sur l'image ni dans le texte].
- **أوظّف** :
  - ex.7 (p.78) : l'association de développement de l'école Al-Manara achète une plaque de verre rectangulaire de **15 et 14 دسم** pour découper des carreaux rectangulaires de **40 et 35 صم**. * Plus grand nombre de carreaux ; un élève obtient **15** carreaux : * comment ? * méthode correcte ? justifier.
  - ex.8 (p.79) : plan d'un coupon de tissu acheté par Mme Nour : rectangle **2 متر و60 صم** × **1 متر و50 صم** ; nappe dessinée **2 متر** × **1 متر و20 صم**. Le coupon sert à : أ- une nappe (selon le plan) ; ب- **10 مناديل** carrées de côté **3 دسم**. * Le reste suffit-il pour **5 مفارش** rectangulaires de **40 et 30 صم** pour les étagères ?
- **Vocabulaire officiel** : المتر المربّع (م²) ; الدّسم² ; الصّم² ; المم² ; أجزاء ; لوحة/قطعة فسيفسائيّة ; الإطار ; جدول قيس المساحات.
- **Bornes** : entiers uniquement (pas de décimaux dans les conversions) ; conversions m² ↔ dm² ↔ cm² ↔ mm² et écritures complexes « … و … » ; aire du carré/rectangle par pavage ou calcul.
- **Renvois كرّاس** : ex.3 → تمرين 3 ص14.

### Leçon 28 — «أتصرّف في وحدات قيس المساحة : المتر المربّع ومضاعفاته» · `102511` p.80–82 · فترة 3 · → chapitre `09-perimetre-aire` — **couverture partielle (dam², hm² absents)**
- **Objectif (titre)** : m² et ses multiples (دكم², هم², كم²).
- **أستحضر** — ex.1 (p.80) : l'oncle Messak prépare **3 أحواض** rectangulaires : حوض أ : طول **3 م**, عرض **8 دسم** ; حوض ب : **23 دسم**, **2 م** ; حوض ج : **18 دسم**, **15 دسم**. * « أيّ الأحواض له أكبر قيس مساحة ؟ »
- **أستكشف** — ex.2 (p.80) : Dhia, après le film « روبنسون كروزوي », rêve qu'il débarque sur une île : « هذه جزيرتي. كم قيس مساحتها يا ترى ؟ ». * quelle unité ? justifier ; * unités adaptées pour : ملعب رياضيّ، منتزه، منزل، البلاد التّونسيّة ; * placer les unités trouvées dans le tableau (colonnes م² puis 3 colonnes « ---- », 2 sous-colonnes chacune, flèches de conversion ×100 en arcs) et chercher les relations (كرّاس الرّياضيات التّمرين عدد 2 ص 15).
- **أتدرّب** :
  - ex.3 (p.81) : écrire dans une autre unité : 3 دكم² و15 م² = …… م² ; 3 500 دكم² = …… هم² ; 70 000 م² = …… هم² ; 4 كم² و53 هم² = …… هم² ; 1 هم² و22 دكم² = …… دكم² ; 760 000 م² = …… هم².
  - ex.4 (p.81) : écrire le nom de l'unité (المنزلة) de chaque nombre encadré : 58 [37] م² ; 05 [46] هم² ; 78 [5] دكم² ; 57 [62] دكم² ; 78 [3] هم² (deux cases à remplir sous chaque nombre).
  - ex.5 (p.81) : écrire l'unité utilisée, l'encadré étant indiqué : 34 [6] (encadré → دكم²) ; 73 [8] (→ هم²) ; 3854 [17] (→ كم²).
  - ex.6 (p.81) : compléter : 30 صم² + …… = 1 دسم² ; 2 دكم² + …… = 1 هم² ; 97 م² + …… = 1 دكم² ; 287 هم² − …… = 1 كم².
  - ex.7 (p.81) : compléter avec les unités : 1 كم² = 75 …… + 25 …… ; 176 م² = 1 …… و 76 …… ; 10 هم² = 30 000 … + 70 000 …… ; 8 دكم² = 1 …… + 700 …… .
  - ex.8 (p.82) : comparer (> ، < ، =) : 3 دكم² و7 000 م² . 1 هم² ; 15 هم² + 55 هم² . 7 كم² ; 1 كم² . 80 هم² و10 دكم² ; 2 كم² − 500 دكم² . 250 هم².
  - ex.9 (p.82) : ranger dans l'ordre croissant : 142 دكم² ، 2 كم² ، 2 500 م² ، 5 هم².
- **أوظّف** :
  - ex.10 (p.82) : la municipalité crée un quartier sportif et culturel sur un terrain rectangulaire de dimensions « على التّوالي **840 م و25 دكم** » (unités mixtes m / dam) ; « ربع المساحة » (**1/4**) pour un espace culturel, « خُمُسَاهَا » pour des terrains de sport — forme duelle = **2/5** au sens strict, peut-être coquille pour خُمُسَهَا (1/5) `[?]`, le reste boisé. * Aire boisée en دكم².
  - ex.11 (p.82) : avis « طلب عروض وطني عدد 18 » : gazonnement d'un terrain de football rectangulaire de longueur **150 م**, largeur **2/3** de la longueur ; **3** sortes de graines ; densité **30 كغ** par **دكم²**. * Masse de graines en **قنطار**.
- **Vocabulaire officiel** : الدّكم² ; الهم² ; الكم² ; مضاعفات ; المنزلة ; تصاعديًّا.
- **Bornes** : entiers ; conversions m² ↔ dam² ↔ hm² ↔ km² ; comparaisons et rangements ; problèmes avec fractions 1/4, 2/5 [?], 2/3 et conversion kg → q.
- **Renvois كرّاس** : ex.2 → تمرين 2 ص15.
- **Figures** : p.80 homme se grattant la tête, île à palmier, tableau à flèches ; p.82 terrain de football.

### Leçon 29 — «أتدرّب على حلّ المسائل» · `102511` p.83 · فترة 3 · → chapitres `09-perimetre-aire` + `07-fractions`
- ex.1 : terrain rectangulaire de **6 دكم²** ; maison de **174 م²** et garage de **24 م²**. * aire restante. Le citoyen carrelle **152 م²** de cette partie et plante le reste en arbustes fruitiers, **1250 دسم²** en moyenne par arbuste. Dépenses : **156 د** (arbustes), **15 د** (engrais), **90 د** (terre). * montrer de deux façons que le nombre d'arbustes est **20** ; * coût d'un arbuste.
- ex.2 : un atelier de couture achète un rouleau de tissu de **27 م** sur **12 دسم** ; serviettes carrées de côté **3 دسم** ; prix du tissu = **3/4** du coût total des serviettes. Vente de toutes les serviettes à **700 مي** pièce, bénéfice **310 مي** par serviette, bénéfice total **111 600 مي**. * montrer de trois façons que le nombre de serviettes est **360** ; * prix d'achat d'un mètre de tissu.
- **Notions** : conversions dam²/m²/dm², aire du rectangle, partage, fraction d'une quantité, bénéfice.

### Leçon 30 — «أرسم الزّوايا وأقيسها» · `102511` p.84–86 · فترة 3 · → chapitre `11-geometrie` (mesure au rapporteur couverte) — **lacune partielle** : angles complémentaires/supplémentaires et unité **غراد** absents du chapitre
- **Objectif (titre)** : tracer et mesurer des angles.
- **أستحضر** — ex.1 (p.84) : « أصنّف الزّوايا التّالية حسب نوعها وأعلّل إجابتي » : 5 angles dessinés (① obtus, ② aigu, ③ aigu, ④ aigu très fermé, ⑤ droit — classement à faire par l'élève).
- **أستكشف** — ex.2 (p.84–85) : « ألاحظ الزّاوية الّتي رأسها «أ» وضلعاها [أب) و [أج) — إنّها الزّاوية [أب ، أج] ». * écrire le symbole de l'angle de sommet «و» (côtés [وع), [وس)) ; * nature de chaque angle. « الزّاويتان لهما نفس الفتحة » : * le vérifier, justifier ; * reporter l'angle de sommet «ب» sur papier calque et l'utiliser comme unité pour mesurer les ouvertures des deux angles ; * justifier ; * « هل مكّنتني هذه الوحدة من القيس الدّقيق ؟ » ; * chercher une solution ; * « ما هي الأداة الّتي توصّلت إليها ؟ » ; (p.85) * observer l'outil de mesure des angles et présenter ses remarques ; * déterminer les étapes de son utilisation.
  Découverte : notation [أب ، أج], mesure par unité arbitraire → nécessité du rapporteur (المنقلة).
- **أتدرّب** :
  - ex.3 (p.85) : mesurer au rapporteur et compléter : ص أ س = …… ; ب م ج = …… ; …… (3ᵉ angle de sommet «ب», côtés vers و et ن) (كرّاس المحاولات).
  - ex.4 (p.85) : tracer [أب، أج] de **50** degrés ; puis [أب، أص] de **40** degrés tel que [أص) ne soit pas dans l'ouverture du premier ; * observer ; * « ماذا أقول عن هاتين الزّاويتين ؟ » (angles adjacents, somme 90°).
  - ex.5 (p.85) : tracer une droite (س ص), un point «أ» dessus, un point «ب» hors de la droite, tracer [أب) ; mesurer [أس، أب] et [أص، أب] ; * « ماذا أقول عن هاتين الزّاويتين ؟ » (somme 180°).
  - ex.6 (p.86) : compléter (كرّاس الرّياضيات التّمرين عدد 6 ص 15) : lignes « الزّاوية [أب ، أج] » / « الزّاوية المتمّمة للزّاوية [أب ، أج] » / « الزّاوية المكمّلة للزّاوية [أب ، أج] » ; colonnes : (75° ; .. ; ..) · (.. ; 32° ; ..) · (.. ; .. ; 120°) · (45° ; .. ; ..) · (.. ; 19° ; ..) · (.. ; .. ; 90°).
- **أوظّف** :
  - ex.7 (p.86) : figure : demi-droites [أع), [أد), [أج), [أب) de même origine «أ» (secteur [أع،أد] grisé) ; compléter ب أ ج = …… ; ج أ د = …… ; د أ ع = …… ; * trouver les autres mesures sans rapporteur ; * « هل توجد زاويتان متتامّتان ؟ ».
  - ex.8 (p.86) : * tracer un angle obtus [أب، أج] ; * tracer un angle supplémentaire (plus d'une solution) ; * déterminer sa mesure de deux façons.
  - ex.9 (p.86) : « تستعمل وحدة أخرى لقيس فتحات الزّوايا هي الغراد حيث قيس فتحة الزّاوية القائمة 100 غراد » ; tableau (كرّاس المحاولات) angles أ…ع : بالدّرجة : أ 45 · ب …… · ج 144 · د 90 · هـ …… · و 108 · ع …… ; بالغراد : أ …… · ب 150 · ج …… · د 100 · هـ 200 · و …… · ع 110.
  - ex.10 (p.86) : tracer un angle de **70 غراد** ; mesure en grades de son supplémentaire de deux façons.
- **Encadrés** : aucun encadré de règle ; définitions implicites dans les consignes (« الزّاوية الّتي رأسها … وضلعاها … »).
- **Vocabulaire officiel** : الزّاوية ; رأس ; ضلع ; فتحة الزّاوية ; قيس فتحة الزّاوية ; المنقلة ; ورقة شفّافة ; الدّرجة ; زاوية حادّة/قائمة/منفرجة ; الزّاوية المتمّمة ; الزّاويتان متتامّتان ; الزّاوية المكمّلة ; الغراد ; notation [أب ، أج] et ب أ ج (chapeau).
- **Bornes** : degrés entiers ; angles complémentaires (90°) et supplémentaires (180°) ; conversion degré ↔ grade (droit = 100 gr) ; pas de somme des angles d'un triangle.
- **Renvois كرّاس** : ex.6 → تمرين 6 ص15.

### Leçon 31 — «أرسم منصّف الزّاوية» · `102511` p.87–89 · فترة 3 · → `11-geometrie` → **AUCUN contenu (lacune)** : la bissectrice n'est pas dans le chapitre
- **Objectif (titre)** : tracer la bissectrice d'un angle.
- **أستحضر** — ex.1 (p.87) : أ- tracer [أب، أج] de **70** degrés ; ب- placer sur ses côtés «د» et «ك» à même distance du sommet «أ» ; ج- placer «ن» à même distance de «د» et «ك» ; د- « ماذا يمثّل المستقيم (ن أ) بالنّسبة إلى قطعة المستقيم [د ك] ؟ أعلّل إجابتي » (médiatrice).
- **أستكشف** — ex.2 (p.87) : « ألاحظ الزّاوية [أ هـ ، أ ك]. نصف المستقيم [أ ج) يقسّم هذه الزّاوية إلى زاويتين لهما نفس الفتحة. النّقطة «ج» من بين النّقاط الخمس المعيّنة في فتحة الزّاوية » (figure : angle aigu de sommet أ, 5 astérisques dans l'ouverture). * déterminer ce point ; * « ماذا نسمّي نصف المستقيم [أج) ؟ » ; * expliquer la méthode ; * compléter (كرّاس المحاولات) : هـ أ ك = …… ، هـ أ ج = …… ، ك أ ج = …… .
- **أتدرّب** :
  - ex.3 (p.88) : أ- « أسمّي منصّف الزّاوية [أب ، أج] في كلّ حالة » : 3 figures de demi-droites issues de «أ» : ① [أب), [أم), [أق), [أد), [أز), [أج) ; ② [أب), [أم), [أس), [أق), [أج) ; ③ [أب), [أس), [أع), [أص), [أج). ب- expliquer la démarche.
  - ex.4 (p.89) : أ- tracer chaque angle : [أب ، أج] 70 ; [هـ ك ، هـ ن] 48 ; [س ص ، س ع] 110 ; [ق د ، ق م] 140 (degrés) ; ب- tracer la bissectrice de chacun.
  - ex.5 (p.89) : أ- tracer [هـ ك ، هـ ع] de **80** degrés ; placer «أ» et «ب» sur ses côtés à même distance du sommet ; tracer la médiatrice (الموسّط العموديّ) de [أب] ; noter ; « ماذا يمثّل الموسّط العموديّ لقطعة المستقيم [أب] بالنّسبة إلى الزّاوية [هـ ك ، هـ ع] ؟ » ; ب- recommencer avec une autre mesure.
  - ex.6 (p.89) : tracer [س ص ، س ع] et sa bissectrice [س هـ) **au compas** (باستعمال البركار).
- **أوظّف** :
  - ex.7 (p.89) : tracer deux angles adjacents (متجاورتين) [أب ، أج] et [أج ، أهـ] avec ب أ ج = 120° et ج أ هـ = 60° [l'image porte « °60 م » — `م` parasite] ; « ماذا أقول عن هاتين الزّاويتين ؟ » ; tracer [أك) et [أع) leurs bissectrices au compas ; mesure de [أك ، أع] ? ; formuler une conclusion (90°).
  - ex.8 (p.89) : tracer une demi-droite [م س) ; construire [م أ ، م ب] dont [م س) est la bissectrice ; chercher d'autres possibilités.
- **Vocabulaire officiel** : منصّف الزّاوية ; نصف المستقيم ; زاويتان متجاورتان ; الموسّط العموديّ ; البركار.
- **Bornes** : construction par rapporteur et par compas ; lien bissectrice ↔ médiatrice ; angles en degrés entiers.

### Leçon 32 — «أتصرّف في وحدات القيس الفلاحيّة» · `102511` p.90–92 · فترة 3 · → **AUCUN (lacune)** — ni `08` ni `09` ne traitent ha/a/ca
- **Objectif (titre)** : utiliser les unités agraires (الهكتار، الآر، الصّنتيآر).
- **أستحضر** — ex.1 (p.90) : une réserve (محميّة) : الغابة **380 750 م²** ; البحيرة **41 200 م²** ; المنابت الغابيّة **78 800 م²**. « ما قيس مساحة كلّ مكوّن من مكوّنات المحميّة بالدّكم² ثمّ بالهم² ».
- **أستكشف** — ex.2 (p.90) : Amal lit une invitation (دعوة) de son grand-père Abderrahmane : fête pour la remise de l'acte de propriété « ضيعتنا الجديدة الّتي تمسح **26 هكتارا و19 آرا** », vendredi à **20** h. Amal : « je n'ai jamais entendu ces deux unités » ; la mère : la ferme est rectangulaire de **540 و 485** م. Dhia : « cette information me permet de comprendre ces deux unités ». * placer les unités dans le tableau des aires et trouver leurs relations avec les unités connues (tableau م² · دكم² · هم² · كم², ligne intermédiaire « ---- » à compléter) ; * écrire chaque unité à sa place (كرّاس الرّياضيات التّمرين عدد 2 ص 15).
  Découverte : 1 ها = 1 هم², 1 آر = 1 دكم², (1 صا = 1 م²) ; 540 × 485 = 261 900 م² = 26 ها 19 آر.
- **أتدرّب** :
  - ex.3 (p.91) : écrire le nom de la منزلة de chaque paire de chiffres encadrée (صا، آر، ها) : 58 [7] دكم² ; 38 [67] هم² ; 6 [85] 30 دكم².
  - ex.4 (p.91) : écrire l'unité convenable (صا، آر، ها) ; nombre encadré → unité indiquée par flèche : 07 [6] → دكم² ; 46 [50] → هم² ; 75 [6] → هم² ; 7080 [15] → هم².
  - ex.5 (p.91) : convertir : 3 700 م² = …… آر ; 5 600 دكم² = …… ها ; 6 780 م² = …… آر و …… صا ; 5 636 دكم² = …… ها و …… آر.
  - ex.6 (p.91) : écrire l'unité (صا، آر، ها) : 785 م² = 7 …… و 85 …… ; 18 705 م² = 1 …… و 8 705 …… ; 3 064 دكم² = 30 …… و 64 …… ; 65 067 م² = 650 …… و 67 …… .
  - ex.7 (p.91) : ranger dans l'ordre décroissant : 25 ها ، 23400 م² ، 5700 دكم² ، 1500 آر ، 7658 صا.
  - ex.8 (p.91) : l'aire de notre école est l'une des mesures : 44 م² · 3 آر و25 صا · 2500 صا · نصف ها. * laquelle ? justifier.
- **أوظّف** :
  - ex.9 (p.92) : tableau : قطعة 1 : **450 م²**, prix du m² **25 د** ; قطعة 2 : **300 آر**, **4 د** ; قطعة 3 : **1 ها ونصف**, **3 د**. * prix de chaque parcelle.
  - ex.10 (p.92) : terrain de l'oncle Mohsen, formé d'un carré et d'un rectangle (figure en L : hauteur totale **120 م**, longueur totale **42 دكم**, décrochement **6 دكم**), planté d'artichauts (خرشوف) ; production moyenne **720** têtes par آر. * nombre de bottes de **3** têtes, de plusieurs façons.
  - ex.11 (p.92) : terrain rectangulaire de **3** هكتار, largeur **12 دكم** ; deux allées perpendiculaires, l'une parallèle à la largeur, chacune de **3** م de large ; le reste en fèves. * aire semée en صا ; * méthode par dessin.
- **Vocabulaire officiel** : وحدات القيس الفلاحيّة ; الهكتار (ها) ; الآر ; الصّنتيآر (صا) ; المنزلة ; تنازليًّا ; نصف ها.
- **Bornes** : entiers ; équivalences ها/آر/صا ↔ هم²/دكم²/م² ; « نصف ها », « ها ونصف » (fraction 1/2 seulement) ; problèmes de prix au m² et de rendement à l'are.
- **Renvois كرّاس** : ex.2 → تمرين 2 ص15 (**même référence que la leçon 28 ex.2** — voir constats).
- **Figures** : p.90 invitation encadrée, tableau à flèches ; p.92 figure en L verte, artichaut.

### Leçon 33 — «أتدرّب على حلّ المسائل» · `102511` p.93–94 · فترة 3 · → chapitres `09-perimetre-aire` + `07-fractions` + (unités agraires : AUCUN)
- ex.1 (p.93) : société agricole sur les rives de la Medjerda : champ rectangulaire de **16 هم** sur **8 هم**. L'ingénieur veut installer des asperseurs ; il trace les bissectrices de deux angles opposés du champ, le divisant en **3** zones dont l'aire de la zone centrale égale celle des deux autres réunies. Zone centrale en blé : **56 قنطارا** par hectare. * plan à l'échelle **2 هم → 1 صم** ; * aire de chaque zone en hectares puis en ares ; – sans irrigation la production aurait été **4/7** de celle obtenue : * masse de production apportée par l'irrigation, de deux façons.
- ex.2 (p.94) : lac collinaire dans le Nord-Ouest :
  – fellah 1 : terrain carré de **1 هم و5 دكم** de côté ; oignons : **120 كغ** par are vendus **420 مي** le kg ;
  – fellah 2 : terrain rectangulaire de longueur **180 م**, largeur **1/3** de la longueur ; pastèques (دلاّع) : **1 ق ونصف** par are vendus **270 مي** le kg ;
  – fellah 3 : **3 ها**, fourrage (علف) : **42 ق** par hectare vendus **38 د** le quintal.
  Dépenses : fellah 1 = **1/3** de ses recettes ; fellah 2 = **خُمُس** (1/5) de ses recettes ; fellah 3 = **250 دينارا** par hectare. * revenu net de chaque fellah (« أنتج جدولا يساعدني على هيكلة المعطيات »).
- **Notions** : bissectrice (ex.1), échelle, ha/a, fraction d'une quantité, q/kg, mi/d, revenu net.

### Leçon 34 — «أوظّف مكتسباتي وأقيّمها» · `102511` p.95–96 · فترة 3 · → `10` + `07` + `11-geometrie` (bissectrice : lacune) + unités agraires (lacune)
- ex.1 (p.95) : un fellah a **5** parcelles de céréales traitées avec des pesticides en quantités proportionnelles aux aires. Compléter (كرّاس المحاولات) : القطعة (1) : …… / **140** دسل ; (2) : **300 آر** / **60** ; (3) : **50 000 صا** / …… ; (4) : …… / **220** ; (5) : **10 ها** / …… (« كمّية المبيدات المخلوطة بالماء بالدّسل »). Production **1440 ق**. * rendement moyen par hectare ; sans traitement il aurait perdu **2/5** de la récolte : * perte moyenne par hectare.
- ex.2 (p.95–96) : (feuille blanche) tracer [ن ل) ; tracer [ن ع ، ن هـ] de bissectrice [ن ل) et de mesure **60°** ; placer «ج» sur [ن ع) et «ب» sur [ن هـ) à **8 صم** de «ن» ; tracer [ج ب] ; * « ماذا يمثّل [ن ل) بالنّسبة إلى [ج ب] ؟ ». La figure ن ج ب est le plan d'une partie d'un bijou traditionnel (« الخُلاَل ») ; Mme Nour en hérite deux. Tableau (p.96) : القطعة (1) et (2) : مساحة القطعة بالصّم² **32** ; كتلة 1 صم² من الذّهب في القطعة بالغرام **3** ; كتلة كامل القطعة …… ; ثمن 1غ من الذّهب بالدّينار **18** ; قيمة القطعة بالدّينار …… . Coffret fait par un menuisier : **35 د**. * coût total du bijou conservé (كرّاس المحاولات).
- **Évaluation** : « أنجز المسألة الثّانية تدريجيًّا وأقيّم مستوى نجاحي بالجدول عدد 3 على كرّاس الرّياضيات، الصّفحة 16 ».
- **Figures** : p.96 photo de deux خلال (fibules) sur tissu rouge.

### Leçon 35 — «أتسلّى مع الأشكال الهندسيّة» · `102511` p.97 · فترة 3 · → `09-perimetre-aire`
- ex.1 : former deux carrés superposables en carton, puis, en les découpant, former un carré d'aire égale à la somme de leurs aires (« توجد طريقتان على الأقلّ »).
- ex.2 : découper **36** carrés de carton de côté **2 صم**, former un carré ; aire et périmètre ; * le défaire et former avec tous les petits carrés un rectangle dont la longueur vaut **4 fois** la largeur ; aire et périmètre ; * former tous les rectangles possibles pavés par tous les carrés ; tableau قيس الطّول · قيس العرض · قيس المساحة بالصّم² · قيس المحيط بالصّم (1ʳᵉ ligne donnée : **24 · 6 · 144 · 60**) ; * conclusion (même aire, périmètres différents).
- ex.3 : tracer **5** rectangles de périmètre **20 صم** de longueurs différentes ; calculer leurs aires (1ʳᵉ ligne : طول **9**, عرض **1**, محيط **20**, مساحة **9**) ; conclusion (كرّاس المحاولات).
- **Notions** : aire / périmètre indépendants ; décomposition-recomposition.

---

**Lot m4 — Manuel élève `102511` « كتابي في الرياضيات » (5ᵉ année), p.98–127 — فترة 4, leçons 36 à 47**

Méthode : chaque page lue au texte décodé (couche texte décodée) ET à l'image (100 dpi, recadrages 200–250 dpi
pour les nombres denses). Tous les nombres ci-dessous sont ceux de l'image. Les listes de nombres, les cellules de tableau et les
expressions en ligne (a + b, a − b, (…)) sont données dans l'ordre de lecture arabe (de droite à gauche) : le manuel écrit les
expressions en miroir (ex. p.115 l'image montre « 79,81 = ….. − 98,02 », qui se lit 98,02 − ….. = 79,81). Les opérations posées en colonnes restent de gauche à droite.
Unités dans le manuel : كم، هم، دكم، م، دسم، صم، مم — كغ، هغ، دكغ، غ، ق (قنطار)، ط (طنّ) — هل، دكل، ل، دسل، صل، مل — د، مي (مليم).

---

### Leçon 36 — أُكَوِّنُ الأعدادَ العشريّةَ وأكتبُها وأقرؤُها · `102511` p.98–101 · فترة 4 · → chapitre `02-nombres-decimaux`
- **Objectif / مؤشّر** : (non écrit sur la page) — introduire le nombre décimal comme expression d'une mesure en une seule unité
  (m, kg, t, l, dinar), reconnaître la virgule qui sépare partie entière / partie décimale, lire et écrire les décimaux
  (en chiffres ↔ en lettres).
- **أستحضر** (ex. 1) : « أُحوِّلُ إلى الوحدة المذكورة (أنجز العمل على كرّاس المحاولات) » :
  56 ل = ….. دكل و….. ل · 485 م = ….. هم و….. م · 245 كغ = ….. ق و….. كغ · 245 كغ = ….. ط و….. كغ
  (conversion d'un entier en unités complexes — rappel de la numération des mesures).
- **أستكشف** :
  - ex. 2 : « قاسَتْ أملُ بالمسطرة بعضَ الأشياء في المنزل وسجّلت أطوالها ثمّ أنجزت تحويلات وفق ما يتضمّنه الجدول » :
    | الأطوال | نتيجة القيس | التحويلات المنجزة من قبل أمل |
    |---|---|---|
    | طول باب الغرفة | 1 م و9 دسم و5 صم | 195 صم |
    | عرض باب الغرفة | 8 دسم و5 صم | 85 صم |
    | طول السّجّادة | 1 م و1 دسم | 11 دسم |
    | عرض السّجّادة | 6 دسم و2 صم | 62 صم |
    | عرض الممرّ | 2 م و5 صم | 205 صم |
    « إلاّ أنّ ضياء اقترح عليها أنْ تعبّر عن كلّ هذه الأقيسة بوحدة المتر فقط فارتبكت أمل وأطرقت مفكّرة » ; * « أُساعد أمل على إنجاز المطلوب » (→ 1,95 م ; 0,85 م ; 1,1 م ; 0,62 م ; 2,05 م — réponses non imprimées).
  - ex. 3 : « أقيسُ مع أفراد مجموعتي بعض الأطوال بالقسم (السّبورة – الطّاولة … إلخ) وأعبّر عن هذه الأطوال بالمتر فقط ».
- **Encadré « أستنتج »** (p.99, verbatim, à compléter par l'élève) : « أستنتج : (أنجز العمل على كرّاس المحاولات) جميع الأعداد الّتي
  تحصّلتُ عليها تحتوي على فاصلة. ▪ أسمّي هذه الأعداد : …………… ▪ الفاصلة في هذه الأعداد تفصل بين جزئين : الجزء …………… الجزء …………… »
  (attendu : أعداد عشريّة ; الجزء الصّحيح / الجزء العشريّ — non imprimé).
- **أتدرّب** :
  - ex. 4 (image) : une poule sur une balance Roberval, de l'autre côté des masses marquées 1 كغ، 200 غ، 50 غ ; « أحدّد كتلة الدّجاجة بالغرام ثمّ بالكغ » (→ 1250 غ ; 1,250 كغ).
  - ex. 5 (photo de 7 pièces tunisiennes) : 2 pièces de 100 [مليم]، 1 de 50، 1 de 20، 1 de 5، une pièce bimétallique à effigie et
    une grande pièce argentée (valeurs non lisibles sur l'image [?], vraisemblablement 5 د et 1 د) ; « أحدّد المبلغ بالمليم ثمّ بالدّينار ».
  - ex. 6 : « أكتبُ كلّ قيس بالوحدة المطلوبة » : 25 م = ….. دكم · 57 مم = …. صم = ….. دسم = …. م · 4275 دسم = ….. دكم = ….. هم ·
    970 ل = ….. هل · 804 ل = ….. دكل = ….. هل · 300 صل = ….. دكل.
  - ex. 7 : « أعمّر فراغات الجدول على كرّاس الرّياضيات صفحة 16 التّمرين عدد 7 ».
  - ex. 8 (p.100) : « أكتب الأعداد العشريّة التّالية بالأرقام على الجدول المثبت بكرّاس الرّياضيّات صفحة 16 التّمرين عدد 8 » :
    صفر فاصل ثلاثمائة وعشرون · أربعة فاصل صفر سبعة · عشرة فاصل صفر واحد · ثمانية وخمسون فاصل اثنان وثلاثون ·
    أربعة وعشرون فاصل صفر تسعة · أربعون فاصل تسعة وسبعون.
  - ex. 9 : « أكمّل الفراغ باسم الوحدة المناسبة أو بالعدد المناسب » :
    * 5 صم و4 دسم و2 م = 2,45 …. = 0,245 …. = 0,0245 ….
    * 3 مل و5 صل و14 دسل = 14,53 …. = …… دكل
    * 4 دكغ و3 هغ و9 ق = …… ق = 900,34 …. = …… ط
    * 5010 م = 5,010 …. = 50,10 ….
  - ex. 10 : « قصّ نجّار أربع قطع خشبيّة » — القطعة الأولى 5 م و3 دسم و2 صم ; الثّانية 3 م و8 مم ; الثّالثة 9 دسم و5 صم ;
    الرّابعة 4 دسم و5 مم ; « أحدّد طول كلّ قطعة بوحدة المتر ».
- **أوظّف** :
  - ex. 11 (p.100–101) : « مع اقتراب عيد الفطر المبارك ذهبت السّيّدة نور إلى السّوق واشترت 4 قطع من القماش » :
    | القطعة | الطول | الثّمن بالمليم |
    |---|---|---|
    | للأب | 3 م و3 دسم و5 صم | 40 200 |
    | للأمّ | 2 م و8 دسم و5 صم | 28 500 |
    | لضياء | 1 م و5 دسم | 10 500 |
    | لأمل | 1 م و4 دسم | 11 200 |
    * « أحدّد قيس طول كلّ قطعة باعتماد وحدة المتر فقط » ; * « أحدّد ثمن القماش الّذي شرته بالدّينار » (somme de 4 prix en millimes puis conversion).
  - ex. 12 : « قامت شاحنة كتلتها فارغة 6 طن و5 ق بالسّفرات المبيّنة بالجدول لنقل كمّيّة من المواد الأوّليّة إلى مصنع مرورًا بجسر ثبّتت في
    بدايته العلامة » (panneau rond « 16,5 ط » — « طاقة تحمّل الجسر »).
    كتلة حمولة المواد : السّفرة الأولى 8 ط و4 ق و40 كغ ; الثّانية 7 ط و3 ق و30 كغ ; الثّالثة 7 ط و2 ق و20 كغ.
    * « أحدّد كتلة المواد المحمولة إلى هذا المصنع باعتماد وحدة الطّنّ فقط » ; * « هل احترم سائق الشّاحنة علامة المرور في كلّ سفرة ؟ أعلّل إجابتي في كلّ مرّة » (masse totale = camion vide + chargement, comparée à 16,5 t).
- **Vocabulaire officiel** : عدد عشريّ، فاصلة، الجزء الصّحيح، الجزء العشريّ ; lecture « … فاصل … » (ex. أربعة فاصل صفر سبعة).
- **Bornes** : décimaux jusqu'aux millièmes (4 chiffres après la virgule une fois : 0,0245 m) ; toujours en contexte de mesure
  (longueurs, masses, capacités, monnaie) ; unités : toute la chaîne m/g/l + ق، ط + د/مي ; additions implicites de mesures dans أوظّف
  (somme des prix, masse camion + chargement) mais pas d'algorithme d'addition décimale (c'est la leçon 41). Pas de fraction décimale écrite (1/10) sur ces pages.
- **Renvois** : كرّاس الرّياضيات p.16 ex. 7 et ex. 8.

### Leçon 37 — أفكّكُ الأعدادَ العشريّةَ وأركّبُها · `102511` p.102–104 · فترة 4 · → chapitre `02-nombres-decimaux`
- **Objectif** : décomposer un décimal en partie entière + partie décimale, puis en somme d'unités, dixièmes, centièmes, millièmes
  (écrits sous forme décimale 0,3 ; 0,01 ; 0,007) ; recomposer.
- **أستحضر** (ex. 1) : « أكتبُ كلّ مقدار بطريقة أخرى » : 4,85 كغ = 4 ….. و85 ….. · 6,05 م = 6 ….. و5 ….. · 3,075 د = 3 ….. و75 ….. · 4,005 د = 4 ….. و5 …..
- **أستكشف** (ex. 2) : « يملكُ العمّ مسك غابة زيتون أنتجت له خلال إحدى سنوات الصّابة 9,850 ط من حبّ الزّيتون عصر منها 9 ط وباع 8 ق وملّح 50 كغ. »
  * « أفكّك كتلة صابة حبّ الزّيتون حسب التّوزيع السّابق محافظًا في كلّ مرّة على وحدة الطّنّ » (→ 9 ط + 0,8 ط + 0,05 ط).
  – « تحصّل العمّ مسك من حبّ الزّيتون الّذي عصره على كمّيّة من الزّيت. أهدى منها 8 ل لإطار المدرسة واحتفظ بـ90 ل لمؤونته وباع 18 هل. »
  * « أحسب كمّيّة الزّيت المتحصّل عليها بوحدة الهل » (→ 18 + 0,9 + 0,08 = 18,98 هل).
- **أتدرّب** :
  - ex. 3 : « أكتبُ كلّ قيس في شكل مجموع جزئه الصّحيح وجزئه العشري » : 25,718 ل · 3,608 ط · 18,317 م.
  - ex. 4 (p.103) : « ألاحظ التّفكيك التّالي وأنسج على منواله » : modèle (lu de droite à gauche, vérifié sur recadrage 200 dpi)
    **5,317 كم = 0,007 كم + 0,01 كم + 0,3 كم + 5 كم** (les millièmes d'abord, la partie entière en dernier) ;
    à faire : 4,9715 كغ = …كغ + …كغ + …كغ + …كغ + …كغ (5 cases) · 9,35 ل = … + … + … · 10,205 ط = … + … + …
  - ex. 5 أ- « أركّب الجزء العشري مع الجزء الصّحيح لأكوّن عددًا عشريًّا » (كرّاس ص 17 تمرين 5-أ) : 0,315 ل + 6 ل · 0,405 دكغ + 28 دكغ · 0,05 هم + 15 هم.
    ب- « أركّب الأجزاء الألفيّة مع الأجزاء المائويّة مع الأعشار مع الجزء الصّحيح » (كرّاس ص 17 تمرين 5-ب) :
    0,002 ل + 0,05 ل + 0,4 ل + 8 ل · 0,009 كغ + 0,05 كغ + 0,1 كغ + 3 كغ · 0,007 م + 0,05 م + 0,3 م + 25 م · 0,007 كغ + 0,05 كغ + 6 كغ ·
    0,005 كم + 0,80 كم + 7 كم · 0,007 ط + 9 ط.
  - ex. 6 : « أكمّل الفراغات بالوحدات المناسبة في كلّ كتابة » (ordre de lecture arabe) :
    5 …… + 3 …… + 2 …… + 6 دكل = 6,235 …… · 24,175 كغ = 0,005 …… + 0,17 …… + 24 كغ ·
    9,365 د = 0,365 …… + 9 …… = 0,005 …… + 9,36 …… = 9365 …… · 0,305 …… + 1 ط = 1,305 …… · 20,158 كم = 0,008 …… + 0,05 …… + 0,1 …… + 20 ……
- **أوظّف** (p.104) :
  - ex. 7 : « لباحث فلاحيّ 3 قنّينات تحوي كلّ واحدة نوعًا من مبيدات الحشرات والأعشاب الطّفيليّة » :
    القنّينة 1 : 8 صل و5 مل ; القنّينة 2 : 1 دسل و25 مل ; القنّينة 3 : 1 دسل و4 صل و8 مل ; colonne « الكمّيّة بالدّسل » à remplir.
    « خلط الباحث الأنواع الثّلاثة … ووضعه في قارورة سعتها نصف لتر. » * أحدّد ما يناسب فراغات الجدول ; * « أبحث عن الكمّيّة النّاقصة لملء القارورة بحساب المل ثمّ بحساب الدّسل ».
  - ex. 8 : « أنتج صاحب مصنع للجافال كمّيّة من ماء الجافال وضعها في ثلاثة براميل » : البرميل 1 : 8 ل و3 دكل و1 هل ;
    البرميل 2 : 9 ل و8 دكل و1 هل ; البرميل 3 : 0,04 هل و0,2 هل و1 هل. « يبيع صاحب المصنع اللّتر الواحد بـ220 مي محقّقًا ربحًا قدره 50 مي. »
    * أحسب الكمّيّة المعبّأة بكلّ برميل بحساب الهل ; * ما الكمّيّة الجمليّة … بالهل ثمّ باللّتر ؟ ; * « أحدّد ثمن كلفة الجافال بطريقتين مختلفتين ».
- **Vocabulaire** : أفكّك، أركّب، الجزء الصّحيح، الجزء العشريّ، الأعشار، الأجزاء المائويّة، الأجزاء الألفيّة.
- **Bornes** : jusqu'aux dix-millièmes une fois (4,9715 كغ) ; sinon millièmes. Décomposition additive avec écritures décimales
  (0,3 + 0,01 + 0,007), pas de fractions décimales. Toujours avec unités de mesure. Le أوظّف 8 suppose additions/soustractions/multiplication d'entiers (litres × prix) — calculs sur entiers après conversion.
- **Renvois** : كرّاس ص 17 تمرين 5-أ و5-ب.

### Leçon 38 — أقارنُ الأعدادَ العشريّةَ وأرتّبُها · `102511` p.105–107 · فترة 4 · → chapitre `03-comparaison-decimaux`
- **أستحضر** (ex. 1) : « أفكّك الأعداد العشريّة التّالية إلى الجزء العشريّ والجزء الصّحيح » : 117,003 · 26,26 · 7,071 · 1987,266.
- **أستكشف** (ex. 2) : « فيما يلي جدول تفصيليّ لمعدّلات أربعة تلاميذ يدرسون بأحد المعاهد الثّانويّة المجاورة لمدرسة المنارة » :
  | المعدّلات | فتحي | قيس | زينب | ألفة |
  |---|---|---|---|---|
  | معدّل الثّلاثي الأوّل من 20 | 14,17 | 14,9 | 14,98 | 14,89 |
  | معدّل الثّلاثي الثّاني من 20 | 15,05 | 14,58 | 13,8 | 15,15 |
  | معدّل الثّلاثي الثّالث من 20 | 15,06 | 15,6 | 15,16 | 15,09 |
  | مجموع المعدّلات | 44,28 | 45,08 | 43,94 | 45,13 |
  | المعدّل السّنوي من 20 | 14,76 | 15,02 | 14,64 | 15,04 |
  « أتأمّل الجدول وأكمل الجمل على كرّاس الرّياضيات صفحة 17 التّمرين عدد 2 » :
  * التّلميذ الّذي تحصّل على أحسن معدّل خلال الثّلاثي الأوّل هو …… لأنّ …… ; * … أصغر معدّل خلال الثّلاثي الثّاني … لأنّ … ;
  * « التّلميذ الّذي تحصّل على معدّل محصور بين 15,089 و15,091 خلال الثّلاثيّة الثّالثة هو …… » ; * … أحسن مجموع معدّلات … لأنّ … ;
  * « ترتيب التّلاميذ تفاضليًّا حسب المعدّل السّنوي 1) … 2) … 3) … 4) … لأنّ … ». (Attention au piège 14,9 > 14,89 et 15,6 > 15,16.)
- **أتدرّب** (p.106) :
  - ex. 3 أ- « أضع علامة > أو < بين كلّ عددين عشريّين » : 3 010,010 … 3 009,001 · 9,859 … 12,9 · 99 109,085 … 99 109,9 ·
    2 226,026 … 9 108,89 · 2 600,01 … 2 600,005 · 507,18 … 75,8.
    ب- « أحصر كلّ عدد عشريّ بين عددين صحيحين متتاليين » : 2,5 · 65,37 · 314,8 · 0,1 · 0,99 · 0,889 (forme « …… < x < …… »).
    ج- « أحصر كلّ عدد عشريّ بين عدد عشريّ يأتي قبله وعدد عشريّ يأتي بعده » : 518,01 ، 620,9 ، 380,78 ، 224,04.
    د- « أكتب عددًا عشريًّا محصورًا بين كلّ عددين عشريّين » : 1960,049 و1960,051 · 2000,89 و2000,91 · 3,2 و3,4 · 4,9 و5.
  - ex. 4 أ- « أرتّب كلّ سلسلة … ترتيبًا تصاعديًّا » : (1) 1 015,0101 ، 1000 ، 1 050,0110 ، 1 015,1 ، 1 505,15 ·
    (2) 10 100,012 ، 11 000,201 ، 10 909 ، 10 100,2 ، 9 999,95 · (3) 118,105 ، 119 ، 118,501 ، 118,15 ، 118,510.
    ب- « … ترتيبًا تنازليًّا » : (1) 2 004,9 ، 2 005 ، 2 004,041 ، 2 004,39 ، 2 004,45 · (2) 1 978,26 ، 1 979 ، 1 978,620 ، 1 978,602 ، 1 978,206.
- **أوظّف** (p.107) :
  - ex. 5 : « جدول تفصيليّ لكتل أفراد مجموعة من الأطفال وقاماتهم » (كرّاس ص 18 تمرين 5) :
    زينب 26,70 كغ / 1,29 م · نادر 28,75 / 1,35 · عائشة 34,18 / 1,41 · سلمى 34,8 / 1,34 · وسيم 35,15 / 1,37 · قيس 32,5 / 1,40.
    Phrases : أطول ولد … ; أقصر بنت … ; الولد الّذي له أكبر كتلة … ; الولد الّذي له أصغر كتلة … ; البنت الّتي لها أصغر كتلة … ; البنت الّتي لها أكبر كتلة … (chacune « لأنّ … »).
  - ex. 6 : « جدول تفصيليّ لمعدّل سنويّ لسعر صرف بعض العملات الأجنبيّة بالدّينار التّونسيّ » (كرّاس ص 18 تمرين 6) :
    | | سنة 1999 | سنة 2000 | سنة 2001 |
    |---|---|---|---|
    | الأورو | 1,265 | 1,263 | 1,288 |
    | الدّولار الأمريكي | 1,189 | 1,372 | 1,439 |
    | الجنيه الإسترليني | 1,921 | 2,070 | 2,064 |
    Phrases : بلغ الأورو أدنى سعر له سنة … ; بلغ الدّولار الأمريكي أقصى سعر له سنة … ; بلغ الجنيه الإسترليني أقصى سعر له سنة … ;
    أغلى عملة لسنة 2001 هي «……» ; سعر الجنيه الإسترليني سنة 2001 …… من سعره سنة 2000 لأنّ … ; bulle : « الجنيه عملة أيّ دولة ؟ ».
- **Vocabulaire** : أقارن، أرتّب، ترتيبًا تصاعديًّا / تنازليًّا، أحصر، محصور بين، ترتيب تفاضليّ، علامة > و<.
- **Bornes** : décimaux jusqu'à 5 chiffres entiers (99 109,085 ; 11 000,201) et 4 chiffres décimaux (1 015,0101) ; zéros finaux
  (1 050,0110 ; 118,510) ; encadrement entre entiers consécutifs et entre décimaux ; intercalation. Pas de droite graduée sur ces pages.

### Leçon 39 — أتدرّب على حلّ المسائل · `102511` p.108–109 · فترة 4 · → chapitre `03-comparaison-decimaux` (+ `04-addition-soustraction-decimaux` ; lecture de tableaux : AUCUN chapitre dédié)
- **Problème 1** (p.108–109) : « بحديقة العمّ حمّادي شجيرات فلّ وياسمين، استأذنه أبناؤه في جني كمّيّات من أزهارها وبيعها لتاجر الزّهور بالحيّ » ;
  كتل الزّهور طوال الأسبوع (en hg) :
  | الأيّام | الاثنان | الثّلاثاء | الأربعاء | الخميس | الجمعة | السّبت |
  |---|---|---|---|---|---|---|
  | كتل أزهار الفلّ بالهغ | 4,75 | 5,5 | 4,25 | 4,5 | 5 | 5,25 |
  | كتل أزهار الياسمين بالهغ | 8,25 | 7,5 | 8,75 | 8 | 7,25 | 8,5 |
  « يصنع تاجر الحيّ من هذه الزّهور مشاميم مخصّصًا للواحد من كلّ نوع (فلّ أو ياسمين) معدّل 25 غ ويبيع مشموم الفلّ بـ600 مي ومشموم الياسمين بـ450 مي ويكون مناب أبناء العمّ حمّادي ثلث ثمن البيع الجمليّ. »
  * أنسخ الجدول وأكمل تعميره : « جنى الأطفال أدنى كتلة / أقصى كتلة » — يوم … (فلّ) / يوم … (ياسمين) ;
  * « أبحث بطريقتين مختلفتين عن المبلغ الّذي تحصّل عليه أبناء العمّ حمّادي من بيع الأزهار خلال هذا الأسبوع » ;
  * (p.109) « أنسخ الجدول التّالي وأتمّ تعميره دون إجراء أيّة عمليّة » : تحصّل تاجر الحيّ على أدنى دخل / أقصى دخل — من بيع مشاميم الفلّ / الياسمين ; * « أبيّن لأصدقائي كيف توصّلت إلى ذلك ».
  Notions : comparaison de décimaux, conversion hg→g, division par 25, multiplication, fraction 1/3 d'un montant (ثلث).
- **Problème 2** (p.109) : « جدول لدرجات الحرارة الدّنيا المسجّلة ببعض المحطّات الرّئيسيّة ببلادنا سنة 2001 » :
  طبرقة 5,9 · تالة 1 · سليانة 1,1 · قليبية 5,5 · صفاقس 4,4 · القيروان 3,4 · جربة 8 · قابس 5,3 · تطاوين 5,5 · البرمة 1,2
  (chaque valeur suivie du signe ° avec un trait sous-jacent — tous positifs, aucun signe moins lisible ; voir Constats).
  « في ما يلي مجموعة نفس المحطّات مرتّبة تنازليًّا حسب درجات حرارتها القصوى المسجّلة سنة 2001 (إحصائيّات المعهد الوطني للإحصاء) :
  البرمة ← القيروان ← سليانة ← تطاوين ← صفاقس ← قليبية ← قابس ← جربة ← طبرقة ← تالة » ;
  « وهذه درجات الحرارة القصوى المسجّلة بهذه المحطّات سنة 2001 غير مرتّبة » : 38,5 ، 46,6 ، 37,6 ، 39,4 ، 42,9 ، 47,3 ، 38,6 ، 38,9 ، 45,2 ، 48,7
  (certaines valeurs ont un glyphe surimprimé sur l'image : lecture probable).
  * « أستعرض المحطّات مرتّبة حسب درجات حرارتها الدّنيا من الأكبر إلى الأصغر » ; * « أعمّر الجدول الموجود بكرّاس الرّياضيّات التّمرين عدد 2 ص 18 بكتابة درجات الحرارة القصوى لنفس المحطّات » (associer le classement donné aux valeurs triées).
- **Bornes** : décimaux à 1–2 décimales ; températures toutes positives (pas de nombres négatifs).
- **Renvois** : كرّاس ص 18 تمرين 2.

### Leçon 40 — أتصرّفُ في الأعدادِ العشريّة · `102511` p.110–113 · فترة 4 · → chapitre `02-nombres-decimaux` + `03-comparaison-decimaux`
- Leçon de consolidation (rubrique « **أدعم مكتسباتي** » à la place de أستحضر/أستكشف), puis أوظّف.
- **أدعم مكتسباتي** :
  - ex. 1 : « أقدّم عددًا عشريًّا في كلّ حالة » : أصغر من 1,09 · أكبر من 0,1 · محصورًا بين 4 و5 · محصورًا بين 3,41 و3,42.
  - ex. 2 : « أكتب كلّ قيس بالوحدة المقدّمة » : 5 م و1 صم = …. م · 4 كغ و9 دكغ = …. كغ · 250 ط و14 كغ = …. ق · 3 ل = …. هل · 53 صل = …. دسل · 3,14 هغ = …. دكغ.
  - ex. 3 : « أفكّك كلّ عدد عشريّ إلى مجموع عددين أحدهما أكبر عدد صحيح ممكن » : 4,05 · 318,1 · 0,8 · 100 010,009 · 458 090,35 · 901 030,012.
  - ex. 4 : « أركّب في كلّ مرّة الجزء العشريّ مع الجزء الصّحيح » : 0,5 م + 3 م · 0,02 ل + 555 ل · 0,40 كغ + 18 كغ · 17 ط + 0,3 ط.
  - ex. 5 (p.111) : « أرتّب كلّ سلسلة … ترتيبًا تصاعديًّا » : 19,09 – 29,86 – 29 – 29,899 – 19,009 · 6,8 – 0,008 – 1,78 – 6,09 – 6 · 3,33 – 3,313 – 3 – 13,03 – 3,003.
  - ex. 6 : « أحصر كلّ عدد عشريّ بعددين عشريّين » : 15,05 · 120,8 · 541,1 · 0,08.
- **أوظّف** :
  - ex. 7 (p.111) : « يمسك فلاّح هذا الجدول الأسبوعيّ ويسجّل فيه كمّيّات الحليب الّتي تدرّها بقراته الثّلاث » :
    الاثنان 75 ل و8 دسل · الثّلاثاء 75 ل و9 صل · الأربعاء 74 ل و95 صل · الخميس 76 ل و2 دسل · الجمعة 75 ل · السّبت 77 ل و8 صل · الأحد 75 ل و75 صل.
    * « أحدّد كمّيّة الحليب المنتجة في كلّ يوم باعتماد وحدة الدّكل فقط » ; * (كرّاس ص 18 تمرين 7) اليوم الّذي درّت فيه أكبر / أقلّ كمّيّة … لأنّ ….
  - ex. 8 (p.112) : « جدول لمداخيل بعض صادرات بلادنا بحساب المليون دينار » :
    | المنتوج | 1999 | 2000 | 2001 |
    |---|---|---|---|
    | زيت الزّيتون | 382,7 | 263,9 | 200,3 |
    | تمور | 56,3 | 52,8 | 105,6 |
    | نفط خام | 458,4 | 835,7 | 697,3 |
    | المجموع | 897,4 | 1152,4 | 1003,2 |
    (كرّاس ص 19 تمرين 8) : أكبر مدخول من زيت الزّيتون سنة … ; أصغر مدخول من التّمور سنة … ; أكبر مدخول من النّفط الخام سنة … ;
    المنتوج الّذي سجّل أصغر مدخول سنة 1999 … ; سجّل مجموع الصّادرات أكبر مدخول خلال سنة … ; « سنة 2000 سجّل منتوج النّفط الخام …… مدخول لأنّ … » ;
    * « أعدّ جدولاً يتضمّن مداخيل صادرات التّمور في هذه السّنوات الثّلاث بحساب الدّينار » (×1 000 000 : conversion million de dinars → dinars).
  - ex. 9 (p.112–113) : « جدول تفصيليّ للمساحات المخصّصة لزراعة بعض أنواع الحبوب ببلادنا بحساب الألف هكتار (إحصائيّات 2001) » :
    | نوعيّة الحبوب | 1999 | 2000 | 2001 |
    |---|---|---|---|
    | القمح الصّلب | 850,8 | 857,5 | 705 |
    | القمح اللّيّن | 148,1 | 133,4 | 118,7 |
    | الشّعير | 516,5 | 594,5 | 434,9 |
    أ- جدول « أكبر / أصغر مساحة » × (زرعت قمحًا صلبًا / قمحًا ليّنًا / شعيرًا) : سنة … ; ب- جدول par année 1999/2000/2001 : « أكبر مساحة زرعت / أصغر مساحة زرعت » (type de céréale) ;
    ج- « أحدّد بحساب الهكتار المساحة المزروعة بهذه الأنواع الثّلاثة من الحبوب في سنة 2001 » (somme + conversion milliers d'ha → ha).
- **Bornes** : jusqu'à 6 chiffres entiers (901 030,012) ; données statistiques réelles (INS) ; unités ha (هكتار), « ألف هكتار », « مليون دينار ».
- **Renvois** : كرّاس ص 18 تمرين 7 ; ص 19 تمرين 8.

### Leçon 41 — أجمعُ الأعدادَ العشريّةَ وأطرحُها · `102511` p.114–116 · فترة 4 · → chapitre `04-addition-soustraction-decimaux`
- **Objectif** : technique opératoire (وضع عموديّ) de l'addition et de la soustraction de décimaux ; nombre manquant ; calcul sur mesures.
- **أستحضر** (ex. 1) : « أتمّ تعمير الجدول التّالي » — colonnes : رقم آحاده · رقم أعشاره · رقم عشراته · رقم أجزائه المائويّة · رقم مئاته ; lignes : 175,836 · 63,785.
- **أستكشف** (ex. 2) : schéma linéaire : منزل نادر — منزل أمين — منزل سامي — المدرسة ; flèches : نادر→أمين **1,5 كم** ; سامي→المدرسة **2 كم** ;
  أمين→المدرسة **2,745 كم**. « يسلك الأطفال كلّ يوم الطّريق الممثّلة بالرّسم للوصول إلى المدرسة. »
  * « أبحث عن المسافة الّتي يقطعها نادر كلّ يوم ذهابًا بطريقتين مختلفتين » ; * « أبحث عن المسافة الّتي يقطعها سامي ذهابًا إذا أراد أن يزور صديقه نادرًا في منزله بطريقتين مختلفتين » ;
  * « أستنتج طريقة جمع الأعداد العشريّة وطرحها » (pas d'encadré-règle imprimé).
- **أتدرّب** :
  - ex. 3 : « أنجز عمليّات الجمع التّالية وفقًا للوضع العموديّ » : 408,179 + 374 · 1960,1 + 1960,05 · 0,8 + 0,78 · 13,1 + 18,99 · 8377,07 + 265 · 2005,9 + 401,09 + 85.
  - ex. 4 أ- « أنجز عمليّات الطّرح التّالية وفقا للوضع العموديّ » : 2004,12 − 2004,05 · 2805,009 − 2604,9 · 101 − 99,99 · 9,1 − 8 · 1,001 − 0,998 · 9107,92 − 8098,093 · 401,1 − 389,999.
    ب- « أبحث عن العدد النّاقص في كلّ عبارة عدديّة » : 98,02 − ….. = 79,81 · (3 × …..) − 2,5 = 9,5 · (….. + 17,04) − 3,4 = 29,44 · (18,02 − …..) + 4,09 = 19,61 · 101 − ….. = 1,1 · (1 − …..) + 0,88 = 0,89
    (une multiplication entier × inconnue apparaît : 3 × ….. ; parenthèses).
  - ex. 5 : « أعوّض كلّ نقطة بالرّقم المناسب في العمليّات التّالية » — 4 opérations posées (gauche→droite, « . » = chiffre manquant) :
    (a) .,0.8 + 9,.0. = 9,047 · (b) 18,8 + ..,46 = 29,.6 · (c) 38,010 − ..,... = 18,134 · (d) 107,6. − 9.,.4 = 09,34 (sic « 0 9, 3 4 »).
  - ex. 6 : « أبحث عن العدد المجهول في كلّ كتابة » : 3,08 ق + 9,025 ق = ….. ط · 8,05 ل + ….. دكل = 2 دكل · 3,25 كغ − 2,98 كغ = ….. كغ · 8,9 هل − ….. هل = 5,2 هل.
- **أوظّف** :
  - ex. 7 (p.115) : « لصاحب معصرة زيت خزّان سعته 10 هل صبّ فيه على التّوالي : 45 دكل و3,85 هل من زيت الزّيتون. » * « كم ينقصه بحساب الهكتولتر ليمتلئ ؟ »
  - ex. 8 (p.116) : « هذا جدول يتضمّن سلسلتين من الأعداد المتناسبة طردًا وتباعًا » — سعر الإقامة الكاملة في أحد النّزل السّياحيّة ببلادنا في الموسم الشّتوي بالدّينار / عدد الأفراد :
    7 → …… ; 3 → 75,750 ; 4 → …… ; 5 → 126,250 ; 2 → …… ; 6 → 151,500 ; 8 → …… . * « أكمل فراغات الجدول باستعمال عمليّتي الجمع والطّرح فقط ».
  - ex. 9 : « كتلة برميل مملوء جيرًا 40 كغ. استعمل عامل نصف سعته فأصبحت كتلته الجمليّة 21,25 كغ. – أبحث عن كتلة البرميل فارغًا. »
  - ex. 10 : « هذه معطيات حول قيم صادراتنا بحساب المليون دينار خلال 3 سنوات » : سنة 1991 : « أقلّ ممّا بلغته سنة 2001 بـ2536,8 » ; سنة 2000 : 8004,8 ;
    سنة 2001 : « تفوق قيمة صادرات سنة 2000 بـ1498,9 ». * أبحث عن قيمة صادراتنا خلال هذه السّنوات الثّلاث. (bulle : « أنا أستهلك تونسي »)
- **Vocabulaire** : الوضع العموديّ، عمليّة الجمع / الطّرح، العدد النّاقص، العدد المجهول، عبارة عدديّة.
- **Bornes** : décimaux jusqu'aux millièmes ; nombres jusqu'à 4 chiffres entiers (9107,92 ; 8377,07) ; sommes de 2–3 termes ; soustractions avec
  « trous » de décimales (101 − 99,99 ; 9,1 − 8 ; 401,1 − 389,999) ; conversions d'unités dans les opérations ; proportionnalité exploitée par
  additivité (ex. 8). Pas de multiplication décimale (sauf « 3 × ….. » à trou, résoluble par recherche).

### Leçon 42 — أتدرّب على حلّ المسائل · `102511` p.117 · فترة 4 · → chapitre `04-addition-soustraction-decimaux` (+ `10-proportionnalite-pourcentage`)
- **Problème 1** : « ألاحظ الجدول : قيمة مبادلات التّجارة الخارجيّة بتونس لسنة 2001 » (بالمليون دينار) :
  الثّلاثيّة الأولى (جانفي – فيفري – مارس) : 3418,6 · الثّانية (أفريل – ماي – جوان) : « تفوق قيمة مبادلات الثّلاثي الأوّل بـ352,5 » ·
  الثّالثة (جويلية – أوت – سبتمبر) : « أقلّ من قيمة مبادلات الثّلاثي الثّاني بـ644,5 » · الرّابعة (أكتوبر – نوفمبر – ديسمبر) : « أقلّ من قيمة مبادلات الثّلاثي الأوّل بـ37,5 ».
  * « ما قيمة مبادلات التّجارة الخارجيّة سنة 2001 بحساب المليون دينار ؟ »
- **Problème 2** : « يمثّل الجدول التّالي سلسلتين من الأعداد المتناسبة طردًا » : عدد المعاطف 9 · 6 · 2 · 4 · 5 · 7 · 3 · 8 · المجموع ;
  « معدّل طول القماش المستهلك من نفس النّوع بالم » : seules données 5 → 11,25 et 3 → 6,75 (le reste en blanc).
  « هذه المعاطف خاطتها صاحبة ورشة خياطة في فترات متعاقبة وباعتها بمعدّل 180 د للمعطف الواحد فحقّقت ربحًا جمليًّا قدره 2376 د. –
  قدّرت مصاريف الإنتاج باستثناء ثمن شراء القماش بـ2871 د. » * « أعمّر فراغات الجدول على كرّاس الرّياضيات صفحة 19 التّمرين عدد 2 » ;
  * « أثبت أنّ ثمن الكلفة الجمليّة لهذه المعاطف هو 5544 د » ; * « ما معدّل ثمن شراء المتر الواحد من القماش ؟ »
  Notions : proportionnalité (valeur pour 1 = 2,25 m, implicite), somme, × entier, prix de revient/vente/bénéfice, division d'un entier par un entier (2673 ÷ 99 si on suit le calcul).
- **Renvois** : كرّاس ص 19 تمرين 2.

### Leçon 43 — أتصرّفُ في وحداتِ قيسِ الزّمن : السّاعة – الدّقيقة – الثّانية · `102511` p.118–119 · فترة 4 · → AUCUN (lacune : mesure du temps ; à défaut `08-mesure-grandeurs` s'il est élargi)
- **Objectif** : introduire la seconde (ث) ; relations س ↔ دق ↔ ث (×60 / ÷60) ; conversions de durées complexes en secondes et inversement ; comparer des durées.
- **أستحضر** (ex. 1) : « يبيّن الجدول الموالي نتائج سباق القوارب الشّراعيّة الّذي نظّمته جمعيّة أحبّاء البحر الأبيض المتوسّط من جنوب إيطاليا إلى شمال تونس » :
  الفريق أ : يوم و5 س · ب : 28 س و20 ق (sic : « ق » pour la minute) · ج : 1560 دق · د : 27 س · هـ : يوم ونصف ; ligne الرّتبة vide. * « أسجّل الرّتبة الّتي تحصّل عليها كلّ فريق في هذا السّباق ».
- **أستكشف** (ex. 2) : « نظّمت بلديّة سباقًا في العدو الرّيفي بمناسبة تدشين مركّبها الرّياضيّ الجديد. هذه منصّة التّتويج. » — image : podium
  1ʳᵉ : **14 دق** ; 3ᵉ : **15 دق** ; 2ᵉ : « …. ». * « أقدّر التّوقيت الّذي يمكن أن تكون الفائزة الثّانية قد حقّقته. (أقدّم أكثر من حلّ) » ; * « أعرض محاولتي » ;
  * « أبحث عن العلاقة بين الوحدة الجديدة والدّقيقة والسّاعة ثمّ أعمّر الجدول » — figure : tableau à 3 cases [السّاعة | الدّقيقة | ……] avec, au-dessus,
  des flèches vertes (case→case voisine) et une flèche rouge (السّاعة → case vide) portant chacune une bulle « ….. » (facteurs à écrire),
  et en dessous les flèches inverses (sens case vide → السّاعة) — schéma de conversion ×/÷ 60 et ×/÷ 3600 (aucun nombre imprimé).
- **أتدرّب** :
  - ex. 3 : « أحوّل كلّ مدّة زمنيّة إلى الثّواني » : 1 دق و17 ث · 10 دق و50 ث · 1 س ونصف دق · 7 دق و24 ث · 1 س و10 دق و30 ث · ¼ س و10 ث · نصف س · ⅓ س و20 ث.
  - ex. 4 (p.119) : « أكتب كلّ مدّة زمنيّة على شكل …… س و…… دق و…… ث » : 10000 ث ، 1800 ث ، 5700 ث ، 3624 ث ، 900 ث.
  - ex. 5 : « أرتّب هذه المدد الزّمنيّة من الأطول إلى الأقصر » : 4369 ث ، 73 دق ، 1 س ونصف ، 1 س و15 دق ، 4319 ث ، 1 س و11 دق و40 ث.
  - ex. 6 : « قالت أمل : «لقد دار عقرب الثّواني في ساعتي 21600 دورة في رُبع يوم». أتراها أصابت في قولها ؟ * أتحقّق من ذلك معلّلا إجابتي. »
- **أوظّف** :
  - ex. 7 : « يمثّل الجدول الموالي المسافات الّتي تقطعها طائرة تطير بسرعة الصّوت في مدد زمنيّة محدّدة » (كرّاس ص 19 تمرين 7) :
    المدّة : 1 دق | …… | نصف س | …… | 2 س ونصف | …… ; المسافة : …… | 402 كم | 603 (unité absente à l'image) | 335 م | …… | 1206 كم.
  - ex. 8 : « في تمام السّاعة العاشرة من مساء يوم الأحد شغّل فلاّح مضخّة تضخّ 5 ل من الماء في الثّانية في خزّان سعته 1600 هل. أوقف الفلاّح هذه المضخّة
    في صباح اليوم الموالي في السّاعة السّادسة والنّصف صباحًا. * هل امتلأ الخزّان ؟ أعلّل إجابتي. » (durée à cheval sur minuit).
- **Vocabulaire** : الثّانية (ث)، الدّقيقة (دق)، السّاعة (س)، يوم، رُبع يوم، نصف ساعة، عقرب الثّواني، مدّة زمنيّة.
- **Bornes** : س/دق/ث + يوم ; fractions de l'heure ½ ¼ ⅓ ; jusqu'à 21600 ث ; pas de calendrier (mois/année) ni de lecture d'horloge sur ces pages.

### Leçon 44 — أجمعُ وأطرحُ الأعدادَ الّتي تقيسُ الزّمن · `102511` p.120–123 · فترة 4 · → AUCUN (lacune : mesure du temps)
- **Objectif** : addition / soustraction de nombres complexes (س، دق، ث) avec retenue/conversion ; horaires (instant de départ + durée = instant d'arrivée) ; lecture d'un horaire de train.
- **أستحضر** (ex. 1) : « أحوّل إلى الوحدة المذكورة » : 1 س و10 دق = …… ث · ½ س و5 ث = …… ث · 7200 ث = …… س · 10800 ث = …… دق = …… س.
- **أستكشف** (ex. 2, p.120–121) : « قرّر السّيّد حازم حضور حفل تكريم أحد زملائه الّذي تنظّمه جمعيّة المربّين التّونسيّين يوم الأحد 29 جوان من السّاعة 11 إلى
  السّاعة 13 بتونس العاصمة ثمّ العودة إلى بنزرت في نفس اليوم. » — Document : « الشّركة الوطنيّة للسّكك الحديديّة التّونسيّة — أوقات القطارات من 1 سبتمبر إلى 30 جوان » :
  **بنزرت – ماطر – تونس** (trains 1/20 · 1/14 · 1/8 · 1/4(أ), toutes gares) :
  | المحطّة | 1/20 | 1/14 | 1/8 | 1/4(أ) |
  |---|---|---|---|---|
  | بنزرت | 18:35 | 14:15 | 08:10 | 05:40 |
  | المصيدة | 18:41 | 14:21 | 08:16 | 05:46 |
  | تينجة | 18:54 | 14:34 | 08:30 | 05:59 |
  | ماطر | 19:08 | 14:48 | 08:44 | 06:13 |
  | عين غلال | 19:21 | 15:01 | 08:57 | 06:26 |
  | سيدي عثمان | 19:32 | 15:15 | 09:08 | 06:37 |
  | شوّاط | 19:40 | 15:22 | 09:16 | 06:46 |
  | الجديدة | 19:46 | 15:28 | 09:22 | 06:52 |
  | منّوبة | 20:00 | 15:42 | 09:36 | 07:06 |
  | تونس | 20:14 | 15:56 | 09:50 | 07:20 |
  (أ) « هذا القطار يسير كلّ الأيّام ما عدا الأحد والعطل الرّسميّة ».
  **تونس – ماطر – بنزرت** (trains 1/23 · 1/17(ج) · 1/13(ب) · 1/9 · 1/3(أ)) :
  | المحطّة | 1/23 | 1/17(ج) | 1/13(ب) | 1/9 | 1/3(أ) |
  |---|---|---|---|---|---|
  | تونس | 18:25 | 16:29 | 14:30 | 11:55 | 05:50 |
  | منّوبة | 18:40 | 16:44 | 14:45 | 12:09 | 06:05 |
  | الجديدة | 18:54 | 16:58 | 14:59 | 12:24 | 06:20 |
  | شوّاط | 19:00 | 17:04 | 15:06 | 12:30 | 06:26 |
  | سيدي عثمان | 19:08 | 17:12 | 15:14 | 12:38 | 06:38 |
  | عين غلال | 19:22 | 17:26 | 15:25 | 12:49 | 06:49 |
  | ماطر | 19:34 | 17:38 | 15:37 | 13:01 | 07:02 |
  | تينجة | 19:47 | 17:51 | 15:50 | 13:14 | 07:16 |
  | المصيدة | 20:00 | 18:04 | 16:04 | 13:27 | 07:30 |
  | بنزرت | 20:05 | 18:09 | 16:09 | 13:32 | 07:35 |
  (أ) ما عدا الأحد والعطل الرّسميّة ; (ب) « هذا القطار يسير أيّام الجمعة والسّبت غير عطلة رسميّة » ; (ج) « هذا القطار يسير كلّ الأيّام ما عدا الجمعة والسّبت غير عطلة رسميّة ».
  Questions (p.121) : * أتأمّل جدول سير القطارات وأتعرّف البيانات الّتي يتضمّنها ; * أبحث عن القطار المناسب الّذي سيركبه السّيّد حازم للذّهاب من بنزرت إلى تونس ;
  * أبحث عن زمن سير هذا القطار ; « لو حافظ هذا القطار على نفس زمن السّير أبحث عن ساعة وصوله إلى تونس : * لو انطلق من بنزرت في السّاعة 7 و15 دق ; * … في السّاعة 9 و35 دق » ;
  « عند العودة من تونس يريد السّيّد حازم الوصول إلى بنزرت في السّاعة السّابعة مساء على أقصى تقدير » : * ما هو القطار الّذي سيركبه. أعلّل إجابتي ;
  * أبحث عن مدّة سير هذا القطار ; * « أبحث عن المدّة الّتي سيقضّيها السّيّد حازم بتونس منذ وصوله إلى محطّتها إلى ساعة مغادرتها ».
- **أتدرّب** :
  - ex. 3 : « أنجز العمليّات التّالية » : 9 س و35 دق + 3 س و15 دق · 15 س و36 دق − 4 س و10 دق · 8 س و46 دق و15 ث − 6 س و20 دق و9 ث · 2 س و45 ث + 1 س و20 دق (sans retenue).
  - ex. 4 : « أنجز العمليّات مستعينا بالتّحويل عند الحاجة » : 3 س و15 دق و14 ث + 6 س و10 دق و54 ث · 1 س و45 ث + 2 س و30 ث · 3 س و10 دق − 2 س و35 دق ·
    14 س و15 دق و10 ث − 10 س و30 دق و30 ث · 1 س و20 ث − 35 دق و45 ث (avec retenue / emprunt).
  - ex. 5 (p.122) : « بمناسبة عيد الأضحى قامت الشّركة التّونسيّة للسّكك الحديديّة بسفرات إضافيّة على متن قطاراتها من تونس إلى صفاقس » :
    | ساعة الانطلاق من تونس | مدّة السّفرة | ساعة الوصول إلى صفاقس |
    |---|---|---|
    | السّاعة 6 و15 دق | 3 س و30 دق | …… |
    | …… | 3 س و42 دق | السّاعة 16 و5 دق |
    | السّاعة 18 و50 دق | …… | السّاعة 22 و18 دق |
    « أتمّ البيانات النّاقصة بهذا الجدول ».
- **أوظّف** :
  - ex. 6 : « تنطلق الطّائرة الّتي سيستقلّها سامي من تونس إلى باريس على السّاعة 9 و15 دق صباحا. يتطلّب التّنقّل من منزله إلى المطار ساعة و55 دق وتستغرق إجراءات السّفر ساعتين. * متى يجب عليه أن يغادر منزله ؟ »
  - ex. 7 : « يفتح أحمد يوميًّا دكّان الحلاقة لمدّة 9 س مقسّمة بالتّساوي إلى فترتين تتخلّلهما استراحة بـ1 س و45 دق لتناول طعام الغداء ويغلق دكّانه كلّ مساء في السّاعة السّابعة والنّصف. * أنسخ جدول أوقات العمل … » : صباحًا من …… إلى …… / مساءً من …… إلى …… (moitié de 9 h = 4 h 30 min).
  - ex. 8 (p.123) : « نظّمت جمعيّة أولياء تلاميذ مدرسة المنارة في بداية عطلة الرّبيع حفلا انطلق في السّاعة التّاسعة و25 دق ليلا … تواصل الحفل على مدى فترتين تخلّلتهما فترة استراحة بـ20 دق. دامت الفترة الأولى 2 س و15 دق ودامت الثّانية أقلّ من ذلك بـ20 دق. »
    * أبحث عن ساعة انتهاء الحفل ; * « أبحث عن ساعة ابتداء الحفل لو تقرّر إنهاؤه عند منتصف اللّيل مع المحافظة على نفس البرنامج ».
- **Bornes** : horaires notés « السّاعة 16 و5 دق » dans le texte et « hh:mm » dans le tableau SNCFT ; notation 24 h et « صباحًا / مساءً / ليلاً » ; durées en س/دق/ث ;
  passage de minuit (ex. 8 de la leçon 43) ; pas de multiplication de durées (c'est la leçon 60).

### Leçon 45 — أتدرّب على حلّ المسائل · `102511` p.124 · فترة 4 · → AUCUN (lacune : mesure du temps) + `05-multiplication-decimaux` / `06-division`
- **Problème 1** : « قام السّيّد سليم برحلة لتسليم بضاعة إلى تاجرين بمدينتين «أ» و«ب» وفي نهاية اليوم أعدّ تقريرا عن هذه الرّحلة » :
  ساعة الانطلاق من المصنع ← السّاعة 5 و45 دق صباحا · زمن التّوقّف بكلّ مدينة ← 1 س و15 دق · ساعة الوصول إلى المصنع من جديد ← السّاعة 14 و15 دق ·
  معدّل سرعة التّنقّل ← 80 كم في السّاعة · كمّيّة البنزين المستهلكة في 100 كم ← 10 ل · ثمن اللّتر من البنزين ← 800 مي · مصاريف الغداء ← 7500 مي.
  (image : borne « مدينة بنزرت »). * أبحث عن المسافة الّتي قطعها السّيّد سليم في هذه الرّحلة ; * أبحث عن تكاليف الرّحلة.
  Notions : durée = 14:15 − 5:45 − 2 × 1 h 15 ; distance = vitesse × durée (« معدّل سرعة » : première apparition d'une vitesse moyenne) ; consommation proportionnelle ; prix.
- **Problème 2** : « يشغّل مصنع 70 عاملا و8 فنّيّين و3 مهندسين. ينطلق العمل بالمصنع في السّاعة السّابعة والنّصف صباحا ويتواصل حتّى السّاعة الخامسة والرّبع مساء تتخلّل ذلك استراحة تدوم 1 س و15 دق لتناول الغداء. يعمل المصنع مدّة 24 يوما في الشّهر ويتقاضى كلّ عامل معدّل 1500 مي عن السّاعة الواحدة من العمل الفعليّ بينما ينال الفنّيّ معدّل 2500 مي عن السّاعة الواحدة من العمل الفعليّ أمّا المهندس فحدّد راتبه الشّهريّ بـ1250 د. »
  * ما عدد ساعات العمل الّتي يقوم بها العمّال والفنّيّون في الشّهر ؟ * ما قيمة الرّواتب الجمليّة الّتي يدفعها صاحب المصنع كلّ شهر بالدّينار ؟
  (durée journalière 8 h 30 → nombre décimal d'heures 8,5 ou calcul en minutes).

### Leçon 46 — أوظّفُ مكتسباتي وأقيّمُها · `102511` p.125–126 · فترة 4 · → transversal (`07-fractions`, `04`, `05`, `06`, temps = lacune)
- **Problème 1** : « جنت السّيّدة نور ثمار شجرة سفرجل بحديقتها ووضعتها في صندوق كتلته فارغا 1,750 كغ فصارت كتلته 22,750 كغ. قامت السّيّدة نور بتنظيف السّفرجل ففقد ⅓ كتلته ثمّ أضافت إليه كمّيّة من السّكّر والماء تساوي نصف كتلة السّفرجل المتبقّي وطهت هذا الخليط ففقد 3/7 كتلته. »
  * ما كتلة مربّى السّفرجل الّذي تحصّلت عليه السّيّدة نور ؟ — « وضعت السّيّدة نور المربّى في أوعية سعة الواحد 0,5 كغ وقدّرت الاستهلاك العائليّ اليوميّ من هذه المادّة الغذائيّة بـ0,1 كغ. »
  * ما عدد الأوعية المملوءة بالمربّى الّتي تحصّلت عليها ؟ * ما عدد الأيّام الّتي تكفي فيها هذه الكمّيّة من المربّى ?
  Notions : soustraction décimale, fraction d'une quantité (⅓, ½, 3/7), division d'un nombre (entier) par 0,5 et 0,1 — **avant** la leçon 57 « قسمة قاسمها عدد عشريّ » (résoluble par conversion en g : 12 000 g ÷ 500 g).
- **Problème 2** (p.125–126) : « بمناسبة المهرجان الدّوليّ للتّمور بالجريد نظّمت جمعيّة ثقافيّة لفائدة 56 شخصا رحلة استطلاعيّة وترفيهيّة من تونس العاصمة إلى مدينة توزر. انطلقت الحافلة في السّاعة 6 و15 دق صباحا وبعد ساعة و55 دق من السّير تعطّبت عجلة الحافلة فاستوجب إصلاحها 45 دق ثمّ واصلت الحافلة السّير وفي تمام السّاعة الحادية عشرة صباحا توقّفت للاستراحة نصف ساعة ثمّ انطلقت من جديد فوصلت إلى مدينة توزر في السّاعة الثّانية و30 دق بعد الزّوال بعد أن قطعت مسافة 435 كم بمعلوم كراء يقدّر بـ28 مي للكيلومتر الواحد عن كلّ مشارك وبمعلوم يوميّ إجماليّ قارّ يقدّر بـ68,208 د. دامت الرّحلة 72 ساعة وبلغت فيها مصاريف الإقامة بالنّزل 66 د لكلّ مشارك. »
  * أنتج جدولا أضمّنه أوقات سير الحافلة وأزمنة توقّفها ; * ما المدّة الزّمنيّة الّتي قضّتها الحافلة في السّير أثناء الذّهاب ؟ ; * ما تكاليف كامل الرّحلة للشّخص الواحد بطريقتين مختلفتين ؟
  (ambiguïté de l'énoncé : le forfait journalier 68,208 د est-il global pour le groupe — à diviser par 56 — et la location 28 مي/كم s'applique-t-elle à l'aller seul ou aller-retour : non précisé [?]).
- **Auto-évaluation** : « أنجز المسألة الأولى تدريجيًّا وأقيّم مستوى نجاحي بالجدول عدد 4 على كرّاس الرّياضيات. الصّفحة 20 ».

### Leçon 47 — أتسلّى · `102511` p.127 · فترة 4 · → transversal (`11-geometrie` angle/bissectrice + temps ; logique numérique)
- **Jeu 1** : « تدقّ ساعتي الحائطيّة «الميقاتيّة» في تمام كلّ ساعة. خلال صباح أحد أيّام العطلة دقّت ساعتي فلاحظت أنّ المستقيم الّذي يمرّ من مركز السّاعة والتّدريج الموافق للعددين 4 و10 يحمل منصّف الزّاوية الّتي يكوّنها العقربان فقرّرت المكوث في الفراش للمطالعة إلى غاية السّاعة التّاسعة و25 دق. * ما المدّة الزّمنيّة الّتي قضّيتها في المطالعة وأنا في فراشي ؟ » — figure : cadran 1–12 sans aiguilles (centre marqué en rouge).
  (aiguille des minutes sur 12 à l'heure pile ⇒ heure symétrique de 12 par rapport à la droite 4–10 = 8 h ; durée 1 س و25 دق — réponse non imprimée.) Mobilise منصّف الزّاوية (leçon 31).
- **Jeu 2** : « ضياء مولع باللّعب بالأرقام وتتمثّل إحدى ألعابه في أن يختار عددا من رقمين ثمّ يحسب تباعا : مجموع رقميه. جذاء رقميه. الفرق بين رقميه. ثمّ يجمع النّتائج الثّلاث الّتي تحصّل عليها فيوافق المجموع أحيانا العدد الّذي انطلق منه. لقد تحصّل ضياء على 3 أعداد من بين جميع الأعداد ذات رقمين تستجيب لقانون اللّعبة. * أبحث عن هذه الأعداد الثّلاثة الّتي يتكوّن أحدها من رقمين متساويين. »
  (Vocabulaire : « جذاء » = produit.)

---

**Lot m5 — manuel élève `102511` « كتابي في الرياضيات » (5ème de base), p.128–168 (فترة 5, leçons 48–63 + p.168)**

Lecture : texte décodé (couche texte décodée) + image de CHAQUE page à 100 dpi (titres ▯ lus à l'image,
tous les nombres vérifiés à l'image ; recadrage plus fin quand nécessaire).

### Leçon 48 — أنجز عمليّة ضرب عدد عشري في آخر صحيح · `102511` p.128–130 · فترة 5 · → chapitre `05-multiplication-decimaux`
- **Objectif / مؤشّر** : effectuer la multiplication d'un décimal par un entier (titre : « أنجز عمليّة ضرب عدد عشري في آخر صحيح »).
- **أستحضر** (ex.1) : أ- أحسب : 10 × 975 ; 100 × 8245 ; 1000 × 765. ب- أتمّ العدد النّاقص : 3450 = . × 345 ; 6500 = . × 65 ; 849000 = . × 849. ج- أحسب : 6850 : 10 ; 735000 : 1000 ; 37500 : 100 ; 78500 : 100 (écrit « 10 : 6850 » etc. dans les cases, lecture RTL).
- **أستكشف** (ex.2) : « يُقدِّر أخصّائيّون في تربية الدّجاج أنّ معدّل كتلة الفرخ عند التّفقيس 1 هغ وأنّه يستهلك معدّل 0,150 كغ من العلف يوميّا ولمدّة 6 أسابيع فتزيد كتلته خلالها بمعدّل 0,042 كغ في اليوم الواحد. لمربّي دجاج 795 فرخا ربّاها على الطّريقة المذكورة ثمّ سوّقها حيّة مباشرة بعد انتهاء 6 أسابيع كاملة. » — * ما كتلة العلف المستهلك خلال هذه المدّة ؟ * ما كتلة الدّجاج الحيّ الّذي سوّقه بحساب الكغ ؟ (fait découvrir décimal × entier en contexte : 0,150 × 42 jours × 795 ; 0,042 × 42 + 0,1 kg ; conversion hg→kg). Image : deux poussins.
- **أتدرّب** :
  - ex.3 أ- أحسب : 2 × 24 ; 5 × 105 ; 4 × 206 ; 3 × 115. ب- أستثمر الجذاءات السّابقة لحساب هذه الجذاءات دون إجراء العمليّات وفقا للوضع العموديّ : 2 × 2,4 ; 5 × 1,05 ; 4 × 0,206 ; 3 × 1,15. ج- أشرح لأصدقائي الطّريقة.
  - ex.4 أنجز العمليّات التّالية وفقا للوضع العموديّ : 5 × 25,3 ; 8 × 3,14 ; 19 × 63,970 ; 27 × 683,54 ; 268 × 8,947 ; 98 × 45,03 ; 9 × 49,95.
  - ex.5 أحسب الجذاءات : 0,1 × 8 ; 0,01 × 9 ; 0,001 × 4 | 0,1 × 45 ; 0,01 × 18 ; 0,001 × 29 | 0,1 × 643 ; 0,01 × 918 ; 0,001 × 708. * أصوغ استنتاجا وأعرضه على أصدقائي. (× 0,1 / 0,01 / 0,001 d'un entier)
  - ex.6 « شرت السّيّدة نور 3,75 م من القماش بسعر 12 د المتر الواحد و1,25 م من نوع آخر من القماش بسعر 9 د المتر الواحد. كم دفعت في الجملة ؟ »
  - ex.7 « كتلة 1 ل من الزّيت 0,92 كغ. تحصّل مواطن من عمليّة عصر زيتونه على 85 دكل من الزّيت. » * ما كتلة الزّيت ؟ (conversion dal→l nécessaire)
  - ex.8 « يُستبدل الأورو بـ1,540 د » ; أتمّ تعمير الجدول (أنجز العمل على كرّاس الرّياضيّات التّمرين عدد 8 ص 20) : المبلغ المستبدل بالأورو 1 ; 5 ; 10 ; 9 ; 6 ; 15 ; 45 → المبلغ المتحصّل عليه (à compléter).
- **أوظّف** :
  - ex.9 « لفلاّح 8 بقرات حلوب : - تعطي البقرة الواحدة معدّل 22,75 ل حليبا في اليوم. - يستخرج الفلاّح من الحليب يوميّا 9 كغ من الزّبدة دون أن تتغيّر كمّيّة الحليب. - يبيع اللّتر الواحد من الحليب بـ 520 مي و الكغ الواحد من الزّبدة بـ 3,800 د. » * ما دخل هذا الفلاّح في شهر جانفي بالدّينار ؟ (31 jours implicites, mi → d)
  - ex.10 « لفلاّح قطعة أرض مستطيلة الشّكل قيس طولها بالهم 5 وقيس عرضها بالهم 0,75. قسّمها إلى 4 قطع : قيس مساحة الأولى بالهآ 1,5 ; الثّانية 1,35 ; الثّالثة أصغر من قيس مساحة القطعة الأولى بـ 1 هآ ; بنى على القطعة الرّابعة إسطبلا مستطيل الشّكل قيس طوله بالمتر 27,75 وقيس عرضه بالمتر 13. » * ما قيس مساحة القطعة الرّابعة ؟ * أحدّد قيس المساحة غير المبنيّة في القطعة الرّابعة. (hm × hm = ha ; m² → a/ha)
- **Encadrés / règles** : aucun encadré « ألاحظ وأستنتج » sur ces pages ; la règle est à formuler par l'élève (ex.5 « أصوغ استنتاجا »).
- **Vocabulaire officiel** : الجذاء (pl. الجذاءات), الوضع العموديّ, عدد عشري, عدد صحيح.
- **Bornes** : facteur entier de 1 à 3 chiffres (jusqu'à 268) × décimal jusqu'à 3 chiffres après la virgule (8,947 ; 0,206) ; × 10/100/1000 et × 0,1/0,01/0,001 d'un entier ; contextes : masse (هغ, كغ), contenance (ل, دكل), monnaie (د, مي, أورو), aires agraires (هآ, آر via hm × hm). Pas de décimal × décimal ici.
- **Renvois** : كرّاس ex.8 p.20 (tableau de conversion euro→dinar).

### Leçon 49 — أنجز عمليّة ضرب عدد عشريّ في آخر عشريّ · `102511` p.131–133 · فترة 5 · → chapitre `05-multiplication-decimaux`
- **Objectif / مؤشّر** : effectuer la multiplication d'un décimal par un décimal (CORRECTION de l'ancienne fiche : c'est bien au programme).
- **أستحضر** (ex.1) : أ- أحسب : 2 × 4,5 ; 2 × 3,5 ; 2 × 7,5 ; 5 × 2,4. ب- أستثمر … : 4 × 4,5 ; 6 × 3,5 ; 8 × 7,5 ; 15 × 2,4. ج- أشرح الطّريقة.
- **أستكشف** (ex.2) : « رسمت أمل صورة جميلة على ورقة مستطيلة الشّكل بُعداها بالمتر 0,3 و0,21. لتشجيعها عزمت أمّها نور على إلصاق الصّورة على ورقة مقوّاة ووضعها في إطار. اشترت السّيّدة نور لذلك ورقة مقوّاة مستطيلة الشّكل ممثّلة بالرّسم المجاور. قصّت منها السّيّدة نور جزءا مستطيل الشّكل بُعداه يفوقان من كلّ جهة بُعدَيْ الصّورة بـ 3 صم. » * ما مساحة الجزء المستعمل بالم² ؟ * أحدّد المساحة المتبقّية من الورقة المقوّاة بطريقتين مختلفتين. Figure : rectangle أ ب ج د, ب ج = 0,80 م, ج د = 1,20 م. (décimal × décimal en aire : ex. (0,3+0,06)×(0,21+0,06) — lecture « من كل جهة » ambiguë [?] : +3 cm de chaque côté ⇒ +6 cm ou +3 cm par dimension ; l'énoncé ne tranche pas.)
- **أتدرّب** :
  - ex.3 أ- أحسب : 5 × 5,7 ; 15 × 6,42 ; 12 × 0,225 ; 22 × 0,08. ب- أستثمر … دون إنجاز عمليّات الضّرب وفقا للوضع العموديّ : 0,5 × 5,7 ; 1,5 × 6,42 ; 1,2 × 0,225 ; 2,2 × 0,08. ج- أشرح.
  - ex.4 أنجز العمليّات وفقا للوضع العموديّ : 2,3 × 4,5 ; 3,18 × 2,17 ; 15,013 × 2,3 ; 7,35 × 3,5 ; 3,015 × 4,207 ; 53,409 × 1,05.
  - ex.5 أ- أحسب ذهنيّا : 0,1 × 24,35 ; 0,1 × 1,03 ; 0,1 × 0,04 | 0,01 × 8,24 ; 0,01 × 0,015 ; 0,01 × 3,108 | 0,001 × 3,14 ; 0,001 × 147,358 ; 0,001 × 0,1071. ب- أشرح الطّريقة في كلّ مرّة.
  - ex.6 أحسب ذهنيّا : 100 × 0,1 × 78,5 ; 100 × 0,001 × 31,208 ; 10000 × 0,0001 × 2,5 ; 10 × 0,01 × 12,5 ; 100 × 0,1 × 0,5 ; 4 × 0,001 × 1,25.
  - ex.7 « خاط خيّاط كسوتين. تطلّبت الأولى 3,25 م من القماش ثمن المتر الواحد منه 27,250 د وتطلّبت الكسوة الثّانية 3,4 م من القماش ثمن المتر الواحد منه 24,7 د. » * ما ثمن القماش الّذي تطلّبته الكسوتان ?
- **أوظّف** :
  - ex.8 « لفلاّح أرض مستطيلة الشّكل قيس محيطها بالم 290 وقيس عرضها بالمتر 60,7. بنى عليها صاحبها إسطبلا مربّع الشّكل قيس ضلعه بالمتر 17,5 ثمّ بيتا للحارس قيس مساحته بالم² 33,36 وغرس ما تبقّى من مساحة الأرض أشجارا مثمرة بمعدّل شجرة واحدة في كلّ 20 م². » * ما قيس المساحة الجمليّة ؟ * ما قيس المساحة المغطّاة ؟ * ما يكون عدد الأشجار المغروسة من بين الإمكانيّات التّالية ؟ 236 ; 237 ; 238 ; 239 ; 240 ; 241. * أعلّل إجابتي.
  - ex.9 « خصّص مربّي نَحْل 9 أوعية مملوءة عَسَلاً لبيعها. كتلة الوعاء الواحد مملوءا بالكغ 1,6 وكتلته فارغا بالكغ 0,35. - باع المربّي الكغ الواحد من العسل بـ 16,5 د ودفع ما قبضه تسبقة في شراء ثلاّجة ثمنها 770,625 د على أن يسدّد المبلغ المتبقّي على 9 أقساط شهريّة متساوية. » * أبحث عن كتلة العسل بطريقتين. * أثبت أنّ ثمن بيع العسل بالدّينار 185,625. * ما قيمة القسط الشّهريّ الواحد ؟ (fait intervenir aussi la division 585 : 9)
- **Encadrés / règles** : aucun encadré ; règle à formuler oralement (« أشرح لأصدقائي »).
- **Vocabulaire officiel** : الجذاءات, الوضع العموديّ, ذهنيّا, تسبقة, أقساط شهريّة.
- **Bornes** : décimal × décimal posé jusqu'à 3 chiffres après la virgule pour chaque facteur (3,015 × 4,207 ⇒ 6 décimales au produit) ; × 0,1/0,01/0,001 et × 10000 × 0,0001 en calcul mental ; contextes aire (m², conversion cm→m), prix, masse.
- **Renvois** : aucun renvoi explicite au كرّاس sur ces pages.

> Convention de lecture : dans le manuel, les écritures mathématiques en ligne se lisent de DROITE à GAUCHE
> (ex. « 4 = . . . . + 3,4 » se lit 3,4 + …. = 4 ; « 5,99 − 6,001 » se lit 6,001 − 5,99). Ci-dessous, quand c'est
> utile, l'ordre naturel (lecture RTL) est donné ; la forme imprimée est entre guillemets.

### Leçon 50 — أنجز عمليات الجمع والطّرح والضّرب في مجموعة الأعداد العشريّة · `102511` p.134–135 · فترة 5 · → chapitres `04-addition-soustraction-decimaux` + `05-multiplication-decimaux`
- **Nature** : leçon d'entraînement/consolidation, rubrique unique « أتدرّب وأدعم مكتسباتي » puis « أوظّف » ; pas de أستحضر/أستكشف.
- **Objectif / مؤشّر** : maîtriser les trois opérations (+, −, ×) dans l'ensemble des décimaux, expressions avec priorité et parenthèses.
- **أتدرّب وأدعم مكتسباتي** :
  - ex.1 أبحث عن العدد النّاقص في كلّ كتابة ذهنيّا (أنجز المطلوب على كرّاس المحاولات) : 3,4 + …. = 4 ; 2,85 + …. = 3 ; 1,25 + 0,75 = . | 5 − …. = 4,5 ; 10 − …. = 9,75 ; 1 − 0,75 = . | 3,17 × 10 = …. ; 8,301 × 100 = …. ; …. × 1000 = 1 (imprimé « 1 = 1000 × . . . . »).
  - ex.2 أنجز العمليّات وفقا للوضع العموديّ : 103,25 + 218,95 ; 301,309 + 108 | 6,001 − 5,99 ; 80,901 − 79 ; 20 − 19,9 | 18,73 × 15,95 ; 24,108 × 38,9 ; 50,75 × 9.
  - ex.3 أعوّض كلّ نقطة بالرّقم المناسب (أنجز العمل على كرّاس المحاولات) — opérations posées à trous (lu à 200 dpi) :
    addition « 3 . 7, . 0 3 + 8 5, 7 . . = 3 9 ., 1 9 3 » ; soustraction « 9 ., 1 0 . − 9 0, 9 . 9 = 8, . 1 2 » ;
    multiplication « 3, 1 4 × 6, . 8 » avec produit partiel « 2 5 1 2 », ligne « 1 . . . » et résultat « 1 ., . . . . ».
  - ex.4 أبحث عن الأعداد النّاقصة في العبارات العدديّة (كرّاس المحاولات) : imprimé « ……… = 3,25 + 3 × 2,5 » ; « ……… = 4,25 − 1,5 × 5,82 » ; « 8 = 4 × (. . . . − 3,2) » ; « 10,95 = 2,1 − (5,4 + . . . .) » (lecture RTL : (5,4 + ….) − 2,1 = 10,95 ; 4 × (3,2 − ….) = 8 ; priorités de × sur +/−).
- **أوظّف** :
  - ex.5 « صنع نجّار لأحد حرفائه بابَيْن من نفس نوع الخشب قيس مساحة الأوّل بالم² 1,75 وقيس مساحة الثّاني بالم² 1,8. قدّر النّجّار ثمن بيع المتر المربّع الواحد 58,500 د. » * كم دفع الحريف للنّجّار بطريقتين مختلفتين ؟ (distributivité)
  - ex.6 « لرجل أعمال 4 قطع من الأرض … ضبط الجدول التّالي » : colonnes الشّكل / قيس الطّول بالمتر / قيس العرض بالمتر / قيس الضّلع بالمتر / قيس المحيط بالمتر / قيس المساحة بالمتر المربّع. القطعة (1) مستطيل, طول 56,75, عرض 38,5 ; القطعة (2) مربّع, ضلع 72,25 ; القطعة (3) مستطيل, عرض 69, طول « يزيد عن قيس العرض بـ 18,5 » ; القطعة (4) مستطيل, طول 83,75, عرض « أصغر من قيس الطّول بـ 8,25 ». * أساعده على إتمام تعمير فراغات الجدول (محيط ومساحة ; كرّاس المحاولات).
  - ex.7 « شيّد بنّاء بالآجرّ 4 جدران لغرفة قيس مساحة كلّ منها بالم² 12,25 وترك بابًا مستطيل الشّكل قيس مساحته بالم² 2,20 وشبّاكا مستطيل الشّكل بعداهُ بالم 1,2 و 0,9. » * ما قيس المساحة المبنيّة بالآجرّ في هذه الغرفة ؟
  - ex.8 « يمثّل الجدول التّالي سلسلتين من الأعداد المتناسبة طردا » : عدد السّيّارات المبيعة 9 ; 2 ; 7 ; 5 ; 3 ; 8 ; 4 → ثمن بيع السّيّارات بحساب الألف دينار : …. ; 23,500 ; …. ; …. ; 35,250 ; …. ; …. . « يربح وكيل البيع 1,750 ألف دينار في السّيّارة الواحدة. » * أعمّر فراغات الجدول على كرّاس الرّياضيات الصّفحة 20. التّمرين عدد 8 (sic) * أحدّد ربحه الجمليّ بحساب الألف دينار. Image : voiture rouge.
  - ex.9 « للسّيّدة نور طاولة في شكل مستطيل قيس طولها بالم 1,85 وقيس عرضها أصغر من قيس طولها بـ0,95 م. تريد أن تخيط لها غطاءً يتدلّى من كلّ جهة بـ 0,25 م. » * ما مساحة الغطاء المزمع خياطته للطّاولة ؟
- **Encadrés** : aucun.
- **Vocabulaire officiel** : كرّاس المحاولات, العبارات العدديّة, مجموعة الأعداد العشريّة, المتناسبة طردا.
- **Bornes** : +/− avec jusqu'à 3 décimales et soustractions avec retenue sur partie décimale (20 − 19,9 ; 6,001 − 5,99) ; produits décimal × décimal posés (24,108 × 38,9) ; expressions à 2 opérations avec parenthèses (priorité de ×) ; périmètre/aire rectangle et carré en décimaux ; proportionnalité (tableau).
- **Renvois** : كرّاس الرّياضيات ص 20 « التّمرين عدد 8 » (ex.8, tableau voitures) — même référence que l'ex.8 de la leçon 48 : **pas une coquille** (R-7) — les deux tableaux sont sur la même page du كرّاس (p.23 de sa pagination imprimée, cartouches 48 et 50 ; le manuel numérote les pages du كرّاس avec un décalage de 3, voir §10).

### Leçon 51 — أتدرّب على حلّ المسائل · `102511` p.136–137 · فترة 5 · → chapitres `05-multiplication-decimaux`, `08-mesure-grandeurs` (unités agraires, masses), `04-addition-soustraction-decimaux`
- **Problème 1** (p.136) : « لمواطن 3 قطع من الأرض أقيسة مساحاتها مبيّنة في الجدول » : قيس مساحتها بالهآ — الأولى 3,75 ; الثّانية « أصغر من قيس مساحة الأولى بـ1,25 هآ » ; الثّالثة « مساوٍ لمجموع قيسيْ مساحة القطعتيْن الأولى والثّانية ». Production de céréales (كمّيّة الحبوب المُنتَجة) : الأولى « 56 كيسا في الهكتار الواحد – بكلّ كيس 1,01 ق » ; الثّانية « 36,5 ق في الهكتار الواحد » ; الثّالثة « 250 ق » (total). « باع المواطن منتوجه إلى ديوان الحبوب بمعدّل 34,250 د للقنطار الواحد. بلغت مداخيله في السّنة الفارطة من بيع الصّابة 15 312,237 د. » أ- ما قيس مساحة كلّ من القطعتين الثّانية والثّالثة ؟ ب- ما كتلة الصّابة … بحساب الطّن ؟ ج- هل حسّن المواطن هذه السّنة مداخيله مقارنةً بمداخيل السّنة الفارطة ؟ أعلّل إجابتي. Notions : هآ, ق (قنطار) → طن, décimal × entier/décimal, comparaison de décimaux.
- **Problème 2** (p.137) : « لفلاّح أرض قيس مساحتها بالهآ 3,5 زرَعَها طماطم بمعدّل 60 غ من البذور في الهكتار الواحد. – تُعْطي كلّ 10 غ من البذور المزروعة معدّل 3500 نبتة وتنتج النّبتة الواحدة معدّل 5 كغ من الطّماطم. روّجَ الفلاح جزءًا من الكمّيّة المنتجة من الطّماطم في الأسواق الدّاخليّة وباعَ البقيّة إلى معمل المصبّرات. تَزيد كتلة الطّماطم المبيعة إلى المعمل عن الكمّيّة المروّجة في الأسواق بـ220,5ط. » * أُحدِّدُ كتلة الطّماطم المنتجة (بطريقتين مختلفتين). * أحدّد كتلة الطّماطم المروّجة في الأسواق وكتلة الطّماطم المبيعة إلى المعمل بطريقتين مختلفتين. Notions : × décimal, conversions g/kg/t, problème « somme et différence ». Image : camion de tomates.

### Leçon 52 — أقْسِمُ عَدَدًا عشريًا على عدد صحيحٍ طَبيعيّ · `102511` p.138–140 · فترة 5 · → chapitre `06-division`
- **Objectif / مؤشّر** : diviser un décimal par un entier naturel (quotient décimal).
- **أستحضر** (ex.1) : « أُحَدِّدُ في كلّ مرّة الخارج المُناسب لعمليّة القسمة من بين المقترحات المقدّمة وأُعلّلُ إجابتي بأكثر من طريقة » : 24,8 : 4 → {62 ; 6 ; 6,2} ; 9,6 : 3 → {32 ; 3,2 ; 3} ; 0,4 : 2 → {2 ; 0 ; 0,2} (imprimé « = 4 : 24,8 » etc.).
- **أستكشف** (ex.2) : « ضبطتْ السّيّدة نور استهلاك مِدْفَأتِهَا من الوقودِ خلالَ أحد فصول الشّتاء » ; tableau 1 : عَدَد الأيّام التّي وقع خلالها استعمال المدفأة 58 ; معدّل عدد ساعات استعمال المدفأة في اليوم 3 ; كمّيّة النّفط المستهلكة في الجملة باللّتر 217,50. « فَبَدَا لها أنّ استهلاك المدفأة يفوق المستوى العاديّ فتعهّدتها بالصّيانة والتّنظيف وراقبت استهلاكها خلال الشّتاء الموالي » ; tableau 2 : 74 jours ; 4 h/jour ; 207,2 l. * مَا مُعَدّلُ استهلاك المدفأة في اليوم الواحد في كلّ موسم ؟ * ما معدّل استهلاك المدفأة في السّاعة الواحدة في كلّ موسم ؟ * هل أثمرت عمليّة الصّيانة ؟ أُعَلِّلُ إجابتي. (217,50 : 58 = 3,75 ; 3,75 : 3 = 1,25 ; 207,2 : 74 = 2,8 ; 2,8 : 4 = 0,7). Image : femme et poêle.
- **أتدرّب** :
  - ex.3 أنْجزُ العمليّات وفقًا للوضع العموديّ : 20,72 : 4 ; 1,014 : 6 ; 32,16 : 24 ; 1,26 : 42 ; 239,2 : 104 ; 805,5 : 225 (imprimé « 4 : 20,72 » …).
  - ex.4 أ- أحْسِبُ الْخارج ذِهنيًّا : 3,14 : 10 ; 110,5 : 100 ; 3071,25 : 1000 ; 0,1 : 10 ; 0,1 : 100 ; 0,1 : 1000. ب- أصُوغُ استنتاجًا وأعْرِضُهُ على أصْدِقَائي.
  - ex.5 « تَعُدّ عائلة العمّ مسك 5 أفراد. بمُناسَبة شهر رمضان أعطى لأحد المُحتاجين مَبْلَغ 3,750د بعنوان زكاة الفطر. » * بِكَمْ قَدّرَ مفتي الجمهوريّة زكَاةَ الفِطْرِ لِلْفَرْدِ الوَاحد في تلك السّنة بحساب الدّينار ؟
  - ex.6 « في الثّلاثيّة الأولى من سنة 2001 بَلَغَ حَجم مُبَادَلات التّجارة الخارجيّة لبلادنَا في مُسْتَوَى التّوريد 3 318,6 مليون دينار أمّا في الثّلاثيّة الثّانية من نفس السّنة فَقُدِّر بـ 3 761,1 مليون دينار. » – مَا مُعَدَّل قيمة المبادلات التّجاريّة للشّهر الواحد من كلّ ثلاثيّة بحساب المليون دينار ? (: 3)
- **أوظّف** :
  - ex.7 « لفلاّح 70 شجرة زيتون تَحَصّل مِنْهَا في 3 سنوات متتالية عَلَى كمّياتٍ من الزّيت » ; tableau : كمّيّة الزّيت المنتجة بالدّكل — السّنة (1) 122,5 ; (2) 115,5 ; (3) 129,5 ; ثمن بيع الدّكل الواحد بالدّينار — 32,200 ; 35,500 ; 27,400 ; colonnes à remplir : معدّل كمّيّة الزّيت المتحصّل عليها من شجرة واحدة بالدّكل ; ثمن بيع كمّيّة الزّيت المتحصّل عليها. * أتمُّ تعمير الْجدول (على كرّاس الرّياضيات التّمرين عدد 7 ص 21) * ما مُعَدّلُ إنتاجِهِ السّنوي من الزّيت ؟ * مَا مُعَدّلُ ثمن بيع الدّيكا لتر الواحد ؟ * ما معدّل دَخْلِهِ السّنويّ من صابة الزّيتون ؟
  - ex.8 « للسّيدة نور قطعة قماش مربّعة الشّكل قيس ضلعها بالدّسم 9,8 طرّزتها «بالعقيق» حسب ما يُبَيّنه الرّسم لتَجْعل منها غطاءً لِطَاوِلَة صغيرة. – استهلك الدّسم² الواحد من كلّ جزء مُطرّز 5 غ من العقيق. تملكُ السّيدة نور الكمّيّات التّالية : ذهبيّ اللّون 1,75 هغ ; أزرق اللّون 18 دكغ ; فضّيّ اللّون 13,5 دكغ ; أخضر اللّون 160 غ. » * هل تكفيها الكمّيّات المتبقّية لإعداد غطاء له نفس مواصفات الأوّل ؟ أُعَلِّلُ إجابتي. * أقْتَرِحُ علَيْها حلاًّ لتَتَمَكَّنَ مِنْ إنجاز هذا العمل. Figure : carré de 9,8 dm, carré central de 6 dm de côté, 4 trapèzes brodés : haut et bas « عقيق ذهبي اللّون », gauche « عقيق أخضر اللّون », droite « عقيق أزرق اللّون » (le فضّي n'apparaît pas dans la figure). Aire du trapèze non enseignée : se calcule par (9,8² − 6²) : 4 = 14,51 dm² par partie.
- **Encadrés** : aucun ; règle (: 10/100/1000) à formuler par l'élève (ex.4 ب).
- **Vocabulaire officiel** : الخارج, القسمة, الوضع العموديّ, معدّل, ثلاثيّة, الدّيكالتر (دكل), هغ, دكغ.
- **Bornes** : dividende décimal (1 à 3 décimales), diviseur entier de 1 à 3 chiffres (jusqu'à 225) ; quotients exacts dans les exemples ; : 10/100/1000 mentalement ; notion de moyenne (معدّل) utilisée comme application de la division.
- **Renvois** : كرّاس ex.7 p.21.

### Leçon 53 — أرسم كلاًّ من المستطيل والمربّع استنادا إلى القطرين ومحاور التّناظر · `102511` p.141–144 · فترة 5 · → chapitres `11-geometrie` + `12-symetrie`
- **Objectif / مؤشّر** : construire rectangle et carré à partir des diagonales et des axes de symétrie ; propriétés des diagonales.
- **أستحضر** (ex.1) : « رسمت أمل مستطيلات ومربّعات على الشّبكة وقالت : «المحور (س) محور تناظر لكلّ منها». » * أتأكّد من صحّة قول أمل وأعلّل إجابتي. Figure (quadrillage, vérifiée à 200 dpi) : axe horizontal (س) rose ; 5 figures numérotées : 1 carré (4 × 4 carreaux) coupé par l'axe à mi-hauteur ; 2 carré posé sur la pointe, une diagonale sur l'axe ; 3 rectangle (6 × 4 carreaux) coupé par l'axe à mi-hauteur ; 4 rectangle oblique dont une DIAGONALE est sur l'axe ; 5 rectangle vertical (3 × 6 carreaux) coupé à mi-hauteur. ⇒ l'axe est axe de symétrie pour 1, 2, 3, 5 mais PAS pour 4 (la diagonale d'un rectangle non carré n'est pas axe de symétrie) : Amel a tort pour la figure 4.
- **أستكشف** (ex.2) : « بمناسبة حفل عائليّ كلّفت السّيّدة نور ابنتها أمل بطيّ مناديل ورقيّة من صنفين (مثلما يبيّنه الرّسم) بحيث ينطبق جزءا كلّ منديل على بعضهما تماما. » Figure : الصّنف الأوّل = rectangle ; الصّنف الثّاني = carré. أ- ما شكل المنديل من كلّ صنف ؟ ب- أرسم جميع خطوط الطّيّ الممكنة لكلّ صنف. ج- هل يمكن لأمل أن تعتمد نفس الطّريقة في طيّ جميع المناديل. د- ماذا تمثّل خطوط الطّيّ في هذه المناديل ؟ هـ- أصوغ استنتاجا وأعرضه على أصدقائي. (découverte : rectangle 2 axes, carré 4 axes dont les diagonales)
- **أتدرّب** :
  - ex.3 « ألاحظ الرّسم المناسب في كلّ مرّة وأجيب بكتابة (نعم أو لا) في الخانة الموافقة (أنجز العمل على كرّاس الرّياضيّات التّمرين عدد 3 ص 21) » ; tableau : الشّكل (مستطيل avec diagonales et médianes tracées ; مربّع idem) × خاصّيّات القطرين [متقايسان | متقاطعان في منتصفيْهما | متعامدان] + محاور التّناظر [عددها 2 | عددها 4].
  - ex.4 أجيب بـ (خطأ أو صواب) : * قطرا المستطيل محورا تناظر فيه. * قطرا المربّع محورا تناظر فيه. * للمستطيل 4 محاور تناظر. * للمربّع 4 محاور تناظر. * قطرا المستطيل متعامدان. * قطرا المربّع متعامدان.
  - ex.5 « أرسم مستقيمين (ط) و(ن) متعامدين في النّقطة «و». أحدّد 4 نقاط أ، ب، ج، د تنتمي إلى (ط) و(ن) حيث وأ = وب = وج = ود » * أحدّد نوع الرّباعي الّذي تحصّلت عليه ؟ أعلّل إجابتي.
  - ex.6 « أرسم مستقيمين متعامدين في نقطة «م» ثمّ أعيّن على أحدهما قطعة مستقيم [أب] حيث أب = 5 صم والنّقطة «م» منتصفها. أعيّن على المستقيم الثّاني قطعة مستقيم [ج د] حيث ج د = 3 صم والنّقطة «م» منتصفها. أرسم المستطيل كـ ل ن ط حيث يكون المستقيمان (أب) و(ج د) محوريْ تناظر فيه وكلٌّ من النّقاط أ، ب، ج، د تنتمي إلى ضلع من أضلاعه. » * أبيّن لأصدقائي طريقة الرّسم.
  - ex.7 « أرسم قطعة مستقيم [ص ق]. أواصل رسم المربّع س ص ع ق. » * أعرض طريقة الإنجاز (ص et ق sont des sommets opposés ⇒ [ص ق] diagonale).
  - ex.8 « أرسم قطعة مستقيم [ن ط] ; أرسم المربّع أ ب ج د حيث يكون المستقيم الحامل لـ[ن ط] محور تناظر له. »
  - ex.9 « أرسم قطعة مستقيم [أج] ; أتمّ رسم المستطيل أ ب ج د. » * هل توجد أكثر من إمكانيّة لذلك ؟
  - ex.10 « يتقاطع قطرا مستطيل في نقطة «م» مكوّنين زاوية قيس فتحتها بالدّرجة 70. » * أرسم هذا المستطيل الّذي قيس قطره بالصّم 7.
  - ex.11 « أرسم زاوية [م س، م ص] ; أعيّن على ضلعيها نقطتين حيث م أ = م ب ; أتمّ رسم المستطيل أ ب ج د. »
  - ex.12 « أتأمّل الرّسم ; أغيّر فقط فتحة الزّاوية [و أ ، ود] وفق ما يبيّنه الجدول وأكمّل بقيّة البيانات. (أنجز المطلوب على كرّاس المحاولات وأعمّر البيانات على الجدول بكرّاس الرّياضيّات الصّفحة 22 التّمرين عدد 12). » Figure : rectangle أ ب ج د allongé, diagonales se coupant en و, angle 30° marqué entre و أ et و د. Tableau : قيس الزّاوية [م أ، م د] 30° ; 60° ; 85° ; 90° → قيس الطّول بالصّم / قيس العرض بالصّم / نوع الشّكل المتحصّل عليه (à 90° : carré). ⚠ incohérence de lettre : figure « و », tableau « م ».
- **أوظّف** :
  - ex.13 « فضاء الموارد (قاعة الإعلاميّة) بمدرسة المنارة مستطيل الشّكل قيس بعديه بالم 10 و6. بلّطه بنّاء بجليز أبيض يتوسّطه مربّع رخاميّ قيس قطره بالم 2 وتحيط به دائرة لها نفس مركز المربّع و قطرها مقايس لقطره. » * أرسم تصميما لهذا الفضاء معتبرا كلّ 1 م في الواقع 1,5 صم. (échelle)
  - ex.14 « تريد البلديّة إقامة نافورة في ساحة مستطيلة الشّكل بمدخل المدينة. أعدّ لها المهندس تصميما وفقا للمراحل التّالية : أ- رسم مستطيلا أ ب ج د بعداه بالصّم 8 و4 والمستقيمان (س ص) و(ع ل) محورا تناظر فيه يتقاطعان في النّقطة "م". ب- رسم داخله مربّعين متقايسين قيس قطر كلّ منهما بالصّم 3 ومركزهما النّقطة «م» حيث : – قطرا المربّع الأوّل محمولان على المستقيمين (س ص) و(ع ل). – أحد قطري المربّع الثّاني محمول على منصّف الزّاوية [م س ، م ع]. ج- رسم دائرة مركزها «م» وقيس شعاعها بالم 2. » * أنجز التّصميم. ⚠ « بالم 2 » probablement coquille pour « بالصّم 2 » (un rayon de 2 m n'entre pas dans un plan de 8 × 4 cm) [?]. Image : fontaine.
- **Encadrés** : aucun encadré « ألاحظ وأستنتج » ; conclusions à formuler par l'élève (ex.2 هـ).
- **Vocabulaire officiel** : محور تناظر (محاور التّناظر), القطران/قطرا, متقايسان, متقاطعان في منتصفيْهما, متعامدان, خطوط الطّيّ, المستقيم الحامل, منصّف الزّاوية, رباعي, تصميم, الشّبكة.
- **Bornes** : rectangle (2 axes = médiatrices des côtés ; diagonales isométriques se coupant en leur milieu) et carré (4 axes dont les 2 diagonales ; diagonales perpendiculaires) ; constructions à la règle/équerre/rapporteur (angle 70°, 30°…) ; échelle simple ; réutilise bissectrice (leçon 31) et cercle.
- **Renvois** : كرّاس ex.3 p.21 ; ex.12 p.22.

### Leçon 54 — أتدرّب على حلّ المسائل · `102511` p.145–146 · فترة 5 · → chapitres `07-fractions`, `08-mesure-grandeurs`, `11-geometrie`, `12-symetrie`, `05-multiplication-decimaux`
- **Problème 1** (p.145) : « هيّأت وكالة عقاريّة أرضًا تمسح 4,77 هآ وفق الجدول التّالي » : قطع الأرض حسب الوظيفة / المساحة بالهكتار — أرض مخصّصة لبناء مساكن منفردة : 3/9 المساحة الجمليّة للأرض ; أرض لإقامة مصالح إداريّة واجتماعيّة : 1/9 ; أرض مخصّصة للطّرقات والمناطق الخضراء : ما تبقّى من مساحة الأرض الجمليّة ; أرض لإقامة عمارات وحيّ تجاريّ : 4/9. « قُدّرت كلفة المتر المربّع الواحد مهيّئًا بـ 40 دينارا. سلّمت الوكالة العقاريّة للمصالح المختصّة الأرض المُخصّصة لإقامة مصالح إداريّة واجتماعيّة مَجّانًا. » * أحدّد قيس المساحة المخصّصة للطّرقات والمناطق الخضراء. * مَا هو العدد الكسري الّذي يمثّل هذه المساحة بالنّسبة إلى المساحة الجمليّة من بين : 1/3 ، 1/4 ، 1/5 ، 1/6 ، 1/7 ، 1/8 ، 1/9 ؟ * أقدّم أكثر من طريقة للحلّ. Notions : fraction d'une quantité (فترة 3 : الأعداد الكسريّة), هآ → م², décimaux. (Pas de question explicite sur le coût malgré la donnée 40 د/م² et la cession gratuite.)
- **Problème 2** (p.145–146) : « في إطار إعداد تصميم منزل، رسم بنّاء مستطيلا قيس بعديه بالصّم 3 و2 ورسم محوري تناظره ثمّ رسم مستطيلا ثانيا قيس بعديه بالصّم 11 و10 بحيْث يكون للمستطيليْن نفس المركز. عيّن البنّاء رؤوس المستطيل الأوّل ورؤوس المستطيل الثّاني ونقاط تقاطع المستقيمات الحاملة لأضلاع المستطيل الأوّل مع أضلاع المستطيل الثّاني معتبرا إيّاها مواقع إقامة الرّكائز الّتي سيقام عليها سقف المنزل. يتطلّب بناء الرّكيزة الواحدة : – 32,500 د أُجْرة اليد العاملة – 9 وحدات من الخليط الإسْمنتيّ بحساب 7,200 د الوحدة. – كمّيّة من الحديد تقدّر بـ 12,500 د. تمثّل كلفة بناء الرّكائز 1/3 إقامة قاعدة المنزل. » * أعيد الرّسم مع إبراز مواقع إقامة الرّكائز. * أحْسُبُ الأبعاد الحقيقيّة للمستطيلين معتبرا كلّ 1 صم على التّصميم يمثّل في الواقع 1,2م. * أحْسُبُ الكلفة الجمليّة للرّكائز. * أحْسُبُ الكلفة الجمليّة لقاعدة المنزل وركائزه. Notions : axes de symétrie du rectangle, échelle, décimal × entier, fraction (le tout à partir de 1/3). Image p.146 : bouquet de fleurs (décor).

### Leçon 55 — أوظّفُ مكتسباتي وأُقيّمُهَا · `102511` p.147–148 · فترة 5 · → chapitres `09-perimetre-aire`, `05-multiplication-decimaux`, `08-mesure-grandeurs`, `07-fractions`
- **Problème 1** (p.147) : « اقْتَنَتْ السّيِّدة نور لفيفَة قماش مستطيلة الشّكل طولها 3,2 م وعرضها 1,8 م قَصْدَ إعدادِ غطاء طاولة بُعداه بالم : 2,4 و 1,8، و12 منديلا في شكل مستطيل بُعداه بالصّم 40 و30. بعد القصّ استَوْجَبَت عمليّة خياطة كل من الغطاء والْمناديل طيّ القماش 1,5 صم من كلّ جِهَة. » * أرْسُمُ تصميمًا لقطعة القماش وأحدّد غِطاء الطّاولة والمناديل عليها مُعْتَبرًا كلّ 20 صم في الواقع 1 صم على الرّسم. * أحْسُبُ قيس مساحة كلٍّ من الغطاء والْمنديل الواحد قبل الخياطة وبعدها. * أُحَدِّدُ الْمساحة الّتي نقصت من القماش بَعْدَ الخِيَاطة بالنّسبة إلى : ▪ غطاء الطّاولة ▪ الْمنديل الواحد ▪ كامل اللّفيفة. (pavage : 2,4 × 1,8 + 12 × 0,4 × 0,3 = 3,2 × 1,8, chute nulle)
- **Problème 2** (p.147–148) : « يخرج مركب لصيد السّمك مرّتين كلّ شهر. في ما يلي جدول تفصيليّ في إنتاجه خلال شهر أفريل » : عدد الصّناديق المملوءة — «سردينة» الفترة الأولى 140, الثّانية 118 ; «شُورُو» 160, 98 ; «وَرْقَة» 60, 75. « – معدّل الكتلة الصّافية للسّمك في الصّندوق الواحد بالكغ 18. – معدّل أسعار بيع الكغ الواحد بالدّينار في سوق الجملة » : سردينة 0,800 ; شورو 2,200 ; ورقة 5,600. « يعمل على المركب 15 عاملا يُقدّر نصيبهم من عائدات السّمك بثلث المداخيل الجمليّة. » * ما الكتلة الجمليّة لكلّ نوع خلال الفترتين ؟ * ما ثمن بيع كلّ نوع خلال الفترتين ؟ * ما نصيب كلّ عامل من المداخيل ؟ « يسدّد صاحب مركب الصّيد البحريّ كلّ شهر : ▪ مصاريف التّغذية المقدّرة بـ 814,5 د ▪ القرض الّذي اقتناه من البنك لشراء المركب والمقدّر بـ 15500 د » * ما الدّخل الشّهري الصّافي لصاحب المركب ? Image : pêcheur.
- **Auto-évaluation** : « أُنْجِزُ المَسْأَلة عدد 1 تَدْرِيجيًّا وأُقَيِّمُ مستوى نجاحي بالجدول عدد 5 على كرّاس الرّياضيّات الصّفحة 22. »
- ⚠ Constat : le problème 2 donne un résultat non entier pour le 1/3 et la division par 15 ; et « 15500 د » de crédit mensuel semble énorme face aux recettes (≈ 18 × [(258×0,8)+(258×2,2)+(135×5,6)] = 18 × 1530 = 27 540 d) — cohérent, résultat positif (27 540 − 9 180 − 814,5 − 15 500 = 2 045,5 d). Calcul indicatif, non donné par la source.

### Leçon 56 — أقسم عددًا صحيحا طبيعيّا على عدد آخر صحيح طبيعيّ (يكونُ الْخارج عددًا عشريًّا) · `102511` p.149–151 · فترة 5 · → chapitres `06-division` (+ `07-fractions` pour fraction → décimal)
- **Objectif / مؤشّر** : diviser un entier naturel par un entier naturel avec quotient décimal (prolonger la division au-delà de la virgule) ; écriture décimale d'une fraction.
- **أستحضر** (ex.1) : أ- أضع العلامة > أو < أو = بين كلّ عددين : 11,01 .. 11,1 ; 13,7 .. 13,70 ; 15 . 15,000 (imprimé « 11,1 .. 11,01 » …). ب- أتمّ الكتابات : 12 = 12,. . . ; 72 = 72,. . . ; 205 = 205,. . . (zéros après la virgule).
- **أستكشف** (ex.2) : « شرى تاجر أسماك كمّيّة من السّمك وكوّن منها «أشكاكا» صغيرة باعها لحرفائه » ; tableau : نوع السّمك / الكتلة الجمليّة للسّمك بالكغ / عدد الأشكاك — «المرجان» 31 / 10 ; «القرّاض» 21 / 6 ; «الورقة» 22 / 8 ; «القاروص» 51 / 25. * أحدّد معدّل كتلة «الشّكّ» الواحد لكلّ نوع من الأسماك. (3,1 ; 3,5 ; 2,75 ; 2,04). Image : chapelet de poissons (شكّ).
- **أتدرّب** :
  - ex.3 أ- أنجز عمليّات القسمة وفقا للوضع العموديّ : 44 : 8 ; 4 : 5 ; 45 : 12 ; 101 : 4 ; 434 : 124 ; 611 : 26 (imprimé « 8 : 44 », « 5 : 4 »… lecture RTL ; tous à quotient décimal exact). ب- أحدّد خارج عمليّات القسمة دون الالتجاء إلى الوضع العموديّ : 2 : 10 ; 1 : 100 ; 24 : 1000 ; 3145 : 100 ; 5 : 10 000 ; 7 : 20 ; 3 : 6 ; 4 : 25 ; 6 : 150 (imprimé « 10 : 2 », « 100 : 1 », « 1000 : 24 », « 100 : 3145 », « 10 000 : 5 », « 20 : 7 », « 6 : 3 », « 25 : 4 », « 150 : 6 »).
  - ex.4 أحوّل كلّ كتابة كسريّة إلى عدد عشريّ دون إجراء العمليّة : 3/10 ; 4/100 ; 32/1000 ; 51701/10000 ; 314/100.
  - ex.5 أ- أنسخ على كرّاس المحاولات مجموعتيْ الأعداد : ensemble des fractions {1/2 ; 3/5 ; 3/4 ; 1/5 ; 1/4} et ensemble des décimaux {0,75 ; 0,25 ; 0,4 ; 0,5 ; 0,6 ; 0,2}. ب- أربط بسهم كلّ كتابة كسريّة بالعدد العشريّ الموافق لها. ج- أُبيّن لأصدقائي كيف توصّلتُ إلى ذلك. (0,4 sans fraction correspondante : distracteur)
  - ex.6 « يَتَدَفّقُ مَاء نَبْع بمُعَدّل 9 ل في الدّقيقة الْواحدة. » * أبحث عن مَعدّل تدفُّقِه بحساب اللّتر في الثّانية الْواحدة ? (9 : 60)
- **أوظّف** :
  - ex.7 « لِمُواطن قطعة أرض مستطيلة الشّكل قيس مساحتها بالْم² 405 وقيس عرضها بالم 18. أحاطها بجدار وترك مدخليْن عرض الأوّل بالْم 1,5 وعرض الثّاني بالْم 2,75. بلغت تَكاليف الْمتر الطّوليّ الْوَاحدِ لهذا الجدار: 24,500 د. » * ما تكاليف الْجدَار بالدّينار ؟ (405 : 18 = 22,5)
  - ex.8 « نظّمَت الْجمعيّة الرّياضيّة بمدرسة المنارة مُقَابَلَةً في كُرَةِ الْيد بالْملعب الْبَلَديّ تابعها 420 متفرّجًا من الأولياء الْمُشَجِّعين بحساب 0,750 د لِلْمتفرّج الواحد. أنفقت الجمعيّة : – 1/20 من الْمداخيل لِتَغْطِيَة مصاريف تنظيم الْمقابلة – 1/3 الْمداخيل لشراء أزياء رياضيّة – 1/4 الْمداخيل لشراء تجهيزات رياضيّة للمدرسة » * أثبت أنّ الْمبلغ الّذي وقع صرفه من الْمداخيل مساوٍ لـ199,500 د. « – خُصِّصَ المبلغ المتبقّي لشراء مجموعة من قصص المطالعة ومجموعة من الأقراص المضغوطة لنادِي الإعلاميّة. – يَزِيدُ ثمن القصص عن ثمن الأقراص بـ14,800 د. » * أُحَدِّدُ ثمن شرَاء كلّ من كتب المطالعة والأقراص المضغوطة بطريقتين مختلفتين. (somme et différence ; fractions d'une quantité)
- **Encadrés** : aucun.
- **Vocabulaire officiel** : الخارج عدد عشريّ, الوضع العموديّ, كتابة كسريّة, عدد عشريّ, معدّل, تدفّق, المتر الطّوليّ.
- **Bornes** : dividende et diviseur entiers (diviseur jusqu'à 3 chiffres : 124) ; quotients décimaux EXACTS dans tous les exemples (2 décimales max : 3,75 ; 25,25 ; 0,35 ; 0,16) — sauf ex.6 (9 : 60 = 0,15 exact) ; aucun quotient décimal périodique / approché n'est demandé ; fractions décimales (dénominateurs 10…10000) → écriture décimale ; fractions usuelles (1/2, 1/4, 3/4, 1/5, 3/5).

### Leçon 57 — أنجز عمليّة قسمة قاسمها عدد عشريّ · `102511` p.152–153 · فترة 5 · → chapitre `06-division`
- **Objectif / مؤشّر** : effectuer une division dont le diviseur est décimal (CORRECTION de l'ancienne fiche : au programme), par conservation du quotient (multiplier dividende et diviseur par 10, 100, 1000).
- **أستحضر** (ex.1) : أ- أعوّضُ كلّ نقطة بالعدد المُناسب (forme imprimée) : « 2 : . = 4 : 28 » ; « 10 : . = 5 : 100 » ; « . : 16 = 12 : 1,6 » ; « 700 : 2100 = . : 21 » ; « . : 307 = 5 : 3,07 ». Lecture RTL : 28 : 4 = . : 2 ; 100 : 5 = . : 10 ; 1,6 : 12 = 16 : . (ou 12 : 1,6 = . : 16 selon le sens) ; 21 : . = 2100 : 700 ; 3,07 : 5 = 307 : . — dans tous les cas : propriété de conservation du quotient (dividende et diviseur multipliés/divisés par le même nombre). ب- أقدّم الطّريقة الّتي اُعتمدتها في كلّ مرّة.
- **أستكشف** (ex.2) : « في ما يلي جدول تفصيلي لمجموع أعداد تحصّل عليها تلميذ في إحدى المدارس الإعداديّة في أربع موادّ هامّة » ; tableau : المادّة / مجموع الأعداد المتحصّل عليها في الفروض التّأليفيّة والعاديّة والشّفوي / مجموع ضوارب الفروض — رياضيّات 72,8 / 4 ; عربيّة 88 / 5,5 ; فرنسيّة 34,375 / 2,5 ; أنقليزيّة 63 / 3,5. * أحدّدُ مُعدّل هذا التّلميذ في كُلِّ مَادّة. * أُقَارِنُ مَا تَوَصّلْتُ إلَيْهِ بِمَا تَوَصّلَ إلَيْهِ أصدقائي في الفريق. * أَتَحَاوَرُ مَعَ أصدقائي … بخصوص الطّريقة المعتمدة. * أستنْتِجُ طريقة إنجاز عمليّة قسمة قاسمها عَدَدٌ عَشْرِيٌّ. (18,2 ; 16 ; 13,75 ; 18 — moyenne pondérée par coefficients décimaux)
- **أتدرّب** :
  - ex.3 أنجز عمليّات القسمة وفقا للوضع العموديّ (imprimé « diviseur : dividende », lecture RTL) : 20 : 2,5 ; 78 : 3,25 ; 133,1 : 5,324 ; 88,2 : 2,1 ; 32,865 : 3,13 ; 0,840 : 0,105 ; 9 : 0,4 ; 0,875 : 0,25 ; 86,1 : 10,5. (quotients exacts : 8 ; 24 ; 25 ; 42 ; 10,5 ; 8 ; 22,5 ; 3,5 ; 8,2)
  - ex.4 أُنْجِزُ الْعَمَلِيَات التّالية وأستنتج طريقة ذهنيّة لإنجازها : 4 : 0,1 ; 8 : 0,01 ; 5 : 0,001 ; 38 : 0,0001 ; 3,14 : 0,1 ; 42,304 : 0,01 ; 12,301 : 0,001 ; 4,1 : 0,0001.
  - ex.5 « أعدّ حلوانيّ 17 كغ من الحلويّات التّونسيّة ووضعها في صناديق بكلّ واحد 4,25 كغ. » * ما عدد الصّناديق الّتي اُستعملها ؟
  - ex.6 « اشترى خيّاط مجموعة من لفائف القماش متقايسة الطّول. كان طول القماش الجمليّ 29,25م وطول اللّفيفة الواحدة 9,75 م. » * ما عدد اللّفائف المشتراة ؟
- **أوظّف** :
  - ex.7 « اقتنى رجل أعمال من وكالة النّهوض بالصّناعة قطعة أرض مستطيلة الشّكل قيس مساحتها بالم² 6755 وقيس طولها 96,5 م. سيّجها بحائط وترك مدخلين عرض الأوّل 2,5 م وعرض الثّاني 6,75 م فبلغت كلفة بناء المتر الطّوليّ الواحد 24,500 د. » * ما قيس محيط هذه القطعة ؟ * ما كلفة بناء الحائط بالدّينار ؟ (6755 : 96,5 = 70)
  - ex.8 « اقتنى مصدّر 27,5 ط من «الدّقْلة» وعلّبها في صناديق ذات 2,5 كغ وكتلة كلّ واحد منها فارغا بالكغ 0,350 ثمّ نقل بضاعته إلى المطار على متن شاحنة حمولتها القصوى 3,5 ط. فقامت بأقلّ عدد من السّفرات وكانت كتلة البضاعة المحمولة في السّفرة الأخيرة 3,350 ط. » * أكتب الأسئلة المناسبة للوصول إلى هذه النّتيجة وأجيب عنها. (problème ouvert : formuler les questions ; 11 000 boîtes, 27,5 + 3,85 = 31,35 t chargées, 9 voyages — 8 × 3,5 + 3,35 ; R-7 : la valeur « 29,35 t » des lecteurs était fausse) Image : régime de dattes.
- **Encadrés** : aucun ; règle à « استنتاج » par l'élève.
- **Vocabulaire officiel** : القاسم, المقسوم (implicite), الخارج, عدد عشريّ, معدّل, ضوارب (coefficients), الفروض التّأليفيّة والعاديّة والشّفوي.
- **Bornes** : diviseur décimal jusqu'à 3 décimales (5,324 ; 0,105), dividende entier ou décimal ; quotients EXACTS (entiers ou à 1 décimale) dans tous les exercices ; : 0,1 / 0,01 / 0,001 / 0,0001 en calcul mental. Pas de quotient approché.

### Leçon 58 — أتعرّف المثلّثات وأرسمها · `102511` p.154–157 · فترة 5 · → chapitre `11-geometrie`
- **Objectif / مؤشّر** : reconnaître et construire les triangles selon leurs côtés (متقايس الضّلعين، متقايس الأضلاع، عامّ/مختلف) et leurs angles (قائم الزّاوية…) ; somme des angles.
- **أستحضر** (ex.1) : « أرسم قطعة مستقيم [أب] ثمّ أبني موسّطها العموديّ (س ص). » * ما نوع الزّوايا الّتي يكوّنها المستقيم الحامل للقطعة [أ ب] وموسّطها العموديّ ؟ « أعيّن نقطة «م» على الموسّط العموديّ. أرسم دائرة شعاعها [م ب]. » * ألاحظ ثمّ أعلّل. (rappel médiatrice, leçon 2ᵉ période p.48 : la dite cercle passe par أ ⇒ triangle isocèle)
- **أستكشف** (ex.2, p.154–155) : « اِقتطع معلّم التّربية التّقنيّة من هذه اللّوحة الخشبيّة 5 مثلّثات مثلما يبيّنه الرّسم. » Figure p.154 : planche avec 5 trous triangulaires أ ، ب ، ج ، د ، هـ (formes variées : acutangles, obtusangle د allongé…). Figure p.155 : 6 triangles détachés numérotés 1 à 6 (un de plus que de trous : distracteur). « أرَادت أمل أن تتعرّف في محاولة واحدة مكان كلّ مثلّث في هذه اللّوحة الخشبيّة بحيث ينطبق كل مثلّث مَعَ المكان الّذي اقتُطِعَ مِنْهُ. » * أساعدها على ذلك بتلوين كلّ مثلّثين متطابقين بنفس اللّون في محاولة واحدة في كلّ مرّة (أنجز المطلوب على كرّاس الرّياضيات الصّفحة 23 و 24 التّمرين عدد 2). * أنتج جدولا أحوصل فيه ملاحظاتي. (comparaison par mesures de côtés/angles → classification)
- **أتدرّب** :
  - ex.3 « أرسم زاوية [أس ، أص]. أرسم دائرة مركزها «أ» تقطع ضلعي الزّاوية في نقطتين «ب» و«ج». » * ما نوع المثلّث أ ب ج ؟ * ما قيس فتحات زواياه ؟ * ألاحظ وأستنتج. (isocèle : angles à la base égaux)
  - ex.4 « ألاحظ الزّاوية [أن ، أط] وأنجز المطلوب على كرّاس الرّياضيات الصّفحة 24 التّمرين عدد 4. أعيّن على أحد الضّلعين نقطة «ب» بحيث أب = 3 صم وعلى الضّلع الثّاني نقطة «ج» بحيث أج = 4 صم. » * أقيس فتحات زوايا المثلّث أب ج. * ألاحظ وأستنتج. Figure : angle droit en أ (côtés أن horizontal, أط vertical) ⇒ triangle rectangle 3-4.
  - ex.5 « ألاحظ قطعة المستقيم [ب ج] ; أعيّن النّقطة «أ» الّتي تبعد عن «ب» 4 صم وعن «ج» 3 صم مستعينا بالبركار. (أنجز المطلوب على كرّاس الرّياضيات التّمرين عدد 5 ص 25) » * ما مجموع أقيسة زوايا المثلّث أ ب ج ؟ Figure : segment [ب ج] oblique + compas ; longueur de [ب ج] non écrite (R-7 : le support du كرّاس p.28 mesure ≈ 7,8 cm sur le PDF, plus que 4 + 3 — voir §6) [?].
  - ex.6 « قال أحمد : "أردت رسم مثلّث عامّ أقيسة أضلاعه بالصم 7، 4، 2 فلم أستطع". » * أعلّل له سبب ذلك. * أقدّم له نصيحة تمكّنه من رسم هذا المثلّث. (inégalité triangulaire, sans la nommer)
  - ex.7 « قيس محيط مثلّث متقايس الأضلاع بالصّم 15. » * أرسم هذا المثلّث مستعينا بالبركار. * أقيس زواياه وأستنتج. * أعرض ما اسْتنْتجْتُه.
  - ex.8 أ- أبني زاوية قيس فتحتها 60 درجة. ب- أبني زاوية قيس فتحتها 30 درجة. (au compas : triangle équilatéral + bissectrice)
- **أوظّف** :
  - ex.9 « أبني دائرة مركزها «م» وقيس شعاعها [م ج] بالصّم 4. أرسم قطر الدّائرة [ج ب]. أعيّن على الدّائرة نقطة «أ» حسب اختياري. أصل النّقطة «أ» بالنّقاط «ج» و«م» و«ب». » * ما عدد المثلّثات الّتي تحصّلت عليها ؟ * ما نوع كلّ منها ؟ أعلّل إجابتي.
  - ex.10 « أرسم مثلّثا أ ب ج متقايس الضّلعين قيس إحدى زواياه بالدّرجات 74. ما عدد الحلول الممكنة ? أوضّحها لأصدقائي. »
  - ex.11 « أرسم مثلّثا متقايس الضّلعين أ م ب حيث أم = م ب = 3 صم و أ م ب = 70° ; ▪ أتمّ رسم المستطيل أ ب ج د الّذي مركزه «م». » * أسمّي كلّ مثلّث ونوعه وأعلّل. * أصنّف هذه المثلّثات حسب خاصّيّة التّقايس.
  - Frise décorative de triangles en bas de p.157.
- **Encadrés** : aucun encadré verbatim ; conclusions « ألاحظ وأستنتج » laissées à l'élève.
- **Vocabulaire officiel** : مثلّث متقايس الضّلعين, مثلّث متقايس الأضلاع, مثلّث عامّ, مثلّث قائم الزّاوية (implicite ex.4, explicite leçon 59/10), متطابقان, فتحات الزّوايا, مجموع أقيسة زوايا المثلّث, البركار, الموسّط العموديّ, القاعدة, التّقايس, اللّوحة الخشبيّة.
- **Bornes** : longueurs entières en cm ; angles 30°, 60°, 70°, 74° ; somme des angles d'un triangle (180°, à découvrir par mesure) ; impossibilité 2+4<7 ; pas de vocabulaire « حادّ/منفرج » visible sur ces pages.
- **Renvois** : كرّاس ex.2 p.23–24 ; ex.4 p.24 ; ex.5 p.25.

### Leçon 59 — أتعرّف ارتفاعات المثلّث وأرسمها · `102511` p.158–161 · فترة 5 · → chapitre `11-geometrie`
- **Objectif / مؤشّر** : reconnaître et tracer les hauteurs d'un triangle (équerre, compas) ; propriétés dans le triangle isocèle et équilatéral ; triangle rectangle.
- **أستحضر** (ex.1) : « أقرأ التّمرين ثمّ أنجز المطلوب على كرّاس الرّياضيات : التّمرين عدد 1 ص 25. أبني المستقيم (كـ ن) العموديّ على (س ص) في النّقطة «م» والمارّ من النّقطة «أ». أحدّد على المستقيم (س ص) قطعة مستقيم [ب ج] تكون «م» منتصفها. أصل «أ» بالنّقطتين «ب» و «ج». » * ما نوع كلّ من المثلّثين ب أ ج و ب أ م ؟ أعلّل إجابتي. Figure : point أ et droite (س ص) oblique.
- **أستكشف** (ex.2) : « بمدرسة المنارة حوض مثلّث الشّكل مثّله السّيّد حازم برسم أقيسة أضلاعه تباعا بالصّم 10 و9 و7,5. يريد السّيّد حازم تقسيمه إلى جزءين بجدار قصير يصل أحد رؤوسه بالضّلع المقابل له. فوجد نفسه أمام 3 اختيارات. » * ما هو أقصر جدار يمكن إقامته في كلّ حالة ؟ * أحدّد موقع هذا الجدار في كلّ حالة. * أعرض محاولتي معلّلا اختياري. * ما نوع الزّاوية الّتي يكوّنها هذا الخطّ مع قاعدة المثلّث ؟ * ما نسمّي قطعة المستقيم الممثّلة للجدار ؟ * أصوغ استنتاجا. (hauteur = plus court chemin d'un sommet au côté opposé, perpendiculaire)
- **أتدرّب** :
  - ex.3 « ألاحظ الرّسم ; أرسم أحد ارتفاعات المثلّث باستعمال الكوس ; أعيد نفس العمل باستعمال البركار (أنجز المطلوب على كرّاس الرّياضيّات التّمرين عدد 3 ص 25). » Figure : triangle أ ب ج acutangle.
  - ex.4 « أواصل رسم المثلّث س ص ع المتقايس الضّلعين على كرّاس الرّياضيّات التّمرين عدد 4 ص 26 حيث س ص = ع ص = 5 صم. » * أبني الارتفاع [ص و] ▪ لهذا الارتفاع أكثر من خاصّيّة : ما هي ؟ ▪ هل تتوفّر هذه الخاصّيّات في الارتفاعين الآخرين ؟ أتأكّد من ذلك. * أصوغ استنتاجا. Figure : base [ع س] tracée.
  - ex.5 « أرْسُم قطعة مستقيم [ن كـ] قيس طولها بالصّم 5. أبني المثلّث ط ن كـ المتقايس الضّلعين حيث [ن كـ] قاعدته الرّئيسيّة و[ط م] الارتفاع الموافق لها وقيس طوله بالصّم 6. »
  - ex.6 « أبني مثلّثا متقايس الأضلاع قيس محيطه بالصّم 12. أبني ارتفاعاته. لهذه الارتفاعات أكثر من خاصّيّة. » * أتأكّد منها وأصوغ استنتاجا.
  - ex.7 « ألاحظ المثلّث أ ب ج ; أرسم ارتفاعاته على كرّاس الرّياضيّات التّمرين عدد 7 صفحة 26. ألاحظ ثمّ أعرض ملاحظاتي » Figure : triangle rectangle en أ (codage d'angle droit) ⇒ deux côtés sont hauteurs.
  - ex.8 « ألاحظ الرّسم * أرسم ارتفاعات كل مثلّث (أنجز المطلوب على كرّاس الرّياضيّات التّمرين عدد 8 ص 26) * ألاحظ مع أفراد مجموعتي. * أساعد مقرّر المجموعة على تحرير ملاحظاتنا ليتمكّن من عرضها. » Figure : 3 triangles dont au moins un obtusangle (hauteurs extérieures).
- **أوظّف** :
  - ex.9 « أرسم مثلّثا س ص ك ▪ أرسم ارتفاعَه [كـ و] ; أحرّك النّقطة «و» على قطعة المستقيم [س ص] مع المحافظة على قيس الارتفاع لأحصُلَ على مثلّثات مختلفة. أذكر أنواع المثلّثات الّتي يمكن أن أحصل عليها. أعلّل إجابتي. »
  - ex.10 « أرسم قطعة مستقيم [ج ب] قيس طولها بالصّم 7. أبني موسّطها العموديّ الّذي يقطعها في «م». أعيّن على الموسّط العموديّ نقطة «أ» بحيث م أ يساوي نصف ج ب. أرسم المستقيم (س) والمستقيم (ص) الموازيين لـ(أ م) بحيث يمرّ الأوّل من «ب» والثّاني من «ج». أرسم المستقيم (ط) الموازي لـ(ب ج) والمارّ من «أ» حيث يقطع المستقيم (س) في النّقطة «هـ» و المستقيم (ص) في النّقطة «د». أتأمّل الرّسم ثمّ : – أسمّي مثلّثيْن قائميْ الزّاوية. – أسمّي مثلّثيْن متقايسيْ الضّلعين. – أسمّي الرّباعيّات وأذكر نوع كلّ منها. »
- **Encadrés** : aucun.
- **Vocabulaire officiel** : ارتفاع المثلّث (ارتفاعات), القاعدة الرّئيسيّة, الكوس, البركار, مثلّث قائم الزّاوية, متقايس الضّلعين, متقايس الأضلاع, الموسّط العموديّ, المستقيمات المتوازية, الرّباعيّات, مقرّر المجموعة.
- **Bornes** : tracé des 3 hauteurs (y compris triangle rectangle et obtusangle — ex.8) ; propriétés de la hauteur issue du sommet principal de l'isocèle (médiatrice, bissectrice, médiane implicites — « أكثر من خاصّيّة », non nommées) ; aucune formule d'aire du triangle dans cette leçon.
- **Renvois** : كرّاس ex.1 p.25 ; ex.3 p.25 ; ex.4 p.26 ; ex.7 p.26 ; ex.8 p.26.

### Leçon 60 — أُنجز عمليّة الضّرب على الأعداد الّتي تقيس الزّمن · `102511` p.162–163 · فترة 5 · → `08-mesure-grandeurs` (section « وحدات الزمن » existante = unités seulement) — opérations sur les durées : **lacune partielle** (pas de chapitre « mesure du temps / durées » en 5ème ; en 6ème il existe `22-durees`)
- **Objectif / مؤشّر** : multiplier un nombre complexe de durée (يوم، س، دق، ث) par un entier, avec conversions (60 s = 1 min, 60 min = 1 h, 24 h = 1 j) ; problèmes d'horaires.
- **أستحضر** (ex.1) : « يَسْتَغْرِقُ القِطارُ في السّير من تونس العاصمة إلى مدينة السّرس مُدّة 4 ساعات ونصف. » * ما المدّة الزّمنيّة … ذهابًا وإيابًا إذا حافظ على نفس السّرعة ؟
- **أستكشف** (ex.2) : « نَظّمت 3 نوادي سِبَاحة بطُولَةً جهويّة وفِي مَا يَلي جَدْوَلٌ تَفْصِيليٌّ للنّتائج المحقّقة في سِبَاقَيْ التّناوب لصنف الأصاغر ذكور » ; colonnes : معدّل الوقت المحقّق في كلّ 100م سباحة (السّباق الأوّل | السّباق الثّاني) ; السّباق الأوّل : الوقت المحقّق في سباق 400م سباحة حرّة تناوب ; السّباق الثّاني : الوقت المحقّق في سباق 800م سباحة حرّة تناوب (à remplir). النّادي (1) : 1 دق و12 ث | 1 دق و27 ث ; النّادي (2) : 1 دق و13 ث | 1 دق و26 ث ; النّادي (3) : 1 دق و10 ث | 1 دق و24 ث. * أحسب الوقت الّذي حقّقته كلّ مجموعة من السّبّاحين بكلّ نادي في كلّ من السّبَاقَيْن. * أرتّب النّوادي حسب الأفضل في كلّ نوع من السّباقيْن. (× 4 et × 8). Image : deux nageurs.
- **أتدرّب** :
  - ex.3 أنْجزُ عَمَليّات الضّرب على الأعداد الّتي تقيس الزّمن : 4 س و22 دق × 3 ; 15 دق و24 ث × 5 ; 1 س و8 ث × 19 ; 4 س و5 دق و20 ث × 9 ; 20 دق و25 ث × 17 ; 1 يوم و14 س و10 دق و3 ث × 6.
  - ex.4 « تتكوّن المقابلة في كرّة القَدم من شوْطَين. مدّة الشّوط الواحد 45 دق وتتخلّل الشّوطيْن اسْتراحة بربع ساعة. انطلقت مقابلة بين فريقيْن في كرة القدم على السّاعة الرّابعة و20 دق مَسَاءً » * ما سَاعة انتهاء الوقت القانوني في هذه المقابلة ؟
  - ex.5 « انطلق قِطَارٌ من مدينة «أ» قاصِدًا مدينة «ب» – توقّف القطار في 5 محطّات رئيسيّة بمعدّل 7 دقائق بكلّ محطّة وَوَصَل إلى المدينة «ب» على السّاعة 11 و18 دق. – استغرق القطار في السّير مدّة 2 س و58 دق. » * مَا مُدّة هذه الرّحلة ؟ * مَا سَاعة انطلاق القطار من المدينة «أ» ؟
- **أوظّف** :
  - ex.6 « أحْيَى 5 فنّانين حَفْلاً غنائيًا سَاهرًا في أحَدِ الْمهرجانات الصّيفيّة قدّم خلالها كلّ فنّان 4 أغانٍ. مُعَدّل الزّمن الّذي استغرقته الأغنية الواحدة 12 دق. – اِبتدأ الحفلُ على السّاعة التّاسعة و7 دق ليلاً وتخلّلته اِستراحة بنصف ساعة » * مَتَى انتهى هذا الحَفْلُ ؟
  - ex.7 « دَامَت مقابَلَةٌ في الملاكمة بين ملاكميْن محترفيْن 12 جولة، اسْتغرقت كلّ منها 3 دق وتخلّلت كلّ جَوْلتيْن مُتَتَالِيَتَيْن فترة استراحة بدقيقة واحدة. انتهت المقابلة على السّاعة 7 والنّصف مساءً. » * أحدّد ساعة انطلاق هذه المقابلة. (11 pauses)
  - ex.8 « تبثّ إحدى القنوات التّلفزيّة برامجها على مدار الـ24 ساعة وتعرض معدّل 5 وَمْضات إشهاريّة مختلفة خلالَ كلّ ساعتين تدوم الومضة الإشهاريّة الواحدة معدّل 45 ثانية وتتقاضى إدارة القناة التّلفزيّة 850 د عن كلّ دقيقة إشهار. » * أبحث عن المدّة المخصّصة للإشهار على مدار 24 ساعة. * أحدّد المبلغ … في اليوم بحساب الألف دينار.
- **Encadrés** : aucun.
- **Vocabulaire officiel** : الأعداد الّتي تقيس الزّمن, يوم, س (ساعة), دق (دقيقة), ث (ثانية), ربع ساعة, نصف ساعة, ذهابا وإيابا, الوقت القانونيّ, مدّة, ساعة الانطلاق/الانتهاء.
- **Bornes** : multiplicateur entier jusqu'à 19 ; nombres de durée à 2–4 unités (يوم/س/دق/ث) ; calculs d'heure de fin / de début (addition/soustraction d'heures, acquis leçons 43–44) ; pas de division d'une durée par un entier dans cette leçon.

### Leçon 61 — أتدرّب على حلّ المسائل · `102511` p.164 · فترة 5 · → chapitres `07-fractions`, `08-mesure-grandeurs` (durées), `10-proportionnalite-pourcentage`, `09-perimetre-aire`, `12-symetrie`, `11-geometrie`
- **Problème 1** : « يَسَعُ خَزّانُ سَيّارَة 57 ل من الْبنزين. انطلقت السّيّارة من مدينة قفصة في اتّجاه صفاقس الّتي تبعد عنها مسافة 190 كم وبخزّانها نصف سِعَتِهِ بنزينًا وعند وصولها إلى صفاقس أصبح بالْخزّان 1/3 سِعَتِه بنزينا. – اِستغرق الذّهاب مدّة 2 س و35 دق و مثلها أثناء الرّجوع وقضّى السّائق مدّة 3 ساعات ونصف في مدينة صفاقس لقضاء شؤونه. » * أحدّدُ بالْلّتر كمّيّة البنزين المستهلكة أثناء الذّهاب والإيّاب ? * أُحَدّدُ مُعدّل كمّيّة البنزين الّتي تسْتَهلكها هذه السّيّارة كلّ 100 كم. * أُحَدّدُ بطريقتيْن على الأقلّ المسافة الّتي يُمْكِنُ لهذه السّيّارة قطعها باستعمال كامل سعَة خزّانها ؟ * ما المدّة الزّمنيّة الّتي اُستغرقتها هذه الرّحلة باُعتبار الوقت المقضّى بمدينة صفاقس ? Notions : fractions (1/2 − 1/3 de 57), proportionnalité (l/100 km), addition/× de durées. Image : fille en auto-tamponneuse.
- **Problème 2** : « لِرَجُل أعْمال قِطْعَةُ أرْض مُسْتَطيلَة الشّكل محيطها بالْم 360 وعرضها 1/2 طولها. أَرادَ أنْ يُقِيم عليْها فضاءً تَرْفِيهيًّا للأطفال فَرَسَمَ محورَيْ تَنَاظر الْقطعة وقُطْرَيْهَا، ثُمَّ رَسَمَ دائِرَتَيْن قَيْسُ شُعَاعَيْهِمَا على التّوالي بالم 10 و16 ومركزهما مركز الْمستطيل. – بَنَى داخِلَ الدّائرةِ الأولَى قاعة قاعدتها في شكل رباعيّ رؤوسُهُ تَنتمي إلى الدّائرة وإلى قُطْرَيْ الْمستطيل. – أقَامَ مَمرّاتٍ عرض الْواحد بالْم 6 تَرْبط حُدُودَ قطعة الأرض بالدّائرة ولها نفس محاور التّناظر في الْمستطيل. » * أَحْسُبُ بُعْدَيْ قطعة الأرض الحقيقيّيْن بالْم. * أَرْسُمُ تصميم الْفضاء الْترْفيهيّ بمختلف مكوّناته مُعْتَبِرًا كلّ 10 م في الحقيقة 1 صم عَلَى التّصميم. * مَا نَوْع شكل قاعدة القاعة ؟ أُعَلِّلُ إجابَتِي. (réponse attendue : rectangle — sommets sur le cercle et les diagonales ; 120 × 60 m) Notions : fraction, périmètre, axes/diagonales du rectangle, cercle, échelle.

### Leçon 62 — أوظّفُ مُكتَسَباتي وَأُقَيّمُهَا · `102511` p.165–166 · فترة 5 · → chapitres `09-perimetre-aire`, `11-geometrie`, `08-mesure-grandeurs`, `07-fractions`
- **Problème 1** (p.165, lu à 200 dpi) : « سَعْيًا إلى تَوْفِير مسَاحَات خَضْرَاء خَصّصَتْ البلديّة لذلكَ قطعة الأرض الْمُبَيّنة بالرّسم وكلّفت مَصَالحها بأُعتماد هذا الْمشروع في تَهيئتِهَا » ; Figure : rectangle أ … د (haut) / ل … هـ (bas), points ب, ج en haut et ن, ك en bas ; largeur 40 م (côté د هـ) ; longueur ل هـ = 100 م ; ل ن = 40 ; ن ك = 20 (ن marqué *). Tableau : القطعة أ ب ن ل : « – زراعة الأزهار في جزء منها يكون في شكل مثلّث ب ن و و مِسَاحته 400 م² حيث : ب ن̂ و = ن ب̂ و = 45° » ; القطعة ج د هـ كـ : « تَعْشيب جزء منها يكون في شكل مثلّث متقايس الأضلاع ك ج ع ومساحته 692,8 م² » ; القطعة ن ب ج كـ : « – بناء حوْض دائريّ الشّكل تتوسّطهُ نافورة. – قيس شُعَاع الحوض 1/4 قيس عرض القطعة. – مركز الحوض نقطة تقاطع مِحْوَرَيْ تناظر القطعة ن ب ج كـ. – مساحته 78,5 م². » ; بقيّة مساحة القطعة الأصليّة : « – زراعة نباتات زينة. » * أرسم تصميمًا لهذه القطعة بكامل العناصر المكوّنة لها مُعْتَبَرًا كلّ 1 هم في الحقيقة 2 دسم على التّصميم. * مَا مساحة قطعة الأرض المخصّصة لهذا الْمشروع بطريقتين مختلفَتَيْن. * مَا قيس الْمساحة الْمخصّصة لأشجار الزّينة بطريقتين مختلفتَيْن. (aire du disque et du triangle FOURNIES, non calculées par l'élève)
- **Problème 2** (p.166) : « أ- تنطلقُ سيّارة أجرة من مدينة مكثر على السّاعة الرّابعة و50 دق صباحًا في اتّجاه تونس العاصِمة وتتوقّف أثناء السّفرة الواحدة مرّتيْن للإستراحة بمعدّل 7 دق في كلّ مرّة وتستغرق مدّة السّير في الطّريق معدّل 2 س و12 دق في السّفرة الواحدة. – تقوم سيّارة الأجرة بـ3 رحلات يوميّا (ذهابا وإيّابا) تتخلّلها توقّفات تسْتغرق في مجملها 2 س و30 دق لانتظار المسافرين. » * ما المدّة الزّمنيّة الّتي تستغرقها الرّحلة الواحدة ؟ * ما ساعة وصول سيّارة الأجرة إلى مدينة مكثر في آخر رحلة ؟ « ب- تحمل سيّارة الأجرة 8 ركّاب دُون اعتبار السّائق. – معلوم السّفرة للرّاكب الواحد ذهابا أو إيّابًا 7,800 د. – يَعْمَلُ على هذه السّيّارة سائقان بأجرة جمليّة تُقدّر بـ 1/3 المداخيل اليوميّة للسيّارة. » * أحدّد مداخيل السّيارة في الرّحلة الواحدة (ذهابًا وإيّابًا). * أحدّد مناب كلّ سائق في اُلْيوم ؟
- **Auto-évaluation** : « أنْجِزُ المسألة الأولى تدريجيّا وأُقَيِّمُ مُسْتَوَى نَجَاحِي بالجدول عدد 6 على كرّاس الرّياضيات. الصّفحة 27. »

### Leçon 63 — أَتَسَلّى · `102511` p.167 · فترة 5 · → chapitres `12-symetrie` + `11-geometrie`
- **Jeu 1** : « رسمت «أمل» مستطيلا أ ب ج د ثمّ رسمت قُطريْهِ ومِحْوَرَيْ التّناظر فيه وقالت : «بهذا الشّكل ثمانية مثلّثات». اِبتسم ضياء وقال : «به ضعف ما ذكرت». » * أتثبّت من صحّة ما قاله ضياء. Figure : rectangle (sommets أ, ب, ج, د), milieux كـ (haut), ع (gauche), ل (bas), م (droite), centre و ; diagonales et deux axes tracés ; 8 petits triangles colorés en jaune (dénombrement des triangles composés : 16).
- **Jeu 2** : « رسم ضياء مستطيلا قيس طوله ضعف قيس عرضه وطالب أخته «أمل» باُستعمال مستقيم (س ص) يقطعه في كلّ مرّة للحصول على : أ- مربّعين ب- مستطيلين متقايسين. ج- مثلّثيْن متقايسيْن. د- رباعيّيْن متقايسيْن. » أقوم بالرّسم المناسب لكلّ حالة.

### Page 168 — خارطة البرنامج · `102511` p.168
Table des matières en 4 colonnes colorées (par فترة), colonnes « مدار » (n° de leçon) / « العنوان » / « ص ». La colonne de la 2ᵉ période (verte) est **rognée par le bord de la page** (CropBox 567 × 765 pt) : n° de leçon et début des titres invisibles. Contenu lu à l'image (200 dpi) :
- **فترة 5 (violet)** : 48 أنجزُ عمليّة ضرب عدد عشريّ في آخر صحيح 128 · 49 أنجزُ عمليّة ضرب عدد عشريّ في آخر عشريّ 131 · 50 أنجزُ عمليّات الجمع والطّرح والضّرب في مجموعة الأعداد العشريّة 134 · 51 أتدرّبُ على حلّ المسائل 136 · 52 أقْسِمُ عَدَدًا عشريًا على عدد صحيح طبيعيّ 138 · 53 أرسم كلاًّ من المستطيل والمربّع استنادا إلى القطرين ومحاور التّناظر 141 · 54 أتدرّب على حلّ المسائل 145 · 55 أوظّفُ مكتسباتي وأُقيّمُها 147 · 56 أقسم عددًا صحيحًا طبيعيًّا على عدد آخر صحيح طبيعيّ : الخارج عددٌ عشريّ 149 · 57 أنجز عمليّة قسمة قاسمها عدد عشريّ 152 · 58 أتعرّف المثلّثات بأنواعها وأرسمها 154 · 59 أتعرّف ارتفاعات المثلّث وأرسمها 158 · 60 أنجز عمليّة الضّرب على الأعداد الّتي تقيس الزّمن 162 · 61 أتدرّبُ على حلّ المسائل 164 · 62 أوظّفُ مكتسباتي وأُقيّمُها 165 · 63 أتسلّى 167.
  - ⚠ Titre 58 : table « أتعرّف المثلّثات بأنواعها وأرسمها » vs bandeau p.154 « أتعرّف المثلّثات وأرسمها » (sans « بأنواعها »).
- **فترة 4 (rouge)** : 36 أكوّنُ الأعداد العشريّة وأكتبها وأقرؤها 98 · 37 أفكّكُ الأعداد العشريّة وأركّبها 102 · 38 أقارنُ الأعداد العشريّة وأرتّبُها 105 · 39 أتدرّبُ على حلّ المسائل 108 · 40 أتصرّفُ في الأعداد العشريّة 110 · 41 أجمعُ الأعداد العشريّة وأطْرحُها 114 · 42 أتدرّبُ على حلّ المسائل 117 · 43 أتصرّفُ في وحدات قيس الزّمن : السّاعة – الدّقيقة – الثّانية 118 · 44 أنجزُ عمليّتيْ الجمع والطّرح على الأعداد الّتي تقيس الزّمن 120 · 45 أتدرّبُ على حلّ المسائل 124 · 46 أوظّفُ مكتسباتي وأُقيّمُها 125 · 47 أتسلّى 127.
- **فترة 3 (bleu)** : 24 أتعرّفُ سِلْسِلَتين منَ الأعداد الصّحيحة الطّبيعيّة المتناسبة طَرْدًا 66 · 25 أكوّنُ الأعداد الكسريّة وأكتبها وأقرؤها 70 · 26 أتدرّبُ على حلّ المسائل 75 · 27 أتصرّفُ في وَحدات قيس المساحة : المتر المربّع وأجزاؤُهُ 76 · 28 أتصرّفُ في وحدات قيس المساحة : المتر المربّع ومضاعفاته 80 · 29 أتدرّب على حلّ المسائل 83 · 30 أرْسُمُ الزّوايا وَأقيسها 84 · 31 أرْسُمُ مُنصّفَ الزّاوية 87 · 32 أتصرّفُ في وَحدَات القيس الفلاحيّة 90 · 33 أتدرّبُ على حلّ المسائل 93 · 34 أوظّفُ مكتسَبَاتي وَأُقيّمُهَا 95 · 35 أتسَلّى 97.
- **فترة 2 (vert, rognée)** — pages lisibles, titres partiels : 35 [أن]جزُ عمليّة قسمة [ع]لى عددٍ ذي رقْمين · 39 [أت]صرّفُ في وَحدات قيس الكتل (القنطار والطّن) · 42 [أت]عرّفُ الدّائرة والْقرص الدّائري · 47 [أت]درّبُ على حلّ المسائل · 48 [أ]رسمُ الموسّط العموديّ لقطعة [م]ستقيم · 51 [أن]جزُ عمليّة قسمة [ع]لى عَددٍ ذي 3 أرقام [أو] أكثر · 54 [أت]درّبُ على حلّ المَسائل · 55 [أو]ظّفُ الدّائرة في البناءات الْهندسيّة · 57 [أ]رسمُ المستقيمات المتعامدة [و]المستقيمات المتوازية · 61 [أت]دربُ على حلّ المسائل · 63 [أو]ظّفُ مكتسباتي وأُقيّمها · 65 [أت]سلّى. → 12 lignes ; la colonne bleue commence à 24, donc 2ᵉ période = leçons **12 à 23** (confirmé par les bandeaux décodés : p.35 porte « 12 », p.65 porte « 23 »). ⇒ la 1ʳᵉ période = leçons **1 à 11** (p.4–34), et non 1–12 comme supposé dans le brief.
- **فترة 1** : hors cadre de la page (aucune colonne visible).

## 8. Guide `502503` — pédagogie, théorie du maître, calcul mental, مذكّرات et جذاذات (pages lues le 2026-12-11)

> La théorie du maître (القسم النظري العلمي) est un **savoir de référence, pas le scope élève** : quand elle va plus loin que le manuel (النسبة المائويّة p.69), le §2 suit le manuel.

**Lot g1 — guide enseignant `502503` (دليل المعلّم، رياضيات، السنة الخامسة) — pages jamais lues**

> Lecteur : g1 · 2026-12-11 · plage : p.2, 8–29, 31–34, 67–72, 84–87, 91, 94–99, 129–130, 135–136, 138, 140–151, 153, 155–157.
> Méthode : texte décodé `dec2/502503P00/NNN.ar` (L2) pour la prose ; **image** (L3, 100–220 dpi) pour tous les tableaux,
> nombres, formules, figures, et pour les pages en police non décodable (toutes les **مذكرات المراجعة p.95–136** sortent
> en charabia au texte → lues entièrement à l'image). Rien d'inventé ; `[?]` = illisible/douteux ; ce qui est **mon calcul**
> (pas dans la source) est marqué « (calcul g1) ».
> ⚠️ Le guide écrit **la virgule décimale « , »** partout (1,625 ; 4,400 ; 2,940 ; 0,057) — vérifié à l'image.

---

### A. Page de garde / pédagogie générale (القسم النظري التربوي) — résumés

- **p.2** — page **blanche** (verso de la page de titre ; image vide à 130 dpi, aucun texte décodé).
- **p.8 — « التعليم والتعلّم »** : définit التعليم (activité du maître qui « laisse une trace » chez l'apprenant) et التعلّم
  (effort personnel de l'élève). Position « توفيقيّة » (L. Not) : l'éducation est à la fois enseignement et apprentissage ;
  l'élève **re-découvre/reconstruit** les savoirs. Le maître est « مساعد / مرافق », « مولّد للمعرفة لا مصدرًا لها » ;
  rejet du « منطق التمرير » (transmission) jugé « جدّ خطير تربويًّا ».
- **p.9 — « التقييم » (توطئة)** : critique de l'évaluation « traditionnelle » = notation/classement, qui produit par‑cœur,
  triche, marchandage de notes et ne dit pas « ما تحقّق وما لم يتحقّق ». Ne pas abandonner la mesure mais la
  « تقنين » ; l'évaluation est liée organiquement aux objectifs et compétences.
- **p.10 — « مفهوم التقييم / أنواع التقييم »** : évaluer = mesurer l'écart entre objectifs attendus et résultats
  (déf. A. Bachaira). **Trois types** : (أ) **التقييم التوجيهي** (avant, prérequis — test d'aptitude/pré-test) ;
  (ب) **التقييم التكويني أو التعديلي** (pendant ; si la majorité échoue au test formatif → revoir la méthode, si une
  minorité → « وصفات تصحيحيّة » individuelles) ; (ج) **التقييم النهائي/الختامي/الإشهادي** (fin de trimestre/année/degré).
- **p.11 — « البنائيّة — بياجي »** : le savoir ne se transmet pas, il est **construit** par l'apprenant ; savoir =
  processus dynamique ; il part toujours d'un **besoin** (déséquilibre) ; équilibration « مضيفة » (niveau supérieur).
- **p.12 — « الاستنتاج »** (3 conclusions) : savoir = construction active ; enseigner la **méthode d'apprentissage**
  plutôt que des savoirs tout faits ; **commencer chaque séance par une « وضعيّة مشكل »** qui fait naître le besoin.
- **p.13 — « الصراع الاجتماعي المعرفي لمقاومة الفشل المدرسي »** : Piaget (interactions entre pairs,
  déséquilibre puis réorganisation), Vygotski (du collectif vers l'individuel, zone de développement), école
  néo-piagétienne (Doise/Mugny) : le conflit socio-cognitif est central.
- **p.14** : c'est le **conflit** (pas la simple interaction) qui fait progresser ; conditions : pluralité explicite des
  points de vue et **âges proches** (avec un adulte l'enfant « complaît », pas de conflit). Applications : petits groupes
  autour de situations-problèmes, en se méfiant de la domination/dépendance et du débat stérile.
- **p.15** : bénéfices du conflit (prendre conscience d'autres réponses, réviser la sienne, accueillir des infos
  inattendues) ; **sortir du duo maître/élève**, multiplier les échanges élève‑élève ; le cours se centre sur le groupe
  « في ديناميكيّتها الخاصّة ».
- **p.16 — « استراتيجيات التعلّم »** : les élèves d'un même âge apprennent différemment (visuel, auditif, kinesthésique…) ;
  varier les stratégies d'enseignement = **بيداغوجيا فارقيّة**, sans enfermer l'élève dans son style (l'aider vers des
  stratégies plus riches).
- **p.17 — « الوضعيّة المشكل »** : le problème doit être placé **au point de départ** de toute construction (Bachelard),
  pas seulement en évaluation de fin de semaine ; trois composantes (situation de départ, but, transformations) ;
  **trois fonctions** (Charnay 1987) : moteur de l'apprentissage, moyen de l'apprentissage, moyen d'évaluation.
- **p.18 — taxonomie des problèmes (degré de familiarité « درجة الإلف »)** : on ne parle de résolution de problème que si au
  moins un élément est nouveau parmi : situation de départ / démarche / résultat (« النّاتج »). 3 degrés : **1 = مألوف,
  2 = معترض (rencontré par hasard), 3 = جديد**. Un problème se code par un triplet lu **de gauche à droite**
  (départ, démarche, résultat) ; ex. « 121 ».
- **p.19** : exemples 211, 333 (« كلّ شيء فيها جديد », hors capacités ordinaires) ; **cube 3×3×3 = 27 types** ; arbre.
- **p.20 — les 5 « رتب » de problèmes utiles en classe** (normatif, utile pour calibrer les exercices) :
  1. familiarité élevée (111, 121, 211, 112) → **applications directes** juste après la découverte ;
  2. démarche peu familière (131, 231, 132, 232) → **situation de départ d'une leçon visant une nouvelle démarche**
     (ex. « قاعدة حساب محيط رباعي منتظم أو … قيس مساحته أو آليّة الجمع بالاحتفاظ أو آليّة الضرب ») ;
  3. résultat peu familier (113, 123, 213, 223) → départ d'une leçon visant un **nouvel objet** (« الأعداد الكسريّة أو
     الأعداد العشريّة أو … أحد الأشكال الهندسيّة أو إحدى وحدات القيس ») ;
  4. situation de départ peu familière (311, 312, 321, 322) → **réinvestissement** dans des contextes nouveaux
     (ex. périmètre → clôtures de champs, cadres de tableaux, « تسفيف حافات الوسائد », course autour d'un stade ;
     décimaux → monnaie, aires, longueurs, masses, capacités) ;
  5. tout peu familier (333, 323, 332) → animation culturelle, clubs, jeux (« انظر مذكّرات أتسلّى »).
- **p.21** : « مخطّط الشجرة » — liste des 27 triplets (111 → 333) ; « يقرأ المخطّط من اليسار إلى اليمين ».
- **p.22 — « تطوير التفكير لدى تلاميذ المدرسة الابتدائيّة »** : (1) pensée logique (opérations : +, −, ×, ÷,
  correspondance, classement, rangement) ; (2) raisonnement : **استنباط** (déduction, syllogisme « كلّ البشر فانون… »).
- **p.23** : **استقراء** (induction, du particulier au général), complémentaire de la déduction ; (3) pensée analytique
  (6 étapes : expériences passées, recherche des faits pertinents, transfert, essais mentaux, enchaînement, jugement/choix).
- **p.24 — « طريقة حلّ المشكل » (Dewey)** : problème ni trivial ni trop complexe, **tiré du vécu**, le maître guide et
  n'intervient qu'au besoin. Étapes : sentir/définir le problème → collecter l'information → hypothèses → vérification
  → résultats/règles → application.
- **p.25 — « مراحل حلّ المشكل » (Jonnaert)** : partir d'un problème dans chaque leçon pour que le savoir soit
  « وظيفي وذو معنى » ; résoudre exige : lecture consciente, compréhension, relier données/demande, hypothèses,
  mobilisation de capacités (analyse, déduction, jugement).
- **p.26 — tableau des 4 phases (Jonnaert 1994)** : 1) **construire une représentation de la situation** (lire,
  reformuler, **traduire par un dessin/schéma**, mots‑clés, domaine, identifier l'inconnue) ; 2) **représenter le but**
  (caractéristiques de la réponse, hypothèses sur le résultat) ; 3) **stratégie et exécution** (choisir les moyens,
  chercher données présentes/manquantes, trier les données pertinentes, organiser, réaliser) ; 4) **contrôle** (vérifier
  chaque calcul, comparer à l'hypothèse, l'inconnue a disparu, résultat plausible).
- **p.27 — « كيف يكتسب المتعلّم مهاراته في حلّ المسائل »** — **les 12 capacités partielles** (verbatim, utile pour
  typer les exercices) : « 1 القدرة على استخراج المعطيات. 2 القدرة على استخراج المطلوب. 3 القدرة على ربط علاقات بين
  المعطيات بعضها ببعض. 4 القدرة على ربط علاقات بين المعطيات من جهة والمطلوب من جهة أخرى 5 القدرة على التنبّه إلى
  العنصر الدّخيل متى وجد. 6 القدرة على التّنبّه إلى المعطى النّاقص والخفيّ وتدبّر الأمر لضمان وجوده 7 القدرة على
  إنتاج أسئلة تتوافق مع معطيات وضعيّة. 8 القدرة على قلب مسألة بجعل معطياتها مطلوبات والعكس. 9 القدرة على قلب مسألة
  لفظيّة إلى مسألة مصوّرة والعكس. 10 القدرة على بناء الحلّ اللفظي. 11 القدرة على بناء الحلّ الرّياضي. 12 القدرة على
  التّحقّق من صحّة النّتيجة بإجراء المسألة في الاتّجاه المعاكس. » Pas une séance par capacité ; travail individuel /
  en groupe, regroupement des élèves en difficulté **par capacité défaillante**. (Le texte dit « … برنامج الرّياضيات
  المقرّر للدّرجة الثّالثة من التّعليم الأساسي » = 5ᵉ–6ᵉ.)
- **p.28 — « الخطأ »** : définition (Charnay) ; vue traditionnelle (l'erreur = anomalie) vs didactique : **valoriser,
  analyser, chercher la source** ; Bachelard/Brousseau : l'erreur vient souvent d'un **savoir ancien devenu inadapté**
  (obstacle épistémologique). 4 conclusions (valoriser l'erreur, l'analyser, partir d'elle).
- **p.29 — « طبيعة الأخطاء / تحليل الأخطاء »** : 2 natures (inattention vs erreurs « إيجابيّة ونافعة ») ; 3 sources :
  (1) **difficulté du savoir** — rappel historique : « الأعداد العشريّة من قبل غياث الدين الكاشي المتوفّى سنة 1429 م
  والذي استنبط العدد العشري في كتابه مفتاح الحساب سنة 1427 م », système métrique 1840 ; lecture des nombres en arabe
  (« 154 … مائة وأربعة وخمسون » vs « أربعة وخمسون بعد المائة ») ; (2) **erreur due au maître** : polygones toujours
  posés sur un côté horizontal → un carré « sur la pointe » n'est plus reconnu ; « dans ℕ il n'y a pas de nombre entre
  deux consécutifs » → difficulté à concevoir l'infinité de décimaux entre deux décimaux (suite p.30, déjà dans la fiche :
  « 7,58 < 7,6 »…).
- **p.31 — « كيف يقع استغلال أخطاء التلاميذ في الرياضيات » (Guy Brousseau 1986)** : maîtrise de l'erreur à 3 moments :
  (أ) **avant** : choisir la méthode qui l'évite — **exemple normatif** : « الإحجام عن تقديم الضّرب على أنّه عمليّة تزيد في
  حجم العدد، تحسّبًا لما سيقع فيه التّلاميذ من أخطاء عند تعرّضهم للأعداد العشريّة 5 x 4 = 20 و 0,2 x 0,2 = 0,04 » ;
  (ب) **pendant** : s'arrêter pour analyser l'erreur fait passer le contrat didactique de l'implicite à l'explicite ;
  (ج) **après** : faire expliciter la démarche par l'élève ; **ne pas** lui redonner le même exercice (accroche à la
  conception fausse « الضرب يزيد في الحجم » ou découragement) mais **concevoir des situations nouvelles**.
  ⇒ Consigne de génération : un QCM/feedback ne doit jamais présenter « × agrandit toujours ».

### B. Partie « القسم النظري العلمي » (sommaire + intro géométrie)

- **p.32 — « فهرس القسم النظري العلمي »** : 1 البناءات الهندسيّة p.33 · 2 التّناسب p.55 · 3 الأعداد العشريّة p.73.
- **p.33** : page-titre « البناءات الهندسيّة ».
- **p.34 — « البناءات الهندسيّة في المستوي — مقدّمة »** : 3 catégories de problèmes de géométrie : (1) exploiter des
  propriétés pour en découvrir d'autres (raisonnement, preuve) ; (2) **lieux géométriques** (« المحلّ الهندسي ») —
  ex. 1 : point à distance fixe de « و » → **cercle** de centre و ; ex. 2 : points équidistants des extrémités de [أ ب]
  → **« الموسّط العمودي للقطعة ]أب[ »** ; (3) **constructions** « باستعمال المسطرة والبركار دون غيرهما » ; méthode :
  analyser en supposant la figure faite, puis construire.

### C. التّناسب — fin de la théorie (p.67–72) → chapitre `10-proportionnalite-pourcentage`

- **p.67 — « 2.3 الخاصيّة المميّزة للمناسبة »** : « 5 × 360 = 600 × 3 » ; proportion « 3/360 = 5/600 » ;
  règle verbatim : « **سطح الطّرفين يساوي سطح الوسطين** » (sic : « سطح » = produit ; « الوسيطين » coquille) ;
  exemple « 2/1,5 = 6/4,5 » et « 1,5 × 6 = 4,5 × 2 ». **3.3 تبديل رتبة الحدود** : à partir de 3/360 = 5/600 on
  échange extrêmes, moyens, les deux → « من كلّ مناسبة يمكن أن نولّد 3 مناسبات » ; forme littérale
  أ/ب = جـ/د ⇒ أ/جـ = ب/د , ب/أ = د/جـ (lecture image).
- **p.68 — « 4.3 الرّابع التّناسبي في التّناسب الطّردي »** : « إذا علمنا 3 حدود من حدود المناسبة الأربعة يمكن حساب
  الحد الرّابع باستعمال الخاصيّة المميّزة. »
  - مثال 1 : « ثمن 13 ورقة تصوير يساوي 1,625 د. ما هو ثمن 6 أوراق تصوير ؟ » → 13/1,625 = 6/س ⇔ 13 × س = 6 × 1,625
    ⇔ س = **0,750**. « الوضع المعتاد » : tableau 13 → 1625 ; 6 → س. ⚠️ la source imprime « (1,625 × 6)/**3** = 0,750 »
    (coquille : le diviseur est 13).
  - مثال 2 : « سيّارة قطعت مسافة 60 كلم في مدّة 45 دق ما هي المسافة الّتي تقطعها في مدّة 75 دق » → 45 س = 60 × 75 →
    س = **100 كم**. ⚠️ la source imprime « (75 × 0)/45 » (coquille pour 60).
- **p.69 — « 4- النّسبة المائويّة وسلّم القيس » / « 1.4 النّسبة المائويّة »** : « تقدّم النّسبة المائويّة كحالة
  خاصّة من التّناسب … مستمدّة من واقع الحياة فالنسبة المائويّة هي نسبة خاصّة مقامها 100. » « 3 % يعني 3/100 ».
  - مسألة : « اشترى المعلّم كتابا سعره الحقيقي 4,400 د فمنحه صاحب المكتبة تخفيضا نسبته 8 % » أ) مقدار التخفيض ؟
    ب) كم دفع ؟ → التخفيض = 8 × 4,400 / 100 = **0,352 د** ; دفع 4,400 − 0,352 = **4,048 د**.
  - **Cas général** : ن % (النسبة), ق (المقدار الأصلي), ة (المقدار النّاتج) ; règles : ن/100 = ة/ق (calcul de la
    النسبة) ; ة = ق × ن / 100 ; ق = 100 ة / ن.
- **p.70 — « 2.4 سلّم القيس »** : « السّلم هو نسبة خاصّة بسطها 1 » ; ex. 1/1000, 1/500 000.
  - مسألة : « المسافة بين تونس وسوسة على خريطة مرسومة حسب سلم 1/5 000 000 تساوي 2,8 صم ما هي بالكم المسافة الحقيقية ؟ »
    → م = 2,8 صم × 5 000 000 = 14 000 000 صم = **140 كم**.
  - Cas général : السلم 1/س, المسافة الحقيقيّة م, المسافة على التّصميم ت ; 1/س = ت/م ; ت = م/س ; م = س × ت.
- **p.71 — « التّناسب (تمارين تطبيقيّة) »** (banque d'exercices, données exactes) :
  1. Gâteau pour **8 personnes** : 4 بيضات, 200 غ دقيق, 200 غ زبدة, 120 غ سكر → quantités pour 4, 12, 2, 10 personnes.
  2. Fatma : **3 boîtes de sardines au prix de 2** → combien payées pour 6 ? 12 ? 8 ? Tableau « عدد العلب التي أخذتها »
     3…13 / « التي ستدفع ثمنها » (2 sous 3) ; 18 boîtes ? payé 30 → combien prises ? « هل … متناسبة طردا ؟ (علّل) ».
  3. Prix de **15 حارة** d'œufs, l'œuf à **95 مي** (deux méthodes) ; avec 10640 (مي) combien de حارة ?
  4. Ali échange **1 كجّة de fer contre 4 de verre** ; s'il a 3, 5, 7, 9, 12, 20 ; pour 200 de verre combien de fer ?
  (« 3- أتأمّل الجدول وأتمّه ») deux tableaux à compléter avec flèches d'opérateurs : gauche (« : » et « x ») :
  4↔32, 2↔16, .↔64, 16↔., .↔96, 20↔. ; droite (« 3x », « ÷x ») : 3↔7, 9↔21, .↔70, 15↔., .↔28, 39↔. — « استغلال الجدولين ».
- **p.72** (suite) : 6. Voiture : **8 لتر / 100 كم** → pour 400, 520, 830 كم ; litre à **830 مي**, payé **18260 مي** →
  litres ? km ? 7. Fatma donne **4 قطع** à chaque ami → pour 5, 10, 12, 20 enfants ; 36 pièces → combien d'amis ?
  8. Libraire : **264 livres sur 8 rayons** → par rayon pour 24 rayons puis 1 rayon ; 220 ou 286 livres → combien de
  rayons ? 9. **Taxi : 370 مي à la montée puis 190 مي par km** → prix de 1 à 5 km ; « هل … متناسبة طردا ؟ » (contre‑exemple
  affine — **non proportionnel**). 10. Carte au **1/5 000 000** : Tunis–Sfax **5,4** صم, Béja–Sfax **6,3**, Bizerte–Gabès
  **8,6** → distances réelles en km. 11. Carte au 1/5 000 000, **4,5 صم** ; panneau routier « 24 » كم [?] → comparer
  (lecture image « 24 » ; la couche texte porte « 254 » ; 4,5 × 50 = 225 km (calcul g1) → nombre douteux). 12. Kairouan–
  Zarzis **350 كم**, sur la carte **7 صم** → échelle ? 13. Plan de sa maison au **1/200** puis aire totale.

### D. الأعداد العشريّة — fin de la théorie (p.84–87) → chapitres `05-multiplication-decimaux`, `06-division`

- **p.84 — « 4.4 الضّرب في مجموعة الأعداد ذات الفواصل »** — (أ) **جذاء عددين أحدهما صحيح طبيعي** :
  1) addition répétée : « 1,84 × 4 = 1,84 + 1,84 + 1,84 + 1,84 » = 3,68 + 3,68 = **7,36** ;
  2) **جدول المنازل** (المئات، العشرات، الآحاد ‖ الأعشار، الأجزاء المائويّة، الأجزاء الألفيّة) : 1,84 × 4 posé par
  rangs (16 centièmes, 32 dixièmes, 4 unités → 7,36) ;
  3) cas ×10, ×100 : « 1,84 × 10 = 18,4 », « 2,075 × 100 = 207,5 » ; règle verbatim : « سحب الأرقام إلى اليسار داخل
  الجدول بعدد من المنازل مساو لعدد الأصفار وثبوت الفاصل في موقعه » ;
  4) applications : « 48,35 × 10 = . », « 84,005 × 1000 = . », « . × 183,0511 = 18305,1 », « 33,45 × . = 334,5 ».
- **p.85** : « 3478,285 = (3 × 1000) + (4 × .) + (7 × .) + (8 × .) + (2 × 0,1) + (8 × 0,01) + (5 × 0,001) » ;
  « (4,2 + 8,3) × 10 », « (3,84 + 0,07) × (1,2 + 8,8) », « (0,075 + 0,004) × 110 » ; « استعمل النّشر : 2,25 × 5 ».
  **(ب) جذاء عددين عشريين** : 1) passer par un **changement d'unité** pour supprimer la virgule d'un facteur — مثال :
  « اشترى حريف 2,5 كغ من الثّمار بحساب 1,250 د الكيلوغرام » → 1,250 د = 1250 مي ; 1250 × 2,5 = 3125,0 مي = **3,125 د** ;
  2) **tableau de proportionnalité** : 1 → 1,250 ; 2 → 2,5 ; 0,5 → 0,625 ; 2,5 → 3,125. Règle verbatim : « يقع أوّلا ضرب
  العددين دون اعتبار الفاصلين * ثانيا يوضع الفاصل قبل عدد من الأرقام مساو لمجموع عددي أرقام عاملي الجذاء ويبرز ذلك
  بأنّ جذاء عددين لا يتغيّر إذا ضربنا أحدهما في عدد وقسمنا الحاصل على نفس ذلك العدد » ; مثال 2,45 × 1,2.
- **p.86** : 2,45 × 100 = 245 ; 1,2 × 10 = 12 ; 245 × 12 = 2940 ; ÷ 1000 → **2,940** (2 + 1 = 3 chiffres après la
  virgule). Applications : « اشترى رجل 0,750 كغ من اللّحم بحساب 11,400 د الكيلوغرام » 1) prix ? 2) billet de **10 دنانير**
  → monnaie rendue ? ; « لعدد رقمان على يمين الفاصل. نضرب هذا العدد في نفسه. كم رقما على يمين الفاصل يحتوي الجذاء ؟ » ;
  décomposer 285,14 ; 16,8 ; 108,50 ; 214,76 en produits (« 285,14 = 28,514 × 10 = 2,8514 × 100 = 0,28514 × 1000 =
  2851,4 × 0,1 = 28514 × 0,01 = 14257 × 0,02 = 1425,7 × 0,2 = 142,57 × 2 ») ; « جذاء عددين أحدهما 0,05 هو 2,30 ما هو
  جذاء العدد الآخر في 0,005 ؟ في 0,5 ؟ في 5 ؟ ».
  **« 5.4 القسمة » — (أ) قسمة عدد ذي فاصل على عدد صحيح** : 1) par relations : « 80,8 : 4 = (80,8 : 2) : 2 = 40,4 : 2 =
  20,2 » ; 2) sur une demi-droite graduée : segment [ج ب] de 20,8 صم partagé en 4 parts égales → 20,8 : 4.
- **p.87** : applications « 827,58 : 10 », « 0,787 : 100 », « 82,78 : 5 », « 0,78 : 12 » ; règle ÷10/100/1000 à faire
  dégager ; problème : « ثمن 5 ل من الحليب هو 3,600 د — ما ثمن اللتر الواحد ؟ ». **(ب) قسمة عدد ذي فاصل على عدد ذي فاصل** :
  « خارج عمليّة قسمة لا يتغيّر إذا ضربنا القاسم والمقسوم في نفس العدد » — مثال 1 : « 3,84 : 1,2 = (3,84 × 10) : (1,2 × 10)
  = 38,4 : 12 = 3,2 » (posée) ; مثال 2 : « 174,54 : 1,5 » تكافئ « 1745,40 : 15 = 116,36 » (posée).
  **(ج) التّدرّج المقترح لبناء آليّة القسمة في مجموعة الأعداد العشريّة** (verbatim) : « – قسمة عدد عشريّ على عدد صحيح
  – قسمة عدد صحيح على عدد صحيح والخارج عشريّ – قسمة عدد عشريّ على عدد عشريّ ». Source : « من منشورات معهد علوم التّربية
  بتصرّف ».

### E. p.91 — « توزيع مواضيع الحساب الذّهني على دروس الرّياضيات » (lu à l'image ; mediabox élargie)

⚠️ **Le PDF est rogné** : le tableau de DROITE (1ʳᵉ moitié de l'année) n'a gardé que sa colonne « موضوع الحساب الذّهني » ;
ses colonnes « رقم المذكّرة » et « موضوع الدّرس » sont **hors page dans le fichier lui-même** (vérifié en élargissant la
mediabox : rien au-delà). Le tableau de GAUCHE est complet :

| رقم المذكّرة | موضوع الدّرس | موضوع الحساب الذّهني |
|---|---|---|
| 28 | أتصرّف في وحدات قيس المساحة المتر المربّع ومضاعفاته | تحويلات في أنظمة القيس |
| 2 [?] (≈ 32 rogné ; le manuel a 32 = وحدات القيس الفلاحيّة) | أتصرّف في وحدات القيس الفلاحيّة | تحويلات في أنظمة القيس |
| 36 | أكوّن الأعداد العشريّة وأكتبها وأقرؤها | رقم منزلة في عدد عشري مقترح |
| 37 | أفكّك الأعداد العشريّة وأركّبها | الجزء الصّحيح والجزء العشري لعدد عشري مقترح ؛ الفرق بين عدد عشري وعدد صحيح طبيعي في الحالات الميسورة |
| 38 | أقارن الأعداد العشريّة وأرتّبها | عددان صحيحان طبيعيّان يحصران عددًا عشريًّا مقترحًا ؛ الفرق بين عدد صحيح طبيعي وعدد عشري في الحالات الميسورة |
| 40 | أتصرّف في الأعداد العشريّة | الفرق بين عددين عشريين |
| 41 | أجمع الأعداد العشريّة وأطرحها | مجموع عددين عشريين ؛ مكمّل عدد عشري إلى العدد الصّحيح الموالي له مباشرة |
| 43 | أتصرّف في وحدات قيس الزّمن (السّاعة – الدّقيقة – الثّانية) | (1/2 – 1/3 – 1/4 …. 1/9) عدد في الحالات الميسورة |
| 44 | أنجز عمليّتي الجمع والطّرح على الأعداد الّتي تقيس الزّمن | تحويلات في أنظمة القيس ؛ (1/2 – 1/3 – 1/4 – 3/4) لعدد 60 |
| 48 | أنجز عمليّة ضرب عدد عشري في آخر صحيح | عدد عشري محصور بين عددين عشريّين مقترحين ؛ جذاء عددين أحدهما عشري والآخر 10 أو 100 أو 1000 |
| **49** | **أنجز عمليّة ضرب عدد عشري في آخر عشري** | **جذاء عددين أحدهما 0,1 أو 0,01 أو 0,001** |
| 50 | أنجز عمليّات الجمع والطّرح والضّرب في مجموعة الأعداد العشريّة | عددان عشريان يحصران عددًا عشريًّا مقترحًا حسب شرط ؛ جذاء عددين أحدهما 0,2 أو 0,3 أو 0,5 … في الحالات الميسورة |
| 52 | أقسّم عددًا عشريًّا على عدد صحيح طبيعي | العدد الصّحيح السّابق مباشرة لعدد عشري مقترح والعدد الصّحيح الموالي له مباشرة |
| 56 | أقسّم عددًا صحيحًا طبيعيًّا على عدد آخر صحيح طبيعي يكون الخارج عددًا عشريًّا | خارج قسمة عدد على 0,1 أو 0,01 أو 0,001 |
| **57** | **أنجز عمليّة قسمة قاسمها عدد عشري** | **خارج قسمة عدد صحيح طبيعي على 0,2 أو 0,3 أو 0,4 في الحالات الميسورة** |
| **60** | **أنجز عمليّة الضّرب على الأعداد الّتي تقيس الزّمن** | تحويلات في أنظمة القيس |

Tableau de droite (numéros/titres de leçon perdus), sujets de calcul mental dans l'ordre : رقم منزلة في عدد مقترح ؛ عدد
وحدات عدد مقترح ؛ العدد السّابق مباشرة لعدد مقترح والعدد الموالي له مباشرة ؛ أكبر عدد من بين عددين مقترحين أو أصغرهما ؛
عدد محصور بين عددين مقترحين ؛ الفرق بين عددين ؛ جذاء عددين ؛ عدد أرقام خارج قسمة إقليديّة ؛ حصر عدد بين مضاعفين
متتاليين لعدد مقترح (مكتسب) ؛ ضعف عدد ؛ (1/2 – 1/3 – 1/4) عدد مقترح ؛ تحويلات في أنظمة القيس ؛ عددان يحصران عددًا
مقترحًا حسب شرط ؛ **الخارج التّقريبي لعمليّة قسمة إقليديّة بالزّيادة أو بالنّقصان (يحدّد الخارج التّقريبي بـ 100 كاملة أو
بـ 1000 كاملة)** ; تحويلات في أنظمة القيس ؛ (1/2 – 1/3 – 1/4 …) عدد مقترح ؛ قسمة عدد ذي رقمين على عدد ذي رقم واحد :
الخارج عدد صحيح ؛ تحويلات في أنظمة القيس.

### F. p.94 — fin de « درس الرّياضيات » (consignes normatives)

Verbatim-résumé des 6 puces : si le maître prend le temps minimal pour une activité, il redistribue le reste ; liberté
sur le temps global d'une leçon ; « **تنجز الدّروس متتالية حسب التّرتيب المقترح بكتاب المتعلّم** » et chacune a sa part
d'استحضار/استكشاف/تدرّب/إدماج/تقييم/دعم وعلاج ; « **لم تعد هناك حصّة أسبوعيّة للهندسة أو نظام القيس أو التّدريب على
حلّ المسائل** » — une leçon commencée n'est quittée qu'après toutes ses étapes ; faire **expliciter et justifier les
démarches** (« إنماء للاستدلال الرّياضي ») ; soigner le **إدماج** à toutes les étapes.

### G. مذكّرات المراجعة (p.95–99, 129–130, 135–136) — lues à l'image (police non décodable)

- **p.95 — « فهرس مذكّرات المراجعة »** (12 مذكّرات = révision des acquis antérieurs, début d'année) :
  1 أتصرّف في الأعداد ذات 6 أرقام تكوينا وكتابة وقراءة — p.96 · 2 … تفكيكا وتركيبا ومقارنة وترتيبا — p.101 ·
  3 أتسلّى مع الأعداد ذات 5 أو 6 أرقام — p.105 · 4 أنجز عمليّة الضّرب — p.107 · 5 أنجز القسمة الإقليديّة على عدد ذي
  رقم واحد — p.111 · 6 أتصرّف في وحدات قيس الأطوال — p.114 · 7 … السّعة — p.117 · 8 … الكتل — p.120 · 9 أحدّد موقع
  عقدة على الشّبكة — p.124 · 10 أحسب محيط شكل مركّب من مستطيلات ومربّعات — p.128 · 11 أتعرّف المستقيم ونصف المستقيم
  وقطعة المستقيم — p.130 · 12 أرسم المستقيمات المتعامدة والمستقيمات المتوازية — p.133.
- **p.96 — مذكّرة 1 « أتصرّف في الأعداد ذات 6 أرقام تكوينا وكتابة وقراءة » — أبحث — (1) اللّعبة : جدار البطاقات
  العدديّة** : « بناء الجدار من اليمين إلى اليسار أو من أسفل إلى أعلى » ; « كلّ بطاقة عدديّة تحمل عددا هو ضعف العدد
  الّذي تحمله البطاقة السّابقة لها مباشرة ». Mur 4 × 5 (lecture droite→gauche, bas→haut) : rangée basse 1, 2, ., ., 16 ;
  2ᵉ : 32, ., 128, ., . ; 3ᵉ : 1 024, ., ., ., « 16 364 » ; 4ᵉ : 32 768, ., 131 072, ., 524 288. Cartes tombées :
  512, 8192, 65536, 4, 2048, 256, 4 096, 8, 262144, 64. أ) replacer les cartes ; ب) « لو كان بناء الجدار من الأسفل إلى
  الأعلى ما يكون قانون اللّعبة ؟ أعلّل إجابتي حسابيا ». ⚠️ **« 16 364 » est une coquille de la source** (2¹⁴ = 16 384 ;
  p.97 imprime bien 16 384).
- **p.97 — أتدرّب** : (2) « أعداد كلّ مدرج لها نفس عدد الأرقام ومرتّبة ترتيبا تصاعديا » ; أ) compléter l'escalier 1
  (contient 16 384, 32 768, 65 536 — nombres à chiffres tous différents… consigne : « بأعداد مناسبة كلّ منها أرقامه
  متساوية ») ; ب) escalier 2 (131 072, 262 144, 524 288) « بأعداد مناسبة يتضمّن كلّ منها صفرين على الأقلّ ».
  (3) à partir des nombres du mur : « أكبر عدد يحتوي عليه الجدار » → « أصغر/أكبر عدد يمكن الحصول عليه باستعمال أرقام
  هذا العدد » ; idem pour « أصغر عدد ذي ستّة أرقام يحتوي عليه الجدار ». (4) « أكتب في كلّ مرّة اسم المنزلة الّتي ينتمي
  إليها الرّقم المحاط بدائرة » : 5②5 256 · ⑦88 895 · 44⓪877 · 3810⑨7 · 740①89.
- **p.98** : (5) placer dans le tableau « قسم الآلاف / قسم الوحدات البسيطة » : 120 780 ; 171 247 ; 50 554 ; 653 ; 2 877.
  (6) écrire en chiffres et lire : « خمسمائة وخمسة آلاف وخمسمائة وخمسة » ; « تسعمائة ألف ومائة وخمسة وسبعون » ; « مائة
  ألف وثلاثة وعشرون » ; « سبعمائة ألف وسبعة ». (7) أ) choisir un nombre à 6 chiffres (ex. 243 175), changer plusieurs
  fois le chiffre des centaines de mille, lire et ranger du plus petit au plus grand ; ب) « يمكن أن يكون أحد هذه الأعداد
  ذا خمسة أرقام ؟ كيف أتحصّل عليه ؟ ». (8) tableau « رقم المئات / عدد المئات / رقم آحاد الآلاف / عدد آحاد الآلاف / رقم
  مئات الآلاف » pour 743 013 ; 120 175 ; 52 189 ; 171 247 ; 73 021 (distinction **رقم** vs **عدد** des centaines).
- **p.99 — أوظّف (9)** « أرقام نداء » : associer 7 numéros à leurs propriétaires : 545 274 · 314 031 · 213 788 ·
  731 136 · 537 037 · 843 456 · 118 547 ; indices : مقرّ عمل والدها (رقم آحاده يساوي رقم عشراته) ; بيت جدّها (مجموع
  أرقام قسم آلافه = 10) ; عمّتها (فردي، مجموع أرقام وحداته البسيطة = 10) ; عمّها (زوجي، رقم آحاده < 5) ; بيت خالها
  (رقم مئاته = رقم عشرات آلافه) ; صديقتها زينب (فردي، مجموع أرقام قسم وحداته البسيطة = نصف مجموع أرقام قسم آلافه) ;
  صديقها سامي (زوجي، مجموع أرقام قسم وحداته البسيطة = 10). Solution unique (calcul g1) : père 213 788 · grand‑père
  118 547 · tante 537 037 · oncle 545 274 · خال 843 456 · Zeineb 314 031 · Sami 731 136.
- **p.129 — مذكّرة 10 (suite)** : (3) « بالحديقة العموميّة حوض » en croix : bras horizontaux de **5 م**, hauteur **2 م**,
  partie centrale de **4 م** dépassant de **1 م** en haut et en bas ; bordure de « مرصوفات طول الواحدة 2 دسم » →
  « أبحث عن عدد المرصوفات اللاّزمة » (bras gauche non coté, symétrique à l'œil ; si 5 م : périmètre 36 م → 180 pavés —
  calcul g1). (4) « بالحيّ الرّياضي 4 ملاعب متجاورة » : tableau (قيس الضّلع/الطّول/العرض/المحيط بالم) :
  1 مربّع محيط **200** ; 2 مستطيل عرض **70** محيط **460** طول ? ; 3 مستطيل عرض **35** محيط **230** طول ? ; 4 مستطيل
  طول **169**, عرض ?, محيط ? ; figure : 4 et 3 côte à côte en bas, 2 au‑dessus décalé de **44** (م) depuis la gauche,
  1 au‑dessus de 2 à droite → « أحدّد القيس الدّاخلي لطول المضمار » (piste autour de l'ensemble). (calcul g1 : 1 = 50 ;
  2 = 160 ; 3 = 80 ; 169 + 35 = 160 + 44 = 204 ⇒ largeur 4 = 80, périmètre 4 = 498 ; piste = 2 × (204 + 200) = 808 م.)
- **p.130 — مذكّرة 11 « أتعرّف المستقيم ونصف المستقيم وقطعة المستقيم » — أتعهّد مكتسباتي** : (1) tracer toutes les
  droites passant par au moins 2 des points أ، ب، ج، د، هـ et remplir le tableau « عدد النّقاط / عدد المستقيمات » ;
  « ألاحظ ثمّ أعرض استنتاجي » ; (2) colorier la droite (س ص) passant par أ et ب ; « هل … محدود من جهة س ؟ … من جهة
  ص ؟ » ; « يعتبر المستقيم (س ص) مجموعة. ما هي عناصرها ؟ هل … محدودة ؟ ».
- **p.135 — مذكّرة 12 (suite)** : (3) tracer : (ك) موازٍ لـ (ب) ; (و) موازٍ لـ (ي) ويمرّ من ج ; (د) موازٍ لـ (هـ)
  **ويبعد عنه 3 صم** ; (4) tracer (س) العمودي على نصف المستقيم [أ ب) والمارّ من أ ; (5) (ص) عمودي على (ع) مارّ من أ ;
  point ب sur (ص) ; (ق) عمودي على (ص) مارّ من ب → « ألاحظ وأستنتج » (ق ∥ ع) ; (6) « أواصل رسم المربّع أ ب ج د » à partir
  du côté oblique [أ ب].
- **p.136** : (7) « قاعة الإعلاميّة » rectangle **9 م × 4 م** ; plan à « كلّ 1 م بـ 1 صم » → « أرسم تصميما لهذه القاعة » ;
  (8) « أواصل رسم الإفريز مستعملا الكوس والمسطرة » (frise de carrés posés sur la pointe entre deux parallèles).

### H. جذاذات التّنشيط (p.138–157)

- **p.138 — « توصيات عمليّة »** : en vertu du « القانون التّوجيهي للتّربية والتّعليم », le maître a l'initiative de la
  programmation ; les جذاذات ne sont que des **modèles** (phases de la leçon, pratiques pédagogiques) ; les exercices sont
  « على سبيل المثال » — au maître d'adapter (programmes officiels + guide + كتاب التّلميذ + « مدوّنة القسم »).
- **Format commun des جذاذات** (lu à l'image) : en‑tête **الكفاية النّهائيّة / مكوّن الكفاية / الهدف المميّز / المعينات
  التّعليميّة / الزّمن** ; tableau **المرحلة | الهدف منها | نشاط المعلّم | نشاط المتعلّم | الملاحظات** (modalité :
  فردي / مجموعي / جماعي). Procédé récurrent : **« أسلوب لامارتينيار »** (réponse sur ardoise) pour calcul et correction.
- **p.140–141 — جذاذة 9 « أتدرّب على حلّ المسائل » (suite de p.139)** : phase « التّخطيط لبناء الحلّ » : faire
  expliciter « المطلوب الضّمني الخفيّ » ; **« شجرة الحلول »** (arbres de calcul) pour la situation tourisme 2001
  (données p.139 : 957 000 touristes, 6 nuitées en moyenne…) : (أ) nuitées hors saison = (total touristes − touristes
  d'été) × moyenne nuitées, avec touristes d'été = nuitées de juin‑juillet‑août : moyenne ; (ب) **3 méthodes** pour les
  recettes 2001 : (1) recettes été + recettes reste de l'année (nuitées × coût moyen) ; (2) tout au tarif hiver +
  supplément été (différence de coût × nuitées d'été) ; (3) tout au tarif été − manque à gagner de la réduction d'hiver.
  Phase **التّقييم** : « بناء الحلّ اللفظي والحلّ بالعبارات العدديّة معا » ; « بناء الحلّ الرّياضي فرديا على كرّاسات القسم » ;
  « يمكن اختيار قدرة أخرى من القدرات الإثنتي عشرة المنصوص عليها بكتاب المعلّم » ; correction collective puis
  individuelle, recherche de la cause de l'erreur ; المسألة عدد 2 en entraînement ou en polycopié différé.
- **p.142–145 — جذاذة 16 « الموسّط العمودي لقطعة مستقيم »** → `11-geometrie`. الكفاية النّهائيّة : « حلّ وضعيات مشكل
  دالّة إنماء للاستدلال الرّياضي » ; مكوّن الكفاية : « توظيف خاصيات الأشكال الهندسيّة » ; الهدف المميّز : « رسم
  المستقيمات بأستعمال المسطرة والكوس والبركار وبناؤها » ; المعينات : أدوات الهندسة، كتاب التّلميذ، كرّاس الرّياضيات،
  أوراق بيضاء… ; **الزّمن : 180 دق**. Situations : **1** (استحضار) placer au **compas** un point à même distance des
  extrémités d'un segment ; **2** (استكشاف) découvrir le موسّط العمودي ; formuler une **définition** à partir des
  propriétés ; **3** (تدرّب, تطبيق مباشر) reconnaître des médiatrices parmi des propositions ; **4** tracer la médiatrice
  **au compas et à l'équerre** ; **5** tout point de la médiatrice est équidistant des extrémités ; **6** la médiatrice
  passe par deux points équidistants des extrémités « حتّى إذا كانتا من جهة واحدة » ; **7** (توظيف/إدماج) déterminer un
  segment connaissant son **milieu** ; **8** … connaissant son point d'intersection avec sa médiatrice ; **9** lien
  médiatrice ↔ **axes de symétrie du rectangle** ; **10** tracer les axes de symétrie du rectangle par les médiatrices ;
  **11** (تقييم) tracer le cercle de centre l'intersection des médiatrices de deux segments ayant une extrémité commune
  (cercle passant par 3 points).
- **p.146–149 — جذاذة 24 « أتعرّف سلسلتين من الأعداد الصّحيحة الطّبيعيّة المتناسبة طردا »** → `10-proportionnalite-
  pourcentage`. مكوّن الكفاية : « حلّ وضعيات مشكل دالّة بتوظيف العمليّات على الأعداد » ; الهدف المميّز : « استثمار
  التّناسب في حساب أعداد ». **1** (استحضار) produits en ligne, distributivité « (3 × 7) + (3 × 10) = 3 × (7 + 10) =
  3 × 17 » ; **2** (استكشاف) compléter un tableau de deux suites proportionnelles par **plusieurs procédures** : ×, ÷, +, −
  (exemples p.146–147 : « 3 : 60 = 20 … ما يناسب 20 هو 30 : 3 = 10 » ; « 40 = 30 + 10 … 20 + 60 = 80 » ; « 50 = 60 − 10
  … 120 − 20 = 100 » ; une ligne « 30 = 2 × 5 » [?] tronquée) → conclusion « هاتان السّلسلتان … متناسبة طردا وتباعا » ;
  **3** (تدرّب) prix des œufs à partir du prix de **4 بيضات** ; **4** consommation d'essence pour 1 كم « في 6 كتابات
  مختلفة » → tableau ; **5** distinguer suites proportionnelles / **non** proportionnelles (ex. 5, questions أ‑هـ, en
  équipes) ; **6** **الرّابع التّناسبي** par diverses méthodes ; **7** compléter par × et ÷, vérifier par + et − ;
  **8** **عامل التّناسب** (coefficient) pour contrôler ; **9** (توظيف) situation signifiante ; **10** (تقييم) sur كرّاس
  القسم, critères d'auto‑évaluation.
- **p.150–153 — جذاذة 36 « تكوين الأعداد العشريّة وكتابتها وقراءتها »** → `02-nombres-decimaux`. الهدف المميّز :
  « التّصرّف في الأعداد العشريّة تكوينا وكتابة وقراءة وتفكيكا وتركيبا ومقارنة وترتيبا » ; المعينات : … « متر شريطي –
  ضعف الدكم – جداول قيس الأطوال والسّعات والكتل ». **1** (استحضار) conversions d'unités (لامارتينيار) ; **2** (استكشاف)
  « الشّعور بالحاجة إلى العدد العشري » : longueurs exprimées **en mètre seulement** via le tableau des unités →
  « 195 صم = 1,95 م » « تقرأ واحد فاصل خمسة وتسعين مترا » ; **الاستنتاج (verbatim)** : « 1,95 هو عدد عشري / 1 : هو الجزء
  الصّحيح في العدد العشري / , : هو الفاصل / 95 هو الجزء العشري وهو أصغر من 1 » ; **3** mesurer des longueurs de la classe
  (fenêtre, table) en m ; note : « الفاصلة تفصل بين الجزء الصّحيح والجزء العشري » ; **4** (أتدرّب) masse de la poule
  « 1250 غ ⇐ 1,250 كغ », autres masses en غ, هغ, دكغ → كغ, puis كغ → القنطار et الطّن ; **5** monnaie : « 6275 مي ⇐
  6,275 د » ; **6** conversions longueurs/capacités : « 0,057 م – 4,275 هم – 9,70 هل » ; **7** valeur de position :
  الأعشار، الأجزاء المائويّة، الأجزاء الألفيّة (tableau du كرّاس) ; **8** lire des décimaux écrits en lettres → chiffres ;
  **9** compléter l'unité ou le nombre manquant (tableaux longueurs/capacités/masses) ; **10** longueurs → décimaux en
  mètre seulement ; **11** (توظيف) situation d'intégration : « القطعة الأولى : طولها ⇐ 3,35 م وثمنها 40,200 د »
  (longueurs en m, prix en dinars seulement). (p.154 non dans ma plage.)
- **p.155–157 — جذاذة 57 « أنجز عمليّة قسمة قاسمها عدد عشريّ »** → `06-division`. الكفاية النّهائيّة : « حلّ وضعيات
  مشكل دالّة إنماء للاستدلال الرّياضي » ; مكوّن الكفاية : « حلّ وضعيات مشكل دالّة بتوظيف العمليّات على الأعداد » ;
  **الهدف المميّز : « إنجاز العمليّات الأربع في مجموعة الأعداد العشريّة »** ; **الزّمن : 150 دق**. **1** (استحضار)
  « إذا ضربنا القاسم والمقسوم في نفس العدد أو إذا قسمناهما على نفس العدد لا يتغيّر الخارج » (encadré à compléter
  « لا يتغيّر الخارج إذا ……… ») ; **2** (استكشاف) découvrir la division d'un nombre **par un décimal** en réutilisant
  cette règle ; **3** (تدرّب, تطبيق مباشر) « آليّة قسمة عدد على آخر عشري » ; **4** méthode **mentale** de division par
  **0,1 ou 0,01 ou 0,001** ; **5** situation simple : **entier ÷ décimal** ; **6** situation simple : **décimal ÷
  décimal** ; **7** (توظيف) intégration : « عمليّات الجمع والطّرح والضّرب في نطاق الأعداد العشريّة وقسمة عدد على آخر
  عشري » ; note : situation 7/8 interchangeables intégration/évaluation ; **8** (تقييم) division par un décimal dans une
  situation d'intégration, auto‑évaluation « على شبكة التّقييم ».

---

## 9. Guide `502503` — solutions des « أتسلّى » et les quatre épreuves (p.159–207)

**Lot g2 — guide enseignant `502503` p.159–208 + cahier d'exercices `102509` p.1–30**

Lecteur : g2 · 2026-12-11 · méthode : texte décodé (couche texte décodée) puis **chaque page confrontée à l'image** (100 dpi, recadrages 200–300 dpi pour les tableaux de barème et les nombres litigieux). Tous les nombres, tableaux, inégalités et fractions ci-dessous sont lus **sur l'image**.

⚠️ Convention de la source : le guide écrit les grands entiers avec un **point** comme séparateur de milliers dans le أتسلّى 11 (« 100.000.000.000 », « 10.000.011 ») et avec une **espace** ailleurs (« 752 000 ») ; la **virgule** est le séparateur décimal (« 39,5 آر », « 33,750 د »). Recopié tel quel.

---

### A. GUIDE `502503` — fin des « حلول أتسلّى » (p.159–166)

Chaque fiche porte un cadre « رقم المذكرة » = **numéro de la leçon du manuel** (11, 23, 35, 47, 63 = les cinq leçons « أتسلّى » de fin de فترة).

#### p.159–160 — حلول أتسلّى, مذكرة رقم 11 (fin فترة 1) · → chapitre `01-grands-nombres`
- **p.159 (figure)** : deux cibles de **11 cercles concentriques + une couronne extérieure**, lettres posées sur un rayon. « ما أعدّه «ضياء» المتباري الأوّل » et « ما أعدّته «أمل» المتبارية الثانية » : sur chaque cible, une lettre par cercle sur un rayon horizontal (lu à l'image, telle qu'imprimée de gauche à droite : Ḍiyāʾ « ي ز ج و ب كـ ل أ هـ ح ط د. » ; Amal « د ج و أ ب ل كـ هـ ط ي ز ج »). Chaque joueur cache ses lettres ; l'adversaire nomme une lettre et reçoit la valeur du cercle où elle se trouve.
- **p.160 « مثال »** — tableau des valeurs des cercles : الدائرة 1 → 100.000.000.000 ; 2 → 10.000.000.000 ; 3 → 1.000.000.000 ; 4 → 100.000.000 ; 5 → 10.000.000 ; 6 → 1.000.000 ; 7 → 100.000 ; 8 → 10.000 ; 9 → 1000 ; 10 → 100 ; 11 → 10 ; الدّائرة الخارجيّة → 1.
- Déroulé (3 محاولات) : الأولى — ضياء يذكر ج → أمل : 10 نقاط ; أمل تذكر أ → ضياء : 10 000 000 نقطة. الثانية — أمل تذكر ز → 10 نقاط ; ضياء يذكر ب → 10 000 نقطة. الثالثة — ضياء يذكر ي → 1000 000 000 نقطة ; أمل تذكر ي → نقطة واحدة.
- « النتائج : يسجّل كلّ متبارٍ النّقاط الّتي تحصّل عليها في كلّ محاولة وبعد 3 محاولات يجمعها » ; أمل : `10.000.000 + 10 + 1 = 10.000.011` ; ضياء : `10 + 10.000 + 1000.000.000 = 1 000.010.010` ; « الفائز هو ضياء لأنّ `10.000.011 < 1000.010.010` ».
- **Notions** : puissances de 10 jusqu'à **100 milliards (12 chiffres)**, addition de grands nombres, comparaison. ⇒ la fiche du niveau plafonne à « millions / 7 chiffres » : **le guide lui-même fait manipuler des milliards** (cf. aussi cahier p.5 « قسم المليارات »).

#### p.161 — حلول أتسلّى, مذكرة رقم 23 (fin فترة 2) · → calcul sur entiers (pas de chapitre dédié ; au mieux `06-division`) 
- Règle : « سيلعب الصّديقان : عليّ وريم » ; « يحتوي الصّندوق الأوّل على مجموعة من القصاصات كتبت عليها أعداد ذات رقم أو رقمين » ; « يحتوي الصّندوق الثّاني على … أعداد ذات 3 أو 4 أرقام ».
- مثال : cartes du 1ᵉʳ صندوق `4 · 7 · 6 · 9 · 3` ; carte du 2ᵉ : `280`.
- « محاولة ريم » : `9 − 3 = 6` ; `6 × 6 = 36` ; `36 + 4 = 40` ; `40 × 7 = 280` (encadré). « محاولة صالح » : `9 − 3 = 6` ; `6 × 6 = 36` ; `7 − 4 = 3` ; `36 + 9 = 45` ; `45 : 3 = 15` ; `6 + 36 + 3 + 45 + 15 = 105`.
- « النتيجة : نجحت ريم في الحصول على العدد بينما لم يفهم صالح اللعبة ». (Le jeu nomme عليّ puis « صالح » : incohérence de prénom dans la source.)
- **Notions** : « compte est bon » — 4 opérations, chaque carte une fois.

#### p.162–164 — حلول أتسلّى, مذكرة رقم 35 (fin فترة 3) · → `09-perimetre-aire` (+ `11-geometrie`)
- **اللعبة الأولى (p.162)**, deux méthodes pour faire **un carré avec deux carrés égaux** :
  - « الطريقة الأولى » : « أوّلا : أقصّ كلّ مربّع وِفْقًا لأحد قطريه … فأحصل على أربعة مثلّثات أرقّمها من 1 إلى 4 » ; « ثانيا : أكوّن مربّعا انطلاقا من الأجزاء الأربعة » (figure : les 4 triangles rectangles isocèles forment un carré posé sur la pointe : ses côtés = les diagonales initiales, ses demi-diagonales = les côtés initiaux — R-7 : « diagonales = côtés initiaux » corrigé).
  - « الطريقة الثّانية » : « أوّلا : أبقي المربّع الأوّل على حاله وأقصّ المربّع الثاني وفقا لقطريه. ثانيا : ألصق كلّ جزء من المربّع الثّاني بأحد أضلاع المربّع الأوّل. »
- **اللعبة الثّانية (p.163)** : « يتمّ قصّ 36 مربّعا » (petit carré de côté **2 صم**) ; « أكوّن من المربّعات المذكورة مربّعا واحدا ». الحلّ : « مساحة المربّع الكبير 36 مربّعا صغيرا، إذًا طول الضّلع الكبير هو 6 مربّعات » ; côté = **12 صم** ; « قيس محيط المربّع الكبير بالصّم `12 × 4 = 48` » ; « قيس مساحته بالصّم² `12 × 12 = 144` ».
  - « لتكوين مستطيل قيس طوله أربع مرّات قيس عرضه أبحث عن جميع الحلول لبُعْدَيْه ثمّ أعمّر الجدول » — tableau (الطول / العرض / المساحة صم² / المحيط صم) : الحالة 1 : 24 · 6 · 144 · 60 ; الحالات الأخرى : 72 · 2 · 144 · 148 ; 36 · 4 · 144 · 80 ; 18 · 8 · 144 · 72.
  - « أستنتج : أنّ المساحة ثابتة وأنّ البعدين متغيّران ». (Seul 24 × 6 respecte « الطول = 4 × العرض » ; les « autres cas » ne le respectent pas — incohérence de la source.)
- **اللعبة الثالثة (p.164)** : tableau (الطول / العرض / المحيط / المساحة) : 9 · 1 · 20 · 9 ; 8 · 2 · 20 · 16 ; 7 · 3 · 20 · 21 ; 6 · 4 · 20 · 24. « أستنتج : – أنّه كلّما نقص الطول بقدرما، زاد العرض بذلك القدر وبالتّالي كبرت المساحة – أنّ المحيط لم يتغيّر ».
- **Notions** : aire constante / périmètre variable et inversement (dissociation aire–périmètre), diagonales du carré.

#### p.165 — حلول أتسلّى, مذكرة رقم 47 (fin فترة 4) · → mesure du temps + bissectrice : `08-mesure-grandeurs` partiel ; **angles → AUCUN (lacune)**
- اللعبة الأولى : « العقرب الكبير يُشير إلى العدد 12 لأنّ ساعتي تدقّ في تمام كلّ ساعة » ; « المستقيم يربط العددين 4 و 10 ويمرّ من مركز السّاعة (القرص الدّائري) » ; « بما أنّ المستقيم يحمل منصّف الزّاوية الّتي يكوّنها العقربان، فإنّ الزّاوية هي الممثّلة بضلعيها الموافقين للعددين 8 و 12 والسّاعة هي الثّامنة صباحا » ; « المدّة الزمنيّة المقضّاة في المطالعة هي : `9 س و 25 دق − 8 س = 1 س و25 دق` ».
- اللعبة الثانية : « الأعداد هي : 15 - 48 - 99 » ; « أتثبّت » : `15 = (5 + 1) + (5 − 1) + (5 × 1) = 6 + 4 + 5` ; `48 = (8 + 4) + (8 − 4) + (8 × 4) = 12 + 4 + 32` ; `99 = (9 + 9) + (9 − 9) + (9 × 9) = 18 + 0 + 81`.

#### p.166 — حلول أتسلّى, مذكرة رقم 63 (fin فترة 5) · → `11-geometrie`
- ① « المثلّثات المكوّنة » : « و أ ك، و ك ب، و ب ع، و ع ج، و ج ل، و ل د، و د م، و م أ وعددها 8 » ; « و أ ب، و ب ج، و ج د، و د أ وعددها 4 » ; « أ ب د، ج ب د، أ ج د، أ ب ج وعددها 4 » ; « العدد الجملي للمثلّثات = `8 + 4 + 4 = 16` ».
- ② « الحصول على الأشكال الهندسيّة » (figures : un rectangle coupé par **une** droite) : « الحصول على مربّعين » (droite verticale médiane), « الحصول على مستطيلين متقايسين » (droite horizontale médiane), « الحصول على مثلّثين متقايسين » (diagonale), « الحصول على رباعيين متقايسين » (droite oblique passant par le centre).

---

### B. GUIDE `502503` — « الاختبارات التقييميّة » (p.167–206)

#### p.167 — index des épreuves (verbatim, tableau)
| ع/ر | الاختبار | الصفحة |
|---|---|---|
| 1 | الاختبار التوجيهي (سبتمبر) | 168 |
| 2 | اختبار نهاية الثلاثي الأوّل (ديسمبر) | 177 |
| 3 | اختبار نهاية الثلاثي الثاني (مارس) | 185 |
| 4 | اختبار نهاية السنة الخامسة (جوان) | 198 |

**Modèle commun à toutes les épreuves** : 4 **معايير الحدّ الأدنى** (مع 1 التأويل الملائم · مع 2 صحّة الحساب · مع 3 الاستعمال الصحيح لوحدات القيس · مع 4 خاصيات الأشكال الهندسية) + 1 **معيار التميّز** (مع 5) ; chaque consigne porte en marge les cases des critères qu'elle sert ; 4 niveaux « مستويات التملّك » : انعدام التملّك / تملّك دون الأدنى / تملّك أدنى / تملّك أقصى ; règle de maîtrise **2 réussites sur 3 occasions** (ex. 4/6 = تملّك أدنى). Après chaque épreuve, deux grilles vierges : « جدول تعيين الأخطاء » (الخطأ · التلاميذ المعنيون به · تأويل الخطإ (الأسباب)) et « جدول إجمالي لنتائج تلاميذ القسم » (ع/ر · أسماء التلاميذ · مع 1…مع 4 · المجموع · مع 5 · المجموع العام ; 18 lignes numérotées). Total des barèmes chiffrés = **20**.

#### B1. الاختبار التوجيهي في الرّياضيّات — سبتمبر (p.168–176)
**Énoncés (p.168–171)** — en-tête « الاسم واللقب … المدرسة … الخامسة » ; « السّند والتّعليمات ».
- **الوضعيّة عدد 1** : « في مفتتح السّنة الدراسيّة، نظّم فرع منظّمة التّربية والأسرة بمدرسة المنارة حفلا تضامنيّا لفائدة فئة معوزة من التلاميذ ». مداخيل : « بيع 126 تذكرة بـ 4500 في التذكرة الواحدة » ; « تبرّعات الأولياء : 185 د ». مصاريف : « شراء 25 مجموعة كتب وأدوات مدرسيّة، ثمن المجموعة الواحدة 11750 مي بتحفيض جملي قدره 13750 مي » ; « شراء ملابس للتلاميذ المعوزين بـ 264 د » ; « كراء 138 كرسيّا بـ 525 مي الكرسي الواحد ». التّعليمات : 1- أبحث عن المداخيل الجمليّة للحفل (مع 1, مع 2) ; 2- أبحث عن ثمن شراء الكتب والأدوات المدرسيّة (مع 1, مع 2) ; 3- أبحث عن المصاريف الجمليّة للحفل (مع 1, مع 2) ; 4- هل كان المبلغ المجمّع كافيا لتسديد نفقات الحفل ؟ أعلّل إجابتي حسابيّا (مع 5).
- **الوضعيّة عدد 2** : « حضر 160 مدعوّا حفلا عائليّا وكانت ربّة المنزل قد أعدّت 3 أنواع من العصير ستوزّعها في كؤوس سعة الكأس الواحدة 1 دسل » ; tableau نوع العصير / الكمّية / عدد الكؤوس ذات 1 دسل : ليمون 1 دكل · فراولو 5 ل · برتقال 250 صل (3 × مع 3). « أتمّ تعمير هذا الجدول : هل هذه الكمّية من العصير كافية لينال كلّ مدعوّ كأسا من العصير ؟ أعلّل إجابتي حسابيّا » (مع 5).
- **الوضعيّة عدد 3** : « في أحد المسالك الصّحيّة توجد المضامير التّالية للجري » — figure sur quadrillage : رباعي أ ب ج د (côté ب أ = **50 م**), segment م ج = **150 م**, د ك = **60 م** ; points ق, هـ, كـ alignés en bas. « هذه المضامير التي جرى عليها كلّ من الأب وابْنَيْهِ خالد وأحمد. (نقاط الانطلاق هي نقاط الوصول) ». Tableau : الأب · د م ق ك · مستطيل ; خالد · د ج هـ ك · مستطيل ; أحمد · أ ب ج د · مربّع ; colonne « المسافة التي قطعها عند القيام بدورة واحدة » (مع 1, 3 × مع 4).
- **الوضعيّة عدد 4** : « قرّرت لجنة الصّيانة بمدرستنا بناء 3 قاعات جديدة : قاعة للإعلاميّة في شكل مستطيل أ ب ج د ; قاعة للمطالعة في شكل مربّع هـ ك ن ع ; قاعة للمعلّمين في شكل مستطيل س ص م ق » ; figure (p.171) : amorces — un angle droit en ب (côté vertical), un segment هـ ك, un angle droit en ص (côtés ص س et ص م). « أتمّ هذا التّصميم » (مع 4).

**Barème (p.171, lu à 100 dpi)** : colonnes « معايير الحدّ الأدنى للأداء المقبول » (مع 1…مع 4, « عدد الفرص ») et « معيار التميّز » (مع 5).
| مستوى التملّك | مع 1 | مع 2 | مع 3 | مع 4 | مع 5 |
|---|---|---|---|---|---|
| انعدام التملّك | 0 | 0 | 0 | 0 | – |
| تملّك دون الأدنى | 1·2·3 | 1·2·3 | 1 | 1·2·3 | + / ++ / +++ / ++++ |
| تملّك أدنى | 4 | 4 | 2 | 4 | |
| تملّك أقصى | 5·6 | 5·6 | 3 | 5·6 | |
Verbatim : « نظرا لأنّ هذا التقييم توجيهي : * يُحيط المعلّم بدائرة داخل الجدول عدد الفرص الّتي نجح فيها المتعلّم في كلّ معيار من معايير التقييم * لتحديد مستوى تملّكه لكلّ منها يتّخذ المعلّم القرار المناسب في ضوء ذلك : – في حاجة إلى علاج (انعدام التملّك أو تملّك دون الأدنى) – في حاجة إلى دعم (تملّك أدنى) – في حاجة إلى إغناء مكتسباته (تملّك أقصى) ».

**p.172 — I- الأداء المنتظر (verbatim)** : « في نهاية السّنة الرّابعة يكون المتعلّم قادرا على حلّ مسألة ذات دلالة بالنّسبة إليه تتضمّن أسئلة لا تستوجب الإجابة عن كلّ منها أكثر من مرحلتين وتتطلّب : 1- التصرّف في مقادير (مبالغ ماليّة، أطوال) في نطاق الأعداد الأصغر من 1000 000 وذلك بـ : * توظيف العمليّات الأربع علي الأعداد الصّحيحة الطّبيعيّة، عمليّة القسمة مقسومها ذو 5 أرقام وقاسمها ذو رقم واحد. * استعمال وحدات قيس الأطوال المدرجة في البرنامج 2- التصرّف في خاصيّات الأشكال الهندسيّة في : * رسم مستطيل أو مربّع اعتمادا على خاصيّات الأضلاع والزّوايا * حساب قيس محيط مضلّع. » (= **acquis de fin de 4ᵉ**, test diagnostique.)
**II- معايير التقييم ومؤشّراتها** : 1 التّأويل الملائم لمعطيات وضعيّة (آختيار المعطيات اللاّزمة واستعمالها مع آختيار العمليّات المناسبة ; الإجابة عن سؤال ذي مرحلتين) — 6 فرص ; 2 صحّة الحساب (إنجاز عمليّات : ضرب، جمع، طرح) — 6 فرص ; 3 الاستعمال الصّحيح لوحدات قيس السّعات — 3 فرص ; 4 استعمال خاصّيات الأشكال الهندسيّة (البحث عن محيط كل مضلّع ; رسم مستطيل / مربّع) — 6 فرص ; 5 المقارنة والتّعليل (في الحساب) / (في نظام القيس) — 4.

**p.173–174 — III- الإنتاج المرتقب (corrigé, lu à l'image)** :
- و1-1 : مداخيل بيع التذاكر بالمليم `4500 × 126 = 567 000` ; المداخيل الجمليّة بالمليم `567 000 + 185 000 = 752 000` (ملاحظة : « يمكن للمتعلّم إنجاز عمليّة واحدة »).
- و1-2 : ثمن الكتب بالمي `(11750 × 25) − 13750 = 280 000` (« يمكن للمتعلّم إنجاز عمليّتين منفصلتين »).
- و1-3 : كلفة كراء الكراسي `525 × 138 = 72450` ; المصاريف الجمليّة `280 000 + 264 000 + 72450 = 616 450`.
- و1-4 : « نعم كان المبلغ المجمّع كافيا لتسديد نفقات الحفل لأنّ `752 000 > 616 450` » ; « يبقى في صُنْدوق المنَظّمة بالمي `752 000 − 616 450 = 135 550` ».
- و2 : ليمون 1 دكل → **100** ; فراولو 5 ل → **50** ; برتقال 250 صل → **25** ; « نعم … لأنّ `175 > 160` ».
- و3 : الأب د م ق ك مستطيل **520 م** ; خالد د ج هـ ك مستطيل **220 م** ; أحمد أ ب ج د مربّع **100 م**.
- و4 : رسم المستطيل أ ب ج د / المربّع هـ ك ن ع / المستطيل س ص م ق (3 × مع 4).
- « توصيات خاصّة بالإصلاح » (verbatim) : « إذا أخطأ المتعلّم في اختيار العمليّة المناسبة لا يترتّب عن ذلك مؤاخذته في معيار صحّة الحساب، إذْ يقترح عليه العمليّات المستهدفة بالتقييم في اختيار تكميلي (3 عمليّات للإنجاز) لآتخاذ القرار المناسب في ضوئه. » — تأليف : فاروق الطرابلسي، عبد السلام بن عمارة (قرطاج).
- ⚠️ **Erreur du corrigé** : sur la figure (vérifiée à 200 dpi, 1 carreau = 10 م), le carré أ ب ج د a pour côté **50 م** ⇒ périmètre **200 م**, pas « 100 م ». Les deux autres valeurs sont justes (م د = 150 + 50 = 200 م → 2 × (200 + 60) = 520 ; 2 × (50 + 60) = 220).
- p.175–176 : grilles vierges « جدول تعيين الأخطاء » / « جدول إجمالي لنتائج تلاميذ القسم » (الاختبار القبلي (التوجيهي)).

#### B2. تقييم مكتسبات التّلاميذ في نهاية الثّلاثيّة الأولى — ديسمبر (p.177–184)
**Énoncés** :
- **السّند عدد 1 (p.177)** : « يملك فلاّح شابّ غابة نخيل بتوزر، قام السّنة الماضية بجني صابة التّمر وتصنيفها ثمّ تعليبها في 3 أنواع من الصّناديق كما يضبطها الجدول التّالي : باع الفلاّح الإنتاج معلّبا لتاجر جملة بـ **7 802 820** مليّما » (lu à 300 dpi). Tableau نوع التّمر / كمّيّة كلّ صنف / سعة الصّندوق بالكغ / ثمن الصّندوق بالمي : الصّنف الأوّل **1 طنّ و 8 كغ** · 12 · 24 480 ; الصّنف الثّاني **14 ق 40 كغ** · 15 · 21 000 ; الصّنف الثّالث **3 طن و 6 ق و 90 كغ** · 18 · 15 300. « مصاريفه كالآتي : . ثمن شراء الصّندوق الواحد فارغا : 200 مليّم . أجرة 8 عمّال قاموا بالجني والفرز والتّعليب لمدّة 15 يوما بـ 7 د في اليوم للعامل الواحد. . ديون متخلّدة بذمّته : 1570 د. »
  - التّعليمة عدد 1 : 1-1 « أتمّم تعمير الجدول التّالي استنادا إلى المعطيات المقدّمة » (نوع التّمر · كمّية كلّ صنف بالكغ · عدد الصّناديق اللاّزمة · ثمن بيع كلّ صنف بالمي) (مع 3, مع 2, مع 1, مع 2) ; « أنجز جميع العمليّات في هذا المكان » (cadre vide, p.178) ; 1-2 أبحث عن ثمن شراء الصّناديق اللاّزمة لتعليب صابة التّمر ; 1-3 أبحث عن أجرة العمّال أثناء مدّة الجني والفرز والتّعليب ; 1-4 أبحث عن الدّخل الصّافي لهذا الشّابّ (chacune مع 1, مع 2).
- **السّند عدد 2 (p.178)** : « لتطوير فلاحته وتنويع إنتاجه قرّر هذا الشّابّ إنشاء 3 بيوت مكيّفة لإنتاج الخضر فأعدّ لها رسما مصغّرا وقدّر كلفة البيت الواحد بـ 1275 د ». 2-1 « اتمم الرّسم المصغّر للبيوت المكيّفة الثّلاثة كما تصوّره الشّابّ بحيث يكون المستقيم (م) محور تناظر لكلّ منها » — figure sur quadrillage : 3 demi-silhouettes (1, 2, 3) posées sur l'axe horizontal (م) (mع 4).
- **p.179** : 2-2 « أختار سؤالا مناسبا من بين الأسئلة التّالية تتطلّب الإجابة عنه 3 مراحل ذهنيّة وأضع أمامه العلامة (×) » : ما ثمن بيع صابة التّمر ؟ / ما كلفة البيوت المكيّفة ؟ / هل مكّنه دخله الصّافي من بيع الصّابة من إنجاز مشروعه ؟ أعلّل إجابتي. (مع 5) ; 2-3 « أجيب عن السّؤال الّذي اخترته » (مع 5).

**Barème (p.179, lu à 200 dpi)** :
| مستوى التملّك | مع 1 | مع 2 | مع 3 | مع 4 | مع 5 (التميّز) |
|---|---|---|---|---|---|
| انعدام التملّك | 0 | 0 | 0 | 0 | 0 |
| تملّك دون الأدنى | 1 · 2 · 3 | من 0,5 إلى 3,5 | 0,5 | 0,5 | 1 · 2 |
| تملّك أدنى | 4 | 4 | 1 | 1 | 3 |
| تملّك أقصى | 5 · 6 | من 4,5 إلى 6 | 1,5 | 1,5 | 5 |
(Max = 6 + 6 + 1,5 + 1,5 + 5 = 20.)

**p.180 — الأداء المنتظر (verbatim)** : « في نهاية الثّلاثي الأوّل من السّنة الخامسة من التّعليم الأساسي يكون المتعلّم قادرا على حلّ مسألة ذات دلالة بالنّسبة إليه تتضمّن أسئلة لا تستوجب الإجابة عن كلّ منها أكثر من مرحلتين وتتطلّب : I– التّصرّف في مقادير (مبالغ ماليّة، سعات، أطوال، كتل) في نطاق الأعداد الصّحيحة الطّبيعيّة وذلك بـ : * توظيف العمليّات الأربع على الأعداد الصّحيحة الطّبيعيّة. * استعمال وحدات القيس المدروسة. II– التّصرّف في خاصّيات الأشكال الهندسيّة عند : * رسم صورة شكل على الشّبكة بآعتماد التّناظر المحوري. »
**معايير** : 1 التّأويل الملائم (اختيار المعطيات المناسبة ; اختيار العمليّة المناسبة ; الإجابة عن سؤال ذي مرحلتين) — 6 فرص ; 2 صحّة الحساب (جمع، طرح، ضرب، قسمة) — **12 فرصة** ; 3 الاستعمال الصّحيح لوحدات قيس الكتل : ط، ق، كغ — 3 فرص ; 4 رسم صورة شكل على الشّبكة باعتماد التّناظر المحوري — 3 فرص ; 5 « اختيار سؤال مناسب تتطلّب الإجابة عنه 3 عمليّات ذهنيّة والإجابة عنه » — 4 عتبات.

**p.181–182 — الإنتاج المرتقب** :
- 1-1 أحوّل : `1 ط، 8 كغ = 1008 كغ` ; `14 ق و 40 كغ = 1440 كغ` ; `3 ط و 6 ق و 90 كغ = 3 690 كغ` (3 × مع 3) ; صناديق : `1008 : 12 = 84` ; `1440 : 15 = 96` ; `3 690 : 18 = 205` ; ثمن البيع بالمي : `84 × 24 480 = 2 056 320` ; `96 × 21000 = 2 016 000` ; `205 × 15 300 = 3 136 500` ; العدد الجملي للصّناديق `84 + 96 + 205 = 385`.
- 1-2 الثمن الجملي للصّناديق بالمي `200 × 385 = 77000` (ou `(84 + 96 + 205) × 200 = 77000`).
- 1-3 `15 × 7 = 105` ; `105 × 8 = 840` د (ou `15 × 7 × 8 = 840`).
- 1-4 جملة المصاريف بالمي `77000 + 840 000 + 1570 000 = 2 487 000` ; الدّخل الصّافي بالمي `7 208 820 − 2 487 000 = 4 721 820` (variante en marge : « 2208820 − (77000 + 840000 + 1570000) = 4721820 » — coquille 2208820).
- 2-1 figure complétée : les 3 serres symétrisées par rapport à (م) (3 × مع 4).
- 2-2/2-3 السّؤال المناسب : « هل مكّنه دخله الصّافي من بيع الصّابة من إنجاز مشروعه ؟ » ; « 3 عمليّات ذهنيّة : اختيار السّؤال المناسب ; البحث عن ثمن البيوت المكيّفة ; الحكم والمقارنة » ; `1275 × 3 = 3 825` د ; « يمكّنه دخله الصّافي من إنجاز مشروعه لأنّ `4 721 820 مي > 3 825 000 مي` ».
- ⚠️ **Incohérence énoncé ↔ corrigé** : l'énoncé dit **7 802 820** مي, le corrigé utilise **7 208 820** (= somme 2 056 320 + 2 016 000 + 3 136 500). La bonne valeur est 7 208 820 (chiffres permutés dans l'énoncé).
- p.183–184 : grilles vierges (« نهاية الثلاثي الأوّل »).

#### B3. تقييم مكتسبات التّلاميذ في نهاية الثّلاثيّة الثّانية — مارس (p.185–197)
**Énoncés** :
- **الوضعيّة عدد 1 (40 دق) (p.185)** — السّند : « يملك فلاّح حقلا مكوّنا من 3 مناطق أقيسة مساحاتها مبيّنة بالجدول التّالي » : المنطقة عدد 1 : « أكبر من قيس مساحة المنطقة عدد 2 بـ 39,5 آر » ; المنطقة عدد 2 : « أصغر من قيس مساحة المنطقة عدد 3 بـ 24,5 آر » ; المنطقة عدد 3 : « 60 آر ». « – هذا الحقل مغروس أشجار برتقال بمعدّل شجرة في كلّ 50 م² . – بلغ إنتاج الشّجرة الواحدة أثناء موسم البرتقال في السّنة الماضية معدّل 6 صناديق يحوي الواحد 25 كغ. – توقّع الفلاّح في بداية الموسم الحالي أن يفوق إنتاج هذه السّنة إنتاج الموسم الفارط بمقدار الـ **1/5** . – كان إنتاج الفلاّح في هذا الموسم على النّحو التّالي » : طمسون **31,75** · كليمنتين **23,25** · مالطي **14,50** (كتلة الإنتاج بالق).
- **p.186–187 التّعليمات** : 1- « أتمّ تعمير الجدول الآتي وأعلّل حسابيّا » (قيس مساحتها بالآر / التعليل حسابيّا (العمليّة) / قيس مساحتها بالم²) (مع 1, مع 2, مع 3) ; 2- « أحدّد عدد أشجار البرتقال بهذا الحقل » (cadre « العمليّات وفقا للوضع العموديّ (ضروريّة) ») ; 3- « أحدّد كتلة إنتاج هذا الحقل في الموسم الماضي » ; 4- « أتمّ تعمير الجدول التّالي » : إنتاج الموسم الحالي · كتلة الإنتاج بالكغ (طمسون / كليمنتين / مالطي) (مع 3) ; 5- « هل حقّق إنتاج الموسم الحالي ما توقّعه الفلاّح في بدايته ؟ أعلّل إجابتي حسابيّا » (مع 5).
- **الوضعيّة عدد 2 (20 دق) (p.188)** : « تعمل مؤسّسة خاصّة كلّ يوم 8 ساعات منها 4 س و 45 دق أثناء الفترة الصّباحيّة. » التّعليمة : « أتمّ البيانات النّاقصة بهذه المعلّقة » — affiche : « مؤسّسة صوتيم للإنتاج — أوقات العمل — من 1 / 9 / 2004 إلى 30 / 6 / 2005 » ; « الفترة الصّباحيّة : من السّاعة …… إلى السّاعة 13 » ; « الفترة المسائيّة : من السّاعة 14 و 45 دق إلى السّاعة …… » (مع 1, مع 2) ; cadre « العمليّات وفقا للوضع العمودي (ضروريّة) ».
- **الوضعيّة عدد 3 (20 دق) (p.189)** : « في نطاق العناية بمداخل المدن تعتزم البلديّة إقامة نافورة بحوضين كلّ منهما في شكل مثلّث. أعدّ مهندس البلديّة تصميما لهذين الحوضين حيث : – الحوض أ ب ج داخل الحوض هـ ك ن – رؤوس أ ب ج تنتمي تباعا إلى محاور التّناظر في زوايا المثلّث هـ ك ن – يبعد كلّ رأس من رؤوس أ ب ج تباعا عن رؤوس هـ ك ن 2,5 صم. » التّعليمة : « أتمّ الرّسم لأحصل على التّصميم الّذي أعدّه المهندس » — figure : triangle isocèle هـ ك ن (sommet ن en haut, base ك–هـ), la bissectrice issue de ن déjà tracée (مع 4, مع 5).

**Barème (p.190, lu à 200 dpi)** :
| مستوى التملّك | مع 1 | مع 2 | مع 3 | مع 4 | مع 5 |
|---|---|---|---|---|---|
| انعدام التملّك | 0 | 0 | 0 | 0 | 0 · 0,5 |
| تملّك دون الأدنى | 1,5 · 3 · 4 | 0,25 · 0,5 · 0,75 / 1 · 1,5 (+ 1 case grisée) | 0,25 · 0,5 · 0,75 | 0,5 · 1 · 1,5 | 1 · 2 · 3 |
| تملّك أدنى | 5 | 2 | 1 | 2 | 4 |
| تملّك أقصى | 6,5 · 7,5 | 2,25 · 2,5 · 3 | 1,25 · 1,5 | 2,5 · 3 | 5 |
(Max = 7,5 + 3 + 1,5 + 3 + 5 = 20.) Verbatim : « * يحاط بدائرة داخل الجدول العدد المناسب لأداء المتعلّم بالنّسبة إلى كلّ معيار من معايير التّقييم الّتي تضمّنتها الوضعيّات الثّلاث. * تحتسب جميع النّقاط الّتي تحصّل عليها المتعلّم بصرف النّظر عن عدم بلوغه التملّك الأدنى في معيار أو أكثر من معايير الحدّ الأدنى ويتمّ التّنصيص في ملفّ التّلميذ على الأسباب الّتي أدّت إلى ذلك. »

**p.191 — الأداء المنتظر (verbatim)** : « في نهاية الثّلاثيّة الثّانية من السّنة الخامسة من التّعليم الأساسي يكون المتعلّم قادرا على حلّ مسائل ذات دلالة بالنّسبة إليه تتضمّن أسئلة لا تستوجبُ الإجابة عن كلّ منها أكثر من مرحلتين وتتطلّب : 1- التّصرف في مقادير (مبالغ ماليّة، سعات، أطوال، كتل، مدد زمنيّة) في نطاق الأعداد الصّحيحة الطبيعيّة والأعداد العشريّة والأعداد الّتي تقيس الزّمن وذلك بـ : أ- توظيف * العمليّات الأربع على الأعداد الصّحيحة الطبيعيّة. * عمليّتي الجمع والطّرح على الأعداد العشريّة. * عمليّتي الجمع والطّرح على الأعداد الّتي تقيس الزّمن. ب- التّصرّف في وحدات قيس الكتل ووحدات قيس المساحة 2- توظيف منصّف الزّاوية والدّائرة في إنجاز رسوم هندسيّة. » (cartouche : « توصيات التّمرير والإصلاح »)
**p.192 — معايير التّقييم** : 1 التّأويل الملائم (اختيار المعطيات / العمليّات المناسبة) — **6** = 3 (و1) + 3 (و2) ; 2 صحّة الحساب (العمليّات الأربع في ص.ط. ; الجمع والطّرح في العشريّة ; الجمع والطّرح على أعداد الزّمن) — **9** = 6 (و1) + 3 (و2) ; 3 الاستعمال الصّحيح لوحدات القيس (« إجراء تحويلات بين القنطار والطّنّ والكغ » ; « إجراء تحويلات بين وحدات قيس المساحات الفلاحيّة والمتر المربّع ») — 6 (و1) ; 4 توظيف خاصّيات الأشكال (« رسم منصّفات الزّوايا » ; « تحديد نقطة بعدها عن أخرى معلوم ») — 6 (و3) ; 5 الدّقّة (« الإجابة عن سؤال متعدّد المراحل (أكثر من مرحلتين) » → 4 عتبات (و1) ; « دقّة الرّسوم الهندسيّة » → عتبتان (و3)).
**p.193 — III- توصيات التّمرير (verbatim)** : « – ينجز الاختبار في حصّتين ذات 40 دق الواحدة – الحصّة 1 : الوضعيّة عدد 1 (40 دق) – الحصّة 2 : الوضعيّتان عدد 2 و3 (20 دق × 2) ■ يتمّ إصلاح الاختبار (الوضعيّات الثّلاث) استنادا إلى المعايير الموزّعة على بنودها ثمّ تتمّ حوصلة النّتائج في جدول إسناد الأعداد الوارد في آخر الاختبار (بعد الوضعيّة 3). ■ يدعى المتعلّمون إلى قراءة السّند في كلّ وضعيّة والإجابة عن التّعليمات في حدود الوقت المحدّد للإنجاز. »
**IV- الإنتاج المرتقب وتوصيات الإصلاح (p.193–194)** :
- و1-1 : المنطقة 2 `60 − 24,5 = 35,5` آر ; `35,5 آر = 3550 م²` ; المنطقة 1 `35,5 + 39,5 = 75` آر = `7500` م² ; المنطقة 3 `60 آر = 6000 م²`.
- و1-2 : مساحة الحقل `6000 + 3550 + 7500 = 17050` م² ; عدد الأشجار `17050 : 50 = 341`.
- و1-3 : عدد الصّناديق `341 × 6 = 2046` ; كتلة الموسم الماضي `2046 × 25 = 51150` كغ — توصية : « تقبل محاولة التّلميذ إذا استعمل عبارة عدديّة للإجابة عن السّؤال ».
- و1-4 : أحوّل `31,75 ق = 3175 كغ` ; `23,25 ق = 2325 كغ` ; `14,50 ق = 1450 كغ` (مع 3).
- و1-5 : `3175 + 2325 + 1450 = 6950` ; « لم يحقّق إنتاج الموسم الحالي ما توقّعه الفلاّح لأنّ `6950 كغ < 51150 كغ` » (mع 5).
- و2 : ساعة انطلاق العمل `13 − 4 س و 45 دق = 8 س و 15 دق` ; مدّة الفترة المسائيّة `8 س − 4 س و 45 دق = 3 س و 15 دق` ; ساعة انتهاء الحصّة المسائيّة `14 س و 45 دق + 3 س و 15 دق = 18 س`.
- و3 : figure — les trois bissectrices de هـ ك ن tracées au compas (arcs visibles), les points أ ب ج sur les bissectrices à 2,5 صم des sommets, triangle أ ب ج intérieur (mع 4, مع 5).
- **p.195 (verbatim)** « بالنّسبة إلى صحّة الحساب (المعيار عدد 2) – إذا أخطأ التّلميذ في التّأويل ولم يختر العمليّة المستهدفة بالتّقييم يقترح عليه في وقت لاحق اختبار دقيق يتضمّن هذه العمليّات وتحتسب نتائجها في جدول إسناد الأعداد (وذلك في نطاق الفصل بين المعايير). يقيّم المعيار عدد 1 مفصولا عن المعيار عدد 2 – المعيار عدد 1 ← اختيار المعطيات والعمليّات المناسبة للإجابة عن السّؤال المطروح – المعيار عدد 2 ← صحّة الحساب (إنجاز العمليّات). – إذا أخطأ التّلميذ في اختيار المعطيات وكانت العمليّة الّتي اختارها تسمح بتقييم المعيار عدد 2 يقع اعتبارها من بين الفرص المقرّرة لهذا المعيار. »
- ⚠️ Corrigé de و1-5 : la donnée « 1/5 » n'est jamais exploitée (comparaison directe 6950 / 51150) ; et un rendement « 6950 كغ » face à « 51150 كغ » laisse penser à une unité erronée dans l'énoncé (en tonnes, 69 500 kg > 51 150 × 6/5 = 61 380 kg). À ne pas reprendre tel quel.
- p.196–197 : grilles vierges (« الثلاثي الثاني »).

#### B4. الاختبار في الرياضيات — جوان (fin de 5ᵉ) (p.198–206)
**Énoncés** :
- **الوضعيّة عدد 1 (p.198)** : « شرى فلاّح قطعة أرض فلاحيّة في شكل مستطيل بُعداه بالم **85,2** و **66,25** بحساب **2,6 د** للمتر المربّع الواحد. ودفع **3/100** من ثمن شرائها لتسجيلها بدفاتر الملكيّة العقاريّة. قام الفلاّح بتسييج أرضه فتطلّب ذلك شراء الموادّ التّالية : * 33 لفيفة من السّلك الحديدي بـ 33,750 د اللّفيفة الواحدة * 126 عمودا بـ **1/5** ثمن لفائف الأسلاك. * موادّ أخرى مختلفة ثمنها ضعف ثمن الأعمدة. * باب بـ 204 د. وبلغت أجرة اليد العاملة **1/4** ثمن شراء هذه الموادّ. » التّعليمات : 1- أحدّد ثمن شراء الأرض. 2- أحدّد ثمن كلفة الأرض قبل تسييجها. 3- أثبت أنّ ثمن شراء الأعمدة بلغ 222,750 د 4- أحدّد ثمن شراء الموادّ الأخرى. 5- أحدّد ثمن كلفة الأرض مسيّجة. (chacune مع 1, مع 2 ; مع 5 global).
- **الوضعيّة عدد 2 (p.199)** : « يشتغل عمّال مؤسّسة صناعيّة خلال فصل الصّيف 5 أيّام في الأسبوع حسب التّوقيت التّالي : من يوم الأثنين إلى يوم الخميس * من السّاعة 7 صباحا إلى السّاعة 15 و30 دق تتخلّل هذه الفترة آستراحة بـ 45 دق ; الجمعة : من السّاعة 7 و30 دق إلى السّاعة 13 و15 ق » ; « أحدّد مدّة العمل الفعلي لعمّال المؤسّسة : أ – في كلّ من الأيّام الأربعة الأولى من الأسبوع. ب– في كلّ يوم جمعة. ج– في الأسبوع. » (مع 1, مع 2).
- **الوضعيّة عدد 3 (p.199)** : « قال فلاّح : أملك 3 قطع من الأرض أقيسة مساحاتها 6,4 هآ ، 0,64 هآ، 6,4 آر وأبعادها مبيّنة بالجدول التّالي » : 1 مستطيل الطّول 40 والعرض 16 ; 2 مربّع الضّلع 80 ; 3 مستطيل الطّول 400 والعرض 160 (بالمتر). « أكتب أقيسة المساحات الّتي قدّمها الفلاّح في المكان المناسب من الجدول التّالي وأعلّل إجابتي » (قيس المساحة … لأنّ …) (مع 4, مع 3).
- **الوضعيّة عدد 4 (p.200)** : « باب غرفة أحمد مستطيل الشّكل يتضمّن هذا الباب 3 أطباق بلّوريّة أشكالها مبيّنة بالجدول » : أ ب ج د مستطيل ; هـ ك ن ع مربّع ; س ص م ق مستطيل. « المستقيم ل حامل لأحد قطري كلّ منها. أتمّ رسم أشكال الأطباق البلّوريّة في هذا الباب. » — figure : sur la droite (ل), trois diagonales posées ([د ب], [هـ ن], [س م]) avec un sommet au-dessus pour chacune (أ, ك, ص) reliés aux extrémités (mع 4, مع 5).

**جدول إسناد الأعداد (p.200, lu à 200 dpi)** :
| مستوى التملّك | مع 1 | مع 2 | مع 3 | مع 4 | مع 5 |
|---|---|---|---|---|---|
| انعدام التملّك | 0 | 0 | 0 | 0 | 0 · 0,5 |
| تملّك دون الأدنى | 1 · 2 · 3 · 4 | 0,25 · 0,50 · 0,75 · 1 · 1,25 / 1,50 · 1,75 · 2 · 2,25 | 1 | 0,5 · 1 · 1,5 | 1 · 1,5 · 2 · 2,5 |
| تملّك أدنى | 4,5 | 2,5 | 1 | 2 | 3 · 4 |
| تملّك أقصى | 5 · 5,5 · 6 | 2,75 · 3 · 3,25 · 3,50 · 4 | 2 | 2,5 · 3 | 5 |
(Max = 6 + 4 + 2 + 3 + 5 = 20.)

**p.201 — الأداء المنتظر (verbatim)** : « في نهاية السّنة الخامسة من التّعليم الأساسي يكون المتعلّم قادرا على حلّ مسائل ذات دلالة بالنسبة إليه تتضمّن أسئلة لا تستوجب الإجابة عن كلّ منها أكثر من مرحلتين وتتطلّب : * توظيف العمليات الأربع في مجموعة الأعداد الصّحيحة الطّبيعيّة ومجموعة الأعداد العشريّة * توظيف عمليّات الجمع والطّرح والضّرب على الأعداد الّتي تقيس الزّمن * آستعمال وحدات القيس المدروسة. * توظيف خاصّيات الأشكال الهندسيّة عند رسم مستطيل و/ أو مربّع آستنادا إلى خاصّيات القطرين وحساب مساحات أشكال مركّبة منهما »
**معايير** : 1 التّأويل الملائم (« اختيار المعطيات وآستعمالها مع اختيار العمليّات المناسبة في الحساب وفي الأعداد الّتي تقيس الزّمن ») — 8 فرص ; 2 صحّة الحساب (« إنجاز عمليّات : ضرب وقسمة وجمع ») — **15 فرصة** ; 3 الاستعمال الصّحيح لوحدات قيس الأطوال (« إجراء تحويلات متعلّقة بأنظمة القيس ») — 3 فرص ; 4 (« ربط أشكال هندسيّة بمساحاتها » ; « رسم أشكال هندسيّة ») — 6 فرص ; 5 الدّقّة (« آختصار التّمشّي (استعمال عبارة عدديّة ذات عمليّتين) » ; « دقّة الرّسوم الهندسيّة ») — 8 عتبات.

**p.202–204 — الإنتاج المرتقب** :
- و1-1 : `85,2 × 66,25 = 5644,5` م² ; `5644,5 × 2,6 = 14675,7` د. → **produit décimal × décimal** au programme d'évaluation de fin d'année.
- و1-2 : `3 × 14675,7 / 100 = 440,271` ; `14675,7 + 440,271 = 15115,971`.
- و1-3 : `33,750 × 33 = 1113,750` ; `1113,750 : 5 = 222,750`.
- و1-4 : `222,750 × 2 = 445,5`.
- و1-5 : أجرة اليد العاملة `445,5 : 4 = 111,375` ; ثمن كلفة الأرض مسيّجة `15115,971 + 1113,750 + 222,750 + 445,5 + 111,375 + 204 = 17213,346` — ملاحظة : « تسند نقاط التميّز لكلّ متعلّم اختصر التّمشّي باستعمال عبارة عدديّة ذات عمليّتين ».
- ⚠️ L'énoncé dit « أجرة اليد العاملة 1/4 ثمن شراء هذه الموادّ » (= toutes les matières : 1113,750 + 222,750 + 445,5 + 204 = 1986 د → 496,5 د), le corrigé prend 1/4 des seules « موادّ أخرى » (445,5). Incohérence de la source.
- و2 : أ) `(15 س و30 دق − 7 س) × 4 − (45 دق × 4) = 31 س` ; ب) `13 س و15 دق − 7 س و30 دق = 5 س و45 دق` ; ج) `31 س + 5 س و45 دق = 36 س و45 دق` (× d'une durée par un entier).
- و3 : `40 × 16 = 640` ; `80 × 80 = 6400` ; `400 × 160 = 64000` (م²) ; « القطعة الأولى : 6,4 آر لأنّ 640 م² = 6,4 آر ; القطعة الثّانية : 0,64 هآ لأنّ 6400 م² = 0,64 هآ ; القطعة الثالثة : 6,4 هآ لأنّ 64000 م² = 6,4 هآ ».
- و4 (p.204) : figure — pour chaque forme, cercle de diamètre la diagonale posée sur (ل), sommets opposés obtenus par arcs (rectangle أ ب ج د, carré هـ ك ن ع, rectangle س ص م ق) ; ملاحظات : « – يمكن للمتعلّم أن يرسم الأشكال باستعمال الكوس والمسطرة – يمكن للمتعلّم استعمال البركار والمسطرة ».
- p.205–206 : grilles vierges (« الثلاثي الثالث (جوان) »).

#### p.207 — فهرس الكتاب (guide entier) : 1 المقدّمة 3 · 2 القسم النظري التربوي 6 · 3 القسم النظري العلمي 32 · 4 القسم العملي 88. — p.208 : page blanche.

---

## 10. Cahier `102509` « كرّاس الرّياضيّات » (p.1–30)

Le cahier reprend la **numérotation des leçons du manuel** (cartouche bleu = n° de leçon) ; numéros d'exercices = ceux du manuel (« التمرين عدد : 8ج » = exercice 8ج de la leçon). Seuls les exercices qui exigent un support (grille, tableau, figure) y figurent. ⚠️ **Pagination (R-7)** : les pages du cahier citées ici sont celles **imprimées en bas de page du cahier, = pages du PDF** ; le manuel, lui, renvoie au cahier avec un **décalage constant de 3** (« ص 2 » → p.5, « ص 15 » → p.18, « ص 20 » → p.23, « ص 25 » → p.28, « ص 27 » → p.30) — un renvoi du manuel se lit donc page + 3 ; les « renvois » du §7 recopient la page imprimée dans le manuel. Correspondance pages manuel : leçons ≥ 24 d'après la table p.168 ; leçons 12–22 **déduites** de l'ordre (12 p.35, 13 p.39, 14 p.42, 17 p.51, 19 p.55, 20 p.57, 22 p.63) — la brief notait « 13? p.35 » : le cahier montre que p.35 = **leçon 12** (قسمة على عدد ذي رقمين).

- **p.1–2** : pages blanches. **p.3** : titre — « الجمهوريّة التّونسيّة · وزارة التّربية · كرّاس الرّياضيّات · السنة الخامسة من التعليم الأساسي · التّأليف : الباجي القروي، حسين المسلمي، البشير البرثاوي، توفيق البدوي · التّقييم : فتحي الفخفاخ، الطاهر الدرثاع[?] · المركز الوطني البيداغوجي ». **p.4** : « جميع الحقوق محفوظة للمركز الوطني البيداغوجي ».
- **p.5** :
  - **Leçon 1 « أكوّنُ الأعدادَ ذاتَ 7 أرقام فأكثرَ وأكتبُها وأقرؤُها »** · → `01-grands-nombres` — تمرين 8ج : « أكتبُ الأعدادَ الّتي تَحصّلَ عَلَيْها الْعَمّ «مسك» على الجَدْول » ; tableau de numération à **4 أقسام** : قسم الوحدات البسيطة · قسم الآلاف · قسم الملايين · **قسم المليارات**, chacun آ / ع / مآ (12 colonnes). ⇒ classe des **milliards** au programme.
  - **Leçon 2 « أحدّد إحداثيّات عقدة على الشّبكة »** · → **AUCUN (lacune : repérage sur quadrillage)** — « التّمارين عدد : 1-2-3-4-5-6 » ; grille à 4 directions (أمام / وراء / يمين / شمال, graduées 0–9). Points lus : ت (9 شمال، 7 أمام), أ (7 شمال، 6 أمام), ما (3 شمال، 7 أمام), و (4 شمال، 4 أمام), ع (8 شمال، 3 أمام).
- **p.6** :
  - Leçon 2, تمرين 8 : même grille, أ (4 يمين، 1 أمام), ب (2 شمال، 1 أمام). « أعيّن باللّون الأحمر عقدة «ج» بحيث يكون المثلّث أ ب ج قائم الزّاوية في «أ». أحسب مساحة هذا المثلّث متّخذا تربيعة الشّبكة وحدة قيس. أغيّر موقع «ج» بحيث أتحصّل على أصغر مساحة ممكنة لهذا المثلّث ثمّ أحسب مساحته بنفس الوحدة السّابقة. » ⇒ **aire d'un triangle rectangle en carreaux** (à rapprocher de l'exclusion « aire du triangle » de la fiche).
  - **Leçon 4 « أقارنُ الأعدادَ ذاتَ 7 أرقام فأكثرَ وأرتّبُها »** · → `01-grands-nombres` — تمرين 3أ : « أتمّ في كلّ مرّة بالقطاع المناسب وأعلّل إجابتي : – قطاع …… يستهلك أكبر كمّيّة من المياه الجوفيّة العميقة لأنّ …… – قطاع …… يستهلك أصغر كمّيّة … » (données dans le manuel).
- **p.7** :
  - Leçon 4, تمرين 4أ : « بلغت الصّادرات / الواردات أكبر / أصغر قيمة خلال شهر …… لأنّ …… » (données au manuel).
  - **Leçon 5 « أتدرّب على حلّ المسائل »** · → `01-grands-nombres` + données (lecture de tableau) — تمرين 1ج : « سجّل الإنتاج أكبر انحدار سنة …… مقارنة بالسّنة السّابقة لها مباشرة وذلك بما قدره …… قرص » / « أكبر تطوّر سنة …… » ; تمرين 1د : tableau « عدد الأقراص المنتجة سنة 1995 / سنة 2000 » × « بحساب القرص / بحساب المائة قرص / بحساب الألف قرص » ; تمرين 2ج : tableau السّنوات 1995 → 2001 × « الإنتاج بحساب الكغ » / « التّرتيب ».
- **p.8** :
  - Leçon 5, تمرين 2و : « أرسم الخطّ البيانيّ الّذي يرمز إلى تغيّر الإنتاج من سنة إلى أخرى على الشّبكة المقترحة ثمّ أسجّل ملاحظاتي وأعرضها على زملائي » — repère : ordonnée « الإنتاج بالكيلوغرام » graduée 9 → 19, abscisse « السّنوات » 94 … 02. ⇒ **graphique (courbe) statistique → AUCUN (lacune : données/statistique)**.
  - **Leçon 6 « أرسمُ صورةَ شكلٍ على الشّبكة باستعمال التّناظر المحوري »** · → `12-symetrie` — التّمرين عدد 1 و2 : triangle « قصر الغول » أ (7 شمال، 7 أمام), ب (7 شمال، 3 أمام), ج (4 شمال، 6 أمام) ; « أ- أرسم الصّورة الأولى للقصر وأرمز إليها بـ أ₁ب₁ج₁. ب- أكتب إحداثيّات رؤوس هذه الصّورة. ج- أقارن الشّكلين. د- أتمّ تعمير الجدول : إحداثيّات رؤوس الأصل أ( , ) ب( , ) ج( , ) / إحداثيّات رؤوس الصّورة أ₁( , ) ب₁( , ) ج₁( , ) ».
- **p.9** : Leçon 6, تمرين 3 : grille, segment [س ص] avec س (2 يمين، 4 أمام), ص (8 يمين، 9 أمام), point ق (7 يمين، 4 وراء) (consigne au manuel). تمرين 4 : figure 1 (flèche/maison, quadrant أمام–شمال) et figure 2 (pentagone en chevron, quadrant وراء–يمين) — à symétriser.
- **p.10** : Leçon 6, تمرين 5 : grille, polygone (quadrant أمام–شمال, sommets marqués ج… د) et polygone س ص … ق … ت (quadrant وراء–يمين). تمرين 9 : « أتمّ رسم الأشكال الّتي ستحصل عليها أمل في أماكنها من غطاء المكتب » — quadrillage avec un motif rouge (flèches/croix) à reproduire (frise par symétries).
- **p.11** :
  - **Leçon 7 « أوظّفُ الجمعَ والطّرحَ والضّربَ على الأعدادِ الصّحيحةِ الطّبيعيّة »** · → (opérations sur entiers : pas de chapitre dédié ; `05`/`04` ne traitent que les décimaux) — تمرين 6أ : « أكتبُ في كلّ مرّة عدد القطع النّقديّة أو الأوراق الماليّة للحصول على المبلغ المالي » : colonnes ألف دينار · عشرة آلاف دينار · مائة ألف دينار ; lignes : قطع من فئة 1 د · أوراق من فئة 10 د · قطع من فئة 5 د · أوراق من فئة 20 د.
  - **Leçon 8 « أوظّفُ القسمةَ على الأعدادِ الصّحيحةِ الطّبيعيّة »** · → `06-division` — تمرين 3ج : « أستثمر الجدول السّابق لإتمام ما يلي على كرّاس الرّياضيّات » : tableau vide المقسوم · القاسم · خارج القسمة · باقي القسمة · الكتابة المناسبة (6 lignes).
- **p.12** — **Leçon 10 « أوظّفُ مكتسباتي وأقيّمها »** · → `11-geometrie` (repérage) — تمرين 3 : « أمثّل على الشّبكة مستطيلا أ ب ج د إحداثيّات رؤوسه على التّوالي : أ(8 يمين، 6 أمام) / ب(3 يمين، 6 أمام) / ج(3 يمين، 3 أمام) / د(……، ……) » ; grille 0–12 × 0–12. **جدول التّقييم عدد 1** : « أنجزُ المسألة الثّالثة تدريجيّا وأقيّم مستوى نجاحي في » (+ / ± / −) : اختيار المعطيات المناسبة · اختيار العمليّات المناسبة للإجابة عن سؤال · بناء الحلّ اللّفظيّ (التّخطيط للحلّ) · إجراء عمليّات التّحويل · إجراء عمليّات القسمة · إجراء عمليّات الضّرب · تحديد عقدة على الشّبكة انطلاقا من إحداثيّاتها.
- **p.13** :
  - **Leçon 12 « أنجزُ عمليّةَ القسمةِ على عددٍ ذي رقمين »** · → `06-division` — تمرين 6 : (المقسوم · القاسم · الخارج · الباقي · الكتابة المناسبة) : 20384 · 98 · …… · 0 ; 2185 · …… · 87 · 10 ; 300659 · 60 · …… · 59 ; …… · 19 · 2075 · 17.
  - **Leçon 13 « أتصرّفُ في وحداتِ قيسِ الكتلِ : القنطارُ والطّنُّ »** · → `08-mesure-grandeurs` — تمرين 2ج : « أكتبُ هذه الوحدات على الجدول » : tableau 4 colonnes, « كغ » donné, 3 à compléter.
  - **Leçon 14 « أتعرّفُ الدّائرةَ والقرصَ الدّائريّ »** · → `11-geometrie` — التّمرين عدد 1 و2 : quadrillage avec axe (س), hexagone 1, triangle 3, points أ ب ج د هـ, « قاعدة العلم » ; « 1) أرسمُ الحوضَيْن 2 و4 المناظريْن على التّوالي للحوضَيْن 1 و3. 2) أ- أتمّ رسم الشّكل الّذي أتوقّعه لهذه القاعدة وأقدّم نوعه لأصدقائي. ج- ألوّن جميع النّقاط الّتي يمكن أن تكون مواقع لهذه النّبتات. » (symétrie + lieu de points à distance donnée = disque).
- **p.14** :
  - **Leçon 17 « أنجزُ عمليّةَ قسمةٍ على عددٍ ذي 3 أرقامٍ فأكثرَ »** · → `06-division` — تمرين 4 : « في الجدول التّالي عمليّات قسمة في مجموعة الأعداد الصّحيحة الطّبيعيّة * أعمّر فراغات الجدول » : 227 500 · 1 300 · …… · …… ; 31 889 · …… · 107 · 3 ; …… · 4 028 · 205 · 9 ; 49 689 · …… · 903 · …… (diviseurs à **4 chiffres**).
  - **Leçon 19 « أوظّفُ الدّائرةَ في البناءاتِ الهندسيّةِ »** · → `11-geometrie` — تمرين 6 : « ألاحظ الرّسم وأواصل رسم الإفريز ثمّ ألوّنه » : frise de cercles de même rayon centrés sur une droite, losanges inscrits aux intersections.
- **p.15** — **Leçon 20 « أرسمُ المستقيماتِ المتعامدةَ والمستقيماتِ المتوازيةَ »** · → `11-geometrie` — تمرين 2 : « تريد أمل أن تقتطع شريطا من ورقة فرسمت حافته الأولى (س) والنّقطة «أ» الّتي تنتمي إلى حافته الثّانية (ع) … أساعد أمل على رسم الحافة الثّانية للشّريط باستعمال المسطرة والبركار فقط. أقدّم لأصدقائي الطّريقة الّتي اعتمدتها » (sur la figure le point est noté **«م»**, pas «أ»). تمرين 3 : « يريد ضياء رسم مستقيم (س) في كلّ حالة دون استعمال الكوس » : I (س) عموديّ على (ع) ; II (س) عموديّ على (ع) ويمرّ من «ج» (ج hors de (ع)) ; III … ويمرّ من «ج» (ج sur (ع)). تمرين 4 : « تريد أمل رسم مستقيم (س) … دون استعمال الكوس » : I (س) موازٍ لـ(ع) ; II موازٍ لـ(ع) ويمرّ من «ج» ; III موازٍ لـ(ع) ويبعد عنه 3 صم. « أتثبّت من صحّة كلّ رسم باستعمال المسطرة والكوس ».
- **p.16** :
  - **Leçon 22 « أوظّفُ مكتسباتي وأقيّمها »** — **جدول التّقييم عدد 2** (« أنجز المسألة الأولى ») : اختيار المعطيات · اختيار العمليّات · بناء الحلّ اللّفظيّ · إجراء عمليّات التّحويل · إجراء عمليّات القسمة · إجراء عمليّات الجمع والطّرح والضّرب.
  - **Leçon 24 « أتعرّفُ سلسلتيْن من الأعدادِ الصّحيحةِ الطّبيعيّةِ المتناسبةِ طردًا »** (manuel p.66) · → `10-proportionnalite-pourcentage` — تمرين 1 « أتمّ الأعداد النّاقصة » (deux rangées liées par des flèches vers des bulles d'opérateur ; par colonne de droite à gauche : (. , 30) (120 , .) (. , 70) (180 , .) (60 , 20) (. , 50) (270 , .) — rapport ×3/÷3). تمرين 2 « أتمّ تعمير الجدول بأكثر من طريقة » : المداخيل المجنيّة من السّفرات بالدّينار 30 · …… · 60 · …… · 120 · …… · 20 ; عدد المسافرين المنقولين في أيّام متعاقبة 15 · 45 · …… · 50 · …… · 40 · …… ; « ألاحظ الجدول وأستنتج ». تمرين 3أ : ثمن البيض بالمي 190 · …… · …… · …… · 760 · …… ; عدد البيضات …… · 6 · 4 · 3 · …… · 7.
- **p.17** :
  - **Leçon 25 « أكوّنُ الأعدادَ الكسريّةَ وأكتبُها وأقرؤُها »** (p.70) · → `07-fractions` — تمرين 2أ : « ألاحظ نسخة من ورقة التّحكيم وأعمّر البيانات النّاقصة بها » : jeux (الجولة الأولى / الثّانية / النّتائج النّهائيّة × عدد المحاولات الصّائبة / الخاطئة) : أمل 1 (صائبة ج1) … 3 (خاطئة ج2) ; زينب …, 1 (خاطئة ج1), 4 (صائبة ج2) ; فتحي 2 (صائبة ج1), 1 (خاطئة ج2) ; سامي 4 (خاطئة ج1), 1 (صائبة ج2) ; ضياء 1 (صائبة ج1), 6 (خاطئة ج2) [positions lues sur l'image]. تمرين 2ج : tableau « نسبة عدد المحاولات الصّائبة إلى عدد المحاولات في الجولة الأولى / الثّانية / في هذه المقابلة » pour أمل، زينب، فتحي، سامي، ضياء (fraction = rapport).
  - **Leçon 27 « أتصرّفُ في وحداتِ قيسِ المساحةِ : المترُ المربّعُ وأجزاؤُه »** (p.76) · → `09-perimetre-aire` — تمرين 3 « أكتب القيس في كلّ مرّة بالجدول أو خارجه » : tableau م² · دسم² · صم² · مم² (chacun آ/ع) : ligne 1 : 3 7 en صم² (→ 37 صم²) ; ligne 2 : 84 م² ; ligne 3 : 2 (صم² آ) 3 7 (مم²) (→ 237 مم²) ; ligne 4 : 385 م² (R-7 : le manuel p.77 imprime « 385 دسم² » pour la même ligne — écart entre les deux sources, à trancher [?]) ; ligne 5 : 2 (م² آ) 1 0 (دسم²) 0 0 (صم²) (→ 21 000 صم²).
- **p.18** :
  - **Leçon 28 « أتصرّف في وحدات قيس المساحة : المتر المربّع ومضاعفاته »** (p.80) · → `09-perimetre-aire` — تمرين 2 : tableau « م² | ---- | ---- | ---- » avec arcs de conversion (bulles ×/÷ 100, 10 000, 1 000 000) : « أضع وحدات القيس الّتي وجدتها في أماكنها من الجدول ثمّ أبحث عن مختلف العلاقات بينها ».
  - **Leçon 30 « أرسم الزّوايا وأقيسها »** (p.84) · → **AUCUN (lacune : angles)** — تمرين 6 : « أتمّ تعمير فراغات الجدول » : (الزّاوية [أب، أج] / المتمّمة / المكمّلة) par colonne : 75° · …… · …… ; …… · 32° · …… ; …… · …… · 120° ; 45° · …… · …… ; …… · 19° · …… ; …… · …… · 90°. ⇒ **angles complémentaires (المتمّمة) et supplémentaires (المكمّلة)** au programme.
  - **Leçon 32 « أتصرّف في وحدات القيس الفلاحيّة »** (p.90) · → `09-perimetre-aire` / `08-mesure-grandeurs` — تمرين 2 : tableau كم² · هم² · دكم² · م² avec ligne « ---- » (noms agraires à placer) et arcs de conversion.
- **p.19** :
  - **Leçon 34 « أوظّف مكتسباتي وأقيّمها »** — **جدول التّقييم عدد 3** (« أنجز المسألة الثّانية ») : رسم مكوّنات الشّكل الهندسيّ · اختيار المعطيات · اختيار العمليّات المناسبة · بناء الحلّ اللّفظيّ · إجراء العمليّات المناسبة.
  - **Leçon 36 « أكوّن الأعداد العشريّة وأكتبها وأقرؤها »** (p.98) · → `02-nombres-decimaux` — تمرين 7 « أعمّر فراغات الجدول » (العدد · عدد أعشاره · عدد أجزائه المائويّة · عدد أجزائه الألفيّة) : 27,452 · …… · 2745 · …… ; …… · 30 · 308 · 3089 ; 675,98 · …… · …… · …… ; …… · 10 · 101 · 1010. تمرين 8 « أكتب الأعداد العشريّة التّالية بالأرقام » : صفر فاصل ثلاثمائة وعشرون ; أربعة فاصل صفر سبعة ; عشرة فاصل صفر واحد ; ثمانية وخمسون فاصل اثنان وثلاثون ; أربعة وعشرون فاصل صفر تسعة ; أربعون فاصل تسعة وسبعون.
- **p.20** :
  - **Leçon 37 « أفكّك الأعداد العشريّة وأركّبها »** (p.102) · → `02-nombres-decimaux` — تمرين 5أ « أركّب الجزء العشري مع الجزء الصّحيح » : `0,315 ل + 6 ل` ; `0,405 دكغ + 28 دكغ` ; `0,05 هم + 15 هم`. تمرين 5ب : `0,002 ل + 0,05 ل + 0,4 ل + 8 ل` ; `0,009 كغ + 0,05 كغ + 0,1 كغ + 3 كغ` ; `0,007 م + 0,05 م + 0,3 م + 25 م` ; `0,007 كغ + 0,05 كغ + 6 كغ` ; `0,005 كم + 0,80 كم + 7 كم` ; `0,007 ط + 9 ط` (résultat « ……,…… »).
  - **Leçon 38 « أقارن الأعداد العشريّة وأرتّبها »** (p.105) · → `03-comparaison-decimaux` — تمرين 2 « أتأمّل الجدول وأكمل الجمل » (moyennes trimestrielles, tableau au manuel) : meilleur au 1ᵉʳ ثلاثي ; plus faible au 2ᵉ ; moyenne « محصور بين 15,089 و15,091 » au 3ᵉ ; meilleur total ; « ترتيب التّلاميذ تفاضليّا حسب المعدّل السّنوي 1)…4) ».
- **p.21** :
  - Leçon 38, تمرين 5 : plus grand garçon / plus petite fille / plus grande et plus petite masse (garçon, fille) — données au manuel. تمرين 6 : cours du الأورو، الدّولار الأمريكي، الجنيه الإسترليني (« أدنى سعر »، « أقصى سعر »، « أغلى عملة لسنة 2001 »، comparaison 2001/2000).
  - **Leçon 39 « أتدرّب على حلّ المسائل »** (p.108) — تمرين 2 : « أكتبُ درجات الحرارة القصوى لهذه المحطّات. إحصائيّات سنة 2001 من المعهد القومي للإحصاء » : طبرقة، تالة، سليانة، قليبية، صفاقس، القيروان، جربة، قابس، تطاوين، البرمة (données au manuel).
  - **Leçon 40 « أتصرّف في الأعداد العشريّة »** (p.110) · → `03-comparaison-decimaux` — تمرين 7 : jour où les trois vaches ont donné la plus grande / la plus petite quantité de lait (« لأنّ … »).
- **p.22** :
  - Leçon 40, تمرين 8 : exportations (زيت الزّيتون، التّمور، النّفط الخام), plus grand / plus petit revenu, « المنتوج الّذي سجّل أصغر مدخول سنة 1999 », « سجّل مجموع الصّادرات أكبر مدخول خلال سنة … », « سنة 2000 سجّل منتوج النّفط الخامّ …… مدخول ».
  - **Leçon 42 « أتدرّب على حلّ المسائل »** (p.117) · → `10-proportionnalite-pourcentage` — تمرين 2 « يمثّل الجدول التّالي سلسلتين من الأعداد المتناسبة طردًا » : عدد المعاطف 9 · 6 · 2 · 4 · 5 · 7 · 3 · 8 · المجموع ; « معدّل طول القماش المستهلك من نفس النّوع بالم » : …… sauf **5 → 11,25** et **3 → 6,75** (coef. 2,25 ; décimaux).
  - **Leçon 43 « أتصرّف في وحدات قيس الزّمن : السّاعة – الدّقيقة – الثّانية »** (p.118) · → **AUCUN (lacune : mesure du temps)** (au mieux `08-mesure-grandeurs`) — تمرين 7 : « يمثّل الجدول الموالي المسافات الّتي تقطعها طائرة تطير بسرعة الصّوت في مدد زمنيّة محدّدة » : (المدّة / المسافة) : 1 دق / …… ; …… / 402 كم ; نصف س / 603 كم ; …… / 335 م ; 2 س ونصف / …… ; …… / 1206 كم.
- **p.23** :
  - **Leçon 46 « أوظّف مكتسباتي وأقيّمها »** — **جدول التّقييم عدد 4** (« المسألة الأولى ») : اختيار المعطيات · اختيار العمليّات · بناء الحلّ اللّفظيّ · إجراء عمليّات التّحويل · **حساب قيم الأعداد الكسريّة المعروضة** · إجراء عمليّات الجمع والطّرح والقسمة.
  - **Leçon 48 « أنجز عمليّة ضرب عدد عشري في آخر صحيح »** (p.128) · → `05-multiplication-decimaux` — تمرين 8 : « المبلغ المستبدل بالأورو 1 · 5 · 10 · 9 · 6 · 15 · 45 » → « المبلغ المتحصّل عليه بالدّينار » (taux au manuel).
  - **Leçon 50 « أنجز عمليّات الجمع والطّرح والضّرب في مجموعة الأعداد العشريّة »** (p.134) · → `05-multiplication-decimaux` / `10-proportionnalite-pourcentage` — تمرين 8 « سلسلتين من الأعداد المتناسبة طردًا » : عدد السّيّارات المبيعة 9 · 2 · 7 · 5 · 3 · 8 · 4 ; ثمن البيع بحساب الألف دينار : …… · **23,500** · …… · …… · **35,250** · …… · …… (coef. 11,750).
- **p.24** :
  - **Leçon 52 « أقسم عددا عشريّا على عدد صحيح طبيعيّ »** (p.138) · → `06-division` — تمرين 7 « أعمّر فراغات الجدول » : (كمّيّة الزّيت المنتجة بالدّكل · معدّل كمّيّة الزّيت المتحصّل عليها من شجرة واحدة بالدّكل · ثمن بيع الدّكل الواحد بالدّينار · ثمن بيع كمّيّة الزّيت) : السّنة 1 : 122,5 · …… · 32,200 · …… ; السّنة 2 : 115,5 · …… · 35,500 · …… ; السّنة 3 : 129,5 · …… · 27,400 · …… (nombre d'arbres au manuel ; la dernière colonne = **décimal × décimal**, ex. 122,5 × 32,200).
  - **Leçon 53 « أرسم كلاّ من المستطيل والمربّع استنادا إلى القطرين ومحاور التّناظر »** (p.141) · → `11-geometrie` / `12-symetrie` — تمرين 3 « أجيب بكتابة (نعم أو لا) » : مستطيل / مربّع × خاصّيات القطرين (متقايسان · متقاطعان في منتصفيهما · متعامدان) × محاور التّناظر (عددها 2 · عددها 4).
- **p.25** :
  - Leçon 53, تمرين 12 : « أعمّر فراغات الجدول بعد إنجاز الرّسوم على كرّاس المحاولات » : قيس الزّاوية [م أ، م د] = 30° · 60° · 85° · 90° → قيس الطّول بالصّم / قيس العرض بالصّم / نوع الشّكل المتحصّل عليه (rectangle construit à partir de diagonales et de l'angle entre elles).
  - **Leçon 55 « أوظّف مكتسباتي وأقيّمها »** — **جدول التّقييم عدد 5** (« المسألة عدد 1 ») : 1 اختيار المعطيات · 2 اختيار العمليّات · 3 بناء الحلّ اللّفظي · 4 إجراء عمليّات التّحويل · 5 رسم المستطيلات اعتمادا على أقيسة أضلاعها · 6 إنجاز عمليّات الجمع والطّرح والضّرب في مجموعة الأعداد العشريّة.
- **p.26–27** — **Leçon 58 « أتعرّف المثلّثات وأرسمها »** (p.154) · → `11-geometrie` — تمرين 2 : « اقتطع معلّم التّربية التّقنيّة من هذه اللّوحة الخشبيّة 5 مثلّثات مثلما يبيّنه الرّسم » (planche : triangles أ ب ج د هـ) ; 6 triangles numérotés 1–6 hors planche ; « أرادت أمل أن تتعرّف مكان كلّ مثلّث في هذه اللّوحة الخشبيّة. أساعدها على ذلك بتلوين كلّ مثلّثين متطابقين بنفس اللّون » (superposabilité). تمرين 4 (p.27) : « ألاحظ الزّاوية [أن، أط] (angle droit dessiné). أعيّن على أحد الضّلعين نقطة «ب» بحيث أب = 3 صم وعلى الضّلع الثّاني نقطة «ج» بحيث أج = 4 صم. أقيس فتحات زوايا المثلّث أب ج. ألاحظ وأستنتج. »
- **p.28** : Leçon 58, تمرين 5 : « ألاحظ قطعة المستقيم [ب ج]. أعيّن النّقطة «أ» الّتي تبعد عن «ب» 4 صم وعن «ج» 3 صم مستعينا بالبركار ». **Leçon 59 « أتعرّف ارتفاعات المثلّث وأرسمها »** (p.158) · → `11-geometrie` — تمرين 1 : point أ et segment [س ص] (consigne au manuel) ; تمرين 3 : triangle أ ب ج (rose, quelconque).
- **p.29** : Leçon 59, تمرين 4 : « أواصل رسم المثلّث س ص ع المتقايس الضّلعين بحيث س ص = ع ص = 5 صم. أبني الارتفاع [ص و]. » (base [س ع] donnée) ; تمرين 7 : triangle أ ب ج **rectangle en أ** : « أرسم ارتفاعاته ; ألاحظ ثمّ أعرض ملاحظاتي على أصدقائي » ; تمرين 8 : 3 triangles (dont des obtusangles) « أرسم ارتفاعات كلّ مثلّث ».
- **p.30** — **Leçon 62 « أوظّف مكتسباتي وأقيّمها »** — **جدول التّقييم عدد 6** (« المسألة الأولى ») : 1 اختيار المعطيات · 2 اختيار العمليّات · 3 بناء الحلّ اللّفظيّ · 4 توظيف خاصّيات الأشكال الهندسيّة المدروسة في رسمها · 5 **إجراء العمليّات الأربع على الأعداد العشريّة**.

---

## 11. Lecture, sondage et constats des lecteurs



### 11.1 Méthode et bilan



- **Couche texte** : les trois PDF utilisent des polices AXt à encodage propriétaire ; décodage par table glyphe → lettre (ordre visuel inversé, ligatures), chiffres du manuel en police CID sans table Unicode (code + 29). Titres en AXtGIHaneLight/AXtAanjar non décodables : lus à l'image.

- **Image** : **chaque page** du manuel (168) et du cahier (30) et chaque page du guide lue ce jour (tout sauf les pages déjà transcrites en 2026-06) a été confrontée à son rendu PNG (100 dpi, recadrages 200–300 dpi pour grilles, tableaux, barèmes) ; **tous les nombres sont pris à l'image** (la couche texte déplace les nombres, inverse les colonnes de tableau, aplatit les fractions et inverse les inégalités et les horaires).

- **Sondage formel** (règle du 2026-11-03, ≥ 1 page sur 10 parmi les plus denses) : **43 pages** comparées mot à mot texte ↔ image — manuel p.3, 13, 29, 30, 37, 38, 41, 53, 61, 69, 83, 94, 95, 105, 107, 120, 125, 129, 132, 135, 150, 153, 164, 168 ; guide p.27, 31, 69, 85, 86, 151, 155 et 12 pages des épreuves (dont p.185, p.198) ; cahier inclus dans le lot g2. **0 écart de mots substantiel** ; écarts de position seulement (nombres, colonnes), sans effet puisque les nombres viennent de l'image.



### 11.2 Relevés des lecteurs (pages lues, sondage, constats)

#### Lot m1

##### Pages lues
`102511` : p.1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34 — **toutes lues à l'image** (100 dpi) + texte décodé ; recadrages 200–250 dpi : p.4 (ex.3), p.8 (grille), p.10 (grille), p.13 (ex.6), p.17 (graphique), p.19 (grille), p.24 (ex.5), p.31 (diagramme), p.33 (règles). En plus, en-tête de p.35 (hors plage) pour fixer la numérotation.

##### Sondage
- `102511` p.3 (texte le plus continu) : texte ↔ image, écarts : aucun écart lexical ; espaces parasites, « المٔولفون » (glyphe hamza) ; titres d'étapes OK.
- `102511` p.13 (dense, nombres) : écarts : les nombres sortent sur des lignes à part et éclatés (« 1 3 10 », « 97 10 9 1 000 2 ») — limite connue ; colonnes du tableau ex.7 sorties dans l'ordre population/aire inversé par rapport à l'en-tête mais valeurs exactes ; mots : 0 écart substantiel.
- `102511` p.29 (dense) : écarts : numéros d'exercice et nombres déplacés (« 6 9 », « 1 945 440 9 12 ») ; « 3 960 » et « 360 » exacts ; mots : 0 écart substantiel.
- `102511` p.30 (dense, tableau) : écarts : « 9 0 دينارا » (chiffre scindé), cellules du tableau entremêlées au texte de droite ; valeurs du tableau exactes ; mots : 0 écart substantiel.
- (Contrôle supplémentaire p.33 : « بأصغر دائرة » confirmé texte = image.)
Bilan : 4 pages sondées / 34 (> 1/10) ; 0 écart substantiel sur les mots ; tous les nombres de la plage ont été pris à l'image et recoupés avec le texte décodé (qui donne l'ordre logique des tranches).

##### Constats / divergences / [?]
1. **Découpage de la période 1** : 11 leçons (p.4–34), pas 12 ; la leçon 12 (« أنجز عمليّة القسمة على عدد ذي رقمين ») ouvre la période 2 p.35 .
2. **Lacune de chapitre — opérations sur les entiers** : la leçon 7 (addition, soustraction, multiplication d'entiers jusqu'à 10 chiffres, contrôle de résultat, multiplication par un nombre de 3 chiffres) n'a pas de chapitre dans l'app (04/05 = décimaux). À rattacher explicitement à `01-grands-nombres` ou créer un chapitre.
3. **Lacune partielle — repérage sur quadrillage** (leçon 2 + réemplois L6, L10) : coordonnées « (8ي ، 5و) » avec 4 directions verbales (يمين/شمال/أمام/وراء) et origine (0,0) — vérifier que `11-geometrie` le couvre ; sinon lacune.
4. **Lacune partielle — lecture/tracé de graphiques et tableaux statistiques** (L4, L5, L10 : ligne brisée, diagramme en barres, « جدول إحصائيّ ») : aucun chapitre « données ».
5. **Bornes** : nombres jusqu'à 12 chiffres (235 451 617 803 ; jeu p.33 jusqu'à 100 مليار) ; division euclidienne en période 1 **par un diviseur à 1 chiffre** seulement ; symétrie axiale sur quadrillage, axes horizontal/vertical.
6. **Pas d'encadré de règle** en période 1 : les « ألاحظ وأستنتج » / « أصوغ استنتاجا » ne sont suivis d'aucun texte normatif imprimé (règles à prendre dans le guide 502503).
7. **[?] / coquilles de la source** : p.4 ex.3 « تكوين العدد 1 » suivi d'un blanc (sans doute 1 000 000 tronqué) ; p.18 ex.2 هـ « أقصى ارتفاع … ما قيمة هذا الانحدار ؟ » (انحدار pour ارتفاع) ; p.33 « المنطقة المحدودة بأصغر دائرة مائة مليار » contredit « المنطقة الدّاخليّة الأخيرة 1 » (l'une des deux désigne la zone extérieure) ; p.13 « معطيات 2 001 » ; p.32 méthode ب) imprimée « (3 700 000 − 5 400 000) − 2 x 3 700 000 » (ordre arabe ; méthode volontairement à juger صواب/خطأ) ; p.23 ex.1 ج résultat de ضياء 14 870 971 volontairement faux (exact : 14 870 791).
8. Valeurs du diagramme p.31 (بنزين رفيع, عاديّ, بدون رصاص) lues sur graduation : approximatives (± 100 000 l).

#### Lot m2

##### Pages lues
`102511` : p.35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65 — toutes lues au texte décodé ET à l'image (100 dpi) ; recadrages 200 dpi : p.36 (ex.3), p.39 (balance), p.40 (ex.3–6), p.52 (tableaux), p.53 (page entière).

##### Sondage
(5 pages sur 31, parmi les plus denses ; confrontation intégrale texte ↔ image)
- `102511` p.37 : 0 écart substantiel ; nombres détachés sur des lignes séparées (7 880 650 → « 20 650 880 7 », « 10 6 6 » = ex.6 p.10) et numéros d'exercice mêlés aux nombres (« 56 9 » = 56 élèves, ex.9) — reconstitués à l'image.
- `102511` p.38 : 0 écart ; 12000, 240, 46500, 320, 4320 et « 5 » (ans/fois) sur lignes séparées.
- `102511` p.41 : 0 écart ; « 45 8 » = 45 jours + n° d'exercice 8 ; « 15 2 2 9 » = 15 fûts, 2ط و2ق, ex.9 ; masses de l'ex.7 dans des cadres (ordre rétabli à l'image).
- `102511` p.53 (à 200 dpi) : 0 écart lexical ; colonnes du 2ᵉ tableau inversées dans le texte (« 320 250 120 » ↔ التّفّاح 320, البقدنوس 250, البطاطا 120) ; quantités « 5 ق و 55 كغ », « 1ط و2 ق و35كغ » dispersées.
- `102511` p.61 : 0 écart ; 3 900, 5, 198, 64, 22, 300 sur lignes séparées.
Hors sondage : p.36 ex.4–5 (cellules de tableau sur une ligne, en partie ▯), p.40 ex.4–6 (ordre des chiffres/unités brouillé), p.58 (étiquettes I/II/III décodées « ةةة ») — tous rétablis à l'image.

##### Constats / divergences / [?]
1. **Découpage** : la 2ᵉ période = leçons **12 à 23** (p.35–65) ; la mention « 13? p.35 » de la table est fausse : p.35 porte « 12 ».
2. **Lacune statistique** : p.47 (leçon 15) fait lire un **diagramme en barres** (effectifs par classe de masse) et calculer une moyenne pondérée ; la notion de **معدّل (moyenne)** traverse toute la période (p.36, 37, 47, 52, 53, 61, 63) — aucun chapitre de l'app ne couvre données/statistique/moyenne.
3. **Géométrie très construite à la règle et au compas** (leçons 14, 16, 19, 20) : cercle/disque, médiatrice, perpendiculaires et parallèles **sans équerre**, carré/losange/parallélogramme par les diagonales, cercle passant par 4 sommets, angle droit inscrit dans un demi-cercle — tout va dans `11-geometrie`, à vérifier que ce chapitre couvre ces constructions (sinon lacune).
4. **Masses** : ق et ط en écriture complexe (« 5 ط و 4 ق »), jamais en décimal ; encadrements par entiers consécutifs ; lien 1000 ل d'eau ↔ 1 ط. Unité **دكم** (p.54) et conversion **euro → millimes** (p.64).
5. Coquilles source : p.36 ex.3 dividende « 2 000 81 0 » [?] ; p.57 ex.2 point nommé «أ» dans le texte et «م» sur la figure ; p.53 ex.9 (« ما ثمن بيع هذا المنتوج ؟ » alors que les prix de vente sont donnés) ; p.64 numéro de page du كرّاس laissé « …… ».
- Les leçons 49 (× décimal) et 57 (÷ par décimal) sont hors de ma plage : non traitées ici.

#### Lot m3

##### Pages lues
`102511` : p.66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97 — **les 32 pages lues à l'image** (100 dpi) ; recadrages 200 dpi : p.67 (ex.5), 70 (tableau), 72 (fig.1), 75 (recette), 76–77 (tableaux), 78 (ex.4–6), 80 (tableau), 81 (ex.3–7), 82 (ex.8–9), 86 (tableaux ex.6, ex.9), 91 (ex.3–6). Texte décodé consulté pour p.66, 67, 69, 75, 78, 83, 94, 95.

##### Sondage
(4 pages sur 32, parmi les plus denses en texte)
- `102511` p.83 : texte ↔ image intégral. Mots : 0 écart. Nombres déplacés hors de leurs phrases ou fondus dans un mot (« مس47ا1 حة » = 174 ; « أب0ي9 ن » = 90 ; « الش20جيرة » = 20 ; 3/4 → « 3 » + « ا4لورشة ») ; titre `▯`. Écarts de nombre : seulement de position (limite connue) — 0 écart substantiel.
- `102511` p.94 : 0 écart de mots ; nombres en lignes séparées (1 هم / 5 دكم / 120 / 420 …), « 1 » de 1/3 isolé, « هآ » pour ها. 0 écart substantiel.
- `102511` p.95 : 0 écart de mots ; fraction 2/5 aplatie en « 52 » ; 60° → « 60ي » ; titre `▯`. 0 écart substantiel.
- `102511` p.69 : 0 écart de mots ; 4800 et « (1 كيلواط = 1000 واط) » éclatés dans les mots (« 0م80ي 4 », « ا7ل9كهرباء 1… ») ; ordre des colonnes du tableau inversé (durées 8 7 5 3 6 2 4 en face de الاثنين…الأحد, alors que l'image donne الاثنين 4 … الأحد 8). Limite connue, 0 écart substantiel.
- Hors sondage, relevé : p.75 « سكّر 1غ » au texte décodé ↔ **150 غ** à l'image (glyphe « 50 » collé/défectueux dans le PDF) ; p.78 ex.6 3ᵉ ligne sans nombre avant م² aux deux couches.

##### Constats / divergences / [?]
1. **Lacune : unités agraires (leçon 32, réemployées L33, L34)** — ها / آر / صا et leurs équivalences هم² / دكم² / م² : aucun chapitre (`08` ne traite pas l'aire ; `09` ne cite que cm², m², km²).
2. **Lacune partielle : unités d'aire (L27–28)** — `09-perimetre-aire` ne donne que cm², m², km² ; le manuel fait mm², dm², dam², hm² et le tableau de conversion à 2 chiffres par unité (×100), écritures « … و … », comparaisons, rangements.
3. **Lacunes en géométrie (L30–31)** — `11-geometrie` couvre types d'angles et rapporteur, mais **pas** : notation [أب ، أج], angles **متتامّة / مكمّلة**, angles adjacents, unité **الغراد** (droit = 100 gr), **منصّف الزّاوية** (rapporteur et compas, lien avec la médiatrice).
4. **Proportionnalité (L24)** : le manuel introduit le **produit en croix** (comparaison 75 × 200 / 50 × 300) et la recherche d'une 4ᵉ proportionnelle « بطريقتين » ; aucun pourcentage dans la 3ᵉ période. Fractions (L25) : partie/tout, écriture littérale ↔ chiffrée, multiples ; pas d'opérations.
5. **Renvoi كرّاس à vérifier** : L28 ex.2 et L32 ex.2 renvoient tous deux à « التّمرين عدد 2 ص 15 ». `[?]` p.78 ex.6 ligne 3 (nombre absent avant م²) ; p.82 ex.10 « خُمُسَاها » (2/5 ?) ; p.89 ex.7 « °60 م » (م parasite) ; p.78 ex.4 « 4 785 دسم² = … م² و … صم² » (unité imprimée telle quelle). Le slug réel du chapitre est `10-proportionnalite-pourcentage` (le brief écrit « proportionalite »).

#### Lot m4

##### Pages lues
`102511` : p.98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127
(30 pages, chacune lue au texte décodé ET à l'image 100 dpi ; recadrages 200–250 dpi : p.99 (pièces/balance), 103 (ordre de lecture), 106 (ex. 3–4), 109 (températures), 115 (ex. 4b–5), 118 (podium/schéma), 119 (tableau avion), 120 (horaires SNCFT)).

##### Sondage
- `102511` p.120 (la plus dense, 2462 o) : texte ↔ image intégral (titre, énoncé, 90 horaires, 3 notes (أ)(ب)(ج)). Écarts : aucun substantiel ; les heures
  sont décodées inversées (« 35:18 » = 18:35 ; « 09: 18 » = 18:09) — défaut de sens d'écriture, pas de valeur fausse ; titre ▯.
- `102511` p.107 (2117 o) : intégral. Mots conformes ; les colonnes des tableaux (masses/tailles, taux de change) sortent dans l'ordre visuel gauche→droite et les
  nombres de renvoi (« صفحة 18 التمرين عدد 5 ») détachés de leur ligne. Aucun mot faux.
- `102511` p.125 (1918 o) : intégral. Mots conformes ; **chiffres insérés au milieu des mots** (« ق0ا5م7,ت1 » = قامت + 1,750 ; « 0ال5س7,ف2ر2جل » = السّفرجل + 22,750) et fractions ⅓, 3/7 éclatées en chiffres isolés. Valeurs relevées sur l'image.
- `102511` p.105 (1888 o) : intégral. Tableau des moyennes : valeurs exactes mais ordre de colonnes inversé (ألفة→فتحي) ; texte conforme.
- Hors sondage mais constaté : p.106 décodage fortement corrompu (lettres et chiffres entrelacés, ex. « ب-85أ0,ح9ص0ر1 9ك9 ل ع دد… ») ⇒ page entière lue à l'image (recadrage 200 dpi).
  p.101, 104, 108, 111 : ordre des cellules de tableau inversé dans le décodé (ordre visuel) — tout relu sur l'image. p.109 : signes de degré rendus « = ».
- Bilan : 0 écart substantiel sur les mots ; tous les écarts portent sur la position/ordre des nombres (limite connue) ⇒ tous les nombres de la plage ont été pris sur l'image.

##### Constats / divergences / [?]
1. **Mesure du temps = lacune de chapitres** : leçons 43 (س/دق/ث, conversions), 44 (addition/soustraction de durées et d'horaires, horaire SNCFT), 45 (problèmes de durée/vitesse/salaire horaire)
   et une partie de 46–47 n'ont aucun chapitre d'accueil parmi les 12 (`→ AUCUN`). Au moins un chapitre « قيس الزّمن » est nécessaire (la leçon 60 « الضرب على أعداد الزمن » le confirmera).
2. **Lecture / exploitation de tableaux statistiques** (leçons 38 أوظّف, 39, 40 أوظّف : moyennes trimestrielles, températures INS 2001, exportations, céréales, taux de change) : pas de chapitre
   « données » ; rattaché ici à `03-comparaison-decimaux`, mais c'est un contenu de type statistique (classement, extrema, lecture d'un tableau à double entrée).
3. **Ordre de lecture arabe des expressions** : le manuel écrit les égalités/opérations en ligne en miroir (« 79,81 = ….. − 98,02 » se lit 98,02 − ….. = 79,81 ; décomposition « 5,317 كم = 0,007 كم + 0,01 كم + 0,3 كم + 5 كم », millièmes d'abord ;
   p.103 ex. 5-ب « أركّب الأجزاء الألفيّة مع … مع الجزء الصّحيح »). Une génération qui recopie l'image gauche→droite produirait des soustractions négatives.
4. **Décimaux toujours en contexte de mesure** (leçons 36–37) ; pas de fraction décimale (1/10, 1/100) écrite sur ces pages ; la numération décimale va jusqu'aux dix-millièmes (0,0245 م ; 4,9715 كغ ; 1 015,0101) et jusqu'à 6 chiffres entiers (901 030,012).
   La division par un décimal (0,5 كغ ; 0,1 كغ) est sollicitée dès la leçon 46 (p.125) en contexte de mesure, avant la leçon 57.
5. **Proportionnalité** présente hors chapitre dédié : p.116 ex. 8 (« سلسلتين من الأعداد المتناسبة طردًا » remplies par additions/soustractions) et p.117 pb 2 ; vitesse moyenne (p.119 ex. 7, p.124 pb 1).
- [?] p.99 ex. 5 : valeur de la pièce bimétallique et de la grande pièce argentée non lisibles (vraisemblablement 5 د et 1 د).
- [?] p.109 : certains maxima ont un glyphe surimprimé (46,6 ; 37,6 ; 39,4 ; 42,9 ; 47,3 ; 38,6 ; 38,5) — lecture probable ; le signe sous « ° » est un trait (« ═ »), pas un moins.
- [?] p.119 ex. 7 : « 603 » sans unité, « 335 م » en mètres (incohérence d'unités dans le tableau imprimé).
- [?] p.118 ex. 1 : « 28 س و20 ق » utilise « ق » pour la minute (ailleurs « دق » ; « ق » = قنطار dans les leçons 36–37).
- [?] p.115 ex. 5 (d) : résultat imprimé « 0 9, 3 4 » (zéro de tête).
- Aucune règle-encadré imprimée dans la plage hormis « أستنتج » p.99 (à compléter) : les définitions (عدد عشريّ، الجزء الصّحيح/العشريّ، 1 س = 60 دق، 1 دق = 60 ث) sont à faire construire par l'élève, non écrites.

#### Lot m5

##### Pages lues
102511 : p.128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168 (p.128–168 : 41 pages) — CHAQUE page lue au texte décodé (L2) ET à l'image 100 dpi (L3) ; recadrages 200 dpi : p.141 (figure ex.1), p.134 (ex.3–4, opérations à trous), p.165 (tableau du problème), p.168 (colonne rognée de la 2ᵉ période). Pages sans texte décodé utile (figures) : p.154–155 (planche de triangles), p.167 (figure), lues à l'image. Hors plage, seuls les en-têtes décodés de p.34, 35 et 65 ont été consultés pour fixer la numérotation des leçons (2ᵉ période = 12–23).

##### Sondage
Toutes les pages de la plage ont été confrontées texte ↔ image (au-delà du minimum 1/10). Pages sondées intégralement et notées (les plus denses) :
- 102511 p.129 : texte ↔ image, écarts : uniquement placement des nombres (nombres sur une ligne à part, ordre des facteurs des cases inversé) ; « دكل » correct ; 0 écart de mots.
- 102511 p.132 : écarts : ex.7 nombres fusionnés dans le texte (« م5 م2,ن3 » = « 3,25 م من ») ; ex.5 colonnes mélangées (« 1,03 * 0,015 » mêle deux colonnes ; « 01* 0,0 » illisible = 0,01 × 0,015) ; ex.8 « ضل0ع9ه2 … للح7ا,ر0س6 » (= 290 et 60,7 injectés dans les mots). Lu intégralement à l'image : aucun écart de mots ; tous les nombres repris de l'image.
- 102511 p.135 : écarts : « 0 5 7 1, » (= 1,750) injecté dans la ligne de consigne ; colonnes du tableau inversées ; « 1,2ما ق9ي,س0. » (= 1,2 و 0,9) ; 0 écart de mots.
- 102511 p.150 : écarts : fractions éclatées (numérateurs/dénominateurs sur des lignes séparées, ensemble des fractions illisible) ; « ب مع دل ل … 9 » (9 l) déplacé ; 0 écart de mots.
- 102511 p.153 : écarts : ex.3 « 10,5 86,1 » sans « : » ; ex.8 glyphe latin « مÏ » (= « متن ») ; « ال د"لة » (= الدّقلة) ; nombres de l'ex.7 déplacés ; 0 écart de mots.
- 102511 p.164 : écarts : « 1 0س91عته » (= 190 كم … 1/3 سِعَته) ; fraction 1/2 perdue (« 1 طولها … 2 ») ; « أح00د1د » (= 100 كم) ; 0 écart de mots.
- 102511 p.168 : couche texte inexploitable (colonnes entrelacées) ; lue entièrement à l'image.
Bilan : 0 écart substantiel sur les mots ; les écarts portent exclusivement sur la position des chiffres, fractions et colonnes de tableaux (limite connue du barreau L2) ; toutes les données chiffrées de ces notes viennent de l'image. Titres de leçon (▯ dans le texte) : tous lus à l'image.

##### Constats / divergences / [?]
1. **Correction de l'ancienne fiche — × et ÷ par un décimal SONT au programme** : leçon 49 (décimal × décimal, posé jusqu'à 3 décimales par facteur : 3,015 × 4,207 ; 53,409 × 1,05 ; mental × 0,1/0,01/0,001) et leçon 57 (diviseur décimal jusqu'à 3 décimales : 133,1 : 5,324 ; 0,840 : 0,105 ; 9 : 0,4 ; mental : 0,1/0,01/0,001/0,0001), toujours à quotient EXACT, méthode : conservation du quotient (×10, ×100… dividende et diviseur). Le chapitre `05` actuel ne traite que décimal × entier ; le chapitre `06` n'a pas « قسمة قاسمها عدد عشري » ni ÷ 0,1 → **lacunes de contenu** dans des chapitres existants.
2. **Leçon 56** : entier ÷ entier à quotient décimal exact + fraction → écriture décimale (3/10, 51701/10000 ; 1/2, 1/4, 3/4, 1/5, 3/5) ; aucun quotient approché/périodique.
3. **Mesure du temps — lacune** : leçon 60 (× d'une durée complexe يوم/س/دق/ث par un entier, horaires de début/fin) + leçons 43–44 de la 4ᵉ période. L'app n'a qu'une section « وحدات الزمن » dans `08-mesure-grandeurs` ; pas de chapitre « durées » en 5ème (il existe `22-durees` en 6ème). → `AUCUN (lacune partielle)`.
4. **Géométrie** : leçon 59 (hauteurs du triangle, y c. triangle rectangle et obtusangle, à l'équerre et au compas) absente de `11-geometrie` ; leçon 58 (classement des triangles, somme des angles 180°, impossibilité 2-4-7, angles de 60°/30° au compas) et leçon 53 (constructions de rectangle/carré par diagonales et axes, nombre d'axes 2/4) à vérifier dans `11` et `12`.
5. **Numérotation** : 2ᵉ période = leçons 12–23 (p.35–65), donc 1ʳᵉ période = 1–11, pas 1–12. Titre 58 différent entre bandeau (« أتعرّف المثلّثات وأرسمها ») et table p.168 (« … بأنواعها … »).
- Autres [?] : p.135 ex.8 renvoie à « كرّاس ص 20 التّمرين عدد 8 », référence identique à l'ex.8 de p.129 (coquille probable, à confronter au كرّاس) ; p.143 ex.12 lettre du centre « و » sur la figure vs « م » dans le tableau ; p.144 ex.14 « قيس شعاعها بالم 2 » vraisemblablement « بالصّم » ; p.131 ex.2 « يفوقان من كلّ جهة … بـ 3 صم » ambigu (+3 ou +6 cm par dimension) ; p.156 ex.5 longueur de [ب ج] non imprimée ; p.140 ex.8 le فضّي figure dans les stocks mais pas dans la broderie.
- Unités et contextes utilisés en 5ᵉ période (bornes utiles à la génération) : هغ, دكغ, كغ, ق (قنطار), ط ; ل, دكل ; م, صم, دسم, هم ; م², آر/هآ ; د, مي, أورو, ألف دينار, مليون دينار ; يوم/س/دق/ث ; échelles (1 م → 1,5 صم ; 1 صم → 1,2 م ; 20 صم → 1 صم ; 10 م → 1 صم ; 1 هم → 2 دسم) ; aire du disque et du triangle données, jamais calculées par formule.

#### Lot g1

##### Pages lues
`502503` : p.2 (image, blanche), p.8–29 (texte décodé ; p.27 aussi image), p.31 (texte + image), p.32–34 (texte),
p.67–72 (texte + image), p.84–87 (texte + image), p.91 (image, mediabox élargie), p.94 (texte + image), p.95–99 (image ;
zooms 200 dpi p.96, 97, 99), p.129–130 (image ; zooms p.129), p.135–136 (image), p.138 (texte), p.140–151 (texte ;
images p.140, 141, 142, 146, 147, 151), p.153 (texte + image), p.155–157 (texte ; images p.155, 156).
(p.139 vue à l'image pour le contexte seulement, hors plage.) **65 pages de la plage, toutes lues.**

##### Sondage
Confrontation intégrale texte décodé ↔ image (7 pages ≥ 1/10 de 65, parmi les plus denses) :
- **p.27** : 0 écart (12 capacités identiques mot à mot).
- **p.31** : écarts **non substantiels** : signes « x » perdus au texte (« 5  4 = 20 », « 0,2 0,2 = 0,04 » ; image
  « 5 x 4 = 20 », « 0,2 x 0,2 = 0,04 ») ; nom latin « Guy Brousseau » sorti en charabia. Section voisine (p.28–29) :
  même phénomène seulement sur les noms latins (Charnay, Bachelard). → règle : tout signe d'opération se lit à l'image.
- **p.69** : 0 écart de mots ; « % » et fractions déplacés (ordre RTL), nombres exacts (4,400 ; 8 ; 0,352 ; 4,048).
- **p.85** : 0 écart de mots ; colonnes de l'opération posée éclatées au texte.
- **p.86** : 0 écart de mots ; idem pour 2,45 × 1,2 posé.
- **p.151** : 0 écart de mots ; **ordre des colonnes du tableau mélangé** au texte (cellules entrelacées) — contenu intact.
- **p.155** : 0 écart de mots ; idem tableau.
Écart notable hors sondage : **p.72 ex. 11** : texte « 254 » vs image « 24 » → retenu [?]. Les **مذكّرات p.95–136**
ont une couche texte inexploitable (police non décodée) → lues intégralement à l'image.

##### Constats / divergences / [?]

1. **CONTRADICTION MAJEURE avec la fiche (§2 « العمليّات على الأعداد العشريّة » et « القسمة », §5, §6)** : la fiche
   déclare EXCLUS « × décimal × décimal » et « division par un décimal ». Le guide les **enseigne** :
   théorie p.85–86 « ب- جذاء عددين عشريين » (2,45 × 1,2 = 2,940 ; 2,5 kg × 1,250 د = 3,125 د ; 0,750 kg × 11,400 د) ;
   p.87 « ب- قسمة عدد ذي فاصل على عدد ذي فاصل » (3,84 : 1,2 = 3,2 ; 174,54 : 1,5 = 116,36) + **progression officielle**
   « عشري ÷ صحيح → صحيح ÷ صحيح خارج عشري → عشري ÷ عشري » ; p.91 leçons **49 « ضرب عدد عشري في آخر عشري »** et
   **57 « قسمة قاسمها عدد عشري »** ; جذاذة 57 (p.155–157) dont le هدف مميّز est « إنجاز العمليّات الأربع في مجموعة
   الأعداد العشريّة », avec situations entier ÷ décimal et décimal ÷ décimal. **Bornes observées** : diviseurs à **1
   chiffre après la virgule** dans les exemples (1,2 ; 1,5), calcul mental ÷ 0,1/0,01/0,001 et entier ÷ 0,2/0,3/0,4
   « في الحالات الميسورة », × 0,1/0,01/0,001 et × 0,2/0,3/0,5 ; contextes : prix au kg, monnaie (د/مي). La fiche §2,
   §4 (ligne 5–6), §5 (« niveau suivant ») et §6 sont à corriger.
2. **Notation** : le guide écrit la **virgule** (4,400 ; 1,625 ; 2,940 ; 0,057 ; 6,275) ; la fiche, tout en prescrivant la
   virgule, cite des exemples **avec point** (« 143.78 », « 6.275 », « 0.057 », « 3.600 د », « 1.75 ») → à corriger.
3. **Mesure du temps** : p.91 leçon **60 « أنجز عمليّة الضّرب على الأعداد الّتي تقيس الزّمن »** — la fiche ne mentionne
   que جمع/طرح sur le temps (§2 القيس). Aucun chapitre de l'app n'est dédié au temps (`08-mesure-grandeurs` doit porter
   +, −, **×** sur durées). Aussi **leçon 32 « وحدات القيس الفلاحيّة »** et 28 « المتر المربّع ومضاعفاته » : la fiche
   borne les aires à cm²/m²/km² — à revoir avec le manuel (p.91 ne donne que les titres).
4. **Erreurs de la source à ne pas recopier** : p.96 « 16 364 » (= 16 384) ; p.68 ex. 1 diviseur « 3 » (= 13) et ex. 2
   « 75 × 0 » (= 75 × 60) ; p.67 « سطح الطّرفين… الوسيطين » (terminologie, = جذاء) ; p.72 ex. 11 « 24 كم » [?] ; p.146–147
   une égalité tronquée « 30 = 2 × 5 » [?].
5. **p.91 rogné dans le PDF** : la moitié droite du tableau de calcul mental (leçons ≈ 1–27) a perdu numéros et titres ;
   seuls les sujets de calcul mental subsistent (dont « الخارج التّقريبي … بـ 100 كاملة أو بـ 1000 كاملة », « حصر عدد بين
   مضاعفين متتاليين »). Le « 2 » de la ligne « وحدات القيس الفلاحيّة » est probablement « 32 » rogné [?].
6. **Précision de pagination de la fiche** : la fiche place « مذكرة عمليّات الأعداد العشريّة : 6.275 / 0.057 » en p.152 —
   c'est en réalité la **جذاذة 36 « تكوين الأعداد العشريّة وكتابتها وقراءتها »** (p.150–153/154), situations 5–6 ; et les
   « مذكرات المراجعة » p.95–136 sont la **révision de début d'année** (nombres à **6 chiffres**, mesures, réseau, droites),
   pas des leçons de 5ᵉ.
7. **Consignes de génération tirées des pages générales** : ne jamais présenter « × agrandit » (p.31) ; partir d'une
   situation‑problème (p.12, 17) ; typer les problèmes par familiarité (رتب 1–5, p.20) et par les **12 capacités** (p.27),
   dont « العنصر الدّخيل », « المعطى النّاقص », inversion données/demande, contrôle par le calcul inverse ; prévoir des
   contre‑exemples non proportionnels (taxi affine p.72 ex. 9 ; « 3 boîtes pour le prix de 2 » p.71).

#### Lot g2

##### Pages lues
`502503` : p.159–208 (toutes : texte décodé + image à 100 dpi ; recadrages 200–300 dpi de p.170, 177, 179, 190, 200 ; p.208 blanche).
`102509` : p.1–30 (toutes : texte décodé + image à 100 dpi ; recadrages 200 dpi de p.5, 6, 8, 9, 15, 16, 17, 22 ; p.1–2 blanches).

##### Sondage
(≥ 1 page / 10 sur 80 pages → 12 pages confrontées intégralement texte ↔ image)
- `502503` p.160 : écart **substantiel systématique** — les inégalités sortent **inversées** dans la couche texte (« 1000.010.010<10.000.011 » au lieu de « 10.000.011 < 1000.010.010 ») ; « 1000 000 000 » éclaté en « 000 000 1000 ». ⇒ toutes les inégalités de la plage vérifiées à l'image (p.173, 182, 194 : même inversion, corrigée).
- `502503` p.168 : aucun écart sur les nombres ; ordre des colonnes du tableau inversé.
- `502503` p.172 : 0 écart.
- `502503` p.173 : les marques de critères (« مع 2 ») fusionnent avec les nombres (« 2 752 000 ») ; « 185 000 » sorti « 000 185 » ; corrigé à l'image.
- `502503` p.177 : le montant de vente sort « 802 820 7 » ; image (300 dpi) = **7 802 820** ; ordre des colonnes du tableau correct.
- `502503` p.181 : « 2 77000 » = critère + 77000 ; sinon 0 écart.
- `502503` p.185 : écart **substantiel** — tableau de production inversé dans le texte (طمسون 14,50 … مالطي 31,75) ; image : طمسون **31,75**, كليمنتين 23,25, مالطي **14,50** ; fraction 1/5 réduite à « 1 … 5 ». Section B3 entièrement relue à l'image.
- `502503` p.193 : 0 écart sur les nombres.
- `502503` p.198 : fractions **3/100, 1/5, 1/4** perdues/éclatées dans le texte (« ودفع 3 من ثمن … 0ق0ا1م ») ; lues à l'image. Section B4 entièrement relue à l'image.
- `502503` p.202 : « 14675,7* 440,271 3 = 100 » (fraction éclatée) ; image : `3 × 14675,7 / 100 = 440,271`.
- `102509` p.16 : ordre des cellules des tableaux inversé/décalé (rangées de l'exercice 1 non alignées) ; valeurs lues à l'image.
- `102509` p.19 : 0 écart sur les nombres ; ordre des colonnes inversé.
- `102509` p.22 : alignement colonnes/valeurs non fiable dans le texte (11,25 et 6,75) ; image : 5 → 11,25, 3 → 6,75.

##### Constats / divergences / [?]
1. **Classe des milliards au programme** : cahier p.5 (leçon 1 « الأعداد ذات 7 أرقام فأكثر », tableau à 4 أقسام dont **قسم المليارات**) + guide أتسلّى 11 (valeurs jusqu'à **100.000.000.000**, sommes « 1 000.010.010 »). La fiche plafonne à « millions, 7 chiffres » → **à corriger** (au moins jusqu'aux milliards).
2. **× décimal × décimal présent à l'évaluation de fin d'année** (guide p.202 : `85,2 × 66,25 = 5644,5`, `5644,5 × 2,6 = 14675,7`) et implicite au cahier p.24 (122,5 × 32,200). La fiche déclare « × décimal × décimal EXCLU » → **à corriger** (avec le manuel leçon 49). Fin d'année : « العمليات الأربع في مجموعة الأعداد العشريّة » (p.201) et cahier p.30 « العمليّات الأربع على الأعداد العشريّة ».
3. **Lacunes de chapitres** : (a) **repérage sur quadrillage / إحداثيّات** (leçon 2, leçon 10 ex.3, leçon 6) → AUCUN ; (b) **angles** : leçon 30 avec **angles complémentaires (المتمّمة) et supplémentaires (المكمّلة)**, bissectrice (épreuve de mars, أتسلّى 47) → AUCUN ; (c) **mesure du temps** (leçon 43, épreuves de mars/juin : +, −, × d'une durée par un entier) → AUCUN dédié ; (d) **statistique/graphiques** (leçon 5 ex.2و : courbe de production) → AUCUN ; (e) **opérations sur entiers** (leçons 7, 8 ; أتسلّى 23) sans chapitre propre hors `06-division`.
4. **Aire du triangle en carreaux** (cahier p.6, leçon 2 ex.8 : « أحسب مساحة هذا المثلّث متّخذا تربيعة الشّبكة وحدة قيس ») — la fiche exclut l'aire du triangle ; au minimum en unités de quadrillage, c'est demandé.
5. **Erreurs/incohérences dans les corrigés officiels** (ne pas reprendre tel quel) : p.174 périmètre du carré **100 م** au lieu de **200 م** ; p.177/182 vente **7 802 820** (énoncé) vs **7 208 820** (corrigé, juste) + coquille « 2208820 » ; p.194 « 1/5 » non exploité et 6950 كغ vs 51150 كغ (unité douteuse) ; p.202 main-d'œuvre = 1/4 des « autres matériaux » seulement, contre l'énoncé « 1/4 ثمن شراء هذه الموادّ » ; p.163 « autres cas » ne respectant pas « الطول = 4 × العرض » ; p.161 prénom عليّ/صالح ; cahier p.15 point «أ» dans le texte, «م» sur la figure.
6. Divers : leçon 12 = p.35 du manuel (القسمة على عدد ذي رقمين), donc 13 = p.39 (كتل), 14 = p.42 (الدائرة). Diviseurs à **4 chiffres** (cahier p.14 : 1 300, 4 028). Barèmes des 4 épreuves = **/20**, 4 critères minimaux + 1 critère d'excellence, règle 2/3. Nom d'évaluateur du cahier p.3 : « الطاهر الدرثاع » [?] (fiche : الدرباع).

### 11.3 Coquilles et [?] de la source — à ne pas recopier dans le contenu

**Manuel `102511`** :
- p.4 ex.3 « تكوين العدد 1 » suivi d'un blanc (sans doute 1 000 000 tronqué).
- p.18 ex.2 هـ « ما قيمة هذا الانحدار ؟ » pour un **ارتفاع** (hausse).
- p.23 ex.1 ج : le résultat « 14 870 971 » est **volontairement faux** (exact : 14 870 791) — exercice de contrôle.
- p.33 : « المنطقة المحدودة بأصغر دائرة مائة مليار » contredit « المنطقة الدّاخليّة الأخيرة 1 ».
- p.36 ex.3 : dividende imprimé « 2 000 81 0 » [?].
- p.57 : point أ / م confondus dans la consigne.
- p.64 : page du cahier citée sur une ligne en pointillés.
- p.78 ex.6 : nombre absent avant « م² ».
- p.82 ex.10 : « خُمُسَاهَا » (2/5 ?) [?].
- ~~Leçons 28 et 32 renvoient toutes deux au كرّاس « التّمرين عدد 2 ص 15 » ; p.129 et p.135 renvoient toutes deux au كرّاس p.20 ex.8.~~ R-7 : **pas des coquilles** — chaque fois les deux exercices sont sur la même page du كرّاس (p.18 et p.23) ; le manuel cite les pages du كرّاس avec un décalage constant de −3 (voir §10).
- p.118 : « ق » employé pour la minute (au lieu de « دق »).
- p.144 : « بالم 2 » [?].
- p.156 (leçon 58 ex.5) : longueur de [ب ج] non imprimée.
- p.131 (leçon 49 ex.2) : « من كلّ جهة » ambigu (voir §6).
- Plusieurs expressions sont imprimées en miroir dans les images (ordre arabe) : lues dans l'ordre logique.

**Guide `502503`** :
- p.68 : diviseur « 3 » pour **13** ; « 75 × 0 » pour **75 × 60**.
- p.72 ex.11 : « 24 » ou « 254 » [?].
- p.96 : « 16 364 » pour **16 384** (puissance de 2 attendue).
- p.174 (corrigé de septembre) : périmètre du carré **200 م**, non 100 م.
- p.177 / p.182 (décembre) : énoncé « 7 802 820 » مي, corrigé « 7 208 820 » — **le corrigé a raison** (somme des trois ventes) ; variante en marge « 2208820 » coquille.
- p.194 (mars) : la donnée « 1/5 » de l'énoncé n'est pas exploitée par le corrigé ; unités du rendement douteuses.
- p.202 (juin) : la main-d'œuvre « 1/4 » est appliquée au mauvais montant dans le corrigé.
- p.91 et la خارطة p.89 sont rognées dans le PDF lui-même.

### 11.4 Relecture R-7 (2026-12-11)

> Auditeur R-7 indépendant (contexte vierge), 2026-12-11. Vérification **contre les PDF** (`102511`, `502503`, `102509`) à l'image (100 dpi, recadrages 200 dpi), jamais contre les notes des lecteurs. Journal : `FableEtudes/campagnes/maths-5eme/audit-R7.md`.

- **Protocole** : 100 % de la partie critique — §0 (6 bornes, 2 dépassements), §1 / §1 bis (quatre épreuves, guide p.167–206), §2 (63 titres et pages de début, bornes), §4 (cohérence §2 ↔ manifeste, ≤ 8 notions, rattachement de chaque leçon), verbatims (§7 encadrés, §8 théorie p.67–72 et p.84–87, §9 « الأداء المنتظر » et barèmes) ; échantillon hors critique ≥ 62 pages sur les 5 فترات, le cahier et le guide ; classement OK / FORME / SUBST ; escalade : 1 SUBST ⇒ relecture de la section, 3 SUBST dans une section ⇒ L3 complète.
- **Pages vérifiées : 211** — critique **148** (manuel 90 : les 63 bandeaux, la table p.168 et les pages de bornes p.5–7, 33, 70–74, 76–78, 80, 82, 84–92, 118–124, 131–134, 145–146, 152–153, 156, 162–164 ; guide 56 : p.67–72, 84–89, 91, 155–157, 167–207 ; cahier 2 : p.5, 28) ; échantillon **63** (manuel 41 : p.10, 12, 13, 16, 20, 21, 25, 27, 36, 37, 41, 44, 45, 50, 52, 53, 58, 59, 64, 68, 79, 81, 94, 96, 100, 101, 104, 106, 107, 113, 115, 116, 129, 137, 139, 142, 143, 148, 150, 155, 160 ; cahier 10 : p.6, 9, 11, 13, 14, 17, 18, 20, 23, 24 ; guide 12 : p.95, 97, 140, 147, 159–166).
- **Écarts : 14 corrigés — 2 SUBST, 12 FORME.** Les deux SUBST sont dans deux sections distinctes : le §2 a été relu en entier ; le §7 sur L57 et sur les pages de la période 5 ; seuil d'escalade L3 (3 SUBST dans une section) non atteint.
- **Corrections** :
  - SUBST — §7 L57 ex.8 (manuel p.153) : total chargé **31,35 t** (27,5 + 3,85), 9 voyages (8 × 3,5 + 3,35), et non 29,35 t.
  - SUBST — §2 thème temps (manuel p.119, p.124, p.127) : la vitesse n'est pas absente — ◐ ÉVOQUÉE (« 80 كم في السّاعة » p.124 ; L43 ex.7 p.119), sans formule d = v × t ; cadran p.127 sans aiguilles.
  - FORME — §2 thème temps : horaires SNCFT « hh:mm » en p.120 (p.122 = tableau Tunis–Sfax en « السّاعة … و … دق »).
  - FORME — §6 / §7 L58 ex.5 : support au cahier p.28 ; [ب ج] ≈ 7,8 cm > 4 + 3 : triangle non constructible tel qu'imprimé [?].
  - FORME — §7 renvoi L50 : pas une coquille, cahier p.23 (décalage +3).
  - FORME — §11.3 renvois 28/32 et 129/135 : décalages de −3, pas des coquilles (puce barrée).
  - FORME — §10 en-tête : note de pagination « ص N » du manuel = page N+3 du cahier.
  - FORME — §8 C (guide p.69) : graphie « المائويّة » de la source rétablie.
  - FORME — §1 خارطة (guide p.89) : verbatim P4 « … جمع وطرح … » puis P5 « … جمع وطرح وضرب … » au lieu d'un ajout entre crochets.
  - FORME — §10 cahier p.17 (L27 ex.3, ligne 4) : écart signalé avec le manuel p.77 (« 385 دسم² » au manuel, « 385 م² » au cahier) [?].
  - FORME — §4 chapitre `06` : leçon 9 ajoutée (manuel p.30).
  - FORME — §4 chapitre `08` : pages 61–62 ajoutées (leçon 21) ; manifeste `08-mesure-grandeurs` aligné.
  - FORME — §4 : note des leçons transversales 22, 34, 46, 55, 62, 54 (p.145–146), 61 (p.164).
  - FORME — §9 A (guide p.162) : dans la figure, ce sont les **demi-diagonales** du grand carré qui valent les côtés initiaux.
- **Questions ouvertes (non tranchées, source)** : triangle L58 ex.5 ; 385 دسم² / 385 م² ; « 24 » ou « 254 » (guide p.72 ex.11) ; incohérences des corrigés du guide (p.174, p.194, p.202) déjà listées au §11.3.
- **Verdict : R-7 2026-12-11, sondage 211 pages, 14 corrections** (2 SUBST, 12 FORME) — fiche fidèle aux sources.

## 12. Première transcription (2026-06-28, guide seul) — conservée pour ses relevés du guide

> ⚠️ **Ses bornes sont périmées** : elles ont été écrites sans le manuel. Là où elle contredit les §0–§6 (× et : décimaux, plafond des millions, temps, unités d'aire, angles, pourcentage, virgule écrite « . »), **les §0–§6 font foi**. Elle reste ici pour les exemples qu'elle relève dans les pages du guide lues en 2026-06 (théorie géométrie p.35–54, التّناسب p.55–66, décimaux p.73–83, مذكّرات p.100–128, 131–134).

### 1. Cadre & compétences (الكفايات — خارطة البرنامج, p.89 ; المقدّمة p.3–5)

Le guide imprime, en tête du **القسم العملي**, une **خارطة البرنامج** (carte du programme, p.89) qui formalise les compétences en grille **5 فترات × 3 مجالات** (lecture fidèle, page croppée à 240 dpi). Les trois grands **مجالات** (domaines) du niveau, lus sur les lignes de la grille, sont :

- **(ligne 1) الأنشطة العدديّة — توظيف العمليّات على الأعداد** (nombres & opérations) : « إنجاز الـعـمـلـيّـات الأربـع في مجموعـة الأعـداد الصّحيحَة الطّبيعيّة » et « ... في مجموعة الأعداد العشريّة » (réaliser les **quatre opérations** dans les naturels **puis** dans les décimaux), « التّصرّف في الأعداد الكبيرة وكتابة وقراءة ومقارنة وترتيبًا », « التّصرّف في الأعداد العشريّة », « التّصرّف في الأعداد الكسرية » (fractions), « حساب التّناسب » (proportionnalité).
- **(ligne 2) معالجة المعطيات + الحساب الذّهني** (données/statistique & calcul mental) : « بنــــــاء جداول وبيـســـانات إحصائيّة وَاستثمــــارها » (construire/exploiter des tableaux et données statistiques) et « إجـــــراء عمليّـــــــــات ذهنيّـــــــــة » (calcul mental, en continu).
- **(ligne 3) الأنشطة الهندسيّة وأنشطة القيس — توظيف خاصيّات الأشكال + التّصرّف في المقادير** (géométrie & mesure) : « التّصرّف في وحدات قيس الكتل » et « ... المساحة » et « ... الزّمن » ; « إنجاز عمليّـات جمع وطرح في نطاق الأعداد الّتي تقيس الزّمن » ; « بنـاء دائرة بمركزها وشعاعها », « رسم الزّوايا والرّمز إليها », « رسم المستقيمات بأستعمال المسطرة والكوس والبركار وبناؤها ».

**Approche par situations-problèmes** (المقدّمة p.3–5) : le guide articule l'enseignement en **استكشاف → بناء → توظيف** (exploration → construction → réinvestissement), avec **التّقييم التّكويني** intégré (« وضعيّات التّوظيف » pour évaluer le transfert). C'est l'ossature pédagogique de chaque درس (cf. §3).

**Plafond numérique du niveau** : les naturels travaillés vont jusqu'aux **millions** (nombres **à 7 chiffres, 3 classes** : الوحدات، الآلاف، الملايين) ; les exemples du guide montent à 6 chiffres (p.100 « 309 810 », p.106 « 162 369 ») et le chapitre publié `01-grands-nombres` énonce « إلى الملايين (حتى 9 أرقام) ». La grande nouveauté du niveau est l'**entrée dans les nombres décimaux** (الأعداد العشريّة) et leurs quatre opérations (dans les bornes du §2).

### 2. Plan annuel (خارطة البرنامج p.89 + مذكرات المراجعة p.90/95–136 + التّوزيع السّنوي p.92)

> **Structure officielle** : l'année est découpée en **5 فترات** (périodes) — confirmé par les libellés explicites **الفترة الأولى (1) → الفترة الخامسة (5)** en tête de chaque colonne de la خارطة (p.89), et **datées par le calendrier scolaire** (p.92) :
>
> - **الفترة 1** : من بداية السنة الدراسيّة إلى عطلة نصف الثّلاثيّ الأوّل.
> - **الفترة 2** : من عطلة نصف الثّلاثيّ الأوّل إلى عطلة الشّتاء.
> - **الفترة 3** : من عطلة الشّتاء إلى عطلة نصف الثّلاثيّ الثّاني.
> - **الفترة 4** : من عطلة نصف الثّلاثيّ الثّاني إلى عطلة الرّبيع.
> - **الفترة 5** : من عطلة الرّبيع إلى آخر السنة الدراسيّة.
>
> **Volume horaire (p.92)** : **5 ساعات/أسبوع** ; ≈ **32 semaines** d'apprentissage effectif ; ≈ **38 titres de leçons** (استكشاف + تدريب + إدماج), ≈ **14 titres** « أتدرّب على حلّ المسائل », ≈ **6 titres** « أوظّف مكتسباتي وأقيّمها ». Transcription regroupée par domaine pour lisibilité (et alignée au §4).

#### Domaine : **الأنشطة العدديّة** (nombres & opérations) — ligne 1 p.89 ; théorie p.74–83, p.106–112

##### Thème : **الأعداد الكبيرة (الطبيعيّة) — حتى الملايين** (grands nombres) — Périodes 1 → 2

- **Objectifs (خارطة p.89 + مذكرة « أكوّن الأعداد الطبيعية الصحيحة وأكتبها وأقرؤها »)** : قراءة وكتابة الأعداد الطبيعيّة الكبيرة (jusqu'aux millions, **7 chiffres**) ; **الأصناف الثلاثة** (الوحدات، الآلاف، الملايين) et les **3 rangs de chaque classe** (آحاد/عشرات/مئات) ; **قيمة الرقم حسب رتبته وصنفه** (valeur de position) ; التفكيك والتركيب (décomposition/recomposition) ; المقارنة والترتيب (تصاعديًّا/تنازليًّا, <, >, =).
- **Vocabulaire officiel** : عدد، رقم، رتبة، صنف، آحاد، عشرات، مئات، آلاف، ملايين، قيمة الرقم، تفكيك، تركيب، قراءة، كتابة، مقارنة، ترتيب تصاعدي/تنازلي.
- **Exemples types du guide** : « 162 369 », « 571 218 », « 142 369 », « 579 218 » (p.106, soustractions par بطاقة عدديّة/رقميّة) ; « 309 810 » (p.100). Écriture chiffrée toujours en chiffres latins, classes séparées par une espace.
- **Bornes de scope** :
  - ✅ INCLUS : nombres naturels **jusqu'aux millions (7 chiffres, 3 classes)**, lecture/écriture, valeur de position par rang **et** par classe, décomposition/recomposition, comparaison & rangement.
  - ⛔ EXCLU : nombres décimaux ici (= thème dédié ci-dessous) ; nombres relatifs/négatifs.

##### Thème : **الأعداد العشريّة** (nombres décimaux) — _NOTION-PHARE NOUVELLE de la 5ème_ ; théorie p.73–83

- **Définition (p.74–75)** : un nombre décimal a un **الجزء الصحيح** (partie entière) et un **الجزء العشري** (partie décimale) **séparés par la الفاصلة (virgule)** ; les rangs décimaux sont **الأعشار** (dixièmes, 1/10), **الأجزاء من مئة** (centièmes, 1/100), **الأجزاء من ألف** (millièmes, 1/1000). Lecture : « 1.75 = واحد فاصل خمسة وسبعون » ; « 13.05 ». Lien **الكسر العشري ↔ الكتابة بفاصلة** (1675/1000 = 1.675).
- **Concepts / leçons (مذكرات + p.74–83)** : قراءة وكتابة عددٍ عشري ; قيمة الموضع بعد الفاصلة (الأعشار/الأجزاء من مئة/من ألف) ; **المقارنة والترتيب** : comparer le الجزء الصحيح puis **rang par rang** après la virgule (<, >, =) ; **التأطير** entre deux entiers consécutifs et **الحصر/الإقحام** entre deux décimaux ; **piège des zéros inutiles** en fin de partie décimale (7.50 = 7.5).
- **Vocabulaire officiel** : عدد عشري، جزء صحيح، جزء عشري، فاصلة، عُشر/أعشار، جزء من مئة، جزء من ألف، كسر عشري، تأطير، حصر، إقحام، تقدير تقريبي.
- **Exemples types du guide** : « 9.25 = 9 + 2/10 + 5/100 » (p.30) ; « 7.83 et 7.84 », « 7.8 et 7.9 » (encadrement, p.83) ; « 6.275 », « 0.057 », « 0.04 » (p.30, 152).
- **Bornes de scope** :
  - ✅ INCLUS : sens du décimal (jusqu'aux **millièmes**), lecture/écriture, valeur de position après la virgule, comparaison/rangement rang par rang, encadrement/intercalation, zéros inutiles.
  - ⛔ EXCLU : nombres relatifs ; écriture scientifique ; arrondi formalisé au-delà de l'estimation (تقدير) ; **chiffres arabo-indiens** (toujours 0–9 latins).

##### Thème : **العمليّات على الأعداد العشريّة** (opérations sur les décimaux) — Périodes 3 → 5

- **Énoncé de scope (خارطة p.89, ligne 1)** : « إنجاز الـعـمـلـيّـات الأربـع في مجموعة الأعداد العشريّة » — réaliser **les quatre opérations** dans les décimaux, **mais** dans les bornes ci-dessous (les facteurs/diviseurs « décimaux » sont restreints).
- **Concepts / leçons (مذكرات + p.76–83, p.128, p.152)** :
  - **الجمع والطرح** : pose verticale **avec alignement des virgules** (آحاد تحت آحاد، أعشار تحت أعشار…), compléter la partie décimale par des zéros pour égaliser le nombre de chiffres, الاحتفاظ (retenue) / الاستلاف (emprunt), **تقدير رتبة المقدار** pour vérifier. Ex. p.83 « 143.78 = (12.07 + 9.5) + 4.78 », p.80 « 5.47 − 2.34 = 3.13 », p.152 « 6.275 ».
  - **الضرب** : « **ضرب عدد عشري في عدد صحيح طبيعي** » — on multiplie comme deux entiers puis on place dans le produit autant de chiffres après la virgule qu'il y en a dans **le décimal**. **الضرب في 10/100/1000** par déplacement de la virgule vers la droite (autant que de zéros).
  - **القسمة** : voir thème « القسمة » ci-dessous (commune entiers + extension décimale).
- **Bornes de scope** :
  - ✅ INCLUS : **addition & soustraction** de décimaux ; **multiplication d'un décimal par un entier naturel** ; multiplication par 10/100/1000.
  - ⛔ EXCLU : **× décimal × décimal** (multiplier deux décimaux entre eux) ; **division par un décimal** (le diviseur reste **entier**). Confirmé par les titres de leçons (p.90) : « ضرب عدد عشري في عدد **صحيح** », « قسمة عدد عشري على عدد **صحيح** » — jamais « عشري × عشري » ni « ÷ على عشري ».

##### Thème : **الضرب (الأعداد الصحيحة)** (multiplication des entiers) — entretien/extension ; théorie p.108

- **Concepts (p.108)** : **الوضع العموديّ** de la multiplication d'un entier par un **nombre à un, deux ou trois chiffres** (avec retenue) ; التوزيعيّة implicite « (.... + ....) × 28 ». Ex. : « 28 × 17 », « 77 × 34 », « 273 × 250 », « 351 × 205 », « 108 × 2004 », « 150 × 975 », « 49 × 5720 », « 17 × 107 ». Repérage/correction d'erreurs de pose (« 381 × 208 = 10668 »…).
- **Bornes** : ✅ multiplication posée par un multiplicateur **à plusieurs chiffres** (entiers). ⛔ produit de deux décimaux (cf. ci-dessus).

##### Thème : **القسمة** (division euclidienne + extension décimale) — Périodes 3 → 5 ; théorie p.112

- **Concepts (p.112 + مذكرات)** : **القسمة الإقليديّة** et son vocabulaire — **المقسوم، القاسم/المقسوم عليه، الخارج، الباقي** — avec la relation **المقسوم = (المقسوم عليه × الخارج) + الباقي** où **الباقي < المقسوم عليه** ; déterminer **le nombre de chiffres du خارج** avant de poser ; القسمة على **عدد ذي رقم واحد** puis على **عدد ذي رقمين** ; **تمديد القسمة** pour obtenir un **خارج عشري** (placer la virgule, ajouter des zéros) ; **قسمة عدد عشري على عدد صحيح** ; القسمة على 10/100 par déplacement de la virgule ; مسائل التوزيع/التقسيم بالتساوي.
- **Vocabulaire officiel** : قسمة، مقسوم، قاسم/مقسوم عليه، خارج، باقي، قسمة إقليديّة، تمديد القسمة.
- **Exemples types du guide (p.112)** : « 1800 ÷ 6 », « 1760 ÷ 8 », « 1092 ÷ 7 », « 275 ÷ 5 », « 8029 ÷ 4 », « 5132 ÷ 5 », « 7285 ÷ 9 », « 2145 ÷ 7 » ; table المقسوم/القاسم/الخارج/الباقي (« 369 ÷ 9 », « 1600 ÷ 8 », « 725 ÷ 6 »…).
- **Bornes** :
  - ✅ INCLUS : division par un entier **à un puis à deux chiffres** ; خارج décimal (extension) ; **décimal ÷ entier** ; ÷ par 10/100.
  - ⛔ EXCLU : **division par un décimal** (le القاسم reste entier) ; division de deux décimaux entre eux.

##### Thème : **الكسور** (fractions) — Périodes 3 → 4 ; cf. مذكرة « الكسرية ومجموعة الأعداد العشريّة » p.75

- **Concepts (chapitre publié `07-fractions`)** : معنى الكسر، البسط والمقام (numérateur/dénominateur) ; **الكسر من كمّية** (fraction d'une quantité) ; **الكسور المتساوية واختزال الكسر** (équivalence & simplification) ; مقارنة الكسور (même dénominateur ou par rapport à l'unité) ; **العلاقة بين الكسر والكتابة العشريّة** (fraction ↔ écriture décimale).
- **Vocabulaire officiel** : كسر، بسط، مقام، كسر من كمّية، كسور متساوية، اختزال، كسر عشري.
- **Bornes** : ✅ sens, fraction d'une quantité, équivalence/simplification, comparaison (même mقام ou vs 1), conversion fraction↔décimal. ⛔ addition/soustraction de fractions à dénominateurs différents (non au programme 5ème) ; × et ÷ de fractions.

##### Thème : **الحساب الذّهني** (calcul mental) — en continu (ligne 2 p.89)

- **Concepts** : « إجـراء عمليّـات ذهنيّـة » associé à chaque leçon (تكميل، تحديد رتبة، ضِعف/نصف، × et ÷ par 10/100/1000…). Le guide consacre p.91 une table « توزيع مواضيع الحساب الذّهني على دروس الرّياضيات ».
- **Bornes** : ✅ stratégies mentales dans le domaine de la leçon. ⛔ pas d'algorithme écrit imposé en calcul mental.

#### Domaine : **معالجة المعطيات** (données & statistique) — ligne 2 p.89 ; cf. p.110

- **Indicateur (خارطة p.89, ligne 2)** : « بناء جداول وبيانات إحصائيّة واستثمارها ».
- **Concepts (p.110)** : قراءة/بناء **جداول إحصائيّة** (ex. جدول أثمان التذاكر : 480/720/324/96…) ; استثمار المعطيات لحلّ مسائل.
- **Vocabulaire officiel** : جدول إحصائي، معطيات، بيانات.
- **Bornes** : ✅ tableaux/données simples, lecture & exploitation. ⛔ graphiques statistiques formalisés (diagrammes), moyennes/fréquences chiffrées au-delà de la lecture.

#### Domaine : **أنشطة القيس** (mesure / grandeurs) — ligne 3 p.89 ; théorie p.118

##### Thème : **القيس — الأطوال، الكتل، السّعات، الزّمن** (unités de mesure)

- **Indicateurs (خارطة p.89, ligne 3)** : « التّصرّف في وحدات قيس الكتل »، « ... الزّمن »، et (chapitre publié) les longueurs & capacités.
- **Concepts (p.118 + chapitre publié `08-mesure-grandeurs`)** :
  - **الأطوال** : km, hm, dam, **m**, dm, cm, mm.
  - **الكتل** : **t (الطن)**, **q (القنطار)**, kg, g (مذكرة « القنطار والطن »).
  - **السّعات** : hL, L, dL, cL, mL (p.118 : colonnes هل/دكل/ل/دسل/صل/مل).
  - **الزّمن** : اليوم، الساعة، الدقيقة، الثانية ; conversions ; opérations (جمع/طرح) dans le domaine du temps.
  - **بناء جدول التّحويل** et conversion entre unités par **× ou ÷ 10/100/1000** (y compris pour des **mesures décimales**) ; choix de l'unité adaptée ; résolution de problèmes après **توحيد الوحدة**.
- **Vocabulaire officiel** : قيس، وحدة، طول، كتلة، سعة، زمن ; km/hm/dam/m/dm/cm/mm، t/q/kg/g، hL/L/dL/cL/mL، يوم/ساعة/دقيقة/ثانية، جدول التّحويل.
- **Exemples types du guide (p.118)** : « 635 مل », « 58 دكل », « 2705 دسل », « 238 ل = 8 … + 3 … + 2 … » (décompositions par unités).
- **Bornes** : ✅ toutes ces unités + conversions (y c. mesures décimales) ; opérations sur le temps ; problèmes après unification. ⛔ unités d'aire/volume ici (l'aire est traitée au domaine géométrie ; **volumes = hors 5ème**).

#### Domaine : **الأنشطة الهندسيّة** (géométrie) — ligne 3 p.89 ; théorie p.35–54

##### Thème : **الأدوات والمستقيمات** (outils & droites) — Périodes 1 → 5 ; p.35–42, p.131–134

- **Outils (p.35–37)** : **المسطرة** (règle) et **المسطرة المدرّجة** (règle graduée — « لا يُسمح ... إلّا لرسم قطعة مستقيم طولها معلوم », p.36) ; **المنقلة** (rapporteur — « تستعمل لقيس زوايا وكذلك لرسم زوايا أقيستها معلومة (بالدّرجات) », p.36) ; **الكوس** (équerre/set-square — rsم زوايا قائمة، عمودي، متوازي ; كوس سليم/غير سليم, p.37) ; **البركار** (compas, p.43).
- **Concepts (p.38–42, 131–134)** : النقطة، المستقيم، **نصف المستقيم**، **قطعة المستقيم**، الزاوية ; **المستقيمات المتوازية (∥) والمتعامدة (⊥) والمتقاطعة** ; **إنشاء** عمودي/مواز بنقطة معلومة (règle + équerre ou compas) ; **الموسّط العمودي لقطعة** (médiatrice : ensemble équidistant, construite au compas, p.39–41).
- **Vocabulaire officiel** : نقطة، مستقيم، نصف مستقيم، قطعة مستقيم، متوازيان (∥)، متعامدان (⊥)، متقاطعان، عمود، الموسّط العمودي، مسطرة، منقلة، كوس، بركار.
- **Bornes** : ✅ droites ∥/⊥, construction au compas/équerre, médiatrice d'un segment. ⛔ coordonnées cartésiennes chiffrées formelles (le repérage sur **الشّبكة** reste par couples direction/pas — cf. ci-dessous).

##### Thème : **الزّوايا** (angles) — Périodes 1 → 4 ; p.36, p.44–48

- **Concepts (p.36, 44, 46)** : la زاوية, son rأس et ses ضلعان, sa فتحة ; types **قائمة، حادّة، منفرجة، مستقيمة** (droit, aigu, obtus, plat) ; **قياس الزاوية بالمنقلة بالدّرجات** ; **رسم زاوية de mesure donnée** au rapporteur ; angle droit (90°) construit (cf. inscrit dans un demi-cercle, p.44).
- **Vocabulaire officiel** : زاوية، رأس الزاوية، ضلعا الزاوية، فتحة، قائمة، حادّة، منفرجة، مستقيمة، درجة (°)، منقلة.
- **Exemples types du guide** : « زاوية قيسها 45 بالدّرجة », « 60 », « 75 », « 105 », « 135 », « 150 », « 165 بالدّرجة » (p.46) ; « 90° » (p.42, 44).
- **Bornes** :
  - ✅ INCLUS : **mesurer ET dessiner un angle en degrés avec la المنقلة (rapporteur)** ; classer قائمة/حادّة/منفرجة/مستقيمة.
  - ⛔ EXCLU : **la propriété « somme des angles d'un triangle = 180° »** (jamais énoncée ; relève des niveaux supérieurs). La note p.36 (angles « 360°÷n ») est un conseil au maître sur le choix des angles, **pas** une règle de somme angulaire.

##### Thème : **المثلّثات** (triangles) — Période 4 ; p.48–53

- **Concepts (p.48–53 + chapitre publié `11-geometrie`)** : رسم المثلّث من **أطوال أضلاعه** (ex. p.48/54 « 5 صم، 6 صم، 7 صم » ; « أب = 6، بج = 5، أج = 4 ») ; **تصنيف المثلّثات** : قائم الزاوية، متساوي الساقين، متساوي الأضلاع، مختلف الأضلاع ; **ارتفاعات المثلّث** (hauteurs — مذكرة « ارتفاعات المثلّث ») ; الوسط الهندسي.
- **Vocabulaire officiel** : مثلّث، ضلع، رأس، قائم الزاوية، متساوي الساقين، متساوي الأضلاع، مختلف الأضلاع، ارتفاع.
- **Bornes** : ✅ construire un triangle (côtés / éléments donnés), classer par côtés/angle, tracer les hauteurs. ⛔ **somme des angles = 180°** ; **aire du triangle** (non chiffrée à ce niveau).

##### Thème : **الرباعيّات** (quadrilatères) — Périodes 4 → 5 ; p.42–44

- **Concepts (p.42–44 + chapitre publié)** : **المربّع، المستطيل، المعيّن (rhombus)، متوازي الأضلاع** et leurs خاصيّات (côtés, parallélisme, angles, diagonales selon la figure) ; construction aux instruments.
- **Vocabulaire officiel** : مربّع، مستطيل، معيّن، متوازي الأضلاع، ضلع، زاوية قائمة، أضلاع متوازية، خاصيّة.
- **Bornes** : ✅ reconnaître/nommer/tracer ces quadrilatères et leurs propriétés. ⛔ aire au-delà du rectangle/carré (cf. thème محيط/مساحة) ; trapèze formalisé.

##### Thème : **الدائرة والقرص** (cercle & disque) — Période 2 ; p.43

- **Concepts (p.43 + chapitre publié)** : **الدائرة** (cercle) et **القرص** (disque), **المركز** (centre), **الشعاع** (rayon), **القطر = 2 × الشعاع** (diamètre) ; **رسمها بالبركار** (tracé au compas).
- **Vocabulaire officiel** : دائرة، قرص، مركز، شعاع، قطر، بركار.
- **Bornes** : ✅ centre/rayon/diamètre, tracé au compas, relation قطر = 2 × شعاع. ⛔ **aire du disque** (πr², = hors 5ème) ; longueur du cercle (circonférence) chiffrée.

##### Thème : **التناظر المحوري** (symétrie axiale) — Période 5 ; chapitre publié `12-symetrie`

- **Concepts** : **محور التناظر** (axe) ; **نظير نقطة** بالنسبة إلى مستقيم (à égale distance de l'axe, sur la perpendiculaire à l'axe) ; نظير قطعة وشكل ; **إنشاء النظير** على الورق المرصّع (papier quadrillé/pointé) et بالأدوات ; **محاور تناظر الأشكال المألوفة** (المربّع، المستطيل، المعيّن، المثلّثات، الدائرة، الحروف) ; خاصيّات التناظر (conservation des longueurs/angles).
- **Vocabulaire officiel** : تناظر محوري، محور التناظر، نظير نقطة/قطعة/شكل، ورق مرصّع.
- **Bornes** : ✅ symétrique d'un point/segment/figure par rapport à un axe, axes de symétrie des figures usuelles, propriétés. ⛔ symétrie centrale ; translations/rotations (non au programme 5ème).

##### Thème : **المحيط والمساحة** (périmètre & aire) — Période 5 ; p.128, chapitre publié `09-perimetre-aire`

- **Concepts (p.128 + chapitre publié)** :
  - **المحيط** : محيط المربّع = **الضلع × 4** ; محيط المستطيل = **(الطول + العرض) × 2** ; **محيط شكل مركّب** من مستطيلات ومربّعات (par somme des côtés — مذكرة n°10 « أحسب محيط شكل مركّب من مستطيلات ومربّعات », p.128).
  - **المساحة** : مساحة المربّع = **الضلع × الضلع** ; مساحة المستطيل = **الطول × العرض** ; **مساحة الأشكال المركّبة** المجمّعة من مستطيلات ; **وحدات المساحة** : **cm²، m²، km²** et la distinction nette entre vحدات المساحة et وحدات الطول, et entre **المحيط et المساحة**.
- **Vocabulaire officiel** : محيط، مساحة، ضلع، طول، عرض، شكل مركّب، صنتمتر مربّع (cm²)، متر مربّع (m²)، كيلومتر مربّع (km²).
- **Exemples types du guide (p.128)** : « مستطيل محيطه 24 صم », « مربّع محيطه 24 صم », « 18 دكم », « لفائف ذات 100 م » (سياج).
- **Bornes** :
  - ✅ INCLUS : périmètre **et aire** du carré, du rectangle et d'un **شكل مركّب** (rectangles/carrés) ; unités **cm²/m²/km²** ; distinction محيط/مساحة.
  - ⛔ EXCLU : **aire du triangle**, **aire du disque** (= niveaux supérieurs) ; **volumes/contenances en cube** (= 6ème) ; conversions d'aires au-delà des trois unités citées.

### 3. Notes pédagogiques / méthode

- **Public ~10–11 ans** → entrée dans l'**abstraction décimale** : la grande inflexion du niveau est le **nombre décimal** (sens, rangs après la virgule, comparaison rang par rang, quatre opérations dans les bornes) ; le guide y consacre une section-théorie entière (p.73–83) + nombreuses مذكرات.
- **Structure d'un درس (p.93)** : **3 حصص** par leçon — **استحضار/استكشاف → تدريب → إدماج + تقييم** ; توقيت أدنى **120 دق**, أقصى **180 دق**, معدّل **(120 + 180)/2 = 150 دق**. La 1ʳᵉ période amorce par **التّعرّف**, le الدّعم/العلاج vient en seconde semaine.
- **Outils géométriques maîtrisés (p.35–37)** : المسطرة المدرّجة (mesurer/tracer un segment de longueur connue **uniquement**), **المنقلة** (mesurer **et** tracer des angles **en degrés**), **الكوس** (angle droit, perpendiculaire, parallèle), **البركار** (cercle, médiatrice, reports de longueurs). Le guide insiste sur la **vérification de la justesse** des instruments (كوس سليم/غير سليم).
- **Angles en degrés, périmètre ET aire** : deux marqueurs forts du saut 5ème vs 3ème — les angles se **mesurent à la منقلة en degrés** (et non plus seulement par comparaison à l'angle droit), et l'**aire** (rectangle/carré/composé, cm²/m²/km²) s'ajoute au **محيط**.
- **Proportionnalité & pourcentage (p.55–66)** : introduits via le **التابع الخطّي** (application linéaire) et ses deux خاصيّات (additive et multiplicative), le **معامل التناسب**, le **الرابع المتناسب** (4ᵉ proportionnelle, par produit en croix : « 5/س = 3/7 → س = 21 »), la **النسبة المئويّة** simple (ex. « تخفيض 3% على 120 د = 3.600 د »), et le **سلّم الرسم** (échelle, ex. ratio 1/500000). C'est un domaine numérique majeur du niveau.
- **Calcul mental en continu** (p.91 : table de répartition) ; **données/statistique** par lecture/exploitation de tableaux (p.110).
- **Notation standard** : chiffres latins 0–9, **virgule décimale**, signes +, −, ×, ÷, <, >, =, ∥, ⊥, ° ; lecture/écriture LTR, **même en arabe** (le guide lui-même : « 49 × 5720 », « 143.78 = (12.07 + 9.5) + 4.78 », « 90° »).
- **Évaluation par période** : 5 فترات, chacune close par **أتدرّب على حلّ المسائل → أوظّف مكتسباتي وأقيّمها** ; le guide fournit des **الاختبارات التقييميّة** (p.167) et des **جذاذات التنشيط** modèles (p.137–157) + **حلول أتسلّى** (p.158).

### 4. Chapitrage retenu (→ alimente `manifest/5eme-base.json`)

> Slugs **alignés sur le contenu déjà publié** (`content/math-5eme/` — **12 chapitres**, titres/desc. arabes confirmés). Ordre du tableau = **displayOrder publié** (nombres → décimaux → comparaison décimaux → +/− → × → division → fractions → mesure → périmètre/aire → proportionnalité/% → géométrie → symétrie). Le guide ne distribue pas par « chapitre » mais par **5 فترات** (خارطة p.89) + **63 عناوين** de مذكرات (p.90) : la colonne « notion » mappe chaque slug à l'indicateur/leçon correspondant. Pas de manuel élève maths 5ème distinct ouvert ici → colonne pages « — » (le **كتاب التلميذ** est référencé par le guide ; les pages d'exercices y renvoient).

| #   | slug                                | notion (المجال / المؤشّر — خارطة p.89 / مذكرات p.90)                                                                  | période(s) | manuel élève (code · pages) |
| --- | ----------------------------------- | --------------------------------------------------------------------------------------------------------------------- | ---------- | --------------------------- |
| 1   | `01-grands-nombres`                 | الأعداد الطبيعيّة الكبيرة إلى الملايين (3 أصناف، قيمة الرقم، تفكيك، مقارنة/ترتيب) — خارطة p.89 ; p.106                | P1–P2      | —                           |
| 2   | `02-nombres-decimaux`               | الأعداد العشريّة : الجزء الصحيح/العشري، الفاصلة، الأعشار/الأجزاء من مئة/من ألف، القراءة/الكتابة — **p.73–75**         | P3         | —                           |
| 3   | `03-comparaison-decimaux`           | مقارنة وترتيب الأعداد العشريّة (رقمًا رقمًا)، التأطير/الحصر، الأصفار غير المفيدة — p.30, p.83                         | P3         | —                           |
| 4   | `04-addition-soustraction-decimaux` | جمع وطرح الأعداد العشريّة (محاذاة الفواصل، الاحتفاظ/الاستلاف، تقدير المقدار) — **p.76–83**, p.152                     | P3–P4      | —                           |
| 5   | `05-multiplication-decimaux`        | ضرب **عدد عشري في عدد صحيح**، الضرب في 10/100/1000 — خارطة p.89 ; (ضرب الصحيح p.108)                                  | P4         | —                           |
| 6   | `06-division`                       | القسمة الإقليديّة (مقسوم/قاسم/خارج/باقي)، على رقم ثمّ رقمين، خارج عشري، **عشري على صحيح**، ÷10/100 — **p.112**        | P3–P5      | —                           |
| 7   | `07-fractions`                      | الكسور : بسط/مقام، الكسر من كمّية، الكسور المتساوية/الاختزال، المقارنة، كسر↔عشري — مذكرة p.75                         | P3–P4      | —                           |
| 8   | `08-mesure-grandeurs`               | القيس : الأطوال (km…mm)، الكتل (t/q/kg/g)، السّعات (hL…mL)، الزّمن ؛ جدول التّحويل (×/÷ 10/100/1000) — **p.118**      | (transv.)  | —                           |
| 9   | `09-perimetre-aire`                 | المحيط (ضلع×4 ، (ط+ع)×2 ، شكل مركّب) والمساحة (ض×ض ، ط×ع ، مركّب) ، وحدات cm²/m²/km² — **p.128**                      | P5         | —                           |
| 10  | `10-proportionnalite-pourcentage`   | التناسب : التابع الخطّي وخاصيّاته، معامل التناسب، الرابع المتناسب، النسبة المئويّة، سلّم الرسم — **p.55–66**          | P4–P5      | —                           |
| 11  | `11-geometrie`                      | المتوازيات/المتعامدات، الزوايا (بالمنقلة بالدّرجات)، المثلّثات، الرباعيّات، الدائرة (الشعاع/القطر)، الموسّط — p.35–54 | (transv.)  | —                           |
| 12  | `12-symetrie`                       | التناظر المحوري : محور التناظر، نظير نقطة/قطعة/شكل، الإنشاء، محاور تناظر الأشكال المألوفة — chapitre publié           | P5         | —                           |

> **Manuel élève** : le guide renvoie à un **كتاب التلميذ** (les تمارين numérotées et les مذكرات المراجعة p.95–136 en sont l'écho), mais aucun PDF de manuel élève maths 5ème n'a été ouvert ici → colonne `pages` = **N/A** (à compléter si le `كتاب التلميذ` correspondant est ajouté dans `cnp-officiel/`).

### 5. Sources croisées

- **Guide enseignant** : `502503P00` — « رياضيّات — دليل المعلّم للسنة الخامسة » (المركز الوطني البيداغوجي ; auteurs الباجي القروي، حسين المسلمي، البشير البرثاوي، توفيق البدوي) — seule source officielle utilisée.
- **Niveau précédent** : `4eme-base/maths.md` (non encore transcrit au moment de cette rédaction) — pour les **bornes inter-niveaux** : la 5ème _ajoute_ les **nombres décimaux** et leurs opérations (dans les bornes), la **division** étendue (خارج عشري, ÷ par 2 chiffres), la **proportionnalité & pourcentage**, l'**aire** (en plus du périmètre), les **angles mesurés en degrés à la منقلة**, le **moussط العمودي**, la **symétrie axiale**, et porte le plafond des naturels aux **millions**.
- **Niveau suivant** : `6eme-base/maths.md` — pour la borne haute : **× décimal × décimal**, **÷ par un décimal**, **aire du triangle/du disque**, **somme des angles = 180°**, **volumes** relèvent de la 6ème+ (exclus en 5ème).
- **Taybah** (`taybah/5eme-base.md`, si présent) : séquençage trimestriel — à croiser pour mapper 5 فترات ↔ 3 trimestres (non fait ici ; le calendrier des 5 فترات est en p.92).
- **Contenu application** : `math-5eme` (**12 chapitres publiés**) — slugs du §4 alignés dessus (aucun écart de couverture).
- **Divergences signalées** : aucune divergence de scope guide↔contenu publié relevée. Voir §6 pour les imprécisions de pagination de l'index.

### 6. Incertitudes / à revérifier

- **Pagination des leçons (index p.90) approximative** : l'**index des 63 leçons** (p.90) est imprimé en **4 colonnes interleavées** ; les **titres** ont été lus de façon fiable (ils fixent le scope et l'alignement des 12 chapitres), mais le **numéro de page exact de chaque leçon** n'a pas été reporté 1-à-1 (plusieurs cellules se chevauchent visuellement). Les pages **theory** citées en §0/§2 (p.73–83 décimaux, p.108 ×, p.112 ÷, p.128 محيط مركّب, p.55–66 تناسب, p.35–48 géométrie) ont été **ouvertes et vérifiées** directement. Rouvrir p.90 à 240 dpi croppé colonne par colonne si l'on veut le séquençage exhaustif leçon→page.
- **Plafond des naturels (millions vs 9 chiffres)** : la خارطة (p.89) et les مذكرات parlent des **3 classes (الوحدات/الآلاف/الملايين)** → **7 chiffres**. Le chapitre publié `01-grands-nombres` écrit « إلى الملايين (حتى 9 أرقام) ». Les **9 chiffres** = la classe des millions complète (jusqu'à 999 999 999) ; les **exemples du guide** vus montent à 6 chiffres (309 810 ; 162 369). Borne retenue : **millions, 3 classes** (cohérent avec les deux). À confirmer sur le كتاب التلميذ si des nombres à 8–9 chiffres y figurent explicitement.
- **Aire (مساحة) — théorie dans les مذكرات, pas en section-théorie** : la section-théorie géométrie (p.35–54) traite le **محيط/مركّب** (p.128) et la construction, mais l'**aire chiffrée** (ض×ض, ط×ع, unités cm²/m²/km²) est portée par les **مذكرات + le chapitre publié `09-perimetre-aire`** ; les titres de leçons « أحسب مساحة... » le confirment, mais la page-théorie dédiée à la **مساحة** n'a pas été isolée nominativement (chercher la مذكرة « مساحة المستطيل/المربّع » dans p.95–136 pour la citer précisément).
- **Décimaux — bornes ×/÷ (point sensible)** : confirmé **par les titres de leçons** (p.90) « ضرب عدد عشري في عدد **صحيح** » et « قسمة عدد عشري على عدد **صحيح** » + par l'absence de toute leçon « عشري × عشري » ou « ÷ على عشري ». Si une édition/manuel-élève ultérieur introduisait un avant-goût de ×/÷ par un décimal, le re-vérifier — en l'état, **hors-scope** (= 6ème).
- **5 périodes (confirmé)** : libellés explicites **الفترة الأولى (1) → الخامسة (5)** en tête de la خارطة (p.89) **et** datés par le calendrier scolaire (p.92). La correspondance 5 فترات ↔ 3 trimestres (Taybah) n'a pas été établie ici.
- **خارطة البرنامج (p.89) dense/rognée** : la grille a été lue à **240 dpi puis croppée** par colonnes de période ; la colonne « الفترة الأولى (1) » est partiellement en marge droite. Les **libellés de mؤشّرات** des 3 lignes (domaines) ont été lus de façon fiable et recoupés avec les sections-théorie et le contenu publié ; aucune zone marquée `[?]`. Rouvrir p.89 croppé cellule par cellule (période × domaine) si l'on veut la mؤشّر exacte par couple (période, domaine).
- **Lecture vision** : les énoncés autoritatifs — المنقلة « لقيس ورسم زوايا (بالدّرجات) » (p.36), الكوس (p.37), الموسّط العمودي (p.39–41), خارطة 5 فترات × 3 مجالات (p.89), التّوزيع السّنوي daté (p.92), décimaux p.74–75, × p.108, ÷ p.112, محيط مركّب p.128, تناسب/نسبة مئويّة p.56–61 — sont **fiables**. Aucune zone marquée `[?]`.
