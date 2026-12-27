"""usage : reporter.py <slug> <Gxx>  — reporte les anomalies et les règles nouvelles d'un audit."""
import re, sys
D = "FableEtudes/campagnes/histoire-geo-bac/"; slug, g = sys.argv[1:3]; num = slug[:2]
a = open(f"{D}audits/{slug}.md", encoding="utf-8").read()
m = re.search(r"\*\*À ajouter aux « Anomalies » de `parts/" + g + r"\.md`\*\* ?: ?(.*)", a)
if m:
    p = f"{D}parts/{g}.md"; s = open(p, encoding="utf-8").read(); n = f"- (audit {num}) {m[1]}\n"
    k = re.search(r"^(\*\*|#+ )[^\n]*Anomalies[^\n]*\n", s, re.M)
    open(p, "w", encoding="utf-8").write(s[:k.end()] + n + s[k.end():] if k else s.rstrip("\n") + "\n\n**Anomalies (audit)**\n" + n)
print("anomalies :", bool(m))
p = D + "brief-auteur.md"; s = open(p, encoding="utf-8").read().rstrip("\n"); last = max(int(x) for x in re.findall(r"^(\d+)\. ", s, re.M))
t = re.split(r"^#+ .*[Rr]ègles? (?:nouvelles?|proposées?|propres).*$", a, flags=re.M)
r = re.findall(r"^(?:\d+\.|-) (.*)", t[-1], re.M) if len(t) > 1 else []
for i, x in enumerate(r, last + 1):
    x = re.sub(r"^\((?:géographie, )?audit \d+\) ", "", x); s += f"\n{i}. (audit {num}) {x}"; print(i, x[:150])
open(p, "w", encoding="utf-8").write(s + "\n")
