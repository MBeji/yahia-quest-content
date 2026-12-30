#!/usr/bin/env python3
"""Inscrit au registre `gisement.json` d'un couple les sujets et missions de cette campagne, lus dans les fichiers réels.
usage : python3 registre.py <mathematiques|sciences-physiques|chimie|svt>   (depuis la racine du dépôt ; rejouable)"""
import glob, json, os, re, sys
m = sys.argv[1]
cle, dossier, sujet = {
    "mathematiques": ("math", "mathematiques", "math"), "sciences-physiques": ("pc", "sciences-physiques", "physique"),
    "chimie": ("pc", "sciences-physiques", "chimie"), "svt": ("svt", "svt", "svt")}[m]
ici = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(f"{ici}/sources.json"))
p = f"content/programmes-officiels/sources-externes/web-bac-sciences-exp-{m}/gisement.json"
g = json.load(open(p))
docs = {d["id"] for d in g["documents"]}
faites = {(x["chapitre"], x.get("fichier")) for x in g["missions"]}
nd = nm = 0
for k, s in src.items():
    a, an, ty = k.split("-")
    if a != cle: continue
    sid = f"{an}-{ty}"
    fs = sorted(glob.glob(f"content/{sujet}-bac-sciences-exp/*/exercices/[0-9]*-examen-{sid}-ex*.json"))
    if not fs: continue
    if sid not in docs:
        nd += 1
        g["documents"].append({"id": sid, "nature": "examen", "examen": "examen du baccalauréat — section sciences expérimentales",
            "session": int(an), "type_session": ty, "fichier": s["fichier"], "reheberge_par": s["reheberge_par"], "sha256": s["sha256"],
            "pages": s["pages"], "lecture": "vision", "programme": "en vigueur", "entete_ministere": True, "statut": "lu", "transcription": "versionnee"})
    for f in fs:
        ch, nom = f.split("/")[2], os.path.basename(f)
        if (ch, nom) in faites: continue
        nm += 1
        e = json.load(open(f)); n = re.search(r"-ex(\d+)-", nom).group(1)
        g["missions"].append({"id": f"{sid}#{n}", "origine": "examen", "sources": [f"{sid}#{n}"], "chapitre": ch, "fichier": nom,
            "etage": f"d{e['difficulty']}", "etapes": len(e["questions"]), "statut": "publiee"})
g["regle"] = re.sub(r"sessions (20\d\d)-20\d\d", r"sessions \1-2026", g["regle"], count=1).replace(" ; 2024 non servi par le site", "")
if "examens.tn" not in g["regle"]:
    g["regle"] += " ; sujets de la campagne du 2026-12-30 ré-hébergés par examens.tn et orientini.com, résolus par l'auteur puis à l'aveugle par l'auditeur"
json.dump(g, open(p, "w"), ensure_ascii=False, indent=2); open(p, "a").write("\n")
print(f"{m} : +{nd} sujets, +{nm} missions")
