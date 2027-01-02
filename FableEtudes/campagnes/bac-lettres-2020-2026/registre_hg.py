"""Écrit le registre gisement.json d'histoire-géographie (Lettres, Économie-gestion) : sujets transcrits et missions écrites. Relançable."""
import glob, json, os, re
D = os.path.dirname(__file__); src = json.load(open(f'{D}/sources.json'))
R = 'content/programmes-officiels/sources-externes/web-bac-histoire-geographie'
SEC = {'hgl': ('bac-lettres', 'lettres', 'section lettres'), 'hge': ('bac-eco-gestion', 'eco', 'section économie et gestion')}
docs = []; ms = []
for k, s in sorted(src.items()):
    if k[:3] not in SEC: continue
    c, an, se = k.split('-'); dos, court, lib = SEC[c]
    if not os.path.exists(f'content/programmes-officiels/examens-nationaux/{dos}/histoire-geographie/{an}-{se}.md'): print('sans transcription', k); continue
    docs.append(dict(id=f'{court}-{an}-{se}', nature='examen', examen=f'examen du baccalauréat — {lib}', session=int(an), type_session=se, fichier=s['fichier'], reheberge_par=s['reheberge_par'], sha256=s['sha256'], pages=s['pages'], lecture='vision', programme='en vigueur', entete_ministere=True, statut='lu', transcription='versionnee'))
ids = {d['id'] for d in docs}
for f in sorted(glob.glob('content/histoire-geo-bac/*/exercices/*-examen-*.json')):
    r = re.search(r'-examen-(\d{4})-(principale|controle)-(lettres|eco)-([hg][12])-', f); i = f'{r[3]}-{r[1]}-{r[2]}'; assert i in ids, f
    ms.append(dict(id=f'{i}#{r[4]}', origine='examen', sources=[f'{i}#{r[4]}'], chapitre=f.split('/')[2], fichier=f.split('/')[-1], etage='d3', etapes=len(json.load(open(f))['questions']), statut='publiee'))
assert len({m['id'] for m in ms}) == len(ms)
d = dict(couple='bac-lettres/histoire-geo', etude=36, fixeLe='2027-01-02', regle=f"examens : {len(docs)} sujets 2009-2026 des sections lettres et économie-gestion pris sur des sites publics ; une mission par موضوع (#h1, #h2 histoire, #g1, #g2 géographie), au chapitre mobilisé ; corrigés non exploités (tiers, R-2)", statuts='planifiee → en-ecriture → en-audit → mergee → publiee (étude 36, D-3)', documents=docs, missions=ms)
json.dump(d, open(f'{R}/gisement.json', 'w'), ensure_ascii=False, indent=2); open(f'{R}/gisement.json', 'a').write('\n')
f = f'{R}/fiche.md'; t = open(f).read(); t = re.sub(r'^(@@|\d+) sujets, session', f'{len(docs)} sujets, session', t, flags=re.M); open(f, 'w').write(t)
print(len(docs), 'sujets', len(ms), 'missions', 'attendues', 4 * len(docs))
