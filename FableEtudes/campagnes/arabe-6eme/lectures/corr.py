p='content/programmes-officiels/programme/6eme-base/arabe.md'
t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)>=1,(a[:60]); assert t.count(a)==n,(t.count(a),a[:60]); t=t.replace(a,b)
r("""1. **Les règles sont presque toujours des encadrés À TROUS** (L01–L03, L08–L09, L12, L16–L18,
   L22–L24, L27) :""","""1. **Les règles sont presque toujours des encadrés À TROUS** (L01–L05, L08–L09, L12, L14–L18,
   L22–L24, L27, L29 et le 1ᵉʳ encadré de L31, p.121 — sa version complète est p.122 ; liste
   complétée le 2026-12-24) :""")
r("""Les seules règles imprimées en clair sont celles de L06
   (le النّاقص), L13 (la condition de l'antéposition : « اسم الناسخ نكرةً ؛ خبره جارًّا ومجرورًا، أو
   ظرفًا مضافًا ومضافًا إليه »), L25""","""Les règles imprimées en clair sont celles de L06
   (le النّاقص), les tableaux de conjugaison de L07–L10, L19 (p.75), L20 (p.79) et L21 (p.82),
   L28 (encadré p.107, schéma p.108), le schéma des الموصولات de L29 (p.113), L25""")
r("""L26, L30–31 (le مزيد). Les
   termes""","""L26, L30–31 (le مزيد). L13
   est mixte : la condition de l'antéposition y est imprimée (« نكرةً », « جارًّا ومجرورًا، أو ظرفًا
   مضافًا ومضافًا إليه »), mais les deux sujets (اسم النّاسخ / خبر النّاسخ) sont des trous. Les
   termes""")
r("(كسرة > ضمّة > فتحة > سكون), support ي nommé","(imprimée p.82 : « الكسرة > الضّمّة > الفتحة » ; le **سكون n'est pas dans le classement**, il\n   n'apparaît que dans le tableau, comme contexte de l'ألف — relu le 2026-12-24), support ي nommé")
r("(+ لِـ en L08)","(+ لِـ, déjà dans les textes de L04 p.14, puis en L08)")
r("""« أسماءٌ مشتقّةٌ » (p.116), items""","""items""")
r("""consigne « متطرّفة » dans la leçon متوسّطة (p.81), « هَيْئَة »""","""consigne « متطرّفة » dans la leçon متوسّطة (p.81 — peut-être le rappel de la leçon précédente,
   que font presque tous les أستكشف 1), « هَيْئَة »""")
r("et des tableaux de réponses mal dimensionnés.","""et des tableaux de réponses mal dimensionnés. **Ajout du 2026-12-24** :
   « نحن ندعو » manque p.27, « هم لن يدنوا » et « هم لن يشروا » p.32 ; « اِبْقَيْنِ » (p.40),
   « مِنَ ضَجِيجَ » (p.74), « نَجَيَا » pour نَجَوَا (p.77), « الفتيات » déjà pluriel à mettre au duel
   (p.86), « يُدَافِعَ » (p.117), « أَسْتَكْشَفُ » (p.120) ; numéros d'activité sautés p.72 et p.97.
   ~~« أسماءٌ مشتقّةٌ » (p.116)~~ avait été listé ici : ce **n'est pas** une coquille (خبر correct).""")
r("""195:""","",0) if False else None
r("- **الإدماج — السّند** : نصّ **« الحلم يتحقّق »**.","- **الإدماج — السّند** : نصّ **« الحلم يتحقّق »** (le manuel imprime « حُلْمٌ يَتَحَقَّقُ », `101612` p.228).")
open(p,'w').write(t)
