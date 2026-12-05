#!/usr/bin/env python3
"""Fabrique la copie AVEUGLE d'un chapitre : énoncés et options, sans clé ni explication.
Les options des questions `ordering` et la colonne droite des `matching` sont mélangées
(graine fixe) pour que l'ordre du fichier ne trahisse pas la clé.
Usage (racine du dépôt) : python3 -I .../aveugle.py <matiere> <chapitre> [<chapitre>…]
Sortie : FableEtudes/stabilisation-2026-12/travail/<matiere>/<chapitre>.aveugle.json"""
import json, glob, os, random, sys
SUF = ('.p' + os.environ['PART'].split('/')[0]) if os.environ.get('PART') else ''
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
def items(subject, chapter):
    base = f"{ROOT}/content/{subject}/{chapter}"
    files = [f"{base}/quiz.json"] + sorted(glob.glob(f"{base}/exercices/*.json"))
    files = [f for f in files if os.path.exists(f)]
    part = os.environ.get('PART')  # « k/n » : k-ième tranche contiguë des fichiers (gros chapitres)
    if part:
        k, n = map(int, part.split('/')); size = -(-len(files) // n); files = files[(k - 1) * size:k * size]
    for f in files:
        if not os.path.exists(f): continue
        rel = os.path.relpath(f, base); d = json.load(open(f))
        for i, q in enumerate(d.get('questions', []), 1):
            yield rel, i, d, q
def blind(subject, chapter):
    out = []
    for rel, i, d, q in items(subject, chapter):
        t = q.get('type', 'qcm'); t = 'qcm' if t == 'mcq' else t
        it = {'id': f"{rel}#{i}", 'type': t, 'difficulty': q.get('difficulty'), 'prompt': q['prompt']}
        if i == 1: it['mission'] = d.get('title')
        opts = [dict(id=o['id'], text=o['text']) for o in q.get('options', [])]
        rng = random.Random(f"{subject}/{chapter}/{rel}#{i}")
        if t == 'ordering': rng.shuffle(opts)
        if t == 'matching':
            left = [o for o in opts if o['id'].startswith('l')]; right = [o for o in opts if not o['id'].startswith('l')]
            rng.shuffle(right); opts = left + right
        if opts: it['options'] = opts
        if t == 'numeric' and 'unit' in q.get('answerKey', {}): it['unit'] = q['answerKey']['unit']
        out.append(it)
    return out
if __name__ == '__main__':
    s = sys.argv[1]
    for c in sys.argv[2:]:
        os.makedirs(f"{HERE}/../travail/{s}", exist_ok=True)
        b = blind(s, c)
        json.dump(b, open(f"{HERE}/../travail/{s}/{c}{SUF}.aveugle.json", 'w'), ensure_ascii=False, indent=1)
        print(f"{s}/{c}: {len(b)} questions")
