"""Ajoute au registre gisement.json du couple les sujets transcrits et les missions écrites. Relançable. Usage : registre.py ph|ar|en"""
import glob, json, re, sys, os
D = os.path.dirname(__file__); src = json.load(open(f'{D}/sources.json'))
m = sys.argv[1]
dos, reg, tr = {'ph': ('philosophie-bac-lettres', 'web-bac-lettres-philosophie', 'philosophie'), 'ar': ('arabic-bac-lettres', 'web-bac-lettres-arabe', 'arabe')}[m]
p = f'content/programmes-officiels/sources-externes/{reg}/gisement.json'; d = json.load(open(p))
ids = {x['id'] for x in d['documents']}; mis = {x['id'] for x in d['missions']}; docs = []; ms = []
for k, s in sorted(src.items()):
    if not k.startswith(m + '-'): continue
    _, an, se = k.split('-'); i = f'{an}-{se}'
    assert os.path.exists(f'content/programmes-officiels/examens-nationaux/bac-lettres/{tr}/{i}.md'), i
    if i not in ids: docs.append(dict(id=i, nature='examen', examen='examen du baccalauréat — section lettres', session=int(an), type_session=se, fichier=s['fichier'], reheberge_par=s['reheberge_par'], sha256=s['sha256'], pages=s['pages'], lecture='vision', programme='en vigueur', entete_ministere=True, statut='lu', transcription='versionnee'))
for f in sorted(glob.glob(f'content/{dos}/*/exercices/*-examen-*.json')):
    r = re.search(r'-examen-(\d{4})-(principale|controle)-m(\d)-', f)
    if r and f'{r[1]}-{r[2]}#{r[3]}' not in mis:
        i = f'{r[1]}-{r[2]}#{r[3]}'; ms.append(dict(id=i, origine='examen', sources=[i], chapitre=f.split('/')[2], fichier=f.split('/')[-1], etage='d3', etapes=len(json.load(open(f))['questions']), statut='publiee'))
d['documents'] += docs; d['missions'] += ms
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2); open(p, 'a').write('\n'); print(len(docs), 'sujets', len(ms), 'missions', len(d['missions']))
