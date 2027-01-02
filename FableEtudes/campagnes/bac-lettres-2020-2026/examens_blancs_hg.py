"""Compose les examens blancs d'histoire-géographie (Lettres, Économie-gestion) dans content/mock-exams.json.
Relançable. Une session et une section = un examen de quatre épreuves : deux sujets d'histoire, deux de géographie."""
import glob, json, re
from collections import defaultdict
P = 'content/mock-exams.json'
EP = {'h1': ('I. Histoire, sujet 1', 'I. History, topic 1', '1. التاريخ: الموضوع الأوّل'), 'h2': ('II. Histoire, sujet 2', 'II. History, topic 2', '2. التاريخ: الموضوع الثاني'),
      'g1': ('III. Géographie, sujet 1', 'III. Geography, topic 1', '3. الجغرافيا: الموضوع الأوّل'), 'g2': ('IV. Géographie, sujet 2', 'IV. Geography, topic 2', '4. الجغرافيا: الموضوع الثاني')}
SEC = {'lettres': 'bac-lettres', 'eco': 'bac-eco-gestion'}
S = defaultdict(dict)
for f in glob.glob('content/histoire-geo-bac/*/exercices/*-examen-*.json'):
    _, _, ch, _, nom = f.split('/'); nom = nom[:-5]
    r = re.match(r'\d+-examen-(\d{4})-(principale|controle)-(lettres|eco)-([hg][12])-', nom); assert r, nom
    k = (r[3], r[1], r[2]); assert r[4] not in S[k], (k, nom)
    S[k][r[4]] = f'{ch}/{nom}'
reg = json.load(open(P)); n = 0
for (sec, an, se), e in sorted(S.items()):
    if len(e) < 4: print('SAUTÉE', sec, an, se, sorted(e)); continue
    suj = 'histoire-geo-' + SEC[sec]; pr = se[0] == 'p'
    t = dict(fr=f"Histoire-géographie · bac {an}, session {'principale' if pr else 'de contrôle'} : les quatre sujets",
             en=f"History and geography · bac {an}, {'main' if pr else 'resit'} session: all four topics",
             ar=f"التاريخ والجغرافيا · بكالوريا {an}، {'الدورة الرئيسيّة' if pr else 'دورة المراقبة'}: المواضيع الأربعة")
    papers = [dict(exercise=f'{suj}/{e[v]}', label=dict(zip(('fr', 'en', 'ar'), EP[v])), points=200) for v in EP]
    reg[f'{suj}-{an}-{se}'] = dict(parcours='concours-' + SEC[sec], subject=suj, title=t, durationMinutes=180, displayOrder=2400 + (2026 - int(an)) * 2 + (not pr), papers=papers); n += 1
json.dump(reg, open(P, 'w'), ensure_ascii=False, indent=2); open(P, 'a').write('\n'); print(n, 'examens')
