#!/usr/bin/env python3
"""Ajoute au registre content/misconceptions.json les étiquettes d'etiquettes/*.json (idempotent, sous verrou).

Chaque etiquettes/NN.json : { "phys.<theme>.<slug>": {"subject":"phys","labels":{"fr":"…","en":"…","ar":"…"}} }
Usage : python3 ajoute-etiquettes.py            (depuis n'importe où)
Après un `git checkout origin/main -- content/misconceptions.json`, le relancer refait le registre.
"""
import fcntl, glob, json, os, sys
ici = os.path.dirname(os.path.abspath(__file__))
reg = os.path.join(ici, "../../../content/misconceptions.json")
with open("/tmp/etiquettes-phys-2sec.lock", "w") as verrou:
    fcntl.flock(verrou, fcntl.LOCK_EX)
    data = json.load(open(reg, encoding="utf-8"))
    neuves = 0
    for f in sorted(glob.glob(os.path.join(ici, "etiquettes/*.json"))):
        for k, v in json.load(open(f, encoding="utf-8")).items():
            if not k.startswith("phys.") or v.get("subject") != "phys" or not all(v.get("labels", {}).get(l) for l in ("fr", "en", "ar")):
                sys.exit(f"{f}: étiquette mal formée {k}")
            neuves += k not in data
            data[k] = v
    tmp = reg + ".tmp"
    open(tmp, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    os.replace(tmp, reg)
    print(f"{neuves} étiquette(s) ajoutée(s), {len(data)} au total")
