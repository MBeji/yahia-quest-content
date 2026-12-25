**Verdict : NE PART PAS en l'état. PEUT PARTIR une fois `fix.py` passé.** Aucune clé fausse.

Script : `/tmp/claude-0/s/038429364870/scratchpad/audx01/fix.py <racine du corpus>`. Essayé sur une copie seulement, **pas exécuté sur le dépôt**. Tous les `assert` passent avant la première écriture ; un second passage s'arrête sans rien écrire. Passer Prettier après. Les textes de remplacement exacts sont dans le script.

## Chiffres
- 40 questions résolues à l'aveugle, 0 clé fausse, 0 vers introuvable ; une page fausse.
- 14 questions retouchées, dont 5 refaites en tout ou partie : 05 Q4, 06 Q5, 08 Q5, 11 Q5, 12 Q5. Positions de clés inchangées.

## BLOCKER
- **12 Q4** : « مَنْ كان فوق مَحَلِّ الشَّمْسِ » est à la page **65** (vers 11 du texte 10), pas 66. Corrigé en `(ص 65)`.

## MAJOR
- **12 Q5** : rappel déguisé en d3. La clé recopie le cours (« السلاح والخيل موضوعان مشتركان، والجديد… ») et 01-pratique Q4, sans dépendre du sujet. Remplacée par une comparaison des deux « قل للدمستق » : المتنبّي p. 65, ابن هانئ p. 80. Clé c : « العبارة واحدة والمعنى مختلف: المتنبّي يفسّر خسارة، وابن هانئ يذكّر بجيش هلك ».
- **12 Q3** : l'énoncé donnait la clé (« استدعاء العون الغيبيّ »). Il devient « تبحث عن تماثل « أسَالِيبُ التّعْبيرِ ». قال… ».
- **05 Q4** : même vers et même réponse que le quiz du chapitre 03 (Q4), et « الاختبار » n'est pas prouvé par le vers cité. Remplacé par « وما حَمِدْتُكَ في هَوْلٍ ثَبَتَّ لَهُ ‖ حتّى بَلَوْتُكَ… » (p. 66). Clé b : « الإنصاف في الحكم: لا يُحمد ثبات الرجل إلاّ بعد أن تختبره الشدّة ».
- **06 Q5** : le vers « غَيْرِي بِأَكْثَر » est déjà posé avec la même antithèse en 03/03-revision Q1. Nouvelle clé : « وقد حاكَمُوها والمنايا حَواكِمُ ‖ فما مات مَظْلُومٌ ولا عاش ظالم » (p. 53, vérifié sur l'image).
- **08 Q5** : reprenait la clé de 05 Q3 (« شَطْرانِ ») et deux vers de sa propre mission. Trois vers changés ; nouvelle clé : « يُعَزَّوْنَ عَن ثاوٍ… » (p. 38).
- **07 Q4** : « في تهكّم بالقتيل » n'est prouvé ni par le vers, qui dit « فارسٍ بَطَلٍ », ni par la fiche. Clé : « يجعل الدم خضابا كالحنّاء، سنّه السيف لا الدين، فيصير أثر القتل زينة ».
- **09 Q3 et 10 Q5** : le vers « عَبَرنَ بِأَرْسَناسَ » servait trois fois. En 09 Q3, le libellé « حركة الجيش » donnait la clé de 10 Q2, dont l'explication résolvait un distracteur de 10 Q5. Il ne reste qu'en 10 Q2.

## MINOR
- **06 Q4** : « تعظيم السيف وصاحبه » devient « الكلام على السيف », car le vers d'أبو تمّام ne parle pas du porteur.
- **10 Q4** : « بأسه » est absent du vers. Clé reformulée : « …فيلازم الكرم موكب الحرب ».
- **11 Q5** : citation complétée par « شأن شعراء الجاهليّة » ; le distracteur b, qui se contredisait, est remplacé.
- **Étiquettes** : retirées en 06 Q4 d et 11 Q4 b (libellé inexact). En 11 Q2 c, remplacée par `arabe.hamasa.ma3na-ghayr-madhkur`, déjà existante. Aucune ajoutée ni créée.

## Points signalés par l'auteur
- **Mission 07, تهكّم** : retiré, voir plus haut.
- **Mission 11, أنطوان نعيم** : bien attribué et bien paginé (p. 82) ; l'énoncé suffit à prouver la clé.
- **Mission 12, المجد** : question conservée. Chaque vers est dans un cours (03 et 04), mais la comparaison est neuve. Seule la page était fausse.
- **Mission 10, vers déjà vus** : acceptables, ce sont des distracteurs et la tâche est différente.
- **Tâches répétées** : la Q1 porte partout sur une tournure du sujet, mais chaque fois sur son propre énoncé. 06 Q3 reste un rappel du cours, admissible en d2.
- **« مدى » et « رأيك »** : aucune clé ne donne raison à un camp.
- `chapter.json` : une seule source d'examen, conforme. Aucun aspect testable important oublié.

**Réserve** : le vers « قلْ للدُمُسْتُقِ مُوردِ » sert maintenant en 09 Q5 (clé) et en 12 Q5. Les tâches diffèrent ; je l'ai laissé.

## Contrôles sur la copie corrigée
- `content:check` et `content:qa:strict` : 0 erreur, aucun avertissement sur le chapitre 01.
- `content:tranche --strict`, chapitre 01 : clé la plus longue 0/59, paires proches 0. `lot-lint` : 0 point. Exercices 01 à 04 identiques.
- Pour obtenir ces résultats, j'ai retiré **de ma copie** les missions des chapitres 02 à 08. L'une fait échouer le chargement : `08-tawhidi-siyasa-mujtamaa/exercices/07-examen-2013-controle-m1-qadaya-al-asr.json`, `questions.2.options.2` et `.3`, clé `misconceptionTag` refusée. À signaler à son auteur si elle y est encore.

**Incident** : une de mes commandes contenait par erreur un `ln` qui aurait remplacé `/dev/null`. Le contrôle automatique l'a bloquée avant exécution ; `/dev/null` est intact et j'ai relancé sans cette ligne.
