import re
p='content/programmes-officiels/programme/6eme-base/arabe.md'
t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:70]); t=t.replace(a,b)
r("قواعد اللّغة : أتهيّأ / ألاحظ","قواعد اللّغة : أستكشف / ألاحظ")
r("(أتهيّأ / ألاحظ وأستنتج / أتدرّب / أدمج) |","(أستكشف / ألاحظ وأستنتج / أتدرّب / أدمج) |")
r("1. **أتهيّأ** : تستدعي","1. **أستكشف** _(relu p.8 le 2026-12-24 ; cette fiche écrivait « أتهيّأ »)_ : تستدعي")
r("تقييم تشخيصيّ + علاج »** —","تقيم [sic] توجيهيّ + علاج »** _(relu p.33 le 2026-12-24 ; « توجيهيّ », pas « تشخيصيّ »)_ —")
i=t.index("> (أتهيّأ / ألاحظ وأستنتج"); print(t[i-300:i+700])
r("""- **القراءة الواصلة** (p.18) : الانتقال من القراءة المتقطّعة إلى القراءة المسترسلة (fluidité) ; **المقام** (p.18) : الظّروف الاجتماعيّة والنفسيّة للتواصل، توظيف السّجلّ المناسب.""","""- **المقاربة التّواصليّة** (p.18) : présentation لولبيّة لا خطّيّة ; alternance فرديّ / جماعيّ / مجموعيّ ; **المقام** (p.18) : « جملة الظّروف الاجتماعيّة والنّفسيّة والتّاريخيّة والماوراء-لغويّة الّتي تحكم عمليّة الكلام ». _(Corrigé le 2026-12-24 : « القراءة الواصلة » n'est pas imprimé p.18.)_""")
r("الملاءمة · التفهيم · الانسجام","الملاءمة · التّنغيم · الانسجام"); r("ينجز به أعمالا لغويّة ويبدع فيه الحجم ».","ينجز به أعمالا لغويّة وينوّع فيه الحجج ».")
r("""  « أرسم الواو والياء في آخر الاسم » · « أرسم التاء في آخر جمع المذكّر السّالم والمضاف » [?] (bandeaux
  serrés, sens général sûr, formulation à revérifier).""","""  « أرسم الواو والياء في جمع المذكّر السّالم المضاف » · « أرسم التّاء في آخر الاسم » (relu p.47 le
  2026-12-24).""")
r("« أنتج نصّا أغنيه بمقطع تفسيريّ »","« أنتج نصّا سرديّا أغنيه بمقطع تفسيريّ »")
r("""`المعيار` pondéré (1, 2 — parfois noté « مع 1 », « مع 2 »).""","""« رقم المعيار » (1 تعرّف الظّاهرة, 2 توظيفها, p.32 — ce sont des **numéros de critère**, pas des poids ;
parfois « مع 1 », « مع 2 »).""")
r("""chaque épreuve de grammaire **finit par une tâche de production**
> (« أنتج نصّا … مستعملا … »)""","""chaque épreuve de grammaire, sauf celle de la و4 (p.123, exercice à trous),
> **finit par une tâche de production** (« أنتج نصّا … مستعملا … »)""")
r("(les cinq colonnes imprimées sur les grilles : `++++` `+++` `−++` `+−−` `−−−`)","(les cinq colonnes imprimées sur les grilles : `+/+++` `+++` `++−` `+−−` `−−−`, barème p.28)")
r("(`++++` → `−−−`)","(`+/+++` → `−−−`)")
r("""الملاءمة 4 · سلامة بناء النّصّ 6 · التصرّف في نمط الكتابة 3 · ثراء اللّغة والطّرافة 4 ·
  حسن العرض 3 = 20.""","""الملاءمة 4 · سلامة بناء النّصّ 6 · التصرّف في نمط الكتابة **4** · ثراء اللّغة والطّرافة 4 ·
  حسن العرض **2** = 20 _(corrigé le 2026-12-24, p.27 relue à l'image ; la fiche puis les chapitres
  14 à 19 portaient 4+6+3+4+3)_.""")
r("تميّز (++++) جيّد جدّا / أقصى (+++) جيّد / أدنى (++) مقبول / دون الأدنى (–) / انعدام (––) غير مقبول.","تميّز (+/+++) جيّد جدّا / أقصى (+++) جيّد / أدنى (++−) مقبول / دون الأدنى (+−−) / انعدام (−−−) غير مقبول.")
# 501604
r("Transcription fidèle (page relue à l'image, 200 dpi) :","Texte relu à l'image, 200 dpi (la page est imprimée\n**sans** vocalisation complète ; les harakat ci-dessous sont ajoutées) :")
r("| **0, et rien ne le remplace** — voir ci-dessous ","| le bandeau manque, mais la notion **est travaillée** p.153–154 et 158 — voir ci-dessous ")
a=t.index("Les deux premiers sont une **compression de bandeau**"); b=t.index("## 2 octies.")
t=t[:a]+"""Les trois sont une **compression de bandeau** : la مدوّنة fond ou tait l'objectif, et les exercices,
eux, sont là.

> ✅ **Corrigé le 2026-12-24, volume relu en entier à l'image.** Cette fiche affirmait que « أرسم
> التّاء في آخر الاسم » et les الأسماء الخمسة n'étaient travaillés nulle part dans `501604`, et que
> les leçons 25 et 27 n'y avaient aucune مذكّرة. **C'est faux** : la recherche décodée passait à côté.
>
> - **التّاء** : p.153–154, ex. 9 (classer « مفردات تنتهي بتاء مربوطة | مفردات تنتهي بتاء مفتوحة »)
>   et ex. 10 (verbes finissant par تاء) ; p.158, ex. 8.
> - **أب / أخ** : p.159–160, ex. 3 à 5 (أختها / أخيها، أمّ / أبو، أخاها). L'expression « الأسماء
>   الخمسة » n'est imprimée nulle part, et حم، فو، ذو n'y sont pas exercés.

➡️ Il n'y a donc **pas de trou interne** au corpus CNP sur ces deux leçons : seulement un bandeau
incomplet et une couverture partielle des الأسماء الخمسة.

"""+t[b:]
a=t.index("### E. Un écart INTERNE au corpus CNP"); b=t.index("## 6. Incertitudes")
t=t[:a]+"""### E. ~~Un écart INTERNE au corpus CNP~~ — levé le 2026-12-24

La مدوّنة travaille bien la تاء finale (p.153–154, 158) et أب / أخ (p.159–160) : l'écart affirmé ici
venait d'une recherche sur le texte décodé (§ 2 septies).

"""+t[b:]
i=t.index("> **E.** 🔴 `501604P00`"); j=t.index("\n",i)
t=t[:i]+"> **E.** `501604P00` — « أرسم التّاء في آخر الاسم » (p.35, و5) : bandeau absent, notion travaillée **p.153–154** (ex. 9–10) et **p.158** (ex. 8) ; أب / أخ **p.159–160** (ex. 3–5), sans l'expression « الأسماء الخمسة ». _(Corrigé le 2026-12-24 : cette ancre disait 0.)_"+t[j:]
i=t.index("Elle révèle aussi un **trou interne au corpus CNP**"); j=t.index("➡️ **§2 septies.**",i); t=t[:i]+t[j:]
open(p,'w').write(t)
