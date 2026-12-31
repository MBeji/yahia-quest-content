#!/usr/bin/env python3
"""Liste, par mission, les numéros des questions qui diffèrent de origin/main. usage : modifiees.py <mission.json>…"""
import json, subprocess, sys
for f in sys.argv[1:]:
    neuf = json.load(open(f))["questions"]
    r = subprocess.run(["git", "show", f"origin/main:{f}"], capture_output=True, text=True)
    vieux = json.loads(r.stdout)["questions"] if r.returncode == 0 else []
    n = [str(i + 1) for i, q in enumerate(neuf) if q not in vieux]
    print(f"{f} : {', '.join('Q' + x for x in n) if n else 'aucune'} (sur {len(neuf)})")
