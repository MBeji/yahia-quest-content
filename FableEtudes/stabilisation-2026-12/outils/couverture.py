#!/usr/bin/env python3
"""Carte de couverture d'audit : pour chaque matière de content/, quels rapports d'audit
versionnés la citent (hors de son propre dossier), de quand, et combien de commits disent
« audit » en touchant ses fichiers. Usage : python3 -I couverture.py > couverture.tsv"""
import json, glob, os, re, subprocess, collections, sys
ROOT = subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip()
os.chdir(ROOT)
# dossiers de campagne dont le nom ne porte pas l'id de la matière
ALIAS = {
 'FableEtudes/campagnes/maths-6eme': 'math-6eme', 'FableEtudes/campagnes/eveil-6eme': 'eveil-scientifique-6eme',
 'FableEtudes/campagnes/francais-6eme': 'french-6eme', 'FableEtudes/campagnes/anglais-6eme': 'english-6eme',
 'FableEtudes/campagnes/fiqh-risala': 'fiqh',
 'FableEtudes/campagnes/9eme-au-patron/arabe-9eme': 'arabic', 'FableEtudes/campagnes/9eme-au-patron/maths-9eme': 'math',
 'FableEtudes/campagnes/physique-bac-techniques': 'physique-bac-techniques',
 'FableEtudes/campagnes/svt-3eme-sec-sciences-exp': 'svt-3eme-sec-sciences-exp',
 'FableEtudes/campagnes/pc-3eme-sec-sciences-exp': 'physique-3eme-sec-sciences-exp',
 'FableEtudes/36-gisement-examens-devoirs/en-cours/arabe': 'arabic',
 'FableEtudes/36-gisement-examens-devoirs/en-cours/francais': 'french',
 'FableEtudes/36-gisement-examens-devoirs/en-cours/anglais': 'english',
 'FableEtudes/36-gisement-examens-devoirs/en-cours/svt': 'sciences-vie-terre',
 'FableEtudes/36-gisement-examens-devoirs/cle-longue-svt-9eme': 'sciences-vie-terre',
 'FableEtudes/36-gisement-examens-devoirs/en-cours/audits': 'math',
}
subjects = sorted(json.load(open(s))['id'] for s in glob.glob('content/*/subject.json'))
files = [f for f in subprocess.check_output(['git', 'ls-files'], text=True).splitlines()
         if f.endswith('.md') and re.search(r'audit|rapport|revue|verif|relecture', f, re.I)
         and 'prompt' not in f.lower() and 'BRIEF' not in f and '/go-live/' not in f
         and not f.startswith('.claude/') and not f.startswith('.github/')]
def fdate(f):
    return subprocess.check_output(['git', 'log', '-1', '--format=%as', '--', f], text=True).strip()
hits = collections.defaultdict(list)
for f in files:
    txt = open(f, encoding='utf-8', errors='replace').read()
    found = set()
    for d, s in ALIAS.items():
        if f.startswith(d + '/'): found.add(s)
    for s in subjects:
        # l'id comme jeton entier : « content/<id>/ », « `<id>` », « <id> ch. », nom de fichier
        if re.search(r'(?<![\w-])' + re.escape(s) + r'(?![\w-])', txt + ' ' + os.path.basename(f)):
            if s in ('math', 'french', 'english', 'arabic', 'svt', 'fiqh'):
                # ids courts : exiger la forme chemin ou code, pas le mot courant
                if not re.search(r'(content/|`)' + re.escape(s) + r'(/|`)', txt): continue
            found.add(s)
    for s in found: hits[s].append(f)
print('matiere\tnb_rapports\tdernier\tcommits_audit\trapports')
for s in subjects:
    fs = hits.get(s, [])
    last = max((fdate(f) for f in fs), default='')
    n = subprocess.check_output(['git', 'log', '--oneline', '-i', '--grep=audit', '--', f'content/{s}'], text=True).count('\n')
    print(f"{s}\t{len(fs)}\t{last}\t{n}\t{'; '.join(sorted(fs)[:6])}{' …' if len(fs) > 6 else ''}")
