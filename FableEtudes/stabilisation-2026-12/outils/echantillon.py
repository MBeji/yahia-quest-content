#!/usr/bin/env python3
"""Tirage reproductible de l'échantillon du sondage de justesse (axe C2, stabilisation 2026-12).
Graine versionnée ; par matière : chapitres triés par nom de dossier, random.Random(f"{GRAINE}:{id}").sample.
Usage (racine du dépôt) : python3 -I FableEtudes/stabilisation-2026-12/outils/echantillon.py"""
import json, glob, os, random, sys
GRAINE = "stabilisation-2026-12-C2"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
os.chdir(ROOT)
# Couverture d'audit constatée (voir corpus-justesse.md § 2) :
# A = rapport d'audit indépendant détaillé versionné · B = verdict de synthèse du 2026-06-30 seulement
# C = audit déclaré (PILOTAGE, commits) sans rapport versionné · D = aucune trace
A = "math arabic french english sciences-vie-terre math-6eme eveil-scientifique-6eme english-6eme french-6eme physique-bac-techniques svt-3eme-sec-sciences-exp education-islamique-5eme arabic-6eme english-bac math-1ere math-2eme".split()
C = "chimie-3eme-sec-sciences-exp physique-3eme-sec-sciences-exp math-2eme-sec-sciences-info math-bac-math math-bac-sciences-exp math-bac-techniques math-bac-info math-bac-eco-gestion physique-bac-math physique-bac-sciences-exp physique-bac-info chimie-bac-sciences-exp gestion-bac-eco-gestion technologie-bac-techniques philosophie-bac-lettres arabic-8eme fiqh".split()
D = "arabic-7eme arabic-2eme-sec-lettres chimie-1ere-sec english-1ere-sec english-2eme-sec english-3eme-sec english-7eme english-8eme french-1ere-sec french-2eme-sec french-3eme french-4eme french-5eme french-7eme french-8eme french-bac math-1ere-sec math-7eme math-8eme physique-1ere-sec sciences-physiques-7eme sciences-physiques-8eme sciences-vie-terre-7eme sciences-vie-terre-8eme svt-1ere-sec philosophie-bac informatique-bac-info".split()
# tentatives en production (relevé de l'orchestratrice, 2026-12-02), ordre décroissant
JOUEES = "math math-8eme french arabic sciences-vie-terre math-1ere math-7eme math-4eme english math-3eme math-6eme math-bac-math french-4eme english-8eme french-5eme arabic-1ere math-5eme".split()
CONCOURS = {'9eme-base', '6eme-base'}
rows = []
for sj in sorted(glob.glob('content/*/subject.json')):
    d = json.load(open(sj)); sid = d['id']; sd = os.path.dirname(sj)
    chs = sorted(c for c in os.listdir(sd) if os.path.isdir(os.path.join(sd, c)))
    cat = 'A' if sid in A else 'C' if sid in C else 'D' if sid in D else 'B'
    k = {'A': 2, 'B': 2, 'C': 3, 'D': 3}[cat]
    if sid in JOUEES: k = max(3, k + (cat != "A"))
    k = min(k, len(chs))
    pick = sorted(random.Random(f"{GRAINE}:{sid}").sample(chs, k))
    grade = d.get('gradeSlug') or ''
    if sid in JOUEES: rang = 1
    elif cat in 'CD' and not grade.startswith('bac') : rang = 2
    elif cat == 'D': rang = 2
    elif cat == 'C' or grade in CONCOURS or grade.startswith('bac') or 'bac' in sid: rang = 3
    else: rang = 4
    for c in pick:
        nq = 0
        for f in [f"{sd}/{c}/quiz.json"] + sorted(glob.glob(f"{sd}/{c}/exercices/*.json")):
            if os.path.exists(f): nq += len(json.load(open(f)).get('questions', []))
        rows.append((rang, JOUEES.index(sid) if sid in JOUEES else 99, sid, cat, d['contentLanguage'], d['themeId'], grade, len(chs), c, nq))
rows.sort()
out = os.path.join(HERE, '..', 'echantillon.tsv')
with open(out, 'w') as f:
    f.write('rang\tmatiere\tcouverture\tlangue\ttheme\tclasse\tnb_chapitres\tchapitre\tquestions\n')
    for r in rows: f.write('\t'.join(str(x) for x in (r[0],) + r[2:]) + '\n')
import collections
tot = collections.Counter(); n = collections.Counter()
for r in rows: tot[r[0]] += r[9]; n[r[0]] += 1
print({k: (n[k], tot[k]) for k in sorted(tot)}, sum(n.values()), sum(tot.values()))
