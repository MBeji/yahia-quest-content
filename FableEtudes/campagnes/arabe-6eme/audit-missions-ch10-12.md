# Audit E3 — missions du concours, arabe 6ᵉ, chapitres 10, 11, 12 (49 questions)
Méthode : 49 questions résolues à l'aveugle AVANT lecture des clés ; phrases confrontées aux transcriptions et aux images (p.3 de chaque session, p.4 pour 2008, 2010, 2012, 2022) ; corrigé officiel 2023 confronté. Aucun fichier du dépôt modifié.
Transcription = image pour toutes les phrases employées.

| fichier | mes réponses | clés | verdict |
|---|---|---|---|
| 10/06 | b c a d b c d a b c | identiques | à corriger : Q10 |
| 10/07 | a b c d a b c d a b | identiques | à corriger : étage, Q1, Q6 |
| 11/06 | b a d b c a c | identiques | bon ; mineur Q6 |
| 11/07 | a c d b a c | identiques | à corriger : Q2 ; mineurs Q1, Q3, Q5 |
| 12/06 | c a d b a d | identiques | à corriger : Q6 |
| 12/07 | b c a d b c a d b c | identiques | à corriger : Q6, Q10 |

Clés fausses : 0. Corrigé officiel 2023 : conforme (10/07 Q5, Q6 ; 11/07 Q6). Critiques : 0.
Clé strictement la plus longue : 0/49. `sources[]` : ligne exacte et identique dans les 3 chapter.json.

## MAJEURS
M1. 10/07, en-tête d4 : les 10 questions sont marquées d3, une seule règle par case. Étage d3 :
  "title": "🏛️ مناظرة 2018–2026 · المشتقّاتُ في السّياق ⭐⭐⭐", "difficulty": 3, "mode": "boss", "xpReward": 120, "rewardCoins": 30

M2. 10/06 Q10 (مُنَادٍ) : la règle donnée élimine « مُنَادِي » sans raisonner, et le cours 10 n'énonce la chute du yāʾ que pour le مجرّد. À garder. prompt :
  (مناظرة 2008) صُغِ اسمَ الفاعلِ من «نَادَى» (يُنَادِي)، نكرةً مرفوعًا. (يتغيّرُ آخرُه كما يتغيّرُ آخرُ اسمِ الفاعلِ من «دَعَا».)

M3. 10/07 Q1 (مُمْتَطِيًا) : même extension, sans aucune aide. À garder. prompt :
  (مناظرة 2018) صُغِ اسمَ الفاعلِ من «اِمْتَطَى» (يَمْتَطِي)، نكرةً منصوبًا. (يتغيّرُ آخرُه كما يتغيّرُ آخرُ اسمِ الفاعلِ من «دَعَا».)
  Ce rappel renvoie au tableau du cours sans donner la forme. Facultatif, au cours 10, propriété du مزيد : « وإذا كانَ المزيدُ ناقصًا عومِلَ آخرُه معاملةَ «داعٍ»: اِهْتَدَى ← مُهْتَدٍ / مُهْتَدِيًا / المُهْتَدِي. »

M4. 10/07 Q6 : l'option a « مصدرٌ مشتقٌّ » s'élimine à vue (on demande le masdar du mot, et seule cette option porte « مشتقّ »). Option a :
  {"id":"a","text":"اسمُ فاعلٍ · تَشْتِيتًا","misconceptionTag":"arabe.ishtiqaq.mazid-haraka-al-3ayn"} ; retirer l'étiquette de d (deux erreurs).
  On obtient un plan 2×2. La clé dépasse alors d'une seule lettre : sans effet visible.

M5. 11/07 Q2 (2015) : la phrase fautive « انْطِبَاعَاتًا » et le « تلميذ » sont inventés sous l'étiquette du concours ; le sujet demande de vocaliser la fin. « انْطِبَاعَاتَا » n'est pas une erreur d'élève. prompt :
  (مناظرة 2015) «تَرَكَتْ فِي ذِهْنِي انْطِبَاعَات لَا تُنْسَى.» أيُّ شكلٍ صحيحٌ لآخرِ «انْطِبَاعَات»؟
  option d : انْطِبَاعَاتًا (a, b, c et la clé c inchangées ; l'explication reste juste).

M6. 12/07 Q6 (2008) : (1) « دَهِشِينَ » supprimé sans le dire ; (2) le cours 09 exige le masdar « du verbe de la phrase », or ce verbe est « استقبل » : l'élève qui applique le cours écarte la clé. prompt :
  (مناظرة 2008) «اِسْتَقْبَلَنِي أَتْرَابِي دَهِشِينَ مُرَحِّبِينَ بِي تِرْحَابًا لَا يُوصَفُ.» («مُرَحِّبِينَ بِي» بمعنى «يُرَحِّبُونَ بِي».) ما وظيفةُ «تِرْحَابًا لَا يُوصَفُ»؟
  explanation : «مرحّبينَ» يعملُ هنا عملَ الفعلِ «يرحّبونَ»، و«ترحابًا» مصدرُ «رَحَّبَ» منصوبٌ بعدَه يبيّنُ نوعَ التّرحيبِ، فهو مفعولٌ مطلقٌ. لم يقعْ عليه فعلٌ ليكونَ مفعولًا به، ولا مبهَمَ قبلَه ليكونَ تمييزًا، ولا ناسخَ في الجملةِ.

M7. 12/07 Q10 (2018) : « إِلَى مَسْقَطِ رَأْسِهِ » coupé au milieu de la citation, sans signe. prompt :
  (مناظرة 2018) «أَيْقَنَ أَنَّ هَذِهِ العَوْدَةَ إِلَى مَسْقَطِ رَأْسِهِ لَا تُشْبِهُ سَابِقَاتِهَا.» ما وظيفةُ «لَا تُشْبِهُ سَابِقَاتِهَا»؟

M8. 12/06 Q6 : doublon de Q4 (mêmes quatre options, même clé « نعتيّ », même geste). Même phrase officielle, question retournée. prompt :
  (مناظرة 2020) «مِنْ أَيْنَ لِهَذِهِ الفَتَاةِ المَعُوقَةِ أَنْ تُنَافِسَ أَمْهَرَ الرَّسَّامِينَ؟» أيُّ عبارةٍ من الجملةِ مركّبٌ نعتيٌّ؟
  a «أَمْهَرَ الرَّسَّامِينَ» · b «تُنَافِسَ أَمْهَرَ الرَّسَّامِينَ» · c «لِهَذِهِ الفَتَاةِ» · d «الفَتَاةِ المَعُوقَةِ» (clé d)
  explanation : «المعوقةِ» صفةٌ تتبعُ «الفتاةِ» في التّعريفِ والجرِّ، فالمركّبُ نعتيٌّ. «أمهرَ الرّسّامينَ» مضافٌ ومضافٌ إليه، و«تنافسَ أمهرَ الرّسّامينَ» فعلٌ ومفعولُه، و«لهذه الفتاةِ» حرفُ جرٍّ واسمُ إشارةٍ بلا صفةٍ.

## MINEURS
- 10/07 Q3, explication : « اسمٌ مشتقٌّ … لا مصدرٌ » contredit le cours 09, qui dit le masdar مشتقّ. → «مُشْتَدٌّ» اسمُ فاعلٍ يصفُ مَن يشتدُّ، لا مصدرٌ.
- 10/07 Q5 : retirer l'étiquette de d (deux erreurs).
- 10/07 Q7 : le sujet imprime « يَخُطَّ » (منصوب). → من المضارعِ «أَنْ يَخُطَّ»: هاتِ …
- 10/07, titre : « في السّياق » ne correspond qu'à Q6. → المشتقّاتُ: التّعريفُ والإعرابُ
- 11/06 Q6 : vote terme à terme (« كفّاهُ » 2 fois, « باردتانِ » 3 fois). Option d → كَفَّانِهِ بَارِدَتَيْنِ. (deux erreurs, muette)
- 11/07 Q1 : « فاعلٌ مرفوعٌ وعلامتُه الضّمّةُ » contredit par la kasra visible. Option d → مضافٌ إليه مجرورٌ بالكسرةِ
- 11/07 Q3, explication : « بتاءٍ مفتوحةٍ مكسورةٍ » se contredit pour l'élève. → مفعولٌ به منصوبٌ، والجمعُ المؤنّثُ السّالمُ يُكتَبُ بتاءٍ مفتوحةٍ «ت» ويُنصَبُ بالكسرةِ: «مساهماتِ». الفتحُ خطأٌ، والضّمُّ للرّفعِ، والتّاءُ المربوطةُ لا تكونُ في هذا الجمعِ.
- 11/07 Q5 c : étiquette → arabe.i3rab.jam3-mu2annath-nasb (kasra lue comme un جرّ).

## POINTS DE L'AUTEUR
- المصدر : enseigné au cours 09 (مزيد), antérieur au 10 ; tous les masdars demandés sont de verbes مزيد. Conforme.
- 10/07 Q5-Q6 : vraies variantes (deux lignes du sujet 2023 ; agent/مفاعلة contre patient/تفعيل). Garder.
- 12/06 : Q1-Q5 (la seconde piège par « لهجةٍ صارمةٍ » dans la صلة) et Q2-Q3 (nom contre pronom) = variantes ; Q4-Q6 = doublon (M8).
- 11/06 Q5-Q7 : même plan 2×2 avec « كان », mais Q7 ajoute la chute du نون. Garder.
- « لكنّ » et « أنّ » sont enseignés au cours 03 : 12/07 Q9 et Q10 sont dans le programme du parcours.

## RECONTRÔLE (commit 43d69ef3)
- 8 majeurs et 8 mineurs : tous appliqués tels que proposés. Questions modifiées re-résolues : clés inchangées et justes (10/06 Q10 c ; 10/07 Q1 a, Q3 c, Q5 a, Q6 b, Q7 c ; 11/06 Q6 a ; 11/07 Q1 a, Q2 c, Q3 d, Q5 a ; 12/06 Q6 d ; 12/07 Q6 c, Q10 c).
- Explications : aucune ne cite une option retirée. Pas de nouvelle fuite entre questions. En-tête 10/07 : d3 boss 120/30 ⭐⭐⭐, conforme.
- 10/07 Q6 : clé 18 contre 17/17/16. À garder : écart d'une lettre (مفعول/فاعل), plan 2×2 équilibré, seule clé la plus longue des 49 ; cliquet CI vert (1/232).
- Cours 10, l. 265 : règle juste, «داعٍ» enseigné plus haut (l. 107-161). Mineur : collée à la l. 264, elle se lit comme une suite de « حالتانِ » ; ajouter une ligne vide avant.
- content:gates --tranche : check, qa:strict, figures, audit:strict, programme, harness, tranche --fresh verts ; catalogue rouge (CATALOGUE.md à committer, 122 → 128 missions) ; tranche --changed rouge pour ses seules paires proches (étage non bloquant en CI) ; paires de E3 : 10/07 Q5-Q6 (0,58) et 12/06 Q1-Q2 (0,50), variantes voulues.
