#!/usr/bin/env python3
"""Candidats « fuite » d'une mission d'examen : la clé d'une question se lit dans l'énoncé ou les options d'une autre.
usage : python3 fuites.py <fichiers.json…>   Candidats à juger, pas un verdict (une donnée du sujet peut coïncider)."""
import json, re, sys
N = re.compile(r"(?<![\w,.])[−-]?\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:,\d+)?|(?<![\w,.])[−-]?\d+(?:[,.]\d+)?")
def nums(t): return {re.sub(r"[ \u00a0\u202f]", "", x).replace("−", "-").replace(".", ",") for x in N.findall(t or "")}
def opts(q): return [(o.get("id"), o.get("text", "")) for o in q.get("options", []) or []]
def cle(q):
    k = q.get("correctOption"); ks = q.get("correctOptions") or ([k] if k else [])  # answerKey (numeric, multi) : plus bas ; matching : à juger à l'œil
    t = [x for i, x in opts(q) if i in ks]
    for c in ("answer", "correctAnswer", "numericAnswer", "correctValue", "value"):
        if isinstance(q.get(c), (int, float, str)): t.append(str(q[c]).replace(".", ","))
    ak = q.get("answerKey") or {}
    if isinstance(ak.get("value"), (int, float)): t.append(f"{ak['value']:.9g}".replace(".", ",") if abs(ak["value"]) < 1e5 else str(ak["value"]).replace(".", ","))
    t += [x for i, x in opts(q) if i in (ak.get("correct") or []) and isinstance(ak.get("correct"), list)]
    return t
tot = 0
for f in sys.argv[1:]:
    Q = json.load(open(f))["questions"]; L = []
    for i, q in enumerate(Q):
        for k in cle(q):
            n = {x for x in nums(k) if len(x.strip("-")) > 1} - nums(q["prompt"])
            for j, r in enumerate(Q):
                if i == j: continue
                ou = []
                if n & nums(r["prompt"]) or (len(k) > 12 and k in r["prompt"]): ou.append("énoncé")
                ou += [f"option {o}" for o, x in opts(r) if n & nums(x) or (len(k) > 12 and k == x)]
                if ou: L.append(f"  clé Q{i+1} « {k[:70]} » → Q{j+1} : {', '.join(ou)}  {sorted(n & (nums(r['prompt'])|set().union(*[nums(x) for _,x in opts(r)] or [set()])))}")
    if L: tot += len(L); print(f); print("\n".join(L))
print(f"{tot} candidat(s)")
