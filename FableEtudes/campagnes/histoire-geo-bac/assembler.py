#!/usr/bin/env python3
"""Assemble la fiche depuis parts/ et met à jour les deux manifestes et le registre du couple.
usage : assembler.py [statut]   (statut du registre : en-cours | partielle | complete | validee-r7 ; défaut complete)"""
import json, os, sys, datetime
ici = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(ici + "/../../.."); P = R + "/content/programmes-officiels"
statut = sys.argv[1] if len(sys.argv) > 1 else "complete"
jour = datetime.date.today().isoformat()
C = [l.rstrip("\n").split("\t") for l in open(ici + "/chapitres.tsv", encoding="utf-8")]
def lire(n):
    q = f"{ici}/parts/{n}.md"
    if not os.path.exists(q): print("section absente :", n); return ""
    return open(q, encoding="utf-8").read().strip() + "\n"
t = open(ici + "/entete-fiche.md", encoding="utf-8").read().replace("{STATUT}", statut).replace("{JOUR}", jour)
t += "\n## 4. Chapitrage retenu\n\n| # | code | slug | notion | manuel (pages imprimées) |\n| --- | --- | --- | --- | --- |\n"
t += "".join(f"| {i} | {c} | `{s}` | {n} | `{m}` · p. {p} |\n" for i, (c, s, n, m, p) in enumerate(C, 1))
t += "\n# Leçons\n\n" + "\n".join(lire(x) for x in ["H00"] + [c[0] for c in C if c[0][0] == "H"] + ["G00"] + [c[0] for c in C if c[0][0] == "G"] + ["HL", "GL"])
open(P + "/programme/bac-lettres/histoire-geo.md", "w", encoding="utf-8").write(t)
for g in ("bac-lettres", "bac-eco-gestion"):
    f = f"{P}/manifest/{g}.json"; raw = open(f, encoding="utf-8").read(); m = json.loads(raw)
    s = {"id": f"histoire-geo-{g}", "name": "التاريخ والجغرافيا", "contentLanguage": "ar",
         "chapters": [{"slug": s, "notion": n, "manuel": {"code": c, "pages": p}} for _, s, n, c, p in C]}
    m["subjects"] = [x for x in m["subjects"] if x["id"] != s["id"]] + [s]
    if "HISTOIRE-GÉOGRAPHIE" not in m["note"]:
        m["note"] += " ▸ HISTOIRE-GÉOGRAPHIE (ajoutée le " + jour + ") : manuels élèves 207422 et 206422 (2 tomes), communs aux sections Lettres et Économie-gestion d'après leurs pages de titre. Contenu mutualisé par compileTo depuis content/histoire-geo-bac/ ; chapitrage IDENTIQUE dans les deux manifestes. Fiche : programme/bac-lettres/histoire-geo.md."
    open(f, "w", encoding="utf-8").write(json.dumps(m, ensure_ascii=False, indent=2) + "\n")
f = P + "/suivi/bac-lettres.json"; d = json.load(open(f, encoding="utf-8"))
e = json.load(open(ici + "/registre.json", encoding="utf-8")); e["statut"] = statut; e["maj"] = jour
d["fiches"] = [x for x in d["fiches"] if x["matiere"] != e["matiere"]] + [e]
open(f, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("fiche", len(t.encode()), "octets,", len(C), "chapitres")
