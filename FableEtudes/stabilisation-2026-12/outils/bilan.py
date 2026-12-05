#!/usr/bin/env python3
"""Agrège audits/<matiere>/*.constats.json : par matière, questions auditées, constats par gravité
et catégorie, taux et intervalle de Wilson à 95 %, classement. Usage : python3 -I bilan.py [--md]"""
import json, glob, os, sys, math, collections, csv
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(HERE + '/..')
def wilson(k, n, z=1.96):
    if n == 0: return (0, 1)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0, (c - h) / d), min(1, (c + h) / d))
ech = collections.defaultdict(list)
for r in csv.DictReader(open(B + '/echantillon.tsv'), delimiter='\t'): ech[r['matiere']].append(r)
tot = {}
for s in ech:
    n = 0
    for f in glob.glob(f"{B}/../../content/{s}/*/quiz.json") + glob.glob(f"{B}/../../content/{s}/*/exercices/*.json"):
        n += len(json.load(open(f)).get('questions', []))
    tot[s] = n
rows = []
for s, rs in ech.items():
    fs = sorted(glob.glob(f"{B}/audits/{s}/*.constats.json"))
    nq = 0; g = collections.Counter(); cat = collections.Counter(); chs = set()
    for f in fs:
        d = json.load(open(f)); nq += int(d.get('questions_auditees', 0)); chs.add(d.get('chapitre'))
        for c in d.get('constats', []):
            if c.get('arbitrage') == 'rejete': continue
            gr = c.get('arbitrage_gravite') or c['gravite']; g[gr] += 1; cat[(gr, c.get('categorie'))] += 1
    attendu = sum(int(r['questions']) for r in rs)
    cle = cat[('P0', 'cle-fausse')]; exf = cat[('P0', 'explication-fausse')]; crs = cat[('P0', 'cours-faux')]; lng = sum(v for (gr, c), v in cat.items() if c == 'langue' and gr in ('P0', 'P1'))
    amb = sum(v for (gr, c), v in cat.items() if c in ('ambigue', 'distracteur-juste') and gr in ('P0', 'P1'))
    maj = g['P0'] + g['P1']
    if nq < attendu * 0.95: cl = '⏳'
    elif cle == 0 and maj <= 0.02 * nq: cl = '🟢'
    else: cl = '🟠'
    lo, hi = wilson(cle, nq); lo2, hi2 = wilson(maj, nq)
    rows.append(dict(matiere=s, rang=rs[0]['rang'], couv=rs[0]['couverture'], total=tot[s], ech=attendu, audite=nq, chap=len(chs), P0=g['P0'], P1=g['P1'], P2=g['P2'], P3=g['P3'],
                     cle=cle, expl=exf, cours=crs, langue=lng, ambig=amb, cle_hi=hi, maj_taux=maj / nq if nq else 0, maj_lo=lo2, maj_hi=hi2, cl=cl))
rows.sort(key=lambda r: (r['rang'], r['matiere']))
if '--md' in sys.argv:
    print('| Matière | Couv. | Questions (total) | Auditées (chap.) | Clés fausses | Expl. fausses | Cours faux | Ambiguës | Langue (P0+P1) | P0 | P1 | P2 | Défauts majeurs (IC 95 %) | Clés fausses, borne haute 95 % | Classe |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for r in rows:
        print(f"| `{r['matiere']}` | {r['couv']} | {r['total']} | {r['audite']} ({r['chap']}) | {r['cle']} | {r['expl']} | {r['cours']} | {r['ambig']} | {r['langue']} | {r['P0']} | {r['P1']} | {r['P2']} | {100*r['maj_taux']:.1f} % [{100*r['maj_lo']:.1f} ; {100*r['maj_hi']:.1f}] | {100*r['cle_hi']:.1f} % | {r['cl']} |")
else:
    for r in rows:
        if r['audite']: print(f"{r['cl']} {r['matiere']:32s} {r['couv']} aud={r['audite']:4d}/{r['ech']:4d} P0={r['P0']} (clé {r['cle']}, expl {r['expl']}, cours {r['cours']}) P1={r['P1']} P2={r['P2']} P3={r['P3']} maj={100*r['maj_taux']:.1f}%")
    print(sum(r['audite'] for r in rows), 'auditées /', sum(r['ech'] for r in rows))
