# Audit de `12-waraqat-manhajiya` : **ne part pas en l'état** (2 BLOCKER, 9 MAJOR, 16 MINOR)

Avec le script joint, il ne reste à ma connaissance ni BLOCKER ni MAJOR.

**Contrôles**
- **Questions** : 29 sur 29 re-résolues. Une clé est fausse à la lettre (B2). Aucune autre clé n'est fausse.
- **Citations** : toutes les expressions entre « … » ont été comparées par script à la fiche, à la couche texte des dix pages et aux 22 transcriptions d'examens. Aucune n'est inventée ni mal paginée.
- **Sujets de bac** : les onze sujets cités sont recopiés à la lettre, voyelles comprises, avec la bonne année et la bonne session. Seule la session manque pour 2018 (`04-defi` q5).
- **Pages vues à l'image** : les dix (271 à 275, 369 à 373).

**Script** : `/tmp/claude-0/s/038429364870/scratchpad/aud12/fix12.py`
- Commande : `python3 fix12.py /home/user/yahia-quest-content`, puis Prettier sur le dossier du chapitre.
- Il vérifie par `assert` l'unicité ou le texte exact, et n'écrit rien si un contrôle échoue. Une seconde exécution est refusée.
- Il n'a tourné que sur une copie. Le dossier du chapitre dans le dépôt est identique à ce qu'il était au début de l'audit.
- ⚠️ Il modifie aussi trois libellés dans `content/misconceptions.json` (m16), fichier partagé avec les autres auteurs. Lance-le quand personne n'y écrit.

**Résultats des commandes**
- **Sur le dépôt** : `qa:strict` et `tranche --changed` s'arrêtent sur le chapitre 15, dont `quiz.json` manquait. Ce n'est pas la faute du 12.
- **Sur la copie, corrections appliquées, sans les chapitres 14 et suivants** :
  - `content:check`, `qa:strict` (0 erreur, rien sur ce chapitre) et `figures:check` passent ;
  - `tranche --subject arabic-bac-lettres --chapters 12` : 0 clé la plus longue sur 26, positions a6 b9 c7 d4, 0 paire proche ;
  - patron de notion : 0 constat, avant comme après.
- **À relancer dans le dépôt** : `tranche --changed --fresh --strict-lessons`, impossible sur la copie sans git.

## Points à trancher
1. **نغمة** : non, pas toujours une seule. `quiz` q3 et les deux phrases de l'exemple du cours sont à la 1ʳᵉ personne : d'après p.369, la الغنائيّة s'y défend autant que الانكسار (M1). `02-boss` q6 et l'appariement de `01-pratique` q4 sont univoques.
2. **2017 et 2019** :
   - 2019 (q1) : la clé est la seule bonne lecture, mais « أيّ تقطيع » laissait croire à un découpage unique. L'énoncé porte maintenant sur la relation (m9).
   - 2017 (q2) : la clé est la seule bonne parmi les options. L'énoncé dit maintenant « أيّ خطّة من هذه » (m10).
3. **Questions d'ordre** : un seul ordre dans les deux cas. Celle de `04-defi` se résolvait par ses seuls connecteurs (M5).
4. **Composantes de l'argumentation** : rien n'est figé. Le cours donne les trois plans et les variantes de p.272, et `02-boss` q1 porte sur un paragraphe donné.
5. **تحليلي / نقدي et les deux طرائق** : les tableaux sont conformes à p.371-373, y compris التعديل / التقويم. Deux erreurs subsistent autour (B1, B2).
6. **Raisonnement** : définitions exactes, aucun mot `[sic]` ou `[?]` repris. Mais القياس n'est pas défini, et une règle est fausse (M2, M3).
7. **الملفّ et التقييدات** : à garder. La section est au programme et courte, et ne compte pas comme neuvième notion. J'y ajoute un geste à faire (m15).
8. **Gestes ou définitions** : surtout des gestes. Il manquait les deux principaux : un paragraphe rédigé et une conclusion (M6).
9. **Phrases inventées** : toutes annoncées, sauf les solutions des sujets 2013 et 2014 (m14).
10. **Doublons avec 05, 06 et 11** : aucun. Une divergence de vocabulaire avec le 05 est à signaler à l'élève (m13).

## BLOCKER
**B1. `cours.md`, الجوهر, `::: verifie`** : la réponse est fausse. « وفي الثانية يلي كلّ فكرة إثباتُها » ne dit rien de la place du دحض, qui est pourtant la question. Remplacement :
- Question : `خطّة تلميذ: إثبات الأولى، إثبات الثانية، دحض الأولى، دحض الثانية، تأليف كلّيّ. أيّ الطريقتين اتّبع؟`
- Réponse : `الطريقة الأولى: جمع الإثبات كلّه، ثمّ جاء الدحض كتلة بعده. ولو اتّبع الثانية لدحض الفكرة الأولى قبل أن ينتقل إلى التالية.`

**B2. `quiz` q5** : après l'إثبات du premier élément vient « مباشرة » l'استنتاج (تأليف جزئيّ, p.372), et non l'élément suivant. La clé est donc fausse, et la question rejouait le `verifie`. Remplacement :
- Énoncé : `مقال تحليليّ، لا نقديّ، أطروحته ذات عنصرين. ما الذي يلي فقرة العنصر الثاني؟`
- a `دحض كلّ عنصر من العنصرين دحضا جزئيّا`
- **b** `جمع التأليفين الجزئيّين وتقويم النتائج`
- c `تعديل المعطى في ضوء ما دُحض من العنصرين`
- d `الخاتمة بغلق الموضوع وفتحه على أفق`
- Le cours gagne la phrase qui l'enseigne : `وفي المقال التحليليّ يجمع التأليف الكلّيّ التآليف الجزئيّة، ويكشف الروابط بينها، ثمّ يقوّم النتائج (ص 372).`

## MAJOR
- **M1. نغمة**
  - `quiz` q3 → `أغلق صاحب المصنع أبوابه، فعاد العامل إلى بيته صامتا، ونظر إلى أولاده فبكى. ما النغمة الغالبة؟`
  - Clé c → `الانكسار، لأنّ فيها ألما في مواجهة وضع صعب`. La الغنائيّة devient un distracteur, réfuté par le récit à la 3ᵉ personne.
  - L'exemple du cours passe à la 3ᵉ personne.
  - Règle ajoutée : `وإذا تكلّم المبدع عن حزنه هو، اجتمعت الغنائيّة (الذات) والانكسار (الألم): سمّ النغمتين، واذكر علامة كلّ منهما.`
- **M2. `cours.md`, methode « فحص في ثلاث », étape 3** : règle fausse (« من نفي الكلّ إلى نفي البعض والبقيّة »). Remplacée par deux sauts à éviter, chacun avec un exemple :
  - `من « ليس كلّ » إلى « لا شيء »`
  - `من الشرط إلى عكسه`. Ce second point, testé par `04-defi` q4, n'était pas enseigné.
- **M3. Termes testés ou employés sans être enseignés**
  - Le tableau gagne deux lignes : القياس (`قول مؤلّف من أقوال، إذا سُلّم بها لزم عنها قول آخر`, p.274) et التناقض (p.275). الوهميّات est glosé.
  - `02-boss` q5 option d (« بالجنس والفصل », jamais enseigné) → `ناقض نفسه حين نفى التسلية ثمّ عاد فأثبتها`
- **M4. Formules des sujets** : quatre questions portent sur سوى، لا يقتصر… بل، لئن… فإنّ et كلّ, et le cours n'en expliquait aucune. Tableau de cinq lignes ajouté dans تفكيك الموضوع, annoncé « من وضعنا ».
- **M5. `04-defi` q3** : l'ordre se lisait dans « بعد الفراغ من الأولى » et « السابقين », sans connaître la méthode. Refaite en cinq étapes neutres (إثبات 1، دحض 1، إثبات 2، دحض 2، تعديل). L'ordre de la première méthode devient l'erreur possible. Clé d, e, b, a, c.
- **M6. Gestes absents du cours**
  - L'exemple 2013 contient maintenant un paragraphe rédigé en trois temps, sur `« رِدي حِياضَ الردَى »` et `« للشَّاءِ والنَّعَمِ »` (المتنبّي, النصّ 6, ص 49, vérifié).
  - L'exemple 2014 gagne une clôture et une ouverture.
- **M7. Exemple 2013, étape 4** : il prêtait au sujet un « اشتراك تامّ » qu'il n'affirme pas → `يجعل القول الفروق في التعبير والتصوير. فهل بينهما فروق في القيم أيضا؟`. L'étape 5 est mise au conditionnel.
- **M8. `04-defi` q5** : l'énoncé donnait la réponse (« وتسكت عن… »).
  - Nouvel énoncé : sujet complet, puis `كتب تلميذ في عرض الموضوع (من وضعنا): يرى بعضهم أنّ شعر الحماسة فنّ وصناعة. ثمّ أعلن تمشّيه. ما الحكم على عرضه؟`
  - Clé d → `مرفوض، لأنّه أسقط وسائل هذه الصناعة`
- **M9. Deux `verifie` rejoués par `03-revision`**
  - q1 reprenait la phrase « يظنّ… وهو ». Le `verifie` devient : `تبدو السماء زرقاء لأنّ الهواء يبعثر الضوء الأزرق أكثر من الأحمر. في الجملة لأنّ: أهي حجاجيّة؟` (réponse : non, تفسيريّة).
  - q2 reprenait « حلّل وادعم ». Le `verifie` devient : 2016 principale, `« ما مدى صحّة هذا القول ؟ »`, et le mot qui décide du type.

## MINOR (tous dans le script)
- **m1. `quiz` q1** : étiquette de c corrigée ; l'explication traite maintenant la phrase sur le soutien au tourisme.
- **m2. `quiz` q2** : « ما الخلل؟ » éliminait d'office l'option « سليمة » → `ما الحكم على هذا الاستدلال؟`, options homogènes.
- **m3. `quiz` q4** : étiquette de c → `rawabit`.
- **m4. `01-pratique` q3** : contradiction entre parole et acte, alors que p.272 dit « تناقضه في أقواله ». Deux paroles contradictoires à la place ; le distracteur « برهانا رياضيّا » est remplacé.
- **m5. `01-pratique` q2, q4, q5** : « المنهج » → `كتاب النصوص` ; la phrase épique ne copie plus le `verifie` et ne contient plus « البطل » ; mention « الأحرف مختلطة » retirée ; `يُعالَج به الموضوع المعروض`.
- **m6. `01-pratique` q6** : la clé répétait « رأيك » → `أن تحلّل الأطروحة ثمّ تناقش حدودها`
- **m7. `02-boss` q2, q3** : distracteur absurde remplacé. « الحرفيّين » → `لجمهور لم يدرس الرياضيّات` : la cause est dans le texte et le métier n'est plus visé.
- **m8. `03-revision` q2, q3, q5** : clé de q2 → `تحليليّ، لأنّ المطلوب تحليل وإبراز بلا نقاش` ; énoncé de q3 accordé aux options ; deux distracteurs de remplissage remplacés en q5.
- **m9. `04-defi` q1** : `أيّ قراءة تحفظ العلاقة بين طرفي الجملة؟` ; clé → `تنوّع الخيال مسلّم به، ومعه اعتماد العقل في المواقف`
- **m10. `04-defi` q2, q4** : q2, option d (« النثر ») remplacée par le hors-sujet courant (définir la poésie, énumérer les poètes) ; q4, clé allongée, car nettement la plus courte.
- **m11. `03-revision` q6** : « عنوان تمهيد » → `تمهيد لمقال عن شعر الحماسة` ; clé → `إطلاقه حكما تمجيديّا قبل التحليل`
- **m12. `cours.md`, tableaux** : cellule tronquée complétée (`من نظرة إلى أخرى`) ; ligne `الأمران معا` ajoutée aux types de sujet.
- **m13. `cours.md`, الإقناع** : une phrase relie ce sens large à l'opposition إقناع / اقتناع du chapitre 05 (ص 114).
- **m14. `cours.md`, exemples 2013 et 2014** : `(الحلّ من وضعنا)` ajouté aux titres ; consigne de 2014 citée ; citation de p.372 reprise avec « يكون ».
- **m15. `cours.md` (الأدوات) et `resume.md`** : geste de prise de notes ajouté ; deux puces du résumé alignées sur le cours.
- **m16. Étiquette `arabe.maqal.muqaddima`** : elle disait seulement « tu acceptes un défaut », alors que plusieurs distracteurs rejettent un trait permis.
  - fr → `Tu confonds, dans l'introduction, ce qui est permis et ce qui est à éviter`
  - ar → `تخلط في المقدّمة بين ما يجوز وما يحسن تجنّبه`
  - en : aligné de même. Seul ce chapitre l'utilise.

**Reste ouvert** : après correction, la section تفكيك الموضوع compte environ 64 lignes pour un repère de 60, et الجوهر 61. `qa:strict` ne les signale pas, et je n'y couperais rien.
