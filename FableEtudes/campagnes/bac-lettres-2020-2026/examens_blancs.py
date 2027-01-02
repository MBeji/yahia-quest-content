"""Compose les examens blancs du Bac Lettres dans content/mock-exams.json (relançable ; ne touche que ses propres clés).
Usage : python3 examens_blancs.py ph|ar|en      Une session = un examen ; il manque une épreuve ⇒ la session est nommée et sautée."""
import glob, json, re, sys
from collections import defaultdict
P = 'content/mock-exams.json'
RANG = [('I. Sujet 1', 'I. Topic 1', '1. الموضوع الأوّل'), ('II. Sujet 2', 'II. Topic 2', '2. الموضوع الثاني'), ('III. Sujet 3 : texte', 'III. Topic 3: text', '3. الموضوع الثالث: النصّ')]
VOLET = {'reading': ('I. Compréhension', 'I. Reading comprehension', '1. فهم النصّ', 150), 'writing': ('II. Écriture', 'II. Writing', '2. الإنتاج الكتابيّ', 150), 'language': ('III. Langue', 'III. Language', '3. اللغة', 100)}
M = {
 'ph': dict(dossier='philosophie-bac-lettres', sujet='philosophie-bac-lettres', cle='philosophie-bac-lettres', fr='Philosophie', en='Philosophy', ar='الفلسفة', duree=240, ordre=2200),
 'ar': dict(dossier='arabic-bac-lettres', sujet='arabic-bac-lettres', cle='arabe-bac-lettres', fr='Arabe', en='Arabic', ar='العربيّة', duree=180, ordre=2300),
 'en': dict(dossier='english-bac', sujet='english-bac-lettres', cle='anglais-bac-lettres', fr='Anglais', en='English', ar='الإنجليزيّة', duree=120, ordre=2100),
}
m = sys.argv[1]; c = M[m]
S = defaultdict(dict)
for f in glob.glob(f"content/{c['dossier']}/*/exercices/*-examen-*.json"):
    _, _, ch, _, nom = f.split('/'); nom = nom[:-5]
    r = re.match(r'\d+-examen-(\d{4})-(principale|controle)-' + ('(reading|writing|language)-lettres-' if m == 'en' else r'm([123])-'), nom)
    if not r: continue
    k = (r[1], r[2]); assert r[3] not in S[k], (k, nom)
    S[k][r[3]] = f"{c['sujet']}/{ch}/{nom}"
reg = json.load(open(P)); n = 0
for (an, se), e in sorted(S.items()):
    att = list(VOLET) if m == 'en' else ['1', '2', '3']
    if len(e) < 3: print('SAUTÉE', an, se, sorted(e)); continue
    if m == 'en': papers = [dict(exercise=e[v], label=dict(zip(('fr', 'en', 'ar'), VOLET[v][:3])), points=VOLET[v][3]) for v in att]
    else: papers = [dict(exercise=e[v], label=dict(zip(('fr', 'en', 'ar'), RANG[int(v) - 1])), points=200) for v in att]
    t = dict(fr=f"{c['fr']} · bac {an}, session {'principale' if se[0] == 'p' else 'de contrôle'}", en=f"{c['en']} · bac {an}, {'main' if se[0] == 'p' else 'resit'} session", ar=f"{c['ar']} · بكالوريا {an}، {'الدورة الرئيسيّة' if se[0] == 'p' else 'دورة المراقبة'}")
    if m != 'en': t = dict(fr=t['fr'] + ' : les trois sujets', en=t['en'] + ': all three topics', ar=t['ar'] + ': المواضيع الثلاثة')
    reg[f"{c['cle']}-{an}-{se}"] = dict(parcours='concours-bac-lettres', subject=c['sujet'], title=t, durationMinutes=c['duree'], displayOrder=c['ordre'] + (2026 - int(an)) * 2 + (se[0] == 'c'), papers=papers); n += 1
json.dump(reg, open(P, 'w'), ensure_ascii=False, indent=2); open(P, 'a').write('\n'); print(n, 'examens')
