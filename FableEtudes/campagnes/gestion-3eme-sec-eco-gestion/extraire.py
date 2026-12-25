#!/usr/bin/env python3
"""Énoncés d'un chapitre SANS clés ni explications, pour la résolution à l'aveugle. Usage : extraire.py <slug>
Et mesure des QCM dont la clé est strictement la plus longue / la plus courte : extraire.py <slug> --mesure"""
import json, pathlib, random, sys
R = pathlib.Path(__file__).resolve().parents[3] / "content/gestion-3eme-sec-eco-gestion" / sys.argv[1]
files = [R / "quiz.json"] + sorted((R / "exercices").glob("*.json"))
n = lo = sh = 0; keys = {}
for f in files:
    d = json.loads(f.read_text())
    for i, q in enumerate(d["questions"], 1):
        t = q.get("type", "mcq")
        if t == "mcq" and "correctOption" in q:
            L = {o["id"]: len(o["text"]) for o in q["options"]}; k = q["correctOption"]; oth = [v for a, v in L.items() if a != k]
            n += 1; keys[k] = keys.get(k, 0) + 1
            if L[k] > max(oth): lo += 1; print("  LONGUE", f.name, i) if "--mesure" in sys.argv else None
            if L[k] < min(oth): sh += 1
        if "--mesure" in sys.argv: continue
        q = json.loads(json.dumps(q)); random.seed(i)
        for k in ("correctOption", "correctOptions", "correctOrder", "explanation", "hint"): q.pop(k, None)
        ak = q.pop("answerKey", None)
        if isinstance(ak, dict) and "unit" in ak: q["unit"] = ak["unit"]
        def strip(o):
            if isinstance(o, dict):
                o.pop("misconceptionTag", None); o.pop("correct", None); [strip(v) for v in o.values()]
            elif isinstance(o, list):
                [strip(v) for v in o]
        strip(q)
        if t in ("matching", "ordering"):
            random.shuffle(q["options"])
            q["options"] = [o["text"] for o in q["options"]]
        print(f"== {f.name} Q{i} [{t}]"); print(json.dumps(q, ensure_ascii=False, indent=0))
if "--mesure" in sys.argv: print(f"{n} QCM ; clé la plus longue {lo} ({100*lo/max(n,1):.0f} %) ; la plus courte {sh} ; clés {keys}")
