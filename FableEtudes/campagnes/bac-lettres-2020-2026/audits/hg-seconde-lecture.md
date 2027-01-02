# Seconde lecture des corrections d'audit, histoire-géographie 2020-2026

Périmètre : les 129 constats (B, M, m) des cinq rapports, soit 135 questions de 65 missions et du chapitre 45 (quatre exercices, quiz, `cours.md`). Chaque question corrigée a été relue en entier (énoncé, options, clé, explication), avec les autres questions de sa mission en abrégé pour les fuites. Première réponse donnée sans la clé, calculs refaits.

## Bilan

- Les remplacements des cinq rapports sont tous en place.
- **Aucune clé fausse.** Mes réponses concordent, sauf 14/22 Q7, impossible à résoudre sans le texte (corrigée).
- Clés et questions réécrites signalées par la consigne : toutes justes (08/20 Q4, 14/21 Q5, 26/22 Q5, 30/20 Q3, 39/22 Q2 et Q4, 41/23 Q5, 41/22 Q5, 27/22 Q4, 40/21 Q1, 41/21 Q3, 36/20 Q3-Q7, 33/21 Q6, 33/22 Q6). Seule retouche : l'explication de 08/20 Q4.
- **Chapitre 45** : documents 1, 2 et 3 du Sahel conformes au sujet imprimé (Lettres 2019 principale, page 4, lue en image). Réponses modèles, barème et pièges : rien à changer.
- **9 questions corrigées, une par fichier, dont 2 hors liste (même défaut).** Aucune clé, difficulté ni nombre de questions modifié.

Limites : citations des autres missions comparées aux transcriptions seulement là où un doute est apparu ; cours interrogés au `grep`. `lot-lint` : un seul signalement, 24/22 Q5, clé plus longue d'un caractère, laissée.

## Corrections

| Fichier | Q | Pourquoi | Avant | Après |
| --- | --- | --- | --- | --- |
| `05/23-examen-2025-principale-eco-h2` | 4 | L'explication prête à l'extrait une idée que l'énoncé corrigé ne cite pas | `…وعجز الجمعية والتقارب بين الدكتاتوريات، ولا` | `…وعجز الجمعية، ولا` |
| `08/20-examen-2022-controle-lettres-h1` | 4 | Syntaxe de l'explication | `ويبلغ الفرق أكبر` | `ويكون الفرق أكبر` |
| `14/22-examen-2021-principale-eco-h1` | 7 | « ne figure pas dans l'extrait » sans extrait : a, d, e impossibles à écarter. Passages cités ; l'option e, devenue visible, est remplacée par un fait hors période ; explication accordée. Clé b, c inchangée | e : `برقية احتجاج المنظّمات إلى المسؤولين الفرنسيين` | e : `تأسيس جامعة عموم العملة التونسية الأولى` |
| `14/25-examen-2025-principale-eco-h1` | 4 | « هذا » renvoie à une autre étape : l'ordre e puis a était donné | `توقيع اتفاقيات تنظّم هذا الاستقلال الداخلي` | `توقيع اتفاقيات الحكم الذاتي` |
| `16/20-examen-2024-controle-eco-h1` | 5 | Mot répété des deux côtés de la paire (« البرامج ») | `توحيد البرامج مع مجانية الدراسة` | `مدرسة واحدة مجانية في جميع درجاتها` |
| `40/21-examen-2025-principale-eco-g1` | 3 | Le cours cite Siderbras comme outil du premier modèle, sans dater sa création. À ma connaissance elle est de 1973 : « تأسيس » avant 1964 serait faux | `تأسيس شركة Siderbrás للصلب ودعم…` | `شركات عموميّة كبرى للفولاذ والنفط ودعم…` |
| `41/25-examen-2026-principale-lettres-g1` | 1 | « كم مرّة يفوق » : 2,8 ou 1,8, même défaut que 05/21 Q2 | `يفوق` | `يساوي` |
| `24/22-examen-2025-controle-lettres-g2` | 3 | Idem (10,6 ou 9,6), hors liste | `يفوق` | `يساوي` |
| `24/24-examen-2026-controle-eco-g2` | 4 | Idem (18,5 ou 17,5), hors liste | `تفوق` | `تساوي` |

## Laissé, à savoir

- « كم مرّة تضاعف » reste dans six missions (20/23 Q2, 21/20 Q3, 21/21 Q3, 23/23 Q3, 33/20 Q2, 33/21 Q3) : le cours 39 l'emploie pour un rapport et la clé suit cet usage. Pour les prochains lots : « كم مرّة يساوي ».
- 26/22 Q4 vaut plutôt 1 que 2, mais la baisser romprait l'ordre des difficultés.
- 45, `03-revision` Q5 : la clé reste nettement la plus courte.

## Défauts d'auteur les plus fréquents, pour la consigne suivante

1. **Question qui ne se lit pas seule** : « selon le texte », « absent de l'extrait » sans la phrase citée. Citer tout ce qui permet de retenir ou d'écarter chaque option.
2. **Fuite dans la mission** : un énoncé, une option ou une date donne la clé d'une autre question, surtout celle d'une `ordering`. Relire chaque clé contre tout le reste.
3. **Rang cité dans l'explication** (« الأوّل », « الثلاثة الأولى ») alors que les options sont mélangées : nommer le contenu.
4. **Leurres absurdes, ou seule la clé reprend la borne ou le mot de l'énoncé** : prendre des faits vrais d'une autre période, d'un autre acteur ou d'une autre partie du plan.
5. **Appariement résolu par la forme** : pronom, genre, mot répété, date des deux côtés. Employer des noms d'action neutres.
6. **Nombre de bonnes réponses prévisible** : presque toujours 3, ou annoncé (« أيّ عاملين »). Varier 2, 3, 4 et écrire « أيّ عوامل ».
7. **Doublon** : calcul ou exemple résolu du cours, du `02-boss` ou du `04-defi` rejoué. Changer de ligne du tableau.
8. **Donnée ou formule inexacte** : chiffre arrondi, citation recomposée, « يفوق » pour un rapport, migration externe dite interne. Recopier la source, puis relire l'explication après chaque retouche.
