#!/usr/bin/env python3
"""Écrit le registre des missions (gisement.json) d'après les transcriptions, le routage et les missions présentes.
usage : registre.py <racine du corpus à remplir> <index.csv du Drive> [slug déjà en ligne...]"""
import csv, glob, json, os, re, sys
ici = os.path.dirname(os.path.abspath(__file__)); rac = os.path.abspath(sys.argv[1]); enligne = set(sys.argv[3:])
idx = {r["sha256"]: r for r in csv.DictReader(open(sys.argv[2], encoding="utf-8")) if r["section"] == "bac-lettres" and r["matiere"] == "arabe"}
P = f"{rac}/content/programmes-officiels"; docs = []
for f in sorted(glob.glob(f"{P}/examens-nationaux/bac-lettres/arabe/20*.md")):
    t = open(f, encoding="utf-8").read().split("---")[1]
    g = lambda k: re.search(rf"^{k}: *(.+)$", t, re.M).group(1).strip().strip('"')
    r = idx[g("sha256")]
    docs.append({"id": f"{g('session')}-{g('type_session')}", "nature": "examen", "examen": g("examen"), "session": int(g("session")),
        "type_session": g("type_session"), "fichier": g("fichier"), "reheberge_par": "devoir.tn",
        "drive": "cnp-officiel/examens-nationaux/bac/" + r["zip"], "sha256": g("sha256"), "pages": int(r["pages"]), "lecture": "vision",
        "programme": "en vigueur", "entete_ministere": True, "statut": "lu", "transcription": "versionnee"})
mis = []
for l in open(f"{ici}/ROUTAGE-EXAMENS.md", encoding="utf-8"):
    c = [x.strip() for x in l.split("|")]
    if len(c) < 8 or not re.match(r"20\d\d-(principale|controle)$", c[1]): continue
    s, n, nat, slug = c[1], c[2], c[3], c[6].strip("`")
    fs = glob.glob(f"{rac}/content/arabic-bac-lettres/{slug}/exercices/*-examen-{s}-m{n}-*.json"); assert len(fs) < 2, fs
    m = {"id": f"{s}#{n}", "origine": "examen", "sources": [f"{s}#{n}"], "chapitre": slug}
    if fs: m["fichier"] = os.path.basename(fs[0])
    m |= {"etage": "d3", "etapes": len(json.load(open(fs[0]))["questions"]) if fs else (6 if "تحليل" in nat else 5),
          "statut": ("publiee" if slug in enligne else "mergee") if fs else "planifiee"}
    mis.append(m)
assert len(docs) == 22 and len(mis) == 66, (len(docs), len(mis))
o = f"{P}/sources-externes/web-bac-lettres-arabe"; os.makedirs(o, exist_ok=True)
json.dump({"couple": "bac-lettres/arabe", "etude": 36, "fixeLe": "2026-12-25",
  "regle": "examens : 22 sujets 2009-2019 présents au Drive (principale et contrôle de chaque année) ; une mission par موضوع (#1 et #2 مقال, #3 تحليل نصّ), au chapitre de l'œuvre mobilisée ; sujets ré-hébergés par devoir.tn ; corrigés non lus (origine à établir, R-2)",
  "statuts": "planifiee → en-ecriture → en-audit → mergee → publiee (étude 36, D-3)", "documents": docs, "missions": mis},
  open(f"{o}/gisement.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("documents", len(docs), "missions", sum("fichier" in m for m in mis), "/", len(mis))
