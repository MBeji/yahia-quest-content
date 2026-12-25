# Audit `04-hamasa-ibn-hani` : **NE PART PAS** (1 BLOCKER, 6 MAJOR)

- **Questions** : 29 re-résolues (5 quiz, 24 exercices). Aucune clé de QCM fausse. Un ordonnancement admet deux réponses (B1).
- **Citations** : 190 passages entre « » passés au script contre la fiche. Aucun vers inventé, retouché ou mal attribué. Les écarts sont des mots repris sans voyelles ou avec l'article. Une citation de critique est tronquée (M1).
- **Images relues** : p. 16, 75, 76, 78 à 83, 85, 87, 89 à 91, 93, 94. Les autres pages citées n'ont été contrôlées que par la fiche.
- **Moteur** : `content:tranche` est vert (clé la plus longue 2 % sur la matière, aucune dans ce chapitre ; 0 paire proche). `content:qa:strict` : aucun constat sur ce chapitre dans la sortie filtrée ; je n'ai pas relevé son code de sortie global.
- **Remplacements** : longueurs des QCM mesurées et vers des M2 et M4 retrouvés dans la fiche. Rien n'a été appliqué, donc aucun gate n'a tourné sur les nouveaux textes.

## Points à trancher

**1. Texte 13, v.11-12 : les trois expressions visent le Domestique. La clé `a` de `02-boss` q4 est juste.**
- Manuel p. 80-81 : « جحدر » est glosé « الرّجل الجعد القصير ». C'est un sobriquet, pas un nom propre. « في باعِهِ قِصَر » le décrit, par contraste avec « باعِ الخِلافَةِ ».
- « ذمَّ » (v.12) garde le même sujet, que « سامَتْهُ » et « وهو نزيل » reprennent. « الجزيرة » est la Sicile et le complément de « ذمّ » : le poète ne la blâme pas.
- Les questions 3 et 4 p. 81 rapportent cette « صورة مهينة » au « قائد الروم » / « الدمستق ».
- Le « (...) » après le v.10 laissait un doute : le vers coupé pouvait nommer Manuel. J'ai lu le poème entier sur Wikisource (https://ar.wikisource.org/wiki/يوم_عريض_في_الفخار_طويل). Les vers coupés s'adressent au même « tu » que « قل للدمستق » : « رمتُ الملوكَ… وأنتَ ضئيل », « وأنتَ مؤخَّرٌ ». Manuel n'y est cité qu'à la 3ᵉ personne, bien avant. **Ne pas citer ces vers dans le chapitre** (hors manuel).
- Le tableau de la notion 5 est donc correct. Seul un distracteur de q4 est à changer (m1).

**2. Texte 15 : « أقرب إلى الإنذار » est défendable et assez prudent, mais mal prouvé.**
- Le manuel pose la question sans y répondre (p. 88, q. 7).
- Le cours conclut par élimination : pas منصفة, donc منذرة. Or la définition p. 16 donne une preuve directe : mettre en garde contre « هجوم كاسح أو كارثة مهلكة ». Les v. 11, 13 et 14 le font.
- Texte de remplacement en m2.

## BLOCKER

**B1. `04-defi.json` q5 (ordre) : deux ordres défendables.** L'option « ربط المقال بالمسألة » peut ouvrir ou clore le paragraphe. Le cours (notion 8) enseigne « الظاهرة، ثمّ الأثر، ثمّ المعنى » sans phrase d'ouverture ; b-c-a-d se défend donc.
- prompt : `موضوع المقال: الوصف عند ابن هانئ في خدمة الحماسة. رتّب أجزاء فقرة عن الأسطول تبدأ بإعلان فكرتها.`
- option d : `إعلان الفكرة: وصف الأسطول يتجاوز التزيين`
- explanation : `تبدأ الفقرة بإعلان فكرتها، ثمّ تحدّد الصورة، ثمّ أثرها، ثمّ الوظيفة التي تثبت الفكرة. تقديم الوظيفة قبل الصورة يجعلها دعوى بلا دليل.`
- La clé d-b-c-a ne change pas.

## MAJOR

**M1. `cours.md`, notion 7, tableau, ligne « عليه | المصدر نفسه » : citation tronquée qui durcit le jugement.** L'image p. 82 porte « حتّى أتى شعره **في بعض الأحيان** كثير الألفاظ قليل المعاني ». La restriction a disparu.
- Cellule : `« أتى شعره في بعض الأحيان كثير الألفاظ قليل المعاني » (ص 82)`
- La fiche a la même coupure (tableau « عليه : الجلبة ») : à corriger dans `parts/C04.md` et dans `arabe.md`, sinon le contrôle des citations signalera la phrase.

**M2. `02-boss.json` q3 (ordre, d3) : rappel classé difficile.** Trois des quatre extraits (cause, faits, sauveur) sont ceux du cours, et l'ordre est celui de son tableau. Mettre des vers qui n'y sont pas :
- a : `« حتّى لقد رَجَفَتْ ديارُ ربيعةٍ »`
- b : inchangé
- c : `« فتربّصوا، فاللهُ مُنْجِز وَعْدِهِ »`
- d : `« مِن كلّ مُسْوَدِّ الضميرِ قَد انْطَوَى »`
- explanation : `يعاين حال الدين، ثمّ يذكر السبب: خدم « مسودّو الضمير » تولّوا الأمر، ثمّ الوقائع: ارتجاف الديار، ثمّ يبشّر بانكشاف الشدّة. تقديم البشارة على التشخيص يضيّع منطق الاستنهاض.`
- La clé b-d-a-c ne change pas (v. 1, 3, 10, 15).

**M3. `02-boss.json` q6 : la clé est la seule option nuancée, et la question rejoue le `::: verifie` de la notion 7** (العمدة et les images graduées de la flotte).
- prompt : `يقول تلميذ: شعر ابن هانئ جلبة ألفاظ لا معنى فيها. أيّ ردّ يسلّم بالمأخذ ثمّ يعارضه بشاهد من شعره؟`
- a : `قد تكثر الألفاظ في شعره، لكنّ ابن خلّكان قدّمه على شعراء المغرب` (63)
- **b (clé)** : `قد تعلو الجلبة في شعره، لكنّ تكرار بيت الوداع يصوّر الحيرة` (58)
- c : `قد تعلو الجلبة في شعره، لكنّ الحماسة لا يُطلب فيها المعنى` (57)
- d : `قد يقلّ المعنى في شعره، لكنّ كثرة الغريب فيه تدلّ على علمه باللغة` (65)
- explanation : `بيت الوداع شاهد من شعره: تكرار « لم أدر » و« كيف » يحمل معنى الحيرة، فليس لفظا فارغا. أمّا رأي ابن خلّكان فشهادة ناقد لا شاهد شعريّ، وكثرة الغريب تثبت العلم باللغة لا المعنى، والحماسة لا تُعفى من المعنى.`

**M4. `04-defi.json` q6 : rappel classé d3.** La clé reprend deux lignes du tableau de la notion 2, et aucun distracteur ne contient d'image comparable.
- prompt : inchangé
- **a (clé)** : `« بناءٌ على غيرِ العَراء مَشيدُ » مع « مِنَ الطير إلاّ أنّهنّ جوارحٌ »`
- b : `« مِن الراسياتِ الشُّمِّ لولا انتقالُها » مع « مِنَ الطير إلاّ أنّهنّ جوارحٌ »`
- c : `« وللهِ ممّا لا يرَوْنَ كتائبٌ » مع « أَطاع لها أنّ الملائكَ خلفَها »`
- d : `« بُرودُ أميرِ المؤمنين، بُرُودُهُ » مع « له حُلُلُ الإكرام، خُصَّ بِفضلِها »`
- explanation : `البناء المشيد من العمران، والطير الجوارح من الطبيعة، وكلاهما يصوّر السفن. الجبال والطير طبيعة كلّها، والبرود والحلل حضارة كلّها، والكتائب والملائك مدد غيبيّ؛ فلا مزج في هذه الأزواج.`
- Longueurs : 70 / 78 / 69 / 77.

**M5. `02-boss.json` q2 : indice de forme.** La clé est la seule option avec des guillemets et la seule qui ne commence pas par « التكرار ».
- d : `التكرار يسلب الحصون وظيفتها، والموج يصوّر كثرة الرماح` (53 ; les autres : 81 / 48 / 47)

**M6. `content/misconceptions.json` : quatre libellés `fr` écrits en arabe, tous portés par ce chapitre.**
- `wasf-jard` : `Tu lis la description de la machine de guerre comme un inventaire et tu oublies sa fonction épique`
- `hukm-3ala-al-3aqida` : `Tu juges la croyance du poète au lieu de montrer comment l'éloge s'en sert`
- `ghulu-harfi` : `Tu lis l'hyperbole comme un fait réel ou comme un mensonge sans fonction`
- `tahassur-buka` : `Tu lis le regret du poète comme une simple plainte et tu oublies qu'il appelle à agir`

## MINOR

**m1. `02-boss` q4, option b** : l'énoncé dit que c'est le Domestique qui blâme, donc « حكم من الشاعر » s'élimine à vue. Remplacer par `هو خبر صادق عن أرض موحشة تكثر فيها السباع` (41), étiquette `arabe.hamasa.ghulu-harfi`.
- explanation : `الجزيرة عرين أسود أذاقته الهوان وهو فيها « نزيل »، فذمّه لها صادر عن مهزوم. الضراغم هنا أهلها المقاتلون لا سباع حقيقيّة، و« نزيل » تهكّم لا إشفاق.`

**m2. `cours.md` notion 6, `::: propriete`** : remplacer de « **حدّ** » à la fin par :
`**حدّ**: أهو من المنذِرات أم من المنصِفات (الفصل الأوّل)؟ لا يذكر للروم صلابة ينصفهم بها، ويحذّر من خطر يقترب من المقدّس: « والحجازُ على شَفا »، ثمّ ذكر مكّة وقبر النبيّ. فهو أقرب إلى المنذِرات، وإن كان يتحسّر أيضا على ما ضاع.`

**m3. `cours.md` notion 5, tableau** : « جحدر » n'est pas expliqué. Dans la cellule Effet de « التقابل » : `قصير أمام طويل؛ سمّاه الشاعر جَحْدرا، أي الرجل القصير (ص 81)`.

**m4. `02-boss` q1, clé b** : « يحمي من وراءه » contredit le vers, où les anges sont derrière la flotte. Remplacer par `أنّ الملائكة تسند الأسطول كالمعقل الذي يحمي صاحبه` (49 ; les autres : 55 / 42 / 38).

**m5. Étiquettes `tarafayn-khalt` qui ne disent pas l'erreur commise** : à retirer de `01-pratique` q6 a, `02-boss` q1 a et `03-revision` q2 b. Retirer aussi `tahassur-buka` de `04-defi` q3 c.

**m6. `01-pratique` q4, l4/r3** : deux mots pour une seule définition, et « مَنيعةٌ » qualifie les collines.
- l4 : `« ممنوعٍ صَيَاصِيهَا »`
- r3 : `محميّة حصونُها لا تُنال`

**m7. `04-defi` q1, option c** : absurde (les « doigts » de l'ennemi). Remplacer par `هجاء يصوّر خصما عاجزا تتلاعب به الأفلاك` (39).

**m8. `03-revision` q6 et `04-defi` q4** : même vers, même idée (l'effroi du roi des Roum). Dans q6, remplacer l2 par `« عليها غمامٌ مُكْفَهِرٌّ صَبِيرُه »` et r1 par `تهويل منظر السفن`. Début de la 2ᵉ proposition de l'explication : `والثاني يهوّل منظر السفن`.

**m9. `cours.md` notion 1, `::: verifie`** : répète l'exemple qui précède. Remplacer par :
- question : `يقول اليعلاوي إنّ ابن هانئ « يغمط جهاد الناصر الأمويّ ». كيف يفسّر انتماء الشاعر ذلك؟`
- réponse : `الناصر خليفة بني أميّة، وهم خصم الدولة التي ينصرها الشاعر؛ فالإقرار بجهاده يرفع الخصم، ولذلك ينقصه حقّه.`

**m10. `cours.md`, langue** :
- notion 2, tableau : `شكل حضاريّ يحمل داخله` (« تحمل » est fautif).
- notion 4 : « نصّ 13 » devient `النصّ 13`.
- notion 6 : « نصّ 15 لا يحتفل » devient `النصّ 15 لا يحتفل`.

**m11. `cours.md` notion 3, piège** : les parenthèses attribuent au manuel une répartition qu'il ne donne pas (p. 92, il la demande). Après « والأخرى أفقيّة عن قرب », écrire : `ويمكن أن نضع في الأولى الأفق والجيش اللجّة، وفي الثانية الحلل والخيل بسروجها والأعلام والحجّاب.`

**m12. `cours.md` notion 7** : « الغلوّ » est dans le titre sans être expliqué. Ajouter sous la définition, hors guillemets : `والغلوّ مبالغة تبلغ أقصاها، ويراه المدايني خاصّة عند الحديث عن الإمام (ص 93).`

**m13. `cours.md` notion 8** :
- « قلب العبارة » (fiche, notion 7) manque. Ligne à ajouter au tableau : `| قلب العبارة (ص 89) | « والشامُ قد أَوْدَى وَأَوْدَى أهلُه » | عكس الترتيب يجمع الأرض وأهلها في هلاك واحد |`
- Verifie sur جعفر : rétablir `‖` entre « الندى » et « ويا جعفر ». Début de la réponse : `تكرار النداء واسم الممدوح، ويعدّه المدايني من الجناس اللفظيّ؛`

## Reste à faire
Appliquer les corrections, puis relancer `content:check`, `content:qa:strict` et `content:tranche`. `content/misconceptions.json` est déjà modifié dans l'arbre de travail, sans doute par un autre agent : coordonner M6 avec lui.
