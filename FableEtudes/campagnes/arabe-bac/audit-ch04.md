# Audit — arabe-bac, chapitre 04

Auditeur indépendant (contexte vierge), 2026-12-25. Issue : 29 points corrigés ; la contre-vérification a laissé 4 retouches d'une ligne, appliquées telles que proposées par l'auditeur, sans nouvel audit (il ne l'a pas jugé nécessaire).

## Audit ch04 `04-idafat-alim-arabi` : **À CORRIGER**

- **Citations** : 178 passages entre « » retrouvés dans la fiche par script (tashkeel et tatweel retirés, `(...)` = coupure). Les 57 non trouvés, relus un à un, sont des exemples inventés, des mots de liaison ou des rappels d'options. Aucun auteur, ouvrage, vers ou verset étranger à la fiche.
- **Questions** : 32 résolues à l'aveugle (8 quiz + 24 missions), **0 divergence avec la clé**, aucune seconde option pleinement défendable.
- **Gates** : `content:check`, `qa:strict` et `figures:check` ne nomment pas le chapitre. `content:tranche` : 0 clé la plus longue, 0 paire proche.
- **Doublons avec 01-03** : aucun net, sur lecture des énoncés.

## BLOQUANT

**1. `cours.md` l.112 et l.136 : faute d'orthographe dans la leçon sur la hamza.**
- Texte : « أَالطّبيبُ حضرَ أم الممرّضُ؟ » et « أَالدّرسَ راجعتَ أم التّمارينَ؟ ».
- Devant « ال », la hamza d'interrogation donne une مدّة : « آلطّبيبُ », « آلدّرسَ ».
- Le plus simple est d'éviter « ال » :
  - l.112 : « أَطبيبٌ حضرَ أم ممرّضٌ؟ » (réponse : ممرّض) ;
  - verifie : partir de « أَراجعتَ درسًا؟ » vers « أَدرسًا راجعتَ أم تمرينًا؟ ».
- « أَبالطّائرةِ » et « أَأنتَ » sont justes.

**2. `cours.md` l.128 : règle du تصوّر avec « أم ».**
- Texte : « ويأتي مقابلُها بعد «أم»، وهذا ممّا درستَه قبلُ ».
- (a) Le renvoi n'est pas étayé : la fiche dit « أم المعادلة non traitée » (EXCLU), et je n'ai trouvé « أم » dans aucun cours d'arabe-1ere-sec ni du bac 01-03.
- (b) « يأتي » est trop absolu : le مُعادِل peut être omis.
- (c) l.121 fait de « أم » la preuve du تصوّر, alors que le critère est ce que le locuteur sait déjà.
- Correction propriété : « في التّصوّرِ يكونُ الحدثُ معلومًا للسّائل، فتلي الهمزةَ الكلمةُ المسؤولُ عنها، ويُذكرُ مقابلُها غالبًا بعد «أم» (وقد يُحذفُ إذا فُهم). » Supprimer « وهذا ممّا درستَه قبلُ ».
- Correction étape 2 : « المجهولُ عنصرٌ واحد: الوسيلة، **لأنّ** السّفرَ نفسَه ثابتٌ عند السّائل، و«أم» تعرضُ البديل. »

**3. `quiz.json` Q5, `03-revision` Q1, `01-pratique` Q1 : clé repérable à « أم ».**
- Dans les trois, seules les bonnes réponses au تصوّر portent « أم ». Le même savoir est testé trois fois, avec le même indice visuel.
- Garder pratique Q1, réécrire rév. Q1 avec « أم » dans toutes les options. Exemple : « يعلمُ السّائلُ أنّ خريطةً رُسمت، ويجهلُ مَن رسمَها. أيُّ سؤالٍ يناسبُه؟ »
  - « أَأنتَ رسمتَ الخريطةَ أم أخوك؟ » (clé)
  - « أَخريطةً رسمتَ أم جدولًا؟ »
  - « أَأمسِ رسمتَ الخريطةَ أم اليومَ؟ »
  - « أَبالقلمِ رسمتَ الخريطةَ أم بالحاسوبِ؟ »
- Quiz Q5 : retirer aussi « الآن » de « أَقرصًا ركّبتَ أم عمودًا الآن؟ », mot parasite qui sonne faux ; le rappel de l'explication change avec.

**4. `04-defi` Q5 : doublon de `02-boss` Q6 et redite du cours.**
- Clé « قد يحصلُ الجمعُ دون أداةٍ ظاهرة » ≈ boss Q6 « قد تترابطُ جملتان دون أداةِ ربط ». Distracteur « لا يحصلُ الجمعُ إلّا بواوٍ ظاهرة » ≈ « لا يترابطُ الكلامُ إلّا بأداةٍ ظاهرة ».
- L'énoncé contient déjà la clé (« وإن لم يظهر اللّفظ الدّالّ على الجمع »), et le cours la dit mot pour mot (الرّوابط, étape 1).
- Réécrire en transfert sur « إذا » : une phrase au واو à transformer en règle générale.

**5. `04-defi` Q1 : rejoue le quiz.**
- « العبقريّ » = quiz Q8 (et boss Q4 inversé) ; « يَرَى بَعْضُ المُسْتَشْرِقِينَ » = quiz Q1 ; « لذلك أرَدْنا » = quiz Q7 ; « عبارة عن » = ligne du tableau du cours.
- Prendre d'autres passages. Exemples : « ولاَ يَزَالُ مَبْدَأ مِضَخّةِ المِكْبَسِ مُسْتَعْملاً » (valeur) ; « إنّهُمْ كَانُوا يُجلّونَ » (تسليم) ; « بلْ نَنطلقُ » (إضراب) ; « مِنْ أَسْفَلَ إلَى أَعْلَى » (اتّجاه).

**6. `quiz.json` Q2, option b : étiquette `arabe.istifham.harf-ism-khalt` inexacte.**
- Son libellé oppose particules et noms interrogatifs et affirme que la hamza porte sur la phrase, réponse oui/non. Il contredit la leçon (hamza → تصوّر aussi). La retirer.

## MINEUR : cours et résumé

**7. Valeur de « أو » (الرّوابط).** Rien de faux et la mise en garde existe, mais il manque trois choses :
- Le cours attribue l'exclusion à la situation (« لأنّ الزّوجيّةَ لا تثبتُ للرّجلين معًا »), alors qu'الشّريف l'attribue à « أو » même (« ضديد الجمع », « نفي للجمع »).
- « قد تصدقُ في غيرِه على الأمرين معًا » n'a aucun exemple.
- Le ch02 (l.37) dit déjà que « أو » peut admettre les deux.
- Remplacer le ⚠️ par : « الشّريفُ يستعملُ «أو» هنا للفصلِ الّذي ينفي الجمع. وقد رأيتَ في الفصلِ 2 أنّها قد تسمحُ بصدقِ الأمرين: «يُقبَلُ مَن يحسنُ الفرنسيّةَ أو الإنجليزيّة» (جملةٌ للتّدرّب) يشملُ مَن يحسنُهما معًا. فاحكمْ من السّياق. »

**8. « ألم » : contradiction interne.** Définition, retenir et résumé disent sans réserve « غايتُه الإقرارُ... لا معرفةُ الجواب », alors que la propriété et rév. Q2 admettent « ألم يصلِ البريد؟ » comme vraie question. Écrire : « «ألم» **ممّن يعلمُ الجواب** استفهامٌ غايتُه الإقرار ».

**9. Mots rares non glosés**, pourtant nécessaires aux questions : ماسورة, الكبس, الشّفط, الشّطط. Ajouter : ماسورة = قناة ; الشّفط = الامتصاص (gloses du manuel) ; الكبس = الضّغط ; الشّطط = مجاوزةُ الحدّ.

**10. « لَمْ يَكُنْ مَعْرُوفا لَدَى الرّومَان والإغْريق » présenté comme « خبرٌ تاريخيّ ».** Le cours reprend à son compte une affirmation contestable : l'Antiquité grecque connaissait une pompe à deux cylindres (Ctésibios ; de mémoire, non vérifié en ligne). Écrire : « قولٌ **ينسبُه الكاتبُ** إلى التّاريخِ ويمهّدُ به للحكم ».

**11. Section التّفسير, ⚠️.**
- « لا تعدَّ كلَّ ثناءٍ تفسيرًا » laisse entendre que certains éloges en sont → « لا تعدَّ الثّناءَ تفسيرًا ».
- « لا يفهمُك كيف تعملُ » se lit « ne te comprend pas » → « لا يبيّنُ لك كيف تعمل ».

**12. « الأطروحة المثبتة »** (quiz Q1, défi Q6) n'est pas nommée dans ce cours, seulement au ch02. Ajouter dans la définition du دحض : « رأيُ الكاتب، أي **الأطروحةُ المثبتة** ».

## MINEUR : questions

**13. `01-pratique` Q2** : « على مَن يعودُ » pour un inanimé → « علامَ يعودُ ».

**14. `01-pratique` Q5** : « تعرّفُ الشّيءَ قبلَ أن تقسّمَه », mais la clé ne divise rien. → « أيُّ جملةٍ تعرّفُ الشّيءَ كلَّه ولا تكتفي بذكرِ أجزائِه أو عملِه؟ » Gloser المِزْولة (ساعةٌ شمسيّة).

**15. `01-pratique` Q6** : « عند الكاتب » renvoie à un jugement non cité. → « كم قضيّةً تحملُ...، وكيف تُوصَفُ إذن؟ », ou citer « والعِبْرة (...) بالمعْنى، لا باللّفظ ».

**16. `02-boss` Q1** : récite le tableau du cours, les étapes étant nommées dans les options (« الاستدراك: », « النّتيجة: »). L'option « النّتيجة: السّؤالُ عمّا صنعَه العلماءُ بما أخذوا » donne aussi la clé de rév. Q4. Donner les phrases du texte sans nom d'étape.

**17. `02-boss` Q2 et Q3 : clé trouvable par élimination.**
- Q3 : les trois distracteurs sont absolus (« كلِّها », « بكلِّ », « أبدًا »), pas la clé. Q2 : « قطّ », « كلَّه ».
- Rendre au moins deux distracteurs non absolus. Exemple Q3 : « لأنّه يقدّمُ شهرةَ العالمِ على حجّتِه ».

**18. `02-boss` Q3** : « فِيهِمْ » n'a pas de référent. Ajouter « [أي المتقدّمين] ».

**19. `02-boss` Q5** : l'option « المواقفَ الثّلاثة » et l'explication (« صفحةً انطوت موقفٌ يرفضُه ») s'appuient sur un passage absent. Ajouter à l'énoncé : « بعد أن نقدَ التّمجيدَ والتّحقيرَ وعدمَ المبالاة، يقول: ... ». Étiquette `ta3dil-ila-radd-aw-taqrir` sur c inexacte : la retirer.

**20. `02-boss` Q6** : a/c et b/d sont deux couples de contraires, donc résoluble par la forme ; simple paraphrase de l'énoncé marquée d3. Remplacer c ou d par un contresens indépendant, ou passer en d2 et revoir la rampe.

**21. `03-revision` Q2** : « منتظرٌ **يجهلُ الأمر** » donne la réponse et rejoue la « حالة حدّيّة » du cours (منتظر لا يعلم). → « مترشّحٌ أمام بابِ المعهد: «ألم تُعلَنِ النّتائج؟» ».

**22. `03-revision` Q3** : c et d contredisent à vue la citation de Taton. Remplacer d par « يوافقُه: كلاهما يقصرُ العربَ على الاحترام ».

**23. `03-revision` Q6** :
- « أصحابَهُ » sans référent et « هؤلاء » indéfini → commencer par « يصفُ ابن مراد الموقفَ الثّالثَ من التّراث: ».
- b et d sont réfutés par un passage absent (« يأتيان بعد هذه الجملة »).
- La clé reprend l'étape 1 du cours (« سببَ عدمِ المبالاة »).
- Étiquettes `mu2ashshir-ghayr-munasib` sur a, b, d inexactes (erreur de portée, pas de sens du connecteur) : les retirer.

**24. `04-defi` Q5** : même étiquette inexacte sur a et c. La retirer si la question survit.

**25. `04-defi` Q3** : marquée d3, mais simple repérage ; d et e sont contredits littéralement par l'énoncé. Passer en d2 (et la placer avant les d3), ou demander une inférence.

**26. `04-defi` Q6** : « ويختمُ بأنّهم «**و**صَهروها » », waw de trop et « ها » sans référent. → « ويختمُ بأنّهم ألّفوا بين الثّقافاتِ السّابقةِ «وصَهروها في بَوْتَقَةِ حَضَارَةٍ طَرِيفَةٍ» ».

**27. `04-defi` Q1 (l4) et Q2** : titre tronqué « بحوث في تاريخ الطب » → « بحوث في تاريخ الطب والصيدلة عند العرب ».

**28. `04-defi` Q1 à Q5** : l'explication ne nomme pas le piège courant (« الخطأ الشّائع... »), obligatoire en d4. Seule Q6 le fait.

**29. `quiz.json` Q3** : « التّمنّيَ والتّرجّي » n'est pas enseigné ici et s'écarte à vue. → « التّعجّبَ والاستغراب » ou « الشّكَّ والتّردّد ».

## Défauts récurrents de `brief-auteur.md`, un par un

| Défaut | Constat |
|---|---|
| Coupure nuisible | aucune |
| Exemple vrai et exact | n° 1, 10 |
| Ordering récité | n° 16 |
| Propos rapporté, mot rare | n° 9, 18, 23 |
| Phrase d'auteur / « للتّدرّب » confondues | aucun cas |
| Citation coupée sans `(...)` | aucun cas bloquant |
| Même savoir testé deux fois | n° 3, 4, 5, 16 |
| Clé seule nuancée, distracteur éliminé à vue | n° 17, 20, 22, 29 |
| Terme employé non présenté | n° 9, 12 |
| Notion du résumé non testée | aucune |
| Renvoi de page | sans objet |
| Sections contradictoires | n° 7, 8 |
| Explication par passage absent | n° 19, 23 |
| Explication par rang | boss Q6 : « الحكمُ الأوّلُ », « والثّاني », à remplacer par le texte des options (MINEUR) |
| Étiquettes inexactes | n° 6, 19, 23, 24 ; les 6 `coursePitfalls` restent portés après retrait |

Aucun fichier du dépôt n'a été modifié.
## Contre-vérification

## Contre-audit ch04 `04-idafat-alim-arabi` : **À CORRIGER** (1 bloquant, 3 mineurs)

J'ai résolu à l'aveugle les 32 questions des fichiers actuels (quiz et missions 01-04) : 0 divergence avec les clés. Les citations de la fiche sont exactes ; la seule que le script ne retrouve pas est boss Q3, à cause de l'ajout « [أي المتقدّمين] », correct entre crochets. `content:check` et `qa:strict` passent, et `content:tranche` ne signale rien sur ce chapitre.

**Ordering (boss Q1)** : je n'ai pas trouvé de second ordre défendable. « نَعَمْ » répond à l'avis des orientalistes, « وَلَكِنّ » exige une concession avant elle, et la « ف » de « فأَلزَمُوا » suit « أسَاسًا ». Placer « فأَلزَمُوا » juste après « نَعَمْ » priverait « وَلَكِنّ » de toute opposition.

Les 29 points de mon premier rapport sont levés, sauf le n° 29 : l'option est changée, mais pas son explication.

## BLOQUANT

**1. `quiz.json` Q3 : explication périmée.**
- L'option est devenue « التّعجّبَ والاستغراب », mais l'explication réfute encore l'ancienne : « ولا تمنّيًا لأنّه لا يطلبُ أمرًا يرجوه ». L'élève lit la réfutation d'une option absente, et rien sur celle qu'il a pu choisir.
- Remplacer par : « ولا تعجّبًا لأنّ الكاتبَ لا يستغربُ هذا الموقفَ بل يذكّرُ به ليُقَرَّ به ».

## MINEUR

**2. `03-revision` Q2, option b : ambiguïté introduite par la correction.**
- « ألم أشرحْه لكم **جيّدًا**؟ » : l'enseignant sait qu'il a expliqué, pas forcément qu'il a *bien* expliqué. La phrase peut donc passer pour une vraie question, comme la clé.
- Retirer « جيّدًا », ou écrire « ألم أشرحْه لكم أمس؟ ».

**3. `quiz.json` Q5, option d : « بلى، ركّبتُ. »**
- L'emploi de « بلى » est hors du chapitre (EXCLU dans la fiche), et je ne l'ai trouvé enseigné dans aucun cours d'arabe du dépôt. L'explication s'appuie pourtant sur cette règle.
- Remplacer par « ركّبتُه قبل قليل. » et, dans l'explication, « و«بلى» جوابٌ عن سؤالٍ منفيّ » par « وذكرُ الوقتِ لا يعيّنُ ما رُكّب ».
- L'étiquette `rabt.am-jawab-na3am-la` sur a et c est exacte.

**4. `03-revision` Q1** : « (جملة للتّدرّب) » alors que les options sont quatre phrases → « (جملٌ للتّدرّب) ».

Je n'ai modifié aucun fichier du dépôt et je n'ai pas examiné les missions 05 et 06. Une fois le point 1 corrigé, le chapitre passe pour ce périmètre ; les points 2 à 4 se corrigent en une ligne chacun et ne demandent pas de nouvel audit.