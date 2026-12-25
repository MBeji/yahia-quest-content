#!/usr/bin/env python3
"""Assemble la fiche de programme à partir de lots/T*.md et pose le manifeste et le registre du couple."""
import json, os, re
ici = os.path.dirname(os.path.abspath(__file__)); po = os.environ.get("PO") or os.path.join(ici, "../../../content/programmes-officiels")
# numéro, slug, notion, pages, section T de la fiche
CH = [tuple(l.rstrip("\n").split("\t")) for l in open(os.path.join(ici, "chapitres.tsv"), encoding="utf-8") if l.strip()]
tete = open(os.path.join(ici, "entete-fiche.md"), encoding="utf-8").read()
tab = "| # | slug | notion | section | pages |\n| --- | --- | --- | --- | --- |\n" + "".join(f"| {int(n)} | `{s}` | {t} | §{x} | {p} |\n" for n, s, t, p, x in CH)
corps = "\n\n---\n\n".join(open(os.path.join(ici, f"lots/T{i:02d}.md"), encoding="utf-8").read().strip() for i in range(1, 23))
open(os.path.join(po, "programme/2eme-sec-sciences/physique.md"), "w", encoding="utf-8").write(tete.replace("{{CHAPITRES}}", tab) + "\n---\n\n" + corps + "\n")
def ecrit(p, o): open(p, "w", encoding="utf-8").write(json.dumps(o, ensure_ascii=False, indent=2) + "\n")
mp = os.path.join(po, "manifest/2eme-sec-sciences.json"); brut = open(mp, encoding="utf-8").read(); m = json.loads(brut)
suj = {"id": "physique-2eme-sec-sciences", "name": "Physique", "contentLanguage": "fr", "chapters": [{"slug": s, "notion": t, "manuel": {"code": "223231", "pages": p.replace("–", "-")}} for n, s, t, p, x in CH]}
m["subjects"] = [x for x in m["subjects"] if x["id"] != suj["id"]] + [suj]; ecrit(mp, m)
sp = os.path.join(po, "suivi/2eme-sec-sciences.json"); s = json.load(open(sp, encoding="utf-8"))
f = json.load(open(os.path.join(ici, "suivi-fiche.json"), encoding="utf-8"))
s["fiches"] = [x for x in s["fiches"] if x["matiere"] != "physique"] + [f]; ecrit(sp, s)
