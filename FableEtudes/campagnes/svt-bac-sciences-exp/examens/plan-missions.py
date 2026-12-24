import glob,collections,json,re,math,os
S='/tmp/claude-0/s/090884636293/scratchpad/svt/'
R='/home/user/yahia-quest-content/content/programmes-officiels/'
slugs={os.path.basename(p)[:2]:os.path.basename(p) for p in []}
SL="01-fonction-reproductrice-homme 02-fonction-reproductrice-femme 03-procreation 04-brassage-information-genetique 05-genetique-humaine 06-evolution-biologique 07-tissu-nerveux 08-reflexe-myotatique 09-muscle-squelettique 10-regulation-pression-arterielle 11-hygiene-systeme-nerveux 12-soi-non-soi 13-acteurs-immunite-specifique 14-reponse-immunitaire-specifique 15-dysfonctionnement-systeme-immunitaire".split()
q=collections.defaultdict(list);x=collections.defaultdict(list)
def key(i): 
  s,n=i.split('#');y,t=s.split('-');return (y,t!='principale',[int(k) for k in n.split('.')])
for f in glob.glob(S+'lignes-*.tsv'):
  for l in open(f):
    p=l.rstrip('\n').split('\t'); c=max(p[2].split(','))
    if '.' in p[0].split('#')[1]: q['08' if c=='07' else c].append(p)
    else: x[c].append(p)
md=['# Plan des missions d’examen — SVT Bac Sciences exp.\n'];mis=[]
for s in SL:
  c=s[:2]; n=5
  md.append(f'\n## ch.{c} `{s}`\n')
  for p in sorted(x[c],key=lambda p:key(p[0])):
    md.append(f'- {n:02d} · examen `{p[0]}` ({p[1]} pts, ch. {p[2]}) — {p[3]}')
    mis.append(dict(id=p[0],origine='examen',sources=[p[0]],chapitre=s,ordre=n,statut='planifiee')); n+=1
  L=sorted(q[c],key=lambda p:key(p[0])); k=max(1,math.ceil(len(L)/8)) if L else 0
  # lots alternés chronologiquement équilibrés
  a=0
  for j in range(k):
    b=len(L)*(j+1)//k; lot=L[a:b]; a=b
    md.append(f'- {n:02d} · QCM officiels, lot {j+1}/{k} ({len(lot)} items) :')
    md+= [f'    - `{p[0]}` (ch. {p[2]}) — {p[3]}' for p in lot]
    mis.append(dict(id=f'qcm-ch{c}-{j+1}',origine='examen',sources=[p[0] for p in lot],chapitre=s,ordre=n,statut='planifiee')); n+=1
open(S+'PLAN-MISSIONS.md','w').write('\n'.join(md)+'\n')
json.dump(mis,open(S+'missions.json','w'),ensure_ascii=False,indent=1)
print(len(mis),sum(len(m['sources']) for m in mis)); print(collections.Counter(m['chapitre'][:2] for m in mis))
print([(m['id'],len(m['sources'])) for m in mis if m['id'][0]=='q'])
