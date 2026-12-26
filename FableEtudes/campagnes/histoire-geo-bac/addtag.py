#!/usr/bin/env python3
"""Ajoute une étiquette à content/misconceptions.json sous verrou.
usage : addtag.py <id> "<fr>" "<en>" "<ar>"   (id : hist|geo.<famille>.<erreur>)"""
import fcntl, json, os, re, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../content/misconceptions.json")
i, fr, en, ar = sys.argv[1:5]
if not re.fullmatch(r"(hist|geo)\.[a-z0-9-]+\.[a-z0-9-]+", i):
    sys.exit("id attendu : hist|geo.<famille>.<erreur>")
with open("/tmp/claude-0/misconceptions.lock", "w") as k:
    fcntl.flock(k, fcntl.LOCK_EX)
    raw = open(P, encoding="utf-8").read()
    d = json.loads(raw)
    t = next((d[c] for c in ("misconceptions", "tags") if c in d), d)
    ids = {x["id"] for x in t} if isinstance(t, list) else set(t)
    if i in ids:
        sys.exit("existe déjà : " + i)
    e = {"subject": "histoire-geo", "labels": {"fr": fr, "en": en, "ar": ar}}
    if isinstance(t, list):
        t.append({"id": i, **e})
    else:
        t[i] = e
    tmp = P + ".tmp"
    open(tmp, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    os.replace(tmp, P)
    print("ajoutée :", i)
