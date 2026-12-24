f='/tmp/claude-0/s/307669777979/scratchpad/notes/101612-gram.md'
s=open(f,encoding='utf8').read()
R=[
("cache-cache de هدى et son frère :","colin-maillard (هدى bande les yeux de son frère) :"),
("مُعَوَّضًا الطِّفْلَ بِالطِّفْلَيْنِ","مُعَوَّضًا الطِّفْلَ بِالطِّفْلَيْنِ"),
("« أُكْمِلُ ٱلْفَرَاغَ بِمَا يُنَاسِبُ ٱلسِّيَاقَ » (العمّال)","« أُكْمِلُ ٱلْفَرَاغَ بِمَا يُنَاسِبُ ٱلسَيَاقَ » (العمّال)"),
("« أُعوِّضُ مَا هُوَ مُسَطَّرٌ فِي ٱلنَّصِّ","« أُعوَّضُ مَا هُوَ مُسَطَّرٌ فِي ٱلنَّصِّ"),
("« مُعَوَّضًا » (p.68) ; numéro 3 répété.","« مُعَوَّضًا » (p.68) ; « مِنَ ٱلْفِعْلَ » (p.67) ; « ٱلسَيَاقَ », « أُعوَّضُ » (p.69) ; numéro 3 répété."),
("من الذئبتين الـ…. `(déduit)` مشدودًا ; مشدودٌ ; المشدودِ ; المشدودةِ ; المشدودتينِ.","من الذئبَيْنِ الـ… (فأفلتا منه). `(déduit)` مشدودًا ; مشدودٌ ; المشدودِ ; المشدودةِ ; المشدودَيْنِ."),
("شَدَّ ← مَشْدُودٌ ؛ مَدَّ ← مَمْدُودٌ »","شَدَّ — مَشْدُودٌ ؛ مَدَّ — مَمْدُودٌ »"),
("`(déduit)` طاهٍ ; الطاهي ; الطاهيَ ; طاهيَيْنِ","`(déduit)` طاهٍ ; طاهٍ (le «ال» n'est pas imprimé devant ce trou) ; الطاهيَ ; طاهيَيْنِ"),
("« مِنَ ضَجِيجَ » (فتحة pour كسرة, p.74).","« مِنَ ضَجِيجَ » (فتحة pour كسرة, p.74) ; « نَجَيَا » pour نَجَوَا (نجا واويّ, p.77)."),
("دَعَا ← مَدْعُوٌّ","دَعَا — مَدْعُوٌّ"),("قلَى ← مَقْلِيٌّ »","قلَى — مَقْلِيٌّ »"),
("Dessin : gros mangeur, couteau et fourchette, devant poisson, volaille et couscous.","Dessin : homme attablé, couteau en main, tenant une cuisse de volaille ; poisson fumant, grand plat, légumes."),
("« ٱلْمَتَوَسِّطَةُ » (p.82, en-tête)","« الْمُتَوَّسِّطَةُ » (titre p.81, شدّة de trop sur la و), « الْمٌتَوَسِّطَةُ » (en-tête du tableau p.82)"),
("titre p.106 « ٱلْمُرَكَّبُ التَّمْيِيزِيُّ » en une forme sans شدّة sur la ي [?] ; ",""),
("tous les nombres nus donnés sont 11, 30 ;","les nombres donnés avec تمييز منصوب sont 11 et 30 (28 au rappel p.111) ;"),
("أستكشف commence par أ sans numéro.","أستكشف commence par أ sans numéro. (« أَسْمَاءٌ مُشْتَقَّةٌ », p.116, vérifié au zoom 220 dpi, est **correct** : خبر, أسماء est منصرف — pas une coquille, contrairement au § 2 nonies pt 6.)"),
]
for a,b in R:
    n=s.count(a); print(n,a[:50]) if n!=1 else None
    if n==1: s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s)
