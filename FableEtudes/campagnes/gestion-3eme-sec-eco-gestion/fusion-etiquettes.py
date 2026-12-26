#!/usr/bin/env python3
"""Ajoute au registre content/misconceptions.json les étiquettes des chapitres donnés (ex. : 01 02 03).
N'ajoute que les ids réellement utilisés par le contenu du sujet ; insertion en fin de fichier, le reste est inchangé."""
import json, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent; R = D.parents[2]
reg = R / "content/misconceptions.json"
txt = reg.read_text(); d = json.loads(txt)
used = set(re.findall(r'"misconceptionTag":\s*"([^"]+)"', "".join(p.read_text() for p in (R / "content/gestion-3eme-sec-eco-gestion").rglob("*.json"))))
used |= {t for p in (R / "content/gestion-3eme-sec-eco-gestion").glob("*/chapter.json") for t in json.loads(p.read_text()).get("coursePitfalls", [])}
new = {}
for n in sys.argv[1:]:
    for k, v in json.loads((D / f"etiquettes/{n}.json").read_text()).items():
        if k in d: continue
        if k not in used: print("inutilisée :", k); continue
        assert v["subject"] == "gestion" and set(v["labels"]) == {"fr", "en", "ar"}, k
        v["labels"] = {l: t.rstrip(". ") for l, t in v["labels"].items()}; new[k] = v
if new:
    body = json.dumps(new, ensure_ascii=False, indent=2)[1:]
    txt = txt.rstrip()[:-1].rstrip() + "," + body + "\n"
    json.loads(txt); reg.write_text(txt)
print(len(new), "ajoutées ; manquantes :", sorted(t for t in used if t not in d and t not in new))
