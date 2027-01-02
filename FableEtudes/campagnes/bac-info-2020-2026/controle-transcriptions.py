"""Contrôle de forme des transcriptions de sujets : python3 controle-transcriptions.py bac-info [bac-math …]
En-tête = sources.json, titres lisibles par la machine, total sur 20, chapitres du rattachement existants."""
import glob, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")) + "/"
M = {"math": "mathematiques", "pc": "sciences-physiques", "tech": "technologie"}
ko = 0
for sec in sys.argv[1:]:
    src = json.load(open(f"{R}FableEtudes/campagnes/{sec}-2020-2026/sources.json"))
    for k in sorted({k.split("_")[0] for k in src}):
        m, a, t = k.split("-")
        p = f"{R}content/programmes-officiels/examens-nationaux/{sec}/{M[m]}/{a}-{t}.md"
        pb, x = [], open(p).read() if os.path.exists(p) else ""
        if "TRANSCRIPTION INCOMPLÈTE" in x:
            print(f"⚠ {sec}/{k} : source défectueuse, voir l'avertissement en tête du fichier"); continue
        if "A_TRANSCRIRE" in x or not x:
            print(f"… {sec}/{k} : à transcrire"); ko += 1; continue
        for kk, v in src.items():
            if kk.split("_")[0] == k:
                pb += [f"{c} ≠ sources.json" for c in ("page", "fichier", "sha256") if v[c] not in x]
        T = re.findall(r"^## (.*)$", x, re.M)
        if m != "tech":
            pat = r"Exercice \d+ \((\d+(?:[.,]\d+)?) points?\)" if m == "math" else r"(?:Chimie|Physique) — Exercice \d+ \((\d+(?:[.,]\d+)?) points?\)"
            pts = [re.match(pat, l) for l in T if "Exercice" in l]
            pb += [f"titre non lisible : {l}" for l, q in zip([l for l in T if "Exercice" in l], pts) if not q]
            s = sum(float(q[1].replace(",", ".")) for q in pts if q)
            if s != 20: pb.append(f"total {s}")
        if "## Rattachement" not in x: pb.append("rattachement absent")
        else:
            r = x.split("## Rattachement")[1]
            S = re.findall(r"([a-z-]+-bac-[a-z]+)/(\d\d[\w-]+)", r)
            if not S: pb.append("aucun chapitre cité")
            pb += [f"chapitre inconnu {u}/{c}" for u, c in S if not os.path.exists(f"{R}content/{u}/{c}/chapter.json")]
            n = len([l for l in r.splitlines() if l.startswith("- ")])
            if m != "tech" and n != len([l for l in T if "Exercice" in l]): pb.append(f"{n} lignes de rattachement")
        ill = x.count("[illisible")
        print(("✗" if pb else "✓"), f"{sec}/{k}", "; ".join(pb), f"({ill} illisible)" if ill else "")
        ko += bool(pb)
sys.exit(ko > 0)
