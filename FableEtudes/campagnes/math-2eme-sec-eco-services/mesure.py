# python3 -I mesure.py <dossier de chapitre> : formes, clés, étiquettes, lignes de notation trop longues
import json,sys,pathlib,re,collections
d=pathlib.Path(sys.argv[1]); tags={l.split('\t')[0] for l in open('/home/claude/scratch/tags-math.tsv')}
L=collections.Counter();T=collections.Counter();lg=0;n=0;ct=0;port=set();al=[]
for f in [d/'quiz.json']+sorted((d/'exercices').glob('*.json')):
    for i,q in enumerate(json.loads(f.read_text())['questions'],1):
        n+=1;t=q.get('type','mcq');T[t]+=1;w=f"{f.name}#{i}"
        for s in (q['prompt'],q.get('explanation','')):
            s2=re.sub(r'<svg[\s\S]*?</svg>','',s)
            for l in s2.split('\n'):
                if len(l)>32 and not l.startswith('|') and len(re.findall(r'[A-Za-zÀ-ÿ]{3,}',l))==0: al.append(f"{w} ligne de notation de {len(l)} caractères : {l}")
        for o in q.get('options',[]):
            g=o.get('misconceptionTag')
            if g:
                if t=='mcq': port.add(g)
                if g not in tags: al.append(f"{w} étiquette inconnue {g}")
        if 'correctOption' in q:
            k=q['correctOption'];L[k]+=1;ct+=1;o={x['id']:len(x['text']) for x in q['options']}
            if o[k]>max(v for a,v in o.items() if a!=k): lg+=1;al.append(f"{w} clé la plus longue")
            if len({x['text'].strip() for x in q['options']})<len(q['options']): al.append(f"{w} options identiques")
            if re.search(r"(option|réponse|proposition) [a-d]\b",q.get('explanation',''),re.I): al.append(f"{w} option citée par sa lettre")
c=json.loads((d/'chapter.json').read_text())
for p in c.get('coursePitfalls',[]):
    if p not in port: al.append(f"coursePitfalls non porté par un distracteur : {p}")
print(n,'questions',dict(T),'clés',dict(L),f'clé la plus longue {lg}/{ct}');print('\n'.join(al) or 'aucune alerte')
