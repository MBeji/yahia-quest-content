#!/usr/bin/env python3
"""Applique les corrections d'un auditeur. usage : appliquer.py [--essai] <corrections.json>
Chaque entrée : {"fichier", "q" (1…), "champ" : "prompt" | "explanation" | "option:<id>" | "title", "avant" : extrait exact et unique, "apres"}.
Rien n'est écrit pour une entrée dont l'extrait « avant » est absent ou présent plusieurs fois."""
import json, sys
essai = "--essai" in sys.argv
ko = 0; docs = {}
for n, c in enumerate(json.load(open([a for a in sys.argv[1:] if not a.startswith("--")][0])), 1):
    d = docs.setdefault(c["fichier"], json.load(open(c["fichier"])))
    if c["champ"] == "title": cible, cle = d, "title"
    elif c["champ"].startswith("option:"):
        cible = next(o for o in d["questions"][c["q"] - 1]["options"] if o["id"] == c["champ"][7:]); cle = "text"
    else: cible, cle = d["questions"][c["q"] - 1], c["champ"]
    if cible[cle].count(c["avant"]) != 1:
        ko += 1; print(f"✗ {n} {c['fichier']} Q{c['q']} {c['champ']} : « {c['avant'][:60]} » trouvé {cible[cle].count(c['avant'])} fois"); continue
    cible[cle] = cible[cle].replace(c["avant"], c["apres"])
    if c.get("retirer_etiquette"): cible.pop("misconceptionTag", None)
if not essai:
    for f, d in docs.items(): open(f, "w").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print(f"{n - ko} appliquées, {ko} refusées, {len(docs)} fichiers{' (essai)' if essai else ''}")
