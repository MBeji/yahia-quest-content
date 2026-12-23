# العربية / Arabe — 2ème année secondaire, section Lettres (شعبة الآداب) · programme officiel CNP

> **Sources** (manuel élève seul — **pas de guide enseignant au corpus** pour ce couple matière/niveau) :
>
> - **Manuel élève, tome 1** : « **عيون الأدب — لتلاميذ السنة الثانية من التعليم الثانوي — الجزء الأوّل** »
>   (الجمهوريّة التّونسيّة، وزارة التّربية، المركز الوطني البيداغوجي). **تأليف** : منية قاره بيبان (متفقّدة أولى
>   للمدارس الإعداديّة والمعاهد)، سامي الرحموني (متفقد المدارس الإعداديّة والمعاهد)، مجيد الشارني (متفقد أوّل
>   للمدارس الإعداديّة والمعاهد)، محمد المومني (مدرّس مبرّز). **تقويم** : الهادي بوحوش، الصّادق بن عمران (متفقّدان
>   عامّان للتربية). Fichier `201202P00.pdf` — **256 pages**. **Pages lues** : voir §6.
> - **Manuel élève, tome 2** : même titre, « **الجزء الثّاني** » (mêmes auteurs/évaluateurs/éditeur).
>   Fichier `201203P00.pdf` — **288 pages**. **Pages lues** : voir §6.
>
> **Transcrit le** : 2026-07-30. **Chapitrage re-grainé le** : 2026-07-30. **Statut** : transcription fidèle
> **partielle** — **le seul المحور الأوّل (الشّعر الجاهلي, tome 1, p.5–83) est transcrit à profondeur de**
> **génération** (chaque texte, chaque rubrique du جهاز البيداغوجي, encadrés et ورقات منهجيّة verbatim, bornes
> ✅/⛔) ; il porte à lui seul **5 des 13 chapitres** du chapitrage (§4), un par **ورقة منهجيّة**. Les **8 autres
> chapitres sont codifiés au chapitrage (§4) avec leurs bornes de pages CONSTATÉES**, mais **non encore
> transcrits** — fiche **reprenable** (cf. registre `suivi/2eme-sec-lettres.json`, LA source de vérité de la
> couverture).
> ⚠️ **Génération (LOT B) RESTREINTE** : R-5 se lisant **au chapitre** depuis la décision du 2026-07-29, les
> **seuls chapitres `01-gharad-shiri`, `02-gharad-fakhr`, `03-gharad-madh`, `04-gharad-ritha` et
> `05-gharad-ghazal` sont générables** — ce sont les cinq chapitres du محور الأوّل, dont la transcription est
> déjà à profondeur de génération ; les 8 autres restent interdits tant que leur section n'est pas transcrite.
> La liste fait foi dans `chapitresGeneration` du registre, et `programme:check` la vérifie contre le
> chapitrage du manifeste.
>
> **Langue CONSTATÉE** : **arabe** (page de titre, corps du manuel, appareil pédagogique — intégralement en
> arabe ; conforme à `docs/lycee-architecture.md` §4). **gradeSlug** : `2eme-sec-lettres`.
> **subject id** attendu : `arabic-2eme-sec-lettres`.
>
> ⚠️ **Manuel PARTIELLEMENT sectionné — fait vérifié, à retenir avant toute réutilisation.** Le manuel n'est
> **pas dédoublé par شعبة au catalogue CNP** — un seul code par tome (`201202`, `201203`), contrairement à
> l'histoire (`207202` « شعبتي الآداب و الاقتصاد والخدمات » vs `207271` « شعبتي العلوم و تكنولوجيا الإعلاميّة »)
> et à la géographie (`206203` vs `206271`) — et **sa page de titre ne mentionne aucune شعبة** (« لتلاميذ السنة
> الثانية من التعليم الثانوي », sans plus). **Mais** le tome 2 porte **deux محاور خامس explicitement
> sectionnés dans leur titre même** (relevés au فهرس p.285–286 et sur les pages de garde p.102 et p.174) :
>
> - « **المحور الخامس (المسلك الآداب) : من أشكال القصّ العربيّ الحديث : الرّواية** » — p.102–173
>   (نجيب محفوظ، خان الخليلي) → **c'est celui de cette fiche** ;
> - « **المحور الخامس (المسلك : العلوم/تكنولوجيا الإعلاميّة/الاقتصاد والخدمات) : النصّ المسرحي : بجماليون للحكيم** »
>   — p.174–237 → **hors scope de la section Lettres** (⛔ voir §4).
>
> **Conséquence** : les محاور 1 à 4, le التواصل الشفويّ et les ورقات لغويّة sont **communs aux quatre sections
> de 2ème sec** ; seul le محور 5 diverge. Le chapitrage étant donc **structurellement** différent d'une section
> à l'autre, `docs/lycee-architecture.md` §2 impose des **répertoires de contenu séparés dès le départ**
> (pas de `compileTo`). ⚠️ Côté registre, une source ne peut être revendiquée que par **une** fiche (R-4) :
> une future fiche `2eme-sec-eco-services`/`2eme-sec-info` devra **renvoyer à celle-ci** (ou citer les tomes
> en `sourcesLibres`), jamais revendiquer `201202`/`201203`.

## 1. Cadre & compétences (المقدّمة, tome 1 p.3–4 et tome 2 p.3–4 — texte identique)

Le manuel ne comporte **aucun cadre de compétences formalisé** (pas de « الكفاية المستهدفة » ni de
« المعايير » : c'est le rôle du guide enseignant, **absent du corpus**). Les finalités sont portées par la
**مقدّمة**, adressée à l'élève et signée « المؤلِّفون ». Elle annonce deux blocs (marqués par un astérisque) :

- **« طبيعة المادّة »** — l'arabe y est présenté comme une branche du champ des langues, « ينعقد على التّواصل
  مهارة لا تمام لها إلاّ بالقراءة والكتابة والمشافهة » : un **ثالوث** de trois compétences dont la structure du
  manuel est le décalque —
  - **مهارة القراءة** : « انتقاء لمنتخبات من عيون أدبنا العربيّ قديمه وحديثه منظومه ومنثوره » — d'où le titre du
    manuel (« لعلّه السرّ الأوّل في تسمية الكتاب ») ; منتخبات voulues « وفيّةً لأهداف البرنامج مستجيبةً لما
    تحتاجان إليه في مثل هذه السنّ محترمةً لما حصل لديكما من مكتسبات ».
  - **مهارة الكتابة** : « حاضرة في جلّ نصوص الكتاب الأدبيّة إن لم نقل كلّها » via des activités « تستدعي التدوين
    وتتطلّب الفهم والتّفكيك والتّصميم فالتّحرير », et via les **ورقات منهجيّة**, à double visée : donner « مفاتيح
    للقراءة » (approches أغراضيّة / أجناسيّة / تاريخيّة / أدبيّة عامّة) et faire acquérir « آليّات في التحليل يُبنى
    بها التّحرير » — nommément « **التحليلَ الأدبيَّ والمقالَ ودراسةَ النصّ** » (les trois exercices scolaires visés).
  - **مهارة التّواصل الشّفويّ** : « المهيمنة على القضايا الحضاريّة », adossée à des supports choisis pour être
    « مدعاة للتّحليل والاختلاف في المواقف », dans le respect de « آداب الحوار ومقتضياته » et d'un « استعمال سليم
    للّسان العربي ». Cet objectif est prolongé par les **ورقات لغويّة**, « منطلقا وحصيلة » des leçons de langue,
    pour « مزيد التمكّن من نظام لغتنا العربيّة وآليّاتها النّظميّة ».
- **« أهداف المادّة »** — « تأصيل المتعلّم في هويّته الحضاريّة، والإسهام في نحت شخصيّته نحتا ينبذ التعصّب
  والانغلاق ويؤمن بالانفتاح الخلاّق على الآخر وثقافته، وتمكينه من الأدوات المنهجيّة والفكريّة التي تجعله
  "يتعلّم كيف يتعلّم" ».

La مقدّمة précise aussi que le manuel « ينتسب إلى جيل جديد من البرامج » et qu'il est « **مسار أوّل من مسارات
عِشرة** » (premier volume d'une série qui accompagne l'élève au-delà de l'année).

**Le جهاز البيداغوجي est explicitement décrit** dans la مقدّمة (tome 1 p.4) comme une progression en cinq
temps, et c'est **exactement** l'appareil qui encadre chaque texte du manuel (§3) : « تذليل صعوبات المعجم »
(→ rubrique `اعرف`, « منطلقه ردّ الكلمة إلى جذرها فصيغتها وحضورها القاموسيّ والسّياقيّ في النصّ ») → « الحفز على
التفكيك مرحلة تأسيسيّة » (→ `فكّك`) → « الدّعوة إلى تحليل لا تُدرك فيه دلالات النصّ ومقاصده إلّا بالانطلاق من
مبانيه » (→ `حلّل`) → « التّقويم مرقى عرفانيّا » (→ `قوّم`) → « التوسّع سبيلا لتجاوز النصّ وتوسيع آفاق القراءة »
(→ `توسّع`).

## 2. Plan annuel (المخطّط السّنوي)

⚠️ **Aucune répartition annuelle ou trimestrielle (توزيع سنوي / ثلاثي) n'est imprimée dans les deux tomes**
(vérifié sur les pages liminaires p.1–8 des deux tomes, et sur les 4 pages de la مقدّمة). Le manuel ne fournit
qu'un **ordre** — celui des محاور — et pas un calendrier. Le séquençage trimestriel devra venir d'une source
externe (guide enseignant absent du corpus, ou fichiers école).

La structure annuelle **constatée** est donc :

| ordre | unité                                                                         | tome | pages       |
| ----- | ----------------------------------------------------------------------------- | ---- | ----------- |
| 1     | المحور الأوّل : الشّعر الجاهلي                                                | 1    | p.5–83      |
| 2     | المحور الثاني : التجديد في الشّعر العربيّ في القرن الثاني للهجرة              | 1    | p.85–173    |
| 3     | المحور الثالث : من أشكال القصّ في الأدب العربيّ القديم — النّـادرة            | 1    | p.174–222   |
| 4     | التواصل الشفويّ (1)                                                           | 1    | p.223–241   |
| 5     | ورقات لغويّة (1)                                                              | 1    | p.242–252   |
| 6     | المحور الرابع : الرّومنطيقيّة في الأدب العربيّ                                | 2    | p.5–101     |
| 7     | المحور الخامس **(المسلك الآداب)** : الرّواية — خان الخليلي                    | 2    | p.102–173   |
| —     | _(المحور الخامس المسلك العلوم/تكنولوجيا/الاقتصاد : بجماليون — ⛔ HORS SCOPE)_ | 2    | _p.174–237_ |
| 8     | التواصل الشفويّ (2)                                                           | 2    | p.238–265   |
| 9     | دلالات الصيغ الصرفيّة (ورقات لغويّة 2)                                        | 2    | p.266–283   |

⚠️ **Cette table est l'ordre des UNITÉS du manuel (9), pas le chapitrage (13).** Depuis la décision du
2026-07-30, l'unité 1 (المحور الأوّل, 79 pages et 16 نصوص مختارة) est éclatée en **cinq chapitres, un par
ورقة منهجيّة** — voir §4, qui est la seule table à faire foi pour `manifest/2eme-sec-lettres.json`.

Chaque محور suit rigoureusement le même montage (constaté sur les cinq محاور) : **page de titre** →
**فهرس المحور** (tableau à 3 colonnes : `ترتيب النّصوص` · `العنوان` · `مراكز الاهتمام`, **sans numéros de page**)
→ garde « **نصوص تمهيديّة** » puis les textes introductifs (critique/histoire littéraire, chacun clos par un
encadré `مراكز الاهتمام`) → garde « **نصوص مختارة** » puis les textes littéraires, chacun avec l'appareil complet
(§3) et entrecoupés de **ورقات منهجيّة** « كيف أقرأ : … » → garde « **نصوص تكميليّة** » puis les textes
complémentaires (critique moderne, `مراكز الاهتمام`) → **ثبت بيبليوغرافي** de clôture.

## 3. Notes pédagogiques / méthode (démarche constatée dans le manuel)

**Appareil attaché à CHAQUE texte choisi** (relevé identique sur les 16 textes du محور 1) :

1. **`تمهيد`** — encadré d'entrée en matière : contexte historique/biographique ou citation d'un critique
   ancien, avec sa référence. C'est lui qui installe le pacte de lecture du texte.
2. **`اعرف`** — élucidation lexicale, en sous-rubriques : **`الأعلام`** (personnes), **`الأماكن`** (toponymes,
   quand il y en a), **`الشـرح`** (glossaire mot → glose, numéroté et renvoyant aux appels du poème ;
   4 à 20 entrées par texte). Conforme à la مقدّمة : la glose part du **جذر** puis de la **صيغة**.
3. **`فكّـك`** — consignes de segmentation du texte (découper en unités, repérer les articulations,
   nommer les mouvements) : la « مرحلة تأسيسيّة » annoncée.
4. **`حلّـل`** — 2 à 5 consignes d'analyse, toujours **adossées aux « مباني »** (lexique, champs sémantiques,
   syntaxe, images, rythme) avant la « دلالة ».
5. **`قـوّم`** — une consigne d'évaluation/jugement (souvent : discuter une thèse, apprécier une valeur).
6. **`توسّـع`** — élargissement : comparaison avec un autre texte, tableau à compléter (appariement de
   proverbes p.48, tableaux de sens p.62/p.68), recherche documentaire.
7. **`إضاءات`** — encadré de langue/rhétorique : un fait de langue ou une figure relevée dans le texte
   (ex. `الالتفات` p.58 ; `ردّ الأعجاز على الصدور`, `الجناس` p.64 ; `لا أبا لك`, `الإيجاز` p.71) ; parfois un
   **tableau de تقطيع** (scansion : p.75, sur le vers 4 — 4 colonnes segment / schéma / تفعيلة / grammaire).
   Ailleurs le تقطيع est **demandé sans corrigé**, en consigne de `توسّع` (p.24, p.54, p.71).
8. **`شذرات`** — citation critique de clôture (ancienne ou moderne), avec référence complète
   (ابن رشيق، العمدة ; قدامة بن جعفر، نقد الشعر ; أبو هلال العسكري، ديوان المعاني ; طه حسين ; ريجيس بلاشير ;
   توفيق بكار ; حسين الواد ; وهب أحمد روميّة ; كمال أبو ديب ; أدونيس).

**ورقات منهجيّة** — intercalées entre les textes, toutes titrées « **كيف أقـرأ : …** », bâties sur le même
gabarit : **حدّ الغرض** (définition du genre/غرض) + un ou deux **tableaux `مراكز الاهتمام`** (motifs regroupés
par familles, étiquetées verticalement) + une liste de **`وظائف`** (fonctions du غرض). Celles du محور 1 :
`الغرض الشعريّ` (p.34), `غرض الفخر` (p.44), `غرض المدح` (p.52), `غرض الرثاء` (p.59), `غرض الغزل` (p.65),
`غرض الهجاء` (p.150 — **محور 2**, et non محور 1 : voir §4, le sort de الهجاء). **Ces cinq ورقات du محور 1 sont
exactement le grain du chapitrage retenu** (§4) : un chapitre par ورقة. Le tome 1 en compte 10, le tome 2 également 10 (فهرس الورقات المنهجيّة,
p.256 et p.287) — celles du tome 2 portent sur le **récit** (المكان، السّرد، الشّخصيّة القصصيّة، الزّمن) et sur le
**théâtre** (النصّ المسرحي، أقسام المسرحيّة، الحوار المسرحيّ، وظائف الحوار، الإشارات الرّكحيّة، الشّخصيّة المسرحيّة).

**Textes تمهيديّة / تكميليّة** — prose critique, sans `اعرف`/`فكّك`/`حلّل`/`قوّم` : ils se closent seulement sur un
encadré **`مراكز الاهتمام`** (3 puces) et portent des **notes de bas de page** référencées. Ils ne sont donc pas
des supports d'exercice de langue mais des apports de savoir (histoire littéraire, théorie de la قصيدة).

**Iconographie** — chaque محور intègre des planches pleine page **légendées et référencées** (cartes
historiques p.7–8 du tome 1 ; مشجّر أنساب القبائل p.17–18 ; peintures : الحبيب بلال p.20, فرانز مارك p.72,
…) recensées dans un **فهرس الرّسوم** en fin de tome (p.256 ; p.288).

**Notation & pièges** — chiffres **occidentaux** dans le manuel comme ici (numéros de vers, de notes, de
pages). Les vers sont imprimés **hémistiche par hémistiche** (صدر / عجُز) : toute restitution doit conserver
la césure. Les textes sont **entièrement vocalisés** (شكل) : la vocalisation est porteuse d'information
(إعراب) et fait partie du texte officiel.

## Chapitres transcrits

Le premier محور du manuel « عيون الأدب » (tome 1, code CNP 201202) couvre les pages 5 à 83 et se compose de **22 textes** répartis en trois sections — **3 نصوص تمهيديّة** (p.10–16, prose critique et historique), **16 نصوص مختارة** (p.22–75, poésie jahilite avec l'appareil pédagogique complet) et **3 نصوص تكميليّة** (p.77–81, prose critique ancienne et moderne) — auxquels s'ajoutent **5 ورقات منهجيّة** intitulées « كيف أقـرأ : … » (p.34, 44, 52, 59, 65). Le montage est régulier : chaque texte مختار porte un mètre (البحر) indiqué entre parenthèses, une référence bibliographique en pied de texte, et un جهاز pédagogique en rubriques fixes — `تمهيد :` → les vers numérotés → `اعرف` (`الأعلام :` / `الأماكن :` / `الشـرح :`) → `فكّك` → `حلّل` → `قوّم` → `توسّع` → `إضاءات` → `شذرات` — annoncé dès l'avant-propos p.4 en cinq termes verbatim : « تذليل صعوبات المعجم » — « الحفز على التفكيك » — « الدّعوة إلى تحليل » — « التّقويم » — « التوسّع ». Les 3 textes تمهيديّة et les 3 textes تكميليّة, eux, n'ont **aucune** rubrique de questions : ils se ferment sur un seul encadré, « مراكز الاهتمام ». Le **فهرس du محور (p.6)** donne pour chaque texte son ordre (« ترتيب النّصوص »), son titre (« العنوان ») et ses « مراكز الاهتمام », mais **aucun numéro de page** : la pagination des textes n'est reconstituable que par parcours du manuel.

> **Grain du chapitrage — décision de Mohamed du 2026-07-30.** Ce محور n'est **pas** un chapitre
> unique : il est éclaté en **cinq chapitres, un par ورقة منهجيّة « كيف أقـرأ »** (p.34, 44, 52, 59, 65) — le découpage que le manuel s'impose à lui-même. Motif : 79 pages et 16 نصوص مختارة en un seul
> chapitre donneraient soit un chapitre démesuré soit un chapitre superficiel, et re-découper **après**
> génération casserait les slugs, qui sont l'identité d'un chapitre (progression élève, répétition
> espacée, tentatives y sont rattachées).
>
> ⚠️ **Le sort de الهجاء.** Le manuel retient **cinq** أغراض — المدح، الفخر، الغزل، الرثاء، **الهجاء**
> (ورقة « الغرض الشعريّ », p.34) — mais seuls **quatre** ont une ورقة منهجيّة dans ce محور. **الهجاء n'en a**
> **pas** : aucun نصّ مختار ne lui est consacré (le فهرس p.6 n'en porte aucun), et sa propre ورقة
> « كيف أقـرأ : غرض الهجاء » se trouve **p.150, dans le محور الثاني** (cf. §3). Il n'y a donc **pas de**
> **6ᵉ chapitre pour الهجاء** : il est nommé — et seulement nommé — là où le manuel le nomme, au chapitre
> **C1** qui porte la ورقة p.34 (liste des cinq أغراض ; « لا تحتاج مداخل استهلاليّة كغرضي الرثاء والهجاء ») et,
> incidemment, dans le `حلّل` 4 du texte 4 p.33 (« بعض المعاني الهجائية ») ; il sera traité au fond dans
> `06-tajdid-shir-qarn-thani`, le chapitre qui contient sa ورقة.
>
> Les cinq sections C1→C5 **redistribuent** la transcription intégrale déjà établie — aucun texte n'est
> réécrit, aucun n'est perdu. Les blocs **transversaux** (Concepts / notions, Vocabulaire officiel,
> Textes & exemples types, Bornes de scope) et le **ثبت بيبليوغرافي** de clôture sont relevés sur
> l'**ensemble** du محور : ils restent groupés en **C1** et valent pour les cinq chapitres.

## C1 Chapitre 1 — المحور الأوّل : الشّعر الجاهلي — الغرض الشعريّ (`01-gharad-shiri`, tome 1, p.5–34 et p.76–83, transcrit à profondeur de génération)

Chapitre de la **notion générale** : ce que le manuel installe avant tout غرض particulier. Il réunit ce
que le manuel place **avant** la première ورقة منهجيّة — l'ouverture du محور (p.5–9, dont le فهرس p.6 et les
deux cartes p.7–8), les **3 نصوص تمهيديّة** (p.10–16) et les planches généalogiques (p.17–18), la garde
« نصوص مختارة » et la notice de طرفة بن العبد (p.19–21), les **4 textes de la معلّقة de طرفة** (p.22–33,
le seul poème lu comme un parcours complet طلل → نسيب → راحلة → فخر → حكمة), puis la **ورقة منهجيّة**
« كيف أقرأ : الغرض الشعريّ » (p.34) qui clôt ce parcours — et, en fin de محور, les **3 نصوص تكميليّة**
(p.76–81) sur la **بنية القصيدة** et le **الرّحيل** ainsi que le **ثبت بيبليوغرافي** (p.82–83). Le
rattachement des تكميليّة ici est **constaté**, non arbitraire : ils portent sur les أقسام القصيدة, sur le
débat ancien/moderne autour de la بنية et sur le هاجس الرّحيل — exactement l'objet de la ورقة p.34 (مداخل
الأغراض، المقدّمات، المقام الشعريّ) — et le `قوّم` du texte 4 (p.33) renvoie nommément l'élève au
« النص التكميلي الأوّل لابن قتيبة ».

- **Montage (fidèle au manuel)** :

  - **Ouverture** (p.5–9) :
    - **p.5** — page de titre du محور (planche décorative) : bandeau bleu « المحــــور الأوّل », sous-titre magenta « الشّعر الجاهليّ ». Aucun texte courant, aucune pagination imprimée. Borne d'ouverture du محور.
    - **p.6** — « فهــرس المحــور الأوّل », bandeau bleu « الشّعر الجاهلي », tableau à 3 colonnes (« ترتيب النّصوص » | « العنوان » | « مراكز الاهتمام ») réparti en trois sections dont les en-têtes sont imprimés « I – النصوص التمهيدية », « II- النصوص المختارة », « III- النصوص التكميليّة ».

      **I – النصوص التمهيدية**

      | N°  | العنوان                   | مراكز الاهتمام                                              |
      | --- | ------------------------- | ----------------------------------------------------------- |
      | 1   | في معنى الجاهليّة         | – مدلول الجاهليّة في المعاجم والقرآن وبعض القراءات النقدية  |
      | 2   | رواية الشّعر في الجاهليّة | – طرائق انتقال الشعر الجاهلي من طور الرواية إلى طور التدوين |
      | 3   | من مظاهر التنوّع القبلي   | – القبائل المترحّلة والقبائل المقيمة                        |

      **II- النصوص المختارة** (les 4 premiers titres sont regroupés sous l'accolade « معلّقة طرفة بن العبد »)

      | N°  | العنوان                      | مراكز الاهتمام                        |
      | --- | ---------------------------- | ------------------------------------- |
      | 1   | لخولة أطلال                  | –الاستهلال الطّللي والنسيب            |
      | 2   | عوجاء مرقال                  | –صفة الرّاحلة ووظائفها                |
      | 3   | ثلاث هنّ من عيشة الفتى       | –غرض الفخر : اللهو ومفهوم الفتوّة     |
      | 4   | ستبدي لك الأيام ما كنت جاهلا | –غرض الفخر : تفصيل المناقب            |
      | 5   | لنا الدّنيا ومن أضحى عليها   | –الفخر بالقبيلة                       |
      | 6   | أغشى الوغى وأعفّ عند المغنم  | –الفخر بالذات                         |
      | 7   | ليس على ناري حجاب            | –الفخر بالمحامد والشّيم               |
      | 8   | إنّي مانع جاري               | –مدح المآثر                           |
      | 9   | ضرّاب الكماة                 | –مدح الفروسيّة والشّيم                |
      | 10  | حامي العرين                  | –الرّثاء : التفجع والتأبين            |
      | 11  | تلَف مُقيمٌ                  | –الرّثاء : التفجع والتّأمّل           |
      | 12  | بدا لي وجه نُعْمٍ            | –النّسيب : مكوّناته ومعانيه           |
      | 13  | يا طائر البان                | –الغزل : أحوال المحبّ                 |
      | 14  | تداويت منها بها              | –صفة الخمرة وصورة مجالس الشراب        |
      | 15  | من حكم الجاهليّين            | –الحكمة : منظومة القيم عند الجاهليّين |
      | 16  | الخير بنواصي الخيل معصوب     | –صفة الخيل وصلتها بعالم الصحراء       |

      **III- النصوص التكميليّة**

      | N°  | العنوان                                                   | مراكز الاهتمام                                 |
      | --- | --------------------------------------------------------- | ---------------------------------------------- |
      | 1   | في بنية القصيدة                                           | – أقسام القصيدة وعلل انتظامها عند ابن قتيبة    |
      | 2   | هيكل القصيدة الجاهلية بين التراث النقدي والدراسات الحديثة | – المواقف من بنية القصيدة العربية قديما وحديثا |
      | 3   | هاجس الرحيل في الشعر الجاهلي                              | – تجليّات الرّحيل ودلالاته                     |

    - **p.7** — planche pleine page, carte historique en couleurs de la péninsule arabique et du Croissant fertile, deux encarts et une boîte de légende. Légende verbatim : « توزيع القبائل العـربيّة قبل ظهور الإسلام » / « المرجع : د. حسين مؤنس. » / « أطلس تاريخ الإسلام – القاهرة – الزهراء للإعلام العربي – ط 1 – 1987 ». Toponymes lisibles dans les encarts : « دولة الروم »، « دولة الغسّاسنة ». ⚠️ **ILLISIBLE** : la quasi-totalité des noms de tribus et de lieux portés sur la carte, la boîte de légende et le contenu des cartons (caractères manuscrits très fins).
    - **p.8** — seconde carte pleine page, carton de légende en haut à gauche. Légende verbatim : « الأحلاف القبليّة العـربيّة قبل ظهور الإسلام » / « المرجع : د. حسين مؤنس. » / « أطلس تاريخ الإسلام – القاهرة – الزهراء للإعلام العـربي – ط 1 – 1987 » (millésime lu 1987, identique à p.7). Zone nommée lisible : « منطقة عوالي نجد ». ⚠️ **ILLISIBLE** : noms de tribus/lieux et texte intégral du carton de légende.
    - **p.9** — page de titre de rubrique (planche décorative), calligraphie magenta : « نصوص تمهيديّة ». Ouverture de la section I.

  - **I – النصوص التمهيدية** (p.9–18) :

    **Texte تمهيدي 1 — « في معنى الجاهليّة »** · auteur **د. محمد عثمان علي** · référence (bloc signature p.12) : « د. محمد عثمان علي » / « في آداب ما قبل الإسلام » / « المكتبة العلميّة العالميّة—ط 4 . ليبيا، 1994 ص ص 11-13 » · **p.10–12** · prose (ni mètre ni décompte de vers).
    - **Incipit verbatim** : « درج جمهور الباحثين في الأدب – قديما وحديثا – على تسمية أدب العصر الذي يسبق الإسلام بالأدب الجاهليّ، ووصفوا أصحاب هذا الأدب بالجاهليّين، وذلك تبعا لمصطلح الجاهلية الذي أطلق على عهد ما قبل الإسلام منذ الأيّام الأولى للبعثة النبويّة. »
    - Contenu notionnel : la thèse est que le mot « الجاهليّة » est un terme forgé avec l'islam pour séparer deux époques, et qu'il dérive non pas de الجهل contraire de العلم mais de السّفه / الغضب / النزق.
      - Définition d'**ابن منظور** (lexicographique, note 1) : « الحال التي كان عليها العرب قبل الإسلام من الجهل باللّه تعالى ورسوله، وشرائع الدين، والمفاخرة بالأنساب، والكبر،والتجبّر وغير ذلك » — notes de bas de page verbatim : « 1– لسان العرب : ((مادة جهل)). » / « 2– السيرة الحلبية : ج2، ص 33. » / « 3– تاج العروس : مادة ((جهل)). » ; hadith cité : « إنَّكَ امرُؤٌ فيكَ جَاهِلِيّة » ; les surnoms « أبي جهل » / « أبي الحكم ».
      - **Les 4 occurrences coraniques du mot** (p.11, citées entre ﴿…﴾) : آل عمران « … يَظُنُّونَ باللهِ غَيْرَ الحَقِّ ظَنَّ الجَاهِلِيَّةِ، يَقُولُونَ هَلْ لَنَا مِنَ الأَمْرِ مِنْ شَيْءٍ » (note 4 : « 4 – سورة آل عمران، الآية 154 ») ; المائدة « أَفَحُكْمَ الجَاهِلِيَّةِ يَبْغُونَ، وَمَنْ أَحْسَنُ مِنَ اللَّهِ حُكْمًا لِقَوْمٍ يُوقِنُونَ » (note 5 : « 5 –سورة المائدة، الآية 50 ») ; الأحزاب « وَقَرْنَ في بُيُوتِكُنَّ وَلاَ تَبَرَّجْنَ تَبَرُّجَ الجَاهِلِيَّةِ الأُولَى » (note 6 : « 6– سورة الأحزاب، الآية 33 . ») ; الفتح « إِذْ جَعَلَ الَّذِينَ كَفَرُوا في قُلُوبِهِمْ حَمِيَّةَ الحَمِيَّةَ الجَاهِلِيَّةِ، فَأَنْزَلَ اللَّهُ سَكِينَتَهُ عَلَى رَسُولِهِ وَعَلَى المُؤْمِنِينَ، وَأَلْزَمَهُمْ كَلِمَةَ التَّقْوَى، وَكَانُوا أَحَقَّ بِهَا وَأَهْلَهَا وَكَانَ الله بِكُلِّ شَيْءٍ عَلِيمًا » (note 7 : « 7– سورة الفتح، الآية 26 ») — [sic] la répétition « حَمِيَّةَ الحَمِيَّةَ » est celle du rendu lu.
      - **Citations d'autorité modernes** : **الدكتور جواد علي** — « والرّأي عندي أنّ الجاهليّة من السّفه والحمق والأنفة والخفّة والغضب وعدم الانقياد لحكم وشريعة وإرادة إلهية وما إلى ذلك من حالات انتقصها الإسلامُ » (note 8 : « 8– المُفصَّلُ في تاريخ العرب قبل الإسلام، ط دار العلم للملايين، ج 1.ص 40 . ») ; **الدكتور شوقي ضيف** — « وينبغي أن نعرف أنّ كلمة الجاهليّة التي أطلقت على العصر ليست مشتقّة من الجهل الذي هو ضدّ العلم ونقيضه، وإنّما هي مشتقّة من الجهل بمعنى السّفه والغضب والنزق ، فهي تقابل كلمة الإسلام التي تدلّ على الخضوع والطاعة للّه عزّ وجلّ وما ينطوي فيها من سلوك خلقيّ كريم » (note 9 : « 9– تاريخ الأدب العربيّ، العصر الجاهليّ، ط دار المعارف، مصر، ص 39 . »).
      - **Vers cités** (p.12) : **عمرو بن كلثوم** [sic, graphie du manuel] — « ألا لا يَجْهَلَنْ أَحَدٌ عَلَيْنَا — فَنَجْهَلَ فَوْقَ جَهْلِ الجَاهِلِينَا » (note 10 : « 10ـ طويلة عمرو بن كلثوم، شرح الزوزني، ط دار الجيل، بيروت، ص .178 ») ; transition « وقال الفِنْدُ الزّماني في حماسيته التي اختارها له أبو تمّام: » puis **الفِنْد الزّمانيّ** — « وَبَعْضُ الحِلْمِ عِنْدَ الجَهْـ — ـلِ لِلذِلَّةِ إِذْعَـــــــانُ » (note 11 : « 11– حماسة أبي تمّام، شرح التبزيزي، ط دار العلم، بيروت، ج 1 ص.7 »).
      - Paragraphe de clôture verbatim : « فالأصل المشتقّ منه كلمة "الجاهليّة" قديم، ولكنّ الكلمة مستحدثة ظهرت بظهور الإسلام، وأُطْلِقت كمصطلح يفرق بين عهدين، عهدٍ عرف بالكبر والتجبر والتسلّط والتعصُّب القبليِّ، وعهدٍ جاء بمكارم الأخلاق من تواضع وتسامح ولين في الجانب، وخضوع للّه وانقياد لشريعته… »
    - **Encadré « مراكز الاهتمام » (verbatim intégral)** : « * مدلول كلمة "جاهليّة" في المعاجم. » / « * مدلول كلمة "جاهليّة" في القرآن. » / « * مدلول كلمة "جاهليّة" في بعض القراءات النقديّة. »

    **Texte تمهيدي 2 — « رواية الشّعر في الجاهليّة »** · auteur **د. محمد عثمان علي** · référence (p.14) : « د. محمد عثمان علي » / « في آداب ما قبل الإسلام » / « ص ص 61 – 62 » · **p.13–14** · prose.
    - **Incipit verbatim** : « …كانت الرواية هي الوسيلة العظمى التي وصل عن طريقها الشعر الجاهليّ إلى عصر التدوين، فَقَدْ كان الشاعر الجاهليّ يُنشد قصيدته، ويتلقّاها الناس عنه ويروونها ، وكانت رواية الشعر في الجاهليّة تقوم على دعامتين: »
    - Contenu notionnel : les **trois دعامات** de la transmission orale.
      - **1re دعامة** : « الأولى رواية الشعراء عن بعضهم » — écoles citées : مدرسة أوْس بن حَجَر وزهير بن أبي سُلمى، والحُطَيْئة وكَعْب بن زُهير، وهُدْبَة بن خَشْرَم، وجَمِيل بن مَعْمَر، وكُثَيّر عزَّة (note 1) ; école de أبو دؤاد الإياديّ (avec امرؤ القيس، عُبَيْد بن الأبرص، سُحَيم عبد بني الحَسْحَاس) ; الأعشى transmettant son oncle المُسَيَّب بن عَلَس (note 2) ; les liens طَرَفة بن العَبْد / المُتَلَمِّس / المُرَقَّش الأكبر / أبو ذُؤَيب الهُذَلي / سَاعِدَة بن جُؤيّة الهُذَلي.
      - **2e دعامة** : « والدعامة الثانية رواية القبائل لشعر شعرائها » — vers de satire des بني تغلب (2 vers, note 3) : « أَلْهَى بَنِي تَغْلُبَ عَنْ كُلِّ مَكْرُمَةٍ — قَصِيدَةٌ قَالَهَا عَمْرُو بنُ كُلْثُومِ » / « يُفَاخِرُونَ بِهَا مُذْ كَانَ أَوَّلُــهُمْ — يَـا لَلرِّجَـالِ لِفَخْرٍ غَيْرِ مَسْؤُومِ ».
      - **3e دعامة (verbatim)** : « وبجانب هاتين الدعامتين نجد دعامة ثالثة في رواية الشعر في الجاهلية، ولكنها كانت في درجة أقلّ من رواية الشعراء والقبائل، وكان عمادها حَفَظَةُ الشعر والأخبار، الذين كانوا يتناقلون الشعر وأخبار الشعراء ويذيعون ذلك في مجالس القبائل ومحافلها، وكان هؤلاء من قبائل متعددة يجوبون الفيافي… »
      - **Vers cités** (p.14) : **النابغة الذبياني** à عُيَيْنَة بن حصْن الفَزَارِي (1 vers, note 4) — « أَلِكْنِـي يَا عُيَيْنُ إِلَيْـكَ قَوْلاً — سَتُهْـــدِيهِ الرُّوَاةُ إِلَيْكَ عَنِّـي » ; **حميد بن ثور** (1 vers, note 5) — « قَصَائِدُ تَسْتَحْلِي الرُّوَاةُ نَشِيدَهَا — وَيَلْهُو بِهَا مِنْ لاَعِبِ الحَيِّ زَامِرُ ».
      - Notes de bas de page verbatim : « 1– انظر "في الأدب الجاهليّ" لطه حسين، فقد فصّل الحديث عن هذه المدرسة في ص 297 وما بعدها. » / « 2– الموشّح للمرزباني، ط دار نشر الكتب، القاهرة، ص 51 » / « 3– الشعر والشعراء لابن قتيبة، ج1 ، ص 159 وما يليها. » / « 4– ديوان النابغة، ط دار صادر، بيروت، ص 174 . » / « 5– ديوان حميد بن ثور، ص 89 . »
      - Paragraphe de clôture verbatim : « بهذه الدِّعامات الثلاث وصل الشعر الجاهليّ إلى الإسلام، حملته الأجيال في وفرة وكثرة مترجما عن حياة الجاهليّين، ومعبّرا عن أحداثهم في جميع تفاصيلها الصغيرة والكبيرة، ومصوِّرا لخلاصة فكرهم في حياتهم التي عاشوها في تلك العهود. »
    - **Encadré « مراكز الاهتمام » (verbatim intégral)** : « * رواية الشعراء عن بعضهم بعضًا. » / « * رواية القبائل شعر شعرائها. » / « * رواية حَفَظَةِ الشّعر والأخبار. »

    **Texte تمهيدي 3 — « من مظاهر التنّوع القَبَلِيِّ »** (titre exact tel qu'imprimé) · auteur **د. ناصر الدين الأسد** · référence (p.16) : « د.ناصر الدين الأسد » / « مصادر الشعر الجاهليّ وقيمتها التاريخيّة » / « دار الجيل بيروت، ط. 7. 1988.ص—ص 5 – 10 » · **p.15–16** · prose.
    - **Incipit verbatim** : « القبيلة عند العرب في حاجة إلى دراسة مستفيضة،[…] وبحسبنا أن نشير إلى أنّ الشائع المتعارف أنّ القبيلة كانت في الجاهليّة جماعات من الأعراب البدائيّين، يسكنون الخيام ويقطنون الصحراء، لا همّ لهم إلا الغزو وانتجاع الكلإِ . »
    - Contenu notionnel : réfutation de l'image d'une Arabie exclusivement nomade ; opposition structurante **أهل المدَر / أهل الوبَر**.
      - Tribus sédentaires citées verbatim : « فالأوْسُ والخَزْرَجُ كانتا تسكنان المدينة، وثَقِيف كانت تسكن الطّائِف ، وقُرَيْش البِطَاح تسكن بطحاء مَكَّةَ، وتَغْلب وبَكْرُ وإِيَاد كان بعضها حاضرة تسكن الجزيرة ما بين النهرين، وعبد القَيْس كان منها حاضرة تسكن عُمَان والبَحْرَين ».
      - Distinction structurante verbatim : « وكثيرا ما نجد قبيلة واحدة تحيا حياتين مختلفتين: كان قسم منها يتحضّر ويستقرّ ويسكن المَدَرَ ، على حين يبقى قسم منها باديا من أهل الوبر ، في أطراف القرى والمدن. »
      - **Témoignage antique cité** : **دِيُودُورُوس الصِّقِلِّيّ**, « في القرن الأوّل قبل الميلاد » — « إنّه كان يقطنها جمهور كبير من العرب الرُّحَّل الذين اتّخذوا لأنفسهم حياة الخيام، وكانت لهم قطعان كثيرة من الأغنام، وينصبون مضاربهم في السهول الواسعة المنبسطة.. » ; puis « إنّ الأجزاء الباقية من بلاد العرب المتاخمة للبحر والتي تقع إلى الشّمال من العربيّة السّعيدة وتمتدّ حتّى تجاور سوريّة، يقطنها جمهور من المزارعين والتجّار على اختلاف أنواعهم، يبيعون ما عندهم ويتباعون ما عند غيرهم في مواسم وأسواق تجاريّةٍ…ويتخلّل هذه البلاد كثير من الأنهار، ويهطل عليها مطر غزير في الصيف، فيكون لها بذلك موسمان زراعيّان في السّنة الواحدة. »
      - **Citation d'ابن العبْرِيّ** (p.16, verbatim) : « وأمّا سائر عرب الجاهليّة بعد الملوك فكانوا طبقتين: أهل مدَرَ وأهل وَبَر. فأمّا أهل المدر فهم الحواضر وسكّان القرى ، وكانوا يحاولون المعيشة من الزرع والنخل والماشية والضرب في الأرض للتّجارة. وأمّا أهل الوبر فهم قُطَّان الصَّحَارَى ، وكانوا يعيشون من ألبان الإبل ولحومها، منتجعين الكلأَ، مرتادين لمواقع القَطْرِ، فيُخَيِّمُون هنالك ما ساعدهم الخصب وأمكنهم الرعي ، ثم يتوجهون لطلب العشب وابتغاء المياه فلا يزالون في حِلٍّ وتَرْحَالٍ. »
      - Classement des historiens musulmans, verbatim : « فَهُمْ يقسمون عرب الجاهليّة قسمين رئيسيّين: الملوك، وغير الملوك. ثم يقسمون غير الملوك قسمين رئيسيّين: أهل مدَر وأهل وبَر، ويقسمون أهل المدر إلى زرّاع وتجّار . »
    - **Encadré « مراكز الاهتمام » (verbatim intégral)** : « * استقرار بعض القبائل بأشهر المدن العربية قبل الإسلام. » / « * تصنيف القبائل إلى مقيمة ومترحّلة. » / « * صورة المجتمع القبليّ الجاهليّ عند بعض المؤرّخين القدامى. »

    **Les 2 planches généalogiques (p.17–18)** — titre p.17 : « مشجّر بأنساب القبائل العربيّة وبعض شعرائها ».
    - **p.17 — « (1– القبائل العدنانيّة) »** : عدنان → معدّ → نزار ; نزار → أنمار | مضر | ربيعة | إيّاد ; مضر → خندف | قيس عيلان ; خندف → طابخة (→ مُزينة → **زهير بن أبي سُلمى**) | مدركة (→ هذيل → **أبو ذؤيب الهذليّ**) ; قيس عيلان → خَصَفَةَ (→ بنو سُليم → **الخنساء**) | سعد (→ غطفان → ذبيان → **النّابغة الذبيانيّ** ; عبس → **عنترة بن شدّاد**) ; ربيعة → أسد → وائل → تغلب (→ بنو عتّاب → **عمرو بن كلثوم**) | بكر (→ بنوجحدر → **الأعشى** ; سعد → **طرفة بن العبد**).
    - **p.18 — « (2– القبائل القحطانيّة) »** : قحطان → كهلان | حِمْيَر ; حِمْيَر → مالك → قُضاعَة → نَهد | عُذرة (→ **جميل بن معمر**) | بهراء | كلب (→ **زهير بن جناب**) | جُهينة ; كهلان → الأشعريّون | عَامِلة | لَخْم (→ ملوك الحيرة → **النعمان بن المنذر ممدوح النّابغة الذبياني**) | بجيلة | جُذام | كِنْدة (→ بنو حُجر → **امرؤ القيس**) | همدان | مراد | مَذحج | طيء (→ **حاتم الطّائي**) | الأزْد (→ **الشنْفَرى**).
    - **Référence de la planche (verbatim, p.18)** : « المرجـــــع : أيّام العرب في الجاهليّة (ملحق في أنساب العرب) » / « محمّد أحمد جاد المولى ومحمّد أبو الفضل إبراهيم » / « دار الجيل، بيروت. 1988 ».

  - **II – النصوص المختارة — ouverture de la section et معلّقة طرفة** (p.19–33 ; la section se poursuit aux chapitres C2→C5 jusqu'à p.75) — page de titre de rubrique **p.19** (calligraphie magenta « نصوص مختارة ») ; **p.20** planche iconographique pleine page, légende verbatim : « "واحــــــــة" » / « لوحة للفنّان الحبيب بلال ». **p.21** : notice d'auteur pleine page « طرفة بن العبد », encadré bleu à 3 puces, verbatim intégral :
    - « هو عمرو بن العبد بن سفيان البكريّ، لقّب بطرفة لطول قامته، واشتهر به عند الرواة والنقّاد، نشأ يتيما بين أعمامه وحُرِمَ ميراث أبيه، فعاش عِيشَــة لهو وعبث ، ولمّا شبّ اتّصل بعمرو بن هند ملك الحيرة ومدحه. برع طرفة في الحماسة والفخر والهجاء، وجعل من حياته الخاصّة على قِصرها مصدرا يستقي منه الحِكَم. مات قتيلا ولمّا يبلغ الثّلاثين من عمره، ورجّح الزِّرَكلي أنّ مقتله كان سنة 564 م. »
    - « بقيت قصائد طرفة تُتَداول مشافهةً حتّى جمعها ابن السِكِّيت في القرن الثالث للهجرة وهي في أغلبها من صنف المقطّعات القصيرة. وانصبّ اهتمام النقّاد والشرّاح على معلّقته إذ انتخبها الزوزنيّ في مؤلّفه "شرح المعلّقات السّبع" والقرشيّ في "جمهرة أشعار العرب". »
    - « يبدو غرض الفخر مهيمنا على ديوانه، وكثيرا ما يتّصل بالوصف والتأمّل، لا سيّما في المقطّعات والأبيات المُفْرَدَة. وتكثر في مطوّلاته أسماء الأعلام والمواضع. »

    **Texte 1 — « - 1 - خَوْلَةَ أَطْلَالٌ »** (titre courant bleu : معلّقة طرفة بن العبد) · auteur **طرفة بن العبد** · mètre **(من الطّويل)** · **10 vers** · référence : « معلّقــة طرفة بن العبد / شرح المعلّقات السبع للزوزنيّ تحقيق كرم البستاني / دار صادر، بيروت، د.ت. » (⚠️ « دار صادر » [sic]) · **p.22–24**.
    - **Incipit verbatim** : « لِخَوْلَةَ* أَطْلَالٌ بِبُرْقةٍ1 تَهْمَدُ* — تَلُوحُ كَبَاقِي الوَشْمِ فِي ظَاهِرِ اليَدِ »
    - `تمهيد` — substance : la parenté du النسيب et du الطلل, adossée à une citation de **قدامة بن جعفر** : « وقد يدخل في النسيب التشوّق والتذكّر لمعاهد الأحبّة بالرياح الهابّة والبروق اللاّمعة والحمائم الهاتفة، والخيالات الطائفة وآثار الديار العافية وأشخاص الأطلال الداثرة، وجميعُ ذلك إذا ذُكر احْتِيجَ أن تكون فيه أدلّةٌ على عظيم الحسرة ومُرْمِض الأسف والمنازعة » — référence : « قدامة بن جعفر ، نقد الشعر ص 139. »
    - `اعرف` — **17 entrées de الشـرح** (برقة، حدوج، النواصف، حيزوم، المفايل، أحوى، المرد، شادن، مظاهر، خذول، ربربًا، البرير، أَلْمَى، دعص، إياة، لثاته، لم تكدم) ; **الأعلام** : خولة، المالكية، ابن يامن ; **الأماكن** : تهمد، دَدِ، عدوليّة.
    - `فكّك` : « قطّع هذا النصّ معتمدا البنية معيارا. »
    - `حلّل` : 1. « في النصّ حديث عن المكانِ (الطلل) والإنسان (الحَبيبة)، فما الصّلة بينهما؟ » 2. « استخرج ما عُلِّق بالموصوفات من تشابيه ونعوت ورتّبها حسب مجالاتها. » 3. « قام هذا المقطع من المعلّقة على مقابلة بين معاني الفناء ومعاني البقاء، فما وظيفة ذلك؟ » 4. « تبيّن كيف استرجع الشاعر ماضيه السعيد من خلال حاضره الشقيّ. »
    - `قوّم` : « هل لك أن تستخلص من هذا النصّ أبعاده الرمزيّة معلّلا إجابتك. »
    - `توسّع` : « حلّل البيت التالي تحليلا عروضيّا تامّا ذاكرا ما طرأ عليه من تغييرات : » (vers 5) ; « وزّع موجودات عالم النص من إنسان وحيوان ونبات وجماد على قسمي الاستهلال الطّلليّ والنسيب. »
    - `إضاءات` : (a) la quasi-identité du vers 2 avec un vers de معلّقة امرئ القيس — « ليس بين البيتين خلاف إلاّ في الضّرب » — expliquée par « خاصيّتي الرّواية والمشافهة » ; (b) figure nommée : **استعارة تصريحيّة** (le poète « صرّح بالمشبّه به وغيّب المشبّه ») sur « أحوى … شادن », avec la notion de **قرينة مانعة** et de **مجاز لغويّ**.
    - `شذرات` : **د. أحمد إسماعيل النعيمي / الأسطورة في الشعر العربيّ / قبل الإسلام، ص 265** — le طلل comme « رمز للموت والفناء ».

    **Texte 2 — « - 2 - عَوْجَاءُ مِرْقَالٌ »** · **طرفة بن العبد** · **(من الطويل)** · **12 vers** · référence : « معلّقة طرفة بن العبد / شرح المعلّقات السبع للزوزني » · **p.25–27**.
    - **Incipit verbatim** : « وَإِنِّي لَأُمْضِي الهَمَّ عِنْدَ احْتِضَارِه — بِعَوْجَاءَ1 مِرْقَالٍ2 تَرُوحُ وَتَغْتَــدِي »
    - `تمهيد` — substance : pourquoi la ناقة « تُمضي الهموم » ; deux voies (« بالرّحلة في الصحراء وتأمّل الكون … وباتّخاذ هذه النّاقة قناعا أو معادلا شعريّا له ») — référence : « وهب أحمد روميّة / شعرنا القديم والنقد الجديد – سلسلة عالم المعرفة الكويت / مارس 1996 – العدد 207 – ص183 ».
    - `اعرف` — **15 entrées de الشـرح** (عوجاء، مرقال، سفنّجة، دالج، أتلع، سكّان، بوصي، العلاة، سبت، الماويّتان، حجاجان، قلْت، صفيح، مصمّد، القدّ) ; **الأماكن** : دجلة. Pas de rubrique الأعلام.
    - `فكّك` : « قطّع النصّ متّخذا تدرّج الوصف معيارا. »
    - `حلّل` : 1. « استخرج الموصوفات التي ركّز عليها الشاعر مبيّنا دورها في نحت ملامح الرّاحلة. » 2. « ما المجالات التي استقى منها الشاعر تشابيهه؟ وهل لذلك صلة بواقعه وبيئته؟ » 3. « تفصيل صورة النّاقة كتفصيل صورة الحبيبة في قسم النّسيب، فهل ترى بينهما من علاقة؟ » 4. « أُرصد مظاهر التحوّل من السّكون إلى الحركة مستعينا بما أدركته من النصّ السّابق. »
    - `قوّم` : « كيف تعلّل الانتقال من ذكر الطلل والنسيب إلى وصف الرحلة والرّاحلة ؟ »
    - `توسّع` : « استخرج الحقلين المعجميّين لما يلي: (الماء، الحركة). » ; « حلّل الوجه البيانيّ في البيت الموالي: » (vers 2).
    - `إضاءات` : figure nommée **كناية عن موصوف** (« حذف الشاعر الموصوف وهو العنق وكنّى عنه بصفة هي "أتلع" … وهي وجه من وجوه البيان »).
    - `شذرات` : **أحلام الزعيم / التطوّر الفنيّ في شكل القصيدة وموضوعاتها / جامعة الإسكندريّة، 1977 ص 14.** — la ناقة « رمز للأمومة الخصبة » et expression de « فكرة الفناء ».

    **Texte 3 — « - 3 - ثَلاَثٌ هُنَّ من عِيشَةِ الفَتَى »** · **طرفة بن العبد** · **(من الطويل)** · **17 vers** (1→15 p.28, 16→17 p.29) · référence : « معلّقة طرفة بن العبد / شرح المعلّقات السبع للزوزني » · **p.28–30**.
    - **Incipit verbatim** : « إذا القَوْمُ قالُوا مَنْ فَتَى، خِلْتُ أَنَّني — عُـنِيتُ فَلَمْ أَكْسَــلْ ولمْ أَتَبَلَّـدِ1 »
    - `تمهيد` — substance : la progression de la معلّقة (ديار → نسيب → راحلة → فخر) et le lien entre les متع et le مفهوم الفتوّة, citation incorporée « لقد ولّد الشّعور بمأساة "المصير الإنسانيّ" رغبة جارفة في الردّ على هذا المصير بمبدإ "اللذّة" على اختلاف ضروبها. الحياة وجدت لتعاش… » — référence : « وهب أحمد روميّة / شعرنا القديم والنّقد الجديد – ص183 ».
    - `اعرف` — **20 entrées de الشـرح** (لم أتبلّد، التلاع، يسترفد، مصمّد، نداماي، قينة، قطاب، بضّة، مطروقة، أظآر، ربع، معبّد، غبراء، عوّدي، كميت، مضاف، محنّبا، سيد، الدجن، بهكنة). ⚠️ décalage de numérotation d'une unité entre les renvois du corps et la liste du شرح à partir de مضاف [sic]. Pas de rubrique الأعلام / الأماكن.
    - `فكّك` : « في القصيدة تحوّل من وصف تفاصيل عيشة الفتى إلى الدّفاع عن الفتوّة مذهبا، قطّع النص مستأنسا بتحوّلات الخطاب الشعريّ . »
    - `حلّل` : 1. « ما المعاني التي فخر بها طرفة ؟ » 2. « كان تدخّل الذّات القبلية لتحييد الشاعر وعزله حافزا للدفاع عن مفهوم للحياة ارتضاه لنفسه، استخرج مكوّنات هذا المفهوم ورتّبها حسب مجالاتها. » 3. « لِمَ راوح الشاعر بين المخاطبة والإخبار؟ » 4. « قام النصّ على الإجمال والتفصيل، تبيّن مظاهر ذلك مستخلصا دور هذه الثنائية في بناء معاني الفخر. »
    - `قوّم` : « هل تجد لهذا القسم من غرض الفخر صلة بما سبق من نسيب ورحلة؟ كيف ذلك؟ »
    - `توسّع` : « استخرج ما اتّصل باللفظين التاليين من حقل معجميّ:( اللهو، الجدّ) » ; « تبيّن البنية النحويّة للتركيب التالي: "متى يسترفد القومُ أرْفِدِ" » ; « وازن بين صورتي المرأة حبيبة وقينةً. »
    - `إضاءات` : figure nommée **التشبيه** (« بنى المتكلّم الصورة على التشبيه، وهو وجه من وجوه البيان »), avec la remarque que le verbe « خال » (فعل من أفعال الظن) fait office d'**أداة التشبيه**.
    - `شذرات` : **وهب أحمد روميّة / شعرنا القديم والنّقد الجديد – ص 393** — طرفة face à « مأساة المصير الإنسانيّ » et la valeur du corps dans les لذّات (« شرب الخمرة/الفروسيّة/النساء »).

    **Texte 4 — « - 4 - سَتُبْدِي لَكَ الأَيَّامُ مَا كُنتَ جَاهِلاً »** · **طرفة بن العبد** · **(من الطويل)** · **19 vers** (1→16 p.31, 17→19 p.32) · référence : « معلّقة طرفة بن العبد، شرح المعلّقات السبع للزوزني » · **p.31–33**.
    - **Incipit verbatim** : « أَرَى المَوتَ يَعْتَامُ1 الكِرامَ ويصْطَفِـي — عَقِيلَــةَ مَالِ الفَاحِشِ المُتَشَدِّدِ »
    - `تمهيد` (verbatim intégral) : « يسترسل طرفة في هذا القسم الثاني من غرض الفخر في نعت مناقبه وبيان شمائله، تحدوه في ذلك رغبة عارمة في التميّز عن الآخرين ونحت الكيان الفرد واستخلاص العبر. وليست المفاخر مخايل توسّمها الشاعر في ذاته، بل هي تعبير عن تجربة فتوّة فذّة عاشها فصوّرها في أبيات عيون ،ثمّ استخلص منها في نهاية معلّقته بيتين أرسلهما مثلا شاردا. »
    - `اعرف` — **13 entrées de الشـرح** (يعتام، الضرب، خشاش، كشحي، عضب، معضد، قدي، بلّت، الجلّى، الخنا، ملهّد، وغلا، محتدي) ; **الأماكن** : ضرغد ; **الأعلام** : ابنة معبد. ⚠️ vers 13 : renvoi imprimé « 21 » alors que la glose porte le n° 12 [sic] ; vers 18 imprimé « مَنْ لَمْ تـــزَوَّدِ » avec allongement typographique [sic].
    - `فكّك` : « تخيّر ممّا يلي ما ترتضيه معيارا لتقطيع النصّ : » — « * الإخبار والمخاطبة. / * معاني الفخر. / * بنية الضمائر. (أنا، أنتِ، هو). »
    - `حلّل` : 1. « استخلص طائفة المعاني الفخريّة في هذا النصّ. » 2. « قامت الفخريّة على مقارنة بين الشاعر الفتى ونقيضه، استخرج مواطن التقابل مبيّنا وظيفتها في بنية غرض الفخر. » 3. « افتُتح النصّ ثمّ انغلق بنفس حكميّ، استجل وظائف الحكمة متبيّنا موقف الجاهليّ من الزمن. » 4. « لم يستقم الفخر في هذه القسم من المعلّقة إلاّ بحضور بعض المعاني الهجائية، فكيف ذلك؟ » 5. « بيّن بالاعتماد على العناصر اللغويّة التالية (التراكيب النحويّة، زمن الأفعال، المشتقّات) استعداد القصيدة للانعتاق من خصوصيّة التجربة إلى مطلق الحكمة والمثل. »
    - `قوّم` : « تبيّن صلة هذا النصّ بسابقه. » ; « هل ترى بين أقسام المعلّقة تكاملا وترابطا؟ كيف ذلك؟ (يمكن الاستئناس بشروح النصــوص الثلاثة الأولى، والنص التكميلي الأوّل لابن قتيبة) »
    - `توسّع` : « لم تتغيب المرأة في كلّ أقسـام المعلّقـة فهي حبيبة وقينة وناعية، فهل لك أن تصنف في جدول نعوتهنّ ووظائفهن وعلّة الجمع بينهنّ. » ; « اختزل نصوص المعلّقة في مجموعة من الثنائيات: ( الماضي / الحاضر، السّعاة / الشقاء) » (⚠️ « السّعاة » [sic]).
    - `إضاءات` : le fait littéraire est l'**insertion du مثل dans le poème** — « إيراد الأمثال في الشعر لا يكفل لها الرواج والذيوع وحسب، بل يعدّ ذلك من حلية الشعر وتمامه، وهذه "الأشياء في الشعر إنّما هي نبذ تستحسن ونكت تستظرف" على حدّ تعبير ابن رشيق. »
    - `شذرات` : **كمال أبو ديب / الرؤى المقنعة: نحو منهج بنيوي / في دراسة الشعر الجاهلي، ص265.** — la معلّقة comme unification par l'expérience de la mort (الأطلال / الشادن / الناقة / مجلس الشراب والقينة / القيم الاجتماعية).

  - **ورقة منهجيّة** (p.34) — fiche sur parchemin déroulé, étiquette en coin « ورقة منهجيّة », titre « كيف أقـرأ », sous-titre magenta. La première des cinq ورقات du محور (p.34, 44, 52, 59, 65). Transcription verbatim intégrale.

    ### p.34 — « كيف أقرأ : الغرض الشعريّ »

    > **\* حدّ الغرض الشعريّ**
    >
    > هو انتظام معاني القصيدة حول محور ما تدور عليه الأفكار والصور، وتسند المعاني إلى الجهة التي بيّتها الشاعر في نفسه أو سلك فيها سنّة، فيكون الغرض نتيجة صوغها وتركيبها.
    >
    > **\* مداخل الأغراض الشعريّة**
    >
    > لئن كانت بعض الأغراض الشعريّة لا تحتاج مداخل استهلاليّة كغرضي الرثاء والهجاء، فإنّ بعضها الآخر يحتاج ممهّدات اصطلح عليها باسم المقدّمات، وأهمّها الوقفة الطلليّة والنسيب ووصف الرّحلة، وعلى الشاعر إن رام مديحا أو فخرا ((أن يقدّم بين يدي الغرض موطّئات بهــا يقوم ويستقيم))
    >
    > **\* خطاطة المقام الشعريّ** — schéma en cases et flèches ; contenu des cases, verbatim :
    >
    > - Case sommet : **المقام الشعريّ** (flèches entrantes depuis les deux cercles latéraux, flèche sortante vers الغرض)
    > - Cercle gauche : **المتقبّل / السامع/القارئ**
    > - Cercle droit : **الباتّ / الشاعر**
    > - Case : **الغرض**
    > - Case : **الرّسالة (الخطاب الشعريّ ذاته)**
    > - Case : **السّنن**
    > - Case rattachée au cercle gauche : **خلفيّات السّامع وانتظاراته …**
    > - Case rattachée au cercle droit : **خلفيّات المتكلّم الثقافيّة والعاطفيّة**
    > - Les 4 cases issues de **السّنن** (de droite à gauche telles qu'imprimées) : **المعاني والأفكار والصّور** / **قواعد اللغة** / **النّموذج: مظاهر الاتباع والابتداع** / **المرجع**
    >
    > **\* غراض الشعر العربيّ** [sic — le أ initial de « أغراض » est masqué par le bord déchiré du parchemin]
    >
    > لئن اختلف النقاد القدامى في تصنيف الأغراض وتسمياتها، فإننا نحتفظ في هذا الموضع بخمسة منها قام عليها الشعر، وهي المدح والفخر –لا سيّما الجاهليّ منهما– والغزل والرثاء والهجاء.

  - **III – النصوص التكميليّة** (p.76–81) — page de titre intercalaire **p.76** : « نصوص تكميليّة » (page décorative, frise géométrique à droite, aucun numéro imprimé). ⚠️ Le libellé « III – النصوص التكميليّة » n'apparaît **pas** comme titre imprimé dans cette partie du محور 1 (il figure au فهرس p.6 et, pour le محور 2, p.87). Les 3 textes reçoivent le même traitement que les تمهيديّة : un `الشـرح` (pour le premier seulement) et un encadré « مراكز الاهتمام », sans rubrique de questions.

    **Texte تكميلي 1 — « في بنيَةِ القَصِيدَة »** · auteur **ابن قتيبة** · référence : « ابن قتيبة / الشعر والشعراء / الدّار العربية للكتاب ط3 / 1983 ، ج I ، ص–ص20–21 » · **p.77–78** · prose critique.
    - **Incipit verbatim** : « قال أبو محمّد: سَمِعْتُ بَعضَ أهلِ الأدب يذكرُ أنّ مُقَصِّدَ1 القصيد إنّما ابتدأ بذكرِ الدِّيار والدِّمَن2 والآثار، فبَكَى وشكَا، وخَاطَبَ الرَّبْعَ3. »
    - Contenu notionnel : la **théorie canonique des أقسام القصيدة** — ouverture par les ديار / دمن / آثار (pleurs, plainte, adresse au ربع, arrêt du compagnon) pour amener le souvenir des أهل الظاعنين ; puis le **نسيب** (« فشكَا شدَّةَ الوَجْدِ وألمَ الفراق، وفرط الصَّبابة والشَّوقِ، لِيُميلَ نحْوَهُ القلوبَ ويصرفَ إليهِ الوجوهَ، ويستدعي به إصْغاءَ الأسماعِ إليهِ ») justifié par la nature humaine (« لِمَا قد جعل اللهُ في تركيبِ العبادِ منْ محبَّةِ الغزلِ وإلْفِ النساءِ ») ; puis la **رحلة** (« فرَحَلَ في شِعْرِهِ ، وشكَا النَّصَبَ والسَّهرِ ، وسُرَى اللّيْلِ وحرَّ الهَجِيرِ وإنْضَاءَ الرَّاحلَةِ والبَعير ») ; puis le **مديح** (« فبعثَه على المُكَافأةِ، وهزَّه للسَّمَاحِ، وفضَّلَه على الأشْبَاه، وصغَّر في قَدْرِهِ الجَزيل »). Critère du poète accompli : « فالشَّاعِرِ المُجيد مَنْ سَلَكَ هَذِهِ الأسَاليبَ وعدَلَ بينَ هذهِ الأقْسَام، فلمْ يَجْعَلْ وَاحدًا منها أغلبَ على الشِّعر، ولمْ يُطِلْ فيمِلَّ السَّامعِين، ولمْ يقْطَعْ وبالنفُوس ظمأٌ إلى المَزيدِ. » Il oppose aussi **أهل العمد / أهل المدر** (« لانتقالهم من ماءٍ إلى ماءٍ، وانتجاعهم الكَلأَ، وتتبعهم مَسَاقِط الغيث حيث كان »).
    - **Anecdote finale (نصر بن سيَّار والي خُرَاسانَ لبني أُميّة)** : le رجّاز dont le تشبيب faisait 100 vers pour 10 de مديح ; réplique de نصر — « واللهِ مَا بقَّيْتَ كلمة عذبةً ولا معنًى لطيفًا إلاّ وقدْ شغلْتَهُ عن مَدِيحِي بتَشْبِيبِكَ، فإنْ أردْتَ مديحِي فاقتصِدْ في النَّسيبِ. » ; le vers alors récité — « هلْ تَعْرِفُ الدَّارَ لأمِّ الغَمْرِ — دَعْ ذَا وحَبِّرْ مدْحَةً في نَصْرِ » ; conclusion — « فقَالَ نصْرُ بنُ سيَّار: لا ذلِكَ ولا هذَا ، ولكِن بيْنَ الأمْرَيْنِ. »
    - `الشـرح` (p.78) — **8 entrées** : مقصّد (« إسم فاعل من قولهم : قصّد الشّاعر قصيدته أيْ بناها وأنشاها » [sic « إسم »])، الدّمن، الرّبع، الظاعنون، نازلة العمد (« كناية عن البدو، أمّا أهل المدر فهم الحضر »)، لائطٌ، إنضاء، ذمام.
    - **Encadré « مراكز الاهتمام » (verbatim)** : « * بنية القصيدة عند ابن قتيبة. » / « * دواعي البنية وعلل نظم أقسام القصيدة. » / « * شرط التناسب بين الأقسام . »

    **Texte تكميلي 2 — « هيكل القصيدة الجَاهليّة بين التّراث النّقدي والدّراسَات الحَديثة »** · auteure **د. سوزان ستيتكيفيتش** · référence : « القصيدة العربية وطقوس العبور دراسة في البنية النموذجية / مجلة المجمع اللغوي بدمشق– سوريا عدد60،المجلد 1985،ص–ص 55—58. » · **p.79–80** · étude critique moderne.
    - **Incipit verbatim** : « من المعروف، بل من المسلَّم به، أنّ القصيدة التقليدية مبنيّة على شكل ثلاثيّ مكوّن من النّسيب والرّحيل والفخر/المديح، ومن الصّور الخاصّة بكل جزء من هذه الأجزاء. »
    - Contenu notionnel — thèses successives : (1) la **structure ternaire** (نسيب / رحيل / فخر-مديح) est restée l'énigme de la littérature arabe, dominant « الخيال والإنتاج الشعريّين من العصر الجَاهلِيّ حتى بداية قرننا هذا » ; (2) la cause n'est pas l'étroitesse de l'imagination arabe mais les règles formelles et sémantiques (« ما يسمّى بـ"عمود الشعر" ») : « ما خرج على مفهوم القصيدة– أو لم يلمّح إليه بطريقة ما– لم يعتبر شعرا » ; (3) رثاء et هجاء participent de la même ternarité, avec la citation d'**ابن رشيق** — « الشعر كلّه في ثلاث لفظات... فإذا مدحت قلت أنت، وإذا هجوت قلت لست، وإذا رثيت قلت كنت » et l'ajout de l'auteure « (نستطيع أن نضيف إلى هذه الثلاث رابعة: "وإذا فخرت قلت أنا") » ; (4) deux explications de la **قطعة / مقطوعة** (reste d'une longue قصيدة perdue, ou poème structurellement incomplet mais conçu et compris à la lumière du moule ternaire) : « فليست القصيدة الثلاثية قالبا لنظم الشعر العربي فحسب، إنما هي أساس لاستيعاب الشعر العربي » ; (5) les critiques anciens ont pris ce moule pour mesure sans en discuter les rapports internes — chez **ابن قتيبة** « ليس النسيب إلاَّ حيلة جاذبة تلفت نظر المتلقي، أي وسيلة إغراء » ; chez **الحاتميّ** la comparaison de la قصيدة au corps humain ne viserait que « توازن أجزاء القصيدة وتناسبها دون ما إشارة إلى علاقات دلالية بينها » ; (6) chez les modernes, rejet du moule et substitutions — « الوحدة العضوية عند كولريدج (Coleridge) أو الثنائية الضدية عند البنيويين » ; (7) la thèse de l'auteure : le moule est « بناء عميق مولد للشعر العربي », et les sciences modernes (histoire, archéologie, linguistique comparée, théorie littéraire, psychologie, anthropologie) permettent de s'approcher des sources de la poésie jahilite « أكثر من النقاد القدمــاء ».
    - **Notes de bas de page (verbatim)** : « ابن رشيق القيرواني:«العمدة في محاسن الشعر وآدابه ونقده»، بيروت 1972.ج II ،ص147 . » / « ابن قتيبة: «كتاب الشعر والشعراء»، ليدن 1902. ص14—15 » / « أبو علي محمد بن الحسن الحاتميّ: «حلية المحاضرة في صناعة الشعر». » / « محمود بن سلام الجمحي، «طبقات فحول الشعراء»، القاهرة، 1952. ص22 . »
    - **Encadré « مراكز الاهتمام » (verbatim)** : « * سيطرة البنية الثلاثية على القصيدة العربيّة إنتاجا وتلقيّا. » / « * صلة المقطوعة بالقصيدة. » / « * المواقف من بنية القصيدة العربيّة قديمًا وحديثًا. »

    **Texte تكميلي 3 — « هاجسُ الرّحيل في الشّعر الجَاهِليّ »** · auteur **د. وهب أحمد رومية** · référence : « شعرنا القديم والنقد الجديد / سلسلة عالم المعرفة، العدد207 الكويت، مارس 1996, ص271 - 272 » · **p.81** · étude critique moderne.
    - **Incipit verbatim** : « كانَ الرّحيل هاجسا لا يقرّ ولا يهدأ في ضمير الشاعر الجاهليّ. »
    - Contenu notionnel : le poète jahilite est « راحل أو متأمّل من يرحل وما يرحل: الظعائن، العمر، القبائل، الأهل والرّفاق، الحياة نفسها » ; le رحيل comme **rite de connaissance** (« إنّها رحلة اكتشاف الكون أو العالم أو الحياة، رحلة المعرفة الشّاقة وتذوّق ثمرها المرّ الجميل ») ; la ذات jahilite n'est pas détruite mais « قلقة مأزومة » — « عاشقة للقوّة، مؤمنة بها، حريصة عليها » et « كثيرة الالتفات إلى الآخر ، تتأمّل نفسها في مرآتها الخاصّة، و لا تكفّ عن تأمّلها في مرايا الآخرين » ; conclusion : « إنّها ذات كاملة الأهليّة لتأمّل نفسها، وتأمّل العالم والمجتمع من حولها. »
    - **Vers cités (2)** : « تقُولُ سُلَيْمَى:"لَوْ أَقَمْتَ لَسَرَّنَا" — ولَمْ تَدْرِ أنِّي لِلْمقَامِ أُطَوِّفُ » (introduit par « فكأنّما كان تأبّط شرّا يصوّر روح العصر الشّاعرة حين قَالَ : ») ; « وقَدْ طَوَّفْتُ في الآفَاقِ حَتَّـى — رَضِيتُ مِن الْغَنيمَةِ بالإيَابِ » (attribué à **امرؤ القيس**, introduit par « وكان "امرؤ القيس" يصور عبث هذا الطّواف وخيبته : »).
    - **Encadré « مراكز الاهتمام » (verbatim)** : « * تجلّيات الرّحيل في الشعر الجاهليّ. » / « * البعد المعرفيّ في الرّحيل. » / « * دلالات الرّحيل. »

  - **Clôture** (p.82–83) — **« ثبت بيبليوغرافي »** (bandeau bleu), en trois parties. p.84 est **entièrement blanche** ; le **المحور الثاني** s'ouvre p.85 (page de titre « المحـــور الثّانـي » / « التجديد في الشعر العربيّ في القرن الثاني للهجرة »).

    **1- الكتب (باللسان العربي)** (p.82) — auteur → référence(s), verbatim :
    - **أبو ديب (كمال)** : « – الرّؤى المقنّعة : نحو منهج بنيوي في دراسة الشعر الجاهلي – القاهرة – الهيئة المصريّة العامّة للكتاب 1986 »
    - **أبو سليم ( أنور عليان)** : « – الإبل في الشعر الجاهلي. الرياض. دار العلوم للطباعة. 1983. »
    - **الأسد (ناصر الدّين)** : « – مصادر الشعر الجاهلي وقيمتها التاريخية. بيروت. دار الجيل.1988. »
    - **البطل (علي)** : « – الصورة في الشعر العربي. بيروت. دار الأندلس. 1980 »
    - **البياتي ( عادل)** : « – دراسات في الأدب الجاهلي – الدار البيضاء – دار النشر المغربيّة – 1987 »
    - **الحديثي (بهجت عبدالغفور)** : « – دراسات في الشعر العربي القديم. بغداد.مطابع التعليم العالي.1990. »
    - **حسين (طه)** : « 1– حديث الأربعاء. ج1.القاهرة. دار المعارف.(د.ت). » / « 2– في الأدب الجاهليّ.القاهرة. دار المعارف. »
    - **الخطيب (بشرى محمّدعلي)** : « – الرّثاء في الشعر الجاهلي وصدر الإسلام. بغداد. مطبعة الإدارة المحلّية. 1978 »
    - **روميّة (أحمد وهب)** : « – الرّحلة في القصيدة الجاهليّة.مصر . مطبعة المتوسّط.1985. »
    - **الصّائغ (عبد الإله)** : « 1–الخطاب الإبداعي الجاهليّ والصّورة الفنّية.الدّار البيضاء. المركز الثقافي العربي..1997 » / « 2– الزّمن عند الشعراء العرب قبل الإسلام.بغداد. دار الرّشيد للنشر. 1982. »
    - **عبد الرّحمان ( عفيف)** : « – مكتبة العصر الجاهليّ وأدبه. بيروت. دار الأندلس.ط1. 1984. »
    - **عبد الرحمان (نصرت)** : « – الصورة الفنية في الشعر الجاهلي. عمّان.مطبعة وزارة الأوقاف.1986. »
    - **عبد الصّبور (صلاح)** : « – قراءة جديدة لشعرنا القديم. بيروت. دار النّجاح. 1973. »
    - **عبدالله (محمد الصادق حسن)** : « – خصوبة القصيدة الجاهليّة ومعانيها المتجدّدة.القاهرة. دار الفكر العربي.1997 »
    - **عجينة (محمد)** : « – أساطير العرب عن الجاهلية ودلالاتها. بيروت.دار الفارابي. 1994 »
    - **عوض (ريتـا)** : « – الصورة الشعرية في ديوان امرئ القيس. أطروحة دكتورا دولة .الجامعة التونسيّة.1989.–1990. »
    - **الغيضاوي (علي)** : « –الإحساس بالزّمان في الشعر العربي من الأصول حتّى نهاية القرن الثّاني للهجرة ج 1 و 2 – منشورات كلّية الآداب.منّوبة 2001 »
    - **ناصف (مصطفى)** : « 1–قراءة ثانية لشعرنا القديم. بيروت. دار الأندلس. 1981. » / « 2 صوت الشاعر القديم.مصر. الهيئة المصرية العامة للكتاب.1992 »
    - **النعيمي ( أحمد إسماعيل)** : « – الأسطورة في الشعر العربي قبل الإسلام. مصر.دار سينا للنشر.1995. »
    - **الواد (حسين)** : « – جماليّة الأنا في شعر الأعشى الكبير. المغرب الأقصى. المركز الثّقافي العربي – ط1 / 2001 »

    **2- الكتب (بغير اللسان العربي)** (p.83) :
    - **ABDESSELEM (Mohamed)** : « - Le thème de la mort dans la poésie arabe, Tunisie Publications de l'université de Tunis. 1977. »
    - **NALLINO (Carlo)** : « - La littérature arabe des origines à l'époque de la dynastie Umayyade, traduction de Charles Pellat: Paris 1950. »
    - **PELLAT (Charles)** : « - Langue et littérature arabes. Paris, Collection U2. A. Colin. 1970. »

    **3- الدّوريّات** (p.83) :
    - **بريري ( محمد أحمد)** : « –الليل والنّهار في معلّقة امرئ القيس. مجلة فصول المصريّة (قراءة الشعر القديم).المجلّد 14. العدد2.صيف1995 »
    - **بووانو ( إدريس)** : « –كيف تلقّى العرب القدامى الشّعر؟. مجلّة عالم الفكر. الكويت. المجلّد32. العدد2.ديسمبر2003. »
    - **جمعة (حسين)** : « – البيئة الطبيعية في الشعر الجاهليّ. مجلّة عالم الفكر. الكويت. المجلّد25. العدد3.مارس1997. »
    - **داجليش (ك)** : « – بعض ملامح معالجة العاطفة في ديوان الأعشى. ترجمة رفعت سلاّم. مجلة فصول المصريّة (قراءة الشعر القديم).المجلّد 14. العدد2.صيف1995 »
    - **روميّة (وهب أحمد)** : « – شعرنا القديم والنّقد الجديد. سلسلة عالم المعرفة.العدد207. الكويت. مارس 1996. »
    - **ستيتكيفيتش (سوزان)** : « – القصيدة العربية وطقوس العبور :دراسة في البنية النموذجية.مجلّة المجمع اللّغوي بدمشق/سوريا. المجلّد 60.السنة 1985. »
    - **ستيتكيفتش (ياروسلاف)** : « –الاسم والنعت : رموز الحيوان في الشعر العربي القديم. ترجمة حسنة عبد السّميع. مجلة فصول المصريّة (قراءة الشعر القديم) المجلّد14. العدد2.صيف1995. »
    - **فان جلدر(هـ.)** : « –الأنواع في تعارضها : النّسيب والفخر. ترجمة خيري دومه. مجلة فصول المصريّة (قراءة الشعر القديم) المجلّد14. العدد2.صيف 1995. »

- **Blocs transversaux au محور** — relevés sur l'ensemble du محور الأوّل (p.5–83) : ils valent pour les
  cinq chapitres C1→C5 et ne sont pas répétés dans les sections suivantes.

- **Concepts / notions** :

  - **Histoire littéraire et périodisation** : le sens du mot « الجاهليّة » (acception lexicographique, coranique, critique moderne) ; « الجاهليّة » comme terme forgé avec l'islam pour distinguer deux époques ; la dérivation du mot depuis السّفه / الغضب / النزق et non depuis الجهل contraire de العلم ; les 4 occurrences coraniques du mot ; le عصر الجاهليّ comme « منظومة علاميّة » (avec ses سنن et ses أغراض) selon l'avant-propos p.4.
  - **Transmission du texte** : الرواية vs التدوين ; les trois دعامات (رواية الشعراء عن بعضهم / رواية القبائل لشعر شعرائها / حَفَظَة الشعر والأخبار) ; les « مدارس » de transmission ; l'effet de la مشافهة sur la circulation de vers quasi identiques d'un poète à l'autre (إضاءات p.24) ; les variantes de رواية (النحّاس، نسخة الطوسي, p.74) ; la collecte tardive du ديوان de طرفة par ابن السِكِّيت au 3ᵉ siècle de l'hégire ; le rôle des anthologies (شرح المعلّقات السبع للزوزنيّ، شرح القصائد السبع الطوال الجاهليات للأنباري، جمهرة أشعار العرب للقرشيّ، حماسة أبي تمّام).
  - **Société jahilite** : القبيلة, الأحلاف القبليّة ; أهل المدَر / أهل الوبَر ; القبائل المقيمة / المترحّلة ; الملوك / غير الملوك، زرّاع / تجّار ; الأنساب — القبائل العدنانيّة / القحطانيّة ; حرب داحس والغبراء, حرب البسوس ; عكاظ ; les rois (المناذرة / الغساسنة، عمرو بن هند، النعمان بن المنذر) ; les valeurs — الفتوّة، الكرم / الجود، الوفاء، النجدة، الحماية (الجار، الوديعة)، الحميّة، الثأر (الأوتار).
  - **Structure de la قصيدة** : la بنية ثلاثيّة (النسيب / الرحيل / الفخر-المديح) ; الاستهلال الطّلليّ, الوقفة الطلليّة, النسيب, وصف الراحلة/الرحلة, ثم الغرض ; les مقدّمات comme « موطّئات » ; le principe de التناسب بين الأقسام et de عدل بين الأقسام (ابن قتيبة) ; le طلل comme رمز للموت والفناء ; القصيدة vs المقطّعة / القطعة ; le débat موقف النقّاد القدامى / الدراسات الحديثة (الوحدة العضوية، الثنائية الضدية، البناء العميق) ; la comparaison de la قصيدة au corps humain (الحاتميّ) ; « عمود الشعر ».
  - **Les أغراض** : les cinq retenus par le manuel — **المدح، الفخر، الغزل، الرثاء، الهجاء** (p.34) ; leur حدّ, leurs مراكز اهتمام et leurs وظائف (توثيقيّة، اجتماعيّة سياسيّة / اعتباريّة سياسيّة، قيميّة نفسيّة، تأثيريّة، جماليّة، تأسيسيّة) ; النسيب, الغزل البدوي / الغزل الحضريّ ; الرثاء = التفجّع + التأبين ; الحكمة comme المثل سائر ; les خمريّات et le مجلس الشراب ; الحماسيّة ; وصف الخيل / وصف الناقة ; le مقام الشعريّ (schéma p.34 : الباتّ/الشاعر — الرّسالة — المتقبّل/السامع، السّنن، المرجع، النّموذج : الاتباع والابتداع).
  - **Rhétorique (البلاغة)** rencontrée nommément : **التشبيه** (et أركان التشبيه، صنف التشبيه) ; **الاستعارة التصريحيّة** (avec قرينة مانعة, مشبّه / مشبّه به) ; **الاستعارة المكنيّة** ; **الكناية** et **الكناية عن موصوف** ; **المجاز اللّغويّ** vs **المجاز العقليّ** (إسناد مجازي) ; **الجناس** (dont **الجناس الجزئي** et **الترديد** comme espèce de جناس) ; **ردّ الأعجاز على الصدور** ; **التسميط** (الموازنة، حسن التقسيم، التقفية الداخليّة) ; **الالتفات** ; **الترجيع** ; **تأكيد المدح بما يشبه الذمّ** (محسّن معنوي، بديع) ; **مجاورة لفظيّة** ; **مؤاخاة معنويّة** ; **الإيجاز** (قسم من علم المعاني) ; **الطباق والمقابلة** ; **الحقل المعجميّ** / **الحقل الدّلاليّ**.
  - **Prosodie (العروض)** : les mètres présents dans le محور — **الطويل، الكامل، البسيط، الوافر، المتقارب** ; le **تقطيع عروضيّ** avec relevé des « تغييرات » (demandé p.24, p.54, p.71) ; les **تفعيلات** relevées dans le tableau p.75 (« متفعلن فعلن »، « مستفعلن فعلن ») ; l'**إيقاع الداخليّ** et les **ظواهر إيقاعيّة** ; les **صيغ صرفيّة** comme facteur de rythme ; la **ضرورة شعريّة / جواز شعري** (glose de « انعاني », p.63).
  - **Grammaire et morphologie servies par l'appareil** : le retour du mot à sa racine (الجذر) puis à sa صيغة, sa présence قاموسيّة et سياقيّة — principe explicite de la rubrique الشـرح, annoncé p.4 ; صفة مشبّهة، اسم فاعل، اسم مفعول، صيغة مبالغة، اسم آلة، اسم مرّة، مصدر، المشتقّات ; حرف التحضيض / التنديم « هلاّ » ; حرفا الاستقبال « السين » و« سوف » ; « واو ربّ » ; حرف التحقيق « قد » + الناسخ الفعليّ « كان » ; أفعال الظنّ (خال / إخال) ; المفعول المطلق ; الإنشاء الطلبيّ (الدعاء) vs الخبر ; الترخيم (نُعْم، حارِ، حار) ; بنية الضمائر (أنا / أنت / هو / هم) ; بنية الشرط.

- **Vocabulaire officiel** (relevé dans le manuel) : « مراكز الاهتمام » ; « ورقة منهجيّة » ; « كيف أقـرأ » ; « تمهيــد » ; « اعرف » ; « الأعلام » ; « الأماكن » ; « الشـرح » ; « فكّك » ; « حلّل » ; « قوّم » ; « توسّع » ; « إضاءات » ; « شذرات » ; « نصوص تمهيديّة » ; « نصوص مختارة » ; « نصوص تكميليّة » ; « فهرس المحور » ; « ترتيب النّصوص » ; « ثبت بيبليوغرافي » ; « مشجّر بأنساب القبائل العربيّة وبعض شعرائها » ; « تذليل صعوبات المعجم » ; « الحفز على التفكيك » ; « الدّعوة إلى تحليل » ; « التّقويم » ; « التوسّع » ; « الغرض الشعريّ » ; « حدّ الغرض » ; « مداخل الأغراض الشعريّة » ; « المقدّمات » ; « المقام الشعريّ » ; « السّنن » ; « المرجع » ; « النّموذج: مظاهر الاتباع والابتداع » ; « الرّسالة (الخطاب الشعريّ ذاته) » ; « المتقبّل » ; « الباتّ » ; « غرض الفخر » ; « غرض المدح » ; « غرض الرثاء » ; « غرض الغزل » ; « الهجاء » ; « النّسيب » ; « الغزل البدوي » ; « الغزل الحضريّ » ; « الاستهلال الطّللي » ; « الوقفة الطلليّة » ; « الحكمة » ; « التفجّع » ; « التأبين » ; « الفتوّة » ; « معاني القدرة والسطوة » ; « معاني السيادة » ; « النسب وطيب المحتد » ; « الأرومة » ; « السخاء والجـود » ; « البطش والقوّة » ; « النجدة والبأس » ; « الفروسيّة » ; « الوظيفة التوثيقيّة » ; « الوظيفة الاجتماعيّة السياسية » ; « الوظيفة الاعتباريّة السياسية » ; « الوظيفة القيميّة النفسيّة » ; « الوظيفة التأثيريّة » ; « الوظيفة الجماليّة » ; « الوظيفة التّأسيسيّة » ; « الوظيفة النفسيّة » ; « التشبيه » ; « أركان التشبيه » ; « الاستعارة تصريحيّة » ; « استعارة مكنيّة » ; « قرينة مــانعة » ; « المشبّه » ; « المشبّه به » ; « المجاز اللغويّ » ; « المجاز العقليّ » ; « إسناد مجازي » ; « كناية عن موصوف » ; « الأسلوب الكنائـي » ; « وجه من وجوه البيان » ; « الجناس » ; « جناس جزئي » ; « ترديد » ; « ردّ الأعجاز على الصدور » ; « تسميط » ; « الموازنة » ; « حسن التقسيم » ; « التقفية الداخليّة » ; « الالتفات » ; « ترجيع » ; « تأكيد المدح بما يشبه الذمّ » ; « محسّن معنوي » ; « البديع » ; « مجاورة لفظيّة » ; « مؤاخاة معنوية » ; « إيجاز » ; « علم المعاني » ; « الطباق والمقابلة » ; « الحقل المعجميّ » ; « الحقل الدّلاليّ » ; « تقطيع عروضيّ » ; « تحليلا عروضيّا تامّا » ; « ما طرأ عليه من تغييرات » ; « تفعيلة » ; « البحر » ; « من الطّويل » ; « من الكامل » ; « من البسيط » ; « من الوافر » ; « من المتقارب » ; « المعلّقة » ; « المذهّبة » ; « المطلع » ; « المقطّعات » ; « المقطوعة » ; « القطعة » ; « الأبيات المُفْرَدَة » ; « المطوّلات » ; « الطبقة الأولى » ; « شاعر مخضرم » ; « الرواية » ; « المشافهة » ; « التدوين » ; « حَفَظَة الشعر والأخبار » ; « الرُّواة » ; « الشّرّاح » ; « عمود الشعر » ; « البنية الثلاثية » ; « أهل المدَر » ; « أهل الوبَر » ; « نازلة العمد » ; « القبائل المترحّلة » ; « القبائل المقيمة » ; « القبائل العدنانيّة » ; « القبائل القحطانيّة » ; « الأحلاف القبليّة » ; « صفة مشبّهة » ; « اسم فاعل » ; « اسم مفعول » ; « صيغة مبالغة » ; « اسم آلة » ; « اسم مرّة » ; « المشتقّات » ; « الصيغ الصرفيّة » ; « حرف تحضيض » ; « حرف تنديم » ; « حرف استقبال » ; « واو ربّ » ; « حرف التحقيق » ; « الناسخ الفعليّ » ; « أفعال الظن » ; « مفعولا مطلقا » ; « إنشاء طلبيّ » ; « الإنشاء والخبر » ; « الترخيم » ; « جواز شعري من باب الضرورة » ; « بنية الضمائر » ; « الإجمال والتفصيل ».

- **Textes & exemples types (manuel élève)** :
  - **معلّقة طرفة بن العبد** en 4 textes successifs — « خَوْلَةَ أَطْلَالٌ » (p.22), « عَوْجَاءُ مِرْقَالٌ » (p.25), « ثَلاَثٌ هُنَّ من عِيشَةِ الفَتَى » (p.28), « سَتُبْدِي لَكَ الأَيَّامُ مَا كُنتَ جَاهِلاً » (p.31) — le seul poème traité comme un parcours complet (طلل → نسيب → راحلة → فخر → حكمة), avec la notice d'auteur p.21.
  - « لنَا الدُّنيا ومن أضْحَى علَيْهَا », عمرو بن كلثوم (p.35) — la فخريّة tribale par excellence, mètre الوافر.
  - « أغْشَى الوَغَى عند المَغْنَم », عنترة (p.38) et « لَيْسَ عَلَى نَارِي حِجَابٌ », حاتم الطائي (p.41) — les deux visages du فخر : البطش et الجود ; illustration pleine page de la tente et de la marmite p.43.
  - « إنِّي مَانِعٌ جَارِي », الأعشى (p.45) — le مدح adossé au récit du السموأل (وفاء) ; « ضرّابُ الكُمَاةِ », زهير بن أبي سلمى (p.49) — le مدح canonique de هرم بن سنان.
  - « حامِي العرين », الخنساء (p.53) et « تَلَفٌ مُقيمٌ », أبو ذؤيب الهذلي (p.56) — le رثاء sous ses deux faces (تفجّع / تأمّل).
  - « بَدَا لِي وَجهُ نُعْمٍ », النابغة الذبياني (p.60) et « يَا طَائِرَ البَانِ », عنترة (p.63) — النسيب et الغزل.
  - « تَدَاوَيْتُ مِنهَا بهَا », الأعشى (p.66) — la خمرة et le مجلس الشراب ; « مِنْ حِكَمِ الجَاهِلِيِّينَ », زهير (p.69) — les 14 vers de حكمة de sa معلّقة.
  - « الخَيْرُ بِنَوَاصِي الخَيْلِ مَعْصُوبُ », امرؤ القيس (p.73) — la description du cheval et la scène de chasse, avec le tableau de تقطيع du vers 4 (p.75) ; planche Franz Marc p.72 et son bandeau de vers.
  - **Prose critique** : « في بنيَةِ القَصِيدَة », ابن قتيبة (p.77) — le texte de référence sur les أقسام القصيدة, cité en renvoi dans le قوّم du texte 4 (p.33) ; « هيكل القصيدة الجَاهليّة… », سوزان ستيتكيفيتش (p.79) ; « هاجسُ الرّحيل… », وهب أحمد رومية (p.81).
  - **Documents non textuels** : cartes p.7 (توزيع القبائل العربيّة قبل ظهور الإسلام) et p.8 (الأحلاف القبليّة) ; مشجّر الأنساب p.17–18 ; peinture « واحــــــــة » du الحبيب بلال p.20.

- **Bornes de scope** :

  - ✅ **INCLUS** — adossé aux « مراكز الاهتمام » du فهرس p.6, aux encadrés « مراكز الاهتمام » des textes تمهيديّة/تكميليّة et aux 5 ورقات منهجيّة :
    - Le **sens du mot الجاهليّة** dans les dictionnaires, dans le Coran (4 occurrences) et dans quelques lectures critiques modernes (جواد علي، شوقي ضيف).
    - Les **voies de transmission** du شعر جاهلي de la رواية au التدوين : les trois دعامات.
    - La **société tribale** : tribus sédentaires / nomades, أهل المدر / أهل الوبر, l'implantation dans les grandes villes arabes avant l'islam, l'image du milieu tribal chez quelques historiens anciens, la généalogie des tribus عدنانيّة / قحطانيّة et le rattachement des poètes du corpus.
    - Les **cinq أغراض** retenus par le manuel — المدح، الفخر، الغزل، الرثاء، الهجاء — avec pour chacun des quatre traités en ورقة منهجيّة son حدّ, ses مراكز اهتمام (معاني + صفات وصور) et ses وظائف ; les مداخل (الوقفة الطلليّة، النسيب، وصف الرحلة) ; le مقام الشعريّ et ses composants.
    - Les **thèmes-supports du corpus** : الاستهلال الطّللي والنسيب ; صفة الرّاحلة ووظائفها ; le فخر (اللهو ومفهوم الفتوّة، تفصيل المناقب، الفخر بالقبيلة، الفخر بالذات، الفخر بالمحامد والشّيم) ; le مدح (مدح المآثر، مدح الفروسيّة والشّيم) ; le رثاء (التفجع والتأبين، التفجع والتّأمّل) ; le نسيب et le غزل (مكوّناته ومعانيه، أحوال المحبّ) ; صفة الخمرة وصورة مجالس الشراب ; الحكمة : منظومة القيم عند الجاهليّين ; صفة الخيل وصلتها بعالم الصحراء.
    - La **structure de la قصيدة** : ses أقسام et les causes de leur agencement chez **ابن قتيبة**, la condition de تناسب, la position des critiques anciens et modernes sur la بنية (y compris la question de la مقطوعة), et les **تجليّات du الرّحيل** avec sa dimension cognitive.
    - Les **faits de langue, de rhétorique et de prosodie** effectivement nommés par les rubriques `إضاءات` et `توسّع` (liste complète au § Vocabulaire officiel) — c'est le périmètre exact de ce qui est enseignable ici, y compris les exercices de تقطيع عروضيّ et de حقل معجميّ/دلاليّ.
    - Le **lexique glosé** dans les rubriques `الشـرح` (≈ 200 entrées au total sur les 16 textes مختارة + 8 pour le تكميلي 1), avec sa méthode explicite : racine → صيغة → sens lexical → sens en contexte.

  - ⛔ **EXCLU (relève d'un autre chapitre/niveau)** :
    - Le **تجديد du 2ᵉ siècle de l'hégire** — c'est le **محور الثاني**, « التجديد في الشعر العربيّ في القرن الثاني للهجرة », qui ouvre **p.85** ; son فهرس (p.86–87) énumère 2 textes تمهيديّة, 15 مختارة et 3 تكميليّة, avec des مراكز اهتمام propres (الرّسالة الشعريّة، الثورة على القديم وقيمه، المقدّمة الحكميّة، بنية الأرجوزة، الخمر والطبيعة، الصّنعة الشّعريّة، الزّهديّة، بشّار / أبو نواس / أبو العتاهيّة…). Rien de ce périmètre ne doit être généré sur le compte du محور 1 — même quand un fait de langue ou un procédé est commun aux deux.
    - Toute mention de شعراء ou de faits du 2ᵉ siècle apparaissant **incidemment** dans le محور 1 (par exemple les allusions à « شعر عمر وبعض غزليّات بشار » et aux « شعراء القرن الثاني » dans la ورقة منهجيّة du غزل p.65, ou la thèse de la prédominance de l'استعارة « على شعر المحدثين في العصر العبّاسيّ » dans le شذرة p.71) : ces phrases situent le جاهلي par contraste, elles n'ouvrent pas le programme du محور 2.
    - La **نادرة** — objet du **محور الثالث**, hors de la tranche relevée : rien n'en est transcrit ici.
    - La **رومنطيقيّة** — objet du **محور الرابع**, dans le **tome 2** : hors de ce fichier.
    - Le **récit / roman** et le **théâtre** — **tome 2** : hors de ce fichier.
    - Les **zones illisibles**, sur lesquelles **aucune** question ne doit être générée :
      - **p.7** et **p.8** — noms de tribus et de lieux portés sur les deux cartes, contenu des cartons et des boîtes de légende (écriture manuscrite trop fine). Seules les légendes imprimées sous les cartes et leur référence sont sûres.
      - **p.75** — les schémas métriques du tableau de تقطيع (suites de « – » et de « 0 ») : l'ordre exact des symboles n'est pas garanti au pixel.
      - **p.59** et **p.65** — les étiquettes verticales de groupe des tableaux « مراكز الاهتمام » (lectures probables `التفجّع` / `التأبين` p.59 ; `ما اتّصل بالحبيبة` / `ما اتّصل بالفتى العاشق` p.65) : à confirmer sur l'original avant toute exploitation.
      - **p.72** — le premier mot du vers calligraphié du bandeau (lu « والخيرُ ») : ne pas en faire un item.
      - **p.54** — le manuel ne porte **pas** de tableau de تقطيع : il n'y a là qu'une **consigne** de `توسّع` (« قطّع البيت تقطيعا عروضياً: … »), sans corrigé ; rien à générer sur un tableau qui n'existe pas.
    - Les **coquilles et anomalies du manuel**, à ne jamais transformer en item de connaissance : « دار صادر » (p.22, p.35, p.41, p.49, p.53) ; le renvoi 14 absent du corps p.25 ; le décalage de numérotation du شرح p.29 ; le renvoi « 21 » du vers 13 p.31 glosé n° 12 p.32 ; « السّعاة » p.33 ; le أ masqué de « أغراض » p.34 ; les lemmes « ديّك » et « وّار » et la glose « بضمّ الميم » p.47 ; « نهاية الأرب » p.56 ; la référence « العمدة ج 397، » p.60 ; le doublon « حاسّة الشم » p.62 ; « بن » pour « بين » et « فحريّة » pour « فخريّة » p.63–64 ; le lemme « لمنايا » p.70 ; « لأنّه ز أوّل » p.73 ; « بفتح الميم » p.74 ; « الافناء » et « عاملاَ » p.75 ; « إسم » p.78 ; « الالتفاتا » p.58.

## C2 Chapitre 2 — المحور الأوّل : الشّعر الجاهلي — غرض الفخر (`02-gharad-fakhr`, tome 1, p.35–44, transcrit à profondeur de génération)

Chapitre du **غرض الفخر** : les trois فخريّات que le manuel range entre la ورقة « الغرض الشعريّ » et la
ورقة du فخر — « لنَا الدُّنيا ومن أضْحَى علَيْهَا » de عمرو بن كلثوم (p.35, le **الفخر بالقبيلة** selon le فهرس p.6),
« أغْشَى الوَغَى عند المَغْنَم » de عنترة (p.38, le **الفخر بالذات**) et « لَيْسَ عَلَى نَارِي حِجَابٌ » de حاتم
الطائي (p.41, le **الفخر بالمحامد والشّيم**, avec l'illustration pleine page p.43) — puis la **ورقة منهجيّة**
« كيف أقـرأ : غرض الفخر » (p.44) qui les synthétise.

⚠️ **Textes 3 et 4 non rattachés ici, à dessein.** Le فهرس p.6 les étiquette « غرض الفخر » (اللهو ومفهوم
الفتوّة، تفصيل المناقب) mais le manuel les lit **dans la معلّقة de طرفة**, comme deux moments d'un parcours
continu qu'il clôt par la ورقة « الغرض الشعريّ » p.34 — ils restent donc en **C1** avec les deux autres
extraits de la même معلّقة. Le فخر y est déjà à l'œuvre, sa **doctrine** est ici.

- **Montage (fidèle au manuel)** :

  - **النصوص المختارة du chapitre** (p.35–43) :

    **Texte 5 — « لنَا الدُّنيا ومن أضْحَى علَيْهَا »** · auteur **عمرو بن كلثوم التّغلبي** · mètre **(من الوافر)** · **21 vers** · référence : « من معلقة عمرو بن كلثوم – شرح المعلّقات السبع للزوزني / تحقيق كرم البستاني–دار صادر، بيروت،د.ت. » · **p.35–37**.
    - **Incipit verbatim** : « متَـى نـنْقُـلْ إلَى قَـوْمٍ رَحَانَـا — يكُونُوا فِـي اللِّقَاءِ لَـهَا طَحِينَـا »
    - `تمهيد` — substance : l'événement (le meurtre de عمرو بن هند, roi de الحيرة) comme déclencheur d'une fخرية tribale « تقرن البطش والسطوة بالسخاء والكرم » ; le مطلع de la مذهّبة est cité : « ألاَ هُبِّي بِصَحْنِكِ فَاصْبِحِينَا — ولاَ تُبْقِي خُمُورَ الأَنْدَرِينَا ».
    - `اعرف` — **12 entrées de الشـرح** (ثفالها، لهوتها، القرى، مرداة، ونينا، الجلّة، الدّرينا، صالوا، النهاب، قبب، قدرنا، خسفا) ; **الأماكن** : نجد، ذو أراطى ; **الأعلام** : عمرو بن كلثوم بن عتاب، معدّ، بنو الطمّاح ودعميّ، قضاعة.
    - `فكّك` : « في النص مراوحة بين التعريف بالأحوال والإخبار عن الأفعال، قطع القصيدة مستأنسا بهذا المعيار. »
    - `حلّل` : 1. « أبرز القيم التي تدين بها قبيلة الشاعر. » 2. « استخلص مقومات المجتمع الجاهليّ وبين أشكال العلاقات بين القبائل. » 3. « سادت في القصيدة تراكيب بعينها أسهمت إلى حد بعيد في إنشاء النبرة الحماسية الفخرية، حدّدها وبيّن دورها في بناء غرض الفخر. » 4. « في القصيدة تصوير لبنية الجيش، استخرجه وحدّد دوره في بناء المعاني الفخرية. » 5. « الخطاب الفخريّ خطاب تفرّد، فبم توسل الشاعر لتصوير الذات القبلية؟ »
    - `قوّم` : « إلى أيّ مدى تستجيب معاني هذه القصيدة لمفهوم الجاهلية؟(يمكن الاستعانة بالنصّ التمهيدي الأوّل لبناء إجابة معلّلة) »
    - `توسّع` : « تبيّن دور الصيغ الصرفية المعتمدة في إنشاء إيقاع داخليّ لهذه الحماسيّة. » ; « ابحث عن المعاني الفخرية الخاصّة والمشتركة في معلّقة طرفة وقصيدة عمرو بن كلثوم. »
    - `إضاءات` : figure nommée **استعارة تصريحيّة** sur « مرداة » (le مشبّه به, la meule, mis pour la guerre : « وقد صرّح المتكلم بالمشبّه به وغيّب المشبّه »).
    - `شذرات` : **أدونيس، مقدمة للشعر العربي / دار العودة بيروت،1983.ص 29.** — le الكرم comme « الوجه الآخر لكبرياء التمرد » et la فروسية comme « حسّ الكفاح ضد الدهر ».

    **Texte 6 — « أغْشَى الوَغَى عند المَغْنَم »** (titre imprimé sur le texte ; le فهرس p.6 le nomme « أغشى الوغى وأعفّ عند المغنم ») · auteur **عنترة** (عنترة بن شدّاد العبسي) · mètre **(من الكامل)** · **17 vers** · référence : « معلقة عنترة / من ب 38 إلى ب 47،ثم من ب 65 إلى ب 70 / عن "شرح القصائد السبع الطوال الجاهليات" للأنباري / تحقيق عبد السلام محمد هارون، دار المعارف، مصر، ط II، 1969 » · **p.38–40**.
    - **Incipit verbatim** : « وَلَقَدْ شَرِبْتُ مِن المدَامَةِ بَعْدَمَا — ركَـدَ الهَوَاجِـرُ بالمَشُوفِ₁ المُعْلَمِ » ; dernier vers : « ولَقَدْ شَفَى نَفْسِي وأَبْرَأَ سُقْمَهَا — قِيلُ الفَوَارِسِ ويكَ₁₂ عنتَرَ أقْدِمِ »
    - `تمهيد` (verbatim intégral) : « لم يقنع عنترة بالمنزلة التي كان فيها فاتخذ من شمائله وحسن بلائه في الحروب أسبابا ترفعه إلى مصافّ الفتيان والفرسان، وفي فخره نغمة تمجّد الذّات وتجعل الجمـع في حاجة إلى الفرد، ومثل ذلك هذه الأبيات المصطفاة من معلقته الشهيرة التي أنشدها يوم ناوشه أحد بني عبس وعيّره بسواده ومطلعها: هلْ غادَرَ الشُّعَرَاءُ مِن مُتَرَدَّمِ أمْ هلْ عَرَفْتَ الدَّارَ بَعدَ تَوَهُّمِ »
    - `اعرف` — **12 entrées de الشـرح** (المشوف، أزهر، مفدّم، نهد، يجرّد، حومة، لم أخم، يتذامرون، أشطان، لبان، تسربل، ويك) ; **الأعلام** : عنترة بن شدّاد العبسي (« حضـر حرب داحس والغبراء بين قبيلتي عبس وذبيان … توفّي على أشهر الروايات سنة 600م »).
    - `فكّك` : « قام النص على تفصيل وبيان الخصال الحربيّة وتصوير حاجة المقاتلين إلى الشاعر الفارس، وعاقب المتكلّم بين وصف الأحوال وسرد الأعمال.تخيّر مما سبق ما يساعدك على تقطيع النص واتخذه معيارا. »
    - `حلّل` : 1. « ما صلة وصف الخمرة بمفهوم الفتوّة؟ » 2. « في القصيدة تعاقب بين الأحوال والأعمال، استخرج نماذج منها مبيّنا أهميتها التعبيريّة في إنشاء المعاني الفخرية. » 3. « بم تعلّل جمع الشاعر بين السّماحة والبطش؟ » 4. « انغلق النص براحة نفسية وجدها المتكلّم في فعل القتال،فهل لك أن تستخلص ملامح تطور شخصيّة عنترة بين بداية القصيدة ونهايتها. »
    - `قوّم` : « – وازن بين هذه الفخرية وفخرية عمرو بن كلثوم متبيّنا مواضع الائتلاف والاختلاف. »
    - `توسّع` : « – تبيّن أركان التشبيه في المثال التالي: يدْعُـونَ عنتَـرَ والرِّمَـاحُ كَأنَّهَـا أشْطَـان بِـئْـرٍ فِـي لَبَـانِ الأَدْهَـمِ » ; « – اختزل المعاني الفخرية في ثلاث كلمات مفاتيح. »
    - `إضاءات` : (a) le fait de langue **« هلاَّ »** — « تختص بالدخول على الجملة الفعلية المثبتة » : « حرف تحضيض يدخل على المضارع، فَيفيدُ الحضّ على العمل وترك التهـــاون به، كقولك(هلاَّ تعملُ). » et « حرف تنديم يدخل على الماضي، فيكون معناه جعل الفاعل يندم على فوات الأمر والتهاون به، كقولك(هلاَّ اجتهدت). » ; (b) figure nommée **المجاز العقليّ** (« فإسناد الفعل في هذا الموضع مجازي ويدعى المجاز العقليّ،وهو وجه من وجوه البيان »).
    - `شذرات` : **د.وهب أحمد روميّة / شعرنا القديم والنقد الجديد، ص 222.** — la valeur de la force dans le شعر جاهلي, « قعقعة السّــيوف وتقصّد الرماح وصرير الدروع وصهيل الخيل ».

    **Texte 7 — « لَيْسَ عَلَى نَارِي حِجَابٌ »** · auteur **حاتم الطائي** · mètre **(من الطويل)** · **11 vers** · référence : « ديوان حاتم الطائي / دار صادر، لبنان،1981 / ص—ص 62—63 » · **p.41–43**.
    - **Incipit verbatim** : « إذا ما بخيلُ النّاسِ هرَّت كلابُـهُ — وشـقَّ على الضَّيفِ الضّعيفِ عَقُورُها » ; dernier vers : « سَيَبْلغُهَا خَيْـري، ويرجعُ بَعْلُـها — إلَيْـهَا ولَمْ تُقْصَرَ عَلَيَّ سُتُورُها »
    - `تمهيد` (verbatim intégral) : « لم يكن غرض الفخر مقصورا على معاني البطش والفتك، بل من الشعراء من جعل الجـود والسخاء عنوانين للمآثر فكان إتلاف المال معادلا لإهلاك الخصوم يوم اللقاء، وقد تفرد حاتم الطائي بهذه الخلال حتى بلغتنا أخباره قبل أشعاره وصارت مضرب أمثال في المفاضلة فقيل "أجود من حاتم". »
    - `اعرف` — **9 entrées de الشـرح** (أقرّت، يعتريني، أمحلوا، أوثفها، أميرها، عقيرا، أثيرها، مستوبص، يطورها) ; **الأعلام** : حاتم الطائي (« أبو عديّ حاتم بن عبد الله بن سعد الطائيّ … توفي سنة578 للميلاد كما يرى الزّركلي »).
    - `فكّك` : « تجلّت سماحة حاتم في سلوك كلابه وحرصه على الجود وصونه الأعراض، قطّع النص مستعينا بهذه الإيضاحات. »
    - `حلّل` : 1. « أبرز مكارم حاتم الطائي من خلال أحواله وأفعاله. » 2. « عمد الشاعر إلى الأسلوب الكنائـي القائم على التلميح،فما الكنايات التي اعتمدها وما غرضه من ذلك؟. » 3. « راوح الشاعر بين تراكيب مثبتة وأخرى منفيّة، استخلصها وبين دورها في تحديد معاني الفخر. » 4. « قـدّم الشاعر نفسه نموذجا للبذل والسخاء، فهل تجد بين هاتين الخصلتين وبين مفهوم الفتـــوة صلة؟ عَلِّلْ إجابتك. »
    - `قوّم` : « –أجْرِ مقارنةً بين هذه الفخريّــة وسابقتيها، إلامَ تخلص؟ »
    - `توسّع` : « – ابحث في ديوان حاتم عن قصائد أخرى في موضوع الكرم مقارنا بينها وبين نصّ الحال. » ; « – اجعل القصيدة خبرا يروى على لسان أحد ضيوف حاتم ينوّه في شمائل مضيفه وحميد صفاته. »
    - `إضاءات` : (a) fait de langue — **حرفا الاستقبال « السين » و« سوف »** (« يدلّ أولهما على يقين المتكلّم من وقوع الحدث في المستقبل القريب ويدل ثانيهما على وقوعه في المستقبل البعيد ») ; (b) figure nommée **تأكيد المدح بما يشبه الذمّ** — « ويدعى هذا الأسلوب تأكيد المدح بما يشبه الذمّ، وهو محسّن معنوي من باب البديع. »
    - `شذرات` (p.43) : récit d'أخبار حاتم الطائي (la fille de حاتم devant le Prophète) — référence : « من أخبار حاتم الطائي، / نقلا عن "شعراء النصرانية" للأب لويس شيخو / منشورات دار المشرق بيروت، / ط 5 ، 1999، ج1 ،ص 98 . »
    - **Illustration pleine page p.43** : tente bédouine de nuit, tapis, marmite sur le feu, palmiers. Légende = le vers 5 du texte : « وَأُبْـرِزُ قِدْرِي بالفَضَاءِ، قَلِيلُـها يُـرَى غيرَ مضْنون به، وكَثِيرُهَـا ».

  - **ورقة منهجيّة** (p.44) — fiche sur parchemin déroulé, étiquette en coin « ورقة منهجيّة », titre « كيف أقـرأ », sous-titre magenta. Transcription verbatim intégrale.

    ### p.44 — « كيف أقـرأ : غرض الفخر »

    > **\* حدّ غرض الفخر**
    >
    > هو غرض من أغراض الشعر يعدّد فيه الشاعر مناقبه وخصاله مفصّلا ما امتاز به عن غيره من أفعال أو أحوال أو مقال. وقد يخرج الفخر من ذات الفرد أي الشاعر إلى الذات الكبرى أي القبيلة ، فيغدو استذكارا للأمجاد وبيانًا للمكارم.
    >
    > **\* مراكز الاهتمام في غرض الفخر** — tableau à 2 colonnes (col. droite « أهمّ معاني الفخر », col. gauche « أهمّ الصفات والصور ») ; les 3 premières lignes sont regroupées par une cellule verticale intitulée **الفتوّة** :

    | أهمّ معاني الفخر                       | أهمّ الصفات والصور                                                                                     | (groupe) |
    | -------------------------------------- | ------------------------------------------------------------------------------------------------------ | -------- |
    | – البطش والقوّة                        | – تشبيه المتكلّم نفسه بالأسد والسيف وغيرهما.                                                           | الفتوّة  |
    | – النجدة والبأس                        | – صور الدهر والرّحى والصّخر. / – صورة الحرب. / – وصف الخيل.                                            | الفتوّة  |
    | – اللهو وسيلة لبيان المنزلة الاجتماعية | – صورة مجالس الشراب والميسر. / – صورة المرأة حبيبة وقينة.                                              | الفتوّة  |
    | –النسب وطيب المحتد                     | – تمجيد الأعراق واستعارة صورتي البيت والشجرة كناية عن الأرومة.                                         | —        |
    | – السخاء والجـود                       | – تشبيه المتكلّم نفسه بالغيم والسيل.                                                                   | —        |
    | – القدرة على مقارعة الدهر.             | – صورة الصراع بين الإنسان والزمان. / – صورة الرّحيل .                                                  | —        |
    | – الشكوى والتحذير.                     | – بيان إنكار القبيلة فضائله. / – الصبر على المكاره. / – توعّد مبغضيه من أعدائه ومنافسيه من أهله وذويه. | —        |

    > **\* وظائف غرض الفخر** — 5 cellules (de droite à gauche telles qu'imprimées) :

    | الوظيفة التوثيقيّة               | الوظيفة الاجتماعيّة السياسية                        | الوظيفة القيميّة النفسيّة | الوظيفة التأثيريّة                                                    | الوظيفة الجماليّة                      |
    | -------------------------------- | --------------------------------------------------- | ------------------------- | --------------------------------------------------------------------- | -------------------------------------- |
    | تخليد المآثر الفرديّة والجماعيّة | الذبّ عن الذّات القبليّة والذود عن المحارم والمكاسب | إقامة نموذج للبطولة       | بيان حاجة الجماعة إلى الفرد وترغيبها في اتخاذه فارسا أو سيّدا أو رمزا | منافسة الأشباه والنظراء من شعراء الفخر |

- **Concepts, vocabulaire officiel, exemples types et bornes de scope** : voir les **blocs transversaux**
  du chapitre **C1**, relevés sur l'ensemble du محور الأوّل — ils valent aussi pour ce chapitre.

## C3 Chapitre 3 — المحور الأوّل : الشّعر الجاهلي — غرض المدح (`03-gharad-madh`, tome 1, p.45–52, transcrit à profondeur de génération)

Chapitre du **غرض المدح** : les deux مدحيّات que le manuel place entre la ورقة du فخر et la ورقة du مدح —
« إنِّي مَانِعٌ جَارِي » de الأعشى (p.45, **مدح المآثر** selon le فهرس p.6, adossé au récit du وفاء de السموأل)
et « ضرّابُ الكُمَاةِ » de زهير بن أبي سلمى (p.49, **مدح الفروسيّة والشّيم**, le مدح canonique de هرم بن سنان)
— puis la **ورقة منهجيّة** « كيف أقـرأ : غرض المدح » (p.52).

- **Montage (fidèle au manuel)** :

  - **النصوص المختارة du chapitre** (p.45–51) :

    **Texte 8 — « إنِّي مَانِعٌ جَارِي »** · auteur **الأعشى** · mètre **(من البسيط)** · **20 vers** · référence : « الأعشى، الديوان / ط1. دار الجيل، بيروت، 1992 ، / ص— ص 106—109 » · **p.45–48**.
    - **Incipit verbatim** : « شُرَيْـحُ لا تَتْرُكْنِّي بَعْدَمَا عَلِقَـتْ — حِبَـالُكَ اليوْمَ بَعْـدَ القِدِّ أظْفَاري » ; dernier vers : « والصَّبْرُ مِنْهُ قَديمًـا شِيمَةٌ خُلُـقٌ — وَزَنْـدُهُ₈ في الوَفَاءِ الثَّاقِبُ الـوَارِي₉ »
    - `تمهيد` (verbatim intégral) : « لما قفل عَمْرُو بن ثعلبة * من إحدى غزواته لقي الأعشى * فأسره، فاستجار الشاعر بشُرَيح بن السَّمَوْأَل * الذي سارع إلى إجارته. فقال فيه هذه القصيدة يمدحه فيها مذكرا إيّاه بوفاء جدّه الذي حفظ وديعة امرئ القيَس، ولم يهتزّ لأذى الحـارث *، بل ضحّى بولده صونا لقيمــة الوفاء. »
    - `اعرف` — **9 entrées de الشـرح** (حار، ديّك [sic, pour هَدِيَّك]، وّار [sic, pour عَوّار]، أغمار، مذق، أدراعه، ختّار، زنده، الواري) ; **الأعلام** : عمرو بن ثعلبة، الأعشى (ميمون بن قيس، « صنّاجة العرب »، توفي سنة 7هـ)، شريح، السّموأل (« أوفى من السمـــوأل », l'histoire du dépôt d'امرؤ القيس)، الحارث بن ظالم ; **الأماكن** : بانقيا، عدن، الأبلق، تيماء.
    - `فكّك` : « – تخيّر ممّا يلي ما ترتضيه معيارا لتبيّن مقاطع القصيدة وضبط حدودها. » — « * تنوّع الضمائر: أنت – أنا – هو . / * الأساليب: الإنشاء والخبر. / * ثنائية الإجمال والتفصيل. »
    - `حلّل` : 1. « ما صلة الحديث عن الترحال بغرض المدح؟ وما قصد الشاعر من ذلك؟ » 2. « وصف الشاعر خصال السموأل بطريقتين مختلفتين، حدّدهما ثمّ بيّن خصائص كل طريقة والأساليب التي ميّزتها. » 3. « استخلص من النصّ أهمّ القيم التي انعقد عليها المدح مستأنسا بانتقال الشاعر من المخاطبة إلى الإخبار. » 4. « في القصيدة بعض مقوّمات الشّعر القصصي، استخرجها مبيّنا وظائفها. »
    - `قوّم` : « – مجّد الأعشى خصال جدّ الممدوح بَدَلَ وصف فضائل شريحٍ، فكيف تعلّل ذلك ؟ »
    - `توسّع` : « – يضرب المثل في الوفاء بالسموأل فيقال "أوفى من السموأل"، وفي ما يلي أمثال تضرب للدلالة على معاني الخيانة والسخاء والبيان.صلْ كل مثل بالمعنى الذي يناسبه. » — exercice d'appariement (l'ordre imprimé n'est pas la solution) :

      | المثل                  | معناه   |
      | ---------------------- | ------- |
      | أجود من حاتم           | الخيانة |
      | أبلغ من قُسٍّ بن ساعدة | السخاء  |
      | أغدر من قيس بن عاصم    | البيان  |

      puis « – الحقل المعجمي : استخرج من النص الكلمات المتصلة بمجالي القيم المحمودة والقيم المرذولة. » ; « – الحقل الدّلالي : ابحث عن ثلاث دلالات أخرى للفظ "هديّ". »

    - `إضاءات` : (a) la simultanéité de deux procès (« قرن المتكلّم الحدث الرئيسيّ ( جاد وابله) بالحـدث الثّانــويّ (مَا استمطروه)، فدلّ بذلك على تزامن وقوع الحدثين ») ; (b) procédé nommé **الترجيع** — « أن يحكي المتكلّم مراجعة في القول بأوجز عبارة، وأرشق سبك وأسهل لفظ، إمّا في بيت واحد أو في أبيات أوجملة ».
    - `شذرات` : le خبر du المحلّق et de l'Aعشى à عكاظ, avec les 2 vers cités « أرَقْتُ، وَمَا هَذَا السُّهَاد المؤرّقُ وَمَا بِي مِنْ سُقْمٍ وَمَا بِي مُعْشَقُ » et « نَفَى الذمَّ عن آلِ المحَلَّقِ جَفنةٌ كَجَابَية السَّيْحْ العِرَاقيّ تَفْهَقُ » — référence : « ابن رشيق. العمدة . ج 1 ص 123 ».

    **Texte 9 — « ضرّابُ الكُمَاةِ »** · auteur **زهير بن أبي سلمى** · mètre **(من الطويل)** · **15 vers** · référence : « زهير بن أبي سلمى / الديوان ط، دار صادر،بيروت— د.ت، ص23—24. » · **p.49–51**.
    - **Incipit verbatim** : « سَوَاءٌ عَلَيْـهِ أَيَّ حِينٍ أَتَيْـتَـهُ — أَسَاعَـةَ نَحْسٍ تُتَّقَى أَمْ بأَسْعُدِ₁ » ; dernier vers : « تَـزَوَّدْ إلَى يَـوْمِ المَمَاتِ فَإنَّـهُ — وَ لَوْ كَرِهَتْهُ النَّفْسُ، آخِرُ مَوْعِدِ »
    - `تمهيد` — substance : le منوال du المدح, adossé à la citation de **قدامة بن جعفر** « لمّا كانت فضائل الناس من حيث هم ناس على ما عليه أهل الاتفاق في ذلك إنّما هي العقل والعفّة والعدل والشجاعة، كان القاصد للمدح بهذه الأربع مصيبا وبما سواها مخطئا » (note « (1) قدامة بن جعفر، نقد الشعر، ص96 ») ; le مطلع est cité : « غَشِيتُ دِيَارًا بالبَقِيعِ فَثَهْمَدِ دَوَارِسَ قَدْ أَقْوَيْنَ مِنْ أُمِّ مَعْبَدِ ».
    - `اعرف` — **15 entrées de الشـرح** (أسعُد، كماة، لم يعرّد، مدره حرب، رجام، ثمال، طلق، مجلّد، نهكة، حقلّد، رهقا، متهوّد، افتراص، دهش، عارض) ; **الأعلام** : زهير بن أبي سُلْمى (توفي « سنة 611م »)، هرم بن سنان، قيس بن عيلان (renvoi explicite : « انظر مشجّر أنساب القبائل العربية »).
    - `فكّك` : « – اعمد إلى أحد المعايير التّالية فقطّع به النص : » — « * الأساليب: الإنشاء والخبر. / * بنية الضمائر: المخاطبة والإخبار. / * الموضوع: معاني المدح. »
    - `حلّل` : 1. « تواترت في النصّ صيغ صرفية، استخرجها محدّدا أنواعها وقيمتها في رسم صورة الممدوح. » 2. « صنّف المعاني المدحيّة الواردة في النص حسب المجال الذي تنتمي إليه مستخلصا أهمّ القيم التي ميّزت المجتمع الجاهلي. » 3. « تجاور في النصّ المدح والحكمة. وضّح كيف تعالقا وقيمة حضور الحكمة في المدحيّة. » 4. « هل لك أن تستخرج أهمّ وظائف الشاعر من خلال هذه القصيدة. »
    - `قوّم` : « * وازن بين هذه النصّ وسابقه لضبط أهمّ المعاني التي ينعقد عليها المدح. »
    - `توسّع` : « * تبيّن مكوّنات الصورة الشعرية ودلالاتها في الأبيات(6—7—8—9). »
    - `إضاءات` : procédé nommé **الترديد** — « أن يأتي الشاعر بلفظة متعلّقة بمعنى ثمّ يوردها متعلقة بمعنى آخر في البيت نفسه أو في قسم منه » ; exemples relevés par le manuel : (يخلد/ مخلد، وراثة/أورث؛ حمدُ/ حمد، تزوّد / تزوّد) ; « والترديد عند البلاغيّين ضرب من ضروب الجناس. »
    - `شذرات` : **طه حسين، حديث الأربعاء / ط، دار المعارف.بمصر، ج I،ص110.** — pourquoi عمر بن الخطّاب aimait le مدح de زهير (« مدحا صادقا لا يضيف إلى الرجل غير ما فيه ») ; 3 vers cités en éloge de حصن بن حذيفة بن بدر الفزاري, dont « تَرَاهُ إذا مَا جِئْتَهُ مُتَـهَـلِّـلاً كَأَنَّكَ تُعْطِيهِ الّذي أَنْتَ سَائِلُهُ ».

  - **ورقة منهجيّة** (p.52) — fiche sur parchemin déroulé, étiquette en coin « ورقة منهجيّة », titre « كيف أقـرأ », sous-titre magenta. Transcription verbatim intégrale.

    ### p.52 — « كيف أقـرأ : غرض المدح »

    > **\* حدّ غرض المدح**
    >
    > هو غرض من أهمّ أغراض الشعر العربيّ وأقدمها ، وحدّه أن يفصّل المتكلّم شمائل المخاطب وشيمه حتّى يجعله فوق الأشباه والنظراء. ولئن ذهبت فئة من النّقاد إلى كون المعاني المدحية موصولة بالفضائل التي أجمع عليها الناس وهي العقل والعفّة والعدل والشجاعة، فإنّ آخرين قد ألحقوا بهذه الصفات طائفة أخرى من حميد الشيم وكريم الخصال التي تلزم الممدوح في حالي الحرب والسلم ، واشترطوا أن تكون هذه المعاني موقوفة عليه مقترنة به لا سيّما إذا كان الممدوح سيّدا أو ملكا.
    >
    > **\* مراكز الاهتمام في غرض المدح** — tableau (col. droite « أهمّ معاني المدح », col. gauche « أهمّ الصفات والصور ») avec deux cellules verticales de regroupement : **معاني القدرة والسطوة** (3 premières lignes) et **معاني السيادة** (3 dernières) :

    | أهمّ معاني المدح   | أهمّ الصفات والصور                                                                                                                                              | (groupe)             |
    | ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- |
    | – البطش والقوّة    | – تشبيه المتكلّم ممدوحه بالنجم والشمس والأسد والسيف وغيرها.                                                                                                     | معاني القدرة والسطوة |
    | – النجدة والبأس    | – تصوير حاجة الناس إليه. / – تشبيه غضبه بما يعتري البعير الصعب. / – تشبيه هبوبه للنجدة وصون الأعراض بالرياح والأعاصير                                           | معاني القدرة والسطوة |
    | الفروسيّة          | – قدرة الممدوح على اتخاذ الأهوال مطايا. / – بيان تفرّده عند ركوب الخيل وملاعبة الأسنّة. / – صورة الحرب.                                                         | معاني القدرة والسطوة |
    | –النسب وطيب المحتد | – تمجيد الأعراق واستعارة صورتي البيت والشجرة كناية عن الأرومة. / – بيان وسامة الممدوح لعلّة الشرف وكرم الأصل.                                                   | معاني السيادة        |
    | – السخاء والجود    | – تشبيه المتكلّم ممدوحه بالغيم والسيل. / – جعل جوائزه وعطاياه سببا للبعث. / – بيان تهلّل الممدوح وانبساطه عند السّؤال.                                          | معاني السيادة        |
    | – العقل والعفّة    | – نهوضه بواجبات السّيادة +حسن التدبير / – حسن خطاب الممدوح وأخذه بجوامع الكلم. / – بيان تعففه عن الرذائل. / – تشبيه غيرته بما يعتري ذكور حمر الوحش وفحول الإبل. | معاني السيادة        |

    > **\* وظائف غرض المدح** — 5 cellules (de droite à gauche telles qu'imprimées) :

    | الوظيفة التوثيقيّة                                 | الوظيفة الاجتماعيّة السياسية                                       | الوظيفة القيميّة النفسيّة    | الوظيفة التأثيريّة                                                   | الوظيفة الجماليّة                      |
    | -------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------- | -------------------------------------------------------------------- | -------------------------------------- |
    | تخليد مآثر الممدوح + الحطّ من قيمة أعدائه ومنافسيه | بيان حاجة الناس إليه وغناه عنهم + حمل الأفراد على طاعته رغبة ورهبة | إقامة نموذج للبطولة والسيادة | هزّه للسماح والنّوال + استدراجه إلى إثابة المادح والترغيب في اصطناعه | منافسة الأشباه والنظراء من شعراء المدح |

- **Concepts, vocabulaire officiel, exemples types et bornes de scope** : voir les **blocs transversaux**
  du chapitre **C1**, relevés sur l'ensemble du محور الأوّل — ils valent aussi pour ce chapitre.

## C4 Chapitre 4 — المحور الأوّل : الشّعر الجاهلي — غرض الرثاء (`04-gharad-ritha`, tome 1, p.53–59, transcrit à profondeur de génération)

Chapitre du **غرض الرثاء** : les deux مرثيّات que le manuel place entre la ورقة du مدح et la ورقة du رثاء —
« حامِي العرين » de الخنساء (p.53, **الرّثاء : التفجع والتأبين** selon le فهرس p.6) et « تَلَفٌ مُقيمٌ » de
أبو ذؤيب الهذلي (p.56, **الرّثاء : التفجع والتّأمّل**) — puis la **ورقة منهجيّة** « كيف أقـرأ : غـرض الرّثاء »
(p.59).

- **Montage (fidèle au manuel)** :

  - **النصوص المختارة du chapitre** (p.53–58) :

    **Texte 10 — « حامِي العرين »** · auteur **الخنساء** · mètre **(من البسيط)** · **13 vers** · référence : « الخنساء / الديوان ص،ص 58 — 59 / ط —1— دار صادر، بيروت، لبنان، 1996 » · **p.53–55**. Premier texte de رثاء du محور.
    - **Incipit verbatim** : « يا عينُ فيضي بِدَمْعٍ منـك مِغـزَارِ — وابْكي لِصخر بِدَمْعٍ منك مِدْرَارِ » ; dernier vers : « حامي العرينِ لدى الهَيْجَاءِ مُضْطَلِعٌ — يَفْـرِي الرّجَـال بأنياب وأظفـارِ »
    - `تمهيد` (verbatim intégral) : « "وسبيل الرثاء أن يكون ظاهر التّفجّع، بَيِّن الحسرة، مخلوطا بالتلهُّف والأسف والاستعظام..." — ابن رشيق: العمدة، ج 2. ص، 805 »
    - `اعرف` — **7 entrées de الشـرح** (العوّار، الأطمار، ينمي، الأوتار، الخوّار، المريرة، جؤنة القار) ; **الأعلام** : الخنساء (« تماضر بنت عمرو بن الشريد السلميَّة، شاعرة مخضرمة … توفيت على أشهر الروايات سنة 26هـ ، في خلافة عثمان »).
    - `فكّك` : « * تبيّنْ أقسام هذه المرثيّة معتمدا الموضوع معيارا. »
    - `حلّل` : 1. « استخرج من القصيدة خصال المرثيّ وبيّن مدى وفائها لنموذج الفتى الجاهليّ. » 2. « حدّد ملامح الراثية النفسية مستخلصا أبعاد الرثاء العاطفية والقيميّة ؟ » 3. « تعدّدت الضمائر في هذه القصيدة ، فما المعاني التي اكتسبتها المرثية بشيوعـها؟ وما تعليل ذلك ؟ »
    - `قوّم` : « * يذهب بعض النقاد إلى أنّ المعاني الفخرية وثيقة الصلة.بمعاني التأبين فهل تشاطره الرأي؟ علّل إجابتك. »
    - `توسّع` : « * تبيّن أهمّ الصّيغ الصّرفيّة المعتمدة في رسم صورة المرثيّ. » ; « * قطّع البيت تقطيعا عروضياً: يا عينُ فيضي بدمعٍ منك مِغـزارِ وابْكي لِصخر بدمعٍ منك مدرارِ. » ; « * الحقل الدلاليّ:ابحث عن معاني لفظ "عين" . »
    - `إضاءات` : (a) « "لا يبعدنْك اللَّهُ" إنشاء طلبيّ أفاد الدعاء، ويصحّ في تركيبه اعتماد المضارع أو الماضي. » ; (b) figure nommée **استعارة مكنيّة** (« غيّبت المشبّه به وأشـارت إليه ببعض لوازمه … لأنّ المتكلمة كنّت عن الأسد بفعلـه (يفري) وبعـض جـوارحــه (أنياب وأظفار) ») ; (c) fait de langue : « قد » (حرف التحقيق) + « كان » (الناسخ الفعليّ) — « فدلّ ذلك على تأكيد انقضاء كينونة الحدث في الزمن الماضي ».
    - `شذرات` : **ريجيس بلاشير / تاريخ الأدب العربيّ، ترجمة إبراهيم الكيلاني، / الدار التونسية للنشر،تونس، 1968 ج I ،ص458.** — le شعر مأتميّ, le rôle premier de la sœur du héros mort « كما تدلّ على ذلك المراثي الموضوعة باسم الخنساء ».

    **Texte 11 — « تَلَفٌ مُقيمٌ »** · auteur **أبو ذؤيب الهذلي** · mètre **(من الكامل)** · **14 vers** · référence : « أبو ذؤيب الهذلي، ديوان الهُذَليّين، ط.2 مطبعة دار الكتب المصرية 1992، ج I ص ص 1 – 3 » · **p.56–58**.
    - **Incipit verbatim** : « أَمِن المَنُـونِ ورَيْبِـهـا تَتَوجَّـعُ / والدهـرُ لَيْـسَ بِمُعْتب1 مَن يَجْـزَعُ »
    - `تمهيد` (verbatim intégral) : « قد يتعاظم الإحساس بالفقدان لدى الراثي فيكون الرثاء شاجي الأقاويل مُبْكي المعاني مثيرا للتَّبَاريح (( تسليةً لمن عضّته النوائب بأنيابها ، وفرّقت الأحداث بين نفسه وأحبابها، وتأسيةً لمن هوى إلى هذا المَصرع، ونهل من هذا المشرع)) » — référence : « *النويري، نهاية الأرب ج 5. ص 164 » (⚠️ « نهاية الأرب » [sic]).
    - `اعرف` — **12 entrées de الشـرح** (معتب، أقضّ، أودى، هويّ، أعنقوا، غبرت، تميمة، سملت، أتضعضع، مروة، المشرّق، مقنعا) ; **الأعلام** : أبو ذؤيب الهذلي (« شاعر مخضرم من بني هذيل … مات في عهد عثمان بإفريقية سنة 27 هـ »)، أميمة (« ذهب صاحب "العقد الفريد" إلى أنها أمامة، وهي زوج الشاعر »).
    - `فكّك` : « * استهلت القصيدة بحوار، وأعقب ذلك تفصيل للأحوال، ثم التفت الشاعر إلى المخاطب في سياق استدلاليّ حجاجيّ. قطّع المرثية متتبعا تحوّلات الخطاب. »
    - `حلّل` : 1. « استخلص من المرثية آثار الإحساس بالفقدان المادية والنفسية. » 2. « تنازعت الشاعر حالتان أولاهما تدعوه إلى التعبير عن الحسـرة والتلهّـف، وثانيتهما تحمـله على المغالبة والتصبّر، فكيف تجلّتا؟ وما دواعيهما؟ » 3. « حلّل صورة الموت في البيتين الثامن والتاسع. » 4. « تبين المواضع التي راوح فيها الشاعر بين الإخبار بالأوضاع الفردية والإلحاح على المصيـر الأوحد لكلّ كائن مستخلصا الأساليب الموظفة لإدراك هذه الغاية. »
    - `قوّم` : « * هل ترى أن الحديث عن الدهر أكسب هذه المرثية نفسا حِكَميًّا؟ كيف ذلك؟ »
    - `توسّع` : « جِدْ في محفوظك حديثا عن الدهر في آية أو بيت من الشعر أو مثل سائر. » ; « تبيّن صلة هذه المرثية بسابقتها. »
    - `إضاءات` : (a) fait de langue **« إخال »** — « من "خَالَ" وهو فعل من أفعال الظن يدخل على الجملة الاسمية فيعمل في المبتدإ والخبر بالنصب وتصير الجملة فعلية، ويسند إلى ضمير المتكلم في المضارع باعتماد الكسر والإمالة على أشهر الروايات فتقول "إخال" وإن كان القياس "أخال". » ; (b) procédé nommé **الالتفات** [le manuel imprime « الالتفاتا », sic] — « وهو انصراف المتكلم عن المخاطبة إلى الإخبار وعن الإخبار إلى المخاطبة وما يشبه ذلك ، ومن الالتفات الانصراف من معنى يكون فيه إلى معنى آخر ».
    - `شذرات` : le خبر de **متمم بن نويرة** pleurant devant chaque tombe, avec 3 vers cités dont « فَقُلْتُ لَهُ: إنَّ الشَّجَا يَبْعَثُ الشَّجَا / فدَعْنِي، فَهَذَا كلُّـهُ قَبْـرُ مَالِـكِ » et le commentaire « وهذا أبلغ ما قيل في تعظيم الميت » — référence : « أبو هلال العسكري — ديوان المعاني، ص 523. »

  - **ورقة منهجيّة** (p.59) — fiche sur parchemin déroulé, étiquette en coin « ورقة منهجيّة », titre « كيف أقـرأ », sous-titre magenta. Transcription verbatim intégrale.

    ### p.59 — « كيف أقـرأ : غـرض الرّثاء »

    > **\* حدّ غرض الرثاء**
    >
    > الرثاء هو التفجّع على الميّت وتأبينه ، وسبيله "أن يكون بيّن الحسرة مخلوطا بالتلهّف والأسف والاستعظام إذا كان الميّت ملكا أو رئيسا كبيرا"، وأن يستفتح بالدلالة على القصد، ولا يصدّر بنسيب لأنّه مناقض لغرض الرّثاء، لذا وجب أن يكون شاجي الأقاويل ،مثيرا للتباريح. وللرّاثي أن يجعل في ثنايا التفجّع والتمجيد حديثا عن الدهر أو حكمة جامعا بذلك بين الاختبار والاعتبار، ملحّا على جلال الرزيّة وهول المصاب.
    >
    > **\* مراكز الاهتمام في غرض الرثاء** — tableau à 2 colonnes (« أهمّ معاني الرّثاء » | « أهمّ الصفات والصور »), lignes regroupées par deux accolades verticales.

    ⚠️ **ILLISIBLE p.59** — les deux étiquettes verticales de groupe (colonne d'extrême droite) sont en très petit corps, à la verticale ; lecture probable mais NON certaine : groupe 1 (lignes 1–3) ≈ `التفجّع`, groupe 2 (lignes 4–7) ≈ `التأبين`. À confirmer sur l'original.

    | أهمّ معاني الرّثاء | أهمّ الصفات والصور                                                                                                     |
    | ------------------ | ---------------------------------------------------------------------------------------------------------------------- |
    | البكاء والإعوال    | – صورة الدموع ومجلس النّوائح.                                                                                          |
    | الحزن والحسرة      | – وصف التلهّف والانقطاع عن الدنيا وما يعرو الرّاثي من ذهول ودهش.                                                       |
    | شكوى الدّهر        | – ضرب المثل في ذلك بالأسـود الخادرة فـي الغياض والعقبان والوعول الممتنعة في قلل الجبال وحمر الوحش المتصرّفة في القفار. |
    | النسب وطيب المحتد  | – تمجيد الأعراق واستعارة صورتي البيت والشجرة كناية عن الأرومة. – بيان وسامة المرثيّ لعلّة الشرف وكرم الأصل.            |
    | البطش والبأس       | – تصوير تعطّل الغزو بعد هلاك المرثيّ وجراءة الأعداء على أهله وقبيلته. – استذكار الأمجاد والبطولات.                     |
    | النجدة             | – إجابة الصّريخ وإغاثة الملهوف.                                                                                        |
    | الجود والسّخاء     | – وصف نواله وعطاياه للميسورين والشعراء والمعوزين.                                                                      |
    | الحكمة             | – صورة الموت / – تمنّي الديمومة من خلال استعارات الصخر والحجر. / – تحذير المخاطب وتنبيهه إلى حتميّة المصير.            |
    | الدّعاء            | – صورة انسكاب مياه الهطل على قبر المرثيّ، وقد استبدل هذا المعنى بالدعاء بالرحمة وصور الجنان بظهور الإسلام.             |

    > **\* وظائف غرض الرّثاء** — 4 encadrés (ordre de lecture droite → gauche) :
    >
    > 1. `الوظيفة التوثيقيّة` : « تخليد صورة المرثيّ في الذّاكرة الجماعيّة »
    > 2. `الوظيفة الاعتباريّة السياسية` : « بيان فداحة المصاب وكون الرّزيّة جماعيّة + بيان حالة الخواء التي خلّفها الموت. »
    > 3. `الوظيفة القيميّة النفسيّة` : « وفاء الرّاثي للمرثيّ + تصوير حالة العجز والقصور أمام الدّهر »
    > 4. `الوظيفة التأثيريّة` : « حثّ أفراد القبيلة على اتخاذ الفقيد رمزا »

- **Concepts, vocabulaire officiel, exemples types et bornes de scope** : voir les **blocs transversaux**
  du chapitre **C1**, relevés sur l'ensemble du محور الأوّل — ils valent aussi pour ce chapitre.

## C5 Chapitre 5 — المحور الأوّل : الشّعر الجاهلي — غرض الغزل (`05-gharad-ghazal`, tome 1, p.60–75, transcrit à profondeur de génération)

Chapitre du **غرض الغزل** : les deux textes que le manuel place entre la ورقة du رثاء et la ورقة du غزل —
« بَدَا لِي وَجهُ نُعْمٍ » de النابغة الذبياني (p.60, **النّسيب : مكوّناته ومعانيه** selon le فهرس p.6) et
« يَا طَائِرَ البَانِ » de عنترة (p.63, **الغزل : أحوال المحبّ**) — puis la **ورقة منهجيّة** « كيف أقـرأ :
غـرض الغزل » (p.65), et enfin la **queue des نصوص مختارة** (p.66–75).

⚠️ **Les trois derniers نصوص مختارة relèvent d'aucune ورقة منهجيّة** — c'est un fait du manuel, pas un choix :
« تَدَاوَيْتُ مِنهَا بهَا » de الأعشى (p.66, **صفة الخمرة وصورة مجالس الشراب**), « مِنْ حِكَمِ الجَاهِلِيِّينَ » de
زهير (p.69, **الحكمة : منظومة القيم عند الجاهليّين**) et « الخَيْرُ بِنَوَاصِي الخَيْلِ مَعْصُوبُ » de امرؤ القيس
(p.73, **صفة الخيل وصلتها بعالم الصحراء**, avec la planche Franz Marc p.72). Le manuel les range **après** la
dernière ورقة, en queue de la section « نصوص مختارة », sans en ouvrir de nouvelle : ils sont donc rattachés à
ce chapitre-ci, **là où le manuel les range**, et non redistribués au jugé. À signaler au LOT B : ils ne sont
pas du غزل — ce sont les trois **satellites** du محور (خمريّة, حكمة, وصف الخيل).

- **Montage (fidèle au manuel)** :

  - **النصوص المختارة du chapitre** (p.60–64) :

    **Texte 12 — « بَدَا لِي وَجهُ نُعْمٍ »** · auteur **النابغة الذبياني** · mètre **(من البسيط)** · **13 vers** · référence : « النابغة الذبياني — الديوان، ط 1 الدار التونسية للنشر 1968. ص–ص 146–148. » · **p.60–62**.
    - **Incipit verbatim** : « وقَدْ أرَاني ونعمًا لاهِيَيْن مَعًـا / والدَّهرُ والعَيْـش لم يهْمُمْ بإمْـرَارِ1 »
    - `تمهيد` — citation d'**ابن رشيق** : « وللشعراء مذاهب في افتتاح القصائد بالنسيب لما فيه من عطف القلوب واستدعاء القبول بحسب ما في الطّباع من حبّ الغزل والميـل إلى اللّهو والنّساء، وإنما ذلك استدراج لما بعده » ; le مطلع est cité : « عُوجُوا فَحَيُّوا لِنُعْمٍ دِمْنَةَ الدَّار / مَاذَا تُحَيُّونَ من نُؤْيٍ وأَحْجَارْ » — référence imprimée « ابن رشيق،العمدة ج 397، . » (⚠️ inversion tome/page [sic]).
    - `اعرف` — **9 entrées de الشـرح** (إمرار، حاجي، الزاري، أكوار، أسعدها، افتضال، دعص، مشمولة، مشتار) ; **الأعلام** : النابغة الذبياني (« زياد بن معاوية بن سعد بن ذبيان … وكان مُحكّمًا في عكاظ تأتيه الشعراء فتعرض عليه أشعارها … توفّي على أشهر الروايات سنة 604م »)، نُعْمٌ (« ترخيم لاسم العلم نُعْمَى وهي حبيبة الشاعر »)، حارِ (« ترخيم لاسم الحارث ، وهو خليل الشاعر »).
    - `فكّك` : « اتّخذ مواضيع الوصف معيارا لتقطيع النصّ. »
    - `حلّل` : 1. « تبيّن خصائص الحبيبة الخَلقيّة والخُلُقيّة. » 2. « قامت علاقة الشاعر بنعمى على اتصال مفقود وانفصال موجود،فما أثر ذلك في نفسيّته؟ » 3. « استعار الشاعر لحبيبته صورا متعدّدة، استخرجها محدّدا دورها ووظائفها. » 4. « للقرائن الزمنيّة دور في تقلّب أحوال الشاعر، فكيف ذلك ؟ »
    - `قوّم` : « * يرى ابن قتيبة أن النّسيب إنما هو عدّة الشاعر "ليميل نحوه القلوب، ويصرف إليه الوجوه، ويستدعي به إصغاء الأسماع إليه"، فإلى أيّ مدى أفلح النّابغة في ذلك؟ علّل إجابتك. »
    - `توسّع` : « – الحقل المعجميّ:استخرج من النصّ ما اتَّصَلَ.بمجال "الطبيعة". » ; « – وظّف الشاعر مجموعة من الحواسّ لوصف نعمى، ضَعْ مكونات الوصف حسب مجال الحاسّة: » — tableau à 4 cases (droite → gauche) :

      | حاسّة النظر | حاسّة الشم | حاسّة الشم | حاسّة السمع |
      | ----------- | ---------- | ---------- | ----------- |
      |             |            |            |             |

      ⚠️ « حاسّة الشم » est imprimée **deux fois** (2ᵉ et 3ᵉ cases) — [sic].

    - `إضاءات` : (a) fait de langue **المفعول المطلق** sur « سقيًا ورعيًا » (« والتقدير "سُقِيت سَقْيًا ورعيْتِ رعْيًا" ») ; (b) procédé nommé **مجاورة لفظيّة** (la reprise de « الأقدار » au vers 6, « دون أن يكون ذلك لغوا لا يحتاج إليه في المعنى »).
    - `شذرات` : définition du النسيب par **قدامة بن جعفر** — « هو ما كثرت فيه الأدلّة على التهالك في الصبابة، وتظاهرت فيه الشواهد على إفراط الوجد واللوعة، وما كان فيه من التصابي والرقّة أكثر مما يكون فيه من الخشن والجلادة… فإذا كان النسيب كذلك فهو المُصاب به الغرض. » — référence : « قدامة بن جعفر ، نقد الشعر. ص 139.. »

    **Texte 13 — « يَا طَائِرَ البَانِ »** · auteur **عنترة** · mètre **(من البسيط)** · **8 vers** · référence : « عنترة، الديوان — دار مكتبة الهلال – لبنان،ط.1، 1988 ص–ص،120–121 » · **p.63–64**.
    - **Incipit verbatim** : « يا طائرَ البَانِ1 قدْ هيَّجتَ أحْزَانِي / وزدتَنِي طرَبًا2 يا طائِـرَ البَانِ »
    - `تمهيد` (verbatim intégral) : « درجت كتب تاريخ الأدب على تقديم عنترة من خلال معلقته، فصورته نموذجا للفتى السيّد والبطل المقاتل، أما كتب السير فاتخذت مادة من حياته جعلت سداها مواقفه الغرامية وشدّة تعلقه بابنة عمه عبلة، وإن لم يهلك عزيزا في ساحـة الوغى فقد أماته البين عشقا كما هو الحال في هذه القطعة، لذلك دُعي فارس الحروب والقلوب. »
    - `اعرف` — **4 entrées de الشـرح** (البان، طربا، ناشدتك، انعاني — cette dernière glosée « جواز شعري من باب الضرورة لاستقامة الوزن، وصوابه انعني، والنعي خبر الموت ») ; **الأماكن** : أرض الحجاز (« هي البلاد الواقعة بن الشام ونجد وتهامة » ⚠️ « بن » pour « بين » [sic])، عالج ونعمان. Pas de rubrique الأعلام.
    - `فكّك` : « * اتخذ الشاعر من الطائر مثيرا للأحزان في بداية الغزليّة ثم انتدبه بعد ذلك سفيرا يبثُّ الحبيبة أشواقه. اعتمد نظام الانتقال من وظيفة الإثارة إلى وظيفة السِّفارة في تبيّن مقاطع النصّ. »
    - `حلّل` : 1. « استخلص من النص الملامح العاطفيّة لكلٍّ من الشاعر والطائر. » 2. « ما المعاني الغزلية التي ألحّ عليها الشاعر؟ » 3. « يشكل الحـب والمـوت طرفي المعادلة فـي هذه الغزلية، أيُعزَى ذلك إلى الوفاء أم إلى خيبة الرجاء؟ علّل إجابتك. » 4. « في القصيدة أساليب إنشائية ، استخرجها وحدد دورها في إكساب النص بعدا ترسّليا شفويا. »
    - `قوّم` : « وازن بين هذه الغزلية ومقطع النسيب في قصيدة النّابغة، إلام تخلص؟ »
    - `توسّع` : « – الحقل المعجمي:استخرج من النص الألفاظ المتصلة.بمجال ((الشَّجَنِ)). » ; « – اعقد مُقَارَنَةً بين فحريّة عنترة وغزليّتهِ مستخْلِصًا مَا يَلِي : » (⚠️ « فحريّة » pour « فخريّة » [sic]) — « أ – عنترة الفارس (الأعمال والأحوال) » / « ب – عنترة العاشق (الأعمال والأحوال) ».
    - `إضاءات` : (a) procédé nommé **ردّ الأعجاز على الصدور** (le تركيب ندائيّ « يا طائر البان » ouvre le صدر et clôt le عجز) ; (b) **جناس جزئي** fondé sur le son ن au vers 3 — « وقد وظف الشاعر هذا الصوت لتكثيف معاني الحزن وتعبئة طاقات النصّ الإبلاغية ».
    - `شذرات` : **توفيق بكار. "شعريات عربية" — دار الجنوب للنشر، تونس،ص33** — « عنترة … في هذا القصيد رجلان في واحد: العاشق والشاعر، أي الإنسان والفنَّان ».

  - **ورقة منهجيّة** (p.65) — fiche sur parchemin déroulé, étiquette en coin « ورقة منهجيّة », titre « كيف أقـرأ », sous-titre magenta. Transcription verbatim intégrale.

    ### p.65 — « كيف أقـرأ : غـرض الغزل »

    > **\* حدّ غرض الغزل**
    >
    > الغزل من قولهم غزل الرّجل يغْزُلُ غزْلاً، وتغزّل فلان بفلانة وغازلها أي أحسن الحديث إليها واستمالها. ومن النقّاد من رأى أنّ هذا الغرض لم يستقلّ إلاّ في منتصف القرن الأوّل للهجرة. وسبيله أن يعمد المتغزّل إلى بيان صفات حبيبته فيفصّلها ويجعل من تعلّقه بها سببا لأشواقه ووجده طلبا للوصال وإمعانا في بيان التذلّل والحاجة إليها ، وقد قرن أغلب شعراء الغزل من العذريّين خاصّة بين معنيي الحبّ والموت في إطار معادلة عاطفيّة، غير أنّ هذا الفعل عند شعراء القرن الثاني أصبح دالاًّ على سنّة شعرية وقلّما عبّر عن عاطفة متقرّحة.
    >
    > **× مراكز الاهتمام في غرض الغزل** — deux tableaux jumelés : `الغزل البدوي` (droite) et `الغزل الحضريّ` (gauche), chacun à colonnes « أهمّ المعاني الغزليّة » | « أهمّ الصفات والصّور », lignes regroupées par accolades verticales.

    ⚠️ **ILLISIBLE p.65** — étiquettes verticales des groupes (petit corps, à la verticale). Lecture probable : dans les deux tableaux, groupe 1 ≈ `ما اتّصل بالحبيبة` (côté حضريّ : `ما اتّصل بالمرأة الحبيبة أو القينة`) et groupe 2 ≈ `ما اتّصل بالفتى العاشق`. À confirmer sur l'original.

    **الغزل البدوي**

    | أهمّ المعاني الغزليّة | أهمّ الصفات والصّور                                                                                                |
    | --------------------- | ------------------------------------------------------------------------------------------------------------------ |
    | الجمال                | – تشبيه المرأة بالظبي والشادن والمها وغيرها. / – وصف القوام والوجه والعينين والثغر. / – نفي وجود النظائر والأشباه. |
    | النّسب وطيب المحتد    | – تمجيد الأعراق.                                                                                                   |
    | المنزلة الاجتماعيّة   | – ذكر الشرف والسؤدد والمنعة.                                                                                       |
    | الصفات الأخلاقيّة     | – نفي الفحش ووصف الشمائل. / – الدّلال والإخلاف والصدّ والامتناع.                                                   |
    | اللّوعة والشوق        | – وصف الشاعر ما يجد من عناء البعد وحرقة الفراق.                                                                    |
    | التهالك والصبابة      | – بيان تتالي الأسقام النفسيّة والجسديّة.                                                                           |
    | الوفاء وحفظ العهد     | – مقابلة الصدّ والهجر بالإقبال والوفاء والتضحية.                                                                   |
    | الذّكرى               | – تبيّن صورة الحبيبة في الخيالات الطائفة والرياح الهابّة والبروق اللامعة والحمائم الهاتفة.                         |

    **الغزل الحضريّ**

    | أهمّ المعاني الغزليّة                     | أهمّ الصفات والصّور                                                                                                          |
    | ----------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
    | الجمال                                    | – إجراء استعارات في الرّياحين والورود وعذب المياه مع شعراء القرنين الأوّل والثاني.                                           |
    | حسن الحديث                                | – القدرة على مخاطبة الندمان وإطرابهم بالأدب والغناء. / – حذق القينة صناعتها وتقليبها أحوال السامعين. / – طلاوة لسان الحبيبة. |
    | المنزلة الاجتماعيّة                       | – ذكر الشرف والسؤدد والمنعة.                                                                                                 |
    | تحميل الحبيبة مسؤوليّة هلاك العـاشق وتلفه | – اعتبار العاشق نفسه ضحيّة ألحاظ الحبيبة والأقدار. / – طلب الديّة والقَوَدِ.                                                 |
    | الإلحاح في طلب الوصل                      | – تعليل الشاعر نفسه بقرب انقلاب المنشود موجودا.                                                                              |
    | تعدّد المغامرات العاطفيّة                 | – يلمح هذا المعنى في شعر عمر وبعض غزليّات بشار. / – اعتبار الغزل ضربا من السلوك الحاذق.                                      |

    > **\* وظائف غرض الغزل** — 4 encadrés (droite → gauche) :
    >
    > 1. `الوظيفة التّأسيسيّة` : « بناء نموذج للجمال النّسائي »
    > 2. `الوظيفة الجماليّة` : « بيان الشّاعر قدرته على ركوب الغرض »
    > 3. `الوظيفة النفسيّة` : « استمالة الحبيبة + بيان شقاء العاشق الدنِف.بما يجد من صبابة ولوعة. »
    > 4. `الوظيفة التأثيريّة` : « جعل السامع المخاطب ظهيرا للشّاعر »

  - **Queue des نصوص مختارة, après la dernière ورقة منهجيّة** (p.66–75) — aucune ورقة ne leur est consacrée :

    **Texte 14 — « تَدَاوَيْتُ مِنهَا بهَا »** · auteur **الأعشى** · mètre **(من المتقارب)** · **13 vers** · référence : « ديوان الأعشـى — دار الجيل، لبنان – ط 1 ـ 1992 ص–ص 37–38 » · **p.66–68**.
    - **Incipit verbatim** : « وكأس شَربْتُ عَلَـى لـذَّةٍ / وأخْـرَى تَدَاوَيْتُ منْهَا بهَا »
    - `تمهيد` (verbatim intégral) : « عالج الأعشى أكثر الفنون الشعرية القديمة حتى جعله النقاد في الطبقة الأولى. ولم يشُذَّ عن غيره عند الركوب إلى الأغراض إذ كان يشبِّبُ ويرحلُ، جريا على السنّة والعرف، لكنه فاق معاصريه بنعت الخمرة ووصف مجالس الشراب وتصوير مباهج الحياة التي كان منقطعا إليها. »
    - `اعرف` — **8 entrées de الشـرح** (كميت، قُصّابها، مزهر، أزرى، الصنج، الخندريس، تناخي، الحبرات) ; **الأعلام** : « يزيد وعبد المسيح وقيس: من سادات نجران وكانوا نصارى. » ; **الأماكن** : أثافت، كعبة نجران.
    - `فكّك` : « * تدرّج النصّ من وصف مجلس اللّهو إلى بيان تعلّق المتكلّم بالرحلة في طلب "الإمتاع والمؤانسة" قطّع النّصّ متّخذا هذا التدرّج معيارا. »
    - `حلّل` : 1. « حدّد مكونات مجلس اللّهو مستخلصًا منها سمات رقيق العيش. » 2. « تكاملت اللذّات في الوحدة الأولى من النصّ، فهل ترى لذلك صلة.بمعنى الحياة عند الجاهليّين؟ » 3. « مثّلت الخمرة وسيلة لاختراق حدود المكان بذلك ميثاقا محدثة أساسه طلب المتع ومنادمة الشَّرْب، فهل لك أن تستخلص منزلة الخمرة ووظائفها عند الأعـشى؟ » (⚠️ phrase imprimée telle quelle, ordre des mots surprenant [sic]) 4. « تجلّت في النص بعض معاني الفخر والمدح، استخلصها وبين دورها في رسم ملامح الندامى. »
    - `قوّم` : « * وازن بين صفة الخمرة عند الأعشى ونعتها عند طرفة. »
    - `توسّع` : « – ابحث في كتب التاريخ عن الأنشطة الثقافيّة والتجاريّة التي كان مركزها نجران بأرض اليمن. » ; « – رتّب في جدول تجعل أقسامه على عدد الحواسّ الخمس مثيرات المتع مستأنسا.بما جاء في القصيدة. » — tableau à 5 cases (droite → gauche) :

      | متعة النّظر | متعة الشمّ | متعة الذّوق | متعة السّمع | متعة اللّمس |
      | ----------- | ---------- | ----------- | ----------- | ----------- |
      |             |            |             |             |             |

    - `إضاءات` : (a) fait de langue **واو ربّ** — « وقد أدخل المتكلم على الاسم النكرة واو ربّ، وهو حرف جرّ أفاد التكثير ، ولا يدخلُ إلا على منكَّر ولا يتعلق إلا.بمتأخرٍ. » ; (b) procédé nommé **مؤاخاة معنوية** (l'inversion de l'ordre réel : « جعل الشاعر العصر تاليا للقطف »).
    - `شذرات` : **حسين الواد، "جماليّة الأنا في شعر الأعشى الكبير" — المغرب، المركز الثقافي العربي – 2001.ص 85** — la خمرة comme « باب المعيشة », le système « محوره الأنا والخمرة ».

    **Texte 15 — « مِنْ حِكَمِ الجَاهِلِيِّينَ »** · auteur **زهير بن أبي سلمى** (extrait de sa معلّقة) · mètre **(من الطويل)** · **14 vers** · référence : « من معلقة زهير بن أبي سلمى — شرح المعلقات السبع لأبي عبد الله الحسين الزوزني، دار الكتب العلمية، لبنان، –د.ت – ص ص 69 – 72 » · **p.69–71**.
    - **Incipit verbatim** : « سَئمْتُ تَكَاليفَ الحَيَاةِ ومَنْ يَعِـشْ / ثمَانِينَ حوْلاً– لاَ أَبَا لَكَ– يـسْأَمِ »
    - `تمهيد` (verbatim intégral) : « لم يخل الأدب الجاهلي من أبعاد تأمّليّة، إذ قد يعنُّ للشاعر أن يستصفيَ من التَّجارب التي عاشها طائفة من القواعد والرُّؤَى، فيحكّك اللفظ ويصوّب المعنى حتى تنقاد العبارة فتحيط بالعبرة لتؤول أمثالا سائرة وحِكَمًا يعود إليها الناس ويرتضونها ناموس حياة.وهذا ما فعله زهير في معلّقته التي اصطفينا منها الأبيات الموالية ومطلعها: أَمِنْ أُمِّ أوْفَى دِمْنَةٌ لـمْ تَكَلَّـمِ / بِحَوْمَانَـةِ الـدَّراجِ فالمُتَثَلَّـمِ »
    - `اعرف` — **10 entrées de الشـرح** (خبط، عشواء، يصانع، منسم، يفره، لمنايا [sic, l'entrée du vers est « المنايا »]، الزِّجاج، لهذم، خليقة، سفاه). Pas de rubrique أعلام / أماكن.
    - `فكّك` : « – بنيت القصيدة على كيفيّة تحصيل الإيلاف داخل الإطار القبليّ وأشكال درء النزاع والخلاف خارجه ثم بيان مفهوم الفتوّة الحقّ. قطّع القصيدة مستأنسا بهذه التفريعات. »
    - `حلّل` : 1. « كيف تكشف الحكم التي تضمّنها النص عن نظام القيم وأنماط العلاقات بين الجاهليين؟ » 2. « صَنِّفْ هذه الحِكَم حسب المجالات( السلّم والحرب) ثم حسب الحقول (الطبائع، السلوك، الصفات، المواقف) » 3. « من أهداف النص الاحتجاج لبعض القواعد في سياسة الذات وسياسة الآخر،فما معالم هذه السياسة وما جدواها ؟ » 4. « شاعت في النص تراكيب تلازمية، تبينها واذكر مدى مناسبتها لمعنى الحكمة. »
    - `قوّم` : « سعى الشاعر إلى الخروج من رِبقِ التَّجارب الفرديّة الخاصّة إلى أفق المعايير العامّة، فهل تراه أفلح في ذلك؟ »
    - `توسّع` : « – قطّع البيت التالي تقطيعا عروضيا مستخرجا ما طرأ عليه من تغييرات. » (vers 1) ; « – استأنس بقصيدة زهير بن أبي سلمى لاستخلاص الأوامر والنواهي التي جاء بها، ثمّ بيّن مدى ملاءمتها لمفهوم "المنظومة القيميّة" »
    - `إضاءات` : (a) « "لا أبا لك" تركيب اسمي أفاد الدعاء، وورد معترضا بين طرفي تركيب الشرط. » ; (b) « "كائن ترى من صامت لك معجب" اسم مركب من كاف التشبيه وأيٍّ المنونة ولذلك جاز الوقف عليها بالنون. » ; (c) procédé nommé **الإيجاز** — « وقد سكّ الشاعر كلّ هذه المعاني في عبارة تخفّفت من الزّوائد التركيبيّة، لذلك يعدّ هذا الأسلوب إيجازًا، وهو قسم من أقسام علم المعاني. »
    - `شذرات` : **وهب أحمد روميّة — شعرنا القديم والنّقد الجديد، ص160/161.** — زهير « مصلحا وداعية سلام » ; le vers cité « وأعلمُ علمَ اليومِ والأمس قبلَه / ولكنّني عنْ علمِ مَا في غدٍ عمِ » ; l'usage insistant du **الطباق والمقابلة** chez زهير, et la thèse : « سيطر التشبيه على أدب العصر الجاهليّ، وسيطرت الاستعارة على شعر المحدثين في العصر العبّاسيّ، وسيطر البديع وفنونه على أدب العصور المتأخّرة ».
    - **p.72 — planche pleine page** : tableau de chevaux rouges. Légende verbatim : « لوحة للرسّام الألماني فرانز مارك (Franz Marc) 1880 - 1916 ». Bandeau bleu en bas de page portant un vers calligraphié : « والخيرُ مَا طَلَعَتْ شمْسٌ ومَا غَرُبَتْ / مُطلَّقٌ بِنَوَاصِي الْخَيْلِ مَعْصُوبُ » (⚠️ premier mot lu « والخيرُ », à vérifier sur l'original).

    **Texte 16 — « الخَيْرُ بِنَوَاصِي الخَيْلِ مَعْصُوبُ »** · auteur **امرؤ القيس الكِنْدي** · mètre **(من البسيط)** · **15 vers** · référence : « الديوان، دار الكتب العلمية / ص – ص 46–47 » · **p.73–75**.
    - **Incipit verbatim** : « قدْ أَشهدُ الغَارَةَ الشَعْوَاءَ تَحمِلُنـــي — جرداءُ معْرُوقةُ اللّحْيَيْن سرْحُــوب » ; vers 15 : « والخيرُ مَا طَلَعَتْ شمسٌ ومَا غَرُبَتْ — مُطلَّقٌ بنَواصِـي الخيلِ مَعصُوبُ »
    - `تمهيد` (verbatim intégral) : « اتفق أغلب النقاد القدامى على تقديم امرئ القيس على غيره من الشعراء لقدرته على الأخذ بالوجوه وجعل السمع بصرًا لدقّة الوصف ووضوحِ الصّورةِ وإصابةِ التّشبيه ، وإنّما حمل لواء الشّعر لأنّه ز أوّل من وقف بالديار وعَرَصاتها، واغتدى والطير في وُكنَاتِها، ووصف الخيل بصفاتها.» (⚠️ « لأنّه ز أوّل » [sic] ; la citation ne s'ouvre pas).
    - `اعرف` — **17 entrées de الشـرح** (معروقة اللحيين، سرحوب، غرب، زوراء، تجبيب، ضرم، جذم، زيَم، مقبوب، ضارحة، مَلْحُوب، مضطمر، غربيب، صقعاء، شناخيب، الدَفُّ، مُطلَّقٌ) — la glose de غربيب cite le Coran ﴿وَمِنَ الجِبَالِ جُدَدٌ بِيضٌ وَحُمْرٌ مُخْتَلِفٌ ألوانُها وغرَابِيبُ سُودٌ﴾ « سورة فاطر، الآية 27 » ; celle de مُطلَّقٌ signale des variantes de رواية : « وفي رواية النحّاس "مُطلّبٌ"، وفي نسخة الطوسي "معْقوده" » ; celle de صقعاء : « وفي رواية النحاس سفعاء وهي العقاب » ; ⚠️ glose de غرب : « الغرب بفتح الميم وتسكين الرّاء » [sic — le mot n'a pas de ميم]. **الأعلام** : امرؤ القيس الكِنْدي (« حندج بن حجر بن الحارث … ولقبه الملك الضلِيل وذو القروح … وتذهب طائفة من الدارسين إلى أنّه أوّل من ابتدع الوقفة الطللِيّة وشبّب ورحل في شعره . توفّي على أشهر الروايات سنة 565م »).
    - `فكّك` : « تدرّج الوصف من اللوحة إلى المشهد. قطّع القصيدة معتمدا هذا التمشي معيارا. »
    - `حلّل` : 1. « استخلص أوصاف الفرس مبينا مدى وفائها لصورة المطيّة في الشعر الجاهليّ؟ » 2. « لم يكتف الشاعر بتقديم صورة لفرسه بل عقب على ذلك بمشهد صيد، فما الغاية من ذلك؟ علّل إجابتك. » 3. « قام الوصف على التداعي والانتقال من عالم البهائم الأليفة إلى عالم السباع الضارية، فهل ترى في ذلك بعدا رمزيّا؟ كيف ذلك؟ » 4. « ما وظائف الصفات الدالة على الأحوال والأفعال المتصلة بالأعمال؟ » 5. « استخرج من القصيدة الظواهر الإيقاعيّة متبيّنا دورها في جعل الصورة نامية. »
    - `قوّم` : « أوجد الشاعر بين حركة راحلته في المكان ومصارعة الذئب عوامل الافناء صلةً، فإلى أيّ مدى يصحّ القول إنّ الرحلة والصّراع عاملاَ بقاء عند الجاهليّ ؟ » (⚠️ « الافناء », « عاملاَ » [sic]).
    - `توسّع` : « * ابحث في ديوان امرىء القيس عن أوصاف للحيوان وحشيّه وأليفِهِ. » ; « –عيّن صنف التشبيه في البيت التالي : كأنَّهَا حين فاضَ المَاءُ واحْتَفَلَتْ — صَقْعَاءُ لاحَ لَهَا بالقَفْرَةِ الذِّيــبُ »
    - `إضاءات` : (a) citation du **الثّعالبيّ**, « فقه اللغة », donnant « ضروبا من عدو الفرس منها التَّقريبُ والخبب والإحضار والخِنَاف والارتِجَال والعَنَق والهمْلَجة » ; (b) figure nommée **كناية عن موصوف** (« غيّب امرؤ القيس اسم الموصوف وأشار إليه بلازمة من لوازمه … «جرداء معروقة اللحيين» ») ; (c) un **tableau de تقطيع** portant sur le vers 4 (4 colonnes : segment / schéma / تفعيلة / grammaire) :

      | segment (de droite à gauche) | schéma      | تفعيلة       | grammaire |
      | ---------------------------- | ----------- | ------------ | --------- |
      | خِنَافُها ضرمٌ               | – 0 – 0 0 – | متفعلن فعلن  | مبتدأ خبر |
      | وجرْيُها جَذِمٌ              | – 0 – 0 0 – | متفعلن فعلن  | مبتدأ خبر |
      | ولَحْمُها زِيَمٌ             | – 0 – 0 0 – | متفعلن فعلن  | مبتدأ خبر |
      | والبَطنُ مَقْبُوبُ           | – 0 – – –   | مستفعلن فعلن | مبتدأ خبر |

      ⚠️ **ILLISIBLE partiel p.75** — les schémas métriques (suites de « – » et de « 0 ») sont lus au mieux ; l'ordre exact des symboles n'est pas garanti. Conclusion fléchée sous le tableau, procédé nommé **التسميط** : « وزّع الشاعر أجزاء البيت معتمدا الموازنة وحسن التقسيم، فقد حافظ على النظام النحوي ذاته (مبتدأ،خبر) وعضد ذلك بالتقفية الداخليّة، وجعل الألفاظ على أوزان صرفيّة منتخبة، ويُعدّ ذلك في عرف النقد تسميطًا. »

    - `شذرات` : « قال العلماء بالشعر: إنّ امرأ القيس لم يتقدّم الشعراء لأنه قال ما لم يقولوا، ولكنه سبق إلى أشياء فاستحسنها الشعراء، فاتبعوه فيها؛ لأنه قيل: أول من لطف المعاني، ومن أول من استوقف على الطلــول، ووصف النساء بالظباء والمها والبيض، وشبه الخيل بالعقبان والعصيّ، وفرق بين النسيب وما سواه من القصيدة، وقرب مآخذ الكلام، فقيّد الأوابد، وأجاد الاستعارة والتشبيه » — référence : « ابن رشيق. العمدة / ج1،ص.202 ».

- **Concepts, vocabulaire officiel, exemples types et bornes de scope** : voir les **blocs transversaux**
  du chapitre **C1**, relevés sur l'ensemble du محور الأوّل — ils valent aussi pour ce chapitre.

## C6 Chapitre 6 — التجديد في الشّعر العربيّ في القرن الثاني للهجرة (`06-tajdid-shir-qarn-thani`, tome 1, p.85–173, transcrit à profondeur de génération)

Deuxième محور du tome 1 : **89 pages imprimées**, garde p.85, fihris p.86–87, deux textes liminaires (p.90–96), **quinze نصوص مختارة** en trois groupes (بنية القصيدة · من المظاهر الفنيّة · مواقف من الحياة والموت, p.99–156), **trois ورقات منهجيّة** (الصورة الشعريّة p.119, كيف أدرس الإيقاع p.141, غرض الهجاء p.150), trois textes complémentaires (p.158–170) et la ثبت بيبليوغرافي (p.172–173). Trois poètes seulement dans les textes choisis : **بشّار بن برد** (5 textes), **أبو نواس** (6), **أبو العتاهية** (4). Les chiffres en indice dans les vers (₁, ₂…) sont les appels de note du manuel ; ils renvoient au bloc الشرح.

- **فهرس المحور (p.86–87)**, avec les مراكز الاهتمام annoncés :

| | العنوان | الشّاعر / الكاتب | البحر | ص | مراكز الاهتمام (نصّ الفهرس) |
|---|---|---|---|---|---|
| ت1 | الشعر وسمات المجتمع الجديد | أحلام الزّعيم | — | 90–93 | المجتمع الجديد والحياة الفكريّة في القرن الثّاني ؛ التحوّل في موضوعات القصيدة وغاياتها |
| ت2 | القدماء والمحدثون | ابن رشيق القيروانيّ | — | 95–96 | القديم والمحدث، شروط تقدّمهما ؛ صلاح الشّعر |
| 1 | سلام اللّه ذي العرش | بشّار بن برد | مجزوء الهزج | 101–103 | الرّسالة الشعريّة: أطرافها، بنيتها، لغتها، إيقاعها، مقاصدها |
| 2 | لا تبكينّ على رسم ولا طلل | أبو نواس | البسيط | 105–107 | الثورة على القديم وقيمه |
| 3 | بنا شوق إليك | بشّار بن برد | الطويل | 108–110 | المقدّمة الحكميّة: معانيها ووظائفها ؛ صورة المرأة ؛ أنماط الكتابة |
| 4 | الأرجوزة ذات الأمثال | أبو العتاهية | الرّجز | 112–114 | بنية الأرجوزة + لغتها وإيقاعها + صورة الشيب والشّباب |
| 5 | الخمر والطبيعة | أبو نواس | البسيط | 116–118 | صلة الخمر بالطّبيعة ؛ عناصر القصّ في المغامرة الخمريّة + الأوزان الدّاخليّة وأثرها في الإيقاع |
| 6 | المغتسلة | أبو نواس | الوافر | 121–123 | وظائف الوصف ؛ اللّغة والإيقاع ؛ الجسد والطبيعة |
| 7 | دعاني من هويت فلم أجبْه | بشّار بن برد | الوافر | 125–127 | أطراف الخطاب ؛ أوصاف المرسل ومحتوى الرسالة ؛ الإيقاع الداخلي |
| 8 | أيّها الباني لهدم اللّيالي | أبو العتاهية | المديد | 129–131 | الحياة والموت ؛ الإيقاع الدّاخلي ؛ بنية الزّمن ؛ استراتيجيّة الحجاج |
| 9 | يا خاطب القهوة الصّهباء | أبو نواس | البسيط | 132–134 | تقابل الصّور ودلالاته ؛ الحوار ووظائفه ؛ الإيقاع ؛ مظاهر التّجديد |
| 10 | لأشربنّ بكأس الموت | أبو العتاهية | البسيط | 135–137 | أثر الحكمة في بناء النّصّ ؛ إيقاع التّراكيب والصّور ؛ مأساة النّفس البشريّة |
| 11 | وذات دلّ | بشّار بن برد | البسيط | 138–140 | دور الأحوال والأعمال والأقوال في بناء النّص ؛ محاورة القديم ؛ إيقاع القصيدة والغناء |
| 12 | المنايا تجوس كلّ البلاد | أبو العتاهية | الخفيف | 143–145 | من مظاهر الإيقاع : المراوحة والتّكرار ؛ اللغة ومنطق الحجاج ؛ صور الموت ودلالاتها |
| 13 | هذا العيش لا خيم البوادي | أبو نواس | الوافر | 147–149 | من وظائف الإنشاء ؛ المقابلة بين عالمين ونمطي عيش ؛ دور الإيقاع في تصوير الحال ؛ المذهب في الحياة |
| 14 | فابكي على قبري | بشّار بن برد | الكامل | 151–153 | الذّكرى ومقاصدها ؛ معجم الموت ؛ بنية الاسترجاع والاستباق ودلالاتها ؛ معاني الحياة والموت |
| 15 | دع عنك لومي | أبو نواس | البسيط | 154–156 | المقابلة ووظائفها ؛ الصّور النّامية ؛ الإيقاع : أشكاله ومقاصده |
| ك1 | لغة القصيدة وبناؤها الفنّي في القرن الثّاني الهجري | أحلام الزّعيم | — | 158–161 | لغة القصيدة في القرن الثّاني الهجريّ ؛ موسيقى الشّعر + الصورة الفنيّة |
| ك2 | الصّنعة الشّعريّة | محمّد مصطفى هدارة | — | 162–166 | في مفهوم الصّنعة الشّعريّة ؛ نماذج منها عند بشّار وأبي نواس وأبي العتاهيّة ؛ الصّنعة وحدود التّجديد |
| ك3 | موقف النّقّاد القدامى من شعر الحكمة والزّهد | محمّد عبد السّلام | — | 167–170 | دوافع ظهور الزّهديّة ؛ منزلتها في الشّعر العربيّ وموقف النّقاد القدامى منها ؛ الفرق بين الحكمة والمثل والزّهديّة ؛ منزلة أبي العتاهية بين شعراء الزّهد |

Le fihris range les textes 1–5 sous « بنية القصيدة », 6–11 sous « المظاهر الفنيّة (اللّغة، الصّورة، الإيقاع) », 12–15 sous « مواقف من الحياة والموت ».

- **Montage (fidèle au manuel)** :

### نصوص تمهيديّة (p.88–96)

**نصّ تمهيديّ 1 — « الشّعر وسمات المجتمع الجديد »** · **أحلام الزّعيم** · « التطوّر الفنّي في شكل القصيدة وموضوعاتها في القرن الثاني الهجريّ », جامعة الإسكندريّة 1977, ص 84–97 · **p.90–93** (prose critique, trois sections numérotées).

- **1. من دواعي التّجديد (p.90)**
  - La قصيدة أمويّة n'a pu « فكّ الطّوق عن أطر القصيدة القديمة وبنائها الفنّي » : force du courant du تقليد, encouragé par « الخلفاء والأمراء والقوّاد الذين أقاموها دولة عربيّة ».
  - « الوثبة » se réalise à l'époque abbasside, « بفضل العوامل الحضاريّة الجديدة » apportées par « الأمم الأجنبيّة من فارسيّة ورومانيّة », dans tous les domaines : اجتماعيّة، سياسيّة، فكريّة، عقائديّة.
  - Rôle des **الموالي** : les « التيّارات العقليّة الجديدة » ont pu « أن تكسر الطّوق عن الأرستقراطيّة البدويّة », aidées par le « مخاض سياسيّ واجتماعيّ وفكريّ » ; les éléments étrangers, fondus dans « بوتقة الحياة الإسلاميّة والأدبيّة », ont nourri l'esprit arabe « بروافد خصبة ».
  - **Les trois phénomènes annonciateurs du تجديد**, d'après محمّد عبد الستّار الجواري (« الشّعر في بغداد حتّى نهاية القرن الثّالث الهجريّ », ص 67) :
    > - مشاركة غير العرب في الشّعر وظهور شعراء منهم فرضوا أنفسهم على الحياة الأدبيّة وبلغوا  
    > فيها مبلغا لفت إليهم أنظار النّقّاد ومؤرّخي الأدب.  
    > - تأثّر الشّعر بالحياة العقليّة واستخدامه طريقة الحجاج والمناقشة والاستدلال.  
    > - مسايرة الشّعر للحياة الحضريّة التي شاع فيها اللّهو والشّراب والغناء، واتّخاذه إيّاها موضوعا  
    > له يستأهل أن يتفرّغ له الشّعراء ويصرفوا إليه اهتمامهم..»  
  - Rôle « البارز الخطير » de la **الشّعوبيّة** dans l'essor de la poésie et la diffusion de ses أغراض nouveaux ; elle a « حدّدت مستقبل العراق المادّي، مركز الحركة الشّعريّة ».
  - Les prémices, fin des Omeyyades / début du IIᵉ siècle : un mouvement « يحمل لواءها **الوليد بن يزيد** ». Note 1 p.91 : il a lié الشّعر et الغناء, fait du poème un outil pour dire sa vie privée, suivi les Hijaziens dans « الأوزان القصار », décrit le vin d'une façon « لم يُسبقْ إليه في العصر الإسلاميّ ».
- **2. أثر التّحوّلات السّياسيّة والاقتصاديّة والاجتماعيّة والثّقافيّة (p.91–92)**
  - Thèse : les gens vivaient « في ظلّ ثورة حقيقيّة », triple :

| الثّورة | أثرها (نصّ الكتاب) |
|---|---|
| سياسيّة | « انتقال مركز القوى من الشّام إلى العراق الذي آل إليه احتضان الأدب والحركة الشعريّة » |
| اقتصاديّة | « تحوّلات هامّة على الصّعيد الاجتماعيّ، وكانت سببا في قلب القيم وتغيّر المفاهيم » |
| ثقافيّة | « أتيح من خلالها للوافد الثّقافي الأجنبيّ التغلغل في الأوساط العامّة والخاصّة » ⇐ « نشوء اتّجاهات جديدة في الشّعر » |

  - Vindicte abbasside contre les Omeyyades **et** contre les العلويّين qui les avaient soutenus ; montée des الفرس « أعوان بني العبّاس » dans l'appareil d'État ; la شعوبيّة devient « حركة واتّجاها لكثير من الشّعراء وعلى الأخصّ الشّعراء المَوَالِي », ce qui a contribué à la diffusion du courant de « الزندقة والمجون والإباحيّة ».
  - Conséquence littéraire : les poètes s'accordent une liberté allant « إلى حدّ التمرّد » contre « تعاليم الدّين وقيم المجتمع » mais aussi contre « تعاليم القصيدة ومنهجها الذي تعب في خطّه الأوّلون ».
  - La قصيدة a su « أن تواكب الحياة » et « أن تستوعب الأفكار الجديدة » : les **المعتزلة** et leurs مناظرات, exemple de l'influence de la culture persane et de la philosophie grecque. **بشّار** fréquentait leurs assemblées ; **أبو نواس** avait « صحبة مع أقطاب المعتزلة ». Les califes ont stimulé la **الترجمة** : الفلك والتّنجيم (الفرس), « تراث روحيّ وفكريّ » (اليونان).
  - L'Irak poétique du début du siècle, « صورة ذات وجهين » : « وجه تبنّى القديم ودار في فلكه؛ ووجه مهّد أرضيّة النّقلة التي تحقّقت على يد بشّار وأبي نواس », à partir du noyau semé par جميل، عمر، الوليد بن يزيد والسيّد الحِمْيَرِيّ.
- **3. من مظاهر تخطّي الحدود المألوفة (p.92–93)**
  - Critère du nouveau : « الإبداع والتّجاوز », avec أدونيس (مقدّمة للشعر العربي, ص 100) : « أي في طاقة الخروج على الماضي من جهة وطاقة احتضان المستقبل من جهة ثانية ». Sommet du mouvement chez أبي تمّام ; débuts sérieux chez أبي نواس، مسلم، بشّار, et avant eux الوليد بن يزيد.
  - Premier signe : « بروز النّزعة الذاتيّة ، وانهيار القبيلة نظاما », qui libère « الأصوات الفرديّة ». D'où une poésie du الشكّ, du المجون, du « القلق والزّهد ». Fusion avec le monde allant jusqu'à « درجة الصّوفيّة عند أبي نواس » dans la description du vin.
  - « أوّل صيحة تمرّد » contre « السلفيّة الشّعريّة ونمطيّتها » : **أبو نواس**, « وقفة جديدة، وقيم جديدة، وأخلاق جديدة ».
  - La poésie sort de la « موضوعيّة » qui éloignait le poète de lui-même (الجواري, ص 199 : leurs vers montrent « مشاعرهم الذّاتيّة » et « خوالج نفوسهم وعواطفهم »).
  - Pour les sujets : éloignement de « الدائرة الرّسميّة » (parti, tribu) vers « دائرتها الخاصّة » ; franchise allant jusqu'à l'إباحيّة : le غزل de بشّار, celui de أبي نواس (« الغلمانيّات »).
- **مراكز الاهتمام (p.93)** : الشكل الجديد للمجتمع · الحياة الفكريّة في القرن الثّاني · التحوّل في موضوعات القصيدة وغاياتها.

**نصّ تمهيديّ 2 — « القدماءُ والمُحْدَثون »** · **ابن رشيق القيروانيّ** · « العمدة في محاسن الشّعر وآدابه ونقده », تحقيق محمّد محي الدّين عبد الحميد, دار الجيل بيروت, ط.5, 1981, ج 1, ص 90–93 · **p.95–96**.

- **Relativité de l'ancien** : « كلّ قديم من الشّعر فهو مُحدَث في زمانه بالإضافة إلى ما كان قبله ».
- **ابن قتيبة** : « لم يقصر اللّه الشّعر والعلم والبلاغة على زمن دون زمن، ولا خصّ قوما دون قوم، بل جعل اللّه ذلك مشتركا مقسوما بين عباده في كلّ دهر، وجعل كلّ قديم حديثا في عصره. » Appuyé par une parole de عليّ : « لولا أنّ الكلام يعاد لنفد » ⇒ « فليس أحدنا أحقّ بالكلام من أحد، وإنّما السّبق والشّرف معا في المعنى على شرائط ».
- **عنترة**, « هل غادر الشّعراء من متردّم » : il se comptait lui-même comme محدث, et a pourtant apporté « ما لم يسبقه إليه متقدّم، ولا نازعه إيّاه متأخّر ».
- **Le مثل du bâtiment** (à citer mot à mot) :
  > وإنّما مثل القدماء والمحدثين كمثل رجلين: ابتدأ هذا بناء، فأحكمه وأتقنه، ثمّ أتى الآخر فنقشه وزيّنه،  
  > فالكُلفة ظاهرة على هذا وإن حسن، والقدرة ظاهرة على ذلك وإنْ خشُنَ.  
- **ابن وكيع** sur les poèmes des **المولّدين** : on les rapporte « لعذوبة ألفاظها، ورقّتها، وحلاوة معانيها، وقرب مأخذها » ; s'ils avaient imité les anciens (الغريب، وصف المهامه والقفار، ذكر الوحوش والحشرات) « ما رويت », « لأنّ المتقدّمين أولى بهذه المعاني ». Leur auteur est comme « صاحب الصّوت المطرب » qui attire la foule même s'il ignore la théorie ; « قائل الشّعر الحوشيّ » est comme le chanteur savant « غير المطرب الصّوت », bon à enseigner aux قينات.
- Ibn Rachîq rattache l'origine de cette idée à **أبي نواس** (4 vers ; v.1 « الطُّلولُ » et v.3 « أَفْدُو » sont imprimés ainsi [sic]) :
  > صِفَةُ الطُّلولُ بلاغةُ الفَدْمِ — فَاجْعَلْ صِفَاتِكَ لابنَةِ الكَرْمِ  
  > لاَ تُخْدَعَنَّ عَنِ الَّتِي جُعِلَتْ — سُقْمَ الصَّحِيحِ وَصِحَّةَ السُّقْمِ  
  > تَصِفُ الطُّلُولَ عَلَى السَّمَاعِ بِهَا — أَفْدُو الْعِيَانِ كَأَنْتَ فِي الْحُكْمِ ؟  
  > وَإِذَا وَصَفْتَ الشَّيْءَ مُتَّبِعًا — لَمْ تَخْلُ مِنْ غَلَطٍ وَمِنْ وَهْمِ  
- **عبد الكريم بن إبراهيم** : « قد تختلف المقامات والأزمنة والبلاد فيحسن في وقت ما لا يحسن في آخر » ; les bons poètes servent à chaque époque ce qu'elle apprécie, « بعد أن لا تخرج من حسن الاستواء، وحدّ الاعتدال، وجودة الصّنعة » ; ex. : أهل البصرة emploient des mots persans. Son choix, **صلاح الشّعر** :
  > والذي أختاره أنا التجويد والتّحسين الذي يختاره علماء النّاس بالشّعر، ويبقى غابره على الدّهر،  
  > ويبعد عن الوحشيّ المستكره، ويرتفع عن المولّد المنتحل، ويتضمّن المثل السّائر، والتّشبيه المصيب،  
  > والاستعارة الحسنة.»  
- **شروط التقدّم** : امرؤ القيس، النّابغة، الأعشى ne devancent les autres que « بحلاوة الكلام وطلاوته، مع البعد من السّخف والرّكاكة » ; chez eux l'étrangeté est naturelle (« طبع من طباعهم »). Le مولَّد محدَث réussi a « الفضل البيّن بحسن الاتّباع، ومعرفة الصّواب، مع أنّه أرقّ حوْكا، وأحسن ديباجة ».
- **مراكز الاهتمام (p.96)** : القديم والمحدث · الشعر والمعاني · مثل القدماء والمحدثين · صلاح الشّعر · شروط تقدّم القديم والمحدث.

*Pages d'images* : p.89, carte de الدّولة العباسيّة (حسين مؤنس, 1987) ; p.94, miniature de الواسطي ; p.97, « تصوّر لمدينة بغداد كما اختطّها الخليفة المنصور سنة 267 هـ » [sic, date imprimée] ; p.98, garde « نصوص مختارة ».

### نصوص مختارة — 1 — بنية القصيدة (p.99–118)

p.100, portrait de **بشّار بن برد** (« 965 هـ – 166 هـ ؟ » [sic] ; la notice p.101 donne ستّ وتسعين – ستّ وستّين ومائة), avec trois vers :

> عَمِيتُ جَنينًا والذّكاءُ مِن العَمَى — فَجِئتُ عَجِيبَ الظنِّ للعِلْمِ مَعْقلاَ  
> وغاض ضِياءُ العَيْنِ للقلبِ فاغْتدَى — بِقَلْبٍ إذَا ما ضَيَّعَ النَّاسُ حَصَّلاَ  
> وشعرٍ كَنَوْرِ الرّوضِ لاءَمتُ بيْنَه — بِقوْلٍ إِذَا مَا أَحْزَن الشِّعرُ أَسْهَلا  

**Texte 1 — « سَلاَمُ اللّهِ ذِي العرشِ »** · auteur **بشّار بن برد** · mètre **(من مجزوء الهزج)** · **8 vers** · référence : « الديوان، الجزء 1 ص 233، تحقيق الشيخ محمّد الطاهر بن عاشور، الشركة التونسيّة للتوزيع تونس والشركة الوطنيّة للنشر والتوزيع الجزائر، أفريل 1976 » · **p.101–103**.

- `تمهيد` (محمّد الطّاهر بن عاشور, مقدّمة ديوان بشّار, ص 54) : « وقد سرى من ابتكار بشّار المعاني إلى أن ابتكر الأساليب، فنظم الشّعر على طريقة لم تكن معروفة، وهي **طريقة المراسلة**... »
- Poème (les vers 3, 4, 6 et 7 sont imprimés d'un seul tenant, sans blanc de césure) :

> 1 - مِن المشْهُورِ بالحُبِّ — إِلَى قَاسِيَةِ القَلْبِ  
> 2 - سَلامُ اللّهِ ذي العَرْشِ — عَلَى وجهك يا حِبّي  
> 3 - فأمّا بعدُ يَا قُرّةَ عيْنِي ومُنَى قَلْبِي  
> 4 - ويَا نَفْسِي التِّي تسْكُنُ بيْنَ الجَنْبِ والجَنْبِ  
> 5 - لقدْ أنكَرْتُ يا عَبْدَ — جفاءً منْكِ في الكُتْبِ  
> 6 - أعَنْ ذَنْبٍ ولا واللّهِ، مَا أحْدَثْتُ مِنْ ذَنْبِ  
> 7 - وَلاَ واللّه مَا فِي الشَّرْقِ مِنْ أُنْثَى ولاَ الغَرْبِ  
> 8 - سِواكِ اليوْمَ أهْواهَا — عَلَى جِدٍّ ولاَ لعْبِ  

- `اعرف`, الأعلام — **بشّار** : né à البصرة « على الأرجح سنة ستّ وتسعين », mort en 166 ; son aïeul يرجوخ, de طُخارُستان, fut capturé par المهلّب بن أبي صفرة ; père رقيق, affranchi par une femme de بني عُقيْل ⇒ compté parmi leurs موالي. Né aveugle ; très tôt dans les cercles de science et de poésie ; « نشأته في بني عقيل » lui a donné « السليقة العربيّة ». Il « ملأ البصرة هجاء (وهو أوّل غرض نظم فيه بشّار)، وغزلا ومدحا ». Vécut autant sous les Omeyyades que sous les Abbassides ⇒ « **مخضرم الدّولتين** ». « لي اثنا عشر ألف قصيدة » (الأغاني) ; 6628 vers dans l'édition Ibn Achour. الجاحظ : « كان شاعرا خطيبا صاحب منثور، وسجع، ورسائل ».
- `فكّك` : « قامت هذه الرّسالة الشّعريّة على مقطعين، بيّنهما وحدّد مكوّنات كلّ منهما. »
- `حلّل` :
  > 1 - حدّد طرفيْ الترسّل في هذه المقطوعة، واستخلص سمات كلّ طرف.  
  > 2- في هذه الرسالة تحوّل من نداء الحبيبة بأوصافها إلى إخبار عن أحوال الشّاعر، تبيّن ذلك مبرزا وظيفته.  
  > 3 - تضافرت في المقطوعة عدّة أساليب لغويّة، أسهمت في تكثيف طاقة الإيقاع، استخرج ذلك موضّحا  
  > قيمتها الإيقاعيّة.  
  > 4 - قامت العلاقة في المقطوعة على انفصال موجود، واتّصال منشود. وضّح أثر ذلك في الخطاب، وفي  
  > المتحابّين.  
- `قوّم` :
  > جاءت هذه الرسالة مختزلة وفي لغة سهلة وقد ناسب البحر فيها الموضوع، فما هي المقاصد التي سعى إليها  
  > الشّاعر من وراء ذلك؟ علّل إجابتك بما قرأت من شعر بشّار.  
- `توسّع` :
  > * اُكتب ردّا على لسان عبدة ( شعرا أو نثرا) تجيب فيه عن أهمّ ما ورد في رسالة بشّار، وتفسّر له لماذا كان  
  > ذلك «الجفاء في الكتب» ؟  
  > * ابحث فيما طالعت أو قرأت عن رسالة شعريّة في غرض الغزل، وقارن بينها وبين رسالة بشّار بن برد.  
- `إضاءات` — **النّفي والزّمان** (p.102–103). Schéma, de droite à gauche sur l'axe :

| الانقضاء | الحال | عدم الانقضاء |
|---|---|---|
| لم ، لمّا | ما .. | لا ، لن |

  > لم، ما، لن، لا...: عناصر تدلّ في ذاتها على الزمان، وذلك ما يوضّحه الرسم المذكور أعلاه، ف ''لم'' عنصر  
  > اتّجاهه الماضي، وإذا دخل على الفعل المضارع حوّله إلى الزمان الماضي البعيد، و''ما''، عنصر دلالته الماضي  
  > واتّجاهه الحاضر...  
  > ما أحدثتُ من ذنب : ''أحدثت'' فعل في صيغة الماضي، دخلت عليه ''ما'' النافية فدلّت على الانقضاء  
  > [نفي وقوع الحدث في الزمان الماضي.]  
  > لم أحدثْ من ذنب : ''أحدث'' فعل في صيغة المضارع دخلت عليه ''لم'' فتحوّل من الحال إلى الانقضاء  
  > [نفي وقوع الفعل المضارع في الزمان الماضي]  
  > لن أحدثَ من ذنب : ''أحدث'' فعل في صيغة المضارع، دخلت عليه ''لن'' فتحوّل من الحال إلى الاستقبال  
  > [نفي وقوع الفعل في الزمان المستقبل]  
- `شذرات` : (a) الزّجّاجي, الأمالي : vers de بشّار « في هجاء ديسم » (« أديْسمُ يا ابنَ الذِّئْبِ مِنْ نَسْلِ زَارِعِ — أَتَرْوِي هِجَائِي سَادِرَا غيرَ مُقْصِر ») et le commentaire admiratif de أبي زيد : الدَّيْسَم = ولد الذئب من الكلبة ; أولاد زارع = الكلاب ; العِسْبار = ولد الضبع من الذئب ; السِّمع = ولد الذئب من الضّبع. (b) l'anecdote de l'âne mort de بشّار, poème de 6 vers (مجزوء الرّمل) et le mot inventé « الشّيْفران » : « ما يُدريني؟ هذا من غريب الحِمارِ » (نوادر الشعراء, دار الفكر اللبنانيّ). (c) calligraphie de نجا المهداوي sur le v.1.

p.104, portrait de **أبي نواس** (« 145 هـ ؟ – 199 هـ ؟ »).

**Texte 2 — « لا تبْكِيَنَّ على رسْم ولا طَلَل »** · auteur **أبو نواس** · mètre **(من البسيط)** · **13 vers** · référence : « ديوان أبي نواس: خمريّات أبي نواس ص 394–397، قدّم له وشرحه الدكتور عليّ نجيب عطويّ، دار ومكتبة الهلال بيروت، الطبعة الأولى 1986 » · **p.105–107**.

- `تمهيد` (طه حسين, حديث الأربعاء, ج 2) :
  > «كان أبو نوّاس يريد أن يتّخذ الشّعر لسانا للحياة الحاضرة، وأن يلائم بين الشّعر وبين ذوق الشّعراء، والّذين  
  > يسمعون للشّعراء، كان يريد أن يعدل عن أساليب القدماء في وصف الأطلال، والبكاء عليها، وفي التغنّي بالإبل  
  > والشّاء، إلى وصف الحياة الّتي يحياها الشّعراء، والمستمعون لهم».  
- Poème :

> 1- عُجْ للوُقوفِ عَلَى رَاحٍ₁، وَريْحَانِ — فَمَا الوُقُوفُ علَى الأَطلاَلِ مِنْ شَانِي  
> 2- لاَ تبكينَّ عَلَى رسْمٍ ولا طَلَلٍ — واقْصِدْ عُقارًا، كعَيْنِ الدِّيكِ₂، ندْمَانِي  
> 3- سُلافُ₃ دَنٍّ إذَا مَا المَاءُ خَالَطَهَا، — فَاحَتْ كَمَا فَاحَ تُفَّاحٌ بِلُبْنانِ  
> 4- كَالمِسْكِ إنْ بُزِلَتْ₄،والسَّبْكِ إنْ سُكِبَت — تَحْكِي، إذا مُزِجَتْ، إكْلِيلَ مَرْجَانِ  
> 5- صَهْباءُ صَافِيةٌ، عَذْرَاءُ نَاصِعَةٌ — للسُّقْمِ دَافِعَةٌ، مِنْ كَرْمِ دِهْقَانِ₅  
> 6- لَمْ تدْنُ منها يدٌ، مُذْ يومِ قَطْفَتِهَا — ولمْ تُعذَّب بتَدخِينٍ ونِيرَانِ  
> 7- سَلْسَالةُ₆ الطَّعْمِ، إسْفَنْط₇، مُعَتَّقَةٌ — بِشرْبِهَا قَيِّمُ الحَانُوتِ أوْصَانِي  
> 8- مَسْحُولَةٌ₈، مُزّةٌ، كَالمِسْكِ، قرْقَفَةٌ₉ — تُطَيِّرُ الهمَّ منْ حَيزُومِ حرَّانِ  
> 9- هِي العَرُوسُ، إذَا دَارَيْتَ مزْجَتَها — وإنْ عنُفْت عليْها أخْتُ شَيْطَانِ  
> 10- فَلأْلأَتْ فِي حَوافِي الكَأْسِ مِن يَدِهِ — مِثْل اليَوَاقِيتِ مِنْ مَثْنَى وَوحْدَانِ  
> 11- تَنْزُو₁₀ جَنَادِبُهَا، فِي وَجْهِ شَارِبِهَا — مثلَ الدُّبَى هَاجَهُ قَشٌّ بقيعانِ  
> 12- حتَّى إِذَا اصْطَفَّت الأَقْدَاحُ، وانْتَطَحَتْ — بَعْضُ القَوَارِيرِ مِنْ أَعْيَانِ كِيوَانِ₁₂  
> 13- خِلْنَا الظَّلِيمَ بَعِيرًا، عِنْدَ نَهْضَتِنا — والتَلَّ مُنْبَطِحًا فِي قَدِّ ثَهْلاَنِ  

- `اعرف`, الأعلام — **أبو نواس** : الحسن بن هانئ الحَكَميّ ; origine discutée (arabe du Yémen, بني سعد العشيرة, ou مولى فارسيّ de الجرّاح بن عبد اللّه الحَكَميّ) ; né entre 130 et 145 هـ, mort en 195 ou « بعد المائتين بقليل ». Orphelin de père à six ans, élevé à البصرة ; employé chez un عطّار, il fréquente quand même la mosquée ; élève de أبي زيد اللّغويّ et de خَلَف الأحمر, puis compagnon de والبة بن الحُباب à الكوفة ; فقه، تفسير، حديث، علم الكلام ; cultures persane, indienne et grecque. À بغداد, proche de هارون الرّشيد, puis الأمين et المأمون. « وأجود ما يكون أبو نواس في تغنّيه بالخمر » ; en fin de vie il « نقل فنّه إلى الزّهد ».
- `اعرف`, الشرح : 1 الرّاح, الخمر · 2 عين الدّيك, comparaison « بجامع الصّفاء » · 3 سلاف, « ما سال وتحلّب قبل العصر، وهو أفضل الخمر » · 4 بُزِلتْ, percer le دنّ (« وعاء ضخم يحفظ فيه الخمر ») · 5 دهقان (فارسيّة), رئيس الإقليم الفلاحيّ · 6 سلْسالة, العذبة الطّعم · 7 إسْفنْط, « أجود الخمر » (« لأنّ الدنان تسفطها أي تتشرّب شوائبها ») · 8 مسْحولة, نقّيت من القذى · 9 قرقفة, « الخمر يرعد عنها صاحبها » · 10 تنزو جنادبُها, يثب جرادها : « الفقاقيع التي تثب في الكأس عند انفجارها ساعة المزاج » · 11 الدّبى, الجراد الصّغير (note sans appel dans le v.11) · 12 كيوان (فارسيّة), الكوكب زحل.
- `فكّك` :
  > خضعت القصيدة لبنية ثلاثيّة تشدّ الخمرة مقاطعها بعضها إلى بعض . اضبط حدودها، واذكر لكلّ مقطع  
  > عنوانا.  
- `حلّل` :
  > 1 - في البيتين الأوّلين « ثورة » على الوقفة الطلليّة وتأسيس لوقفة جديدة، تبيّن ذلك، وادرس الأساليب  
  > التي اعتمدها الشاعر في تلك «الثّورة ».  
  > 2 - حلّل الأوصاف التي نعت بها الشّاعر الخمرة، والصّور النورانيّة التي أسندها إليها، مبديا رأيك في  
  > الحواسّ التي استهدفها الوصف.  
  > 3 - ادرس إيقاع القصيدة، وحللّ خاصّة إيقاع البيتين الرابع والخامس.  
  > 4 - ما رأيك في ما انتهت إليه القصيدة، وهل تجد ذلك منسجما مع خطّة النصّ العامّة مبنًى ومعنى؟  
- `قوّم` :
  > لم يكن غرض أبي نواس من خلال هذه القصيدة الإغراق في وصف الخمرة بقدر ما كان محاكمة للقديم  
  > وقيمه. فهل تجد في القصيدة ما يؤكّد هذا الرأي؟  
- `توسّع` : * étudier « النزعة الشعوبيّة » dans le ديوان à partir du poème de matlaʿ :
  > عَاجَ الشقيُّ عَلَى رَسْمٍ يُسَائِلُهُ — وَعُجْتُ أَسْأَلُ عَنْ خَمَّارَةِ الْبَلَدِ  
  * « اذكر مؤنّث الكلمات التالية: الظليم، البعير، الكأس. »
- `إضاءات` — **نونا التوكيد** :
  > * لا تبكينْ، ولا تبكيَنَّ : هما نونا التوكيد: إحداهما مخفّفة مبنيّة على السّكون، والثانية مشدّدة مبنيّة على  
  > الفتح، وهما من أحرف المعاني، وتتّصل كلّ واحدة منهما بآخر المضارع والأمر فتخلّصهما للزّمن المستقبل.  
  > فما أثر التوكيد دلالياّ في «لا تبكيَنَّ» ؟  
  > * لو سمعت أبا نواس يقول: «لا تبك»، قد يداخلك الشكّ في دعوته والتردّد في الإذعان لرأيه، لذلك أردف  
  > الشاعر النّهي بنون التوكيد الثقيلة، ليقيم الدليل على صحّة كلامه وصدقه، أو هو بمنزلة تكرار النهي  
  > وإعادته بقصد تأكيد مضمونه، وصحّة ما حواه... وذلك يدخل في باب الأبنية اللّغويّة الضامنة للحجاج.  
- `شذرات` : pourquoi « أبو نواس » : il s'est donné lui-même cette كنية, d'après les sept « الأذواء ملوك اليمن » (ذو يَزَن، ذو رَعِين، ذو قائش، ذو جَدَن، ذو نُواس، ذو إصبع، ذو كِلاع) (أعيان الشّيعة ج44 ص 8, نوادر الشّعراء).

**Texte 3 — « بِنَا شَوْقٌ إِلَيْكَ »** · auteur **بشّار بن برد** · mètre **(من الطويل)** · **17 vers** · référence : « الديوان، الجزء 2 ص 120–121، تحقيق الشيخ محمّد الطاهر بن عاشور » · **p.108–110**.

- `تمهيد` :
  > لئن نهلت المغامرة الغراميّة مع بشّار بن برد على وجه الخصوص، من شعر الغزل في القرن الأوّل للهجرة،  
  > وأخذت الكثير من صوره، وأُطُرِه، ومعانيه، فإنّها حاولت- رغم ذلك- أن ترسم لها نهجا جماليّا خاصّا،  
  > قوامه الاحتكام إلى العقل .  
- Poème :

> 1- يَعِيشُ بِجِدٍّ عَاجِزٌ، وَجَلِيدُ — وكُلُّ قَرِيبٍ لاَ يُنَالُ بَعِيدُ  
> 2- وَفِي الطَّمَعِ التَّنْصِيبُ، واليَأْسُ كَالغِنَى — ولَيْسَ لِمَا يُبْقِي الشَّحِيحُ خُلُودُ  
> 3- وَلاَ يَدْفَعُ المَوتَ الأَطِبّاءُ بالرُّقَى — وسِيَّانَ نحْسٌ، يُتَّقَى وَسُعُودُ  
> 4- وَمَا نَالَ شَيئًا طَالِبٌ بِجَلاَدَةٍ — وَلَكِنْ لِقَوْمٍ حظْوَةٌ وَجدُودُ  
> 5- وللْخَيرِ أسْبَابٌ، وللْعَيْنِ فِتْنَةٌ — ومَنْ مَاتَ مِنْ حُبِّ النِّسَاءِ شَهِيدُ  
> 6- وَبَيْضَاءَ مِكسَالٍ، كأَنَّ حَدِيثَهَا — إِذَا أُلْقِيتْ مِنْهُ العُيُونُ بُرودُ₁  
> 7- دَعَتْنِي بأَسْبَابِ الهَوَى، وَدَعَوْتُهَا — لَيَاليَ سِربَالُ الصَّفَاءِ جَدِيدُ  
> 8- فَجَاءَتْ عَلَى خَوْفٍ، كَأَنّ فُؤَادَهَا — جَنَاحُ السُّمَانَى₂، يَرْعَوِي وَيَحِيدُ  
> 9- فأعطيتها كفّ الصّفاء، فأعرضت — ثَقِيلَة أدْعَاصِ₃ الرّوَادِفِ رُودُ₄  
> 10- تَصُدُّ حَيَاءً، ثُمّ يَقْتَادُهَا الهَوَى — إِلَيْنَا، وَفِيهَا صَبْوَةٌ وَصُدُودُ  
> 11- تَزِينُ بخُلقٍ وَجْهَهَا، ويَزِينُهُ — أَغرُّ كَمِصْبَاحِ الظَّلاَمِ وجِيدُ  
> 12- فَمَا كَانَ إلاَّ الأنْسُ بيْنِي، وبَيْنَهَا — وشَدْوُ غِنَاءٍ، تَارَةً ونَشِيدُ  
> 13- طَوَيْنَا بِهَا ذاكَ الزّمَانَ، وإنَّنَا — لَكالْماءِ لِلْحَرّانِ، فِيهِ بُرُودُ  
> 14- فَلَمَّا ذكَتْ عينٌ، وأشْرَفَتِ العِدَى — وَجَاهَرَنا وَاشٍ، ودَبَّ حَسُودُ  
> 15- وَقدْ قُلْتُ تأدِيبًا لَهُ وَصَبَابةً — إليْهَا، وَمِنْ دُونِ اللِّقَاءِ وَعِيدُ  
> 16- «أطِيعِي عَدُوًّا، واحْذَرِي عَيْن — حَاسِدٍ عَقَارِبُهُ تسْرِي، وَنَحْنُ قُعُود»  
> 17- فَقَالَتْ: «بِنَا شَوْقٌ إِلَيْكَ، وَإِنَّمَا — نُصَادِي₅ عُيُوناً، تَنْثَنِي فَنَعُودُ »  

- `اعرف`, الشرح : 1 البرود, جمع بُرْد, ثوب مخطّط : « شبّه حديثها بوَشْيِ البرود المختلفةِ ألوانها » · 2 السُّمانى, طائر يقال له السّلوى (même forme au singulier, duel et pluriel) · 3 أدعاص, جمع دِعص, الكثيب الصّغير من الرّمل · 4 الرّود, مخفّف من رُؤْد, صفة مشبّهة : الشّابة الناعمة الحسنة, comparée au rameau tendre · 5 نصادي, صادى يصادي مصاداة : « داراه في الأمر، ومنع تعرّضه، وساتره ».
- `فكّك` : « تقومُ القصيدة على مقطعين، حدّدهما، واذكر مواضيعهما. »
- `حلّل` :
  > 1 - ناب المقطع الأوّل عن المقدّمة الطلليّة. فما أثر ذلك في القصيدة؟  
  > 2 - شرّع بشّار بن برد في البيت الأخير من المقطع الحكميّ لمعنى متداول هو التلازم بين الحبّ والموت،  
  > فهل تجد صدًى لذلك في المقطع الغزليّ؟  
  > 3 - حللّ صورة المرأة في هذه القصيدة، وبيّن مظاهر التقليد والتجديد فيها.  
  > 4 - تنوّعت أنماط الكتابة في القصيدة، بيّنها موضّحا دورها في بناء معاني الغزل.  
- `قوّم` :
  > لماذا - حسب رأيك- حرص بشّار في هذه القصيدة، على المراوحة بين الهدوء والاضطراب؟ وما أثر ذلك  
  > في المغامرة الغراميّة ؟  
- `توسّع` :
  > * مرجع مفردتي «نحْس»، و«سعْد» فلكيّ. فهل لك بالعودة إلى المعجم توضيح ذلك؟  
  > * هل تجد في ما قرأت من شعر الغزل في القرن الأوّل ما يؤكّد صورة المرأة التي وصفها بشّار في هذه  
  > القصيدة وما يفسّر رغبتها وتمنّعها ؟  
- `إضاءات` (v.14–15) — **حذف جواب لمّا · المفعول له · الاحتراس · الحال** :
  > * فلمّا ذكت عينٌ، وأشرفتِ العدى — وجاهَرَنا واشٍ، ودبّ حسودُ  
  > جواب «لمّا» محذوف دلّ عليه قوله:«وقد قلت» أو قوله: «فقالت» الذي جاء به معطوفا على«قلت».  
  > * تأديبا مصدر منصوب مفعول له، يفيد الغاية، بأن نبّه حبيبته إلى أنّ مُظهر النصيحة، هو عدوّ لها. وقوله  
  > «صبابة» اسم مصدر منصوب مفعول له أيضا يفيد السّبب، أي أنا في قولي ذلك ذو صبابة وحرص على  
  > لقائه، فموقع هذا المفعول له موقع الاحتراس لئلاّ يظنّ الوشاة أنّه رضي بالبعد عنها، ومركّب «ومن دون  
  > اللّقاء وعيد»، مركّب حرفيّ حال: أي قلت لها ذلك لمّا رأيت وعيدهم إيّاي، وإيّاها..  
- `شذرات` : (a) الأغاني : enfant, بشّار compose du هجاء ; battu par son père, il lui souffle l'argument « أليس اللّه يقول: ﴿ليس على الأعمى حرج﴾ » (النّور, 61) ; les plaignants : « فِقْه برد أغيظ لنا من شعر بشّار! ». (b) Ibn Achour, مقدّمة الديوان ص 37 : بشّار, « **أوّل المولّدين** » :
  > * وبشّار ''أوّل المولّدين''، لأنّ امتلاء شعره بالمعاني الجديدة والعادات الحضريّة من تشبيب رقيق  
  > وخمريّات، مع النّزوع إلى بعض المحسّنات اللّفظيّة والمعاني العلميّة، كلّ ذلك سنّة خالف بها طرائق  
  > الشّعر العربيّ القديم. وقد سنّها للمولّدين فهم يقتفون أثره ويلحقون غباره. وأوّل من اقتفى طرائقه سَلَمُ  
  > الخاسر وأبو نوّاس ومسلم بن الوليد وأبو تمّام، كلّ في ناحية من نواحي بشّار على تفاوت فيهم من إكثار  
  > أو إقلال.  

p.111, portrait de **أبي العتاهية**, avec le vers :

> وإنّي لمِمَّنْ يكرَهُ المَوْتَ والبِلى — ويعْجِبُهُ رَوْحُ الحياةِ وطِيبُها  

**Texte 4 — « الأُرْجُوزَةُ ذَاتُ الأَمْثَالِ »** · auteur **أبو العتاهية** · mètre **(من الرّجز)** · **14 vers + un شطر final** · référence : « ديوان أبي العتاهيّة، دار صادر، بيروت 1998، ص 493–496 » · **p.112–114**.

- `تمهيد` (أبو الفرج الأصفهاني, الأغاني, ج 4 ص 37–39, دار الثّقافة بيروت 1958) :
  > ''... قال الجاحظ: « انظروا إلى قوله روائحُ الجنّة في الشّبابِ ، فإنّ له كمعنى الطّرب الذي لا تقدر على معرفته  
  > إلاّ القلوبُ، وتعجز عن ترجمته الألسنةُ إلاّ بعد التّطويل، وإدامة التّفكير، وخيرُ المعاني ما كان القلبُ إلى قبوله  
  > أسرعَ من اللّسان إلى وصفه ».  
  > وهذه الأرجوزةُ من بدائع أبي العتاهيّة، ويُقال إنّ له فيها أربعة آلاف مَثَل، وهي طويلة جدّا، وإنّما ذكرت هذا  
  > القدر منها حسب ما استاق الكلام من صفتها...''  
  > أبو الفرج الأصفهاني، الأغاني  
- Poème :

> 1- حَسْبُكَ مِمَّا تَبْتَغِيهِ القُوتُ — مَا أكْثَرَ القُوتَ لِمَنْ يَمُوتُ  
> 2- الفقْرُ فيما جَاوَزَ الكَفَافَا — مَنْ اتَّقَى اللّهَ رَجَا وَخَافَا  
> 3- إنْ كانَ لاَ يُغنِيكَ مَا يَكْفِيكَا — فَكُلُّ مَا فِي الأَرْضِ لاَ يُغْنِيكَا  
> 4- هيَ المقاديرُ فَلُمْني أَوْ فَذَرْ — إِنْ كُنْتُ أخْطأْتُ فَمَا أَخْطَأَ القَدَرْ  
> 5- ما انتفَعَ المرءُ بمثْل عَقْلِهْ — وخيْرُ ذُخْرِ المرْءِ حُسْنُ فِعْلِهْ  
> 6- ما زالت الدّنيا لنَا دارَ أذًى — مَمْزُوجَةَ الصَّفْوِ بِأَلْوَانِ القَذَى  
> 7- الخيْرُ والشرُّ بها أزْواجُ — لِذَا نِتَاجٌ وَلِذَا نِتَاجُ  
> 8- مَنْ لك بالمحْض وليْسَ مَحْضُ — يَخْبُثُ بَعْضٌ وَيَطِيبُ بَعْضُ  
> 9- التَّرْكُ لِلدُّنْيَا النّجَاةُ مِنْهَا — لَمْ تَرَ أَنْهَى لَكَ مِنْهَا عَنْهَا  
> 10- مَنْ لاَحَ فِي عَارِضِهِ القَتِيرُ₁ — فَقَدْ أَتَاهُ بِالبِلَى النَّذِيرُ  
> 11- مَنْ جَعَلَ النَّمَّامَ عَيْنًا هَلَكَا — مُبْلِغُكَ الشرَّ كَبَاغِيهِ لَكَ  
> 12- إِنَّ الشَّبَابَ، وَالفَرَاغَ وَالْجِدَهْ₂ — مَفْسَدةٌ للْعقْلِ أَيّ مَفْسَدَهْ  
> 13- إنَّ الشّبَابَ حُجَّةُ التَّصَابِي₃ — رَوَائِحُ الجَنَّةِ فِي الشَّبَابِ  
> 14- لاَ تذْهَبَنّ فِي الأُمُورِ فَرَطَا — لاَ تَسْأَلَنَّ إِنْ سَألْتَ شَطَطَا  
> وَكُنْ مِنَ النَّاس جَمِيعاً وَسَطَا  

- `اعرف`, الأعلام — **أبو العتاهية** : أبو إسحاق إسماعيل بن القاسم بن سُويْد بن كيْسان ; لقب expliqué par le mot de المهديّ, « إنسان متحذلق معتّه », ou par sa taille, ou par son goût du مجون. Né à « عين التّمر », près de الأنبار, en 130 هـ ; père مولى de بني عنزة, حجّام ; la famille s'installe à الكوفة et fabrique de la poterie (الخزف), sur les tessons de laquelle les jeunes notent ses vers. Fréquente مطيع بن إيّاس et والبة بن الحباب, mais aussi les savants et les متكلّمون. « حتّى إذا كانت سنة 178 هـ أو بعدها بقليل **تزهّد** », jusqu'à sa mort en « 211 هـ ؟ ».
- `اعرف`, الشرح : 1 القتير, « الشّيب أو أوّل ما يظهر منه » · 2 الجدة, الغنى · 3 variante : « يا للشّباب المرح التّصابي ».
- `فكّك` :
  > في الأرجوزة ثلاث دعوات: دعوة إلى القناعة، ودعوة إلى ترك الدنيا، ودعوة إلى الاعتدال، يشدّها إلى  
  > بعضها البعض العقل. وضّح تلك العلاقات واعتمدها في تقطيع النّصّ.  
- `حلّل` :
  > 1- في بنية هذه الأرجوزة تجاور بين القديم والجديد. تبّينه، وفسّر أثر ذلك التجاور في تبليغ المواعظ.  
  > 2- سيطرت في هذه الأرجوزة الجمل الاسميّة على الجمل الفعليّة، فما مقصد الشاعر من وراء ذلك؟  
  > 3- ادرس إيقاع الأرجوزة الداخليّ، وأبد رأيك فيه.  
  > 4- في النّص صورتان متناقضتان مرتبطتان بعمر الإنسان (الشيب، والشّباب). استخرجهما، وناقش  
  > الصورة التي أسندها الشاعر إلى الشّباب.  
- `قوّم` :
  > في الخبر الوارد في التّمهيد، موقف نقديّ صادر عن الجاحظ الكاتب المشهور المعاصر لأبي العتاهيّة. هل تجد  
  > في القصيدة ما يؤكّد ذلك الإعجاب؟  
- `توسّع` :
  > اشتهر بعض الشعراء بكتابة الأراجيز. فهل لك أن تعرّف الأرجوزة، وتبرز أهمّ خصائصها وما يميّزها عن  
  > الشعر، وتقدّم نماذج أخرى منها؟  
- `إضاءات` — **analyse de « مَنْ جَعَلَ النَّمَّامَ عيْنًا هَلَكَ »** (schéma de la p.114) : **جملة اسميّة مركّبة** ; مبتدأ = مركّب موصوليّ اسميّ (من جعل النمّام عينا), خبر = مركّب إسنادي فعليّ (هلك).

| مَنْ | جَعَلَ | ∅ | النَّمَّامَ | عيْنًا | هَلَكَ | ∅ |
|---|---|---|---|---|---|---|
| موصول اسميّ | فعل تحويل ماضٍ | فاعل | مفعول أوّل | مفعول ثانٍ | فعل ماضٍ | فاعل |
| مبتدأ | صلته (مركّب إسناديّ فعليّ) | ← | ← | ← | خبر : مركّب إسنادي فعليّ | ← |

- `شذرات` (الأغاني) : (a) ce qu'il désirait à l'heure de la mort : que مُخارق lui chante :
  > سيُعْرَضُ عن ذِكْري وتُنْسَى مودّتي — وَيَحْدُثُ بَعْدِي للْخَلِيلِ خَلِيلُ  
  > إِذَا مَا انقَضَت عَنِّي مِنَ الدَّهْرِ مُدّتِي — فَإنَّ غِنَاءَ الْبَاكِيَاتِ قَلِيلُ  
  (b) dans sa dernière maladie il demande à sa fille رُقيّة de le pleurer avec :
  > لَعِبَ البِلَى بِمَعَالِمِي وَرُسُومِي — وقُبِرْتُ حَيًّا تحْتَ رَدْمِ هُمُومِي  
  > لَزِمَ البِلَى جِسْمِي، فَأَوْهَنَ قُوَّتِي — إِنَّ البِلَى لَمُوَكَّلٌ بِلُزُومِي  

p.115, « باخوس (إله الخمر) » de كارافاجيو (1594), avec deux vers bachiques sans nom d'auteur imprimé :

> فجَاءَ بِها زيْتِيَّةً ذَهَبِيَّة — فَلَمْ نسْتَطِعْ دُونَ السُّجود لهَا صَبْرَا  
> خَرجنا على أَنَّ الْمُقَامَ ثلاثَةٌ — فَطَابَتْ لَنَا حتَّى أَقَمْنَا بِهَا شهْرَا  

**Texte 5 — « الخَمْرُ والطَّبِيعةُ »** · auteur **أبو نواس** · mètre **(من البسيط)** · **13 vers** · référence : « ديوان أبي نواس، خمريّات أبي نواس، ص 22–23، قدّم له وشرحه الدكتور عليّ نجيب عطويّ، منشورات دار مكتبة الهلال، الطبعة الأولى 1986 » · **p.116–118**.

- `تمهيد` — la nature irakienne, cadre du vin ; la nuit change de sens :
  > وظّف أبو نواس البيئة العراقيّة أحسن توظيف، وجعل طبيعتها المزهرة إطارا مناسبا يحتضن الخمرة، ويشجّع  
  > عليها، وحوّل دلالة الليل- كما ورد في القصيدة الجاهليّة- من ليل الهمّ، والتسهاد، والقسوة، والبعاد ، إلى  
  > ليل الصّفاء، والإغراء... زمن المغامرة الخمريّة التي ليس بعدها مغامرة، وزمن الجود الذي لا يعدله جود،  
  > وهو الزمن الذي يسمح بإحداث الحال الشّعري، والتغنّي بأسماء الخمرة وآلائها، وبالحياة...  
- Poème :

> 1- أمَا يَسُرُّكَ أَنّ الأَرْضَ زَهْرَاءُ₁ — والخَمْرَ مُمْكِنَةٌ شمْطَاءُ₂ عَذْرَاءُ  
> 2- مَا فِي قُعُودِكَ عُذْرٌ عَنْ مُعَتّقَةٍ — كَاللَّيْلِ، وَالِدُهَا₃ والأمُّ خَضْراءُ  
> 3- بَادِرْ فَإِنّ جِنَانَ الكَرْخِ مُؤْنِقَةٌ — لمْ تَلْتَقِفْهَا يَدٌ للْحَرْبِ عَسْرَاءُ  
> 4- فِيهَا مِنَ الطَّيْرِ أَصْنَافٌ مُشَتَّتَةٌ — مَا بَيْنَهُنَّ، وَبَيْنَ النُّطْقِ شَحْنَاءُ  
> 5- إذَا تَغَنَّيْنَ لاَ يُبْقِينَ جَانِحَةً — إلاَّ بِهَا طَرَبٌ يُشْفَى بِهِ الدَّاءُ  
> 6- يَا رُبَّ مَنْزِلِ خَمَّارٍ أَطَفْتُ بِهِ — واللّيْلُ حُلَّتُهُ كَالقَارِ سَوْدَاءُ  
> 7- فَقَامَ ذُو وَفْرَةٍ مِنْ بَطْنِ مَضْجَعِهِ — يَمِيلُ مِنْ سُكْرِهِ، وَالعَيْنُ وَسْنَاءُ₄  
> 8- فَقَالَ: «مَنْ أَنْتَ؟» فِي رِفْقٍ، فَقُلْتُ لَهُ: — «بَعْضُ الكِرامِ،..وَلِي فِي النَّعْتِ أسْمَاءُ»  
> 9- وَقُلْتُ:«إِنِّي نَحَوْتُ₅ الخَمْرَ أخْطُبُهَا» — قَالَ:«الدَّرَاهِم، هَلْ للْمَهْرِ إِبْطَاءُ؟»  
> 10- لَمَّا تَبَيَّنَ أنِّي غَيْرُ ذِي بَخَلٍ — وليْسَ لِي شُغْلٌ عَنْهَا، وَإمْضَاءُ  
> 11- أتَى بِهَا قَهْوَةً كَالمِسْكِ صَافِيَةً — كدمعةٍ مَنَحَتْهَا الخَدَّ مَرْهَاءُ₆  
> 12- مَا زَال تَاجِرُهَا يَسْقِي، وَأَشْرَبُها — وَعِنْدَنَا كَاعِبٌ بَيْضَاءُ حَسنَاءُ  
> 13- كَمْ قدْ تَغَنَّتْ، وَلاَ لَوْمٌ يُلِمُّ بنا: — «دَعْ عَنْكَ لَوْمِي، فَإِنَّ اللَّوْمَ إِغْرَاءُ»  

- `اعرف`, الشرح : 1 زهراء, صفة مشبّهة, مذكّرها أزهر, جمعها زُهْر : النيّر الصافي اللّون · 2 شمطاء, صفة مشبّهة, اختلاط بياض الشَّعْر بسواده ; ici عجوز « يعني عتيقة » · 3 والدها : العنب, dit « كالليل » pour sa noirceur ; الأمّ : الكرْمَة · 4 وسْناء, صفة مشبّهة, de وَسِن يوْسَنُ : أخذه النّوم أو غفوة منه · 5 نحوْت الخمْرَ : سرْتُ نحوها · 6 مرهاء : التي خلت عينها من الكُحْل, d'où une larme limpide.
- `فكّك` :
  > في النّصّ زمنان ( حاضر، وماض)، وفيه أحوال وأقوال وأعمال. اعتمد ما تراه مناسبا منها في تقطيع  
  > النّصّ، واذكر لكلّ مقطع عنوانا.  
- `حلّل` :
  > 1 - تبيّن عناصر القصّ في المغامرة الخمريّة، وبيّن أثرها في بناء النّصّ.  
  > 2- كيف صوّر الشّاعر العلاقة بين الخمر والطبيعة؟ وما مقصده من ذلك؟  
  > 3- وظّف أبو نواس في وصف الخمرة مجموعة من الصّور. استخرجها، ووضّح ما فيها من طرافة.  
  > 4- ادرس الأساليب التي اعتمدها الشّاعر في الإغراء بالخمرة، مبيّنا الغاية منه.  
  > 5- فيالقصيدة تقاطع بين مجموعة من المعاجم والمتع الحسيّة، تكاملت لتؤكّد معنى الحياة. وضّح ذلك.  
  > 6- تولّد الإيقاع في النّص من إيقاع الأوزان الداخليّة، والأصوات، والتوليد المعنويّ، والمشاهد. تبيّنها في  
  > القصيدة، وحدّد أثرها في إنشاء الدّلالة.  
- `قوّم` :
  > * تتحوّل الخمرة ، في النّص، من مجرّد ممارسة عابثة إلى مذهب له خصائصه، وقيمه. وضّح ذلك وأبد رأيك  
  > في الطّريقة التي توخّاها أبو نواس للإقناع.  
  > * قدّمت لنا القصيدة مشهدا «فردوسيّا» تكاملت فيه الأحوال والأقوال والأعمال. وضّح ذلك ثمّ علّقْ عليه.  
- `توسّع` :
  > * لم تلتقفها يدٌ للحرب عسْراءُ : في هذه الجملة إشارة حضاريّة. هل لك أن توضّحها؟  
  > * عد إلى ديوان أبي نواس، واستخرج قصّة خمريّة أخرى، وقارن بينها وهذه القصّة.  
- `إضاءات` — **الدّراهِمَ, مفعول به لاسم فعل محذوف · رُبَّ** :
  > * قال: الدّراهِمَ: الدّراهِمَ: مفعول به لاسم فعل محذوف: (هات..).  
  > *يا رُبَّ منزلِ خمّارٍ أطَفتُ به: رُبّ، ورُبَّمَا، ورُبّتا، ورُبّتما، وقد تخفّف: حرف جرّ للتكثير أو للتقليل،  
  > حسبما يستفاد من سياق الكلام، ولا يدخل إلاّ على نكرة، نحو «ربّ جهلٍ رَفَعَ»، فجهل مجرور لفظا،  
  > مرفوع محلاّ..على أنّه مبتدأ..، إذا لحقته ''ما'' كفّته عن العمل، فيجوز دخوله على الأفعال والمعارف فنقول:  
  > «ربّما الخليلُ أقبلَ»، و«ربّما أقبل الخَلِيلُ»..  
- `شذرات` (أدونيس, مقدّمة للشعر العربي, ص 47–48) — **الزّمن عند أبي نواس** : le temps « تيّار يجرف ويمحو », mais il « يمنح الأشياء حضورها وقوّتها » ; le rôle du poète :
  > الطّريق وأبعادها. دور الشّاعر إذن هو أنْ يُشارك بطاقته كلّها في تكامل الإنسان خلال الزّمن - بين شهوة  
  > الحياة وغبار العالم. فللشّاعر ميزة مزدوجة : عالق بالتّاريخ ملتصق به حتّى الانصهار، منفصل عنه، بعيد حتّى  
  > الغربة. إنّه لا يؤخذ بالحياة إلاّ فيما هو يبحث عن حياةٍ ثانية وراءها.  

### p.119 — « كيف أقرأ : الصّورة الشعريّة »

**حدّ الصّورة الشعريّة**

> الصورة الشعريّة هي نظم الألفاظ والعبارات في سياق جماليّ مخصوص للتعبير عن جانب  
> من جوانب التجربة الشعريّة الكامنة في النصّ، ويوظّف الشاعر لبنائها كلّ طاقات اللّغة في  
> الدّلالة والتركيب والإيقاع والاستعمال.  

**مكوّنات الصّورة الشعريّة** (tableau à cinq colonnes, d'après l'image)

| المكوّنات الصّوتية | المكوّنات النحويّة | المكوّنات الدّلالية | المكوّنات البلاغيّة | المرجع |
|---|---|---|---|---|
| الجناس | بنية التراكيب: | صلة الدوال بمدلولاتها | حقيقة | الطبيعة |
| السجع | – فعلية | دلالات مباشرة | مجاز: | الثّقافة |
| الترديد | – اسميّة | دلالات غير مباشرة | – تشبيه | الحضارة |
| بنية الصيغ الصرفيّة | – مختزلة | | – استعارة | الموروث الشعريّ |
| الإيقاع | – ..... | | – كناية | الخيال |
| | | | – ..... | ..... |

**وظائف الصورة الشعريّة** (onze)

> • الإذهال النفسيّ.  
> • الإقناع العقليّ.  
> • تقريب صور المجرّدات.  
> • حمل القارئ /السامع على الاستحسان.  
> • تجميل العبارة الشعرية.  
> • إشراك القارئ/ السامع في التجربة الشعريّة الجماليّة التي خاضها الشاعر.  
> • التخييل والمحاكاة.  
> • الإيحاء والإثارة.  
> • الإيضاح والبيان.  
> • المبالغة ونفي الأشباه.  
> • توسيع الأفق الشعريِّ.  

### نصوص مختارة — 2 — من المظاهر الفنيّة في قصيدة القرن الثّاني : اللّغة، الصّورة، الإيقاع (p.120–140)

**Texte 6 — « الْمُغْتَسِلَةُ »** · auteur **أبو نواس** · mètre **(من الوافر)** · **7 vers** · référence : « ديوان أبي نواس، غزليّات أبي نواس، ص 15–16، عليّ نجيب عطويّ، دار مكتبة الهلال بيروت، ط 1، 1986 » · **p.121–123**.

- `تمهيد` (عليّ نجيب عطويّ, غزليّات أبي نواس, ص 61) : le récit-cadre. هارون الرّشيد surprend الخيزران sur le point de se baigner ; elle se couvre de sa chevelure. Il demande à بشّار et à أبي نواس « أبياتا توافق ما في نفسي ». بشّار propose :
  > تَحَبَّبْتُكُمْ وَالقلْبُ صَارَ إليكُمُ — بِنفْسي ذَلكَ المنزلُ المُتَحبَّبُ  
  « أحسنت، ولكن ما أصبت ما في نفسي » ; أبو نواس dit alors ces vers. « سيفا ونَطْعًا يا غلام » … « أَوَ مَعَنَا كُنْتَ؟ » — « لا واللّه، ولكنّ شيئا خطر ببالي » : quatre mille dirhams.
- Poème :

> 1- نَضَتْ₁ عنْهَا القَمِيصَ لِصَبِّ مَاءِ — فَوَرَّدَ خَدَّها فَرْطُ الحَياءِ  
> 2- وقابَلَتِ النّسيمَ، وقَدْ تعَرَّتْ — بِمُعْتَدِلٍ₂ أَرَقَّ مِنَ الهَوَاءِ  
> 3- ومدَّتْ راحَةً، كَالمَاءِ منْهَا — إِلَى مَاءٍ مُعَدٍّ فِي إِنَاءِ  
> 4- فلمّا أنْ قَضَتْ وَطَرًا، وَهَمَّتْ — عَلَى عَجَلٍ لِتأْخُذَ بِالرِّدَاءِ  
> 5- رَأَتْ شَخْصَ الرَّقِيبِ عَلَى التَّدَانِي — فَأَسْبَلتِ الظَّلاَمَ عَلَى الضِّيَاءِ  
> 6- فَغَابَ الصُّبْحُ مِنْهَا تَحْتَ لَيْلٍ — وظَلَّ المَاءُ يَقْطُرُ فَوْقَ مَاءِ  
> 7- فَسُبْحَانَ الإِلَهِ، وَقَد بَرَاهَا — كَأَحْسَن مَا يَكُونُ مِنَ النِّسَاءِ  

- `اعرف`, الشرح : 1 نَضَتْ, نضا ينضو, فعل ناقص واويّ : خلع الثّوب · 2 مُعْتَدِل, صفة لموصوف محذوف (قدٌّ مُعْتَدِلٌ) : القوام الممشوق.
- `فكّك` :
  > في المقطوعة انتقال من «الضياء» إلى «الظلام».تبيّن حدودهما موضّحا كيف تمّ الانتقال من هذا إلى ذاك.  
- `حلّل` :
  > 1 - ماهي الصّورة التي يرسمها الشّاعر في هذه الأبيات ؟ وما هي الأساليب البلاغيّة المعتمدة في ذلك؟  
  > 2- ادرس الحركة في هذا المشهد مبيّنا كيف صاغها الشّاعر، وربط بين عناصرها.  
  > 3- علام يقوم الوصف في هذه المقطوعة؟ علّل جوابك.  
  > 4- في النّص جملة من العناصر اللّغويّة أسهمت في تكثيف الإيقاع. استخرجها، وبيّن دورها في بناء إيقاع  
  > «المغتسلة».  
- `قوّم` :
  > قال الأستاذ توفيق بكّار [الحياة الثقافيّة عدد 18 عام 1981] ص: 25 عن هذه المقطوعة :  
  > «وقد براها كأحسن ما يكون من الأشعار.» ما رأيك ؟ علّل إجابتك من النّصّ.  
- `توسّع` :
  > * الحقل المعجميّ: استخرج من النّصّ المفردات التي تنتمي إلى مجالي الجسد والطبيعة وبيّن كيف تفاعلا في  
  > المقطوعة.  
  > * وردت في «المغتسلة» جملة من الأفعال المزيدة. استخرجها وبيّن معانيها موضّحا أثرها في الوصف.  
- `إضاءات` — **وظائف المركّب الحرفيّ** :
  > همّت على عجل إلى أخذ الرّداء: على عجل: مركّب حرفيّ حال  
  > رأت شخص الرقيب على التّداني: على التّداني: مركّب حرفيّ حال  
  > أسبلت الظّلام على الضّياء: على الضّياء : مركّب حرفيّ مفعول به ثان.  
- `شذرات` :
  - Joute de poètes rapportée par **دعبل** (ابن عبد ربّه, العقد الفريد) : chacun dit ce qu'il a fait de mieux. أبو الشّيص :
    > وَقَفَ الهَوَى بِي حيَثُ أَنْتِ، فَلَيْسَ لِي — مُتَأخَّرٌ، عَنْهُ ولاَ مُتَقدَّمُ  
    > أَجِدُ المَلاَمَةَ فِي هَواكِ لَذيذَةً — حُبًّا لِذِكْرِكِ، فَليَلُمْنِي اللُّوَّمُ (...)  
    مسلم :
    > فَأُقْسِمُ أَنْسَى الدَّاعِيَاتِ إِلَى الصَّبَا — يَمِينًا، وَقَدْ فَاجَأْتُ، وَالسَّتْرُ وَاقِعُ  
    > فَغَطَّتْ بأيدِيهَا ثِمَارَ نُحُورِهَا — كَأَيْدِي الأَسَارَى أَثْقَلَتْهَا الجَوَامِعُ (...)  
    دعبل :
    > لاَ تَعْجَبِي يَا سَلْمُ مِنْ رَجُلٍ — ضَحِكَ المَشِيبُ برأْسِهِ فَبَكَى (...)  
    أبو نواس, devant qui tous se prosternent :
    > لاَ تَبْكِ لَيْلَى، ولاَ تَطْرَبْ إِلَى هِنْدِ — وَاشْرَبْ علَى الْوِرْدِ مِنْ حَمْرَاءَ كَالْوَرْدِ (...)  
  - **الاتّساع** (ابن رشيق, العمدة, ج 2 ص 717) :
    > * «والاتّساع أن يقول الشّاعر بيتًا يتّسِعُ فيه التّأويل، فيأتي كلُّ واحدٍ بمعنى. وإنّمَا يقع ذلك لاحتمال اللّفظ  
    > وقوّته واتّساع المعنى وَمَثَلُهُ قول أبي نواس :  
    > ألا فاسْقِنِي خَمْرًا — وَقُلْ لِي هِيَ الخَمْرُ  
    > فَزَعَمَ بعض منْ فَسَّرَهُ أنّه إنّمَا قال : ''وَقُلْ لِي هِيَ الخَمْرُ''، ليلتذّ السّمع بذكرها، كما التذَّتْ العين برؤيتها،  
    > والأنف بشمّها واليد بلمْسها، والفمُ بذوقها.»  

p.124, « نساء من الجزائر » de دي لاكروا, avec les v.9–10 du texte 7.

**Texte 7 — « دعاني مَنْ هَوِيتُ فلم أُجِبْهُ »** · auteur **بشّار بن برد** · mètre **(من الوافر)** · **14 vers** · référence : « الدّيوان، الجزء 2 ص 6–7، تحقيق الشيخ محمّد الطاهر بن عاشور، أفريل 1976 » · **p.125–127**.

- `تمهيد` : بشّار « لم يكتف ... بوصف المرأة من الخارج » ; il va vers « وصف مواقفها وانفعالاتها », voire « الكشف عن بعض مظاهر تمرّدها ». مطلع du poème entier :
  > أعاذلَ قد نهيْتِ فمَا انتهيْتُ — وقَدْ طَالَ العتابُ فمَا انْثَنَيْتُ  
- Poème (l'appel ₃ est imprimé deux fois, v.7 et v.8 ; la note 3 explique السُّكيْت, donc v.8) :

> 1- وَجَارِيةٍ يَسُورُ بِنَا هَوَاهَا — كَمَا سَارَتْ مُشَعْشَعَةٌ₁ كُمَيْتُ  
> 2- يُزَيِّنُ وَجْهُهَا خَلْقًا عَمِيمًا — وَزَيَّنَ وَجْهَهَا حَسَبٌ وَبَيْتُ  
> 3- إذَا قَرُبَتْ شَفَيْتُ بِهَا سَقَامًا — عَلَى كَبِدِي، وَإِنْ شَحطَتْ₂ بَكَيْتُ  
> 4- نَسَجْتُ لَهَا القَرِيضَ بِمَاءِ ودِّي — لِتَلْبَسَهُ، وَتَشْرَبَ مَا سَقَيْتُ  
> 5- وَدَسَّتْ فِي الكِتَابِ إِلَيَّ: «إِنِّي — - وَقَيْتُكَ- لَوْ أَرَى خَلَلاً مَضَيْت  
> 6- عَلَى مَا قَدْ عَلِمْتَ جنُون أمِّي — وَأَعْيُن إِخْوَتِي مُنْذُ ارْتَدَيْتُ  
> 7- يَقولُونَ:₃ انْعَمِي ويَرَوْنَ عَارًا — خُرُوجِي إِنْ رَكِبْتُ، وَإِنْ مَشَيْتُ  
> 8- وَمِنْ طَربِي إِلَيْكَ خَشعْتُ فِيهِم — كَمَا يَتَخَشَّعُ الفَرَسُ السُّكيْتُ»₃  
> 9- وَقَدْ قَامَتْ وَلِيدَتُهَا₄ تُغَنِّي — عَشِيَّةَ جَاءَهَا أَنِّي اشْتَكَيْتُ  
> 10- تَقُولُ وَدَفُّهَا زَجَلُ النَّوَاحِي: — «إذَا أُمِّي أَبَتْ صِلَتِي أَبَيْتُ  
> 11- دَعَانِي مَنْ هَويتُ فَلَمْ أُجِبْهُ — وَلَوْ أَسْتَطيعُ حِينَ دَعَا سَعَيْتُ  
> 12- أَلاَ يَا أُمّتَا لاَ كُنْتِ أُمًّا — أَأُمْنَعُ مَا أُحِبُّ، وَقَدْ غَلَيْتُ؟  
> 13- أَمِنْ حَجَرٍ فُؤَادُكِ أمْ حَدِيدٍ؟ — ومَا يَدْرِي العَشِيرُ بِمَا دَرَيْتُ  
> 14- وَمَا تَرْثِينَ لِي مِمَّا أُلاَقِي — وَإِنَّكِ لَوْ عَشِقْتِ، إِذَنْ رَثَيْتُ»  

- `اعرف`, الشرح : 1 مشعشعة, اسم مفعول من شعشع : الخمر الممزوجة · 2 شحط المكانُ : بعُد · 3 السُّكيْت : آخر خيل الحلبة في السبق · 4 الوليدة : جارية الجارية ; par son chant elle « تعبّر عن صوت الحبيبة، وتعرّض بأهلها ».
- `فكّك` :
  > تقوم هذه القصيدة على جملة من العلاقات: (الشاعر- الجارية)؛ (الجارية- الشاعر)؛ (الجارية  
  > ''من خلال الوليدة''- الأمّ). تبيّن حدودها، واذكر عنوانا لكلّ مقطع.  
- `حلّل` :
  > 1 - استخرج من خلال أوصاف المرسِل(الجارية) ومحتوى الرسالة صورة الحبيبة، مبديا رأيك في ما تعيشه  
  > من صراعات.  
  > 2- ادرس التراكيب التلازميّة في القصيدة، وبيّن أهمّ دلالاتها.  
  > 3- في غناء الوليدة جملة من الإيقاعات ولّدها البحر والأصوات والأوزان الداخليّة وتكرار الصّيغ.  
  > تبيّن ذلك في المقطع، مبرزا ما فيه من جدّة.  
- `قوّم` :
  > تميّزت هذه القصيدة بلغة سهلة، بعيدة عن الغريب والحوشيّ. فما مقاصد بشّار من ذلك؟ وهل وفّق في  
  > تبليغ مقاصده؟ علّل إجابتك.  
- `توسّع` :
  > *اكتب ردّا على لسان الأمّ، بعد سماعها لغناء الجارية، تفسّر فيه لابنتها لماذا تعترض على هذه العلاقة.  
  > * كثيرا ما تحضر الأمّ في الشعر العربيّ باعتبارها الرقيب والوازع، فهل تستحضر في ما قرأت من شعر  
  > بشّار أو غيره هذا الدّور؟  
- `إضاءات` — **الجملة المعترضة (دعاء) · الكناية · نداء « يا أمّتا »** :
  > * - وقيْتك-: جملة دعاء معترضة بين اسم إنّ وخبرها.  
  > * لعبارة ''ارتديت'' في النّص (البيت 6) معنى مخصوصٌ، أي لبس الرداء، ولبس الرداء كناية عن الدخول في  
  > سنّ الكاعب.  
  > * يا أمّتا: قال النُّحاة: « وربّما جمع في النّداء بين التّاء والألف، فقيل يا أبتا، ويا أمّتا ».  
  > * «على ما قد علمت جنون أمّي » : اشكل هذا الكلام شكلا تامّا ثمّ حلّله نحويّا.  
- `شذرات` :
  - بشّار et أبو دلامة chez المهديّ (joute sur la laideur).
  - Le reproche du **شعر متفاوت** (خلاّد بن مهرويه) : comment passer de
    > إذَا مَا غَضَبْنَا غَضْبَةً مُضَريَّةً — هَتَكْنَا حِجَابَ الشَّمْسِ أوْ تُمْطِرَ الدَّمَا  
    > إذَا مَا أَعَرْنَا سَيِّدًا مِنْ قبيلَةٍ — ذُرَى مِنْبَرٍ صَلَّى عَلَيْنَا وَسَلَّمَا  
    à
    > رَبَابَةُ رَبَّةُ البَيْتِ — تَصُبُّ الخَلَّ في الزَّيْتِ  
    > لهَا عَشْرُ دَجاجَاتٍ — وَدِيكٌ حَسَنُ الصَّوْتِ  
    Réponse : « **لكلّ وجه وموضع** ، فالقول الأوّل جدّ », et les vers de ربابة valent, à ses yeux à elle, mieux que « قفا نبك من ذكر حبيب ومنزل » (نوادر الشّعراء).
  - أدونيس (مقدّمة للشّعر العربيّ, ص 42) sur بشّار « قائد المحدثين » et « أوّل المولّدين » : les critiques n'ont vu que « أغرب في التّصوير » ; or
    > العربيّ آفاقا جديدةً. ذلك أنّ بشّارًا يتناول في جوابه أصوليّة الشّعر العربيّ، إنّه يزعزع مفهوم الطّريقة  
    > الشّعريّة الموروثة ويشكّك في ثباتها.  

p.128, « موكب الحجيج » de يحي محمود الواسطي, avec les deux vers de la شذرة de la p.131.

**Texte 8 — « أَيُّهَا الْبَانِي لِهَدْمِ اللَّيَالِي »** · auteur **أبو العتاهية** · mètre **(من المديد)** · **10 vers** · référence : « ديوان أبي العتاهيّة، دار صادر، بيروت 1998، ص 52–53 » · **p.129–131**.

- `تمهيد` : dans sa poésie زهديّ, الموت est « محور كلّ حديث، ومدار كلّ اعتبار », et ses images reposent souvent sur « **ثنائيّة البناء والهدم** ». مطلع :
  > طَالَمَا احْلَوْلى مَعَاشِي وَطَابَا — طَالَمَا سَحَبْتُ خَلْفِي الثِّيابَا  
- Poème (v.1 « سَتَلْقَ » imprimé ainsi) :

> 1- أيُّهَا البَانِي لِهَدْمِ اللَّيَالِي — ابْنِ مَا شِئْتَ سَتَلْقَ خَرَابَا  
> 2- أَأَمِنْتَ المَوْتَ؟ والمَوتُ يَأْبَى — بِكَ، والأَيَّامُ إِلاَّ انْقِلاَبَا  
> 3- لَوْ تَرَى الدُّنْيَا بِعَيْنَيْ بَصِيرٍ — إِنَّمَا الدُّنْيَا تُحَاكِي السَّرَابَا  
> 4- إِنَّمَا الدُّنْيَا كَفَيْءٍ تَوَلَّى — وكَمَا عَايَنْتَ فِيهَا الضَّبَابَا  
> 5- نَارُ هَذا المَوْتِ فِي النَّاسِ طُرًّا₁ — كُلَّ يَوْمٍ قَدْ تَزِيدُ الْتِهَابَا  
> 6- أيُّهَا المَرْءُ الَّذِي قَدْ أَبَى أَنْ — يَهْجُرَ اللَّهْوَ بِهَا وَالشَّبَابَا  
> 7- وَبَنَى فِيهَا قُصُورًا، ودُورًا.. — وَبَنَى بَعْدَ القِبَابِ قِبَابَا  
> 8- وَرَأَى كُلَّ قَبِيحٍ، جَمِيلاً — وأَبى لِلغَيِّ إلاَّ ارْتِكَابَا  
> 9- أَنْتَ فِي دَارٍ تَرَى المَوْتَ فِيهَا — مُسْتَشِيطًا₂ قَدْ أَذَلَّ الرِّقَابَا  
> 10- أَبَت الدُّنْيَا عَلَى كُلِّ حَيٍّ — آخِرَ الأَيَّامِ إِلاَّ ذَهَابا  

- `اعرف`, الشرح : 1 طُرّا : جميعا، منصوب على الحال · 2 مستشيطا, اسم فاعل من استشاط : التهب غضبا.
- `فكّك` :
  > خاطب الشّاعر في هذه المقطوعة مرّة « الباني»، وأخرى « المرء» .قسّم النّص وفق ذلك. واذكر عنوانا  
  > لكلّ مقطع.  
- `حلّل` :
  > 1 - في المقطوعة تقابل بين البناء والهدم، وبين صور الحياة وصور الموت. وضّح ذلك التقابل، وحللّ  
  > الصّور، وأبرز مقاصد الشّاعر من ذلك.  
  > 2 - أسهم الإيقاع الدّاخليّ (المعاودة، الأوزان الدّاخليّة، الأجراس..) في نشر معنى الموت، ادرس ذلك  
  > مبرزا مواقف الشّاعر.  
  > 3 - حلّل بنية الزّمن في النّص، وأبد رأيك في أثرها في الخطاب.  
- `قوّم` : « في النّص حجاج، وضّح بنيته، ومواضعه، وخطّته. »
- `توسّع` : * « بوّب فيما يلي، الأساليب الخبريّة، والأساليب الإنشائيّة. وبيّن دلالتها » : le manuel réimprime les v.1–7. * « هل تجد في ما قرأت من شعر جاهليّ (زهير - أبو ذؤيب - الخنساء) ما يذكّرك بمعنى هذين البيتين؟ » (v.9–10).
- `إضاءات` — **لو للتحضيض · الموضع في الحجاج** :
  > لو في التركيب السّابق أداة تحضيض، ودلالة المضارع الذي يليها الاستقبال «لأنّ أداة الحضّ والعرض  
  > تخلّص زمن المضارع للمستقبل، إذ معناها لا يتحقّق إلاّ فيه»كمثل قولك: لو تغيرُ المنكر بيدك أو  
  > بلسانك.  
  > فأبو العتاهيّة يحضّ المخاطب على أن يرى الدنيا بعيني العقل ليكتشف أنّ الدنيا كالسّراب الخادع..  
  > وليس للو معنى الشّرط، ولا تلازم بين الصدر والعجز. إذ عجز هذا البيت وصدر البيت التالي، هو جهد  
  > من الشاعر لتقريب صورة الدّنيا للّذين لا ينظرون إليها بعيني بصير.  
  > * الموضع في الحجاج هو المشترك بين النّاس من القيم وغيرها ويصلح لكي يكون مخزن حجاج، وتختلف  
  > * المواضع من زمن إلى آخر، ومن مجموعة بشريّة إلى أخرى، وأهمّ المواضع Topos/Lieux نذكر:  

| الموضع | مثاله في الكتاب |
|---|---|
| موضع الكمّ | « يد اللّه مع الجماعة » ، « حمْل الجماعة ريش » |
| موضع الكيف | « تعيّرنا أنّا قليل عديدنا — فقلت لها: إنّ الكرام قليل » |
| موضع الموجود / الوجود | « أبت الدنيا على كلّ حيّ — آخر الأيّام إلاّ ذهابا » |

- `شذرات` (من قطوف الأغاني) : au حجّ, أبو العتاهية interroge un أعرابيّ vivant à l'ombre d'une borne : « لولا أنّ اللّه أقنع بعض العباد بشرّ البلاد ما وسع خير البلاد جميع العباد » ; « نُرزق من حيث لا نحتسبُ أكثر ممّا نرزق من حيث نحتسب ». Il s'en va en disant :
  > أَلاَ يَا طَالِبَ الدُّنْيَا — دَعِ الدُّنْيَا لِشَانِيكَا  
  > وَمَا تَصْنَعُ بِالدُّنْيَا — وَظِلُّ الْميلِ يَكْفِيكَا  

**Texte 9 — « يَا خَاطِبَ الْقَهْوَةِ الصَّهْبَاءِ »** · auteur **أبو نواس** · mètre **(من البسيط)** · **12 vers** · référence : « ديوان أبي نواس، خمريّات أبي نواس، ص 52–53، عليّ نجيب عطويّ، دار مكتبة الهلال بيروت، ط 1، 1986 » · **p.132–134**.

- `تمهيد` :
  > الخمرة عند أبي نواس عالم من الأحاسيس والرّموز والمعاني، لذلك يسهل عليه تحويلها من عالم المجرّدات إلى  
  > عالم الكائنات، ومن الملموس إلى المحسوس، ومن اللذّة إلى الفتنة، فيشتقّ منها ما شاء من الصّور والدّلالات،  
  > كصورتها في هذه القصيدة.  
- Poème :

> 1- يَا خَاطِبَ القَهْوةِ₁ الصَّهْبَاءِ₂، يَمْهُرُها — بِالرَّطْلِ₃ يَأخُذُ مِنْها مِلْأَهُ ذَهَبَا  
> 2- قَصّرْتَ بِالرَّاحِ، فَاحْذَرْ أنْ تُسَمِّعَهَا — فَيَحْلِفُ الكَرْمُ أنْ لاَ يَحْمِلَ الْعِنَبَا  
> 3- إِنِّي بَذَلْتُ لَهَا، لَمَّا بَصُرْتُ بِهَا، — صَاعًا مِنَ الدُّرِ واليَاقُوتِ مَا ثُقِبَا  
> 4- فَاسْتَوْحَشَتْ، وَبَكَتْ فِي الدّنِّ قَائِلَةً: — «يَا أُمُّ وَيْحَكِ₄، أَخْشَى النّارَ واللَّهَبَا »  
> 5- فقُلْتُ:«لا تحْذَرِيه عِنْدَنا أبَدًا » — قَالَتْ:« وَلاَ الشّمْسَ!» قُلْتُ: «الحَرُّ قَدْ ذهبا»  
> 6- قَالَتْ:« فمَنْ خَاطِبِي هَذَا؟» فقُلْتُ « أنا» — قَالَتْ:« فَبَعْلِيَ؟» قُلْتُ:«الماءُ إنْ عَذُبَا»  
> 7- قَالَتْ:«لِقَاحِي؟» فقُلْتُ: «الثّلْجُ أبْرَدُه» — قَالَتْ:«فَبَيْتِي؟ فَمَا أَسْتَحْسِنُ الخَشَبَا»  
> 8- قُلْتُ:«القَنَانِيُّ، وَالأَقْدَاحُ، ولَّدَهَا — فِرْعوْن» قَالَتْ: «لقدْ هيّجتَ لِي طَرَبَا  
> 9- لا تُمْكِنَنِّي مِنَ العِرْبِيدِ₅ يَشْرَبُني، — ولاَ اللَّئِيمِ الَّذِي إِنْ شَمَّنِي قَطَبَا  
> 10- وَلاَ السِّفَالِ الَّذِي لاَ يَسْتَفِيقُ، وَلاَ — غِرِّ الشَّبَابِ، وَلاَ مَنْ يجْهلُ الأَدَبَا  
> 11- ولاَ الأَرْاذِلِ، إِلاَّ مَنْ يُوَقِّرُنِي — مِنَ السُّقَاةِ، وَلكِنْ اسْقِنِي العَرَبَا»  
> 12- يَا قهْوةً حُرِّمَتْ إِلاَّ عَلَى رَجُلٍ — أَثْرَى، فَأتْلَفَ فِيهَا المَالَ والنَّشَبا₆  

- `اعرف`, الشرح : 1 القهْوة, الخمرة, « لأنّ صاحبها يُقهى عن الطّعام أي تقلّ شهوته له », ou pour sa couleur · 2 الصّهباء, صفة مشبّهة, مذكّرها الأصهب : حُمرة أو شُقرة · 3 الرّطل, مقدار كأس كبير (sens retenu) ; اثنتا عشرة أوقيّة dans المحيط · 4 يا أُمُّ ويحك : le دنّ est la mère du vin, qui y demeure « كاستقرار الجنين في بطن أمّه » · 5 العربيد, صيغة مبالغة من عربد : السّكير السيّئ الخلق · 6 النّشب : العقار، وغيره.
- `فكّك` :
  > تنوّعت ا لضمائر في القصيدة، وشكّلت في جملتها مشهدا مداره الخمرة ( أنتَ- الخمرة)،  
  > (أنا- الخمرة)، (الخمرة- أنا)، وضّح عناصر ذلك المشهد، واذكر مواضيعها.  
- `حلّل` :
  > 1 - في البيتين الأوّلين صورتان متقابلتان: صورة الخاطب، وصورة '' العروس''، استخرجهما؛ مبرزا - من  
  > خلال الأساليب المعتمدة- موقف الشاعر منهما .  
  > 2 - يعكس الحوار الذي دار بين الخمرة والشّاعر مشهد خطوبة حقيقيّة، فيه الكثير من الشروط وانتهى  
  > أخيرا إلى القبول، ادرس بنية الحوار، واستخرج دلالة ما اشترطته الخمرة على أبي نواس.  
  > 3 - ما رأيك في تشخيص الخمرة، وفي ثورتها في الأبيات الأخيرة على أصناف أخرى من شاربيها؟  
  > 4 - لماذا يلحّ الشّاعر في القصيدة على الإنفاق في سبيل الخمرة؟  
  > 5 - افتُتِحت القصيدة بنداء وانتهت بنداء. ما دلالة ذلك؟  
  > 6 - ادرس إيقاعَ النصِّ الدّاخليَّ، ووضّح كيف أسهم في عمليّة إحياء الخمرة، وأنسنتها.  
- `قوّم` :
  > إن شعرت في هذه القصيدة بجمال يجذبك ويستهويك ، فهل لك أن تحدّده بالنّظر إلى اللّفظ والمعنى  
  > مُعَلِّلاً ذلك؟  
- `توسّع` :
  > في النّص خمرة شابّة، كَثُر خطّابها. وفي هذين البيتين خمرة قد عنست:  
  > قُلْنَا لَهَا : كَمْ لَهَا فِي الدَّنِّ مُذْ حُجِبَتْ ؟ — قَالَت : قَد اتُّخِذَتْ مِنْ عَهْدِ طَالُوتِ  
  > كَانَتْ مُخَبَّأَةً فِي الدَّنِّ، قَدْ عَنُسَتْ — فِي الأَرْضِ، مَدْفُونةِ فِي بَطْنِ تَابُوتِ  
  « فهل لك أن تذكر من معجم أبي نواس اسما للخمرة أو أكثر يرتبط بمفهوم الزّمن (زمن الطّبخ، ومكوثها في الدّنّ). »
- `إضاءات` — **ويح / ويل · الجملة المختزلة** :
  > * ويحك: ويْح: كلمة ترحّم وتوجّع؛ وقد تأتي بمعنى المدح والتعجّب، وهي منقلبة من «ويلٌ»، تقول: ويْحٌ  
  > لزيْدٍ ( مبتدأ نكرة ، وخبر)، كقوله تعالى: ﴿ويلٌ لِلْمُصَلِّينَ الَّذِينَ هُمْ عَنْ صَلاَتِهِمْ سَاهُونَ﴾ وتقول: ويحًا،  
  > وويْلاً؛ ورفعها - إذن- على الابتداء، ونصبها بإضمار فعل كأنّك قلت: ألزمه اللّه ويْحاً، أو ويْلا.  
  > * ولا الشّمسَ: جملة مختزلة، وأصلها: ولا أحذرُ الشّمسَ! ويكثر الاختزالُ في الحوار خاصّة.  
- `شذرات` — jugements sur **أبي نواس** : البُحْتُريّ, « لو قُسّم إحسان أبي نواس على جميع النّاس لَوَسِعَهُم » ; النظّام, « لقد جُمِعَ لهُ الكلامُ فاختار أحسنَهُ » ; الجاحظ, « ما رأيت أعلم باللّغة، ولا أفصح لهجة مع حلاوة ومجانبة الاستكراه منه ... وإنّ شعره يصل إلى القلب بغير إذْن ». أبو العتاهية lui enviait ce vers :
  > لا تَرْجِعُ النَّفْسُ عَنْ غيِّهَا — مَا لَمْ يَكُنْ مِنْهَا زَاجِرُ  
  et ces vers de زهد :
  > وَمَا النَّاسُ إلاّ هَالكٌ وابنُ هالِكٍ — وَذُو نسَبٍ في الهَالكِينَ عَرِيقْ  
  > إذَا امْتَحَنَ الدُّنيَا لبيبٌ تكَشّفَتْ — لَه عن عدوٍّ في ثيابِ صَدِيقٍ  
  (ابن عبد ربّه, العقد الفريد)

**Texte 10 — « لأَشربَنَّ بكَأْسِ المَوْتِ »** · auteur **أبو العتاهية** · mètre **(من البسيط)** · **10 vers** · référence : « ديوان أبي العتاهيّة، دار صادر، بيروت 1998، ص 225–226 » · **p.135–137**.

- `تمهيد` (محمود المسعدي, مجلّة « المباحث », عدد 12, مارس 1945) :
  > «.. يرجع بك أبو العتاهيّة وتزهّده لا إلى معاني الجمود النّفسانيّ والوعظ القرويّ والحِكَم العاميّة بل إلى معنى  
  > مأساة النّفس الطّموح الطّموع، والتّطلّع الذي لا يقف والجوع الذي لا يسكن، والظمأ الذي لا يشفى، إلى  
  > معنى من معاني المأساة البشريّة العامّة، إلى الأدب، والأدب مأساة أو لا يكون ..»* وفي هذه القصيدة صورة  
  > من مأساة أبي العتاهيّة، ومن يقظة العقل أمام فاجعة الموت.  
- Poème :

> 1- مَنْ نَافَسَ النَّاسَ لَمْ يَسْلَمْ مِنَ النَّاسِ — حَتَّى يُعَضَّ بِأنْيَابٍ وَأضْرَاسِ  
> 2- لاَ بَأسَ بِالمَرْءِ، إِنْ صَحَّتْ سَرِيرَتُهُ — مَا النَّاسُ إلاّ بِأهْلِ العِلْمِ والنَّاسِ  
> 3- كاسَ₁ الأُلَى، أَخَذُوا للْموْتِ عُدَّتَهُ — وما المُعِدُّون للدُّنْيَا بِأكْيَاسِ  
> 4- حتَّى مَتَى، وَالمَنَايَا لِي مُخَاتِلَةٌ — يَغُرُّني فِي صُرُوفِ الدّهْرِ وَسْواسِي؟  
> 5- أيْنَ المُلوكُ الَّتِي حُفّتْ مَدَائِنُها — دُونَ المَنَايَا بِحُجَّابٍ وحُرَّاسِ؟  
> 6- لَقَدْ نَسِيتُ، وَكَأْسُ المَوْتِ دَائِرَةٌ — فِي كَفِّ لاَ غَافِلٍ عَنْهَا وَلاَ نَاسِ  
> 7- لأَشْرَبنَّ بِكَأْسِ المَوْتِ مُنْجَدِلاً₂ — يَوْمًا كمَا شَرِبَ المَاضُونَ بِالكَاسِ  
> 8- أصْبَحْتُ ألَعَبُ، وَالسَّاعَاتُ مُسْرِعَةٌ — يُنْقِصْنَ رِزْقِي، وَيَسْتقْصِينَ₃ أَنْفَاسِي  
> 9- إِنِّي لأَغْتَرُّ بِالدّنْيَا، وَأرفَعُهَا — مِنْ تَحْتِ رِجْليَّ أَحْيَانًا إِلَى رَاسِي  
> 10- مَا اسْتَعْبَدَ المَرْءَ كَاسْتِعْبَادِ مَطْمَعِهِ — وَلاَ تَسَلَّى بِمِثْلِ الصَّبْرِ وَالبَاسِ  

- `اعرف`, الشرح : 1 كاس يكيس كيْسا وكِياسَة : كان ذا عقل وفطنة ; ici, les anciens qui se sont préparés à la mort · 2 منجدلا, sur le patron de l'اسم الفاعل de انجدل ; « تفيد الزيادة في الفعل **المطاوعة** : جدله فانجدل » ; الجديلة : الأرض · 3 يستقصين, استقصى المسألةَ : بلغ الغاية في البحث عنها.
- `فكّك` :
  > في القصيدة انتقال من العامّ إلى الخاصّ ومن الاعتبار إلى الإقرار. هل لك أن تعتمد ذلك الانتقال في تقطيع  
  > النّصّ، مبرزا العلاقات التي تربط بين هذين المقطعين، محدّدا موضوعيهما ؟  
- `حلّل` :
  > 1 - انفتحت القصيدة بالحكمة وانتهت بها، ادرسها وبيّن أثرها في بنية النّصّ.  
  > 2- في القصيدة أزمنة مختلفة. استخرج القرائن الدالّة عليها، ووضّح دلالاتها.  
  > 3- لئن بدأت القصيدة هادئة، فإنّها سرعان ما تحوّلت إلى الاضطراب. فما سبب ذلك ؟ وهل أثّر ذلك  
  > الاضطراب في الأسلوب؟  
  > 4- استخرج من النصّ أهمّ الصّور الشّعريّة وادرسها.  
  > 5- في النّص جملة من الإيقاعات: إيقاع الحكمة وإيقاع الموت وإيقاع النّفس. تبيّن ذلك، موضّحا  
  > الأصوات والتراكيب والصّور التي نهضت عليها.  
- `قوّم` :
  > * ما رأيك في لغة هذه القصيدة؟ وما مقصد الشّاعر من اعتماد تلك اللّغة؟  
  > * هل تجد في هذا النّصّ بعض ما أشار إليه محمود المسعدي في التّمْهِيد؟  
- `توسّع` : chercher les échos, dans le poème, de **طرفة بن العبد** :
  > أَرَى المَوتَ يَعْتَامُ الكِرامَ ويصْطَفِي — عَقِيلَةَ مَال الفَاحِشِ المُتَشَدِّدِ  
  > أَرَى العَيْشَ كَنْزًا نَاقِصًا كُلّ لَيلَةٍ — ومَا تَنقُصُ الأَيّامُ والدّهْرُ يَنْفَدِ  
  > لعمرُكَ إِنَّ الموْتَ مَا أَخْطَأَ الْفَتَى — لكَالطِّوَلِ المُرْخَى وَثِنْيَاهُ باليَدِ  
  et de **زهير بن أبي سُلمى** :
  > رَأَيْتُ الْمَنَايَا خَبْطَ عَشْوَاءَ مَنْ تُصبْ — تُمِتْه، ومن تُخطئْ يُعمّرْ فَيَهْرَمِ  
  > وَمَنْ لَمْ يُصَانِعْ فِي أُمُورٍ كَثِيرَةٍ — يُضَرَّسْ بِأَنْيَابٍ، وَيُوطأْ بِمَنْسَمِ  
  « هلْ تجد أصداء لهذه الأبيات في قصيدة أبي العتاهيّة؟ علّل جوابك. » Puis, sur le v.5 : « في هذا البيت معنى لآية قرآنيّة. هل تذكره؟ » (le verset n'est pas donné).
- `إضاءات` — deux analyses en schéma (p.137) :

| لأشْرَبنّ | ∅ | بكأسِ الموْتِ | منْجَدِلا | يوْمًا | كما شَرِبَ الماضون بالكاسِ |
|---|---|---|---|---|---|
| مركّب فعليّ | فاعل | مركّب حرفيّ : مفعول به | مفردة : حال | مفردة : م. فيه | مركّب حرفيّ : مفعول مطلق |

  ⇒ **جملة فعليّة مركّبة**.

| ما استعبَدَ | المرءَ | ∅ | كاسْتعبادِ مطْمَعِه |
|---|---|---|---|
| مركّب فعليّ | مفردة : مفعول به مقدّم | فاعل | مركّب حرفيّ : مفعول مطلق |

  ⇒ **جملة فعليّة بسيطة**.
- `شذرات` (نوادر الشّعراء) : l'avarice de أبي العتاهية. Deux pains par jour à son serviteur : « من لم يكفه القليل لم يكْفه الكثير » ; il l'enterre dans un drap usé : « إنّه يصير إلى البلى، والحيّ أولى بالجديد من الميّت » — « فلقد عوّدته الاقتصاد حيّا وميتا! »

**Texte 11 — « وذَاتِ دَلٍّ »** · auteur **بشّار بن برد** · mètre **(من البسيط)** · **16 vers** · référence : « الديوان، الجزء 4 ص 216–219، تحقيق الشيخ محمّد الطاهر بن عاشور، أفريل 1976 » · **p.138–140**.

- `تمهيد` (الأغاني) : بشّار assiste chez un ami (de la descendance de سليمان بن عليّ بن عبد اللّه بن عبّاس) au chant d'une قينة, qui lui demande : « أحبّ أن تذكر يومنا هذا في قصيدة ولا تذكر اسمي ولا اسم سيّدي ».
- Poème :

> 1- وذَاتِ دَلٍّ كَأَنّ البَدْرَ صُورَتُهَا — بَاتَتْ تُغنِّي عَمِيدَ₁ القَلْبِ سَكْرَانَا  
> 2- « إِنّ العُيُونَ الَّتِي فِي طَرْفِهَا حَوَرٌ — قتَلْنَنَا، ثُمّ لَمْ يُحْيِينَ قَتْلاَنَا»  
> 3- فقُلْتُ:أحْسنْتِ، يَا سُؤْلِي، ويَا أَمَلِي — فَأَسْمِعِينِي، جَزاكِ اللّهُ إِحْسَانَا:  
> 4- « يَا حَبّذَا جَبَلُ الرَّيانِ مِنْ جَبَلٍ — وَحَبّذَا سَاكِنُ الرَّيّانِ مَنْ كَانَا»  
> 5- قَالَتْ: فَهَلاّ، فَدَتْكَ النّفْسُ، أَحْسَنَ مِنْ — هَذا لِمَنْ كَانَ صَبَّ القَلْبِ، حَيْرَانَا  
> 6- « يَا قَوْمُ أُذْنِي لِبَعْضِ الحَيِّ عَاشِقَةٌ — والأذْنُ تَعْشقُ قَبْلَ العَيْنِ أَحْيَانَا»  
> 7- فقُلْتُ: أحْسنْتِ، أَنْتِ الشَّمْسُ طَالِعَةً — أضْرَمْتِ فِي القَلْبِ والأَحْشَاءِ نِيرَانَا  
> 8- فَأَسْمِعِينِي، صَوْتًا مُطْرِبًا هَزَجاً — يَزِيدُ صَبًّا مُحِبًّا فِيكَ أَشْجَانَا:  
> 9- «يَا لَيْتَنِي كُنْتُ تُفَّاحًا مُفَلَّجَةً₂ — أَوْ كُنْتُ مِنْ قُضُبِ الرَّيْحَان رَيْحَانًا  
> 10- حَتَّى إِذَا وَجَدَتْ رِيحِي، فَأَعْجَبَهَا — وَنَحْنُ فِي خَلْوَةٍ، مُثِّلْتُ إنْسَانًا »  
> 11- فَحَرَّكْتُ عُودَهَا، ثُمَّ انْثَنَتْ طَرَبًا — تشْدُو بِهِ، ثُمَّ لاَ تُخْفِيهِ كِتْمَانًا  
> 12- « أَصْبَحْتُ أَطْوَعَ خَلْقِ اللَّهِ كُلِّهِمِ — لأَكْثَرِ الخَلْقِ لِي فِي الحُبِّ عِصْيَانًا»  
> 13- فَقُلْتُ: أَطْرَبْتِنَا يَا زَيْنَ مَجْلِسِنَا — فَهَاتِ، إِنَّكِ بِالإِحْسَانِ أَوْلانَا:  
> 14- « لَوْ كُنْتُ أَعْلَمُ أَنَّ الحُبَّ يَقْتُلُنِي — أَعْدَدْتُ لِي قَبْلَ أَنْ أَلْقَاكِ أَكْفَانَا »  
> 15- فَغَنّتِ الشَّرْبَ صَوْتًا مُؤْنِقاً₃ رَمَلاً₄ — يُذْكِي السُّرُورَ، وَيُبْكِي العَيْنَ أَلْوَانَا  
> 16- « لاَ يَقْتُلُ اللَّهُ مَنْ دَامَتْ مَوَدَّتُهُ — وَاللَّهُ يَقْتُلُ أَهْلَ الغَدْرِ أَحْيَانا»  

- `اعرف`, الأماكن : جبل الرّيان, en pays de طَيْء, le plus haut des monts de أجإ (nord de la péninsule arabique).
- `اعرف`, الشرح : 1 عميد, فعيل بمعنى مفعول : الشّديد الحزن ; من غلبه العشق وهدّه · 2 مفلّجة, اسم مفعول من فلّج : coupée en morceaux pour exhaler son parfum · 3 المؤنق (var. مُونقا), اسم فاعل من آنق : أعجب وأطرب · 4 الرّمل (v.15) et الهزج (v.8) : ici « **ضربان من لحون الغناء، وأصواته** » (أحمد التيفاشي, متعة الأسماع في علم السماع), « وليسا البحرين المعروفين من بحور الشّعر ».
- `فكّك` :
  > غنّت الجارية صوتين: صوتا من القديم ( أبيات جرير)، وصوتا من الحديث ( أبيات بشّار). حدّدهما،  
  > ووضّح كيف تمّ الانتقال من الصّوت الأوّل إلى الثّاني.  
- `حلّل` :
  > 1 - قامت القصيدة على الأحوال والأقوال والأعمال. استخلصها وبيّن دورها في بناء النّصّ.  
  > 2- سيطر على النّص النّداء، استخرجه وادرس دلالته.  
  > 3- تصاعد نسق الغناء في هذا المجلس. وضّح ذلك،وبيّن أثره في المغنيّة وفي الشّاعر.  
  > 4- ادرس الصّور الشّعريّة في هذه القصيدة، وبيّن ما فيها من طرافة.  
  > 5- في الكثير من أبيات القصيدة مقوّمات إيقاعيّة جعلتها صالحة للغناء. توضّحهَا وبيّن دورها في الإغراء بهذا  
  > النّوع الجديد من الشّعر.  
- `قوّم` :
  > في هذا النّص يحاور بشّارٌ بنُ بردٍ القديمَ ( من خلال نموذج جرير). وضّح أدواته في ذلك مبديا رأيك في  
  > تلك المحاورة.  
- `توسّع` :
  > * ما هي الفروق الدلاليّة بين العمْدِ،، والعِشْقِ، والكَلَفِ، والميلِ، والحبِّ ، والغرامِ، والصَّبابةِ، والجَوَى،  
  > والهُيَامِ... رتّبها حسب درجة حِدَّتِهَا الْعَاطِفِيَّةِ من الأقوى إلى الأضعف.  
  > * حلّلْ هذا البيت تحليلا نحويّا تامّا.  
  > لا يقتُلُ اللّهُ مَنْ دَامَتْ مَودَّتُهُ — واللّهُ يقتُلُ أهلَ الغدْرِ أحْيَانَا  
- `إضاءات` — **التضمين** : les v.2 et v.4 du poème sont de **جرير**, éloge de عبد الملك بن مروان dont voici le مطلع (« طُوِّعَتُ » [sic]) :
  > «بَانَ الخَليطُ، ولو طُوِّعَتُ مَا بَانَا — وَقطَّعُوا منْ حِبَال الوَصْلِ أقْرَانَا»  
  > ضمّنهما بشّار نصّه، وأقام عليهما محاورته للقديم، وبيت: «إنّ العيون...» تعتبره المدوّنة النقديّة القديمة  
  > أغزل بيت. والتضمين : هو استعارة الشاعر الأنصاف والأبيات من غيره، وإدخالها في أثناء أبيات  
  > قصيدته.  
- `شذرات` (الأغاني) : برد, père de بشّار, potier (طيّان) : « ما رأيت مولودا أعظم بركة منه ».

### p.141 — « كيف أدرس الإيقاع »

**مدخل**

> يعدّ الإيقاع أهمّ مكوّنات النصّ الشعريّ قديمه وحديثه، وهو الذي يجعله أقرب الأجناس  
> الأدبية إلى الموسيقى، ولا أدلّ على ذلك من كون بعض القصائد والموشحات كانت تغنّى  
> فيطرب لها السامعون. ولئن كانت القصيدة التقليدية قائمة على إيقاع موحّد أساسه البحور  
> الخليليّة، فإنّ رياح التجديد بدأت تهبّ مع ما استحدثه شعراء القرن الثاني من أراجيز  
> ومسمّطات وما ابتدعه الأندلسيّون من موشّحات. ثمّ ما ظهر في الشعر العربيّ الحديث ابتداء  
> من الرومنطيقيين وشعراء التفعيلة ثمّ أنصار قصيدة النثر. واستنادا إلى ذلك يمكن القول إنّ كلّ  
> عروض إيقاع، وليس كلّ إيقاع عروضا.  

Encadré sous le مدخل : « الإيقاع < العروض » (le rythme englobe la métrique).

**مظاهر الإيقاع في النّصّ الشّعري**

| المستوى | مظاهره |
|---|---|
| المستوى الصوتيّ | بنية الأصوات + أجراس الحروف + التكرار + الترديد |
| المستوى الصرفيّ | اعتماد صيغ صرفيّة محدّدة (صفات مشبهّة + صيغ مبالغة....) |
| المستوى التركيبيّ | انتخاب الشاعر تراكيب نحويّة بعينها وتكرارها في مواضع معيّنة من النصّ |
| المستوى البلاغيّ البديعيّ | الجناس + السجع / الترصيع + الازدواج. الطباق + التورية |
| المستوى العروضيّ | اعتماد أوزان معيّنة والتزام ما يطرأ على تفعيلاتها من تغييرات. أو تنويع الأوزان في قصيدة واحدة |
| نظام التقفية | التزام نظام القافية الموحّدة. أو تنويع نظام التقفية بتغيير أواخر الكلم بصفة دوريّة يضبطها الشاعر |

**وظائف الإيقاع** (huit cases) : مشاكلة اللّفظ للمعنى · مضاعفة الطّاقة التخييليّة · تكثيف طاقات النصّ الإبلاغيّة · المناسبة بين المباني والمعاني والمغاني · مساعدة المنصت على التذكّر والحفظ · إطراب السامع والقارئ · بيان منشئ النصّ قدرته على التجديد والابتداع · إثارة عواطف المتلقّي.

### نصوص مختارة — 3 — مواقف من الحياة والموت (p.142–156)

**Texte 12 — « المنايا تَجُوسُ كُلَّ البِلادِ »** · auteur **أبو العتاهية** · mètre **(من الخفيف)** · **13 vers** · référence : « ديوان أبي العتاهيّة، دار صادر، بيروت 1998، ص 131–133 » · **p.143–145**.

- `تمهيد` :
  > قال الشّاعر الجاهليّ: « لقد أفسد الموتُ الحياة »، ورأى أبو العتاهيّة: أنّه هدم كلّ لذّة، وأفسد كلّ متعة. ولم  
  > يبق من مهرب منه سوى إليه، ليفكّر في كلّ تجلّياته: فكّر في ما فعله بالأوائل من الأنبياء والسّادات اعتبارا،  
  > و بما سيفعله به استشرافا، فكانت الحيرة، وانتشر الخوف والقلق، وانتهى من كلّ ذلك إلى حقيقة كليّة: حتميّة  
  > الموت، وبؤس المنزلة البشريّة في هذا الوجود.. وهو ما تلخّصه هذه القصيدة.  
- Poème (v.2, 3, 4 et 11 : mot coupé à la césure, vers مدوّر) :

> 1- المَنَايَا تَجُوسُ₁ كُلَّ البِلاَدِ — وَالمَنَايَا تُبِيدُ كُلَّ العِبَادِ  
> 2- هَلْ تَذَكَّرْتَ مَنْ خَلاَ مِنْ بَنِي سَا — سانَ أَرْبَابِ فَارِسَ وَالسَّوَادِ؟  
> 3- أيْنَ دَاوُدُ؟ أَيْن، أَيْنَ سُلَيْمَا — نُ، المَنِيعُ الأَعْرَاضِ وَالأَجْنَادِ؟₂  
> 4- رَاكِبُ الرِّيحِ، قَاهِرُ الجِنِّ والإِنْـ — ـسِ، بِسُلْطَانِهِ، مُذِلُّ الأَعَادِي  
> 5- وَرَدُوا كُلُّهُمْ حيَاضَ المنايا — ثُمَّ لَمْ يَصْدِرُوا₃ عَنِ الإِيرَادِ  
> 6- كَمْ، وَكَمْ فِي القُبُورِ مِنْ أَهْلِ مُلْكٍ — كَمْ، وَكَمْ فِي القُبُورِ مِنْ قُوَّادِ  
> 7- كَمْ، وَكَمْ فِي القُبُورِ مِنْ أَهْلِ دُنْيَا — كَمْ، وَكَمْ فِي القُبُورِ منْ زُهَّادِ  
> 8- لوْ بذَلْتُ النُّصْحَ الصّحيحَ لنفْسي — لمْ تَذُقْ مُقْلَتَايَ طَعْمَ الرُّقادِ  
> 9- لَوْ بَذَلْتُ النُّصْحَ الصَّحِيحَ لِنَفْسِي — هِمْتُ أُخْرَى الزَّمَانِ فِي كُلِّ وَادِ  
> 10- بُؤْسَ لِي بُؤْسَ، مَيِّتًا يَوْمَ أُبْكَى — بَيْنَ أَهْلِي، وَحَاضِرِ العُوَّادِ  
> 11- كَيْفَ أَلْهُو؟ وَكَيْفَ أَسْلُو، وَأَنْسَى المـ — ـوْتَ، وَالمَوْتُ رَائِحٌ، وَغَادِ  
> 12- أيُّهَا الوَاصِلِي سَتَرْفُضُ وَصْلِي — عَنْكَ، لَوْ قَدْ أُذِقْتَ طَعْمَ افْتِقَادِي  
> 13- يا طَوِيلَ الرُّقَادِ، لَوْ كُنْتَ تَدْري — كُنْتَ مَيِّتَ الرُّقَادِ، حَيَّ السُّهَادِ  

- `اعرف`, الأعلام : **بنو ساسان**, dynastie perse issue de ساسان, « أحَدِ كهنة الآلهة آناهيتا » (226–661 م), fondée par أردشير الأوّل ; rois célèbres : شابور الأوّل، شابور الثّاني، كسرى أنو شروان · **داود** (vers 1010–980 ق.م), père de سليمان, auteur attribué du سِفْر المزامير · **سليمان**, dont le nom est synonyme de sagesse.
- `اعرف`, الشرح : 1 يجوس, داروا بين الدّيار « وطلبوا ما فيها بالحرص والاستقصاء » · 2 الأجناد (الجنْد، الجنود), pluriels de جنديّ · 3 يصدروا, صدَر عن مورد الماء : رجع عنه ; contraire : الوارِد, الآتي إلى الماء.
- `فكّك` :
  > تقوم القصيدة على مقطعين. تبيّن حدودهما، وعللّ ذلك، واذكر لكلّ مقطع عنوانا.  
- `حلّل` :
  > 1 - القصيدة تفصيل للبيت الأوّل. وضّح ذلك، مبيّنا أثره في بنية النّصّ.  
  > 2 - ما هي الحقيقة التي يقرّرها الشّاعر في الأبيات الأولى من القصيدة؟ وكيف احتجّ لها؟  
  > 3 -في النّص مراوحة بين التفصيل والإجمال، وبين عالم الآخر وعالم الأنا. ادرسها وبيّن أهمّ دلالاتها.  
  > 4 - ما قيمة تَكرار الألفاظ، والصّيغ، والتراكيب في بناء الإيقاع الداخليّ للنّصّ؟ عللّ جوابك.  
  > 5 - ما هي الصّور التي أسندها الشّاعر إلى الموت في هذه القصيدة؟ وهل أثّر ذلك التصوّر في موقفه من  
  > الحياة؟ برّر إجابتك.  
  > 6 - اعتمد الشّاعر في تبليغ خطابه على لغة قريبة سهلة. فما مقصَدُهُ من هذا الاختيار؟ وهل تراه وُفّق  
  > في عطف القلوب على مواقفه ونُصْحه؟  
- `قوّم` :
  > * ما رأيك في الجوّ النّفسي الذي يسود القصيدة؟ وهل خدم غايات الشّاعر؟  
  > * لماذا يحرص الشّاعر في زهديّاته على استشراف تجربة الموت؟ وهل توافقه هذه القناعة ؟ علّل رأيك.  
- `توسّع` :
  > * تتقاطع في القصيدة عدّة نصوص. حاول تبيّنها وردَّها إلى مصادرها؟  
  > * وردت في النّص هذه العبارة : «الواصليّ»: فهل لك أن توضّح ممّا رُكّبت؟  
- `إضاءات` (v.6) — **كم الخبريّة وكم الاستفهاميّة** :
  > كم في هذا البيت هي كم الخبريّة، ومعناها كثير: نقول: كم في القُبور أهلِ مُلْكِ (بإضمار من)، أو من أهْل  
  > مُلْكِ (بإظهارها)، [ من أهل مُلك، من قوّاد]: تمييز كم الخبريّة...؛ وتأتي كم استفهاميّة بمعنى أيّ عدد؟  
  > نحو: كم قائدًا في المقبرة؟ والجواب مثلا: في المقبرة عشرون قائدا: [ في المقبرة : مركّب بالجرّ خبر مقدّم]؛  
  > [عشرون قائدا: مركّب بالتمييز (مميّز، وتمييز): مبتدأ مؤخّر] .  
- `شذرات` (الأغاني, d'après مخارق) — **adieu au chant et au vin** : أبو العتاهية passe une dernière journée à écouter مخارق chanter ses vers, dont :
  > أحْمدُ قالَ لِي، وَلَمْ يدْر مَا بِي — أَتُحِبّ الغَدَاةَ عُتْبةَ حَقَّا ؟  
  Il pleure, fait briser le vin et les instruments, se lave, met « ثيابا بيضا من صوف » et dit adieu ; malade, il refuse de revoir le chanteur : « إنْ دخلْتَ إليّ جدّدت لي حُزنا، وتاقت نفسي من سماعك إلى ما قدْ غلبْتُها عليْه ».

p.146 : page d'image, avec le v.10 du texte 13.

**Texte 13 — « هَذَا العَيْشُ لا خِيَمُ البَوادِي »** · auteur **أبو نواس** · mètre **(من الوافر)** · **11 vers** · référence : « ديوان أبي نواس، خمريّات أبي نواس، ص 41–43، عليّ نجيب عطويّ، دار مكتبة الهلال بيروت، ط 1، 1986 » · **p.147–149**.

- `تمهيد` :
  > تحوّلت الخمْرة في شعر أبي نواس من مجرّد لذّة عابرة، أو ممارسة رتيبة، إلى مذهب في الحياة، واجه به الشّاعر  
  > العدم، وعوالم الجدب والقحط، وأنشأ بواسطته مشهد الحضارة الجديدة. وهو ما تجلو بعض معالمه هذه  
  > القصيدة.  
- Poème :

> 1- دَعِ الأطْلالَ تَسْفِيهَا الجَنُوبُ₁ — وَتُبْلِي عَهْدَ جِدَّتِهَا الخُطُوبُ  
> 2- وخلِّ لِرَاكِبِ الوَجْناءِ₂ أرْضًا — تخُبُّ بِهَا النَّجِيبَةُ، والنّجيبُ  
> 3- ولا تأْخُذْ عنِ الأعْرابِ لهْوًا — ولا عيْشاً، فعَيشُهُمُ جَدِيبُ  
> 4- دعِ الألْبانَ يشْربُها رِجَالٌ — رَقِيقُ العَيشِ، بَيْنَهُمُ غَرِيبُ  
> 5- فَأَطْيبُ مِنْهُ₃ صَافيَةٌ شَمُولُ₄ — يَطُوفُ بِكَأْسِهَا سَاقٍ أَدِيبُ  
> 6- أَقَامَتْ حِقْبَةً فِي قَعْرِ دَنٍّ — تَفُورُ ومَا يُحَسُّ لَهَا لَهِيبُ  
> 7- تَمُدُّ بِهَا إِلَيْكَ يَدَا غُلامٍ — أغنَّ، كَأَنّهُ رَشَأٌ₅ رَبِيبُ  
> 8- يَكَادُ مِنَ الدَّلالِ، إذَا مَا تَثَنَّى — عَلَيْكَ،ومِنْ تَسَاقُطِهِ، يَذُوبُ  
> 9- فَهَذَا العَيْشُ لا خِيَمُ البَوَادِي — وَهَذَا العَيْشُ لا اللَّبَنُ الحَلِيبُ  
> 10- فَأيْنَ البَدْوُ مِنْ إيوانِ كِسْرَى — وَأيْنَ مِنَ المَيَادِينِ الزُّرُوبُ؟₆  
> 11- أَعَاذِلَتِي اقْصُرِي عَنْ بَعْضِ لوْمِ — فَرَاجِي تَوْبَتِي عِنْدِي يَخِيبُ  

- `اعرف`, الشرح : 1 تسفيها الجنوب, سفى الرّيحُ الترابَ : أطارته وفرّقته ; الجنوب, le vent du sud · 2 الوجناء, صفة مشبّهة على وزن فعلاء : النّاقة القويّة الشّديدة · 3 « فأطيبُ منه » : le pronom renvoie à الحليب, dans un vers antérieur supprimé (« إذا راب الحليب... ») · 4 شمول, « صيغة مبالغة على فعول » : الخمرة الباردة, qui « تجمع شمل شاربيها » · 5 رشأ, ولدُ الظبية · 6 الزروب / الزرائب, singulier زريبة : المكان الذي تأوي إليه الغنم.
- `فكّك` :
  > صاغ الشّاعر قصيدته على الانتقال من الإنشاء إلى الخبر. وضّح ذلك، ثمّ بيّن دور ذلك الانتقال في بناء  
  > النّصّ.  
- `حلّل` :
  > 1 - في النّص إحالة من جديد على الوقفة الطلليّة. حدّدها مبيّنا موقف الشّاعر منها معتمدا في ذلك دراسة  
  > المعجم.  
  > 2 - تواترت الأساليب الإنشائيّة في القصيدة، ادرسها وبيّن فيم وظّفها الشّاعر.  
  > 3 - في القصيدة مقابلة بين عالمين ونمطي عيش. وضّح ذلك مبرزا طريقة الشاعر في تأثيثهما ومقاصده  
  > من ذلك.  
  > 4 - ما هي الظواهر الصّوتيّة والتركيبيّة التي وظّفها الشّاعر لبناء إيقاع القصيدة؟ إلى أيّ حدّ أسهم الإيقاع  
  > في إبراز حالة المتكلّم النفسيّة ومواقفه؟  
  > 5 - هل ترى البيتين الأخيرين يلخّصان بشكل مكثّف جميع ما جاء في كامل القصيدة من مواقف ومن  
  > مقاصد؟ علّل إجابتك.  
  > 6 - تكشف القصيدة عن مذهب صاحبها في الحياة. ما ملامح هذا المذهب؟  
- `قوّم` :
  > هل ترى في لغة القصيدة موقفا من لغة « الأعراب»؟ أيّد رأيك بمقارنة لغة هذه القصيدة بما قرأت من شعر  
  > جاهليّ وعلّل إجابتك.  
- `توسّع` :
  > * استخرج من النّص الصّيغ الصرفيّة التي وُصف بها السّاقي، ووضّح دلالتها.  
  > * في البيت الثاني وصفت الناقة مرّة بالوجناء، وأخرى بالنّجيبة. فما الفرق بين الوصفين؟ وهل وفّق الشّاعر  
  > في توظيف الوصفين؟ علّل إجابتك.  
- `إضاءات` — **معاني « لا »** :
  > * لا تأْخُذْ (لا الناهية)، لا عيْشًا(جملة مختزلة: لا تأخُذ عليهم عيشًا) .  
  > لا: تكون نافية ولها أربعة معان: أن تكون نافية للجنس «لا رجلَ في الدّار»، أن تعمل عمل ليس «لا خِيَمُ  
  > البوادي»، أن تكون للعطف «جاء زيد لا عمر»، أن تكون حرف جواب مناقض لنعم «هل جاء؟ لا». وقد  
  > تكون للطّلب، وتسمّى لا النّاهية، وتختصّ بالدخول على المضارع فتجزمه مثل: «لا تأخُذْ»، وتأتي بغرض  
  > تقوية الدلالة، مثل « ما منعك أن لا تقوم».  
  > * [هذا العيشُ] : مبتدأ - [لا خيمُ البوادي]: خبر  
- `شذرات` : (a) ابن منظور, أخبار أبي نواس : « لا أكاد أقول شعرا جيّدا حتّى تكون نفسي طيّبة، وأكون في بستان مونق ». (b) **الهجوم على الغرض دون نسيب** (ابن رشيق, العمدة, ج 1 ص 406) : le poète qui « يهجم على ما يريده مكافحة » ; « أوّل من فتح هذا الباب وفتّق هذا المعنى أبو نوّاس بقوله » :
  > لاَ تَبْكِ لَيْلَى ولاَ تَطْرَبْ إِلَى هِنْدِ — واشْرَبْ عَلَى الْوِرْدِ مِنْ حَمْرَاءَ كَالوَرْدِ  
  et ce vers, pour الحاتميّ « أفضل ابتداء صنعه شاعر من القدماء والمحدثين » :
  > صفةُ الطُّلُولِ بَلاَغَةُ الفَدْمِ — فَاجْعَلْ صِفَاتَكَ لابْنَةِ الْكَرَمِ.  

### p.150 — « كيف أقرأ : غرض الهجاء »

**حدّ غرض الهجاء**

> الهجاء من قولهم : هجا فلانٌ فلانًا يهجوه هجوا وهجاء وتهجاء أي عدّد معايبه ووقع فيه وشتمه،  
> فهو (هاجٍ) والآخر (مهجوّ). وإذا كان المدح تفصيل المناقب والإشادة بالمحامد، فإنّ الهجاء نقيضه  
> ومقابله، إذ يعمد الهاجي إلى تتبّع مثالب المهجوّ فيعدّدها ويكشفها، ويجوز للهاجي أن يتغزّل في  
> رأس مهجيّته،إذا قدّم بين يدي الهجاء فخرا أو مديحا، وقد دأب على ذلك الشعراء وعليه أجمعوا.  

**مكوّنات غرض الهجاء**

| أهمّ المعاني الهجائيّة | أهمّ الصّور والصّفات |
|---|---|
| الخرق والحمق | – تشبيه المهجوّ بالصبيان والأنعام.<br>– بيان فساد التدبير وسوء الرأي.<br>– الاستعانة بغير ذوي الحلم من السفهاء. |
| الغدر والجبن | – تشبيه أمانته بخرافات الضبّ والغراب وغيرهما.<br>– استعارة صور النعامة والصّرد وصغار الظباء لبيان جبن المهجوّ واسترسال جزعه عند كلّ حادثة. |
| الوضاعة والبخل | – بيان فحش المهجوّ وحرصه على الجمع والمنع.<br>– استعارة صور النمل ودقيق الحشرات لبيان حرصه على صون المال والمتاع. |
| خمول النّسب والذّكر | – بيان خمول ذكره وعدّ قبيلته نكرة عند النسّابين.<br>– التشكيك في صراحة نسبه بإحالة السامع على صور الهوامّ ووضيع الحيوان. |
| تهيّب الحروب والوقائع | – بيان خوف المهجوّ من الموت وحرصه على الحياة.<br>– تصوير جهله بحمل السلاح واكتفائه بمجالسة نساء القبيلة وصبيانها.<br>– بيان إقباله على الغنائم عند النصر وتثاقله على المغارم عند الهزيمة.<br>– تفضيله الفرّ على الكرّ. |
| المسارعة إلى الرّذائل والتباطؤ عن الفضائل | – بيان فساد العنصر والمعدن من خلال إجراء أوصاف تكشف تعلّق المهجوّ بما يسيء وبعده عمّا يجْمل لطبعٍ وجبلّةٍ رُكِّبا فيه. |

**وظائف غرض الهجاء**

| الوظيفة التّوثيقيّة | الوظيفة الاجتماعيّة | الوظيفة القيميّة الرّمزيّة | الوظيفة التّأثيريّة |
|---|---|---|---|
| تخليد المثالب الفرديّة والجماعيّة | الحطّ من شأن المهجوّ + بناء تراتبيّة قبليّة وطبقيّة | ضرب الأمثلة عن الرذائل بنماذج بشريّة احتفظت كتب الأمثال ببعض أخبارها | إغراء الناس بازدراء المهجوّ وحملهم على امتهانه |

⚠️ Aucun des quinze textes choisis n'est une هجائيّة : la ورقة est le seul exposé de fond. Appuis dans le chapitre : p.102 (الهجاء « أوّل غرض نظم فيه بشّار »), p.103 (vers contre ديسم), p.110 (l'enfant بشّار et ses victimes), p.168 (« الهجاء ضدّ ذلك كلّه » ; « وشعر هو شرّ كلّه وذلك الهجاء »).

**Texte 14 — « فابْكِي عَلَى قبرَي »** (titre ainsi vocalisé [sic] ; fihris : فابكي على قبري) · auteur **بشّار بن برد** · mètre **(من الكامل)** · **13 vers** · référence : « الديوان، الجزء 3 ص 204–207، تحقيق الشيخ محمّد الطاهر بن عاشور، أفريل 1976 » · **p.151–153**.

- `تمهيد` :
  > لا يسلم النّاظر في شعر بشّار من حيرة حول حقيقة غرامه، فهو يصنع الحكاية ويبالغ فيها أيّما مبالغة، حتّى  
  > يصير حبّه قضيّة حياة أو موت، يذكّرنا بالعذريّين مجانين الحبّ، وهذا أمر نلحظه في هذا النّص، الذي يذكر  
  > فيه حبّه لعبدة، وما عاناه من سلوّها عنه، ويتوهّم فيه نهايته الوشيكة، ومطلعها:  
  > أَعُبَيْدَ يَا ذَاتَ الهَوَى النِّزْرِ — ثَقُلَتْ مَوَدَّتُكُمْ عَلَى ظَهْرِي  
- Poème (v.2 « حَقرٍ » imprimé ainsi, contrôlé à 220 dpi) :

> 1- لَوْ كُنْتِ يَا عَبَّادَ صَادِقَةً — بِالحُبِّ قَارَبَ أَمْرُكُمْ أَمْرِي  
> 2- جَمْجَمْتُ₁ حُبَّكِ لاَ أَبُوحُ بِهِ — سَنَتَيْن فِي حَقرٍ وفِي سَتْرِ  
> 3- حَتَّى إِذَا الكِتْمَانُ أَوْرَثَنِي — سقْمًا وَضَاقَ بِحُبِّكُم صَدْرِي  
> 4- عَنَّيْتُ نَفْسًا غَيْرَ آمِنَةٍ — فِي غَيْرِ فَاحِشَةٍ وَلاَ هُجْرِ₂  
> 5- أَهْذِي بِكُمْ يَقْظَانَ قَدْ عَلِمُوا — وَأَبِيتُ مِنْكِ عَلَى هَوَى ذِكْرِ  
> 6- وَتَقَلَّبِينَ، وَأَنْتِ لاَهِيَةٌ — في الخَزِّ والقُوهِيِّ₃ والعِطْرِ  
> 7- أَعُبَيْدَ، هَلاَّ تَذْكُرِينَ فَتًى — تيَّمْتِهِ بِحَدِيثِكِ السِّحْرِ  
> 8- للْمَوْتِ أَسْبَابٌ، وَحبُّكُمُ — سَبَبٌ، لِمَوْتِي مُحْصَد الشَّزْرِ₄  
> 9- إِنِّي لأَخْشَى مِنْ تَذَكُّرِهَا — مَوْتَ الفُجَاءَةِ حَيْثُ لاَ أَدْرِي  
> 10- فَلْتَنْزِلَنّ بِهِ الَّتِي نَزَلَتْ — يوْمًا بِصَاحِبِ عُرْوَة العُذْرِي *  
> 11- فَإِذَا سَمِعْتِ بِمَيِّتٍ حَزَنًا — بَكَرَ الحِمامُ بِهِ، ولمْ يَسْرِ  
> 12- فَابْكِي عَلَى قَبْرِي مُفَجَّعَةً — ولَقَلَّ مِنْكِ بُكًى عَلَى قَبْرِي  
> 13- فَاسْتَيْقِنِي أَنِّي المُصَابُ بِكُمْ — عَجِلَتْ مَنِيَّتُهُ مَعَ الزَّفْرِ  

- `اعرف`, الأعلام — **صاحب عروة العذري** (v.10, note de Ibn Achour) : « صاحب » serait « مقحمة مرادا بها بشّارا نفسه على **التجريد** الذي هو من المحسّنات البديعيّة ». عروة بن حزام العذري, « شاعر إسلاميّ أحد المتيّمين الذين قتلهم العشق » : amoureux de sa cousine **عفراء**, refusé pour sa pauvreté ; elle est mariée à un Omeyyade et il meurt de chagrin.
- `اعرف`, الشرح : 1 جمجم, فعل رباعيّ : إخفاء الشيء في الصدر · 2 هُجْر, d'où الإهجار : الكلام القبيح · 3 القوهيّ, ضرب من الثّياب بيض, de « قوهستان » · 4 مُحْصَد الشّزر, اسم مفعول من أحصد الحبل : فتله ; الشزر : corde au tors redoublé.
- `فكّك` :
  > في النّص وصف للحال وللمآل. تبيّن ذلك واعتمده في تقطيع القصيدة، واذكر لكلّ مقطع عنوانا.  
- `حلّل` :
  > 1 - تسيطر على النّصّ الذّكرى. ادرس أساليبها وبيّن مقاصدها.  
  > 2 - في وصف أعراض العشق مقارنة بين حالين : حال العاشق وحال المعشوقة. تبيّن ذلك في القصيدة  
  > ووضّح أثر الحالين في إنشاء الحال الشّعريّ.  
  > 3 - استخرج من النّصّ معجم الموت وبيّن دلالاته.  
  > 4 - ينتهي النّصّ - على خلاف بدايته- مضطربا. تبيّن ذلك مبرزا مقاصد الشّاعر منه.  
  > 5 - في النّص تناوب بين الاسترجاع والاستباق. ما قيمة ذلك في بناء شكوى الهجر.  
  > 6 - يبدو الشّاعر في هذا النّصّ - على خلاف أغلب قصائده الغزليّة- ضعيفا منكسرا. ادرس أثر ذلك في  
  > لغة النّصّ وإيقاعه.  
- `قوّم` :
  > * ما رأيك فيما انتشر في القصيدة من معاني الحياة(الحبّ) والموت (اللاّحبّ)؟  
  > * كيف تبدو لك علاقة بشّار بعبدة ؟ علّل جوابك.  
- `توسّع` :
  > * « إنّي لأخشى..» - «فلتنزلنّ به.. » - «ميّت بكر الحمام به...» - «على قبري» - « إنّي المصاب...»  
  > -« عجلت منيّته..»  
  > - رغم تغيّر الضمائر فإنّ المرجع واحد: « بشّار بن برد»  
  > - ماذا تسمّى تلك الظاهرة ؟ هل لك أن تعرّفها، وتقدّم أمثلة لها ممّا درست؟  
  > * قال جميل بثينة:  
  > أَلاَ أَيُّها النّوّامُ، ويحكُمُ هُبُّوا — أسائِلُكُمْ: هل يقتُلُ الرّجُلَ الحُبُّ؟  
  > يبدو أنّ قضيّة الموت حبّا ليست غريبة على الشّاعر العربيّ. فهل لك أن تدلّل من قراءاتك على ذلك؟  
- `إضاءات` — **لو : امتناع لامتناع · التّرخيم** (sur le v.1) :
  > ربط حرف الشّرط '' لو'' بين حدثين الأوّل منهما صدق عبدة في حبّ الشاعر، وهو حدث غير متحقّق في  
  > الماضي (وقد اقترن بلو ما يدلّ على الماضي '' كنت'')، والثاني منهما ممتنع لامتناع الأوّل: اصطلاء عبدة بنار الحبّ.  
  > * فهل ل(لو) في المثال التّالي الدّلالة عينها؟ وضّح ذلك .  
  > لَوْ تعلمينَ بمَا لقيتُ بِكُم — لفديتِنِي بالرَّحْم والصِّهْرِ  
  > * التّرخيم : حذف آخر الاسم تخفيفا، ومنه ترخيم المنادى عند النحاة، كقول بشّار: يا صاحِ عوضا عن  
  > يا صاحبي، ويا عبّادَ، ويا عُبيْدَ، ويا عبدَ عوضا عن يا عبّادَةُ، ويا عُبيْدَةُ، ويا عبدةُ، ويفهم  
  > الترخيم من شكل الكلمة بعد الحذف، إذ لو كان يقصد نداء عبدٍ مثلا ، لقال يا عبدُ أو يا عبدًا.  
- `شذرات` (شوقي ضيف, العصر العبّاسيّ الأوّل, ص 207) — **منابع غزل بشّار** :
  > ''اشتهر بشّار بالتفنّن في الغزل ويتّضح فيه عنده تمَثُّلُهُ لكلّ ما نُظِمَ فِي هذا الفنّ قديما من التشبيب والنّسيب وبكاء  
  > الدّيار، ومن الغزل المادّيّ عند عمر بن أبي ربيعة وأضرابه، ومن الغزل العذريّ عند جميل وأمثاله. وقد مضى في  
  > ذلك كلّه يستلهم الرّقيّ العقليّ الحديث والحضارة الماديّة الّتي يتنفّس فيها (...) وقد رقّقت هذه الحضارة حسّه  
  > وفتحت له في الغزل أبوابا من المعاني والصّور الّتي تنمّ عن أثر البيئة وما شاع فيها من ترف مادّيّ وشعور رقيق  
  > حادٍّ.''  

**Texte 15 — « دَعْ عَنْكَ لَوْمِي »** · auteur **أبو نواس** · mètre **(من البسيط)** · **11 vers** · référence : « ديوان أبي نواس، خمريّات أبي نواس، ص 9–11، عليّ نجيب عطويّ، دار مكتبة الهلال، ط 1، 1986 » · **p.154–156**.

- `تمهيد` :
  > «رُوِيَ أنّ أبا نواسّ صَحِبَ في صباهُ إبراهيمَ النظّامَ ثمّ افترقا، وكان النظّامُ خلالَ ذلك قد اعْتَنقَ مبادئَ  
  > المعتزلةِ، وصارَ على رأسِ فرْقةٍ منْهُم. فلمّا التقيا بعْد هذا، دعا النّظّامُ النّواسيّ إلى اعتناقِ مذْهبه، ولامَهُ على  
  > شُرْبِ الخمرِ ومُجاهَرَتِه بالعصْيانِ وخوَّفَهُ من عاقبةِ ارتكابه الكبائرَ، لأنّ مُرْتَكَبَ الكبيرةَ في رَأْيِ المُعْتَزِلَةِ  
  > مُخَلّدٌ في النّارِ، فعَرّضَ به النّواسّيّ في هذه القصيدة».  
- Poème :

> 1- دَعْ عَنْكَ لَوْمِي، فَإِنّ اللّوْمَ إِغْرَاءُ — ودَاوِنِي بالّتي كَانَتْ هِيَ الدَّاءُ  
> 2- صَفْرَاءُ، لاَ تَنْزِلُ الأَحزَانُ سَاحتَهَا — لوْ مَسّها حَجَرٌ مسّته سرّاء  
> 3- قَامَتْ بِإِبْريقِهَا، واللّيْلُ مُعْتَكِرٌ₁ — فلاحَ مِنْ وجْهِها في البيْتِ لأْلاءُ₂  
> 4- فَأَرْسَلَتْ مِنْ فَمِ الإبْرِيقِ صَافِيَةً — كأنّما أخْذُها بالعيْن إغْفاءُ  
> 5- رَقَّتْ عَنِ المَاءِ، حَتَّى مَا يُلَائِمُهَا — لَطَافَةً، وجَفَا عَنْ شَكْلِها الماءُ  
> 6- فَلَوْ مَزَجْتَ بِهَا نُورًا، لَمَازَجَهَا — حتّى تَوَلّدَ₃ أنْوارٌ وأضْوَاءُ  
> 7- دَارَتْ عَلَى فِتْيَةٍ دَانَ الزَّمَانُ لهُمْ — فمَا يُصيبُهُمْ إلاّ بما شاؤُوا  
> 8- لِتِلْكَ أبْكِي، ولاَ أبْكِي لِمَنْزِلَةٍ — كانت تَحُلُّ بها هنْدٌ وأسْماءُ  
> 9- حَاشَا لِدُرَّةَ₄ أنْ تُبْنى الخِيامُ لَهَا — وأنْ ترُوحَ عليها الإبْلُ، والشاءُ  
> 10- فَقُلْ لِمَنْ يَدَّعِي فِي العِلْمِ فَلْسَفَةً: — حفِظْتَ شيْئًا، وغابتْ عنْكَ أشْيَاءُ  
> 11- لاَ تَحْظُرِ₅ العَفْوَ إِنْ كُنْتَ امْرَأً حَرِجاً₆ — فَإنَّ حظرَكَهُ بالدِّينِ إزْرَاءُ₇  

- `اعرف`, الأعلام — **إبراهيم بن سيّار النّظّام** (mort « بين سنتي 220–230 هـ / 538–548م » [sic]) : من شيوخ المعتزلة, chef de la النّظاميّة. Le poème vise la position mu'tazilite sur **مرتكب الكبيرة** et « **المنزلة بين المنزلتين** » :
  > بين المنزلتين، فالمعاصي في نظر المعتزلة نوعان: كبيرة وصغيرة، والكبيرة نوعان:  
  > أحدهما كالشِّرك، واعتقاد وقوع الظلم من اللّه، ومرتكب هذا النّوع كافر؛  
  > وثانيهما كقتل النّفس الّتي حرّم اللّه، وشهادة الزّور... ومرتكب هذا النّوع ليس  
  > مؤمنا لارتكابه ما ينهى عنه الدّين، وليس كافرا لأنّه ينطق بالشّهادة بل هو فاسق.  
  > ومنزلته بين الكفر والإيمان.  
- `اعرف`, الشرح : 1 معتكِر, اعتكر اللّيل : اشتدّ ظلامه · 2 لألاء, لمَع وأشْرق · 3 تولّد, أصلها تتولّد, un ت supprimé « للضرورة الشّعريّة » · 4 الدّرة, اللؤلؤة ; aussi la femme, « بجامع الصفاء، والبهاء، والنّفاسة » ; un des noms du vin chez أبي نواس · 5 حظر, منع ; حظركه : حظرك إيّاه · 6 حرج, صفة مشبّهة : ضيّق في الأمر وتشدّد · 7 إزراء, العيب، التلبيس، التّهاون.
- `فكّك` :
  > في القصيدة موقفان: موقف شعريّ، وموقف فكريّ شادهما الشّاعر على الحجاج. تبيّنهما وقطّع النّص  
  > وفقهما، جاعلا لكلّ مقطع عنوانا .  
- `حلّل` :
  > 1- في البيت الأوّل مقابلتان بين اللوم والإغراء من ناحية، والدّاء والدّواء من ناحية ثانية. هل لك أن تدرس  
  > انتشارهما داخل القصيدة مبرزا مقاصد الشّاعر من ذلك.  
  > 2- غلبت المتعة البصريّة على أبي نواس في وصفه هذا للخمرة، استخرج من النّص ما يدلّ على ذلك، وأبد  
  > رأيك فيه.  
  > 3- وردت صورة الخمرة في هذه القصيدة نورانيّة نامية. وضّح أثر تلك الصّورة في الذّات والمجموعة.  
  > 4- ادرس الإيقاع الداخليّ للقصيدة باعتماد:( إيقاع الصّور، التناوب، التماثل، التقابل، التوليد المعنويّ،  
  > المجاورة بين الأصوات) مبرزا أهميّة ذلك في « الإغراء» بالخمرة مذهبا في الحياة.  
  > 5-قلب أبو نواس قضيّة دينيّة إلى قضيّة شخصيّة، فبدا متكلّما مجادلا في دفاعه عن لذّته القصوى (الخمرة). فهل لك  
  > أن تبرز الخطّة الحجاجيّة التي اعتمدها الشّاعر في الدفاع عن مذهبه، معتمدًا ما وظّفه في ذلك من أساليب ؟  
  > 6 - في البيت الموالي موقف من الزّمان، أسّس عليه الشّاعر فهمه للحياة، وواجه به الموت:  
  > دَارَتْ على فتْيَةٍ دانَ الزّمانُ لهُمْ — فمَا يُصيبُهُمْ إلاّ بما شاؤُوا  
  > وضّح ذلك وعللّه بما درست من شعر أبي نواس.  
- `قوّم` :
  > * ماذا تستخلص من حضور مسائل كلاميّة في الشّعر؟  
  > * يشترك كلّ من تعرّض إلى هذه القصيدة من النقّاد في الإعجاب بلغتها. فهل توافقهم الرأي؟ عللّ جوابك.  
- `توسّع` :
  > * عد إلى قصيدة الأعشى «تداويت منها بها» وقارن بينها وبين نصّ الحال.  
  > * لكلمة « إبريق» أكثر من دلالة. اُذكرها.  
  > * ما الفروق المعجميّة بين الضّوء والنّور؟  
- `إضاءات` — **تشبيه البريق بالإغفاء (v.4) · امرؤ** :
  > * كأنّما أخْذُها بالعيْن إغْفاءُ : شبّه بريق الخمرة بالنّور، وشبّه فعل ذلك البريق في الناظرين بالإغفاء، ذلك أنّه  
  > لا يستطيع النّاظر أن يديم النّظر إليها لشدّة نورها، فهو مضطرّ أن يكسر طرفه، وأن يضمّ أجفانه مخافة أن  
  > يؤذيَه الوهَجُ، فهو يشبّه هذه الحالة بالإغفاء.  
  > * امْرُؤٌ : مذكّر امرأة (جمع المرأة نساءُ، ونسوة، والنّسبة منها نسويّ من غير لفظها)... وتحرّك الرّاء بحركة  
  > آخرِ تلك اللفظة، فنقولُ: جاء اُمْرُؤُ، ورأيتُ اَمْرَأً، ومررْت باِمْرِئٍ .  
- `شذرات` (نوادر الشّعراء) : المفضّل الضبّي à هارون الرّشيد : un vers « أوّله أكثم بن صيفيّ في إصابته الرّأي، وآخره بقراط الطبيب في معرفته بالدّاء والدّواء » : le v.1.

### نصوص تكميليّة (p.157–170)

**نصّ تكميليّ 1 — « لغة القصيدة وبناؤها الفنّي في القرن الثّاني الهجريّ »** · **أحلام الزّعيم** · même ouvrage que le texte liminaire 1, ص 209–276 · **p.158–161**.

- **1. اللّغة (p.158)** : les الموالي ont « طرائق التّفكير والخصائص النّفسيّة » propres ; chez les مولّدون se mêlent deux cultures linguistiques, d'où « روح جديدة لا تنظر إلى التراث الشّعريّ نظرة التّقديس والرّهبة » ; plus de lien affectif avec « أطلال ونؤي وبعر الآرام » (هدارة, ص 552). **Quatre causes** de l'éloignement de la langue des anciens :
  > - أولى هذه الأسباب تأثّر الشّعراء بالحضارة والثّقافة الجديدة الوافدة.  
  > - ثانيها تأثير تيّار الغناء في الشّعر.  
  > - ثالثها تأثّر الشّعر بلغة الوافدين الجدد التي لاقت رواجا عن طريق الموالي أنفسهم أو عن طريق  
  > مترجَماتهم التي حملت لغاتها سماتهم الفنيّة وخصائهم اللّغويّة.  
  > - رابعها نزول الشّعر إلى معترك الحياة وتعبيره عن الظواهر التي لاقت انتشارا فيها وتعبير هذا الشّعر عن  
  > شخصيّة قائله ونفسيّته.  
  - Le poète oscille « بين تيّارين من اللّغة تبعا للموضوع » : éloge du calife ⇒ « الجزالة » et « الغريب » ; vie quotidienne ⇒ « البساطة في التّعبير والبعد عن التّعقيد ».
- **2. الثورة على الشّكل القديم : الموسيقى (p.158–159)**
  - Cause majeure : « شيوع موجة الغناء » par les Persans et les Byzantins ; touche tous les genres en vogue (الغزل الحسّي، الغزل بالمذكّر، الزّهد، الخمرة), et non le seul غزل comme au Hijaz. Descente de la poésie vers les assemblées populaires.
  - Effet : des mètres qui « تميل إلى القصر، وتجنح إلى البساطة ». Exemple, أبو نواس :
    > حَامِلُ الهَوى تَعِبُ — يَسْتَخِفُّهُ الطَّرَبُ  
    > إنْ بكَى يحِقُّ لَهُ — ليس مَا بهِ لَعِبُ  
    > تضحكين لاهيَةً — والمحِبُّ ينْتَحِبُ  
    > تَعْجَبينَ من سَقَمِي — صِحَّتي هيَ العَجَبُ  
    > كُلَّما انْقضَى سبَبٌ — منْكِ عادَ لِي سَبَبُ  
  - أبو العتاهية se libère aussi de la rime : « ذات الأمثال » a des rimes « شكلا ازدواجيّا » (couplées), proches de « فواصل السّجع » ; il « يحاول أن يحاكي موسيقى القرآن ».
  - **الموسيقى الداخليّة** : « تساوي العبارات », التّرشيح والأرصاد (شوقي ضيف, الفنّ ومذاهبه في الشّعر العربي, ص 83).
  - **Limite** : « ومع ذلك بقيت القصيدة ... تسير في ركاب القصيدة القديمة في اعتمادها **وحدة البحر الشعريّ والقافية** ».
- **3. الصّورة الشعريّة (p.160–161)**
  - Définition : des relations « ينظمها خيال الشّاعر لتربط بين عالمه الدّاخليّ، وما يحيط به في العالم الخارجيّ » ; elle passe par l'إيجاز, le مجاز, la كناية, le تشبيه, et « تأخذ شكلها النّاضج عن طريق **الاستعارة** ». Dans l'héritage ancien, elle sert surtout à convaincre un public.
  - الجاهليّون : maîtrise du **التّشبيه**, matériel, au point que l'on puisse inverser les deux termes. D'où le reproche fait à أبي نواس (« فالأسد عند العرب لا يوصف بجحوظ العين بل بغؤورها ») :
    > كَأنَّمَا عَيْنُهُ إذَا نظَرَتْ — بارِزَةَ الجفْنِ عَيْنُ مَخْنُوقِ  
  - Au IIᵉ siècle l'image devient « مليئة رمزا وإيحاء ». بشّار compare un معنويّ à un حسيّ :
    > حَوراءُ إنْ نظرَتْ إلَيْـ — ـكَ سَقَتْكَ بالعينين خَمْرَا  
    > كأنّ رجْعَ حدِيثِها — قِطَعُ الريَاضِ كُسِينَ زَهْرَا  
    > وكأنّ تحتَ لسَانِها — هَارُوتَ ينفُثُ فيه سِحْرَا  
  - **Trois traits nouveaux** : (1) « عدم التقيّد بالإصابة ودقّة الوصف » ; (2) « الطّابع الحضريّ » et l'abandon de la rudesse du désert ; (3) « الاستغناء عن التشبيه أساسا » au profit de l'استعارة et du passage « إلى مرحلة التجريد ». أبو نواس :
    > وَكأْسٍ كمِصْباحِ السّمَاءِ شربْتُهَا — عَلى قُبْلَةٍ أوْ مَوْعِدٍ بلِقَاءِ  
    > أتَتْ دونَهَا الأيّامُ حتَّى كأنَّهَا — تساقُطُ نَوْرٍ مِنْ فُتُوقِ سَمَاءِ  
    Les coupes, comme les étoiles, se lèvent dans les mains des échansons et se couchent dans le ventre des buveurs.
- **مراكز الاهتمام (p.161)** : دواعي التجديد في اللّغة · مظاهر التجديد في موسيقى الشّعر · الصورة بين الجاهليّين وشعراء القرن الثّاني للهجرة.

**نصّ تكميليّ 2 — « الصّنعة الشّعريّة »** · **محمّد مصطفى هدارة** · « اتّجاهات الشّعر العربيّ في القرن الثّاني الهجريّ », دار العلوم العربيّة بيروت, ط 1, 1968, ص 365–726 · **p.162–166**.

- **Définition (p.162)** : le poète reformule le sens « صياغة جديدة تظهر فيها براعته وقوّة تخيّله ودقّة فنّه وصدق إحساسه. وهذه الصّياغة هي ما نعبّر عنه بالصّنعة الشّعريّة ». Elle **n'est pas** « تكلّف الشّاعر وتصنّعه » : « يُلهَمُ بها الشّاعر إلهاما كما يُلْهَم بمادّة الشّعر نفسها ».
- Le nouveau du IIᵉ siècle : une **perception élargie des relations** entre les choses (بشّار : la parole de la femme / قطع الرّياض ; à comparer aux images de النّابغة et امرئ القيس), et la capacité d'enrichir les images anciennes, de les **personnifier** (« تشخيص الصّورة وتجسيمها »).
- **Deux espèces, complémentaires** :
  > - الصّنعة اللّفظيّة ونقصد بها تلك الزّخرفة التي أحدثها الشّعراء من جناس وطباق ومقابلة وما إليها.  
  > - والصنعة المعنويّة ونعني بها الصّورة الشّعريّة التي ترتكز على عناصر التشبيه والتمثيل، والاستعارة  
  > وغيرها من ضروب التصوير والتخييل..  
- La صنعة existait dès la جاهليّة, « ولكنّها كانت خفيفة » ; la différence est « خلاف بين مجتمعين: مجتمع بدويّ وآخر متحضّر » (citation de « ول ديورانت » p.163, dont la note renvoie à *A Literary History of the Arabs*, p. 290).
- **بشّار (p.163–164)** : « رأس المحدثين » par sa صنعة **معنويّة**, la verbale n'étant que « زركشة ثانويّة ». صنعة لفظيّة :
  > فخْمَةٌ فعْمَةٌ بَرُودُ الثَّنَايا — صُعْلةُ الجيدِ غادةُ غيْدَاءُ  
  > أو قوله:  
  > إمَّا تسُامِحُ أو تجُامِحُ ليسَ ثَالِثَة لعَادِ  
  > وقوله:  
  > يَا طَيْرُ إنّا في غدٍ طُيَرٌ  
  Image des insomnies et du cœur ; larme figée ; cœur éclairé malgré les yeux éteints :
  > جفَتْ عيْنِي عنِ التغْميضِ حتَّى — كأنَّ جفُونَهَا عنْهَا قِصَارُ  
  > كأنّ فؤَادَه كُرَةٌ تَنَزَّى — حِذارَ البيْنِ لو نفَعَ الحِذارُ  
  > أقولُ والعيْنُ بهَا غُصَّةٌ — من عَبْرَةٍ هاجَتْ، ولم تُسْكَبِ  
  > قد أُذْعِرُ الجنَّ في مسَارحِها — قلْبِي مُضِيءٌ ومِقْوَلي ذَرِبُ  
  Sa cécité le pousse vers les images sensibles ; son art culmine dans le **التّشخيص** :
  > عنْدَهَا الصّبرُ عن لقَائِي وعنْدي — زَفَرَاتٌ يأكُلْن قَلْبَ الجَلِيدِ  
- **أبو نواس (p.164–165)** : personnifie le vin (vierge, mariage avec l'eau, dot). Ancienneté du vin :
  > عَمِرتْ يكاتمُكَ الزّمانُ حَديثَها — حتّى إذا بلغَ السّآمةَ بَاحَا  
  > فأتَتْكَ فِي صُورٍ تدَاخَلَها البِلَى — فَأزَالَهُنَّ وأثْبَتَ الأشْبَاحَا  
  Joie de l'assemblée ; événements du temps ; visage de جِنان ; jeunesse ; nuit :
  > في مجْلسٍ ضحِكَ السُّروُر به — عن نَاجِذَيْهِ وحلَّتِ الخمْرُ  
  > إنَّ الحوادِثَ كالرّيَاحِ علَيْكَ، دائمةُ الهُبُوبِ  
  > وجهُ جنَانٍ سرّاءُ بُسْتَانِ — مجْتَمِعٌ فيه كلُّ ريْحَانِ  
  > مبْذُولةٌ للعيْنِ زَهْرَتُهُ — ممْنوعَةٌ منْ أناملِ الجَانِي  
  > حَتَّى إِذَا ما غَلَي مَاء الشّبابِ بها — وأُفْعِمَتْ فِي تمامِ الجسْم والعصَبِ  
  > فِي فيْلقٍ كاليَمِّ مُلْتَطِمٍ — طَامٍ يحارُ بهِ مِنْ هولهِ النُّوتيّ  
  Procédés : « التّجسيم والتّوضيح والاهتمام بأصغر الجزئيّات والتوسّع في إدراك العلاقة بين الأشياء، ومحاولة صبغ الصّورة بحالة النّفس ». صنعة لفظيّة, excès de جناس, puis quatre vers rimant tous sur الفضل, adressés à جعفر بن الرّبيع (« ب نُ » [sic]) :
  > دَقَّتْ ورقّتْ مَذْقَةٌ مِنْ مَائِهَا — وَالعَيْشَ بَيْنَ رَقِيقَتَيْنِ رَقِيقُ  
  > أَسْلَمْتَنِي يَا جَعْفَرُ ب نُ أَبِي الفَضْلِ — فَمنْ لِي إِذَا أَسْلَمْتَنِي يَا أَبَا الْفَضْلِ  
  > وَأَيُّ فَتًى فِي النَّاس أَرْجُو مَقَامَهُ — إِذَا أَنْتَ لَمْ تَفْعَلْ وَأَنْتَ أَخُو الْفَضْلِ  
  > فَقُلْ لأَبِي العَبَّاسِ إِنْ كُنْتَ مُذْنِبًا — فأَنْتَ أَحَقُّ النَّاسِ بالأَخْذِ بِالْفَضْلِ  
  > وَلاَ تَجْحَدُوا بِي وُدَّ عِشْرِينَ حجَّةً — وَلاَ تُفْسِدُوا مَا كَانَ مِنْكُمْ مِنَ الْفَضْلِ  
- **أبو العتاهية (p.165–166)** : langue « نثريّة » et facile, mais goût du **جناس** et de la **مطابقة** :
  > وَذَوُو المنَابرِ والعَسَاكِرِ وَالدَّسَاكرِ والحَضَائِرِ وَالمَدَائِنِ والقُرَى  
  > وَذوَو المواكبِ والكَتَائِبِ وَالنَّجائبِ والمرَاتِبِ والمنَاصِبِ في العُلَى  
  > ومَا هي إلاَّ ترَحةٌ بعد فرْحَةٍ — كَذَلكَ شربُ الدّهْرِ يصْفُو وَيكدَرُ  
  Images simples « لتلائم لغة شعره » mais neuves : « روائح الجنّة في الشّباب », admirée par الجاحظ ; et l'odeur des péchés :
  > أَحْسَنَ اللَّهُ بنَا أنَّ الخَطَايَا لا تفُوحُ  
- **Limites du renouveau (p.166)** : l'image reste fondée sur « التشبيه والمجاز بأنواعه » ; le renouveau touche aussi « لغة الشّعر وقدرته التعبيريّة وموسيقاه », l'imagination et l'expérience ⇒ « تطوّر مهمّ في حياة الشّعر العربيّ في القرن الثّاني **في مضمونه وصورته** ».
- **مراكز الاهتمام (p.166)** : في مفهوم الصّنعة الشّعريّة · نماذج منها عند بشّار وأبي نواس وأبي العتاهيّة · الصّنعة الشّعريّة وحدود التّجديد. En bas de page, deux vers sans attribution imprimée :
  > لاَ الصَّوْلَجَانُ ولاَ الْمَيْدَانُ يُعْجِبُنِي — ولاَ أَحِنُّ إِلَى صَوْتِ البَوَاشِيقِ  
  > لَكِنَّمَا الْعَيْشُ فِي اللَّذَّاتِ مُتَّكِئًا — وَفِي السَّمَاعِ ، وفِي مَجِّ الأَبَارِيقِ  

**نصّ تكميليّ 3 — « موقف النّقّاد القدامى من شعر الحكمة والزّهد »** · **محمّد عبد السّلام** · « حوليّات الجامعة التّونسيّة », العدد 15, 1977, ص 38–49 · **p.167–170**.

- **Naissance de la الزّهديّة (p.167)** : « أطرف ما ابتدع المولّدون », neuve par « الغرض », l'appel aux « أحاسيس الجمهور الدّينيّة », « المواضيع » et « الأساليب ». Née dans la **seconde moitié du Iᵉʳ siècle**, chez une génération attachée au Coran, mais entourée de tentations matérielles, de conflits politico-religieux et de courants d'idées : elle « عانى مأساة الخوف والحيرة ». Succès auprès de « الخاصّة والعامّة ».
- **Le paradoxe** : genre accompli, mais négligé par les critiques. Listes d'أغراض sans زهد :

| النّاقد | الأغراض كما نقلها الكتاب |
|---|---|
| ثعلب (200–291 هـ) | مدح وهجاء ومراث واعتذار وتشبيه واقتصاص أخبار |
| قدامة بن جعفر (265–337 هـ) | مديح وهجاء ومراث وتشبيه ووصف ونسيب |
| ابن رشيق (390–463 هـ), العمدة | النّسيب والمديح [و]الافتخار والرّثاء والعتاب والوعيد والهجاء والاعتذار |
| أبو هلال العسكريّ (ت نحو 395 هـ), الصّناعتين | المديح والهجاء والوصف والنّسيب والمراثي والفخر |

- **Ce silence n'est pas un refus (p.167–168)** : ouvrages « تعليميّة » qui choisissent des exemples ; قدامة et العسكريّ disent eux-mêmes que les أغراض sont innombrables et qu'ils traitent les plus fréquents.
- **Le زهد est pourtant reconnu**, chez ابن رشيق (« حدّ الشّعر وبنيته », « في الشّعراء والشّعر ») :
  > « قال عبد الكريم: ''يَجْمَع أصناف الشّعر أربعة: المديح والهجاء والحكمة واللّهو ثمّ يتفرّع من كلّ صنف  
  > من ذلك فنون: فيكون من المديح المراثي والافتخار والشّكر و يكون من الهجاء الذّمّ والعتاب والاستبطاء  
  > ويكون من الحكمة الأمثال والتّزهيد و المواعظ ويكون من اللّهو الغزل والطّرد وصفة الخمر والمخمور.  
  > قال ويضيف في الباب نفسه : ... الشّعر كلّه نوعان: مدح و هجاء فإلى المدح يرجع الرّثاء و الافتخار  
  > والتّشبيب و ما يتعلّق بذلك من محمود الوصف كصفات الطّلول والآثار و التّشبيهات الحسان وكذلك  
  > تحسين الأخلاق كالأمثال والمواعظ والزّهد في الدّنيا والقناعة. والهجاء ضدّ ذلك كلّه...».  
  > « وقال عبد الكريم الشّعر أربعة أصناف : فشعر هو خير كلّه و ذلك ما كان في باب الزّهد والمواعظ الحسنة  
  > والمثل العائد على من تمثّل به بالخير وما أشبه ذلك وشعر هو ظرف كلّه وذلك القول في الأوصاف والنّعوت  
  > و التّشبيه وما يفتن به من المعاني والآداب وشعر هو شرّ كلّه وذلك الهجاء وما يتسرّع به الشّاعر إلى أعراض  
  > النّاس وشعر يتكسّب به وذلك أن يحمل إلى كلّ سوق ما ينفق فيها ويخاطب كلّ إنسان من حيث هو ويأتي  
  > إليه من جهة فهمه ».  
- et dans les كتب الطّبقات والتراجم (p.168–169) : ابن قتيبة sur أبي العتاهية : « وشعره في الزّهد كثير حسن رقيق سهل » ; ابن المعتزّ (247–296 هـ) : « ويُرْمَى أبو العتاهية بالزّندقة مع كثرة أشعاره في الزّهد والمواعظ », et sur صالح بن عبد القدّوس ; ابن الجرّاح (ت 296 هـ) sur عبد اللّه بن المبارك ; الأصفهانيّ (284–366 هـ) : « وأكثر شعره في الزّهد والأمثال » ; المدائنيّ, cité par المرزبانيّ : « العبّاس بن الأحنف في الغزل مثل أبي العتاهية في الزّهد، يُكْثِرانِ الحزّ ولا يصيبان المفصل » ; ابن عبد البرّ (364–463 هـ) : « وهو في الزّهد والمواعظ والحكم أشهر من نار على علم ».
- **الحكمة، المثل، الزّهديّة (p.169–170)** :

| | ما يقوله الكتاب |
|---|---|
| المثل والحكمة | « عامّة متّفقان من حيث ما يقصدان إليه من عظة وتأديب » ; certaines حكم prennent la forme de « عبارات سائرة » |
| الحكمة في القرنين 1 و2 | « صارت موضوعا من مواضيع الشّعر يطرق لذاته » |
| الزّهديّة | « منزلة خاصّة » : « بناء شعريّ جديد سُخِّرتْ كلّ عناصره المعنويّة وطاقاته التّعبيريّة لمقصد معيّن وهو **التّزهيد** » |

- **Conclusion : deux causes de la négligence (p.170)** :
  > * أوّلهما المنهاج التّعليميّ الّذي انتهجوه في مؤلّفاتهم و ما أفضى إليه من قصراهتماماتهم علي  
  > الأغراض التّقليديّة للشّعر العربيّ.  
  > * وثانيهما انعدام البعد التّاريخيّ من نظرتهم النّقديّة الّتي لم تُراعِ ما عرفه الشّعر العربيّ في القرنين الأوّل  
  > والثّاني للهجرة من تطوّر عميق و ذلك لعدم إدراكهم لمدى ما حقّقه المولّدون من تجديد للعبارة الشّعريّة  
  > تجديدا لم ينحصر كما ظنّوا في توليد المعاني وتحوير الصّيغ التّعبيريّة و إنّما كان في جوهره تجسيما أدبيّا لا  
  > في مستوى الألفاظ والمعاني فحسب بل و في مستوى مقاصد الشّعر أيضا لمشاغل جيل جديد و حساسيّة  
  > مجتمع جديد.  
- **مراكز الاهتمام (p.170)** : دوافع ظهور الزّهديّة · منزلتها في الشّعر العربيّ وموقف النّقاد العرب القدامى منها · الفرق بين الحكمة والمثل والزّهديّة · منزلة أبي العتاهية بين شعراء الزّهد.

p.171 : « سامرّاء : مفخرة من مفاخر العمارة العبّاسيّة » (photographie).

### ثبت بيبليوغرافي (p.172–173, abrégé)

- **الكتب بالعربيّة** : أدونيس, الثابت والمتحوّل (2 – تأصيل الأصول), 1982 · عزّ الدين إسماعيل, في الأدب العبّاسيّ: الرؤية والفنّ, 1975 · إبراهيم أنيس, موسيقى الشّعر, 1965 · عليّ البطل, الصّورة في الشّعر العربيّ, 1980 · توفيق بكّار, شعريّات عربيّة (قراءة في قصيدة المغتسلة), 2001 · نجيب البهبيتي, تاريخ الشّعر العربيّ, 1970 · محمّد نبيه حجاب, مظاهر الشّعوبيّة, 1961 · أحلام الزّعيم, 1977 · أحمد كمال زكيّ, الحياة الأدبيّة في البصرة, 1971 · جميل سعيد, تطوّر الخمريّات, 1945 · شوقي ضيف, التطوّر والتّجديد, [د. ت] · جابر عصفور, الصّورة الفنيّة, 1974 · عبد العزيز الكفراوي, الشّعر العربيّ بين الجمود والتطوّر · مصطفى ناصف, قراءة ثانية لشعرنا القديم, 1981 · عبد الفتّاح نافع, الصّورة في شعر بشّار, 1983 · هدارة, 1968 · حسين الواد, تدور على غير أسمائها, 1993.
- **Autres** : A. Azari, *La réalité et la fiction dans la poésie arabe ancienne*, Paris 1989 ; أيّوب ذو النّون (1971) ; مجلّة المجلّة عدد 98 (1965) ; محمّد عبد السّلام (1977) ; توفيق بكّار, « الغناء على الغناء » (ملتقى فريد غازي, 2001).
- Note finale, qui donne l'**objectif officiel** du محور : « التّجديد في الشّعر العربي في القرن الثّاني من خلال نماذج من شعر بشّار، وأبي نوّاس، وأبي العتاهية ».

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **دواعي التّجديد** : الموالي والشعوبيّة, الحضارة, الترجمة والمعتزلة, الغناء, les trois « ثورات » (p.90–93, 158–159).
  2. **القديم والمُحدَث** : relativité, مثل البناء, صلاح الشّعر, المولّدون (p.95–96, 110, 127).
  3. **بنية القصيدة الجديدة** : refus de la الوقفة الطلليّة, مقدّمة حكميّة, رسالة شعريّة, أرجوزة مزدوجة (p.101–114, 147–149).
  4. **الخمريّة مذهبا في الحياة** : personnification, récit, dialogue, حجاج (p.105–107, 116–118, 132–134, 147–149, 154–156).
  5. **الغزل عند بشّار** : المراسلة, صورة المرأة, الغناء والتضمين, معجم الموت (p.101–103, 108–110, 125–127, 138–140, 151–153).
  6. **الزّهديّة عند أبي العتاهية** : الموت, البناء والهدم, الحكمة, الحجاج ; statut critique du genre (p.112–114, 129–131, 135–137, 143–145, 167–170).
  7. **أدوات القراءة : الصورة، الإيقاع، الصّنعة** (p.119, 141, 159–166).
  8. **غرض الهجاء** : حدّ, ستّة معان, أربع وظائف (p.150 ; appuis p.102, 103, 110, 168).
- **Concepts / notions** : التجديد والتقليد · القديم والمحدث · المولّدون / المحدثون · الشّعوبيّة · النّزعة الذاتيّة · الوقفة الطلليّة et son refus · المقدّمة الحكميّة · الرّسالة الشعريّة (المراسلة) · الأرجوزة · الخمريّة · الغزل الحسّيّ / العذريّ · الزّهديّة، الحكمة، المثل · الهجاء · الصورة الشعريّة (حدّ، مكوّنات، وظائف) · الإيقاع والعروض (ستّة مستويات) · الصّنعة اللّفظيّة / المعنويّة · التّشخيص والتجسيم · الحجاج (موضع الكمّ، الكيف، الموجود/الوجود) · القصّ (أحوال، أقوال، أعمال) · الاسترجاع والاستباق · الإنشاء والخبر.
- **Points de langue des إضاءات** : لم / لمّا / ما / لا / لن et le temps (p.102–103) · نونا التوكيد (p.107) · حذف جواب لمّا, المفعول له, الحال (p.109–110) · الموصول الاسميّ مبتدأ (p.114) · رُبَّ, حذف العامل (p.118) · المركّب الحرفيّ حالا أو مفعولا به ثانيا (p.122) · الجملة المعترضة, الكناية, يا أمّتا (p.126) · لو للتحضيض (p.131) · ويح / ويل, الجملة المختزلة (p.134) · المفعول المطلق مركّبا حرفيّا (p.137) · التضمين (p.140) · كم الخبريّة / الاستفهاميّة (p.145) · معاني لا (p.149) · لو الشرطيّة, التّرخيم (p.153) · حركة راء امرئ (p.156).
- **Vocabulaire officiel** : محور، نصّ تمهيديّ / مختار / تكميليّ، مراكز الاهتمام ؛ تمهيد، اعرف، فكّك، حلّل، قوّم، توسّع، إضاءات، شذرات ؛ مقطع، مطلع، صدر، عجز ؛ جناس، سجع، ترديد، ترصيع، ازدواج، طباق، مقابلة، تورية، تشبيه، استعارة، كناية، تجريد، تضمين، اتّساع، احتراس ؛ معجم الخمرة (راح، عقار، سلاف، إسفنط، قرقفة، قهوة، صهباء، شمول، درّة) ؛ معجم الموت (المنايا، الحِمام، البلى).
- **Textes & exemples types** : refus du طلل, texte 2 v.1–2, texte 13 v.1–3 et 9–10 ; récit bachique, texte 5 v.6–11 ; dialogue et personnification, texte 9 v.4–11 ; image lumineuse, texte 15 v.3–6 ; حجاج, texte 15 v.1 et 10–11, texte 8 ; حكمة, texte 3 v.1–5, texte 4, texte 10 v.1–3 ; bâtir / détruire, texte 8 v.1 et 7 ; répétition, texte 12 v.6–9 ; رسالة, texte 1 v.1–3, texte 7 v.5–8 ; تضمين, texte 11 v.2 et 4 ; lumière / ténèbres, texte 6 v.5–6 ; mourir d'amour, texte 14 v.8–13.
- **Bornes de scope** :
  - ✅ **INCLUS** : les quinze poèmes avec leurs gloses ; les deux textes liminaires et les trois textes complémentaires ; les trois ورقات (الصورة, الإيقاع, الهجاء) ; les points de langue des إضاءات ; les biographies de بشّار, أبي نواس, أبي العتاهية telles que le manuel les donne ; les vers cités dans les شذرات, avec leur source imprimée.
  - ⛔ **EXCLU** : 
    - tout corrigé présenté comme officiel : le manuel n'imprime **aucune réponse** à فكّك / حلّل / قوّم / توسّع (ni le découpage des poèmes, ni le verset évoqué p.137, ni le nom du phénomène demandé p.153) ;
    - la scansion en تفعيلات : seuls les noms des mètres sont donnés ;
    - toute هجائيّة présentée comme texte du chapitre ; أبو تمّام, مسلم, ابن الرومي, seulement mentionnés ;
    - l'auteur des vers des p.115 et p.166, non imprimé ;
    - les dates discordantes, jamais en item : بشّار « 965 هـ » (p.100) contre 96 (p.101) ; أبو نواس « 145 ؟ – 199 ؟ » (p.104) contre 130–145 / 195 ou après 200 (p.106) ; المنصور « سنة 267 هـ » (p.97) ; النظّام « 220–230 هـ / 538–548م » (p.155) ; règne de هارون « 170–198 » (p.106) ;
    - les coquilles imprimées, à ne jamais transformer en item : « الطُّلولُ », « أَفْدُو » (p.95) · « العبّاسّ » (p.102) · note 11 sans appel (p.105) · « الترددّ », « وصّفيّت » (p.106) · « لأدعاص » en lemme (p.109) · « فيالقصيدة », « مؤنّث وسِنٌ » (p.117) · « لاواللّه » (p.121) · appel ₃ doublé (p.125) · « سَتَلْقَ » (p.129) · « فهللك » (p.133) · « فَحَرَّكْتُ » (p.138, v.11, tel quel) · « طُوِّعَتُ » (p.140) · « الواصليّ » (p.145, le vers porte « الوَاصِلِي ») · « إذَا مَا تَثَنَّى » (p.147, v.8, tel quel) · « االعمدة » (p.149) · « قبرَي » en titre, « حَقرٍ » (p.151) · « خصائهم » (p.158) · « صورة السّمع » (p.159) · « بأيدهم » (p.161) · « إلي » (p.163) · « غَلَي » (p.164) · « أمرؤ », « ب نُ », « جما ل » (p.165) · « والمديح الافتخار » (p.167) · « إبي », « علي » (p.168) · « بن رشيق » (p.169) · « قصراهتماماتهم علي » (p.170). Aucun mot illisible : pas de `[?]` dans ce chapitre.

## C7 Chapitre 7 — المحور الثالث : من أشكال القصّ في الأدب العربيّ القديم — النّـادرة (`07-nadira`, tome 1, p.174–222, transcrit à profondeur de génération)

Troisième محور du tome 1 : **49 pages imprimées**, garde p.174, fihris p.175, un texte liminaire (p.177–178), notice de **الجاحظ** (p.180), **dix نوادر** toutes tirées de **كتاب البخلاء** (تحقيق طه الحاجري, p.181–211), **deux ورقات منهجيّة** (الحجاج p.190, أنواع الفكاهة ووسائلها p.197), trois textes complémentaires (p.213–221) et la ثبت بيبليوغرافي (p.222). Une seule œuvre donc, un seul auteur, un seul type : **البخيل**. Les chiffres entre parenthèses dans les textes sont les appels du bloc الشّرح.

- **فهرس المحور (p.175)** — les trois rubriques y sont toutes numérotées « I » [sic] :

| | العنوان | ص | مراكز الاهتمام (نصّ الفهرس) |
|---|---|---|---|
| ت1 | في الكتابة عن البخل و البخلاء | 177–178 | دواعي الكتابة عن البخل قبل الجاحظ |
| 1 | كَلامٌ بكلام | 181–183 | ثنائية الدعوة الصدّ – صورة البخيل |
| 2 | مثل هذا لا يكون إلا سماويّا | 184–186 | التضمين في النادرة – الحجاج |
| 3 | رُدَّ القميص عافاك الله | 187–189 | البخيل الضحيّة – الحجاج |
| 4 | بصُر بملك الموت | 191–193 | ثنائية الطلب الصدّ – الإضحاك |
| 5 | أراني أنفخ في غير فحم | 195–196 | صورة البخيل – علاقته بالآخرين |
| 6 | إنّ الخرق شُؤم | 198–200 | المنطق العجيب |
| 7 | ما هضمه إلاّ الضحك (titre de la page : « فما هَضَمَه إلاّ الضَّحِكُ ») | 201–203 | الدعوة الصدّ – الإضحاك |
| 8 | اُجْرش يا أبا كعب اُجْرش | 204–206 | الدعوة الصدّ – الوعظ في النادرة |
| 9 | إنّما العين مكروه يحدث | 207–208 | البخيل الضحيّة – الإضحاك |
| 10 | قد أشكل علينا هذا الأمر | 209–211 | ثنائيّة الاتّهام/الدفاع – السخرية – الحجاج |
| ك1 | صناعة النادرة | 213–215 | تعريف النادرة – شروط حرارتها |
| ك2 | بنائيّات البخل في نوادر البخلاء | 216–219 | معايير تصنيف النوادر – مقومات كلّ صنف |
| ك3 | من الصفات الفنّية في كتاب البخلاء | 220–221 | الوصف الحسيّ و الوصف النفسيّ – السخرية |

- **Montage (fidèle au manuel)** :

### نصوص تمهيديّة (p.176–178)

**نصّ تمهيديّ — « في الكِتابةِ عن البُخْلِ و البُخَلاَء »** · **طه الحاجري** · « مقدمة "البخلاء" », تحقيق طه الحاجري, ط7 دار المعارف القاهرة, ص ص 28–33 · **p.177–178**.

- **Question** : qu'est-ce qui a attiré الجاحظ vers ce sujet, l'a-t-il inventé ? Réponse : « أمّا أنه ابتدع الكتابة في هذا الموضوع ابتداعًا، فَلاَ ». D'après ابن النّديم (الفهرست) et الجاحظ lui-même, il a des **أسلاف** : **الأصمعيّ، أبو الحسن المدائنيّ، أبو عبيدة**. « ولكنّ الأمر مختلف بين الجاحظ و بينهم ».
- **Deux voies, deux buts** avant الجاحظ :

| الطريق | أصحابه | الغاية | الوسيلة |
|---|---|---|---|
| الأولى : **الخصومة العرقيّة** | دعاة **الشّعوبيّة** | « يردّون على العرب فخرهم التّقليدي بالكَرَم » : ce fakhr n'est que « كلام لا يفي به الفعل، و نوع من النَّفْجِ » ; « ليغضّوا بذلك من قدرهم » | recueillir ce qui touche aux « مآكلهم الغثّة، ومطاعمهم الكريهة، وهيئة معيشتهم الخشنة » ; puiser dans le **هجاء** des poètes arabes, « والهجاء قائم على التجنّي » (الجاحظ : « والعرب إذا وجدت رجلا من القبيلة قد أتى قبيحًا ألزمت ذلك القبيلة كلّها ») |
| الثّانية : **الدّعاية السياسيّة** | دعاة **الدّولة القائمة** (العبّاسيّة), savants et lettrés : الأصمعيّ (« يتعصّب » pour la cause arabe), المدائنيّ (« أميل إلى الشعوبيّة ») | « التّمكين لنفسها، والتخلّص من هذه الأشباح الأمويّة » ; exalter les vertus de l'État, العبّاس بن عبد المطّلب, هاشم sur عبد شمس | rassembler, forger et grossir « أخبار الشُّنَعِ » des Omeyyades ; les plus efficaces touchent aux **المطاعم** : « شرَهٌ تتقزّز منه الحضارة، وبُخْل تنفر منه الإنسانيّة » |

- **Nuance de l'auteur** (p.178) : on ne peut attribuer à ces deux mobiles tout ce qui s'est écrit ; pour certains ce n'est que « باب من أبواب الحديث عن الحياة العربيّة ».
- **Caractère de ces écrits, et ce que الجاحظ en fait** (l'opposition centrale du texte) :
  > ومهما يكن من أمر فَهَا هُمْ أسلاف الجاحظ في الكتابة عن البخل والبخلاء، وها هو ذا أسلوبهم في تناول  
  > ذلك الموضوع. ومهما تكن حقيقة الحوافز إليه، فقد كانت كتابتهم فيه أخباريّة لا فنيّة، تعرض صورًا من  
  > الحياة الماضية دون الحياة الحاضرة، ولكنّها مع ذلك كانت - فيما نحسب - ممّا لفت الجاحظ إلى هذا  
  > الموضوع، و نبّه نزعته الفنيّة إلى اقتحامه و الإبداع فيه، فكان هذا الكتاب: ''كتاب البخلاء''.  
  > أخذ الجاحظ هذا الموضوع الذي كان أكبر مثاره الشّهوات السياسيّة والعنصريّة والذي كان جديرًا أن يثير  
  > عوامل المشاقّة و المخاصمة، فجعله موضوعًا أدبيًّا خالصًا، و متعة فنيّة رائعة. و كان رهينًا بالأغراض الموقوتة التي  
  > أثير من أجلها، فصار خالدًا خلود النفس الإنسانيّة: يمتح منها، و يصدر عنها ولها.  
- **Mobiles personnels de الجاحظ ?** Indécidable : on ne connaît pas assez ses liens avec ses contemporains ; il raille **أبا الهذيل العلاّف** et **عليّ الأسواريّ**, « من أئمّة المعتزلة الذين ينتسب إليهم », mais aussi **الأصمعيّ** « العربيّ » et **أبا سعيد المدائنيّ** « الشّعوبيّ » : « وهكذا يختلط علينا الأمر حتى لا نتبيّن شيئًا ».
- **مراكز الاهتمام (p.178)** : الكتابة عن البخل و البخلاء قبل الجاحظ (دواعيها السياسيّة والاجتماعيّة ؛ خصائصها) · الجاحظ و دواعي الكتابة عن البخل.

**Notice de الجاحظ (p.180)** — en-tête : « 160 ه – 255 ه / 776 م – 868 م » :

> ''هو أبو عثمان عمرو بن بحر الكنانيّ الفقيميّ البصريّ. ولد بالبصرة حوالي سنة 160 ه. وتعود تسميته  
> ''الجاحظ'' إلى نتوء في عينيه. عُرِف منذ صباه بإقباله على المعارف، فكان يختلف إلى المسجد الجامع ويرتاد  
> مجالس الكلام والفقه والتّفسير والقصّ، ويجلس إلى أعلام ذاع صِيتُهُمْ أمثال إبراهيم بن سيّار النظّام المتكلّم،  
> وأبي عبيْدَةَ مَعْمَرِ بنِ المُثَنَّى والأَصْمَعِي والأَخْفَشِ في اللُّغَةِ والأدَبِ. وكَانَ يَتَلقّف من سوق المِرْبدِ نوادر  
> الأعرابِ وطرائفَ الروَّاةِ. اتّخذَ بغداد مقامًا له في عهد المأْمُونِ. واتّصل بالسّاسة وأهدى كتابه (الحيوان) إلى  
> محمّد بن عبد الملك الزيّاتِ. أصيب بالفالج في أواخر عهد المتوكّل فعاد إلى البصرة حيث توفّي 255 ه.  
> من أشهر مؤلَّفَاته :  
> - كتاب ''الحيوان'' ويعدُّ موسوعةً معرفيّة وأدبيّة ولغويّة لإبرازه ما في عالم الحيوان من أدلّة على حكمة الخالِقِ.  
> - كتاب ''البيان والتّبيين'' وتناول فيه مواضيع مختلفة تتّصل بالبلاغة والبيان والخطابة والشّعر.  
> - ''الرّسائل'' وعددها خمس وأربعون رسالة عالج فيها الجاحظ مواضيع أدبيّة واجتماعيّة ودينيّةً كلاميّةً.  
> - كتاب ''البخلاء'' وقد يكون آخر ما ألّف. وضمّنه طرائف البخلاء وأخبارهم وأحاديثهم واحتجاجاتهم.  

### نصوص مختارة — النوادر 1 à 3 (p.181–189)

**نادرة 1 — « كَلاَمٌ بِكَلاَمٍ »** · الجاحظ, البخلاء, ص 24–25–26 · **p.181–183** · rapporteur : **إبراهيم بن السّندي** (« حدّثني... قال ») ; personnages : **شيخ من أهل خراسان**, sur ربض الشّاذَرْوَان ; قيّم البستان ; **un passant** sans nom.

- `تمهيد` : « إن كان الكلام يقوم على الفهم و الإفهام فإنّه عند البخلاء غير ذلك، إذ يصيب الشّذوذُ قواعدَ اللّغة لديهم ودلالة الألفاظ فينشأ اللّبس و تتولّد الفكاهة. »
- **Étapes du récit** :
  1. *Portrait* : le شيخ est « مُصَحِّحًا بعيدا من الفساد ومن الرَّشا ومن الحكم بالهوى », « حفيّا جدًّا », et tout aussi extrême « في إمساكه وفي بخله وتدنيقه في نفقاته » : il ne mange et ne boit que « ما لا بدّ له منه ».
  2. *L'habitude du vendredi* : il emporte un منديل contenant جَرْذقَتَان, des morceaux de لحم سِكْباج froid, du fromage, des olives, un nouet de sel, un autre de أشْنان, « وأربعُ بيضات ليس منها بدّ », un خِلال ; il part **seul** vers les vergers du الكَرْخ, choisit l'ombre, la verdure, l'eau courante, mange « من هذا مرّة ومن هذا مرّة ». Au gardien il jette un dirham pour du رطب ou du raisin, selon la saison, avec cet avertissement : « إياك إيّاك أن تحابيني، و لكن تجوّدْ لي... واحذر الغَبن فإنّ المغبون لا محمودٌ و لا مأجور ». Puis il finit tout, se cure les dents, se lave, fait cent pas, dort, se lave, va à la mosquée : « هذا كان دأبه كلّ جمعة ».
  3. *L'événement* : un passant le salue ; il rend le salut et dit « **هَلُمَّ عافاك اللّه** ». L'homme fait demi-tour pour franchir le ruisseau ; le شيخ l'arrête : « مكانَكَ، فإنّ العجلة من عمل الشّيطان ».
  4. *Le dialogue*, puis la **leçon du الآيين** (passage décisif) :
  > وقال: «تُريد ماذا؟ »  
  > قال:« أريد أن أتغدّى».  
  > قال: «ولِمَ ذاك؟ وكيف طمعت في هذا؟ ومَنْ أباح لك مالي؟»  
  > قال الرّجل:« أوَلَيْسَ قد دعوتني؟»  
  > قال: «ويلك، لو ظننت أنّك هكذا أحمقُ ما رددت عليك السّلام. الآيين(9) فيما نحن فيه أن تكون  
  > إذا كنتُ أنا الجالس وأنت المارّ، أن تبدأ أنت فتسلّمَ، فأقول أنا حينئذ مجيبا لك:و عليكُم السّلام. فإن  
  > كنتُ لا آكلاً شيئا سكتُّ أنا وسكتَّ أنت، ومضيتَ أنت، وقعدتُ أنا على حالي. و إن كنتُ  
  > آكُلُ فها هنا آيين آخَرُ، وهو أن أبدأ أنا فأقول: هلُمّ و تجيبُ أنت فتقولُ: هنيئا. فيكون كلامٌ بكلامٍ،  
  > فأمّا كلام بفَعال و قول بأكل فهذا ليس من الإنصاف، وهذا يُخرج علينا فضلا كبيرا».  
  > قال: فورد على الرّجل شيء لم يكن في حسابه.  
  5. *Clôture* : l'affaire s'ébruite ; on lui dit « قد أعفيناك من السّلام ومن تكلّف الردّ » ; il réplique : « ما بي إلى ذلك حاجةٌ، إنّما هو أن أعفيَ أنا نفسي من "هلّم" وقد استقام الأمر ».
- **Argument / ruse de l'avare** : une convention (الآيين) à deux cas. S'il ne mange pas : salut contre salut, chacun reste à sa place. S'il mange : « هلُمّ » appelle « هنيئا », « كلام بكلام » ; répondre par l'acte serait « كلام بفَعال و قول بأكل », ce qui « ليس من الإنصاف ».
- `اعرف` — *الأعلام* : **إبراهيم بن السنديّ**, « من أسرة سِنْديّة خدمت الدولة منذ أوّل عهدها », gouverneur de الكوفة un temps, « من رؤساء المتكلمين » ; الجاحظ : « كان رجلا لا نظير له و كان خطيبا وكان ناسبا وكان فقيها وكان نحويا عروضيّا وحافظا للحديث راوية للشعر ». *الأماكن* : رَبَض (ج أرباض), ما حول المدينة ; الشاذروان, ouvrage d'irrigation, « نوع من القناطر أو الخزانات » ; الكرْخ, حيّ من أحياء بغداد.
- `اعرف`, الشّرح : 1 مُصحِّحا, اسم فاعل من صَحَّحَ (الخبر، الكتاب، الحساب) : أزال خطأه أو عيبه · 2 الرّشا, اسم من رشاه يرشوه رشْوًا : la رشوة, « ما يعطى لإحقاق باطل أو لإبطال حق، وما يعطى للتملّق » · 3 تدنيق, مصدر : دنَّق إليه النظر, أدامه ; دنَقَ, اتّصف بالشحّ · 4 جرذقتان, مثنّى جرذقة (فارسيّة) : الرغيف, ج جراذق · 5 سكْباج (فارسّية) : طعام من اللّحم و الخلّ و التوابل · 6 أشنان, plante des terres sablonneuses, sert (elle ou sa cendre) à laver vêtements et mains · 7 الغَبْنُ, مصدر غَبَنَ : خدع في البيع أو الشراء ; نقص في الثّمن · 8 يطْفِرُ : وثب في ارتفاع · 9 الآيينُ (فارسيّة) : العرف المتبّع عند قوم.
- `فكّك` : « يمكن تقسيم النصّ إلى ثلاثة مقاطع. بيّن حدودها و أسند إلى كلّ مقطع عنوانا ذاكرا المعيار الذي ارتضيت. »
- `حلّل` :
  > 1 - وصف الراوي طعام البخيل و طريقة أكله. اذكر أهمّ الأساليب التي قام عليها الوصف وبيّن وظيفته في  
  > بناء النادرة.  
  > 2 - قامت هذه النادرة على ثنائيّة الدعوة / الصَدّ. كيف أسهمت هذه الثنائيّة في توليد الفكاهة؟  
  > 3 - يعكس سلوك البخيل انحرافا عن قيم الجماعة رغم حرصه على الالتزام بآدابها. وضّح ذلك و علّله.  
- `قوّم` :
  > - قارن بين طريقة هذا الشيخ في صدّ الرجل عن الطعام وما أسند إليه من صفات في بداية النصّ. ماذا  
  > تستخلص من ذلك؟  
  > - تحوّل موضوع الحوار بين البخيل وأحد المارّة من الدعوة إلى الطعام إلى درس في آداب التعامل مع  
  > الآخرين. إلى أيّ حدّ يعكس ذلك مواجهة بين حضارتين مختلفتين؟  
- `توسّع` :
  > 1 - الحقل الدلالي: ابحث في المعجم عن دلالات أخرى لكلمة ''ربض'' واستجلِ ما بينها من علاقات.  
  > 2 - الحقل المعجمي: استخرج من النص المفردات التي تنتمي إلى مجال الطعام.  
  > 3 - بم تفسّر حضور عدد من الكلمات الفارسيّة في نسيج النص؟ ماذا تستخلص من ذلك عن مجتمع  
  > الجاحظ؟  
- `إضاءات` (p.183) — **التّحذير · الدّعاء** :
  1. « إيّاكَ أن تحابيَني » :

  | « إيّاكَ » | « أن تحابيَني » |
  |---|---|
  | محذّر | محذّر منه |
  | ضمير نصب منفصل مفعول به | مركب موصوليّ حرفيّ مفعول به |

  > فالجملة تتركب من [محذّر + محذّر منه] وهي جملة تحذير مختزله وأصلها : «أحذّر إيّاك أن تحابيني».  
  > 2- « هنيئا - ويلك »  
  > هاتان جملتان مختزلتان تفيدان الدّعاء ، والدّعاء عمل لغويّ يطلب به المتكلّم خيرا لِمدعوّ له أو شرّا  
  > لمدعوّ عليه.  
  > - «هنيئا»: أُنجز فيها الدعاء بجملة فعلّية مختزلة دلّ عليها المدعوّ به وهو نعت منصوب لمنعوت محذوف  
  > «أكْلاً هنيئا».  
  > - ويلك: أُنجز الدعاء بجملة فعلّية مختزلة دلّ عليها المدعوّ به ( الويل ) وهو مفعول منصوب.و قد ينجز  
  > الدعاء بجملة فعلية إسنادية كاملة مثبتة أو منفيّة.  
- `شذرات` — **توفيق بكّار**, قصصيّات عربيّة ص 33 :
  > «عن التناقض في السّلوك الماديّ بين البخلاء والجماعة نشأ اختلاف في الفكر والأخلاق، أنجب بدوره إلى  
  > جانب المنطق المعهود منطقا آخر يُعارضه. انطلقت الخصومة من الممارسة الاقتصاديّة وسرعان ما امتدّت إلى  
  > المفاهيم والقيم ومنها إلى الكلام ومدلولاته. تلك القضيّة بكلّ أبعادها:انفصال عن المجموعة من داخل  
  > المجموعة وفي كلّ المستويات .»  

**نادرة 2 — « مِثْلُ هَذَا لاَ يَكُونُ إلاّ سَمَاوِيًّا »** · كتاب البخلاء, ص 31–32 · **p.184–186** · personnages : **un cercle** réuni à la mosquée (« من أصحاب الجمع والمنع »), **un شيخ** narrateur de sa propre histoire, « بعض الموفّقين » qui conseille, **العجوز** (sa femme).

- `تمهيد` (البخلاء ص 29), qui pose le cadre :
  > «اجتمع نَاسٌ في المسجد ممّن ينتحل الاقتصاد في النّفقة والتّثمير للمال من أصحاب الجمع والمنع - وقد كان  
  > هذا المذهب عندهم كالنسب الّذي يجمع على التحابّ والحلف الّذي يجمع على التّناصر. وكانوا إذا التقوْا  
  > في حلقهم تذاكروا هذا الباب وتطارحوه وتدارسوه التماسا للفائدة واستمتاعا بذكره».  
- **Étapes du récit** (une histoire enchâssée dans une assemblée) :
  1. *Discours du شيخ* : éloge des petites choses (passage décisif) :
  > يَا قَوْمُ لا تحتقروا صغارَ الأمور، فإنّ أوّل كلّ كبير صغيرٌ، ومتى شاء اللّه أن يعظّم صغيرا عظّمه وأن  
  > يكثّر قليلا كثّره. وهل بيوت الأموال إلاّ درهم على درهم ؟ وهل الدّرهم إلاّ قيراط(1) إلى جنب  
  > قيراط؟ أو ليس كذلك رملُ عالج وماءُ البحر ؟ وهل اجتمعت أموال بيوت الأموال إلاّ بدرهم من ههنا  
  > ودرهم من ههنا. قد رأيت صاحب سَقَطٍ(2) قد اعتقد مائة جريب(3) في أرض العرب. ولربّما رأيته  
  > يبيع الفلفل، بقيراط والحمّص بقيراط، فأعلمُ أنّه لم يربح في ذلك الفلفل إلاّ الحبّة والحبّتين من خشب  
  > الفلفل، فلم يزلَ يجمع من الصّغار والكبار حتّى اجتمع ما اشترى به مائة جريب.  
  2. *La maladie* : il souffre de la poitrine, d'une toux. On lui ordonne le فانيذ au sucre, d'autres la خزيرة faite de نشاشتج, sucre et huile d'amandes : « فاستثقلت المؤنة وكرهت الكلفة ورجوت العافية ».
  3. *Le remède* : « عليك بماء النُّخالة، فاحْسُه حارّا ». L'eau de son est bonne et **coupe la faim** : il ne déjeune qu'à midi, finit vers l'après-midi, donc « طويت العشاء وعرفت قصدي ».
  4. *Le dialogue avec la vieille* : proposer la نخالة à toute la famille, chaque matin ; son eau est « جلاءٌ للصّدر », elle nourrit ; on la **sèche** ensuite, elle redevient ce qu'elle était, on la **revend au premier prix** : « ونكون قد ربحنا فضل ما بين الحالين ». Elle répond : « أرجو أن يكون اللّه قد جمع بهذا السّعال مصالح كثيرة... فيها صلاح بدنك وصلاح معاشك ».
  5. *Verdict du cercle* : « قال القوم : صدقت. مثل هذا يُكتسب بالرّأي، ولا يكون إلاّ سماويّا. »
- **Arguments** : la sentence (« أوّل كلّ كبير صغيرٌ ») ; la volonté de Dieu d'agrandir le petit ; l'accumulation (بيوت الأموال, dirham sur dirham, قيراط près de قيراط) ; la comparaison (رمل عالج, ماء البحر) ; l'exemple vécu du marchand de سَقَط, qui vend poivre et pois chiches au قيراط et finit par acheter **مائة جريب** ; son propre exemple (la نخالة).
- `اعرف` — *الأماكن* : رمل عالج, sables entre فيد et القريات sur la route de La Mecque, sans eau ; proverbial « على الكثرة ». *الشّرح* : 1 قيراط (ج قراريط), « نصف الدانق أو ربع سدس الدينار », « نصف عُشْر الدينار في أكثر البلاد » · 2 سقط, « مالا خير فيه من كلّ شيء » · 3 جريب (ج أجربة وجُرْبان), mesure de terre ; pour le grain, « قدر أربعة أقفزة » ; الجربة : المزرعة · 4 الفانيذ (de بانيد, فارسيّة), douceur de sucre, farine d'orge et ترنجبين (imprimé « الترنجيينْ » [sic]) · 5 الخزيرة, شبه عصيدة avec ou sans viande, ou bouillon de son · 6 النشاشتج (فارسيّة معرّبة), l'amidon (النشا) du froment.
- `فكّك` :
  > ممّا يمكن اعتماده في تفكيك النّصّ :  
  > - القصّة الإطار والقصّة المضمّنة.  
  > - أنواع الخطاب (حجاج / سرد / حوار).  
  > اذكر حدود كلّ مقطع وأسند إليه عنوانا بعد اختيار المعيار المناسب.  
- `حلّل` :
  > 1 - استخرج الحجج الّتي اعتمدها البخيل في النصّ للإقناع بمذهبه وصنّفها حسب أنواعها.  
  > 2 - ماهي الأساليب البلاغيّة المستعملة في القسم الأوّل من النّادرة ؟ بين دلالة كلّ أسلوب وقيمته في  
  > حمل المتقبل على الاقتناع.  
  > 3 - قام سلوك البخيل على مفارقة ولّدت الإضحاك .كيف ذلك ؟  
  > 4 - بين الشّخصيّات الحاضرة في هذه النّادرة صلات تقوم على التّناصر والتّحالف. وضّح ذلك وبيّن  
  > أبعاده الاجتماعيّة.  
- `قوّم` :
  > - قارن بين سلوك المريض العاديّ وسلوك البخيل المريض. ماذا تستخلص من ذلك ؟  
  > - ما رأيك في موقف الجماعة من سلوك هذا البخيل وتعليقهم عليه في آخر النّصّ ؟  
- `توسّع` :
  > - الحقل المعجمي : استخرج من النصّ الكلمات الّتي تنتمي إلى مجال الطعام ثمّ صنّفها حسب معيار تختاره.  
  > - الحقل الدلالي : ابحث في المعجم عن دلالات كلمة ''معاش''.  
  > - ابحث عن بعض الأقوال المأثورة الّتي تدلّ على معنى مشابه للجملة التّالية : ''إن أوّل كلّ كبير صغير''.  
- `إضاءات` (p.186) — **معاني الاستفهام غير الأصليّة : النفي مع الحصر (التقرير) · العرض** :
  > * هل بيوت الأموال إلاّ درهم على درهم''؟  
  > خرج الاستفهام في هذا المثال عن معناه الأصلي وهو الاستخبار ليفيد معنى النفي إذ يمكن تعويض حرف  
  > الاستفهام (هل) بأداة نفي ''ما... الأموال إلاّ درهم على درهم''. واقتران معنى النفي بالحصر يفيد الإثبات  
  > والتّقرير. فالمتكلّم يثبت ما يراه حقيقة وهو أنّ الأموال تتجمّع شيئا فشيئا. فهو استفهام غايته حمل المتقبّل  
  > على الإقرار.  
  > * «لِمَ لا تطبخين كلّ يوم نخالة ؟»  
  > أفاد الاستفهام في هذه الجملة العرض إذ كانت غاية المتكلّم حمل السامع (الزوجة) على قبول ما  
  > يعرضه عليها بلين ورفق.  
- `شذرات` (p.186) : (a) **المكّي**, à qui l'on reproche son peu de rire : « إنّ الّذي يمنعني من الضّحك أنّ الإنسان أقرب ما يكون من البذل إذا ضحك وطابت نفسه » (البخلاء ص 123). (b) **صالح بن رمضان**, أدبيّة النصّ النثريّ عند الجاحظ ص 6 : le type de l'avare permet à الجاحظ de détourner le sujet « عن غايته الاجتماعيّة وبعده الواقعيّ » vers « غاية كلاميّة » : « لغةُ البخيل فيه هي البخل عينه », « يصبح به القول في البخل غاية في ذاته ».

**نادرة 3 — « رُدَّ القَميصَ عَافَاكَ اللّهُ »** · البخلاء, ص 36 · **p.187–189** · personnages : **زُبيْدة (بن حميد)**, **النّديم** son ami ; la femme du نديم et الصبّاغ, évoqués.

- `تمهيد` (**أرثر كوستلر**) : « إنّ الضّحك يتولّد عن صدام بين مبدأين متعارضين، أي صراع بين أطر مرجعيّة مختلفة، أو بين سياقين متلازمين، أو نمطين من المنطق أو بين عالمين من النص . »
- **Étapes du récit** :
  1. *Le don* : ivre une nuit, زبيدة offre une chemise à un ami. Celui-ci, craignant « البَدَوَات » et sachant que c'est « من هفوات السّكر », rentre **sur-le-champ** et en fait un بَرْنَكان pour sa femme.
  2. *Le regret* : au matin زبيدة cherche la chemise, apprend le don, fait venir l'homme et argumente ; puis, le voyant résolu, change de registre.
  3. *Le dialogue pied à pied* et le retournement (texte intégral de l'échange) :
  > فلمّا أصبح سأل عن القميص وتفقَّدَه. فقيل له :«إنّك قد كسوته فلانا». فبعث إليه، ثمّ أقبل عليه،  
  > فقال: «أَمَا علمت أنّ هِبَةَ السّكران وشراءه وبيعَه وصَدَقته وطلاقَهُ لا يجوز؟ وبعدُ فإنّي أكره ألاّ يكون  
  > لي حمدٌ، و أن يوجِّهَ النّاسُ هذا منّي على السّكر، فرُدَّه عليّ حتّى أهَبَه لك صاحيًا عن طيب نفس،  
  > فإنّي أكره أن يذهب شيء من مالي باطلا».  
  > فلمّا رآه صمّم أقبل عليه فقال: «يا هَناه (3) إنّ النّاس يمزحون ويلعبون ولا يؤَاخَذُون بشيء من  
  > ذلك فرُدّ القميص، عافاك الله».  
  > قال له الرّجل:«إنّي و اللّه قد خفت هذا بعينه، فلم أضع جنْبي إلى الأرض حتّى جيّبته(4) لامرأتي.  
  > وقد زدت في الكمّين وحذفت المقاديم(5) . فإن أردت بعد هذا كلّه أن تأخذه فَخُذْهُ».  
  > فقال: «نعم آخذه، لأنّه يصلح لامرأتي كما يصلح لامرأتك.»  
  > قال: «فإنّه عندالصَبّاغ.»  
  > قال: «فهاته!»  
  > قال: «ليس أنا أسلمْتُه إليه.»  
  > فلمّا علم أنّه قد وقع، قال: «بأبي وأمّي رسولُ الله - صلّى اللّه عليه وسلّم- حيث يقول: جُمِع  
  > الشّرّ كلّه في بيتٍ، وأُغلق عليه فكان مفتاحه السّكر.»  
- **Arguments de زبيدة, dans l'ordre** : (1) l'argument juridique : don, achat, vente, aumône et répudiation de l'ivrogne « لا يجوز » ; (2) le souci de la réputation : être loué du don, ne pas le voir attribué à l'ivresse ; (3) la promesse : « حتّى أهَبَه لك صاحيًا عن طيب نفس » ; (4) l'horreur de perdre son bien « باطلا » ; (5) la plaisanterie : « إنّ النّاس يمزحون ويلعبون ولا يؤاخذون » ; (6) la chemise transformée irait aussi à sa propre femme ; (7) une fois perdu, le hadith contre l'ivresse. **Parades du نديم** : la rapidité, la transformation du vêtement (col, manches élargies, devant coupé), le teinturier, « ليس أنا أسلمْتُه إليه ».
- `اعرف` — *الأعلام* : **زبيدة بن حميد**, « صيرفيّ بصريّ كبير كان يملك مائة ألف دينار ويستخدم العديد من الغلمان » ; الجاحظ (الحيوان) : « وكان بين عقل زبيدة إذا شرب عشرة أرطال وبين عقله إذا ابتدأ الشرب مقدار صالح ». *الشرح* : 1 البَدَوات (مفرده بداةٌ, de بدا) : « ما يبدو من الرأي » · 2 بُرْنُكانْ (فارسيّة معرّبة) : الكساء الأسود أو الكساء مطلقا · 3 هناه, mot de النّداء, « يكنّى بها عن اسم نكرة كما يُكَنّي عن الاسم العلم بفلان » · 4 جَيّبَ القميص : جعل له جيبا أي طوْقًا · 5 المقاديم, مفرده المقدّم : من الشيء أوّله.
- `فكّك` : « في النصّ ثلاثة مقاطع سرديّة، اذكر حدودها وضع لكل مقطع عنوانا. »
- `حلّل` :
  > 1 - استخرج حجج زبيدة لاسترجاع القميص ثم صنّفها و بيّن نظام تدرّجها.  
  > 2 - قامت صورة البخيل في هذه النادرة على مجموعة من التناقضات. وضّح ذلك و بيّن  
  > وجوه الغرابة فيها.  
  > 3 - انقلب الموقف في النادرة، فتحوّل زبيدة من فاعل إلى ضحيّة. بيّن ذلك واستجل أثره في  
  > بناء النادرة.  
  > 4 - في النصّ مجموعة من القيم المتضاربة. استخرجها واستخلص من ذلك صورة المجتمع  
  > الذي رسمه الجاحظ.  
- `قوّم` : « استمدّ البخيل بعض حججه من مرجعية دينيّة. ما رأيك في حجاجه؟ »
- `توسّع` :
  > - الحقل المعجمي: استخرج من خطاب البخيل المفردات التي تنتمي إلى مجاليْ الدين والفقه.  
  > - الحقل الدّلالي : ابحث في أحد المعاجم عن دلالات فعل ''بَطَلَ''.  
  > - أَثْرِ هذه النّادرة بمقاطع وصفيّة تصف فيها البخيل ماديًّا ونفسيًّا مستفيدا من أساليب  
  > الوصف عند الجاحظ.  
- `إضاءات` (p.189) — **الدلالة الزمانيّة للفعل : الماضي في الدّعاء · المضارع بعد « حتّى »** :
  > - «فرُدّ القميص عافاك اللّه».  
  > استعمل المتكلّم الفعل (عافى) في صيغة الماضي الدّالة على الانقضاء إلاّ أنّها في سياق الدّعاء تدلّ على  
  > طلب انقضاء الفعل في الزمان المستقبل.  
  > - «ردّ عليّ القميص حتّى أهبه لك صاحيا»  
  > ورد الفعل (وهب) في صيغة المضارع المنصوب ودلّ على إمكان وقوع الحدث في الزمان المستقبل  
  > لاقترانه بحرف التّعليل ''حتّى''، وهو حرف ينصب الفعل المضارع ويدلّ على إمكان وقوع الحدث  
  > المقترن به في الزمان المستقبل.  
  > * فالدّلالة الزّمانيّة للأفعال تتعيّن بواسطة صيغة الفعل في سياقه من الجملة أو النّصّ وبواسطة الحروف  
  > المقترنة بالفعل.  
- `شذرات` (p.189) : (a) **أبو جعفر الطّرسوسي** (البخلاء ص 58) : on lui met de la غالية sur la moustache ; sa lèvre le démange, il la gratte **par l'intérieur**, « مخافة أن تأخذ إصبعه من الغالية شيئا ». Commentaire de الجاحظ : « وهذا و شبْهُه إنّما يطيبُ جدّا إذا رأيْتَ الحكاية بعينك لأنّ الكتاب لا يصوّر لك كلّ شيء ». (b) **عبد الفتّاح كيليطو**, الكتابة والتناسخ ص 72 : « النّادرة الشفّافة » renvoie immanquablement à un **nom** ; certains actes ne peuvent venir que d'une personne donnée, et la reconnaître « يزيد من حدّة مفعول النّادرة ».

### p.190 — ورقة منهجيّة « كيف أدرس : الحِجَاجُ »

> * حدّ الحجاج  
> الحجاج خطاب غايته حمل المتقبّل على الإذعان والاقتناع بما طرح عليه لا لصحّته دوما، إذ كثيرا ما  
> ينطوي خطاب المتكلّم على مغالطات مقصودة، بل لشدّة ارتباط مقدّماته بنتائجه وحرص صاحبه  
> على ترتيب المواضع والأدلّة ونظم الحجج والأقيسة نظما ملزما مفحما.  
> * في الحجاج والاستدلال  
> يمكن التمييز بين الحجاج والاستدلال في خطاب البخيل مثلا من خلال تمثّل الخطاطتين التاليتين:  

**\* خطاطة الحجاج** (schéma restitué d'après l'image ; deux pôles en ellipses fléchés vers le cadre central) :

| | المُحاجُّ ← | **الوضعيّة الحجاجيّة** | → المحجوج |
|---|---|---|---|
| ↓ أطوار الحجاج | | « الاستدراج – الجدل – سيرورة الحجاج – الاستنتاج – الإفحام والإلزام » | |
| ↓ (flèches réciproques entre les deux colonnes) | منطلقات المحاجّ ومقاصده | السياق النفسيّ الاجتماعيّ | ردود أفعال المحجوج اللغوية والعملية |

**\* خطاطة الاستدلال** :

| | المستدلّ ← | **مقام الاستدلال** | → المتقبّل |
|---|---|---|---|
| ↓ أطوار الاستدلال | | « المقدّمات – البسط – البراهين والأقيسة – التّمثيل – الاستنتاج » | |
| شروط الاستدلال | | « عدم التناقض – ارتباط المقدّمات بالنتائج – التناسب والتوافق » | |
| ↓ (flèches réciproques entre les deux colonnes) | منطلقات المستدلّ وطرائق تحليله | السياق العلمي المعرفي | القبول أو الرفض باعتماد معيار الصحّة والخطإ |

⚠️ Le schéma du **حجاج** n'a **pas** de case « شروط » : elle n'existe que pour l'**استدلال**.

### نصوص مختارة — النوادر 4 et 5 (p.191–196)

**نادرة 4 — « بَصُرَ بِمَلَكِ المَوْتِ »** · البخلاء ص 39 · **p.191–193** · personnages : **جبل**, visiteur nocturne ; **أبو مازن**, l'avare.

- `تمهيد` : « لا يتورّع البخيل حفاظا على ماله من اللّجوء إلى التّمويه و التكلّف. وهو، إذ يعجز أحيانا عن صدّ الضّيف بلطيف الحجج، فقد يلجأ إلى التجانن أو التحامق والتساكر للتخلّص من صعب المواقف. »
- **Étapes du récit** :
  1. *Le calcul de جبل* : sorti de nuit, il craint الطائف (la ronde) et المستقفي (le détrousseur) ; il passera la nuit chez أبي مازن, « في أدنى بيت أو في دهليزه », sans rien lui coûter, et partira à l'aube.
  2. *Le malentendu de la porte* (passage décisif) :
  > فدقّ عليه البابَ دقَّ واثق و دقَّ مُدلّ(3) و دقّ من يخافُ أن يُدركه الطائف أو يقفوَه المستقفي،  
  > وفي قلبه عزُّ الكفاية(4) و الثقة بإسقاط المؤنة. فلم يشكّ أبو مازن أنه دقّ صاحب هديّة، فنزل سريعًا.  
  > فلما فتح الباب و بَصُر بجبل، بُصر بملك الموت. فلما رآه جبل واجما لا يحير كلمة، قال له: ''إني  
  > خفت معرّة(5) الطّائف و عجلة المستقفي فملتُ إليك لأبيت عندك.'' فتساكر أبو مازن، و أراه أنَّ  
  > وجومه إنّما كان بسبب السّكر. فخلّع(6) جوارحه(7) و خبّل لسانه، و قال: ''سكران و اللّه، أنا واللّه  
  3. *Les garanties de جبل* : « كُنْ كيفَ شئتَ » ; la saison est douce, ni hiver ni été ; il n'a besoin ni de la terrasse ni d'une couverture ; il est « ثَمِلٌ من الشّراب، شبْعان من الطعام », sort de chez « أخصب الناس رَحْلا » ; il ne veut qu'« une » إغفاءة dans le vestibule.
  4. *La comédie de l'ivresse et la porte fermée* :
  > تدعَني أُغْفي في دهليزك إغفاءةً واحدةً، ثم أقوم في أوائل المبكّرين.'' قال أبو مازن - و أرخى عينيه  
  > وفكّيه ولسانه، ثم قال: سكرانُ، واللّه، أنا سكرانُ، لا واللّه ما أعقل أين أنا، واللّه إنْ أفهمُ ما تقول.''  
  > ثم أغلق الباب في وجهه، و دخل لا يشكّ أن عذره قد وَضح، و أنه قدْ ألطف النظر حتّى وقع على  
  > هذه الحيلة.  
- **Ruse** : le **تساكر**, en paroles (« سكران و اللّه, أنا واللّه سكران », « واللّه إنْ أفهمُ ما تقول ») et en gestes (membres relâchés, langue embarrassée, yeux, mâchoires et langue pendants).
- `اعرف` — *الأعلام* : **جبل**, « قد يكون جبل العمّي », moqué par أبي نواس « في خمس قطع », chanteur des assemblées de celui-ci. *الشرح* : 1 الطائف, العاسّ الذي يدور حول البيوت ليحرسها ليلا · 2 المستقْفي, de استقفاه : « قَفَا أثره ليسلبه » · 3 مُدلّ, أدلّ عليه : وثق بمحبّته فأفرط عليه ; اجترأ · 4 الكفاية : استغنى به عن غيره · 5 معرّة, مصدر ميمي : الأذى و المساءة و المكروه · 6 خلّع, مزيد من خلَع : نزع ; تخلّع في مَشْيه : هزّ منكبيْه و يديْه · 7 جوارح, مفرده جارحة : العضو العامل من الجسد.
- `فكّك` :
  > * ممّا يمكن اعتماده في تقطيع هذا النصّ:  
  > - أنماط الخطاب ( سرد / حوار ) .  
  > - ثنائية الطلب / الصدّ.  
  > - الأفعال المتّصلة بالباب ( الدّق / الفتح / الإغلاق ) .  
  > اختر أحد هذه المعايير لتفكيك النصّ وضع لكل مقطع عنوانا.  
- `حلّل` :
  > 1 -أطنب الجاحظ في وصف حالة جبل عند دقّ الباب. ما هي الأساليب و الصيغ اللغويّة التي قام عليها  
  > الوصف؟ و ما مقصد المؤلّف من ذلك؟  
  > 2 - حاول البخيل صدّ الضيف بوسائل لغوّية وحركيّة ( قولا ، حركةً ). استخرجها و بيّن وجوه  
  > الإضحاك فيها.  
  > 3 - صنّف الحيل التي يلجأ إليها البخلاء للتخلّص من مقتضيات الضيافة بالعودة إلى النصوص السابقة واذكر  
  > المعيار الذي اعتمدته في التصنيف.  
- `قوّم` : « مَا موقف الجاحظ من البخيل في هذا النصّ؟ وما مقاصده ؟ ادعم جوابك بقرائن دقيقة. »
- `توسّع` (p.193) : 1. « ابحث عن مؤنث الكلمات التّالية: ثمل – سكران – شبعان » ; 2. « أكمل الجدول على كراسك » (cases vides = à compléter, le manuel ne donne pas la réponse) :

  | الفعل | انصدع | تساكر | خلّع | أغفى | احتاج |
  |---|---|---|---|---|---|
  | **الوزن** | انفعل | … | فعّل | … | افتعل |
  | **الجذر** | … | س - ك - ر | … | غ - ف - و | … |
  | **المعنى** | المطاوعة | … | التعدية (الجعْلية) | الصيرورة | … |

  > 1 -ارتبطت قيمة الضيافة عند العرب بظروف اقتصادّية و طبيعيّة ميّزت البيئة العربيّة - هل تجد في هذا النصّ  
  > ما يدعم هذا الرأي؟  
- `إضاءات` (p.193) — **« إنْ » النّافية و« إنْ » الشّرطيّة** :
  > * «إنْ أفهمُ ما تقولُ» ( الجاحظ )  
  > دخل الحرف ''إنْ'' على جملة فعلية فأفاد النفي - فهو هنا بمعنى ''لا''.  
  > * «إنْ الكَافِرون إلاَّ في غُرُورٍ». ( سورة الملك  الآية 20).  
  > دخلت ''إنْ'' في هذا المثال على جملة اسمية في تركيب حصر فأفادت النفي ( ولم تنصب المبتدأ ).  
  > * « إنْ شئت فأكلة و موتة» ( الجاحظ )  
  > * إنْ تبغني في حلقة القوم تلْقَني وإن تقتنصني في الحوانيت تصْطَد » ( طرفة ).  
  > يتصدّر حرف الشرط « إنْ » المثاليْن السّابقين. وتجزم « إنْ » فعلي الشرط و الجزاء إذا كانا في المضارع.  
- `شذرات` (البخلاء ص 59) : un homme de مرو entend الحسن exhorter à l'aumône et promettre « سرعةَ الخلَف » ; il donne tout, devient pauvre, attend un an, puis un an, et revient : « هذا يحلّ لك؟ اللصّ كان يصنع بي أكثر من هذا؟ »

p.194 : tableau « الشّراهة », **1493**, de **جيروم بوش**, avec le portrait de **عليّ الأسواريّ** à table (البخلاء ص 114) :

> وصف الجاحظ عليّا الأسواريّ -وكان من الأكَلَة- فقال:«...وكان إذا أكلَ ذهبَ عقلُهُ، وجحَظَت  
> عينُهُ وسكرَ وسدِرَ وانبهرَ، وتربَّدَ وجهُه، ولم يسمعْ ولم يُبصِرْ. فلمّا رأيْتُ ما يعتريهِ، وما يعتري الطعام  
> منهُ، صرت لا آذَنُ لهُ إلاّ ونحنُ نأكُلُ التمر والجوْزَ والباقلّى. ولم يفْجَأْني قطُّ وأنا آكل تمرا إلاّ استفَّهُ سفًّا،  
> وحساهُ حسوًا، وزدا به زَدْوًا، ولا وجده كنِيزا إلاّ تناول القطعة كجُمْجُمة الثّورِ. ثمّ يأخذُ بحضنيها،  
> ويُقلُّها من الأرض، ثمّ لا يزال ينهشها طولا وعرضًا، ورفعًا وخفضا حتّى يأتي عليها جميعًا...»  

**نادرة 5 — « أرَانِي أنفُخُ فِي غَيْرِ فَحْمٍ »** · البخلاء ص 61 · **p.195–196** · personnages : **أبو محمّد الحزاميّ** (عبد الله بن كاسب), **الجاحظ** narrateur et confident, **عليّ الأسواريّ**, l'emprunteur absent.

- `تمهيد` (البخلاء ص 59) : الحزامي, كاتب مُوَيْس et de داود بن أبي داود, « كان من أبخل من برأ اللّه و أطيب من برأ اللّه. و كان له في البخل كلام، وهو أحد من ينصره و يفضّله و يحتجّ له و يدعو له ».
- **Étapes** :
  1. *L'événement unique* : عليّ الأسواريّ lui a emprunté **مائة درهم** ; il vient trouver الجاحظ « وهو حزين منكسر ».
  2. *Le diagnostic de الجاحظ* : on ne s'attriste que faute d'échapper au prêt, de peur de perdre l'argent, ou par crainte de la plainte ; or passer pour avare « هي قُرَّة عينك » ; alors, pourquoi cet abattement ?
  3. *La réponse de الحزامي* : ce n'est pas l'argent, c'est qu'on ait **osé demander** (passage décisif) :
  > قال: «اللهم غَفْرا! ليسَ ذلك بي إنّما بي أنّي قد كنت أظنُّ أن أطماعَ الناس قد صارت بمعزل عنَّي  
  > وآيسةً مني، وأنّي قد أحكمتُ هذا الباب و أتقنتُه، وأوْدَعتُ قلوبَهم اليأس، و قطعتُ أسباب الخواطر.  
  > فأراني واجدًا(1) منهم. إن من أسباب إفلاس المرء طمَعَ الناس فيه لأنهم إذا طَمعوا فيه احتالوا له الحيَل  
  > ونصبوا له الشُّرُك، وإذا يئسوا منه فقد أمن. وهذا المذهَبُ من عليٍّ استضعافٌ شديد. وما أشكُّ أنّي  
  > عندَه غَمْر(2) و أنّي كبعض مَنْ يَأكُلُ مالَه. وهو مَعَ هذا خليطٌ (3) وعشير. وإذا كان مثله لم يعرفْني،  
  > ولم يتقرَّر عندَه مذهبي، فما ظنُّك بالجيران، بل ما ظنُّك بالمعارف؟ أراني أنفُخ في غير فحم و أقدحُ بزَنْد  
  > مُصلد(4). ما أخوَفَني أن أكون قد قُصِدَ إلىَّ بقول. ما أخوفَني أن يكون اللهُ في سَمائه قد قَصَد إلى أن  
  > يُفقرني!.»  
- **Logique de l'avare** : la ruine vient de l'espoir des gens ; il croyait avoir déposé le désespoir dans leurs cœurs ; si un familier (خليط وعشير) l'ignore, que penseront les voisins et les connaissances ? L'affaire devient cosmique : Dieu lui-même aurait décidé de l'appauvrir.
- `اعرف` — *الأعلام* : **عليّ الأسواريّ**, « أحد متكلّمي المعتزلة », peint en « أكولا شرها نهما » ; **أبو محمد الحزامي** (ou الحرامي), grand chapitre des البخلاء, écrivait pour « السّراة والولاة ». *الشرح* : 1 واجد, صفة مشبّهة : وجد وجْدا, حزن ; وجد عليه مَوْجدة, غضب ; وجَدَ به, أحبّه · 2 غَمْر : لم يجرّب الأمور · 3 خليط (ج خُلَطاء) : الشريك والصّاحب والجار المصافي والزّوج وابن العمّ · 4 زَنْد مُصْلد : صوّت ولم يقدح.
- `فكّك` : « بني النصّ على حدث واحد ولّد موقفين مختلفين . قطّع النص في ضوء ذلك. »
- `حلّل` :
  > 1 - بين الجاحظ الرّاوي و أبي محمد الحزاميّ علاقة وطيدة - اذكر القرائن الدّالة على ذلك من النصّ.  
  > 2 - رسم الجاحظ نفسيّة البخيل من خلال تصوير علاقته بالناس. حلّل دعائم هذه العلاقة وانعكاسها على  
  > نفسّية البخيل.  
  > 3 - تنّوعت أساليب البخيل لتصوير فداحة الخطب الذي أصابه والإقناع بخطورته - استخرج بعض هذه  
  > الأساليب وبيّن ما تولّده من فكاهة.  
- `قوّم` :
  > تقلّصت في الخطاب مساحة السّرد واتّسعت مساحة الوصف والتحليل. هل قلّص ذلك من قيمة النادرة  
  > القصصّية؟ علّل جوابك.  
- `توسّع` :
  > - الحقل المعجمي: استخرج من النصّ الكلمات التي تنتمي إلى مجالي الحزن و الخوف.  
  > - ابحث في المعاجم وكتب الأمثال عن بعض الأقوال المأثورة التي تدلّ على معنى الخيبة بعْد بذل الجهد.  
  > - في الآداب الأجنبّية روايات و مسرحيّات عني أصحابها بوصف سلوك البخلاء و نفسيّتهم - ابحث عن  
  > بعض العناوين واذكر أسماء مؤلّفيها.  
- `إضاءات` (p.196) — **المجاز المرسل والمجاز العقليّ** :
  > 1 - « أودعت قلوبهم اليأْسَ ».  
  > * في هذا المثال استعملت كلمة « اليأس » في غير معناها الحقيقي فاليأس لا يودع والقرينة المانعة من إرادة  
  > المعنى الحقيقي سياقية. فالمجاز هنا مرسل.  
  > 2 - « كنت أظنّ أنّ أطماع الناس صارت آيسة منّي ».  
  > * أسند أحد مشتقات الفعل ( أيس ) في كلمة آيسة إلى الطمع مع وجود قرينة تمنع من أن يكون هذا الإسناد  
  > حقيقيّا، فالطمع لا ييأس، و المجاز هنا عقلي.  
  > - فالمجاز المرسل: هو استعمال كلمة في غير معناها الحقيقيّ مع وجود قرينة تدلّ على عدم إرادة المعنى الحقيقي  
  > ( والعلاقة بين اللفظ و ما استخدم له ليست المشابهة ).  
  > - و المجاز العقلي: هو إسناد الفعل أو أحد المشتقّات إلى غير صاحبه مع وجود قرينة تمنع من أن يكون الإسناد  
  > حقيقيا.  
- `شذرات` : **خالد بن صفوان** au mendiant qui trouve un dirham trop peu : « إن الدرهمَ عُشْرُ العَشْرة، و إن العَشرة عُشْر المائة، وإنّ المائة عُشر الألف، وإن الألف عُشر العشرة آلاف. أما ترى كيف ارتفع الدرهمُ إلى دية مسلم؟ »

### p.197 — ورقة منهجيّة « كيف أدرس : أنواع الفكاهة ووسائلها »

**\* في حدّي الفكاهة والضّحك**
> الفكاهة خاصيّة متّصلة بالإنسان تستمدّ مادّتها من الأقوال والأفعال والأحوال ونشاط  
> اجتماعي يتطلّب إدراكا عقليّا وقدرة على التذوّق والفهم. وهي ماثلة في النّادرة والملهاة  
> والقصيدة الهجائيّة والرّسم الكاريكاتوري والتّعبير الجسدي وغير ذلك. أمّا الضّحك فهو ردّ  
> الفعل النّفسي الجسدي على ما في الفكاهة من روح الدعابة والهزل.  

**\* أنواع الفكاهة** (sept cases, de droite à gauche) :

| التهكّم | السخريّة | الحماقة | الدّعابة | المحاكاة | النكتة | المفارقة |
|---|---|---|---|---|---|---|

**\* وسائل الإضحاك** (cinq cases) :

| الإضحاك بالقول | الإضحاك بالموقف | الإضحاك بالوصف الساخر | الإضحاك بالحركة | الإضحاك بإبراز الغريب المستطرف |
|---|---|---|---|---|

**\* وظائف الفكاهة** (cinq cases) :

| النّقد الاجتماعي | جعل المتلقّي ينخرط في قيم الباثّ المتفكّه | حمل المتقبّل على تبنّي سلوك معيّن | التّرويح عن القارئ والسّامع | إعادة تركيب منظومة القيم والمعايير |
|---|---|---|---|---|

Note de bas de page : « انظر لمزيد التّفصيل جذاذة "فنّ الإضحاك" بكتاب "آفاق أدبيّة" لتلاميذ السّنة الأولى من التّعليم الثّانوي ص 299. » Le manuel **ne définit pas** un à un les sept types ni les cinq moyens.

### نصوص مختارة — النوادر 6 à 10 (p.198–211)

**نادرة 6 — « إنّ الخُرْقَ شُؤْمٌ »** · البخلاء ص 116–117 · **p.198–200** · personnages : **تمّام بن جعفر** ; un **نديم** hypothétique (« إن قال له... »).

- `تمهيد` (**عادل خضر**, « صناعة النّادرة ») : « إنّ النّادرة موسومة بما تتناوله من مواضيع يتّصل معظمها بأنماط السلوك الشاذّ والتفكير الغريب والمنطق العجيب و الكلام المحال والقول الملحون والخطاب غير المستقيم في موازين العقل. »
- **Mouvement** :
  1. *Portrait d'ensemble* : « بخيلا على الطعام، مفرط البخل », il cherche à qui mange son pain « كل علّة » et « كلَّ طائلة », jusqu'à le déclarer parfois « حلال الدم ».
  2. *Détail, en trois couples de répliques contraires* ; quoi que dise l'invité, la conclusion est qu'il **mange trop** :

  | الموضوع | إن قال النديم... | ردّ تمّام |
  |---|---|---|
  | **المشي** | « ما في الأرض أحد أمشى منّي » | « و ما يمنعك من ذلك و أنت تأكل أكل عشرة؟ وهل يحمل الرجل إلا البطنُ؟ » |
  | | il est le plus faible marcheur, essoufflé après trente pas | « و كيف تمشي، وقد جعلت في بطنك ما يحمله عشرون حمَّالا؟ » ; « وأيّ بطين يقدرُ على الحركة؟ » |
  | **الضّرس** | sa dent l'a fait souffrir toute la nuit | « عجبت كيفَ اشتكيتَ واحدًا، و كيف لم تشتك الجميع؟ » ; même les meules syriennes s'usent ; « ارفق فإن الرفق يُمْن، و لا تخرق بنفسك فإنّ الخُرْقَ شؤم » |
  | | jamais une dent ne lui a fait mal | « يا مجنون لأن كثرة المضغ تشدُّ العُمور و تقوَي الأسنان » ; l'inaction ramollit ; « ولكن رفقا، فإنّ الإتعابَ ينقضُ القوّة » |
  | **الماء** | personne ne boit autant que lui | « لا بدّ للتراب من ماء. ولا بدّ للطين من ماء يبلّه ويرويه » ; l'eau de l'Euphrate ne suffirait pas |
  | | il n'a presque rien bu | « لأنك لا تدعُ لشُرب الماء موْضعًا، ولأنّك تكنز في جَوفك كنزا لا يجد الماءُ معه مدخلاً » ; qui ne boit pas à table ignore combien il a mangé, d'où la تخمة |

- `اعرف` : **تمّام بن جعفر**, avare cité une seule fois (« قصّة تمّام بن جعفر »). *الشرح* : 1 طائلة (ج طوائل) : الترة، الثأر، العداوة · 2 الحُضْر : العدْو في وثب · 3 الكظيظ, صفة مشبّهة, plein au point de ne plus respirer ; الكِظَّةُ : البطْنة · 4 حاكّة : السنّ · 5 المنحاز, اسم آلة de نَحَزَ (دَقَّ) : « بين الهاون والمهراس » · 6 الخُرْق : حمُقَ ; خَرُقَ بالشيء : جهله ولم يحسن عمله · 7 ريّخَهُ : أوهنه و ألاَنَهُ.
- `فكّك` :
  > * اختر أحد المعايير التالية لتفكيك النص ثم ضع لكل مقطع عنوانا :  
  > - ثنائية الإجمال و التفصيل.  
  > - الوصف و الحوار: أنماط الخطاب.  
  > - مواضيع الوصف و مواضيع الحوار.  
- `حلّل` :
  > 1 - تنوّعت مواضيع الحوار بين البخيل و النديم لكنّ البخيل استطاع أن يعقد الصلة بينها وبين الطعام  
  > والشره. بيّن ذلك.  
  > 2 - يعكس خطاب البخيل قدرة على الاحتجاج للشيء وضدّه.ادرس نماذج من الحجج التي قدّمها  
  > وبيّن مدى وجاهتها.  
  > 3 - تتجلّى في خطاب تمّام بن جعفر بعض آثار المشافهة. استخرج بعض القرائن الدالة على ذلك وبيّن  
  > قيمة هذه الأساليب في صناعة النادرة.  
- `قوّم` :
  > «قامت بعض نوادر البخلاء على تركيب كمّي اعتباطي بين وحدات مفردة ليس بينها جامع غير انتسابها إلى  
  > البطل أو اتصالها به ». هل ينطبق هذا الحكم على نادرة تمّام بن جعفر؟  
- `توسّع` (p.200, donne la **typologie des حجج**) :
  > 1 - لو كنت مكان تمّام بن جعفر و أردت الإقناع بمضارّ الشراهة و النهم، ما هي الحجج الّتي يمكنك  
  > إضافتها للتّأثير في مخاطبك؟  
  * 2. « تصنّف الحجج حسب أنواعها و منها » : **حجة الواقع · حجة المثال · حجة السلطة · حجة المقارنة · حجة التعريف · حجة الحكاية المثلية**. « ابحث في النصوص السابقة عن مثال لكل نوع منها. »
- `إضاءات` (p.200) — **الصّفة المشبّهة** (« المِنْحَازُ » après إنّ, imprimé ainsi [sic]) :
  > * كان تمّام بن جعفر بخيلا على الطعام.  
  > * أيّ بطين يقدر على الحركة؟  
  > * فكيف بالمشي الكثير؟  
  > * إنّ المِنْحَازُ الغليظ ليتعبه الدقّ.  
  > بُني الوصف في هذه الجمل على صفات مشبهة ( بخيل- بطين- كثير- غليظ ) تعلّقت بأفعال لازمة تفيد  
  > الحالة أو الصفة ( بخل- بطُن- كثُر- غلُظ ) فدلّت على ثبوت هذه الصفات في صاحبها ثبوتا عامّا.  
  > وتدلّ الصفة المشبهة على أربعة أمور مجتمعة:  
  > - الصّفة: وهي معنى مجرّد كالبخل والكثرة ...  
  > - فاعل الحدث: وهو الذي يتّصف بهذه الصفة.  
  > - ثبات تلك الصفة في الموصوف ثباتا زمانيا عامّا.  
  > - دوام الملازمة أو ما يشبه الدوام.  
- `شذرات` (البخلاء ص 119) : تمّام, ravi par un chanteur, déchire sa chemise et ordonne à son مولى **المحلول** d'en faire autant ; celui-ci n'en a pas d'autre. « فشقّة [sic]، و أنا أكسوك غدًا ». « فأنا أشقّه غدًا ». « أنا ما أصنَع بشقّك له غدًا؟ ». « و أنا ما أرجو من شقّه الساعة؟ ». الجاحظ : jamais il n'entendit parler d'un autre qui « يقايِسُ و يُناظِر » en pleine transe.

**نادرة 7 — « فما هَضَمَه إلاّ الضَّحِكُ »** · البخلاء ص 123–124 · **p.201–203** · personnages : **محفوظ النّقّاش**, l'hôte ; **الجاحظ** (أبو عثمان), invité et narrateur.

- `تمهيد` (**طه الحاجري**, مقدمة البخلاء ص 34) : « أوّل ميزة لرجل الفنّ و أظهرها أنّه يستطيع أن يتكلّم بكل لسان و يصطنع كل هيئة و يتغلغل إلى بواطن النفوس المختلفة.. »
- **Étapes du récit** :
  1. *L'invitation* : au sortir de المسجد الجامع, de nuit, محفوظ presse الجاحظ de dormir chez lui : pluie, froid, obscurité, pas de feu ; il a « لِبَأ لم ير النّاس مثله » et des dattes sans pareilles.
  2. *L'attente et le plat* : « فأبطأ ساعةً ثّم جاءني بجام لبإ و طبق تمر ».
  3. *La dissuasion*, au moment où il tend la main, puis *le dénouement par le rire* (passages décisifs) :
  > فلمّا مددت قال: يا أبا عثمان، إنّه لبأ و غِلظهُ، وهو اللّيلُ وركودُه، ثمّ ليلُ مطرٍ و رطوبة وأنتَ رجل  
  > قد طعنتَ في السّن، ولم تزل تشكو من الفالج(4) طَرَفا، و مازال الغليل يسرع إليك، وأنت في الأصل  
  > لستَ بصاحب عَشاء. فإن أكلتَ اللِّبأ ولم تبالغ كنت لا آكلا و لا تاركا و حرِشَتْ طباعك، ثمّ قطعت  
  > الأكل أشهى ما كان إليك. وإن بالغت بِتنا في ليلة سوء من الاهتمام بأمرك. ولم نعدّ لك نبيذا و لا  
  > عسلا. و إنما قلتُ هذا الكلام، لئلاّ تقولَ غدًا: كان و كان. و اللّه قد وقعتُ بين نابيْ أسد. لأنّي لو لم  
  > أجئك به و قد ذكرتُه لك، قلتَ بَخُل به و بدا له فيه(5). وإن جئتُ به ولم أحذّرك منه، ولم أذكّرك كلَّ  
  > ما عليك فيه، قلتَ: لم يشفق عليّ ولم ينصح. فقد برئت إليك من الأمرين جميعا. فإن شئتَ فأكلةٌ  
  > وموتةٌ، وإن شئتَ فبعض الاحتمال ونومٌ على سلامة.  
  > فما ضحكتُ كضحكي تلك اللّيلة، ولقد أكلتُه جميعا فما هضمه إلاّ الضّحكُ و النّشاطُ والسّرور،  
  > فيما أظنّ. ولو كان معي من يفهم طيبَ ما تكّلم به لأتَى عليّ الضّحكُ، أو لقضى عليّ. ولكنّ ضحكَ  
  > من كان وحده لا يكون على شطر مشاركة الأصحاب.  
- **Arguments de محفوظ** : le لبأ est lourd ; la nuit immobile ; pluie et humidité ; l'âge de l'invité ; son début de فالج ; sa soif facile ; il ne dîne pas d'habitude ; manger peu excite l'appétit, manger beaucoup inquiète la maison ; ni نبيذ ni عسل pour remède ; et le dilemme « بين نابيْ أسد » (ne rien apporter : « بَخُل به » ; apporter sans prévenir : « لم يشفق عليّ ولم ينصح »). Conclusion : « فإن شئتَ فأكلةٌ وموتةٌ، وإن شئتَ فبعض الاحتمال ونومٌ على سلامة ».
- `اعرف` : **محفوظ النقاش**, cité dans cette seule نادرة, « قد يكون من أصدقاء الجاحظ ». *الشرح* : 1 لبأٌ, أوّل اللّبن عند النتاج · 2 ناهيك به, حسْبُك · 3 جامٌ (ج جامات و أجْوام), récipient d'argent ou semblable · 4 الفالج, شلل يصيب أحد شقّيْ الجسم طولا · 5 بدا له في الأمر : جدّ له فيه رأْيٌ.
- `فكّك` : « ممّا يمكن اعتماده في تفكيك النص ما يلي: **الدعوة – الصدّ – النتيجة**. وضّح حدود كل مقطع و بين قيمته في بناء النادرة. »
- `حلّل` :
  > 1 - استخرج من خطاب البخيل أنواع الحجج و الأساليب المتوخّاه لصدّ الجاحظ عن الطعام وبيّن قيمتها  
  > الحجاجيّة ( وجاهتها - نظام تدرّجها ).  
  > 2- يعيش بخيل الجاحظ تمزّقا بين نظامين من القيم- وضّح ذلك مبيّنا أثر هذا التمزّق في أقواله و أفعاله.  
  > 3 - حدّد مواطن الفكاهة في النصّ و الأساليب التي توخّاها الجاحظ للإضحاك.  
  > 4 - ماذا تستخلص من موقف الجاحظ في نهاية النادرة؟  
- `قوّم` : sur la dernière phrase du texte (« ...ضحك من كان وحده لا يكون على شطر مشاركة الأصحاب ») : « ما رأيك في تعليق الجاحظ هذا؟ و بِمَ تفسّره؟ »
- `توسّع` :
  > 1 - سعى الجاحظ في مقدّمة ''البخلاء'' إلى التدليل على قيمة الضحك و التشريع له بإثبات فوائده. عد إلى  
  > المقدّمة لاستخراج أهم الحجج التي أوردها ثم دعّمها بحجج من عندك مستفيدا من الدّراسات العلميّة  
  > المختصّة (طبّ - علم نفس) في هذا الموضوع.  
  > 2 - ابحث في الانترنيت عن عناوين مؤلفات اهتمّت بموضوع الضّحك من زوايا مختلفة واذكر أصحابها.  
- `إضاءات` (p.203) — **المفعول فيه للزّمان** :
  > * لمّا مددت قال: يا أبا عثمان ...''  
  > اشتملت هذه الجملة الفعلية المركّبة على:  
  > - فعل رئيسي : ( قال )  
  > - فعل ثان : ( مدّ ) هو جزء من مركّب إضافي متكون من ظرف ( لمّا ) و مركب إسنادي فعلي مضاف إليه  
  > (مددت) و جاء هذا المركب الإضافي (لمّا مددت) مفعولا فيه للزمان فدلّ على زمان وقوع الحدث  
  > الرئيسي وهو القول.  
  > - فالمفعول فيه للزمان وظيفة تعبّر عن التزامن بين حدثين بواسطة الظرف المضاف (لمّا - حين - بينما...)  
  > - كما قد تعبّر عن أسبقيّة الحدث الرئيسي لحدث ثان بواسطة قبل ( أن. ما ) أو لاحقيّة الحدث الرئيسي على  
  > حدث ثان بواسطة بعد ( أن- ما ).  
- `شذرات` (p.203) : (a) البخلاء ص 45 : chez **الباسياني**, à la rupture du jeûne, l'hôte lève la main avant tous, s'allonge et récite : « إنّما نُطْعمُكمْ لوجْه الله، لا نُريدُ منْكم جَزَاءَ و لا شُكورا ». (b) **محمّد الجويلي**, نحو دراسة في سوسيولوجيّة البخل ص 202–203 : الجاحظ défend un système de valeurs hérité, « قيم الكرم والشّعر وشكل الحديث القصصي », auquel s'ajoute **le rire** ; l'avare se l'interdit, d'où l'image du « الخائف، العبوس المقطّب الجبين دوما » ; le rire devient « موقفًا اجتماعيًّا تاريخيًّا وصار الهزل عين الجدّ ».

**نادرة 8 — « اجْرُشْ يَا أبَا كعْبٍ اُجْرُشْ »** · البخلاء ص 127–128 · **p.204–206** · personnages : **موسى بن جَناح**, l'hôte ; **أبو كعب**, narrateur et invité ; les voisins.

- `تمهيد` (الجاحظ, مقدمة البخلاء ص 3) : « و قلتَ لا بد أن تعرّفَني الهنات التي نمّت على المتكلّفين و دلّت على حقائق المتموّهين و هتكت عزّ أستار الأدعياء و فرّقت بين الحقيقة و الرياء ».
- **Étapes du récit** :
  1. *L'invitation* : موسى réunit ses voisins pour l'إفطار, en ramadan.
  2. *Le prêche avant le repas*, après la prière du مغرب (passage décisif) :
  > فلمّا صلّينا المغرب، ونجز(1) ابنُ جناح، أقبل علينا ثّم قال: لا تعجلوا فإنّ العجلة من الشّيطان.  
  > وكيف لا تعجلون وقد قال جلّ ذكره: ﴿وَكَانَ الإِنْسَانُ عَجُولاَ﴾ و قال: ﴿خُلقَ الإِنْسَانُ مِنْ عَجَلٍ﴾.  
  > اسمعوا ما أقول، فإنّ فيما أقول حُسنَ المؤاكلة، و البعد عن الأثرة، والعاقبة الرّشيدة و السّيرةَ المحمودةَ:  
  > إذا مدّ أحدكم يده إلى الماء فاسْتَسقَى - وقد أتيتم بهطّة(2) أو بجوذابة(3) أو بعصيدة، أو ببعض ما  
  > يجري في الحلق و لا يساغ بالماء، و لا يُحتاج فيه إلى مضغ، وهو طعام يد لا طعام يدين، وليست على  
  > أهل اليد منه مؤنة، وهو ممّا يذهب سريعا - فأمسكوا حتّى يفرغ صاحبكم. فإنّكم تجمعون عليه  
  > خصالا، منها: أنّكم تنغّصون عليه تلك الشّربة، إذا علم أنّه لا يفرغ إلاّ مع فراغكم. و منها أنّكم  
  > تُحنقونه ولا يجد بدّا من مكافأتكم فلعلّه أن يتسرّع إلى لقمة حارة فيموت، و أنتم ترونه، و أدنى ذلك  
  > أن تبعثوه على الحرص وعلى عظم اللّقم. ولهذا ما قال الأعرابي حين قيل له: « لم تبدأ بأكل اللّحم  
  > الذي فوق الثّريد؟ قال: لأن اللّحم ظاعن و الثّريد مقيم ». وأنا و إن كان الطّعام طعامي فإنّي كذلك  
  > أفعل، فإذا رأيتم فعلي يخالف قولي فلا طاعة لي عليكم.  
  3. *La mise en pratique* : dès qu'un convive tend la main pendant qu'un autre boit : « يدك يا ناسي. ولو لا شيء لقلت لك يا متغافلُ ».
  4. *Le plat et la chute* :
  > قال: وأتانا بأرُزّة و لو شاء إنسان أن يعدّ حبّها لعدّه، لتفرّقه و لقلّته. قال فنثر عليْها لَبَكَةً(4) من  
  > دِبْس(5) مقدار نصف أسَيْكرة(6) فوقعت لَيْلَتَئِذٍ في فمي قطعةٌ - و كنت إلى جنبه - فسمع صوتها  
  > حين مضغتها، فضرب يده على جنبي ثم قال: « اجرش(7) يا أبا كعب أجرش ».  
  > قلت: « ويلك! أما تتّقي الله! كيف أَجرُش جزءا لا يتجزّأ! ».  
- **Arguments de موسى** : « العجلة من الشّيطان », deux versets, l'utilité pour les invités (« حُسنَ المؤاكلة، و البعد عن الأثرة ») ; les torts faits au buveur (lui gâcher sa gorgée, l'irriter, lui faire avaler une bouchée brûlante, dont il mourrait, le pousser à la gloutonnerie) ; le mot du bédouin : « لأن اللّحم ظاعن و الثّريد مقيم » ; son propre exemple.
- `اعرف` : **موسى بن جناح**, avare peu connu, cité deux fois dans l'ouvrage. *الشّرح* : 1 نجز : تمّ وقضي ; أتمّهُ · 2 هطّة, riz et lait · 3 جوذابة, viande, riz, sucre et noisettes · 4 لبْكة, de لبَك, خلطه ; bouchée de ثريد · 5 الدّبْسُ, عسل التمر · 6 أسيكرة, إناء صغير جدا · 7 اجرش, أمر de جرش : قشره و حكّه, لم يُنْعم دقّه. *تخريج الآيات* : سورة الإسراء, الآية 11 ; سورة الأنبياء, الآية 37.
- `فكّك` : « قسّم النصّ إلى مقاطع مستندا إلى ثنائّية: الدعوة الصدّ أو الأفعال المتّصلة بالأكل. »
- `حلّل` :
  > 1 - استخرج من خطاب البخيل الحجج التي قدّمها للإقناع بمضارّ العجلة في الأكل و بين نوع كل حجّة  
  > والتدرج الذي يحكم خطابه.  
  > 2 - رسم الجاحظ صورة البخيل من خلال أقواله و أفعاله حدد أهمّ سماته مبينّا مواطن الغرابة فيها.  
  > 3 - استخرج نماذج من المفارقات و المبالغات في هذه النادرة و وضّح قيمتها في توليد الفكاهة و إثارة  
  > الضحك.  
  > 4 - يعكس النصّ تحوّلا في منظومة القيم في مجتمع الجاحظ - وضّح ذلك.  
- `قوّم` : « هل ترى هذا البخيل قد نجح في إقناع مخاطبيه؟ علّل رأيك. »
- `توسّع` (p.205–206) :
  > 1 - بين خطاب البخيل المطوّل في هذه النادرة و فنّ ''الخطبة'' صلات ووشائج. حاول تبيّنها بالعودة إلى نماذج  
  > من خطب الجاهليّة و الإسلام.  
  > 2 - كوّن ملفّا تجمع فيه معلومات عن الخطابة مهتمًّا بما يلي: (حدّ الخطبة، أنواع الخطب، أهم أعلامها في  
  > الجاهلية و العصر الإسلامي الأوّل، مقوّماتها.)  
  > 3 - أكمل الجدول التالي على كراسك مستعينا بما جاء في الإضاءة اللغوية:  

  | المصدر | الوزن | الفعل | دلالة الوزن |
  |---|---|---|---|
  | المؤاكلة | مفاعلة | … | … |
  | … | … | تغافل | … |
  | … | … | تُنغّصُ | … |
  | تفرُّقٌ | … | … | المطاوعة |

  > 4 - ابحث عن أقوال مأثورة أو حكايات مثليّة تبيّن مزايا التريّث و مضارّ العجلة- ( يمكن الاستفادة من  
  > ''كليلة و دمنة'' لابن المقفّع ).  
- `إضاءات` (p.206) — **معاني المزيد : تفاعل، تفعّل، فعّل** :
  > * من المعاني التي يفيدها الوزن تفاعل: المطاوعة - المشاركة - التظاهر - حصول الفعل بصفة متتالية.  
  > * من المعاني التي يفيدها الوزن تفعّل: المطاوعة - بذل الجهد في القيام بالفعل - تكرر وقوع الفعل أو وقوعه  
  > تدريجيا - اتصاف الفاعل بصفة جديدة - الانتساب إلى مذهب أو دين - معنى الاتخاذ.  
  > * من معاني الوزن فعّل - الجعليّة ( التعدية ) - المبالغة و التكثير. الاتجاه في المكان.  
- `شذرات` (البخلاء ص 18) : **ثُمامة** : partout le coq offre le grain à la poule, « إلا ديَكة مرو », qui l'arrachent du bec des poules : « فعلمت أن بخلهم شيء في طبع البلاد و في جواهر الماء، فمن ثمّ عمّ جميعَ حيوانهم ».

**نادرة 9 — « إنَّمَا العَيْنُ مكروهٌ يحدُثُ »** · البخلاء ص 147–148 · **p.207–208** · personnages : **رمضان**, narrateur ; **شَيْخ أهوازيّ** ; personne d'autre sur le bateau.

- `تمهيد` : l'avare choisit « العزلة و الانكفاء على الذات », enfreint les سنن الجماعة « إجلالا للمال وخوفا من الشرّ المتربّص », ce qui rompt les liens et consacre l'individualisme ; « فكيف صوّر الجاحظ في هذه النادرة "**جدليّة الفرقة والجماعة**" ؟ »
- **Étapes** (texte court, donné en entier) : le cadre du bateau (جعفريّة), narrateur à la poupe, شيخ à la proue ; le repas pris sans offrir ; les deux avertissements au regard ; l'empoignade à coups de poulet ; la réplique de l'avare battu ; le rire et la réconciliation :
  > وقال رمضان: كنتُ مع شَيْخ أهوازيّ(1) في جَعْفَرية(2)، و كنتُ في الذَّنَب و كان في الصّدر.  
  > فلمّا جاء وقت الغداء، أخرج من سَلة له دَجاجة و فَرْخًا واحِدًا مبرّدًا، وأقبلَ يأكلُ ويتحدّثُ ولا يعرضُ  
  > عليّ. وليسَ في السفينة غيري و غيرُه. فرآني أنظرُ إليه مرّة، و إلى ما بينَ يديه مرّة. فتوهّم أني أشتهيه  
  > وأستنيطه(3)، فقال لي: لِمَ تحدِّق النَّظَر؟ مَن كان عندَه أكل مِثلي، ومن لم يكنْ عندَه نظر مثلك. قال:  
  > ثم نظَر إليَّ وأنا أنظرُ إليه، فقال: يا هناه أنا رجل حَسَن الأكل، لا آكُل إلاَّ طيَّب الطعام و أنا أخافُ أن  
  > تكونَ عينُك مالحة(4). و عينُ مثلِكَ سريعة، فاصرف عنِّي وجهَكَ. قال فوثبتُ عليه، فقبضتُ على  
  > لِحيته بيدي اليُسرى، ثم تناولتُ الدّجاجة بيدى اليُمنى، فمازلتُ أضربُ بها رأسَه حتى تقطَّعت في  
  > يدي. ثم تحوَّل إلى مكاني، فمسَح وجهه و لحيَتَه، ثم أقبلَ عليّ فقال: «قد أخبرتُك أن عينك مالحة،  
  > وأنّك ستُصيبني بعين». قلتُ: «وما شَبَهُ هذا من العَين؟»، قال: «إنما العينُ مكروه يحدُث. فقد أنزلتْ  
  > بنا عينُك أعظمَ المكروه». فضحِكتُ ضَحِكًا ما ضحكتُ مثلَه، وتكالمنا حتى كأنّه لم يقل قبيحاً، وحتى  
  > كأنّي لم أفرُط عليه.  
- **Arguments de l'avare** : « مَن كان عندَه أكل مِثلي، ومن لم يكنْ عندَه نظر مثلك » ; la peur du **mauvais œil** (« عينُك مالحة »). Battu, il tient sa preuve : « إنما العينُ مكروه يحدُث ».
- `اعرف`, الشرح : 1 أهوازيّ, de الأهواز, « غربيّ إيران » · 2 جعفريّة, de الجعفر (النهر) : سفينة نهرية · 3 أستَنيطهُ, مزيد de ناطَ : علّق ; انتاط به, تعلّق · 4 مالحة, صفة مشبّهة ; عين مالحة « كناية عن الشرّ ».
- `فكّك` : « قطّع النّص مستعينا بما يلي » : تنوّع أنماط الخطاب · العلاقة بين الشخصيتين و تطوّرها · التحوّل في الأفعال.
- `حلّل` :
  > 1 - تحوّل البخيل في هذا النصّ من فاعل إلى ضحيّة، كيف تجلّى ذلك في بناء النادرة؟  
  > 2 - يبدو البخيل الأهوازي معرضا عن قيم الجماعة من ناحية منخرطا في معتقداتها من ناحية أخرى،  
  > استخرج القرائن الدالّة على ذلك و بيّن دلالات هذا السلوك.  
  > 3 - حدّد مواطن الطرافة في أقوال هذا البخيل و أفعاله. وبيّن قيمتها في توليد الفكاهة.  
  > 4 - قامت محاولات الصدّ عن الطعام على حجّتين، استخرجهما وبيّن مدى وجاهة كلّ منهما.  
- `قوّم` :
  > - قال السّارد في آخر النصّ :«وتكالمنا حتّى كأنّه لم يقل قبيحًا وحتّى كأنّي لم أفرط عليه». ما القيمة الأخلاقّية  
  > التي جمعت الشخصيتّين من جديد؟ وهل تراها ضروريّة للعيش مع الآخرين؟  
- `توسّع` :
  > 1- شفّتْ هذه النادرة و غيرها عن قيم ومعتقدات ومظاهر حضارّية صوّرها الجاحظ انطلاقا ممّا عاينه في  
  > مجتمعه.أنجر بحثا تحلّل فيها هذه الأبعاد الحضارّية و الاجتماعيّة و الفكريّة التي ميّزت عصر الجاحظ انطلاقا  
  > مما طالعته من كتاب البخلاء و من دراسات عن هذا العصر.  
  > 2 - بين البخيل الأهوازي في هذا النصّ و البخيل الخراساني في نصّ «كلام بكلام» أوجه تشابه و أوجه  
  > اختلاف، حدّدها مهتّما بما يلي:  
  > * بناء النادرة  
  > * صورة البخيل.  
  * « الحقل الدلالي : حدد دلالة كلمة «عين» في الأمثلة التالية » : لا تطلبْ أثرًا بعد عين · هذه القصيدة من عيون الشعر · اشتريتُ بالعين لا بالدَّين · نعمَ اللهُ بك عيْنًا · بعتُهُ عينًا بعَيْن · لقيتُه أوّلَ عيْن.
- `إضاءات` (p.208) — **تحليل الجملة نحويا** (tableau restitué d'après l'image ; Ø = فاعل مستتر, noté par le signe barré) :

  | مـن | كان عنده | أكل | Ø | مثلى |
  |---|---|---|---|---|
  | اسم موصول | مركب إسنادي اسمي صلة الموصول | فعل ماض | فاعل | مركب إضافي حال |

  | مـن كان عنده | أكل Ø مثلى |
  |---|---|
  | مركب موصولي اسمي **مبتدأ** | مركب إسنادي فعلي **خبر** |

  L'ensemble : « **جملة اسمية مركبة** ».
- `شذرات` (البخلاء ص 28) : **سجّادة** : les gens de مرو marchent trois mois sur la pointe des pieds, trois mois sur les talons, pour n'avoir porté leurs خفاف que trois mois sur six, « مخافة أن تنجرد نعال خفافهم أو تنقَب ».

**نادرة 10 — « قَدْ أَشْكَلَ عَلَيْنَا هَذَا الأمْرُ »** · البخلاء ص 138–139 · **p.209–211** · personnages : **أبو سعيد المدائنيّ** ; son cercle, « أصحابُ العِينَة والبُخَلاء الذين يتذاكرون الإصلاح ».

- `تمهيد` (**طه الحاجري**, مقدمة ص 56) : « إنّ سخرية الجاحظ تقصد إلى الأذواق المترفة و المدارك المرهفة حتى لقد يرى بعض القرّاء هذه الصورة أو تلك من صوره الساخرة فلا يكاد يتنبّه إلى مواطن السخرية فيها، إذ كانت سخرية الذهن الدقيق والذّوق الرّفيع المهذّب و الفنّ الخالص المتمكّن ».
- **Étapes** : (1) le cercle apprend que أبو سعيد va **chaque jour** à الخُرَيْبة réclamer **cinq dirhams** : « هذا خَطأ عظيم و تضييع كثير » ; (2) il se réunit contre lui « على طريق التفرّغ وَالاستفادة منه » et dresse l'acte d'accusation ; (3) أبو سعيد répond point par point ; (4) il ajoute l'argument décisif ; (5) le cercle capitule : « لا و الله لا سألناك عن مُشكِلة ».
- **Accusation et défense** :

| الاتّهام (الجماعة) | الدّفاع (أبو سعيد) |
|---|---|
| **البدن** : « لا نأمنُ عليك انتقاضَ بدنك » ; malade, il négligerait les grosses créances pour une petite | il craint plus « من الدَّعَةِ، و من قلّة الحرَكة » ; « و ما رأيتُ أصحّ أبدانًا من الحمَّالين والطَّوافين » ; chez lui il monte et descend exprès. Pour l'éloigné : « لا أعرض للبعيد حتى أفرغ مِنَ القريب » |
| **الطعام** : la fatigue fait dîner davantage, et cela « أكثر من خمسة دراهم » | « ليس لنفسي عندي إلاَّ مالها » : si son âme lui compte les jours de peine, il lui comptera les jours de repos |
| **الثوب** : traverser le souk, « فمن ههنا نَتْرة، ومن ههنا جَذبة، فإذا الثوب قد أودى » | il traverse le souk avant que les gens ne se lèvent pour la prière et revient « على ظَهر السوق » |
| **النعل والسراويل** : ils s'usent, se salissent, se déchirent | « فإنما نعلي في يدي، وسراويلي في كمِّي » ; il ne les met qu'à la porte du débiteur |
| « فاقتضاء القليل أدّى بك إلى هذا » | l'argument qui « تفي بجميع ما ذكرتم » (ci-dessous) |

  > « فهاهنا واحدةٌ تفي بجميع ما ذكرتم » قالوا: « وما هي؟ » قال: « إذا علِم القريبُ الدار، و من لي  
  > عليه ألوفُ الدنانير، شدَّة مُطالبتي للبعيد الدار، ومن ليسَ لي عليه إلا الفلوس، أتى بحقِّي و لم يُطمع  
  > نفسه في مالي. وهذا تدبيرٌ يجمع لي إلى رجوع مالي طولَ راحة بدني. ثم أنا بالخيار في تَرك الراحة،  
  > لأني أقسمها على الأشغال حينئذ كيف شئت. وأخرى أنَّ هذا القليل لو لم يكن فضلةً من كثير،  
  > وموصولاً بدَين لي مشهور، لجاز أن أتجافى عنه. فأمّا أن أدع شيئًا يُطمِع في فضول ما يبقَى على  
  > الغرماء، فهذا مالا يجوز ».  
  > فقاموا و قالوا بأجمعهم: « لا و الله لا سألناك عن مُشكِلة ».  
- `اعرف` — *الأعلام* : **أبو سعيد المدائني**, « من مياسير البصرة وأصحاب العينة » ; الجاحظ : « كان إماما في البخل وكان شديد العارضة، حاضر الحجّة، بعيد الرويّة ». *الأماكن* : الخُريْبة, حيّ من أحياء البصرة. *الشرح* : 1 **العينة** : « أن يبيع الرجل سلعة بثمن معلوم إلى أجل مسمّى ثم يشتريها منه بأقلّ من الثمن الذي باعها به » ; ainsi nommée « لحصول النقد لصاحب العينة لأن العيْن هو المال الحاضر من النقد » · 2 خلا (من العيب أو الذّم) : برئ منه · 3 الجلاوزة, مفرده جلْوَاز : الشرطيّ ; جَلْوَزَ : خفَّ وأسرع في الذهاب و المجيء.
- `فكّك` : « بني النص على سرد وحوار، قطّع النصّ في ضوء ذلك ثم بيّن أسباب عدم التوازن بين الخطابين. »
- `حلّل` :
  > 1 - قام الحوار بين جماعة البخلاء وأبي سعيد على ثنائية الاتهام والدفاع. استخرج في واديين الحجج  
  > التي اعتمدها كلا الطرفين لدعم موقفه ثم بيّن نوعها و التدرّج الذي يحكمها.  
  > 2 - حدّد مواطن الفكاهة في النصّ والأساليب التي توخّاها الجاحظ للسخرية من البخيل.  
  > 3 - حلّل صورة البخيل في النصّ ثم قارنها بنماذج البخلاء في النصوص السابقة لاستخلاص السمات  
  > المشتركة بينهم.  
- `قوّم` : « هل تشاطر الجاحظ الرأي في اعتباره أبا سعيد المدائني إمامًا في البخل؟ علّل موقفك. »
- `توسّع` (exercice lacunaire ; le manuel n'imprime pas la clé) :
  > * المعجم   : حدّد جذور الكلمات التالية وابحث عن معانيها: اقتضى - قَدَّ - الدَّعة - انتقاض.  
  > * الحقل الدلالي : ابحث عن دلالات فعل قضى ( اذكر أربع دلالات على الأقلّ )  
  > * املأ الفراغات بما يناسب من الكلمات التالية: (الدانق - القيراط - الدرهم - الحبّة.)  
  > 1 - ............. :كان أوّل أمره على نوعين: كبير و صغير - و قد عمد عبد الملك إلى إصلاح  
  > ذلك فوحّدهما و جعل .............. ستة دوانيق.  
  > 2 - ............. : نصف الدانق أو هو جزء من اثني عشر جزءا من الدرهم.  
  > 3 - ............. : سدس الدرهم.  
  > 4 - ............. : ربع القيراط. أو هي جزء من ثمانية و أربعين جزءا من الدرهم.  
- `إضاءات` (p.211) — **حرفا الاستئناف « الواو » و« الفاء » · الظروف المبنيّة على الضمّ** :
  > * «و قالوا ... »  
  > استعمل حرف الاستئناف ( الواو ) للربط بين الجمل ربطا يفيد الجمع بين الأحداث دون ترتيب.  
  > * «قد أشكل علينا هذا الأمر فأَخْبرْنَا عنه فقد ضاقت صدورُنا به»  
  > يستعمل حرف الاستئناف ( الفاء ) للربط بين الجمل فيفيد:  
  > الجمع مع : - ترتيب الأحداث  
  > - ترتيب السبب والنتيجة  
  > - ترتيب التفسير أو التفصيل لما هو مجمل.  
  > عيّن المعنى الذي أفادته الفاء في هذا المثال.  
  > * « وبعْدُ، فاقتضاء القليل أدّى بك إلى هذا ».  
  > * (للّه الأمرُ من قَبْلُ و من بَعْدُ.) سورة الروم الآية 4.  
  > - قَبْلُ وبَعْدُ: ظرفان مُبْهمان مبنيان على الضمّ.  
  > - حيثُ: ظرف مُبْهم مبنيّ على الضمّ.  
- `شذرات` (الجاحظ, مقدمة البخلاء ص 7) :
  > ''وللضّحك موضعٌ وله مقدارٌ، و للمزح موضع و له مقدار، متى جازهما أحدٌ و قصّر عنهما أحد صار  
  > الفاضِل خَطلاً و التقصيرُ نقصا ... و متى أُريدَ بالمزحِ النفعُ،و بالضحك الشيء الذي له جُعِل الضحكُ صار  
  > المزح جدّا و الضّحك وقارًا.''  

### نصوص تكميليّة (p.212–221)

**نصّ تكميليّ 1 — « صناعة النّادرة »** · **عادل خضر** · ندوة « مشكل الجنس الأدبي في الأدب العربي », منشورات كلية الآداب منوبة 1994, ص ص 249–252 · **p.213–215**.

- **Définition par la fonction** :
  > فالنّادرة - وإن بنيت على الشذوذ بحكم ما أورده صاحب اللّسان من أنّ نوادر الكلام تندر وهي  
  > ما شذّ وخرج من الجمهور لظهوره - لا تقع على مسمّاها ولا تُسَميِّ نصّها بتلك التّسمية إلاّ إذا  
  > حقّقت الوظيفة المنوطة بها وهي الضحك والإضحاك.  
  > وكما أن منظوم الكلام لا يكون شعرا إلاّ بالنيّة والقصد، فكذلك لا يكون شاذّ الأقوال نادرة إلاّ  
  > باللّهو والضحك وبما يتضمّنه من غرابة وعجب.  
  > وعلى هذا الحدّ والشرائط يتّضح أن المعايير البلاغيّة السالبة - وهي عيوب بليغ الكلام - ليست  
  > حتما عيار النّوادر إذْ بمفردها لا يتولّد منها الهزل ، والاقتصار عليها لا يثير الضحك ولا يبعث السّرور.  
  > فهي قاصرة عن إصابة المقصد ما لم تعاضدها أمور هي أشبه شيء بالقواعد تكفل مراعاتها حرارة  
  > النّادرة ونجاحها، ويمكن حصرها في قاعدة الإسم وقاعدة اللّغة.  
- **1. قاعدة الإسم (p.213–214)** : conditions selon lesquelles une نادرة s'attache à un nom propre ; le nom prépare l'auditeur au rire, donne « حرارة وبرودة ».
  - الجاحظ (البخلاء ص 7), le passage à citer :
  > يقول الجاحظ «لو أنّ رجلا ألزق نادرة بأبي الحارث جمّين والهيثم بن مطهّر وبمزبد وابن أحمر،  
  > ثمّ كانت باردة لجرت على أحسن ما يكون، ولو ولّد نادرة حارّة في نفسها، مليحة في معناها ثمّ  
  > أضافها إلى صالح بن حنين وإلى ابن النّوّاء وإلى بعض البغضاء لعادت باردة ولصارت فاترة، فإن الفاتر  
  > شرّ من البارد» (الجاحظ البخلاء ص 7)  
  - Le nom désigne moins un individu historique qu'une « صورة أنموذجيّة مرذولة », celle « للإنسان النّاقص في مروءته بحكم الاختلال الحاصل في الطبع والعقل واللّسان ». Héros des نوادر : « المجّان والحمقى والنَّوْكَى والجهّال والمغفّلين والبخلاء والمتطفّلين والأكلة والممرورين والمجانين والموسوسين ».
  - Leur rôle : reposer le lecteur du sérieux ; bien qu'exclus des « أبواب الجدّ », leurs dires remplissent les « أبواب الهزل » et entrent ainsi « في حدّ الأدب ». الجاحظ (البيان والتّبيين) : « اللّفظ الهجين الرديء والمستكره الغبيّ أعلق باللسان وآلف للسمع وأشدّ التحاما بالقلب من اللّفظ النّبيه الشريف والمعنى الرّفيع الكريم ».
- **2. قاعدة اللّغة (p.214–215)** : rapporter la نادرة « دون تبديل يمسّ ألفاظها أو تغيير يحوّر عبارتها ». Trois شرائط :

| الشّريطة | التّعليل | الشّاهد |
|---|---|---|
| 1) « تجنّب التكنية في مواضع الرفثِ » | « لأنّ الكناية تذهب بحلاوة النّادرة وحرارتها » | الحصري, جمع الجواهر في الملح والنوادر ص 63–66 |
| 2) « تجنّب الإعراب في مواضع اللّحن » | « لأنّ الإعراب يسلبها حرارتها ويذهب بطرافتها » | ابن قتيبة, عيون الأخبار, المقدّمة ص 13–14 : « لأنّ الإعراب ربّما سلب بعض الحديث حسنه وشاطر النّادرة حلاوتها » |
| 3) « تجنّب اللّحن في مواضع الإعراب » | « مرادفة في حكمها لسابقتها » | الجاحظ, البيان والتّبيين ج 1 ص 81 : la نادرة des أعراب se rapporte « مع إعرابها ومخارج ألفاظها » |

- **Conclusion** : la نادرة est intraduisible et intouchable ; « أيّ شكل من أشكال التّحوير... تدمير لبنيتها ومسخ لوظيفتها يخرج بها من حدّ الهزل إلى حدود الجدّ ». **مبدأ التناسب** : entre la نادرة et le nom de son héros, « أَوْشَاجٌ وعلائقُ » ; coupées, elle devient « أفتر ما تكون ».
- **مراكز الاهتمام (p.215)** : تعريف النّادرة · شروط حرارة النّادرة.

**نصّ تكميليّ 2 — « بنائيات البخل في نوادر البخلاء »** · **فدوى مالطي دوجلاس** · مجلّة فصول, القاهرة, المجلّد 13-12, السّنة 1993 · **p.216–219**.

- **Définition** :
  > ويمكننا تعريف نادرة البخلاء بوصفها وحدة سردية، مستقلّة تنطوي على فعل أو حدث، يكشف عن  
  > خاصية البخل عند شخص أو مجموعة من الأشخاص أو جماعة أو فئة من النّاس، قد يكون لها وجود  
  > تاريخي وتجمع بينها خاصيّة البخل. وعند فحص هذا التّعريف يتبيّن لنا أنه يقوم على فعل يُحَدِّدُ دورًا،  
  > يحدّد بدوره هذا الفعل. فما سوف نتبيّنه هو أن أهمّ ما يحدّد فئة النّوادر هو الفعل الّذي يعرّف دور  
  > الشخصيّة.  
- **Cinq catégories nommées, plus la « جماعيّة »** (classement morphologique, par la **وظيفة** ; chiffres imprimés) :

| الفئة | العدد والنسبة | البنية / الوظيفة | المثال |
|---|---|---|---|
| **« الشيء »** (p.216) | **79** نادرة, la plus nombreuse | **une seule** fonction : « استخدام – أو سوء استخدام – شيء بأسلوب غير عادي أو بعناية فائقة حرصا عليه » ; n'exige que l'avare seul (d'autres : conseillés, témoins, victimes). Objets : الطعام ≈ 45 %, الملبس 15 %, le reste (40 %) épars, dont الزّيت et المال 7 % chacun | الكساء الصّوفي ; « زقاق دبس » |
| **« الكرَم »** (p.216–217) | **54** نادرة (22 %) | **deux** fonctions successives ; « الرفض محظور حظرا تاما » ; l'avare **brise la chaîne** de l'hospitalité à un maillon, sans refuser ouvertement ; la seule présence d'un hôte et d'un invité ne suffit pas | نادرة المروزي (rupture au maillon 2) ; celui qui fait jeter des mouches sur le plat (maillon 6) |
| **« الأداة / الضحيّة »** (p.218) | **61** نادرة (25 %) | la fonction est « الفعل الّذي يحدّد انتقال القيمة » : l'avare gagne aux dépens d'une victime, parfois famille ou serviteurs ; tend vers l'argent et le commerce | عليّ الأسواريّ arrachant la bouchée de عيسى بن سلمان ; العنبري |
| **« الجماعيّة »** (p.218) | **5** نوادر | l'avarice répartie sur le groupe : « فالكلّ أداة وضحيّة في آن » | les Khurasaniens et la lampe (البخلاء ص 24), ci-dessous |
| **« البخيل = الضحيّة »** (p.218–219) | **20** نادرة (8,2 %) | deux fonctions : (1) on prend ou impose quelque chose à l'avare ; (2) il s'en irrite. Un généreux n'en serait pas gêné | — |
| **« الوعظ »** (p.219) | non chiffrée | **aucun acte** d'avarice : l'avarice est **recommandée**, parfois par l'éloge de la richesse | إسماعيل بن غزوان, « les avares sont plus intelligents » |

- « الشيء » et « الكرم » réunies : plus de la moitié du corpus (54,7 %), et presque toujours autour du **طعام** ; toutes deux reposent sur une **حيلة**.
- **سلسلة الكرم** (p.217), les six maillons, verbatim :
  > 1 - طلب ضمنيّ أو صريح.  
  > 2 - المضيف يتعرّف الطلب.  
  > 3 - المضيف يتعرّف ما يعنيه هذا الطلب وإن كان يتضمّن الملبس والمأوى أو كليهما.  
  > 4 - الطيّبات (الطعام غالبا) تقدّم بكميّة وفيرة  
  > 5 - الطيّبات التي تقدّم ذات نوعيّة جيّدة وقد أحسن إعدادها.  
  > 6 - توفير المناخ الملائم لتناول الطيّبات.  
  La rupture peut frapper tout maillon « ما عدا الحلقة الأولى بالطبع » ; le récit n'a pas besoin de dire les maillons précédents, le lecteur les suppose.
- **La lampe** (البخلاء ص 24) :
  > «وزَعَم أصحابنا أن خراسانيَّة ترافقوا في منزل، وصبروا عَلَى الارتفاق بالمصباح ما أمكن الصبر. ثمّ  
  > إنّهم تناهدوا وتخارجوا، وأبى واحد منهم أن يعينهم وأن يدخل في العزم معهم. فكانوا إذا جاء  
  > المصباح شدّوا عينه بمنديل، ولا يزالون كذلك، إلى أن يناموا ويطفئوا المصباح، فإذا أطفأوه أطلقوا  
  > عينيه» (ص 24).  
- **مراكز الاهتمام (p.219)** : تعريف النّادرة · معايير تصنيف النّوادر · مقوّمات كلّ صنف.

**نصّ تكميليّ 3 — « من الصّفات الفنيّة في كتاب البخلاء »** · **طه الحاجري** · من مقدّمته لكتاب « البخلاء », دار المعارف بمصر ط 7, ص ص 48–56 · **p.220–221**.

- **Première qualité : « البراعةُ في الوصف والدقّة في التّصوير »**, description **حسّيّ** et **نفسيّ**.
- **الوصف الحسّيّ** (p.220) : preuves, le portrait du juge عبد اللّه بن سوار et celui de **عليّ الأسواريّ** à table (cité au long, sur la langue de الحارثي ; le début est le passage de la p.194, la suite : « ثمّ لا يقع غضبه إلاّ على الأنصاف والأثلاث », « ولا رمى بنواة قطّ », « وكأنّه طالب ثأر », « وكأنّه عاشق مُغْتَلِمٌ أو جائع مقرورٌ »).
  - Méthode : il ne court pas après « التشبيهات والاستعارات » (sinon « بالقدر الطّبيعي ») ; son style est « وجه من وجوه **«الواقعيّة»** الغالبة عليه », servi par « قوّة إدراكه لقيم الكلمات » et l'art de les assembler.
- **الوصف النّفسيّ** (p.221) :
  > وبعد، فهذه صورة من قدرة الجاحظ على الوصف الحسّي وأسلوبه فيه، فأمّا الوصف النّفسيّ  
  > الّذي يعتمد على استشفاف الحركات النّفسيّة المختلفة الّتي تلابس البخل، واستبطان الأحاسيس الّتي  
  > تصاحبه وكشف المحاولات الباطنة الّتي يحاولها البخلاء، لإخفائه وستره مرّة، ولتبريره والدّفاع عنه  
  > مرّة أخرى، فشيء من أروع ما أتيح للجاحظ أن يبرزه ويفتّن فيه في آثاره الفنيّة، دقّةً في الملاحظة  
  > وبراعةً في السّياق وتغلغلاً في خفايا النّفس البعيدة (...)  
- **السّخريّة** (p.221) : « من أبرز الصّفات », présente dans toute l'œuvre, partout dans البخلاء. Ni « عارية فاقعة » ni outrancière comme celle du vulgaire : elle vise « الأذواق المترفة والمدارك المرهفة » (phrase reprise au تمهيد de la نادرة 10).
- **مراكز الاهتمام (p.221)** : الوصف الحسّي والوصف النّفسي · السّخريّة.

### ثبت بيبليوغرافي (p.222, abrégé)

- **المصدر** : الجاحظ, البخلاء, تحقيق طه الحاجري, دار المعارف, مصر, ط 7.
- **الكتب** : أحمد اِمبيريك, صورة بخيل الجاحظ الفنيّة من خلال كتاب البخلاء (1985) · شارل بلاّ, الجاحظ في البصرة وبغداد وسامراء (1961) · صالح بن رمضان, أدبيّة النصّ النثري عند الجاحظ (1990) · فرج بن رمضان, الأدب العربي القديم ونظريّة الأجناس (2001) · محمّد الجويلي, نحو دراسة في سوسيولوجيّة البخل (1990) · طه الحاجري, الجاحظ : حياته وآثاره (1962) · عادل خضر, « صناعة النّادرة » (1994) · عبد الفتّاح كيليطو, الكتابة و التناسخ (1985) · فدوى مالطي دو جلاس, بناء النصّ التّراثي (1985).
- **الدّوريّات** : توفيق بكّار, « جدلية الفرقة والجماعة », تحليل نصّ « كلام بكلام » (1984) · شفيق جبرى, تهكّم الجاحظ · محمّد الخبو, تحليل نصّ « الغذاء بالنخالة » (1985) · بشير المجدوب, deux articles (1976, 1975) · مالطي دو جلاس, بنائيات البخل (مجلّة فصول, 13/3, 1993). En français et anglais : Dichy, Pavel, Pellat.

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **النّادرة : حدّها وشروط حرارتها** : récit bref et autonome fondé sur l'écart et visant le rire ; قاعدة الإسم et قاعدة اللّغة (p.213–216).
  2. **الجاحظ وكتاب البخلاء** : vie, œuvres, prédécesseurs, passage de l'écrit « أخباريّ » à l'écrit « فنّيّ » (p.177–178, 180).
  3. **بناء النّادرة : ثنائيّة الدعوة / الصدّ** (ou الطلب / الصدّ), avec sa chute (p.181–183, 191–193, 201–208 ; سلسلة الكرم p.217).
  4. **الحجاج والاستدلال في خطاب البخيل** : schémas, étapes, types de حجج (p.184–190, 198–200, 209–211).
  5. **صورة البخيل وعلاقته بالجماعة** : psychologie, isolement, valeurs contraires (p.183, 187–189, 195–196, 203, 207–208).
  6. **البخيل الضحيّة et le classement des نوادر** par la وظيفة (p.187–189, 207–208, 216–219).
  7. **الفكاهة والإضحاك** : types, moyens, fonctions (p.197 ; appuis p.187, 191–193, 201–203, 211).
  8. **فنّ الوصف والسّخرية عند الجاحظ** : وصف حسّيّ / نفسيّ, الواقعيّة, سخرية fine (p.194, 209, 220–221).
- **Concepts / notions** : النادرة · الهزل / الجدّ · حرارة النادرة وبرودتها · القصّة الإطار والقصّة المضمّنة (التضمين) · ثنائيّة الدعوة/الصدّ, الطلب/الصدّ, الاتّهام/الدفاع · الفاعل والضحيّة · الحجاج / الاستدلال · المحاجّ / المحجوج · المفارقة · المنطق العجيب · منظومة القيم · جدليّة الفرقة والجماعة · الشعوبيّة · المشافهة · التساكر والتحامق والتجانن · الوظيفة (التحليل المورفولوجي) · الواقعيّة.
- **Points de langue des إضاءات** : التحذير et الدعاء en phrases réduites (p.183) · الاستفهام au sens de النفي/التقرير et de العرض (p.186) · temps du verbe dans الدعاء et après حتّى (p.189) · إنْ النافية / الشرطية (p.193) · المجاز المرسل / العقلي (p.196) · الصفة المشبّهة (p.200) · المفعول فيه للزمان, تزامن / أسبقيّة / لاحقيّة (p.203) · معاني تفاعل, تفعّل, فعّل (p.206) · جملة اسميّة مركّبة au مبتدأ موصول (p.208) · الواو / الفاء de الاستئناف, قبلُ وبعدُ وحيثُ (p.211).
- **Vocabulaire officiel** : محور، نصّ تمهيديّ / مختار / تكميليّ، مراكز الاهتمام ؛ تمهيد، اعرف، فكّك، حلّل، قوّم، توسّع، إضاءات، شذرات ؛ مقطع، معيار التقطيع، أنماط الخطاب (سرد / حوار / وصف / حجاج) ؛ الحقل الدلالي، الحقل المعجمي ؛ حجّة (الواقع، المثال، السلطة، المقارنة، التعريف، الحكاية المثلية) ؛ الاستدراج، الجدل، الإفحام، الإلزام ؛ التهكّم، السخريّة، الحماقة، الدعابة، المحاكاة، النكتة، المفارقة.
- **Textes & exemples types** : convention absurde et langage détourné, نادرة 1 ; récit enchâssé et accumulation, نادرة 2 ; arguments gradués puis avare perdant, نادرة 3 ; malentendu et comique de geste, نادرة 4 ; psychologie de l'avare, نادرة 5 ; prouver une chose et son contraire, نادرة 6 ; dilemme et rire partagé, نادرة 7 ; prêche intéressé et chute, نادرة 8 ; retournement et mauvais œil, نادرة 9 ; procès et réfutation point par point, نادرة 10.
- **Bornes de scope** :
  - ✅ **INCLUS** : les dix نوادر avec gloses et appareil ; le texte liminaire, les trois complémentaires ; les deux ورقات ; les إضاءات ; les anecdotes et citations des شذرات avec leur source imprimée.
  - ⛔ **EXCLU** :
    - tout corrigé présenté comme officiel : le manuel n'imprime **aucune réponse** (découpages, types de حجج, tableaux des p.193 et 206, lacunes monétaires p.211, sens de « عين » p.208, sens de الفاء p.211) ;
    - une définition « du manuel » pour chacun des sept types de فكاهة ou des cinq moyens : ils ne sont que **nommés** (p.197) ;
    - المقامة, الخبر, الحكاية المثلية et autres formes du قصّ : le محور annonce « من أشكال القصّ » mais n'en étudie qu'une ;
    - les autres نوادر des البخلاء, hors celles citées ici ; le détail des querelles mu'tazilites ;
    - le nombre total de نوادر de l'ouvrage (non imprimé) et le nombre de la فئة « الوعظ » ;
    - coquilles et bizarreries à ne pas transformer en item : numérotation « I » répétée (p.175) · « الترنجيينْ » (p.185) · « المِنْحَازُ » après إنّ (p.200) · numérotation « 1 » reprise après 2 (p.193) · « اسثارة » (p.220) · « المجلّد 13-12 » (p.219) contre « المجلّد 13، العدد 3 » (p.222).

## C8 Chapitre 8 — التواصل الشفويّ (1) : العلاقات بين الشّباب — المرئيّ والمكتوب (`08-tawasul-shafawi-1`, tome 1, p.223–241, transcrit à profondeur de génération)

Section d'oral du tome 1 : **19 pages imprimées**, garde p.223 (« التّواصل الشّفويّ / المسائل الحضاريّة »). Deux **مسائل حضاريّة** : **العلاقات بين الشباب** (p.224–232) et **المرئيّ والمكتوب** (p.233–241). Chaque séance part d'un ou de deux **سندات** (textes supports) et suit toujours le même déroulé en trois temps : **الإعداد** (préparer), **التّواصل** (échanger), **التّقويم** (évaluer). Il n'y a **ni ورقة منهجيّة ni encadré de règles** : toute la méthode de l'échange oral est **dans les consignes** ; elle est rassemblée en fin de section.

- **Plan de la section** (le manuel n'imprime pas de فهرس propre) :

| المسألة | الباب | السّند | الكاتب | ص |
|---|---|---|---|---|
| العلاقات بين الشّباب | I – الحبّ والصّداقة : أ – الحبُّ | الكلام في ماهيّة الحُبّ | ابن حزم الأندلسيّ | 225 |
| | | الخرافة (قصيدة) | نزار قباني | 226 |
| | ب – الصّداقة | تعريف الصّداقة في علم النّفس | د. أسامة سعد أبو سريع | 227–228 |
| | II – التّعاون والتّنافس | العَاقِلُ لا يَعْدِلُ بالإخْوَانِ شَيْئًا | عبد اللّه بن المقفّع | 229 |
| | III – العنف | العنف حالة مزاجيّة | عزّت حجازي | 231 |
| | | المدرسة وظاهرة العنف | عبد العزيز الهاني | 231–232 |
| المرئيّ والمكتوب | 1 | عالم الصّورة | شاكر عبد الحميد | 234–235 |
| | 2 | بين الصّحافة المرئيّة والمكتوب | شاكر عبد الحميد ؛ جورج عطيّة | 237–238 |
| | 3 | الحديث عن حرب بين المرئيّ والمكتوب أمر تجاوزته الأحداث | حوار مع امبرتو إيكو | 239–240 |

- **Montage (fidèle au manuel)** :

### المسألة الأولى — العلاقات بين الشّباب (p.224–232)

p.224, illustration : « الحبّ الّذي يُشْعلُ الكوْن », du peintre français **فراغونارد** (J. H. Fragonard).

**I – أ – الحبُّ, سند 1 : « الكلام في ماهيّة الحُبّ »** · **ابن حزم الأندلسيّ** · « طوق الحمامة في الألفة والألاّف », ص ص 47–51, الدّار التّونسيّة للنّشر 1986 · **p.225**.

- **Thèse** : l'amour est légitime, indicible, et tient à l'**union des âmes** :
  > الحُبُّ - أعزّك اللّه - أوّلُه هزل وآخره جدٌّ، دقّت معانيه لجلالتها عن أن توصَفَ، فلا تُدرَكُ  
  > حقيقتها إلاّ بالمُعاناة، وليس بمُنكَرٍ في الدّيانة ولا بمحظور في الشّريعة، إذ القلوب بيد اللّه عزّ وجلّ.  
  > وقد أحبّ من الخلفاء المهديّين والأئمّة الرّاشدين كثير.  
  > (...) وقد اختلف النّاس في ماهيّته وقالوا وأطالوا، والذي أذهب إليه أنّه اتّصال بين أجزاء النّفوس  
  > المقسومة في هذه الخليقة في أًصل عنصرها الرّفيع.  
- **Arguments** :
  1. *Religieux* : « إذ القلوب بيد اللّه عزّ وجلّ » ; exemple d'autorité : « وقد أحبّ من الخلفاء المهديّين والأئمّة الرّاشدين كثير ».
  2. *Par l'absurde, contre la beauté comme cause* : si c'était « حُسن الصّورة الجسديّة », on n'aimerait jamais le moins beau ; or beaucoup le préfèrent.
  3. *Par l'absurde, contre l'accord des caractères* : « لما أحبّ المرء من لا يُساعدُه ولا يُوافقه ». D'où : « فعلمنا أنّه شيء في ذات النّفس ».
  4. *Le contraste des causes* : l'amour qui a une cause « تفنى بفناء سببها » ; « فمن ودّك لأمر، ولّى مع انقضائه ».
- **ضروب المحبّة** (énumération complète) : محبّة المتحابّين في اللّه (la meilleure : par effort dans l'œuvre, par accord de doctrine ou par « فضل علم ») · محبّة القرابة · محبّة الألفة والاشتراك في المطالب · محبّة التّصاحب والمعرفة · محبّة البرّ يضعه المرء عند أخيه · محبّة الطّمع في جاه المحبوب · محبّة المتحابّين لسرّ يجتمعان عليه · محبّة بلوغ اللذّة وقضاء الوطر · **محبّة العشق**, « التي لا علّة لها إلاّ ما ذكرنا من اتّصال النّفوس ».
- **Conclusion** : toutes cessent avec leur cause, croissent et décroissent avec elle, « حاشا محبّة العشق الصّحيح المتمكّن من النّفس، فهي لا فناء لها إلاّ بالموت ».

**سند 2 : « الخرافة »** · **نزار قباني** · « قصائد متوحّشة », الأعمال الشعريّة الكاملة, ج 1, ص ص 659–660 · **p.226** (poème libre, imprimé sur deux pages d'un livre ouvert, séparées par « \* \* \* »).

- **Thèse** : l'éducation reçue a fait de l'amour une peur, une « خرافة ».
- **Accusations successives** : l'école coranique inculque dès l'enfance un « سخيف القول » (« رُكبةُ المرأة عَوْرَهْ », le rire et la voix de la femme aussi) ; la sexualité est peinte en ogre aux grands crocs ; on menace du châtiment divin et des couteaux ; le savoir se réduit à une فَلْقَة, un شيخ et une natte.
- **Conséquences** : des enfants poussés « كنباتات الصّحارَى », des sentiments déformés, des corps séparés d'eux-mêmes ; l'amour vu comme une porte dangereuse. La clôture à citer :
  > صَوَّرُوا الحُبَّ لنا .. بابا خطيرا  
  > لو فتحناهُ.. سقطنا ميّتينْ  
  > فنشأنا ساذجين  
  > نَحسَبُ المرأةَ .. شاةً أو بعيرَا  
  > ونرى العالَمَ .. جنسًا وسريرَا..  
- **Ce qui oppose les deux سندات** (base de la première consigne d'échange) : ابن حزم affirme l'amour permis et noble ; قباني dit ce qu'une éducation en a fait.

**الإعداد (p.226)**
> - أجر صحبة مجموعة من زملائك في الفصل تحقيقا تُجمّع فيه مواقف التّلاميذ والشّباب من الحبّ ومدى  
> حاجة الشّباب إليه.  
> - حلّل مواقف شرائح من المجتمع من علاقات الحبّ بين الشّباب وابن من خلال ذلك خطّة حجاجيّة تساهم  
> بها في النّقاش الذي سيدور بينكم في القسم.  

**التّواصل**
> - بالعودة إلى نصّي السّند ادرس تباين المواقف من الحبّ.  
> - يرى بعضهم أنّنا نعيش في عصر طغت فيه المادّة فما عُدنا نحتاج فيه إلى العواطف عامّة وإلى الحبّ بصفة  
> خاصّة في حين يرى البعض الآخر أنّ الإنسان اليوم، وإنْ غلبت عليه المادّة، فإنّها لم تتمكّن من قتل حاجته  
> إلى الحبّ. أيّ موقف تتبنّى من هذين الموقفين ؟ ناقش الموقف المقابل باعتماد خطّة حجاجيّة تبوّب فيها  
> حججك من الأضعف إلى الأقوى وَفقا لوجهة الحوار الدّائر بينكم في القسم.  

**التّقويم**
> - قوّم مشاركتك في الحصّة.( وتيرة التدخّلات - وجاهة المواقف - احترام الرّأي المخالف)  
> - يُعتبر الخوض في أمر الحبّ مدعاة إلى شيء من الحرج عند البعض. هل ساهمت حصّة التّواصل الشّفويّ  
> في رفع هذا الحرج الذي يحسّ به بعض زملائك في القسم إزاء هذا الموضوع؟  
> - قوّم الحوار الذي دار بينكم مركّزا على الآتي من المؤشّرات:( حيويّة الحوار - تنوّع الآراء - سلامة الأداء  
> باللّغة العربيّة الفصيحة - احترام التوقيت)  
> - قوّم محتويات الحصّة واذكر ما حصّلت من فوائد.  

**I – ب – الصّداقة, سند : « تعريف الصّداقة في علم النّفس »** · **د. أسامة سعد أبو سريع** · « الصّداقة من منظور علم النّفس », ص ص 27–30, سلسلة كتب عالم المعرفة, العدد 179, الكويت, نوفمبر 1993 · **p.227–228**.

- **Première définition** (معجم *English and English*) : « الصّداقة علاقة بين شخصين أو أكثر تتّسم بالجاذبيّة المُتبادلة المصحوبة بمشاعر وجدانيّة تخلو عامّة من الرّغبة الجنسيّة ».
- **Deuxième définition** : « علاقة اجتماعيّة وثيقة ودائمة، تقوم على تماثل الاتّجاهات بصفة خاصّة », importante pour « توافق الفرد واستقرار الجماعة ».
- **Les trois caractéristiques de سيرز (Sears) et de ses collègues** :
  > 1- الاعتماديّة المُتبادلة، التي تبرز من خلال تأثير كلّ طرف في مشاعر الطّرف الآخر وسلوكه.  
  > 2- تشمل العلاقة الوثيقة أنماطا مُختلفة من الأنشطة والاهتمامات المُتبادلة حيث يميل الأصدقاء إلى  
  > مناقشة موضوعات مُختلفة، كما يشتركون في ضروب معيّنة من الأنشطة والاهتمامات مُقارنة  
  > بالعلاقات السّطحيّة التي تتركّز في أغلب الأحوال حول موضوع أو نشاط واحد.  
  > 3- قُدرة كلّ طرف من أطراف العلاقة على استثارة انفعالات قويّة في الطّرف الآخر وهي خاصيّة  
  > مترتّبة على الاعتماديّة المُتبادلة بين الأصدقاء، إذ تُعدُّ مصدر الكثير من المشاعر الإيجابيّة السّارة  
  > وأحيانا غير السّارة.  
- **التّقارب العمريّ**, d'après **فرنش (French)** : corrélation statistique entre les âges des amis, enfants et adolescents ; plus de **stabilité** et d'interaction entre enfants d'âge voisin. *Explication* : il leur est plus facile d'échanger des informations, de régler les différends, de créer des activités communes, d'explorer leurs ressemblances.
- **Définition finale de l'auteur**, limitée à l'amitié « بين أبناء الجنس الواحد » :
  > يأتي من الصّداقة مع أقران مُتباعدي العمر وفي ضوء ما سبق يُمكن أن نُعرّف الصّداقة بين أبناء  
  > الجنس الواحد ( أي صداقة الذّكور للذّكور والإناث للإناث) بأنّها علاقة اجتماعيّة وثيقة تقوم على  
  > مشاعر الحبّ والجاذبيّة المتبادلة بين شخصين أو أكثر وتميّزها عدّة خصائص من بينها: الدّوام النسبيّ  
  > والاستقرار، والتّقارب العمريّ في معظم الحالات بين الأصدقاء... ويتّسم التفاعل بين الأصدقاء  
  > بعدّة خصائص منها الفهم العميق المُتبادل والاستعداد للإفصاح عن الآراء والخبرات والمشاعر  
  > والأسرار الشخصيّة، مع وجود قدر من الاعتماد المتبادل يتّضح من تبادل التأثّر والتّأثير فيما بينهم.  
  > وينطوي التفاعل بين الأصدقاء على العديد من ضروب السّلوك الإيجابيّ، من قبيل المشاركة  
  > الوجدانيّة والتشجيع والتعاون وتقديم المساندة بكافّة مظاهرها مع تبادل الخبرات والمعارف وتقويم  
  > الآراء والمعتقدات وتأكيد صحّتها أو تصحيح الخاطئ منها بالإضافة إلى المشاركة في الميول  
  > والاهتمامات وشغل أوقات الفراغ.  

**الإعداد (p.228)**
> - استخلص من النصّ السّند مفهوم الصّداقة وأعدّ في ذلك جُذاذة تعتمدها أثناء حصّة التّواصل الشفويّ  
> تُوسّع فيها دائرة المفهوم .  
> - جمّع شهادات عن الصّداقة وصنّفها إلى شهادات تنظر إلى الصّداقة نظرة إيجابيّة وأخرى تتّخذ منها موقفا  
> سلبيّا. ثمّ حلّلها لتتّخذ منها حججا تدعم بها مواقفك فيما سيدور بينكم من نقاش في القسم.  
> - نجد في أمثالنا العربيّة والشعبيّة ما يُبرز تباين المواقف من الصّداقة. ابحث عن أمثال تُجسّد هذه المواقف  
> المُختلفة وادرس من خلالها منزلة الصّداقة من منظومة القيم السّائدة في المُجتمع.  

**التّواصل**
> - ميّز د. أسامة سعد بين صداقات الذّكور وصداقات الإناث. هل تُشاطره هذا الموقف ؟ وما حججك  
> في ذلك ؟  
> - الصّداقة حاجة نفسيّة واجتماعيّة رافقت الإنسان منذ الأزل. هل تغيّر مفهومها بتغيّر العصر وتطوّر  
> حاجات الإنسان ؟  
> - ركّز صاحب النصّ السّند على إيجابيّات الصّداقة. هل لك أن تُضيف إلى ما ذكر إيجابيّات أخرى ؟  
> - هل يُمكن أن تنقلب الصّداقة ظَاِهرَةً سَلْبِيَّةً ؟ كيف ذلك ؟  

**التّقويم**
> - تدبّر سرّ اختلاف مواقفكم إزاء الصّداقة. هل يكشف ذلك تحوّلا في مستوى القيم الاجتماعيّة السّائدة؟  
> - قوّم الحوار الذي دار بينكم مركّزا على الآتي من المؤشّرات:( حيويّة الحوار وعمقه - احترام آداب  
> الحوار - سلامة الأداء باللّغة العربيّة الفصيحة - احترام التوقيت ... )  
> - قوّم محتويات الحصّة واذكر ما حصّلت من فوائد.  

⚠️ La première question d'échange dit que l'auteur distingue amitiés masculines et féminines ; l'extrait imprimé ne le fait pas : il ne parle que de l'amitié entre personnes du **même** sexe (« صداقة الذّكور للذّكور والإناث للإناث »).

**II – التّعاون والتّنافس, سند : « العَاقِلُ لا يَعْدِلُ بالإخْوَانِ شَيْئًا »** · **عبد اللّه بن المقفّع** · « كليلة ودمنة », باب الحمامة المطوّقة, ص 166, مؤسّسات عبد الكريم بن عبد اللّه, تونس 1976 · **p.229**.

- **Cadre** : **دبشليم الملك** demande à **بيدبا الفيلسوف** comment naît et dure la fraternité des « إخوان الصّفاء ».
- **Thèse** :
  > قال الفيلسوف: إنّ العاقل لا يعدل بالإخوان شيئا، فالإخوان هم الأعوان على الخير كلّه  
  > والمؤاسون عندما ينوب من المكروه. ومن أمثال ذلك مثل الحمامة المطوّقة والجرذ والظّبي والغراب.  
- **Exemple (le مثل)**, étape par étape : (1) lieu très giboyeux, arbre touffu, nid du **غراب** ; (2) un chasseur laid et méchant arrive, filet à l'épaule ; le corbeau, effrayé, reste pour observer ; (3) le chasseur tend le filet, sème le grain, se cache ; (4) la **الحمامة المطوّقة**, « سيّدة الحمام », et ses compagnes ne voient pas le piège et sont prises ; (5) chacune se débat **pour elle seule** ; (6) المطوّقة organise l'effort commun :
  > مسْرورا. فجعلت كلّ حمامة تتلجلج في حبائلها وتلتمس الخلاص لنفسها. قالت المطوّقة لا  
  > تَخاذلن في المُعالجة ولا تكُنْ نفسُ إحداكُنَّ أهمّ إليها من نفس صاحباتها، ولكن نتعاون جميعُنا  
  > ونقلع الشّبكة فينجو بعضنا ببعض. فقلعْنَ الشّبكَةَ جميعهنّ بتعاونهنّ وعلَون بها في الجوّ.  
- **Leçon** : le salut est collectif : « فينجو بعضنا ببعض ». L'extrait s'arrête à l'envol ; le **جرذ** et le **ظبي** sont annoncés mais n'y paraissent pas. Aucun support ne traite le **تنافس**, présent seulement dans le titre.

**الإعداد (p.230)**
> - جمّع شهادات عن التّعاون وصنّفها إلى شهادات تنظر إلى التّعاون نظرة إيجابيّة وأخرى تتّخذ منه موقفا  
> سلبيّا. ثمّ حلّلها لتتّخذ منها حججا تدعم بها مواقفك فيما سيدور بينكم من نقاش في القسم.  
> - ابحث في واقعك اليومي عن مواقف تبرز مظاهر التعاون بين الشّباب وحاول أن تحلّل خلفيّة تلك  
> المواقف لتتّخذ منها حججا تدعم بها مواقفك أثناء إنجاز حصّة التواصل الشّفويّ.  

**التّواصل**
> - ما هي في نظرك شروط التعاون وأشكاله ؟  
> - قيل إنّ التعاون مظهر من مظاهر القوّة والسّلوك الحضاري وقيل في مقابل ذلك إنّ التعاون مدعاة للتواكل  
> والكسل والاستغلال. أيّ موقف تتبنّى من هذين الموقفين ؟ وما حججك في ذلك ؟  

**التّقويم**
> - قوّم استعدادك للحصّة توثيقا وتفكيرا وإعدادا للحجج الدّاعمة لمواقفك .  
> - قوّم الحوار الذي دار بينكم مركّزا على الآتي من المؤشّرات : (حيويّة الحوار وعمقه - احترام آداب الحوار  
> - سلامة الأداء باللّغة العربيّة الفصيحة - احترام التوقيت)  
> - قوّم محتويات الحصّة واذكر ما حصل لك منها من فوائد سلوكيّة ومنهجيّة وفكريّة.  

**III – العنف, سند 1 : « العنف حالة مزاجيّة »** · **عزّت حجازي** · « الشّباب العربيّ ومشكلاته », سلسلة كتب عالم المعرفة, العدد 06, ص ص 34–35 · **p.231**.

- **Thèse** : la violence des jeunes a une racine dans l'instabilité de l'humeur, « من الشّعور الغامر بالسّعادة والرّاحة إلى الإحساس بالانقباض ».
- **Causes** : les rêves éveillés d'un côté, « المخاوف والقلق والغيرة والحسد » de l'autre. Plus fort au **début** de la jeunesse qu'à la fin ; plus aigu chez les filles que chez les garçons, selon l'auteur, avec des motifs différents.
- **Motifs selon l'âge** : أزمة الهويّة والارتقاء النّفسيّ والاجتماعيّ (premières années) → مشكلات العلاقات الاجتماعيّة والعاطفيّة والتحصيل الدّراسي → هموم الاستقرار في عمل والزّواج.
- **Effets** : « حدّة في الطّبع تؤدّي إلى سُرعة الغضب، ورُبّما الثّورة على كلّ ما يُسبّب إحباطا » ; parfois la colère se tourne « نحو الذّات » ; aggravation quand le jeune ne maîtrise pas ses émotions.

**سند 2 : « المدرسة وظاهرة العنف »** · **عبد العزيز الهاني** · النّشرة التربويّة, العدد 11, جوان 1984 · **p.231–232**.

- **Champ lexical** : un chercheur a recensé **douze** termes, « تبدأ بالغضب وتنتهي بالعصيان ».
- **درجات العنف : ثلاثة** :

| النّوع | التّعريف (نصّ الكتاب) |
|---|---|
| **العنف اللّفظيّ** | « العنف الكلاميّ الموشّح بالسبّ والشّتم والثّلب وكلّ أنواع التهوّر » |
| **العنف الفعليّ أو الماديّ** | « الذي يُهلك الحرث والنّسل » |
| **العنف السّلوكي** | « ما يرفضه الحياء ويمجّه الذّوق السّليم ويستنكره العرف من التصرّفات والحركات والمواقف » |

- **Thèse** : l'école n'a pas fini son rôle ; c'est en elle qu'il faut « أن تُعدّل الرّؤية للأشياء ». La réponse (à citer) :
  > البنّاء وتنطلق روح البذل والتطوير والتّجديد... إنّ العنف لا يُعالَجُ بالعنف بل يستدعي تدريبا على الحوار  
  > والتفكير الموضوعيّ وتهيئة ناشئتنا بفضل برامج هادفة وسبل مأمونة إلى اكتساب ملكة النّقد الصّحيح  
  > البريء من اندفاع العاطفة وتأجّج الأهواء. وهل تقوم بهذه الوظيفة أو تقدر عليها غير المدرسة؟  

**الإعداد (p.232)**
> - استخلص من السّند مفهوم العنف وأشكاله وأعدّ في ذلك جُذاذة تعتمدها أثناء حصّة التّواصل الشفويّ  
> تُوسّع فيها دائرة المفهوم .  
> - جمّع شهادات عن العنف وادرسها لتُعدّ بذلك لتدخّلاتك في نقاشكم هذه الظّاهرة في القسم.  
> - حاول صحبة فريق تختاره من زملائك توفير شريط قصير يثير مشكلة العنف في واقعنا المعيش لتعرضوه  
> أمام بقيّة زملائكم سندا للنّقاش.  

**التّواصل**
> - ما هي أسباب ظاهرة العنف في العلاقات بين الشّباب ؟  
> - هل يُمكن أن نتغلّب على ظاهرة العنف ؟ ما هي الحلول التي تقترحها لذلك ؟  

**التّقويم**
> - قوّم سير الحصّة باعتماد الآتي من المعايير: (عدالة توزيع الكلمة، حسن التقيّد بالزّمن بالنّسبة إلى كلّ  
> متدخّل، احترام الحقّ في اختلاف الآراء..)  
> - قوّم الحوار الذي دار بينكم باعتماد الآتي من المعايير: (الحرص على سلامة اللّغة، استجابة الحوار لتباين  
> المواقف والآراء، تنوّع الحجج المعتمدة في الحوار...)  
> - قوّم المحتويات، واذكر أهمّ الفوائد المعرفيّة والمنهجيّة والسّلوكيّة التي حصّلتها من التواصل الشفويّ.  

### المسألة الثّانية — المرئيّ والمكتوب (p.233–241)

p.233, illustration : « القارئة » (**1776**), de **فراغونارد** (J. H. Fragonard).

**سند 1 : « عالم الصّورة »** · **شاكر عبد الحميد** · « عصر الصورة », ص ص 11–15 et 339, سلسلة عالم المعرفة, العدد 311, يناير 2005 · **p.234–235**. Auteur (p.236) : « باحث مصري متخصّص في دراسة الإبداع الفني و النقد الأدبيّ و التشكيليّ » ; œuvres citées : العملية الإبداعيَّة في فنّ التصوير (1987), الأدب والجنون (1993), الفكاهة والضحك؛ رؤية جديدة (2003).

- **Constat** : « نحن نعيش الآن في عالم تتخلّله الصور بشكل خاطف وسريع وتُهيمن عليه », à une échelle jamais vue.
- **Contre l'image** :
  - des penseurs craignent son « طغيان » : la télévision remplacerait les mots ; ceux-ci se limiteraient aux échanges de bureau et à des livres aux lecteurs peu nombreux ; la lecture reculerait, « لأنّ الرؤية البصريّة تتطلّب عمليّات معرفيّة أقلّ من القراءة » ;
  - des critiques la tiennent responsable de la hausse des crimes et du déclin de l'éducation.
- **Pour l'image** :
  - *éducation* : former de bons modèles comme de mauvais ; stimuler « الانتباه والإدراك والتذكّر والتصوّر والتخيّل » ;
  - *persuasion* : meilleure que les mots « في عمليّات الدعاية والحروب النفسيّة » ; elle ne vaut plus mille mots mais des millions. Exemples : les tours de New York (11 سبتمبر 2001), la chute de la statue de صدّام حسين, son arrestation, la prison de أبي غريب, محمد الدُرَّة, « الموناليزا » (دافنشي), « الجيرنيكا » (بيكاسو), « الصرخة » (مونش) ;
  - *mémoire* : **جيروم برونر** : on retient **10 %** de ce qu'on entend, **30 %** de ce qu'on lit, jusqu'à **80 %** de ce qu'on voit **ou fait** ; et « 90 % من مُدْخَلاتنا الحسيّة هي مدخلات بصريّة » ;
  - *activité* : traiter mots et images à l'ordinateur fait passer « من المشاهدة السلبيّة إلى الأداء الإيجابيّ » ; les barrières entre image et mot tombent ;
  - *réalité virtuelle* : exploration sûre d'une grotte sous-marine en Floride, jeux, histoire, aventure ;
  - *médecine* : « الطبّ المرئيّ » (rayons X, infrarouge et ultraviolet, endoscopie, opérations filmées) ; la pensée par images agirait sur certains muscles, la prévention et le soin.
- **Idée-pivot** (nuance) :
  > أيضا في التعلّم والتعليم، وأنّ العامل الحاسم هو الطريقة التي تُقدَّم الصور من خلالها، وكذلك طرائق  
  > التعرّض اليوميّة لهذه الصور وأساليب توظيفها بطرائق إيجابيّة أو سلبيّة.  

**الإعداد (p.236)**
> * أجْرِ تحقيقا تتّجه به إلى فئتي الشباب و الكهول لترصد مواقفهم من المكتوب (قراءة الكتب  
> والصحف) والمرئيّ (مشاهدة برامج التلفاز والأشرطة السينمائيّة) :  
> * حدّد محاور التحقيق و الأسئلة التي ستطرحها.  
> * اختر العيّنة التي ستحاورها واحرص على أن تكون متنوِّعة الانتماءات والمستوى الثقافيّ.  

**التّواصل**
> من محاور النقاش الممكنة :  
> * مدى هيمنة المرئيّ (صورة - وسائل إعلام مرئيّة - وسائل اتّصال حديثة ...) على واقع الإنسان اليوم.  
> * تخوّفات بعض المفكّرين من طغيان المرئيّ على المكتوب: أسباب هذه التخوّفات - مدى صدقها:  
> (يمكن استثمار النصّ والتحقيق المنجز)  
> * مجالات استخدام المرئيّ وإيجابيّاته.  
> * المقارنة بين فاعليّة الكلمة المكتوبة وفاعليّة الصورة المرئيّة (مع تقديم أمثلة وحجج لدعم كلّ فكرة)  

**التّقويم**
> - قوّم طريقة العمل التي اختارها زملاؤك لإنجاز التحقيق وعرضه (التعبير بوضوح ودقّة - تنوّع مصادر  
> البحث - حسن استثمار الموارد...)  
> - قوّم الحوار الذي دار بينكم (حسن الإصغاء- التخطيط والتنظيم- الموضوعيّة- قبول الرأي المخالف ...)  
> - ما الفوائد التي حصّلتها من الحوار؟  

**سند 2 : « بين الصّحافة المرئيّة والمكتوب »** · **شاكر عبد الحميد**, « عصر الصورة » (même numéro) ; dernier paragraphe de **جورج عطيّة**, « الكتاب في العالم الإسلاميّ », ص 211, عالم المعرفة, عدد 297, سنة 2005 [sic, p.238 ; la revue 311 est datée de janvier 2005] · **p.237–238**.

- **Thèse sur l'image** : « لقد حلّت ثقافة الصورة محلّ ثقافة الكلمة. » L'œil n'est plus innocent ; l'image d'aujourd'hui **précède** le réel qu'elle prétend montrer, celle d'hier le **suivait** : « لقد أصبح الواقع صورة شاحبة من الصورة ».
  - Exemples : les jeunes imitent acteurs, footballeurs et chanteurs ; les enfants, les héros de dessins animés et de jeux vidéo ; l'image médiatique fait et défait les politiques.
  - *Manipulation* : les chaînes composent une « باقة البصريّة المفعمة » d'émotions, souvent « صورا زائفة أو شبه حقيقيّة » : contrôle, angles choisis, à l'heure des slogans « الإعلام الحرّ » et « ديمقراطيّة المشاهدة ».
  - *Perte*, l'opposition à retenir :
  > • لقد وصلنا إلى عصر أصبح الاحتمال فيه موجّها نحو السطح و ليس العمق، نحو المظهر وليس  
  > الجوهر، نحو الصورة و ليس المعنى، نحو العابر وليس المقيم، لقد فقدنا في عصر الاستهلاك هذا  
- **Défense de l'écrit** :
  - « إنّ عمليّة القراءة في جوهرها خبرة كليّة » : on voit la page, on la touche, on la sent, on l'emporte ;
  - la lecture ne recule pas comme prévu : ventes en ligne par millions (أمازون), romans de ماركيز, بولو كويلهو, امبرتو إيكو.
- **Conciliation** :
  > • يقول ليوناردو دافنشي في كتابه عن ''نظريّة التصوير'': «يتفوّق الشعر على التصوير في مجال  
  > الإيحاء بالكلمات، بينما يتفوّق التصوير عليه في محاكاة الأحداث والوقائع».  
  > • يقول بيكاسو: «الفنّ واحد، فأنت يمكنك أن تكتب الصورة بالكلمة كما يمكنك أن تصوّر  
  > إحساساتك في قصيدة بالكلمات».  
- **جورج عطيّة** :
  > • ليس الكتاب مجرّد وسيلة للاتّصال، ولكنّه بالدرجة الأولى التعبير البليغ عن الثقافة والانعكاس  
  > الصادق لها - ويتأثّر دور الكتاب ومكانته في أيّ مجتمع بطبيعة هذا المجتمع وظروفه التاريخيّة  
  > وأوضاعه النفسيّة.  

**الإعداد (p.238)**
> - صنّف الأفكار و الحجج الواردة في السند وفق معيار تحدّده (من قبيل: ما يتّصل بالصحافة المرئيّة ما يتّصل  
> بالمكتوب / الإيجابيّات - السلبيّات)  
> - يمكن التوزّع إلى ثلاثة فرق: [فريق المنتصرين للمرئيّ/فريق المنتصرين للمكتوب/فريق التحكيم  
> (المتردّدون).]  

**التّواصل**
> - قيمة المكتوب و صلته بالثقافة.  
> - علاقة القارئ بالمكتوب في عصر الصورة.  
> - هل يمكن أن تكون الصورة بديلا للكلمة؟  

**التّقويم**
> - قوّم الطريقة المعتمدة في التواصل (سلامة اللّغة/ حسن التصرّف مع الآخر /حسن الإصغاء ...)  
> - قوّم محتوى الحوار (قيمة الأفكار و الحجج.)  
> - قوّم مشاركتك في الحوار (نوع المشاركة- الطريقة - خطّتك ومدى تحقيقها لمقاصدك- ما وُجّه إليك  
> من نقد .. )  

**سند 3 : « الحديث عن حرب بين المرئيّ والمكتوب أمر تجاوزته الأحداث »** · entretien d'**إليزابت شيملا** avec **امبرتو إيكو**, traduit du français par **وليد سليمان** · الحياة الثقافيّة, العدد 90, السنة 22, ديسمبر 1997 · **p.239–240**. Auteur (p.241) : Umberto Eco, « ناقد و روائيّ إيطاليّ ولد سنة 1932 », travaux sur « العلاقة بين الإبداع الفنّي ووسائل الاتصال الجماهيريّ » ; حدود التأويل, إنتاج العلامات, roman اسم الوردة.

- **Q1. L'écrit a-t-il perdu la guerre ?** « أبدا! » : il triomphe « بشكل مطلق، لأوّل مرّة في التاريخ بفضل الحاسوب », car l'écran d'ordinateur porte des mots. « إنّ الحاسوب يمثّل حضارة الأبجديّة », alors que de la pyramide à l'église baroque les civilisations furent d'image. Les vraies questions : l'ordinateur stimule-t-il le livre ? la vitesse change-t-elle l'assimilation ? l'excès d'écrit rend-il malade ?
- **Q2. Pourquoi image et écrit croissent-ils ensemble ?** Explication technique, puis deux besoins contraires : (1) la **répétition**, « الحاجة الطفوليّة إن لم نقل المرضيّة للتكرار » (lire au journal ce qu'on a vu à la télévision rassure) ; (2) l'**approfondissement**, car « السمعيّ– البصريّ يخلّف إحساسا بعدم الاكتفاء ». Thèse centrale :
  > يوجد اليوم هذا العدد الهائل من الجرائد والكتب، و هذه الجموع الغفيرة في المكتبات و هنا أكرّر أنّ  
  > الحديث عن حرب بين المرئيّ والمكتوب يبدو لي أمرا قد تجاوزته الأحداث كلِّيا. بل يجب، على  
  > العكس، تحليل التكامل القائم بين الاثنين وهو قويّ ومتواصل.  
- **Q3. Cette complémentarité est-elle bonne ?** Il refuse « الموقف المانويّ » (l'écrit = le bien, l'image = le mal) : « الصورة تقول لنا أشياء لا تستطيع الكلمات قولها » ; l'édition diffuse elle-même des images ; le « النصّ الأعلى » (Hyper-texte) permet d'ouvrir à la fois les chapitres 1, 3 et 17.
- **Q4. Que faire de cette masse ?** Le danger de l'abondance :
  > • أمبرتو إيكو: في الواقع، نحن نواجه خطر الكثرة وانتصار المكتوب يساهم في ذلك. إنّها مأساة.  
  > فالإفراط في المعلومات يعادل الضجيج. و قد فهمت السلطة السياسيّة في بلداننا ذلك جيدا. فلم تعد  
  > الرقابة تمارس عبر الاحتجاز أو الإقصاء و إنّما عبر الإفراط، اذ يكفي اليوم لتدمير خبر إرسال خبر خلفه  
  > تماما. و أحسن مثال على ذلك هو ما حدث خلال حرب الخليج. و لكن يمكننا أن نسوق أمثلة  
  - Exemples : la guerre du Golfe ; une bibliographie de vingt titres est utile, une de **10000** titres ne l'est pas ; photocopier ou copier un livre dispense de l'ouvrir, « وبنفس الطّريقة يقتل النسخ الالكترونيّ القراءة، وبالتالي المعرفة ».
  - Conclusion : le problème est de **filtrer** cette information, vite, faute du temps de réflexion d'autrefois.

**الإعداد (p.241)**
> - أَعِدَّ مع رفقائك مشهدا مسرحيًّا تتحاور فيه الشخصيّتان المذكورتان في السند مع الحرص على الحفاظ  
> على أهمّ الأفكار (احرص على تلخيص المخاطبات و التّفكير في طريقة للإخراج تساعد على شدّ الانتباه)  

**التّواصل**
> - إِبْدَاءُ الرّأي في المشهد المسرحيّ و مدى وفائه لروح النَصّ.  
> - انتصار المكتوب على المرئيّ ومدى صحّة هذا الحكم (ذكر حجج من الواقع)  
> - التكامل بين المكتوب و الصورة: تجلّياته و قيمته.  
> - انعكاسات الإفراط في استهلاك المكتوب و المرئيّ.  

**التّقويم**
> - قوّم لغة التواصل (سلامتها - استعمال السجلاّت اللغويّة المناسبة - مراعاة خصائص الخطاب الشفويّ)  
> - قوّم طرائق التواصل (تنظيم الأفكار - دعمها - حسن الإصغاء- احترام الآخر)  
> - اذكر أهمّ فائدة حصّلتها من الحوار.  

### Méthode de l'échange oral, telle que les consignes la donnent

- **Le déroulé** (constant dans les sept séances) :

| الطّور | ما يطلبه الكتاب | ص |
|---|---|---|
| **الإعداد** | extraire un مفهوم et en faire une **جُذاذة** (الصّداقة, العنف) ; réunir des **شهادات** et les classer (نظرة إيجابيّة / موقف سلبيّ) pour en tirer des حجج ; chercher أمثال ; mener un **تحقيق** (محاور, أسئلة, عيّنة متنوّعة) ; apporter un court film ; classer idées et arguments « وفق معيار » ; monter une scène | 226, 228, 230, 232, 236, 238, 241 |
| **التّواصل** | comparer des positions ; choisir et **défendre** la sienne ; **discuter la position adverse** ; proposer des solutions ; donner exemples et حجج du réel | idem |
| **التّقويم** | sa propre participation ; le حوار ; les contenus et le profit retiré | idem |

- **Stratégie d'argumentation explicitement demandée** (p.226) : « ناقش الموقف المقابل باعتماد خطّة حجاجيّة تبوّب فيها حججك **من الأضعف إلى الأقوى** وَفقا لوجهة الحوار ».
- **Organisation en trois équipes** (p.238) : فريق المنتصرين للمرئيّ / فريق المنتصرين للمكتوب / فريق التحكيم (المتردّدون).
- **آداب الحوار ومؤشّرات التّقويم**, tous ceux que le manuel nomme :

| المجال | المؤشّرات (نصّ الكتاب) | ص |
|---|---|---|
| **احترام الآخر** | احترام الرّأي المخالف · احترام آداب الحوار · احترام الحقّ في اختلاف الآراء · قبول الرأي المخالف · حسن الإصغاء · حسن التصرّف مع الآخر · احترام الآخر | 226, 228, 230, 232, 236, 238, 241 |
| **التّنظيم** | احترام التوقيت · عدالة توزيع الكلمة · حسن التقيّد بالزّمن بالنّسبة إلى كلّ متدخّل · التخطيط والتنظيم · وتيرة التدخّلات | 226, 228, 230, 232, 236 |
| **الحجاج** | وجاهة المواقف · تنوّع الآراء · تنوّع الحجج المعتمدة في الحوار · استجابة الحوار لتباين المواقف والآراء · الموضوعيّة · قيمة الأفكار و الحجج · تنظيم الأفكار – دعمها | 226, 232, 236, 238, 241 |
| **اللّغة والأداء** | سلامة الأداء باللّغة العربيّة الفصيحة · الحرص على سلامة اللّغة · التعبير بوضوح ودقّة · استعمال السجلاّت اللغويّة المناسبة · مراعاة خصائص الخطاب الشفويّ | 226, 228, 230, 232, 236, 241 |
| **الحيويّة** | حيويّة الحوار وعمقه | 226, 228, 230 |

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **أطوار حصّة التواصل** : الإعداد، التّواصل، التّقويم (toutes les séances).
  2. **الخطّة الحجاجيّة** : prendre position, classer du plus faible au plus fort, répondre à l'avis contraire (p.226, 230, 238).
  3. **آداب الحوار ومعايير تقويمه** (p.226, 228, 230, 232, 236, 238, 241).
  4. **الحبّ بين المواقف** : ابن حزم et قباني (p.225–226).
  5. **الصّداقة والتّعاون** : définitions, traits, الحمامة المطوّقة (p.227–230).
  6. **العنف** : causes, trois types, réponse par le dialogue (p.231–232).
  7. **سلطة الصّورة** : effets, bienfaits, dangers (p.234–237).
  8. **المكتوب والمرئيّ : من الصّراع إلى التّكامل** (p.237–241).
- **Concepts / notions** : ماهيّة الحبّ · اتّصال النفوس · ضروب المحبّة · الاعتماديّة المتبادلة · التقارب العمريّ · الإفصاح · التعاون / التواكل / التنافس · الحالة المزاجيّة · أزمة الهويّة · العنف اللفظيّ / الماديّ / السلوكيّ · ثقافة الصورة / ثقافة الكلمة · الواقع الافتراضيّ · المحاكاة · الموقف المانويّ · النصّ الأعلى · الإفراط في المعلومات · التكامل.
- **Vocabulaire officiel** : المسألة الحضاريّة، السّند ؛ الإعداد، التّواصل، التّقويم ؛ جُذاذة، شهادة، تحقيق، عيّنة، محاور، سؤال ؛ موقف، حجّة، خطّة حجاجيّة، تبنّى موقفا، ناقش الموقف المقابل ؛ مؤشّر، معيار، وجاهة، وتيرة التدخّلات، حسن الإصغاء، سجلّ لغويّ، الخطاب الشفويّ.
- **Textes & exemples types** : raisonnement par l'absurde, ابن حزم (« ولو كان علّة الحُبّ... لوَجَبَ... ») ; définition à trois critères, Sears ; argument par le récit, الحمامة المطوّقة ; typologie, les trois violences ; argument chiffré, برونر (10 / 30 / 80 %) ; réfutation d'une fausse opposition, إيكو ; exemple qui tranche, vingt titres contre 10000.
- **Bornes de scope** :
  - ✅ **INCLUS** : les neuf سندات (thèse, arguments, exemples) ; toutes les consignes ; les indicateurs d'évaluation et la règle « من الأضعف إلى الأقوى ».
  - ⛔ **EXCLU** :
    - toute « bonne réponse » d'opinion sur l'amour, l'amitié ou l'image : ce sont des positions à défendre, le manuel ne tranche pas ;
    - toute règle d'oral **non écrite** dans le manuel (contact visuel, gestes, débit...) présentée comme officielle ;
    - la suite de l'histoire de la الحمامة المطوّقة (جرذ, ظبي) ; un traitement du تنافس ;
    - une production orale évaluée automatiquement : seuls la méthode, les arguments et les textes sont exerçables ;
    - l'affirmation sur les filles et les garçons (p.231) et les pourcentages (p.235), jamais donnés comme vérités : toujours « selon l'auteur » ;
    - l'énoncé de p.228 sur « صداقات الذّكور وصداقات الإناث » (non étayé par l'extrait).

## C9 Chapitre 9 — ورقات لغويّة (1) : الدّلالات الزّمانيّة — التّركيب التّلازميّ (`09-waraqat-lughawiya-1`, tome 1, p.242–252, transcrit à profondeur de génération)

Section de langue qui ferme le tome 1 : **11 pages imprimées**, garde p.242 (« ورقات لغويّة / الدّلالات الزّمانيّة / التّركيب التّلازميّ »), puis deux leçons : **I – التعبير عن الزّمان في الجملة العربيّة** (p.243–248, quatre points) et **II – التّركيب التّلازميّ في الجملة العربيّة : الشّرط** (p.249–252). Chaque point suit trois rubriques fixes : **تذكّر واعرف** (règle et exemples), **لاحظ واستنتج** (observation), **حلّل وطبّق** (exercices). Toutes les pages ont été contrôlées à l'image ; règles, tableaux et exemples sont donnés **en entier**. Le manuel n'imprime **aucun corrigé**.

- **Plan** :

| الدّرس | النّقطة | ص |
|---|---|---|
| I – التعبير عن الزّمان | 1- المظهر: الانقضاء وعدم الانقضاء | 243 |
| | 2- صيغة الفعل وزمانه | 244–245 |
| | 3- الحروف المحدّدة للزمان | 246–247 |
| | 4- مفهوما الوجوب والإمكان | 248 |
| II – التّركيب التّلازميّ | الشّرط | 249–252 |

- **Montage (fidèle au manuel)** :

### I – التعبير عن الزّمان في الجملة العربيّة

#### 1- المظهر : الانقضاء وعدم الانقضاء (p.243)

**تذكّر واعرف**
> - ''سَكَرَ زُبَيْدَةُ ليلةً، فَكَسَا صَدِيقًا لَهُ قَمِيصًا'' (الجاحظ - البخلاء)... ''سَكَرَ''، ''كَسَا''، فعلان يدلاّن  
> بنفسهما مباشرة على أمرين : حدث ندركه بالعقل وهو [حدث السُّكر، وحدث الكِساء]  
> والانقضاء دون تحديد زمانه. فصيغة الماضي تعلمنا أنّ الفعل منقضٍ .  
> - ''وفِي الحيِّ أَحْوَى يَنْفُضُ المَرْدَ شَادِنٌ'' (طرفة بن العبد- المعلّقة)؛ ''لَيْسَ مَنْ يَكْتُبُ بِالْحِبْرِ كَمَنْ يَكْتُبُ بِدَمِ  
> القَلْبِ'' (جبران - العواصف) الفعلان ''يَنْفُضُ''، ''يَكْتُبُ'' يدلاّن بنفسهما مباشرة على أمرين : حدث  
> ندركه بالعقل وهو [حدث نفْض المرْد، وحدث الكتابة]؛ وعدم الانقضاء دون تحديد زمانه.  
> فصيغة المضارع المرفوع تعلمنا أنّ الفعل غيرمنقض.  
> - ''دَعِ الأطْلاَلَ تسْفِيهَا الجَنُوبُ... وخَلِّ لِرَاكِبِ الوَجْنَاءِ أرْضًا'' (أبونواس)؛ الفعلان: ''دَعْ '' و ''خَلِّ ''  
> يدلاّن على أمرين: [طلب ترك الأطلال للرّياح، أو طلب ترك تلك الأرض لراكب النّاقة..] وزمان  
> تحصل فيه تلك الاستجابة . وهو في الأمثلة السّابقة حدث يُطْلَبُ تحقّقه في المستقبل، لأنّ الشّيء  
> الذي يطلبه إنسان من آخر لا يحصل ولا يقع إلاّ في المستقبل بالنّسبة إلى المتكلّم...  
> - تدلّ كلّ تلك الأفعال على أمرين معا: حدث، ومظهره (الانقضاء، أو عدم الانقضاء).  

« سَكَرَ » est imprimé ainsi (deux fois) [sic] ; la نادرة 3 (p.187) imprime de même « سكَر » : ne pas bâtir d'item sur cette voyelle.

**لاحظ واستنتج**
> ''إنَّ مَثَلَنا مَثَلُ رُبّاَنِ سَفِينَةٍ تَمْخُرُ عُبَابَ مَضِيقٍ ثَائِرٍ تَهُبُّ عَلَيْهِ رِيحٌ زَعْزَعٌ عَاصِفَةٌ، فَيَفُورُ زُخَارُهُ ويَصْطَخِبُ  
> رُكَامُهُ، فتَعْلُو السَّفِينَةُ، وتَسْفُلُ وتمِيلُ ذَاتَ اليَمِينِ وذَاتَ الشِّمَالِ مُضْطَرَبَةَ البُنْيَانِ مُزَلْزَلَةَ الأَرْكَانِ[...]نَحْنَ  
> نَجْتَازُ الآنَ مَضِيقَ المَوْتِ تكْتَنِفُنا الآلامُ من كُلِّ جانِبٍ. فلْنَأْخُذْ مِنَ الآلامِ ذَخيرَةً لِتَأَمُّلاتِنا. ''  
> نجيب محفوظ- خان الخليليّ ص83  
> في نصّ محفوظ مجموعة من الأفعال استخرجها، وبيّن مظهرها الزّماني (الانقضاء- عدم الانقضاء)  

« مُضْطَرَبَةَ » et « نَحْنَ » : vocalisation imprimée [sic].

**حلّل وطبّق**
> - ادرس بالعودة إلى نصّ محفوظ أثر المظهر الزّماني في الدّلالة ؟  
> - اجعل الأفعال(صيغ الماضي، والمضارع المرفوع، والأمر) الواردة في نصّ '' يا خاطب القهوة الصّهباء''  
> لأبي نواس في جدول وفق المنوال التالي:  

Tableau modèle, vide dans le manuel :

| الفعل | مظهره : الانقضاء | مظهره : عدم الانقضاء |
|---|---|---|
| … | … | … |

- **Synthèse de la règle (p.243)** :

| الصّيغة | الأمر الأوّل | الأمر الثّاني | أمثلة الكتاب |
|---|---|---|---|
| الماضي | حدث | **الانقضاء**, sans fixer le temps | سَكَرَ، كَسَا |
| المضارع المرفوع | حدث | **عدم الانقضاء**, sans fixer le temps | يَنْفُضُ، يَكْتُبُ |
| الأمر | طلب | **زمان** où la réponse se réalise : المستقبل | دَعْ، خَلِّ |

#### 2- صيغة الفعل وزمانه (p.244–245)

**تذكّر واعرف**
> * تدلّ صيغة الماضي على أنّ الحدث انقضى:  
> - في الزّمان الماضي: في أعْمَاقِ هذا الوادي عَاشَ آباؤُنا وأجْدادُنا (جبران- العواصف)  
> - في الزّمان الحاضر: عُدْتُ الآنَ إلى قَرْيَتي الفَاتِنَةِ بَعْدَ غَيْبَةٍ طَوِيلَةٍ.  
> - في الزّمان المستقبل: إنْ اسْتَيْقَظُوا مِنْ سُباتِهم عَاشُوا في سَعَادَةٍ  
> * تدلّ صيغة المضارع المرفوع على أنّ الحدث غير منقض:  
> - في الزّمان الماضي: ''ثُمّ راحَ كمال خَلِيل يُحَدِّثُ عَنْ لَيالِي رَمَضَانَ مُنْذُ أقَلّ مِنْ رُبْعِ قَرْنٍ''.(محفوظ-  
> خان الخليليّ). والقرينة المساعدة على ضبط الزّمان لفظيّة (منذ أقلّ من ربع قرن).  
> - في الزّمان الحاضر: والأهْرَامُ جَالِسَةٌ على الرِّمالِ تُحَدّثُ الآنَ الأجْيالَ عنْ خُلُودِنا وفَنائِكُم.(جبران-  
> العواصف ''بتصرّف'' ) . والقرينة المساعدة على ضبط الزّمان لفظيّة (الآن).  
> - في الزّمان المستقبل: تَحْصِدُ يَا صَدِيقِي غَدًا مَا زَرَعْتَ. والقرينة المساعدة على ضبط الزّمان لفظيّة (غدا)  
> * تدلّ صيغة الأمر، وصيغتا الماضي والمضارع في سياق الدّعاء على أنّ الحدث يُطلبُ انقضاؤه:  
> - في الزّمان المستقبل: احْذَرِ الغَبْنَ فإنّ المَغْبُونَ لا مَحْمُودٌ ولا مَأْجُورٌ (الجاحظ- البخلاء). أدامَ اللهُ  
> عليْكَ نِعْمَتَه. يُذْهِبُ عَنْكَ اللّهُ الغمَّ والحَزَنَ. والقرائن المساعدة على ضبط الزمان سياقيّة  

- **Les mêmes exemples en grille** :

| الصّيغة ودلالتها | الماضي | الحاضر | المستقبل |
|---|---|---|---|
| **الماضي** : « الحدث انقضى » | في أعْمَاقِ هذا الوادي **عَاشَ** آباؤُنا وأجْدادُنا | **عُدْتُ** الآنَ إلى قَرْيَتي الفَاتِنَةِ بَعْدَ غَيْبَةٍ طَوِيلَةٍ | إنْ **اسْتَيْقَظُوا** مِنْ سُباتِهم **عَاشُوا** في سَعَادَةٍ |
| **المضارع المرفوع** : « الحدث غير منقض » | راحَ كمال خَلِيل **يُحَدِّثُ** عَنْ لَيالِي رَمَضَانَ مُنْذُ أقَلّ مِنْ رُبْعِ قَرْنٍ (قرينة لفظيّة) | والأهْرَامُ جَالِسَةٌ على الرِّمالِ **تُحَدّثُ** الآنَ الأجْيالَ (قرينة لفظيّة : الآن) | **تَحْصِدُ** يَا صَدِيقِي غَدًا مَا زَرَعْتَ (قرينة لفظيّة : غدا) |
| **الأمر، والماضي والمضارع في الدّعاء** : « الحدث يُطلبُ انقضاؤه » | — | — | **احْذَرِ** الغَبْنَ... ؛ **أدامَ** اللهُ عليْكَ نِعْمَتَه ؛ **يُذْهِبُ** عَنْكَ اللّهُ الغمَّ والحَزَنَ (قرائن سياقيّة) |

**لاحظ واستنتج**
> * صيغة الماضي:  
> غَادَرَ: صيغة الماضي وحدها لا تحدّد الزّمان، ولا تعلمنا إلاّ كوْن الفعل منقضيا.  
> - مُنْذُ يَوْمَيْنِ، غادَرَ الفَلاّحُ بيْتَهُ: ''غادر'' فعل في صيغة الماضي التي تدلّ في سياق الجملة على أنّ الحدث  
> انقضى في الزّمان الماضي (مُنْذُ يَوْمَيْنِ: قرينة لفظيّة عيّنت الزّمان).  
> - يعيّن السّياق ( الذي تحدّده الألفاظ في الجملة، وظروف التلفّظ أي المقام أو الحال التي يكون فيها المتكلّم  
> والمخاطب..) الزّمان.  
> * صيغة المضارع المرفوع:  
> يُسافرُ أخي غدا في طلب العلم : ''يسافر'' فعل في صيغة المضارع التي تدلّ في سياق الجملة على أنّ الحدث  
> غير منقض في الزّمان المستقبل.  
> - صيغة المضارع وحدها لا تحدّد الزّمان، ولا تعلمنا إلاّ كوْن الفعل غير منقض.  
> - عيّن السّياق ( الذي حدّده لفظ ''غدا '') زمان المستقبل(السفر حدث سينجز غدا).  
> * صيغة الأمر:  
> ''اشْتَرِ لي بهذا أو أَعْطِني بِه رُطَبا'' (الجاحظ - البخلاء) : ''اشْتَرِ- أَعْطِني'' فعلان في صيغة الأمْر يدُلاّن في الجملة  
> على أنّ الحدث يُطلب انقضاؤُه في الزّمان المستقبل؛ والقرينة الدّالّة على الزّمان سياقيّة لأنّ فعلي (الشراء  
> والعطاء) لا يتحقّقان سوى في المستقبل.  
> الأمر يدلّ وحده على الزّمان، لأنّ الاستجابة للطّلب تكون في المستقبل القريب أو البعيد.  
> * صيغتا الماضي والمضارع:  
> لا تدلاّن في سياق الحكمة أو القاعدة العلميّة على زمان معيّن:  
> تَدُورُ الأرْضُ حَوْلَ نَفْسِها: وردت الجملة في سياق قاعدة علميّة عبّر المتكلّم فيها عن حقيقة فلكيّة: وهي  
> دوران الأرض حول نفسها، وورد الفعل في صيغة المضارع المرفوع فدلّ على أنّ حدث الدّوران غير  
> منقض في كلّ الأزمنة(الماضي والحاضر والمستقبل).  

**حلّل وطبّق**
> * اذكر زمان الأفعال المسطّرة في النّص التالي، وبيّن العناصر السّياقيّة التي حدّدته :  
> أَقْبَلَ عليهم شيخٌ فقال : هل شَعُرْتُمْ بموْتِ مرْيَم الصّنَاعِ ؟ فإنّها كانتْ من ذوي الاقتصادِ، وصاحبةَ إصْلاحٍ  
> [...] زَوَّجَتْ ابْنَتَها ، وهي بنْتُ اثنتي عشْرَةَ سنةً، فحَلّتْها الذّهَبَ والفضّةَ[...]، فقال لها زوجُها: أنّى لك  
> هذا يا مريمُ؟ قالت هو مِنْ عندِ اللّه. قال: دَعِي عنْك الجمْلةَ وهاتي التفسيرَ [...] وكيف دارَ الأمرُ، فقد  
> أسْقطْتِ عنّي مُؤْنَةً وكَفَيْتِني هذه النّائبةَ. قالت: اعْلَمْ أنّي منذ يومِ ولدتُها إلى أن زوّجتُها كنت أرفع من دقيقِ  
> كُلِّ عجْنَةٍ حفْنَةً، وكنّا- كما قد عَلِمْتَ -نَخْبِزُ في كُلِّ يَوْمٍ مرّةً، فإذا اجتمعَ من ذلك مَكُّوكٌ بِعْتُه. قال  
> زوجها: ثبّتَ اللّهُ رَأْيَكِ وأرشدك، ولقد أسعد اللّهُ من كنتِ له سَكنا، وبارَكَ لمن جُعِلْتِ له إلفًا[...] وإنّي  
> لأرجو أن يخرُجَ وَلَدُكِ على عرْقِكِ الصّالحِ، وعلى مذهبك المحمودِ. وما فرحي بهذا منك بأشدَّ من فرحي  
> بما يثبِّتُ اللّهُ بكِ في عَقَبي من هذه الطّريقة المَرْضيّة.  
> فنهض القومُ بأجمعهم إلى جنازتها، وصلُّوا عليها. ثمّ انكفؤوا إلى زوجها فعزّوْه على مصيبتِه. وشاركوه حزنَه.  
> الجاحظ- البخلاء ص30  

Verbes **soulignés** dans ce texte (p.245, relevé à l'image) : **زَوَّجَتْ · هاتي · دارَ · أرفع · أسعد · بارَكَ · يخرُجَ**. « شَعُرْتُمْ » : vocalisation imprimée [sic].

> * عيّن سياقات الجمل التالية (حكمة- دعاء- قاعدة علميّة...) ودلالة الفعل فيها على الزمان:  
> - تَشُدُّ الجاذبيَّةُ الأرضيَّةُ الأجْسَامَ إلى الأرْضِ.  
> - لا يضُرُّ الشاةَ سَلْخُها بَعْدَ ذبْحِها.  
> - فاقتْ قُدرةُ الجهازِ العَصبيِّ عندَ الإنسانِ كُلَّ التوقّعات.  
> - ما كلُّ ما يتمنّى المرءُ يُدْرِكُهُ — تجري الرّياحُ بما لا تشتهي السُّفُنُ  
> - أيْ بُنَيَّ - أدامَ اللّهُ عليك نُورَ العِلْمِ- لا تُفَرِّطْ في لحظة تقرّبُك من أصحابِ العقولِ، وافتَحْ قلبَكَ  
> على مجاهلِ الأمورِ: فإنّهُ ما يزال المرءُ متعلّما، فإنْ ظَنَ أنّهُ عَلِمَ فقَدْ جَهِلَ. (عليّ بن أبي طالب)  

#### 3- الحروف المحدّدة للزمان (p.246–247)

**تذكّر واعرف**
> - تدلّ الأفعال في سياقها من الجملة أو النّصّ على الزّمان.  
> - تدلّ الحروف المقترنة بالفعل على الزّمان، فهي حروف يعبّر بها المتكلّم عن وقوع الحدث أو عدم وقوعه  
> في الزّمان الماضي أو الحاضر أو المستقبل.  

Le grand tableau du manuel court sur deux pages (cinq colonnes p.246, trois reprises p.247). Il est donné ici colonne par colonne, chaque cellule en entier.

**(أ) دلالة حروف الطّلب على زمان الفعل**

| المثال | التّحليل (نصّ الكتاب) | ص |
|---|---|---|
| لوْ صفَحْتَ على المُذْنِب | لو: موصول حرفيّ، يُنجِزُ به المتكلّم عمل **الالتماس**، ويدلّ على أنّ الفعل الواقع بعده(صفَح) يلتمس المتكلّم انقضاءه في الزّمان **المستقبل**. | 246 |
| هلاّ سألتِ الخيلَ يا ابنة مالك | هلاّ: حرف يُنجِزُ به المتكلّم عمل **التّحضيض**، ويدلّ على أنّ الفعل الواقع بعده(سأل) يحثّ المتكلّم على انقضائه في الزّمان **المستقبل**. | 246 |
| لِتَبْدأْ بِإصْلاحِ نَفْسِكَ | لام الأمر حرْفُ طلبٍ عبَّرَ به المتكلِّمُ عن **طلب القيام بفعل** (إصلاح النّفس) في الزمان **المسْتَقْبَلِ**. | 247 |
| لا تبْكِ ليْلى ولا تَطْرِبْ إلى هنْدٍ | لا وهو حرف **نهي** عبّر به المتكلّم عن ترْك القيام بفعل(النّهي عن فعل البكاء والطرب..) في الزّمان **المستقبل**. | 247 |

**(ب) دلالة ''السّين'' و''السّوف'' و''قد'' على زمان الفعل**

| المثال | التّحليل (نصّ الكتاب) | ص |
|---|---|---|
| سَأَعِيشُ رَغْمَ الدّاءِ والأعْدَاءِ كالنّسْرِ فوْقَ القِمّة الشّماء (الشّابي-أغاني الحياة) | السّين: هو حرف **تنفيس**، عبّر به الشّاعرعن يقينه من وقوع فعل (العيْش العظيم ...) في **المستقبل القريب**. | 246 |
| سوْف أزُورُك | سوْف: هو حرف **تسويف**، عبّر به المتكلّم عن يقينه من وقوع فعل (الزيارة) في **المستقبل البعيد**. | 246 |
| قدْ سمّمْتُمْ سقراط وقَتَلْتُمْ غَالِيلُو (جبران- العواصف) | قد حرف **تحقيق** عبّر به المتكلّم عن يقينه من وقوع فعل(االتّسميم [sic]) في الزّمان **الماضي**. | 247 |
| قد تهُبُّ العَواصِفُ ثُمّ تَهْدأُ كأنّها لمْ تَهُبَّ (نُعيْمة- الغربال) | قَدْ حرف عبّر به المتكلّم عن **احتمال** وقوع فعل(الهبوب) في **المستقبل**. | 247 |

**(ج) دلالة حروف النّفي على زمان الفعل**

| المثال | التّحليل (نصّ الكتاب) | ص |
|---|---|---|
| بجماليون: ''معذرةً جلاتيا..لمْ يَخْطُرْ على بالي الانْتِقَاصُ مِنْ تَقْدِيري لَكِ'' | لمْ حرف نفي **يجزم** الفعل المضارع (جازم لفعل واحد)، وعبّر به المتكلّم عن يقينه من عدم وقوع الفعل في الزّمان **الماضي**. | 246 |
| غَرُبَتِ الشَّمْسُ ولمّا يعُدْ أخي إلى المنْزلِ | لمّا حرف نفي **يجزم** الفعل المضارع، وعبّر به المتكلّم عن يقينه من عدم وقوع فعل (عودة أخيه) في الزّمان **الماضي إلى حدّ** زمان غروب الشّمس. | 246 |
| لَنْ يُكَلِّفَ نفسَه عناءَ البحث | لن حرف نفْي **ينصب** الفعل المضارع، وقد عبّر به المتكلّم عن يقينه من عدم وقوع فعل(تكليف النّفس..) في الزّمان **المستقبل**. | 247 |
| ''الزيتونُ لا يموتُ'' | لا حرف نفْي وقد عبّر به المتكلّم عن يقينه من عدم وقوع فعل(الموت..) في الزّمان **المستقبل انطلاقا من الحال** (الحاضر). | 247 |

**(د) دلالة ''إنْ'' و''أنْ'' على زمان الفعل** (p.246)

| المثال | التّحليل (نصّ الكتاب) |
|---|---|
| إنْ أحْضرْتَ الشّاهد علِمنا الحقيقة. إنْ يحضَرْ الشّاهدُ نعلَمْ الحقيقةَ | إنْ: حرْفُ **شرط** يقترن بالفعل الماضي أو المضارع، دلّ على **إمكان** وقوع حدث (معرفة الحقيقة) في الزّمان **المستقبل**. |
| أُريدُ أنْ أَخْتَبِرَ صبْرَك | أنْ موصول حرفيّ **ينصب** الفعل المضارع، ويدلّ على **إمكان** وقوع الحدث في الزمان **المستقبل** |

**(ه) دلالة حروف التّعليل على زمان الفعل** (p.246 ; la seconde cellule de la colonne est vide dans le manuel)

| المثال | التّحليل (نصّ الكتاب) |
|---|---|
| أعْمَلُ بجِدّ كيْ أنجَحَ بتفوُّقٍ | كي (موصول حرفيّ)، حتّى، لام التعليل: حروف تعليل **تنصب** الفعل المضارع وتدلّ على **إمكان** وقوع حدث (النّجاح بتفوّق) في **المستقبل**. |

**لاحظ واستنتج (p.247)**
> بالرّجوع إلى الجدول السّابق ارسم جدولا تميّز فيه بين الحروف المقترنة بالفعل الماضي، والمقترنة بالفعل  
> المضارع، والمشتركة بينهما.  

**حلّل وطبّق (p.247)**
> اذكر زمان الأفعال المسطّرة في النّص وعيّن قرائنها:  
> إنْ ينسَ لا ينْسى اليومَ الذي أعْقبَ ليلةَ الغارةِ. فلم يكنْ للقاهرة حديثٌ إلاّ حديثَ اللّيلةِ الماضية. واستفاض  
> النّاسُ في الكلام بأعصابٍ متوتّرٍة ونفوسٍ قلقَةٍ، وضَحِكُوا جميعا ضَحِكًا فيه سُرُورُ النّجاةِ وتوتُّرُ  
> الخوْفِ[...] آهٍ لكم يعذّبُنا حُبُّ الحياة، ولكم يقْتُلُنا الخوفُ، ومع ذلك فالموتُ لا يرْحَمُ[...] وسمع عند  
> ذاك «الراديو» يذيع السلام الملكيّ، فأدرك أنّ ساعتين مضتا في أرَقٍ وقلق فجزع،وراح ينشُدُ النّومَ بمطاردة  
> الأفكار.  
> نجيب محفوظ خان الخليلي ص31  

Verbes **soulignés** (p.247, relevé à l'image) : **ينسَ · ينْسى · يعذّبُنا · يرْحَمُ · فأدرك · ينشُدُ**.

#### 4- مفهوما الوجوب والإمكان (p.248)

**تذكّر واعرف**
> - في أواخِرِ أَغُسْطِسَ اهْتَدَى أحْمَدُ عاكِفٍ إلى شُقَّةً خَالِيَةٍ بضاحِيَةِ الزّيْتُونِ (نجيب محفوظ- خان الخليلي):  
> دلّت صيغة الماضي على أنّ حدث الاهتداء إلى شقّة انقضى في الزمان الماضي، كما دلّت على يقين المتكلّم  
> من وقوع الحدث.  
> - ستُبْدي لكَ الأيّامُ ما كنتَ جاهلا ... (طرفة): دلّت صيغة المضارع المرفوع على أنّ الحدث مستمرّ غير  
> منقض في الزّمان المستقبل القريب، كما دلّت على يقين المتكلّم من وقوع الحدث.  
> - ما أحْدَثْتُ مِنْ ذَنْبٍ (بشّار) : دلّت صيغة الماضي على أنّ الحدث انقضى في الزمان الماضي، كما دلّت  
> على يقين المتكلّم من عدم وقوع الحدث (اقترافه ذنبا في حبّ عبدة).  
> - بنيْ.اعملْ على الحصول على المراتب الأولى: دلّت صيغة الأمر على أنّ حدث «العمل على الحصول على  
> المراتب الأولى»، يُطلب انقضاؤه في الزّمان المستقبل، كما دلّ الطلب على أنّ الحدث ممكن الوقوع.  
> * يدلّ الفعل الماضي والفعل المضارع المرفوع في الجملة الخبريّة المثبتة أو المنفيّة على الوجوب أي على  
> يقين المتكلّم من وقوع الحدث أو عدم وقوعه في الزّمان الماضي أو الحاضر أو المستقبل، ونسمّي ذلك  
> اليقين من وقوع الحدث أو عدم وقوعه الوجوبَ.  
> * الإمكان عكس الوجوب أي كلّ حدث ممكن غير واجب الوقوع، ففي المثال الرّابع يطلب المتكلّم  
> من المخاطَبِ أن يحصل على المراتب الأولى، وقد يستجيب المخاطب لرغبة المتكلّم، كما يمكن أن لا  
> يستجيب.  

« إلى شُقَّةً خَالِيَةٍ » [sic] : après إلى on attend le جرّ ; coquille du manuel.

| المفهوم | التّعريف (نصّ الكتاب) | الصّيغ | الأمثلة |
|---|---|---|---|
| **الوجوب** | « يقين المتكلّم من وقوع الحدث أو عدم وقوعه » | الماضي et المضارع المرفوع dans la جملة خبريّة, مثبتة أو منفيّة | اهْتَدَى ؛ ستُبْدي ؛ ما أحْدَثْتُ |
| **الإمكان** | « عكس الوجوب أي كلّ حدث ممكن غير واجب الوقوع » | الطّلب (الأمر) | اعملْ |

**لاحظ واستنتج** — قال عنترة بن شدّاد :
> هَلاّ سَأَلْتِ الخيْلَ يا ابنةَ مَالِكٍ — إنْ كُنتِ جاهِلَةً بمَا لمْ تعْلَِمي  
> يُخْبرْكِ منْ شَهِدَ الوَقِيعَة أنّني — أغْشَى الوغَى وأعِفُّ عنْدَ المَغْنَم.  

> بيّن انطلاقا من الأفعال الواردة في النّصّ:  
> - مظهر الأفعال: (الانقضاء- عدم الانقضاء).  
> - دلالتها على الزمان.  
> - دلالتها على الوجوب- الإمكان  

**حلّل وطبّق**
> - اكتب نصّا تستعمل فيه أساليب طلبيّة (استفهام- أمر - نهي- تمنّ- ترجّ- التماس- تحضيض).  
> - حللّ الفوارق بين تلك الأعمال اللغويّة في درجات الإمكان.  

### II – التّركيب التّلازميّ في الجملة العربيّة : الشّرط (p.249–252)

#### تذكّر واعرف (p.249–250)

> * الشّرط : تركيب تلازميّ يعلّق فيه المتكلّم حدثا بحدث تعليقا شرْطيّا، يسمّى الأوّل شرطا ويسمّى الثّاني جزاء أو  
> جوابا، أحدهما رئيسيّ والآخر ثانويّ، يمثّل الثّانويّ منهما قيدا شرطيّا في تحقّق الرئيسيّ: يتحقّق الأوّل فيتحقّق  
> الثاني(شرط ممكن) أو لا يتحقّق الأوّل فلا يتحقّق الثّاني(شرط ممتنع).  
> ليس الشّرط وجوابه وظيفتين نحويتين  

La dernière ligne (« ليس الشّرط وجوابه وظيفتين نحويتين ») est mise en relief par une flèche. Suivent deux analyses en boîtes (restituées d'après l'image ; **φ** note le فاعل non exprimé) :

**شرط ممكن** — « إنْ تَبْغِنِي في حلْقَةِ القَوْمِ تَلْقَنِي » (طرفة بن العبد) :

| إنْ تَبْغِنِي في حلْقَةِ القَوْمِ | تَلْقَنِي | φ |
|---|---|---|
| مركّب حرفيّ مفعول الشرط | فعل + مفعول به | فاعل |
| **متمّم الشّرط** (حدث ثانويّ) | **نواة إسناديّة** جوابه (حدث رئيسيّ) | ← même boîte que تَلْقَنِي |

**شرط ممتنع** — « لوْ خَرَجْتَ مِنْ جِلْدِكَ مَا عَرَفْتُكَ » (الجاحظ- البخلاء) :

| لوْ خَرَجْتَ مِنْ جِلْدِكَ | مَا عَرَفْتُـ | ـكَ |
|---|---|---|
| مركّب حرفيّ مفعول الشرط | مركّب فعليّ+ فاعل | م.به |
| **متمّم الشّرط** (حدث ثانويّ) | **نواة إسناديّة** جوابه (حدث رئيسيّ) | ← même boîte que مَا عَرَفْتُـ |

> * ينعقد الشّرط بأدوات جازمة وهي: إنْ - مَنْ -مَا- أيّ - مَهْما -كيْفما- حَيْثُما -أيّانَ- أَيْنَ- إذْ ما - أنَّى- مَتى.  
> كقول زهير بن أبي سلمى:  
> وَمَنْ هابَ أسْبابَ المَنايَا يَنَلْنَهُ — وإنْ يَرْقَ أسْبابَ السّماءِ بِسُلَّمِ  

**أدوات الشّرط ومعانيها (p.249)** :

| الحروف | الأسماء | المعنى |
|---|---|---|
| إن | — | الربط بين حدثين ممكنين أو الإمكان |
| لوْ | — | الامتناع |
| — | مَنْ | العاقل |
| — | ما- مهما | غير العاقل |
| — | أيّ | العاقل/غير العاقل |
| — | كيفما | الكيفيّة والهيئة |
| — | أيّان - متى | الظّرفيّة الزّمانيّة |
| — | حيثما- أيْن- أنّى | الظرفيّة المكانيّة |

⚠️ **إذْ ما** figure dans la liste des outils جازمة mais **pas** dans le tableau ; **لولا** et **لوما** n'apparaissent qu'à la p.250.

**Suite de la règle (p.250)** :
> * ينعقد الشّرط بأدوات غير جازمة وهي: لو - لولا- ولوما... ولا يليها إلاّ الفعل الماضي غالبا أو ما يفيد الماضي:  
> كقول طرفة بن العبد:  
> فلوْ شَاءَ رَبّي كُنْتُ قَيْسَ بْنَ خَالِدٍ — ولوْ شَاءَ رَبّي كُنْتُ عَمْرَو بنَ مَرْثَدِ  
> وهي لا تجزم الفعل المضارع، ومن أمثلة ذلك:  
> ولَوْ تَلْتَقِي أصْداؤُنا بعْدَ موْتِنَا — ومِنْ دُونِ رَمْسَيْنا في الأرْضِ سَبْسَبُ  
> لظلّ صدى صوتي وإنْ كُنْتُ رِمّةً — لِصَوْتِ صدى ليلى يَهِشُّ ويَطْرَبُ  
> (قيس بن الملوّح)  
> - قال الرّسول صلى الله عليه وسلّم: ''لولا أنْ أشُقَّ على أُمّتي لأمرتهم بالسّواك عند كلّ صلاة''.  
> * ينعقد الشّرط بتقدير الأداة، ومثال ذلك: لا تَخْذِلْنِي أنْتَصِرْ (يمكن تقدير إنْ قبل لا إنْ لا تخْذِلْني...) أمّا مع هذا  
> المثال: لا تَخْذِلْني أُغْلَبُ ( لا يُمْكن تقدير إنْ قبل لا، لأنّ المعنى لا يستقيمُ. ولا يجوز جزم الفعل[أغلب]).  
> * ينعقد الشّرط دون أدوات ومثال ذلك: قِفاَ نَبْكِ - سَافِرْ تَجِدْ عِوَضَا عَمَّنْ تُفَارِقُه.  
> * يرتبط الشرط بالجواب :  
> - ربطا مباشرا :  
> ومَنْ يَزْرَعِ الشّوْكَ يَجْنِ الجِراحْ (الشّابّي)  
> - ربطا غير مباشر ( وجوب الاقتران بالفاء)، وذلك إذا كان الجواب :  
> - مركّبا إسناديّا اسميّا: منْ سَعَى في الخَيْرِ فَسَعيُهُ مَشْكُورٌ  
> - مركّبا إسناديّا فعليّا فعله طلبيّ: إنْ حَيّاكَ أَحَدٌ بتَحيّةٍ فحيِّهِ بِأَحْسَنَ مِنْها.  
> - مركّبا إسناديّا فعليّا فعلُه مسبوق بالسّين أو سوف أو لن أو ما أو قد ﴿وَمَنْ يُؤْتَ الحِكْمَةَ فَقَدْ أُوتِيَ خَيْرًا  
> كَثِيرًا﴾ (البقرة 269)  
> - ربطا غير مباشر ( جواز الاقتران بالفاء) وعندها يكون الفعل الوارد بعد الفاء مرفوعا :  
> وَمَنْ عَادَ فَيَنْتَقِمُ اللّهُ مِنْهُ...  

- **الرّبط بين الشّرط والجواب, en tableau** :

| نوع الرّبط | الحالة | المثال |
|---|---|---|
| **مباشر** | — | ومَنْ يَزْرَعِ الشّوْكَ يَجْنِ الجِراحْ (الشّابّي) |
| **غير مباشر، وجوب الاقتران بالفاء** | الجواب مركّب إسناديّ **اسميّ** | منْ سَعَى في الخَيْرِ فَسَعيُهُ مَشْكُورٌ |
| | الجواب مركّب إسناديّ فعليّ فعله **طلبيّ** | إنْ حَيّاكَ أَحَدٌ بتَحيّةٍ فحيِّهِ بِأَحْسَنَ مِنْها |
| | فعلُه مسبوق بـ**السّين أو سوف أو لن أو ما أو قد** | ﴿وَمَنْ يُؤْتَ الحِكْمَةَ فَقَدْ أُوتِيَ خَيْرًا كَثِيرًا﴾ (البقرة 269) |
| **غير مباشر، جواز الاقتران بالفاء** | le verbe après la فاء est **مرفوع** | وَمَنْ عَادَ فَيَنْتَقِمُ اللّهُ مِنْهُ... |

- **انعقاد الشّرط, quatre voies** : (1) بأدوات **جازمة** ; (2) بأدوات **غير جازمة** (لو، لولا، لوما) ; (3) **بتقدير الأداة** (لا تَخْذِلْنِي أنْتَصِرْ, mais لا تَخْذِلْني أُغْلَبُ sans جزم) ; (4) **دون أدوات** (قِفاَ نَبْكِ ؛ سَافِرْ تَجِدْ عِوَضَا عَمَّنْ تُفَارِقُه).

#### لاحظ واستنتج (p.250–252)

> - كتب جبران عن أيّام المجاعة في لبنان: لوْ كُنْتُ سُنْبُلَةً مِنَ القمْحِ نابتةً في تُرْبَةِ بلادي ، لكان الطّفْلُ  
> الجائعُ يلتقِطُني ويُزيلُ بحياتي يدَ الموْتِ عنْ نَفْسِه.  
> - قال الشّابّي: ومنْ يزْرَعِ الشّوْكَ يَجْنِ الجِراح.  
> * في المثالين السّابقين شرطان تصدّر الأوّلَ حرف الشّرط لو فدلّ التّركيب على تلازم حدثين أوّلهما غير متحقّق  
> في الزّمن الماضي (كنت سنبلة من القمح...) وثانيهما ممتنع لامتناع الأوّل لذلك سمّى حرف امتناع لامتناع  
> (امتنع الشّرط فامتنع الجواب) ويتحوّل الحرف لولا إلى حرف امتناع الجواب لوجود الشّرط نحو:  
> لوْلاَ الحَيَاءُ لعَادَنِي اسْتِعْبَارُ — وَلزُرْتُ قَبْرَكِ والحَبِيبُ يُزارُ.  
> والتّقدير: امتنعت زيارة القبر لوجود الحياء.  
> أمّا في المثال الثّاني فقد ربط اسم الشّرط مَنْ بين حدثين كلاهما ممكن الوقوع فجني الجراح أمر مُتَوَقَّع لمن يزرع  
> الشّوك وقد عبّر اسم الشّرط (مَنْ) على معنى العاقل باعتبار أنّ الزّراعة والجني لا يقوم بهما إلاّ عاقلٌ.  
> - وكلّما كانت الطّبيعةُ قاسيةً لمْ تُوحِ بالجمالِ. إنّ الطّائرَ إذا فَقَدَ الغُصُونَ النّاضِرَةَ ، والأزهارَ اليانعةَ لمْ يستطعْ  
> أن يعيشَ فضْلاً عنْ أنْ يُغنّيَ ، والشّعورُ بالجمالِ لا يأْتِي إلاّ عندما يطمئنُّ المرءُ على العيشِ ، وحيثمَا يطمئِنَّ  
> على القوتِ يتطلّعْ إلى الجمال. ولمّا كانت أرضُ العربِ في الجاهليّة لا يتوفّرُ فيها الرّزْقُ إلاّ بشَقِّ الأنْفُسِ كانت  
> حياتُهُم في كثير من الأحيانِ تعتمد على السّلبِ والنّهبِ والقتالِ وكان أكثرُ مواقفِ الشّاعرِ تأليبَ قبيلةٍ على  
> قبيلةٍ أو الإشادةَ بمحاسنِها والتّشهيرَ بعيوبِ أعدائها.  
> أحمد أمين ''فيض الخاطر''  
> لوْ كَان عُمْرُكَ خَمْسَ عَشْرةَ حَجّةً — لَسَطَا عَلَى الأعْداءِ مِنْكَ خَمِيسُ  
> (الحصْريّ)  
> * الجملة المسطّرة في نصّ أحمد أمين شرط حقّق مفهوم التلازم:  
> إذ لا يمكن التطلّع إلى الجمال إلاّ بالاطمئنان على القوت . وقد تصدّرها ظرف جازم (حيثما) قيّد الشّرط بالظّرفيّة  
> المكانيّة. لذلك عدّت هذه الجملةُ جملةً حاملةً لمعنى الشّرط .  
> * في ملفوظ الحصري تلازم بين الحدث الرئيسيّ السطو على الأعداء والحدث الثّانويّ بلوغ سنّ الخامسة عشرة.  
> وقد ربطت لو بين حدثين ممتنعين لأنّ عبد الغنيّ مات في التّاسعة من العمر.  

Phrase **soulignée** dans le texte de أحمد أمين (relevé à l'image) : « **وحيثمَا يطمئِنَّ على القوتِ يتطلّعْ إلى الجمال** ». « لذلك سمّى حرف امتناع » (p.250) : imprimé ainsi [sic].

**Les ظروف qui ne font pas un شرط (p.251–252)** :
> لا تحقّق الظروف غير الجازمة للفعل المضارع مثل: كُلّما، عنْدما، لمّا.. معنى الشّرط وبالتّالي لا تحقّق مفهوم  
> التلازم: يقول جبران خليل جبران في العواصف :  
> ''أنا غريب عن جسدي ، وكلّما وقفتُ أمامَ المرآةِ أرَى في وجْهي ما لا تَشْعُرُ به نفسي وأجدُ في عينيّ ما لا  
> تكنّه أعماقي... وعندما ينتصفُ اللّيلُ تدْخُلُ عليّ من شقوق الكهف أشباحُ الأزمنةِ الغابرِة وأرواحُ الأمم المنسيّة  
> فأحدّق إليها وتحدّق إليّ''.  

| كلّما وقفتُ أمامَ المرآةِ | أرَى في وجْهي ما لا تَشْعُرُ به نفسي |
|---|---|
| مركّب إضافي مصدّر بظرف | نواة إسناديّة |

| عندما ينتصفُ اللّيلُ | تدْخُلُ | عليّ | أشباحُ الأزمنةِ الغابرِة |
|---|---|---|---|
| مركّب إضافيّ م.فيه | فعل | مركّب حرفيّ مفعول به | مركبّ [sic] إضافيّ فاعل |

> لاحظ أنّ الجملتين لا تحقّقان مفهوم التلازم، لأنّ الحدث الرئيسيّ لا يستدعي وجوبا الحدث الثانويّ، ولا  
> يرتبط به ارتباطا شرطيّا، بل إنّ تقديم المفعول فيه أو تأخيره أو حذفه لا يؤثّر في المعنى، ولا في التركيب، ويمكن  
> تغيير ترتيب عناصر الجملة مثلا لتعطينا الشّكل التالي : ''دخل عليّ أشباح الأزمنة الغابرة عندما ينتصف  
> الليل...« فلا شرط في الجملة ولا جواب» ولا تلازم بين النواة الإسناديّة والمفعول فيه، ويمكن أن يستوي  
> الأمر عندما نقول «تدخل عليّ أشباح الأزمنة الغابرة» ولكن لا يستوى الأمر ولا تتحقّق الإفادة إذا وقفنا في  
> المثال التالي: «حيثُما تكُنْ أكُنْ » عند «حيثما تكنْ ».  

- **Le test du manuel** : dans une phrase à **ظرف** simple, le complément se déplace ou se supprime sans nuire au sens (« تدخل عليّ أشباح الأزمنة الغابرة ») ; dans un **شرط**, s'arrêter à « حيثما تكنْ » laisse la phrase incomplète.

#### حلّل وطبّق (p.252)

> * عد إلى قصيدة زهير بن أبي سلمى ( من حكم الجاهليين) ، واستخرج منها التّراكيب التّلازميّة مميّزا بين  
> حروف الشّرط وأسمائه مبرزا المعاني الّتي أفادها كلّ حرف من حروف الشّرط أو اسم من أسمائه ،موضّحا  
> طريقة الرّبط بين الشّرط والجواب.  

> * حلّل ما يلي تحليلا نحويّا تامّا:  
> - من يسألْ النّاسَ يَحْرِمُوه — وسائلُ اللّه لا يَخِيبُ — (عبيد بن الأبرص)  
> - ومهما تكُنْ عند امرئ من خليقة — وإنْ خالها تخفى على النّاس تُعْلَمِ (زهير بن أبي سُلْمى)  
> - تمهّلْ هناك إنْ اسْتَطَعْتَ.  
> - لو ذهب مالي لجلسْتُ قاصّا.   (بخلاء الجاحظ)  
> - متى تزُرْني أُكْرِمْكَ.  
> - حيثما تَكنْ أكُنْ.  
> - أنّى أذْهَبْ أجِدْ خلاًّ ودُوداً.  
> - وَمَنْ هابَ أسْبابَ المَنايَا يَنَلْنَهُ — ولو رام أسْبابَ السّماءِ بِسُلَّمِ — (زهير بن أبي سلمى)  
> - مَتَى يَسْتَرْفِدِ القَوْمُ أرْفِدِ  
> - أينما تتّجهْ تَرَ خُضْرَةً ومياها رقراقةً.  
> - أيّان يرْحَلِ الابْنُ يَرْتَحِلْ معه قلبُ أمِّه.  

- Mots à analyser : soulignés un à un dans chaque phrase, sauf « وسائلُ اللّه لا يَخِيبُ » (second hémistiche de عبيد بن الأبرص), **non souligné**.
- ⚠️ Le vers de **زهير** a **deux versions** : « وإنْ يَرْقَ أسْبابَ السّماءِ » (p.249, exemple de la règle) et « ولو رام أسْبابَ السّماءِ » (p.252, exercice). Citer chaque fois avec sa page.

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **المظهر : الانقضاء / عدم الانقضاء**, ce que la forme dit seule (p.243–244).
  2. **الصّيغة، السّياق والقرينة** : لفظيّة ou سياقيّة, elles fixent le temps (p.244–245).
  3. **الأمر والدّعاء ؛ الحكمة والقاعدة العلميّة** : futur demandé, ou aucun temps précis (p.243–245).
  4. **الحروف المحدّدة للزمان** : طلب, السين / سوف / قد, نفي, إنْ / أنْ, تعليل (p.246–247).
  5. **الوجوب والإمكان** (p.248).
  6. **التّلازم الشّرطيّ** : شرط / جواب, ثانويّ / رئيسيّ, ممكن / ممتنع (p.249–251).
  7. **أدوات الشّرط** : جازمة / غير جازمة, حروف / أسماء, معانيها, تقدير الأداة (p.249–250).
  8. **ربط الجواب بالشّرط**, الفاء obligatoire ou permise ; **الشّرط / الظّرف** (p.250–252).
- **Concepts / notions** : الحدث · المظهر · الانقضاء · الصّيغة · الزّمان · السّياق · المقام · القرينة (لفظيّة / سياقيّة) · التنفيس / التسويف / التحقيق / الاحتمال · الالتماس / التحضيض / النهي · الجزم / النصب · الوجوب / الإمكان · الجملة الخبريّة المثبتة / المنفيّة · الشّرط / الجواب (الجزاء) · متمّم الشّرط / النواة الإسناديّة · التّلازم · الامتناع (امتناع لامتناع، امتناع لوجود) · الاقتران بالفاء · المفعول فيه.
- **Règles-éclair** :
  - لمْ : ماضٍ ; لمّا : ماضٍ jusqu'à un repère ; لنْ : مستقبل ; لا : مستقبل à partir du حاضر.
  - قد + ماضٍ : تحقيق ; قد + مضارع : احتمال.
  - السّين : futur **proche** ; سوف : futur **lointain**.
  - لو : امتناع لامتناع ; لولا : امتناع الجواب لوجود الشّرط.
  - كلّما, عندما, لمّا (ظرف) : pas de شرط dans ce manuel.
- **Homonymes à distinguer (exemples du manuel)** : لوْ du التماس (p.246) / لوْ شرطيّة (p.249–251) · لمّا نافية جازمة (p.246) / لمّا ظرف غير جازم (p.251) · لا ناهية / لا نافية (p.247) · لام الأمر (p.247) / لام التعليل (p.246) · قدْ + ماضٍ / + مضارع (p.247).
- **Vocabulaire officiel** : تذكّر واعرف، لاحظ واستنتج، حلّل وطبّق ؛ صيغة الماضي / المضارع المرفوع / الأمر ؛ منقض / غير منقض ؛ حدث يُطلب انقضاؤه ؛ موصول حرفيّ ؛ مركّب حرفيّ مفعول الشّرط ؛ متمّم الشّرط ؛ نواة إسناديّة ؛ م.فيه، م.به ؛ حلّل تحليلا نحويّا تامّا.
- **Textes & exemples types** : نجيب محفوظ, خان الخليلي (p.243, 244, 247, 248) ; الجاحظ, البخلاء, récit de مريم الصّناع (p.245) ; عنترة (p.248) ; زهير (p.249, 252) ; طرفة (p.243, 248, 249, 250) ; قيس بن الملوّح (p.250) ; الشّابّي (p.246, 250) ; جبران (p.243, 244, 247, 250, 251) ; أحمد أمين et الحصْريّ (p.251).
- **Bornes de scope** :
  - ✅ **INCLUS** : toutes les règles, tableaux et exemples ci-dessus ; reconnaître مظهر, زمان, قرينة ; valeur des حروف ; وجوب / إمكان ; identifier شرط et جواب, l'outil et son sens, la فاء ; distinguer شرط et ظرف.
  - ⛔ **EXCLU** :
    - tout corrigé présenté comme celui du manuel (p.243, 245, 247, 248, 252 : exercices **sans réponse imprimée**) ;
    - les outils absents du chapitre (إذا comme outil de شرط étudié : le mot n'apparaît que dans le texte de أحمد أمين, sans commentaire) ;
    - les autres structures de تلازم (قسم, استثناء, حصر...) : seul le **شرط** est traité ;
    - les autres opinions grammaticales : le manuel fait de شرط et جواب des éléments qui ne sont **pas** des fonctions, et ne reconnaît pas de شرط avec كلّما ou لمّا ; s'en tenir à son analyse ;
    - un sens de **إذْ ما** ou de **لوما** : ils sont nommés, jamais expliqués ;
    - coquilles à ne pas transformer en item : « سَكَرَ », « مُضْطَرَبَةَ », « نَحْنَ », « غيرمنقض » (p.243) · « شَعُرْتُمْ » (p.245) · « االتّسميم » (p.247) · « شُقَّةً خَالِيَةٍ » (p.248) · « قِفاَ », « سمّى » (p.250) · « يطمئِنَّ » (p.251) · « مركبّ » (p.251) · « لا يستوى » (p.252).

## 4. Chapitrage retenu (→ alimente `manifest/2eme-sec-lettres.json`)

Chapitrage complet du manuel pour la **section Lettres** (**13 chapitres**, deux tomes).
Colonne **transcription** : ✅ = transcrit à profondeur de génération dans la présente fiche ; ⏳ = chapitre
codifié (bornes constatées) mais **non encore transcrit** (cf. §6). Colonne **opt.** : ✔ = `optional: true`
au manifeste (voir la note sous la table).

Le **محور الأوّل est éclaté en cinq chapitres, un par ورقة منهجيّة** (décision du 2026-07-30, cf. le chapeau
de « Chapitres transcrits ») ; les huit autres unités sont décalées d'autant.

| #   | slug                        | notion (unité officielle)                                                              | manuel élève (code · pages)  | transcription | opt. |
| --- | --------------------------- | -------------------------------------------------------------------------------------- | ---------------------------- | ------------- | ---- |
| 1   | `01-gharad-shiri`           | المحور الأوّل : الشّعر الجاهلي — الغرض الشعريّ                                         | `201202` · p.5–34 et p.76–83 | ✅            | —    |
| 2   | `02-gharad-fakhr`           | المحور الأوّل : الشّعر الجاهلي — غرض الفخر                                             | `201202` · p.35–44           | ✅            | —    |
| 3   | `03-gharad-madh`            | المحور الأوّل : الشّعر الجاهلي — غرض المدح                                             | `201202` · p.45–52           | ✅            | —    |
| 4   | `04-gharad-ritha`           | المحور الأوّل : الشّعر الجاهلي — غرض الرثاء                                            | `201202` · p.53–59           | ✅            | —    |
| 5   | `05-gharad-ghazal`          | المحور الأوّل : الشّعر الجاهلي — غرض الغزل                                             | `201202` · p.60–75           | ✅            | —    |
| 6   | `06-tajdid-shir-qarn-thani` | المحور الثاني : التجديد في الشّعر العربيّ في القرن الثاني للهجرة                       | `201202` · p.85–173          | ⏳            | —    |
| 7   | `07-nadira`                 | المحور الثالث : من أشكال القصّ في الأدب العربيّ القديم — النّـادرة                     | `201202` · p.174–222         | ⏳            | —    |
| 8   | `08-tawasul-shafawi-1`      | التواصل الشفويّ (1) : العلاقات بين الشّباب — المرئيّ والمكتوب                          | `201202` · p.223–241         | ⏳            | ✔    |
| 9   | `09-waraqat-lughawiya-1`    | ورقات لغويّة (1) : التعبير عن الزمان في اللغة العربيّة — التركيب التلازميّ             | `201202` · p.242–252         | ⏳            | ✔    |
| 10  | `10-romantiqiya`            | المحور الرابع : الرّومنطيقيّة في الأدب العربيّ                                         | `201203` · p.5–101           | ⏳            | —    |
| 11  | `11-riwaya-khan-al-khalili` | المحور الخامس (المسلك الآداب) : الرّواية — خان الخليلي لنجيب محفوظ                     | `201203` · p.102–173         | ⏳            | —    |
| 12  | `12-tawasul-shafawi-2`      | التواصل الشفويّ (2) : التقدّم العلمي والتّكنولوجي إلى أين؟ — حوار الحضارات             | `201203` · p.238–265         | ⏳            | ✔    |
| 13  | `13-waraqat-lughawiya-2`    | دلالات الصيغ الصرفيّة : الجذر والصيغ والأوزان — صيغ الأفعال المزيدة — دلالات بعض الصيغ | `201203` · p.266–283         | ⏳            | ✔    |

> **Grain du محور الأوّل — bornes constatées, pas un prorata.** Chaque borne se lit dans la fiche : les cinq
> **ورقات منهجيّة** « كيف أقـرأ » tombent en **p.34, 44, 52, 59, 65** et chacune **clôt** la série de textes
> qu'elle synthétise. D'où le découpage : C1 = ouverture + 3 نصوص تمهيديّة + معلّقة طرفة (textes 1–4) + ورقة
> p.34, **et** les 3 نصوص تكميليّة + le ثبت (p.76–83) ; C2 = textes 5–7 + ورقة p.44 ; C3 = textes 8–9 + ورقة
> p.52 ; C4 = textes 10–11 + ورقة p.59 ; C5 = textes 12–13 + ورقة p.65 **et** les textes 14–16 (p.66–75), que
> le manuel range après la dernière ورقة sans en ouvrir de nouvelle.
>
> **⚠️ Pas de chapitre pour الهجاء.** Le manuel retient cinq أغراض (المدح، الفخر، الغزل، الرثاء، **الهجاء**,
> ورقة p.34) mais n'en dote que **quatre** d'une ورقة منهجيّة dans ce محور. Aucun نصّ مختار de الهجاء au
> فهرس p.6 ; sa ورقة « كيف أقـرأ : غرض الهجاء » est **p.150**, donc dans le **محور الثاني**. Il est donc nommé
> en C1 (avec la ورقة qui l'énumère) et traité au fond dans `06-tajdid-shir-qarn-thani` — **jamais** comme un
> 6ᵉ chapitre.
>
> **`optional: true` (décision du 2026-07-30)** sur les quatre chapitres **non littéraires** —
> `08-tawasul-shafawi-1`, `09-waraqat-lughawiya-1`, `12-tawasul-shafawi-2`, `13-waraqat-lughawiya-2`. Ils
> restent **codifiés et traçables** au programme officiel, mais ne comptent plus comme **chapitres manquants**
> dans l'audit de couverture : le QCM est un mauvais véhicule pour du débat oral et des fiches de langue, et la
> matière doit pouvoir être servie sans eux.

> **Bornes CONSTATÉES, pas dérivées.** Les pages de garde de **tous** les محاور ont été lues (tome 1 : p.5, 85,
> 174, 223, 242 ; tome 2 : p.5, 102, 174, 238, 266) ainsi que les pages de clôture (ثبت بيبليوغرافي). C'est
> important : le **فهرس ne donne que la première page de chaque texte**, décalée de 2 à 4 pages par rapport à
> la page de titre du محور (ex. محور 4 : garde p.5, premier texte p.8 ; محور 5 آداب : garde p.102, premier
> texte p.105). Ne pas re-dériver les bornes du فهرس. Seule exception résiduelle : la fin du chapitre 7 (p.173)
> est **déduite** de la garde du محور suivant, vue en p.174.
>
> **⛔ EXCLU du chapitrage** — le **المحور الخامس du المسلك العلوم / تكنولوجيا الإعلاميّة / الاقتصاد والخدمات**
> (« النصّ المسرحي : بجماليون للحكيم », `201203` p.174–237, avec ses 6 ورقات منهجيّة sur le théâtre). Il n'est pas
> au programme de la section Lettres : il alimentera, le jour venu, les fiches
> `2eme-sec-sciences`/`2eme-sec-info`/`2eme-sec-eco-services`, pas celle-ci.

## 5. Sources croisées

- **Manuel élève, tome 1** : `201202` — « عيون الأدب … الجزء الأوّل » (source de scope **et** de contenu :
  textes, appareil pédagogique, ورقات منهجيّة, bibliographies ; pages par chapitre en §4). 256 pages.
- **Manuel élève, tome 2** : `201203` — même ouvrage, الجزء الثّاني. 288 pages.
- **Guide enseignant** : **non disponible au corpus** pour ce couple (aucun code enseignant d'arabe 2ème sec
  au catalogue) ⇒ le manuel élève **fait référence**, comme pour les mathématiques 2ème sec sciences.
  Conséquence assumée : ni « الكفاية المستهدفة » ni « المعايير » ni توزيع سنوي (cf. §1, §2).
- **Taybah / séquençage trimestriel** : rien pour ce couple ⇒ le séquençage reste **inconnu** (à ne pas
  inventer).
- **Divergences signalées** : aucune divergence de scope à ce stade. Le seul écart notable est **interne au
  manuel** : la 6ᵉ unité du tome 2 est annoncée « ورقات لغويّة » au فهرس (p.287) alors que sa page de garde
  (p.266) porte « **دلالات الصيغ الصرفيّة** » et un découpage en trois volets (`الجذر والصيغ والأوزان`,
  `صيغ الأفعال المزيدة`, `دلالات بعض الصيغ`, ce dernier numéroté `3-1 … 3-6`) qui ne recoupe pas exactement les
  trois entrées du فهرس. Le chapitrage retient le libellé de la **page de garde** (plus précis) en citant les
  deux. À trancher définitivement quand ce chapitre sera transcrit.

## 6. Incertitudes / à revérifier

- **Profondeur atteinte (arrêt propre, budget de session)** : **المحور الأوّل intégral** (tome 1, p.5–83 :
  3 textes تمهيديّة, 16 textes choisis dont les 4 extraits de la معلّقة, 5 ورقات منهجيّة, 3 textes تكميليّة,
  ثبت بيبليوغرافي), à **profondeur de génération**. **Reste à transcrire** : tome 1 p.85–252 (محاور 2 et 3,
  التواصل الشفويّ 1, ورقات لغويّة 1) et tome 2 p.5–101 + p.102–173 + p.238–283 (محور 4, محور 5 آداب,
  التواصل الشفويّ 2, دلالات الصيغ الصرفيّة). Reprise : lire le tome 1 **à partir de la p.91** et le tome 2
  **à partir de la p.9**, sans refaire le محور الأوّل (R-4).
- **Pages lues, par source (plages réelles)** :
  - `201202` (256 p.) : **p.1–90** (liminaires + مقدّمة + محور 1 intégral + page de titre/فهرس du محور 2 +
    garde نصوص تمهيديّة + premier texte du محور 2), **p.169–176**, **p.221–225**, **p.240–244**, **p.248–256**
    (les lots hors محور 1 sont des **sondages de bornes** : gardes de محور, ثبت بيبليوغرافي, فهارس de fin —
    ils fixent le chapitrage, ils **ne** valent **pas** transcription).
  - `201203` (288 p.) : **p.1–8**, **p.99–106**, **p.174–180**, **p.234–240**, **p.264–268**, **p.279–288**
    (uniquement des **sondages de bornes** + les فهارس de fin ; **aucun** texte du tome 2 n'est transcrit).
- **Pagination** : les numéros cités sont les **pages imprimées**, qui coïncident avec les **pages physiques
  du PDF** (offset nul vérifié sur les deux tomes : couverture = page 1, مقدّمة = page 3, فهرس النّصوص =
  p.253 / p.284). ⚠️ Les **pages de garde de محور ne portent pas de numéro imprimé** : leur numéro est déduit
  de la séquence continue (ex. tome 1 : 222 → [223] → 224).
- **Rendu vision** : PNG à **200–300 dpi** (helper `cnp-officiel/render.sh` ; 150 dpi insuffisant pour la
  vocalisation et les cellules de tableau, 250–300 dpi excellent). ⚠️ **La couche-texte de ces deux PDF est
  inexploitable** : `pdftotext` rend du mojibake (police arabe mappée sur de l'ASCII latin) — contrairement
  aux manuels de maths dont la prose s'extrait proprement. **La vision est ici l'unique voie.**
- **Zones illisibles rencontrées** (signalées, non comblées) :
  - `201202` p.7 et p.8 — les **cartes historiques** (« توزيع القبائل العربيّة قبل ظهور الإسلام »,
    « الأحلاف القبليّة العربيّة قبل ظهور الإسلام », réf. د. حسين مؤنس، أطلس تاريخ الإسلام، الزهراء للإعلام العربي،
    ط 1، 1987) : les noms de tribus et de lieux ainsi que les boîtes de légende sont en très petits caractères
    manuscrits, non déchiffrables même à 250 dpi. Seuls quelques toponymes sont lus (« دولة الروم »،
    « دولة الغسّاسنة »، « منطقة عوالي نجد »). **Ne pas générer de question sur ces cartes.**
  - `201202` p.75 — le **tableau de تقطيع** (schémas métriques en suites de `–` et `0`) : l'ordre exact des
    symboles n'est **pas garanti**. **Ne pas générer de question de scansion à partir de ce tableau.**
    (Aux p.24, p.54 et p.71 le تقطيع est seulement **demandé en consigne**, sans corrigé imprimé : il n'y a
    donc là aucune réponse officielle sur laquelle appuyer une clé.)
  - `201202` p.44, p.59, p.65, p.72 — étiquettes **verticales** de groupes dans les tableaux des ورقات
    منهجيّة, et un vers calligraphié : lues après recadrage/rotation, avec un doute résiduel signalé en place
    (p.59 : `التفجّع` / `التأبين` ; p.65 : `ما اتّصل بالحبيبة` / `ما اتّصل بالفتى العاشق` ; p.72 : premier mot du
    vers lu « والخيرُ ») — lectures **probables**, à confirmer avant d'en faire une clé de QCM.
- **Coquilles du manuel** relevées et conservées `[sic]` (jamais corrigées) : `201202` p.22 et p.35
  (« دار صادر » pour دار صادر/Ṣādir), p.25 (renvoi de note 14 absent du corps), p.29 (décalage d'une unité
  entre renvois et gloses du شرح), p.31/32 (renvoi « 21 » au vers 13 vs glose n° 12), p.33 (« السّعاة »),
  p.47 (شرح n° 2 lemme « ديّك » ; n° 3 « العوّار بضمّ الميم » sur un mot sans ميم), p.62 (« حاسّة الشم »
  imprimée deux fois), p.63 (« بن » pour بين), p.64 (« فحريّة »), p.70 (« لمنايا »), p.73 (« لأنّه ز أوّل »),
  p.74 (« بفتح الميم »), p.75 (« الافناء », « عاملاَ »), p.78 (« إسم »), p.86 (« الشبّاب »).
- **Point de structure à connaître** : le libellé « III – النصوص التكميليّة » **n'est pas imprimé** comme titre
  dans le محور 1 — la garde p.76 ne porte que « نصوص تكميليّة » ; le libellé numéroté apparaît dans les فهارس.
  Ne pas en déduire une différence de statut entre les محاور.
- **TRANCHÉ par Mohamed le 2026-07-30** (les deux points restés en suspens à la transcription) :
  - (a) le **grain du chapitrage** — le محور 1 (79 pages, 16 نصوص مختارة) n'est **plus** un chapitre unique :
    il est éclaté en **cinq chapitres, un par ورقة منهجيّة** (`01-gharad-shiri`, `02-gharad-fakhr`,
    `03-gharad-madh`, `04-gharad-ritha`, `05-gharad-ghazal`), le découpage que le manuel s'impose à lui-même.
    Les 8 autres unités sont décalées (9 → 13 chapitres). ⚠️ **الهجاء n'a PAS de chapitre** : cinq أغراض
    retenus, quatre ورقات seulement, sa ورقة est p.150 (محور 2) — cf. §4.
  - (b) le **statut des 4 chapitres non littéraires** (التواصل الشفويّ ×2, ورقات لغويّة ×2, désormais numérotés
    8, 9, 12, 13) — ils passent **`optional: true`** au manifeste : codifiés et traçables, mais plus comptés
    comme chapitres manquants dans l'audit de couverture.
- **Reste ouvert (signalé, non tranché ici)** : les **textes 14, 15 et 16** (p.66–75 : خمريّة de الأعشى, حكمة de
  زهير, وصف الخيل de امرئ القيس) ne relèvent d'**aucune** ورقة منهجيّة — le manuel les range après la dernière
  ورقة, en queue des « نصوص مختارة ». Ils sont donc rattachés à **C5 (غرض الغزل)**, là où le manuel les place,
  mais ils ne sont **pas** du غزل. Un LOT B qui voudrait leur donner un chapitre propre (« satellites » du
  محور) devra le décider **avant** génération : après, le slug est figé.
