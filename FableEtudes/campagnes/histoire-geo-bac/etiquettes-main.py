"""Reprend content/misconceptions.json de main et y place les étiquettes hist.*/geo.* de la branche EN TÊTE (la fin du fichier,
où chaque campagne ajoute les siennes, est en conflit à chaque fusion).
usage : etiquettes-main.py <branche.json> <main.json> <sortie.json>"""
import json, sys
o, t = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
def cible(d):
    if any(k.startswith(("hist.", "geo.")) or "labels" in v for k, v in d.items() if isinstance(v, dict)): return d, None
    for k, v in d.items():
        if isinstance(v, dict) and any(isinstance(x, dict) and "labels" in x for x in v.values()): return v, k
    raise SystemExit("structure inconnue")
a, _ = cible(o); b, cle = cible(t)
mien = lambda k: k.startswith(("hist.", "geo."))
neuf = {k: a[k] for k in a if mien(k)}
prem = next(k for k in b if not mien(k))
res = {prem: b[prem], **neuf, **{k: v for k, v in b.items() if k != prem and k not in neuf}}
if cle: t[cle] = res
else: t = res
open(sys.argv[3], "w", encoding="utf-8").write(json.dumps(t, ensure_ascii=False, indent=2) + "\n")
print(len(neuf), "étiquettes de la matière,", len(res), "au total")
