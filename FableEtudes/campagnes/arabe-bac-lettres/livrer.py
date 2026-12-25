#!/usr/bin/env python3
"""Copie des chapitres audités dans la copie de livraison, avec les seules étiquettes qu'ils emploient.
usage : livrer.py <copie de livraison> <slug> [<slug>...]"""
import json, os, re, shutil, sys
src = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
dst, slugs = os.path.abspath(sys.argv[1]), sys.argv[2:]
m = "content/arabic-bac-lettres"
os.makedirs(f"{dst}/{m}", exist_ok=True)
shutil.copy(f"{src}/{m}/subject.json", f"{dst}/{m}/subject.json")
used = set()
for s in slugs:
    shutil.rmtree(f"{dst}/{m}/{s}", ignore_errors=True); shutil.copytree(f"{src}/{m}/{s}", f"{dst}/{m}/{s}")
for r, _, fs in os.walk(f"{dst}/{m}"):
    for f in fs: used |= set(re.findall(r"arabe\.[\w.-]+", open(os.path.join(r, f), encoding="utf-8").read()))
a = json.load(open(f"{src}/content/misconceptions.json", encoding="utf-8"))
p = f"{dst}/content/misconceptions.json"; b = json.load(open(p, encoding="utf-8"))
new = [k for k in a if k not in b and k in used]
for k in new: b[k] = a[k]
json.dump(b, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2); open(p, "a").write("\n")
print("étiquettes ajoutées :", len(new), *new)
print("étiquettes inconnues :", [u for u in used if u not in b])
