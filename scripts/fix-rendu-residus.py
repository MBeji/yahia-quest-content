#!/usr/bin/env python3
"""Corrections mécaniques de lisibilité (chantier stabilisation C1, 2026-12-02).
Chaque règle répond à un résidu constaté dans le rendu réel (renderLesson/renderSummary) :
  R1  ligne `>` seule dans une citation  -> ligne vide (le moteur l'affiche en « &gt; »)
  R2  `#### titre`                        -> `### titre` (le moteur ne rend que h1-h3)
  R3  `**x**` ou `code` dans le titre/la légende d'une directive `::: type …` -> x (non interprété)
  R4  (retirée) les backticks des cours/résumés ne sont plus convertis : le moteur rend le code en ligne et les blocs ``` (2026-12-02), et R-14 s'en sert pour isoler un terme étranger
  R5  `code` dans quiz/exercices JSON     -> code
Usage : fix-rendu-residus.py content [--write]
"""
import os, re, sys
root = sys.argv[1]; write = "--write" in sys.argv
stats = {k: 0 for k in ("R1","R2","R3","R4","R5")}; files = set()
SVG = re.compile(r"<svg[\s\S]*?</svg>", re.I)
def outside_svg(text, fn):
    parts = []; last = 0
    for m in SVG.finditer(text):
        parts.append(fn(text[last:m.start()])); parts.append(m.group(0)); last = m.end()
    parts.append(fn(text[last:])); return "".join(parts)
CODE_SUBJECTS = ("informatique-bac-info", "math-bac-info")  # le code EST le contenu : rendu par le moteur
def md_fix(text, keep_code=False):
    def seg(t):
        out = []; fence = False
        for line in t.split("\n"):
            if fence or line.startswith("```"):
                if line.startswith("```"): fence = not fence
                out.append(line); continue
            if re.fullmatch(r">[ \t]*", line): stats["R1"] += 1; line = ""
            elif line.startswith("#### "): stats["R2"] += 1; line = "### " + line[5:]
            if re.match(r":::[ \t]+[a-z]+\b", line):
                n = len(re.findall(r"\*\*", line))
                if n: stats["R3"] += 1; line = line.replace("**", "")
                line = re.sub(r"`([^`]+)`", r"\1", line)
            else:
                def bold(m):
                    stats["R4"] += 1
                    pre = line[:m.start()]; post = line[m.end():]
                    if (pre.count("**") % 2 or pre.endswith("*") or post.startswith("*") or "*" in m.group(1)
                            or line.lstrip().startswith("#")): return m.group(1)
                    return "**" + m.group(1) + "**"
                if False: line = re.sub(r"`([^`\n]+)`", bold, line)
            out.append(line)
        return "\n".join(out)
    return outside_svg(text, seg)
for d, _, fs in os.walk(root):
    for f in fs:
        p = os.path.join(d, f)
        if f in ("cours.md", "resume.md"):
            t = open(p, encoding="utf-8", newline="").read(); n = md_fix(t, keep_code=any(("/" + c + "/") in p.replace(os.sep, "/") for c in CODE_SUBJECTS))
        elif f.endswith(".json") and ("exercices" in d or f == "quiz.json"):
            t = open(p, encoding="utf-8", newline="").read()
            def strip(m): stats["R5"] += 1; return m.group(1)
            n = re.sub(r"`([^`\n]+)`", strip, t)
        else: continue
        if n != t:
            files.add(p)
            if write: open(p, "w", encoding="utf-8", newline="").write(n)
print(stats, len(files), "fichiers" + (" modifiés" if write else " (dry-run)"))
