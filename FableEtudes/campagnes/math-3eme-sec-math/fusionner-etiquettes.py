#!/usr/bin/env python3
"""Ajoute au registre content/misconceptions.json les étiquettes etiquettes/NN.json employées par le sujet (idempotent)."""
import json, pathlib, re, sys
reg = pathlib.Path("content/misconceptions.json"); txt = reg.read_text(); j = json.loads(txt)
assert json.dumps(j, ensure_ascii=False, indent=2) + "\n" == txt, "format du registre inattendu"
# étiquettes nées dans ce sujet dont le libellé a changé depuis : seules celles-ci sont réécrites
MAJ = {"math.prob.reunion-intersection-non-retranchee"}
used = set(re.findall(r'"(math\.[a-z0-9.-]+)"', " ".join(p.read_text() for p in pathlib.Path("content/math-3eme-sec-math").rglob("*.json"))))
n = 0; seen = {}
for f in sorted(pathlib.Path("FableEtudes/campagnes/math-3eme-sec-math/etiquettes").glob("*.json")):
    for k, v in json.loads(f.read_text()).items():
        seen[k] = f.name
        if k not in used: print("non employée:", f.name, k); continue
        if k not in j: j[k] = v; n += 1
        elif k in MAJ and j[k] != v: j[k] = v; print("mise à jour:", k)
for k in sorted(used - set(j)): print("INCONNUE:", k)
reg.write_text(json.dumps(j, ensure_ascii=False, indent=2) + "\n"); print("ajoutées", n)
