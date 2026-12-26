"""Ajoute une étiquette d'erreur au registre, sous verrou (plusieurs auteurs écrivent en même temps).
Usage : python3 addtag.py <id bio.…> "<fr, 2e personne>" "<en>" "<ar>" """
import fcntl, json, os, sys
REG = "/home/user/yahia-quest-content/content/misconceptions.json"
tag, fr, en, ar = sys.argv[1:5]
assert tag.startswith("bio.") and tag.count(".") == 2, "id attendu : bio.<famille>.<erreur>"
with open("/tmp/claude-0/s/213134801821/scratchpad/misconceptions.lock", "w") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    data = json.load(open(REG, encoding="utf-8"))
    if tag in data:
        sys.exit(f"déjà présente : {tag} — {data[tag]['labels']['fr']}")
    data[tag] = {"subject": "bio", "labels": {"fr": fr, "en": en, "ar": ar}}
    with open(REG + ".tmp", "w", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    os.replace(REG + ".tmp", REG)
print("ajoutée :", tag)
