#!/usr/bin/env python3
# Applicateur de repli (C3c) : remplacement borné au bloc de la question, étiquettes misconceptionTag (retrait, ajout,
# remplacement), listes acceptedAnswers, champs « <fichier>#<n> <champ> », cours/résumé, misconceptions.json. Marque `suite`.
# Usage (racine) : python3 -I appliquer-bloc.py <constats.json absolu> content/<matière>/<chapitre> [--sauf i,j] [--seul i,j] [--dry]
import json,re,sys,os
P,base=sys.argv[1],sys.argv[2]; args=sys.argv[3:]
sauf=set(); seul=None; dry='--dry' in args
if '--sauf' in args: sauf=set(map(int,args[args.index('--sauf')+1].split(',')))
if '--seul' in args: seul=set(map(int,args[args.index('--seul')+1].split(',')))
ROOT='/home/user/yahia-quest-content'
d=json.load(open(P)); esc=lambda t: json.dumps(t,ensure_ascii=False)[1:-1]
cache={}
def get(f):
    if f not in cache: cache[f]=open(f).read()
    return cache[f]
def block(t,n):
    pos=[m.start() for m in re.finditer(r'"prompt": ',t)]
    s=pos[n-1]; e=pos[n] if n<len(pos) else len(t)
    # étendre le début jusqu'au '{' de la question (pour "type" avant prompt)
    return s,e
def parse_target(champ,lieu):
    f=lieu.split('#')[0].split(' ')[0]; n=int(re.match(r'\d+',lieu.split('#')[1]).group()) if '#' in lieu.split(' ')[0] else None
    m=re.match(r'^((?:quiz\.json|exercices/[^#\s]+\.json))#(\d+)\s*(.*)$',champ.strip())
    if m: f,n,champ=m.group(1),int(m.group(2)),m.group(3).strip() or 'explanation'
    m=re.match(r'^(\w+)\s*\(((?:quiz\.json|exercices/[^#\s]+\.json))#(\d+)\)$',champ.strip())
    if m: champ,f,n=m.group(1),m.group(2),int(m.group(3))
    return f,n,champ
def apply(co,lieu):
    champ=co.get('champ','')
    if 'misconceptions.json' in champ:
        f=f'{ROOT}/content/misconceptions.json'; t=get(f); a=esc(co['avant'])
        if t.count(a)!=1: return f'misc introuvable {t.count(a)}'
        cache[f]=t.replace(a,esc(co['apres'])); return None
    if champ.startswith('cours.md') or champ.startswith('resume.md'):
        f=f'{base}/{champ.split()[0]}'; t=get(f); a=co['avant']
        if t.count(a)!=1: return f'md {champ} trouvé {t.count(a)}'
        cache[f]=t.replace(a,co['apres']); return None
    fr,n,ch=parse_target(champ,lieu); f=f'{base}/{fr}'; t=get(f)
    if n is None: return 'pas de question'
    s,e=block(t,n); b=t[s:e]
    if 'misconceptionTag' in ch:
        oid=re.search(r'options\.(\w+)\.',ch).group(1)
        m=re.search(r'"id": "%s"'%oid,b)
        if not m: return 'option introuvable'
        os_=m.start(); nx=re.search(r'"id": "',b[os_+5:]); oe=os_+5+nx.start() if nx else len(b)
        # limiter oe au premier "correctOption"/"explanation" après
        stop=[x for x in [b.find('"correctOption"',os_),b.find('"explanation"',os_)] if x>0]
        if stop: oe=min(oe,min(stop))
        seg=b[os_:oe]
        if co['apres'] is None or str(co['apres']).startswith(('(supprimer','(retirer')) or str(co['apres']).lower() in ('null','none',''):
            seg2,k=re.subn(r',\s*"misconceptionTag": "%s"'%re.escape(co['avant']),'',seg)
            if k!=1: return f'tag à supprimer trouvé {k}'
        elif co['avant'].startswith('(absent') or not co['avant']:
            mm=re.search(r'("text": "(?:[^"\\]|\\.)*")',seg)
            ind=re.search(r'\n(\s*)"text"',seg)
            sep=(',\n'+ind.group(1)) if ind else ', '
            seg2=seg[:mm.end()]+sep+'"misconceptionTag": "%s"'%co['apres']+seg[mm.end():]
        else:
            a='"misconceptionTag": "%s"'%co['avant']
            if seg.count(a)!=1: return 'tag avant introuvable'
            seg2=seg.replace(a,'"misconceptionTag": "%s"'%co['apres'])
        b=b[:os_]+seg2+b[oe:]
    elif ch.startswith('acceptedAnswers'):
        m=re.search(r'"acceptedAnswers": \[(.*?)\]',b,re.S)
        if not m: return 'aa introuvable'
        cur=json.loads('['+m.group(1)+']')
        av=co['avant'] if isinstance(co['avant'],list) else None
        if av is None:
            try: av=json.loads(co['avant'])
            except Exception: av=None
        if av is not None and av!=cur: return f'aa diff: {cur}'
        new=co['apres'] if isinstance(co['apres'],list) else json.loads(co['apres'])
        if '\n' in m.group(1):
            ind=re.search(r'\n(\s*)"',m.group(1)).group(1); outd=ind[:-2]
            txt='[\n'+',\n'.join(ind+json.dumps(x,ensure_ascii=False) for x in new)+'\n'+outd+']'
        else: txt='['+', '.join(json.dumps(x,ensure_ascii=False) for x in new)+']'
        b=b[:m.start()]+'"acceptedAnswers": '+txt+b[m.end():]
    elif ch=='correctOption':
        a='"correctOption": "%s"'%co['avant'].strip('"')
        if b.count(a)!=1: return 'co introuvable'
        b=b.replace(a,'"correctOption": "%s"'%co['apres'].strip('"'))
    else:
        a=esc(co['avant'])
        if b.count(a)!=1: return f'{ch} trouvé {b.count(a)} dans le bloc'
        b=b.replace(a,esc(co['apres']))
    cache[f]=t[:s]+b+t[e:]; return None
for i,k in enumerate(d['constats']):
    g=k.get('arbitrage_gravite') or k['gravite']
    if g not in('P0','P1') or k.get('suite') or i in sauf or (seul is not None and i not in seul): continue
    cors=k['correction'] if isinstance(k.get('correction'),list) else [k.get('correction') or {}]
    snap=dict(cache); err=None
    for co in cors:
        try: err=apply(co,k['lieu'])
        except Exception as ex: err=repr(ex)
        if err: break
    if err: cache.clear(); cache.update(snap); print('À LA MAIN',i,k['lieu'],'—',err)
    else: k['suite']=k.get('suite_prevue','corrigé'); print('corrigé',i,k['lieu'])
if not dry:
    for f,t in cache.items():
        json.loads(t) if f.endswith('.json') else None
        open(f,'w').write(t)
    json.dump(d,open(P,'w'),ensure_ascii=False,indent=2)
