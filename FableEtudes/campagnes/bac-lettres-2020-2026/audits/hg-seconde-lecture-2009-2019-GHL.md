# Seconde lecture des corrections d'audit, histoire-géographie 2009-2019, lots G, H et L

Périmètre : les 117 questions corrigées (B, M, m) des rapports `hg-G`, `hg-H` et `hg-L`, dans 63 missions des chapitres 01 à 09 et 39 à 44. Énoncé, options, clé et explication relus ensemble, avec les autres questions de la mission pour les fuites.

## Bilan

- Les remplacements des trois rapports sont tous en place.
- **Aucune clé fausse**, calculs refaits justes. Sont comprises les clés et valeurs changées, et les questions récrites de 42/12, 41/13 Q1, 43/14 Q1 et Q3, 44/12 Q2 et Q6, 07/14 Q1, 06/07 Q1, 08/05 Q7, 07/13 Q2.
- Une question avait deux appariements défendables (42/13 Q5) et deux fuites restaient dans une mission (07/09 Q4, 42/12 Q5).
- **9 questions retouchées dans 7 fichiers**, dont les deux « كم شهرا يفصل » remplacées. Les clés ne changent que pour ces deux-là. Difficultés, nombre de questions, noms et `displayOrder` inchangés.

Limites : clés visibles à l'écran pendant la lecture, donc pas d'aveugle strict ; citations comparées aux transcriptions, pas aux images ; faits vérifiés au `grep` du cours là où un doute est apparu. `lot-lint` : rien à signaler sur les 7 fichiers. `content:check` vert ; les autres gates du moteur ne sont pas lancés.

## Corrections

| Fichier                                   | Q   | Pourquoi                                                                                                                                                                 | Avant                                                          | Après                                                                                                                                               |
| ----------------------------------------- | --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `42/13-examen-2019-controle-eco-g1`       | 5   | Deux appariements défendables : climat → accès à la nourriture, et hausse des prix → prix instables (mot « أسعار » des deux côtés). Explication accordée ; clé inchangée | r4 : `تذبذب أسعار المواد الغذائية`                             | r4 : `تقلّب المحاصيل من سنة إلى أخرى`                                                                                                                |
| `42/12-examen-2019-principale-lettres-g2` | 5   | Le rapport dette / exportations du Niger donne le premier rang de l'`ordering` Q6. Explication accordée ; clé inchangée                                                  | r2 : `ديون تفوق ثلاثة أمثال صادراته`                           | r2 : `مساعدة تفوق عُشر الناتج` (15 %, contre moins de 9 % ailleurs)                                                                                  |
| `07/09-examen-2012-principale-lettres-h2` | 4   | L'option d se lit dans les énoncés de Q6 et Q7 (« عهدا جديدا »). Autre phrase du même commentaire de Bourguiba ; explication accordée, clé inchangée                     | `إنّ عهدا جديدا من السلم والحرية يبدو قد انفتح`                 | `إنّ الجوّ السياسي تطهّر كثيرا في بضعة أشهر`                                                                                                           |
| `07/09-examen-2012-principale-lettres-h2` | 2   | Gabarit « كم شهرا يفصل »                                                                                                                                                 | `numeric`, 10 mois entre le 2 mars 1934 et le 1ᵉʳ janvier 1935 | `matching` sur la même période : اللجنة التنفيذية، الديوان السياسي، «العمل»، برج البوف. **Clé : l1-r3, l2-r1, l3-r4, l4-r2** (cours 07, l. 274-285) |
| `08/13-examen-2017-controle-eco-h1`       | 4   | Gabarit « كم شهرا يفصل »                                                                                                                                                 | `numeric`, 18 mois entre le Front national et ليلة القدر       | `matching` : qui réunissent le Front, le 8 mai et ليلة القدر. **Clé : l1-r2, l2-r3, l3-r1** (cours 08, section III ; cours 14, l. 264)              |
| `09/08-examen-2012-controle-eco-h2`       | 2   | La clé b parle de conflit international, l'extrait affiché ne dit que « هوّة »                                                                                            | `يقول يوثانت (1963) إنّ`                                        | `يقول يوثانت (1963)، وهو يعدّد مصادر النزاع في العالم، إنّ`                                                                                           |
| `01/12-examen-2018-principale-lettres-h2` | 2   | « فهم » sans antécédent affiché, alors que l'option f dit « الألمان » ; « ف » manquant dans la citation                                                                  | `فهم لا يبحثون` ; `الولايات المتحدة لم تشهد`                   | `فهم [أي الألمان] لا يبحثون` ; `فالولايات المتحدة لم تشهد`                                                                                          |
| `01/12-examen-2018-principale-lettres-h2` | 3   | Citation coupée sans « ... »                                                                                                                                             | `أمام ألمانيا»`                                                | `أمام ألمانيا...»`                                                                                                                                  |
| `06/13-examen-2017-principale-eco-h2`     | 5   | Idem                                                                                                                                                                     | `حركة عداء لأحد»`                                              | `حركة عداء لأحد...»`                                                                                                                                |

## Laissé, à savoir

- « كم شهرا » reste en 06/05 Q2, 06/25 Q2 et 08/05 Q3 (durée d'un règne), une fois ou deux par chapitre.
- 05/08 Q6 : l'occupation se lit aussi en Q2 et Q4 ; la question demande de la comparer à 1919, ce qui reste un travail.
- 43/14 Q3 : l'item du Sénégal reprend la formule du quiz du chapitre (Q6).
- 09/12 Q2 et 09/14 Q3 : des options justes recopient l'extrait affiché ; lecture facile pour une difficulté 2.
