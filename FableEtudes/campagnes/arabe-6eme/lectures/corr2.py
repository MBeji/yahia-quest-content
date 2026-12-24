p='content/programmes-officiels/programme/6eme-base/arabe.md'
t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
r("""- **« أقرأ » apparaît exactement 64 fois** — une par texte, en tête de la consigne de lecture.
""","""- ~~**« أقرأ » apparaît exactement 64 fois** — une par texte, en tête de la consigne de lecture.~~
  **Faux au corps** (relecture à l'image du 2026-12-24) : le mot manque dans les textes sans
  question et revient plusieurs fois dans des leçons. Le total 64 vient d'une coïncidence du décodage.
""")
r("""السؤالين الآتيين : من المتخاطبان ؟ عمّ يتحدّثان ؟ … أقرأ كامل النصّ وأتثبّت ما توقّعته ») puis""","""السؤالين الآتيين على كرّاسي : من المتخاطبان ؟ عمّ يتحدّثان ؟ … أقرأ كامل النصّ وأتثبّت في صحّة ما توقّعت ») puis""")
r("""  **أحلّل النصّ** (« أنقل الجدول وأحدّد مكوّنات السّرد في النصّ » — colonnes **الإطار الزمانيّ ·
  الإطار المكانيّ · الشخصيّات · الأحداث**). _(Décodé, non vocalisé — cf. §7.)_
""","""  **أحلّل النصّ** (« أنقل الجدول وأحدّد مكوّنات السّرد في النصّ » — colonnes, de droite à gauche,
  **الأحداث · الشخصيّات · الإطار المكانيّ · الإطار الزمانيّ**). **Le gabarit complet a quatre
  rubriques** (relu à l'image le 2026-12-24) : أكتشف، أحلّل، **أبدي رأيي**، **أتوسّع** ; **الشرح**
  (lexique) s'y ajoute dans une partie des leçons. Les textes ( للتقييم ) et ( للإدماج ) n'impriment
  **aucune question** : ce sont des supports, pas des épreuves. Détail texte par texte : § 2 terdecies.
""")
r("""## 2 nonies. `101612` p.3–124""","""> **Mise à jour (2026-12-24)** : ce constat valait pour les 13 chapitres de grammaire. Depuis le
> 2026-09-28, six chapitres de lecture et de production (14 à 19) servent ce canal (§ 2 decies).

## 2 nonies. `101612` p.3–124""")
r("| 24  | عزفت فأطرب                   |","| 24  | عزفت فأطرب (corps p.76 : « عزفت فأطربت ») |")
open(p,'w').write(t)
