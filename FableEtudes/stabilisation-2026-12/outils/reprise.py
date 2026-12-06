#!/usr/bin/env python3
"""Met à jour file-de-reprise.json et lots-restants.json : retire les lots rendus (chaque chapitre
du lot a son .constats.json dans audits/<matière>/, avec le suffixe .pK pour une tranche).
Usage : python3 -I reprise.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(HERE + '/..')
lots = {l['lot']: l for l in json.load(open(B + '/lots.json'))}
def rendu(l):
    suf = ('.p' + l['part'].split('/')[0]) if l.get('part') else ''
    return all(os.path.exists(f"{B}/audits/{s}/{c}{suf}.constats.json") for s, c, _ in l['items'])
for nom in ('file-de-reprise.json', 'lots-restants.json'):
    f = json.load(open(f"{B}/{nom}")); g = [x for x in f if not rendu(lots[x])]
    json.dump(g, open(f"{B}/{nom}", 'w')); print(nom, len(f), '→', len(g), '| questions restantes :', sum(lots[x]['q'] for x in g))
