"""Affiche les questions d'un chapitre pour relecture rapide (clé marquée *). usage : relire.py <slug> [fichier…]"""
import json, sys, glob
b = f"content/histoire-geo-1ere-sec/{sys.argv[1]}/"
fs = [b + f + ".json" for f in sys.argv[2:]] or [b + "quiz.json"] + sorted(glob.glob(b + "exercices/*.json"))
for f in fs:
    print("==", f.split("/")[-1])
    for i, q in enumerate(json.load(open(f, encoding="utf-8"))["questions"], 1):
        print(i, f"[d{q.get('difficulty')}]", q["prompt"], "\n  ", " / ".join(("*" if o["id"] == q.get("correctOption") else "") + o["id"] + " " + o["text"] for o in q.get("options", [])), "\n   =>", q.get("explanation"))
