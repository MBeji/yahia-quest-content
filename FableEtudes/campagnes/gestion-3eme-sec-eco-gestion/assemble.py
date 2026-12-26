#!/usr/bin/env python3
"""Assemble parts/*.md en fiche de programme, et inscrit le sujet au manifeste (chapitres.tsv)."""
import json, re, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
D = pathlib.Path(__file__).resolve().parent
P = R / "content/programmes-officiels"
rows = [l.split("\t") for l in (D / "chapitres.tsv").read_text().splitlines() if l.strip()]
head = """# Gestion — 3ᵉ année secondaire, section Économie et gestion · programme officiel CNP

> **Source** (une seule, aucun guide enseignant au corpus ⇒ le manuel élève fait référence) : manuel élève
> `229364P00.pdf`, « Gestion, 3ème année de l'enseignement secondaire, section Économie & Gestion », Centre National
> Pédagogique, 416 pages (page PDF = page imprimée), conforme au programme applicable à partir de septembre 2006.
> **Langue** : `fr`. **gradeSlug** : `3eme-sec-eco-gestion`. **subject id** : `gestion-3eme-sec-eco-gestion`.
> **Transcrit le** : 2026-12-25, lu en entier (texte de toutes les pages, image de la quasi-totalité).
> **Statut** : `validee-r7`, profondeur de génération. L'économie, autre matière de la section, n'a pas de manuel au corpus.

> **Lecture de la fiche.** Le manuel n'imprime aucun corrigé : toute réponse ou tout calcul marqué « CL » ou « complément du
> lecteur » a été calculé par le lecteur et n'est pas une donnée du manuel. `[sic]` = coquille imprimée ; les erreurs du manuel
> et leur valeur juste sont listées sous-section 8 « Lecture » de chaque section. Taux et barèmes (TVA, CNSS, impôt,
> TFP, FOPROLOS, taux bancaires) sont ceux de l'édition : datés.

## 1. Cadre

"""
z = (D / "parts/00.md").read_text().strip()
z = re.sub(r"^#+ ", "### ", z, flags=re.M)
chap = "\n\n## 4. Chapitrage retenu (→ `manifest/3eme-sec-eco-gestion.json`)\n\nUn chapitre par section du manuel ; les sections 2.02, 2.06 et 2.24, qui portent 9 ou 10 notions, donnent chacune deux chapitres.\n\n| # | slug | section de la fiche | pages du manuel |\n| --- | --- | --- | --- |\n"
chap += "".join(f"| {int(s[:2])} | `{s}` | § {f}, {n} | {p} |\n" for s, f, n, p in rows)
body = "\n\n## 2. Contenu du manuel, section par section\n\n"
for i in range(1, 31):
    body += (D / f"parts/{i:02d}.md").read_text().strip() + "\n\n"
tail = """## 6. Incertitudes

- Un seul manuel (programme 2006), pas de guide : les bornes de scope sont celles du manuel.
- Le manuel se contredit par endroits (objectifs de l'investissement p.63/64, enchaînement des tâches p.164/167, « salaire net »
  et « net à payer » p.325-329) : une question fermée cite son critère. Erreurs imprimées : § 8 de chaque section.
"""
out = P / "programme/3eme-sec-eco-gestion/gestion.md"
out.parent.mkdir(exist_ok=True)
out.write_text(head + z + chap + body + tail)
m = P / "manifest/3eme-sec-eco-gestion.json"
d = json.loads(m.read_text())
d["subjects"] = [s for s in d["subjects"] if s["id"] != "gestion-3eme-sec-eco-gestion"]
txt = json.dumps(d, ensure_ascii=False, indent=2)
sub = ",\n    {\n      \"id\": \"gestion-3eme-sec-eco-gestion\",\n      \"name\": \"Gestion\",\n      \"contentLanguage\": \"fr\",\n      \"chapters\": [\n"
sub += ",\n".join("        " + "{ " + f'"slug": "{s}", "notion": {json.dumps(n, ensure_ascii=False)}, "manuel": {{ "code": "229364", "pages": "{p}" }}' + " }" for s, f, n, p in rows)
sub += "\n      ]\n    }"
i = txt.rindex("\n  ]\n}")
m.write_text(txt[:i] + sub + txt[i:] + "\n")
json.loads(m.read_text())
print(out, len(out.read_text().splitlines()))
