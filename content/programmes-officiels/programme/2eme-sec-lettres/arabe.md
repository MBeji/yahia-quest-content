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
> **Transcrit le** : 2026-07-30 (C1–C5), **2026-12-23** (C6–C13). **Chapitrage re-grainé le** : 2026-07-30.
> **Statut** : `partielle` au registre pour la seule plage hors scope ; transcription fidèle à **profondeur de génération** des **13 chapitres** du §4 — chaque texte,
> chaque rubrique du جهاز البيداغوجي, encadrés et ورقات منهجيّة verbatim, bornes ✅/⛔. Non lu, à dessein : le
> المحور الخامس des autres sections (tome 2, p.174–237, ⛔ hors scope). Le registre
> `suivi/2eme-sec-lettres.json` est la source de vérité de la couverture.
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

- **Thèse** : ce que le texte décrit chez les jeunes est **تقلّب الحالة المزاجيّة** (et non la violence elle-même, qui n'en est que la suite), « من الشّعور الغامر بالسّعادة والرّاحة إلى الإحساس بالانقباض ».
- **Causes de ce تقلّب** (pas de la violence) : les rêves éveillés d'un côté, « المخاوف والقلق والغيرة والحسد » de l'autre. Plus fort au **début** de la jeunesse qu'à la fin ; plus aigu chez les filles que chez les garçons, selon l'auteur, avec des motifs différents.
- **Motifs (دواعي) de ce تقلّب selon l'âge** : أزمة الهويّة والارتقاء النّفسيّ والاجتماعيّ (premières années) → مشكلات العلاقات الاجتماعيّة والعاطفيّة والتحصيل الدّراسي → هموم الاستقرار في عمل والزّواج.
- **Effets du تقلّب** : « حدّة في الطّبع تؤدّي إلى سُرعة الغضب، ورُبّما الثّورة على كلّ ما يُسبّب إحباطا » ; parfois la colère se tourne « نحو الذّات » ; aggravation quand le jeune ne maîtrise pas ses émotions.

**سند 2 : « المدرسة وظاهرة العنف »** · **عبد العزيز الهاني** · النّشرة التربويّة, العدد 11, جوان 1984 · **p.231–232**.

- **Champ lexical** : un chercheur a recensé **douze** termes, « تبدأ بالغضب وتنتهي بالعصيان ».
- **درجات العنف : ثلاثة « عنده »**, c'est-à-dire chez « أحد الدّارسين » que الهاني rapporte sans le nommer ; ne pas attribuer ce classement à الهاني :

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
  6. **العنف** : le تقلّب de l'humeur et ses suites, trois degrés (rapportés d'« أحد الدّارسين »), réponse par le dialogue (p.231–232).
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
| مركّب حرفيّ مفعول الشرط | فعل  مفعول به | فاعل |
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

Phrase **soulignée** dans le texte de أحمد أمين (relevé à l'image) : « **وحيثمَا يطمئِنَّ على القوتِ يتطلّعْ إلى الجمال** ». « لذلك سمّى حرف امتناع » (p.250) : imprimé ainsi [sic]. De même « عِوَضَا » (p.250, attendu عِوَضًا) et « يحضَرْ » (p.246, attendu يحضُرْ) [sic] : ne rien interroger dessus.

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

## C10 Chapitre 10 — المحور الرابع : الرّومنطيقيّة في الأدب العربيّ (`10-romantiqiya`, tome 2, p.5–101, transcrit à profondeur de génération)

Quatrième محور de l'année, premier du tome 2 : **97 pages imprimées**. Garde p.5, fihris p.6, trois textes liminaires (p.8–16), **vingt نصوص مختارة** en deux groupes (مفهوم الأدب ومنزلة الشّاعر, textes 1–8, p.20–51 ; الكون الشعريّ, textes 9–20, p.53–91), trois textes complémentaires (p.93–99), ثبت بيبليوغرافي (p.100–101). **Aucune ورقة منهجيّة** dans ce chapitre. Quatre auteurs seulement dans les textes choisis : **جبران خليل جبران** (6 textes en prose), **أبو القاسم الشّابيّ** (6 poèmes), **إيليا أبو ماضي** (4 poèmes), **علي محمود طه** (4 poèmes). Une cinquième voix court dans les شذرات : **ميخائيل نعيمة**, « الغربال » (huit extraits). Les chiffres en indice (₁, ₂…) sont les appels de note du manuel ; ils renvoient au bloc الشرح. L'astérisque dans un texte renvoie au bloc الأعلام.

- **فهرس المحور (p.6)**, avec les مراكز الاهتمام annoncés :

| | العنوان | الشّاعر / الكاتب | البحر | ص | مراكز الاهتمام (نصّ الفهرس) |
|---|---|---|---|---|---|
| ت1 | الرّومنطيقيّة والكلاسيكيّة | محمّد غنيمي هلال | — | 8–10 | القلب بديل عن العقل |
| ت2 | نشأة الرّابطة القلميّة | محمّد قوبعة | — | 11–14 | الحاجة إلى التّجديد ؛ عوامل نشأة الرّابطة القلميّة ؛ أهداف جماعة الرّابطة |
| ت3 | حركة أبوللّو أو الحداثة النظريّة | أدونيس | — | 15–16 | هاجس النهوض بالشّعر العربي ؛ جوانب من تجديد الجماعة |
| 1 | الشاعر | جبران خليل جبران | نثر | 20–22 | صورة الشّاعر ؛ شعريّة الخطاب النثريّ |
| 2 | الشاعر | إيليا أبو ماضي | الرّمل | 24–26 | الشّاعر النبيّ ؛ من خصائص الإيقاع عند الرّومنطيقيّين |
| 3 | يا شعر | أبو القاسم الشّابيّ | الكامل | 28–31 | موقع الشّعر من الشّاعر |
| 4 | ملكة الخيال | جبران خليل جبران | نثر | 32–35 | الخيال والإبداع عند الرّومنطيقيّين |
| 5 | عش للجمال | إيليا أبو ماضي | البسيط | 36–39 | الجمال قيمةً كونيّة وعمادًا للأدب الجديد |
| 6 | الفنّ الجميل | علي محمود طه | الخفيف | 41–44 | مصادر التجربة الشعريّة ومنزلة الفنّ |
| 7 | قلت للشّعر | أبو القاسم الشّابيّ | الخفيف | 45–48 | من خصائص الإيقاع ؛ الشّعر يحتضن الكون |
| 8 | الشاعر والمقلّد | جبران خليل جبران | نثر | 49–51 | الموقف من التّقليد والتّجديد |
| 9 | المعراج | علي محمود طه | المتقارب | 53–54 | من تجلّيات الرّمز في الأدب الرّومنطيقيّ |
| 10 | مناجاة أرواح | جبران خليل جبران | نثر | 55–58 | بنية المناجاة ؛ رمزيّة المدينة عند الرّومنطيقيّين |
| 11 | مناجاة عصفور | أبو القاسم الشّابيّ | الكامل | 59–62 | مكوّنات الرّمز ؛ الغربة ؛ الموقف من المدينة |
| 12 | الجبابرة | جبران خليل جبران | نثر | 63–66 | الخطاب بين التأثير والتعبير ؛ الالتزام في الأدب الرّومنطيقيّ |
| 13 | ليل الأشواق | إيليا أبو ماضي | الخفيف | 67–69 | الحبّ طريق إلى المعرفة |
| 14 | الأشواق التائهة | أبو القاسم الشّابيّ | الخفيف | 70–72 | من تجليّات الغربة والتّوق إلى المنشود |
| 15 | أغنية ريفيّة | علي محمود طه | المتقارب | 73–75 | الطبيعة في الأدب الرّومنطيقيّ |
| 16 | الجمال المنشود | أبو القاسم الشّابيّ | الخفيف | 76–78 | صورة المرأة في الأدب الرّومنطيقيّ |
| 17 | رؤيا | جبران خليل جبران | نثر | 79–81 | القيم المؤسّسة للمنشود في أدب الرّومنطيقيّين |
| 18 | كم تشتكي | إيليا أبو ماضي | الكامل | 82–84 | الإيمان بالحياة عند الرّومنطيقيّ |
| 19 | نشيد الجبّار | أبو القاسم الشّابيّ | *(non imprimé)* | 86–88 | التمرّد ؛ توظيف الأسطورة |
| 20 | التمثال | علي محمود طه | الخفيف | 89–91 | الإنسان بين أوهام القدرة والخلق وواقع العجز |
| ك1 | من تجلّيات الحداثة في إنتاج جماعة الرّابطة القلميّة | محمّد قوبعة | — | 93–94 | كسر الأنساق الإيقاعيّة القديمة ؛ الرؤية الرومنطيقيّة والحداثة |
| ك2 | ملامح من شعريّة أغاني الحياة | هشام الرّيفي | — | 95–97 | القديم والحديث في شعر الشّابّي ؛ بلاغة الصّورة ؛ الأسطوريّ في أغاني الحياة |
| ك3 | علي محمود طه حلقة مهمّة في تطوّر الشعر الحديث | سلمى الخضراء الجيّوسي | — | 98–99 | اللّغة في شعر علي محمود طه ؛ علي محمود والشّكل الشعريّ الحديث |

Le fihris range les vingt textes sous « خصائص الكتابة عند الرّومنطقيين », avec les deux sous-ensembles « مفهوم الأدب ومنزلة الشّاعر » (1–8) et « الكون الشعريّ » (9–20). La garde p.17 les annonce ainsi : « خصائص الكتابة الرّومنطيقيّة ؛ مفهوم الأدب عند الرّومنطيقيّين ؛ الكون الشعريّ عند الرّومنطيقيّين ».

- **Montage (fidèle au manuel)** :

### نصوص تمهيديّة (p.7–16)

**نصّ تمهيديّ 1 — « الرّومنطيقيّة والكلاسيكيّة »** · **محمّد غنيمي هلال** · « الرّومانتيكيّة », ط. دار العودة بيروت 1986, ص 11–19 · **p.8–10**. Note du manuel : l'auteur emploie le terme « الرّومنتيكيّة », remplacé ici par « الرّومنطيقيّة » « باعتباره المصطلح الأجرى اليوم والأكثر تداولا ».

- **Situation historique (p.8)**
  - Le classicisme domine l'Europe « منذ القرن السابع عشر حتّى أواخر القرن الثامن عشر », jusqu'à une partie du XIXᵉ dans certains pays. Le romantisme naît « على أنقاضه », après les attaques des écrivains et philosophes « من دعاة التجديد » tout au long du XVIIIᵉ siècle, surtout dans sa seconde moitié.
  - Ces campagnes visent les principes **français** du classicisme, « أوضح ما تكون في الأدب الفرنسيّ » ; de France ils se répandent dans la plupart des littératures d'Europe.
  - Les deux notions ne se sont clarifiées qu'en s'affrontant, « قبيل موت الكلاسيكيّة ».
  - Portée du romantisme :
    > وتُعَدُّ الرومنطيقيّة أهمّ حركة أدبيّة في تاريخ الآداب الأوروبيّة، لأنّها بما اشتملت عليه من مبادئ،  
    > وبما مهّد لها من اتّجاهات في القرن الثامن عشر، قد يسَّرت للإنسان الحصول على حقوقه، إذ مهَّدَت  
    > للثّورات وعاصرتها،ثمّ كانت خطوة في سبيل نشأة المذاهب الأدبيّة المختلفة فيما بعد. وكانت المبادئ  
    > الرّومنطيقيّة في جملتها مُعارضة للمبادئ الكلاسيكيّة كما يتّضح ذلك بمقارنتهما في أسسهما العامّة:  
- **Le classicisme : souveraineté de la raison (p.8–9)**
  - « كان للعقل السّلطان المطلق » ⇒ « أدب عقليٌّ ». Il ne manque pourtant ni de sentiments ni d'analyse psychologique, mais « العواطف والمشاعر الكلاسيكيّة كانت خاضعة كلّ الخضوع للعقل » : les pensées passent « في مجال التفكير لتُصَفَّى وتُهَذَّبَ حتّى تخرُجَ منطقيَّةً هادئةً غير مشبوبة ».
  - Le poète ne note que « ما هو عامّ مُشترَكٌ بين الناس » ; le meilleur livre est celui où chaque lecteur retrouve ses propres idées.
  - **بوالو Boileau** en donne la règle : « فلتبلوا دائما العقل، ولتَستَمَدّ منه وحده مؤلّفاتُكم كلَّ ما لها من رونق وقيمة. »
  - Méfiance envers les passions, « مثار الشّرور والأهواء », et envers l'imagination, « الجانب الخادع في النفس الذي يقود إلى الخطأ والزّلل ».
- **Le romantisme : le cœur à la place de la raison (p.9)**
  > أين هذا من الأدب الرّومنطيقيّ الذي يجحد سلطان العقل، ويتوّج مكانه العاطفة والشعور، ويُسْلِمُ  
  > القياد إلى القلب الذي هو منبع الإلهام والهادي الذي لا يُخطئُ،لأنّه موطن الشّعور ومكان الضّمير.  
  > استمع إلى ألفريد دي موسّيه Alfred de Musset يقول معارضا بوالو، فيما سبق أن ذكرنا له من  
  > شعر: «أوّل مسألة لي هي ألاّ ألقي بَالاً إلى العقل » وينصح صديقا له أن « اقرَعْ باب القلب ففيه وحده  
  > العبقريّة، وفيه الرحمة والعذاب والحبّ، وفيه صخرة صحراء الحياة حيث تنبجس أمواج الألحان يوما  
  > ما إذا مسّتها عصى موسى.» أمّا العقل فقد سبق أن هجاه أحد الشعراء بأنّه « منبع الأخطاء الذي لا  
  > يغيض، والسمّ الذي يُفسد مشاعرنا نحو الطبيعة، ويقتل الحقيقة التي منبعها القلب...أيّها العقل إنّما  
  > أنت فتنة، قد يُعجَبُ بك الناسُ ولكن قلّما يُحبّونك، إذ لا يُؤثّر فينا إلاّ ما يوحي به القلبُ ».  
- **La vérité classique (p.9)** : recherche de « الحقيقة في معناها العامّ الذي يتعرّف عليه الناس جميعا » ; littérature « معتدل » (« العقل الكامل يأبى كلّ تطرّف »), « ولا مكان فيه للحالات الشّاذة و لا للغايات غير المعقولة ». Boileau : « لا شيء أجمل من الحقيقة، وهي وحدها أهل لأن تُحبَّ، ويجب أن تسيطر في كلّ شيء، حتّى في الخرافات ».
- **La vérité romantique (p.9–10)**
  - « الرّومنطيقيّون رائدهم القلب، وغايتهم البحث عن مواطن الجمال. والجمال وحده عندهم مرآة الحقيقة التي ينشدون ». Musset, contre Boileau : « لا حقيقة سوى الجمال، ولا جمال بدون حقيقة. »
  - Conséquences : ils chantent « جمال النّفوس عظيمة كانت أم وضيعة » ; la pitié pour « الجنس البشريّ كلّه » et pour « ضحايا المجتمع » ; l'attaque des règles établies ; l'éloge de la vie simple des « الطبقات البسيطة », face à l'aristocratie.
  - Le lien à la réalité est celui du « الحالم المتحرّر من حقائق المجتمع » :
    > هاديَ له فيه سوى القلب والعاطفة « فالصّور والأخيلة الأصيلة التي تستخدمها لغة الأحلام ولغة التنبّؤ  
    > الشعريّ توجد في الطبيعة التي تُحيط بنا، والتي تظهر كأنّها عالم من أحلام مُجسّمة، أو لغة نبويّة  
    > تتجلّى رموزها الهيروغليفيّة موجودات وصورا » فالحقيقة التي ينشدها الرّومنطيقيّ ذات طابع ذاتيّ،  
    > أسيرة لخيال الكاتب وعاطفته المشبوبة وتتبدّى في ثوب جديد ثائر.  
- **مراكز الاهتمام (p.10)** : منزلة العقل من الأدب الكلاسيكيّ · القلب بديل عن العقل في المنظومة الرّومنطيقيّة · صورة الحقيقة بين الكلاسيكيّة والرّومنطيقيّة.
- *Image p.10* : « لوحة «الفجر» 1865 للرسّام الرّومنطيقي الأمريكي «فريديريك» Frederick ».

| | الكلاسيكيّة | الرّومنطيقيّة |
|---|---|---|
| مصدر الأدب | العقل، « السّلطان المطلق » | القلب، « منبع الإلهام والهادي الذي لا يُخطئُ » |
| العاطفة | خاضعة للعقل، مهذّبة، هادئة | متوَّجة مكان العقل، مشبوبة |
| الخيال | « الجانب الخادع في النفس » | صور لغة الأحلام و« لغة التنبّؤ الشعريّ » |
| الحقيقة | عامّة، يتعرّف عليها الناس جميعا | ذات طابع ذاتيّ، مرآتها الجمال |
| المجتمع | احترام التقاليد والعادات | مهاجمة القواعد، إنصاف الضّحايا |

*(Tableau : mise en ordre des seuls éléments du texte p.8–10.)*

**نصّ تمهيديّ 2 — « نشأة الرّابطة القلميّة »** · **د. محمّد قوبعة** · « الرّومنطيقيّة ومنابع الحداثة في الشّعر العربيّ (الرّابطة القلميّة أنموذجا) », كليّة الآداب منّوبة 2000, ص 53–61 · **p.11–14**.

- **Des associations avant la Râbita (p.11)** : fonder des جمعيّات était « أمرا معروفا مألوفا » chez les émigrés arabes, pour la plupart « السّوريّين », afin d'échanger des nouvelles du pays et de régler des affaires sociales ou politiques. Deux exemples :
  - 1907 : « الجمعيّة السّوريّة المتّحدة », New York ;
  - 1911 : « الحلقة الذهبيّة », à l'appel de جبران rentré de Paris à Boston (novembre 1910) : relever la littérature arabe **et** délivrer des pays du Proche-Orient de la domination ottomane ; ses membres sont « الحرّاس ».
- **Un besoin propre aux lettrés (p.11)** : leur besoin d'une « جمعيّة أدبيّة » était « أشدّ ». Source : « سبعون » de **نعيمة**. Dès 1913, avec le premier numéro d'« الفنون », il se sent membre du groupe et l'exhorte au combat :
  > «فلنخضها واثقين من قوّة سلاحنا. وسلاحنا هو الإيمان بقدسيّة الكلمة. وتنزيهها عن التبذّل والتدجيل  
  > والتمرّغ على أقدام الأصنام، وتكريسها لخدمة الحقّ والعدل والذّوق الرّفيع».  
- **Trois conceptions de l'association (p.12)** : action politique pour « تحرير البلاد » + littéraire pour « نشر عقيدة » ; « جمعيّة مهنيّة » proche du syndicat, « تصون حقوق الأدباء » ; réunion en un même lieu, New York, autour de principes communs :
  > - بالرّغبة في بعث الأدب من وهدته والعمل على الترجمة والسّعي إلى تمييز لباب الأدب من قشوره،  
  - Lettres : جبران à نعيمة en 1919 (« تكون «الزنبرك» وراء كلّ حركة ») ; نسيب عريضة l'appelle à « بابل القرن العشرين ».
  - Conclusion : l'idée est là « منذ بداية العقد الثّاني من القرن العشرين ».
- **Conditions objectives (p.12)** : un mouvement littéraire affermi dans « المهجر الشّماليّ » ; **six imprimeries arabes** aux États-Unis, qui tirent surtout journaux et revues, ouverts aux textes littéraires ; la guerre a fait disparaître « الفنون », et les efforts de نعيمة, جبران et عريضة pour la relancer n'ont pas abouti.
- **Un aboutissement, non un événement soudain (p.13)** :
  > إنّ اهتمامنا بنشأة «الرّابطة القلميّة» وإطالة الحديث في ذلك نابع من حرصنا على ألاّ تُعتبر تلك النّشأة  
  > حدثا متميّزا مفاجئا،بل أن نرى في ذلك تتويجا لحركة أدبيّة عرفت مخاضا طويلا لعلّه لم يكن إلاّ عسيرا  
  > فهي أوّل حركة أدبيّة سعى أصحابها إلى أن يقيموها على أسس متجانسة بعد أن أجالوا النّظر وأطالوا  
  > التفكير في رسم الخطوط الكبرى التي يتّفقون حولها، وإن احتفظ كلّ منهم ببعض المميّزات الخاصّة به.  
  > فكانت نتاج لقاء فكريّ ومخاض أدبيّ وفنّيّ جمع بين أعضائها سنين،فقد كانت علاقة نسيب عريضة  
  - Liens anciens : عريضة et نعيمة, camarades à l'école russe de Nazareth ; نعيمة et عبد المسيح حدّاد, automne 1904 ; نعيمة et رشيد أيّوب, tous deux de بسكنتا ; جبران et نعيمة, 1913 ; **أبو ماضي** rejoint le groupe en **1916**, année de son arrivée à New York et de son entrée à « مرآة الغرب ».
- **Les buts (p.13)** : sortir la création « عمّا خَلُقَ من المعنى والمبنى » vers des valeurs artistiques et des contenus peu répandus alors dans le pays d'origine. Témoignage de نعيمة (« التجدي! » [sic] pour « التجديد! ») :
  > الشاهد لما له من دلالة على ما نحن بصدد الخوض فيه:«التجدي! تلك هي الخميرة التي راحت تفعل  
  > فعل السّحر في قلوب حفنة من الرّجال جمعتهم ظروف غريبة في ديار غريبة، وأوقدت الحياة في صدر  
  > كلّ منهم جذوة الإيمان بالحرف وقدرته الخارقة على الخلق والإبداع. ولو شاء أيّ الناس أن يُحلّل تلك  
  > الظّروف لما استطاع.فهي قد تبدو لبعضهم كما لو كانت ظروفا اعتباطيّة،عمياء،لا تنطوي على أيّ  
  > توجيه أو تخطيط. وقد تبدو للقليل نتيجة حتميّة لأسباب ظاهرة أو خفيّة،أو استجابة عفويّة لحاجات  
  > في نفوس أولئك الرّجال، ونفوس الآلاف من الذين كان عليهم أن ينقلوا الخميرة الجديدة إلى قلوبهم  
  > وأفكارهم».  
  - La résistance rencontrée a elle-même soudé le groupe, conscient de porter « رسالة جديدة إلى العالم العربيّ ».
- **Un mouvement défensif (p.14)** : défense du moi face au « العالم الجديد » qui cherche à l'absorber, et face à des conceptions littéraires à renouveler :
  > الأدباء أيضا في مواجهتهم لمفاهيم في الأدب وجب تجديدها،وهو ما عبّر عنه نعيمة بقوله: « ودار  
  > الحديث عن الأدب وعمّا يُمكن للأدباء السّوريّين في المهجر القيام به لبثّ روح جديدة نشيطة في  
  > جسم الأدب العربيّ وانتشاله من وهدة الخمول والتقليد إلى حيث يُصبح قوّةً فعّالة في حياة الأمّة،  
  > ورأى أحدهم أن تكون لأدباء المهجر رابطة تضمّ قواهم وتوحّد مسعاهم في سبيل اللّغة العربيّة وآدابها ».  
- **مراكز الاهتمام (p.14)** : تكوين الرابطة القلميّة تعبير عن حاجة إلى التجديد آمن بها المهجريّون · عوامل نشأة الرّابطة القلميّة · أهداف جماعة الرّابطة القلميّة.
- *Image p.14* : « عاصفة ثلج في البحر », de l'Allemand فريديريش (Friedrich, 1774–1840).

**نصّ تمهيديّ 3 — « حركة أبوللّو أو الحداثة النظريّة »** · **أدونيس (علي أحمد سعيد)** · « الثّابت والمتحوّل : صدمة الحداثة », الجزء الثالث, دار العودة بيروت, ط 4, 1983, ص 112–119 · **p.15–16**.

- Point de départ : la préface de **إبراهيم ناجي** au recueil d'**أبي شادي**, « أطياف الرّبيع » (**1933**). Les cinq traits d'أبوللّو, « مجلّةً وجماعة » (texte entier) :
  > 1- أبوللّو « مدرسة » خلقها أبو شادي، فأخرج « إلى النّور شعراء كانوا بغير حقّ في الظلمات،  
  > ووسّع أفق الشّعر العربيّ، وخرج به عن قيود أثقلته وقعدت به أجيالا طوالا ».  
  > 2- هذه المدرسة « في اتّصالها بالأدب العالميّ، ومتابعتها للتيّارات الفكريّة الجديدة، وفي إيمانها  
  > برسالتها كمجدّدة للشّعر العربيّ وسّعت أغراضه، وحدّدت وظيفته كعمل إنسانيّ شامل ».  
  > 3 - تمثّل هذه المدرسة « طلاقة الفنّ، كما تمثّل التجاوب الفنيّ بين أعضائها. وهما الرّكنان الأصيلان  
  > لروعة الحياة الفنيّة التي هي عمود الشعر الحيّ في أيّة أمّة، ومآل مثل هذه الحركة أن تنهض بالشّعر  
  > العربيّ في غير حدود ».  
  > 4 - خليل مطران هو الذي وضع الحجر الأوّل في بناء هذه المدرسة: « إنّنا مدينون لخليل مطران  
  > بكثير من التوجيهات في شعرنا العصريّ، هو وضع البذور وفتح أعيننا على النّور...المدرسة الحديثة  
  > التي يتكلّم بلسانها أبو شادي وحسن الصيرفيّ وصالح جودت وأبو القاسم الشّابيّ وغيرهم، وهي  
  > رجع الصّدى لذلك الصّوت البعيد الذي ردّده مطران في غير ضجّة ولا ادّعاء...ونحن إنّما زدنا على  
  > ذلك بما عرفنا من مطالعاته المتعدّدة، وساعدنا على ذلك عرفاننا باللّغات المتباينة التي أوقفتنا على  
  > التيّارات الجديدة للآداب والفنون ».  
  > 5 - وهكذا فإنّ أعظم أثر لهذه المدرسة، كما يقول أبو شادي، « إنّما جاء عن طريق التحرّر الفنيّ  
  > والطلاقة البيانيّة، والاعتزاز بالشخصيّة الأدبيّة المستقلّة والجرأة على الابتداع مع التمكّن من وسائله،  
  > لا عن طريق المجاراة للقديم المطروق، والعبوديّة ».  
- Les traits artistiques du mouvement, d'après la production et les opinions de ses poètes (texte entier, p.15–16) :
  > 1- الوجدانيّة، وهي من المظاهر التي رافقها القلق، وبساطة التناول، والنّزعة الإنسانيّة، والاهتمام  
  > بالأشياء البسيطة الأليفة.  
  > 2- هذه الانحياز للطبيعة لا من حيث هي مناظر ومشاهد، بل من حيث أنّها تختزن الأسرار أو  
  > المجهول. ومن هنا انحيازهم للخيال والتأمّل مع شيء من الصّوفيّة ومن الرّمزيّة الفكريّة أو الفلسفيّة.  
  > 3 - ازدواج القافية في قصيدة من بحر واحد، والتنويع في القافية والبحور(الشعر الحرّ) في القصيدة  
  > الواحدة، والتحرّر أحيانا من القافية (الشعر المرسل)، واعتبار الشعر الذي لا قافية له ولا وزن، شعرا  
  > (الشعر المنثور).  
  > 4 -التوكيد على وحدة القصيدة، وعلى « وحدة الشاعر نفسه وشخصيته ومذهبه الفنيّ والموضوعيّ ».  
  > 5 - الاتّجاه نحو الشعر القصصيّ والمسرحيّ، وما سمَّوهُ بشعر الخواطر، والتأثّر بالعلم.  
  > 6 - الحريّة الكاملة للشّاعر أن يُجدّد ما شاء، كما يُعبّر الشّابيّ « في أسلوبه وطريقته في التفكير  
  > والعاطفة والخيال » وفي أن « يستلهم ما يشاء من كلّ هذا التراث المعنويّ العظيم الذي يشمل ما  
  > ادّخرته الإنسانيّة من فنّ وفلسفة ورأي [ودين، لا فرقَ في ذلك بين ما كان منه عربيّا أو أجنبيّا »  
  > [مقدّمة الشّابيّ لمجموعة أبي شادي « الينبوع »] .  
  > 7 - ومع هذا كلّه يقول الشابيّ في المقدّمة نفسها إنّ مدرسة أبوللّو، لم تُصبح مذهبا واضح الحدود  
  > والمعالم، ولكنّها ما زالت ثورة مشبوبة وإيمانا قويّا عميقا، ثورة في سبيل حرّيّة الشّعر وكماله، وإيمانا  
  > بسموّ الغاية وجلال المبدأ...أجل هي ثورة ما زالت تختلط فيها المطامح والميول، وتضطرب فيها  
  > أصول المذاهب اضطراب البذور في حميل السّيل.  
- Bilan :
  > (...) ذهبت حركة أبوللّو في التنظير للشعر الجديد إلى أبعد وأعمق ممّا فعلت جماعة الدّيوان.  
  > وضمّت إلى جانب خليل مطران، شعراء تنوّعت مواهبهم وثقافتهم، فخلقت وسطا شعريّا ثقافيّا أكثر  
  > غنى واستقصاء. ومن هنا أسهمت إسهاما كبيرا في تجاوز شعر « النهضة »، بخاصّة، والسّلفيّة الشعريّة،  
  > بعامّة، وفي التمهيد لنشوء بنية جديدة للقصيدة، ومفهوم جديد للشّعر.  
- **مراكز الاهتمام (p.16)** : حركة أبوللّو وهاجس النّهوض بالشّعر العربيّ · ما حمله إنتاج الجماعة من مضامين وجدانيّة وإنسانيّة جديدة · جوانب من تجديد الجماعة في شكل القصيدة العربيّة.

### نصوص مختارة — 1. مفهوم الأدب ومنزلة الشّاعر (textes 1–8, p.17–51)

*Page d'image p.19* : portrait de **جبران خليل جبران (1883–1931)**, avec cette parole du « النبيّ » :
> «لا يستطيع إنسان أن يكشف لك عن شيء إلاّ إذا كان غافيا في فجر معرفتك، المُعلّم الذي يمشي في ظلّ  
> المعبد بين مُريديه لا يُعطي من حكمته، بل من إيمانه و محبّته، فإن كان قد أوتي الحكمة حقّا، فإنّه لا يدعك  
> تلج باب حكمته، بل يقودُك إلى عتبة فكرك أنت».  

**Texte 1 — « الشّاعر »** · **جبران خليل جبران** · prose poétique · « دمعة وابتسامة », ص 166–167, مؤسّسة نوفل, الطبعة الثانية, بيروت 1984 · **p.20–22**.

- `تمهيد` :
  > يتّفق كلّ الكتّاب الرّومنطيقيّين على تنزيه الشّاعر عن الطّمع والشرّ واعتبروه نبيّا يحمل رسالة تبشّر بمستقبل  
  > أفضل لبني الإنسان. غير أنّ اختلاف القيم بين الشّاعر وبقيّة النّاس يدفعه إلى الشّعور بالغربة بينهم لأنّهم  
  > لا يملكون خياله وقدرته على الحكم والتصوّر.  
- Texte entier (p.20) :
  > حلقة تصل بين هذا العالم والآتي.منهل عذب تستقي منه النّفوس العطشى.شجرة مغروسة على  
  > ضفّة نهر الجمال ذات ثمار يانعة تطلبها القلوب الجائعة.بلبل يتنقّل على أغصان الكلام وينشد أنغاما  
  > تملأ خلايا الجوارح₁ لطفا ورقّة.غيمة بيضاء تظهر فوق خطّ الشّفق ثمّ تتعاظم وتتصاعد حتّى تملأ وجه  
  > السّماء وتنسكب لتروي أزهار حقل الحياة.ملك بعثته الآلهة ليعلّم النّاس الإلهيّات. نور ساطع لا تغلبه  
  > ظلمة و لا يخفيه مكيال، ملأته زيتا عشتروت* إلهة الحبّ وأشعله أبولون* إله الموسيقى.  
  > وحيد يرتدي البساطة ويتغذّى اللّطف ويجلس على أحضان الطبيعة ليتعلّم الابتداع₂ ويسهر  
  > في سكينة اللّيل منتظرا هبوط الرّوح. زرّاع يبذر حبّات قلبه في رياض الشّواعر، فتنبت زرعا خصيبا  
  > تستغلّه الإنسانيّة وتتغذّى به.  
  > هذا هو الشّاعر الذي تجهله الناس في حياته وتعرفه عندما يودّع هذا العالم ويعود إلى موطنه  
  > العلويّ. هذا الذي لا يطلب من البشر إلاّ ابتسامة صغيرة والذي تتصاعد أنفاسه وتملأ الفضاء أشباحا  
  > حيّة جميلة والنّاس تبخل عليه بالخبز والمأوى فإلى متى أيّها الإنسان، إلى متى أيّها الكون تقيم من الفخر  
  > بيوتا للألى جبلوا أديم التراب بالدّماء، وتُعرضُ بتهامل عن الذين يهبونك من محاسن أنفاسهم سلاما  
  > ووداعة ؟ وحتّيم تعظّم القتلة والذين حنوا الرّقاب بنير الاستعباد وتتناسى رجالا يسكبون نور الأحداق  
  > في ظلمة اللّيل ليعلّموك أن ترى بهاء النّهار ويصرفون العمر بين مخالب الشقاء كي لا تفوتك لذّة  
  > السّعادة ؟  
  > وأنتم أيّها الشّعراء، يا حياة هذه الحياة قد تغلّبتم على الأجيال قسرا عن قساوات الأجيال، وفزتم  
  > بأكاليل₃ الغار غصبا عن أشواك الغرور، وملكتم في القلوب وليس لمُلككم نهاية وانقضاء، يا أيّها  
  > الشّعراء.  
  - Marche du texte : trois paragraphes de définition et de portrait, puis l'apostrophe finale « وأنتم أيّها الشّعراء ». La graphie « وحتّيم » est imprimée ainsi [sic].
- `اعرف، الأعلام` :
  > * جبران خليل جبران : (1883-1931). وُلد في بشرّي بلبنان.وفي الثانية عشرة من عمره هاجر صحبة عائلته  
  > إلى بوسطن بالولايات المتّحدة الأمريكيّة.وقد بدأ في تلك الفترة بالكتابة باللّغة  
  > الأنجليزيّة متأثّرا ببعض ما قرأ في صباه.عاد إلى بيروت سنة 1898 ليلتحق بمدرسة الحكمة  
  > وفيها تعلّم العربيّة والفرنسيّة فاتّسعت دائرة مطالعاته لتمسّ الميثولوجيا والشّعر الغنائيّ  
  > والأناجيل. بدأ في نشر مقالاته في جريدة المهاجر. في سنة 1905 صدر له في نيويورك  
  > كتابه الأوّل«الموسيقى» ثم صدر كتابه الثاني «عرائس المروج» سنة 1906 أمّا كتابه  
  > الثّالث «الأرواح المتمرّدة» فقد صدر سنة 1908 وقد صحبت كتاباته هذه ردود فعل  
  > عنيفة خاصّة من قبل المحافظين في مصر والعالم العربيّ. أصدر سنة 1913 «الأجنحة  
  > المتكسّرة» أثرا احتفت به السّاحة الأدبيّة العربيّة احتفاء ساهم في التعريف أكثر بجبران  
  > وأدبه.وبعدها عمل صحبة نسيب عريضة في إصدار مجلّة«الفنون» بعد عودة أمين  
  > الغريب إلى لبنان. وفي سنة 1920 تأسّست حول مجلّة «السّائح» جمعيّة «الرّابطة  
  > القلميّة» التي ترأّسها جبران.وفي سنة 1922 أصدر أعظم أعماله على الإطلاق: «كتاب  
  > النبيّ» وهو الكتاب الذي ضمن له الشهرة في الولايات المتّحدة الأمريكيّة  
  > وخارجها.توفّي جبران يوم 05 أفريل 1931 ودفن في بشرّي مسقط رأسه في لبنان.  
  > * عشتروت   : إلهة الحبّ والخصب والجمال عند الفينيقيّين،أعادت الحياة إلى أدونيس بعد أن قتله خنزير  
  > برّيّ.هي عشتار عند سكّان ما بين النّهرين وأفروديت اليونان وفينوس الرّومان.  
  > * أبولون   : إله النّور والفنون والجمال عند اليونان وكان له معبد في دلفى اشتهر كمركز للعرافة والتكهّن.  
- `اعرف، الشرح` :
  > 1 - الجوارح : مفردها جارحة وهي العضو من الإنسان ولا سيما اليد لأنّها تكتسب.والجوارح من  
  > الطّير المفترسة كالباز.  
  > 2 - الابتداع   : ( ب،د،ع ) مصدر مشتقّ من فعل اِبْتَدَعَ. وبدَع بدْعا الشيء اخترعه وصنعه لا على  
  > مثال والابتداع عند الحكماء إيجاد شيء غير مسبوق بمادّة ولا زمان.  
  > 3 - الأكاليل   : ( ك،ل،ل ) جمع إكليل ويقال أكلّة وأكاليل:التاج.والإكليل شبه عصابة تزيّن بالجواهر  
  > وقد كان القدامى من الإغريق والرّومان يعقدون للمنتصر في الحروب إكليلا من أغصان  
  > الزّيتون.  
- `فكّك` :
  > تدرّج الخطاب في النصّ من الخبر إلى الإنشاء:حدّد مواطن هذا التدرّج وأشكاله مبيّنا أثرها في تركيبة النصّ.  
- `حلّل` :
  > 1 - اعتمد جبران في تعريفه الشّاعر الجملة الاسمية قالبا تركيبيّا: تتبّع هذه الجمل راصدا أشكالها التركيبيّة  
  > مبيّنا ملامح الصّورة التي رسمها جبران للشّاعر.  
  > 2 - أقيمت صورة الشّاعر على التقابل بينه وبين النّاس:استخرج في واديين صورة كلّ طرف من طرفي هذه  
  > المقابلة .ماذا تستخلص من هذه المقابلة ؟  
  > 3 - زخر النصّ بطاقة شعريّة تجعله مجسّدا لنوع جديد من أنواع الكتابة يجمع الشّعر إلى النّثر:استخرج من  
  > النصّ الأساليب التي حقّقت زيجة الشّعر بالنّثر مبرزا أثرها في الكشف عن منزلة الشّاعر من تفكير  
  > جبران خليل جبران وأدبه.  
- `قوّم` :
  > - أغرق الرّومنطيقيّون في تأليه الشّاعر وردّه إلى عالم مثاليّ ينأى عن عالم النّاس: ما هي أبرز آثار هذا الموقف ؟  
  > - هل تشاطر الرّومنطيقيّين نظرتهم هذه ؟ ادعم مواقفك بما تراه مناسبا من الحجج.  
- `توسّع` :
  > 1 - سمّى جبران الشّاعر تسميات متنوّعة من خلال ما ابتدأ به جمل النصّ الأولى فهو حلقة ومنهل وشجرة  
  > وغيمة...إلخ :اُدرس عناصر المعجم الذي اعتمده جبران في التعريف بالشّاعر وحلّل ملامح التدرّج فيه  
  > لتستخلص منها تعريفاً مخصوصا للشّاعر.  
  > 2 - ابحث عن تعريف الشاعر في الثقافة النقديّة العربيّة القديمة وقارنه بهذا التعريف الذي سنّه جبران.  
- `إضاءات` :
  > «وأنتم أيّها الشّعراء، يا حياة هذه الحياة قد تغلّبتم على الأجيال قسرا عن قساوات الأجيال، وفزتم بأكاليل  
  > الغار غصبا عن أشواك الغرور، وملكتم في القلوب وليس لمُلككم نهاية وانقضاء، يا أيّها الشّعراء.»  
  > رغم انتساب هذا المقطع أجناسيّا إلى النّثر - شأنه في ذلك شأن النصّ كلّه - فإنّه لم يخل من نَفَسٍ شعريّ تجلّى  
  > من خلال طرائق إجراء المجاز ( يا حياة هذه الحياة - أشواك الغرور - ملكتم في القلوب) كما لاحَ هذا النّفس  
  > الشعريُّ عبر هيمنة صيغ مختلفة من الترديد على الخطاب يُمكن إدراكها من خلال :  
  > - انفتاح المقطع بالنّداء وانغلاقه به (أيّها الشّعراء)،  
  > - التكرار ( حياة - حياة ، الأجيال - الأجيال ، ملكتم - ملك )،  
  > - الجناس ( الغار- الغرور).  
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 76–80, دار نوفل, ط 15, 1991 : qu'est-ce que la poésie ?
  - Constat : « وفرة «النظّامين» وقلّة الشّعراء » ; aucune définition n'embrasse la poésie, « لأنّ الشّعر غير محدود ». Les définitions tournent autour de deux points : la forme (تركيب، عبارات، قوافٍ، أوزان) et la « قوّة حيويّة، قوّة مُبدعة ». La vérité : « بل هو كلاهما ». Puis la définition (la première ligne commence en fin de phrase) :
  > الثّاني فقط،بل هو كلاهما.الشّعر هو غلبة النّور على الظّلمة،والحقّ على الباطل.هو ترنيمة البلبل ونوح  
  > الوُرق.وخرير الجدول وقصف الرّعد.هو ابتسامة الطفل ودمعة الثّكلى،وتورّد وجنة العذراء وتجعّد وجه  
  > الشّيخ.هو جمال البقاء وبقاء الجمال.الشّعر لذّة التمتّع بالحياة،والرّعشة أمام الموت.(...)وبالإجمال فالشّعر  
  > هو الحياة باكية وضاحكة،وناطقة وصامتة، ومولولة ومهلّلة،وشاكية ومُسبّحة، ومقبلة ومدبرة.(...) سيبقى  
  > الشّعر حاجة من حاجات[ الإنسان ] الرّوحيّة لأنّه في الشّعر يجسّم أحلامه عن الجمال والعدل والحقّ  

*Page d'image p.23* : portrait de **إيليا أبو ماضي (1889–1957)**, jugé par ميخائيل نعيمة :
> «لقد استحال أبو ماضي من شاعر قصاراه أن يُجيد تقليد القدماء إلى شاعر يغمس قلمه في قلبه وإلى  
> مفكّر يتفقّد زوايا نفسه وما فيها من خبايا، ويعرف كيف يقترب من الحياة بعين الشّاعر وفكر  
> الفيلسوف. فلا يذهب بعيدا في التفتيش عن موضوعاته، فهي موفورة في نفسه وفي كلّ ما حواليه».  

**Texte 2 — « الشّاعر »** · **إيليا أبو ماضي** · mètre **(من الرّمل)** · **14 vers + 5 أشطار مفردة** · « الديوان », ص 750, دار العودة, بيروت 1989 · **p.24–26**.

- `تمهيد` :
  > يتواتر في أدب الرّومنطيقيين الحديث عن الشاعر ونبوّته تواترا ارتقى بمنزلة الشّاعر إلى مراتب معرفيّة صار  
  > معها مالكا للحقيقة تمّ اصطفاؤه لصونها وإبلاغها. وقد استغلّ العديد من الشعراء ما يعرض لهم من  
  > مقامات الإنشاء لتمرير هذه الصّورة ومن بينهم إيليا أبو ماضي الذي أهدى هذه القصيدة إلى روح خليل  
  > مطران * ليجعلها فرصة للحديث عن الشاعر و الشّعر بلسان الشّعر.  
- Poème (p.24). Le manuel n'imprime aucun numéro de vers ; il détache **six strophes de longueur inégale**, chacune fermée par un demi-vers isolé et centré, sauf la deuxième :
  - *Strophe 1 — 3 vers + un demi-vers isolé :*
  > عِنْدَمَا أَبْدَعَ هَذَا الكَوْنَ ربُّ العَالَمِينَا — وَ رَأَى كُلَّ الذِي فِيهِ جَمِيلاً وَ ثَمِينَا  
  > خَلَقَ الشَّاعِرَ كَيْ يَخْلُقَ للنَّاسِ عُيُونا — تُبْصِرُ الحُسْنَ و تَهْوَاهُ حَرَاكًا وَسُكُونَا  
  > وَزَمَانًا ، وَمَكَانًا،وَشُخُوصًا وَشُؤُونَا — فَارْتَقَى الخَلْقُ وَ كَانُوا قَبْلَهُ لاَ يَرْتَقُونَا  
  > وَاسْتَمَرَّ الحُسْنُ فِي الدُّنْيَا وَدَامَ الحُبُّ فِينَا  
  - *Strophe 2 — 3 vers :*
  > إِنَّهُ رُوحٌ كَرِيمٌ لَبِسَ الطِّينَ المَهِينَا₁ — وَنبِيٌّ بَهَرَ الخَلْقَ وَمَا أَعْلَنَ دِينَا  
  > يلمَحُ النّجْمَ خَفِيًّا، وَيَرَى العِطْرَ دَفِينًا — ويُرِينَا الطُّهْرَ حَتَّى فِي الجُنَاةِ الآثِمِينَا  
  > وَيُحِسّ الفَرَحَ الأَسْمَى جَريحًا أَوْ طَعِينَا — كُلَّمَا شَاعَتْ دِمَاهُ أمَلاً فِي البَائِسِينَا  
  - *Strophe 3 — 2 vers + un demi-vers isolé :*
  > مَنْ سِواهُ ثائرٌ فيه وَقَارُ النَّاسِكِينَا — مَنْ سِواه عَابِدٌ فِيهِ جُنُونُ الثَّائِرِينَا  
  > مَنْ سِواهُ عَانَقَ اللَّهَ يَقِينًا لاَ ظُنُونَا — مَنْ تُرَى إِلاَّهُ يَحْيَا نَغَمَاتٍ وَلُحُونَا  
  > مَنْ تُرى إلاّه يُفْنِي ذَاتَهُ فِي الآخَرِينَا  
  - *Strophe 4 — 4 vers + un demi-vers isolé :*
  > لَوْ أَبَى اللَّهُ عَلَيْنَا وَعَلَيْه أَنْ يَكُونَا — عَادَتْ الأَرْضُ وِهَادًا شَاحِبَاتٍ وَ حُزُونَا₂  
  > تَرْتَدي الوَحْشَةَ₃ والهَوْلَ ضَبَابًا ودُجُونَا — وَأَقَاحِيهَا هَشِيمًا لاَ أَرِيجًا و فُتُونَا  
  > وَسَوَاقِيهَا سَرَابًا هَازِئًا بالظّامِئِينَا — وشَوادِيهَا دُمًى خَرْسَاءَ تُؤْذِي النَّاظِرِينَا  
  > وَاسْتَفَاقَ الجَدْوَلُ الحَالِمُ غَيْظًا وَجُنُونَا — وَاسْتَوَى النَّهْرُ عَلَى وَجْهِ الثَّرى جُرْحًا ثَخِينَا₄  
  > وَ انْطَوَتْ دُنْيَا الرُّؤَى فِيهَا وَمَاتَ الحَالِمُونَا  
  - *Strophe 5 — 1 vers + un demi-vers isolé :*
  > إِي وَربِّي لَوْ مَضَى الشَّاعِرُ عَنَّا لَشَقِينَا — ولَعِشْنَا بَعْدَهُ فِي غُصَصٍ لاَ يَنْتَهِينَا  
  > وَلأَمْسَى اللَّهُ مِثْلَ النَّاسِ مَغْمُومًا حَزِينَا!  
  - *Strophe 6 — 1 vers + un demi-vers isolé (« وَسَيْحَيا » [sic]) :*
  > زَعَمُوا وَلَّى وَلَنْ يَرْجِعَ...وَيْحَ الجَاهِلِينَا — لَمْ يَمُتْ مَنْ كَانَ لِلَّهِ خَلِيلاً وَخَدِينَا₅  
  > عَاشَ حِينًا وَسَيْحَيا بَعْدَمَا غَابَ قُرونا  
- `اعرف، الأعلام` :
  > - إيليا أبو ماضي : ( 1889-1957) وُلد في قرية المحيدثة بلبنان وقد هاجر أوّل أمره إلى مصر سنة 1900 وانبرى  
  > يقرض الشّعر وهو ما يزال صبيّا. وفي سنة 1911 هاجر إلى الولايات المتحدة الأمريكيّة  
  > والتقى هناك بجمع من الأدباء المهاجرين وكان هذا اللّقاء فرصة لعقد جلسات أدبيّة  
  > ونقديّة ساهمت في بلورة مشروع الرّابطة القلميّة فتحوّلت تجربة إيليا الشعريّة من تجربة  
  > وفيّة للقصيدة التقليديّة في تلويناتها المختلفة إلى تجربة جديدة عانقت الرّومنطيقيّة  
  > مذهبا.يُعتبر إيليا أبو ماضي من أغزر جماعة الرّابطة القلميّة إنتاجا إذ أصدر فضلا عمّا كتب  
  > من مقالات عددا من المجموعات الشعريّة تنطق بتطوّر تجربته الفنيّة وهذه المجموعات هي:  
  > * تذكار الماضي وهي أوّل مجموعاته الشعريّة أصدرها في مصر سنة 1911 وقد كان فيها  
  > غارقا في التقليد واجترار القديم  
  > * ديوان أبي ماضي وهي ثاني مجموعاته نُشر سنة 1919 وفي هذه المجموعة تمازج القديم  
  > بالجديد في شعر أبي ماضي  
  > * الجداول وهي ثالث مجموعاته نُشرت بنيويورك سنة 1927 وفيها لاح جليّا انتساب أبي  
  > ماضي إلى خطّ شعريّ جديد دعت إليه الرّابطة القلميّة سبيلا لتجديد الأدب العربيّ  
  > وجعله أقرب ما يكون إلى ذات الإنسان.  
  > * الخمائل وقد صدرت هذه المجموعة سنة 1940  
  > * خليل مطران: (1871-1949) شاعر و أديب لبنانيّ. ولد في بَعَلْبَكْ.هاجر إلى مصر .لُقّب  
  > بشاعر القطريْن. كان راقي الخيال بديع التصوير من أشعر قصائده ز الأسد الباكيس له ديوان  
  > يُعرف بسديوان الخليلس وفيه برز انتماؤه إلى التيّار الرّومنطيقيّ في الأدب العربيّ الحديث.  
  - « ز الأسد الباكيس » et « بسديوان الخليلس » sont imprimés ainsi [sic] : guillemets ratés autour de « الأسد الباكي » et « ديوان الخليل ».
- `اعرف، الشرح` :
  > 1 - المَهين : (ه،و،ن) اسم مفعول من هان.وهان الأمرُ:خفّ ويسُر. أهان وهوّنه واستهان به وتهاون  
  > به : استخفَّ به.والمهانة الحقارة والذُلُّ والضّعف.  
  > 2 - حزونا : (ح،ز،ن) الحَزْنُ ما غلُظ من الأرض،والجمع حُزُونٌ.  
  > 3 - الوَحْشة : (و،ح،ش) الفَرَقُ (الخوف) من الخَلْوَةِ.  
  > 4 - ثخينا : (ث،خ،ن) صفة مشبّهة من ثَخُنَ الشيء ثُخونة :كثُف وغلُظ وصلُب.  
  > 5 - خدينا : (خ،د،ن) صفة مشبّهة من خدُنَ.الخِدْنُ والخدينُ :الصّديق والصّاحبُ المُحدِّثُ. والخدين :  
  > الذي يُخادنك فيكون معك في كلّ أمر ظاهر وباطن.  
- `فكّك` :
  > خضع النصّ للمقابلة بين حضور الشّاعر وغيابه: اُرصد أثر هذه الثنائيّة في تركيبة النصّ.  
- `حلّل` :
  > 1 - خضع النصّ لهندسة عروضيّة عمادها التفاوت الكميّ بين المقاطع والأبيات:تتبّع مظاهر هذا التفاوت  
  > وحلّله مبيّنا وجوه الطّرافة فيه.  
  > 2 - تتبّع في النصّ صورة الشّاعر وما أُسند إليه من أفعال وبيّن مرجعيّاتها وأثرها في الكشف عن منزلة الشّاعر  
  > عند أبي ماضي.  
  > 3 - ادرس جوانب الإيقاع في النصّ مبرزا أثرها في تشكيل الموقف من الشّاعر.  
  > 4 - في خطاب أبي ماضي نزوع إلى تقديس الشّاعر حدّ تأليهه: فيم يتجلّى ذلك؟ وما دلالاته ؟  
- `قوّم` :
  > 1 - هل يتناسب النصّ والإهداء الذي صُدّر به؟ علّل إجابتك بما تراه مناسبا من الحجج.  
  > 2 - هل من فروق بين صورة الشاعر في هذا النصّ وصورته عند جبران في نصّ «الشّاعر» ؟ ماذا تستخلص  
  > من هذه المقارنة؟  
- `توسّع` :
  > 1 - ورد في لسان العرب لابن منظور التعريف الآتي للشّاعر: «..قائل الشّعر شاعر لأنّه يشعر ما لا يشعر غيره  
  > أي يعلم... وسُمّي شاعرا لفطنته.»  
  > ماذا تستخلص من هذا التعريف المعجميّ؟ وهل تعتبر من خلال ذلك أنّ الرّومنطيقيّين قد صالحوا بين  
  > الشّاعر وصفته الأولى؟  
  > 2 - تنشدّ خاتمة القصيدة إلى مقام قولها ( الإهداء إلى روح خليل مطران ) وتنفصل عنه لتكون ردّا على من  
  > نادوا - بناء على مقولة التطوّر وحاجات العصر- بموت الشّعر والشّاعر: ابن فقرة حجاجيّة تنتصر فيها  
  > لموقف من هذين الموقفين داعما رأيك بما تراه مناسبا من الحجج.  
- `إضاءات` :
  > «لَوْ أَبَى اللَّهُ عَلَيْنَا وَعَلَيْه أَنْ يَكُونَا عَادَتْ الأَرْضُ وِهَادًا شَاحِبَاتٍ وَ حُزُونَا»  
  > قدّم الشاعر في صدر البيت ضمير جمع المتكلّم «نحن» على ضمير الغائب المفرد «هو» الذي يعود علي  
  > الشاعر.ولو قلبنا الترتيب في الصّدر كما يلي:«أبى اللّه عليه وعلينا أن يكونا» ما تغيّر شيء من وزن الصّدر  
  > وهو ما يجعل عمليّة التقديم خيارا نظميّا بيّن من خلاله الشّاعر أن لا متضرّر من فرضيّة عدم خلق الشاّعر  
  > إلاّ بنو الإنسان عامّة وقد تكلّم الشاعر بلسانهم في هذا المقام.  
  > «إِي وَربِّي» إِي من أحرُف الجواب ولا تُستعملُ إلاّ قبل القسم كقوله تعالى ﴿ قُلْ إِي ورَبِّي إنَّهُ لَحَقٌّ ﴾  
  > - يونس الآية 53 - وهي عند النحاة توكيد للقسم تفيد معنى «نعم».  
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 57, دار نوفل, ط 15, 1991 : tout le monde parle de poésie, l'un la divinise, l'autre l'aime, le troisième en compose, le quatrième en vit ; culture savante (معلّقات، موشّحات) et populaire (المعنّى، القرادي، الموّال، العتابا) mêlées. « كلّنا يعشق الشّعر - فصيحا كان أم عاميّا - و لا بدع فنحن من سلالة قوم هم « إذا مات منهم شاعر قام شاعر». »

*Page d'image p.27* : « نحت يجسّد وجه أبي القاسم الشابيّ (1909 - 1934) في مسقط رأسه توزر », et six vers de « صلوات في هيكل الحبّ » :
> فِي فُؤادِي الغَرِيبِ تُخلَقُ أَكْوَانٌ — مِنَ السِّحْرِ ذَاتُ حُسْنٍ فَرِيدِ  
> وَشُمُوسٌ وَضَّاءَةٌ وَنُجُومٌ — تَنْثُرُ النُّورَ فِي فَضَاءٍ مَدِيدِ  
> وَرَبِيعٌ كأَنَّهُ حُلُمُ الشَّاعِرِ — فِي سَكْرَةِ الشَّبَابِ السَّعِيدِ  
> وَرِيَاضٌ لاَ تَعْرِفُ الْحَلَكَ الدَّاجِي — وَلاَ ثَورَةَ الْخَرِيفِ الْعَتِيدِ  
> وَطُيُورٌ سِحْرِيَّةٌ تَتَنَاغَى — بأَنَاشِيدَ حُلْوَةِ التَّغْرِيدِ  
> ... وَحَيَاةٌ شِعْرِيَّةٌ هيَ عِنْدِي — صُورَةٌ مِنْ حَياةِ أَهْلِ الخُلُودِ  

**Texte 3 — « يا شعرُ »** · **أبو القاسم الشّابيّ** · mètre **(من الكامل)** · **22 vers** · « أغاني الحياة », ص 54–62, الدار التونسيّة للنّشر, ط 7, 1985 · **p.28–31**.

- `تمهيد` — citation de **د. محمّد لطفي اليوسفي**, « لحظة المكاشفة الشعريّة عند الشّابيّ », ص 46, in « دراسات في الشعريّة : الشابيّ نموذجا », بيت الحكمة, قرطاج 1988 :
  > «إنّ القراءة الداخليّة لديوان الشّابيّ يُمكنها، مهما كانت متعجّلة، أن تقود إلى ملاحظة ظاهرة أخرى  
  > في غاية الأهميّة، وليست مُتداوَلة عند الشّعراء ومفادها أنّ الشابيّ من الشّعراء القلائل الذين فكّروا في الشّعر  
  > فيما هم يكتبون شعرا. جاء ذلك التفكير في شكل قصائد عديدة نذكر منها تمثيلا : شعري، قلت للشّعر، يا شعر  
  > وهذه الظّاهرة توضّح، صراحة، بأنّ الشّاعر يقف في حضرة الشّعر ويُحاوره في نبرة موغلة في التّحنان.»  
- Poème (la rime change en général d'un vers à l'autre, mais les v.7-8 ont la même, et les v.16-17 aussi ; dans chaque vers, صدر et عجز riment ensemble) :
  > 1- يا شِعْرُ أنتَ فمُ الشُّعُورِ ،وَصَرْخَةُ الرُّوحِ الكَئِيبِ — يَا شِعْرُ أَنْتَ صَدَى نَحِيبِ القَلْبِ وَالصَبِّ الغَرِيب  
  > 2- يا شِعْر أَنْتَ مَدَامِعٌ عَلِقَتْ بِأَهْدَابِ الحَيَاةْ — يَا شِعْرُ أَنْتَ دَمٌ تَفَجَّرَ مِنْ كُلُومِ₁ الكَائِنَاتْ  
  > 3- يَا شِعْرُ قَلْبِي - مِثْلَمَا تَدْرِي - شَقِيٌّ مُظْلِمٌ — فِيهِ الجِرَاحُ النُّجلُ₂ يَقْطُرُ مِنْ مَغَاوِرِهَا الدَّمُ  
  > 4- جَمَدَتْ عَلَى شَفَتَيْهِ أَرْزَاءُ الحَيَاةِ العَابِسَهْ — فَهْوَ التَّعِيسُ يُذِيبُهُ نَوْحُ القُلُوبِ البَائِسَهْ  
  > 5- أَبَدًا يَنُوحُ بِحُرْقَةٍ بَيْنَ الأَمَانِي الهَاوِيَهْ — كَالْبُلْبُلِ الغِرِّيدِ مَا بَيْنَ الأَمَانِي الذَّاوِيَهْ  
  > 6- كَمْ قلت:صَبْرًا يا فؤاد ! ألا تكُفُّ عن النّحيب ؟ — فَإِذَا تَجَلَّدَتِ الْحَيَاةُ تَبَدَّدَتْ شُعَلُ اللَّهِيبْ  
  > 7- يا قلب ! لاَ تَجْزَعْ أَمَامَ تَصَلُّبِ الدَّهْرِ الهَصورْ₃ — فَإِذا صَرَخْتَ توجُّعًا هَزَأَتْ بِصَرْخَتِكَ الدُّهُورْ  
  > 8- ياقلبُ ! لا تَقْنَعْ بِشَوْكِ اليَأْسِ مِنْ بَيْنِ الزُّهُورْ — فَوَرَاءَ أَوْجَاعِ الحَيَاةِ عُذُوبَةُ الأَمَلِ الجَسُورْ  
  > 9- لَكِنَّ قَلْبِي- وَ هْوَ مُخْضَلُّ الجَوَانِبِ بِالدُّموعْ — جَاشَتْ بِهِ الأَحْزَانُ،إِذْ طَفَحَتْ بِهَا تِلْكَ الصُّدُوعْ  
  > 10- يَبْكِي عَلَى الحُلْمِ البَعِيدِ بِلَوْعَةٍ ، لاَ تَنْجَلِي — غَرِدًا،كَصَدَّاحِ الهَواتِفِ فِي الفَلاَ. وَيَقُولُ لِي:  
  > 11- «طَهِّرْ كُلُومَكَ بِالدّمُوعِ ، وَخَلِّهَا وَسَبِيلَهَا — إِنَّ المَدَامِعَ لاَ تُضِيعُ حَقِيرَهَا وَ جَلِيلَهَا  
  > 12- فَمِنَ المَدَامِعِ مَا تَدَفَّعَ جَارِفًا حَسَكَ₄ الحَيَاةْ — يَرْمِي لِهَاوِيَةِ الوُجُودِ بِكُلِّ مَا يَبْنِي الطُّغَاةْ  
  > 13- وَمِنَ المَدَامِعِ مَا تَأَلَّقَ فِي الغَيَاهِبِ كَالنُّجُومْ — وَ مِنَ المَدَامِعِ مَا أَرَاحَ النَّفْسَ مِنْ عِبْءِ الهُمُومْ  
  > 14- فَارْحَمْ تَعَاسَتَهُ ، وَ نُحْ مَعَهُ عَلَى أَحْلاَمِهْ — فَلَقَدْ قَضَى الحُلْمُ البَدِيعُ عَلَى لَظَى آلاَمِهْ»  
  > 15- يَا شِعْرُ يَا وَحْيَ الوُجُودِ الحَيِّ ! يا لُغَةَ المَلاَئِكْ — غَرِّدْ فَأَيَّامِي أَنَا تَبْكِي عَلَى إِيقَاعِ نَايِكْ  
  > 16- رَدِّدْ عَلَى سَمْعِ الدُّجَى أَنَّاتِ قَلْبِي الوَاهِيَهْ — وَاسْكُبْ بِأَجْفَانِ الزُّهُورِ دُمُوعَ قَلْبِي الدَّامِيَهْ  
  > 17- فَلَعَلَّ قَلْبَ اللَّيْلِ أَرْحَمُ بِالقُلُوبِ البَاكِيَهْ — وَلَعَلَّ جَفْنَ الزَّهْرِ أَحْفَظُ للدُّمُوعِ الجَارِيَهْ  
  > 18- يَا شِعْرُ أَنْتَ نَشِيدُ أَمْوَاجِ الخِضَمِّ السَّاحِرَهْ — النَّاصِعَاتِ ،البَاسِمَاتِ،الرَّاقِصَاتِ الطَّاهِرَهْ  
  > 19- السَّافِرَاتِ ،الصَّادِحَاتِ مَعَ الحَيَاةِ إِلَى الأَبَدْ — كَعَرَائِسِ الأَمَلِ الضَّحُوكِ،يَمِسْنَ₅ مَا طَالَ الأَمَدْ  
  > 20- يَا شِعْرُ ! أَنْتَ جَمَالُ أَضْوَاءِ الغُرُوبِ السَّاحِرَهْ — يَا هَمْسَ أَمْوَاجِ المَسَاءِ البَاسِمَاتِ الحَائِرَهْ  
  > 21- يَا نَايَ أَحْلاَمِي الحَبِيبَهْ ! يَا رَفِيقَ صَبَابَتِي — لَوْلاَكَ مُتُّ بِلَوْعَتِي، وَ بِشَقْوَتِي، وَكَآبَتِي  
  > 22- فِيكَ انْطَوَتْ نَفْسِي،وَفِيكَ نَفَخْتُ كُلَّ مَشَاعِرِي — فَاصْدَحْ عَلَى قِمَمِ الحَيَاةِ بِلَوْعَتِي، يَا طَائِرِي  
- `اعرف، الأعلام` :
  > أبو القاسم الشابيّ : (1909-1934) وُلد في 24 فيفري سنة 1909 بالشابيّة تلقّى تعليما قام على العربيّة دون  
  > غيرها.درس بجامع الزّيتونة ولم يكتف بما يُلقى في الجامع من دروس، فكثّف مطالعته للأدب العربيّ قديمه  
  > وحديثه، واطّلع على ما كان يُتَرجَم من الآداب العالميّة، وتردّد على المنتديات الفكريّة والأدبيّة. وهذه  
  > العناصر مجتمعةً، أذكت في الشابيّ حسّه النقديّ والأدبيّ فكان من ثمار ذلك محاضرته المشهورة «الخيال  
  > الشعريّ عند العرب».راسل مجلّة «أبوللّو» المصريّة التي كان لها الفضل في التعريف به وبأدبه فصار بذلك  
  > واحدا من روّاد التحديث الأدبيّ والشعريّ. توفّي الشابي يوم 09 أكتوبر 1934 إثر إصابته بتضخّم في  
  > القلب. وترك تراثا إبداعيّا ونقديّا شهد له بالنّبوغ وبشاعريّة فذّة طبعت بقصائدها ومواقفها السّاحة  
  > الإبداعيّة والثقافيّة التونسيّة والعربيّة.  
- `اعرف، الشرح` :
  > 1 - كلوم   : (ك،ل،م) الكلْمُ: الجُرحُ والجمع كُلوم وكِلام وكلَمَهُ يكلِمُهُ كلْما وكلَّمه كلْما جرحَهُ.  
  > 2 - النّجلُ : (ن،ج،ل) جمع نجلاء.ونَجَل ينجُلُ نَجلا:طعنه وأوسع شقّه وطعنة نجلاء أي واسعة بيّنة  
  > الشقّ.والنّجَلُ سعة شقّ العين مع حُسْنٍ.  
  > 3 - الهَصور : (ه،ص،ر) صيغة مبالغة من هصر يهصِرُ هصْرا: جذب وأمال وكسر.  
  > 4 - حسك : (ح،س،ك) الحسَكُ نبات له ثمرة خشنة تعلق بأصواف الغنم.والحسك : الشّوكُ.  
  > 5 - يمسن   : (م،ي،س) تبختر واختال .  
- `فكّك` :
  > توزّع الخطاب في النصّ ما بين مناجاة الشّعر ومحاورة القلب : تتبّع أثر هذه الثنائيّة في بناء النصّ وتوزيع مقاطعه.  
- `حلّل` :
  > 1 - حلّل عنوان القصيدة وتتبّع آثار حضوره فيها. ماذا تستخلص من ذلك عن منزلة الشّعر عند أبي القاسم  
  > الشابّي ؟  
  > 2 - تنوّعت صيغ الإنشاء الطلبيّ في النصّ لتضمن للقصيدة طاقة حواريّة طريفة:تتبّع توزيع هذه الصيغ  
  > وطرائق حضورها في النصّ لتبيّن خصائص النّفس الحواريّ الذي انتظم الخطاب في هذا النصّ.  
  > 3 - ما دلالة الحلم البعيد الذي يبكيه القلب في هذه القصيدة ؟ هل من صلة بينه وبين الموقف الرّومنطيقيّ  
  > من الشّعر والشّاعر ؟  
  > 4 - ما علاقة الشّعر بالقلب في هذه القصيدة ؟  
  > 5 - استخرج من القصيدة صفة الشّعر كما حدّدها الشابيّ وادرسْ مرجعيّاتها مبيّنا أثرها في التعبير عن تجربة  
  > جماليّة جديدة خرجت بالشّعر عن مألوف وظائفه.  
- `قوّم` :
  > اتُّهِمَ أبو القاسم الشّابيّ بأنّه كثير التشاؤم في شعره. هل تجد في هذه القصيدة ما يؤكّد هذا الحكم أو يعدّله ؟  
- `توسّع` : لبشّار بن بُرد قصيدة غزليّة أقامها على محاورة قلبه (الدّيوان، ج 1، ص 190، تحقيق الشيخ محمّد الطاهر بن عاشور) :
  > عدمتُكَ عاجلاً يا قلْبُ قَلْبا — أتجعل من هويت عليك ربّا  
  > بأيّ مشورة وبأيّ رأي — تُمَلِّكُها و لاَ تسْقيكَ عَذْبَا  
  > (..)ألاَ يا قلْبُ هل لك في التعزّي — فقد عذَّبْتني و لَقِيتُ حسْبا  
  > عُدْ إلى ديوان بشّار بن برد واقرأ قصيدته لتُقارن محاورته لقلبِهِ بمحاورة الشابي قلبَه في القصيدة.هل تستنتج  
  > من ذلك تحوّلا في صورة القلب ووظائفه عند الشاعر الرّومنطيقيّ مقارنة بالشّاعر القديم ؟  
- `إضاءات` :
  > «كَمْ قَدْ نَصَحتُ لَهُ بِأَنْ يَسْلو ، وَ كَمْ عَزَّيْتُهُ» في الفعل المُسَطَّر جواز شعريّ ذلك أنّ الأصلَ في التّركيب  
  > أن يَقول الشّابيّ « بأنْ يَسْلُوَ » لأنّ الفعل سلا ناقص واويّ سُبق ب«أن» المصدريّة وهي من الحروف التي  
  > تنصب الفعل المضارع. وقد تباينت مواقف النّحاة والنقّاد من الجوازات العروضيّة فعدّها النّحاة ممّا يشين  
  > القصيدة لأنّ في ذلك خروجا عن منطق نظم العربيّة وهو إعرابيّ بالأساس وقد جاراهم في هذا الموقف عدد  
  > من النقّاد خاصّة منهم الصفويّين.أمّا الطّائفة الأخرى من النقّاد فقد نسبت الظاهرة إلى إكراهات الإيقاع  
  > الإطاري واعتبرتها خيارا نظميّا لا يشين الشاعر في شيء.  
  > تكاثفت في قول الشّابي « صَبْرًا يا فؤاد ألا تكُفُّ عن النّحيب ؟ » صيغ الإنشاء الطلبيّ أمرا ونداءً فالتماسا  
  > وهذه الكثافة وظيفيّة في الكشف عن العلاقة الجامعة بين طرفي الخطاب ففي الأمر إرشادٌ يُستفاد من السّياق  
  > وخاصّة منه توظيف الشابيّ لكم الخبريّة التي أفادت التعديد والتذكير.وفي النّداء إغراء وإيحاء بالهوّة  
  > الفاصلة بين الشاعر وفؤاده وفي الالتماس تعبير عن رفض النّحيب فعلا وحالة التزمهما الفؤاد.  
  - ⚠️ Le vers commenté, « كَمْ قَدْ نَصَحتُ لَهُ بِأَنْ يَسْلو ، وَ كَمْ عَزَّيْتُهُ », **ne figure pas** dans le poème imprimé p.28–29. Le second exemple est le v.6, où le poème porte « كَمْ قلت:صَبْرًا ».
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 99–101 (p.30–31) : **deux idées de la littérature s'affrontent**.
  - *La littérature au service de la langue* : une vitrine de صرف، نحو، بيان، عروض ; on regarde « كيف قيل » avant « ما قيل » ; l'œuvre est jugée sur « هل هو صحيح اللّغة ومتينها ؟ ».
  - *La langue au service de la littérature* :
    - ses partisans regardent « ما قيل » avant « كيف قيل » ; la littérature est « معرض أفكار وعواطف، معرض نفوس حسّاسة », non « معرض قواعد صرفيّة نحويّة » ;
    - « فالفكر، في دينهم، أهمّ من لغة المفكّر » ; la langue n'est qu'un « لباسا للفكر » : de vieux haillons rabaissent un peu une grande pensée, « ولكنّها لا تذهب بقوّته ».
- *Image p.31* : « لوحة شجرة الغربان للرسام «فريديريش» ».

**Texte 4 — « ملِكَةُ الْخَيَالِ »** · **جبران خليل جبران** · prose poétique narrative · « دمعة وابتسامة », ص 119–122, مؤسّسة نوفل, ط 2, 1984 · **p.32–35**.

- `تمهيد` (avec une citation de روسّو prise à محمّد غنيمي هلال, « الرّومانتيكيّة », ص 73) :
  > ترسّم الرّومنطيقيّون خطى روسّو* في إيمانهم بالخيال فصار عالم الخيال أحبّ إليهم من عالم الحقيقة  
  > المحدود ووجدوا في ما ذهب إليه روسّو إطارا مرجعيّا صار معه الخيال مبدأ ثابتا من مبادئ الفكر الرّومنطيقيّ.  
  > يقول روسّو« لو تحوّلت أحلامي إلى حقائق لما اكتفيت بها،بل لظللت أتخيّل وأحلم لا تقف رغبتي عند  
  > حدّ،لأنّي لا أزال أجد في نفسي فراغا لا يُشرَحُ ولا يملؤه شيء.إنّه نوع من انطلاق القلب إلى مصدر متعة لا  
  > علم لي بها، ولكنّي أحسّ بحاجتي إليها، بل إنّي لأجد في ذلك الانطلاق نفسه متعةً، لأنّه يغزو جوانب نفسي  
  > بشعور قويّ كلّ القوّة ، وبحزن عميق يجتذبني إليه».  
- Texte :
  - **1. Le voyageur dans les ruines de تدمر (le réel)** :
    > بلغتُ خرائبَ تَدْمُرَ وقد نهكني المسيرُ، فاستلقيتُ على أعشابٍ نبتَتْ بين أعمدة سلّها الدّهرُ  
    > وأناخها₁ إلى الحضيضِ فبانت كأنّها أشلاءُ حربٍ هائلةٍ، وصِرْتُ أتأمّلُ بعظائمَ أُجِلُّها وهي مهدومةٌ  
    > منقوضةٌ عن صغائرَ قائمةٍ عامرةٍ.  
  - **2. La nuit, le passage (entre veille et rêve)** — un fluide parfumé l'enivre, « أيد خفيّة » lui dérobent la raison, puis la terre vacille :
    > ولمّا جاء اللّيلُ وتشاركت المخلوقات المتنابذةُ بارتداء ثوب السّكينة شعرت بأنّ في الأثير₂ المحيط  
    > بي سَيَالا₃ يصارعُ البخورَ عطرا ويُعادل الخمر فعلا، فصرت أجرعه محكوما وأحسّ بأيد خفيّة  
    > تتساهم₄ عاقلتي وتُثقل جفني وتحلّ نفسي من سلاسلها. ثمّ مادت الأرض واهتزّ الفضاء فوثبت  
    > مدفوعا بقوّة سحريّة ،فوجدتني في رياض لم يتخيّلها بشر قطّ مصحوبا بجوق من العذارى لم يرتدين  
    > بغير الجَمال، يمشين حولي ولا تلمَس أرجلُهنّ الأعشابَ وينشدن تسبيحةً منسوجة من أحلام الحبّ  
  - **3. L'apparition** — il arrive à une clairière où se dresse un trône serti de joyaux ; les vierges se rangent à droite et à gauche ; la reine sort des branches fleuries, marche vers le trône, et un vol de colombes « كالثّلج بياضا » se pose à ses pieds « بشكل هلال ». Chants, colonnes d'encens : « وأنا واقف أرى ما لم تر عين إنسان، وأسمع ما لم تعه أذن بشريّ. »
  - **4. Le discours de la reine (le message)** :
    > حينئذ أشارت الملكة بيدها فسكنت كلّ حركة، ثمّ قالت وصوتها يهزّ نفسي مثلما تفعل يد الموقّع  
    > بأوتار عوده ويؤثّر بمجموع ذاك المحيط السحريّ كأنّ للأشياء آذانا وأفئدة :«دعوتك أيّها الإنسيّ و أنا  
    > ربّة مسارح الخيال، وحَبَوْتُكَ المثول أمامي وأنا ملكة غابة الأحلام، فاسمع وصاياي وناد بها أمام  
    > البشر. قل إنّ مدينة الخيال عُرْسٌ يخفر بابه مارد جبّار فلن يدخله إلاّ من لبس ثياب العرس. قل هي  
    > جنّة يحرسها ملاك المحبّة فلا ينظرها سوى من كان على جبهته وسم الحبّ. هي حقل تصوّرات،  
    > أنهاره طيّبة كالخمر، وأطياره تسبح كالملائكة، وأزهاره فائحة العبير فلا يدوسه غير ابن الأحلام. خبّر  
    > الإنس بأنّي وهبتهم كأسا يفعمها السّرور فهرقوها بجهلهم فجاء ملاك الظّلمة فملأها من عصير الحزن  
    > فجرعوها صرفا وسكروا. قل: لم يُحسن الضّرب على قيثارة الحياة غير الذين لمست أناملهم وشاحي  
    > ونظرت أعينهم عرشي، فأشعيا نظم الحكمة عقودا بأسلاك محبّتي، ويوحنّا* روى رؤياه بلساني، ولم  
    > يسلك دانتي* مراتع الأرواح بغير أدلّتي، فأنا مجاز يعانق الحقيقة، وحقيقة تبيّن وحدانيّة النّفس،  
    > وشاهد يزكّي أعمال الآلهة. قل : إنّ للفكرة وطنا أسمى من عالم المرئيّات لا تُكدّر سماءه غيوم  
    > السّرور، وإنّ للتخيّلات رسوما كائنة في سماء الآلهة تنعكس على مرآة النّفس ليعمّ رجاؤها بما سيكون  
    > بعد انعتاقها من الحياة الدّنيا.»  
  - **5. Le baiser et la sentence** :
    > وجذبتني ملكة الخيال نحوها بنظرة سحريّة وقبّلت شفتيّ الملتهبتين وقالت : «قل ومن لا يصرف  
    > الأيّام على مسرح الأحلام كان عبد الأيّام.»  
  - **6. Retour au réel** — les voix et l'encens voilent la vision, la terre vacille de nouveau :
    > عندئذ تصاعدت أصوات العذارى وارتفعت أعمدة البخور وحجبت الرّؤية. ثمّ مادت الأرض  
    > واهتزّ الفضاء فوجدتني بين تلك الخرائب المحزنة وقد ابتسم الفجر وبين لساني وشفتيَّ هذه الكلمات:  
    > ومن لا يصرف الأيّام على مسرح الأحلام كان عبد الأيّام.  
- `اعرف، الأعلام` :
  > * روسّو(جان جاك) 1721- 1778 : كاتب فرنسيّ وفيلسوف اجتماعيّ وُلد في جينيف. نادى بطيبة الإنسان  
  > وبالعودة إلى الطّبيعة. من مؤلّفاته : العقد الاجتماعيّ، إيميل ، الاعترافات.تأثّرت بمبادئه الثّورة الفرنسيّة  
  > والأدب الرّومنطيقيّ.  
  > * أشعيا : (القرن الثّامن قبل الميلاد) أحد كبار أنبياء بني إسرائيل الأربعة. قاوم آحاز ملك إسرائيل.تنبّأ بميلاد  
  > المسيح.  
  > * يوحنّا : (توفّي نحو 100 م) قدّيس من رسل المسيح الإثني عشر وأحد الإنجيليّين الأربعة.ابن زبدى وأخو  
  > يعقوب الأكبر.يُعرف بالإنجيليّ والحبيب.نُفيَ إلى جزيرة بطمس ويُقال إنّه مات شهيدا.له إنجيل ورؤيا  
  > وثلاث رسائل.  
  > * دانتي : (1265 - 1321) أعظم شعراء إيطاليا ومن رجالات الأدب العالميّ .خلّد اسمه بملحمته الشعريّة  
  > ''الكوميديا الإلهيّة'' وصف فيها طبقات الجحيم والمطهر والفردوس في سفرة وهميّة قام بها بقيادة  
  > فرجيليوس وحبيبته بياتريس.  
- `اعرف، الشرح` :
  > 1 - أناخ   : (ن،و،خ)فعل ثلاثيّ مزيد : أنخت البعير فاستناخ ونوّخته فتنوّخ وأناخ الإبل: أبركها فبركت.  
  > 2 - الأثير   : هو عند الأقدمين الفلك التاسع وهو عند علماء الطبيعة مادّة لا تقع تحت الوزن تتخلّل  
  > الأجسام ويكون امتداد الصّوت والحرارة بواسطة تموّجاتها.  
  > 3 - سيالا   : (س،ي،ل) نبات له شوك أبيض طويل إذا نُزع خرج منه مثل اللّبن.  
  > 4 - تتساهم : (س،ه ،م) فعل ثلاثيّ مزيد : سهم وساهم القوم فسهمهم سهما قارعهم فقرعهم  
  > وساهمته أي قارعته.والسّهم النّصيب.وسهم يسْهَمُ سُهاما وسُهِمَ يسهم فهو مسهوم  
  > إذا ضمر.  
  > 5 - المرّ   : ضدّ الحلو : مستحضر طيّب الرّائحة مرّ الطّعم يستخرج من شجرة شائكة من فصيلة  
  > لبخوريّات تنمو في الحبشة وجنوبي الجزيرة العربيّة.  
- `فكّك` :
  > خضع النصّ لتركيبة سرديّة جعلته محكوما بمقاطع تغيّرت وَفقا ل :  
  > * حركة الزّمن،  
  > * تدرّج الوقائع،  
  > * تغيّر أوضاع الشّخوص.  
  > استخرج من النصّ مقاطعه وبيّن أثر العناصر السّالف ذكرُها في تشكيل عناصر الخطاب القصصيّ .  
- `حلّل` :
  > 1 - في النصّ رحلة من الواقع إلى الخيال تكشف مواقف الرّومنطيقيّ من العالم عامّة والإنسان خاصّة:  
  > * استخرج من النصّ آليّات الانتقال من الواقع إلى الخيال وحلّلها.  
  > * تبيّن من خلال أطوار الرّحلة صورة الأديب الرّومنطيقيّ وحلّل مصادرها.  
  > 2 - استخرج من النصّ الأمكنة التي احتضنت الوقائع فيه محلّلا أشكال حضورها مبرزا مدى تعبيرها عن  
  > مواقف الرّومنطيقيّ ورؤاه.  
  > 3 - ما قيمة الحلم أو الخيال في دنيا الإبداع والإنشاء حسب رأي جبران وقد نطق بلسان ملكة الخيال في  
  > هذا النصّ؟  
- `قوّم` :
  > «من لا يصرف الأيّام على مسرح الأحلام كان عبد الأيّام » ما رأيك في هذا الحكم ؟ علّل موقفك بما تراه  
  > مناسبا من الحجج.  
- `توسّع` :
  > 1 - عُرف دانتي بملحمته الشعريّة الكوميديا الإلهيّة : عرّف بهذا الأثر وابحث عن المصدرين العربيّين الذين  
  > ثبت تأثّر دانتي بهما.  
  > 2 - استغلّ العديد من الأدباء والمفكّرين قديما وحديثا فنّ القصّة إطارا تعبيريّا ضمّنوه مواقفهم ورؤاهم الفنيّة  
  > والفكريّة والفلسفيّة ومن بينهم نذكر نيتشة ، محمود المسعدي ، ابن طفيل ، ابن شهيد الأندلسيّ  
  > وميخائيل نعيمة.إليك في ما يلي مجموعة من الآثار حاول أن تصلها بأسماء أصحابها لتبحث عن الإطار  
  > التاريخيّ أو الأدبيّ الذي احتضن أصحابها : حيّ بن يقظان- اليوم الأخير- هكذا تكلّم زارادشت-  
  > من أيّام عمران- التوابع والزّوابع.  
- `إضاءات` :
  > * حضر الحال في النصّ في مواطن مختلفة وبأشكال تركيبيّة متنوّعة وقد كان من الوسائل التي اعتمدها  
  > جبران في هذا النصّ لبناء مشاهد وصفيّة ساهمت في تأكيد انخراط النصّ ضمن آليّة كتابة  
  > رومنطيقيّة.ففي قوله مثلا: «فوثبت مدفوعا بقوّة سحريّة» يبدّد جبران معنى الفجئيّة الذي قد توحي به  
  > وتيرة الأحداث ليعلّل الحركة تعليلا عجيبا ينطق في ذاته بصلة الأديب بعالم ينأى عن العقل ويفارقه وهو  
  > ما يُعتبرُ فضلا عن تجسيده صورة الأديب ترديدا لموقف الرّومنطيقيّ من العقل ووسائل المعرفة.  
  > والحال من المتمّمات التي تحتاجها الجملة لدعم قدرتها على التدلال إذ به يتّسع مجال الخطاب ليرسم  
  > صورة حول هيئة الاسم الذي يكون الوصف له. و لافرق بين أن يكون الوصف مشتقّا من الفعل ،  
  > نحو « طلع البدر صافيا » أو اسما جامدا في معنى الوصف المشتقّ ، نحو « عدا محمّدٌ غزالا ».  
  > * «فوجدتني بين تلك الخرائب المحزنة وقد ابتسم الفجر».  
  > شبّه جبران طلوع الفجر بصورة الإنسان الضّاحك المبتسم،ثمّ حذف المُشبّه به ورمز إليه بشيء من لوازمه  
  > وهو«ابتسم» فالاستعارة مكنيّة أصليّة.  
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 13 : le métier du critique est le **tamisage** (الغربلة), « غربلة الآثار الأدبيّة لا غربلة أصحابها ». Le critique doit séparer la personne de l'écrivain, « قدسه الأقدس », de ses œuvres. Dès qu'un auteur publie, son lecteur a le droit de juger : « أن أحكّ فكره بمحكّ فكري. وأن أستجهر عاطفته بمجهر عاطفتي », et de séparer « قمحه عن زؤانه وأحساكه ».

**Texte 5 — « عِشْ لِلْجَمَالِ »** · **إيليا أبو ماضي** · mètre **(من البسيط)** · **10 vers** · « الدّيوان », ص 723, دار العودة, بيروت 1989 · **p.36–39**.

- `تمهيد` — citation de **جبران**, « النبيّ », ص 88, مؤسّسة نوفل, بيروت 1981 :
  > « الجمال ليس حاجة بل هو نشوة. إنّه ليس فما ظمئا و لا يدا فارغة مبسوطة، ولكنّه قلب ملتهب  
  > ونفس مسحورة ولا الجمال الصّورة التي تودّون لو تبصرونها، أو الأنشودة التي تتمنّون لو تسمعونها، بل هو  
  > بالأحرى صورة تبصرونها وعيونكم مطبقة، ونشيد تسمعونه وآذانكم مغلقة... إنّما الجمال الحياة وقد نزعت  
  > الحجاب عن وجهها القدّوس.»  
- Poème (v.10 « إِلَي » [sic], ya sans alif maqsura) :
  > 1- عِشْ لِلْجَمَالِ تَرَاهُ العَيْنُ مُؤْتَلِقًا — فِي أَنْجُمِ اللَّيْلِ أَوْ زَهْرِ البَساتِينِ  
  > 2- وفي الرُّبَى نَصَبَتْ كَفُّ الأَصِيلِ بِهَا — سُرَادِقًا₁ مِنْ نُضارٍ للرَّيَاحِينِ  
  > 3- وَفِي الجِبَالِ إِذَا طَافَ المَسَاءُ بِهَا — وَلَفَّهَا بِسَرَابِيلِ₂ الرَّهَابِينِ  
  > 4- وَفِي السَّوَاقِي لَهَا كَالطِّفْلِ ثَرْثَرَةٌ — وَفِي ٱلبُرُوقِ لَهَا ضَحْكُ ٱلْمَجَانِينِ  
  > 5- وَفِي ابْتِسَامَاتِ «أَيَّارٍ» وَرَوْعَتِهَا — فَإِنْ تَوَلَّى فَفِي أَجْفَانِ «تِشْرِينِ»  
  > 6- لاَ حِينَ لِلْحُسْنِ ،لاَحَدٌّ يُقَاسُ بِهِ — وَإنَّمَا نَحْنُ أَهْلُ الحَدِّ وَالحِينِ  
  > 7- فَكَمْ تَمَاوَجَ فِي سِرْبَالِ غَانِيَةٍ — وَكَمْ تَأَلَّقَ فِي أَسْمَالِ مِسْكِينِ  
  > 8- وَكَمْ أَحَسَّ بِهِ أَعْمَى فَجُنَّ لَهُ — وَحَوْلَهُ أَلْفُ رَاءٍ غَيْرُ مَفْتُونِ  
  > 9- عِشْ لِلْجَمَالِ تَرَاهُ هَهُنَا وَ هُنَا — وَعِشْ لَهُ وَهْوَ سِرٌّ جِدُّ مَكْنُونِ  
  > 10- خَيْرٌ وَأَفْضَلُ مِمَّنْ لاَ حَنِينَ لَهُمْ — إِلَي الجَمَالِ ، تَمَاثِيلٌ مِنَ الطِّينِ  
- `اعرف، الشرح` :
  > 1- سرادقا : (س،ر،د،ق) السُّرادق: ما أحاط بالبناء والجمع سُرادقات .وهو أيضا الغبار الساطع  
  > والدّخان الشاخص المحيط بالشيء.  
  > 2- سرابيل : (س،ر،ب،ل) السّربال : القميص والدّرع، وكلّ ما لُبسَ يُسمّى سربالا.  
- `فكّك` :
  > رُدِّدَ الطّلب في النصّ ترديدا جعل الخطاب يتدرّج من التفصيل إلى الإجمال: قسّم النصّ في ضوء هذا المعيار  
  > مبرزا ما تنطق به هذه البنية من دلالات.  
- `حلّل` :
  > 1- أقام إيليا أبو ماضي الخطاب في القصيدة على التأثير غايةً جنّد لها طاقة تخييليّة تُرغّب في الجمال عقيدة:  
  > بيّن مظاهر التكامل بين التأثير والتخييل في هذه القصيدة، مبرزا صلتها بوظيفة الأدب كما تمثّلها  
  > الرّومنطيقيّون.  
  > 2- تتبّع حضور الجمال في دنيا الطّبيعة : ما دلالة هذا الحضور؟ وهل خضع لخطّة ما في الكتابة الشعريّة ؟  
  > 3- يتأسّس النصّ على المقابلة بين عالمين ونظرتين: استخرجهما من النصّ وادرس وجوه التباين القائمة  
  > بينهما.  
- `قوّم` :
  > هل تجاوزت الدّعوة إلى الجمال حدود الموقف الانفعاليّ لتصبح تجسيدا لموقف مذهبيّ مبدئيّ ؟  
- `توسّع`, 1 — citation d'**أبو القاسم الشّابيّ**, « الخيال الشعريّ عند العرب », ص 46, الدّار التونسيّة للنّشر, ط 3, 1985 (« الضّامئة » [sic]) :
  > «إنّ الأمّة العربيّة قد عاشت في أرض محرومة من هذا الجمال الذي يستفزّ المشاعر ويؤجّج الخيال لأنّها قطعة  
  > عارية قاحلة لا يعترض العين فيها غير المرامي المقفرة الموحشة والصّحارى الضّامئة المترامية يخطف في  
  > حواشيها السّراب وقد يعثر الطّرف فيها على رقعة يهتزّ فيها النّبات أو جدول يتدفّق بين الرّمال أو غدير نائم  
  > بين الصّخور العارية.بما أنّ الأمّة العربيّة قد عاشت كذلك فينبغي أن تكون شاعريّتها قريبة من هذه الأرض  
  > كلّ القرب فيها ما فيها من ضياء وإشراق ومن بساطة وسذاجة».  
  > - قارن موقف الشّابي هذا بما دعا إليه إيليا أبو ماضي في قصيدة الحال.أيّ الموقفين تتبنّى وما حججك في  
  > ذلك ؟  
- `توسّع`, 2 (p.38) :
  > * « وَفِي السَّوَاقِي لَهَا كَالطِّفْلِ ثَرْثَرَةٌ — وَفِي البُرُوقِ لَهَا ضَحْكُ المَجَانِينِ »  
  > ٱدرُس ٱلوُجوه ٱلبيانيّة في هذا البيت مبيّنا وُجوه وفاء إيليا أبي ماضي للخلفيّة الرّومنطيقيّة في تشكيل عناصر  
  > ٱلصّورة.  
- `إضاءات` (p.38) — analyse syntaxique des **cinq premiers vers** :
  > مثّلت الأبيات الخمسة الأولى جملة واحدة تكوّنت من فعل (عش) + فاعل مُضمَر تقديرُه «أنت» مخاطَبُ  
  > الشاعر+ مفعول لأجله ورد مركّبا بالجرّ رُكّب المجرور فيه تركيبا نعتيّا كان فيه النعت مركّبا إسناديّا فعليّا  
  > خضع للبناء الآتي:  
  - Schéma du manuel (vu à l'image), du mot vers l'ensemble, « تراه العينُ مؤتلقا في أنجم اللّيل أو زهر البساتين و في الرّبى..وفي الجبال..وفي السواقي... » :

| الجزء | الوظيفة (نصّ الكتاب) |
|---|---|
| ترا | فعل مضارع |
| ه | مفعول به |
| العينُ | فاعل |
| مؤتلقا | اسم فاعل قام مقام نواة الإسناد |
| في أنجم اللّيل | مركّب بالجرّ معطوف عليه |
| أو | حرف عطف |
| زهر البساتين | مركّب إضافي معطوف عليه |
| و | حرف عطف |
| في الرّبى..وفي الجبال..وفي السواقي... | مركّب بالعطف معطوف |
| زهر البساتين + و + في الرّبى... | مركّب بالعطف معطوف |
| في أنجم اللّيل أو زهر البساتين وفي الرّبى... | مركّب بالعطف مفعول فيه للمكان |
| مؤتلقا في أنجم اللّيل... | مركّب شبه إسنادي حال |
| تراه العينُ مؤتلقا... (الكلّ) | مركّب إسنادي فعليّ نعت |

  > ولنا أن نلاحظ تواتر المعطوفات في المركّب شبه الإسناديّ الذي قام بوظيفة الحال تواترا فضله ماثل في  
  > الكشف عن انتشار الجمال وتعدّده تعدّدا أكْسبه هويّة كونيّة وجعله الموحّد بين المتناقضات.  
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 69–71 (p.38–39) : la valeur d'une œuvre se mesure à **nos besoins spirituels**. Certains changent avec l'individu, la nation, l'époque ; d'autres sont communs « في كلّ العصور والأمكنة » et servent de « المقاييس الثّابتةُ ». **Les quatre besoins constants** (« حقيقة في حتّى اليوم » [sic]) :
  1. « حاجتنا إلى الإفصاح عن كلّ ما ينتابنا من العوامل النفسيّة » : espoir et désespoir, foi et doute, amour et haine, plaisir et douleur ;
  2. « حاجتنا إلى نور نهتدي به في الحياة، وليس من نور نهتدي به غير نور الحقيقة، حقيقة ما في أنفسنا، وحقيقة ما في العالم من حولنا » ;
  3. « حاجتنا إلى الجميل في كلّ شيء » : malgré la diversité des goûts, il existe « جمالا مُطلقا لا يختلفُ فيه ذوقان » ;
  4. « حاجتنا إلى الموسيقى » : l'âme a « ميلٌ عجيب إلى الأصوات والألحان ».
- *Image p.39* : « لوحة بحر البلطيق للرسّام «فريديريش» ».

*Page d'image p.40* : portrait de **علي محمود طه (1902–1949)**, avec deux vers et un demi-vers isolé de « ميلاد شاعر » :
> أَيّها الشّاعر اعتمد قيثارك — وَاعْزفِ الآنَ مُنْشِدًا أشْعَارَك  
> وَاجعل الحُبّ والجمالَ شعارَكْ — وَادْعُ ربًّا دَعَا الوُجُودَ وَ بَارَك  
> فَزَهَا وازدَهَى بمِيلاَدِ شَاعِرْ  

**Texte 6 — « الفنّ الجميل »** · **علي محمود طه** · mètre **(من الخفيف)** · **23 vers** · « الملاّح التائه », ص 80–81, in « ديوان علي محمود طه », دار العودة, بيروت 1988 · **p.41–44**.

- `تمهيد` :
  > لم تكن الحركة الرّومنطيقيّة ثورة في عالم الأدب فحسب إذ شملت الموسيقى والرّسم والفلسفة وقد  
  > كانت من ثمارها قراءةٌ جديدة لموروث البشريّة الخالد، وحّدت بين الحضارات والثقافات وجمّعتها تحت  
  > راية الفنّ شعارا وسلاحا فعّالا قاوم به الإنسان فعل الزّمن فيه فتمرّد على الموت - رغم حتميّته - وضمن  
  > للفنّان الخلودَ بخُلود فنّه الجميل.  
- Poème. Un blanc sépare v.9 et v.10. Les v.6, 8, 10 et 20 sont imprimés d'un seul tenant : le mot est à cheval sur les deux hémistiches (تدوير). Rime en « ـانَهْ » :
  > 1- ضَارِبٌ فِي الخَيالِ مُلْقٍ عِنَانَهْ — مَلَكَ الوَحْيُ قَلْبَهُ وَ لِسانَهْ  
  > 2- مَلأَ الكَوْنَ مِنْ أيَادِيهِ سِحْرًا — وبَنَى مُلْكَهُ وَ شَدَّ كِيَانَهْ  
  > 3- وَ حَبَاهُ الخُلُودَ في العَالَمِ الفَا — نِي وَأَبْقَى عَلى البِلَى سُلْطَانَهْ  
  > 4- هُوَ فَجْرُ النُّبُوغِ يَصْدَحُ فِيهِ — كُلُّ مَنْ أَطْلَقَ الهَوَى وِجْدَانَهْ  
  > 5- وَ سَمَاءٌ لِلشَّاعِرِ الفَذِّ مِنْها — يَسْتَقِي الشِّعْرُ وَحْيَهُ وَبَيَانَهْ  
  > 6- وَ أَنَا الشّاعِرُ الذي افْتَنَّ₁ بالحُسْنِ وَ أَذْكَتْ يَدُ الحَيَاةِ افتنانَهْ  
  > 7- مَعْهَدي هَذه المُرُوجُ وَأُسْتَا — ذِي رَبِيعُ الطَّبِيعَةِ الفَيْنانَهْ₂  
  > 8- وَ أَزَاهِيرُ حانِيَاتٌ عَلَى النّهْرِ يُقَبِّلْنَ في الضُّحى شُطْآنَهْ  
  > 9- يَتَسَمَّعْنَ لِلْخَرِيرِ المُنَاجي — ويُرَتِّلْنَ للرُّبَى تِحْنَانَهْ  
  - *(blanc)*
  > 10- مَعْبَدٌ لِلطُّيُورِ ، رَاهِبُهُ اللَّيْلُ ، وَ نَاقُوسُهُ الصَّبا₃ الرنَّانَهْ  
  > 11- وَ مَحَارِيبُ لِلْعَذَارى إِذَا مَا — سَكَبَ الغَرْبُ في الدُّجى أُرْجُوَانَهْ  
  > 12- قَامَ رَبُّ الفَنِّ الجَمِيلِ عَليها — مُسْتَحِثًّا تَحْتَ الظَّلاَمِ قِيانَهْ  
  > 13- يَتَغَنَّى لَحْنَ الخُلُودِ وَ يَدْعو — مِنْ وراءِ الغَيْبِ الرَّهِيبِ زمَانَهْ  
  > 14- أيُّها الدَّهْرُ : حَسْبُك اللَّهُ ماذا — بِرِجَالِ الفُنُونِ هَذي المَهانَهْ ؟  
  > 15- هَل تَبَيَّنْتَ فِي رُفَات أواليَّ₄ — دَفِينًا مَحَا البِلَى عُنْوانَهْ ؟  
  > 16- قِفْ عَلى الفَنِّ بَيْنَ شرق وَغربٍ — وَصِفِ العالَمَ المُخلِّدِ شانَهْ  
  > 17- عَرشُ غَرْنَاطَةَ ، إلَهُ أثينا — تَاجُ رُومَا سَمَاءُ مَجْدِ الكِنَانَهْ₅  
  > 18- يُشْرقُ السِّحْرُ مِنْ تَمَاثِيلَ فيها — وَ مَقاصِيرَ كَالبُرُوج المُزانَهْ  
  > 19- وَتَراءى العَذْرَاءُ تُلْهِم رافا — ئيلَ* رُوحَ الْخُلُودِ وَحْي الدّيانَهْ  
  > 20- وَ ابْنُ حِمْديس* في المَلا ، وَلَمَرْتِينَ* يَفِيضَانِ صَبْوَةً ومَجَانَهْ  
  > 21- نَاجَيَا الرّوض والبُحَيْرَة حَتَّي — لَمَسَ الفَنُّ فيهُمَا عُنْفُوانَهْ  
  > 22- إنَّمَا المَجْدُ فِي الوَرى لِمُغَنٍّ — هَزّ قَلْبَ الورَى وقَادَ عِنَانَهْ  
  > 23- وَ لِمَنْ سَاسَ فِي المَمَالِكِ عَدْلاً — وَارْتَضَى الحَقَّ في العُلا بُنْيانَهْ  
- `اعرف، الأعلام` :
  > * علي محمود طه : ( 1902 - 1949) وُلد ببلدة المنصورة بشمال الدلتا المصريّة من أسرة متوسّطة. درس في  
  > مدرسة الفنون التطبيقيّة ومنها تخرّج سنة 1924 ليُعيَّن بهندسة المباني في بلدته. كان منذ طفولته ولوعا  
  > بالأدب فطالع الشّعر العربيّ قديمه وحديثه مطالعة جعلته ميّالا إلى ما دعا إليه جماعة المهجر وما زرعه  
  > خليل مطران من توجّهات أدبيّة جديدة أكسبت القصيدة العربيّة أبعادا إنسانيّة وأحيت فيها نزعات  
  > وجدانيّة كاد التقليد يُبلّدها. سعى إلى التعرّف على الأدب الفرنسيّ فطالع لكبار الكتّاب الرومنطيقيّين  
  > وخاصّة منهم لامرتين ثمّ أخذ يراسل مجلّتي أبوللّو والرّسالة وفيهما نشر أولى محاولاته الشعريّة قبل أن  
  > يُصدر ديوانه الأوّل الملاّح التائه.حاول أن يتّصل بالنهضة الأدبيّة في القاهرة منذ 1933 فذاع صيته وصار  
  > من الأقلام المُعتدّ بها شهادة على أدب جديد. زار أوروبّا أكثر من مرّة وجال في ربوعها ليُخلّد بعضا من  
  > مشاهداته في عدد كبير من قصائده لعلّ أشهرها قصيدة الجندول. توفّي علي محمود طه سنة 1949 وخلّف  
  > تراثا فنيّا أثرى السّاحة الإبداعيّة وفتح السّبيل أمام حركة التجديد في مصر والعالم العربيّ.  
  > * رفائيل : (1483 - 1520) من أعظم الفنّانين الإيطاليّين في الرّسم والبناء، أجاد تصوير العذراء وله رسوم  
  > جداريّة تشهد على نضج تجربته الفنيّة.  
  > * ابن حمديس :(1054 - 1133) أكبر شعراء صقليّة وُلِد في سرقوسة ولجأ إلى الأندلس بعد احتلال  
  > النّورمان لصقليّة فلحق بالمعتمد ابن عبّاد . شعرُهُ رقيق الصّورة دقيق الوصف طريف التشابيه.  
  > * لامرتين : (1790 - 1869) من مشاهير الشعراء الفرنسيّين وزعيم من زعماء الحركة الرّومنطيقيّة. زار  
  > الشّرق وشغف به. من مؤلّفاته:«التأمّلات»، «جوسلين»وتعتبر قصيدة «البحيرة» أبرز نصوصه وأكثرها  
  > تأثيرًا في من تبعه من الشّعراء.  
- `اعرف، الشرح` :
  > 1 - افتنّ   : (ف،ت،ن) فعل مزيد على وزن افتعل من فتَنَ يفتِنُ فتْنا وفُتونا : أعجب بالشيء.  
  > 2 - فيْنانَه   : (ف،ي،ن) صفة مشبّهة على وزن فعلانة.يُقال شَعَرٌ فينانٌ من الفَنَن وهو الغصن.  
  > ورجُلٌ فينانٌ : حسن الشّعر طويلُه. وظِلٌّ فينانٌ : وارف ممتدٌّ.  
  > 3 - الصَّبا   :(ص،ب،و) ريحٌ معروفة يقول العرب إنّها تهبّ من مطلع الشّمس إذا استوى اللّيل أو النّهار.  
  > 4 - أوالي   : (أ، و، ل) صيغة جمع شاذّة لآل وأهل.  
  > 5 - الكِنَانَهْ : (ك،ن،ن) الكِنانُ وِقاءُ كلّ شيء وستره. والكنان : البيتُ. والكنانة : أرض مصر وفي الأثرِ  
  > «خَيْر الأجْنَادِ جُنْدُ أَرْضِ ٱلْكِنَانَةِ»  
- `فكّك` :
  > تأسّست وحدة القصيدة العضويّة على حسن الرّبط بين القول - وقد نُسب إلى ربّ الفنّ - وإطاره : اضبط  
  > مقاطع القصيدة في ضوء هذا المعيار مبيّنا قيمة هذا التّرابط.  
- `حلّل` :
  > 1 - لِمَ بنى علي محمود طه مطلع القصيدة على ضمير الغائب المفرد «هو» ؟ هل يكشف لك ذلك حدود  
  > الصّلة بين النصّ وعنوانه ؟  
  > 2 - تكاثف في مطلع القصيدة إسناد المشتقّات الدّالة على الحركة والأفعال إلى الفنّ الجميل : استخرجها من  
  > النصّ مبرزا أثرها في تشكيل صورة نموذجيّة للفنّ الجميل.  
  > 3 - كيف صوّر علي محمود طه صلة الشّاعر والشّعر بالفنّ الجميل وعالمه ؟ هل تستطيع أن ترصد من خلال  
  > ذلك ملامح وفاء الشاعر لمقولات الرّومنطيقيّين حول الشّعر ومصدره ؟  
  > 4 - كيف رُسمت صورة الدّهر في هذه القصيدة ؟ ماذا تستنتج من ذلك ؟  
  > 5 - ما دلالة جمع الشاعر في خاتمة القصيدة بين معالم تاريخيّة وفنّانين وأدباء من أصقاع مختلفة من العالم ؟  
- `قوّم` :
  > الجمال قيمة كونيّة ردّها الشاعر إلى الخيال والطبيعة وجعلها شعار الفنّ الخالد. ناقش هذا الموقف بالرّجوع  
  > إلى النصّ التمهيديّ « الرّومنطيقيّة والكلاسيكيّة » وحرّر في ذلك فقرة حجاجيّة.  
- `توسّع` :
  > استخرج من القصيدة معجم الدّين وارصد آثاره في تشكيل الموقف من الجمال.  
- `إضاءات` :
  > *   «وَ أَزَاهِيرُ حانِيَاتٌ عَلَى النّهْـ   ـرِ يُقَبِّلْنَ في الضُّحى شُطْآنَهْ»  
  > شبّه الشّاعر في هذا البيت انحناء الزّهر على النّهر بانحناء المقبل على ثغر يريد أن يُقبّلهُ. ثمّ حذف المشبّه به ورمز  
  > إليه بشيء من لوازمه وهو « يقبّلن » فأجرى الخطاب بذلك بيانيّا على الاستعارة المكنيّة الأصليّة.  
  > * كان علي محمود طه واحدا من المعجبين بقصيدة البحيرة للشّاعر الرّومنطيقي الفرنسي لامرتين. وقد عرّبها  
  > ونشرها في مجموعته الأولى الملاّح التّائه وفيها يقول :  
  > ليت شعري أهكذا نحنُ نَمْضي — في عُبَابِ إلى شواطئَ غُمْضِ  
  > وَنَخُوضُ الزّمان في جُنح ليلٍ — أبديٍّ يُضني النّفوس ويُنضي  
  > وضفاف الحياةِ ترمُقُها العيـ — ـنُ فبَعْضٌ يمرُّ في إثْر بعضِ  
  > دون أن نمْلك الرّجوع إلى ما — فات منْها ولا ٱلرُّسُوَّ بأرضِ ! ؟  
  - *(علي محمود طه، الملاّحُ التائه، ص 110، دار العودة بيروت 1988.)*
- `شذرات` — **د. يمنى العيد**, « في القول الشعريّ », دار توبقال, الدار البيضاء (page et année imprimées à l'envers, « ص 02 », « 7891 » [sic]) : le concept d'**الانزياح** (écart).
  - Définition : « البُعد عن مطابقة القول للموجودات ». Ses outils : « الاستعارة والتشبيه والإيحاء، والتخييل ». Il touche à la vision, pas au seul sens :
  > للمعاني. ليس الانزياحُ مجرّد تنويع على المعنى، بل هو يطال رؤية الشاعر المختلفة لعالمنا الواحد. أي أنّه يخصّ  
  > نظريّة الشّعر: فالشّعر، استنادا إلى مفهوم الانزياح، لا يُمكنه أن يكون التعبير الأمين (أو الصادق) لكون غير  
  > عاديّ، بل هو التعبير غير العاديّ لكون عاديّ. من هنا التأكيد على الاختلاف، الذي هو اختلاف مرتبط  
  - Conséquence : on ne juge plus la poésie au « معيار الكذب والصّدق », ni à la « توليد المعاني », mais à « القدرة على قول رؤية مختلفة ».

**Texte 7 — « قُلْتُ لِلشِّعْرِ »** · **أبو القاسم الشّابيّ** · mètre **(من الخفيف)** · **22 vers** · « أغاني الحياة », ص 124–125, الدار التونسيّة للنّشر, ط 7, 1985 · **p.45–48**.

- `تمهيد` :
  > جسّد المذهب الرّومنطيقي ما تطلّع إليه بعض الأدباء من تغيير لمفهوم الشاعر والشعر فكان اعتناقه  
  > علامة تحوّل في مسار الأدب العربيّ من ثمارها تصوّر جديد للشّعر واللّغة عبّر عنه الشّابيّ في إحدى رسائله  
  > إلى البشروش بقوله : « إنّ الشّعر حياة موسيقيّة مُختارَةٌ تُعبّر عن نفسها في فنّ من الكلام والموسيقى، حياة  
  > موسيقيّة مُختارَةٌ تُرفرف بألحان مجنّحة في جوّ مُنغّم موزون ».  
- Poème (rime unique en « ـودِ / ـيدِ » ; v.20 « لأَنْسَي » [sic]) :
  > 1- أَنْتَ يَا شِعْرُ ، فلْذةٌ مِنْ فُؤَادِي — تَتَغَنَّى ، وَ قِطْعَةٌ مِنْ وُجُودِي  
  > 2- فِيكَ مَا فِي جَوَانِحِي₁ مِنْ حَنِينٍ — أَبَدِيٍّ إِلَى صَمِيمِ الوُجُودِ  
  > 3- فِيكَ مَا فِي خَوَاطِرِي مِنْ بُكَاءٍ — فِيكَ مَا فِي عَوَاطِفِي مِنْ نَشِيدِ  
  > 4- فِيكَ مَا فِي مَشَاعِرِي مِنْ وُجُومِ — لا يُغَنِّي ، وَ مِنْ سُرُورٍ عَهِيدِ  
  > 5- فِيكَ مَا في عَوَالِمِي مِنْ ظَلاَمِ — سَرْمَدِيٍّ₂ ، وَ مِنْ صَبَاحٍ وَلِيدِ  
  > 6- فِيكَ مَا فِي عَوَالِمِي مِنْ نُجُومِ — ضَاحِكَاتٍ خَلْفَ الغَمَامِ الشَّرُودِ  
  > 7- فِيكَ مَا فِي عَوالِمي مِنْ ضَبَابٍ — وَ سَرَابٍ ، وَ يَقْظَةٍ، وَ هُجُودِ  
  > 8- فِيكَ مَا فِي طُفُولَتِي مِنْ سَلاَمٍ — وَ ابْتِسَامِ، وَ غِبْطَةٍ، وَ سُعُودِ  
  > 9- فِيكَ مَا فِي شَبِيبَتِي مِنْ حَنِينٍ — وشُجُونٍ ، وَ بَهْجَةٍ ، وَ جُمُودِ  
  > 10- فِيكَ - إِنْ عَانَقَ الرَّبِيعُ فُؤَادِي - — تَتَثَنَّى سَنَابِلِي وَوُرُودِي  
  > 11- و يُغَنِّي الصَّبَاحُ أُنْشُودَةَ الحبِّ ، — عَلَى مَسْمَعِ الشَّبَابِ السَّعِيدِ  
  > 12- ثُمَّ أَجْنِي فِي صَيْفِ أَحْلاَمِي — السَّاحِرِ مَا لَذَّ مِنْ ثِمَارِ الخُلُودِ  
  > 13- فِيكَ يَبْدُو خَرِيفُ نَفْسِي مَلُولاً، — شاحِبَ اللّونِ ، عاريَ الأُمْلود₃  
  > 14- جَلَّلَتْهُ الحَيَاةُ بِالحُزْنِ الدَّا — مِي وَ غَشَّتْهُ بالغُيُومِ السُّودِ  
  > 15- فِيكَ يَمْشِي شِتَاءُ أَيّامِيَ البَا — كِي، وَ تُرْغِي صواعِقِي وَ رُعُودِي  
  > 16- وتَجِفُّ الزُّهُورُ فِي قَلْبيَ الدَّا — جِي، وَ تَهْوِي إِلَى قَرَارٍ بَعيدِ  
  > 17- أَنْتَ يَا شِعْرُ قِصَّةٌ عَنْ حَيَاتِي — أَنْتَ يَا شِعْرُ صورَةٌ مِنْ وُجُودِي  
  > 18- أَنْتَ يَا شِعْرُ - إنْ فَرِحْتُ - أَغَارِيدِي — - وَ إِنْ غَنَّتْ الكآبَةُ - عُودِي  
  > 19- أَنْتَ يَا شِعْرُ كَأْسُ خَمْرٍ عَجِيبٍ — أتَلَهَّى به خِلاَلَ اللُّحُودِ ... !  
  > 20- أتَحَسَّاهُ فِي الصّبَاحِ ، لأَنْسَي — مَا تَقَضّى مِنْ أَمْسِيَ المَفْقُودِ  
  > 21- وَ أُنَاجِيهِ في المَسَاءِ ، لِيُلْهِيَنِي — مَرْآهُ عنْ ظَلاَمِ الوُجُودِ  
  > 22- أنا لَوْلاَكَ لَمْ أُطِقْ عَنَتَ الدَّهْرِ — وَ لاَ فُرْقَةَ الصَّبَاحِ السَّعِيدِ  
- `اعرف، الشرح` :
  > 1 - جوانحي : (ج،ن،ح) جمع جانحة.والجوانح أوائل الضُّلوع تحت الترائب ممّا يلي الصّدرَ، كالضّلوع  
  > ممّا يلي الظّهر، سُمِّيَت بذلك لجنوحها على القلب أي لميلها عليه.  
  > 2 - سَرْمَدِيّ : (س،ر،م،د) السّرمد دوام الزّمان من ليل أونهار وهو الدائم الذي لا ينقطع.  
  > وليل سرمد طويل.  
  > 3 - الأُمْلودِ : (م،ل،د) المَلَدُ الشبابُ الناعم، وجمعه أملاد، وهو الأملَدُ والأُمْلُدُ والأُملُود والإمليدُ  
  > والأمْلُدان والأُملُدانيُّ.  
- `فكّك` :
  > تدرّج خطاب الشّابيّ للشّعر من القلب إلى العمر فالوجود : تتبّع هذه العناصر وحدّد من خلالها نظام  
  > المقاطع في هذه القصيدة.  
- `حلّل` :
  > 1 - بيّن أثر العنوان في القصيدة بنية ودلالة.  
  > 2 - استخرج مكوّنات الشّعر وعالمه وحلّلها مبيّنا قيمتها في خلق نوع من التوازي بين الشعر والموجود  
  > ساهم في تعميق البعد الغنائيّ في القصيدة.  
  > 3 - ما قيمة الترديد في هذه القصيدة إيقاعا، وبناءً، ودلالة ؟  
  > 4 - تعدّدت الثنائيّات في هذه القصيدة لا لتتباين بل لتتّحد في عالم الشّعر : استخرج هذه الثنائيّات وحلّلها  
  > مبرزا دلالة اتّحادها في عالم الشّعر كما تصوّره أبو القاسم الشّابي.  
- `قوّم` :
  > إلى أيّ مدى أفلح الشّابي في الارتقاء بهذه القصيدة إلى مرتبة النصّ البيان الّذي يكشفُ عن ملامح الرّؤية  
  > الرّومنطيقيّة للشّعر ماهيّةً ووَظيفةً ؟  
- `توسّع` :
  > 1- انبنت صورة الشّعر في هذه القصيدة على مجموعة من المعاجم من بينها معجم الكلام والغناء والطبيعة  
  > والزّمن : استخرج من النصّ مكوّنات هذه المعاجم مبيّنا فضلها في تشكيل صورة للشّعر صار معها  
  > عنوان وجود الشاعر.  
  > 2 - قال الشابيّ في قصيدة له عنوانها «قلب الشّاعر» :  
  > كلّ ما هبّ و ما دَبّ وما — نَام ، أو حام على هذا الوجودْ  
  > من طُيُورٍ، وَزُهورٍ، وشذى — وَ يَنابيع، وأغصان تميدْ  
  > وبحار ، وكهوف، — وذُرًى وبراكين، ووديانٍ، وبيدْ  
  > وضياء ، وظِلالٍ ، و دُجى — وَ فُصولٍ ، وغُيُوم ، ورُعودْ  
  > وَثُلُوجٍ ، وَضَبَاب عابِرٍ، — وَ أعَاصير، وأمطارٍ تجودْ  
  > وتعاليم ، ودين ، ورؤى ، — وَأَحاسيس، وصمت، ونشيد  
  > كُلُّها تحيا بقلبي حُرّة — غضَّةَ السِّحر، كأطفال الخلود  
  - *(أبو القاسم الشّابيّ : أغاني الحياة، ص 258، ط 7، 1985.)*
  > اُدرس ما حواه قلب الشّاعر في هذا المقطع المنتخب وقارنه بما حواه الشعر في قصيدة الحال. ما وجوه التماثل  
  > بين الشّعر والقلب ؟ ماذا تستخلص من ذلك ؟  
- `إضاءات`, 1 — **الترديد والموازنة** (p.47–48) : « من تجلّيات الترديد في هذه القصيدة ترديد إيقاعيّ وتركيبيّ يَدعُوهُ بعض البلاغيّين والدّارسين «ٱلْمُوازنة». وقد امتدّ هذا الترديد من البيت الثّاني إلى البيت التّاسع ليتيح لنا إمكانيّة إخضاع هذا القسم من القصيدة لضروب متعدّدة من التقطيع : تقطيعٍ نحويٍّ عمادُه ترديد المركّب ذاته والوظيفة نفسها والصّيغة عينها، وتقطيعٍ عرُوضيٍّ عموديٍّ نتبيّنه في ما يلي : »

| فاعلاتن | مُتَفْعِلُنْ | فاعلاتن |
|---|---|---|
| فِيكَ مَا فِي | جَوَانِحِي | مِنْ حَنِينٍ |
| فِيكَ مَا فِي | خَوَاطِرِي | مِنْ بُكَاءٍ |
| فِيكَ مَا فِي | مَشَاعِرِي | مِنْ وُجُومِ |
| فِيكَ مَا فِي | عَوَالِمِي | مِنْ ظَلاَمٍ |
| فِيكَ مَا فِي | عَوَالِمِي | مِنْ نُجُومِ |
| فِيكَ مَا فِي | عَوَالِمِي | مِنْ ضَبَابٍ |
| فِيكَ مَا فِي | طُفُولَتِي | مِنْ سَلاَمٍ |
| فِيكَ مَا فِي | شَبِيبَتِي | مِنْ حَنِينٍ |

  > وقد أنشأ هذا التقطيع نوعا من التوازي الكمّي والنغميّ خلق طاقة إيقاعيّة داخليّة ساهمت في إبراز معنى  
  > التعدّد دلالة صار معها الشعر إطارا حاضنا للكون، كما أرسى في القصيدة نفسا غنائيّا جعل تواتُر معنى  
  > النسبة فيه ذاتَ الشاعر جزءا لا يتجزّأ من عالم الشعر.  
- `إضاءات`, 2 (p.48) :
  > * [جوانحي - خواطري - وجودي - عواطفي - مشاعري - عوالمي...] تواترهذا النّوع من المركّبات  
  > الإضافيّة في القصيدة وهي كلّها قائمة على معاني النسبة والملكيّة والاختصاص.  
- `شذرات` — **أبو القاسم محمّد كرّو**, « الشّابي حياته وشعره », ص 114–116, الدّار العربيّة للكتاب 1984 : pour الشّابّي la poésie est sacrée ; il en écarte « الأغراض الصّغيرة والشّؤون العابرة », même le رثاء : il n'a pu pleurer en vers son propre père, « أعزّ مخلوق عنده ».
  > مخلوق عنده. (...) والشّعر عند أبي القاسم تصوير وتعبير، تصوير صادق وتعبير صحيح. أمّا الشّاعر فقوّة  
  > خلاّقة مُبدعة، تصوّر الكون والحياة، وتُعبّر عنهما في قوّة عجيبة وإبداعٍ ساحرٍ. فشعر الشاعر «قطعةٌ من  
  > فؤادهِ، وشُعلةٌ من روحِهِ» يُصوّرُ العاطفة أبدع تصوير، ويُعبّر عن أعماق النّفس في صفاء وإشراق. مسرحه  
  > الحياة، ومَعينُهُ الجمالُ، وحيويّتُهُ صدق الشّعور، أمّا مَطْمَحُهُ فالبقاء والخلود.  
- *Image p.48* : « لوحة ''غرق الأمل'' للرسّام «فريديريش» ».

**Texte 8 — « ٱلشّاعِرُ وَٱلْمُقلِّدُ »** · **جبران خليل جبران** · prose argumentative · « البدائع والطّرائف », ص 560–561, ضمن الأعمال الكاملة لجبران · **p.49–51**.

- `تمهيد` — citation de **د. سلمى الخضراء الجيّوسي**, « الاتّجاهات والحركات في الشّعر العربيّ الحديث », ص 135, مركز دراسات الوحدة العربيّة, بيروت 2001 :
  > «ثمّة وراء تجربة جبران حاجة إبداعيّة حقّة لروح جديدة وأسلوب جديد في الأدب، فهي علامة تحوّل  
  > وتغيّر جذريّ لا في المفهوم الأدبيّ وحسب، بل وهذا أكثر أهميّة بكثير، في الحساسيّة الأدبيّة في ذلك العصر.»  
- Texte :
  - **1. Thèse : le poète, médiateur et père de la langue** :
    > إنّ خير الوسائل، بل الوسيلة الوحيدة لإحياء اللّغة هي في قلب الشّاعر وعلى شفتيه وبين أصابعه،  
    > فالشّاعر هو الوسيط بين قوّة الابتكار والبشر، وهو السّلك الذي ينقل ما يُحدثه عالم النّفس إلى عالم  
    > البحث، وما يُقرّره عالم الفكر إلى عالم الحفظ والتدوين.  
    > الشّاعر أبو اللّغة وأمّها، تسير حيثما يسير وتربض أينما يربض، وإذا ما قضى₁ جلست على قبره  
    > باكية مُنتَحبةً حتّى يمُرَّ بها شاعرٌ آخر ويأخذ بيدها.  
    > وإذا كان الشّاعر أبا اللّغة وأمّها فالمُقلِّدُ ناسج كفنها وحافر قبرها.  
  - **2. Qui est le poète ? Qui est l'imitateur ?** :
    > أعني بالشّاعر كلّ مُخترِع كبيرا كان أو صغيرا، وكلّ مُكتشف قويّا كان أو ضعيفا، وكلَّ مُختلِق₂  
    > عظيما كان أو حقيرا، وكلَّ مُحبٍّ للحياة المُجرّدة إماما كان أو صعلوكا، وكلّ من يقف متهيّبا أمام  
    > الأيّام واللّيالي فيلسوفا كان أو ناطورا للكروم.  
    > أمّا المقلّد فهو الذي لا يكتشف شيئا ولا يختلق أمرا بل يستمدّ حياته النفسيّة من مُعاصريه ويصنع  
    > أثوابه المعنويّة من رُقَعٍ يجزّها من أثواب من تقدّمه.  
  - **3. Les exemples du poète-inventeur** : le laboureur dont la charrue « يختلِفُ ولو قليلا » de celle de son père, le jardinier qui tire d'une fleur jaune et d'une rouge une fleur orange, le tisserand aux dessins nouveaux ; puis :
    > أعني بالشّاعر الملاّح الذي يرفع لسفينة ذات شراعين شراعا ثالثا، والبنّاء الذي يبني بيتا ذا بابين  
    > ونافذتين بين بيوت كلّها ذات باب واحد ونافذة واحدة، والصبّاغ الذي يمزج الألوان التي لم يمزجها  
    > أحد قبله فيستخرج لونا جديدًا، فيأتي بعد الملاّح والبنّاء والصبّاغ من يدعو ثمار أعمالهم بأسماء  
    > جديدة فيُضيف بذلك شراعا إلى سفينة اللّغة ونافذة إلى بيت اللّغة ولونا إلى ثوب اللّغة.  
  - **4. L'imitateur, contre-exemple** :
    > أمّا المُقلّد فهو ذاك الذي يسير من مكان إلى مكان على الطّريق التي سارت عليها ألف قافلة وقافلة  
    > ولا يحيد عنها مَخافة أن يتيه ويضيع، ذاك الذي يتبع بمعيشته وكسب رزقه ومأكله ومشرَبه وملبسه  
    > تلك السّبل المطروقة التي مشي عليها ألف جيل وجيل فتظلّ حياته كرجع الصّدى ويبقى كيانه كظلّ  
    > ضئيل لحقيقة قصيّة لا يعرف عنها شيئا ولا يُريد أن يعرف.  
- `اعرف، الشرح` :
  > 1 - قضى : (ق،ض،ي) قضى يقْضَى قضاء : مات.  
  > 2 - مُختلق : (خ،ل، ق) اسم فاعل من اختلق. واختلق الشّيء ابتدعه على مثال لم يُسبَق إليه.  
- `فكّك` :
  > أخضع جبران نصّه لبناء حجاجيّ كشف من خلاله موقفه من مسألة التقليد والتجديد.حدّد مقاطع النصّ في  
  > ضوء الخطّة الحجاجيّة التي اعتمدها جبران للإقناع بوجاهة موقفه.  
- `حلّل` :
  > 1 - هل تستطيع من خلال مقام القول وخصائص الخطاب أن ترصد ملامح المتقبّل الذي صاغ له جبران  
  > هذا النصّ ؟  
  > 2 - مثّلت المقابلة عماد الخطّة الحجاجيّة التي أقام عليها جبران خطابه في هذا النصّ. حدّد مواطنها  
  > وأشكالها مبرزا أثرها في الانتصار لما ذهب إليه جبران من مفهوم طريف للأدب.  
  > 3 - كيف صوّر جبران الابتكار والإبداع في هذا النص ؟ هل لك أن تستخلص من ذلك مفهوم الأدب عنده ؟  
  > 4 - ما علّة رفض جبران خليل جبران للتّقليد ؟  
- `قوّم` :
  > هل حقّق الأدباء الرّومنطيقيّون حقّا ما دعا إليه جبران من ضرورة التجديد وابتعدوا بذلك عن شبح الاتّباع  
  > والتّقليد ؟ حرّر في ذلك نصّا حجاجيّا تعتمد فيه النصّوص التكميليّة الواردة في هذا المحور وتستلهم فيه  
  > حججك ممّا درست من نصوص جبران وإيليا أبي ماضي والشّابي وعلي محمود طه.  
- `توسّع` :
  > 1 - قارن ما ذهب إليه جبران في هذا النصّ بما تضمّنته نصوص هذا المحور من شذرات منتخبة من كتاب  
  > ميخائيل نعيمة « الغربال ». وارصد من خلال مقارنتك مفهوم الأدب كما تصوّره الرّومنطيقيّون العرب.  
  > 2 - رغم الهوّة الزمنيّة الفاصلة بين الشعراء المولّدين في القرن الثاني والرّومنطيقيّين العرب، فإنّ التجديد كان  
  > هاجسا مشتركا بينهم. قارن بين مظاهر التجديد في التجربتين. هل تستخلص من ذلك تحوّلا في مفهوم  
  > الأدب ؟  
- `إضاءات` :
  > * اعتمد جبران في حجاجه التمثيل قالبا بيانيّا صاغ من خلاله مواقفه. ويتجلّى ذلك مثلا من خلال اعتبار  
  > الشّاعر خالقا للّغة واعتبار المقلّد قاتلها «وإذا كان الشّاعر أبا اللّغة وأمّها فالمُقلِّدُ ناسج كفنها وحافر قبرها.».  
  > وهذا الإجراء الأسلوبيّ ، فضلا عن قيمته الجماليّة، يدعم الوظيفة التأثيريّة في الخطاب التي تبرز مقوّماتها من  
  > خلال :  
  > - قرينة الرّتبة : إذ في تقديم الشّاعر على المقلّد إبراز لفضل الشّاعر وإيحاء برفض المقلّد.  
  > - قرينة التركيب : وتبرز من خلال التلازم الذي انتظم الجملة للمقارنة والمقابلة.  
  > - قرينة المعجم والحقل الدّلالي : فما بين صورة الشّاعر والمقلّد تقابلا بين حقلين يُعلن أوّلهما معاني  
  > الولادة والخلق ويكشف ثانيهما دلالة العدم والموت.  
- `شذرات` — **سلمى الخضراء الجيّوسي**, même ouvrage, ص 134 : جبران a servi la poésie arabe de trois façons, par « نثره الشّعريّ », par « شعره », par ses écrits « عن الشّعر واللّغة والفنّ عموما ». Il est « كاتب نثر بالدّرجة الأولى » ; beaucoup de poètes et d'écrivains des années trente et quarante ont subi son influence directe. (Le manuel répète par erreur « النّثر الذي كتبه أيضا » [sic].)

### نصوص مختارة — 2. الكون الشعريّ (textes 9–20, p.52–91)

**Texte 9 — « ٱلْمِعْرَاجُ »** · **علي محمود طه** · mètre **(من المتقارب)** · **12 vers** · « أفراح الوادي », in « ديوان علي محمود طه », ص 205, دار العودة, بيروت 1988 · **p.53–54**.

- `تمهيد` :
  > تميّز الرّومنطيقيّون بعودتهم إلى النّصوص الدّينيّة لتوظيفها رموزا ضمّنوها أدبهم وقد سما هذا  
  > التّوظيف بآثارهم فأكسبها روحيّا تناغم ورغبتهم في التّسامي إلى عوالم المطلق والمثال.  
- Poème :
  > 1- إلى قمّةِ الزّمَنِ الغَابِرِ — سمَتْ رَبَّةُ الشِّعْرِ بالشَّاعِرِ  
  > 2- يَشُقُّ الأثيرَ صَدًى عَابِرًا — وَ رُوحًا مُجَنَّحَةَ الخَاطِرِ  
  > 3- مَضَتْ حُرّةً مِنْ وِثَاقِ الزَّمَانِ، — وَمِنْ قَبْضَةِ الجَسَدِ الآسِرِ  
  > 4- و أوْفَتْ عَلَى عَالَمٍ لَمْ يَكُنْ — غَرِيبًا عَلى أَمْسِهَا الدَّابِر  
  > 5- نَمَتْ فِيهِ بَيْنَ بَنَاتِ السَّدِيمِ₁ — وَ شَبَّتْ مَعَ الفَلَكِ الدَّائِرِ  
  > 6- تُلَقِّنُ سِيرَتَهَا فِي الحَيَاةِ — وَ تَنْطِقُ بِالمَثَلِ السَّائِرِ  
  > 7- وَ تَرْسُمُ أَسْمَاءَ مَا عُلِّمَتْ — مِنَ القَلَمِ المُبْدِعِ القَادِرِ  
  > 8- مَشَاهِدُ شَتَّى وَعَتْهَا العُقُولُ — وَغَابَتْ صُوَاهَا₂ عَنِ النَّاظِرِ  
  > 9- و جُودٌ حَوَى الرُّوحَ قَبْلَ الوُجُودِ — وَ مَاضٍ تَمَثَّلَ فِي حَاضِرِ  
  > 10- تَبَدَّى لَهَا فَانْجَلَى شَكُّهَا — وَ ثَابَتْ إِلَى وَعْيِهَا الذَّاكِرِ  
  > 11- وَ أَصْغَتْ فَمَرَّتْ عَلَى سَمْعِهَا — رِوَايَةُ مِيلاَدِهَا الغَابِرِ  
  > 12- هُوَ البَعْثُ فَاسْتَمِعُوا وَاقْرَؤُوا — حَدِيثَ السَّمَاءِ عَنِ الشَّاعِرِ  

- V.9 : « و جُودٌ » est imprimé avec le و détaché et sans voyelle [sic] ; lire probablement وُجُودٌ. Ne rien interroger dessus.

- `اعرف، الشرح` :
  > 1 - السّديم : (س،د،م) الضّباب الرّقيق.والسّديم كذلك الماء المُندفق. السّديم : كثير الذِّكْر.  
  > 2 - صُواها : (ص،و،ي) الصوّةُ حجر يكون علامة في الطّريق، والجمع صُوًى وأصواء جمع الجمع.وقيل  
  > الصُّوى والأصواءُ الأعلامُ المنصوبة المرتفعة في الفيافي والمفازة المجهولة يُستَدَلُّ بها على الطّريق.  
- `فكّك` :
  > انبنى الخطاب في النصّ على المراوحة بين الإجمال والتفصيل: تبيّن مظاهر هذه المراوحة وآثارها في بنية النصّ.  
- `حلّل` :
  > 1 - تتبّع الأفعال والصّفات التي أسندها علي محمود طه إلى الشّاعر وروحه.ماذا تستخلص منها ؟  
  > 2 - كيف صوّر علي محمود طه صلة الشّاعر بعالم السّماء ؟ هل في هذا التصوير ما يتقاطع مع معاني النبوّة  
  > التي كثيرا ما أصبغها الرّومنطيقيّون على الشّاعر ؟  
  > 3 - استدعى الشّاعر قصّة خلق الإنسان وضمّنها موقفه من الشّاعر والشّعر : استخرج من النصّ القرائن  
  > الدّالة على هذه القصّة وحلّلها مبيّنا دلالتها على منزلة الشاعر من الأدب الرّومنطيقيّ.  
  > 4 - كيف تشكّلت صورة الزّمن في هذه القصيدة ؟ قارنها بصورة الزّمن في الشعر العربيّ القديم.ماذا  
  > تستخلص من هذه المقارنة ؟  
- `قوّم` :
  > هل في غنائيّة علي محمود طه عن الشّاعر ما يميّز بين شاعر مقلّد وآخر مجدّد أم هي حكر على فئة من الشّعراء  
  > دون أخرى ؟ حرّر في ذلك نصّا حجاجيّا قصيرا داعما مواقفك بشواهد نصيّة دقيقة من القصيدة.  
- `توسّع` :
  > صوّر علي محمود طه الجسد سجنا آسرا يحول دون تحرّر الشّاعر.ما مرجع هذا الموقف ؟ وهل يكشف لك  
  > عن بعض مصادر الرّومنطيقيّة في الأدب العربيّ ؟  
- `إضاءات` :
  > « يَشُقُّ الأثيرُ صدًى عابرا و روحا مُجَنَّحَةَ الخاطرِ »  
  > أقام علي محمود طه الصّورة في هذا البيت على الحال وظيفة نحويّة رسمت هيئة الشّاعر في سموّه وقد عاضد  
  > هذه الوظيفة النحويّة بالتشبيه البليغ قالبا بيانيّا دقّت فيه الحدود الفاصلة بين المشبَّه (الشاعر) والمشبّه به  
  > (الصدى،الرّوح المجنّحة) فغاب وجه الشّبه غيابا علّته اشتراك طرفي التشبيه في صفة أو صفات دون غيرها.  
  - ⚠️ Le poème p.53 porte « الأثيرَ » (v.2), la reprise p.54 « الأثيرُ » : les deux sont imprimés ainsi.
- `شذرات` — **د. محمّد قوبعة**, « الرّومنطيقيّة ومنابع الحداثة في الشعر العربيّ », ص 442, كليّة الآداب منّوبة 2000 : **l'âme du monde**.
  > شاعت بين الرّومنطيقيّين فكرة مؤدّاها أن لا إدراك لحقيقة العالم إلاّ إذا سلّمنا بأنّ للعالم روحا تسهر على  
  > النظام العجيب الذي يسيرُ الكونُ وَفقه،سهرا يمكّنها من ضبط انسجامه وتناسقه.حتّى تنكشف الوحدة  
  > الكونيّة وتبدو للشّاعر فيتغنّى بها وقد أحسّ أنّه صار عنصرا من عناصرها وسما عن الدَّرك الذي تردّى فيه  
  > الإنسان العاديّ عبد العادات والتقاليد والرّؤية المبنيّة على أساس عقليّ،وهو إحساس يميّز الشّاعر من سائر  
  - Ce sentiment distingue le poète des autres hommes, mais il fait naître « همّا وغمّا » : la distance entre « الموجود والمنشود ». Pour la dire, le poète trouve « في الأسطوريّ والرّمزيّ خير سند للتعبير ».

**Texte 10 — « مُنَاجَاةُ أَرْوَاحٍ »** · **جبران خليل جبران** · prose poétique dialoguée · « دمعة وابتسامة », ص 182–187, مؤسّسة نوفل, ط 2, 1984 · **p.55–58**.

- `تمهيد` :
  > تعجّ كتابات الرّومنطيقيّين بالمناجاة صيغة تعبيريّة تكشف إحساسهم بالضّيق من العالم ودنيا النّاس التي  
  > ملأتها المطامع والأحقاد.وقد تكاثف هذا النّوع من الكتابات في أدب جبران والتبس في الكثير من الأحيان  
  > بفنّ الخاطرة ليكون مشحونا بطاقة شعريّة لم تمنع جمال العبارة من أداء جليل المواقف الرّافضة الثّائرة التي عبّر  
  > من خلالها جبران عن توقه إلى عالم بديل عن الموجود المرفوض.  
- Texte : deux âmes se parlent dans la nuit. **Lui** est dans la ville (« أسكر سكّان المدينة وبقيت وحدي صاحيا »), **elle** est au Liban, dans la nature (« واقفة تحت أغصان اللّوز المزهرة »). Les répliques, ouvertes par un tiret, se répondent deux à deux. (« ها أنا ذا يا حبيتي » [sic], p.55 : c'est elle qui répond à lui, le mot est imprimé ainsi.)
  - **1. L'appel** :
    > استيقظي يا حبيبتي ! استيقظي لأنّ روحي تناديك من وراء البحار الهائلة ونفسي تمدّ جناحيها نحوك  
    > فوق الأمواج المزبدة الغضوب. استيقظي، فقد سكنت الحركة وأوقف الهدوء ضجّة سنابك الخيل  
    > ووقع أقدام العابرين. وعانق النوم أرواح البشر، فبقيت وحدي مستيقظا، لأنّ الشّوق ينتشلني كلّما  
    > أغرقني النعاس، والمحبّة تدنيني إليك عندما تقصيني الهواجس₁. قد تركت مضجعي يا حبيبتي خوفا  
    > من أخيلة السلوّ المختبئة بين طيّات اللّحاف، ورميت بالكتاب لأنّ تأوّهي قد أباد السّطور من صفحاته  
    > فأصبحت خالية بيضاء أمام عيني. استيقظي! استيقظي يا حبيبتي واسمعيني.  
  - **2. La réponse, et l'invitation à parler** :
    > - ها أنا ذا يا حبيتي ! قد سمعت نداءك من وراء البحار وشعرت بملامس جناحك، فانتبهت وتركت  
    > مخدعي وسرت على الأعشاب فتبلّلت قدماي وأطراف ثوبي من ندى اللّيل. ها أنا واقفة تحت أغصان  
    > اللّوز المزهرة أسمع نداء نفسك يا حبيبي !  
    > - تكلّمي يا حبيبتي ! ودعي أنفاسك تسيل مع الهواء القادم نحوي من أودية لبنان. تكلّمي، فلا  
    > سامع غيري، لأنّ الظّلمة قد دحرت جميع المخلوقات إلى أوكارها والنعاس أسكر سكّان المدينة وبقيت  
    > وحدي صاحيا.  
  - **3. Les répliques croisées — la nuit** (elle : la nature ; lui : la ville) :
    > - قد نسجت السّماء نقابا من أشعّة القمر وألقته على جسد لبنان يا حبيبي !  
    > - قد حاكت السّماء من ظلمة اللّيل رداء كثيفا مبطّنا بدخان المعامل وأنفاس الموت وسترت به أظلع  
    > المدينة يا حبيبتي !  
    > - قد رقد سكّان القرى في أكواخهم القائمة بين أشجار الجوز والصّفصاف وتسابقت نفوسهم  
    > نحو مسارح الأحلام يا حبيبي !  
    > - قد أناخت أحمال الذّهب قامات البشر، وأوهنت₂ عقبات المطامع ركبهم، وأثقلت المتاعب  
    > أجفانهم، فارتموا على الفراش وأشباح الخوف والقنوط₃ تعذّب قلوبهم يا حبيبتي.  
    > - قد سرت في الأودية أخيلة الأجيال الغابرة، وحامت على الرّوابي أرواح الملوك والأنبياء، فانثنت  
    > فكرتي نحو مسارح الذّكرى وأرتني عظائم الكلدانيّين* وفخامة الآشوريّين* ونبالة العرب.  
    > - قد سرت في الأزقّة أرواح اللّصوص القاتمة، وظهرت من شقوق النوافذ رؤوس أفاعي الشّهوات،  
    > وجرت في منعطفات الشّوارع أنفاس الأمراض ممزوجة بلهاث المنايا، فأزاحت الذّكرى ستائر النسيان  
    > وأرتني مكاره سدوم* وآثار عامورة*.  
    > - قد تمايلت الأغصان يا حبيبي وتحالف حفيفها مع خرير ساقية الوادي وتردّدت على مسامعي نشيد  
    > سليمان* ورنّات قيثارة داود* وأغاني الموصلي*.  
    > - قد ارتعشت نفوس أطفال الحيّ وأقلقهم الجوع، وتسارعت تنهّدات الأمّهات المضطجعات على  
    > أسرّة الهمّ واليأس، وراعت أحلام العوز قلوب الرّجال المقعدين، فسمعت نواحا مرّا وزفيرا متقطّعا  
    > يملأ الضّلوع ندبا ورثاء.  
    > - قد فاحت روائح النرجس والزّنبق وعانقت عطر الياسمين والبيلسان₄ ثمّ تمازجت بأنفاس الأرز₅  
    > الطيّبة وسرت مع تموّجات النّسيم فوق الطّلول المتشعّبة والممرّات الملتوية، فملأت النفس انعطافا  
    > ومنحتها حنينا إلى الطّيران.  
    > - قد تصاعدت روائح الأزقّة الكريهة واختمرت بجراثيم العلل، ومثل أسهم دقيقة خافية قد  
    > خدشت الحسّ وسمّمت الهواء.  
  - **4. Le matin dans la nature** :
    > - ها قد جاء الصباح يا حبيبي وداعبت أصابع اليقظة أجفان النّيام وفاضت الأشعّة البنفسجيّة من وراء  
    > اللّيل وأزالت غشاء اللّيل عن عزم الحياة ومجدها، فاستفاقت القرى المتّكئة بهدوء وسكينة على كتفي  
    > الوادي وترنّمت أجراس الكنائس وملأت الأثير نداء مستحبّا معلنة بدء صلاة الصّبح، فأرجعت  
    > الكهوف صدى رنينها، كأنّ الطّبيعة بأسرها قامت مصلّية. قد غادرت العجول مرابضها وتركت قطعان  
    > الغنم والماعز حظائرها وانثنت نحو الحقول ترتعي رؤوس الأعشاب المتلمّعة بقطر النّدى، ومشى أمامها  
    > الرّعاة ينفخون الشبّابات₆ ووراءها الصّبايا المتأهّلات مع العصافير بقدوم الصّباح.  
  - **5. Le matin dans la ville** :
    > - قد جاء الصباح يا حبيبتي وانبسطت فوق المنازل المكردسة₇ أكفّ النّهار الثقيلة، فأُزيحت السّتائر  
    > عن النّوافذ وانفتحت مصاريع الأبواب، فبانت الوجوه الكالحة والعيون المعروكة، وذهب التّعساء إلى  
    > المعامل وداخل أجسادهم يقطن الموت في جوار الحياة. وعلى ملامحهم المنقبضة قد بان ظلّ القنوط  
    > والخوف، كأنّهم منقادون قهرا إلى عراك هائل مهلك. ها قد غصّت الشّوارع بالمسرعين الطّامعين،  
    > وامتلأ الفضاء من قلقلة الحديد ودويّ الدّواليب وعويل البخار، وأصبحت المدينة ساحة قتال يصرع  
    > فيها القويّ الضّعيف ويستأثر الغنيّ الظّلوم بأتعاب الفقير المسكين.  
  - **6. Le couple final** :
    > - ما أجمل الحياة ههنا يا حبيبي، فهي مثل قلب الشّاعر المملوء نورا ورقّة.  
    > - ما أقسى الحياة ههنا يا حبيبتي ، فهي مثل قلب المجرم المفعم بالإثم والمخاوف.  
- `اعرف، الأعلام` :
  > * الكلدانيّون : نسبة إلى الكلدان وهم النساطرة أو الآشوريّون، طائفة من المسيحيّين ينتسبون إلى نسطور  
  > بطريرك القسطنطينيّة. سكنوا الموصل وأرمينيا.نشروا المسيحيّة في إيران والهند والصّين انضمّ قسم منهم إلى  
  > الكثلكة وتشتّتوا بعد الحرب العالميّة الأولى.  
  > * الآشوريّون : من أصول ساميّة ملك زعماؤهم في ما بين النهرين منذ القرن 18 (ق م). أسّسوا إمبراطورية  
  > واسعة ازدهرت في القرن 14 (ق م). سيطروا على بلاد الشّرق وبلغوا شواطئ المتوسّط وفينيقيا  
  > ومصر.كانت مدنهم مهد حضارة متقدّمة أهمّها : آشور وكلخ ونينوى وقد دالت دولتهم بتحالف الميديّين  
  > والبابليّين وكان ذلك سنة 612 (ق م).  
  > * سليمان : نبيّ ملك إسرائيل نحو سنة 970 - 935 (ق م) ابن داود النبيّ بلغت المملكة في عهده أوج  
  > مجدها.شيّد هيكل أورشليم وقد اشتهر بالحكمة والقدرة الخارقة على تسخير الحيوان والجان.  
  > * داود : ( نحو 1010 - 970 ق م ) ثاني ملوك اليهود ووالد سليمان الحكيم وأحد أجداد المسيح.نبيّ اشتهر  
  > بقتله جليات الجبّار أو جالوت.خلف شاوول في الملك وهو لا يزال في أوّل شبابه يرعى قطعان أبيه.أسّس  
  > مملكة يهوذا وجعل العاصمة أورشليم.وإليه يُنسب سفر المزامير.  
  > * الموصليّ : (125 ه - 188 ه ) إبراهيم وكنيته أبو إسحاق واحد من كبار المغنّين في نهاية العصر الأمويّ  
  > وبداية العصر العبّاسي.يعتبر واحدا ممّن طوّروا الموسيقى العربيّة شأنه في ذلك شأن تلميذه زرياب وابنه  
  > إسحاق الذي أخذ عن أبيه الموسيقى وبرع في الأدب وعلوم العصر. عاصر الابن وأباه عهد الخلافة العباسيّة  
  > الزّاهر وساهما في إذكاء الحياة الثقافيّة والفكريّة فيها.  
- `اعرف، الأماكن` :
  > صادوم أو سدوم وعامورة :  
  > مدينتان كنعانيّتان قديمتان حلّت بهما كارثة أرضيّة في القرن 19 (ق م) فخربتا مع مدن أخرى واقعة جنوبيّ  
  > البحر الميّت.ويذكر العهد القديم والقرآن أنّهما أحرقتا بالنّار والكبريت وصار أهلهما أعمدة من الملح  
  > قصاصا على فسادهم وشذوذهم بعد أن دعاهم النبيّ لوط إلى نبذ تلك الأخلاق وإلى ديانة التوحيد.  
- `اعرف، الشرح` :
  > 1 - الهواجس : (ه ،ج، س) جمع هاجس اسم فاعل مشتقّ من فعل هجَسَ وهجُس وهجِس هجْسا  
  > الشّيءُ في صدره :خطر بباله والهاجس ما وقع في خَلَدك.  
  > 2 - أوهنت : ( و،ه ، ن ) فعل مزيد بحرف مشتقّ من فعل وهَن يَهِنُ وهْنا أضعفه ووهُن يُوهَن  
  > وهْنا ووهَنا ضعُف في الأمر أو العمل.  
  > 3 - القنوط : (ق،ن،ط) مصدر من فعل قنَط قُنوطا يئس فهو قنِط وقانط و قَنوطٌ.  
  > 4 - البيلسان : شجر أزهاره صغيرة بيضاء عطرة الرّائحة يُستعمل في الأدوية ويُسمّى أيضا الخمَان.  
  > 5 - الأَرْزُ   : شجر حرجيّ من فصيلة الصنوبريّات يشتهر بصلابة خشبه وجودته وهو على أنواع  
  > كثيرة أشهرها أرز لبنان.  
  > 6 - الشبّابات : نوع من المزامير  
  > 7 - المكردسة : (ك ، رد، س) اسم مفعول من فعل كردس مشى وقارب خطوه كالمقيّد. والخيلَ  
  > جمعها وجعلها كتيبة كتيبة والشّيء أوثقه وقيّده.  
- `فكّك` :
  > حدّد نمط الكتابة في هذا النصّ وارصد من خلال خصائص هذا النّمط بنية الخطاب في النصّ وتركيبته المقطعيّة.  
- `حلّل` :
  > 1 - استخرج من المخاطبات أبرز الأعمال اللّغويّة المتواترة وارصد أثرها في التعبير عن مواقف المتناجيين.  
  > 2 - ينتسب كلّ طرف من أطراف الخطاب إلى مرجعيّة مكانيّة رسم ملامحها في مخاطباته : استخرج ملامح  
  > المكانين وحلّل طرائق التعبير عنها مستخلصا منها بعض خصائص الرّؤية الرّومنطيقيّة.  
- `قوّم` :
  > هل تشاطر جبران رأيه في المدينة ؟ ادعم مواقفك بما تراه مناسبا من الحجج وحرّر فقرة حجاجيّة في ذلك.  
- `توسّع` :
  > حضرت المدينة في الأدب الرّومنطيقيّ حضورا متميّزا مُحّضت معه رمزا لعالم الفوضى والقيم المرذولة: عُد  
  > إلى ما درست من فنّ الأقصوصة واستخرج من تلك الأقاصيص صورة المدينة فيها لتقارنها بصورتها عند  
  > الأديب الرّومنطيقيّ.  
- `إضاءات` :
  > * «تكلّمي، فلا سامع غيري، لأنّ الظّلمة قد دحرت جميع المخلوقات إلى أوكارها والنعاس أسكر سكّان  
  > المدينة وبقيت وحدي صاحيا.»  
  > أجرى جبران خطابه عن الظّلمة والنّعاس على الاستعارة المكنيّة ففي حديثه عن الظّلمة شبّهها بالجيش  
  > المحارب الذي يطارد فلول الأعداء وحذف المشبّه به وأشار إليه بلازم من لوازمه وهو الفعل ''دحر'' وفي حديثه  
  > عن النّعاس شبّهه بالخمرة وحذف المشبّه به وأشار إليه بلازم من لوازمه وهو الفعل ''أسكر''. وفي هذا النصّ  
  > يتواتر استعمال الاستعارة في أشكال مختلفة : ابحثْ عنها وبيّن أثرها في تحميل خطاب جبران بطاقة جماليّة  
  > مخصوصة اختزنت في ذاتها مواقف الرّجل من عالم الفوضى والنّاس.  
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 224 :
  > إنّ جبران ثورة. والثّورة ليست بنت ساعتها. بل هي مجموع عوامل متعدّدة تخزنها الأيّام في صدر الحياة،  
  > حتّى إذا ما جاش جأشها ضاق بها ذلك الصّدر فتفجّرت قذائف وعواصف. وجبران ليس ابن يومه بل هو  
  > مجموع عواطف وميول أمّة قضت على نفسها، أو قضت عليها الأقدار،أن تعيش أجيالا تنطق بلسانها، أمّا  
  > قلبها فصامت منكمش. وأن تسير قانعة ضائعة في طريق مفروشة بالشّوك محجوبة عن عين الشّمس، أمّا  
  > روحها فتحلم بسبيل نيّر على جانبيه ورود ورياحين.  

**Texte 11 — « مُنَاجَاةُ عُصْفُورٍ »** · **أبو القاسم الشّابيّ** · mètre **(من الكامل)** · **22 vers** · « أغاني الحياة », ص 105–107, الدار التونسيّة للنّشر, ط 7, 1985 · **p.59–62**.

- `تمهيد` :
  > شاع خَطَأً بين بعض الدّارسين أنّ حُضُورَ الأسطوريّ في الشعر العربيّ قد ارتبط بروّاد الشّعر الحرّ  
  > وأصحاب النّزعة الرمزيّة في الشّعر. غير أنّ النّاظر في موروث القصيدة العربيّة عامّة وفي شعر الشابي خاصّة  
  > يُدرك للأسطوريّ حضورا جليلا في أغاني الحياة تجلّى في مفردات أسطوريّة مختلفة وصور متعدّدة تستدعي  
  > الأسطوريّ وتستحضره. ومن بين هذه الصّور نذكر صورة الطائر وفي شأنها يقول الأستاذ هشام الرّيفي في  
  > مقاله الخطّ والدّائرة:الأسطوريّ في « أغاني الحياة »:« الطّائر في أدب الشابيّ مطيّة لنسق أسطوريّ وجَسَدٌ لهُ.  
  > عنْهُ تفتّقت كثرة من الصّور وعليه عُقِدَتْ قصائد أو مقاطع من قصائد.»  
- Poème (v.12 « حَيُث » [sic] ; v.17 reprend v.1 mot pour mot) :
  > 1- يَا أَيُّهَا الشَّادِي المُغَرِّدُ هَهُنا — ثَمِلاً بِغِبْطة قَلْبِه المَسْرُورِ  
  > 2- مُتَنَقِّلاً بَيْن الخَمَائِل تاليا — وَحْيَ الرَّبِيعِ السَّاحِرِ المَسْحُورِ  
  > 3- غَرِّدْ فَفِي تِلْكَ السُّهُولِ زَنَابِقٌ — تَرْنُو إِلَيْكَ بِنَاظِرٍ مَنْظُورِ  
  > 4- غَرِّدْ فَفِي قَلْبِي إِلَيْكَ مَوَدَّةٌ — لَكِنْ مَوَدَّةَ طَائِرٍ مَأْسُورِ  
  > 5- هَجَرَتْهُ أَسْرَابُ الحَمَائِمِ وَ انْبَرَتْ — لِعَذَابِهِ جِنِّيَةُ الدَّيْجُورِ...  
  > 6- غَرِّدْ وَ لاَ تَرْهَبْ يَمِينِي، إنَّني — مِثْلُ الطُّيُورِ بِمُهْجَتي وَ ضَمِيرِي  
  > 7- لَكِنْ لَقَدْ هَاضَ₁ التُّرابُ مَلاَمِعِي₂ — فَلَبِثْتُ مِثْلَ البُلْبُلِ المَكْسُورِ  
  > 8- أَشْدُو بِرَنَّاتِ النِّياحَةِ وَ الأَسَي — مَشْبُوبَةً بِعَوَاطِفِي وَ شُعُورِي  
  > 9- غَرِّدْ وَ لاَ تَحْفَلْ بِقَلْبِي إِنَّه — كَالمِعْزَفِ ، المُتَحَطِّمِ ، المَهْجُورِ  
  > 10- آهٍ مِنَ النَّاسِ الذِين بَلَوْتُهُمْ — فَقَلَوْتُهُم₃ في وِحْشَتِي وَ حُبُورِي  
  > 11- وَ إِذَا دَخَلْتُ إِلَى البِلاَدِ فَإِنَّ أَفْكَا — رِي تُرَفْرِفُ فِي سُفُوحِ الطُّورِ  
  > 12- حَيُث الطَّبِيعَةُ حُلْوَةٌ فَتَّانَةٌ — تَخْتَالُ بَيْنَ تَبَرُّجٍ وَ سُفُورِ  
  > 13- مَاذَا أَوَدُّ مِنَ المَدِينَةِ وَ هْيَ غَارِقَةٌ — بِمَوَّارِ₄ الدَّمِ المَهْدُورِ ؟  
  > 14- مَاذَا أَوَدُّ مِنَ المَدِينَةِ ، وَ هْيَ لاَ — تَرْثِي لِصَوْتِ تَفَجُّعِ المَوْتُور₅ ؟  
  > 15- مَاذَا أَوَدُّ مِنَ المَدِينَةِ ، وَ هْيَ لاَ — تَعْنُو لِغَيْرِ الظَّالِمِ الشِرِّيرِ ؟  
  > 16- مَاذَا أَوَدُّ مِنَ المَدِينَةِ ، وَ هْيَ مُرْتَادٌ — لِكُلِّ دَعَارَةٍ وَ فُجُور ؟  
  > 17- يَا أَيُّهَا الشَّادِي المُغَرِّدُ هَهُنا — ثَمِلاً بِغِبْطة قَلْبِه المَسْرُورِ  
  > 18- قَبِّلْ أَزَاهِيرَ الرَّبِيعِ ، وَ غَنِّهَا — رَنَمَ الصَّبَاحِ الضَّاحكِ المَحْبُورِ  
  > 19- وَاشُرَبْ مِنَ النَّبْعِ، الجَميل، المُلْتَوِي — ما بَيْنَ دَوْحِ صَنَوْبَرٍ وَ غَدِيرِ  
  > 20- واتْرُكْ دُمُوعَ الفَجْرِ فِي أَوْرَاقِهَا — حَتَّى تُرَشّفَهَا عَرُوسُ النُّورِ  
  > 21- فَلَرُبَّما كَانَتْ أَنِينًا صَاعِدًا — فِي اللَّيْلِ مِنْ مُتَوَجِّعٍ ، مَقْهُورِ  
  > 22- ذَرَفَتْهُ أَجْفَانُ الصَّبَاحِ مَدامِعًا — أَلاَّقَةً ، فِي دَوْحَةٍ وَ زُهُورِ  
- `اعرف، الشرح` :
  > 1 - هَاضَ   : (ه،ي،ض) هاض الشيء هَيْضًا : كَسَرَهُ. وهاض العظم يهيضُهُ:كسَرَهُ بعد جُبوره وهو  
  > أشدّ ما يكون من الكسرِ.  
  > 2 - مَلاَمِعِي   : (ل،م،ع) جمع مِلْمَع. لَمَع الطّائر بجناحيه يلْمَعُ وألمع بهما : حرّكهما في طيرانه وخفق  
  > بهما. وَيُقال لجناحي الطائر : مِلْمَعاهُ.  
  > 3 - قَلَوْتُ   : (ق،ل،و) قلا يقلو : الإبل ساقها سوقا شديدا وطردها. وقلى يقلي قلًى قليتُه أبغضتُهُ  
  > وكرهتُهُ غاية الكره فتركتُهُ.  
  > 4 - مَوَّار   : (م،و،ر) صيغة مُبالغة من مار يمُور:تحرّك وجاء وذهب.وَ مار الدّمعُ والدم سالَ.  
  > 5 - الموتور   : (و،ت،ر) اسم مفعول من وَتَر. ويُقال : وترتُ الرّجُل إذا قتلتُ لهُ قتيلا وأخذت له  
  > مالا : أوجَدْتُهُ.ويُقال وترتُ الرّجل أفزعته أفزعتُهُ.والوِتْرُ: الحقد والظّغينة.  
- `فكّك` :
  > قسّم أبو القاسم الشّابي قصيدته إلى مقاطع جسّدت تصاعد موقفه من الوجود: جِدْ في بناء النصّ ما يُبرّر  
  > هذا التقسيم ويدعمه.  
- `حلّل` :
  > 1 - استخرج من القصيدة مكوّنات صورة الطّير مبرزا ما تحفل به من أبعاد رمزيّة.  
  > 2 - احتفى الشّاعر بالترديد وسيلةً دعَمت الإيقاع في النصّ وأكسبت المناجاة صياغة مخصوصةً : حدّد مواضع  
  > الترديد في القصيدة وادرس صيغه مبيّنا وقعها في الكشف عن أحوال الشّاعر المتردّد بين الرّفض والتّوق.  
  > 3 - كيف يبدو لك توظيف الشّابيّ لعناصر الطّبيعة في هذه القصيدة ؟  
  > 4 - كيف صوّر الشّابي منزلة الشّاعر في هذه القصيدة ؟ هل تجد في هذه المنزلة ما يتصادى ومعاني الغربة  
  > التي احتفل جبران بتصويرها في أدبه ؟  
- `قوّم` :
  > وازن بين صورة المدينة في هذه القصيدة وصورتها في نصّ جبران « مناجاة أرواح » . ما خصائص الرؤية  
  > الرّومنطيقيّة المتّصلة بهذه الصّورة ؟  
- `توسّع` :
  > 1 - استخرج من النصّ في واديين مميّزات عالم الطبيعة من جهة و مميّزات عالم المدينة والناس من جهة أخرى  
  > وقارن بينهما. ماذا تستخلص من هذه الموازنة ؟  
  > 2 - يتواتر الحديث إلى الطّير وعنها في ''أغاني الحياة'' تواترا جعل قصائد الشّابي تُحيل على بعضها بعضا  
  > ومن أمثال ذلك قصيدته « إلى البُلبل » وفيها يقول :  
  > إنّ في صوتك أوتارَ السّماءِ السّاجعه  
  > و بأعماقك أحلامَ الحياة الرّائعه  
  > و بآفاقكَ فجرا من حياة رائعه  
  > في رياض الطُّهر في تلك المغاني الخالده  
  > ابحث عن هذه القصيدة في ديوان الشّابي وقارن صورة البلبل فيها بقصيدة «مناجاة عصفور» مبيّنا نقاط  
  > التشابه والاختلاف بينهما.  
- `إضاءات` — **valeurs du الإنشاء الطلبيّ** dans le poème :
  > * تواتر توظيف صيغ من الإنشاء الطلبيّ في هذه القصيدة توظيفا شدّ الأبيات إلى بعضها البعض وأسهم في  
  > تأسيس وحدة القصيدة العضويّة.إذ كانت جلّ الصيغ منشدّة إلى النّداء الذي افتتح به الشاعر القصيدة وقد  
  > توزّعت هذه الصيغ في القصيدة كما يلي:  
  > * النّداء: « يا أيّها الشّادي المُغرّدُ.. » وقد نزّل الشاعر المُنادى منزلة القريب رغم استخدامه حرف نداء للبعيد  
  > دلالة على علوّ مرتبته.  
  > * الأمر:« غرّد،رتّل، انشد،قبّل،اشرب،اترك » وقد خرج الأمر عن معناه الحقيقيّ ليكون التماسا في بداية  
  > القصيدة بناء على صلة الشاعر ب«الشّادي المغرّد» وإباحة وإرشادا في خاتمتها بناء على صورة العالم الذي  
  > رسمه الشّاعر للعصفور.  
  > * النهي:« لا ترهب،لا تحفل » وقد أفاد الالتماس لأنّ الشاعر يخاطب العصفور مخاطبة الأنداد.  
  > * الاستفهام:«ماذا أوَدُّ ؟» وقد أفاد اسم الاستفهام «ماذا» نحوا الاستفهام عن غير العاقل ودلّ بلاغة على  
  > إنكار الشاعر عالم المدينة ورفضه له وتحقيره.  
- `شذرات` — **هشام الرّيفي**, « الخطّ والدّائرة : الأسطوريّ في «أغاني الحياة» », ص 316–317, in « دراسات في الشعريّة الشابيّ نموذجا », بيت الحكمة, قرطاج 1988 (p.61–62) : l'aile plus que la voix.
  - L'imagination du poète est « مسكون بهاجس العروج » ; dans ce poème il se plaint à l'oiseau de « الأسر وضعف الجناح وثقل التّراب ». Cinq vers sont cités, dont trois du poème (v.4, 6 et 7) et ces deux-ci :
  > مَا فِي وُجُودِ النَّاسِ مِنْ شَيْءٍ بِه — يَرْضىَ فُؤَادِي أَوْ يُسَرُّ ضَمِيرِي  
  > وَ إِذَا حَضَرْتُ جُمُوعَهُمْ أَلْفَيْتُنِي — مَا بَيْنَهُمْ كَالْبُلْبُلِ المَأْسُورِ  
  - Écho possible d'un vers de **بودلير** : on ne peut trancher, deux poètes peuvent puiser à un même « نمط أعلى ».
  > وما كتب في ذكراه من أنّ «عالم الأدب لم يكد ينصرف لسماع هذا الشّعر السّماويّ ... حتّى فوجئ بنعيه».  
  > وإنّ أدب الشابيّ لأدب سام سماويّ حقّا لما فيه من شوق إلى سماء المثل وما فيه من توق إلى السموّ على  
  > التاريخ.  
  - ⚠️ Dans cette citation, le v.6 porte « مِثْلَ » là où le poème p.59 porte « مِثْلُ » ; les deux vers ci-dessus **ne figurent pas** dans le poème imprimé p.59–60.

**Texte 12 — « الجبَابِرَةُ »** · **جبران خليل جبران** · prose · « العواصف », ص 91–95, منشورات عالم الشّباب, بيروت 2000 · **p.63–66**.

- `تمهيد` :
  > كان للحرب الكونيّة الأولى وقعها الشّديد في نفوس المفكّرين والأدباء والفنّانين. ومن أبرز آثارها رجّة  
  > فكريّة دفعت العديد منهم إلى مساءلة واقع الإنسان وتاريخه والحيرة في مستقبله. ولم ينأ الرّومنطيقيّون العرب  
  > عن مثل هذه المشاغل بل اتّخذوها موضوعا للتّفكير تأجّج لهيب أسئلته بفعل ما كانت تعيشه المنطقة العربيّة من  
  > تخلّف واستعمار.وقد نجحوا في تجاوز الرّؤية المحليّة الضيّقة ليعانقوا أبعادا إنسانيّة كان لها الفضل في الكشف  
  > عن ثراء التجربة الرّومنطيقيّة وفي الاتّجاه بالأدب العربيّ الحديث نحو وجهة إنسانيّة جديدة هي من جوهر  
  > الخالد من الآداب.  
- Texte :
  - **1. Deux sentences d'ouverture, puis le silence du faible** :
    > ليس من يكتب بالحبر كمن يكتب بدم القلب.  
    > وليس السّكوت الذي يُحدثه الملل كالسّكوت الذي يوجده الألم.  
    > أمّا أنا فقد سكتّ لأنّ آذان العالم قد انصرفت عن همس الضّعفاء وأنينهم إلى عويل الهاوية  
    > وضجّتها، ومن الحكمة أن يسكت الضّعيف عندما تتكلّم القوى الكامنة في ضمير الوجود: تلك  
    > القوى التي لا ترضى بغير المدافع ألسنة ولا تقنع بسوى القنابل ألفاظا.  
  - **2. Un temps nouveau** :
    > نحن الآن في زمن أصغرُ صغائرِه أكبرُ من كبائر ما تَقَدَّمَهُ. فالأمور التي كانت تشغل أفكارَنا  
    > وميولَنا وعواطفَنا قد انزوت في الظلّ. والمسائلُ والمشاكلُ التي كانت تتلاعب بآرائنا ومبادئنا قد  
    > توارت وراء نِقاب من الإهمال. أمّا الأحلامُ المُستحَبَّة والأشباحُ الجميلة التي كانت تميس منتقلة على  
    > مسارح وجداننا فقد تبدّدت كالضّباب وحلّ محلّها جبابرة تسير كالعواصف، وتتمايل كالبحار،  
    > وتتنفّس كالبراكين.  
  - **3. Les questions** — que deviendra le monde après le combat des géants ? Le villageois, le berger, le dévot, le poète, le chanteur, la mère, les amants, نيسان, « بلادكم وبلادي » :
    > وما عسى أن يصير إليه العالم بعد أن تنتهي الجبابرة من صراعها ؟ هل يعود القرويّ إلى حقله حيث  
    > زرع الموت جماجم القتلى؟ هل يقود الرّاعي مواشيه إلى مروج مزّقت أديمها السّيوف ويُوردها مناهل  
    > يمتزج ماؤها بنجيع الدّماء؟ هل يركع العابد في هيكل رقصت فيه الشّياطين، ويُردّد الشّاعر قصائدَه أمام  
    > كواكب حُجبت بالدّخان، ويُنغّم المنشد أغانيه في ليل عانقت سكينته الأهوال؟ هل تجلس الأمّ بجانب  
    > سرير رضيعها مرتّلة بهدوء أغاني النّوم وهي لا ترتجف وَجَلاً₁ ممّا سيجلبه الغد؟ هل يلتقي الحبيب  
    > بحبيبته ويتبادلان القبل حيث التقى العدوّ بعدوّه وتبادلا القذائف؟ وهل يعود نيسان إلى الأرض ويستر  
    > بقميصه أعضاءها المكلومة؟ ليت شعري، هل يعود نيسان إلى الحقول ؟ وما عسى تصير إليه بلادكم  
    > وبلادي ؟ وأيّ من الجبابرة يضع يده على تلك التّلال والهضبات التي أنبتتنا وصيّرتنا رجالا ونساء أمام  
    > وجه الشّمس؟  
  - **4. L'âme répond peu** — « النّفس كالقضاء تبصر و لا تتكلّم » : chacun s'interroge sur le destin de la terre, « بعد أن تختمر الجبابرة من دموع الأرامل والأيتام ».
  - **5. La loi de l'évolution** :
    > أنا من القائلين بسنّة النّشوء والارتقاء₂، وفي عُرفي أنّ هذه السّنة تتناول بمفاعيلها الكيانات  
    > المعنويّة بتناولها الكائنات المحسوسة، فتنتقل بالأديان والحكومات من الحَسَنِ إلى الأحْسَنِ انتقالها  
    > بالمخلوقات كافّةً من الْمُنَاسِبِ إلى الأَنْسَبِ. فَلا رجوع إلى الوراء إلاّ فِي الظّاهر ولا انْحطاط إلاّ في  
    > السّطحيِّ.  
    > ولسنّة الارتقاء سُبُل متشعّبة يتفرّع بعضها من بعض ولكنّها متلازمة الأصول، ومظاهر قاسية ظالمة  
    > مظلمة تنكرها الأفكار المحدودة وتتمرّد عليها القلوب الضّعيفة، أمّا خفاياها فعادلة منيرة، متمسّكة  
    > بحقّ أسمى من حقوق الأفراد، محدّقة إلى غرض أعلى من مرام الجماعة، مُصغية إلى صوت يغمر بهوله  
    > وعذوبته تنهّدات المنكوبين وغصّات المتوجّعين.  
  - **6. Les nains, qui crient au retour à la sauvagerie** — des « أقزام » croassent « كالضّفادع » que l'homme sauvage a détruit par « الطّمع والأنانيّة » ce que les générations avaient bâti « بالعلم والفنّ ». Réponse :
    > هذا ما يقوله هؤلاء الذين يقيسون ضمير العالم بمقياس ضمائرهم، ويحلّلون مُراد الوجود بالفكرة  
    > القصيرة التي يستخدمونها لحفظ وجودهم الفرديّ. فكأنّ الشّمس لم تكن إلاّ لتدفئتهم، وكأنّ البحر  
    > لم يُوجَد إلاّ لغسل أرجلهم.  
  - **7. L'origine et la fin des géants** :
    > مِنْ أحشاء الحياة، من وراء المرئيّات، من أعماق الكون المُدْبِرِ حيث تُصان أسرار الكون المُدَبَّر قد  
    > انبثق الجبابرة كالرّيح وتصاعدوا كالغيوم ثمّ تلاقوا كالجبال وهم الآن يتصارعون ليحلّوا مشكلة في  
    > الأرض لا يحلّها غير الصّراع.  
    > أمّا البشر وكلّ ما في رؤوسهم من المدارك والمعارف، وما في قلوبهم من المحبّة والبغضاء، وما يعانق  
    > نفوسهم من الصّبر والجزع والأوجاع فآلات يتناولها الجبابرة ويُديرونها توصّلا إلى غاية علويّة لا بُدّ  
    > من بلوغها.  
  - **8. Promesse** :
    > أمّا الدّماء التي أُهرِقت فسوف تجري أنهارا كوثريّة، وأمّا الدّموع التي نُثِرت فستنبت أزهارا زكيّة،  
    > وأمّا الأرواح التي فاضت فسوف تجتمع وتتألّف وتطلع من وراء الأفق الجديد صباحا جديدا فيعلم  
    > النّاس أنّهم قد ابتاعوا الحقّ في سوق البؤس وأنّ من ينفق في سبيل الحقّ لن يخسر.  
    > وأمّا نيسان فسيعود، لكن من يطلب نيسان من غير كفّ الشّتاء فلن يجده.  
- `اعرف، الشرح` :
  > 1 - وجلاً : (و،ج،ل) مصدر مشتقّ من فعل وَجَل يُوجَلُ وَجَلاً: خاف أو استشعر بالخوف.  
  > 2 - سنّة النّشوء والارتقاء : نظريّة طبيعيّة جاء بها عالم الطّبيعيّات الانجليزي داروين ( 1809 - 1882) اعتبر  
  > فيها أنّ تطوّر الأجناس ناجم عن اختيار طبيعيّ لصالح الأجناس الأكثر أهليّة للبقاء.  
- `فكّك` :
  > ما العلاقة بين جملتي النصّ الأوليين وبقيّة جمله ؟ ماذا تستخلص من ذلك عن نظام المقاطع في النصّ ؟  
- `حلّل` :
  > 1 - تراوحت وظائف الخطاب في النصّ بين التّأثير والتّعبير لتنشئ خطابا حجاجيّا اختزل في ذاته موقف  
  > جبران خليل جبران ممّن نعتهم بالجبابرة . وضّح ذلك واشرحه في ضوء ما استخدمه جبران من أعمال  
  > لغويّة ووسائل تعبيريّة تحقّق وظيفتي التعبير والتّأثير.  
  > 2 - ما قيمة الأسئلة التي كثّف جبران من طرحها في هذا النصّ ؟  
  > 3 - استخرج من النصّ صورة الجبابرة وحلّل أبعادها الأدبيّة والفكريّة والحضاريّة.  
- `قوّم` :
  > قارن هذا النصّ بما درسته من نصوص جبران . وادرس مواطن التّشابه والاختلاف بينها بنية ودلالة وموقفا.  
- `توسّع` : لأبي القاسم الشّابي قصيدة عنوانها : « إلى اتطاغية » [sic, pour الطّاغية] يقول في مطلعها :
  > ألا أيّها الظّالم المستبدّ — حبيب الظّلام عدوّ الحياة  
  > * اُنثر قصيدة الشّابي تلك في أسلوب تُحاكي فيه أسلوب جبران خليل جبران.  
  > * قارن قصيدة الشّابي بنصّ جبران واذكر ما تستخلص من مقارنتك.  
- `إضاءات` :
  > * «هل يعود القرويّ إلى حقله حيث زرع الموت جماجم القتلى ؟»  
  > أجرى جبران الخطاب في المركّب المسطّر على المجاز: فقد نسب إلى الموت فعل الزّرع وهو فعل لا يُسند  
  > في العادة إلاّ إلى الإنسان وجعل الجماجم من البذور بدعوى المشابهة، غير أنّه أخفى المشبّه به (البذور)  
  > ورمز إليه بشيء من لوازمه (الزّرع)، وهذا ما يجعل الصّورة البيانيّة قائمة على الاستعارة المكنيّة.  
  > * «من أعماق الكون المُدْبِرِ حيث تُصان أسرار الكون المُدَبَّر قد انبثق الجبابرة » ما بين الكلمتين المسطّرتين  
  > جناس تامّ وظّفه جبران لا لتحلية اللّفظ في النصّ فحسب وإنّما كذلك للدّلالة على المفارقة التي تشقّ  
  > الكون وهو يلد علّة إدباره ومن ثمّ فنائه.  
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 242–243 (p.66) : pourquoi جبران vivra.
  > ...فجبران سيحيا في آدابنا لأنّه ثورة زعزعت أركان حصوننا الأدبيّة المتداعية وجاءتنا بمقاييس جديدة  
  > للجمال في البيان. سيحيا جبران لأنّه عاصفة اقتلعت كثيرا من أغراسنا المسنّة البالية التي كانت بلا ظلّ و  
  > لاثمر. سيحيا جبران لا بنقده للتّقاليد والطّقوس، بل بعواطفه المتدفّقة تدفّق السيل وبروحه الطامحة أبدا من  
  > المعلوم إلى المجهول، من الموجود إلى ما وراء الوجود، السّابحة أبدا في عالم الجمال المطلق، الناطقة بألحان  
  > النظام السّرمديّ. سيحيا جبران لأنّه خمر جديدة في زقاق جديدة.  
- *Image p.66* : « لوحة «مذبحة سيو» للرّسّام دي لاكروا Delacroix ».

**Texte 13 — « لَيْلُ الأشْوَاقِ »** · **إيليا أبو ماضي** · mètre **(من الخفيف)** · **28 vers** · « الديوان », ص 780–782, دار العودة, بيروت 1989 · **p.67–69**.

- `تمهيد` — citation de **جبران**, préface du premier recueil d'أبي ماضي, « تذكار الماضي » (ديوان أبي ماضي, ص 93) :
  > قدّم جبران خليل جبران لديوان إيليا أبي ماضي الأوّل« تذكار الماضي » تقديما عرّف فيه الشّعر والشّاعر  
  > فقال : « الشّعر عاطفة تتشوّق إلى القصيّ غير المعروف فتجعله قريبا معروفا. وفكرةٌ تُناجي الخفيَّ غير  
  > المدرك فتحوّله إلى شيء ظاهر مفهوم. أمّا الشاعر فهو مخلوق غريب ذو عين ثالثة معنويّة ترى في الطبيعة ما  
  > لا تراه العيون، وأذن باطنيّة تسمع من همس الأيّام واللّيالي ما لا تعيه الآذان »  
- Poème. Le manuel sépare **cinq groupes** par trois étoiles : v.1–6, 7–9, 10–15, 16–23, 24–28. Des points de suspension précèdent v.22 ; v.25 « يٌشْرق » [sic]. Rime en « ـاها » :
  > 1- رُبّ ليل نجومه ضاحكاتٌ — مثلُ أحلام غادة في صباها  
  > 2- لمست إصبع السّكينة أشوا — قي فهبّت مذعورة من كراها  
  > 3- كطيور في الأسر تبغي انعتاقا — قبل أن يُفسد الإسار لُغاها  
  > 4- أبَقَ₁ النّوم، فانطلقتُ إلى النّهر — بنفس كادت تسيل دماها  
  > 5- ومعي صاحب رقيق الحواشي — تجدُ النّفسُ في رؤاه رؤاها  
  > 6- إن دجت ليلة أراك ضحاها — أو ذوت زهرة أراك شذاها  
  > * * *  
  > 7- قال ما أجمل الكواكب ! ما — أحلى سناها ! فقلتُ : ما أحلاها !  
  > 8- قال : لا شوقَ، لا صبابةَ لَوْلا — ها ! فتمتمت قائلا : لولاها !  
  > 9- قال : هل تشتهي الوصول إليها ؟ — قلت : إنّي لا أشتهي إلاّها !  
  > * * *  
  > 10- كان طرْفي يجول في العالم الأ — عْلَى وروحي تجول في مغناها  
  > 11- وجليسي يظنّ في الشّهب قصدي — وأنا أحسب الجليس عناها  
  > 12- قال : والنّهر كم طوى من صبابا — تِ ! فأطرقت أستشفّ المياها  
  > 13- فإذا النّهر فيه رعشة روحي — حين يدوي فيها صدى ذكراها  
  > 14- قال : واللّيلُ...قلتُ حسبُك إعناتٌ₂ — لنفسي، وحسب نفسي دجاها  
  > 15- فانقطعنا عن الكلام وبتنا — كلّ نَفْسٍ لذاتها نجواها  
  > * * *  
  > 16- خلت أنّي إذا بعِدت سأنسا — ها ويطوي الزّمان سفرَ هواها  
  > 17- وتوّهمت أنّني سوف ألقى — ألف ليلى وألف هند سواها  
  > 18- فإذا الحبّ كالفضاء، و قلبي — طائر في الفضاء ضلّ وتاها  
  > 19- أنا في عالم قصيّ سحيقٍ — لا أراها لكنّ روحي تراها  
  > 20- قد نشِقت₃ الأزهار في كلّ أرض — يا شذاهنّ لستَ مثل شذاها !  
  > 21- كيف أنسى و أينما سرت في الدّ — نيا أراني أسير في دنياها  
  > 22- (..) هي أدنى من الأماني إلى قل — بي، وَ قَلْبي يصيح : ما أقصاها!  
  > 23- لست أشكو النّوى مَلالاً و لكن — طرَبُ الرّوح أن تُذيع جَواها  
  > * * *  
  > 24- قال قَوْمٌ : إنّ المحبّة إثْمٌ ! — ويحَ بعض النّفوس ما أغباها  
  > 25- إنّ نفْسًا لمْ يٌشْرق الحُبُّ فيها — هي نَفْسٌ لم تدر ما معناها  
  > 26- خوّفُوني جهنّما و لَظَاها — أيُّ شَيْءٍ جَهَنَّمُ و لظاها ؟  
  > 27- ليس عند الإلهِ نار لذي حُبٍّ، — ونارُ الإنسان لا أخشاها!  
  > 28- أنا بالحُبِّ قَدْ وَصَلْتُ إلى نَفْسِي، — وبالحُبِّ قَدْ عَرَفْتُ اللّهَ !  
- `اعرف، الشرح` :
  > 1 - أبق : (أ،ب،ق) أَبَقَ يأْبِقُ و يأبُقُ أبقا وإباقا: استخفى واستتر ثمّ ذهب. أبَقَ العبدُ فرّ.  
  > 2 - إعنات : (ع،ن،ت) مصدر مشتقّ من أعنت، أعنتهُ يُعْنِتُه إعناتا : أدخل عليه مشقّة وتعبا.  
  > 3 - نشِقت : (ن،ش،ق) نشِقَ نَشَقا ونَشْقا شمّ .  
- `فكّك` :
  > تقوم القصيدة على رحلتين متكاملتين: رحلة أولى في عالم الطبيعة واللّيل ورحلة ثانية في وجدان الشاعر  
  > ونفسه : قطّع النصّ إلى مقاطعه باعتماد حدود الرّحلتين وابحث عن أثر حركة الضّمائر في تلوين صيغ  
  > الخطاب في النصّ.  
- `حلّل` :
  > 1 - كيف بُنِيَ العنوان في النصّ ؟ وهل لما ينطق به من دلالات أثر ما في هذه القصيدة ؟  
  > 2 - اُدرس عناصر صورة اللّيل في مطلع القصيدة. ما وجوه الطّرافة فيها ؟  
  > 3 -كيف بُني الحوار بين الشّاعر وصاحبه ؟ اُدرس المخاطبات وما انبنت عليه من أعمال لغويّة مبرزا أثرها في  
  > مباني القصيدة ومعانيها.  
  > 4 - ما مرجعيّات الصّورة في هذه القصيدة ؟ وما صلتها بخصائص الرّؤية الرّومنطيقيّة ؟  
- `قوّم` :
  > 1 - توّج إيليا أبو ماضي قصيدته بهذا البيت :  
  > « أنا بالحبّ قد وصلت إلى نفسي وبالحبّ قد عرفت اللّه ! »  
  > ما تعليقك على هذه النتيجة التي انتهى إليها الشّاعر؟  
  > 2 - ناقض الرّومنطيقيّون المذهب الكلاسيكيّ في إيمانهم بالعقل وأسّسوا للمعرفة وجهة جديدة منتهاها قيم  
  > الجمال والحبّ. علّل هذا المذهب في ضوء قصيدة أبي ماضي ''ليل الأشواق'' وناقشه مبيّنا حدوده.  
- `توسّع` :
  > * الإسقاط في الشّعر ظاهرة قديمة وكثيرا ما كانت تصاديا بين الشّاعر والطّبيعة تتحوّل معه عناصر الكون إلى  
  > مرآة تنعكس على أديمها نفسيّة الشّاعر وأحواله بل ورؤاه ومواقفه الفكريّة والفلسفيّة.ابحث في قديم الشّعر  
  > وحديثه عن أبيات أو قصائد تجسّد هذا المبدأ ودوّنها في كرّاسك الشّخصيّ.  
  > * الحبّ طريق إلى المعرفة : مبدأ تأسّست من خلاله الفلسفات المثاليّة بدءا من أفلاطون ووصولا إلى هيغل ومن  
  > تلاه من المثالييّن الجدد. وقد برز هذا المبدأ بصفة أجلى عند المتصوّفة الذين اعتنقوا القلب أداة في المعرفة  
  > منتهاها الذّوبان في العلّة الأولى أو علّة العلل أي الذّات الإلهيّة وقد أفصح المتصوّفة عن هذه النّظرة من  
  > خلال ما أوثر عنهم من أشعار لعلّ أقربها إلى نصّ الحال عنوانا ديوان ترجمان الأشواق لمحي الدّين بن عربيّ  
  > المتصوّف الشّهير والشّاعر المبدع.  
  > - عُد إلى موسوعة الشعر العربيّ وعرّف بابن عربي.  
  > - سجّل في كرّاسك الشخصيّ بعضا من أبياته في الحبّ والشّوق.  
- `إضاءات` :
  > * افتتح الشّاعر قصيدته بحرف الجرّ رُبَّ وهي للتقليل والتكثير، والقرينة هي التي تُعيّنُ المعنى المرادَ.  
  > ويشترط النّحاة فيها أن لا تباشر المعارف إذ هي لا تجرُّ إلاّ النّكرات.  
  > * وجليسي يظنّ في الشّهب قصدي — وأنا أحسب الجليس عناها  
  > خلت أنّي إذا بعِدت سأنسا — ها ويطوي الزّمان سفرَ هواها  
  > تواترت في هذين البيتين أفعال الظنّ واليقين وهي لرجحان وقوع الشيء وينسُب النّحاة هذه الأفعال إلى  
  > أفعال القلوب التي سُمّيت كذلك لأنّها إدراك بالحسّ الباطن إذ معانيها قائمة بالقلب. والغالب على هذه  
  > الأفعال أنّها تتعدّى إلى مفعولين فتنصبهما.  
- `شذرات` — **ميخائيل نعيمة**, « الغربال », ص 25 : dans tout ce qu'il fait, l'homme se cherche lui-même.
  > أجل، إنّنا في كلّ ما نفعل وكلّ ما نقول وكلّ ما نكتب إنّما نفتّش عن أنفسنا. فإن فتّشنا عن اللّه فلنجد  
  > أنفسنا في اللّه. وإن سعينا وراء الجمال فإنّما نسعى وراء أنفسنا في الجمال. وإن طلبنا الفضيلة فلا نطلب إلاّ  
  - Il en va de même de la vertu, du malheureux qu'on secourt, des secrets de la nature : tout tourne « حول محور واحد هو الإنسان ». Une œuvre ne vaut que par ce qu'elle apporte à la « معرفة نفسه ».

**Texte 14 — « الأشْوَاقُ ٱلتَّائِهَةُ »** · **أبو القاسم الشّابيّ** · mètre **(من الخفيف)** · **24 vers** · « أغاني الحياة », ص 164–167, الدار التونسيّة للنّشر, ط 7, 1985 · **p.70–72**.

- `تمهيد` — citation de **د. حمّادي صمّود**, « الأشواق التائهة مدخل إلى شاعريّة الشابيّ », ص 21, in « دراسات في الشعريّة : الشابي نموذجا », بيت الحكمة, قرطاج 1988 :
  > لفتت انتباهنا في ديوان «أغاني الحياة» قصيدة بعنوان «الأشواق التائهة» وكُنّا في كلّ مرّة قرأناها تداخل  
  > سمعنا كرجع الصّدى أنغام في مختلف الأغاني المُؤلّفة للدّيوان وتراءت لنا خيالات كثير من المعاني التي سبق  
  > أن قرأناها. وكنّا كلّما عاودنا القراءة وحاولنا الاندساس في شعاب العالم الشعريّ الذي تبنيه تأكّد لنا أنّها  
  > مفتاح من مفاتيح الديوان ومدخل من مداخله الرئيسيّة فيها تجتمع ملامح تجربة الشابيّ الإبداعيّة وتتحدّد  
  > مُرتكزاتها.  
- Poème. Le manuel sépare **cinq groupes** par des ornements : v.1–4, 5–6, 7–12, 13–16, 17–24. La rime varie d'un groupe à l'autre, et à l'intérieur du dernier :
  > 1- يَا صَمِيمَ الحيَاةِ ! إنِّي وَحِيدٌ — مُدْلِج₁ ،تَائِهٌ. فَأَيْنَ شُرُوقُكْ؟  
  > 2- يَا صَمِيمَ الحيَاةِ! إِنِّي فُؤَادٌ — ضَائِعٌ ،ضَامِئٌ.فَأَيْنَ رَحِيقُكْ ؟  
  > 3- يَا صَمِيمَ الحيَاةِ ! قَدْ وَجَمَ₂ — النَّايُ غَامَ الفَضَا.فَأَيْنَ بُرُوقُكْ ؟  
  > 4- يَا صَمِيمَ الحيَاةِ! أَيْنَ أَغَانِيكَ ؟ — فَتَحْتَ النُّجُومِ يُصْغِي مَشُوقُكْ  
  > * * *  
  > 5- كُنْتُ فِي فَجْركَ المُوشَّحِ بِالأحْ — لاَمِ، عِطْرًا، يَرِفُّ فَوْقَ وُرُودِكْ  
  > 6- حَالِمًا ، يَنْهَلُ الضِّيَاءَ ، وَ يُصْغِي — لَكَ، فِي نَشْوَةٍ بِوَحْيِ نَشِيدِكْ  
  > * * *  
  > 7- ثُمَّ جَاءَ الدُّجَى... ، فَأَمْسَيْتُ أَوْرا — قًا، بَدَادًا₃ ، مِنْ ذابِلات الوُرُودِ  
  > 8- وَضَبَابًا مِنَ الشَّذَى، يَتَلاَشي — بَيْنَ هَوْلِ الدُّجَى وَ صَمْتِ الوُجُودِ  
  > 9- كُنْتُ فِي فَجْرِكَ المُغَلَّفِ بالسِّحْرِ، — فَضَاءً مِنَ النَّشِيد الهَادِي  
  > 10- وَ سَحَابًا مِنَ الرُّؤَى، يَتَهَادَى — فِي ضَمِير الآزَالِ وَالآبادِ₄  
  > 11- وَضِيَاءً ، يُعَانِقُ العَالَمَ الرَّحْ — بَ، ويَسْرِي فِي كُلِّ خافٍ وَبَادِ  
  > 12- وَانْقَضَى الفَجْرُ...، فَانْحَدَرتُ مِنَ الأُفْ — قِ تُرَابًا إِلَى صَمِيمِ ٱلوَادِي  
  > * * *  
  > 13- يَا صَمِيمَ الحيَاة ! كَمْ أَنَا فِي الدُّنْ — يَا غَرِيبٌ ! أَشقَى بِغُرْبَةِ نَفْسِي  
  > 14- بَيْنَ قَوْمٍ لاَ يَفْهَمُونَ أَنَاشِي — دَ فُؤَادِي، وَلاَ مَعانِيَ بُؤْسي  
  > 15- فِي وُجُودٍ مُكَبَّلٍ بِقُيودٍ، — تَائِهٍ فِي ظَلاَم شكٍّ وَ نَحْسِ  
  > 16- فَاحْتَضِنّي ، وَ ضُمَّنِي لَكَ -كَالمَا — ضِي- فَهَذَا الوُجُودُ عِلّةُ يَأْسِي  
  > * * *  
  > 17- لَمْ أَجِدْ في الوُجُودِ إلاَّ شَقَاءً، — سَرْمَدِيًّا، وَ لَذَّةً ، مُضْمَحِلّهْ  
  > 18- وَأَمَانِيَّ ، يُغْرِقُ الدَّمْعُ أحْلاَ — هَا ، وَ يُفْنِي يَمُّ الزَّمانِ صَدَاها  
  > 19- وأَنَاشِيدَ يَأْكُلُ اللَّهَبُ الدّا — مِي مَسَرَّاتِهَا، وَيُبْقِي أَسَاهَا  
  > 20- وَوُرُودًا ، تَمُوتُ فِي قَبْضَةِ الأَشْ — وَاكِ . مَا هَذِهِ الحيَاةُ ٱلْمُملّهْ ؟  
  > 21- سَأَمٌ هَذِهِ الحَيَاةُ مُعَادٌ — وَصَبَاحٌ ، يَكِرُّ فِي إثْرِ لَيْلِ  
  > 22- لَيْتَنِي لَمْ أَفِدْ إِلَى هَذِهِ الدُّنْيَا، — وَ لَمْ تَسْبَحِ الكَواكِبُ حَولي !  
  > 23- لَيْتَنِي لَمْ يُعَانِقْ الفَجْرُ أحْلاَمِي — وَ لَمْ يَلْثُمِ الضّيَاءُ جُفُونِي !  
  > 24- لَيْتَنِي لَمْ أَزَلْ كَمَا كُنْتُ ضَوْءًا، — شَائِعًا فِي الوُجُودِ ، غَيْرَ سَجِينِ !  
- `اعرف، الشرح` :
  > 1 - مُدْلِجٌ   : (د،ل،ج) صفة مشبّهة من أدلَج القومُ : ساروا اللّيل كُلَّهُ.  
  > 2 - وَجَمَ   : (و،ج،م) وجَمَ يجِمُ وَجْمًا وَ وُجُوما أي اشتدّ غيظه أو حُزنُهُ فأمسك عن الكلام.  
  > 3 - بَدَادًا   : (ب،د،د) مصدر من فعل بَدَّ. وبدّ الشّيءَ يبُدُّهُ بدّا وبدَدًا وبدادًا : فرَّقَهُ.  
  > 4 - الآزَالِ وَالآبادِ : الأزل : الزّمن القديم الذي لا أوّل له. الأبد : الزّمن الذي لا نهاية لهُ.  
- `فكّك` :
  > تأسّس الخطاب في القصيدة على المراوحة بين الإنشاء والخبر ليُقام النصّ على التقابل بين الموجود والمنشود.  
  > تتبّع أطوار هذه المراوحة وحدّد في ضوئها مقاطع القصيدة.  
- `حلّل` :
  > 1 - ادْرس مكوّنات عنوان القصيدة وابحث عن صلاته الممكنة بمتن الخطاب في النصّ ؟  
  > 2 - كيف صوّر الشّاعر حالته الحاضرة ؟ هل تجد في مكوّنات هذه الصّورة ما يُبرز ملامح الغربة والموت  
  > هاجسين تأسّست بهما رؤى الشاعر الرّومنطيقيّ ومواقفه من الوجود ؟  
  > 3 - تتبّع صورة الشاعر في ماضيه. هل تجد فيها ما يختزل بعض مكوّنات الذّات الرّومنطيقيّة الشّاعرة ؟  
  > 4 - كيف أسهم تنويع القافية وإغناء الإيقاع الدّاخليّ في تشكيل معاني الشّوق والتيه في هذه القصيدة ؟  
- `قوّم` :
  > «الغربة في الأدب الرّومنطيقيّ حالة وجدانيّة وموقف مذهبيّ تشكّلت من خلاله معالم الموجود والمنشود.»  
  > ناقش هذه المسألة في ضوء حديث الشابّيّ وجبران عن الغربة وحرّر في ذلك نصّا حجاجيّا.  
- `توسّع` :
  > 1 - استخرج من النصّ عناصر معجمَيْ النّور والظّلمة وانظر في توزيعها في النصّ راصدا آثارها في الكشف  
  > عن معاني التيه والحنين والضيق بالموجود.  
  > 2 - فكرة العود الأبديّ مبدأ ثابت عند الرومنطيقيّين وجدوا فيه ملامح حلّ للخلاص من عَفَن الواقع  
  > وآلامه. عُد إلى ديوان الشابي ومذكّراته لترصد فيها حضور هذا المبدأ وتجلّياته وضمّن ثمرة عملك في  
  > نصّ حجاجيّ ذي بنية استدلاليّة.  
- `إضاءات`, 1 — **l'image du فجر** :
  > * كُنْتُ فِي فَجْركَ المُوشَّحِ بالأحْلاَمِ ، عِطْرًا ، يَرِفُّ فَوْقَ وُرُودِكْ  
  > حَالِمًا ، يَنْهَلُ الضِّيَاءَ ، وَ يُصْغِي   لَكَ ، فِي نَشوَةٍ بِوَحْيِ نَشِيدِك  
  > أَجرى الشّابيّ الصّورة نحويّا على النّعت في رسمه الفجْرَ وكذلك في بيان حال الذّات في فجرها المفقود وقد  
  > عاضد التشبيهُ المؤكّد المفصّل بيانيّا منطق التركيب لتشفّ الحدود بين طرفي التشبيه حتّى لكأنّهما واحد.  
- `إضاءات`, 2 — **التناصّ** (« L'intertextualiaté » [sic]) :
  > * «سَأَمٌ هَذِهِ الحَيَاةُ مُعَادٌ — وصَبَاحٌ ، يَكِرُّ فِي إثْرِ لَيْلِ  
  > لَيْتَنِي لَمْ أَفِدْ إِلَى هَذِهِ الدُّنْيَا، — وَلَمْ تَسْبَحِ الكَواكِبُ حَوْلِي!  
  > برزت في هذين البيتين ذاكرة الشاعر الثقافيّة والإبداعيّة بروزا لاح لنا استدعاءً لتالد النّصوص. إذ ضمّن  
  > الشابي صدرَ البيت الأوّل بعضا من بيت لأبي العلاء المعرّي في الضيق من الدنيا والتعجّب من تهافت  
  > الإنسان عليها وفيه يقول :  
  > « تَعَبٌ كُلُّها الحياةُ، فَمَا أَعْـ — ـجَبُ إلاّ مِنْ راغبٍ في ازْدِيَادِ »  
  > واقتبس صورة النبيّ يوسف في رؤياه وضمّنها عجُز البيت الثاني. وهذه الظاهرة تُسمّى في النقد الحديث  
  > التناصّ (L'intertextualiaté) هي عند علماء النصّ قائمة في أبسط حدودها على ثلاثة مستويات هي:  
  > التضمين وهو الحضور الصريح للنصّ الغائب شأن بيت الشابي الأوّل في هذا المثال والامتصاص وهو حضور  
  > النصّ الغائب حضورا ضمنيّا لا يُدرك إلاّ من خلال بعض القرائن الخفيّة شأن دوران الكواكب وسباحتها حول  
  > الشاعر في ماضيه المفقود وهو ما يستدعي إلى الذّهن الآية الكريمة :﴿إذْ قَالَ يُوسُفُ لأَبِيهِ يَا أَبَتِ إِنِّي رَأَيْتُ  
  > أَحَدَ عَشَرَ كَوْكَبًا وَالشَّمْسَ والْقَمَرَ رَأَيْتُهُمْ لِي سَاجِدِين﴾(يوسف الآية 40) ، والحوار وهو شأن محمود المسعدي  
  > في أدبه إذ تقرأ النصّ فتحسبه من القرآن ولكنّه في حقيقته صياغة الأديب.  
  - ⚠️ Référence imprimée « يوسف الآية 40 ». Le verset cité est le quatrième de la sourate : ne pas transformer ce numéro en item.
- `شذرات` — **د. حمّادي صمّود**, même étude, ص 19–20 : lecture du poème.
  - Le pronom dominant est « المتكلّم المفرد », d'où une « غنائيّة مفرطة » ; le discours est dominé par « الوظيفة الانفعاليّة ». En face, l'interpellé (« المخاطَب المفردُ ») et la troisième personne des gens et de l'existence.
  - Trait majeur de la construction : « انغلاق الإنشاء على الخبر مُبتدَأ ومُنتهًى ».
    > إنّه نداء الغائب، نداء البعد والحرقة، نداء نفس أرهقتها أوزارها وأضناها القلق والضياع فباتت تستصرخ  
    > الغيب بحْثا عن السّكينة. فجاءت البنية هنا أيضا ثنائيّة تقوم على المُزاوجة بين الانفعالِ، وقد جاء خاما عاريا  
    > من الرّمز ليس فيه بين العلامة وما تدُلُّ عليه بعدٌ، في ضرب من اللّغة-المحاكاة، وتفسيرِ الانفعال بقطع الطّريق  
    > على العقب رُجوعا إلى الأصلِ وبحْثًا عن البدْءِ. إنّه رسمٌ للطّريق الوَعْرةِ التي تمخّض عنها الشعر وتمخّضت  
  - Conclusion : « إنّه البحثُ عن الذّات قبلَ الكون. »

**Texte 15 — « أُغْنِيَةٌ رِيفِيَّةٌ »** · **علي محمود طه** · mètre **(من المتقارب)** · **12 vers** · « الملاّح التائه », in « ديوان علي محمود طه », ص 29, دار العودة, بيروت 1988 · **p.73–75**.

- `تمهيد` — citation de **نوفاليس**, romantique allemand, d'après فان تيغام P. Van Tieghem, « Le mouvement romantique », ص 61 :
  > يقول الرّومنطيقيّ الألماني نوفاليس : «الشّعر تمثيل للشّعور ولعالم النّفس في مجموعه. وكلّما كان الشّعر  
  > فرديّا وذا طابع محلّيّ وصبغة حاضرة ذاتيّة كان أقرب إلى صميم الشّعر.»  
- Poème. Deux blancs le découpent : v.1–4, 5–9, 10–12 (v.3 « بِالهَوَي », v.6 « الدُّجَي » [sic]) :
  > 1- إِذَا دَاعَبَ المَاءُ ظِلَّ الشَّجَرْ — وَغَازَلَتْ السُّحْبُ ضَوْءَ القَمَرْ  
  > 2- ورَدَّدَتْ الطَّيْرُ أَنْفَاسَهَا — خَوَافِقَ₁ بَيْنَ النَّدَى وَالزَّهَرْ  
  > 3- وَنَاحَتْ مُطَوَّقَةٌ بِالهَوَي — تُنَاجِي الهَدِيلَ₂ وَتَشْكُو القَدَرْ  
  > 4- وَمَرَّ عَلَى النَّهْرِ ثَغْرُ النَّسِيمِ — يُقَبِّلُ كُلَّ شِرَاعٍ عَبَرْ  
  - *(blanc)*
  > 5- وَأَطْلَعَتْ الأَرْضُ مِنْ لَيْلِهَا — مَفَاتِنَ مُخْتَلِفَاتِ الصُّوَرْ  
  > 6- هُنَالِكَ صَفْصَافَةٌ فِي الدُّجَي — كَأَنَّ الظَّلاَمَ بِهَا مَا شَعُرْ  
  > 7- أَخَذْتُ مَكَانِيَ فِي ظِلِّهَا — شَرِيدَ الفُؤَادِ كَئِيبَ النَّظَرْ  
  > 8- أَمُرُّ بِعَينِي خِلاَلَ السَّمَاء — وَأُطْرِقُ مُسْتَغْرِقًا فِي الفِكَرْ  
  > 9- أُطَالِعُ وَجْهَكِ تَحْتَ النَّخِيلِ — وَأَسْمَعُ صَوْتَكِ عِنْدَ النَّهَرْ  
  - *(blanc)*
  > 10- إِلَى أَنْ يَمَلَّ الدُّجَى وِحْشَتِي — وَتَشْكُو الكَآبَةُ مِنِّي الضَّجَرْ  
  > 11- وَ تَعْجَبُ مِنْ حَيْرَتِي الكَائِنَاتُ — وَتُشْفِقُ مِنِّي نُجُومُ السَّحَرْ  
  > 12- فَأَمْضِي لأَرْجِعَ مُسْتَشْرِفًا — لِقَاءَكِ فِي المَوْعِدِ المُنْتَظَرْ !  
- `اعرف، الشرح` :
  > 1- خوافق   : (خ،ف،ق) جمع خافق. وخفَقَ يخْفِقُ ويَخْفُقُ : اضطرب. وخفَقَ خُفُوقا : نام.  
  > وخَفْقَتا اللّيل : أوّله وآخره.  
  > 2 - الهَدِيل   : (ه،د،ل) هَدَلَ يَهْدِلُ هديلا.والهديل صوت الحمام.وقد قال بعضهم:تزعم الأعراب  
  > في الهديل أنّه فرخ كان على عهد نوح،عليه السّلام، فمات ضَيْعةً وعَطَشًا فيقولون ليس  
  > من حمامة إلاّ وهي تبكي عليه.  
- `فكّك` :
  > قامت القصيدة على صورتين تحدّد من خلالهما نظام المقاطع في النصّ:استخرج الصّورتين واضبط  
  > حدودهما مبرزا من خلال ذلك بناء المقاطع في هذه القصيدة.  
- `حلّل` :
  > 1 - زاوج علي محمود طه في قصيدته بين تصوير الأحوال ونقل الأفعال. بيّن أثر هذه الثنائيّة في إضفاء  
  > مسحة تعبيريّة على القصيدة تجاوزت بها حدود الموقف الانفعاليّ لتصبح رسمًا لتمزّق الإنسان بين الأمل  
  > والانكسار.  
  > 2 - تعيش الطبيعة الاتّصال في حين يشكو الشاعر الوحدة والانفصال ويعيش على أمل الوصال: توسّع في  
  > تحليل هذه الثنائيّة في ضوء ما جنّده الشاعر من طاقات تعبيريّة لتصوير طرفيها مبيّنا وقع هذه المقابلة في  
  > تعميق إحساس الشاعر بالكآبة والوحشة.  
  > 3 - كيف تشكّلت صورة الطبيعة في هذه القصيدة ؟ فكّك عناصرها مبرزا صلتها بعالم الرّومنطيقيّين  
  > الشعريّ.  
- `قوّم` :
  > تبدو القصيدة مبنيّة على رصد تأمّلات عاشق يفتقد الحبيبة ويحنّ إليها. هل نجح علي محمود طه في تجاوز  
  > هذا الموضوع ليضمّن قصيدته موقفا يستجيب في ملامحه العامّة إلى معاني التناغم والشّوق التي حفلت بها  
  > كتابات الرّومنطيقيّين ومواقفهم من عالم النّاس؟  
- `توسّع` :
  > 1 - حضرت صورة الطير في بيتي القصيدة الثاني والثالث جزءا من مشهد الطبيعة. قارن هذه الصّورة بصورة  
  > العصفور في قصيدة الشابيّ «مناجاة عصفور» وبصورة «طائر البان» في قصيدة عنترة. ضمّن نتائج  
  > مقارنتك في نصّ أو رسم يُجسّد فهمك للفروق القائمة بين صورة الطير في الأدب الرّومنطيقيّ وصورته  
  > في قصيدة عنترة.  
  > 2 - رسم الشاعر في قصيدته الظّلمةَ بأشكال مختلفة اعتمد فيها الصّورة حينا والمعجم أحيانا. اُرصد طرائق  
  > حضور مختلف هذه الأشكال في القصيدة وقارنها بصورة اللّيل كما رسمها جبران في كتاب «العواصف»  
  > في نصّ عنوانُه «أيّها اللّيل» لتستخلص من ذلك رمزيّة الظّلمة واللّيل في الأدب الرّومنطيقيّ.  
  > 3 - حاول أن تستلهم من مطلع القصيدة لوحة أو رسمًا تُجسّدُ فيه صورة الطبيعة إطارا حوى الشاعر وتأمّلاته.  
- `إضاءات` :
  > * «هنالك صفصافة في الدّجى...» : هنالك اسم إشارة خاصّ بالمكان يُشار به إلى المكان البعيد.أمّا المكان  
  > المتوسّط فيُشار إليه ب «هُناك»، ويُشار إلى المكان القريب ب« هنا ». واسم الإشارة عند النّحاة هو ما يدُلّ  
  > على مُعَيَّنٍ بواسطة إشارة حسيّة باليد ونحوها، إن كان المُشارُ إليه حاضرا،أو إشارة معنويّة إذا كان المُشار  
  > إليه معنًى،أو ذاتا غير حاضرةٍ.  
  > * عمد الشاعر إلى الاستعارة قالبا بيانيّا بنى به الصّورة في مطلع القصيدة فشبّه التحام لمعان الماء بظلّ الشّجر  
  > بمداعبة محبّين واستعار اللّفظ الدّال على المشبّه به على سبيل الاستعارة التصريحيّة.وشبّه تَعَاوُرَ السُّحبِ  
  > ضوءَ القمرِ حجبًا وكشفًا بمحادثة عاشق لمعشوقته واستعار اللّفظ الدّال على المشبَّه به «غازل» على سبيل  
  > الاستعارة التصريحيّة.  
- `شذرات` — **أحمد الجوّة**, « الشعر العربيّ بين الإبداع والتلقّي », ص 221, مجلّة علامات في النقد, ج 35, مارس 2000 : l'**imagination** romantique.
  - L'imagination fait passer la poésie « من حقل الصّناعة إلى مجال التأويل » et creuse un écart entre création et réception. Elle ne se réduit pas aux images habituelles (تشابيه، استعارات، كنايات) :
  > بضروب التشابيه والاستعارات والكنايات، إنّ الخيال عند الرّومنطيقيّين ..معادل إنشائيّ للمتخيّل الشعريّ  
  > ومن أبرز مقوّماته وأكثرها إثارة للجدل فكرة الشاعر الرّمز.  
- *Image p.75* : « لوحة «الهروب إلى مصر»(1609) للرسّام الألماني «آدم إلزهايمر» ».

**Texte 16 — « الْجَمَالُ الْمَنْشُودُ »** · **أبو القاسم الشّابيّ** · mètre **(من الخفيف)** · **19 vers** · dédicace en tête : « إلى عذارى أفروديت » · « أغاني الحياة », ص 157–158, الدار التونسيّة للنّشر, ط 7, 1985 · **p.76–78**.

- `تمهيد` — citation d'**أبو القاسم الشابيّ**, « الخيال الشعريّ عند العرب », ص 72, ط 3, 1985 :
  > لم يعرف العرَبُ ولا الشاعر العربيّ تلك النّظرة الفنيّة التي تعدّ المرأة قطعة فنيّة من فنون السّماء يلتمس  
  > لديها من الوَحْيِ والإلهام ما تَضِنُّ به ينابيع الوجود..ولم يُحاول الشاعر العربيّ أن يُحسَّ بما وراء الجسد، من  
  > روح جميلة ساحرة، تحمل بين جنبيها، سعادة الحبّ ومعنى الأمومة وهما أقدس ما في هذا الوجود.  
  > ولا بذلك القلب النقيّ الذي يزخرُ بأسمى عواطف الحياة وأشعارها، وأجمل أحلام هذا العالم الكبير ولا شعُر  
  > بما بين هاته الطّبيعة الكبرى وبين المرأة من اتّصال وثيق، حتّى كأنّها قلبها الإنسانيّ، الذي يحمل بسمة الفجر  
  > ويأس الظّلام.  
- Poème (v.4 « سْحْرِ » [sic]). Les repères imprimés en marge sont décalés : « 5 » est en face du v.6 ; la numérotation ci-dessous est le compte réel :
  > 1- يَا عَذَارَى الجَمَالِ، وَالحُبِّ، وَالأَحْلاَمِ، — بَلْ يَا بَهَاءَ هَذَا الوُجُودِ!  
  > 2- قَدْ رَأَيْنَا الشُّعُورَ مُنْسَدِلاَت — كَلَّلَتْ حُسْنَهَا صِبَاحُ الوُرُودِ  
  > 3- وَرَأَيْنَا الجُفُونَ تَبْسِمُ ...، أَوْ تَحْلُمُ — بِالنُّورِ ، بِالهَوَى، بِالنَّشِيدِ...  
  > 4- وَرَأَيْنَا الخُدُودَ ، ضَرَّجَهَا السِّحْرُ — فَآهًا مِنْ سْحْرِ تِلْكَ الخُدُودِ!  
  > 5- وَرَأَيْنَا الشِّفَاهَ تَبْسِمُ عَنْ دُنْيَا — مِنَ الوَرْدِ ، غَضَّةً₁ ، أُمْلُودِ  
  > 6- وَرَأَيْنَا النُّهُودَ تَهْتَزُّ ، كَالأَزْهَارِ — فِي نَشْوَةِ الشَّبَابِ السَّعِيدِ  
  > 7- فِتْنَةٌ ، تُوقِظُ الغَرَامَ وَ تُذْكِيهِ ، — وَ لَكِنْ مَاذَا وَرَاءَ النُّهُودِ ؟  
  > 8- مَاالذِي خَلْفَ سِحْرِهَا الحَالِمِ،السَّكْرَانِ — في ذَلِكَ القَرَارِ البَعِيدِ ...؟  
  > 9- أَنُفُوسٌ جَمِيلَةٌ ، كَطُيُورِ الغَابِ — تَشْدُو بِسَاحِرَاتِ التَّغْرِيدِ  
  > 10- طَاهِرَاتٌ ، كَأَنَّهَا أَرَجُ الأَزْهَارِ — فِي مَوْلِدِ الرَّبِيعِ الجَدِيدِ  
  > 11- وَ قُلُوبٌ مُضِيئَةٌ ، كَنُجُومِ اللَّيْلِ — ضَوَّاعَةٌ₂ ، كَغَضِّ الوُرُودِ ؟  
  > 12- أَمْ ظَلاَمٌ ، كَأَنَّهُ قِطَعُ اللَّيْلِ ، — وَ هَوْلٌ يُشِيبُ قَلْبَ الوَليدِ  
  > 13- وَخِضَمٌّ₃ ، يَمُوجُ بِالإِثْمِ وَالنُّكْرِ ، — وَالشَرِّ ، وَ الضَّلال المَدِيدِ ؟  
  > 14- لَسْتُ أَدْرِي ، فَرُبّ زَهْرٍ شَذِيٍّ — قَاتِلٍ رَغْمَ حُسْنِهِ المَشْهُودِ  
  > 15- صَانَكُنَّ الإِلاَهُ مِنْ ظُلْمَةِ الرُّوح — وَمِن ضِلَّةِ₄ الضَّمِيرِ المَرِيدِ₅  
  > 16- إِنَّ لَيْلَ النُّفُوسِ لَيْلٌ مُرِيعٌ — سَرْمَدِيُّ الأَسَى ، شَنِيعُ الخُلُودِ  
  > 17- يَرْزَحُ القَلْبُ فِيهِ بِالأَلَمِ المُرِّ ، — وَ يَشْقَى بِعَيْشِهِ المَنْكُودِ  
  > 18- وَرَبِيعُ الشَّبَابِ يُذْبِلُهُ الدَّهْرُ ، — وَيَمْضِي بِحُسْنِهِ المَعْبُودِ  
  > 19- غَيْرُ بَاقٍ فِي الكَوْنِ إِلاَّ جَمَال — الرُّوحِ غَضًّا عَلَى الزَّمَانِ الأَبِيدِ  
- `اعرف، الأعلام` :
  > * أفروديت : كانت في بداية عهدها آلهة السّماء ومرسلة الأمطار وآلهة البحر على ما يبدو، وكان للأساطير  
  > الشرقيّة أثر كبير في الأسطورة المتعلّقة بها، وخاصّة منها أسطورة عبادة عشتار عند الفينيقيّين،  
  > ثمّ أصبحت أفروديت شيئا فشيئا إلهة الخيال والجمال والحبّ.  
- `اعرف، الشرح` :
  > 1 - غَضَّةً   : (غ،ض،ض) صفة مشبّهة من غضّ يغِضُّ غضاضة وغُضوضة: نعُمَ.والغضُّ: الطريُّ.  
  > والغضّة من النّساء : الرّقيقةُ الجلد الظّاهرة الدّم.  
  > 2 - ضَوَّاعَة : (ض،و،ع) صيغة مبالغة من ضاعَ يضوع ضوْعًا. وتضوّعًا : الرّائحة تفرّقت ونتشرت.  
  > 3 - خِضَمٌّ   :(خ،ض،م) البحرُ لكثرة مائه وخيره. والخضمُّ أيضا: الجمع الكثير.  
  > 4 - ضِلَّةِ   : (ض،ل،ل) اسم هيئة من ضلّ يضِلُّ ضلاَلاً:ضاع ولم يهتد إلى سبيل الرّشاد.  
  > 5 - المَرِيد   : (ر،و،د) صفة مشبّهة من راد يرُود ريادا: الإبل اختلفت في المرعى مُقبِلَةً وَ مُدبرَةً.ويُقال  
  > راد يرود إذا جاء وذهب ولم يطمئنَّ. ورجُلٌ رائد الوساد إذا لم يطمئنّ عليه لِهَمٍّ أقلقه.  
- `فكّك` :
  > تنقسم القصيدة إلى مقطعين اثنين :  
  > - المقطع الأوّل : من البيت الأوّل إلى صدر البيت السّابع.  
  > - المقطع الثاني : من عجز البيت السابع إلى آخر القصيدة.  
  > ابحث عمّا يبرّر هذا التقسيم معجما وتركيبا وصورة.  
- `حلّل` :
  > 1 - أقام الشّابي في بداية القصيدة المعجم المتّصل بالمرأة وعالمها على سجلّ مخصوص وتدرّج يحمل في ذاته  
  > إيحاءً بالموقف من الجسد. توسّع في تحليل هذه الظّاهرة مبرزا وقعها في شعريّة الصّورة في القصيدة.  
  > 2 - تحوّلت حركة الضمائر في القصيدة من جمع المتكلّم إلى المتكلّم المفرد . ما دلالة ذلك ؟ وهل له صلة  
  > مّا بالموقف من المرأة رمزا يحتضن في ذاته عالم الشاعر المنشود ؟  
  > 3 - كثّف الشابي من توظيف الأساليب البيانيّة في قصيدته فأجراها على التشبيه والاستعارة .ادرُس توزيع  
  > هذه الأساليب في القصيدة راصدا صلتها بصورة المرأة مبيّنا صلتها بعالم الرّومنطيقيّين الشعريّ.  
  > 4 - تنوّعت وسائل الإيقاع في القصيدة لتقوم على صيغ مختلفة من الترديد. حدّد مواطن الترديد في القصيدة  
  > وأشكالهُ مبيّنا وقعها في التعبير عن مواقف الشاعر من المرأة رمزا لعالم منشود.  
- `قوّم` :
  > قال الدكتور عبد اللّه صولة في مقاله « جماليّة النصّ الأدبيّ ووجوه توظيفها» :«إنّ جمال الكلام في قصيدة  
  > الشّابيّ قد كشف لنا أنّ الجمال المنشود هو جمال الجسد وإن قال منطوق الكلام ومضمونه بجمال  
  > الرّوح.» بيّن مدى وجاهة هذا الموقف وحرّر في ذلك نصّا حجاجيّا.  
- `توسّع` :
  > 1 - قارن صورة المرأة في هذه القصيدة بصورتها عند كلّ من عمر بن أبي ربيعة وجميل بن معمر. هل لك  
  > أن تستخلص من مقارنتك ما أضافه الأدب الرّومنطيقيّ إلى المرأة موضوعا شعريّا احتفل به الأدب  
  > العربيّ قديما وحديثا.  
  > 2 - تّردّد هذه القصيدة في العديد من صورها قصيدة الشابيّ الشهيرة «صلوات في هيكل الحبّ.» عُد إلى  
  > ديوان الشابيّ وبيّن مواطن التماثل بين القصيدتين من حيث الصّورة والإيقاع وحرّر في ذلك مقالا  
  > حجاجيّا ذا صبغة استدلاليّة.  
- `إضاءات` :
  > * حضر الإنشاء في مواطن مختلفة من هذه القصيدة إذ افتُتِح الخطاب فيها بنداء للبعيد محِّضَ للتنبيه والابتهال  
  > تضرّعا لعذارى أفروديت رمزا للجمال المنشود، وتوسّطه الاستفهام وقد شدّ أساسا إلى معناه الحقيقيّ أي  
  > طلب العلم بالشّيء بناء على حيرة الشّاعر وتردّده في ضبط هويّة الجمال الرّوحيّة. لينفتح في بيت القصيدة  
  > الخامس عشر على الدّعاء صيغة قابل فيها الشاعر بين عالم نفوس البشر وعالم جمال الرّوح المنشود مقابلة  
  > ضمنيّة.  
  > *   « غيْرُ بَاقٍ فِي الكَوْنِ إِلاَّ جَمَالُ الرُّوحِ غَضًّا عَلَى الزَّمَانِ الأَبِيدِ »  
  > خرج التركيب في هذا البيت من الاستثناء إلى الحصر لتَضَمُّن « غير » التي افتُتِح بها البيت معنى النّفي.  
  > وفضل هذه الصياغة تأكيدُ جمال الرّوح الأَزليّ في مقابل فناء ما سواه.  
- `شذرات` — **د. عبد اللّه صولة**, « جماليّة النصّ الأدبيّ ووجوه توظيفها », ص 228–229, مجلّة علامات في النّقد, ج 37, سبتمبر 2000 :
  > لقد جاء مضمون القصيدة في القسم الثاني يمجّد الجمال الرّوحيّ في ثباته ودوامه مقابل زوال الجسد  
  > وانحلاله المعبّر عنه في القسم الأوّل من القصيدة، فجاءت بنية الكلام تبعا لذلك تُفيد أسلوبيّا الثبات والدّوام  
  > والانعتاق من الزمنيّة في القسم الثاني والزّوال والتحوّل والتقيّد بالزمنيّة في القسم الأوّل. وعلى هذا نقول  
  > إنّ جماليّة الكلام في القصيدة قد وازت مضمونها ودعمتها، فالجماليّة ههنا ليست مطلوبة لذاتها على نحو  
  - « فجماليّة النصّ ههنا جماليّة مُبَرَّرَةٌ وذلك لقيام الدّال مُطابقا مدلوله. »

**Texte 17 — « رُؤْيَا »** · **جبران خليل جبران** · prose poétique narrative · « العواصف », ص 76–78, منشورات عالم الشّباب, بيروت 2000 · **p.79–81**.

- `تمهيد` :
  > كانت الرّؤيا مصدرا من مصادر المعرفة خاصّة عند المتصوّفة وفيها تُدرك الحقائق عبر الكشف  
  > والوحي.وقد استغلّها الرّومنطيقيّون في أدبهم مصدرا بديلا عن العقل شرّعوا من خلاله نبوّة الشّاعر وتميّزه  
  > عن بني جنسه من البشر.  
- Texte :
  - **1. La nuit, la mer** :
    > عندما جنّ اللّيل وألقى الكرى رداءه على وجه الأرض تركت مضجعي وسرت نحو البحر قائلا  
    > في نفسي : البحر لا ينام.وفي يقظة البحر تعزية لروح لا تنام.  
    > بلغت الشّاطئ وكان الضّباب قد انحدر من أعالي الجبال وغمر تلك النّواحي مثلما يُوشّي النّقاب  
    > الرّماديّ وجه الصبيّة الحسناء. فوقفت محدّقا إلى جيوش الأمواج مصغيا إلى تهاليلها، مفكّرا في القوى  
    > السّرمديّة الكامنة وراءها، تلك القوى التي تركض مع العواصف وتثور مع البراكين وتبتسم بثغور  
    > الورود وتترنّم مع الجداول.  
  - **2. Trois spectres sur un rocher** — « وأغشية الضّباب تسترهم ولا تسترهم ». Le narrateur, attiré malgré lui, s'arrête : un charme « أجمد ما بي من العزم وأيقظ ما في روحي من الخيال ».
  - **3. Les trois discours, puis le chœur** (« ذات واحة » [sic], pour « واحدة ») :
    > في تلك الدّقيقة وقف أحد الأشباح الثّلاثة، وبصوت خلته آتيا من أعماق البحر قال:  
    > - الحياة بغير الحبّ كشجرة بغير أزهار و لا أثمار. والحبّ بغير الجمال كأزهار بغير عطر، وأثمار  
    > بغير بذور... الحياة والحبّ والجمال، ثلاثة أقانيم₂ في ذات واحدة مستقلّة مطلقة لا تقبل التّغيير ولا  
    > الانفصال. قال هذا وجلس في مكانه.  
    > ثمّ انتصب الشّبح الثّاني، وبصوت يُماثل هدير مياه غزيرة قال :  
    > - الحياة بغير تمرّد كالفصول بغير ربيع. والتمرّد بغير حقّ كالرّبيع في الصّحراء القاحلة الجرداء...  
    > الحياة والتمرّد والحقّ ثلاثة أقانيم في ذات واحدة لا تقبل الانفصال و لا التّغيير.  
    > ثمّ انتصب الشّبح الثّالث، وبصوت كقصف الرّعد قال:  
    > - الحياة بغير الحريّة كجسم بغير روح. والحريّة بغير الفكر كالرّوح المُشوَّشَة... الحياة والحريّة  
    > والفكر ثلاثة أقانيم في ذات واحة أزليّة لا تزول ولا تضمحلّ.  
    > ثمّ وقف الأشباح الثّلاثة، وبأصوات هائلة قالوا معا :  
    > - الحبّ وما يولّده، والتمرّد وما يوجده، والحريّة وما تُنْميه ثلاثة مظاهرَ من مظاهر اللّه. واللّه ضمير  
    > العالم العاقل.  
  - **4. La vision se dissipe** :
    > وحدث إذّاك سكوت مُفعَم بحفيف أجنحة غير منظورة و ارتعاش أجسام أثيريّة. فأغمضت عينيّ  
    > مصغيا إلى صدى الأقوال التي سمعتها. ولمّا فتحتهما ونظرت ثانية لم أر غير البحر متّشحا بدثار  
    > الضّباب، فاقتربت من الصّخرة حيث كان الأشباح الثّلاثة جالسين فلم أر إلاّ عمودا من البخور  
    > متصاعدا نحو السّماء.

| الشّبح | الصّوت (نصّ الكتاب) | الأقانيم الثّلاثة |
|---|---|---|
| الأوّل | « بصوت خلته آتيا من أعماق البحر » | الحياة، الحبّ، الجمال |
| الثّاني | « بصوت يُماثل هدير مياه غزيرة » | الحياة، التمرّد، الحقّ |
| الثّالث | « بصوت كقصف الرّعد » | الحياة، الحريّة، الفكر |

- `اعرف، الشرح` :
  > 1 - الرّؤيا   : (ر،ء،ي) اسم لما يراه الإنسان في منامه. جمعها رؤًى. أمّا الرّؤية فهي النّظر بالعين.  
  > 2 - الأقانيم   : اسم دخيل مفرده أُقنوم ومعناه الأصل.  
- `فكّك` :
  > خضع النصّ لبناء سرديّ ثلاثيّ التّركيبة: وضّح حدود المقاطع القصصيّة التي انتظمت النصّ منتبها إلى قيمة  
  > المؤشّرات الزمنيّة في تحديد ملامح بنية الخطاب السّرديّة.  
- `حلّل` :
  > 1- ما قيمة مكوّنات المكان والزّمان في النصّ ؟ وما المعاني التي ضمّنها جبران وصفه لذلك الإطار ؟ وما علاقة  
  > ذلك الإطار بالرّؤيا ؟  
  > 2 - هل من صلة بين صور أصوات الأشباح ومقولها ؟ بيّن حدود تلك الصّلة من خلال قرائن نصيّة دقيقة.  
  > 3 - ما هي القيم التي تمثّلها الأشباح الثّلاثة ؟ وماذا تستخلص من ذلك عن الرّؤية الرّومنطيقيّة ؟  
- `قوّم` :
  > ما رأيك في مصدر المعرفة الذي اعتمده جبران في هذا النصّ ؟  
- `توسّع` :
  > - قدّم جبران لمخاطبات الأشباح بمركّبات سرديّة وصفيّة تعلّقت كلّها بأصوات الأشباح وهيئاتها: عد إلى  
  > هذه المركّبات في النصّ وادرسها مقارنا بينها بإبراز نقاط التماثل ونقاط الاختلاف.  
  > - ابحث عن أهمّ أدوات المعرفة وأرصد أثرها في اتّجاهات الفكر البشريّ :( الحواسّ / العقل / الحدس /  
  > القلب / الرّؤيا ).  
- `إضاءات` :
  > «بلغت الشّاطئ وكان الضّباب قد انحدر من أعالي الجبال وغمر تلك النّواحي مثلما يُوشّي النّقاب الرّماديّ  
  > وجه الصبيّة الحسناء».  
  > تأسّس الخطاب على مركّب سرديّ أغناه الوصف وقد تعلّق بإطار الحركة مكانا. وقد اعتمد جبران في إجراء  
  > الوصف على التشبيه التمثيليّ قالبا بيانيّا عماده التماثل بين صورتين مركّبتين انتزعتا من متعدّد:صورةِ  
  > الضّباب وقد لفّ الجبال وانحدر إلى وهادها، وصورة النّقاب الرّماديّ وقد لفّ وجه صبيّة حسناء.  
- `شذرات` — **أدونيس**, « الثّابت والمتحوّل : صدمة الحداثة », ص 166–167, دار العودة, ط 4, 1983 : جبران est un « كاتبا رؤيويّا ».
  > يصحّ، في هذا الضّوء أن نُسمّيَ جبران كاتبا رؤيويّا. والرّؤيا، في دلالتها الأصليّة، وسيلة الكشف عن  
  > الغيب،أو هي العلم بالغيب.ولا تحدُثُ الرّؤيا إلاّ في حالة انفصال عن عالم المحسوسات. ويحدُثُ الانفصال  
  > في حالة النّوم، فتُسَمَّى الرّؤيا عندئذ حلما، وقد يحدُثُ في اليقظة..لكن تُرافقها آنذاك البُرحاءُ وهي كذلك  
  > نوع من الانفصال عن العالم المحسوس، واستغراق في عالم الذّات.ففي الرّؤيا ينكشف الغيب للرّائي، فيتلقّى  
  > المعرفة كأنّما يتجسّد له الغيب في شخص ينقل إليه المعرفة.  
  - La vision est « كشف », « ضربة تُزيح كلّ حاجز » (ابن عربيّ : « علم النّظرة »). Venue sans réflexion ni analyse, elle est globale, donc obscure : « فالغموض مُلازمٌ للكشف. إلاّ أنّه غموض شفّاف ». « إنّنا لا نُدرِكُ الرّؤيا إلاّ بالرّؤيا. »
- *Image p.81* : « لوحة للرسّام الألماني «فريديريش» «رجلان عند شاطئ البحر» ».

**Texte 18 — « كَمْ تَشْتَكِي »** · **إيليا أبو ماضي** · mètre **(من الكامل)** · **23 vers** · « الدّيوان », ص 610–611, دار العودة, بيروت 1989 · **p.82–84**.

- `تمهيد` — l'article du règlement de la Râbita qui **définit la littérature** (مقدّمة ديوان أبي ماضي, ص 40) :
  > جاء في قانون الرّابطة القلميّة تعريف للأدب يُبيّن روح الرابطة ومراميها:  
  > «ليس كلّ ما سطّر بمداد على قرطاس أدبا، و لا كلّ من حرّر مقالا أو نظم قصيدة موزونة بالأديب. فالأدب  
  > الذي نعتبره، هو الأدب الذي يستمدّ غذاءه من تربة الحياة ونورها وهوائها... والأديب الذي نكرّمه هو  
  > الأديب الذي خُصَّ برقّة الحسّ ودقّة الفكر وبعد النّظر في تموّجات الحياة وتقلّباتها وبمقدرة البيان عمّا  
  > تُحْدِثُه الحياة في نفسه من التأثير».  
- Poème (rime en « ـمُ » ; v.4 « الذُّرَي » [sic]) :
  > 1- كَمْ تَشْتَكِي وتَقُولُ إِنَّكَ مُعْدَمُ₁ — وَالأَرْضُ مِلْكُكَ والسَّمَا والأَنْجُمُ  
  > 2- وَلَكَ الحُقُولُ وَزَهْرُهَا وَأَرِيجُهَا₂ — وَنَسِيمُهَا وَالبُلْبُلُ المُتَرَنِّمُ  
  > 3- وَالمَاءُ حَوْلَكَ فِضَّةٌ رَقْرَاقَة — وَالشَّمْسُ فَوْقَكَ عَسْجَدٌ يَتَضَرَّمُ  
  > 4- وَالنُّورُ يَبْنِي فِي السُّفُوحِ وَفِي الذُّرَي — دُورًا مُزَخْرَفَةً وَحِينًا يَهْدِمُ  
  > 5- فَكَأَنَّهُ الفَنَّانُ يَعْرِضُ عَابِثًا — آيَاتِهِ قُدَّامَ مَنْ يَتَعَلَّمُ  
  > 6- وكَأَنَّهُ لِصَفَائِهِ وَسَنَائِهِ₃ — بَحْرٌ تَعُومُ بِهِ الطُّيُورُ الحُوَّمُ  
  > 7- هَشَّتْ لَكَ الدُّنْيَا فَمَالَكَ وَاجِمًا — وَتَبَسَّمَتْ فَعَلاَمَ لاَ تَتَبَسَّمُ؟  
  > 8- إِنْ كُنْتَ مُكْتَئِبًا لِعِزٍّ قَدْ مَضى — هَيْهَاتَ يُرْجِعُهُ إِلَيْكَ تَنَدُّمُ  
  > 9- أَوْ كُنْتَ تُشْفِقُ مِنْ حُلُولِ مُصِيبَةٍ — هَيْهَاتَ يَمْنَعُ أَنْ تَحُلَّ تَجَهُّمُ  
  > 10- أَوْ كُنْتَ جَاوَزْتَ الشَّبَابَ فَلاَ تَقُلْ — شَاخَ الزَّمَانُ فَإِنَّهُ لاَ يَهْرِمُ  
  > 11- انْظُرْ فَمَا زَالَتْ تُطِلُّ مِنَ الثَّرَى — صُوَرٌ تَكَادُ لِحُسْنِهَا تَتَكَلَّمُ  
  > 12- مَا بَيْنَ أَشْجَارٍ كَأَنَّ غُصُونَهَا — أَيْدٍ تُصَفِّقُ تَارَةً وتُسَلِّمُ  
  > 13- وَعُيُونُ مَاءٍ دَافِقَاتٍ فِي الثَّرَى — تُشْفِي السَّقِيمَ كَأَنَّمَا هِيَ زَمْزَمُ  
  > 14- وَمَسَارِحُ فَتَنَ النَّسِيمَ جَمَالُهَا — فَسَرَى يُدَنْدِنُ تَارَةً ويُهَمْهِمُ  
  > 15- فَكَأَنَّهُ صَبّ بِبَاب حَبِيبَةٍ — مُتَوَسِّلٌ ، مُسْتَعْطِفٌ ، مُسْتَرْحِمُ  
  > 16- وَ الجَدْوَلُ الجَذْلاَنُ₄ يَضْحَكُ لاَهِيًا — وَالنَّرْجَسُ الوَلْهَانُ مُغْفٍ يَحْلُمُ  
  > 17- وَعَلَى الصَّعِيدِ مُلاَءَةٌ مِنْ سُنْدُسٍ — وَعَلَى الهِضَابِ لِكُلِّ حُسْنٍ مَيْسَمُ  
  > 18- فَهُنَا مَكَانٌ بِالأَرِيجِ مُعَطّرٌ — وَهُنَاكَ طَوْدٌ₅ بِالشُّعَاعِ مُعَمَّمُ  
  > 19- صُوَرٌ وَآيَاتٌ تَفِيضُ بَشَاشَةً — حَتَّى كَأَنَّ اللَّهَ فِيهَا يَبْسِمُ  
  > 20- فَامْشِ بِعَقْلِكَ فَوْقَهَا مُتَفَهِّمًا — إِنَّ المَلاَحَةَ₆ مُلْكُ مَنْ يَتَفَهَّم  
  > 21- أَتَزُورُ رُوحُكَ جَنَّةً فَتَفُوتُهَا — كَمَا تَزُورُكَ بِالظُّنُونِ جَهَنَّم  
  > 22- وَ تَرَى الحَقِيقَةَ هَيْكَلاً مُتَجَسِّدًا — فَتَعَافُهَا لِوَسَاوِسٍ تَتَوَهَّمُ ؟  
  > 23- يَا مَنْ يَحِنُّ إِلَى غَدٍ فِي يَوْمِهِ — قَدْ بِعْتَ مَا تَدْرِي بِمَا لاَ تَعْلَمُ  
- `اعرف، الشرح` :
  > 1 - معدم   : (ع،د،م) اسم مفعول من عدِمَ و عدَم عُدْما وعَدَما المالَ:فقده والعدِمُ والعديم:الفقير  
  > وعدُمَ عَدامَة كان عديما أي أحمق.  
  > 2 - أريج   :(أ،ر،ج) صفة مشبّهة من أرِجَ أرَجًا وأريجا و تأرَّجَ فاحت منه رائحة طيّبة فهو أرِجٌ  
  > 3 - سناء   : (س،ن،ي) مصدر من سنِيَ سناء :صار ذا سناء ورفعة .أسنى إسناءً البرقُ لمع و أضاء و  
  > أسنى النّار رفع سناها وأسنى له الجائزة جعلها سنيّة.  
  > 4 - الجذلان   : (ج،ذ،ل) صفة مشبّهة من جذِل و جذَل جذَلا واجتذل:فرح فهو جذل وجذلان جمع  
  > جُذلان و أجذلهُ أفرحه.  
  > 5 - طود   : (ط،و،د) طاد يطُود طَوْدا :ثبت.الطّود (مصدر) جمع أطواد وطِودة:الجبل العظيم.  
  > 6 - الملاحة   : (م،ل،ح) مصدر من ملُح ملاحة ومُلوحة :حسُن وبهُج منظره فهو مليح و مُلاحٌ وملاّحٌ.  
- `فكّك` :
  > تتبّع صيغ الإنشاء في النصّ. هل تستطيع من خلال مواضعها أن ترصد بنية النصّ المقطعيّة.؟  
- `حلّل` :
  > 1 - حلّل علاقات الخطاب التي انتظمت هذا النصّ ( طرفي الخطاب، الوظائف المهيمنة على الخطاب) وبيّن  
  > مدى اختزالها خصائص الرّؤية الرّومنطيقيّة.  
  > 2 - استخرج من النصّ ما استخدمه إيليا أبو ماضي من أساليب البديع ( الاستعارات و التشابيه) وحلّلها مبيّنا  
  > مدى تعبيرها عن خصائص الذّائقة الجديدة التي تبنّاها الرّومنطيقيّون ودعوا إليها.  
  > 3 - استخلص من النصّ أبرز الحواسّ المعتمدة في الوصف وحلّل حضورها.  
  > 4 - في النصّ دعوة إلى التفاؤل والإقبال على الحياة: بيّن مظاهرها ومصادرها وارصد آثارها في حركة النصّ  
  > بنية ودلالة.  
  > 5 - اتّخذ الخطاب في النصّ وجهة حجاجيّة إقناعيّة: ما هي الصيغ التي توسّل بها الشاعرالإقناع ؟ بيّن مدى  
  > وفائها لعالم الرّومنطيقيّين الشّعريّ.  
- `قوّم` :
  > كيف تصوّر الشاعر الزّمن في هذا النصّ ؟ هل من فرق بين تصوّره هذا وما ألفته من صورة الزّمن في الشّعر  
  > العربي القديم ؟  
- `توسّع` :
  > 1 - اُرصد خطاطات الوصف التي اعتمدها الشّاعر في بناء نصّه.  
  > 2 - تبيّن الصّلة بين الحواسّ المعتمدة وخطاطة الوصف وعلّق عليها.  
- `إضاءات` :
  > « وَالمَاءُ حَوْلَكَ فِضَّةٌ رَقْرَاقَةٌ — وَالشَّمْسُ فَوْقَكَ عَسْجَدٌ يَتَضَرَّمُ »  
  > أجرى الشّاعر الصّورة في هذا البيت على التوازي التركيبيّ والبياني بين الصّدر والعجز وهو شكل من  
  > أشكال ردّ الأعجاز على الصّدور:فمن جهة التركيب تردّد قالب تركيب الصّدر في العجز وما تغيّر إلاّ  
  > المعجم. أمّا من جهة البيان فقد عمد إيليا أبو ماضي إلى التشبيه البليغ قالبا بيانيّا بنى به صدر البيت وذلك  
  > بتشبيه الماء في لمعانه بالفضّة تشبيها يكمن وجه الطرافة فيه عدولا في المعجم برّر التشبيه البليغ شكلا من  
  > أشكال الالتحام بين طرفي التشبيه، إذ أنّ صفة « رقراقة » ألصق بالماء منها بالفضّة. وقد تردّد هذا القالب  
  > البيانيّ في العجز حين شّبّهت الشّمس تشبيها بليغا بالعسجد.ولك أن تلاحظ أنّ ما بين الفضّة والعسجد  
  > صلات دلاليّة أقربها إلى الذّهن معنى النّفاسة وقد حوّله الشاعر من بعد ماديّ إلى بُعد جماليّ تنطق به فاتحة  
  > القصيدة.  
- `شذرات`, 1 — **جبران**, préface de « تذكار الماضي » (ديوان أبي ماضي, ص 94) :
  > * الشّاعر طائر غريب يُفلتُ من الحقول العلويّة ولكنّه لا يبلغ الأرض حتّى يحنّ إلى وطنه الأوّل فيُغرّدُ حتّى  
  > في سكوته، ويسبح في فضاء لا حدَّ لهُ ولا مدى مع أنّه في قفص.  
  > وإيليا أبو ماضي شاعر وفي ديوانه هذا سلالم بين المنظور وغير المنظور، وحبال تربط مظاهر الحياة بخفاياها  
  > وكؤوس مملوءة بتلك الخمرة التي إن لم تشفها تظلّ ضمآنا حتّى تملّ الآلهة البشر فتغمرهم ثانية بالطّوفان.  
- `شذرات`, 2 — **زهير ميرزا**, « دراسة في شعر أبي ماضي », ص 79 : l'optimisme d'أبي ماضي est « نزعة إنسانيّة عميقة الجذور », parfois voilée « مسحة من الكآبة والحزن » ; il se crée un univers propre quand la vie est dure. (« أفيانها » [sic].)
  > * « إذا أنا لم أجِدْ حقلا مَريعَا — خَلَقْتُ الْحَقْلَ فِي رُوحِي وَذِهْنِي  
  > كَادَتْ تَمْلأُ الأزْهَارَ كَفِّي — وَيَعْبَقُ بالشَّذَا ٱلْفَوَّاحِ رُدْنِي  

*Page d'images p.85* : « نحت «برومثيوس مقيّدا» » ; « لوحة «عذابات برومثيوس» للرّسّام الرّمزيّ الفرنسي غوستاف مورو (1826–1898) ».

**Texte 19 — « نَشيدُ الجبّارِ أو هَكَذَا غنَّى بُرومثيوسُ »** · **أبو القاسم الشّابيّ** · **mètre non imprimé** · **22 vers** · « أغاني الحياة », ص 252–254, الدار التونسيّة للنّشر, ط 7, 1985 · **p.86–88**.

- `تمهيد` — citation de **هشام الرّيفي**, « الخطّ والدّائرة : الأسطوريّ في «أغاني الحياة» », ص 308 :
  > إذا كانت أسطورة برومثيوس في السنّة الأدبيّة الغربيّة منذ الدّهر القديم إلى العصور الحديثة، من أشيل  
  > إلى شلّي وهيغو وبيرون وغير هؤلاء ممّن عاصرهم أو جاء بعدهم تنطق عن ثورة بعض الضّمائر بالآلهة وتمرّدها  
  > عليهم فإنّ برومثيوس الشّابيّ بريء من هذا التمرّد غريب عن تلك الثّورة.فليس في «نشيد الجبّار» أدنى عبارة  
  > ولا أيسر إشارة تشفّان عن تمرّد أو رائحة التمرّد وإنّما فيها عروج إلى السّماء وإصغاء للإلهيّ وسعي إلى التقاط  
  > صوته والاستلهام منه.  
- Poème (rime en « ـاءِ »). Un guillemet s'ouvre au v.8 et se ferme au v.22 : ce sont les paroles adressées au destin (v.7 « وَ أَقُولُ لِلْقَدَرِ »). v.9 « فَإنِّهُ » et v.12 « الدُّجَي » [sic] :
  > 1- سَأَعِيشُ رَغْم الدَّاءِ وَ الأَعْدَاءِ — كَالنِّسْرِ فَوْقَ القِمَّةِ الشَمَّاءِ  
  > 2- أَرْنُو إِلَى الشَّمْسِ المُضِيئَةِ...،هَازِئًا — بِالسُّحْبِ، وَ الأَمْطَارِ، وَ الأَنْوَاءِ₁  
  > 3- لاَأَرْمُقُ الظِلَّ الكَئِيبَ ...، وَ لاَ أَرَى — مَا فِي قَرَارِ الهُوَّةِ السَّوْدَاءِ  
  > 4- وَ أَسِيرُ فِي دُنْيَا المَشاعِرِ حالِمًا، — غَرِدًا - وَ تِلْكَ سَعَادَةُ الشُّعَرَاءِ  
  > 5- أُصْغِي لِمُوسِيقَى الحَيَاةِ ، وَ وَحْيِهَا — وَأُذِيبُ رُوحَ الكَوْنِ فِي إنْشَائي  
  > 6- وَ أُصِيخُ للصَّوْتِ الإِلَهِيِّ الذِي — يُحْيِي بِقَلْبِي مَيّتَ الأصْداءِ  
  > 7- وَ أَقُولُ لِلْقَدَرِ الذِي لاَ يَنْثَنِي — عَنْ حَرْبِ آمَالِي بِكُلِّ بَلاَءِ :  
  > 8- « لاَ يُطْفِئُ اللَّهَبَ المُؤَجَّجَ فِي دَمِي — مَوْجُ الأَسَى ،وَ عَوَاطِفُ الأَرْزَاءِ  
  > 9- فَاهْدِمْ فُؤَادِي مَا اسْتَطَعْتَ ، فَإنِّهُ — سَيَكُونُ مِثْلَ الصَّخْرَةِ الصمَّاءِ  
  > 10- لاَ يَعْرِفُ الشَّكْوَى الذَّلِيلَةَ وَ البُكَا، — وَضَرَاعَةَ الأَطْفَالِ وَ الضُّعَفَاءِ  
  > 11- وَ يَعِيشُ جَبَّارًا ، يُحَدِّقُ دَائِمًا — بِالفَجْرِ...، بالفَجْرِ الجَمِيلِ النَّائِي  
  > 12- وَ امْلأْ طَرِيقِي بِالمَخَاوِفِ ، وَ الدُّجَي — وَزَوَابِعِ الأَشْوَاكِ ، وَ الحَصْبَاءِ₂  
  > 13- وَ انْشُرْ عَلَيْهِ الرُّعْبَ ، وَ انْثُرْ فَوْقَهُ — رُجُمَ الرَّدَى ، وَ صَوَاعِقَ البَأساءِ  
  > 14- سَأَظَلُّ أَمْشِي رَغْمَ ذَلِكَ ، عَازِفًا — قِيثَارَتِي ، مُتَرَنِّمًا بِغِنَائِي  
  > 15- أَمْشِي بِرُوحٍ حَالِمٍ ، مُتَوَهّجٍ — فِي ظُلْمَةِ الآلاَمِ وَ الأدْوَاءِ  
  > 16- النُّورُ فِي قَلْبِي وَ بَيْنَ جَوَانِحِي — فَعَلاَمَ أَخْشَى السّيْرَ فِي الظّلْمَاءِ!  
  > 17- إِنِّي أَنَا النَّايُ الذي لاَ تَنْتَهِي — أَنْغَامُهُ ، مَا دَامَ فِي الأَحْيَاءِ  
  > 18- وَ أَنَا الخِضَمُّ الرَّحْبُ ، لَيْسَ تَزِيدُهُ — إِلاَّ حَيَاةً سَطْوَةُ الأَنْوَاءِ  
  > 19- أَمَّا إِذَا خَمَدَتْ حَيَاتِي، وَ انْقَضىَ — عُمُرِي ، وَ أَخْرَسَتْ المنيَّةُ نَائِي  
  > 20- وَ خَبَا لَهِيبُ الكَوْنِ فِي قَلْبِي الذِي — قَدْ عَاشَ مِثْلَ الشُّعْلَةِ الحَمْرَاءِ  
  > 21- فَأَنَا السَّعِيدُ بِأَنَّنِي مُتَحَوِّل — عَنْ عَالَمِ الآثَامِ وَ البَغْضَاءِ  
  > 22- لأَذُوبَ فِي فَجْرِ الجَمَالِ السّرْمَدِيِّ — وَأَرْتَوِي مِنْ مَنْهَلِ الأَضْوَاءِ »  
- `اعرف`, الأعلام — **برومثيوس** (« بروموثيوس » une fois [sic]) :
  > * برومثيوس: (Prométhée) جبّار تمرّد على إرادة زيوس كبير الآلهة فسرق النّارالمقدّسة من جبل الأولمب  
  > وأهداها للبشر وعلّمهم مختلف الفنون وأعطاهم المعرفة وعلّمهم الحساب والقراءة كما هداهم إلى معرفة  
  > المعادن وعلّمهم إخراجها من الأرض وطرائق الإفادة منها، وروّض الثّور المتوحّش من أجلهم ووضع النّير  
  > في عنقه ليمكّنهم من استخدامه في حراثة الأرض وعلّمهم أفانين الملاحة والطبّ وكيفيّة صنع العقاقير  
  > والأدوية. فأثار بذلك حفيظة زيوس.إلاّ أنّ الذنب الأعظم لبرومثيوس هو رفضه أن يكشف لزيوس سرًّا يتعلّق  
  > بمصيره وهو سرّ الغلام الذي يولدُ ويفوق زيوس في القوّة ويزيحُه عن العرش فأنزل عليه العقاب بشدّ وثاقه  
  > إلى جبل وتسليط نسر عليه يقتات من كبده التي كانت تتجدّد في كلّ مرّة لإطالة عذابه. وقد أصبح  
  > بروموثيوس رمزا مركّبا لولادة حضارة بني الإنسان والتمرّد والكبرياء ورفض العبوديّة ويؤثَرُ عنه في  
  > الميثولوجيا الإغريقيّة ردّه على هرمز:« اعلم جيّدا أنّني لن أستبدل آلامي المبرّحة بعبوديّتي،إنّني أفضّل أن أبقى  
  > هنا مغلولا إلى الصّخور على أن أكون خادما طيّعًا لزيوس.»  
- `اعرف، الشرح` :
  > 1 - الأَنْوَاءِ : (ن، و، ء) اسم مُفردُهُ نَوْءٌ وهو المطر وقيل الشديد منه.  
  > 2 - الحَصْبَاءِ : (ح، ص، ب) اسم جمعه حَصَبَةٌ وهو الحجارة والحصى.  
- `فكّك` :
  > قسّم الشّابي هذا القسم من قصيدته إلى مقطعين :جِدْ في مباني القصيدة ومعانيها ما يُبرّرُ هذا التقسيم.  
- `حلّل` :
  > 1 - حازت المقابلة بين عالمي الظّلمة والنّور مكانة هامّة من القصيدة:استخرج من النصّ مكوّنات كلّ من  
  > العالمين وحلّلها مبيّنا وجوه التقابل بينهما.  
  > 2 - لم يكن التمرّد في القصيدة مجرّد مضمون تنطق به أسطورة برومثيوس وقد وظّفها الشابي بل تشكّل  
  > صورًا شعريّة ونسيجا تركيبيّا ولّد في النصّ روحه الملحميّة: وضّح ذلك وبيّن صلته بنزعة التمرّد التي  
  > عُرف بها الرّومنطيقيّون.  
  > 3 - تشكّلت صورة الشّاعر في النصّ من خلال ما أسنده إلى نفسه من أفعال وأحوال وأقوال:فكّك مكوّنات  
  > هذه الصّورة وبيّن وجوه الطّرافة فيها.  
- `قوّم` :
  > ما علاقة هذه القصيدة بكون الرّومنطيقيّين الشعريّ ؟  
- `توسّع` :
  > 1 - عُد إلى تفاصيل أسطورة برومثيوس وقارنها بتوظيف الشابيّ لها في هذه القصيدة.  
  > 2 - تشكّلت صورة الموت في خاتمة النصّ أمل انبعاث وخلاص من دنيا الظّلمة والفوضى: قارن هذه  
  > الصّورة بصورة الموت في المرثيّة الجاهليّة وبيّن الفروق القائمة بين تصوّر الشاعر الجاهليّ للموت  
  > وتصوّر الشاعر الرّومنطيقيّ له.  
- `إضاءات` :
  > * قام العنوان في هذه القصيدة « نشيد الجبّار أو هكذا غنّى برومثيوس » على مركّب بالعطف تمّ بتوظيف  
  > حرف العطف «أو». وهو في هذا المقام دالّ على التفصيل. وإذا وقعت « أو » بعد الطلب فهي إمّا للتّخيير  
  > نحو قولك «خُذ هذه أو تلك» أو للإباحة نحو قولك «جالس الأدباء أو العلماء».وإمّا للإضراب نحو  
  > قولك «سافر اليوم أو دع ذلك فلا ترحل اليوم.»  
  > * تعتبر أسطورة برومثيوس واحدة من أشهر الأساطير وأكثرها توظيفا في الأدب والرّسم والموسيقى : ففي  
  > القديم استلهم الكاتب المسرحي الإغريقي إيشيل مادّة الأسطورة وصاغ منها مسرحيّة «برومثيوس  
  > مقيّدًا» وهي ضلع من ثلاثيّة مسرحيّة استلهمت نصّ الأسطورة إذ وُظّفت حكاية برومثيوس في مسرحيّة  
  > «برومثيوس حامل النّار» وفي مسرحيّة «برومثيوس طليقا».وقد أعيدت كتابة الأسطورة توظيفا من أبرز  
  > أقلامه نذكر:الأديب الألماني جوته (1749-1832) في كتابه «برومثيوس» والشاعر الرّومنطيقيّ الانجليزي  
  > شيلّي (1792-1822) في قصيدته «برومثيوس حرّا» والأديب الفرنسي أندريه جيد (1869-1951)  
  > والمسرحيّ الشّاعر الألماني هاينر موللّر (1929-1995).كما استلهم الموسيقار الألماني بتهوفن (1770-1827)  
  > مادّة الأسطورة وصاغ منها سنفونيّة «مخلوقات برومثيوس» شأنه في ذلك شأن الموسيقار المجريّ فرانز  
  > ليزت (1811-1886) والموسيقار الفرنسي جبرائيل فوري(1845-1924) والموسيقار الإيطاليّ لويجي نونو  
  > (1924-1990). ويُعتبر الشابيّ أوّل أديب عربيّ يوظّف هذه الأسطورة توظيفا صريحا في أدبه.  
- `شذرات` — **محمّد الغزّي**, « قراءة في أغاني الحياة », ص 77–78, مجلّة الحياة الثقافيّة, ع 69–70, تونس 1995 : **deux langues** dans le ديوان.
  - « لغة التراث المحمّلة بأصوات الشعراء القدماء » : لغة الذّاكرة ; elle use du تشبيه, de la حكمة, du « الإيقاع القديم » et des « الأغراض التقليديّة ».
  - « لغة الرّومانسيّة » : langue neuve, qui « تستدعي الرّموز والأساطير، وترتدي الأقنعة » et cherche ses formes « على غير مثال سابق ».
  > تسعى إلى ابتكار أشكالها على غير مثال سابق. فالشابيّ منغرس في أديم التراث، منفلت عنه في آن واحد،  
  > فهو بهذا المعنى يُمثّل الاستمرار والانقطاع، الاسترجاع والاستباق، وربّما آلت قيمة الشابيّ إلى هذا التردّد  
  > بين زمنين: زمن أفل وآخر قادم فالشابيّ هو التواطُؤ والخروج: التواطؤ مع السّائد والمألوف، والخروج  
  > عليهما في الوقت ذاته...  

**Texte 20 — « التِّمثَالُ »** · **علي محمود طه** · mètre **(من الخفيف)** · **24 vers** · « أفراح الوادي », in « ديوان علي محمود طه », ص 165–166, دار العودة, بيروت 1988 · **p.89–91**.

- `تمهيد` — la présentation que le poète lui-même a donnée (« ذلك لمعبد » [sic], pour « المعبد ») :
  > قدّم علي محمود طه لهذه القصيدة في ديوانه بما يلي:  
  > « الإنسان صانع الأمل ، ينحت تمثاله من قلبه وروحه و لا يزال عاكفا عليه يبدع في تصويره وصقله متخيّلا فيه  
  > الحياة ومرحها وجمالها، ولكنّ الزّمن يمضي ولا يزال تمثاله طينا جامدا وحجرا أصمّ حتّى تخمد وقدة الشّباب  
  > في الدّم الصانع الطّامح وتشعره السّنون بالعجز والضعف فيفزع إلى معبد أحلامه هاتفا بتمثاله، ولكنّ التمثال  
  > لا يتحرّك، والحلم الجميل لا يتحقّق. وهكذا تجتاح اللّيالي ذلك لمعبد وتعصف بالتّمثال فيهوي حُطاما، وهنا  
  > يصرخ اليأس الإنسانيّ ويمضي القدر في عمله.»  
- Poème (rime en « ـيقِ / ـوقِ »). Le manuel coupe les mots à la césure ; la coupe est rendue telle quelle. v.21 « مَعْنًي » et v.22 « مَخْلُوِقي » [sic] :
  > 1- أَقْبَلَ اللَّيْلُ ، وَ اتَّخَذْتُ طَرِيقِي — لَكَ، وَ النَّجْمُ مُؤْنِسِي وَ رَفِيقِي  
  > 2- وَ تَوَارَى النَّهَارُ خَلْفَ سِتَارٍ — شَفَقِيٍّ ، مِن الغَمَامِ رَقِيقِ  
  > 3- مَدَّ طَيْرُ المَسَاءِ فِيهِ جَنَاحًا — كَشِرَاعٍ فِي لُجَّةٍ مِنْ عَقِيقِ  
  > 4- هُوَ مِثْلِيَ حَيْرَانُ يَضْرِبُ فِـ — ـي اللَّيْلِ وَيَجْتَازُ كُلَّ وَادٍ سَحِيقِ  
  > 5- أَيُّهَذَا التِّمْثَالُ هَأَنَذَا جِئْتُ أَلْقَـ — ـاكَ فِي السُّكُونِ العَمِيقِ  
  > 6- حَامِلاً مِنْ غَرَائِبِ البَرِّ ، وَالبَـ — ـحْرِ وَمِنْ كُلِّ مُحْدَثٍ ، وَعَرِيقِ  
  > 7- ذَاكَ صَيْدِي الذِي أَعُودُ بِهِ لَيْـ — ـلاً وَأَمْضِي إِلَيْهِ عِنْدَ الشُّرُوقِ  
  > 8- جِئْتُ أُلْقِي بِهِ عَلَى قَدَمَيْكَ — الآنَ فِي لَهْفَةِ الغَرِيبِ المَشُوقِ  
  > 9- عَاقِدًا مِنْهُ حَوْلَ رَأْسِكَ تَاجًا — وَوِشَاحًا، لِقَدِّكَ المَمْشُوقِ!  
  > 10- صُورَةٌ أَنْتَ مِنْ بَدَائِعَ شَتَّى — وَمِثَالٌ مِنْ كُلِّ فَنٍّ رَشِيقِ  
  > 11- بِيَدِي هَذِهِ جَبَلْتُكَ₁ مِنْ قَلْـ — ـبِي وَمِنْ رَوْنَقِ الشَّبَابِ الأَنِيقِ  
  > 12- كُلَّمَا شِمْتُ₂ بَارِقًا مِنْ جَمَالٍ — طِرْتُ فِي إِثْرِهِ أَشُقُّ طَرِيقِي  
  > 13- شَهِدَ النَّجْمُ كمْ أَخَذْتُ مِنَ الرَّوْعَـ — ـةِ عَنْهُ، وَمِنْ صَفَاءِ البَرِيقِ  
  > 14- شَهِدَ الطَّائِرُ كَمْ سَكَبْتُ أَغَانِيـ — ـهِ عَلَى مَسْمَعَيْكَ سَكْبَ الرَّحِيقِ  
  > 15- شَهِدَ الكَرْمُ كَمْ عَصَرْتُ جَنَاهُ — وَ مَلأْتُ الكُؤُوسَ مِنْ إِبْرِيقِي  
  > 16- شَهِدَ البَرُّ مَا تَرَكْتُ مِنَ الغَـ — ـارِ عَلَى مِعْطَفِ الرَّبِيعِ الوَرِيقِ  
  > 17- شَهِدَ البَحْرُ لَمْ أَدَعْ فِيهِ مِنْ دُرٍّ — جَدِيرٍ بِمَفْرَقَيْكَ خَلِيقِ  
  > 18- وَلَقَدْ حَيَّرَ الطَّبِيعَةَ إِسْرَا — ئِي لَهَا كُلَّ لَيْلَةٍ وَطُرُوقِي  
  > 19- .. قُلْتُ : لاَ تَعْجَبِي فَمَا أَنَا إِلاَّ — شَبَحٌ لَجَّ₃ فِي الخَفَاءِ الوَثِيقِ  
  > 20- أَنَا يَا أُمُّ صَانِعُ الأَمَلِ الضَّا — حِكِ فِي صُورَةِ الغَدِ المَرْمُوقِ  
  > 21- صُغْتُهُ صَوْغَ خَالِقٍ يَعْشَقُ الفَـ — ـنَّ وَ يَسْمُو لِكُلِّ مَعْنًي دَقِيقِ  
  > 22- وَتَنَظَّرْتُهُ حَيَاةً، فَأَعيَانِي دَبِيـ — ـبُ الحَيَاةِ فِي مَخْلُوِقي!  
  > 23- كُلَّ يَوْمٍ أَقُولُ فِي الغَدِ، لَكِنْ — لَسْتُ أَلْقَاهُ فِي الغَدِ بِالمُفِيقِ  
  > 24- ضَاعَ عُمْرِي، وَمَا بَلَغْتُ طَرِيقِـ — ـي وَ شَكَا القَلبُ مِنْ عَذَابٍ وَضِيقِ  
- `اعرف، الشرح` :
  > 1 - جَبَلْتُكَ : (ج،ب،ل) جَبَلَ يَجْبِلُ و يَجْبُلُ :خلَق. وجبلَهُ على الشّيء طَبَعَهُ. و جِبِلَّةُ الشّيء طبيعتُه  
  > وأصلُه وما بُنِيَ عليْهِ.  
  > 2 - شِمْتُ : (ش،ي،م) شام يشيم شيْمًا السّحابَ أو البرق: نظر إليه أين يقصد وأين يُمطر، وقيل هو  
  > النّظر إليهما من بعيد.و شِمْتُ مَخايِلَ الشّيء إذا تطلّعت نحوها ببصري منتظرا.  
  > 3 - لَجَّ   : (ل،ج،ج) لجَّ يَلِجُّ و يَلَجُّ في الأمرِ:تمادى عليه وأبى أن ينصرفَ.  
- `فكّك` :
  > تنوّعت صيغ الخطاب في النصّ لتلتبس بالسّرد حينا وبالوصف حينا آخر والمناجاة في مواضع أخرى: تتبّع  
  > ألوان الخطاب هذه وحاول أن ترصد من خلالها بنية القصيدة وحركة مقاطعها.  
- `حلّل` :
  > 1 - ما مكوّنات الإطار الزّماني الذي افتُتحت به القصيدة:حلّل مرجعيّاتها مبرزا وقعها الإيحائيّ والتعبيريّ  
  > في النصّ.  
  > 2 - كيف صُوّر التمثال في القصيدة ؟ استخرج مكوّنات الصّورة مبرزا صلتها برمزيّة التمثال صورة لآمال  
  > الخلق تستبدّ بالإنسان.  
  > 3 - حلّل مخاطبة المتكلّم لأمّه الطّبيعة . ماذا تستخلص منها ؟  
- `قوّم` :
  > اعتبر بعض الدّارسين أنّ احتفاء علي محمود طه بالتقديم لهذه القصيدة علامة وعيٍ بعُسر تقبّل القارئ للنصّ  
  > وفهمه: هل تجد في التقديم الذي تصدّر النصّ ما يوجّه قراءة القصيدة نحو وجهة دلاليّة تخيّرها الشاعر  
  > وفرضها أم هل يمكن اعتبار ذلك تأسيسا لمراسم جديدة في تلقّي الخطاب الشعريّ ؟  
- `توسّع` :
  > استلهم علي محمود طه بعضا من أسطورة بيجماليون ليبني عالم هذه القصيدة الشعريّ. ابحث عن هذه  
  > الأسطورة وانظر في أطوارها لترصد نقاط التماثل والاختلاف بينها وبين هذه القصيدة.  
- `إضاءات` :
  > * عمد الشّاعر في مطلع البيت العشرين إلى تخفيف المدّ في ضمير المتكلّم المفرد «أنا» كي تستقيم له التفعيلة  
  > ومن ثمّ الوزن، وبهذا التخفيف تصبح التفعيلة الأولى من البيت «فَعِلاَتُنْ » وهذه التفعيلة لا يُمكن أن  
  > نحصل عليها لو حافظنا على الإشباع في ضمير المتكلّم المفرد «أنَا».  
  > * — « شَهِدَ الطَّائِرُ كَمْ سَكَبْتُ أَغَانِيـ — ـهِ عَلَى مَسْمَعَيْكَ سَكْبَ الرَّحِيقِ »  
  > شغل المركّب الإضافيّ المسطّر في هذا البيت وظيفة المفعول المطلق وهو في هذه الحالة لبيان النَّوع.  
- `شذرات` — **إبراهيم رماني**, « النصّ الغائب في الشّعر العربيّ الحديث », ص 53, مجلّة الوحدة, ع 49, أكتوبر 1988 :
  > النصّ الغائب هو مجموع النّصوص المتستّرة التي يحتويها النصّ الشعريّ في بنيته. وتعمل بشكل باطنيّ،  
  > عضويّ، على تحقّق هذا النصّ وتشكّل دلالته. ومن ثمّ تتعطّل أيّة عمليّة فهم واستيعاب لهذا النصّ المركّب،  
  > ولهذه الدّلالة الغامضة، بدون معرفة حقيقيّة بهذا النصّ الغائب، وتخريج معانيه، وإضاءة ظلماته الرمزيّة.  
  - L'indépendance du texte n'est pas une séparation absolue ; ses sources mêlent « العربيّ بالغربيّ، القديم بالحديث، العلميّ بالأسطوريّ، الشعبيّ بالأكاديميّ ». « فكلّ نصّ شعريّ هو تركيب معقّد لنصوص كثيرة ومتنوّعة. »
- *Image p.91* : « « المفكّر » للنّحّات الفرنسيّ رودان Rodin (1840 - 1917) ».

### نصوص تكميليّة (p.92–99)

**نصّ تكميليّ 1 — « منْ تجليات الحداثة في إنتاج جماعة الرّابطة القلميّة »** · **د. محمّد قوبعة** · « الرّومنطيقيّة ومنابع الحداثة في الشعر العربيّ », كليّة الآداب منّوبة 2000 · **p.93–94**.

- **Le rythme (p.93)** : la vision du groupe le conduit à contester « الأنموذج فيما يتعلّق بالإيقاع ». Il n'invente pas un rythme entièrement neuf ; il déplace l'ancien. **Six procédés** :
  - le شعر مقطعيّ sort des « الموشّحات », des chants religieux, scolaires et de théâtre, pour traiter de « النفس والخلود والحياة والموت، والإنسان والكون » ;
  - des mètres employés avec une fréquence différente de la « السنة الشعريّة » ;
  - le « المجزوء من البحور » ;
  - le « التدوير » ;
  - le « التضمين » et la « تنويع القوافي » ;
  - le mélange des mètres « في النصّ الشعريّ الواحد ».
- **Pourquoi garder les mètres ?** Leur vision tient que « الائتلاف والانسجام والتناغم من أسس الوحدة الكونيّة » ; le poème, œuvre du « الخالق الأصغر », doit égaler celle du « الخالق الأكبر ». Mais ils refusent l'obligation de telles زحافات et علل, la rime unique, et le vers comme « وحدة موسيقيّة نحويّة دلاليّة في آن واحد ».
- **Place historique** :
  > فكأنّنا كيفما قلّبنا النّظر في شعر جماعة الرابطة القلميّة، نخلص إلى القول إنّهم يمثّلون مرحلة مهمّة  
  > من مراحل الشعر العربيّ الحديث، بل لعلّنا لا نُبالغ إن قلنا إنّهم يُمثّلون حلقة من أولى الحلقات التي  
  > تطوّر فيها الشعر العربيّ الحديث، إن لم تكن أولاها على الإطلاق، وقد كشف لنا الإنصات إلى تلك  
  - Une vision « متكاملة متناسقة متناغمة », partagée entre « موجود لم يعُد وافيا بحاجات اليوم » et « منشود ».
- **Romantisme et modernité (p.93–94)** : le romantisme est « في قلب الحداثة » par sa libération des structures et de la mentalité traditionnelles, et par sa « وعي حادّ بالذّات ». Preuves : la révolte de جبران contre les hommes de religion, l'opposition de نعيمة, sans que cela en fasse des « ملاحدة ».
- **Sortir du modèle** (« الرّبطة », « سعوا إلى لإقامته » [sic]) : ils conçoivent un monde de remplacement :
  > نفسه، وإنّ الخروج على الأنموذج قد كان - في تقديرنا - من الأسباب التي دعت جبران وأصحابه  
  > إلى تصوّر عالم بديل لا مكان فيه للثّنائيّات الضدّيّة، عالم مثّلوه بالغاب - في أغلب الأحيان- وهو عالم  
  > سعوا إلى لإقامته على غير مثال، فإن كان فيه من مظاهر شبه بعالم الواقع فما ذاك إلاّ في العارض الزّائل،  
  > ولمّا كان عالمهم المنشود لا مثال له في واقعهم، كانت الرّحلة إليه طويلة شاقّة وما الارتحال سوى وجه  
- **Vers la تفعيلة** :
  > وأغراضه كما يتّصل بجوانب التصوير والإيقاع، وليس بناء عدد من النصوص الشعريّة على التدوير  
  > والتضمين سوى خطوة مهمّة في سبيل تعويض البيت الشعريّ بالجملة الشعريّة على المستوى النحويّ  
  > التركيبيّ والدّلاليّ. وفي سبيل الوصول إلى اعتبار «التفعيلة» وحدة موسيقيّة يعتمدها الوزن في مرحلة  
  > لاحقة من مراحل تطوّر الشّعر العربيّ.  
- **مراكز الاهتمام** :
  > * كسر جماعة الرّابطة القلميّة للأنساق الإيقاعيّة القديمة.  
  > * جماعة الرّابطة القلميّة مرحلة مهمّة من مراحل الأدب العربيّ الحديث.  
  > * الرّؤية الرّومنطيقيّة والحداثة.  
  > * وقع جماعة الرّابطة القلميّة في اتّجاهات الحداثة الشعريّة في الأدب العربيّ.  

**نصّ تكميليّ 2 — « ملامح من شعريّة ''أغاني الحياة'' »** · **هشام الرّيفي** · « الخطّ والدّائرة : الأسطوريّ في «أغاني الحياة» », ص 320–326, in « دراسات في الشعريّة الشابيّ نموذجا », بيت الحكمة, قرطاج 1988 · **p.95–97**.

- **Voix anciennes, voix romantique (p.95)** : on entend dans les « أغاني » **أبو العلاء**, **المتنبّي**, **ابن سينا**. Une voix romantique tente de couvrir « الصّوت التليد » ; de ce débat sort une voix propre, pure dans « أغاني التّائه », « الأشواق التائهة » et « صلوات في هيكل الحبّ ». Méthode : « أن نقرأ الشّابيّ بالشّابيّ ».
- **L'image : le تشبيه d'abord (p.95)** : dans sa مسامرة (« الخيال الشعريّ عند العرب »), الشّابّي méprise la rhétorique, ou « الخيال الصّناعيّ ». Pourtant :
  > البخس لكنّ الصّورة في شعره قامت مع ذلك على التشبيه، تشبيه كان الأصل في التّصوير عنده وما  
  > سواه فرع، اشتمل في الكثير على الاستعارة والمجاز المرسل واحتضنهما فكانا جزءًا منه وتبعا لهُ.  
  > وكذلك انعقدت شعريّة أبي القاسم على الدّرجة الأولى من التماثل ولم تُدرك منه الدّرجة الثانية - أي  
  > الاستعارة بسائر تصاريفها - إلاّ في القليل. وإنّما التشبيه - وإن كلف به السّرياليّون وافتتنوا وأوغلوا  
  - Ses comparaisons vont en groupe, « كبعض الطّير السّربَ », dans un « إيقاع سريع لاهث ملتاث » : le poète cherche le sens et la langue ne le secourt pas.
- **Deux imaginations (p.96)** : à côté de comparaisons scolaires, qui font « إخراج الأغمض إلى الأوضح », d'autres « انبجست من قرار الذّات » : c'est le « خيال شعريّ », « عيار الأدب الحقّ عند أبي القاسم ». Pas de barrière entre les deux, quoi qu'en dise le poète.
- **Un triangle (p.96)** : « النّفس واللّغة والخيال مثلّث مفهوميّ مهمّ في نظريّة الأدب عنده ». La langue est faible, l'imagination la soutient ; mais elle restera « عاجزة عن استيفاء ما في النّفس الإنسانيّة من عمق وسعة وخيال ».
- **Le mythique (p.96)** : les romantiques ouvrent un chemin vers « الميثولوجيّ ». Les symboles du ديوان :
  > ومن معدن الأسطوريّ نحت أبو القاسم نصيبا وافرا من شعره فقد انتثرت في«أغانيه» رموز نمطيّة  
  > بدائيّة أدركها ب « غريزته الشعريّة » كالصّباح والفجر والزّمن الجدول والزّمن الكهف والموت  
  > والوحوش والأمّ والطّير كما انتثرت فيها أيضا رموز نمطيّة من الدّرجة الثانية أخذها من المرجعيّة  
  > الرّومنطيقيّة كالمسيح وبرومثيوس. وجاءت الصّور النمطيّة تلك فجّة مُجرّدة مكشوفة ما رشّحها  
  - Réserve de l'auteur : ces images types viennent « فجّة مُجرّدة مكشوفة ».
- **L'écriture comme acte mythique (p.97)** :
  > وإذا كان حظّ «أغاني الحياة» من الأساطير الظّاهرة الصّريحة يسيرا قليلا فإنّ الكتابة الشعريّة -  
  > كما تبدو في الأغاني تلك- فعل أسطوريّ مكين. هي رفع الحجب عن الفراديس المستخفية في  
  > قرار الذّات فقد ناجى أبو القاسم فؤاده في بيت بديع اختصر الجوهر من شعريّته أن:  
  > يا قلبُ كَمْ فيكَ مِنْ دُنْيَا مُحَجَّبة — كأنّها حينَ يَبْدُو فَجْرُهَا إِرَمُ  
  - **إرم**, ville mythique « على ضفّة الجنّة », voilée à tous « إلاّ الشّعراء ».
  > هَهُنَا فِي كُلِّ آنٍ تَمَّحِي — صُوَرُ الدُّنْيَا وَ تَبْدُو مِنْ جَدِيدِ  
  > فما أشبه الفعل الشعريّ عنده بأسطورة خلق متّصلة Une perpétuelle cosmogonie.  
- **مراكز الاهتمام** :
  > * القديم والحديث في شعر الشّابيّ.  
  > * بلاغة الصّورة في أغاني الحياة.  
  > * حظّ الأسطوريّ من أغاني الحياة وتجلّياته فيها.  

**نصّ تكميليّ 3 — « عَلِي محمود طه حلقة مهمّة في تطوّرِ الشّعرِ الحديثِ »** · **د. سلمى الخضراء الجيّوسي** · « الاتّجاهات والحركات في الشعر العربيّ الحديث », ص 414–428, مركز دراسات الوحدة العربيّة, بيروت, ماي 2001 · **p.98–99**.

- **Les causes de sa célébrité selon نازك الملائكة (p.98)** : des proportions justes « من الواقعيّة والخيال » ; un renouvellement de la forme utile, ni extrême ni rebutant ; une profondeur d'idée qui touche les cultivés sans perdre la غنائيّة ; un symbolisme « معتدلة بسيطة » ; des sujets variés. L'autrice ajoute la « الحرّية العاطفيّة », surtout dans « ليالي الملاّح التّائه ».
- **La musique : un débat (p.98)** : نازك parle d'un « خيال سمعيّ مرهف » ; **شوقي ضيف** y voit la seule qualité du poète, une poésie sans rien pour l'esprit ni l'âme, « بريق المفردات ». L'autrice répond que cette critique ignore son art de peindre « مشهد يموج بالحياة والمرح ».
- **La langue (p.98)** : clarté de l'expression, qu'il tenait pour le signe du vrai don (article sur شوقي). Et une langue de la fête :
  > كانت تجربة الشّاعر في اللّغة مغامرة بحدّ ذاتها، فإلى جانب اختياره النفيس للمفردات الشعريّة  
  > ذات المضامين العاطفيّة القويّة، فإنّه قد أغنى الشّعر بلغة جديدة تعبّر عن الاحتفال والفرح، وبذلك  
  > أنقذ اللّغة الشعريّة في عصره من الكآبة التي أغرقتها فيها الأحزان الرّومانسيّة. لقد أغفل النقّاد هذا  
  - نزار قباني y a sans doute trouvé « أساسا طيّبا لتجربته ».
- **La forme (p.98–99)** : unité du poème, « المغامرة المترصِّنة ». Avant lui, le الشّعر المرسل de **شكري** et le الشّعر الحرّ d'**أبو شادي** ont échoué. Lui :
  > ومن بين تلك المساعي نجد المزدوجات والرّباعيّات وغيرها من أشكال المقطوعات تغدو أشكالا جادّة  
  > يحاولها الشّعراء باستمرار في الشّعر الحديث، وتُمهّد الطّريق لتجارب أكثر جرأة في الخمسينيّات. وقد  
  > استخدم علي محمود طه شكل المزدوجات وطوّر الموشّح ونوّع فيه كثيرًا. وقد قام بمُحاولتين ناجحتين  
  > لاستخدام بحرين اثنين معا في القصيدة نفسها («ألحان وأشعار في منزل فاجنر» من مجموعة «شرق  
  > وغرب» ، ومجموعة «هي وهو، صفحات من حبّ») غير أنّ ذلك كان يختلف اختلافا كبيرا عن  
  > الخلط المضطرب لعدد غير محدود من البحور في القصيدة الواحدة كما فعل أبو شادي.  
- **Le symbole (p.99)** : « رمزيّة الموضوع », où le poème symbolise une idée ; elle diffère du symbolisme des poètes du Liban (سعيد عقل), issu de l'école française, au nom duquel [أنطوان غطّاس] كرم l'a critiqué.
- **L'influence (p.99)** (« يثخلّف » [sic]) : grande, dans sa génération et la suivante ; une passion qui glisse rarement vers la « الميوعة ». Il a renoué les liens « بين مصر وبقيّة الوطن العربيّ بعد موت شوقي وحافظ ». Il faut le juger « بشكل نسبيّ، بوصفه حلقة مهمّة في سلسلة تطوّر الشّعر العربيّ الحديث ».
- **مراكز الاهتمام** :
  > * من أسباب شهرة علي محمود طه.  
  > * اللّغة في شعر علي محمود طه.  
  > * مساهمة علي محمود طه في تطوير الشّكل الشعريّ الحديث.  
  > * وقع علي محمود طه في معاصريه ومن جاء بعده من الشعراء.  

### ثبت بيبليوغرافي (p.100–101, abrégé)

- **كتب باللّسان العربي** : أدونيس, الثّابت والمتحوّل, ج 3 (ط 3, 1982) · إسماعيل (عزّ الدّين), الشّعر العربيّ المعاصر (1973) · الأشتر (عبد الكريم), النّثر المهجريّ, كتّاب الرّابطة القلميّة (1961) · بنّيس (محمّد), الشّعر العربيّ الحديث : بنياته وإبدالاتها (1990) · التليسي (خليفة محمّد), الشّابيّ وجبران (1974) · جيدة (عبد الحميد), الاتّجاهات الجديدة في الشّعر العربيّ المعاصر (1980) · الجيّوسي (سلمى الخضراء), الاتّجاهات والحركات في الشّعر العربيّ الحديث (2001) · حاوي (إيليا), أبو القاسم الشابيّ شاعر الحياة والموت (1972) · داود (أنس), التجديد في شعر المهجر (1967) · سعيد (خالدة), حركيّة الإبداع (1979) · السيّد (السيّد تقيّ الدّين), علي محمود طه، حياته وشعره (1964) · الشابيّ, الخيال الشعريّ عند العرب (ط 3, 1985) · عبد الحيّ (محمّد), الجمع بين النظريّة والإبداع (دكتوراه, 1996) · عبد الدّايم (صابر), موسيقى الشّعر العربيّ (1993) · فرّوخ (عمر), الشابيّ شاعر الحبّ والحياة (1960) · فهمي (ماهر حسن), الحنين والغربة في الشعر العربيّ الحديث (1970) · القرقوري (فؤاد), أهمّ مظاهر الرّومنطيقيّة في الأدب العربيّ الحديث (1988) · قوبعة (محمّد), الرّومنطيقيّة ومنابع الحداثة (2000) · مجموعة من الأساتذة, دراسات في الشعريّة، الشّابي نموذجا (1988) · المعداوي (أنور), علي محمود طه (1965) · الملائكة (نازك), قضايا الشّعر المعاصر ; شعر علي محمود طه (1965) · مندور (محمّد), الشّعر المصريّ بعد شوقي (د-ت) · ميرزا (زهير), إيليا أبو ماضي، شاعر المهجر الأكبر (1954) · نعيمة (ميخائيل), الغربال (ط 15, 1991) ; جبران خليل جبران (ط 3, 1943) · هلال (محمّد غنيمي), الرّومانتيكيّة (1986).
- **الدّوريّات** : بكّار (توفيق), حوليّات الجامعة التونسيّة, ع 3, 1966 · الجوّة (أحمد), علامات في النّقد, ع 35, 2000 · الحياة الثقافيّة, ع 69–70, 1995 (الذّكرى الستّون لوفاة الشابيّ) · صولة (عبد اللّه), علامات في النّقد, ع 37, 2000.
- **بغير اللّسان العربيّ** : Ghattas Karam (Antoine), *La vie et l'œuvre littéraire de Gibran Khalil Gibran*, Dar an Nahar, Beyrouth, 1981 · Kheir Bik (Kamal), *Le mouvement moderniste de la poésie arabe contemporaine*, Orientalistes de France, Paris, 1978.
- **موسوعات رقميّة** : ENCARTA (2005), article « Romantique » · Encyclopædia Universalis (10.0), « Romantisme », « Littérature arabe ».

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **القلب بديلا عن العقل** : romantisme et classicisme, الحقيقة والجمال, الخيال (p.8–10).
  2. **الرّابطة القلميّة وأبوللّو** : conditions, buts, traits du renouvellement (p.11–16, 93–94 ; appuis p.25, 42, 98–99).
  3. **مفهوم الشّعر ومنزلة الشّاعر** : poète prophète, médiateur, créateur de la langue, face à l'imitateur (p.20–31, 45–51 ; appuis p.27, 39, 54).
  4. **الخيال والرّؤيا طريقا إلى المعرفة** (p.32–35, 53–54, 79–81 ; appuis p.75, 95–97).
  5. **الجمال والفنّ والمرأة المثال** (p.36–44, 76–78, 89–91).
  6. **الطبيعة والمدينة، الغربة والمنشود** : مناجاة, رمز الطّير, fuite vers la nature (p.55–62, 70–75).
  7. **الحبّ والإيمان بالحياة والتمرّد** : الحبّ معرفةً, التفاؤل, الجبّار, أسطورة برومثيوس (p.63–69, 82–88 ; appui p.85).
  8. **خصائص الكتابة الرّومنطيقيّة** : تنويع القافية, التدوير, الترديد والموازنة, شعريّة النّثر, الاستعارة المكنيّة, التشبيه البليغ, التناصّ (p.22, 24–26, 43–44, 47–48, 72, 84, 91, 93–97).
- **Concepts / notions** : الرّومنطيقيّة (الرّومنتيكيّة / الرّومانسيّة) · الكلاسيكيّة · الرّابطة القلميّة · جماعة أبوللّو · المهجر · التجديد والتقليد · الأنموذج · الحداثة · الشّاعر النبيّ · الشّاعر / المقلّد / النظّام · الخيال الشعريّ / الخيال الصّناعيّ · الرّؤيا والكشف · الجمال المطلق · الموجود والمنشود · الغربة · المناجاة · الرّمز · الأسطورة · الوحدة العضويّة · الشّعر المقطعيّ، المجزوء، المزدوجات، الرّباعيّات، الموشّح · التدوير · التضمين · الشّعر المرسل / الشّعر الحرّ · التفعيلة · الانزياح · التناصّ والنصّ الغائب.
- **Points de langue et de style des إضاءات** : الترديد، التكرار، الجناس dans la prose (p.22) · التقديم والتأخير, إي قبل القسم (p.26) · الجواز الشعريّ et أن الناصبة, كم الخبريّة, صيغ الإنشاء الطلبيّ (p.30) · الحال, الاستعارة المكنيّة الأصليّة (p.35, 43) · المفعول لأجله, النعت الجملة, المركّب بالعطف (p.38) · الموازنة والتقطيع العروضيّ (p.47–48) · التمثيل في الحجاج, قرائن الرّتبة والتركيب والمعجم (p.51) · الحال والتشبيه البليغ (p.54) · الاستعارة المكنيّة (p.58, 65) · معاني النّداء والأمر والنّهي والاستفهام (p.61) · المجاز, الجناس التامّ (p.65) · رُبَّ, أفعال القلوب المتعدّية إلى مفعولين (p.69) · النعت, التشبيه المؤكّد المفصّل, التضمين / الامتصاص / الحوار (p.72) · هنالك / هناك / هنا, الاستعارة التصريحيّة (p.74) · من النّداء إلى الدّعاء, الحصر بغير…إلاّ (p.78) · التشبيه التمثيليّ (p.80) · التوازي, ردّ الأعجاز على الصّدور, التشبيه البليغ (p.84) · معاني أو (p.88).
- **Vocabulaire officiel** : محور، نصّ تمهيديّ / مختار / تكميليّ، مراكز الاهتمام ؛ تمهيد، اعرف، فكّك، حلّل، قوّم، توسّع، إضاءات، شذرات ؛ مقطع، صدر، عجز، تدوير، قافية، بحر، مجزوء ؛ مجاز، استعارة مكنيّة / تصريحيّة، تشبيه بليغ / تمثيليّ / مؤكّد، جناس، ترديد، موازنة، توازٍ ؛ إنشاء طلبيّ، خبر، نداء، أمر، نهي، استفهام، التماس، دعاء ؛ رمز، أسطورة، مناجاة، رؤيا، معراج.
- **Textes & exemples types** : le poète prophète, texte 1 et texte 2 (strophes 1–2) ; le monde sans poète, texte 2 (strophe 4) ; invocation de la poésie, texte 3 v.1 et suivants ; le réel et la vision, textes 4 et 17 ; la beauté partout, texte 5 v.1–5 ; répétition et موازنة, texte 7 v.2–9 ; poète et imitateur, texte 8 ; ascension, texte 9 v.1–2 ; ville et nature en dialogue, texte 10 ; oiseau captif, texte 11 v.4–8 ; refus de la ville, v.13–16 ; الجناس et الاستعارة en prose, texte 12 ; reprise d'أبي العلاء, texte 14 v.21 ; nature animée, texte 15 v.1–4 ; beauté des corps et beauté de l'âme, texte 16 v.15 et suivants ; parallélisme, texte 18 (« وَالمَاءُ حَوْلَكَ… ») ; défi au destin, texte 19 v.7–8 ; création et impuissance, texte 20 v.20–24.
- **Bornes de scope** :
  - ✅ **INCLUS** : les vingt textes choisis avec leurs gloses ; les trois textes liminaires et les trois textes complémentaires ; les points de langue des إضاءات ; les biographies de جبران, أبي ماضي, الشّابّي, علي محمود طه et خليل مطران telles que le manuel les donne ; la notice de برومثيوس et les œuvres qu'il a inspirées ; les extraits critiques des شذرات, avec leur source imprimée.
  - ⛔ **EXCLU** :
    - tout corrigé présenté comme officiel : le manuel n'imprime **aucune réponse** à فكّك / حلّل / قوّم / توسّع ;
    - la scansion en تفعيلات, sauf le tableau p.47 ; le mètre du texte 19, non imprimé ;
    - toute leçon de méthode : le chapitre n'a pas d'ورقة منهجيّة ;
    - les poèmes et œuvres seulement cités (« إلى البلبل », « إلى الطّاغية », « البحيرة », « صلوات في هيكل الحبّ ») au-delà des vers imprimés ;
    - la suite des textes donnés en extrait : ne rien ajouter de mémoire ;
    - les discordances du manuel, jamais en item : « الأثيرَ » (p.53) / « الأثيرُ » (p.54) ; « مِثْلُ » (p.59) / « مِثْلَ » (p.62) ; « رَقْرَاقَة » (p.82) / « رَقْرَاقَةٌ » (p.84) ; vers commentés p.30 et cités p.62 absents des poèmes ; « رتّل » et « انشد » (p.61) absents du poème p.59–60 ; repères de vers décalés en marge (p.67, 76) ; « يوسف الآية 40 » (p.72) ; « المريد » rattaché à راد dans la glose p.77 ; ط 3, 1982 (p.100) contre ط 4, 1983 (p.16, 81) pour « الثّابت والمتحوّل » ;
    - les coquilles imprimées, à ne jamais transformer en item : « التجدي! » (p.13) · « وحتّيم », « 166=167 » (p.20) · « وَسَيْحَيا » (p.24) · « ز الأسد الباكيس », « بسديوان الخليلس » (p.25) · « أقٌربائه » (p.35) · « إلَي » (p.36) · « الضّامئة » (p.37) · « حقيقة في حتّى اليوم » (p.39) · « حَتَّي » (p.42) · « ص 02 », « 7891 » (p.44) · « لأَنْسَي » (p.46) · « النّثر الذي كتبه أيضا » répété, « وثانيتهما » (p.51) · « حبيتي », « أظلع » (p.55) · « حَيُث », « الأَسَي » (p.59) · « شّاعران » (p.62) · « اتطاغية » (p.65) · « يٌشْرق » (p.68) · « يَتَلاَشي » (p.70) · « L'intertextualiaté » (p.72) · « بِالهَوَي », « الدُّجَي » (p.73) · « سْحْرِ » (p.76) · « ونتشرت » (p.77) · « تّردّد » (p.78) · « واحة » (p.79) · « الذُّرَي » (p.82) · « أفيانها » (p.84) · « فَإنِّهُ », « الدُّجَي » (p.86) · « بروموثيوس » (p.87) · « لمعبد » (p.89) · « مَعْنًي », « مَخْلُوِقي » (p.90) · « الرّبطة », « سعوا إلى لإقامته » (p.94) · « يثخلّف » (p.99). Aucun mot illisible : pas de `[?]` dans ce chapitre.

## C11 Chapitre 11 — المحور الخامس (مسلك الآداب) : من أشكال القصّ العربيّ الحديث — الرّواية : « خان الخليلي » لنجيب محفوظ (`11-riwaya-khan-al-khalili`, tome 2, p.102–173, transcrit à profondeur de génération)

Cinquième محور, propre à la filière Lettres (garde p.102 : « لمسلك الآداب ») : **72 pages imprimées**, **un seul roman**, « **خان الخليلي** » de **نجيب محفوظ** (دار مصر للطّباعة, مطبوعات مكتبة مصر, د-ت), suivi de son incipit (الفصل 1) à sa clôture (الفصل 51). Montage : trois textes liminaires (p.105–111), notice de l'auteur (p.112), **onze extraits** (p.114–168), **quatre ورقات منهجيّة** (المكان p.119, السّرد p.125, الشّخصيّة القصصيّة p.145–146, الزّمن p.159), deux textes complémentaires (p.170–172), ثبت بيبليوغرافي (p.173). Le manuel n'imprime **aucun corrigé**. Les chiffres entre parenthèses dans les textes sont les appels du bloc الشّرح, les astérisques ceux des الأعلام/الأماكن.

- **فهرس المحور (p.103)** :

| | العنوان | ص | مراكز الاهتمام (نصّ الفهرس) |
|---|---|---|---|
| ت1 | في العلاقة بين القصّة والرّواية | 105–107 | الرّواية والأقصوصة شكلان أدبيّان متمايزان |
| ت2 | مدخل إلى قراءة روايات نجيب محفوظ | 108–109 | أهمّ مراحل مسيرة نجيب محفوظ الرّوائيّة – السّمات البنائيّة لكلّ مرحلة – تجلّيات ''الواقعيّة'' في أدب نجيب محفوظ |
| ت3 | الواقعيّة الرّوائيّة في أدب نجييب [sic] محفوظ | 110–111 | من سمات ''الواقعيّة'' ووظائفها |
| 1 | لعلّ الطّالع أن يتبدّل | 114–118 | موقع صورة المكان من برنامج الرّواية السّرديّ – طرائق رسم الشّخصيّة |
| 2 | بدا كالطّفل الغرير | 120–124 | موقع المرأة من عالم الشخصيّة المحوريّة – صلة البنية السّرديّة بعالم الشّخصيّة النفسيّ |
| 3 | غدا تُؤلّف العشرة بين قلوبنا | 126–129 | الوصف والإيحاء – عالم الأسرة والعلاقات بين الشّخصيّات |
| 4 | حياتك ليست بذي بال | 131–135 | صورة المثقّف وهواجسه – الرّواية خطابا يُشَاكِلُ الواقع |
| 5 | تراجع لائذا بالسّلامة | 136–139 | البناء الدرامي لشخصيّة البطل |
| 6 | نويت الحبّ | 140–144 | تعدّد البرامج السرديّة في النّصّ الرّوائي |
| 7 | نوال | 147–150 | رمزيّة المرأة في الرّواية وموقعها من مسارات الحبكة الرّوائيّة |
| 8 | غلقا إلى الأبد | 151–154 | وظائف الحوار الباطنيّ |
| 9 | خطر له خاطر مُخيف | 155–158 | أشكال الإيحاء من خلال المكان والزّمان – رمزيّة الشّخصيّات في الرّواية |
| 10 | أفظع بها من حقيقة | 160–163 | صورة الموت في الرّواية – من أشكال الإيحاء في الرّواية |
| 11 | لشدّ ما تحمّل هذا القلب | 164–168 | النّهاية في الرّواية : أساليبها وأبعادها الجماليّة والدّلاليّة |
| ك1 | شخصيّات خان الخليلي بين البعد الاجتماعيّ والعمق النفسيّ | 170–171 | من ملامح البطل الإشكاليّ – المضطهد والضّائع نمطان اجتماعيّان ونموذجان نفسيّان |
| ك2 | البعد الملحميّ في خان الخليلي | 172 | صراع الشّخصيّات ضدّ القدر – ارتباط نموّ الشّخصيّات بتطوّر الأحداث |

Les onze textes sont rangés sous **deux axes**, imprimés à la verticale dans le فهرس et repris en garde p.113 : « الخصائص الفنيّة المميّزة للرّواية » et « الأبعاد الاجتماعيّة والإنسانيّة في الرّواية » (فهرس : « الأبعاد الإنسانيّة والاجتماعيّة المميّزة للرّواية »).

- **Fil du roman, tel que les onze extraits le donnent** :

| Extrait | الفصل | Ce qui arrive |
|---|---|---|
| 1 | 1 | Septembre 1941 : أحمد عاكف quitte السّكاكيني pour خان الخليلي, à cause des raids |
| 2 | 4 | La jeune fille de l'escalier ; retour sur ses échecs avec les femmes |
| 3 | 7 | Sa mère et les voisines : le mensonge des femmes, le mensonge des hommes |
| 4 | 11 | Au café الزّهرة, une nuit de ramadan : débat avec أحمد راشد |
| 5 | 13 | La fenêtre et le balcon : il aime نوال et n'ose rien |
| 6 | 16–17 | Son frère رُشدي revient d'أسيوط, voit نوال, décide de l'aimer |
| 7 | 21 | Le point de vue de نوال ; elle retrouve رُشدي sur la terrasse |
| 8 | 21 | أحمد a compris ; monologue ; il ferme la fenêtre |
| 9 | 37 | رُشدي tuberculeux ; promenade avec نوال devant le cimetière |
| 10 | 48 | Mort et enterrement de رُشدي |
| 11 | 51 | Fin août 1942 : adieux au quartier |

- **Montage (fidèle au manuel)** :

### نصوص تمهيديّة (p.104–112)

**نصّ تمهيديّ 1 — « في العلاقة بين القصّة والرّواية »** · **د. عبد الرزّاق الهمّامي** · الحكاية والتأويل في قصص نجيب محفوظ وجمال الغيطاني, ص ص 13–18 (أطروحة دكتورا [sic], كليّة الآداب بمنّوبة, جوان 1999) · **p.105–107**.

- **Le préjugé réfuté** : la nouvelle serait un genre « مُلحَقا بالرّواية ». Voix citées : **براندر مايتوز** (1901), « فالقصّة القصيرة مجرّد رواية مصغّرة الحجم » ; **صبري حافظ**, qui constate que la nouvelle « تعرّضت إلى بعض الإهمال » des théoriciens ; on lui reproche de réduire l'expérience humaine « إلى عناصرها الأوّليّة من هزيمة واغتراب », et on la tient pour « شكل غير مكتمل أو جزئيّ ».
- **La thèse** :
  > إنّ الأمر على خلاف ما ذُكِر تماما، إذ أنّ هذه الأحكام في مُجملها تنطلق من مقدّمات خاطئة  
  > فالعلاقة بين الرّواية والقصّة القصيرة ليست علاقة بين أصل وفرع، بل هما شكلان أدبيّان مُختلفان  
  > جذريّا، لكلّ منهما خصوصيّاته المميّزة، وتقنيّاته المختلفة، وقد حسم النّاقد الشّكلانيّ الرّوسيّ  
  > «إيخنباوم» هذا الجدل حول القصّة والرّواية حين أعلن «أنّ القصّة والرّواية شكلان مختلفان نوعيّا  
  > ومتناقضان أيضا، فالرّواية شكل توليفيّ سواء تطوّرت عبر مجموعة من القصص أو تراكبت بإدماج  
  > المادّة الأخلاقيّة والسّلوكيّة فيها، أمّا القصّة فإنّها شكل أساسيّ أوّليّ، وإن كان هذا لا يعني أنّها شكل  
  > بدائيّ، وتستقي الرّواية مادّتها من التّاريخ والتّرحال، أمّا القصّة فإنّها تستمدّ عالمها من الحكايات  
  > والنّوادر والأساطير، فالخلاف مشروط بالتّمايز النّوعيّ الأساسيّ بين الشّكلين الكبير والصّغير».  
- **صبري حافظ** en conclut qu'on ne discute pas un genre avec les termes de l'autre : les ressemblances sont « عرضيّ وسطحيّ », les différences profondes.
- **ماري لويز بارت**, critère de l'effet :
  > معتبرة أنّه اختلاف نوعيّ، فالقصّة القصيرة الحقيقيّة تختلف عن الرّواية على أساس وحدة الانطباع  
  > الذي تتركه في المتلقّي - أو بصورة أكثر دقّة- تقوم على وحدة لا يُمكن أن تتوفّر في الرّواية، إنّ  
  > الرّوائيّ لديه من الوقت والمكان ما يسمح له بحرّية الحركة الكاملة، أمّا كاتب القصّة القصيرة، فلا بُدّ  
  > أن يكون مركّزا وموجزا، فالمطلوب في القصّة القصيرة إيجاز وتكثيف، والتكثيف البالغ شيء جوهريّ  
  > للقصّة القصيرة ولكاتبها، إنّ النِّصفَ لدَيْه أهمُّ من الواحد الكامل عند أيّ مُبدع آخر، وحين يكون  
- **بوريس إيخنباوم**, critère de la construction :
  > تبيان هذا الفرق الجوهريّ معتبرا أنّ القصّة القصيرة تُبنى على قاعدة التناقض، أو انعدام التّصادف، أو  
  > خطأ، أو تعارض، فكلّ شيء في القصّة القصيرة كما في الأحدوثة يميل نحو الخلاصة. إنّ القصّة  
  > القصيرة يجب أن تنطلق بقوّة، مثل صاروخ ألقي من طائرة ليضرب بحدّة وبكلّ قواه الهدف المنشود،  
  > ويوحي مصطلح القصّة القصيرة Short story دائما بوجود حكاية عليها أن تلبّي شرطين اثنين: الأبعاد  
  > المُختصَرة والتشديد على الخلاصة، فهذان الشّرطان يخلقان شكلا مُختلفا تمام الاختلاف، في أهدافه  
  > وأنساقه عن الرّواية، وهناك عوامل أخرى تقوم بدور رئيسيّ في الرّواية، ونعني التقنية المستعملة لإبطاء  
  > الحدث ولمزج العناصر المتعارضة ووصلها وقابليّة تطوير المراحل وربطها فيما بينها وخلق مراكز  
  > اهتمام متباينة، وسوق حبكات متوازية إلخ... إنّ هذا البناء يستدعي أن تكون الرّواية لحظة إضعاف،  
  > وليست لحظة تقوية، ذلك أنّ نقطة أوج الحدث الرّئيسيّ يجب أن تكون في مكان ما قبل النّهاية، إنّ  
  > الرّواية تتميّز بوجود خاتمة وهي خلاصة زائفة أو بيان حصيلة يفتح أفقا أو يحكي للقارئ مآل  
  > الشخصيات الرّئيسيّة، ولهذا فإنّ من الطّبيعيّ أن تكون الخاتمة غير المنتظرة شاذّة جدّا في الرّواية... إنّ  
  > الأبعاد الكبيرة وتنوّع المراحل يمنعان وجود نموذج بناء متماثل بينما تميل القصّة القصيرة على وجه  
  > التحديد إلى النّهاية غير المتوقّعة حيث يصل كلّ ما سبق إلى أوْجِه، ويجب أن يتبع نقطة الأوج في  
  > الرّواية نوع من الانحدار بينما يكون من الطّبيعيّ في القصّة القصيرة التوقّف عند القمّة التي تمّ بلوغها،  
  > فلنقارن الرّواية بنزهة طويلة خلال أمكنة مُختلفة تفترض رُجوعا هادئا، والقصّة القصيرة بصعود تلّ  
  > هدفه الإطلال على مشهدِ مَا يَنْكَشِفُ من ذلك الارتفاع.  
  > إنّ القصّة القصيرة تذكّرنا بالمسألة التي تتلخّص في وضع معادلة ذات طرف مجهول واحد، أمّا الرّواية  
  > فهي مسألة ذات قواعد متباينة تقوم على إيجاد حلّ لها عن طريق نظام من المعادلات ذات أطراف  
  > مجهولة متعدّدة، نظرا لأنّ الأبنية الوسيطة هي أهمّ من الجواب النّهائيّ. القصّة القصيرة لُغز أمّا الرّواية  
  > فتُطابق الأحجية الرّمزيّة أو العلامة الرمزيّة.  
- **Tableau de synthèse** (termes du texte) :

| | الرّواية | القصّة القصيرة |
|---|---|---|
| نوع الشّكل | « شكل توليفيّ » | « شكل أساسيّ أوّليّ » |
| المادّة | « من التّاريخ والتّرحال » | « من الحكايات والنّوادر والأساطير » |
| الكتابة | « حرّية الحركة الكاملة » | « إيجاز وتكثيف », وحدة الانطباع |
| نقطة الأوج | « في مكان ما قبل النّهاية », ثمّ انحدار | à la fin, « التوقّف عند القمّة » |
| الخاتمة | « خلاصة زائفة أو بيان حصيلة » | « النّهاية غير المتوقّعة » |
| الصّورة | نزهة طويلة ; نظام من المعادلات ; الأحجية الرّمزيّة | صعود تلّ ; معادلة ذات طرف مجهول واحد ; لُغز |

- **مراكز الاهتمام (p.107)** :
  > * موقع الرّواية والأقصوصة من النّظريّة الأدبيّة.  
  > * الرّواية والأقصوصة شكلان أدبيّان متمايزان.  
  > * الخصائص الفارقة لكلّ من الرّواية والقصّة.  

**نصّ تمهيديّ 2 — « مدخل إلى قراءةِ روايات نجيب محفوظ »** · **عن د. سامي سويدان (بتصرّف)** · مجلّة الفكر العربيّ المعاصر, العدد 69–66 [sic], جويلية–أوت 1989, ص ص 65–71 · **p.108–109**.

- **Position** : l'œuvre de محفوظ « يكاد يختزل في نصف قرن ما أنجزته الرّواية الغربيّة في قرنين أو أكثر ». On peut classer ses romans, à condition de ne regarder que « الجانب الغالب والمحدّد في العمل الرّوائيّ ».
- **Les sept types** :

| | النّمط | الأثر (السّنة) | السّمة المميّزة |
|---|---|---|---|
| 1 | التّاريخيّة التقليديّة | عبث الأقدار (1939) | intrigue fondée sur « معطيات تاريخيّة عرفتها حياة مصر أيّام الفراعنة », vies privées mêlées aux événements |
| 2 | الواقعيّة التقليديّة | القاهرة الجديدة (1945) | monde « مُستمدّ من الواقع الاجتماعيّ السّائد » ; les personnages s'élèvent « إلى مستوى النموذج الدّالّ على فئة اجتماعيّة » : la classe moyenne égyptienne |
| 3 | الملحميّة | دينيّة : أولاد حارتنا (1959) ; شعبيّة : ملحمة الحرافيش (1974) | des générations, « أحداث يمتزج فيها الأسطوريّ بالواقعيّ، والخارق بالمعقول », sur un temps long |
| 4 | الوجدانيّة | السّراب (1948) ; اللصّ والكلاب (1961) | une seule conscience au centre du récit ; ses pensées sont « مجالا قصصيّا مُوازيا لمتابعة الحدث » : « تيّار الوعي » |
| 5 | السّياسيّة | annoncée par اللصّ والكلاب et ثرثرة فوق النّيل ; explicite dans ميرامار (1967) | lutte des classes, rapport au pouvoir ; les personnages sont « التمثيلَ الصّريح لطبقات اجتماعيّة وفئات سياسيّة » |
| 6 | الألفبائيّة | المرايا (1972) | personnages présentés « بناء على ترتيب هجائيّ ألفبائيّ لأسمائها » |
| 7 | المُعارضة | ليالي ألف ليلة وليلة (1982) | prend « من حكاية أخرى الحبكة الخلفيّة لحكايتها هي » : s'appuie sur une œuvre littéraire, non sur un travail d'histoire |

- **Note (1)** : les classements varient. نبيل راغب fait du السّراب une étape psychologique « مبتورة » ; d'autres (مصطفى التّواتي, الصّادق قسّومة) parlent de « الرّواية الذهنيّة », d'autres encore de « الرّواية الجديدة ». Le texte ne place pas nommément خان الخليلي : ne pas l'attribuer à cet auteur.
- **مراكز الاهتمام (p.109)** :
  > * منزلة إنتاج نجيب محفوظ الرّوائي من الأدب العربيّ الحديث.  
  > * أهمّ مراحل مسيرة نجيب محفوظ روائيّا والسمات البنائيّة لكلّ مرحلة من هذه المراحل.  

**نصّ تمهيديّ 3 — « الواقعيّة الرّوائيّة في أدب نجيب محفوظ »** · **أسعد سكّاف** · مجلّة الفكر العربيّ المعاصر, ع 74–75, مارس/أفريل 1990, ص–ص 102–103 · **p.110–111**.

- **Du local à l'universel** : محفوظ part de l'histoire de l'Égypte puis de la vie de ses classes populaires, et mène ces questions « من المستوى الإقليميّ المحلّي الضيّق إلى المستوى الإنسانيّ الشامل », « دون التنكّر لما يحيط بالأديب ». Ce qui a permis ce saut, « إنّما هو النهج الواقعيّ الذي انتهجه ».
- **Un réalisme vécu** : « الواقعيّة عند محفوظ نمط حياة ونهج تفكير، ومن ثمّ طريقة تعبير » ; les lecteurs y ont reconnu « مشكلاتهم وقضاياهم ».
- **Les quatre مسلّمات** (texte intégral) :
  > 1 - ليست الواقعيّة تصويرا فوتوغرافيًّا للواقع، فإنّها وإن كانت قد اتّخذت من الواقع اسمها  
  > وتأخذ منه مضامينها وأشكالها؛ إلاّ أنّها ليست كما يُتَوَهَّمُ نقلا وصفيًّا للواقع، إنّما الواقعيّة الفنيّة  
  > موقف فحواه تصوير الحياة، وإعادة رسم الواقع بكل إخلاص ، بعد الانفعال به والتفاعل الوجدانيّ  
  > معه عن طريق ابتكار الرؤى وعن طريق التحليق بأجنحة الخيال إلى الآفاق الرحبة نجتني منها الصور،  
  > ونحيي عن طريقها المشاعر.  
  > 2 - الأدب الواقعي هو الأدب الّذي لا يتعالى على مألوف الحياة، وما فيه من تناقضات، إنّما هو  
  > الأدب الملتصق بحياة النّاس، الضالع والمعنيّ بالكشف عن تلك التناقضات والثورة عليها بغية  
  > التخفيف منها، إن لم يكن قادرا على استئصالها جذريّا.  
  > 3 - الواقعيّة ليست إرادة انتقائيّة، إنّما هي ميزة مرحلة حضاريّة وملمح من ملامح الحركة  
  > الإبداعيّة في مرحلة من مراحل الحركة التاريخيّة. فواقعيّة نجيب محفوظ لم تكن إراديّة، لم ينْتَقِ أو يختر  
  > واقعيته، إنّما كان واحدا من مفكّرين عدّة دفعتهم حركة التاريخ المصري فالعربيّ إلى واقعيّتهم التي  
  > انبثقت من قلب الحياة المصريّة نفسها أمثال يوسف إدريس ويوسف الشاروني وسواهما.  
  > 4 - الواقعيّة بمفهومها الحقيقيّ لا تؤدّي مهمّتها، وهي جعل التقدّم التاريخيّ في مصلحة الإنسان  
  > كما يرى ''جوركي''، ما لم يتمّ التلاحم بين الموقف الإنسانيّ للكاتب وبين الموضوع الواقعيّ، وما لم يكن  
  > هذا التلاحم نابعا من وجدان الكاتب وذاتيّته التي هي مصدر الخلق.  
- **Conclusion** :
  > وقد انطلق نجيب محفوظ من فهم ناضج للواقعيّة، وهو الذي رأى أنّ الفنّ ليس نشاطا فرديا محضا  
  > أو نشاطا ترفيهيا، بل هو نشاط اجتماعيّ إنسانيّ هادف ، ينبع من الفرد لكونه كائنا اجتماعيّا يمارس  
  > الحياة الجماعيّة، وينفعل بأحداثها ويتأثّر وجدانه بحقائقها الموضوعيّة، ويؤثّر هو بدوره فيها على قدر  
  > وعيه بقوانين تطوّرها.  
- `اعرف` — **جائزة نوبل** : décernée chaque année depuis le 10 décembre 1901 (الفيزياء، الكيمياء، الطبّ، الأدب، السّلام ; depuis 1969 الاقتصاد) ; محفوظ, 1988, « أوّل أديب عربيّ يحظى بهذه الجائزة ».
- **مراكز الاهتمام (p.111)** :
  > * أدب نجيب محفوظ من المحليّة إلى الكونيّة.  
  > * واقعيّة محفوظ طريقة في التعبير.  
  > * من سمات الواقعيّة ووظائفها.  

**Notice — نجيب محفوظ (p.112)** :

> وُلد نجيب محفوظ بالقاهرة في أسرة متوسّطة سنة 1912 . وكانت نشأته الأولى بأقدم أحياء القاهرة  
> وأعرقها وأكثرها شعبيّة، بين العبّاسيّة والجمّاليّة. نال الإجازة في الفلسفة من كليّة الآداب بجامعة القاهرة سنة  
> 1934 ،  
> عمل في العديد من الوظائف الحكوميّة، وتقلّد طائفة من المناصب المُختلفة أهمّها رئاسة مجلس إدارة  
> مؤسّسة السينما. كان لنشأته في البيئة الشعبيّة المصريّة أعمق الأثر في إبداعاته فضلا عن تأثّره بثقافة الروّاد  
> الاشتراكيّة وخاصّة منهم سلامة موسى (1958-1887) وما طالعه من أعمال روائيّة غربيّة حديثة.  
> انطلقت مسيرة نجيب محفوظ كاتبا روائيّا سنة 1939 مع روايته التاريخيّة عبث الأقدار لتتواصل في نسق  
> تطوّريّ استطاع من خلاله الرّجل أن يُسهم لا في ترسيخ فنّ الرّواية في الأدب العربيّ الحديث فحسب وإنّما،  
> كذلك، في اختزال تاريخ فنّ الرّواية - هذا المُنجز الأوروبيّ البرجوازيّ على حدّ تعبير لوكاتش- اختزالا طوّر  
> أشكال هذا الفنّ تطويرا جعله «ديوان العرب» في عصرنا الحديث.  
> تُرجمت غالب آثار نجيب محفوظ الرّوائيّة إلى لغات عديدة وأحرز جائزة نوبل للآداب سنة 1988 فكان  
> بذلك أوّل أديب عربيّ ينال هذه الجائزة السنيّة.  

### نصوص مختارة — النصّ 1 (p.113–118)

**النصّ 1 — « لَعَلَّ الطَّالِعَ أَنْ يَتَبدَّلَ »** · خان الخليلي, الفصل 1, ص ص 5–9 · **p.114–118** · l'**incipit** du roman · personnages : **أحمد عاكف**, le portier nubien, la mère.

- `تمهيد` :
  > لفواتح الرّوايات قيمة كبرى في الكشف عن هويّاتها الأجناسيّة والفنيّة إيحاءً بملامح برامجها السّرديّة  
  > وكشفًا عن الأطُر مكانا وزمانا ورسما لبعض ملامح الشّخوص. وبهذا النصّ افتتحت رواية خان الخليلي  
  > لنجيب محفوظ.  
- **Étapes du récit** :
  1. *Le cadre daté* : « انتصفت السّاعة الثانية من مساء يوم من سبتمبر سنة 1941 ، موعد انصراف الدّواوين ». Les employés sortent des ministères « كالفيضان العارم » ; أحمد عاكف, « الموظّف بالأشغال », ne rentre pas à السّكاكيني : ce jour-là, sa direction est الأزهر, pour la première fois.
  2. *Pourquoi ce départ* : après une nuit de raid, « تلك اللّيلة الشيطانيّة التي زلزلت أفئدة القاهرة زلزالا شديدا », la famille a fui en quelques jours une maison habitée « عقودا من العمر كاملة ». Il dit : « سبحان الذي يُغَيِّرُ ولا يتغيَّر ! »
  3. *Regret et espoir mêlés* (passage décisif, d'où vient le titre) :
  > أفئدة القاهرة زلزالا شديدا. وبين الحزن والتعزّي، والأسى والتأسّي، مضى يذرع الطّوار في انتظار  
  > ترام يوصله إلى ميدان الملكة فريدة، وقد ابتلّ جبينه عرقًا، وكانت الحال لا تخلو من لذّة طريفة، ذلك  
  > أنّه مُقبل على استجلاء جديد، واستقبال تغيير: مرقدٍ جديدٍ ومنظرٍ جديدٍ وجوٍّ جديدٍ وجيران جُدُدٍ،  
  > فلعلّ الطّالع أن يتبدّل، ولعلّ الحظّ أن يتجدّد، ولعلّ مشاعر خامدة أن تنفض عن صفحتها غبار الجمود  
  > وتبعث فيها اليقظة والحياة من جديد. هذه لذّة الاستطلاع ولذّة المُقامرة ولذّة الجري وراء الأمل، بل  
  > هي لذّة استعلاء خفيّة ناشئة من انتقاله إلى حيّ دون حيّه القديم منزلة وعلما. ولم يكُن رأى المسكن  
  4. *Portrait physique du héros* en marche :
  > من الموت المُخيف ؟». مضى يذرع الطّوار لأنّه لم يكن يحتمل الجمود طويلا، وكأنّما سُوّيَتْ أعصابُهُ  
  > من قلق، وكان يُدخّن سيجارة بعجلة دلّت على انشغاله، فبدا في اضطراب حركته وقلق منظره  
  > وشذوذ هندامه كهلا مُتعَبًا ضَيّق الصّدر تلوح في عينيه نظرة شاردة تغيب بصاحبها عمّا حوله، كان  
  > يدنو من ختام الأربعين، يسترعي الانتباه بنحافة قامته وطولها واضطراب ملابسه اضطرابا يستدرّ  
  > الرّثاء، والواقع أنّ تكسّرَ بنطلونه وانحسارَ ذراعَيْ الجاكتّة عن رُسغيْهِ، وتَلَبُّدَ العرق على حَرْفِ  
  > طربوشه، وتقبُّضَ القميص ورثاثةَ رباط الرّقبة، وصلعتَه البيضاويّةَ، وسَعْيَ المشيب إلى قذاله وفوديه،  
  > كلّ ذلك أوهم بكبر سنّه، وفي ما عدا ذلك فوجهه نحيل مستطيل، شاحب اللّون، ذو رأس مستطيل  
  > ينحدر انحدارًا خفيفا إلى جبهة تميل إلى الضّيق، يحدّها حاجبان مستقيمان خفيفان متباعدان، يظلاّن  
  > عينين بالغتين في امتدادهما وضيقهما، فهما تكادان أن تملآ صفحة الوجه الضيّقة، فإذا ضيّقهما ليحدّ  
  > بصره أو ليتّقي شعاع الشّمس بدتا مُغمضتين واختفى لونهما العسليّ العميق، وقد تساقطت أهدابهما  
  > واحمرّت أشفارهما احمرارا خفيفا، يتوسّطهما أنف دقيق وفم رشيق الشفتين وذقن صغير مُدَبَّبٌ.  
  > ومن عجب أنّه عُدَّ يوما ممّن يُعنون بحسن هندامهم وأناقتهم، وبدا إذ ذاك في صورة مقبولة، ولكنّ  
  > اليأس والحرص وما اعتراه بعد ذلك من داء التشبّه بالمفكّرين نزع به عن أيّة عناية بنفسه أو بلباسه.  
  5. *Le trajet* : tram 15, puis 19 ; il jette par habitude le ticket encore valable et doit en racheter un : trait d'avarice sans excès, « فحرصه ليس من العنف بحيث يغُلُّه عن الإنفاق، ولكنّه لا يعفيه أبدا من التألّم كلّما وجب الإنفاق ».
  6. *L'arrivée* : immeubles neufs « كأنّها ثكنات هائلة يضلّ فيها البصر », foule, cris ; il se trouble et demande son chemin au portier : العمارة رقم 7, الشقّة رقم 12.
  7. *Description du quartier par ses yeux* (passage décisif) :
  > إلى اليسار، العمارة رقم «7» ». وتريّث قليلا ليُلقي نظرة على ما حوله. كان الشّارع طويلا في ضيق،  
  > تقوم على جانبيه عمارات مُربّعة القوائم تصل بينها ممرّات جانبيّة تُقاطع الشّارع الأصليّ، وتزحم  
  > جوانب الممرّات والشارع نفسه بالحوانيت، فحانوت ساعاتيّ وخطّاط وآخر للشّاي ورابع للسجّاد  
  > وخامس رفّاء(3) وسادس للتّحف وسابع وثامن إلخ إلخ. وتقع هنا وهناك مقاهي لا يزيد حجم  
  > الواحدة على حجم حانوت. وقد لزم البوّابون أبواب العمارات بوجوه كالقطران وعمائم كالحليب  
  > وأعين حالمة كأنّما خدّرتها الرّوائح العطريّة وذرّات البخور الهائمة في الفضاء، والجوّ متلفّع بغلالة  
  > سمراء كأنّ الحيّ في مكان لا تُشرق عليه الشّمس، وذلك أنّ سماءه في نواح كثيرة منها محجوبة  
  > بشرفات توصل ما بين العمارات، وقد جلس الصنّاع أمام الحوانيت يكبّون على فنونهم في صبر وأناة  
  > ويبدعون آيات بيّنات من أفانين الصّناعة، فالحيّ العتيق ما يزال يحتفظ باليد البشريّة بقديم سمعتها في  
  > المهارة والإبداع، وقد صمد للحضارة الحديثة يلقى سرعتها الجنونيّة بحكمته الهادئة وآليّتها المعقّدة  
  > بفنّه البسيط وواقعيّتها الصّارمة بخياله الحالم ونورها الوهّاج بسمرته النّاعسة. قلّب فيما حوله طرفا  
  8. *Le seuil* : craint de se perdre dans « هذا التيه », monte un escalier en colimaçon ; sa mère ouvre : « أرأيت إلى هذه الدّنيا العجيبة؟ » – « مُباركٌ عليك البيت الجديد! ».
- **Oppositions du texte** : السّكاكيني (المقام القديم الحبيب, le danger) ≠ خان الخليلي (« حيّ بلديّ عتيق », la sécurité) ; الحزن ≠ التعزّي ; l'élégance d'autrefois ≠ le laisser-aller présent ; الحيّ العتيق ≠ الحضارة الحديثة.
- `اعرف`, الشّرح :
  > 1 - يغلّ   : (غ،ل،ل) فعل مضارع. غلّ يغُلّ، قيّد ومنع.  
  > 2 - يتسمّت : (س،م،ت) فعل مضارع. سمَت يسمُتُ سمتًا: قصَدَ.  
  > 3 - رفّاء   : (ر،ف،ء) صيغة مُبالغة مُحّضت لاسم حرفة. رفأ الثّوبَ يرفَؤُهُ رَفْأً: لأَمَ خَرْقَهُ وضمّ  
  > بعضه إلى بعض وأصلح ما وَهَى منه. وقد تُقلب الهمزة واوا فنقول: رَفَوْتُ الثّوبَ رَفْوًا.  
- `فكّك` : « قسّم النصّ إلى مقاطع باعتماد عنصر المكان معيارا. »
- `حلّل` :
  > 1 - قام عالم شخصيّة أحمد عاكف في وجه من وجوهه على المقابلة بين إطارين مكانيّين مُختلفين وزمنين  
  > مُتباينين. تتبّع وجوه هذه المُقابلة وارصد أثرها في الكشف عن عالم أحمد عاكف النّفسيّ.  
  > 2 - ما قيمة تحديد السّارد زمن انطلاق الوقائع في الرّواية بدقّة؟  
  > 3 - يُمثّل حيّ خان الخليلي في هذا النصّ عماد مشروع الرّواية السّردي: استخرج من النصّ العلامات الدّالة  
  > على ذلك وبيّن أثرها في إعطاء المكان أبعادا نفسيّة ورمزيّة تختزل في ذاتها خطّة نجيب محفوظ في بناء  
  > روايته.  
  > 4 - استخرج خُطاطة الوصف المعتمَدة في استكشاف خان الخليليّ وحلّل مكوّناتها ووظائفها.  
- `قوّم` :
  > علّق الواصف على حيّ خان الخليلي بالقول: «فالحيّ العتيق ما يزال يحتفظ باليد البشريّة بقديم سمعتها  
  > في المهارة والإبداع، وقد صمد للحضارة الحديثة يلقى سرعتها الجنونيّة بحكمته الهادئة وآليّتها المعقّدة  
  > بفنّه البسيط وواقعيّتها الصّارمة بخياله الحالم ونورها الوهّاج» ما رأيك في هذه المقابلة بين صمود الحيّ  
  > العتيق وغزو الحضارة الحديثة ؟ هل نحتاج في عصرنا الحديث إلى القيم التي حملتها صورة الحيّ العتيق  
  > كما رسمها الواصف ؟ حرّر في ذلك فقرة حجاجيّة تدعم فيها مواقفك بما تراه مناسبا من الحجج.  
- `توسّع` :
  > * عُدْ إلى أقصوصة محمود تيمور «نبّوت الخفير» وقارن صورة شارع السّلسبيل فيها بصورة خان الخليلي  
  > كما قُدّمت في هذا النصّ مُبرزا مميّزات الاتّجاه الواقعي في النّصيّن.  
  > * قارن الدّارس سليمان الشطّي رواية خان الخليلي بروايات القاهرة الجديدة وزقاق المدقّ وبداية ونهاية في  
  > كتابه الرّمز والرمزيّة في أدب نجيب محفوظ (ص ص 76-75)، فقال:«تنفرد هذه الرّواية دون روايات  
  > نجيب محفوظ الأخرى في أنّها تطرح نماذج مُعاكسة لبقيّة النّماذج الأخرى، حين تعود هذه إلى الحيّ  
  > القديم بحثا عن الأمان فكلّ النّماذج السّابقة واللاّحقة تتحرّك في اتّجاه منحصر في إطار واحد هو  
  > الخروج والتّجاوز المكانيّ ومن ثمّ الطّبقيّ أو على الأقلّ تجاوز المأساة الخاصّة إلى شطّ الأمان. ولكن خان  
  > الخليلي تتّخذ خطّا مُعاكسا. إنّها تتحرّك أيضا ولكن إلى الدّاخل هربا وخوفا من أبشع معطيات الحضارة  
  > الحديثة:الحرب». توسّع في هذه المقارنة بمطالعة رواية على الأقلّ من الرّوايات موضوع المُقارنة وصُغ أهمّ  
  > ملاحظاتك في جذاذة تستأنس بها عند الحاجة في تعاملك مع بقيّة النّصوص المُختارة من هذه الرّواية.  
- `إضاءات` — **الاستفهام الإنكاريّ والدّعاء (الإنشاء، باب المعاني) · الوقف الوصفيّ** :
  > * [وأوسعت له مستضحكة وهي تقول «أرأيت إلى هذه الدنيا العجيبة؟»، فجاز الباب وهو يقول مبتسما:  
  > «مبارك عليك البيت الجديد»]. عمد المتكلّمان إلى عملين لغويّين للتعبير عن موقفيهما، والكشف عمّا  
  > اعتمل بنفسيهما، فقول الأمّ «أرأيت إلى هذه الدنيا العجيبة» استفهام إنكاري يحمل معنى التعجّب،  
  > وقول الابن «مبارك عليك البيت الجديد» دعاء، والاستفهام والدّعاء أسلوبان إنشائيّان من باب «المعاني».  
  > * تمكّن السّارد من خلال عيني البطل في نهاية النصّ من وصف بعض مقوّمات خان الخليلي  
  > وخصائصه:«كان الشارع طويلا......ونورها الوهّاج بسمرته النّاعسة»، وتدعى هذه التقنية وقْفا  
  > وصفيّا.  
- `شذرات` — **الصّادق قسّومة**, الرّواية مقوّماتها ونشأتها في الأدب العربيّ الحديث, ص 28 (تونس 2000) : la naissance du roman accompagne la conscience d'une identité liée à un milieu précis ; « وليس من باب الصّدفة أن تقترن أصول الرّواية ببداية مفهوم الدّولة » ; avec l'idée de الوطن, le roman fixe le lieu à côté du temps et se défait de « الإطلاق », sans perdre d'éventuelles portées humaines.
- Image p.118 : جامع الأزهر et, derrière, حيّ خان الخليلي.

### p.119 — ورقة منهجيّة « كيف أدرس : المكان في النصّ الرّوائيّ »

**مدخل** :

> يبدو المكان من أهمّ العناصر المساهمة في تحديد نوع النصّ السّرديّ( أسطورة، خرافة،  
> حكاية، رواية، أقصوصة...) وكذلك في بيان طبيعته ( واقعيّ، خياليّ، رمزيّ...) ولذلك  
> اعتنت الرّواية بالمكان عنايتها بالزّمان لا من حيث هو فضاء تدور فيه الأحداث فحسب بل من  
> حيث هو مكوّن رئيس من مكوّنات العالم الرّوائيّ.  

**كيفيّة دراسة المكان في الرّواية** :

| العنصر | المحتوى |
|---|---|
| مصادر المكان | الواقع، التاريخ، الفلسفة...وكثيرا ما يتّصل وصف المكان إمّا بتجربة السّارد الفعليّة أو بانطباعاته ورؤاه. |
| ملاءمة المكان للحدث | يُقصد بنوعيّة المكان مدى مطابقته للوسط الذي تدور فيه أحداث الرّواية. |
| عدد الأماكن | البحث عن مدى تنوّع الأماكن في الرّواية حسب مبادئ التماثل أو التقابل أو التكامل. |
| هندسة المكان | مكان مفتوح ≠ مكان مغلق · مكان مظلم ≠ مكان منير · مكان عتيق ≠ مكان حديث · مكان متّسع ≠ مكان ضيّق |
| رمزيّة المكان | ما توحي به خصائص المكان من أحوال الشخصيّات الاجتماعيّة أو النفسيّة، أو ما يُحاول السّارد الإيحاء به كاعتماد المقبرة رمزا مقيّدا دالاّ على الموت والفناء، وهو عين المصير الذي سيلقاه رشدي في نهاية المطاف. |

**وظائف المكان في الرّواية** :

> - التوثيق: تنزيل الأحداث في فضاء معلوم.  
> - الإيهام بواقعيّة الأحداث.  
> - التسجيل  
> - الإيحاء والرّمز.  
> - دفع الأحداث.  
> - الإسهام في رسم الشّخصيّات والكشف عن مواقفها وانفعالاتها من خلال الأماكن الّتي  
> تتحرّك فيها.  
> - التمهيد لما قد يلحق من أحداث.  
> - الترابط الطبقيّ بين الشخصيّات.  
> - بيان دور المكان في التوليف بين الشخصيّات المتقابلة (مقهى الزّهرة، الملجأ).  

### نصوص مختارة — النصّ 2 (p.120–124)

**النصّ 2 — « بدا كالطّفل الغرير »** · الفصل 4, ص ص 32–38 · **p.120–124** · personnages : أحمد عاكف, la jeune fille (pas encore nommée), **نونو** ; dans le passé : les parents, **اليهوديّة الحسناء**, la fiancée, la fille du commerçant.

- `تمهيد` (**عبد اللّه إبراهيم**, الأبويّة الذّكوريّة والسّرد التفسيريّ, فصول ع 65, ص 275) :
  > يبني محفوظ عالما سرديّا يتفاقم الانهيار فيه بسبب النّوازع الفرديّة للشّخصيّات الباحثة عن أدوار خارج  
  > منظومة القيم الأبويّة السّائدة، وتتخبّط الشخصيّات في اختياراتها كلّما نأت بنفسها عن هيمنة النّظام الأبويّ،  
  > ويغلُب أن تنتهيَ نهايات مأساويّة، فالتمثيل السّرديّ يقوم على تنميط قيميّ جاهز والشخصيّات تنفلت حينما  
  > تسعى لاختراق سلسلة من الأنظمة المُهيمنة كالأسرة والطّبقة والعادات السّائدة، فتقع ضحيّة أخطاء قيميّة، ولا  
  > يتردّد محفوظ في دفعها إلى مصائر تُعادل تلك الأخطاء، فتُصبحُ موضوعا لعقاب عامّ يتجسّد في فرد.  
- **Étapes du récit** — deux mouvements, présent puis passé :
  1. *La rencontre* : à sept heures, en sortant de l'appartement, il voit une fille en مريلة d'école, ses livres sous le bras. Leurs yeux se croisent ; il ne sait s'il doit passer devant ou s'effacer :
  > عيناهما لحظة خاطفة ثمّ أعاد رأسه وقد تولاّه ارتباك، والارتباك طبيعته إذا التقت عيناه بعيني أنثى!.  
  > ولم يدر هل الأليق أن يسبقها إلى الطّريق أو أن يتنحّى لها جانبا فزاد ارتباكه وتورّد وجهه الشّاحب  
  > وبدا فيلسوف إدارة المحفوظات بوزارة الأشغال كالطّفل الغرير يتعثّر حياء وخجلا!..وتوقّفت الفتاة  
  > كالدّاهشة وانتقلت إليها عدوى ارتباكه، فلم يجد بُدّا من أن يتنحّى جانبا وهو يهمس بصوت لا يكاد  
  > يُسمَعُ:«تفضّلي!». فمضت الفتاة إلى حال سبيلها وتبعها متثاقلا متسائلا أأصاب أم أخطأ؟..وبم  
  > حدّثت نفسها عن تردّده وارتباكه؟!..  
  2. *Le contrepoint* : la voix de نونو, « ملعون أبو الدّنيا » ; lui murmure « يا فتّاح يا عليم! ». Il n'a retenu d'elle que « عينان نجلاوان ». Elle a seize ans, lui quarante : il pourrait être son père.
  3. *Le diagnostic* : 
  > وسرعان ما خمدت نشوة التأثّر بالعينين، وفتُر حماس الحنين إلى الأبوّة، واجتاح صدرَهُ انفعالٌ  
  > عنيف قاتم شأنه إذا اقترب من أنثى أو اقتربت أنثى منه، ذلك أنّه يُحبُّ النّساء حبَّ كهل محروم  
  > ويخافهنّ خوف غرير خجول، ويمقتهنّ مقت عاجز يائس. فأيّة أنثى جميلة تترك في وجدانه انفعالا  
  > شديدا يضرب في أعماقه الحبّ والخوف والمقت. وقد كان لنشأته الأولى أكبر الأثر في تكييف طبيعته  
  > الشّاذة، فخضعت طفولته لصرامة أبيه وتدليل أمّه: صرامة ترى القهر عنوان الحنان، وتدليل محبّة مُغرَم  
  > لو تُرك الأمر له ما علّمه المشي خوفا عليه من العثار. فنشأ على الخوف والدّلال، يخاف أباه والناس  
  > والدّنيا، ويأوي من خوفه إلى ظلّ أمّه الحنون فتنهض بما كان ينبغي أن ينهض به وحده. فبلغ الأربعين  
  > ولم يزل طفلا، يخاف الدّنيا وييأس لأقلّ إخفاق، وينكص لدى أوّل صدمة، وما له من سلاح سوى  
  > سلاحه القديم: البكاء أو تعذيب النّفس، ولكن لم يُجْدِ هذا السّلاح، لأنّ الدّنيا ليست أمّه الحنون، فلن  
  > ترقَّ له إذا امتنع عن الطّعام ولن ترحمه إذا بكى، بل أعرضت عنه بغير مبالاة، وتركته يُمعن في العزلة  
  > ويجترّ العذاب، فهل يُصدّق الوالدان أنّ ذلك الكهل الأصلع الخائب قد ذهب ضحيّتهما؟!  
  4. *Premier amour* : lycéen « ناضرا متأنّقا », il plaît à une voisine juive « جسورا لعوبا » ; elle parle à sa place, raille son visage ; « فآمن بسخريتها، واستقبح وجهه أكثر ممّا ينبغي ». Elle le quitte pour un fiancé de sa communauté, « غير عابئة بالجرح الدّامي ». (L'évocation est celle du personnage et de son temps : ne pas en tirer de trait de groupe.)
  5. *Deuxième amour* : la fille d'une amie de sa mère, sage et de bon caractère. Après son baccalauréat, son père est mis à la retraite : il doit faire vivre les siens et élever son frère, dix ans d'attente ; les liens se rompent, « وكفر أحمد بالحُبّ وبالمرأة كما كفر بالدّنيا جميعا ».
  6. *Troisième échec* : رُشدي diplômé et employé à بنك مصر, il demande une fille de commerçant ; refus : « إنّ مُرتّبه صغير وعمره كبير ! ». Sa réaction (passage décisif) :
  > والدها ردّه ردّا جميلا. وعلم الكهل أنّ أمّها قالت عنه «إنّ مُرتّبه صغير وعمره كبير !». وترنّح من  
  > هول الضّربة التي هوت على كبريائه، وثار ثورة عنيفة، وكبُر عليه - وهو العبقريّ الذي حشدَ الكونُ  
  > ما به من سوء حظّ لمُكافحة عبقريّته- كبُر عليه أن ترفُضَهُ أنثى من بنات حوّاء، بل أن ترفضه خاصّة  
  > لأنّه حقير!.. أيُقال عنه حقير؟!. فمن العظيم إذن ؟!.. وكوّر قبضته متوعّدا الدّنيا بالويل والثّبور  
  > والشّرر يتطاير من عينيه. بالأمس هجرته حبيبته لأنّه صغير لا تُرجى منه فائدة، واليوم ترفضه فتاة لأنّه  
  > كبير لا تُرجَى منه فائدة، فمتى كان ذا فائدة؟!.. أذهب العمر هباء ؟! أضاع المجد وعزّت السّعادة  
  > وانتهى كلّ شيء؟!.. وصار دأبه بعد ذلك ذمّ النّساء ورميهنّ بكلّ نقيصة، فهنّ حيوانات ماكرة  
  7. *La misogynie comme parade* : il dénigre désormais toutes les femmes ; le narrateur explique : « لقد جعل منه عجزه عن النّجاح عدوّا للدّنيا، فجعل منه عجزه عن المرأة عدُوّا للمرأة !.. ولكنّ أعماقه اضطربت بالرّغبة والعاطفة المنهومة المحرومة. » Retour au présent : l'émotion du matin réveille « الحُبِّ والخوف والمقت ».
- **Structure à retenir** : trois histoires, un même schéma (أمل ثمّ خيبة) ; un triple sentiment (الحبّ، الخوف، المقت).
- `اعرف`, الشّرح :
  > 1 - نجلاوان : (ن،ج،ل) صفة مشبّهة في صيغة المُثنّى من نَجِلَ نَجَلاً وهو أنْجَلُ والجمعُ نُجْلٌ ونِجالُ.  
  > وعين نجلاءُ أي واسعةُ. والنّجَلُ: سعة شقّ العين مع حُسنٍ.  
  > 2 - زريًّا   : (ز،ر،ي) صفة مُشبّهة من زري يزرِي أي حقُر وهان.  
- `فكّك` :
  > نهض السّرد في هذا النصّ على حركتين. قامت أولاهما على تتبّع شخصيّة أحمد عاكف في حاضرها  
  > وتأسّست الثّانية على استحضار ماضيه. تتبّع الحركتين وحدّد في ضوئهما مقاطع النصّ .  
- `حلّل` :
  > 1 - يكتسي حدث ظهور الفتاة في طريق أحمد عاكف قيمة الحدث القادح في النصّ. تتبّع العلامات الدّالة  
  > على ذلك وبيّن صلتها بالخيارات الفنيّة التي اعتمدها نجيب محفوظ في تقديم الشّخصيّة الرّئيسة في روايته  
  > خان الخليلي.  
  > 2 - قارن شعار المعلّم نونو «ملعون أبو الدّنيا» بموقف أحمد عاكف منها. ماذا تستخلص من ذلك عن منزلة  
  > الشّخوص الثانويّة من عالم الشّخصيّة الرّئيسة في الرّواية؟  
  > 3 - تدرّجت علاقة أحمد عاكف بالمرأة في هذا النصّ من الرّغبة إلى الرّهبة فالنّقمة. استخرج من النصّ  
  > العلامات الدّالة على هذه المراحل. واستخلص منها بعضا من ملامح عالم الشّخصيّة النّفسيّ مبرزا صلته  
  > ببرنامج الرّواية السّردي.  
  > 4 - خضعت حكايات أحمد عاكف مع المرأة لبناء نمطيّ عماده ثنائيّة الأمل والخيبة. ما ملامح هذه البنية؟  
  > وما قيمتها في نحت شخصيّة مُركّبة تهفو إلى المرأة وتخشاها في الآن نفسه؟  
- `قوّم` : « قيل : «الطّفل أبُو الرّجل» إلى أيّ مدًى تنطبق هذه المقولة على شخصيّة أحمد عاكف في هذا النصّ ؟ »
- `توسّع` :
  > قارن اقتصاد النّادرة في رسم شخوصها بإسهاب نجيب محفوظ في هذا النصّ في تقديم شخصيّة أحمد  
  > عاكف. هل لك أن تستخلص من مقارنتك بعضا ممّا يميز مثال الرّواية الأجناسيّ من جنس النّادرة ؟  
- `إضاءات` — **الاستعارة التّصريحيّة المجرّدة · السّرد المجمل** :
  > * «وكوّر قبضته متوعّدا الدنيا بالويل والثّبور والشّرر يتطاير من عينيه» شبّه الغيظ باللهب الذي يرمي به  
  > التنّور، وقد صرّح السارد بالمشبّه به، ثمّ أورد ما يلائم المشبّه في قوله ''من عينيه'' فهذه استعارة تصريحيّة  
  > مجرّدة وهي وجه من وجوه البيان.  
  > * بعد أن بيّن السارد ما آلت إليه علاقة البطل بالفتاة اليهوديّة من فشل عمد إلى الطيّ والاختزال،  
  > فقال:«وانقضت بعد ذلك عشرون عاما من حياته وقلبه خواء من الحياة يكابد مرارة عيشة فقيرة حقيرة  
  > مترعة بالهموم مثقلة بالتبعات ضيّقة بالأمل»، وتدعى هذه التقنية سردا مجملا.  
  (La phrase « وانقضت بعد ذلك عشرون عاما… » ne figure pas dans l'extrait imprimé.)
- `شذرات` — **إبراهيم السّعافين**, جماليّات التلقّي, فصول م 16 ع 3, 1997, ص ص 100–101, qui cite **عبد المحسن طه بدر** : « أغلب البشر في عالم نجيب محفوظ مهزومون ومُدَمَّرون من البداية، يحملون بذور تدميرهم داخل نفوسهم » ; seule voie de salut, pour une minorité : « محاولة قهر الجانب المادّيّ الحيوانيّ الغريزيّ في الإنسان ». La vision évolue d'un roman à l'autre, mais ses éléments fixes « تظلّ تُوجّه الأحداث والشخصيّات ».
- Image p.124 : « الطّفولة البريئة », جوزهيا رينولدز.

### p.125 — ورقة منهجيّة « كيف أدرس : السّرد في النصّ الرّوائيّ »

**مدخل** :

> الخطاب الأدبيّ الرّوائيّ مادّة لغويّة يركّبها منشئ معيّن ويتقبّلها في القصص المكتوب قارئ معيّن  
> وهذه المادّة تختلف مكوّناتها وأدواتها وسماتها باختلاف غاياتها: فمنها ما ينقل الأعمال أساسا  
> (وهو السّرد أو حكاية الأعمال) ومنها ما ينقل الصّفات والأوضاع (وهو الوصف أو حكاية  
> السّمات والأحوال) ومنها ما ينقل الأقوال (وهو الحوار أو حكاية الأقوال). والسّرد عامّة نقل  
> للأعمال من عالم الأشياء والأحداث إلى عالم الأسماء والحديث.  

**كيفيّة دراسة السّرد في الرّواية** :

> إنّ النّظام الزمنيّ الذي ترد عليه الأحداث في الخبر هو غير النّظام الذي يجري عليه السّرد في  
> الخطاب لاستحالة التّطابق بينهما ولذلك يبدو السّارد متصرّفا في أخبار الوقائع لا في الوقائع ذاتها.  

| | المفهوم | التّعريف (نصّ المطبوع) |
|---|---|---|
| **الوقائع في الخبر** | الخَطِّيةُ | حدث 1 يتلوه حدث2 يتلوه حدث3 .... أحمد عاكف يبلغ الحيّ + أحمد عاكف يجلس في مقهى الزّهراء + أحمد عاكف عاكف [sic] يعود إلى الشقّة.... |
| | التّزامن | أحمد عاكف يرقب نوال من غرفة النّافذة في الوقت نفسه الذي كان فيه أخوه رُشدي يُتابعها من شرفة غرفته. |
| **الأحداث في الخطاب** | السرد المفرد | هو أن يورد السارد في الخطاب مرّات متعدّدة ما وقع في الخبر مرّة واحدة. |
| | السرد المكرّر | هو أن يورد السارد في الخطاب مرّة واحدة ما وقع في الخبر مرّة واحدة. |
| | السرد المؤلّف | هو أن ينقل السارد في الخطاب مرّة واحدة ما حدث في الخبر مرّات متعدّدة، وأكثر ما يكون هذا الضرب من السرد عند حكاية عادات الشخصيات وما ألفته من أعمال. |
| | السرد المفصّل | ويتمثّل في أن يسرد الرّاوي في حيّز طويل من النصّ حدثا كان شديد الاقتضاب في وقائع الخبر. |
| | السرد المجمل | ويكون بسرد أحداث استغرقت في الخبر زمنا طويلا في مقاطع محدودة من الخطاب. |
| | المشهد | يكون بالتناسب بين حيّز الخبر وحيّز الخطاب ، وغالبا ما يرد ذلك في الحوار. |
| | الحذف | ويتمثل في تعمّد السارد إهمال بعض الوقائع أو إضمارها للإرجاء وتكثيف التشويق. |

⚠️ **المفرد et المكرّر sont intervertis à l'impression** : dans l'usage de la narratologie, المفرد raconte une fois ce qui est arrivé une fois, المكرّر plusieurs fois ce qui est arrivé une fois. **Aucun item** sur ces deux définitions. « مقهى الزّهراء » : partout ailleurs « الزّهرة ».

**وظائف السّرد في الرّواية** :

> - التوثيق: بادعاء السارد نقل الوقائع نقلا أمينا.  
> - التسجيل والإيهام بواقعيّة الأحداث.  
> - الإيحاء والرّمز.  
> - الإسهام في رسم الشخصيّات والكشف عن مواقفها وانفعالاتها .  
> - إحكام الحبكة باعتبارها مدار ممارسة المنشئ انتقاء وتركيبا حتّى تترابط الأعمال والأطوار  
> وتستقطب اهتمام المتقبل، فتتيح بذلك تفاعلا بين مقاصد المنشئ وتطلّعات المتقبّل.  
> - التشويق وإثارة عواطف المتلقّي.  

### نصوص مختارة — النصّ 3 (p.126–129)

**النصّ 3 — « غَدًا تُؤلّفُ العِشْرةُ بين قُلُوبِنَا »** · الفصل 7, ص ص 60–63 · **p.126–129** · personnages : أحمد عاكف et **sa mère** ; évoqués : أحمد راشد المحامي, **الستّ توحيدة** (femme de كمال خليل), les voisines, le père, رُشدي.

- `تمهيد` (sans signature) :
  > تشكّل الأسرة الثّابت الأساسيّ والأوّل في بناء العمل الرّوائيّ عند نجيب محفوظ. إذ أنّ العائلة في مثلّثها  
  > التقليديّ (الأب- الأمّ - الأولاد) هي عماد الرّواية وقاعدتها. فالعلاقات الأسريّة تحدّد أوضاع الشخصيّات  
  > وتوجّه صراعاتها وتسطّر بنية العمل الرّوائيّ ككلّ.  
- **Étapes du récit** :
  1. *Le matin à la fenêtre* : le quartier « يتمطّى مستيقظا », boutiques, laitiers, crieurs de journaux ; des élèves en جبب noires et عمم blanches, pareils au « الفشار » dans la poêle, récitent سورة الإنسان, du premier verset au dernier. Au mot de « عَذَابًا أَلِيمًا », il pense à أحمد راشد.
  2. *Le café de l'après-midi* : la mère raconte la visite des voisines ; elle les défend, « لسن من السّفلة ولا من الغجر كما ظننت، وبعض الظنّ إثم ».
  3. *Les mensonges des femmes* : chacune s'est inventé un père savant, un parent riche, une maladie coûteuse. Le sien (passage décisif) :
  > - وكيف كان كذبك ؟  
  > فقالت وهي تحدجه بنظرة ضاحكة:  
  > - يسيرًا لا تثْريبَ(3) عليه يوم الحساب، فأبوك أُحيل على المعاش منذ زمن يسير، وكان مفتّشا  
  > بالأوقاف، وأمّا أبي - جدّك- فكان تاجرا وأنت يا نور عيني رئيس قلم بوزارة الأشغال، ولك من  
  > العمر اثنان وثلاثون عاما لا غير فتذكّر !.  
  > - يا خبر !..  
  > - لا فائدة من الاعتراض، وإيّاك وتكذيب الكذبئ!. وأنا أكبرك بثلاثة عشر عاما، فأنا في الخامسة  
  > والأربعين.  
  > - هل ولدتني وأنت طفلة ؟  
  > - الأنثى تلد في الثّانية عشرة من عمرها !.  
  > - هذه أخت وليست بأُمّ !.  
  > - صدقت فالولد الأكبر أخو والديه، أمّا أخوك فوكيل بنك مصر بأسيوط!  
  4. *Le titre et la défense du mensonge* :
  > - كيف تؤاتيكنّ الجرأة على تزييف حقائق لن تخفى طويلا عن أعين الجار، ولا بُدّ أن تنكشف  
  > حقيقتها يوما ما ؟  
  > فقالت ببساطة:  
  > - غدا تؤلّف العشرة بين قلوبنا ونعرف الحقيقة رُويدا رُويدا بلا سخرية و لا تعيير، ولو أنّني قُلت  
  > الحقيقة بغير زيادة، لما صدّقنني كما لا يُصدّقنني الآن، و لا تُنقصن من رأس المال بدلا من أن يَنتقصن  
  > من الفائدة!  
  > - يا لكُنّ من كاذبات لا يُشقُّ لهُنّ غبار!  
  > - وماذا عليك من هذا ؟!. طوبى لكذب غايته الرّفعة والفخر. إنّ كذب النّساء بلسم لجراح دامية،  
  > متّعك اللّه بعروس تعاطيك أجمل الكذب وأشهاه!  
  5. *Le renversement* : la mère demande si les hommes mentent ; « نكذب، ولكن في أمور أجلّ ! ». Puis la tirade finale :
  > - عسى أن يكون تافها عندنا ما هو جليل عندكم، ولكن هل تعدّ العمر والفخر بالجاه والسّؤدد أمورا  
  > تافهة ؟  
  > - كذب الرّجال جليل كالرّجولة نفسهائ!. فأين أنتنّ من كذب التجّار والسّاسة ورجال الدّين؟!.  
  > كذب الرّجال محور هذه الحياة الجليلة التي تُشاهدين آثارها في معترك الحكومة والبرلمان والمصانع  
  > والمعاهد، بل هو محور هذه الحرب الهائلة التي رمت بنا إلى هذا الحيّ الغريب.  
- **Parallèle construit par le texte** : كذب النّساء (l'âge, le rang ; « بلسم لجراح دامية ») / كذب الرّجال (الحكومة، البرلمان، الحرب).
- `اعرف` — *تخريج الآيات* : الإنسان 1 et الإنسان 31. *الأعلام* : الغجر, « قوم رحّل يعيشون في الكثير من البلدان ». *الشّرح* :
  > 1 -الفشار : اسم يُطلق على حبّات الذّرة بعد قليها في شيء من الزّيت.  
  > 2 -جسيمة :(ج،س،م) صفة مشبّهة. جسُمَ الشّيء يجسُمُ أي عظُمَ فهو جسيم . وامرأة جسيمة:امرأة بدينة.  
  > 3 -تثْريب : (ث،ر،ب) مصدر ثرّب يُثرّبُ تثريبا: أنّب ووبّخَ.  
- `فكّك` : « قسّم النصّ إلى مقاطع متّخذا معيارك في ذلك تغيّر أنماط الكتابة وتقدّم زمن الوقائع . »
- `حلّل` :
  > 1 - كيف قدّم لنا السّارد صورة خان الخليلي في بداية النصّ ؟ هل من قيمة إيحائيّة للموصوفات التي رُكّز  
  > عليها الخطاب في هذه الصّورة ؟  
  > 2 - ما سرّ الموقف الذي اتّخذه أحمد عاكف من المحامي أحمد راشد في بداية النصّ ؟  
  > 3 - كيف تبدو لك علاقة أحمد عاكف بأمّه في هذا النصّ ؟  
  > 4 - يعلن هذا النصّ نوعا من التوازي بين عالمي الرّجال والنّساء في خان الخليلي. بيّن ذلك باعتماد قرائن  
  > نصيّة دقيقة ووضّح غاية نجيب محفوظ من هذا التّوازي.  
- `قوّم` : « «طوبى لكذب غايته الرّفعة والفخر». ناقش هذا الموقف. »
- `توسّع` :
  > * عُد إلى بداية الرّواية واستخلص منها صورة كلّ من الأمّ والأب كما رسمها السّارد. ماذا تستنتج من  
  > تحليلك لمكوّنات الصّورتين ؟ وكيف تبدو علاقتهما بأحمد عاكف وعالمه ؟  
  > * لا يكاد يخلو موقف من مواقف الرّواية من الحديث عن الحرب أو الإشارة إليها لأنّها الباعث الأوّل  
  > للوقائع وعنصر من العناصر الموجّهة لمسار الرّواية.  
  > أ - استخرج من نصّ الرّواية ما يؤكّد هذا الحكم.  
  > ب - ابحث في كتب التّاريخ عن أطوار الصّراع بين المحور والحلفاء في شمال إفريقيا عامّة ومصر بصفة  
  > خاصّة.  
- `إضاءات` — **«بل» للإضراب** :
  > * «كذب الرّجال محور هذه الحياة الجليلة التي تُشاهدين آثارها في معترك الحكومة والبرلمان والمصانع  
  > والمعاهد، بل هو محور هذه الحرب الهائلة التي رمت بنا إلى هذا الحيّ الغريب.» ربط المتكلّم بين جملتين  
  > باستعمال «بل» وقد أفادت في هذا المقام الإضراب إذ عدل بها أحمد عاكف عن حكم أوّل رصد فيه  
  > موقع كذب الرّجال من الحياة اليوميّة إلى حكم ثان جعل هذا الكذب روح الحرب العالميّة الثّانية ليُحمّله  
  > مسؤوليّة انتقال عائلته إلى حيّ خان الخليلي.  
- `شذرات` — **د. عبد الملك مرتاض**, في نظريّة الرّواية, ص 85–86 (عالم المعرفة 240, 1998) : le roman traditionnel tient à des éléments (« كالشّخصيّة، والحبكة، والزّمان، والحيّز (المكان)، والحدث، واللّغة ») et à une logique de la cause : aucun événement sans « علّة ». Le personnage y est traité « على أساس أنّها كائن حيّ ذو وجود فيزيائيّ » : traits, taille, voix, vêtements, âge, passions (بالزاك, إميل زولا, نجيب محفوظ), en lien avec « هيمنة النّزعة التاريخيّة والاجتماعيّة ».
- Image p.130 : « رؤية الهلال », نصر الدّين دينيه.

### نصوص مختارة — النصّ 4 (p.131–135)

**النصّ 4 — « حَيَاتُكَ لَيْسَتْ بِذِي بَالٍ! »** · الفصل 11, ص ص 79–83 · **p.131–135** · personnages : أحمد عاكف, **أحمد راشد** المحامي ; au second plan كمال خليل, نونو, سليمان بك عتّة, سيّد عارف.

- `تمهيد` (**محمّد رجب الباردي**, شخص المثقّف في الرّواية العربيّة, ص 17, تونس 1993) :
  > أن نطلب من الرّواية أن تُحدّد لنا نظريّا مفهوم المثقّف قد يكون أمرا عسيرا، في حين أنّ كثيرا من الفلاسفة  
  > والمفكّرين عموما تناولوا شخص المثقّف تحليلا وتنظيرا. وألاّ تكون الرّواية فلسفة ولا علم اجتماع بحكم  
  > طبيعتها الأدبيّة الفنيّة فتلك حقيقة هي إلى البديهيّات أقرب.  
- **Étapes du récit** :
  1. *La veillée* : au café « الزّهرة », on parle du jeûne ; كمال خليل regrette les nuits de ramadan d'autrefois, quand les maisons des notables restaient ouvertes « حتّى مطلع الفجر ». Puis les autres jouent.
  2. *Le face-à-face* : « ووجد أحمد عاكف نفسه منفردًا بالمحامي الشابّ، فأدرك أنّ نوبة النّضال والتحدّي قد جاءت ». Des enfants passent en chantant et quêtent. أحمد راشد : « نحن شعب من الشحّاذين. »
  3. *Le silence d'أحمد عاكف*, stratégie : « والصّمت في مثل حاله مأمون العواقب. فهو يُغنيه عن الخوض في ما ليس له به علم ».
  4. *La question sociale* (passage décisif) :
  > - شعب من الشحّاذين وحفنة من أصحاب الملايين. فليس يُتاح للشّعب غير العمل الوضيع أو  
  > امتهان الشّحاذة، والعمل الوضيع لا يُغنِي عن الشّحاذة!  
  > - ليس يوجد شرّ من نظام يقضي على أناس بالانحدار إلى مستوى الحيوان الأعجم. ولست  
  > أدري كيف تطيب الحياة لقوم عقلاء وهم يعلمون أنّ غالبيّة قومهم جياع لا يدخل بطونهم ما يقيم  
  > أودهم، جهلاء لا ترتفع عقولهم عن أدمغة الدّواب، مرضى تستوطن الجراثيم أجسادهم الهزيلة. ألم  
  > يخطر لهم أن يُنادوا بمبدأ المساواة بين الفلاّحين والحيوانات مثلا ؟ فإنّ للحيوان على سادة الرّيف حقّا  
  > في الغذاء والمأوى والصحّة لا مراء فيه، ولم يُقَرَّ بمثله للفلاّح!  
  > ولم يعد يستطيع كبح شهوة المعارضة، وكبُر عليه أن يستمرّ الشابّ في محاضرته وأن يقنع هو  
  > بالإنصات كالتّلاميذ فقال:  
  > - إذا كان للفلاّح حقّ فلماذا لا يُطالِب به ؟  
  > فقال المحامي بحدّة:  
  > - الفلاّح مضغوط تحت المستوى الأدنى للإنسانيّة، فلا يُمكن أن يُطالب بشيء، ولكن خليق بكلّ  
  > إنسان أهل لشرف الإنسانيّة أن يمُدّ يده ليرفع عن كاهله المتهالك هذا الضّغط، وقديما حارب الرقَّ  
  > الأحرارُ لا العبيد!  
  > وتنازعت الكهل عواطف جاءت متناقضة. فجانب من نفسه ارتاح لما يقول الشابّ، فلو اعتدل  
  > ميزان العدالة في هذا الوطن ما عاقه عن إتمام تعليمه عائق، ولبلغ ما يشتهي من الشّرف في الحياة.  
  > واحتقر جانب آخر اهتمامه الحماسيّ بالمشكلات الاجتماعيّة ورأى أنّها دون ما ينبغي أن يُفكّر فيه  
  > «المثقّف» من أمور العقل كالمنطق والتصوّف والأدب! ثمّ ذكر عنف الشابّ في حديثه وثقته برأيه  
  > فثارت كبرياؤه، وغلبته على أمره، فقال بحدّة:  
  > - لو أنّ الفلاّح يستحقّ أكثر ممّا هو مُتاح له لناله، والحقّ لمن يقدر عليه، وما عدا ذلك فهراء في هراء!  
  5. *Le piège* : « أأنت من أتباع نيتشه يا أستاذ؟! » : il ignore qui est Nietzsche. Il change de sujet : « دع الفلاّح إلى نفسه أو إلى من يعنيه أمره. ألم تقرأ شيئا عن أرسطو؟ »
  6. *La réplique d'أحمد راشد*, l'image du navire :
  > - إنّ مثلنا مثل ربّان السّفينة تمخر عُباب مضيق ثائر تهبّ عليه ريح زعزع عاصفة، فيفور  
  > زخاره(3) ويصطخب ركامه، فتعلو السّفينة وتسفل وتميل ذات اليمين وذات الشّمال، مضطربة  
  > البنيان مُزلزَلَة الأركان، فهل يجوز للربّان - وتلك حال السّفينة - أن يوليَ آلة القيادة ظهره ليرميَ  
  > بطَرْفِهِ إلى الأفق متأمّلا ومُنشدا؟!. نحن الآن نجتاز مضيق الموت تكتنفنا الآلام من كلّ جانب. فلنأخذ  
  > من الآلام ذخيرة لتأمّلاتنا. حقّا إنّ للأبراج العاجيّة لذّاتها، ولكن ينبغي أن نقاوم أنانيّتنا إلى حين.  
  > - فأنت في سبيل أن تُنقذ البائسين من وهدة الحيوانيّة تُضَحِّي بإنسانيّة المثقّفين وتقتل أرواحهم!  
  > - قلت إلى حين.. ألم تر إلى فترة الحرب وكيف تحوّل العلماء - وهم أشرف الخلق - إلى نوع من  
  > المجرمين!  
  > - ومع ذلك فلك نصيبك من التأمّلات البعيدة كالفَلَك والذرّة!  
  7. *Fin* : pour l'avocat, la science sert « لتحرير النّفس من أصفاد الأوهام والترّهات » ; une dispute de joueurs coupe la conversation.
- **Deux modèles d'intellectuel** :

| | أحمد عاكف | أحمد راشد |
|---|---|---|
| Objets | « أمور العقل كالمنطق والتصوّف والأدب » ; أرسطو, إخوان الصّفا | الفقر, الفلاّح, الحرب, العلم |
| Le savoir sert à | la contemplation, « التأمّلات » ; le rang | « للمُكافح الحقّ » : agir, libérer |
| Le فلاّح | « والحقّ لمن يقدر عليه » (dit par orgueil) | « خليق بكلّ إنسان أهل لشرف الإنسانيّة أن يمُدّ يده » |
| Attitude | crainte, orgueil blessé, esquive | assurance, ton vif |

  La phrase finale d'أحمد راشد sur les religions est l'opinion **du personnage** ; n'en faire ni thèse du manuel, ni item.
- `اعرف` — *الأعلام* : **الزّهرة**, « مقهى صغير يجمع أفنديّة حيّ خان الخليلي المحترمين » ; **نيتشه** (1844–1900), philosophe allemand, « فلسفة القوّة », هكذا تكلّم زرادشت ; **أرسطو** (385–322 ق م), disciple de Platon, la logique ; « القانون والشّعر » [titres donnés par le manuel] ; **إخوان الصّفا**, « جمعيّة فلسفيّة باطنيّة ظهرت في القرن الرّابع الهجريّ », رسائل, accord entre philosophie et شريعة. *الشّرح* :
  > 1 - المؤثَّلة   : (ء،ث،ل) اسم مفعول من أثَلَ يأثِلُ أُثُولا: تأصّل. وكُلّ شيء قديم مؤصّل هو أثيل ومؤَثَّلٌ  
  > ومُتأثِّلٌ.  
  > 2 - الموجدة   : (و، ج، د) مصدر من وجِدَ يجُدُ ويجِدُ أي غضب.  
  > 3 - زخاره   : (ز،خ،ر) مصدر من زخَرَ يزِخَرُ زَخْرا وزُخارا. زخر الماءُ علا وارتفعت أمواجُهُ.  
  > 4 - مُصاولة : (ص،و،ل) مصدر من صاول. والمُصاولة: المواثبة. والصّؤول من الرّجال: الذي  
  > يضرب النّاس ويتطاول عليهم.  
- `فكّك` : « قسّم النصّ إلى مقاطع معتمدا في ذلك أشكال الحوار وموضوعاته معيارا. »
- `حلّل` (questions non numérotées à l'impression) :
  > يختزل كمال خليل في حديثه عن الماضي حركة الخوف من مواجهة الحاضر وقيمه الجديدة: وضّح ذلك  
  > وَصِلْهُ بصورة حيّ خان الخليلي كما رسمها السّارد في نصّ الرّواية الأوّل. ماذا تستخلص من هذه الصّلة  
  > عن طرائق نجيب محفوظ في تصميم شخوص رواياته ؟  
  > خضع الحوار بين أحمد عاكف وأحمد راشد لنسق تصاعدي كشف عمق الهوّة الفاصلة بين الشّخصيّتين  
  > وجدانا وموقعا وموقفا. تتبّع في النصّ مظاهر هذا النّسق التّصاعديّ بدراسة مخاطبات الشخصيّتين وبيّن  
  > نموذج المثقّف الذي يُحيل عليه كلّ واحد منهما.  
  > ما سرّ خوف أحمد عاكف من مواجهة أحمد راشد ؟  
  > صُمّمت حركة الوقائع في النصّ بطريقة تشي بموقع المثقّف من مجتمعه. وضّح ذلك في ضوء قرائن نصيّة  
  > دقيقة تستمدّها من خبر الحكاية وخطابها.  
- `قوّم` :
  > في النصّ موقفان من رسالة المثقّف وموقعه من المجتمع. أيّ الموقفين تتبنّى؟ وما حُججك في رفض الموقف  
  > الآخر؟  
- `توسّع` :
  > * «ألم تر إلى فترة الحرب وكيف تحوّل العلماء - وهم أشرف الخلق - إلى نوع من المجرمين!.» حرّر فقرة  
  > حجاجيّة تتوسّع فيها في تفسير موقف أحمد راشد داعما آراءك بحجج واقعيّة وأخرى تاريخيّة.  
  > * تعدّدت في الرّواية مواطن الحوار بين أحمد عاكف وأحمد راشد. عُد إلى الرّواية لتُحدّد هذه المواطن  
  > وتستخلص منها أهمّ موضوعات الحوار التي جمعت بين الرّجلين. هل تُجسّد هذه المواطن هموم المثقّف  
  > وهواجسه؟  
  > * استخرج من الرّواية صورة أحمد راشد وبيّن كيف استغلّها نجيب محفوظ نقيضا إيجابيّا حطّم به القيم التي  
  > كان يعتزّ بها أحمد عاكف.  
- `إضاءات` — **الاستفهام للإنكار واللّوم · الرّؤية من الدّاخل** :
  > * «دع الفلاّح إلى نفسه أو إلى من يعنيه أمره. ألم تقرأ شيئا عن أرسطو؟ ألم تلمّ بفلسفة إخوان الصفاء الدينية؟  
  > ألم تُثقّف شتّى المعارف الروحيّة؟» خرج الاستفهام في الأمثلة التالية عن دلالته الطلبيّة الأصلية وأفاد  
  > معنيين سياقيين هما الإنكار واللّوم.  
  > * في قوله : «ووجد أحمد عاكف نفسه منفردا بالمحامي الشابّ، فأدرك أنّ نوبة النضال والتّحدّي قد  
  > جاءت، ولحظه بطرف لم يعلن عمّا يضطرم في باطنه من الموجدة والمقت»، مارس السارد زاوية الرؤية  
  > من الدّاخل لأنّه أحاط بما في نفس البطل من مشاعر وما في ذهنه من أفكار.  
- `شذرات` — **روشين**, بحوث سوفيتيّة في الأدب العربيّ, ص 286 (موسكو 1978) : le roman approfondit « لوحة الحياة المأساويّة الفاجعة للفئات الاجتماعيّة الدّنيا في القاهرة » au début de la guerre ; « وفرة الألوان الحالكة » ; les contradictions internes s'aggravent de facteurs externes (الزّحف الفاشيّ, الغارات, الغلاء) ; large place à « مركَّب النّقص » d'أحمد عاكف.

### نصوص مختارة — النصّ 5 (p.136–139)

**النصّ 5 — « تراجَعَ لاَئذًا بالسَّلامَةِ »** · الفصل 13, ص ص 94–96 · **p.136–139** · personnages : أحمد عاكف seul avec lui-même ; **نوال** au balcon ; l'ombre d'أحمد راشد.

- `تمهيد` (**إدوارد الخرّاط**, كيف قرأت نجيب محفوظ, فصول م 16 ع 3, 1997, ص 327) :
  > ما يكاد [نجيب محفوظ] يفرغ من رسم شخصيّاته أو بيئته رسما يضع له الخطّ بعد الخطّ في دقّة هندسيّة  
  > - بل آليّة- بالغة، حتّى يسقط كلّ ما تكلّف من صبر ومن تمحيص، وإذا نحن أمام شخصيّة مُجرّدة من الحواشي  
  > الواقعيّة، وإذا نحن نتابع حوارها النّفسيّ أو مع الآخرين أو تطوّر مجرى الفكر عندها، فلا يكاد يعلق بالذّهن شيء  
  > من هذا الوصف التسجيليّ ...وإنّما نتعرّف إلى دخيلة الشّخصيّة من المقوّمات الرّئيسيّة لها، لا من عوارضها  
  > الخارجيّة، وإذا بالواقعيّة تهزم نفسها ويفوتها غرضها.  
- **Étapes du récit** (aucun fait extérieur ou presque : tout se joue dans la conscience) :
  1. *Nuit* : faut-il renoncer à la fenêtre ? « أليس الموت مع السّلامة خيرا من حياة القلق والعذاب؟ » Il oublie ses craintes ; entre fenêtre et balcon naît « ميعاد يتجدّد كلّ أصيل ».
  2. *Doute et jalousie* : se moque-t-elle de sa timidité ? regarde-t-elle aussi أحمد راشد ?
  3. *Vouloir agir* (passage décisif) :
  > الأمل وراجعه الرّجاء. ولكن لم يكن طبيعيّا أن يقنع بهذه النّظرة، وأدرك أنّه ينبغي أن يخطو خطوة  
  > جديدة، ولكن هل يستطيع؟ هل يستطيع أن يهجم على الحياة لحظة كما استطاع أن يهرب منها  
  > عشرين عاما كاملة؟ هلاّ أدام إليها النّظر حتّى تُطرق هي حياء ولو مرّة !.. هلاّ حيّاها بابتسامة؟ وتخيّل  
  > أنّه يُديم إليها نظره ثمّ تخيّل أنّه ابتسم لها فتورّد وجهه واضطرب اضطرابا عنيفا وغلبه الحياء والعجز  
  > على أمره ! ربّاهُ أتجفل الكهولة من الطّفولة؟ .. أتفرّ الأربعون من السّادسة عشرة ؟ لكم حسب فيما  
  > مضى أنّ الخجل داء يزول مع تقادم العهد ولكنّه تشبّث بطبعه حتّى أدركه داء جديد هو داء الكهولة،  
  > فلماذا يخلق اللّه قوما مثله لا يقدرون على الحياة ؟!.  
  4. *La lettre jamais écrite* :
  > والتمس في يأسه سبيلا جديدا فقال لنفسه إنّ الذين يخافون النّظر والابتسام يستطيعون بلا شكّ  
  > أن يكتبوا، فلماذا لا يُجرّب وسيلة الكتابة إليها ؟. وراقه هذا الخاطر وفكّر فيه تفكيرا جدّيّا، فالأمر لا  
  > يقتضيه إلاّ أن يكتب كلمات في ورقة ثمّ يطويها بعناية ويرمي بها إلى الشّرفة، هذا حسن. فكيف يبدأ  
  > خطابه ؟ أيقول مثلا حبيبتي نوال ؟.. هذا تصوير وقح. عزيزتي نوال ؟.. ما يزال ذكر الاسم وقاحة.  
  > عزيزتي فحسب، فهذا أليق بأدبه، ثمّ ماذا؟.. إنّ الرّسائل تبدأ عادة بالتحيّات، فليكتب لها تحيّةً  
  > وسلاما، ثمّ ماذا؟.. هل يُصارحها بحُبِّه؟.. كلاّ هذا ينبغي أن يَختم به، وإذا بدأ فليبدأ بالإعجاب  
  > والثّناء، ولكن كيف ينشئ عباراته؟.. وكيف يتخيّر ألفاظه؟.. أيّ الأساليب يُعجبُها؟ وأيّ الألفاظ  
  > يحسن وقعها من نفسها؟.. وهَبْهُ(2) فرغ من حلّ هذه المشكلات جميعا فماذا يسألها؟.. أن  
  > تُجيبه؟.. أن تُقابله؟.. بل هناك ما هو أهمّ من كلّ ذلك. ما الذي يدعوه إلى الظنّ بأنّها ستحسن  
  > استقبال رسالته؟.. من يُدريه أنّها لا تُمزّقها وتقذف بها في وجهه.. أو يغلبها السّخط فتفضح سرّه  
  > وتُشَهّر بكرامته؟.. وعَقَلَه التردّدُ بعد أن كاد يمسك بالقلم فتراجع لائذا بالسّلامة. على أنّ النّافذة لبثت  
  5. *Le balcon fermé* : un soir il manque le rendez-vous ; le lendemain le balcon est clos, et il voit l'ombre de نوال derrière les lattes : elle le punit donc, « شعر له بلذّة لا عهد له بها ».
  6. *Le geste manqué* : décidé à l'interroger du regard,
  > يسألها »لم اختفيت أمس؟«، فالآن جاء وقت التنفيذ !.. رفع رأسه الصّغير فالتقت العينان ! ونادى  
  > شجاعته ليرفع حاجبيه ويحرّك رأسه مستفهما مفكّرا، أجمع عزيمته كمن يتوثّب لإلقاء نفسه إلى  
  > حوض السّباحة لأوّل مرّة، ودفع نفسه للقفز، ولكنّه جمد لحظة أكثر ممّا ينبغي فانتهز عقله الفرصة  
  > ورمى في طريقه بخاطر من خواطر الشكّ والخوف فخاف أن يعثر به فاستطارت إرادته وانتثر عزمه  
  > وجفل متراجعا ! وفي تلك اللّيلة أنّب نفسه تأنيبا قاسيا، وطرق صلعته بشيء من الحدّة وصاح  
  > غاضبا:«أما من ذرّة رجولة!!»  
  7. *Commentaire du narrateur* :
  > وهكذا أحبّها. أحبّها لعينيها النجلاوين ونظرتها اللّطيفة السّاذجة وخفّة روحها. أحبّها لأنّ  
  > أحلامه - والأحلام هي الفنّ الوحيد الذي أتقنه في دنياه - أبت أن تُغيّبَها ساعة عنه، ولأنّه جائع -  
  > جائع في الأربعين- والجوع من بواعث الأحلام!..  
- `اعرف`, الشّرح :
  > 1 - رُوعٌ : (ر،و،ع) مصدر من رَوَعَ مُحّض للاسميّة. والرّوع موضع الرّوْعِ - أي الفزع- وهو القلبُ.  
  > 2 - هَبْ : فعل جامد يلزم صيغة الأمر ويحمل معنى الافتراض.فهبْ المسألةَ واقعةً أي افرض أنّها واقعة.  
- `فكّك` :
  > صيغ الخطاب السّرديّ في النصّ وَفقا لنفسيّة أحمد عاكف وهي تتردّد بين الإقدام والإحجام. تتبّع تجلّيات  
  > هذه الثّنائيّة وبيّن أثرها في نظام المقاطع في النصّ.  
- `حلّل` :
  > 1 - طغت على مُحاورة أحمد عاكف لذاته صيغ الاستفهام. اُرصد مواضع هذه الصّيغ ودرجات تواترها  
  > مبيّنا فضلها في الكشف عن عالم شخصيّة أحمد عاكف ومُحلّلا وقعها في نسيج الوقائع في هذا النصّ.  
  > 2 - كيف يبدو لك موقع السّارد من الوقائع والشّخوص ؟ هل يُعتبر موقعه هذا مؤشّرا دالاّ على واقعيّة  
  > الرّواية؟  
  > 3 - اِستخرج من النصّ شبكة العلاقات بين الشّخوص مبيّنا دور محور الرّغبة في تحديدها ومن ثمّ في دفع  
  > حركة السّرد في اتّجاه استبطان شخصيّة أحمد عاكف شخصيّة محوريّة في الرّواية.  
  > 4 - علّق السّارد في خاتمة النصّ على صلة أحمد عاكف بجارته نوال بالقول:«أحبّها لأنّ أحلامه -  
  > والأحلام هي الفنّ الوحيد الذي أتقنه في دنياه - أبت أن تُغيّبَها ساعة عنه، ولأنّه جائع - جائع في  
  > الأربعين- والجوع من بواعث الأحلام !..» بيّن مواقع الحلم من نظام الوقائع في هذا النصّ وحلّل ما  
  > اعتمده نجيب محفوظ من أساليب وحّدت بين عالمي الحلم والحقيقة.  
- `قوّم` :
  > وجد أحمد عاكف في الأحلام عزاء لخيباته المتتالية. ما موقفك من هذه الوسيلة التي سدّ بها البطل ما يُعانيه  
  > من نقص ؟ وهل يُمكن للحلم أن ينقلب من دافع خلاّق للفعل إلى معرقل ؟ علّل إجابتك بما تراه مناسبا من  
  > الحجج.  
- `توسّع` :
  > ترى طائفة من الّذين درسوا أدب نجيب محفوظ أنّ اختياره لأسماء الشخصيّات لا يخلو من دقّة مأتاها  
  > الحرص على التّناسب بين صورة الشخصيّة ودلالات اسمها. استخرج من الرّواية أسماء الشّخوص وحلّلها  
  > مبيّنا مدى وجاهة هذا الموقف.  
- `إضاءات` — **«لمّا» للتّزامن · البرنامج السّرديّ (الباعث، الكفاءة، الإنجاز، الجزاء)** :
  > * يفتتح النصّ بقول السارد «ولمّا خلا إلى نفسه في حجرته بعد منتصف الليل، تساءل ممتعضا» وقد قرن  
  > المتكلّم الحدث الرئيسيّ ( تساءل ممتعضا) بالحدث الثّانويّ (خلا إلى نفسه) بالظّرف «لمّا»، فدلّ بذلك على  
  > تزامن وقوع الحدثين في الماضي.  
  > * خضعت أحداث هذا النص النفسيّة لبرنامج سرديّ واضح المعالم:  
  > أ - الباعث : اهتمام البطل بالفتاة.  
  > ب - الكفاءة : تعمّد البطل الظهور والاختفاء أمام شرفة الفتاة.  
  > ج - الإنجاز : تلاقي العيون وتبادل النظرات.  
  > د - الجزاء : وقوع البطل في حبّ الفتاة.  
- `شذرات` — **عبد المحسن طه بدر**, الرّؤية والأداة, ص ص 352–353 (1978) : أحمد عاكف, « ذات متضخّمة مريضة », se croit un génie persécuté ; il a échoué en droit, en sciences, en chimie, en lettres, et accuse « سوء الحظّ وفساد النّفوس ». Objection du critique : ce malade reste capable d'« الحُبّ العُذريّ », dévoué aux siens, doux avec autrui ; ses actes ne montrent pas la maladie que l'auteur lui prête.
- Image p.139 : « نافذة », ناجي الثّابتي.

### نصوص مختارة — النصّ 6 (p.140–144)

**النصّ 6 — « نويْتُ الحُبَّ »** · الفصلان 16 و17, ص ص 107–115 · **p.140–144** · personnages : **رُشدي عاكف**, أحمد, les parents, **نوال** à sa fenêtre.

- `تمهيد` (**عبد السّلام صحراوي**, الأدب العربيّ ونظريّة الأجناس الأدبيّة, علامات في النّقد م 14 ج 54, ديسمبر 2004, ص 558) : le roman arabe est « جنس مُضادّ، جاء ليكسر التراتب الاجتماعيّ ومعه يكسر التّراتب الثّقافيّ » ; historiquement, il sépare « عصر الإحياء » et « عصر الحداثة الأدبيّة ».
- **Étapes du récit** :
  1. *La gare* : أحمد cherche son frère parmi les voyageurs ; accolade. Portrait comparé (passage décisif) :
  > وسارا جنبا إلى جنب نحو الخارج يعلوهما البِشْرُ. كانا ذوَيْ طول واحد ونحافة متشابهة،  
  > ولا يخطئ الناظر إليهما أنّهما شقيقان على ذبول الأكبر ونظارة الأصغر، فملامحهما متقاربة. إلاّ أنّها  
  > بلغت في وجه رُشدي مداها من الحُسْنِ، وحال بينها وبين ذلك في وجه الآخر إمّا انحراف أو تجهّم أو  
  > إعْيَاء. فلرشدي أيضا ذاك الوجه الطّويل النّحيل ولكن ليس له خدّا أحمد الذّابلان، وسمرته - وإن  
  > اعتراها شحوب - صافية يجري فيها ماء الشّباب، وعيناه مستطيلتان مُتباعدتان إلاّ أنّ حدقتيهما أوسع،  
  > ونظراتهما أنفذ، والتماعهما خاطف يدُلّ على حدّة المزاج وروح الفكاهة والجسارة. سارا متكاتفين.  
  2. *En voiture* : رُشدي plaisante sur le paysan effrayé par la place (« جئت متأخّرا فأهل البلد يرتحلون »). Il croit son frère savant ; أحمد y voit « رمزا حيّا لإيمان الجامعة المصريّة بعبقريّته العصاميّة ».
  3. *L'accueil* : la mère, parée, l'étreint ; repas, nouvelles d'أسيوط, des raids, des voisines.
  4. *Le dégoût du quartier* : seul, il trouve la chambre étroite, ses amis sont loin, au السّكاكيني ; il veut convaincre les siens de repartir ; à la fenêtre, « فضاق صدره وخال أنّه رُمي به إلى أعماق سجن ».
  5. *L'apparition* (passage décisif) :
  > فيما حوله، فانجذب البصر نحو نافذة تُقابل نافذته من علٍ - على جناح العمارة المُواجهة له- انفتحت  
  > على مصراعيها، وظهر فيها وجه فتاة، وجه حَسَنٌ تزِينُهُ عينان تقطران خفّة وسذاجة، فالتقت عيناهما  
  > في نظرة إنكار من ناحيتها ونظرة تفحّص - تفحّص الصّائد لصيد اعترضه- من ناحيته، ثمّ شقّ عليها  
  > تفحّصه الثّاقب فخفضت بصرها وتراجعت في استحياء. فابتسم ابتسامة رقيقة وانبسطت أسارير  
  > وجهه متأثّرا بملاحة مُحيّاها وتحيُّر نظرتها العذبة، ولم يُزايل مكانه ولا حوّل عينيه عن النّافذة منتظرا  
  > عودتها، لأنّه من الطبيعيّ - في نظره - أن تُحاول مُعاودة النّظر إلى جارها الجديد ذي النّظر العارم  
  > بغير تردُّدٍ ولا حياء. ولبث على حاله من النّظر والانتظار تحدوه رغبة وصبر وعناد، حتّى ظهر رأس  
  > الفتاة مرّة أخرى في حذر، فالتقت العينان خطفا، ثمّ تراجعت الفتاة فيما يُشبه الضّجَرَ، فضحك  
  > ضحكة خافتة وتحوّل عن النّافذة مبتسما راضيا، ثمّ جلس على كرسيّ مكتبه الصّغير مغمغما:«هذا  
  > أوّل شيء حسن نصادفه في حيّنا البائس!» وتفكّر قليلا وهو ينقر بإصبعه على مكتبه وقال لنفسه:  
  > «هي جارتنا بغير شكّ... وحجرتها جارة لحجرتي!» واستدعى صورتَها فأقرّ لها بالحُسن والخفّة،  
  6. *Le séducteur* : « وكان في الحبّ ذا ثقة بنفسه لا حدّ لها » ; ses maximes (ne pas s'arrêter à la fierté ni au refus) et son insistance auprès d'une jeune fille sont **celles d'un personnage que le récit montre du dehors** : ne pas les proposer comme modèle.
  7. *La résolution, puis l'annonce du malheur* (passage décisif) :
  > الصّبرَ مُحبَّها؟. وما من شكّ في أنّ خان الخليلي يغدو مُحتَمَلاً لطيفا بفضل هذه الأنثى وشبيهاتها. ثمّ  
  > وضع راحتيه حول قذاله(4) كمن ينوي الصّلاة وتمتم قائلا: «بسم اللّه الرحمن الرّحيم، نويت الحُبَّ  
  > واللّه المُستعان!»  
  > واعتزم الحُبّ حقّا، ولكنّه لم يدُرْ لهُ بخَلَدٍ أيّ طعنة وجّهها - باعتزامه- إلى سعادة شقيقه الأكبر  
  > الذي يُحبّه ويُجلّه.  
- **Deux frères, un même objet** :

| | أحمد | رُشدي |
|---|---|---|
| Visage | mêmes traits, « انحراف أو تجهّم أو إعْيَاء » | les mêmes, au plus haut « من الحُسْنِ » |
| Devant la fenêtre | regard qui se retire | « تفحّص الصّائد لصيد اعترضه » |
| Devant l'amour | recule | « صبر طويل وإرادة لا تلين » |

- `اعرف` — *الأعلام* : **محمّد عبد الوهّاب** (1907–1991), pionnier du renouveau de la musique arabe, révélé par sa rencontre avec أحمد شوقي. *الشّرح* :
  > 1 - وعثاء   : (و،ع،ث) صفة مشبّهة من وَعُثَ. ووعثاء السّفر مشقّتُهُ.  
  > 2 - البضّتين : (ب،ض،ض) صفة مشبّهة من بَضَّ يبِضُّ. وامرأة بضّة وباضّة وبضيضة وبضاضٌ: كثيرة  
  > اللّحم في نصاعة، وقيل هي الرّقيقة الجلد النّاعمة إذا كانت بيضاء أو سمراء.  
  > 3 - النَّصَب : (ن،ص،ب) مصدر من نصِبَ. ونَصِبَ الرّجُلُ نَصَبا: أعيا وتعِبَ.  
  > 4 - قذال   : (ق،ذ،ل) اسم يدُلّ على جماع مؤخّر الرأس من الإنسان والفرس فوق فأس القفا.  
  > والجمع أقْذِلَةٌ وَ قُذُلٌ.  
- `فكّك` :
  > توزّعت وقائع هذا النصّ وَفقا لتغيّر المكان والشّخوص. قسّم خبر الحكاية في هذا النصّ إلى مقاطع معتمدا  
  > هذا المعيار.  
- `حلّل` :
  > 1 - رسم السّارد صورة رُشدي عاكف من خلال مقارنتها بصورة أخيه أحمد عاكف. استخرج عناصر  
  > هذه المقارنة وبيّن دلالاتها على موقف السّارد من الشخصيّتين.  
  > 2 - اتّخذ رُشدي منذ البداية موقفا رافضا لخان الخليلي وعالمه الجديد فيه. استخرج من النصّ مؤشّرات  
  > الرّفض وادرس في ضوئها شخصيّة رُشدي.  
  > 3 - رسم السّارد لرُشدي في علاقته بنوال صورتين متقابلتين: صورة الصّائد المستهتر وصورة من يُقدّس  
  > الحُبّ ويُجلّه. استخرج من النصّ عناصر الصّورتين وحلّلهما مُبرزا معالم الطّرافة فيهما.  
- `قوّم` :
  > لجأ نجيب محفوظ إلى التقرير صيغة قدّم بها تاريخ رُشدي عاكف مع المرأة. عُد إلى نصّ «بدا كالطّفل الغرير»  
  > وقارن التقرير الذي قدّمه السّارد عن صلة أحمد عاكف بالمرأة بالتقرير المُعتمد في هذا النصّ. ألا تُعْتَبَرُ هذه  
  > الصّيغة مؤشّرا دالاّ على عدم بلوغ كتابة محفوظ الرّوائيّة في خان الخليلي حدّا من النّضج الفنيّ يتيح للخطاب  
  > التعامل مع مادّة الخبر بطرائق فنيّة أخرى؟ علّل رأيك بشواهد مُختارة من هذا النصّ ونصّ «بدا كالطّفل  
  > الغرير».  
- `توسّع` :
  > تعدّدت في هذا النصّ المؤشّرات الموحية بمآلٍ مأسويّ للوقائع. عُدْ إلى فاتحة الرّواية وحاول أن تستخرج نظيرا  
  > لهذه المؤشّرات الاستباقيّة.  
- `إضاءات` — **الحال · اللاّحقة السّرديّة · السّابقة السّرديّة** :
  > * «فهتف أحمد باسمه ولوّح له وهو يدنو من العربة»: تدلّ الوظائف الإعرابية على معان مختلفة، وقد دلّت  
  > وظيفة الحال في المثال المذكور على حالة غير منقضية مزامنة لفعل منقض.  
  > * [وقد حمله الهوى يوما على مغازلة فتاة شموس ذات صون وإباء ، فلمّا أن طال به المطال دون لين من  
  > جانبها أو ميل قال لها بهدوء «أنا رذل سمج بارد لحوح....فاختصري الطريق مادامت النهاية محتومة»]:  
  > عاد الراوي بالسرد إلى فترة مضت من حياة الشخصية وتدعى هذه التقنية لاحقة سرديّة وحَدُّها إيراد حدث  
  > سابق للمرحلة التي بلغها السرد في شكل ارتداد أو تذكّر أو ومضة ورائية.  
  > * «واعتزم الحبّ حقّا، ولكن لم يدر له بخلد أيّ طعنة وجّهها باعتزامه إلى سعادة شقيقه الأكبر الذي يحبّه  
  > ويجلّه»: تقدّم الراوي بالسرد إلى مرحلة لم تدركها الأحداث بعد في شكل استباق لما سيقع، ولا يعلم بهذا  
  > الأمر إلاّ الراوي والمرويّ له ، وتدعى هذه التقنية سابقة سرديّة.  
- `شذرات` — **عبد المحسن طه بدر**, الرّؤية والأداة, ص ص 334–335 : le lieu n'est plus neutre, il est « عُنصُرا فاعلا ومُوظَّفا » ; passer du السّكاكيني à خان الخليلي, c'est passer « من نظام مُعيّن من القيم والسّلوك إلى نظام آخر ». Le temps, lui, y est immobile. L'auteur regarde le quartier en romantique et a besoin d'« متفرّج غريب ». رُشدي n'y vit pas vraiment ; d'où un roman en « ثلاث حكايات شبه منفصلة », reliées par la seule présence d'أحمد عاكف.

### p.145–146 — ورقة منهجيّة « كيف أدرس : الشّخصيّة القصصيّة »

> *مدخل  
> من البديهيّ أنّ القصص لا يمكن أن يتحقّق إلاّ بوجود شخصيّات تفعل الأحداث أو تنفعل بها  
> ولذلك صنّف النقاد الشخصيّات على أشكال الوظائف النحويّة بل تحدّثوا عن نحو القصّ حين  
> أشاروا إلى أنّ الشخصيّات تكون فاعلة أو مفعولا بها أو مفعولا معها أو مفعولا لأجلها.  
> *التّمييز بين الشخص والشّخصيّة  
> - الشّخص : كلمة تطلق على المنتسب إلى عالم النّاس أي على إنسان حقيقيّ من لحم ودم يكون ذا  
> هويّة فعليّة ويعيش في واقع محدّد زمانا ومكانا فهو إذن من عالم الحياة لا من عالم الخيال شأن هتلر  
> ورومل في رواية خان الخليليّ.  
> - الشخصيّة : كائن من ورق يُنشَأ إنشاء وهو حيّ بالمعنى الفنيّ للكلمة أي أنّه قُدَّ من سمات  
> وعلامات وإشارات تبعث فيه الحياة في عالم الخطاب الأدبيّ فالشخصيّة إذن من عالم الأدب أو الفنّ  
> أو الخيال وهي لا تنتسب إلاّ إلى عالمها ذاك.  
> * أنواع الشخصيّات  
> - البطل : هو الشخصيّة الرّئيسيّة في كلّ نصّ سرديّ لأنّه محور الأحداث وموضوع الرّواية. وقد  
> تضطلع بدور البطولة مجموعة من الشخصيّات ذات سمات وملامح متماثلة أو متقابلة.  
> - المساعد : شخصيّة أو شخصيّات تقدّم المعونة للبطل لتحقيق مشروعه الحدثيّ. وقد يكون المساعد  
> عاملا من العوامل من غير الشخصيّات كالمكان أو الزّمان...  
> - المعرقل: شخصيّة أو شخصيّات تحول دون تحقيق البطل ما يصبو إليه.  
> - العون : هو الشخصيّة لا من حيث هي ذات أو نفس ذات باطن وسمات وإنّما من حيث هي  
> مجرّد مضطلع بعمل سرديّ تنحصر صلته بالأعمال.  
> * كيفيّة دراسة الشخصيّة  
> - تحديد مرجعيّة الشخصيّات : شخصيّات ذات مرجعيّة ثقافيّة فكريّة شأن أحمد راشد في خان  
> الخليليّ، شخصيّات ذات مرجعيّة تاريخيّة شأن هتلر ورومل وماركس..، شخصيّات ذات مرجعيّة  
> اجتماعيّة نفسيّة شأن أحمد عاكف والمعلّم نونو ...  
> - ضبط مقوّمات الشخصيّات حسب السّمات والمحاور:  

| السّمات / الشخصيّات | الاسم | الجنس | السنّ | الماديّة | المعنويّة | حالة 1 | حالة 2 |
|---|---|---|---|---|---|---|---|
| *(en-têtes)* | مقوّمات الهويّة الأساسيّة | مقوّمات الهويّة الأساسيّة | مقوّمات الهويّة الأساسيّة | الخصائص | الخصائص | الأحوال | الأحوال |
| الشخصيّة 1 | | | | | | | |
| الشخصيّة 2 | | | | | | | |
| الشخصيّة 2 [sic] | | | | | | | |

(Tableau imprimé vide, à remplir par l'élève.)

> - العلاقات بين الشخصيّات : تقوم بين الشخصيّات مجموعة من العلاقات المختلفة  
> تتطوّر بتطوّر البرامج السرديّة ونموّ الحكاية داخل الرّواية. ويمكن ردّ أهمّ العلاقات إلى  
> الجذور التالية:  
> أ- التواصل : ويقوم على مبدأ المشاركة بين الشخصيّات وقد تكون هذه المشاركة  
> ماديّة أو اجتماعيّة أو نفسيّة.  
> ب- الصّراع : ويقوم على مبدأ التنافر بين الشخصيّات لدوافع مختلفة شأن علاقة  
> أحمد عاكف بأحمد راشد.  
> ج- الرّغبة : وهي عماد العلاقات بين الشخصيّات في القصص العاطفيّ وفي  
> الرّوايات النفسيّة، ومثل ذلك علاقة كلّ من أحمد عاكف وأخيه  
> رُشدي بنوال.  
> - تنميط الشخصيّات: يمكن التمييز اعتمادا على مدى ثراء الشخصيّات وأنواع  
> مسارها في الرّواية بين الأنواع التالية:  
> • شخصيّة كثيفة: وتمثّل عالما معقّدا تنمو في ثناياه قصّة معيّنة فهي شخصيّة شديدة  
> الثّراء لعمقها النفسيّ.  
> • شخصيّة سطحيّة: تبدو محافظة على بعد واحد نفسيّ أو اجتماعيّ داخل الإطار  
> الرّوائيّ ويمكن للقارئ أن يتوقّع ردود أفعالها.  
> • شخصيّة ساكنة: وهي التي لا تتغيّر سماتها وإنّما تقدّم من قبل السّارد دفعة  
> واحدة ولا تنفعل بالأحداث.  
> • شخصيّة نامية : وهي التي تنمو وتتطوّر في أحوالها أو أقوالها أو أفعالها حسب  
> تطوّر الأحداث.  
> - وظائف الشخصيّات:  
> • وظيفة حدثيّة: وحدّها اضطلاع الشخصيّة بالأعمال أو تقبّلها.  
> • وظيفة نفسيّة: الكشف عن الانفعالات الذاتيّة والهواجس النفسيّة.  
> • وظيفة تعبيريّة: بيان بعض المواقف الفكريّة والآراء والاعتقادات والتوجّهات  
> الإيديولوجيّة السّائدة في المجتمع.  
> • وظيفة اجتماعيّة : مشاكلة الواقع وتنميط النماذج الاجتماعيّة الفعليّة.  

### نصوص مختارة — النصّ 7 (p.147–150)

**النصّ 7 — « نَوَالُ »** · الفصل 21, ص ص 129–132 · **p.147–150** · personnages : **نوال** (focalisation) ; أحمد راشد, أحمد عاكف, رُشدي, vus par elle.

- `تمهيد` (**د. عبد الملك مرتاض**, في نظريّة الرّواية, ص 104) :
  > لا أحد من المكوّنات السّرديّة الأخرى يقدر على ما تقدر عليه الشخصيّة. فاللّغة وحدها تستحيل إلى  
  > سمات خرساء فجّة لا تكاد تحمل شيئا من الحياة والجمال. والحدث وحده، وفي غياب وجود الشخصيّة،  
  > يستحيل أن يوجَدَ بمعْزلٍ عنها، لأنّ هذه الشخصيّة هي التي توجده وتنهض به نهوضا عجيبا.  
- **Étapes du récit** :
  1. *Portrait* : seize ans passés ; « السّذاجة والخفّة », ni sottise ni légèreté de mœurs ; brune, d'une mère qui préfère le teint clair. Au lycée, mais (passage décisif) :
  > ولذلك أخذت تُعالج نحافة ابنتها بعقاقير السمن لاعتقادها أنّ السّمن يُكسب البشرة إشراقا. وقد  
  > تقدّمت الفتاة في دراستها الثّانويّة تقدّما يُبشّر بالنّجاح، ولكنّها انضمّت في الواقع إلى قافلة العلم  
  > وليس العلم ما تنشد ولا المدرسة بالمأوى الذي يهفو إليه فؤادها، فأحلامها لا تُفارق البيت، ولن تزال  
  > تعدّ أمّها أستاذتها الأولى تتلقّى عنها فنون الحياة المنزليّة من طهي وحياكة وتطريز، وما رأت في العلم  
  > يوما إلاّ زينة تحلّي بها أنوثتها وحلية تُغلي من مهرها. فتركّزت حياتها في هدف واحد: القلب أو البيت  
  > أو الزّواج. أليست أوّل دُعاء دُعيت به«العروس»!.. وإنّه لأجمل دُعاء، وإنّها لتتلهّف على أن تكونه،  
  > وترقب حظّها في صبر ورجاء. ولذلك قدّست الزّواج قبل أهليّتها له بدهر طويل، وأحبّت «الرّجل»  
  > وهو أمل مجهول وعاطفة غامضة. فكانت ثمرة ناضجةً دانيةَ القطوف تَرْصُدُ من يجنيها. وكان  
  2. *Premier homme* : أحمد راشد, son professeur ; « فلم يتمثّل لعينيها «أستاذا» بقدر ما تمثّل لها رجلا! ». Il est sévère, caché derrière ses lunettes noires : elle s'en détourne.
  3. *Deuxième homme* : أحمد عاكف, célibataire, sans doute fonctionnaire respectable. Pourquoi n'avance-t-il pas ?
  > خطبتها؟!. وكانت نوال حييّة وفي حاجة إلى من يطاردها، فأوقعها حظّها على كهل في أشدّ الحاجة  
  > إلى من تطارده!. إلاّ أنّ شجاعتها لم تخنها - خاصّة بعد أن يئست من شجاعته- فبدأته بالتحيّة من  
  > شرفتها وتلقّت ردّه الجميل، وحدّثها قلبها بأنّ الأمل المرموق قد بات قريب المنال..  
  4. *Troisième homme* : رُشدي. Un regard qui la fait fuir ; elle compare :
  > وهل يُقيم في هذه الحجرة فيراها صباح مساء أم يختفي فجأة كما ظهر فجأة؟.. وقال لها قلبها إنّ مثل  
  > هذا الشابّ خير من ذلك الكهل بغير جدال، ولكنّ الكهل لم يعُد غريبا، فبينها وبينه تحيّة متبادلة، وهو  
  > المفضَّلُ إذا طلب يدها، وما ينبغي أن تنسى أنّ بينهما عهدا صامتا لا يلبث أن يصير - إن شاء اللّه-  
  > زمرا وطبلا وثريّات لألاءة ورملا فاقعا يسرّ النّاظرين. وفي صباح العيد ارتدت ملابسها الجديدة،  
  5. *Le jour de l'Aïd* : le جلباب et la طاقيّة d'أحمد lui rappellent son père ; رُشدي, lui, la suit dans la rue, au tram, au cinéma ; elle rentre « ثملة بسرور لا عهد لقلبها بمثله », non sans remords.
  6. *La terrasse* (clôture, passage décisif) :
  > بعد أن تعذّر عليها مُشاركة البنات لعبهنّ في الطّرقات. ودارت مع السّور على مهل متصفّحة المناظر  
  > مُقلّبة وجهها في الآفاق، وشعرت فجأة بداع يدعوها إلى النّظر نحو مدخل السّطح، فما راعها إلاّ أن  
  > تراه هناك يملأ طوله فراغ الباب وينظر نحوها في هدوء وفي عينيه الجميلتين شبه ابتسام!. واضطرب  
  > قلبها لمرآه اضطرابة عنيفة زلزلت صدرها الصّغير، وشعرت بخوف وقلق، ثمّ استعادت رباطة جأشها  
  > موقنة بأنّ الموقف أحرج من أن تلقاه بالحياء فحسب، وتعلّقت عيناها وهما تنظران إليه بالإنكار  
  > والذّهول.  
- `اعرف` — *الأعلام* : **أمّ كلثوم** (1904–1975), « واحدة من أعظم المطربات في الموسيقى العربيّة الحديثة ». *الشّرح* : 1 الرّعونة, مصدر من رَعُنَ ; الأرعن : « الأهو ف منطقه المُسْترْخِي » [sic, pour « الأهوج في منطقه »] · 2 عُويناته : النظّارات.
- `فكّك` : « قسّم النصّ إلى مقاطع معتمدا علاقة نوال ببقيّة شخوص الحكاية معيارا. »
- `حلّل` :
  > 1 - تجسّد نوال امتدادا نمطيّا لصورة المرأة في حيّ خان الخليلي. استخرج من النصّ القرائن الدّالة على ذلك  
  > وحلّلها.  
  > 2 - يعرض السّارد في قسم كبير من النصّ صلة نوال بكلّ من أحمد راشد وأحمد عاكف. ما هي خصائص  
  > هذا العرض فنيّا ؟ وهل كشفت الفروق القائمة بين شخصيّتي أحمد عاكف وأحمد راشد ؟  
  > 3 - يتجاوز حضور النّافذة والشّرفة في هذا النصّ والرّواية عامّة حدود الدّلالة المجرّدة على المكان ليكتسب  
  > أبعادا فنيّة ونفسيّة واجتماعيّة ورمزيّة. وضّح ذلك في ضوء مساهمتهما في إيقاع الأحداث في الرّواية.  
  > 4 - تمثّل خاتمة النصّ لحظة جديدة حاسمة في مسار حبكة الرّواية. استخرج من النصّ القرائن السرديّة الدّالة  
  > على ذلك وارصد في ضوئها ما طرأ على الوقائع والأطر والشّخوص من ملامح التغيّر.  
- `قوّم` :
  > قدّم السّارد شخصيّة نوال بهذا القول: «وما رأت في العلم يوما إلاّ زينة تحلّي بها أنوثتها وحلية تُغلي من  
  > مهرها». أيُعتبر هذا الموقف التزاما بحدود الواقعيّة المحليّة وما تقتضيه من مُشاكلة للواقع، أم هو تجسيد لمواقف  
  > نجيب محفوظ من المرأة؟ علّل إجابتك.  
- `توسّع` :
  > * استخرج من الرّواية شخوصها النّسائيّة وحلّلها لترصد موقعها من عالم نجيب محفوظ الرّوائيّ في خان  
  > الخليلي.ثمّ وثّق نتائج تحليلك في مقال حجاجيّ ذي طابع استدلاليّ.  
  > * حاول أن ترسُم لوحة تجسّد فيها صورة نوال وهي تتطلّع من النّافذة إلى جارها الجديد رُشدي عاكف  
  > واعرض عملك على زملائك في القسم.  
- `إضاءات` — **المخبرات** :
  > ساق الراوي في بداية النص معلومات ضافية عن شخصية نوال ، كذكره سنّها وشمائلها ومستواها الدراسي  
  > وطموحاتها، وتسمّى هذه العناصر التعريفية المباشرة المخبرات وحدّها تقديم معنى جاهز يتّصل بالشخصيّة  
  > أو بالفضاء للمسرود له مباشرة دون إدماجه في بنية المشروع الرّوائي الحدثيّة.  
- `شذرات` — **محمّد عبد المطّلب**, نجيب محفوظ أسطورة مصر في القرن العشرين, علامات في النّقد م 13 ج 51, مارس 2004, ص 137 : l'œuvre tire sa force « من عظمة المادّة الرّوائيّة » et de son pouvoir de dire « المسكوت عنه » ; masques transparents, symboles parlants ; « كتابا مفتوحا للواقع المصريّ », qui embrasse « قضايا الإنسان على وجه الإطلاق ».

### نصوص مختارة — النصّ 8 (p.151–154)

**النصّ 8 — « غَلقًا إلى الأبَدِ.. »** · الفصل 21, ص ص 138–141 · **p.151–154** · personnage : أحمد عاكف seul ; il vient de surprendre نوال, qui lui avait laissé croire qu'elle allait dormir et qui recule, effrayée, en le voyant ; il comprend que **l'autre** fenêtre donnant sur le balcon est celle de رُشدي.

- `تمهيد` (**حسن بحراوي**, بنية الشّكل الرّوائي, ص 300, 1990) :
  > تملك الرّواية قُدرة خاصّة على جعل شخصيّاتها مقبولة كأنّهم أشخاص واقعيّون يخوضون تجربة  
  > مَعيشة أو يُمكن أن تُعاش وذلك إلى درجة أنّنا نشعر إزاءهم بالتصديق ولا نتردّد في الاعتراف بمهارة الرّوائيّ في  
  > خلق شخصيّات حقيقيّة إلى أقصى درجة ممكنة. ولا غرابة في هذا فالكاتب يستطيع، من خلال عرضه لواقع  
  > التّجربة الإنسانيّة لدى الشخصيّة، أن يقف على طبيعة الكائن البشريّ وكيفيّة إدراكه لغاياته والدّوافع التي  
  > تُحرِّكُهُ فيُظهرها خُلاصةً مُصفّاة مُركَّزَةً للطّبيعة الإنسانيّة برُمّتها.  
- **Étapes du monologue** :
  1. *La découverte* : il ferme porte et fenêtre ; « غاب عنّي أنّ هناك نافذة أخرى تُطلّ مثل نافذتي على هذه الشّرفة ». En dix jours, « تغيّر كلّ شيء ».
  2. *Le procès de نوال* : questions en série : jouait-elle avec les deux ? est-ce pudeur ou ruse ?
  3. *Le frère innocent* : « أمّا الشابّ فلا يدري من الأمر شيئا، إنّه بريء من دمه ».
  4. *L'orgueil* (passage décisif) :
  > إلى مجلسه من الفراش، وراح يتساءل: «أيرضى أن يستبقا - هو وأخوه- في مضمار مُنافسة واحد؟.»  
  > وثار كبرياؤه وشمخ بأنفه، مُحالٌ أن يتنازل لمنافسة إنسان، فالمنافسة الحقّة لا تثور إلاّ بين أكْفَاء!.  
  > ومُحالٌ كذلك أن يُطلع شقيقه على سرّه فكبرياؤه تأبى عليه أن يستجديَ السّعادة أو يستوهبَ  
  > الحبَّ. وخليق بمن كان مثله أن يترفّع عن هذه الصّغائر - الحبّ والفتاة والظّافر بهما - فهو أكبر من  
  > هذا جميعه، ولكن ما بال الألم لا يرحم كبيرا ؟!، لماذا لا يعرف هذا الألمُ القتّال قدْرَهُ فيتوارى؟!، كيف  
  > تلسع الغيرة قلبه بمثل شوكة العقرب؟، وإلام يئنّ ويتوجّعُ؟، الحقيقة أنّه مدّ يدَهُ ليجْلُوَ عروسه فتكشّف  
  5. *La colère sans haine* : c'est pour رُشدي qu'il a sacrifié son avenir ; pourtant « لم يكره أخاه لحظة واحدة ». La fureur tombe, laissant « حُزنا عميقا لا يتزحزح ويأسا خانقا لا يريم ».
  6. *Le procès de soi et du destin* (passage décisif) :
  > بهوان وخجل. وأنشأ يقول بصوت خافت حزين كأنّه يُحدّث نفسه:«برح الخفاء ولا مفرّ من الحقيقة،  
  > أنت رجل سيّء الحظّ، بل هذا قول دون الواقع بكثير، فالحقّ أنّ دهرك نصبك هدفا لسهام الخَيْبَة  
  > والإخفاق ووكّل بك قوّة شيطانيّة فظيعة تلقف في سبيلك كلّ فرصة سانحة أو مُصادفة سعيدة إذا أنت  
  > تحسب أنّه لم يعد بينك وبين الرّجاء إلاّ كلمة تُقال أو راحة تُبسَطُ، وما تكاد تمدّ حِجْرَك لتلقى ثمرة  
  > دانية حتّى ينقضّ عليها طائر الشّؤم الكاسر، فيلتقطها بمنقاره ويطير بها، وتوشك أن تصعد قمّة هرم  
  > من المحاولات فيندكّ عاليه على سافله ويُلقي بك إلى غَوْرٍ سحيق. آفاقك تلتمع ببروق الآمال الكاذبة  
  > وموضعك من الأرض مظلم عابس، هل يوجد في الدّنيا إنسان مبتلَى بمثل عناد حظّك العاثر!! النّاس  
  > يحثّون الخُطى باسِمِي الثُّغور ما بين مُمتَّع بصحّته، وهانئ بأسرته، وراض بمكانته، وسعيد بماله، فأين  
  > أنت من هؤلاء جميعا؟!. لا صحّة ولا أسرة ولا مكانة ولا مال!، في البدء قصم ظهرَك عثارُ أبيك،  
  > وبدّد آمالك حدَبُك(3) على شقيقك ثمّ أعقمت مواهبَك العقليّةَ بيئتُك الجاهلة. ماذا يتبقّى لك من  
  > أحلام دنياك؟، ذهب الشّباب فلم يُنجب حتّى ذكرى جميلة تتفيّأ ظلّها في هجيرة العمر، وها هي  
  7. *Le refus du savoir et de la vie* : à quoi bon la raison, la connaissance ? « الحياة مأساة والدّنيا مسرح مُمِلٌّ » ; « ونتوهّم أنّ الرّواية مأساة والحقيقة أنّها مهزلة كُبرى ! ». Paroles de détresse d'un personnage, dites dans la crise : pas d'item qui les fasse approuver.
  8. *Le geste final* :
  > ونتوهّم أنّ الرّواية مأساة والحقيقة أنّها مهزلة كُبرى !» وصمت قليلا متفكّرا مُتجهّم الوجه، منقبض  
  > الصّدر، ثمّ نهض قائما في وثبة عنيفة وقال بشيء من الحدّة: «إلى الكهف المُظلم، كهف الوحدة  
  > والوحشة، إلى القبر البارد، قبر اليأس والقنوط، لقد ركلتني الدّنيا وهي الدنيَّة ولأركلنّها وأنا المتعالي،  
  > إنّ الخصيّ أزهد حيوان في المرأة فإذا استأصلت من نفسي كواذب الآمال سُدْتُ باليأس الدّنيا جميعا،  
  > فإلى كهف الوحشة نتزوّد من ظلمته غشاوة تحجب عن أعيننا خدع الحياة !!».  
  > والتفت بعنف نحو النّافذة - نافذة نوال- التي أغلقها منذ حين وقال بغضب:  
  > - غلقا إلى الأبد.. غلقًا إلى الأبد !  
- **Mouvement** : الذّهول ← الاتّهام ← الكبرياء ← الغضب ← الخمود والحزن ← محاكمة الذّات ← العزلة.
- `اعرف`, الشّرح :
  > 1 - تعْرِك : (ع،ر،ك) فعل مضارع من عَرَكَ يعْرِكُ. أي بطش به في الحرب. والعَرِكُ: الشّديد العلاج  
  > والبطش في الحرب.  
  > 2 - يريم : (ر،ي،م) فعل مضارع من رام يريم رَيْمًا. برِحَ المكان وغادَرَهُ.  
  > 3 - حَدَبُك : مصدر من حَدِبَ يَحْدَبُ حَدَبًا فهو حَدِبٌ. وتحدَّبَ: تعطّف وحنا عليه. يُقال هو كالوالد  
  > الحدِبِ.  
- `فكّك` :
  > تمازج السّرد والحوار الباطنيّ في هذا النصّ تمازُجا جعل تقدّم الوقائع فيه محكوما بمواقف أحمد عاكف وقد  
  > خاب أمله في علاقته بنوال. اعتمد هذه الظّاهرة معيارا تقسّم على أساسه النصّ إلى مقاطع.  
- `حلّل` :
  > 1 - ما قيمة حادثتي غلق باب الحجرة والنّافذة فنيّا ودلاليّا ؟ هل تجد في ذلك علامة دالّة على موقف حاكم  
  > شخصيّة أحمد عاكف فقضى عليها بسجن رمزيّ جسّدته غُرفتُه في هذا المقام ؟  
  > 2 - تواترت في مخاطبات أحمد عاكف لنفسه صيغ الاستفهام. حدّد أنواعها وموضوعاتها مستخلصا من  
  > ذلك معالم التحوّل في شخصيّة أحمد عاكف قياسا إلى فاتحة الرّواية.  
  > 3 - تتجاذب شخصيّة أحمد عاكف مشاعر متضاربة وعواطف شتّى عمّقت التركيبة الدّراميّة لهذه  
  > الشّخصيّة. وضّح ذلك.  
- `قوّم` (la citation est imprimée après « الآتية: : » [sic]) :
  > انتهى أحمد عاكف في محاكمته لذاته إلى النتيجة الآتية: :«إلى الكهف المُظلم، كهف الوحدة والوحشة، إلى  
  > القبر البارد، قبر اليأس والقنوط، لقد ركلتني الدّنيا وهي الدنيَّة ولأركلنّها وأنا المتعالي، إنّ الخصيّ أزهد  
  > حيوان في المرأة فإذا استأصلت من نفسي كواذب الآمال سُدْتُ باليأس الدّنيا جميعا، فإلى كهف الوحشة  
  > نتزوّد من ظلمته غشاوة تحجب عن أعيننا خدع الحياة !!». ما رأيك في هذه النّتيجة ؟ هل تُشاطر أحمد  
  > عاكف في ما انتهى إليه؟ وما حُججك في ذلك ؟  
- `توسّع` :
  > تصاعد غضب أحمد عاكف وتمرّده في محاورته لذاته فانطلق ممّا هو وجدانيّ ذاتيّ لينتهي إلى موقف رافض  
  > للحياة. هل لك أن تُقارن هذا الموقف من الدّنيا بما ذهب إليه كلّ من أبي نواس وأبي العتاهية في ما درست  
  > من شعر التّجديد في القرن الثّاني الهجريّ.  
- `إضاءات` — **المجاز العقليّ (علاقته السببيّة) · وظائف الحوار الباطنيّ** :
  > * «ثار كبرياؤه» أسند المتكلّم فعل الثورة إلى غير فاعله الحقيقي، إذ الذي يثور إنّما هو المرء لا الكبرياء، ولكنّ  
  > المتكلّم أسند هذا الفعل إلى سبب الفعل وعلّته، فهذا مجاز عقلي علاقته السببيّة، وهو وجه من وجوه  
  > «البيان».  
  > * عمد الراوي بعدما وصف الأحوال النفسيّة المتدهورة للبطل إلى تتبّع ما جاشت به نفسه من حوار باطني،  
  > وتكمن أهمّيّة الحوار الباطني في أنّه يعلّل ما تؤول إليه الأمور من وضوح أو انفعال أو وعي أو قرار، فضلا  
  > عمّا يتيحه للشخصيّة من فهم واستبطان وقدرة على التجاوز.  
- `شذرات` — **عبد اللّه إبراهيم**, الرّواية العربيّة والموقف الثّقافيّ, ص 72, علامات في النّقد م 12 ج 46, ديسمبر 2002 : notre temps est dit « عصرَ الرّواية », et le roman « ديوان العرب في هذا الزّمن » ; il le doit à ses moyens narratifs et surtout à sa capacité de représenter « المرجعيّات الثقافيّة والنفسيّة والاجتماعيّة ».
- Image p.154 : « شبّاك أو انكسار في فضاء الذّاكرة », ناجي الثّابتي.

### نصوص مختارة — النصّ 9 (p.155–158)

**النصّ 9 — « خَطَرَ لَهُ خاطِرٍ [sic] مُخِيفٍ [sic] »** (فهرس : « خطر له خاطر مُخيف ») · الفصل 37, ص ص 200–204 · **p.155–158** · personnages : **رُشدي**, malade, et **نوال** ; أحمد, évoqué comme « سجّانه ».

- `تمهيد` (**بوراوي عجينة**, مساءلات نقديّة ج 2, ص 358, سوسة 2001) :
  > إنّ المؤلّف ليس مطالبا أبدا بتصوير جميع مشاغل عصره. وإنّما يكفيه الإلماع إلى نماذج من القضايا  
  > الاجتماعيّة والفكريّة في أثره السّرديّ يبُثّها هنا وهناك، وما على الباحث إلاّ أن يضبط القضايا الأساسيّة أو  
  > المضامين التي اهتمّ بها المؤلّف أكثر من غيرها فيتتبّعها ويستخرجها من خضمّ الجزئيّات العديدة. فتُوصف  
  > تلك الاهتمامات في مرحلة أولى ثمّ يتمّ إبراز علاقاتها بالوضع الاجتماعيّ في مرحلة ثانية. كلّ ذلك من  
  > أجل تحديد رؤية المؤلّف إلى العالم في مرحلة ثالثة.  
- **Étapes du récit** :
  1. *Février et le malade* (passage décisif : la saison dit l'état du personnage) :
  > واستقبلت الدّنيا أيّام فبراير الأولى مُشفقة من رياحه العاصفة وزوابعه الباردة المزمجرة، وقد تلفّعت  
  > السّماء بأردية ثقيلة داكنة من السّحاب الجون(1)، فأمست الأرض كفرخ في بيضة، ترقُب الرّبيع لتشقّ  
  > حجاب الظّلماء عن بهجة النّور وعبير الأزهار، وظلّ رُشدي جسدا مهزولا في قرارته ضرام لا يخمد  
  > من العواطف والأحاسيس وفي قلبه تمرّد ثائر على الأغلال التي صفده بها المرض الخطير. وكان  
  2. *Le médecin* : pas d'amélioration ; il insiste pour un séjour à حلوان ; رُشدي est « ساخطا متبرّما ».
  3. *Le rendez-vous* : pendant la leçon, نوال lui demande de l'accompagner le matin comme avant ; il répond « غدا صباحا! », part en cachette de son frère.
  4. *La montée* : il se rappelle le temps où il était sain : « ما أنفس كنز الصحّة! ». Les nuages couvrent le المقطّم ; il prie.
  5. *Devant le cimetière* (passage décisif) :
  > (...) وكانا يقتربان من منعطف الطّريق الذي توجد على جانبيه مقبرة عاكف الخشبيّة، ولمحتها  
  > الفتاة فقالت:  
  > - أنتم مدينون لي بمائة رحمة على الأقلّ، لأنّي أقرأ الفاتحة لمقبرتكم كلّ صباح !  
  > فقال لها مبتسما :  
  > - أنت يا نوال رحمة للجدّ وعذاب للحفيد !  
  > ثمّ امتدّ بصره إلى المقبرة وسرعان ما خطر له خاطر مُخيف كأنّه شيطان انشقّت عنه أرض  
  > الموتى، هل يجري القضاء غدا بأن تقرأ فتاته - وهي آخذة طريقها هذا- الفاتحةَ على روحه هو؟!  
  > وانقبض صدره، ثمّ استرق إلى وجهها الأسمر نظرة غريبة، فشعر بأنّها كلّ أمله في الوجود، وبأنّه إذا  
  > جاز لشيء أن يسخر من الموت ويستهين بمخاوفه فهو اتّحاد قلبين متفانيين، ووجد دافعا قويّا يدعوه  
  6. *La déclaration* :
  > - لماذا تنظر إليّ هكذا ؟  
  > فقال بصوت متهدّج:  
  > - لأنّني أحبّك يا نوال.. لقد أدركت وأنا أنظر إلى القبور على ضوء عينيك معنى القول إنّ الحياةَ  
  > الحُبُّ، وقالت لي القبور إنّ كلّ ساعة نرضى بأن تُفرِّق بيننا جريمة عقابها ظلمة القبر، وسمعت صوتا  
  > يهتف بي: للّه ما أحمقكم تضنّون(3) بالتّافه من الأشياء وتعبثون جزافا بنعمة الحياة !..  
  7. *Le silence et l'épuisement* : il ne parle pas de « الخطبة », elle l'attendait. Il la suit d'un regard plein « من حُبٍّ ووجدٍ وحُزْنٍ », puis sent « بالإعياء واضطراب الأنفاس ودوار ».
- `اعرف` — *الأماكن* : **المقطّم**, « الجبل المشرف على مقبرة فسطاط مصر والقاهرة ». *الشّرح* :
  > 1 - الجون : (ج،و،ن) اسم في صيغة الجمع مُفردُهُ الجَونُ، وكلّ لون سواد مُشرَب حُمرة جَوْنٌ. والجَوْنةُ:  
  > الشّمس لاسودادها إذا غابت.  
  > 2 - شَغَاف : (ش،غ،ف) اسم، شَغَافُ القلْبِ وَشَغَفُهُ غلافه.  
  > 3 - تضنّون : (ض،ن،ن) مُضارعُ ضنَّ. وضنَّ يضِنُّ ضَنّا وضِنًّا وضِنَّةً ومَضَنّةً وضَنَانَةً: بَخِلَ وأمسَكَ.  
- `فكّك` :
  > قسّم النصّ إلى مقاطع في ضوء معيار تختاره من بين الآتي من المعايير: حركة الوقائع - أشكال السّرد -  
  > العلاقات بين الشّخصيّات.  
- `حلّل` :
  > 1 - أسّس وصف الزّمان والمكان على نوع من الإيحاء بحالة رُشدي عاكف. استخرج من النصّ القرائن  
  > الدّالة على ذلك وحلّل مظاهر الإيحاء فيها.  
  > 2 - تتبّع في النصّ نفسيّة رُشدي عاكف في تعامله مع المرض وعلاقته بكلّ من نوال وأخيه أحمد عاكف.  
  > ماذا تستخلص من ذلك عن طريقة نجيب محفوظ في تصميم هذه الشّخصيّة ؟  
- `قوّم` :
  > يرى بعضهم أنّ شخصيّة نوال تتخطّى دلالة الحضور الاجتماعي والوجداني في الرّواية لتكون صورة رمزا  
  > للحياة تُطمِعُ الإنسان و لا تمنحه ما يُريد. بيّن مدى وجاهة هذا الموقف داعما آراءك بشواهد مُختارة من  
  > الرّواية.  
- `توسّع` (recherche sur le السُلّ ; dates telles qu'imprimées) :
  > أصيب رُشدي عاكف بداء السُلّ. إليك هذه المُعطيات العلميّة وحاول من خلال تعمّق البحث فيها أن تُكوّن  
  > ملفّا تبحث فيه عن علل هذا الدّاء وتاريخ اكتشافه وسُبل الوقاية منه:  
  - عُصيّة Bacille · روبرت كوخ Robert Koch (1843–1910) · ألبرت كلمات Albert Calmette (1863–1933) · لقاح B-C-G · « أكثر من ربع سكّان المعمورة يحملون عُصيّة السُلّ. » · جهاز المناعة Système immunitaire.
- `إضاءات` (p.158, imprimées sous le titre « توسّع » [sic]) — **التّحليل النّحويّ · الوصف الملتحم بالسّرد** :
  1. « اسْتَقْبَلَت الدّنيا أيّام فبراير الأولى مُشفقَةً من رياحِهِ العاصفةِ وَزَوابِعِهِ الباردةِ المزمجرةِ » : **جملة فعليّة بسيطة** (arbre imprimé, mis en tableau) :

  | المكوّن | الوظيفة | التّفصيل |
  |---|---|---|
  | استقبلت | فعل ماض، مسند | |
  | الدّنيا | فاعل، مسند إليه | مفردة |
  | أيّام فبراير الأولى | مفعول به | مركّب بالنّعت : منعوت مركّب بالإضافة (أيّام + فبراير) + نعت (الأولى) |
  | مشفقة من رياحه العاصفة وزوابعه الباردة المزمجرة | حال | مركّب شبه إسنادي : مشتقّ عامل (مشفقة) + مفعول به للمشتقّ، مركّب حرفي بالجرّ |
  | من رياحه… المزمجرة | مركّب حرفي بالجرّ | جارّ (من) + مجرور مركّب بالعطف |
  | رياحه العاصفة | معطوف عليه | مركّب بالنعت : منعوت مركّب بالإضافة (رياح + ه) + نعت |
  | زوابعه الباردة المزمجرة | معطوف (بعد حرف العطف « و ») | مركّب بالنعت : منعوت مركّب بالإضافة (زوابع + ه) + نعت مركّب بالعطف : الباردة (معطوف عليه)، حرف عطف محذوف (φ)، المزمجرة (معطوف) |

  2. *Le cimetière* :
  > * جعل الكاتب كلا من رشدي ونوال يمرّان بالمقبرة ليصفها خلال عبورهما وصفا مقتضبا ملتحما بالسرد.  
  > ولذلك وظيفتان: أولاهما الانتقال من وصف المعالم المكانية إلى نعت الملامح النفسية للشخصيات،  
  > وثانيتهما الإيحاء الرمزي، إذ تحيل المقبرة باعتبارها رمزا مقيّدا على دلالات الموت والفناء ، وهو عين المصير  
  > الذي سيلقاه رشدي في نهاية المطاف.  
- `شذرات` (p.158, imprimées sous le titre « قوّم » [sic]) — **سعيد يقطين**, انفتاح النصّ الرّوائيّ, ص 140, 1989 : le texte romanesque, plus que le poème, donne corps aux structures sociales, « من خلال بُعده النّثريّ وخلقه لعالم اجتماعيّ يتفاعل مع العالم الاجتماعيّ المعيش » ; il garde pourtant « استقلاله الذّاتيّ ».

### p.159 — ورقة منهجيّة « كيف أدرس : الزّمن في النّصّ الرّوائيّ »

**مدخل** :

> إنّ قيام الرّواية على بنية حدثيّة يقتضي نظما مخصوصا للوقائع في مجرى الزّمان. ويُميّز دارسو  
> السّرديّة بين زمنين كبيرين:  
> - زمن الخبر أو الحكاية أو الأعمال وهو الحيّز الفعليّ الذي استغرقته الأحداث فقد نصّ نجيب  
> محفوظ على أنّ وقائع خان الخليلي قد امتدّت حولا كاملا من سبتمبر 1941 إلى أوت .1942  
> - زمن الخطاب أو الرّواية أو الحديث وهو طريقة السّارد في نظم الأحداث وتوزيعها وفقا  
> لمقتضيات الخطاب السّرديّ تقديما وتأخيرا وتذكّرا وحذفا وإبطاء وطيّا...  

**كيفيّة دراسة الزّمن في الرّواية** :

| | المفهوم | التّعريف |
|---|---|---|
| **زمن الخبر** | التزامن | وقوع حدثين أو أكثر في نقطة زمنيّة واحدة. |
| | التتابع | حصول حدث أو أحداث في فترات متلاحقة. |
| | الامتداد/الديمومة | يتّصل هذا المفهوم بالاستغراق أي الفترة التي استغرقها إنجاز الحدث. |
| **زمن الخطاب** | التوسّع | وهو أن يعمد السّارد إلى تمطيط زمن حدث قصير وقع في الخبر مثل لقاء أحمد عاكف الأوّل بنوال في سلّم العمارة. |
| | الاختزال | وهو أن يعمد السّارد إلى طيّ زمن حدث دام مدّة طويلة في زمن الأحداث الفعليّة شأن ذكر السّارد علاقة أحمد عاكف بالمرأة قبل لقائه بنوال. |
| | التساوي | يغلب حين تتكلّم الشخصيات فيتماثل في المدى زمن الحديث مع زمن الأحداث. |
| | الوقف | وفيه يتعطّل تقدّم الوقائع فيتضخّم الخطاب على حساب الخبر وهذا ما يكون عادة في الوصف والمشهد والتعليق. |

**وظائف الزّمن في الرّواية** :

> - التوثيق: تنزيل الأحداث في سياق تاريخيّ.  
> - الإيهام بواقعيّة الأحداث.  
> - التسجيل  
> - الإيحاء والرّمز.  
> - دفع الأحداث.  
> - الإسهام في نموّ الشخصيّات بحكم التجارب التي تكتسبها بمرور الزّمن.  

### نصوص مختارة — النصّ 10 (p.160–163)

**النصّ 10 — « أَفْظِعْ بِهَا مِنْ حَقِيقَةٍ »** · الفصل 48, ص ص 242–245 · **p.160–163** · personnages : أحمد, les parents, les amis du café, l'employé de la santé ; **رُشدي**, mort à vingt-six ans.

- `تمهيد` (**عبد المحسن طه بدر**, الرّؤية والأداة, ص 356) :
  > والمؤلّف يبدو دائما وكأنّه حاقد على الشخصيّات المتفجّرة بالحياة والحيويّة كرُشدي، وهو يُعاقبهم أشدّ  
  > عقاب وأقساه. عرّض رُشدي للإصابة بالسُلّ، ثمّ أسلمه للموت، لتبقى شخصيّة رُشدي شخصيّة مجانيّة،  
  > تنحرف بلا سبب، وتموت موتا ميلودراميّا مُفجعا لأنّ المؤلّف لا يُريد لمثل هذه الشخصيّات أن تعيش.  
- **Étapes du récit** — la journée revécue « ساعةً ساعة », puis les jours suivants :
  1. *La chambre* : il découvre le visage, « فرآه كالنّائم » ; il pleure.
  2. *Le linceul*, acheté à الغوريّة dans les plus belles couleurs, parce que son frère aimait l'élégance.
  3. *Le permis d'inhumer* (passage décisif, d'où vient le titre) :
  > ثمّ ذهابه إلى مركز الصحّة لاستخراج تصريح بالدّفن. سأله موظّف بعدم اكتراث:«اسم المتوفّى ؟»  
  > فأجابه وهو يودّ ألاّ يسمع صوتَ نَفْسِه: «رُشدي عاكف» ثمّ قال لنفسه بذهول: «رُشدي عاكف  
  > مات! أفظع بها من حقيقة» وسأله بنفس اللّهجة الباردة: «عمره ؟» فأجابه: «ستّة وعشرون عاما»  
  > فسأله: «المرض ؟» فسمّاه والغضب يضطرب في جوانحه، وهل ينسى ما فعل بالشابّ المنكود ؟ وهل  
  > يُمكن أن ينسى منظر السّاقين والعنق ؟. لون البشرة ؟.. قسوة السّعال ؟. ثمّ تسلّم الورقة التي لا يُمكن  
  > أن يغيب رُشدي في باطن الأرض إلى الأبد إلاّ بها ومضى شاكرا وقد أحدث عدم اكتراث الموظّف  
  > والدّكتور ثورة في صدره على وشائج الإنسانيّة جميعا، كيف يُلْقَى الموتُ بعدم اكتراث وهو أفظع  
  > حدث في الدّنيا ؟! هل يمرّ يوم دون أن يُرَى نَعْشٌ محمولا على الأعناق ؟!، فكيف يمرّون به مرّ الكرام  
  > كأنّ الأمر لا يعنيهم ؟! كيف لا يرى كلّ فرد نفْسَهُ محمولا على هذا النّعش ؟!  
  4. *Les « مرتزقة الموت »*, qui ne voient dans le corps « إلاّ سلعة ».
  5. *Le cortège* : le tarbouche posé droit, lui qui le portait penché ; les amis pleurent. Sur la route de la montagne :
  > طُبع عليه من استهانة بالأحزان وابتسام للكروب. وسار الأب وراء النّعش مباشرة في حزن حفظ عليه  
  > الإيمان وقاره، وبلغ التأثّر بأحمد منتهاه حين بلغت الجنازة طريق الجبل الذي يعلم من أمره ما يعلم،  
  > الطّريق الذي شهد رشدي عاشقا صباحا بعد صباح والذي جرى فيه الفتى وراء هواه مستهينا بمرضه  
  > الخطير، فاشترى قلبه بصدره ثمّ خسر الاثنين معا. ربّاه هل يشهد الطّريق على خيانة الرّفيق ؟.. هل  
  > يُفضي إليه بأنّ التي رأى الفتَى المسكينَ ينتحر من أجل حبّها خافت عدواه ونبذته نبذ النّواة ؟! ثمّ بدت  
  6. *La mise en terre* (passage décisif) :
  > المقبرة في ثوب قشيب(1)!. فرشت أرضها بالرّمل واصطفّت عند مدخلها الكراسي، ودار بها  
  > السّقاة، وفغر القبر فاه كأنّه يتثاءب ضجرا من المأساة المُعادة، ووضع النّعش على الأرض وكشف  
  > الغطاء، ورُفع رُشدي ملفوفا في الكفن الذي اختاره له بنفسه، وأطبقت عليه الأيدي، وغابوا به في  
  > جوف الأرض، ثمّ صعدوا بعد قليل من دونه، وبلا رحمة حَثَوْا عليه التّرابَ، فاختفى في القبر في  
  > دقائق معدودات، واستوى بالأرض، ونضحوا الماء عليه كأنّ غُلَّتَهُ(2) لم تُرْوَ بعْدُ، وهكذا غاب عزيز  
  > وانتهت حياة! بين انتباهة عين القبر وغمضتها يغيب حبيب إلى الأبد فلا تُغني عنه الدّموع ولا  
  > الحسرات. ورجعوا جميعا وقلوبهم شتّى، الحكمة التي أَوْجَبَتْ بالأمس أن يكون رُشدي محبوبا  
  > توجِبُ اليوم أن يصير نسيا منسيّا!. البيتُ كئيب، والوالدان ذاهلان، وقد كُوّمَ رياش حُجرة الرّاحل  
  7. *L'odeur et le chien mort* :
  > وأُغلِقَ بابُها. ولمّا أوى عند منتصف اللّيل إلى حجرته، انثالت عليه الفكر، حتّى تنبّه إلى شيء في الجوّ.  
  > يا عجبا ما زالت الرّائحة الكريهة تزكم أنفه.. رائحة الموت المُخيفة ؟ وفي صباح اليوم الثّاني وجد أنّها  
  > ما زالت تنبعث في الجوّ، فتهيّأ له أنّها رُبّما كانت متصاعدة من الممرّ المُفضي إلى خان الخليلي القديم،  
  > ففتح النّافذة ونظر منها، فرأى على الطّوار كلبا ميّتا وقد انتفخ بطنُه وتشنّجت أطرافه، فصار كالقربة،  
  > وأكبّ عليه الذّباب. وأدام النّظر قليلا، ثمّ تحوّل عن النّافذة بفؤاد مكلوم وقد امتلأت عيناه بالدّموع..  
  8. *Après* : le père se soigne « بالإيمان » ; la mère accuse le quartier, « هذا حيّ شؤم » ; أحمد cherche un autre logement et marche dans la ville ; نونو veut le distraire, il refuse.
- **Trois réponses à la mort** : الأب (الإيمان) · الأمّ (الاحتجاج ورفض المكان) · أحمد (المشي والبحث) ; et نونو, « استهانة بالأحزان وابتسام للكروب ».
- `اعرف`, الشّرح :
  > 1 - قشيب :( ق،ش،ب) صفة مشبّهة من قَشُبَ قَشابَةً. وقشُب الثّوبُ: جدَّ ونَظُفَ. وكلُّ شيءٍ جديدٍ قشيبٌ.  
  > 2 - الغُلَّةُ : (غ،ل،ل) مصدر من فعل غُلَّ يُغَلُّ أي اشتدَّ عطَشُهُ. والغُلَّةُ هي العطش الشّديدُ.  
  > 3 - وَقِدَةٌ : (و،ق،د) مصدر من وَقَد. وقَدت النّارُ تَقِدُ وُقودًا ووَقَدًا وقِدَةً ووَقيدًا ووَقْدًا ووَقَدانا،  
  > أي تصاعد لهبُها.  
- `فكّك` :
  > قام النصّ على مقطعين كبيرين انتظمتهما ثنائيّة الإجمال والتّفصيل. حدّد المقطعين مبرزا تجلّيات ثنائيّة  
  > الإجمال والتفصيل فيهما.  
- `حلّل` :
  > 1 - انتظمت وقائع المقطع الأوّل انتظامًا خطّيّا حرص فيه السّارد على نقل أدقّ تفاصيل تشييع رُشدي  
  > عاكف إلى القبر وآثارها في شقيقه أحمد عاكف. استخرج من النصّ المظاهر الدّالّة على ذلك و حلّلها  
  > مبيّنا سرّ احتفاء نجيب محفوظ بتفاصيل هذه الحادثة.  
  > 2 - تلوّنت صورة الموت في هذا النصّ لتكوّن مجموعة من المرايا جمّع فيها نجيب محفوظ الوجدانيّ  
  > والاجتماعيّ والوجوديّ. تتبّع هذه الصّور المرايا مُبرزا ما اعتمده نجيب محفوظ من وسائل فنيّة لنحت  
  > ملامحها.  
  > 3 - اضطلعت صورة الكلب الميّت في الرّواية وفي هذا النصّ بوظيفتين مختلفتين: وظيفة استباقيّة وأخرى  
  > إيحائيّة.حلّل مكوّنات هذه الصّورة مبيّنا مدى تحقيقها لوظيفتي الاستباق والإيحاء.  
  > 4 - ينغلق النصّ على مجموعة من الحلول الممكنة لمواجهة الموت وآثاره. وضّح هذه الحلول وحلّلها في ضوء  
  > ما يُمثّله أصحابها من نماذج اجتماعيّة وإنسانيّة.  
- `قوّم` : « ما تعليقك على لُغة نجيب محفوظ في هذا النصّ مُقارنة بغيره من نصوص الرّواية ؟ »
- `توسّع` :
  > قارن صورة الموت كما ارتسمت في هذا النصّ بصورته في زهديّات أبي العتاهية. وابحث في ديوان أبي  
  > العتاهية عن نظائر لما اعتمل في ذات أحمد عاكف من مشاعر ومواقف إزاء فاجعة الموت.  
- `إضاءات` — **الخبر الإنكاريّ · الواقعيّة والبعد التّوثيقيّ** (la première cite « في ذاكرته » ; le texte porte « في فؤاده ») :
  > * «وإنّ أحمد ليذكره ساعة ساعة، لأنّ ذكرياته السود حفرت في ذاكرته» أكّد المتكلّم الخبر بأداتين هما  
  > الناسخ الحرفيّ إنّ ولام التّوكيد، ولذلك يدعى هذا الخبر إنكاريّا لأنّه سيق إلى مُخَاطَب منكرٍ، والخبر من  
  > باب المعاني.  
  > * من مظاهر الواقعيّة في هذا النصّ تفصيل مشهد الموكب الجنائزي والمأتم، إذ أنّ الرّاوي تتبّع أطوارهما وما  
  > يكون من لوازمهما مستأنسا بمبدأ العادة والعرف ومعوّلا على معرفة المرويّ له بذلك، وهذا العمل لا يثبّت  
  > الصورة في واقعها فحسب، بل يحيل المرويّ له والقارئ على ما شهده العالم ومصر من أوضاع صحيّة  
  > متردّية في النصف الأوّل من القرن العشرين، فينضاف إلى البعد الفنيّ بعد آخر توثيقيّ.  
- `شذرات` — **سليمان الشطّي**, الرّمز والرّمزيّة في أدب نجيب محفوظ, ص ص 88–89 (الكويت 1976) : la famille fuit la mort et la trouve dans le quartier sûr : ironie ; « مُشكلة الموت التي تطرحها هذه الرّواية » (et non la mort de رُشدي) est « أشبه ما تكون بعمليّة انتقام » ; la mort « يأتي كأنّه بديل للقدر الإغريقيّ » (garder « كأنّه »), annoncée par des signes : le passage des amants devant « مدينة القبور ».
- Image p.163 : مدافن القاهرة.

### نصوص مختارة — النصّ 11 (p.164–168)

**النصّ 11 — « لَشَدَّ مَا تَحَمَّل هَذَا القَلْبُ »** · الفصل 51, ص ص 253–258 · **p.164–168** · la **clôture** du roman · personnages : أحمد, les parents, **الستّ توحيدة** et نوال, les habitués du café.

- `تمهيد` (**محمّد برادة**, الرّواية أفقا للشّكل والخطاب المتعدّدين, فصول م 11 ع 4, 1992, ص 12) :
  > إنّ ما يُميّز الرّواية هو أنّها جنس تعبيريّ يُتيح لنا أن نقول من خلاله «كلّ شيء»، وهذه خاصيّة لا تتوفّر  
  > في أجناس أخرى: «فالرّواية هي سينما لأنّها تستطيع أن ترصّف الصّور، وفي الآن نفسه هي أكثر بكثير من  
  > السينما لأنّنا نستطيع من خلالها أن نقول ما تُفكّر به شخصيّة روائيّة مّا، وما يُفكّر به حجر أو طريق، كما  
  > نستطيع أن نسرد تاريخا أو نقول ما تظنّ إحدى الشخصيّات أنّ شخصيّة أخرى تعتقده، هناك كثافة من  
  > الممكنات... والرّواية المُثلى، ورواية الحلم، الرّواية المطلقة هي التي تُحاول أن تقول كلّ ما يجري في لحظة  
  > واحدة. وما من فنّ آخر يُمكنه أن يزعم امتلاكه هذه القدرة على قول كلّ شيء.».  
- **Étapes du récit** :
  1. *Le nouveau logement* : fin août, un appartement à الزّيتون, libre le premier septembre. La famille part « مهيضة الجناح » : tension du père, maigreur de la mère.
  2. *Des étoiles à l'horizon* : promotion proche, et la sœur du propriétaire, veuve de trente-cinq ans, « على أدب وجمال ». Il rêve, puis se reprend devant sa cravate noire. Commentaire (passage décisif) :
  > ولا شباب غضّ من ناحيتها تتيه به عليه. والظّاهر أنّ الحياة لا تُريح من الأمل، هل يعلم الغيب كلَّهُ إلاّ  
  > اللّه ؟ بيد أنّ هذه الأحلام لا تتفّق ورباط رقبته الأسود، ربّاهُ!، ما لأحلامه تُحلّقُ في غير حياء؟ ولا  
  > يبعُد في تلك اللّحظة أن تكون نوال تسترق النّظر إلى أحمد راشد مثلا. وهكذا تسير قافلة الأحياء لا  
  > تلوي على شيء كأنّها لم تفقد بالأمس القريب من كان يحلّ منها المحلّ المرموق. حياة صمّاء قاسية  
  > كالتّراب، ولكنّها تُنبتُ الأملَ كما يُنبتُ التّراب الزّهرةَ اليانعةَ. حزن أحمد حُزنا شديدا، ولكن لم يكن  
  > من الأمر مفرّ.  
  3. *Les adieux des voisines* : توحيدة s'excuse (« ما زلت أعتذر لوالدتك عن سلوكنا ») ; il répond « وللضّرورة أحكام ». Première poignée de main avec نوال :
  > ودارت المرأة بلباقة حول الموضوع وشكرت أحمد لأدبه وحُسن تقديره للأمور. ثمّ استأذن  
  > الرّجل في الانصراف وسلّم على السيّدة ومدّ يدَهُ لنوال مرّة أخرى، وفي هذه المرّة واليدان مُجتمعتان  
  > خطف من وجهها نظرة بعينيه الخجولتين، ثمّ اتّجه نحو الباب. كانت أوّل مرّة تلتقي العينان عن  
  > قُرب، ولم يكن نظر فيهما منذ مُداعبات النّافذة والشّرفة على عهد الأمل الأوّل، فخال أنّه طالع فيهما  
  > ما كان يُطالع من صفاء وحنان وتطلّع، فدقّ قلبه وهو يحثّ خُطاه وطرفت عيناه في هياج عَصَبِيٍّ.  
  > ربّما كان موقف الوداع هو المسؤول وحده عن كلّ ذلك، فالوداع يستثير حتّى عطف أولئك الذين  
  > لا يعطفون في غيره من المواقف، وهكذا اعتذر لضميره ب«سيكولوجية» الوداع هذه عن انفعاله وتأثّره  
  > وخطفه النّظرة، خاصّة حين خطرت على فؤاده ذكرى رُشدي ولاحت لعينيه صورته المحبوبة وكأنّها  
  > تبتسم إليه في عتاب، وراح يُحادثها بلهجة حزينة مؤثّرة:«معذرةً يا رُشدي، إنّه الوداع وأنت أعلم  
  > بالوداع، وإنّه الألم وأنت أخبر بالألم، ولن تجد منّي بعد الآن ما يستحقّ عتابك». وبلغ قهوة الزّهرة  
  4. *Le café* : il aime tous ces compagnons, même أحمد راشد ; on parle de العلمين ; adieu à chacun.
  5. *La nuit de mi-شعبان* : pleine lune, prières qui montent des fenêtres (passage décisif) :
  > بصوته الرّفيع:«اللّهمّ يا ذا المنِّ ولا يُمَنُّ عليهِ يا ذا الجلال والإكرام» والأسرَةُ تُردِّدُ الدُّعاءَ وراءَهُ. بينهم  
  > كان صامتا وحدَهُ، وتساءل عمّا عسى أن يتوجّه به من دُعاء إلى ربّه؟.. وتفكّر مليًّا، ثمّ رفع رأسه إلى  
  > البدر المُنير، وبسط راحتيه، وغمغم بخشوع: «اللّهمَّ يا خالق الخلق، ومُدَبِّرَ كلِّ شيء، تغمّده برحمتك  
  > الواسعة، وأسكنه فسيح جنّاتك، وألهم والديه الحزينين الصّبر والسّلوان، وأنزل على قلبي السّكينة  
  > والسّلام، واكتُب لي فيما يستقبل من الأيّام عزاء عمّا سلف - وهنا وضع يده على قلبه- فلشدّ ما تحمّل  
  > هذا القلب من ألم، ولشدّ ما تجرّع من خيبة!».  
  6. *Le bilan* :
  > هل يذكر يوم أقبل على هذا الحيّ وفي النّفس شوق إلى التغيير ؟ لقد حدث التغيير وأحدث  
  > دمعا وحسرة، وها هو ذا رمضان مُقبِلٌ فيا للذّكرى!. أيَذْكُرُ كيف استقبل رمضان الماضي ؟. أيذكر  
  > موقفه من النّافذة الأخرى في انتظار أذان المغرب وكيف رفع البصر فرأى ؟!.. وجرى أمام ناظريه  
  > التّاريخ الذي كتبته اللّيالي متتابعات حتّى هذه اللّيلة بمِدادِ الأمل والحبّ والألم والحُزن.  
  > وهذه اللّيلة الأخيرة. وغدًا يبيتُ في دار جديدة، في حيّ جديد، موليا الماضي ظهره..الماضي  
  > بما أحدث من أمل وما خيّب من رجاء..  
  > فالوداع يا خان الخليلي..  
- **La boucle** : l'incipit (septembre 1941, « فلعلّ الطّالع أن يتبدّل ») et la fin (« لقد حدث التغيير وأحدث دمعا وحسرة ») se répondent : même départ, même attente du neuf.
- `اعرف` — *الأعلام* : **هتلر** (1889–1945), au pouvoir en 1933 ; l'invasion de la Pologne en 1939 déclenche la guerre ; suicide le 30 avril 1945 · **رومل** (1891–1945 [sic]), « ثعلب الصّحراء », battu à العلمين par مونتقمري ; se retire vers la Tunisie ; suicide après le complot de 1944 (d'où une date de mort imprimée à ne pas reprendre) · **الفوهرر**, « القائد والزّعيم ». *الشّرح* :
  > 1 - مهيضة : (ه، ي، ض) اسم مفعول. هاض الشّيء هيْضا كسَرَهُ. وهاضَ العظمَ يهيضُه هيْضا  
  > فانهاض: كسرَهُ بعد الجُبُور أو بعدما كاد ينجبر. هاضَ الحُزْنُ قلبَهُ: أصابَهُ مرّة بعد أخرى.  
  > 2 - أغاض : (غ،ي،ض) فعل مزيد من غاض يغِيضُ غَيْضا ومَغيضا ومغاضًا. غاض الماءُ: نقَص أو غار  
  > فذهب.  
- `فكّك` : « قسّم النصّ إلى مقاطع باعتماد تنوّع الأطر المكانيّة معيارا. »
- `حلّل` :
  > 1 - تسارعت وتيرة الأحداث في هذا النصّ بطريقة لم نألفها في سالف فصول الرّواية. استخرج القرائن الفنيّة  
  > الدّالّة على ذلك. وهل تعتبر هذه الوتيرة إيذانا فنيّا بنهاية الرّواية ؟  
  > 2 - حلّل الأبعاد النفسيّة والرّمزيّة لصورة أحمد عاكف وهو يلتقي مُجدّدا بنوال.  
  > 3 - تتشكّل صورتا المكان والزّمان في هذا النصّ بطريقة تجمع بين مُشاكلة الواقع والانفصال عنه في سبيل  
  > إكساب الرّواية أبعادا إنسانيّة. وضّح ذلك باعتماد قرائن نصيّة دقيقة.  
  > 4 - حلّل دعاء أحمد عاكف في خاتمة النصّ وبيّن صلته بمسار هذه الشخصيّة في الرّواية.  
- `قوّم` :
  > انغلقت الرّواية على صورة جديدة لأحمد عاكف تُراوده آمال تبدّل أوضاعه.هل يعني ذلك أنّ شخصيّة  
  > البطل قد تغيّرت في نهاية الرّواية لتصير شخصيّة نامية ؟ ادعم إجابتك بقرائن منتقاة من الرّواية.  
- `توسّع` :
  > دار حديث الجماعة في المقهى كعادتها عن الحرب وكشف نجيب محفوظ مواقف الأوساط الشعبيّة منها  
  > وإيمانها بأنّ هتلر وقوّات المحور ستخلّصها من الاستعمار وتُعيد إلى الإسلام سالف مجده. ابحث في كُتب  
  > التّاريخ عن أطوار هذه الحرب في شمال إفريقيا. هل من فروق بين مواقف الأوساط الشعبيّة منها في مصر  
  > ومواقف الأوساط الشعبيّة منها في تونس ؟  
- `إضاءات` — **الاستعارة المكنيّة · البعد الواقعيّ التّسجيليّ** :
  > * «ترحل الأسرة مهيضة الجناح» استعار المتكلّم صورة الطائر للأسرة، إلاّ أنه غيّب المشبّه به وأشار إليه ببعض  
  > لوازمه وهو الجناح، فهذه استعارة مكنيّة، وهي وجه من وجوه «البيان».  
  > * من مظاهر الواقعيّة في هذا النصّ بيان اختلاف مواقف الناس إبَّان الأربعينات من القرن الماضي في أمْرِ  
  > الصّراع الذي دار بين المحور والحلفاء، وكانت مصر مسرحا لبعض وقائعه، وقد أضفى ذِكْر الحرب  
  > بتفاصيلها التاريخية وأعلامها بعدا واقعيّا تسجيليّا على الرواية عامّة وهذا النصّ تحديدا.  
- `شذرات` — **د. فوزي الزّمرلي**, شعريّة الرّواية العربيّة, ص 31 (تونس 2000) : par la variété de ses romans, محفوظ a élevé ce « الجنس الدّخيل على الأدب العربيّ », au point d'éclipser les autres romanciers ; il appelle à un roman arabe « تقف متميّزة بشخصيّتها ومضمونها وشكلها بين آداب العالم ».
- Image p.168 : « أحلام الطّفولة », محمّد المالكي.

### نصوص تكميليّة (p.169–172)

**نصّ تكميليّ 1 — « شخصيات ''خان الخليلي'' بين البعد الاجتماعي والعمق النفسي »** · **غالي شكري** · المنتمي : دراسة في أدب نجيب محفوظ, دار المعارف, مصر 1969, ص–ص 126–141 · **p.170–171**.

- **Écriture et guerre** : roman commencé en 1940, situé en 1941 ; la guerre ajoute à la tragédie « عنصرا جديدا » : la mort.
- **Construction** : « البناء التراجيديّ عند نجيب محفوظ بناء معماريّ » ; temps linéaire et objectif, attentif au « الخارج » ; les événements « تتطوّر » sans tourner sur eux-mêmes.
- **المضطهد** = أحمد عاكف :
  > في أزمة «المضطهد». أحمد عاكف يدنو من ختام الأربعين، فهو «كهل» والفنّان لا يفوته أن يؤكّد  
  > على هذه الكهولة مرارا. وهو ينتقل مع الأسرة إلى «خان الخليلي»، من الحيّ الذي كان «على مرأى  
  > ومسمع من الموت المخيف». أحمد عاكف أصيب بداء التشبُّه بالمفكِّرين، بعد أن بُترت سني دراسته  
  > عند مرحلة البكالوريا، لهذا يحتفظ لنفسه بمجموعة هائلة من الكتب الصفراء التي لوّنت عقله بما يشبه  
  > الذبول والاستسلام. أحمد عاكف هو «المضطهد» الذي أرغمته الظروف على تربية أخيه الأصغر  
  > «رشدي»حتى يُتمّ تعليمه بالجامعة، واضطرته الظروف أن يعول والديه وحده، وامتحنته الظروف  
  > بقلب وحيد خال من هموم العواطف. هذا ''المضطهد'' هو كبش الفداء - من ناحية المظهر - لأُمٍّ تعتقد  
  > أن المكتوب على الجبين لا بدّ أن تراه العين ، وأبٍ يعتقد أنّ الألمان أعقل من أن يضربوا قلب الإسلام  
  > وهم يخطبون ودّ المسلمين.  
  Culture « صفراء », sans spécialité ; il se croit « عبقريّة مقبورة وضحيّة مظلومة للحظّ العاثر ». « عقدة الاستشهاد تفرّخ مركّب العظمة » : d'où le dédoublement entre la personne réelle et « لافتة العبقريّة الشّهيدة ».
- **الضّائع** = نونو, « ملعون أبو الدنيا ». L'opposition des deux types :
  > أعقد مركّبات التراجيديا المصرية. «خان الخليلي» تضمّ الضّائعين ك''نونو'' الخطّاط بشعاره الأثير  
  > «ملعون أبو الدنيا»... غير أنّ الضّائعين مغامرون، أمّا المضطهد فيائس مستسلم ... والضّائع  
  > والمضطهد كلاهما شخصيّتان تراجيديّتان يسهمان في الصياغة الملحميّة بما يرمزان إليه من دلالات،  
  > وهما يتكاملان مع بقيّة رموز الملحمة بالرغم من الدلالة المستقلّة لكل منهما. الضّائع والمضطهد  
  > كلاهما يمثّل المغامرة والاستسلام إزاء القدر في حياة الشعب المصريّ.  
- **Le quartier choisi** : le plus ancien dans les traditions, « وأكثرها مزجا للقيم الريفيّة والعادات المدنيّة ».
- **مراكز الاهتمام (p.171)** :
  > * انغراس الشخصيّات في بُعدها الاجتماعيّ.  
  > * من ملامح البطل الإشكاليّ.  
  > * المضطهد والضّائع نمطان اجتماعيّان ونموذجان نفسيّان.  

**نصّ تكميليّ 2 — « البعد الملحميّ في خان الخليلي »** · **نبيل راغب** · قضيّة الشكل الفنّي عند نجيب محفوظ, الهيئة المصريّة العامّة للكتاب 1988, ص–ص 97–101 · **p.172**.

- **Le rêve** : « معادلا موضوعيا لحياة أحمد عاكف كلّها », vie qui fut « كابوس متّصل » ; il persuade le lecteur mieux que « التقرير المباشر ».
- **Le destin** (passage décisif) :
  > (...) والقدر عند نجيب محفوظ بمثابة بحر متلاطم الأمواج ، والشخصيّات قوارب صغيرة  
  > تتدافعها الأمواج حيث ترغب دون أن تملك لنفسها ضَرًّا ولا نفعًا، وإرادة الإنسان عند الكاتب  
  > أكذوبة كبيرة أو وهم جسيم في مخيّلة الإنسان، إذ أنّ ميلاده كان بغير إرادته، فلماذا تكون تصرّفاته في  
  > الحياة، وهي نتيجة طبيعيّة لميلاده، صادرةً عن إرادته...وهكذا يلعب القدر بمصير الشخصيّات، فلو  
  > تزوّج أحمد نوالَ من بدء إحساسه بها ، لما حدث كلّ هذا (الأذى) لرشدي ، ولكنّ تردّد أحمد في  
  > التقدّم لطلب يد نوال قد قضى على رشدي بطريقة غير مباشرة، وربّما انتقال الأسرة نفسها إلى ''خان  
  > الخليلي'' كان سببا آخر في نهاية رشدي. وربّما كانت الحرب هي السبب في موت رشدي لأنّها  
  > أجبرت الأسرة على الهروب من ''السكاكيني'' حيث كان الضرب بالقنابل شديدا فجاءت إلى «خان  
  > الخليلي» حتّى لقي رشدي حتفه.  
- **La construction** : tout repose sur أحمد عاكف, رُشدي tenant un rôle « مساعد وأساسي في نفس الوقت » dans la seconde partie ; héros et événement ne se séparent pas, « ومن هنا جاء البناء محكما متينا ».
- **مراكز الاهتمام (p.172)** :
  > * دور الحلم في بناء الشخصيّة النفسيّ.  
  > * صراع الشخصيّات ضدّ القدر.  
  > * ارتباط نموّ الشخصيّات بتطوّر الأحداث.  

### ثبت بيبليوغرافي (p.173, abrégé)

- *الكتب* : عثمان بدري, بناء الشخصيّة الرّئيسيّة في روايات نجيب محفوظ (1986) · يحيى الرّخاوي, قراءات في نجيب محفوظ (1992) · نبيل راغب, قضيّة الشّكل الفنيّ (1988) · سليمان الشطّي, الرّمز والرّمزيّة (1976) · غالي شكري, المنتمي (1969) · عبد المحسن طه بدر, الرّؤية والأداة (1978) · محمود أمين العالم, تأمّلات في عالم نجيب محفوظ (1970) · عبد الملك مرتاض, في نظريّة الرّواية (1998) · محسن جاسم الموسوي, الرّواية العربيّة النّشأة والتحوّل (1988).
- *الدّوريّات* : فصول (م 11 ع 4, 1992 ; م 16 ع 3, 1997 ; ع 65, 2004–2005) ; الهلال, عدد خاصّ بنجيب محفوظ, فيفري 1970. *موسوعات رقميّة* : ENCARTA (Mahfouz), Encyclopædia Universalis (Roman, Littérature arabe).

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **الرّواية والأقصوصة** : deux genres distincts, construction, point culminant, fin (p.105–107).
  2. **الواقعيّة عند محفوظ** : ni photographie ni choix arbitraire ; مشاكلة الواقع, التّوثيق (p.108–111, 129, 158, 163, 168).
  3. **المكان في الرّواية** : وقف وصفيّ, هندسة المكان, رمزيّة المكان ; السّكاكيني ≠ خان الخليلي, النّافذة, المقبرة (p.114–119, 144, 149, 156–158).
  4. **السّرد وأشكاله** : مجمل, مفصّل, مشهد, حذف ; البرنامج السّرديّ (p.120–125, 138).
  5. **الشّخصيّة القصصيّة** : شخص ≠ شخصيّة ; البطل, المساعد, المعرقل ; العلاقات ; كثيفة/سطحيّة, ساكنة/نامية (p.145–146, 167).
  6. **الزّمن** : زمن الخبر ≠ زمن الخطاب ; لاحقة وسابقة ; التوسّع, الاختزال, التساوي, الوقف (p.144, 159).
  7. **الحوار الباطنيّ والرّؤية من الدّاخل** : البطل بين الرّغبة والعجز (p.135–138, 151–154).
  8. **الموت والقدر والنّهاية** : الإيحاء, الاستباق, النّهاية المفتوحة على الأمل (p.155–172).
- **Concepts / notions** : المثقّف ورسالته (p.131–135) ; صورة المرأة (p.120–122, 147–150) ; المضطهد والضّائع (p.170–171) ; علاقة الرّغبة (أحمد ورُشدي إزاء نوال) ; الأسرة والحرب ; les sept types de romans de محفوظ (p.108–109).
- **Points de langue des إضاءات** : الاستفهام الإنكاريّ والدّعاء (p.117) ; الاستعارة التّصريحيّة المجرّدة (p.123) ; « بل » للإضراب (p.129) ; الاستفهام للإنكار واللّوم (p.135) ; « لمّا » والتّزامن (p.138) ; وظيفة الحال (p.144) ; المجاز العقليّ (p.154) ; تحليل الجملة الفعليّة البسيطة (p.158) ; الخبر الإنكاريّ (p.163) ; الاستعارة المكنيّة (p.168).
- **Vocabulaire officiel** : الفاتحة، البرنامج السّرديّ، السّارد/الراوي، المرويّ له، الخبر، الخطاب، الوقف الوصفيّ، السّرد المجمل، المشهد، الحذف، اللاّحقة السّرديّة، السّابقة السّرديّة، الاستباق، الإيحاء، الحوار الباطنيّ، زاوية الرؤية من الدّاخل، المخبرات، الحبكة، شخصيّة محوريّة، شخصيّة نامية، مشاكلة الواقع، الإيهام بالواقعيّة، التّوثيق، التّسجيل، رمز مقيّد.
- **Textes & exemples types** : l'incipit et la description du quartier (p.114–116) ; le schéma أمل/خيبة (p.121–122) ; le dialogue mère/fils (p.127–128) ; le débat des deux intellectuels (p.131–133) ; la lettre jamais écrite (p.136–137) ; la résolution de رُشدي et l'annonce du narrateur (p.142) ; نوال entre deux fenêtres (p.148) ; le monologue (p.151–153) ; la promenade au cimetière (p.156) ; l'enterrement (p.160–161) ; la prière finale (p.166).
- **Bornes de scope** :
  - ✅ INCLUS : les onze extraits et leur appareil ; les quatre ورقات (مكان, سرد, شخصيّة, زمن) ; les points de langue ci-dessus, travaillés sur les phrases du roman ; la notice de محفوظ ; les thèses des textes liminaires et complémentaires, attribuées à leur auteur.
  - ⛔ EXCLU : tout épisode du roman absent des extraits (le manuel ne les raconte pas) ; toute « réponse du manuel » (il n'en imprime aucune) ; l'opinion sur les religions p.133, les généralités sur les femmes p.122, les maximes de séduction p.142 et le désespoir p.152–153 comme vérités : toujours « selon le personnage » ; les définitions de المفرد et المكرّر (p.125, interverties) ; la date de mort de رومل.
  - **Coquilles du manuel à ne pas transformer en item** : « نجييب » (p.103) ; « أحمد عاكف عاكف », « الزّهراء » (p.125) ; signes parasites après « الخيال », « الكذب », « نفسها », « الجديدة » (p.127, 128, 148) ; « الشخصيّة 2 » répétée (p.145) ; « نظير » (p.148, sans doute « نضير ») ; « الأهو ف » (p.149) ; « الآتية: : » (p.153) ; « خاطِرٍ مُخِيفٍ » (p.155) ; titres « توسّع » et « قوّم » (p.158) ; citations infidèles des إضاءات (p.124, 163, 168).

## C12 Chapitre 12 — التواصل الشفويّ (2) : التَّقدُّم العلمي والتّكنولوجي إلى أين ؟ — حوار الحضارات (`12-tawasul-shafawi-2`, tome 2, p.238–265, transcrit à profondeur de génération)

Section d'oral du tome 2 : **28 pages imprimées**, garde p.238. Deux **مسائل** : **I – التقدّم العلمي والتكنولوجي إلى أين ؟** (p.239–252, trois séances) et **II – حوار الحضارات** (p.253–265, cinq séances). Le déroulé est celui du chapitre C8 : un ou plusieurs textes supports (« النصّ المنطلق », dit « السند » dans la seconde مسألة), puis **الإعداد** (préparer), **التّواصل** (échanger), **التّقويم** (évaluer). Il n'y a **ni ورقة منهجيّة ni encadré de règles** : la méthode est **dans les consignes**, rassemblées en fin de section. Les opinions sont celles des auteurs cités : aucune n'est à présenter comme « la bonne réponse ».

- **Plan de la section** (la garde ne détaille que la partie I ; les cinq titres de II sont relevés dans le corps) :

| المسألة | الحصّة | السّند | الكاتب | ص |
|---|---|---|---|---|
| I – التقدّم العلمي والتكنولوجي إلى أين ؟ | 1 - الآلة والإنسان | أفكار ''الإنسان والآلة'' ؛ صور | د. عبد العظيم أنيس ؛ آر. آيه. بوكانان | 239–243 |
| | 2 - البحث العلميّ والأخلاق | بيت المعرّي ؛ ضرورة العلم (نصّان) ؛ صور | ماكس بيروتز | 244–249 |
| | 3 - العلم والخرافة | الإنسان الحائر بين العلم والخرافة | د. عبد المحسن صالح | 250–252 |
| II – حوار الحضارات | 1- العرب والأمم الأخرى | ثلاثة نصوص قصيرة | أحمد أمين ؛ الجاحظ ؛ التوحيدي | 253–254 |
| | 2- الحضارة الإسلاميّة حضارة متفتّحة | مقال | محمد عابد الجابري | 255–256 |
| | 3 - صورة أوروبا في أدب الرّحلة | دراسة | محمد القاضي / عبد الله صولة | 257–260 |
| | 4 - الحوار والمعرفة | مداخلة ؛ صور (ص 263) | المنجي بوسنينة | 261–263 |
| | 5 - حوار الحضارات وتوازن المصالح | مقال ؛ صور | محمد عابد الجابري | 264–265 |

- **Montage (fidèle au manuel)** :

### I – التقدّم العلمي والتكنولوجي إلى أين ؟ (p.239–252)

#### 1 – الآلة والإنسان (p.239–243)

**النصّ المنطلق الأوّل (p.239–240)** : un **recueil d'idées** séparées par des astérisques, sans thèse unique. Sources imprimées : مجلّة العربيّ (الكويتيّة), عدد جويليّة 1981, للدّكتور **عبد العظيم أنيس** : « هذه التكنولوجيا الجديدة إلى أين؟ » ; عالم المعرفة, عدد 259, جويليّة 2000 : « الآلة وقوّة السّلطة », تأليف **آر. آيه. بوكانان**, ترجمة شوقي جلال.

- **Les trois mutations** de l'époque : تكنولوجيا الفضاء · الهندسة البيولوجيّة · هندسة الإلكترونيات. Effet : plus de maîtrise de la nature, de compréhension du corps, de bien-être (الرّفاه).
- **Les idées, classées comme le demande le premier exercice** (classement de travail ; les citations sont du manuel) :

| Bienfaits de la machine | Dangers et critiques | Idées qui dépassent l'opposition |
|---|---|---|
| « زيادة ثروة النّاس », marchandises moins chères et plus abondantes, plus de temps libre, travail « أنظف وأكثر أمانا » (239) | **أندرو أور**, « فلسفة الصناعيّين » : le travailleur réduit à « ممارسة الرّقابة على الآلة », moins d'emplois (239) | « إنّ التكنولوجيا ليست بذاتها عدوّة للإنسان » : le problème est l'écart entre « الموجود والمنشود » (239) |
| La machine à écrire a ouvert le secrétariat aux femmes : 7 آلاف en 1881, 146 ألفا en 1900 (إنجلترا وويلز), la Grande-Bretagne restant derrière l'Amérique (239) | Travail à la chaîne : l'ouvrier « غريبا عن إنتاجه مغتربا عن محيطه الصّناعيّ » ; il ne voit que « العجلة اليسرى » (239) | Le vrai choix n'est pas « تكنولوجيا أو لا تكنولوجيا » (ci-dessous) |
| Technique « أكثر نظافة وأمنا من الوسائل التقليديّة », disent les enthousiastes (239) | Selon les fabricants d'ordinateurs (« منتجو الحواسيب »), le traitement de texte permettrait de se passer de « بين الثلث والثلثين » de la main-d'œuvre ; plus de papier imprimé (239) | « التكنولوجيا البديلة » : éviter « الوقود الأحفوري » et les ressources non renouvelables (240) |
| L'imprimé puis l'informatique : information disponible pour chacun ; échange instantané entre réseaux, banalisé en « ثلاثة عقود » (240) | Machine et qualification : dans le meuble et le biscuit, elle a remplacé le travail **qualifié**, non les tâches répétitives (239) | « التكنولوجيا الملائمة » : techniques adaptées aux petites sociétés rurales (240) |
| | Santé : gestes répétitifs, dépressions nerveuses, fatigue des yeux et de l'esprit (239) | Des outils que les humains « يحسنون أو يسيئون استخدامها », mais devenus trop complexes pour être aisément maîtrisés (240) |
| | « الانفجار السّكاني والفناء النوويّ » ; Hiroshima et Nagasaki, أوت 1945 ; « الاحتباس الحراريّ », couche d'ozone, chlorofluorocarbones (240) | |

- **Passage-clé (p.239)** :
  > * إنّ التكنولوجيا ليست بذاتها عدوّة للإنسان، ولكنّ المشكلة هي أنّ التناقض بين الموجود والمنشود  
  > يزداد حدّة كلّما حقّقت البشريّة تقدّما تكنولوجيّا جديدا..  
  > * ليس الاختيار بين تكنولوجيا أو لا تكنولوجيا، ليس بين تقدّم أو محافظة، وإنّما الاختيار الحقيقيّ هو  
  > بين مجتمع يقوم التقدّم فيه على أساس المصالح الحقيقيّة للإنسان وبين مجتمع يعني التقدّم فيه مصالح رأس  
  > المال في المحلّ الأوّل.  
- **Les outils et leurs usagers (p.240)** :
  > * إنّنا عدنا إلى التكنولوجيا باعتبارها طائفة من الأدوات بين أيدي البشر يحسنون أو يسيئون  
  > استخدامها. ونظرا لأنّ هذه الأدوات أصبحت منظومات شديدة التعقيد فقد أصبحت السّيطرة عليها  
  > أكثر صعوبة، كما أصبح إمكان إساءة استعمالها أشدّ خطرا ممّا كانت عليه الحال بالنّسبة إلى الأدوات  
  > الأنسب، وإن ظلّت الطبيعة الجوهريّة للعلاقة واحدة.  

**النصّ المنطلق الثّاني : des images et leurs légendes (p.241–243)**

- p.241 : « (الآلة تستعبد الإنسان) », مشهد من فيلم **الأزمنة الحديثة** لشارلي شابلن ; « إنّ أعظم آلة اخترعها الإنسان هي آلة الطّباعة ».
- p.242 : « إنّ الثّورة الإلكترونيّة قد دفعت العلم في اتّجاه المجهول » ; « كيف لهذه الرّقاقات الإلكترونيّة أن تختزل قصّة الإنسان مع الآلة ؟ »
- p.243 : « لقد أصبحت بعض قصص الخيال العلميّ حقيقة واقعة فهل سيأتي علينا يوم يستعبدنا فيه الرّوبت أو الرّجل الآلي ؟ »

**الإعداد (p.243)**
> - اختر من النّقاط الواردة في النصّ المنطلق الأوّل ما يناسب: إيجابيّات الآلة- سلبياتها- ما يؤلّف بينها،  
> وضع تلك الأفكار في جدول محاولا تفسيرها وتدعيمها.  
> - هل لك أن تبرز ملامح من علاقة الإنسان بالآلة من خلال تدبّرك للصّور الواردة في النصّ المنطلق الثّاني.  

**التّواصل**
> - انطلاقا من النقاط التي اختارها المتعلّمون يوزّع الأستاذ تلاميذه إلى أربعة فرق :  
> * متحمّسين للآلة.  
> * ناقدين لها.  
> * موفّقين، ومولّدين لتصوّر ثالث.  
> * مقرّرين  
> - عرض التقرير النّهائي ( ذكر أهمّ نتائج الحوار، وتحديد أهمّ الأخطار التي تهدّد الإنسانيّة، وطرق التوقّي  
> منها...)  

**التّقويم**
> - قوّم سير الحصّة باعتماد الآتي من المعايير: (عدالة توزيع الكلمة، حسن التقيّد بالزّمن بالنّسبة إلى كلّ  
> متدخّل، احترام الحقّ في اختلاف الآراء..)  
> - قوّم الحوار الذي دار بينكم باعتماد الآتي من المعايير: ( الحرص على سلامة اللّغة، استجابة الحوار إلى  
> تباين المواقف والآراء، تنوّع الحجج المعتمدة في الحوار...)  
> - قوّم المحتويات، واذكر أهمّ الفوائد المعرفيّة والمنهجيّة والسّلوكيّة التي حصّلتها من التواصل الشفويّ.  

#### 2 – البحث العلميّ والأخلاق (p.244–249)

En exergue, sous l'image d'un cerveau humain, un vers de **أبو العلاء المعرّي** :
> والَّذِي حَارَت البَرِيَّةُ فِيهِ — حَيَوانٌ مُستَحْدَثٌ مِنْ جَمَادِ  

**النصّ المنطلق الأوّل (p.244–245)** · **ماكس بيروتز** · « ضرورة العلم : دراسات في العلم والعلماء », ترجمة وائل أتاسي ود. بسّام معصراني, مراجعة د. عدنان الحمويّ, عالم المعرفة عدد 245, ص ص 5–7.

- **Thèse** : les savants ont changé nos vies plus que les vedettes, les hommes d'État et les généraux ; mais le public n'en connaît que la caricature : « العالم النّاسك المتبلّد الإحساس ».
- **Argument d'autorité, ميداور (Peter Medawar)** :
  > قال: « لقد آن الأوان لكي يتخلّى رجل الشارع عن الاعتقاد المضلّل بأنّ البحث العلميّ عمل تنقصه  
  > حرارة العاطفة والإثارة، ويخلو من مزايا الخيال، وأنّ العالِم رجل منصرف إلى الاكتشاف، لأنّ  
  > البحث العلميّ في أيّ مرحلة من مساره هو مشروع ساحر مثير، بل إنّ الارتقاء في المعرفة الطبيعيّة  
  > يتوقّف قبل كلّ شيء على إيجاد منفذ إلى ما يمكن تخيّله وإن لم يزل غير معروف»  
- **Diversité humaine des savants** : « قدّيسين ودجّالين، ومحاربين ورهبان، وعباقرة وحمقى، ومستبدّين وعبيد، ومحسنين وبؤساء ». Les meilleurs partagent avec les artistes **deux** traits : **الإبداع**, et le don total de soi à leur recherche « بكلّ عزم وإخلاص ».
- **Différence artiste / savant** : l'artiste est borné par ses thèmes et sa culture ; le savant doit « يلتزم بقوانين الطبيعة والحقائق التي يتوصّل إليها زملاؤه ».
- **Deux citations** : **ونستون تشرشل**, cité en substance (« ما معناه ») : « لا حاجة إلى أن تكون مهذّبا في العلم، كلّ ما عليك فيه هو أن تكون على حقّ » ; **نيوتن** : « إنّني لا أترك المسألة تغيب عن عقلي أبدا ».
- **La découverte** : naît du croisement de la connaissance théorique, de l'habileté manuelle, des rencontres, des observations fortuites, de l'humeur et des chocs successifs (« الصّدمات ») ; « قفزة العقل الحاسمة » échappe le plus souvent (« غالبا »).
- **Conclusion, l'image des serres** :
  > إنّ العلم الحقيقيّ يزدهر أكثر ما يزدهر، فيما يشبه البيوت الزّجاجيّة، حيث يمكن لكلّ إنسان  
  > أن يرى ما فيها. أمّا حين تُطلى نوافذها بالسّواد كما في الحروب، فتصبح الغلبة للأعشاب الطفيليّة  
  > الضّارّة، كذلك يكثر المشعوذون والمهووسون حين تكبت الأصوات النّقديّة.  
- **الأعلام (p.245)** :
  > - ماكس بيروتز : هو أحد أبرز علماء بريطانيا. وقد عمل لسنوات عدّة مديرا لقسم البيولوجيا الجزيْئيّة بمجلس  
  > البحوث الطبيّة بجامعة كامبرج. وقد حاز جائزة نوبل في الكيمياء عام 1962 لأبحاثه  
  > واكتشافاته في مجال تركيب «الهيموجلوبين» ووظائفه.  
  > - بيترميداور : عالم حيوان بريطانيّ من أصل لبنانيّ (1987-1915)، وأحد روّاد علم المناعة في العالم، حاز  
  > جائزة نوبل في الطّبّ عام 1960 مشاركة مع (م. بيرنت) تقديرا لبحوثه في زراعة الأعضاء.  

**النصّ المنطلق الثّاني : images et légendes (p.245–246)** : « هيروشيما: وصمة عار في جبين العلم أم في جبين الإنسان ؟ "لقد علّمتهم العلم ولم أعلّمهم الأخلاق" » (245) ; « المنظر بديع ولا شكّ، غير أنّه صورة للموت والدّمار ما صنعها إلاّ جشع الإنسان » ; « المسبر الفضائي "هابل" : العلم يتحدّى المجهول » ; « محطّة الفضاء الدّوليّة : أحلام العيش خارج الأرض » ; « الحامض الرّيبي النّووي (A.D.N) سرّ الإنسان » [sic : l'image montre l'ADN] (246).

**الإعداد (p.247)**
> - ابحث في حياة عظماء الإنسانيّة في مجال البحث العلميّ والتكنولوجيّ عمّا يميّز بحوثهم من إبداع  
> وحياتهم من خصوصيّة.  
> - بيّن- من خلال أمثلة دقيقة- أهميّة البحث العلميّ بالنّسبة إلى الأفراد والمجموعات.  

**التّواصل**
> * بالعودة إلى نصوص الانطلاق ناقش:  
> - الصّورة الحقيقيّة للعَالِمِ.  
> - الصّورة الحقيقيّة للعِلْمِ.  
> * قال أوتوهان- لمّا علم أنّ طلاّبه قد ألقوا القنبلة الذريّة على هيروشيما وناكازاكي اليابانيتين-: ''إنّها  
> غلطتي لقد علّمتهم العلم ولم أعلّمهم الأخلاق''. ما رأيك في هذا الاعتراف؟ هل تجد صورا أخرى من  
> البحوث العلميّة خالفت المقاصد السّاميّة، والمرامي الإنسانيّة؟  
> * ما هي الشّروط الكفيلة بتوجيه البحث العلميّ دائما إلى خير البشريّة؟  

**التّقويم**
> - قوّم مشاركتك في الحصّة باعتماد الآتي من المعايير: ( مدى استغلالك للإعداد المنزلي في بناء تدخّلاتك،  
> طريقة ترتيب حججك، مدى تحكّمك في الزّمن المُتاح لك للحوار، وجاهة اعتراضاتك على المواقف  
> التي خالفت موقفك، مدى استفادتك من العمل الجماعيّ إعدادا وإنجازا...)  
> - قوّم الحوار الذي دار بينكم باعتماد الآتي من المعايير: ( سلامة اللّغة، احترام آداب الحوار، مدى التحكّم  
> في الحيّز الزّمنيّ المخصّص للحوار...)  
> - قوّم المحتويات، واذكر أهمّ فائدة حصّلتها من التواصل الشفويّ.  

**النصّ المنطلق الثّالث (p.248–249)** · en tête, une citation de **جواهر لال نهرو**, « أوّل رئيس وزراء للهند بعد الاستقلال » (dates imprimées « 1964-1889 ») :
> «العلم وحده هو القادر على حلّ مشكلات الجوع والفقر والمرض والجهل والخرافات والعادات والتّقاليد  
> البالية، والثّروات الآيلة إلى النّضوب، والبلدان الغنيّة التي تتضوّر شعوبها جوعا... وهل هناك من يجرؤ على تجاهل  
> العلم؟ فنحن نلتمس العون منه في كلّ أمر... ولا وجود في المستقبل إلاّ للعلم، ولكلّ من يناصر العلم.»  

Puis **ماكس بيروتز**, même ouvrage, عدد 245, ماي 1999, ص ص 9–14.

- **Question de départ** :
  > [...] أحقّا أنّ البحث العلميّ هو أنبل مساعي العقل البشريّ، ومن معينه ينبع تيّار لا ينقطع أبدا من  
  > الاكتشافات الخيّرة، أم أنّه مكنسة ساحرة تهدّدنا جميعا بالفناء؟ وهل أفسد العلم جودة الحياة؟  
- **Arguments pour la science** :
  1. *Les femmes au XIXᵉ siècle* : peu d'instruction, rôle borné aux enfants et au ménage ; beaucoup mouraient de « حمّى النّفاس », aujourd'hui presque oubliée grâce à une hygiène simple ; les ouvrières non mariées n'avaient que le service domestique.
  2. *Une société plus humaine* : le bûcher des sorciers culmine au XVIIᵉ siècle, au temps de **جاليلو** et de **نيوتن** ; en Angleterre, plus de « مئتي نوع من الجرائم » punis de mort ; **صمويل جونسون** emmenait ses amis regarder les fous enchaînés, pour se distraire. Ce qui a changé le regard sur les coupables (« الآثمين ») et les malades mentaux : « تركيبة من العلم والتحرّريّة الإنسانيّة ».
  3. *Un progrès lent et à refaire* :
  > بسجونها ومشافي المجانين فيها قليلة، إلاّ أنّ العلم غيّر مواقفنا من سلوك الإنسان، وأحلّ بالتّدريج الرويّة  
  > والعقل محلّ القسوة والتحامل والخرافة. وقد نما هذا الاتّجاه نموّا بطيئا، جعله في حاجة إلى أن يُنصح به  
  > كلّ جيل جديد، ومن دون ذلك تكون أجسام النّاس وحدها هي التي تنطلق في الصّواريخ، أمّا عقولهم  
  > فترتدّ إلى العصور الوسطى.  
- **Le problème présent** : on s'habitue aux produits de la science en ignorant « قوانين هذا العلم وأخلاق البحث العلميّ ».
- **Objection** (posée en questions) : dépenses croissantes pour des progrès minces, orientés le plus souvent (« في الغالب ») vers des intérêts, parfois (« أحيانا ») fondés sur « المغالطات والسّرقات العلميّة » ; faut-il arrêter la recherche et baisser les impôts ?
- **Réponse par un cas historique : la Chine de « الثّورة الثّقافيّة »** (p.249) : savants astreints à des travaux pénibles, instituts fermés ou paralysés, chercheurs indépendants contraints de publier sans nom d'auteur et d'attribuer leurs succès à la direction du président ماو. L'auteur **n'énonce aucun résultat** : il demande « فماذا كانت النتيجة؟ », puis affirme la nécessité de la science.
- **Conclusion** :
  > مع الطّبيعة وهو المثل الذي صار الآن مثل العديد من الشّبّان في الغرب ؟ إنّ إبقاء النّاس جميعا طاعمين  
  > كاسين، وبصحّة جيّدة، وحماية البلاد من الغزو الأجنبيّ، هما مسألتان لا يمكن أن تُحلاّ من دون العلم،  
  > ومن دون البحث العلميّ، والسّبب في ذلك لا يعود فحسب إلى مواجهة مشكلات جديدة تتطلّب الحلّ  
  > باستمرار، بل لأنّ المعرفة المتوفّرة لا يمكن تطبيقها بوعي وذكاء من دون العلم ، ولا يمكن صياغتها من  
  > دون تدريب علميّ متقدّم، فالعلم وُجد إذن لكي يبقى ولا يمكن أن نرغب في بقائه بعيدا بل يجب  
  > الاستفادة منه إلى أقصى حدّ ممكن.  

**الإعداد (p.249)**
> - ابحث عن بعض المنجزات العلميّة التي غيّرت حياة الإنسان مبيّنا ما صاحبها من جهد لتجاوز الصّعوبات  
> والخيبات.  
> - تصوّر صحبة مجموعة من زملائك في القسم مشهدا مسرحيّا أو لقاء تلفزيّا تُجرون فيه حوارا مع عالم أو  
> مخترع تثيرون من خلاله أهميّة البحث العلميّ وضرورة العلماء.  

**التّواصل**
> * بالعودة إلى النّصّ ناقش:  
> - وظيفة البحث العلميّ.  
> - ضرورة العلم .  
> * في النّص جملة من الرّموز استخرجها وأبد رأيك فيها.  
> * ما رأيك في هذا التّساؤل ''أليس الإعلان عن إيقاف البحث العلميّ وتسيير الأمور بما لدينا من معرفة، هو  
> الأفضل، فنستفيد عندئذ من المال المتوفّر في تخفيض الضرائب؟'' دعّم رأيك بأمثلة محسوسة.  

**التّقويم**
> - قوّم سير هذه الحصّة باعتماد الآتي من المعايير: سير النّقاش، مدى الاستفادة من النصّ المنطلق، طرافة  
> المواقف والحجج...  
> - قوّم اتّجاهات الحوار في الحصّة (المؤيّدون للأطروحة والمعترضون عليها) وأبد رأيك.  
> - ما هي الفائدة أو الفوائد التي خرجت بها من هذه الحصّة؟  

#### 3 – العلم والخرافة (p.250–252)

**النصّ المنطلق** · « الإنسان الحائر بين العلم والخرافة » · **د. عبد المحسن صالح** · عالم المعرفة عدد 235, جويلية 1998, ص ص 7–14 · **p.250–251**.

- **Origine de la خرافة** :
  > مع البيئة الطّبيعيّة التي يعيش فيها... فلقد رأى الإنسان القديم مثلا من ظواهر الطبيعة أمورا حيّرته  
  > أشدّ حيرة، فأثارت مخاوفه، وشحذت خياله، ومن ثَمّ فقد بدأ في استنباط تفسيرات تتلاءم وإدراكه  
  > البدائي أو البسيط، ومن هذه التفسيرات الخاطئة للظواهر الكائنة، نبتت الخرافات، وانتشرت  
  > الأساطير في كلّ المجتمعات.  
- **Exemples** : vents, éclairs, tonnerre, foudre, tremblements de terre effraient l'homme ancien ; ne pouvant en saisir le sens [phrase imprimée « لا يستطيع أن لا يستطيع أن يدرك », sic], il les peuple de légendes.
- **La خرافة moderne** : « فلكلّ عصر خرافاته... ولكلّ بيئة أساطيرها » ; racines anciennes, « نغمة أخرى » ; médias et organes de culture mêlent « الدّجل والشّعوذة » aux sciences modernes.
- **Deux idées de la معجزة** : pour qui y croit, « شيء خارق أو خارج عن المألوف », qui « لا يخضع لقانون » ; l'homme de science, lui, « لا يرتاح… كثيرا » à ces récits (p.250 : garder « كثيرا »).
- **Concession et réponse** :
  > صحيح أنّ العلم تجابهه بعض التحدّيات، وصحيح أنّ هناك ظواهر لم يعرف كلّ أسرارها بعد،  
  > وصحيح أنّنا لم نصل إلى نهاية المعرفة، وأنّ ما لا ندرك سرّه اليوم قد ندركه غدا، فكلّ شيء يتطوّر  
  > ويصقل، والتطوّر يحتاج إلى زمن، وفي كلّ يوم نرى إنجازات علميّة جديدة، ونضيف إلى معارفنا ما  
  > لم تعرفه كلّ الأجيال السّابقة، لكنّ ذلك لا يعني أنّ ما نعجز عن إدراكه الآن، نعيده إلى المعجزة، بل  
  > يعني أنّ الوقت لم يحن بعد لإدراكه، لقصور نسبيّ في مفاهيمنا الحاليّة..  
- **L'exemple développé (p.251)** : l'empereur **قسطنطين الأكبر**, ennemi du christianisme, l'aurait embrassé après avoir vu en **312 م** une croix lumineuse dans le ciel. Explication donnée :
  > فحقيقة هذا الصّليب المضيء المنطلق في السّماء أنّه ظاهرة جويّة تنتج من انعكاس ضوء الشّمس  
  > على''نُدَفِ'' الثلوج المتساقطة من السّحاب تحت ظروف جويّة خاصّة، بحيث يؤدّي هذا الانعكاس  
  > إلى تكوين شريطين ضوئيين متعامدين أمام الشّمس، فيبدوان على هيأة صليب...  
- **Autres exemples** : attribuer des phénomènes naturels à des êtres d'autres planètes ; des récits d'auteurs musulmans sur l'état des palmiers à la mort du Prophète, que l'auteur reproche à leur manque de « الدقّة ».
- **Thèse finale : ce qu'est la science** :
  > إنّهم يحشرون العلم حشرا في هذه الخرافات، ويؤكّدون أنّ العلم قد حقّقها وعجز عن  
  > تفسيرها، واضطرّ مرغما إلى الاعتراف بها وتبنّيها. وكلّ هذه ادّعاءات باطلة... إذ العلم منهج عقليّ  
  > تجريبيّ واضح، لأنّه يستقي قوّته وصموده من خلال النّظم الطبيعيّة والبيولوجيّة والكونيّة التي  
  > يحاول دائما أن يعرف الأسرار الكامنة فيها، ومن خلال هذه المعرفة ندرك أنّ الكون قد جاء بنظم  
  > لا يأتيها الباطل ولا يمكن أن تتخلّلها فوضى، إنّما الفوضى قد تنبع من العقول التي تقفز إلى  
  > الاستنتاجات قفزا، دون تقصّي الأسباب التي تؤدّي إلى مسبّباتها...  

**الأعلام (p.252)** : عبد المحسن صالح, né à بني سويف (مصر), doctorat en 1957 en « علم الكائنات الدّقيقة », professeur à جامعة الاسكندريّة ; plus de 15 livres de vulgarisation et 28 recherches, surtout sur « التلوّث البيئي ».

**الإعداد (p.252)**
> - ابحث في محيطك، أو في ما تروّجه بعض وسائل الإعلام عن جملة من الخرافات والاعتقادات الخاطئة  
> مبيّنا - انطلاقا ممّا علمت أو سألت أو درست- تفاهتها.  
> - وجّه رسالة إلى بعض من يدينون بالخرافة تدعوهم إلى نبذها والإقبال على العلم.  

**التّواصل**
> بالعودة إلى النّصّ ناقش:  
> - دواعي الخرافة بين القديم والحديث.  
> - الصّورة الحقيقيّة للمعجزة.  
> - المنهج العلميّ في مقاومة الخرافات.  

**التّقويم**
> - قوّم مدى اقتناع زملائك بالعلم بديلا عن الخرافة.  
> - قوّم مستوى المشاركة في هذه الحصّة.  
> - قوّم المحتويات واذكر أهمّ فائدة حصّلتها من التواصل الشفويّ.  

### II – حوار الحضارات (p.253–265)

#### 1 – العرب والأمم الأخرى (p.253–254)

Trois textes courts, trois époques :

**(أ) أحمد أمين**, « ضحى الإسلام », ج 1, مطبعة الاعتماد, مصر 1933, ص 265 / 380 : à l'époque abbasside, la vie civilisée a **besoin** de science (finances, médecine) ; d'une science empruntée, les Arabes passent à toutes. Les **المتكلّمون** sont le grand facteur du mélange :
> * وفي الحق إنّ المتكلّمين كانوا أكبر عامل من عوامل المزج بين الثقافات المختلفة من نواح متعدّدة  
> فقد كانوا مضطرّين أن يطّلعوا على الأديان الأخرى من مجوسيّة ويهوديّة ونصرانيّة. وكانت اليهوديّة  
> والنصرانيّة قد تسلحت بالفلسفة اليونانيّة والمنطق اليونانيّ فاضطرّ المتكلّمون أن يتسلّحوا بنفس  
> سلاحهم فكانوا أول من أدخل الفلسفة اليونانية في الإسلام... وكانوا صلة بين الفلسفة اليونانيّة  
> والأدب.  

**(ب) الجاحظ**, « الحيوان », مكتبة مصطفى بابي الحلبي, مصر 1938, ج 1, ص 85 : dette envers les Anciens :
> * ولولا ما أودعت لنا الأوائل في كتبها و خلّدت من عجيب حكمتها و دوّنت من أنواع سيرها  
> حتى شاهدنا بها ما غاب عنّا وفتحنا بها كلّ مستغلق كان علينا، فجمعنا إلى قليلنا كثيرهم وأدركنا  
> ما لم نكن ندركه إلا بهم، لما حَسُنَ حظّنا من الحكمة ولضعف سببنا إلى المعرفة.  

**(ج) أبو حيّان التوحيدي**, « الإمتاع والمؤانسة », ج 1, دار مكتبة الحياة, بيروت د.ت, ص 73 : ni le Persan ni l'Arabe ne reconnaît d'instinct le mérite de l'autre ; mais :
> والفائل والنظر في الأوّل والآخر. وإذا وقف الأمر على هذا فلكلّ أمّة فضائل ورذائل، ولكلّ قوم  
> محاسن و مساوٍ، ولكلّ طائفة من الناس في صناعتها وحلّها وعقدها كمال وتقصير وهذا يقضي بأن  
> الخيرات والفضائل والشرور والنقائص مفاضة على جميع الخلق مفضوضة بين كلّهم''  

**الإعداد (p.254)**
> - ابحث في مراجعك عن دلالات الكلمات الآتية: حضارة ، ثقافة ، حوار.  
> - أعدّ مع أصحابك بحثا حول :  
> - أهمّ مميزات الحضارات الهنديّة و الفارسيّة و اليونانيّة قديما.  
> - أسماء مفكّرين و أدباء وعلماء عرب تفاعلوا مع هذه الحضارات وتأثّروا بها .  

**التّواصل**
> من محاور التواصل انطلاقا من السند ومن البحث :  
> - مجالات التفاعل بين العرب قديما وغيرهم من الأمم.  
> - مواقف بعض المفكّرين العرب من الحضارات الأخرى.  
> - شروط التفاعل الإيجابيّ بين الحضارات.  

**التّقويم**
> - قوّم البحث الذي عرضه أصحابك ( محتواه، منهجه، طريقة العرض...)  
> - قوّم مشاركة أصحابك في الحوار ( سلامة اللغة، آداب الحوار، تنظيمه..)  

#### 2 – الحضارة الإسلاميّة حضارة متفتّحة (p.255–256)

**محمد عابد الجابري** · « حوار الحضارات: أيّة مصداقية في عالم يحكمه صراع المصالح » · مجلة فكر ونقد, السنة 5, العدد 44, ديسمبر 2001 · **p.255**.

- **Thèse** :
  > الواقع أنّه لا أحد، لا في الغرب ولا في الشرق، يستطيع أن يدّعي أنّ الحضارة الإسلاميّة  
  > حضارة منغلقة تنحو نحو الصّراع وترفض الأخذ والعطاء وتغلق باب الحوار. فالحضارة الإسلاميّة  
  > كانت منذ قيامها وما زالت ملتقى حضارات و ثقافات ونظم قيم. الجميع يعرف أنّ الحضارة العربيّة  
- **Argument 1, l'histoire** : née bédouine en Arabie, elle adopte au contact de la Perse presque tous ses traits : table, vêtement, vie familiale, lettres, arts, organisation sociale, gouvernement.
- **Argument 2, l'autorité d'ابن خلدون** : l'imitation n'est pas à sens unique ; à côté de « تقليد المغلوب للغالب », il y a « تقليد الغالب للمغلوب » : les Arabes vainqueurs imitant les Perses vaincus.
- **Argument 3, la concurrence culturelle** : Arabes et Perses (d'où « حركة الشعوبيّة »), puis partisans de la culture grecque contre partisans de la persane, puis défenseurs de la culture arabe et islamique, « مع الاعتراف للحضارات الأخرى بفضلها ». Résultat : « النسبية في التفكير الحضاريّ » et recul du « التمركز حول الذّات ».
- **Argument 4, l'Occident le sait** :
  > هذا الطابع التعدّدي الحواريّ الّذي تتميّز به الحضارة العربيّة الإسلاميّة معروف لدى الغرب،  
  > يعرفونه من خلال دراستهم لتاريخهم: هم يعرفون أنّ الحضارة اليونانيّة قد انتقلت إليهم عبر الحضارة  
  > العربيّة الإسلاميّة وأنّ معرفتهم بالحضارة الفارسيّة والهنديّة تدين بالكثير للعرب والمسلمين.  

**الأعلام (p.256)** : محمد عابد الجابري, « مفكر وباحث معاصر », né au Maroc en 1936, doctorat d'État en philosophie ; travaux sur le تراث, la pensée et la politique : تكوين العقل العربي · نحن والتراث · إشكاليات الفكر العربي المعاصر · حوار المشرق والمغرب.

**الإعداد (p.256)**
> - ابحث في مراجعك عن أمثلة دقيقة تبيّن تأثّر الحضارة العربيّة قديما بالحضارة الفارسيّة في مختلف المجالات  
> (السياسة، الثقافة، العلوم...)  
> - ابحث عن حجج تدعم أطروحة الكاتب.  

**التّواصل**
> ناقش مع أصدقائك مستندا إلى النصّ:  
> - مجالات التفاعل والحوار بين الحضارة العربيّة الإسلاميّة وغيرها من الحضارات قديما.  
> - أهميّة الحوار الحضاريّ وإيجابيّاته.  
> - دواعي التذكير بمقوّمات الحضارة الإسلامية وخصائصهما.  

**التّقويم**
> - قوّم مشاركتك في الحوار.  
> - قوّم مشاركة أصحابك في الحوار.  
> - ما الفوائد التي حصلت لك بعد النقاش؟  

« وخصائصهما » : imprimé ainsi [sic]. De même « غالبيّة العلماء والتكنولوجيّون » et « أعمال التجارة » (pour النجارة) p.239, « كآبن خلدون » p.255 [sic].

#### 3 – صورة أوروبا في أدب الرّحلة (p.257–260)

**محمد القاضي / عبد الله صولة** · « الفكر الإصلاحي عند العرب في عصر النهضة », دار الجنوب للنشر 1992, ص 39–50 · **p.257–259** (p.258 : photo, « برج إيفيل بباريس »).

- **Définition de la civilisation** : « كلّ متماسك ومنظومة قوامها التفاعل بين جانبيها الماديّ والمعنويّ » : côté matériel (économie, urbanisme, science), côté moral (politique, éducation, valeurs spirituelles et morales).
- **« صدمة الحداثة »** : découverte soudaine de l'Occident ; d'abord vécue par les voyageurs réformateurs ; d'où une abondante **أدب الرحلة** moderne, distincte de l'ancienne parce qu'elle est « أدب مُشْكِليّ » : un monde avancé qui éblouit, mais « آخر » au regard de la religion.
- **Auteurs cités** : الطهطاوي، الشّدياق، أحمد زكي باشا، محمّد السّنوسي، بيرم الخامس. **Deux œuvres étudiées** : « تخليص الابريز إلى تلخيص باريز » (رفاعة رافع الطهطاوي) et « صفوة الاعتبار بمستودع الأمصار والأقطار » (محمد بيرم الخامس).

| « صورة أوروبا الباهرة » (p.257–258) | « صورة أوروبا المنفّرة » (p.259 ; titre imprimé « المُنَفرة » [sic]) |
|---|---|
| Surtout l'aspect **matériel** | Mesure de l'Europe au « المثال الإسلاميّ » (قرآن، سنّة، فقه) |
| **Organisation politique** : éblouissement, dû peut-être (« ولعلّه ») au « حكم مطلق وغطرسة » des pays musulmans | **المعتقد الدينيّ** : pour الطهطاوي, « بلاد كفر » ; malgré leur science, « لم يهتدوا إلى الطريق المستقيم » |
| **Économie** : routes, chemins de fer, poste, téléphone ; « أوروبا كلّها كأنّها بلد واحد في سهولة الانتقال والسّرعة » | **السلوك الأخلاقيّ** : la femme et la table ; « ومن خصالهم الرديئة قلّة عفاف كثير من نسائهم » (الطهطاوي) |
| **Sciences et inventions**, institutions savantes ; **industrie** : بيرم signale le début de la « مجتمع الاستهلاك » | « مشحونة بكثير من الفواحش والبدع و الضلالات » (الطهطاوي) |
| بيرم : « باريس وما أدراك ما باريس، هي نزهة الدّنيا وبستان العالم الأرضيّ وأعجوبة الزّمان » | |

- **Jugement critique des deux auteurs de l'étude** :
  > وعلى هذا النّحو يتّضح لنا أنّ موقف الرجلين من أوروبّا قائم على الازدواج و التأرجح بين  
  > الإعجاب والنفور. ولعلّ ذلك ناشئ أصلا عن الانتقائيّة التي حكمت تفكيرهما و جعلتهما يفصلان  
  > أحيانا بين ظواهر يصعب الفصل بينهما. فهذا العقل المعتقد ''في التحسين والتقبيح'' والمؤدّي إلى  
  > الإيمان بتفويق العالم على النّبي وإنكار القضاء والقدر، هذا العقل الذي يدين نتائجه الاعتقاديّة  
  > والأخلاقيّة كل من الرّجلين، إنما هو نفسه العقل الذي شرّع القوانين السياسية وأفاض بالعلم  
  > والمخترعات والمنجزات الاقتصاديّة والطبّية على أوروبّا.  
  > لقد أدرك الرجلان الصّلة القائمة بين القوانين الوضعية من تقييد للحكم وإطلاق للحريّة  
  > الشخصيّة وإقرار للمساواة وبين ما أحرزته أوروبا من تقدّم ماديّ وعلميّ. إلاّ أنّهما لم ينتبها إلى ما  
  > بين التحرّر السياسيّ والتحرّر الأخلاقيّ من روابط. لهذا وجدنا حيرة باهظة في الحكم على هذه  
  > المدنيّة الغربيّة عبّر عنها الطهطاوي بقوله في باريس:  
- **Les deux vers de الطهطاوي** (p.259) :
  > ''أيُوجَدُ مِثْلُ باريسٍ ديَارٌ — شُمُوسُ العِلْم فِيهَا لاَ تَغِيبُ  
  > وَ لَيْلُ الكُفْرِ لَيْسَ لَهُ صَبَاحٌ — أَما هَذَا وَحقِّكُمُ عَجِيبُ؟''  
- **Conclusion** :
  > إنّنا لنجد في هذين البيتين صورة واضحة بيّنة للتّفكير العربيّ في عصر النهضة من حيث موقفه  
  > من الغرب، إذ يتوخّى كثير من المفكّرين الازدواجيّة نفسها التي تقوم على التّوفيق و المصالحة.  

**الإعداد (p.260)**
> - ابحث في مراجعك عن تعريف برفاعة رافع الطهطاوي ومحمد بيرم الخامس.  
> - أعدّ مع رفاقك مشهدا مسرحيّا مستوحى من النصّ يكون بطله الطهطاوي ومحمد بيرم الخامس يتحاوران  
> فيه حول أوروبا وكيفية التعامل مع حضارة الغرب.  

**التّواصل**
> من محاور النقاش :  
> - مفهوم الحضارة ومقوّماتها  
> - دواعي الإعجاب بحضارة الغرب لدى مفكرّي النّهضة.  
> - دواعي النّفور من حضارة الغرب لديهم.  
> - ازدواجية موقف مفكري النهضة و نقاط الضعف في هذا الموقف.  

**التّقويم**
> - قوّم المشهد المسرحي المستوحى من النصّ. (طريقة العرض و التشخيص سلامة اللغة- صلة المشهد بنصّ  
> السند- حسن توظيف الفضاء ...  
> - أبد رأيك في أهمّ المواقف المعروضة في الحوار.  

#### 4 – الحوار والمعرفة (p.261–263)

**المنجي بوسنينة** · « حوار الحضارات والتضامن الدّولي » · أعمال الندوة الفكرية العالمية, جمعية البرلمانيين التونسيين, تونس 2002, ص 227–229 · **p.261–262**.

- **Thèse** :
  > * إن المعرفة أوّل شروط سلامة العلاقة بالذات والآخر، وأول مقتضيات كلّ حوار ممكن، وهو  
  > ما يستدعي، أول ما يستدعي نظاما تربويّا محكم الأسس، مفتوح الآفاق، لا تنفصل فيه التربيّة على  
  > الاعتزاز بالنفس و الولاء للوطن عن التربية على إرادة الالتحام بالقيم الكونيّة، ولا تنمية الذات عن  
  > المشاركة في تحقيق أحلام الإنسانيّة، في أن يكون غدها أفضل من يومها، فلا استبداد بالرأي ولا ادّعاء  
  > للفوز بالحقيقة المطلقة، وإنّما هو الاعتدال في الحكم، والوسطيّة في الاعتقاد والتسامح فيما يختلف  
  > فيه البشر، والأخذ بما يجمعون عليه، في غير تضحية بالمبادئ ولا تفريط في المصالح.  
- **Quatre manques à combler** :
  1. *اللّغات الأجنبيّة* : les négliger prive des civilisations, lettres et valeurs d'autrui et de la pensée moderne.
  2. *الترجمة* : nous traduisons par an environ « خُمُسَ » de ce que traduit la seule Grèce (affirmé) ; depuis l'époque abbasside, à peine plus que l'Espagne en **un an**, chiffre donné, lui seul, sous réserve : « إذا صحّت بعض التقييمات ».
  3. *معرفة الأديان الأخرى* : ne pas mêler « الالتزام الإيمانيّ و المقاربة العلميّة » :
  > غير حكم مسبق لهم أو عليهم. فمركزيّة الأنا متى سيطرت على الأذهان تصبح عائقا معرفيّا عندنا  
  > كما عند غيرنا، وهو عائق يحول دون الفهم والتفاهم معا، ويمنع معرفة الأشياء و الاعتراف بالآخر  
  > في وقت واحد.  
  4. *نقد الذات* :
  > * إنّ جهلنا بالآخر أعمق في بعض الحالات من جهل الآخر بنا. و لعلّ شرّ ما يمكن أن يصيب  
  > الأمم أن تغرق في الجهل بذاتها و بغيرها و في رضى عن النفس يمنع بدوره النقد الذاتيّ، لذلك كان  
  > من أوكد واجباتنا اليوم مراجعة النفس حتّى نحزم أمرنا، عسانا نهتدي إلى سبيل النجاة، ولا سيّما  
  > أنّ ما ينتظرنا قد يكون أشدّ مرارة ممّا شهدنا. فنقد الذّات هو المدخل لنقد الآخرين.  
- **L'image dans les médias (p.262)** : certains des nôtres nourrissent le cliché du « المتخلّف و المسلم المنغلق », puis de l'Arabe musulman « المتآمر على أمن الآمنين » ; la machine médiatique et cinématographique qui a servi contre « المعسكر الشرقيّ » se tournera bientôt, « إن لم تكن قد شرعت بعد », contre Arabes et Musulmans (pronostic de l'auteur).

**الإعداد (p.262)**
> - ابحث عن صور و مقالات تجلو صورة العربي في وسائل الإعلام الغربية (الصحف- المجلات - البرامج  
> التلفزية - الانترنيت)  
> - قارن بين هذه الصورة وما جاء في نص الانطلاق.  

**التّواصل**
> ناقش مع زملائك :  
> - عوائق الحوار بين الحضارات.  
> - مقوّمات الحوار بين الحضارات وشروطه.  
> - صورة العربي في وسائل الإعلام الغربية: خصائصها ودلالاتها.  

**التّقويم**
> - قوّم مشاركتك في الحوار.  
> - قوّم طريقة المشاركة في الحوار (اللغة - آداب الحوار - التخطيط والتنظيم ..)  
> - ما الفوائد التي حصّلتها من هذا التواصل الشفوي؟  

**Images (p.263)** : « الحوار والهيمنة » : « قبيلة بدائيّة في غابات الأمازون ومع ذلك فقد غزتها حضارة الغرب » (l'adulte porte un t-shirt de marque américaine) ; lutteurs de sumo et scène de théâtre asiatique : « هل تكون الرّياضة والفنون مدخلا لحوار الحضارات ؟ ».

#### 5 – حوار الحضارات وتوازن المصالح (p.264–265)

**محمد عابد الجابري** · même article (مجلة فكر ونقد, العدد 44, ديسمبر 2001) · **p.264**.

- **Thèse** : « حوار الحضارات » est un slogan qui « يمكن أن يكون غير بريء » (possibilité) et qui est « في جميع الأحوال مفعم بالغموض والالتباس » (constat) ; il faut nommer les choses : l'essentiel, ce sont **المصالح**.
- **Argument 1, des intérêts imbriqués** : pétrole et marché arabe pour l'Occident ; mais le pétrole, les minerais, le phosphate et les fruits ne valent rien sans acheteur occidental ; s'y ajoutent tourisme et envois des émigrés.
- **Argument 2, l'analogie du maître et de l'esclave** :
  > * والمشكلة الحقيقية القائمة بين الغرب وأقطار العالم الثالث هي عدم التوازن في تبادل المصالح.  
  > ذلك أنّ العلاقة القائمة الآن بين الغرب من جهة والعرب والمسلمين والعالم الثالث كلّه من جهة  
  > أخرى هي من جنس علاقة السيّد بالعبد: السيّد يستغلّ العبد وهو يحتاج إليه إذ يتوقّف عليه كثير من  
  > شؤونه، والعبد يعاني من السيّد ولكنّه هو الآخر محتاج إليه. وبما أنّ تغيير هذه العلاقة لم يعد ممكنا عن  
- **La voie proposée** :
  > والتمويه فضلا عن وسائل الدّمار فإنّ ما تسمح به الظروف الآن هو العمل على تحقيق نوع من  
  > ''توازن المصالح'' يحدّ من هيمنة ''السيّد'' وغلوائه، وذلك باللجوء إلى أسلوب في النضال من النوع  
  > الذي تمارسه ''نقابات العمال''. وهذا النوع من النضال يتطلّب قيام تضامن بين دول العالم الثالث،  
  > أو بين مجموعاته الإقليمية.  
- **Le côté culturel** : langues et culture de l'Occident sont dans nos écoles ; l'inverse n'est pas vrai :
  > وجامعاتنا. فلماذا لا يكون هناك حضور مماثل أو مقارب للغتنا وثقافتنا في مدارس الغرب وجامعاته؟  
  > إنّه إذا حدث هذا أمكن تدشين عهد جديد فعلا من ''حوار الحضارات''، الحوار الّذي سيتعرف من  
  > خلاله كل طرف على حقيقة صورة الآخر. والغريب في الأمر عندنا أن كثيرا من مثقّفينا الّذين لهم  
  > اتّصال ووصال مع الثقافة الغربيّة لا يفتأون ينادون ب ''ضرورة معرفة الآخر'' الغرب! حبّذا لو اتّجهوا  
  > الآن إلى الغرب نفسه ينادون فيه بضرورة معرفة ''الآخر'' العربيّ والمسلم على حقيقته لا كما تقدّمه  
  > لهم وسائل الإعلام التي توجّهها جهات مغرضة.  
- **Conclusion** :
  > * إذن لنختم بالقول: يجب النضال من أجل توازن المصالح، في الاقتصاد والتجارة كما في  
  > اللّغات والثقافات.  

**Images (p.265)** : السّاحة الحمراء بموسكو · أهرام الجيزة بمصر · ساعة بيڤ بان بلندن [sic] · تمثال الحريّة بنيويورك · سور الصّين العظيم.

**الإعداد (p.265)**
> - ارسم صورة مستوحاة من النصّ عن علاقة الغرب بالعالم الثالث.  
> - يمكن التوزع إلى فرق حسب موقفها من أطروحة الكاتب:  
> * فريق يؤيّد جلّ مواقف الكاتب.  
> * فريق يعارض جلّ مواقف الكاتب.  
> * فريق يختلف مع الكاتب جزئيا.  
> - يختار كل فريق ما يراه مناسبا من الحجج لدعم موقفه.  

**التّواصل**
> من محاور النقاش:  
> - مفهوم «حوار الحضارات» بين الوضوح والغموض  
> - دواعي الحوار بين الغرب وأقطار العالم الثالث.  
> - واقع العلاقة بين العرب والغرب و آفاقها.  
> - الدعوة إلى توازن المصالح كبديل لحوار الحضارات.  

**التّقويم**
> - قوّم سير الدرس (التمشيات المعتمدة للتواصل)  
> - قوّم عمل كلّ فريق ومدى نجاحه في الدفاع عن موقفه.  
> - قوّم الفوائد الحاصلة.  

### Méthode de l'échange oral, telle que les consignes la donnent

- **Avant (الإعداد)** : choisir dans le texte et classer en **tableau** (إيجابيّات / سلبيّات / ما يؤلّف بينها), p.243 ; chercher des **exemples précis** (p.247, 256) et des حجج pour la thèse de l'auteur (p.256) ; définir les mots-clés (p.254) ; écrire une lettre ou monter une scène, un entretien (p.249, 252, 260) ; comparer un corpus au texte (p.262) ; **se répartir en équipes** : pour, contre, en partie d'accord (p.265).
- **Pendant (التّواصل)** : quatre équipes (متحمّسون، ناقدون، موفّقون ومولّدون لتصوّر ثالث، مقرّرون) et un **rapport final** (p.243) ; discuter une phrase-choc (p.247) ou une question-objection (p.249), exemples à l'appui.
- **Après (التّقويم)** :

| Domaine | Critères imprimés | p. |
|---|---|---|
| **التّنظيم** | عدالة توزيع الكلمة · حسن التقيّد بالزّمن · التحكّم في الحيّز الزّمنيّ · التخطيط والتنظيم · سير النّقاش | 243, 247, 249, 262 |
| **آداب الحوار** | احترام الحقّ في اختلاف الآراء · احترام آداب الحوار | 243, 247, 254, 262 |
| **الحجاج** | استجابة الحوار إلى تباين المواقف · تنوّع الحجج · طريقة ترتيب الحجج · وجاهة الاعتراضات · طرافة المواقف والحجج · النجاح في الدفاع عن الموقف | 243, 247, 249, 265 |
| **اللّغة** | الحرص على سلامة اللّغة | 243, 247, 254, 260, 262 |
| **الإعداد والعمل الجماعيّ** | استغلال الإعداد المنزليّ · الاستفادة من العمل الجماعيّ · محتوى البحث ومنهجه وطريقة عرضه · الاستفادة من النصّ المنطلق | 247, 249, 254 |
| **المشهد المسرحيّ** | طريقة العرض و التشخيص · صلة المشهد بنصّ السند · حسن توظيف الفضاء | 260 |
| **الفوائد** | المعرفيّة والمنهجيّة والسّلوكيّة | 243 et toutes les séances |

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **الآلة والإنسان** : bienfaits, dangers, dépassement (p.239–243).
  2. **صورة العالِم والإبداع العلميّ** (p.244–245).
  3. **ضرورة العلم وأخلاق البحث** : questions, preuves, objection (p.247–249).
  4. **العلم والخرافة** : origine, معجزة, méthode expérimentale (p.250–252).
  5. **التفاعل الحضاريّ قديما** : المتكلّمون, الجاحظ, التوحيدي, ابن خلدون (p.253–256).
  6. **ازدواجيّة الموقف من الغرب** : الباهرة / المنفّرة (p.257–260).
  7. **شروط الحوار وعوائقه** : معرفة الذات والآخر, توازن المصالح (p.261–265).
  8. **إدارة الحوار وتقويمه** : équipes, حجج, critères (p.243, 247, 249, 254, 265).
- **Concepts / notions** : الاغتراب · العمل المتسلسل · التكنولوجيا البديلة / الملائمة · الوقود الأحفوري · الاحتباس الحراريّ · الإبداع · التحرّريّة الإنسانيّة · أخلاق البحث العلميّ · الخرافة / الأسطورة / المعجزة · المنهج العقليّ التجريبيّ · الشعوبيّة · النسبية / التمركز حول الذّات · تقليد الغالب للمغلوب · صدمة الحداثة · أدب الرّحلة · الازدواجيّة · الانتقائيّة · الآخر · مركزيّة الأنا · نقد الذات · الهيمنة · توازن المصالح.
- **Vocabulaire officiel** : النصّ المنطلق، السّند، الأعلام ؛ الإعداد، التّواصل، التّقويم ؛ محاور النقاش، أطروحة، المؤيّدون والمعترضون، حجّة، اعتراض، وجاهة ؛ فريق، مقرّر، التقرير النّهائي ؛ معيار، سير الحصّة، التمشيات ؛ مشهد مسرحيّ، لقاء تلفزيّ، التشخيص.
- **Textes & exemples types** : argument chiffré, la machine à écrire (7 آلاف / 146 ألفا) ; exemple qui réfute, le meuble et le biscuit ; image argumentative, les serres (بيروتز) ; objection puis réponse par un cas historique, la Chine ; récit démonté par l'explication, la croix de 312 ; autorité, ابن خلدون ; antithèse, الباهرة / المنفّرة ; analogie, السيّد والعبد ; concession, « صحيح أنّ... لكنّ... » (p.250–251).
- **Bornes de scope** :
  - ✅ **INCLUS** : les huit séances, leurs textes (thèse, arguments, exemples, sources), les légendes d'images, toutes les consignes et les critères d'évaluation.
  - ⛔ **EXCLU** :
    - toute « bonne réponse » d'opinion sur la technique, l'Occident ou le dialogue : ce sont des positions à défendre ;
    - toute règle d'oral **non écrite** dans le manuel présentée comme officielle ; une production orale notée automatiquement ;
    - les jugements d'auteurs donnés comme des faits : propos de الطهطاوي sur les Européens et leurs femmes (p.259), pronostic sur les médias (p.262), chiffres de traduction (p.261), chiffres d'emploi (p.239) ; toujours « selon l'auteur » ;
    - tout item qui mette en cause une croyance religieuse (p.250–251) : s'en tenir à l'argumentation du texte ;
    - l'actualité scientifique postérieure au manuel (réseaux sociaux, intelligence artificielle...) ;
    - coquilles à ne pas transformer en item : « لا يستطيع أن لا يستطيع » (p.250) · « الحامض الرّيبي النّووي (A.D.N) » (p.246) · « خصائصهما » (p.256) · « موجّهه » (p.248).

## C13 Chapitre 13 — ورقات لغويّة (2) : دلالات الصيغ الصرفيّة (`13-waraqat-lughawiya-2`, tome 2, p.266–283, transcrit à profondeur de génération)

Section de langue qui ferme le tome 2 : **18 pages imprimées**, garde p.266 et trois leçons de **صرف** (p.267–283). Chaque point suit les trois rubriques fixes : **تذكّر واعرف** (règle et exemples), **لاحظ واستنتج** (observation sur un texte), **حلّل وطبّق** (exercices, imprimé « حللّ وطبّق »). Toutes les pages ont été contrôlées à l'image ; règles, tableaux, exemples et consignes sont donnés **en entier**. Le manuel n'imprime **aucun corrigé**.

**Titre et volets : l'écart garde / فهرس est levé.** La garde p.266 porte **les deux titres** : « ورقات لغويّة » (titre de section) puis « دلالات الصيغ الصرفيّة » (titre de l'unité). Les trois volets de la garde et les trois lignes du فهرس (p.287) désignent les **mêmes** leçons, sous deux libellés ; les titres imprimés dans le corps sont ceux du فهرس.

| Volet, page de garde (p.266) | فهرس (p.287) et corps du chapitre | Sous-points du corps | ص |
|---|---|---|---|
| الجذر والصيغ والأوزان | 1 - الجذر والصيغة والوزن | 1-1 الجذر · 2-1 الوزن (الميزان) · 3-1 الصيغة | 267–269 |
| صيغ الأفعال المزيدة | 2 - الأفعال المزيدة (الصيغ المزيدة) | معاني الأوزان · جدول تأليفي لمعاني المزيد | 270–274 |
| دلالات بعض الصيغ | 3 - أهمّ الأسماء المشتقّة | 1-3 صيغ المبالغة · 2-3 اسم التّفضيل · 3-3 الصفة المشبّهة · 3-4 النّسبة · 5-3 المصدر الصّناعي · 3-6 التصغير | 275–283 |

- **Montage (fidèle au manuel)** :

### 1 – الجذر والصيغة والوزن (p.267–269)

#### 1-1 الجذر (p.267)

**تذكّر واعرف**
> - (ش) و(ع) و(ر) يمكن أن نشتقّ من هذه الحروف مجموعة من الكلمات منها: شَعُر، شاعِرٌ، شُعورٌ،  
> شاعريّ، شَعْرٌ، شُوَيْعِرٌ، شَعِير... ممّا يفسّر ما تسمح به الحروف الأصول من اختزال، وما تؤكّده طاقة  
> الاشتقاق من توسّع... بل إنّنا لو قلّبنا تلك الحروف لعثرنا على كلمات أخرى مثل: شَرْعٌ، وشَارِعٌ...  
> - «شاعر، شارع، عارش، راعش» : تشترك الكلمات السّابقة في نوع الحروف وعددها لكنّ معنى  
> هذه الكلمات مختلف، وأهمّ سبب يجعلها مختلفة هو ترتيب تلك الحروف الأصول.: (ش،ع،ر)، (ش،ر،ع)،  
> (ع،ر،ش)، (ر،ع،ش) ممّا يجعلها كلمات من جذور مختلفة.  
> - «شاعر، أشعار، شعار» : كلمات تشترك في الحروف الأصول وفي ترتيبها :(ش، ع، ر). ممّا يجعلها كلمات  
> من جذر واحد (ش،ع،ر). تسمّى الحروف المكوّنة للكلمات السّابقة جذرا.  
> الجذر هو الأصل الذي نشتقّ منه الكلمة.  
> يُكتَبُ الجذر حروفا منفصلة دون حركات ( أو حروفا وليس أصواتا) فجذر ثِقَة مثلا (و،ث،ق).  
> يلازم معنى الجذر جميع الكلمات التي تشتقّ منه مثل معنى الشّعور في شاعر وشعور ، ومعاني  
> الجذور تتحدّد بالمواضعة.  

Les trois dernières règles (« يُكتَبُ الجذر... », « يلازم معنى الجذر... », « ومعاني الجذور تتحدّد بالمواضعة ») sont précédées d'une flèche ←.

**لاحظ واستنتج**
> قال يوسف الشّاروني في «شكوى الموظّف الفصيح» :  
> «مِنْ مَظاهرِ التقّدّمِ أنْ تكونَ مصْلحةُ الفرْدِ جُزْءًا مِنْ مَصْلحةِ المجموعةِ وألاّ تُخالفَ مصلحةُ المَجْمُوعَةِ  
> مصلحةَ الفرْدِ. فكلّما اتّسعتْ الهوّةُ بين المصلحتيْنِ تخلّفَ المُجْتمَعُ ودَبّ الوهنُ في مفاصلِه. فلا تتغَلْغَلُ  
> الانحرافاتُ إلاّ حين يضعُ الفرْدُ مصالحَه الضيّقةَ فوْقَ مصالحِ المجْمُوعَةِ. ويتجلّى هذا الانْفصامُ أكثرَ ما  
> يتجلّى في عدمِ احترامِ القوانين وإرادةِ الخروجِ عليها. فهذا لممّا يُفْضي إلى سيادةِ قانونِ الغابِ...»  
> نلاحظ انطلاقا من النّصّ أنّ :  
> - الجذور تختلف وتتعدّد باختلاف نوع الحروف الأصول التي تكوّنها : جذر سالم : [ مظاهر  
> (ظ،ه،ر)..] وجذر غير سالم (مضعّف[(د،ب،ب)] ، و(مهموز[(ج،ز،ء)]، ومعتلّ[(ج،ل،و)])،  
> وعددها: جذور ثلاثيّة (و، ض،ع)؛ وجذور رباعيّة (غ، ل،غ،ل).  
> - قد لا يبرز في الصّيغ الفعليّة المشتقّة من جذور معتلّة حرفا العلّة (و،ي)، ولمعرفة الجذر يمكن العودة  
> إلى المضارع : قال - يقُولُ (ق،و،ل)؛ سرت - أسِيرُ(س،ي،ر)؛ أو المصدر: ( خاف يخاف،  
> خوْفًا)...  

- **Synthèse de la typologie (p.267)** :

| المعيار | النّوع | مثال الكتاب |
|---|---|---|
| نوع الحروف | جذر سالم | مظاهر (ظ،ه،ر) |
| | جذر غير سالم : مضعّف | (د،ب،ب) |
| | جذر غير سالم : مهموز | (ج،ز،ء) |
| | جذر غير سالم : معتلّ | (ج،ل،و) |
| عدد الحروف | ثلاثيّ | (و،ض،ع) |
| | رباعيّ | (غ،ل،غ،ل) |

**حلّل وطبّق**
> - اذكر جذور الكلمات المسطّرة التاليّة ونوعها: ازدان، «كاد دمنة لشتربة عند الأسدس، كاد القطار  
> يصل..، دعة، صلة، انتعاشة، انتثر، اندثر.  
> - استخرج من نصّ يوسف الشاروني- المذكور في [شكوى الموظّف الفصيح] - الجذور المعتلّة، وبوّبها  
> بحسب حرفي العلّة، وحاول أن تشتقّ منها كلمات أخرى.  

Mots **soulignés** (relevé à l'image) : **ازدان · كاد · كاد · القطار · يصل · دعة · صلة · انتعاشة · انتثر · اندثر**. « الأسدس » est imprimé ainsi [sic].

#### 2-1 الوزن (الميزان) (p.268)

**تذكّر واعرف**
> - تكوّن الحروف والحركات حين تتركّب في ما بينها مقاطع صوتيّة [ المقاطع الأساسيّة في اللّغة العربيّة ثلاثة:  
> [حرف + حركة قصيرة (كَ) ] / [حرف+ حركة طويلة: (لا)] / [ حرف + حركة قصيرة + حرف: (لمْ)].  

Sous les trois exemples, le manuel place les signes des syllabes : **V** sous (كَ), **–** sous (لا), **–** sous (لمْ).

> - تكوّن مجموعة من المقاطع مرتّبة ترتيبا ثابتا الوزن الذي توزن به الأفعال والأسماء: فاعَلَ (صالح، راجع،  
> سامَح..)، فَاعِلٌ ( صالِحٌ، راجِعٌ، سامِحٌ..)...  
> - تسمّى الحروف التي توزن بها الكلمات الميزان الصرفيّ، وهي ف (فاء الكلمة)، ع (عين الكلمة)، ل (لام  
> الكلمة) :  

Le schéma aligne chaque lettre du mot sur celle du ميزان, séparées par des traits verticaux :

| | | | | | |
|---|---|---|---|---|---|
| **انتثر** | ا | نـ | ـتـ | ـثـ | ـر |
| **افتعل** | ا | فـ | ـتـ | ـعـ | ـل |

| | | | |
|---|---|---|---|
| **نثر** | نـ | ـثـ | ـر |
| **فعل** | فـ | ـعـ | ـل |

**لاحظ واستنتج**
> قال جبران في «دمعة وابتسامة»:  
> «ما أكملكِ أيّتها الأرضُ وما أسناكِ. لقد سرْتُ في سُهولكِ وصعدتُ على جبالك، وهبطتُ إلى أوديتك،  
> وتسلّقتُ صخورَك، ودخلتُ كهوفَك فعرفت حِلْمَكِ في السّهلِ، وأنفَتك على الجبل، وهدوءَكِ في الوادي،  
> وعزْمَكِ في الصّخِر، وتكتّمَكِ في الكهْفِ...»  
> نلاحظ انطلاقا من النّصّ أنّ :  
> - الأوزانَ تختلف وتتعدّد باختلاف المقاطع ونوع حركاتها وعددها ( سُهول، جبال، أودية، سهل، جبل،  
> الوادي...).  
> - تجتمع الكلمات [ الأفعال + الأسماء] في مجموعات، تشترك في ما بينها في الأوزان : [سهول،  
> صخور، كهوف.. تشترك في وزن فُعُولٌ / سهْلُ- صخْرٌ- كَهْفٌ تشترك في وزن فَعْلٌ ..]  
> - في اللّغة العربيّة أوزان عديدة، وتختصّ بعض الأوزان بالمشتقّات الإسميّة مثل: [ « فِعْلٌ: حِلْمٌ « للدّلالة  
> عادة على المصْدر... ]، في حين يختصّ بعضُها الآخر بالمشتقّات الفعليّة مثل : [« فعَلَ : دخَل، فعِل:  
> صعِد- تفعّل : تسلّق...]  

**حلّل وطبّق**
> - قّدم لكلّ كلمة من الكلمات التالية ثلاث كلمات تشترك معها في الوزن:  
> الأرض- أسناك- قال- سِرْتُ- الوادي- ثقة- أغنية  
> - استخرج أوزان الكلمات المسطّرة في نصّ إيليا أبي ماضي ورُدَّهَا إلى جذورها :  
> كُنْ بَلْسَمًا إنْ صَارَ دَهْرُكَ أرْقَماَ — وَحَلاَوَةً إنْ صَارَ غَيْرُكَ عَلْقَما  
> إنَّ الحياةَ حَبَتْكَ كُلَّ كُنُوزِها — لا تَبْخَلَنَّ على الحياةِ بِبَعْضِ ما..  
> أَحْسِنْ وإنْ لَمْ تُجْزَ حتّى بالثّنا — أيَّ الجَزاءِ الغَيثُ يَبْغي إنْ هَمى ؟  

Mots **soulignés** (relevé à l'image) : **بَلْسَمًا · أرْقَما · غَيْرُكَ · عَلْقَما · كُنُوزِها · تُجْزَ · بالثّنا · الجَزاءِ · الغَيثُ · هَمى**. « وَحَلاَوَةً » est en gras sans être souligné. « أرْقَماَ » et « قّدم » : imprimés ainsi [sic].

#### 3-1 الصيغة (p.269)

**تذكّر واعرف**
> - تتولّد عن الجذور بواسطة الاشتقاق(وهو تكوين كلمة[اسم- فعل] انطلاقا من جذر على وزن من  
> الأوزان) كلمات مختلفة الصّيغ: أفعال (في صيغ مختلفة فَعَلَ، فاعَلَ، أَفْعَلَ، اسْتَفْعَلَ)؛ مصادر، أسماء  
> فاعلين ومفعولين، صيغ مبالغة...  
> - الصيغ هي أشكال متباينة تكون عليها الكلمات(أفعال-أسماء) للتعبير عن مجموعة من المعاني مثل:  
> * الأفعال :وتدلّ صيغها المختلفة على معان متباينة: - فاعَلَ :جاوَرَ(المشاركة)/  
> - اسْتَفْعَل : استعطى (طلب العطاء)...  
> * الأسماء : - المصدر: وهو صيغة تدلّ اشتقاقيّا على معنى الحدث. وهو معنى صرفيّ اشتقاقيّ موجود في جميع  
> الكلمات التي على صيغة المصدر فالكلمات(سَفَر، جُلُوسٌ، كِتابة، انطلاق) تشترك جميعها  
> في معنى الدلالة على الحدث.  
> - اسم المفعول : اسم يدلّ على الحدث والذي وقع عليه الحدث، وقد يستعمل للوصف  
> - الصفة المشبّهة : تدلّ على صفة الفاعل أو حاله...  

Règle encadrée par une flèche ← :
> تُفهم دلالة الكلمة المشتقّة من دلالة صيغتها الصّرفيّة ودلالة جذرها.  

**لاحظ واستنتج**
> قال أبو القاسم الشّابي :  
> «كلُّ ما هبَّ وما دبَّ وما — نامَ أو حامَ على هذا الوجودْ  
> مِنْ طُيُورٍ وزُهُورٍ وشَذًى — وينابيعَ وأغصانٍ تَمِيدْ  
> وضياءٍ وظلالٍ ودُجًى — وفُصُولٍ وغُيُومٍ ورُعُودْ  
> كلُّها تحْيَا بقلْبي حُرّةً — غَضّةَ السِّحْرِ كأطْفالِ الخُلُودْ»  
> نلاحظ في النّص :  
> - أنّه توّلدت عن الاشتقاق مجموعة من الصّيغ منها ما تعلّق بالفعل (صيغ الماضي، وصيغ المضارع)، ومنها ما  
> تعلّق بالاسم ( الجموع بصيغه المختلفة، المصادر...).  
> * استخرجها وبيّن ما أفادته من معان.  

**حلّل وطبّق**
> - صغ من الجذور التالية اسماء الفاعلين والمفعولين، والمصادر، وصيغ المبالغة:  
> ( ق،و،ل)-(ح،م،ل)- (ء،خ،ذ)، (ص،ف،و)، (و،ش،ي)...  
> - اكتب فقرة تلخّص فيها نص «أفظِعْ بها من حقيقة» لنجيب محفوظ (خان الخليليّ) [ ص 160] موظّفا في ذلك  
> صيغا مختلفة.  

« توّلدت », « اسماء الفاعلين » : imprimés ainsi [sic]. Le texte « أفظِعْ بها من حقيقة » est l'extrait 10 du chapitre C11 (p.160).

### 2 – الأفعال المزيدة (الصيغ المزيدة) (p.270–274)

#### تذكّر واعرف : du جذر مجرّد à la زيادة (p.270)

> قال عليّ محمود طه في قصيدته ''ليالي كليوبتره'':  
> هَذه فاتِنَةُ الدّنْيا وحَسْنَاءُ الزّمانِ  
> بُعِثَتْ في زَوْرِقٍ مُسْتَلْهَمٍ مِنْ كُلِّ فَنِّ  
> مَرِحِ المِجْدافِ، يَخْتالُ بِحَوْراءَ تُغَنّي:  
> يا حبيبي هذه لَيْلَةُ حُبّي  
> آهٍ لَوْ شاَرَكْتَني أَفْرَاحَ قَلْبي!  
> في النّصّ مجموعة من الكلمات المشتقّة التي حقّقت صيغا مختلفة نذكر منها: صيغة اسم الفاعل (فاتنة) والصّفة  
> المشبّهة(حسناء) وصيغة اسم المفعول (مستَلْهَمٌ) والمصدر (حُبّ) والفعل(تغنّي/يختال/ شاركتني)... وقد اتّصلت  
> بجذور مختلفة: (ف،ت،ن)-(ح،س،ن)-(ل،ه،م)- (ح، ب،ب)- (غ،ن،ي)- (خ، ت،ل)- (ش،ر،ك)...  
> بعض تلك الكلمات اتّصلت بالجذر المجرّد (ح،ب،ب) (حُبٌّ) ، و(ف،ت،ن) ( فاتن).. وبعضها اتّصل  
> بالجذر المجرّد+ توسعة (عناصر الزيادة)، ومنها (مسْتَلْهَمٌ) يزيادة ثلاثة عناصر:(اسْتَ)إلى الحروف الأصول فحقّقت  
> الوزن التالي (استفعل) - و(شاركتني) بزيادة عنصر إلى الحروف الأصول (ش،ر،ك) لتحقّق الوزن (فاعلَ.)..  
> وهكذا تُلاحظ أنّ اللّغة العربيّة تحْتاج إلى عناصر الزّيادة لإكساب الجذور المجرّدة معانيَ جديدة لم تكن فيها،  
> نوضّح بعضها في ما يلي :  

« يزيادة » [sic] : lire بزيادة. « مستَلْهَمٌ » : trois éléments ajoutés (اسْتَ) ; « شاركتني » : un seul.

#### معاني الأوزان (p.270–273)

Le manuel titre « معاني » pour أفعل، فعّل، تفعّل، تفاعل، افتعل، انفعل، استفعل, et « **من معاني** » pour فاعل، افعلّ، افعالّ، افعوعل : pour ces quatre-là, la liste est déclarée incomplète.

Les exemples de أفعل et de فعّل sont **soulignés** dans le manuel ; le reste de la ligne est la glose.

**أفعل (p.270)**
> - الجعليّة: أركبَ جحا ابنَه دابّةً: أي جعله يركب الدابّة.  
> - الصّيرورة: أزْهَرَتِ الأشْجَارُ: أي صارت مُزْهِرَةً  
> - الدخول في الشيء: أبْحَرْنَا صَباحًا: أي دخَلْنا البحرَ. أسْلَمَ أبوسفيان: أي دخل في الإسلام  

**فعّل (p.270)**
> - الجعليّة: شُكْرًا لكَ سيّدي.عَلّمْتَنِي أُصُولَ هذا الفنِّ أي جعلتني أعْلمُ.  
> - المبالغة والتّكثير: كَسّرَ الجَرّةَ أي بالغ في كَسْرِها - ردَّدَ القَوْلَ أي أكثرَ ترديدَهُ  
> - الاتّجاه في المكان: شَرّقَ في الأرْضِ وغَرّبَ أي اتّجه في الأرض شرقا وغربا.  
> - اختصار عبارة : كبّرْتُ وسَبّحْت : أي قُلْت : اللّهُ أكبر، وسبْحانَ اللّهِ  

**تفعّل (p.271)**
> - المطاوعة : هَدّمَ الشَّعْبُ الألْماني جدارَ برلين فتهدّمَ: صار المفعول به في الجملة الاستئنافيّة فاعلا فدلّ الفعل تهدّم  
> على معنى المطاوعة.  
> - بذل الجهد في القيام بالفعل : تَسَلّقَ المُغَامِرُ جِبالَ الهِمالايَا ووصَلَ قمّةَ إفْرَسْت.  
> - تكرّر وقوع الفعل أو وقوعه تدريجيّا: تَرَشّفَ أبي كَأْسَ الشَّايِ: أي شربه رشْفَةً رَشْفَةً.  
> - انتقال الفاعل إلى صفة جديدة أو حالة: تَجَمّدَ الماءُ أي انتقل من حالة السيلان إلى حالة التجمّد.  
> - الانتساب إلى مذهب أو دين : - «في حربه ضدّ معاوية سنة 39 ه، خرجَ على عَلِيٍّ بْنِ أبي طالب مجموعَةٌ منْ  
> جُنُوده، أُطْلقَ عليهم الخوارج، وتَشَيّعتَ لهُ مجموعَةٌ أخرى هم أصحاب  
> مذهب الشيعة المعروفِ.»  
> - تَنَصَّرَ الرّجُلُ أي صار نصرانيّا  
> - الاتّخاذ : توسّدَ المُسَافِرُ ساعِدَه ونام: أي اتّخذ ساعده وسادةً.  

« وتَشَيّعتَ » : vocalisation imprimée [sic].

**من معاني فاعل (p.272)**
> - المشاركة: جَالَسْتُهُ، واسْتفدتُ كثيرًا مِنْ مُجَالَسَتِهِ أي شاركته الجلوس. (1)  

Note (1) du manuel, qui distingue la مشاركة de فاعل et celle de تفاعل :
> (1) تسمّى المشاركة في تفاعل مشاركة تامّة تعبّر ضرورة عن رغبة مشتركة بين طرفَيْن أو أكثر، ف «تراسل» تعني أنّ فعل كتابة  
> الرسائل تنجزه جميع الأطراف بنفس القدر أو الرغبة، في حين أنّ المشاركة في فاعل غير تامّة، ففي «جالس» قد لا يكون فعل  
> الجلوس رغبة مشتركة بين الطرفين، وقد لا يجمعهما سوى المكان.  

**تفاعل (p.272)**
> - المطاوعة: مَايَلَتِ الرِّيحُ الأغْصَانَ فتمايَلَتْ. صار المفعول به في الجملة الاستئنافيّة فاعلا فدلّ الفعل تمايل على  
> معنى المطاوعة.  
> - المشاركة: تَرَاسَلَ الصّديقانِ بَعْدَ انْقِطَاعٍ أي تشاركا في إرسال الرسائل؟.  
> - حصول الفعل بصورة متتالية: تقاطَرَ المَاءُ أي سال الماء قطرة قطرة  
> - التظاهر: تَمَاوَتَتِ السَّمَكَةُ لتنْجُوَ مِن الصّيّادِ. أي تظاهرت بالموت.  

**افتعل (p.272)**
> - المطاوعة: احْرَقْتُ الحَطَبَ فاحْتَرَقَ. صار المفعول به في الجملة الاستئنافيّة فاعلا فدلّ الفعل احترق على معنى  
> المطاوعة.  
> - المشاركة: اقْتَتَلَ الجَيْشَان أي تشاركتا في القَتْلِ.  
> - القيام بالفعل تلقائيّا: اجْتَمَعَ أفرادُ العائِلَةِ على الطّاوِلَةِ: أي تجمّعوا بصورة تلقائيّة.  
> - اتّخاذ الفاعل المفعول لنفسه:. افْتَرَشَ الفلاّحُ الأرْضَ الطَّيّبَةَ ونَامَ أي اتّخذ الأرْضَ فراشًا  

**انفعل (p.272)**
> - المطاوعة: طَوَيْتُ الخَيْمَةَ فَانْطَوَتْ. صار المفعول به في الجملة الاستئنافيّة فاعلا فدلّ الفعل انطوى على معنى  
> المطاوعة.  
> - القيام بالفعل تلقائيّا: انْبَطَحَ السّبّاحُ ثُمّ انْقَلَبَ على بَطْنِهِ: أي أنّ السبّاحَ بطح نفسه ثمّ قلبها بصورة تلقائيّة.  

**من معاني افعلّ (p.272)**
> - الاتّصاف بلون أو عيب: نزَلَ الثّلْجُ فابْيَضّتِ الأرْضُ / اعْوَجَّ البَابُ  

**استفعل (p.272–273)**
> - الطلب: اسْتَغْفَرَ المُؤْمِنُ رَبّهُ. أي طلب غفرانه.  
> - اعتبار الشيء على صفة : اسْتَغْرَبْتُ نهايةَ القصّةِ أي وجدتها غريبة.  
> - التحوّل من حالة إلى أخرى : اسْتَغْنَى الرّجُلُ بعدَ فقْرٍ: أي صار غنيّا.  
> - التشبّه بالشيء : اسْتَأْسَدَ الجُنْدِيُّ : أي تشبّه في استبساله بالأسد.  

**من معاني افعالّ (p.273)**
> - الاتّصاف بلون أو عيب: احمارّ وجْهُهُ خجَلاً  

**من معاني افعوعل (p.273)**
> - المبالغة والتكثير: « اخْشَوْشَنُوا فإنّ الحضارةَ لا تدومُ.» (حديث)  
> - الاتّصاف بصفة: احْدَوْدَبَ ظَهْرُهُ  

« احْرَقْتُ », « تشاركتا », « الرسائل؟ » : imprimés ainsi [sic]. L'exemple « اخْشَوْشَنُوا... » porte la mention « (حديث) » : le manuel ne donne pas de source.

#### لاحظ واستنتج (p.271)

> حدّد الصيغ الفعليّة المزيدة للكلمات المسطّرة في النصّ التالي، واذكر عناصر الزيادة فيها ، وبيّن أثرها في الدّلالة:  
> «أَنْتَ أَخِي وأنَا أُحِبُّكَ. لِماذا إذن تخاصِمُني ؟  
> لماذا تأْتي بلادي وتحاوِلُ إخْضاعِي إرْضاءً لأئِمَّةٍ يَطْلُبون المَجْدَ بقوْلِكَ والمسرّةَ بمتاعِبِك؟ لماذا تَتْرُكُ رَفيقَتَكَ  
> وصِغاَرَكَ مُتّبِعاً الموْتَ إلى أرْضٍ بَعيدَةٍ مِنْ أَجْلِ قُوّادٍ يَبْتَغُون ابْتِياعَ المعالي بدِمائكَ والشّرفِ الرّفيعِ بأحْزانِ  
> والدتِكَ؟ ولكنْ أَمِنَ الشّرَفِ الرّفيعِ أنْ يَصْرَعَ الإنْسانُ أخاهُ ؟  
> (جبران خليل جبران، دمعة وابتسامة)  

Passages **soulignés** (relevé à l'image) : **تخاصِمُني · تحاوِلُ إخْضاعِي إرْضاءً** (un seul trait) **· مُتّبِعاً · يَبْتَغُون · ابْتِياعَ**.

#### حلّل وطبّق (p.271 et p.273)

p.271, après أفعل, فعّل et تفعّل :
> - استخرج الأفعال المزيدة ( الموافقة للصّيغ المدروسة) من نصّ ''الشّاعر'' لجبران مبيّنا معانيها.  
> - حرّر مقالا صحفيّا تفسّر فيه للعالم أخطار التسلّح والحروب على الجنس البشريّ معتمدا في ذلك حججا من  
> الواقع، مستعملا صيغا مزيدة..  

p.273, après les autres أوزان :
> قال عبد اللّه بن المقفّع: كان لي صاحب بخيل ألحّ عليّ يوما في أن أزوره، ولكنّي امتنعت. فقال: « أنت  
> تظنّ أنّني سأتكلّف في ضيافتك، لا واللّه، إن هي إلاّ كُسيرات، وملْحٌ وماء». فظننت أنّه يريد أن يستميلني بأن  
> يترك الكلفة، ويهوّن الأمر عليه. ولمّا صرت إليه، قدّم إليّ ذلك الطّعام، وإذا بسائل يقف بالباب: « أطعمونا ممّا  
> تأكلون أطعمكم اللّه». قال:« بورك فيك » . فأعاد الكلام، وأعاد عليه مثلَ ذلك القول، فأعاد عليه السّائل.  
> فقال: «اذهب، ويلك فقد ردّوا عليك». فقال السّائل: « ما رأيْتُ كاليوم أحدا يردّ عن لقمة، والطّعام بين  
> يديه». فقال «اذهبْ -ويْلَكَ- وإلاّ خرجْتُ إليك- واللّهِ- فَدَقَقْتُ ساقَيْكَ» . فقال السّائل : « سبحان اللّه.  
> ينهى اللّهُ أن يُنهر السّائل، وأنت تدقّ ساقيْه؟». فقلتُ للسّائل: «اذهب وأرِحْ نفسك، فإنّك لو تعرفُ من صدقِ  
> وعيده مثل الذي أعرف لما وقفت طرْفةَ عيْن بعد ردّهِ إيّاك.»  
> الجاحظ (البخلاء ص 121 )  
> - استخرج الأفعال المزيدة من النّص، وحدّد عناصر الزّيادة فيها، وبيّن ما أفادته من معان.  
> - اكتب ردّا على هذا البخيل تنتقد فيه مذهبه وتدعوه فيه إلى إكرام السّائل.  

#### جدول تأليفي لمعاني المزيد (p.274, restitué d'après l'image)

| المعاني \ الوزن | أفْعَلَ | فَعَّلَ | تَفَعَّلَ | فَاعَلَ | تَفَاعَلَ | افْتَعَلَ | انْفَعَلَ | افَعَلّ | اسْتَفْعَلَ | افْعَالّ | افْعَوْعَلَ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| التّعدية/الجعليّة | + | + | | | | | | | | | |
| الصيرورة | + | | | | | | | | | | |
| الدخول في الشيء | + | | | | | | | | | | |
| المبالغة والتّكثير | | + | | | | | | | | | + |
| الاتّجاه في المكان | | + | | | | | | | | | |
| اختصار عبارة | | + | | | | | | | | | |
| المطاوعة | | | + | | + | + | + | | | | |
| بذل الجهد في القيام بالفعل | | | + | | | | | | | | |
| تكرّر الفعل-وقوعه تدريجيّا | | | + | | | | | | | | |
| انتقال الفاعل إلى حالة | | | + | | | | | | + | | |
| الانتساب إلى مذهب | | | + | | | | | | | | |
| الاتّخاذ | | | + | | | | | | | | |
| المشاركة | | | | + | + | + | | | | | |
| حصول الفعل بصورة متتالية | | | | | + | | | | | | |
| التّظاهر | | | | | + | | | | | | |
| اتّخاذ الفاعل المفعول لنفسه | | | | | | + | | | | | |
| القيام بالفعل تلقائيّا | | | | | | | + | | | | |
| اتصاف بصفة(لون أو عيب) | | | | | | | | + | | + | + |
| الطّلب | | | | | | | | | + | | |
| اعتبار الشيء على صفة | | | | | | | | | + | | |
| التشبّه بالشّيء | | | | | | | | | + | | |

> المطلوب : عدْ إلى الجدول وأدخل معاني المزيد المذكورة في جمل.

En-tête « افَعَلّ » : imprimé ainsi [sic], lire افْعَلَّ.  

⚠️ Le tableau ne coche « القيام بالفعل تلقائيّا » que pour انفعل, alors que la liste de p.272 l'attribue **aussi** à افتعل (« اجْتَمَعَ أفرادُ العائِلَةِ... »). Ne pas donner افتعل comme réponse fausse pour ce sens.

### 3 – أهمّ الأسماء المشتقّة (p.275–283)

#### 1-3 صيغ المبالغة (p.275)

**تذكّر واعرف** : « لصيغ المبالغة أوزان كثيرة منها : »

| | الأوزان القياسيّة : الوزن | المثال | الفعل | الأوزان السماعيّة : الوزن | المثال | الفعل |
|---|---|---|---|---|---|---|
| 1 | فعّال | حَمّالٌ | حَمَلَ | فِعّيلٌ | غِرّيدٌ | غَرِدَ |
| 2 | مِفْعال | مِهْذار | هَذَرَ | فعّالةٌ | عَلاّمةٌ | عَلِمَ |
| 3 | فَعُول | ضَحُوك | ضَحِك | فُعَلَةٌ | طُلَعَةٌ | طَلَعَ |
| 4 | فَعِيلٌ | سَميع | سَمِع | فاعِلَةٌ | داهيَةٌ | دَهِيَ |
| 5 | فَعِلٌ | شَرِهٌ | شَرِهَ | فاعُولٌ | جاسوس | جَسَّ |

**لاحظ واستنتج**
> قالت الخنساء في رثاء أخيها صخرٍ:  
> خَطّابُ مَحْفَلَةٍ، فرّاجُ مَظْلَمَةٍ — إنْ هابَ مُعْضِلةً ، سَنَى لها بابَا  
> حمّالُ ألْوِيَةٍ، قطّاعُ أوْدِيَةٍ — شهّادُ أنْدِيَةٍ، للوِتْرِ طَلاّبا  
> سُمُّ العِدَاةِ، وفكّاكُ العناةِ إذا — لاقى الوغَى، لم يَكُنْ للموتِ هيّابا  

En gras dans le manuel : **خَطّابُ · فرّاجُ · حمّالُ · قطّاعُ · شهّادُ · طَلاّبا · فكّاكُ · هيّابا**.

> لئن كانت الكلمتان «حامل» و«حمّال» مشتقّتين من جذر واحد وهو (ح،م،ل) ودالّتين على أمرين:  
> الحدث هو «الحمل»، وذات قامت به، فإنّهما تختلفان بعد ذلك في درجة الدلالة على الحدث(أي في مقدار  
> قلّته، وكثرته، وضعفه، وقوّته..).. فصيغة «فاعل» لا تدلّ وحدها- بغير قرينة أخرى- على شيء من ذلك  
> إلاّ عن طريق الاحتمال. وبخلاف ذلك تدلّ صيغة «فعّال» بنصّها وصيغتها الصريحة على الكثرة والمبالغة في  
> القيام بذلك الحدث، وفيها أيضا دلالة زمانيّة : كثرة تكرّر الحدث في الزمان.  

**حلّل وطبّق**
> - تكرّرت في نصّ الخنساء صيغة المبالغة نفسها. فهل لك أن تنثر النّص مع تنويع الصّيغ؟  
> - هل تجد بين هذه الصيغ فروقا دلاليّة: سميع، سمِّيع، سمّاع، سمّاعة؟ وضّح ذلك وفسّره.  
> - انتقلت كلمات عديدة كانت في الأصل صيغ مبالغة للدلالة على الحرفة أو الآلة. اذكر بعضها.  
> - نشبت خصومة بين صديقيك، انتهت بهما إلى القطيعة. اكتب إليهما رسالة موجزة تفسّر فيها  
> فضل التسامح، وتدعوهما من خلالها إلى الحلم ونبذ العنف مستعملا بعض صيغ المبالغة.  

#### 2-3 اسم التّفضيل (p.276–277)

Titre imprimé « اسم التّفصيل » [sic] ; partout ailleurs « التفضيل ».

**تذكّر واعرف**
> أركان التفضيل ثلاثة : مفضّل + اسم تفضيل + مفضّل عليه (مفضول) : [ العَطَاءُ أجْمَلُ مِنَ  
> الْجَمْعِ والْمَنْعِ].  
> صوغه : يصاغ على وزن أفعل إذا اتّصل بفعل ثلاثيّ مجرّد قابل للمفاضلة، ويتحقّق باسم تفضيل  
> عامّ (أشدّ، أكثر)+ مصدر، إذا اتّصل بصيغة فعليّة مزيدة، أو صفة على وزن أفعل (لون-عيب)..  
> نوعاه :- تفضيل مقارنة : ولا يكون فيه اسم التفضيل مقترنا ب(ال)، ولا مضافا: أنا أَكْبَرُ مِنْ عَليّ.  
> - تفضيل مطلق : ويكون فيه اسم التفضيل مقترنا ب(ال)، أو مضافا : أنْتَ أعْظَمُ النّاسِ .  

**لاحظ واستنتج**
> قال عنترة بن شدّاد مفتخرا :  
> 1- مَوْتُ الفتى في عزَّةٍ خَيْرٌ لَهُ — مِنْ أنْ يَبِيتَ أسِيرَ طَرْفٍ أكَحَلِ  
> 2- قدْ طَالَ عِزُّكُم وذُلّي في الهوي — ومن العجائبِ عزُّكُم وتذلّلي  
> 3 - لاَ تَسْقِني مَاءَ الْحَيَاةِ بِذِلَّةٍ — بَلْ فاسْقِنِي بالعزّ كأسَ الحَنْظَلِ  
> 4- ماءُ الحياةِ بذلّةٍ كجهنّمٍ — وجهنّمٌ بالعزّ أطيبُ مَنْزَلِ  
> - قام التفضيل في البيت الأوّل على الصّفة «خيْر»، والصفتان «خير»، و« شرّ» تستعملان للتّفضيل.  
> فقد فضّل الشّاعر أن يموت عزيزا في الحرب على أن يحيا ذليلا في العشق، ولا يعني ذلك التفضيل  
> إنّ العشق شرٌّ. ودليلنا في ذلك أنّ الشّاعر يعجب في البيت الثاني- وهو الفارس الشجاع - من  
> أحوال الهوى معه ومع غيره.  
> - تعلّق التفضيل في البيت الرّابع بصفة تتّصل بفعل مجرّد ( طاب)، فتحقّق بمشتقّ على وزن «أفعل».  
> وفي هذا البيت يفضّل الشاعر جهنّم ( وهي مكان العذاب والشدّة) على جميع الأمكنة، شرط أن  
> تقود إليها الفروسيّة والشجاعة والإقدام.  
> * فدلالة التفضيل إذن هي اشتراك شَيْأَيْنِ في معنى معيّن، وأنْ يزيد أحدهُما على الآخر في ذلك المعنى كقولك  
> «الشمْسُ أكْبَرُ مِنَ الأرْضِ» فهما يشتركان في معنى «الكبر» ولكنّ الشمس تزيد على الأرض في  
> هذا المعنى.  
> * ودلالته أيضا- وهو معنى يشترك فيه مع جميع المشتقّات الاسميّة- الاستمرار والدّوام ،لأنّ  
> في التفضيل بناء مخصوصا للعالم وفق درجات معلومة، الغرض منها التمييز. فأنت حين  
> تقول: «هو كريم»، فتلك درجة، وحين تقول «هو أكرم من أخيه» فتلك درجة أخرى،  
> وحين تقول: هو الأكرم فتلك درجة أعلى.  

« أكَحَلِ », « الهوي » : imprimés ainsi [sic].

**حلّل وطبّق**
> - حوّل البيتين الثّاني والثّالث من نصّ عنترة من الشّعر إلى النثر، وأقمْه على المفاضلة بين ما  
> يجده الشّاعر وما ينشده.  
> - المسامحُ أفضلُ: أَجْرِ الجملة في المؤنّث، وفي المثنّى (المذّكر، والمؤنّث) وفي الجمع (المذّكر،  
> والمؤنّث) ؛ ثمّ حوّل الجملة من تفضيل مقارنة إلى تفضيل مطلق.  
> - أنتج نصّا قصيرا تبرز فيه فضل الحوار بين الشعوب.  

#### 3-3 الصفة المشبّهة (p.278)

**تذكّر واعرف**
> - تعريفها: الصفة المشبّهة عند النّحاة « اسم مشتقّ يدلّ على ثبوت صفة لصاحبها ثبوتا عامّا.»  
> - أهمّ أوزانها: (تصاغ من الثلاثي اللاّزم )  
> * تصاغ الصفة المشبّهة لصيغة (فَعِلَ) على ثلاثة أوزان:  
> أ - فَعِل : الدّال على الفرح أو الحزن على: [فَعِلٌ] للمذكّر؛ و[فَعِلَةٌ] للمؤنّث نحو: فَرِحٌ (فَرِحَةُ)،  
> طَرِبٌ، بَطِرٌ، حذِرُ، تَعِبٌ...  
> ب-أفْعَل: الدّال على العيب أو الحِلْية أو اللّون على [أفْعَل] للمذكّر؛ و[فعْلاء] المؤنّث نحو:  
> أبْيَضُ(بيضاء).  
> ج- فعْلان: الدّال على الخلوّ، أو الامتلاء على [فعْلان] للمذكّر، و[فعْلى] للمؤنّث نحو: عطشان  
> (عطشى).  
> * تصاغ بدرجة أقلّ من (فَعُلَ) على أوزان شتّى أشهرها: فَعِيل (كريم)، فَعْل(شهْمٌ)، وفُعُال(شُجاع)،  
> وفَعَال(جَبان)، وفَعَلٌ(حسَنٌ)، وفُعْلٌ(صُلْبٌ)، وفاعِل(طاهِرٌ)...  
> * تصاغ بدرجة قليلة، ونادرة أحيانا من (فَعَل) على فيْعل: ميّتٌ، سيّد...  
> * كما تصاغ على مفعول ( صفة مشبّهة باسم المفعول): مَسْنُونُ الوَجْهِ...  
> كلّ ما جاء من الثلاثيّ على وزن «فاعل» ولم يكن على معناه(من قام بالحدث) فهو صفة مشبّهة:  
> نحو ضائق في ضَيُق، وطاهر من طَهُر.  

- **Grille des أوزان (p.278)** :

| الفعل | الوزن (مذكّر / مؤنّث) | الدّلالة | أمثلة الكتاب |
|---|---|---|---|
| فَعِلَ | فَعِلٌ / فَعِلَةٌ | الفرح أو الحزن | فَرِحٌ، طَرِبٌ، بَطِرٌ، حذِرُ، تَعِبٌ |
| فَعِلَ | أفْعَل / فعْلاء | العيب أو الحِلْية أو اللّون | أبْيَضُ (بيضاء) |
| فَعِلَ | فعْلان / فعْلى | الخلوّ أو الامتلاء | عطشان (عطشى) |
| فَعُلَ (أقلّ) | فَعِيل، فَعْل، فُعال، فَعَال، فَعَل، فُعْل، فاعِل | — | كريم، شهْم، شُجاع، جَبان، حسَن، صُلْب، طاهِر |
| فَعَل (قليلة ونادرة) | فيْعل | — | ميّتٌ، سيّد |
| — | مفعول | صفة مشبّهة باسم المفعول | مَسْنُونُ الوَجْهِ |

**لاحظ واستنتج**
> سُئل أحد الأدباء القدامى أن يصف ''أبا نواس'' فقال: «عَرَفته جميلَ الصُّورةِ، أبْيَضَ اللّوْن، حسَنَ  
> العيْنيْن والمَضْحَكِ، حُلْوَ الابتسامةِ، مسنونَ الوجْهِ، مُلْتَفَّ الأعضاءِ، بيْنَ الطّويل والقصيرِ، جيّدَ البيان،  
> عذْبَ الألْفاظِ..»  
> في هذا الوصف كثير ممّا يسمّى «صفة مشبّهة» مثل [جميل- أبيض- حسن- حلْو...]، فما الذي  
> تدلّ عليه كلّ كلمة من هذه الكلمات، ونظائرها ؟  
> لنأخذْ مثلا كلمة «أبيض» ، فإنّها مشتقّ يدلّ على أربعة أمور مجتمعة: (1) الوصف، أو الصّفة  
> (البياض)؛ (2) الموصوف (الذي يتّصف بذلك الجمال، ونصفه به: لون بشرة أبي نواس)؛ (3) وعلى  
> ثبات ذلك المعنى للموصوف ثباتا زمانيّا عامّا( فالبياض يلازم أبا نواس في ماضيه وحاضره، ومستقبله)؛  
> (4) وعلى دوام الملازمة غالبا ( فلئن لازم البياض أبا نواس، فقد لا يلازمه الجمال في الزمان مطلقا).  

**حلّل وطبّق**
> - عدْ إلى نصّ «الخَمر والطبيعة» لأبي نواس. استخرج الصّفات المشبّهة. ،وحلّلها بذكر مجالاتها، وبيان  
> أهمّ وظائفها في مبنى النّص ومعناه.  
> - اكتب نصّا تصف فيه صديقك وصفا ماديّا (السّمات الخِلقيّة) ومعنويّا (السّمات الخُلقيّة) مستعملا  
> في ذلك الصّفات المشبّهة أساسا.  

« وفُعُال », « ضائق في ضَيُق », « حذِرُ » : imprimés ainsi [sic]. Au point (2), le manuel dit « بذلك الجمال » à propos de أبيض.

#### 3-4 النّسبة (p.279–280)

**تذكّر واعرف**
> إذا أردت أنْ توضّح شيئا أو تخصّصه، فإنّك تنسبه إلى موطنه أو طائفته أو العِلْم الذي اختصّ به أو إلى  
> عملهأو إلى صفة من صفاته أو إلى غير ذلك من نواحي الحياة ووجوهها وأعمالها؛ فتقول: «تونسيّ» نسبة إلى  
> تونس، و«عربيّ » نسبة إلى الجنس، و« نحويّ» نسبة إلى العِلْم الخاصّ به و«جوهريّ» نسبة إلى صناعته، وتقول  
> هذا العمل «فنّيّ» فتنسبه إلى إحدى صفاته الظّاهرة.  
> وإذا نظرت إلى الأمثلة رأيت أنّنا عند إيراد النّسبة زدنا على المنسوب إليه ياء مشدّدة مكسورا ما قبلها  
> القاعدة العامّة للنّسبة :  

| المنسوب إليه | + ياء مشدّدة مكسور ما قبلها | = النّسْبة |
|---|---|---|
| شعْر | + ـيّ | = شِعْريّ |

**لاحظ واستنتج**
> - أبو الطيّب المتنبيّ شاعرُ كوفيٌّ وُلد بها سنة ثلاثٍ وثلاثمائةٍ للهجرةِ  
> - قال القومُ: «... مِثْلُ هذا يُكْتَسَبُ بالرأيِ ولا يكونُ إلاَّ سماويًّا» (الجاحظ- البخلاء)  
> - رغْمَ سيْطرةِ الآلةِ على جميعِ الصّناعات، بقِيَتْ لبعضِ المنتوجاتِ اليَدَويّةِ التقليديّةِ حلاوَةٌ خاصّة.  
> - تُسَمّى الحيواناتُ التي تعيشُ في البرّ والبحرِ حيواناتٍ برْمائيَّةٍ.  
> - كانتْ سوْداويَّةَ الشَّعْرِ، حَمْراويَّةَ الخَدّيْنِ، حوْراويّةَ العيْنَيْن، حيويَّةَ السّاقيْن، ممْشُوقَة القَدّ..  

Mots **soulignés** (relevé à l'image) : **كوفيٌّ · برْمائيَّةٍ · سوْداويَّةَ · حَمْراويَّةَ · حوْراويّةَ · حيويَّةَ**. « سماويًّا » et « اليَدَويّةِ » sont en gras, sans trait.

> لاحظْ أنّ النّسبة في الكلمات المسطّرة لم تُصَغْ وفْق القاعدة الأصليّة، ممّا يَعْني أنّ للقاعدة العامّة استثناءات  
> منها : حذف التاء في (كوفة- كوفيّ)، وقلب الهمزة واوا في (سماء- سماويّ/ حوراء- حوْراويّ)،  
> وزيادة الواو في (يد- يدويّ)، وبقاء الهمزة في (برماء- برمائيّ)... ويمكن تلخيص أهمّ تلك الاستثناءات  
> في ما يلي :  
> - النّسبة إلى الأسماء المختومة يتاء التأنيث: (حذف التاء): هَنْدَسَة- هنْدَسيّ.  
> - النّسبة إلى الأسماء المقصورة ( تُقلبُ ألف المقصور واوا إذا كانت ثالثة [عصا- عَصَوِيٌّ] أو تحذف  
> إذا كانت بعْد ذلك[ مُصْطَفى-مُصْطَفِيٌّ])  
> - النّسبة إلى الأسماء المنقوصة( تُقلبُ ياء االمنقوص واوا ويفتح ما قبلها إذا كانت ثالثة [الصّدي- الصّدَوِيُّ]  
> أو تحذف إذا كانت بعْد ذلك[ المُهْتَدي- المُهْتَدِيُّ])  
> - النّسبة إلى الأسماء المَمْدودة: ( في النّسبة من الممْدود ينظر إلى همزته: فإنْ كانت للتأنيث قُلِبتْ واوا :  
> [صحراءُ- صحْراويُّ] ؛ وإنْ كانت أصليّة بقيت على حالها: [ ماء- مائِيٌّ ]؛ وإنْ كانت مُنقلبة عن أصل  
> يرجّح إبقاؤها [بناءٌ- بنائيّ].  
> - النسبة إلى الاسم المتكوّن من حرفين: يَد- يدَويّ؛ أب-أبويّ...  
> - النّسبة إلى الأسماء التي بها ياء مشدّدة مثل: حَيٌّ- حَيَوِيٌّ ؛ نبيّ- نبويّ، وعليّ- عَلَوِيٌّ.  
> - النّسبة إلى الأسماء المركّبة: بدرٌالدّين- بَدْرِيّ / أبو سفيان- سُفْيَانِيُّ / ...  
> - النّسبة إلى الأعلام (الاسم واللقب): طه حسين- الحُسَيْنِيّ؛ نجيبٌ محفوظ- المحفُوظِيُّ...  
> - النّسبة إلى المدن: القاهرة- قاهِرِيٌّ ؛ أذْرَبِيجَان- أَذَرِيٌّ ...  

**ملاحظة (p.280)**
> - الأصل أن ينسب إلى الاسم في صيغة المفرد.  
> - وقد يُنسب إلى الاسم في صيغة الجمع: مُلُوكِيٌّ؛ أُمَمي، دُوَليّ، صُحُفيّ، سَاعاتيّ...  
> - وقد تكون النّسبة إلى الصّفات مثل: بيضاوي، وحمراويّ...  

- **Tableau récapitulatif des cas (p.279–280)** :

| المنسوب إليه | ما يحدث | مثال الكتاب |
|---|---|---|
| مختوم بتاء التأنيث | حذف التاء | هَنْدَسَة ← هنْدَسيّ ؛ كوفة ← كوفيّ |
| مقصور، ألفه ثالثة | تقلب الألف واوا | عصا ← عَصَوِيٌّ |
| مقصور، ألفه بعد الثالثة | تحذف الألف | مُصْطَفى ← مُصْطَفِيٌّ |
| منقوص، ياؤه ثالثة | تقلب الياء واوا ويفتح ما قبلها | الصّدي ← الصّدَوِيُّ |
| منقوص، ياؤه بعد الثالثة | تحذف الياء | المُهْتَدي ← المُهْتَدِيُّ |
| ممدود، همزته للتأنيث | تقلب واوا | صحراءُ ← صحْراويُّ |
| ممدود، همزته أصليّة | تبقى | ماء ← مائِيٌّ |
| ممدود، همزته منقلبة عن أصل | يرجّح إبقاؤها | بناءٌ ← بنائيّ |
| اسم من حرفين | زيادة الواو | يَد ← يدَويّ ؛ أب ← أبويّ |
| فيه ياء مشدّدة | — | حَيٌّ ← حَيَوِيٌّ ؛ نبيّ ← نبويّ ؛ عليّ ← عَلَوِيٌّ |
| مركّب | — | بدر الدّين ← بَدْرِيّ ؛ أبو سفيان ← سُفْيَانِيُّ |
| علم (الاسم واللّقب) | — | طه حسين ← الحُسَيْنِيّ ؛ نجيب محفوظ ← المحفُوظِيُّ |
| مدينة | — | القاهرة ← قاهِرِيٌّ ؛ أذْرَبِيجَان ← أَذَرِيٌّ |
| جمع (ممكن) | — | مُلُوكِيٌّ، أُمَمي، دُوَليّ، صُحُفيّ، سَاعاتيّ |
| صفة (ممكن) | — | بيضاوي، حمراويّ |

**حلّل وطبّق (p.280)**
> * اشرح الأبيات الآتية وحلّل البيت الأخير تحليلا نحويّا تامّا وبيّن المنسوب إليه لكلّ منسوب، ثمّ  
> انسب إلى الأسماء المسطّرة:  
> قال المتنبّي يمدح ابن العميد :  
> جاءَ نيْرُوزُنا وأنْتَ مُرَادُهُ — وَوَرَتْ بالّذي أرادَ زِنَادُهْ  
> هَذِه النّظْرَةُ التي نَالَها مِنْـ — ـكَ إلى مِثْلِها مِنَ الحَوْلِ زَادُهْ  
> نَحْنُ في أرْضِ فارِسَ في سُرورٍ — ذا الصّباحُ الذي يُرى ميلادُهْ  
> عظَّمَتْهُ ممَالِكُ الفُرْسِ حتّى — كُلُّ أيّامِ عامِهِ حُسّادُهْ  
> ما لَبِسْنا فيه الأكاليلَ حتّى — لَبِسَتْها تِلاعُهُ وَوِهادُهْ  
> عِنْدَ مَنْ لا يُقاسُ كِسْرى أبو سا — سانَ مُلْكًا بِهِ ولا أولادُهْ  
> عربّيّ لِسانُه، فَلْسَفيٌّ — رأيُهُ، فَارِسيَّةُ أعْيادُهْ  

Noms **soulignés** (relevé à l'image) : **مُرَادُهُ · النّظْرَةُ · ميلادُهْ · كِسْرى**.

> * بيّن الأسماء المنسوبة في الأبيات التالية، واذكر ما نسبت إليه:  
> قال أحمد بن منير الطرابلسي يمدح صديقا له:  
> لو قِيلَ للبَدْرِ مَنْ في الأرْضِ تَحْسُدُهُ — إذا تَجلّى لقالَ ابن الفُلانيِّ  
> إِبَاءُ فارِسٍ في لينِ الشَّامِ معَ الـ — ظَّرْفِ العِرَاقيِّ، في النُّطق الحجازِيِّ  
> لا يَعْشَقُ الّدّهْرَ إلاَّ ذِكْرَ مَعْرَكَةٍ — أوْ خَوْضَ مَهْلَكَةٍ أوْ ضَرْبَ هِنْدِيِّ  
> فلَوْ بَصُرْتَ بِهِ يُصْغِي وأُنْشِدُهُ — قُلْتَ النّواسيُّ يُشْجِي قَلْبَ عُذْرِيِّ  

⚠️ Points fragiles de la p.279, toujours avec le cadre « حسب الكتاب » ou hors question :

- « سماء- سماويّ » est donné comme قلب الهمزة واوا, alors que la règle de la همزة منقلبة عن أصل dit « يرجّح إبقاؤها » (بناء- بنائيّ). Les deux formes sont admises : ne donner ni سمائيّ ni سماويّ comme réponse fausse.
- « ماء » est donné pour une همزة أصليّة ; elle vient en réalité d'un هاء (م،و،ه). Ne pas bâtir d'item sur ce classement.
- ياء مشدّدة : aucune règle formulée, trois exemples seulement (حيّ، نبيّ، عليّ) ; ne pas généraliser à كرسيّ ou شافعيّ.
- مقصور dont l'alif est après la troisième lettre (nuance de l'auditeur, non sourcée) : la forme en واو est admise pour une alif quatrième à deuxième lettre ساكنة (مَلْهَى ← مَلْهِيّ / مَلْهَوِيّ) ; à partir de la cinquième, la règle classique est la chute, mais des formes en واو circulent (مُصْطَفَوِيّ).
- Le manuel range سماء et يد parmi « الكلمات المسطّرة », mais « سماويًّا » et « اليَدَويّةِ » sont en gras, non soulignés.

« عملهأو », « شاعرُ كوفيٌّ », « يتاء التأنيث », « االمنقوص », « بدرٌالدّين », « عربّيّ », « الّدّهْرَ » : imprimés ainsi [sic].

#### 5-3 المصدر الصّناعي (p.281)

**تذكّر واعرف**
> - المصدر الصّناعي : ليس نوعا من أنواع المصادر(وإن كانت بعض الكتب القديمة تدرجه ضمن المصادر)،  
> فهو لا يدلّ على الحدث، وإنّما هو تسمية تطلق على صيغة صرفيّة تمكّن من اشتقاق أسماء تدلّ على  
> معان مجرّدة. وهذه الصيغة الصرفيّة قياسيّة (واحدة)، ويجدر التمييز بينه وبين النّسبة المنسوبة إلى  
> المؤنّث (هندسةٌ أغلبيّةٌ ، وكُتُبٌ عِلْمِيَّةٌ ، وامرأة ريفيّة) فالتاء التي ينتهي بها المصدر الصّناعيّ أصليّة  
> ك(علمانيّة)، وليست من باب التأنيث كما رأينا مع أمثلة النّسبة ك(كتب علميّة) ؛ ولذلك يمكن القول  
> إنّ المصدر الصّناعي من الصيغ المولّدة المقيسة على كلام العرب، لأنّه «مكوّن من اللّفظ المزيد عليه ياء  
> النّسبة وتاء النقل» وهو ممّا تحتاجه لغتنا في هذا العصر، وفي مجال العلم والتكنولوجيا خاصّة.  
> - الفروق بين المصدر الأصليّ والمصدر الصّناعيّ :  

| المصدر الأصلي | المصدر الصّناعيّ |
|---|---|
| يشتقّ من جذر | يصاغ من اسم أو ظرف أو حرف |
| يدلّ على حدث | يدلّ على معنى مجرّد |
| يصاغ حسب أوزان مختلفة | له طريقة واحدة في الصياغة |

**لاحظ واستنتج**
> «فَتّشْ عنِ السّعادةِ الحقّة على ضَوْءِ العِلْمِ والعِرْفان. فإذا وجدتَ مكانَها قلقًا وسُخْطا وشقاءً فتلك  
> آياتُ الإنسانيّةِ الفاضلةِ الحقيقةِ بتطْهيرِ المجتمعِ منْ نَقَائصِه، والنّفسِ من أوْهامِها، الحقيقةِ ببلوغ السّعادةِ  
> الحقّة، إنّ سعادةَ ز نُونُوس لا تفضُل شقاءَنا - نحن دعاةَ العلْمِ والإصْلاحِ- إلاّ كما يَمْكُن أن يفضُل  
> الموتُ براحته المزعومةِ نعمةَ الحياةِ بمتاعبِها وكفاحِها»  
> نجيب محفوظ - خان الخليلي- ص 73.  
> تضمّن النّصّ اسما مصوغا على النّحو التالي: [ اسم+ ياء مضاعفة مسبوقة بكسرة+ ة] = الإنسانيّة:  
> فتغيّرت دلالة إنسان- بعد الزّيادة من المعنى الأصلي(الحيوان الناطق، الجنس)- تغيّرا كبيرا ، إذ أراد  
> المتكلّم بلفظة «إنسانيّة» معنى مجرّدا يشمل مجموع الصّفات المختلفة التي يختصّ بها الإنسان كالعقل  
> والشفقة والرحمة والمعاونة، والخير... وهو ما نجده في النعوت المفسّرة لهذا المصدر الصّناعي في نصّ  
> محفوظ : «... الفاضلة الحقيقة بتطهير المجتمع من نقائصه، والنّفس من أوهامها، الحقيقة ببلوغ السّعادة  
> الحقّة» ومثلها الحرّ والحريّة، والاشتراك والاشتراكيّة،والوطن والوطنيّة، والتقدّم والتقدميّة، والحزب  
> والحزبيّة، والبعد والبعديّة، والكيف والكيفيّة، والأنا و(الأنويّة/الأنانيّة)، والهو والهُويّة.  

« ز نُونُوس » : imprimé ainsi [sic].

**حلّل وطبّق**
> بالعودة إلى ما درست من مسائل حضاريّة ونصوص أدبيّة استحضر بعض المصادر الصناعيّة المعتمدة،  
> وبيّن أهمّ المعاني التي أفادتها.  

#### 3-6 التصغير (p.282–283)

**تذكّر واعرف**
> - تعريف التصغير[الصّرفي الاشتقاقيّ]: التصغير صيغة صرفيّة يجعل عليها الاسم ليفيد معنى التّصغير.  
> - صياغة التصغير: يصاغ التصغير على ثلاثة أوزان :  
> * فُعَيْلٌ (للاسم المتكوّن من ثلاثة أحرف): أهلٌ ← أُهيْلٌ  
> قال المتنبيّ : « مَنْ لي بِفَهْمِ أُهَيْلِ عَصْرٍ يَدّعِي — أنْ يَحْسُبَ الهِنْديَّ فيهم باقِلُ »  
> * فُعَيْعَلٌ(للاسم المتكوّن من أربعة أحرف): زَهْرَةٌ ← زُهيْرَةٌ  
> نَبَتَتْ بيْنَ مفاصِل صخْرٍ زُهًيْرَةٌ، ضحِكَ الجَبَلُ وقال: «كَمْ تحْتاجِينَ مِنْ زَمَنٍ لتَصيري جَبَلاً!»  
> * فُعَيْعيلٌ (للاسم المتكوّن من خمسة أحرف): كافُورٌ ← كُويْفيرٌ  
> قال المتنبيّ: « أَوْلى اللِّئامِ كُوَيْفِيرٌ بِمَعْذِرَةٍ — في كُلِّ لُؤْمٍ وَبعْضُ العُذْرِ تَفْنِيدُ»  
> إذا وقعت الألف في الاسم المصغّر حرفا ثانيا قلبت واوا: خالد ← خُويْلِدٌ  
> ذا وقعت الألف في الاسم المصغّر حرفا ثالثا قلبت ياء: كتاب ← كُتَيِّبٌ  

« زُهًيْرَةٌ » et « ذا وقعت » (pour إذا) : imprimés ainsi [sic].

⚠️ Le manuel range **زَهْرَةٌ ← زُهيْرَةٌ** sous « فُعَيْعَلٌ (أربعة أحرف) », en comptant la تاء ; la grammaire usuelle en fait un فُعَيْلة et vocalise فُعَيْعِل. Ne pas bâtir d'item sur ce classement ; **خالد ← خُويْلِدٌ** est sûr.

**معاني التصغير (p.282)**
> للتّصغير معان عدّة منها: التصغير الحقيقيّ: (الكريّات الحمراء..)، الاستحسان (...سويعات لذيذة)،  
> التقليل(في الغابة شجيرات)، تقصير المدّة الزمانيّة أو المسافة(وصلت قبيل موعد الإفطار /أسكن بعيد محطّة  
> القطار)، التودّد والعطف:( لي جُدَيْدَة ترأف بي)، الحسرة: (ضاعت قطيْطَتي)، السخرية والاستخفاف:  
> (أأنت شُوَيْعِرٌ؟)  

**لاحظ واستنتج (p.282)**
> تَرامتْ أمامَ عيْنيْه حديقةٌ غنّاءُ. وقفَ يُصِيخُ إلى أصْواتِ العصافير الصّغيرةِ. ويَعْجَبُ من تلك الفراخِ  
> التي تجرّبُ الطيرانَ لأوّلِ مرّةٍ تحت رعاية أمّهاتِها...، فهي لا تَمَلُّ المحاولةَ رغْمَ السقطاتِ، وهي تنعَمُ  
> ببعض التحليق.. ويتأمّلُ تلك الشجيراتِ الخضراءَ، وما ينساب بينها من ماءٍ دافق، تحتضنه سواقٍ  
> منتاسقةٌ... ويصرف في هذا الجمالِ البديع:الأشجارِ، والألوانِ، والشذى، والغناءِ...- سويعاتٍ  
> لذيذةً.. يقطعها يوميّا هنا قبيل الانخراط في زِحامِ المدينةِ، ومشقّةِ العملِ.. إنّه هنا يمارسُ كلَّ طُقُوسِ  
> الحريّةِ. فلِمَ الشَّكَاةُ إذن ؟  
> عبّر المتكلّم في هذا النّص عن التصغير بطرق مختلفة:  
> - التصغير المعجمي: الفراخ: صغار العصافير...  
> - التصغير التركيبيّ: العصافير الصّغيرة...  
> - التصغير الصرفيّ : الشجيرات، سويعات، قبيل.  

« منتاسقةٌ » : imprimé ainsi [sic].

**حلّل وطبّق (p.283)**
> نظم صفيّ الدّين الحلّي قصيدة في المدح، أكثر الأسماء الواردة بها مصغّرة، وقد اخترنا من مقدّمتها هذه  
> الأبيات الآتية، فهات أصل كلّ مصغّر فيها:  
> نَزَلَتْ جُوَيْرَهْ فَقَضَى حُقَيْقِي — وصَانَ حُرَيْمَتِي وَبَنَى مُجَيْدِ  
> وحَنَّ على كُسَيْرٍ في قُلَيْبي — كما حنَّ الأَبُيُّ على الوُلَيْد  
> (..) دُوَيْنَكَ يا أُهُيْلَ الجُودِ مِنّي — نُظَيْمًا في وُصَيْفِكِ كالعُقيْدِ  
> أُحَيْسِنُ مِنْ قُصَيْدِ، مِنْ قُبَيْلي — وأَحْلى مِنْ نَظَيِّمٍ مَنْ بُعيْدي  
> * اذكر المعاني التي أفادها التّصغير في ما يلي:  
> «عُدْتُ إلى مَوْطنِي، ودخَلْتُ غُرَيْفَتي الحبيبةَ، فانثالَتْ عَلَيَّ الذّكْرياتُ، هنا قَضّيْتُ أحلى سُويْعاتِ  
> حياتي، بَيْنَ لُعَبِي وكُتُيّباتي، وهناك في الأعلى، فُوَيْنيسٌ يمْلأُ المكانَ نورًا ، ويقاومُ معي ظلامَ اللّيالي، وفي  
> وَسَطِ هذا العُوَيْلَمِ طُوَيْوِلَةٌ عليْها وُريُقاتٌ وبعْضُ أقْلامٍ، وقدْ كانتْ على صِغَرِها مَجْمَعَ أُصَيْحابي، هُنا  
> تعلّمتُ وحَلُمْتُ، وهناَ تألّمتُ وحزِنتُ، هنا اسْتَمَعْتُ إلى آخِر حِكاياتِ جُديْدتي... وهنا كَتَبْتُ أوّلَ  
> مُحاولاتي الشّعريّة.. ما أعظمكَ مكاناً، وأجّلّك زماناً... ها قٌدْ عُدْتُ إليْكَ بيْتَنا الجَميلَ لأعيشَ مرّةً  
> أُخرى بينَ جَنباتِكِ... لأتنَفّسَ مرّة أُخرى هواءَكَ.. فأنْتَ أكبَرُ منَ النّسيانِ...»  

« وُصَيْفِكِ », « نَظَيِّمٍ مَنْ », « طُوَيْوِلَةٌ », « قٌدْ » : vocalisation imprimée [sic].

### Blocs de synthèse

- **Notions structurantes (8)** :
  1. **الجذر** : définition, ordre des lettres, types سالم / مضعّف / مهموز / معتلّ, ثلاثيّ / رباعيّ (p.267).
  2. **الوزن والصيغة** : مقاطع, ميزان ف-ع-ل, sens = صيغة + جذر (p.268–269).
  3. **الأفعال المزيدة ومعانيها** : onze أوزان et leurs sens (p.270–274).
  4. **صيغ المبالغة** : قياسيّة / سماعيّة, écart avec اسم الفاعل (p.275).
  5. **اسم التفضيل** : أركان, صوغ, مقارنة / مطلق (p.276–277).
  6. **الصفة المشبّهة** : ثبوت, أوزان (p.278).
  7. **النّسبة والمصدر الصّناعي** : règle, exceptions, valeur abstraite (p.279–281).
  8. **التصغير** : trois أوزان, sens, trois manières de l'exprimer (p.282–283).
- **Concepts / notions** : الحروف الأصول · الاشتقاق · المواضعة · المقطع الصوتيّ · فاء الكلمة / عينها / لامها · عناصر الزيادة · المجرّد / المزيد · الجعليّة · الصيرورة · المطاوعة · المشاركة التامّة / غير التامّة · التظاهر · الطلب · المبالغة والتكثير · المفضّل / المفضّل عليه · الثبوت والدوام · المنسوب / المنسوب إليه · المقصور / المنقوص / الممدود · تاء النقل · المعنى المجرّد · التصغير المعجميّ / التركيبيّ / الصرفيّ.
- **Vocabulaire officiel** : تذكّر واعرف، لاحظ واستنتج، حلّل وطبّق ؛ جذر سالم / غير سالم ؛ الميزان الصرفيّ ؛ صيغة، وزن ؛ أوزان قياسيّة / سماعيّة ؛ تفضيل مقارنة / تفضيل مطلق ؛ صفة مشبّهة باسم المفعول ؛ القاعدة العامّة للنّسبة ؛ المصدر الأصليّ / الصّناعيّ ؛ المصغّر.
- **Textes & exemples types** : trouver un جذر par le مضارع ou le مصدر (قال – يقُولُ ؛ خاف – خوْفًا) ; peser un mot (انتثر / افتعل) ; même جذر ou non (شاعر، شارع، عارش، راعش) ; sens d'un مزيد d'après la glose (أبْحَرْنَا، تَرَشّفَ، تَمَاوَتَتِ، اسْتَأْسَدَ) ; حامل / حمّال ; transformer une مقارنة en مطلق ; former une نسبة ; إنسان ← الإنسانيّة ; sens d'un تصغير (سويعات، جُدَيْدَة، قطيْطَتي، شُوَيْعِرٌ).
- **Bornes de scope** :
  - ✅ **INCLUS** : les règles, tableaux, exemples et exercices des p.267–283 ; les sens du مزيد **avec les exemples du manuel** ; les cas de نسبة et de تصغير listés.
  - ⛔ **EXCLU** :
    - sans le cadre « حسب الكتاب » : le partage قياسيّة / سماعيّة (p.275), la نسبة au مقصور après la troisième lettre (p.279) ; et tout item sur سماء ou ماء (p.279) ;
    - tout corrigé présenté comme officiel : les exercices n'ont **aucune réponse imprimée** ;
    - les dérivés annoncés sans leçon propre : اسم الفاعل, اسم المفعول, المصدر (seulement définis ou cités, p.269–270), اسم الآلة, اسم الزمان والمكان ;
    - les sens du مزيد **hors liste** du manuel, présentés comme siens ; les أوزان rares (افعوّل…) ;
    - le تصغير des mots de structure non traitée (جمع, مركّب, ألف en 4ᵉ position) ;
    - la prosodie : les signes V / – de p.268 ne servent qu'à noter les syllabes ;
    - coquilles et points fragiles à ne pas transformer en item : « اسم التّفصيل » (p.276) · تلقائيّا / افتعل (p.274 contre p.272) · فُعَيْعَلٌ et زُهيْرَةٌ (p.282) · « (حديث) » de p.273 · « ضائق في ضَيُق » (p.278).

## 4. Chapitrage retenu (→ alimente `manifest/2eme-sec-lettres.json`)

Chapitrage complet du manuel pour la **section Lettres** (**13 chapitres**, deux tomes).
Colonne **transcription** : ✅ = transcrit à profondeur de génération dans la présente fiche (les 13 chapitres
depuis le 2026-12-23). Colonne **opt.** : ✔ = `optional: true`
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
| 6   | `06-tajdid-shir-qarn-thani` | المحور الثاني : التجديد في الشّعر العربيّ في القرن الثاني للهجرة                       | `201202` · p.85–173          | ✅            | —    |
| 7   | `07-nadira`                 | المحور الثالث : من أشكال القصّ في الأدب العربيّ القديم — النّـادرة                     | `201202` · p.174–222         | ✅            | —    |
| 8   | `08-tawasul-shafawi-1`      | التواصل الشفويّ (1) : العلاقات بين الشّباب — المرئيّ والمكتوب                          | `201202` · p.223–241         | ✅            | ✔    |
| 9   | `09-waraqat-lughawiya-1`    | ورقات لغويّة (1) : التعبير عن الزمان في اللغة العربيّة — التركيب التلازميّ             | `201202` · p.242–252         | ✅            | ✔    |
| 10  | `10-romantiqiya`            | المحور الرابع : الرّومنطيقيّة في الأدب العربيّ                                         | `201203` · p.5–101           | ✅            | —    |
| 11  | `11-riwaya-khan-al-khalili` | المحور الخامس (المسلك الآداب) : الرّواية — خان الخليلي لنجيب محفوظ                     | `201203` · p.102–173         | ✅            | —    |
| 12  | `12-tawasul-shafawi-2`      | التواصل الشفويّ (2) : التقدّم العلمي والتّكنولوجي إلى أين؟ — حوار الحضارات             | `201203` · p.238–265         | ✅            | ✔    |
| 13  | `13-waraqat-lughawiya-2`    | دلالات الصيغ الصرفيّة : الجذر والصيغ والأوزان — صيغ الأفعال المزيدة — دلالات بعض الصيغ | `201203` · p.266–283         | ✅            | ✔    |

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
> texte p.105). Ne pas re-dériver les bornes du فهرس. La p.173 est la fin du
> ثبت du chapitre 6 (constaté le 2026-12-23) ; la garde du محور suivant est p.174.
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
- **Divergences signalées** : aucune divergence de scope. L'écart d'intitulé relevé le 2026-07-30 entre la page de
  garde p.266 du tome 2 et le فهرس p.287 est **tranché** (2026-12-23) : la garde porte à la fois « ورقات لغويّة » et
  « دلالات الصيغ الصرفيّة », et ses trois volets sont les trois entrées du فهرس.

## 6. Incertitudes / à revérifier

- **Profondeur atteinte** : les 13 chapitres du §4, à profondeur de génération.
- **Pages lues, par source** : `201202` (256 p.) : **p.1–256** ; `201203` (288 p.) : **p.1–173, p.174–180,
  p.234–288**. Non lues : `201203` p.181–233 (théâtre, ⛔ hors scope de la section Lettres).
- **Méthode du 2026-12-23 (C6–C13)** : couche texte décodée (voir plus bas), **contrôlée à l'image** sur toutes
  les pages portant les vers d'un texte choisi, toutes les ورقات منهجيّة, tous les tableaux et toutes les ورقات
  لغويّة, plus un sondage d'au moins 1 page sur 10 du reste.
- **Pagination** : les numéros cités sont les **pages imprimées**, qui coïncident avec les **pages physiques
  du PDF** (offset nul vérifié sur les deux tomes : couverture = page 1, مقدّمة = page 3, فهرس النّصوص =
  p.253 / p.284). ⚠️ Les **pages de garde de محور ne portent pas de numéro imprimé** : leur numéro est déduit
  de la séquence continue (ex. tome 1 : 222 → [223] → 224).
- ⚠️ **La couche texte de ces deux PDF est EXPLOITABLE** — l'affirmation contraire (2026-07-30) était fausse.
  Les polices `AXt*` rendent un mojibake latin en ordre visuel, mais chaque code est une forme d'une lettre (table :
  `programme/6eme-base/arabe.md` §7), **harakat comprises** : `k l m` = ً ٌ ٍ ; `n o p` = َ ُ ِ ; `q` = ّ ; `r` = ْ ;
  `s t u` = َّ ُّ ِّ ; `v w x` = ًّ ٌّ ٍّ ; `C`/`E`/`B`/`D` = hamza sur, hamza sous, madda, hamza du و. Recette : lire les
  caractères avec leurs coordonnées (`pdfplumber`), rattacher chaque signe à la lettre qui le **suit** dans le flux, trier
  par abscisse décroissante, un blanc large = césure. Contrôle : 0 signe orphelin sur 383 pages. Restent à lire
  à l'image : tableaux à colonnes, titres en arc ou verticaux. Le texte garde les coquilles du manuel.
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
