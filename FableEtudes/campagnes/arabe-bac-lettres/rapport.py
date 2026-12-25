#!/usr/bin/env python3
"""Enregistre le rapport d'un agent dans audits/. usage : rapport.py <id agent> <nom de fichier>"""
import glob, json, os, sys
aid, nom = sys.argv[1:3]
best = ""
def walk(o):
    global best
    if isinstance(o, str):
        k = f'<agent-message from="{aid}">'
        if k in o:
            t = o.split(k, 1)[1].split("</agent-message>", 1)[0]
            t = t.split("The report follows:", 1)[-1]
            t = "\n".join(l[2:] if l.startswith("  ") else l for l in t.strip("\n").split("\n")).strip()
            best = t or best
    elif isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
for f in glob.glob(os.path.expanduser("~/.claude/projects/-home-user-yahia-quest-content/*.jsonl")):
    for l in open(f, encoding="utf-8"):
        if aid in l:
            try: walk(json.loads(l))
            except ValueError: pass
if not best: sys.exit("rapport introuvable")
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audits"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, nom), "w", encoding="utf-8").write(best + "\n"); print(nom, len(best))
