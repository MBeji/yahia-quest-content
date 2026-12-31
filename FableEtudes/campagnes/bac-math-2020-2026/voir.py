#!/usr/bin/env python3
"""Affiche des missions en texte compact : figures réduites à leur titre et à leurs textes. Rien n'est modifié.
usage : python3 voir.py [--aveugle] <mission.json>…   (--aveugle : sans clé ni explication, pour l'auditeur)"""
import json, re, sys
aveugle = "--aveugle" in sys.argv
CLES = ("correctOption", "correctOptions", "correctValue", "tolerance", "correctOrder", "correctPairs", "answerKey", "acceptedAnswers", "answer", "explanation", "misconceptionTag", "hint")

def fig(m):
    s = m.group(0)
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    mots = " | ".join(x.strip() for x in re.findall(r"<text[^>]*>(.*?)</text>", s, re.S))
    return f" [FIGURE : {t.group(1).strip() if t else '?'} ; textes : {re.sub('<[^>]+>', '', mots)}]"

def net(s): return re.sub(r"<svg.*?</svg>", fig, s, flags=re.S)

for f in [a for a in sys.argv[1:] if not a.startswith("--")]:
    e = json.load(open(f))
    print(f"\n{'=' * 100}\n{f}\n{e['title']}")
    for i, q in enumerate(e["questions"], 1):
        print(f"\n--- Q{i} [{q.get('type', 'mcq')}] {net(q['prompt'])}")
        for k, v in q.items():
            if k in ("prompt", "type", "difficulty") or (aveugle and k in CLES): continue
            if k == "options":
                for o in v:
                    x = "" if aveugle or not o.get("misconceptionTag") else f"  «{o['misconceptionTag']}»"
                    print(f"    {o['id']}) {net(o['text'])}{x}")
            else: print(f"    {k}: {net(v) if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}")
