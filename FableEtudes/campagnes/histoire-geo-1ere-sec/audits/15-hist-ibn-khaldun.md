# Audit — 15-hist-ibn-khaldun (p. 137-148)

Auditeur en contexte vierge, 2027-01-01. 30 questions résolues à l'aveugle, 0 clé fausse. Pages 137 à 148 vues à l'image ; citations
concordantes, sauf « اخترع » (voir MINOR). Trois figures rendues (sharp).

## Point à trancher : les liens « استنتاج منّا »
L'exemple « كيف دعّمت التجربة التكوين ؟ » répond à une consigne du manuel (p. 139) : gardé et marqué. Mais son étape 1 (الفقه, puis القضاء) était
la clé de `04-defi` Q4. L'étape parle maintenant de l'élève devenu enseignant, et l'énoncé de Q4 rend la clé démontrable. Le lien « طبيعة العمران ← فحص
الأخبار » est marqué lui aussi.

## BLOCKER
1. `01-pratique` Q3 : « القضاء، والسفارة » était défendable, car القضاء suppose la science du فقه (le chapitre le dit lui-même). → « الحجابة، والسفارة إلى الملوك ».

## MAJOR
1. `04-defi` Q4 : rejeu de l'exemple du cours, voir ci-dessus. Énoncé et cours modifiés.
2. `02-boss` Q6 : sa moitié « دولة بربريّة ← الكتاب الثالث » était l'étape 1 de l'exemple. Exemple du cours → « أخبار أجيال العرب : الكتاب الثاني ».
3. `02-boss` Q4 : « رياضيّ » désignait l'option du triangle. → « عالم ».
4. `03-revision` Q2 : la clé reprenait la glose du cours. → cas concret : « فقيه يستخرج حكم عقد جديد من حكم معروف ».
5. `cours.md` et `resume.md` : énoncés de la synthèse (p. 144) absents ou partiels : فلسفة التاريخ ; classement selon خاصّيّة et وظيفة ; فوائد التعلّم للعقل
   والنفس ; الآبلي « شيخ العلوم العقليّة » (p. 137), sans lequel la formation « عقلي » n'était pas justifiée. Ajoutés.
6. Figures 1, 2 et 3 : textes sans `direction="rtl"`, si bien que « 24 سنة » et « 74 سنة » s'affichaient nombre et mot inversés. Corrigé et rendu à nouveau.

## MINOR
- `02-boss` Q5 : seule la clé portait « قد » → un distracteur le porte aussi.
- `cours.md` : « اخترع » entre guillemets n'est pas dans le texte → « واخترعته » (p. 139) ; « في الكتاب «مقدّمتان» » → « في كتاب العبر ».

## Reste
- « 752 هـ » (03-revision Q4, explication) : calcul annoncé comme tel.

QUESTIONS MODIFIÉES : 01-pratique Q3, 02-boss Q4, 02-boss Q5, 03-revision Q2, 04-defi Q4

> Après audit : `direction="rtl"` retiré des trois figures ; le moteur pose déjà `unicode-bidi: plaintext` (« 24 سنة » s'y lit dans le bon sens), et `course-figures.md` interdit de copier cet attribut.
