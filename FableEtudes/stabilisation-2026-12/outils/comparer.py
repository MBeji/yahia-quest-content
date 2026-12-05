#!/usr/bin/env python3
"""Compare les réponses à l'aveugle d'un auditeur aux clés du corpus.
Usage : python3 -I .../comparer.py <matiere> <chapitre>
Lit   : audits/<matiere>/<chapitre>.reponses.json  — {"<fichier>#<n>": réponse}
        réponse = "b" (qcm) · ["a","c"] (multi) · ["b","a","c"] (ordering) · [["l1","r2"],…] (matching)
                  · 12.5 (numeric) · "texte" (short_answer) · null si la question est insoluble/ambiguë
Écrit : audits/<matiere>/<chapitre>.comparaison.json et affiche les désaccords avec clé + explication."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from aveugle import items, SUF
def norm(s): return ' '.join(str(s).lower().replace('ـ', '').split())
def main(subject, chapter):
    rp = f"{HERE}/../audits/{subject}/{chapter}{SUF}.reponses.json"
    rep = json.load(open(rp)); res = []; n = ok = 0
    for rel, i, d, q in items(subject, chapter):
        qid = f"{rel}#{i}"; t = q.get('type', 'qcm'); t = 'qcm' if t == 'mcq' else t; n += 1
        a = rep.get(qid, '__ABSENT__'); k = q.get('answerKey', {})
        if t == 'qcm': key = q['correctOption']; same = a == key
        elif t == 'multi': key = sorted(k['correct']); same = isinstance(a, list) and sorted(a) == key
        elif t == 'ordering': key = k['order']; same = a == key
        elif t == 'matching': key = sorted(map(tuple, k['pairs'])); same = isinstance(a, list) and sorted(map(tuple, a)) == key
        elif t == 'numeric':
            key = k; 
            try: same = abs(float(a) - float(k['value'])) <= float(k.get('tolerance', 0)) + 1e-9
            except Exception: same = False
        else:
            key = [k.get('text')] + list(q.get('acceptedAnswers', [])); same = norm(a) in [norm(x) for x in key]
        ok += same
        res.append({'id': qid, 'type': t, 'accord': bool(same), 'auditeur': a, 'cle': key})
        if not same:
            print(f"\n=== DÉSACCORD {qid} [{t}] — auditeur : {json.dumps(a, ensure_ascii=False)} · clé : {json.dumps(key, ensure_ascii=False)}")
            print('énoncé :', q['prompt'][:600]); 
            for o in q.get('options', []): print('  ', o['id'], o['text'][:200])
            print('explication :', q.get('explanation', '')[:900])
    json.dump(res, open(f"{HERE}/../audits/{subject}/{chapter}{SUF}.comparaison.json", 'w'), ensure_ascii=False, indent=1)
    print(f"\n{subject}/{chapter} : {ok}/{n} accords, {n - ok} désaccords")
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
