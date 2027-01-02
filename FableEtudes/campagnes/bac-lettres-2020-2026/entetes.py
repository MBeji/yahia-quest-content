"""Crée l'en-tête de chaque transcription à partir de sources.json ; ne touche jamais un fichier existant."""
import json,os,sys
R='content/programmes-officiels/examens-nationaux'
M={'ph':('bac-lettres','philosophie','philosophie','section lettres'),'ar':('bac-lettres','arabe','arabe','section lettres'),
'en':('bac-lettres','english','anglais','section lettres'),'hgl':('bac-lettres','histoire-geographie','histoire-geographie','section lettres'),
'hge':('bac-eco-gestion','histoire-geographie','histoire-geographie','section économie et gestion')}
src=json.load(open(os.path.dirname(__file__)+'/sources.json'))
for k,s in sorted(src.items()):
    m,y,t=k.split('-'); c,d,mat,sec=M[m]
    if len(sys.argv)>1 and not any(k.startswith(a) for a in sys.argv[1:]): continue
    p=f'{R}/{c}/{d}/{y}-{t}.md'; os.makedirs(os.path.dirname(p),exist_ok=True)
    if os.path.exists(p): print('existe',p); continue
    open(p,'w').write(f'''---
source: officiel
examen: "examen du baccalauréat — {sec}"
matiere: {mat}
session: {y}
type_session: {t}
page: "{s['page']}"
reheberge_par: {s['reheberge_par']} (portail du Ministère injoignable depuis le cloud)
fichier: "{s['fichier']}"
consulte_le: 2026-12-31
sha256: {s['sha256']}
lecture: vision
entete_ministere: true
corrige: aucun
---

''')
