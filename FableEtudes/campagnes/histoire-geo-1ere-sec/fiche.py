#!/usr/bin/env python3
"""Découpe la fiche en parts/LNN.md (une leçon d'histoire par fichier) ou les y remet.
usage : fiche.py decouper | remettre"""
import os, re, sys
ici = os.path.dirname(os.path.abspath(__file__))
F = os.path.abspath(ici + "/../../..") + "/content/programmes-officiels/programme/1ere-sec/histoire-geo.md"
t = open(F, encoding="utf-8").read()
BLOC = re.compile(r"^#### درس (\d+) .*?(?=^#{2,4} (?!#)|\Z)", re.M | re.S)
blocs = list(BLOC.finditer(t))
assert len(blocs) >= 18, len(blocs)
if sys.argv[1] == "decouper":
    for m in blocs:
        open(f"{ici}/parts/L{int(m[1]):02d}.md", "w", encoding="utf-8").write(m[0].rstrip() + "\n")
    print(len(blocs), "leçons découpées")
else:
    def neuf(m):
        p = f"{ici}/parts/L{int(m[1]):02d}.md"
        return open(p, encoding="utf-8").read().rstrip() + "\n\n" if os.path.exists(p) else m[0]
    t = BLOC.sub(neuf, t)
    open(F, "w", encoding="utf-8").write(t)
    print("fiche", len(t.encode()), "octets")
