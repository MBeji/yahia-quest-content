#!/usr/bin/env python3
"""Applique mécaniquement les corrections avant→après des constats P0/P1 d'un fichier de constats,
par remplacement textuel exact (une seule occurrence exigée) dans le fichier visé. Ne touche ni aux
clés ni aux champs structurés : ceux-là se font à la main. Marque `suite`.
Usage : python3 -I appliquer.py <matiere> <chapitre> [--sauf <lieu>…]"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
s, c = sys.argv[1], sys.argv[2]; sauf = sys.argv[4:] if '--sauf' in sys.argv else []
p = f"{HERE}/../audits/{s}/{c}.constats.json"; d = json.load(open(p)); base = f"{ROOT}/content/{s}/{c}"
def esc(t): return json.dumps(t, ensure_ascii=False)[1:-1]
for k in d['constats']:
    g = k.get('arbitrage_gravite') or k['gravite']
    if g not in ('P0', 'P1') or k.get('suite') or k['lieu'] in sauf: continue
    lieu = k['lieu']; f = base + '/' + (lieu.split('#')[0] if '#' in lieu else lieu.split(' ')[0])
    cors = k['correction'] if isinstance(k.get('correction'), list) else [k.get('correction') or {}]
    ok = True; txt = open(f).read()
    for co in cors:
        ch = co.get('champ', '')
        if ch in ('correctOption', 'answerKey') or 'misconceptionTag' in ch or not co.get('avant'): ok = False; break
        ff = base + '/' + ch if ch in ('cours.md', 'resume.md') else f
        t = txt if ff == f else open(ff).read()
        a, b = (co['avant'], co['apres']) if ff.endswith('.md') else (esc(co['avant']), esc(co['apres']))
        if t.count(a) != 1: ok = False; print('  introuvable/multiple :', lieu, ch, t.count(a)); break
        t = t.replace(a, b)
        if ff == f: txt = t
        else: open(ff, 'w').write(t)
    if ok: open(f, 'w').write(txt); k['suite'] = 'corrigé'; print('corrigé', lieu)
    else: print('À LA MAIN', lieu)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
