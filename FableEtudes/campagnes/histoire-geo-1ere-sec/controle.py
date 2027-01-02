#!/usr/bin/env python3
"""Contrôle local d'un chapitre : taux de clé la plus longue, nombres et citations absents de la fiche.
usage : controle.py <slug>"""
import glob, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
d = f"{R}/content/histoire-geo-1ere-sec/{sys.argv[1]}"
fi = f"{R}/content/programmes-officiels/programme/1ere-sec/histoire-geo.md"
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

# options presque identiques dans une même question (mots communs / mots de la plus courte >= 0.8)
import glob as _g, json as _j, sys as _s
for _f in sorted(_g.glob(f"content/histoire-geo-1ere-sec/{_s.argv[1]}/quiz.json") + _g.glob(f"content/histoire-geo-1ere-sec/{_s.argv[1]}/exercices/*.json")):
    for _i, _q in enumerate(_j.load(open(_f, encoding="utf-8")).get("questions", []), 1):
        _o = [(o["id"], set(o["text"].split())) for o in _q.get("options") or [] if isinstance(o, dict) and "text" in o]
        for _a in range(len(_o)):
            for _b in range(_a + 1, len(_o)):
                _m = min(len(_o[_a][1]), len(_o[_b][1]))
                if _m >= 3 and len(_o[_a][1] & _o[_b][1]) / _m >= 0.8:
                    print("OPTIONS PROCHES", _f.split("/")[-1], "q", _i, _o[_a][0], _o[_b][0])

# tableaux : chaque ligne a autant de cellules que l'en-tête
for _f in ("cours.md", "resume.md"):
    _n = None
    for _k, _l in enumerate(open(f"content/histoire-geo-1ere-sec/{_s.argv[1]}/{_f}", encoding="utf-8"), 1):
        if _l.startswith("|"):
            _c = _l.count("|")
            if _n is None: _n = _c
            elif _c != _n: print("TABLEAU CASSÉ", _f, "ligne", _k, _c - 1, "cellules au lieu de", _n - 1)
        else: _n = None

# lettres d'un autre alphabet (ni arabe ni latin) glissées dans le texte
import unicodedata as _u, glob as _g
for _f in _g.glob(f"content/histoire-geo-1ere-sec/{_s.argv[1]}/**/*.*", recursive=True):
    for _k, _l in enumerate(open(_f, encoding="utf-8"), 1):
        _x = {c for c in _l if c.isalpha() and not _u.name(c, "").startswith(("ARABIC", "LATIN"))}
        if _x: print("ALPHABET ÉTRANGER", _f, "ligne", _k, _x)
