import pymupdf as fitz,sys,os,collections
M={}
def a(cs,v):
    for c in cs: M[c]=v
a('GÉ','ا');a('HÑÖÜ','ب');a('JàâäÄ'[:4],'ت');a('KãåçÇ'[:4],'ث');a('Léèê','ج');a('Mëíì','ح');a('Nîïñ','خ')
a('Oó','د');a('Pò','ذ');a('Qô','ر');a('Rõö','ز');a('Sùú','س');a('Tû','ش');a('Uü','ص');a('V†','ض');a('W£§•','ط');a('X¶ß®','ظ')
a('Y©™´','ع');a('Z¨≠Æ','غ');a('aØ∞±','ف');a('b≤≥¥','ق');a('cμµ∂∑','ك');a('d∏π∫','ل');a('eªº','م');M['Ω']=M['Ω']='م'
a('fæøø¿','ن');a('g¡¬√','ه');a('hƒ','و');a('i≈','ى');a('j«»…','ي');a('Iá','ة');M.update({'‡':'مم','‚':'نج','Ç':'ئ','”':'تم','Õ':'بم','Ï':'تن','Í':'بن','Ô':'نر','„':'نج','œ':'تج','—':'تح','¤':'لى','Ê':'ني','‹':'لي','ı':'لمخ','⁄':'لم','Î':'تر','Á':'يم'})
M['·']='مم'
a('A','ء');a('FÄÅ','ئ')
for k,v in {'Ÿ':'لم','÷':'لج','◊':'لح','ﬂ':'مخ','›':'مج','ﬁ':'مح','Œ':'تج','–':'تح','“':'تم','Ã':'بم','È':'بر','Ë':'يم','Ú':'ين','Ò':'ير','Ì':'ثر','‰':'نم','‘':'في','’':'لا','Ó':'لا','ÿ':'لخ','Û':'لمج','Ù':'لمح'}.items(): M[k]=v
MK={'k':'ً','l':'ٌ','m':'ٍ','n':'َ','o':'ُ','p':'ِ','q':'ّ','r':'ْ','s':'َّ','t':'ُّ','u':'ِّ','v':'ًّ','w':'ٌّ','x':'ٍّ','y':'ٰ'}
SKIP=set('°¢`˘¯')
NOBR=set('ùûü†ÑàãéëîïHJKLMN£¶Y©Z¨aØb≤cμµdeªfæg¡j«∏')
SW={'(':')',')':'(','[':']',']':'[','{':'»','}':'«','z':'»','?':'؟',',':'،',';':'؛','@':'*'}
STAT=[0,0];LOST=[0];LOSTC=collections.Counter();unk=collections.Counter()
def deco(page):
    # collecte glyphes
    L=[]
    for b in page.get_text('rawdict',flags=3)['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                for c in s['chars']:
                    x,y=c['origin']; w=c['bbox'][2]-c['bbox'][0]
                    L.append([y,x,w,c['c'],s['font'],s['size'],s['color']])
    AFTER={}
    for i,g in enumerate(L):
        if 'AX' in g[4] and g[2]<1.5 and (g[3] in MK or g[3] in 'CEBD'):
            j=i+1
            while j<len(L) and ('AX' in L[j][4]) and (L[j][3] in '°¢˘`' or (L[j][2]<1.5 and (L[j][3] in MK or L[j][3] in 'CEBD'))): j+=1
            if j<len(L):
                h=L[j]
                if 'AX' in h[4] and h[3] in M and abs(h[0]-g[0])<14 and h[1]-6<=g[1]<=h[1]+h[2]+3: AFTER.setdefault(id(h),[]).append(g[3]); STAT[0]+=1; g[0]=-999
                else: STAT[1]+=1
    L=[g for g in L if g[0]!=-999]
    ALLM=[g for g in L if 'AX' in g[4] and g[2]<1.5 and (g[3] in MK or g[3] in 'CEBD')]
    ids=set(map(id,ALLM)); L=[g for g in L if id(g) not in ids]
    L.sort(key=lambda g:g[0])
    rows=[]
    for g in L:
        if rows and abs(g[0]-rows[-1][0])<4.0: rows[-1][1].append(g)
        else: rows.append([g[0],[g]])
    out=[];IDM={}
    RM=collections.defaultdict(list)
    for m in ALLM:
        b=None
        for i,(y,gs) in enumerate(rows):
            dy=abs(m[0]-y)
            if dy>10: continue
            for g in gs:
                if 'AX' in g[4] and (g[3] in M or g[3] in '°¢') and g[1]-1<=m[1]<=g[1]+g[2]+1:
                    if b is None or dy<b[0]: b=(dy,i)
        if not b:
            for i,(y,gs) in enumerate(rows):
                dy=abs(m[0]-y)
                if dy>12: continue
                for g in gs:
                    if 'AX' in g[4] and (g[3] in M or g[3] in '°¢'):
                        dx=max(g[1]-m[1],m[1]-g[1]-g[2],0)
                        if dx<5 and (b is None or dy+dx<b[0]): b=(dy+dx,i)
        if b: RM[b[1]].append(m)
        else: LOST[0]+=1; LOSTC[m[3]]+=1
    for ri,(y,gs) in enumerate(rows):
        lat=[]; ar=[];marks=[m+[True] for m in RM[ri]]
        for g in gs:
            isar='AX' in g[4]
            h=g+[isar]; ar.append(h); IDM[id(h)]=AFTER.get(id(g),[])
        ar.sort(key=lambda g:-(g[1]+g[2]/2))
        toks=[[g,list(IDM.get(id(g),[]))] for g in ar]
        host={}
        for i,t in enumerate(toks):
            if t[0][3] in '°¢' and t[0][7]:
                t[0]=t[0]+['seat']
                j=i-1
                if j>=0: host[id(t)]=toks[j]
        for m in marks:
            best=None
            for t in toks:
                g=t[0]
                if g[3].isspace() or (g[7] and g[3] in SKIP and id(t) not in host): continue
                if not g[7]: continue
                d=0 if g[1]-0.6<=m[1]<=g[1]+g[2] else min(abs(m[1]-g[1]),abs(m[1]-g[1]-g[2]))
                d+=abs(m[1]-(g[1]+.3))*0.01
                if best is None or d<best[0]: best=(d,t)
            if best: host.get(id(best[1]),best[1])[1].append(m[3])
        s='';prev=None;pc='';num='';bold=False
        def fl():
            nonlocal s,num
            s+=num[::1]; num=''
        for t_ in toks:
            g,ms=t_[0],t_[1]; c=g[3];x0=g[1];x1=g[1]+g[2]
            wide=prev is not None and prev-x1>18; gap=prev is not None and prev-x1>(2.2 if g[7] else 3.5)
            isnum=c.isdigit() or (not g[7] and not c.isspace())
            if gap and not isnum and not (pc in NOBR and not wide): fl(); s+=(' ‖ ' if wide else '' if s.endswith(' ') else ' ')
            elif gap: num=' '+num if False else num
            if isnum:
                if gap: fl(); s+=' ‖ ' if wide else '' if s.endswith(' ') else ' '
                num=c+num; prev=x0; continue
            fl(); prev=x0; pc=c if c not in SKIP and not c.isspace() else pc
            if c.isspace():
                if pc in NOBR: continue
                pc=''; s+='' if s.endswith(' ') else ' '; continue
            if c in SKIP:
                if c=='¢': pc=''
                continue
            if c in M:
                r=M[c]
                h=''.join(ms)
                if r=='ا':
                    if 'C' in h: r='أ'
                    elif 'E' in h: r='إ'
                    elif 'B' in h: r='آ'
                elif r=='لا':
                    if 'C' in h: r='لأ'
                    elif 'E' in h: r='لإ'
                    elif 'B' in h: r='لآ'
                elif 'D' in h and r=='و': r='ؤ'
                elif 'C' in h or 'D' in h: r+='ٔ'
                v=[MK[k] for k in ms if k in MK]; v=''.join(sorted(v,key=lambda z:0 if 'ّ' in z else 1))
                s+=r+v
            elif c in SW: s+=SW[c]
            elif c in "'\"": s+='"'
            elif c in '.:!-/،*+=<>%…·_~|' : s+=c
            else: unk[c+' '+hex(ord(c))]+=1; s+='⟦'+c+'⟧'
        fl()
        import re
        s=re.sub('[«»]',lambda k:'«' if (k.start()==0 or s[k.start()-1] in ' (:') and k.end()<len(s) and s[k.end()]!=' ' else '»',s)
        s=s.replace('""','"').strip()
        if s: out.append(s)
    return '\n'.join(out)
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=fitz.open(os.path.expanduser(f'~/.cache/yqa-manuels/{f}.pdf')); os.makedirs('txt',exist_ok=True)
        for i,p in enumerate(d,1): open(f'txt/{f}-{i:03d}.txt','w').write(deco(p))
    print(unk.most_common(),STAT,LOST,LOSTC)
