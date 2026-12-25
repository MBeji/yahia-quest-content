**Chapitre `03-hamasa-mutanabbi` : NE PART PAS** (1 BLOCKER, 5 MAJOR). Aucun fichier modifié.

- **Questions re-résolues** : 29 (5 quiz + 24). Aucune clé de QCM ni d'appariement fausse ; une question d'ordre admet deux réponses (B1).
- **Citations** : 185 passages « … » comparés à la fiche par script. 168 identiques voyelles comprises. Les 17 autres ne diffèrent que par les voyelles : titres de `chapter.json` et mots repris dans les énoncés ou explications. Aucun vers inventé ni retouché. Pages des vers contrôlées sur les images 48, 49, 52, 53, 54, 58, 61, 63, 64, 65, 66 et 69. Les renvois aux critiques des p.51, 56, 59 et 67-72 n'ont été comparés qu'à la fiche.
- **Moteur** : `content:qa:strict` 0 erreur (590 avertissements sur tout le corpus ; je n'ai lu que la fin de la liste, pas isolé ceux de ce chapitre). `content:tranche` vert, clé jamais strictement la plus longue pour ce chapitre. Pas eu besoin d'une copie temporaire.

## Les deux vérifications demandées
1. **Pages.** Texte 7 : vers 1-16 p.53, vers 17-20 p.54. Texte 10 : vers 1-14 p.65, vers 15-20 **p.66**. **Cinq renvois sont faux** (M1). Les renvois des textes 6 (p.49), 8 (p.58), 9 (p.61) et 11 (p.69) sont justes.
2. **P.55, الاستعارة المرشّحة.** Imprimé, lu sur image agrandie : « هي الاستعارة التي يتوفَّر فيها ما يلائم **المشبّه** بعد استيفاء القرينة. » C'est bien المشبّه, sans « به » ; la fiche est fidèle. De mémoire, la définition courante dit المشبّه به (ce qui convient au المشبّه définit المجرّدة). Ne pas en faire une question.

## BLOCKER
**B1. `02-boss.json` q6 (ordre) : deux ordres défendables.** « قاعدة يقاس عليها الممدوح » peut précéder « ربطها بالمدح » : on pose la règle, puis on l'applique. L'ordre des lettres de la clé (b, d, a, c) est aussi celui de `01-hamasa-madkhal/02-boss` q6. Remplacer :
- prompt : `رتّب خطوات فقرة تحليليّة تنتهي بوظيفة الحكمة في البيت « الرَأيُ قَبلَ شَجاعَةِ الشُجْعانِ ‖ هُوَ أَوَّلٌ وَهِيَ المَحَلُّ الثاني ».`
- a : `وصل هذا الترتيب بالممدوح: سيف الدولة جامع بين الرأي والبأس`
- b : `استنتاج أخير: وظيفة الحكمة أن تضع قاعدة يقاس عليها الممدوح`
- c : `قراءة ما تقوله هذه الحكمة: الرأي « أوّل » والشجاعة « المحلّ الثاني »`
- d : `إثبات النوع: لا اسم في البيت ولا حادثة، فهو حكمة`
- order : `["d","c","a","b"]`
- explanation : `نثبت أوّلا أنّ البيت حكمة، ثمّ نقرأ ما تقوله « هذه الحكمة »، ثمّ نصل ترتيبها بالممدوح، وأخيرا نستنتج الوظيفة. ولو بدأنا بالوظيفة لجاءت دعوى بلا دليل، والمطلوب فقرة تنتهي بها.`

## MAJOR
**M1. Cinq pages fausses.**

| Fichier | Vers | Imprimé | À écrire |
|---|---|---|---|
| `quiz.json` q4 | texte 10, v.19 | ص 65 | `(ص 66)` |
| `quiz.json` q5 | texte 10, v.17 | ص 65 | `(ص 66)` |
| `03-revision.json` q6 | texte 10, v.16 | ص 65 | `(ص 66)` |
| `cours.md` l.172 (« إنّ السلاح… ») | texte 10, v.20 | ص 65 | `(ص 66)` |
| `02-boss.json` q2 (« فَلِلَّهِ وقتٌ… ») | texte 7, v.17 | ص 53 | `(ص 54)` |

`03-revision.json` q1 (مطلع, p.65) est juste : ne pas y toucher.

**M2. `02-boss.json` q5 : explication fausse et énoncé non autonome.** Le sujet de « بنى » n'est pas « المشهد » mais l'émir (v.14 « رَكَضَ الأَميرُ »). L'énoncé ne dit ni qui agit ni à quoi renvoient « فوقه » et « له ».
- prompt : `قال المتنبّي في سيف الدولة وقد بلغ جيشه نهر أرسناس: « فَتَلَ الحِبالَ مِنَ الغَدائِرِ فَوقَهُ ‖ وَبَنى السَفينَ لَهُ مِنَ الصُّلْبانِ » (ص 61). كيف يوظّف البيت ما يتّصل بالعدوّ؟`
- explanation : `فاعل « فتل » و« بنى » ضمير يعود على الأمير، والهاء في « فوقه » للنهر. فالسفين من الصلبان تحويل رمز الخصم إلى أداة غلبته. ولا صلح في البيت ولا حفظ للصلبان.`

**M3. `quiz.json` q5 : l'explication lit mal le vers.** « ولو بلغ منزلة الوعل » est faux : l'hypothèse est que le bouquetin lui-même se fasse chrétien.
- explanation : `النفي في « وما الجبال لنصران بحامية » يسلب العدوّ ملجأه: حتّى الوعل الذي يسكن القمم لو تنصّر لما حمته الجبال. فالكلام ينتقل من الهزيمة إلى الوعيد، ولا يقرّ للروم بحماية.`

**M4. `cours.md` l.367 et 375-376 : وزن faux.** العزائم est فعائل, المكارم est مفاعل. Le manuel (p.57) parle de « تطابق عروضي ». De plus « على ترتيب واحد » est inexact : « تأتي » change de place.
- l.367, 3ᵉ cellule : `تكرار « على قَدْر » و« تَأتي » وتطابق العزائم والمكارم عروضيّا`
- l.375 : `1. الشطران متوازيان وإن تغيّر موضع « تَأتي »، **لأنّ** كلاّ منهما يذكر « قَدْر » ثمّ أصحابه ثمّ ما يأتيهم.`
- l.376 : `2. العزائم والمكارم متطابقتان عروضيّا، **لأنّ** الحركات والسكنات تتوالى فيهما على نسق واحد، وإن اختلف الوزن الصرفيّ (فعائل ومفاعل).`

**M5. Étiquettes qui ne disent pas l'erreur commise.** `lafz-kharij-al-bayt` (« mot pris au sens courant ») porte 35 distracteurs, dont beaucoup inventent une idée absente du vers.
- Créer par `addtag.py` : `arabe.hamasa.ma3na-ghayr-madhkur` / « Tu prêtes au vers une idée qu'aucun de ses mots ne porte » / « You give the line an idea none of its words carries » / « تنسب إلى البيت معنى لا يدلّ عليه لفظ من ألفاظه ».
- L'appliquer à :
  - quiz : q1 c, d ; q2 d ; q3 c ; q4 c
  - 01-pratique : q1 c, d ; q2 d ; q3 a, c ; q5 d ; q6 a, b, c
  - 02-boss : q4 c ; q5 d
  - 03-revision : q1 b, d ; q2 c ; q4 a, c, d ; q5 d
  - 04-defi : q3 a ; q4 a ; q5 c
- `02-boss.json` q3 a : passer de `sukhriya-harfiyya` à `lafz-kharij-al-bayt` (« ماء » lu au propre).

## MINOR
1. **`04-defi.json` q1** : sans contexte, « تمرُّ بِكَ الأبطالُ كَلْمَى هزيمةً » peut se lire comme la défaite des siens. Prompt : `موضوع: الهزيمة في خرشنة لا تسقط مدح سيف الدولة عند المتنبّي. أيّ شاهد يثبت ذلك في حقّ الأمير نفسه أقوى إثبات؟`
2. **`cours.md`, exemple « لَولا العُقولُ »** : le premier « أدنى » n'est pas expliqué, et « هنا » ne dit pas lequel des deux est glosé.
   - pas 2 : `2. « أَدنى ضَيْغَمٍ » أقلّ الأسود شأنا، وهو مع ذلك أقوى جسدا من الإنسان، **لأنّ** القوّة وحدها لصالحه.`
   - pas 3 : `3. فلو كان الشرف بالقوّة لسبق الأسدُ الإنسانَ، **لأنّ** « أَدنى » الثانية تعني أقرب إلى الشرف.`
3. **`cours.md`, section الهزيمة** : « المُسْلَمينَ » (لام مفتوحة) se lira « المسلمين ». Ajouter après le tableau : `و« المُسْلَمينَ » بفتح اللام: الذين أسلمهم سيف الدولة للعدوّ (ص 66).`
4. **`cours.md` l.100** : `جرحى منهزمين` → `جرحى منهزمون`.
5. **`cours.md` l.114** : la citation est au نصب après « هو ». Écrire `يقصد به مبروك المنّاعي « اللَّوحاتِ…`, sans toucher à la citation.
6. **`cours.md` l.223** : `يفاضل بين رضا المسلمين وسخط الدمستق` → `يقابل رضا المسلمين بسخط الدمستق`.
7. **`cours.md` l.371** : l'idée de la قافية vient de la p.51 : `(ص 57)` → `(ص 51 و57)`.
8. **`01-pratique.json` q6** :
   - « العدو » se lit « l'ennemi » : `الشوط طلق من العَدْو (الجري)`.
   - Option c absurde (رعاة الإبل) : `أرض قاحلة تعطش فيها الخيل` (25 caractères, clé 26 ; la clé n'est plus la plus courte).
9. **`01-pratique.json` q4, explication** : le vers est une imprécation, pas un serment. `يقسم الشاعر على نفسه` → `يدعو الشاعر على نفسه إن لم يقتحم`.
10. **`02-boss.json` q1, r4** : « البحر » apparie l2 sans lecture, et « هيج » est maladroit. `مقابلة السكون بالهيجان تقيس القوّة` (même longueur).
11. **`02-boss.json` q3 d** : `في النوم ويقظته` → `في نومه ويقظته`.
12. **`quiz.json` q4** : ce n'est pas le dernier vers. `ختم المتنبّي قصيدة الوقعة بقوله` → `قال المتنبّي في أواخر قصيدة خرشنة`.
13. **`03-revision.json`, titre** : q5 et q6 portent sur des vers des textes. `🔁 مراجعة ⭐⭐: مطالع وشواهد وإيقاع`.
14. **`03-revision.json` q5, explication** : guillemets manquants. `وتكرار « حلّ » مع « ففيها » يرفع المرثيّ`.

**Doublons** avec 01 et 02 : des vers communs, mais des tâches différentes ; seule la trame de B1 se répète. Le chapitre 04 était en cours d'écriture : à recomparer quand il sera fini.
