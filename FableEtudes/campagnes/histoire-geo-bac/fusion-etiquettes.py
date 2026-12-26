"""Union à trois voies de content/misconceptions.json : prend la version de main (theirs) et y ajoute les étiquettes propres à la branche.
usage : fusion-etiquettes.py <base> <branche> <main> <sortie>"""
import json, sys
b, o, t = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:4])
def cont(d): return d if not (len(d) and isinstance(next(iter(d.values())), dict) and "misconceptions" in d) else d["misconceptions"]
def add(b, o, t, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k not in t:
                if k not in b: t[k] = v
            elif v != t[k]:
                if isinstance(v, (dict, list)): add(b.get(k, type(v)()), v, t[k], path + "/" + k)
                elif v != b.get(k): print("À TRANCHER", path, k)
    elif isinstance(o, list):
        kid = lambda x: x.get("tag") or x.get("id") or json.dumps(x, sort_keys=True) if isinstance(x, dict) else x
        have, old = {kid(x) for x in t}, {kid(x) for x in b}
        for x in o:
            if kid(x) not in have and kid(x) not in old: t.append(x)
add(b, o, t)
json.dump(t, open(sys.argv[4], "w", encoding="utf-8"), ensure_ascii=False, indent=2); open(sys.argv[4], "a").write("\n")
