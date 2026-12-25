#!/usr/bin/env python3
"""Contrôle local d'un chapitre : taux de clé la plus longue, nombres et citations absents de la fiche.
usage : controle.py <slug>"""
import glob, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
d = f"{R}/content/histoire-geo-bac/{sys.argv[1]}"
fi = f"{R}/content/programmes-officiels/programme/bac-lettres/histoire-geo.md"
txt = open(fi, encoding="utf-8").read() if os.path.exists(fi) else "\n".join(open(p, encoding="utf-8").read() for p in glob.glob(os.path.dirname(os.path.abspath(__file__)) + "/parts/*.md"))
norm = lambda s: re.sub(r"[\u064b-\u0652\u0670\u0640\s.,،؛:!؟?\"«»()\[\]…*_-]", "", s)
F = norm(txt); nb = lambda s: set(x.replace(",", ".").strip(".") for x in re.findall(r"\d+(?:[.,]\d+)*", re.sub(r"(?<=\d)[ \u00a0\u202f](?=\d{3}\b)", "", s)))
N = nb(txt)
tot = longest = short = 0; lettres = {}
for f in [f"{d}/quiz.json"] + sorted(glob.glob(f"{d}/exercices/*.json")):
    if not os.path.exists(f): continue
    j = json.load(open(f, encoding="utf-8")); Q = j.get("questions", j) if isinstance(j, dict) else j
    for i, q in enumerate(Q, 1):
        o = q.get("options")
        k = q.get("correctOption") or q.get("correctOptionId") or q.get("correct")
        if not o or k is None: continue
        L = {(x.get("id") or n): len(re.sub(r"[\u064b-\u0652]", "", x.get("text", ""))) for n, x in enumerate(o)} if isinstance(o, list) else {n: len(str(x)) for n, x in o.items()}
        if k not in L: print("clé inconnue", f, i, k); continue
        tot += 1; lettres[k] = lettres.get(k, 0) + 1; w = [v for n, v in L.items() if n != k]
        if L[k] > max(w): longest += 1; print("clé la plus longue :", os.path.basename(f), i, L[k], w)
        if L[k] < min(w): short += 1
if tot: print(f"clé strictement la plus longue {longest}/{tot} = {100*longest/tot:.0f} % ; la plus courte {short}/{tot} = {100*short/tot:.0f} % ; lettres {lettres}")
for f in [f"{d}/cours.md", f"{d}/resume.md", f"{d}/quiz.json"] + sorted(glob.glob(f"{d}/exercices/*.json")):
    if not os.path.exists(f): continue
    t = open(f, encoding="utf-8").read()
    if f.endswith(".json"): t = json.dumps(json.loads(t), ensure_ascii=False)
    v = re.sub(r"<(?!text|/text|tspan|/tspan|title|/title|desc|/desc)[^>]*>|<(?:text|tspan)[^>]*>", " ", t).replace('\\"', '"').replace("\\n", " ")
    n = sorted(x for x in nb(v) if len(x) > 1 and x not in N)
    c = [x for x in re.findall(r"«\s*([^»]{12,})»", v) if norm(x) not in F]
    if n: print(os.path.basename(f), "nombres absents de la fiche :", *n)
    for x in c: print(os.path.basename(f), "citation absente de la fiche :", x[:140])
