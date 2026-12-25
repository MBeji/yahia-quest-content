"""Réapplique, sur les fichiers communs de main, les seules lignes du couple. Lancer depuis l'arbre de livraison."""
import json,re,sys,glob
src=sys.argv[1]; p='content/misconceptions.json'
new=json.load(open(f'{src}/{p}',encoding='utf-8')); cur=json.load(open(p,encoding='utf-8'))
used=set()
for f in glob.glob('content/svt-2eme-sec-sciences/*/**/*.json',recursive=True): used|=set(re.findall(r'"(bio\.[a-z0-9.\-]+)"',open(f,encoding='utf-8').read()))
add=[t for t in new if t in used and t not in cur]
# insérées après la dernière étiquette bio.* : en fin de fichier, chaque tranche entrerait en conflit
items=list(cur.items()); pos=max((i for i,(k,_) in enumerate(items) if k.startswith('bio.')),default=len(items)-1)+1
cur=dict(items[:pos]+[(t,new[t]) for t in add]+items[pos:])
open(p,'w',encoding='utf-8').write(json.dumps(cur,ensure_ascii=False,indent=2)+'\n')
print('étiquettes ajoutées',len(add),'| absentes du registre :',sorted(used-set(cur)))
q='FableEtudes/PILOTAGE.md'; t=open(q,encoding='utf-8').read(); n=len(glob.glob('content/svt-2eme-sec-sciences/[0-9]*'))
reste='—' if n==15 else 'écrire les chapitres restants (en cours)'
t,k=re.subn(r'(\| svt \(`svt-2eme-sec-sciences`\) \|[^|]*\|)[^|]*(\|[^|]*\|)[^|\n]*\|',rf'\1 {n}/15 \2 {reste} |',t); assert k==1
open(q,'w',encoding='utf-8').write(t)
