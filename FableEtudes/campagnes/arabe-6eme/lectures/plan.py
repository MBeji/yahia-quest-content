import json,re,os,glob
B='examens-nationaux/6eme-base/arabic/'
ses=[2026,2025,2024,2023,2022,2021,2020,2019,2018,2017,2016,2015,2014,2013,2012,2011,2010,2009,2008]
docs=[];cid={}
nb={}
for i,y in enumerate(ses,1):
    c='C%02d'%i;cid[y]=c
    d={"id":c,"nature":"examen","examen":"concours d'entrée aux collèges pilotes (6ᵉ année de base)","filiere":"unique","session":y,"page":"http://6web.edunet.tn/","fichier":f"http://6web.edunet.tn/{y}/arabe.pdf"}
    p=B+f'{y}-unique.md'
    if os.path.exists(p):
        t=open(p).read(); n=len(re.findall(r'^\| القسم',t,re.M)); nb[y]=n
        d.update(reheberge_par=re.search(r'lu_depuis: (\S+)',t)[1],sha256=re.search(r'sha256: (\w+)',t)[1],lecture="vision",statut="lu",lignes=n,transcription="versionnee")
        if y==2023: d['remarque']="corrigé officiel du Ministère transcrit dans le même fichier"
    else:
        d.update(statut="introuvable",transcription=None)
        d['remarque']={2025:"session tenue mais sujet non récupéré le 2026-12-24 : archive du Ministère injoignable depuis la session, ré-hébergeurs en refus d'accès ; le fichier « 2025 » d'un ré-hébergeur est en réalité le sujet 2024",}.get(y,"absent de l'archive du Ministère (404 constaté pour les autres matières de la même session)")
    docs.append(d)
M=[]
def m(ch,slug,et,src,lot,note):
    S=[f"{cid[y]}#{q}" for y,q in src]
    ys=sorted({y for y,_ in src}); M.append(dict(ch=ch,slug=slug,et=et,S=S,ys=ys,lot=lot,note=note,src=src))
L=lambda y,ids:[(y,'1-'+i) for i in ids]
G=lambda *a:[(y,'2-'+q) for y,q in a]
C={1:'01-al-ism-al-mu3arraf-bil-idafa',3:'03-damair-an-nasb-al-muttasila',5:'05-al-muda3af-al-majzum-wal-amr',6:'06-tasrif-al-fi3l-an-naqis',8:'08-taqdim-al-khabar',9:'09-al-maf3ul-al-mutlaq-wal-masdar',10:'10-ism-al-fa3il-wal-maf3ul',11:'11-3alamat-al-i3rab-bil-huruf',12:'12-al-murakkab-at-tamyizi-wal-mawsuli',14:'14-bunyat-an-nass-as-sardi',15:'15-as-sard-al-khatti',16:'16-al-wasf',17:'17-al-hiwar',18:'18-at-tafsir'}
m(1,'idafi-naati','d2',G((2009,'1أ'),(2009,'1ب'),(2012,'1أ')),'E1','nommer, transformer et vocaliser المركّب الإضافيّ et المركّب النّعتيّ')
m(3,'wazifat-ad-damir','d3',G((2022,'2'),(2024,'1')),'E1','pronom suffixe : type et fonction')
m(5,'al-amr-min-al-mudaaf','d2',G((2010,'2ب'),(2013,'3'),(2017,'2ب'),(2018,'4')),'E1','impératif du مضاعف à trois personnes')
m(5,'al-mudaaf-fi-al-azmina','d3',G((2015,'5'),(2016,'2أ'),(2021,'2'),(2022,'4'),(2023,'3')),'E1','مضاعف : passé, منصوب, مجزوم, négation aux trois temps ; des 2022-4 et 2023-3 ne prendre que le مضاعف')
m(6,'al-amr-min-an-naqis','d2',G((2015,'6'),(2016,'2ب'),(2019,'2'),(2020,'2أ'),(2021,'3'),(2022,'3'),(2023,'4'),(2024,'4')),'E2','impératif du ناقص')
m(6,'an-naqis-fi-al-azmina','d3',G((2008,'2أ'),(2008,'2ب'),(2009,'2ب'),(2010,'2أ'),(2012,'2أ'),(2012,'2ب'),(2017,'2أ'),(2018,'3'),(2019,'3'),(2020,'2ب'),(2022,'4'),(2023,'3'),(2024,'3'),(2026,'2')),'E2','ناقص : passé, منصوب, مجزوم, défense, accord')
m(8,'taqdim-al-khabar-wan-nasikh','d3',G((2013,'1'),(2013,'2'),(2017,'1ب'),(2019,'1ب'),(2020,'1ج'),(2023,'1')),'E2','ordre inversé, ajout et remplacement du ناسخ')
m(9,'al-mafuul-al-mutlaq','d3',G((2010,'1ب'),(2015,'1'),(2016,'1أ'),(2017,'1أ'),(2018,'2'),(2020,'3'),(2026,'1ب')),'E2','reconnaître et employer المفعول المطلق, trouver le مصدر')
m(10,'jadwal-al-mushtaqqat','d3',G((2008,'3ب'),(2010,'3'),(2012,'3أ'),(2012,'3ب'),(2013,'4'),(2017,'3')),'E3','tableau فعل / فاعل / مفعول / مصدر, sessions 2008-2017')
m(10,'al-mushtaqqat-fi-as-siyaq','d4',G((2018,'5'),(2019,'4'),(2021,'4'),(2022,'5'),(2023,'5'),(2024,'5'),(2026,'3')),'E3','dérivés avec cas et définition imposés, sessions 2018-2026')
m(11,'al-muthanna-wal-asma-al-khamsa','d3',G((2008,'1أ'),(2009,'1د'),(2015,'4أ'),(2015,'4ب'),(2024,'2أ')),'E3','duel et noms à lettre : marque, annexion, ناسخ')
m(11,'jam-al-mudhakkar-wal-muannath','d3',G((2015,'3'),(2016,'1ب'),(2023,'2'),(2024,'2ب'),(2026,'1أ')),'E3','pluriels sains : marque, نون supprimée, كسرة au نصب')
m(12,'anwa-al-murakkabat','d2',G((2010,'1أ'),(2015,'2')),'E3','nommer le type d\'un groupe nominal')
m(12,'wazaif-al-kalimat','d3',G((2008,'1ب'),(2009,'1ج'),(2018,'1'),(2019,'1أ'),(2021,'1'),(2022,'1')),'E3','nommer la fonction, dont le تمييز et le groupe موصوليّ')
R={2008:14,2012:14,2015:14,2017:14,2021:14,2009:15,2016:15,2022:15,2023:15,2013:16,2018:16,2020:16,2010:17,2019:18,2024:18,2026:18}
lot={14:'E4',15:'E5',16:'E5',17:'E6',18:'E6'}
qs={}
for y in R:
    t=open(B+f'{y}-unique.md').read()
    qs[y]=re.findall(r'^\| القسم 1 — (\S+)',t,re.M)
for y,ch in sorted(R.items()): m(ch,'qiraa','d3',[(y,'1-'+q) for q in qs[y]],lot[ch],f'lecture du texte de {y} : support résumé et courtes citations seulement')
m(16,'intaj-al-wasf','d4',[(y,'3') for y in (2012,2013,2018,2020,2021)],'E5','production : consigne, plan, choix de descriptions et de sentiments')
m(17,'intaj-hiwar-1','d4',[(y,'3') for y in (2008,2009,2010,2015,2016,2017)],'E6','production avec dialogue, sessions 2008-2017')
m(17,'intaj-hiwar-2','d4',[(y,'3') for y in (2019,2022,2023,2024,2026)],'E6','production avec dialogue, sessions 2019-2026')
nn={};out=[];used=set()
for x in M:
    ch=C[x['ch']]
    n=nn.get(ch) or 1+max([int(os.path.basename(f)[:2]) for f in glob.glob(f'../arabic-6eme/{ch}/exercices/*.json') if 'exam' not in f])
    nn[ch]=n+1
    ys=x['ys']; k=f"exam-{ys[0]}" if len(ys)==1 else f"exams-{ys[0]}-{ys[-1]}"
    used|=set(x['src'])
    out.append({"id":x['S'][0]+'@'+ch[:2],"origine":"examen","sources":x['S'],"chapitre":ch,"fichier":f"{n:02d}-{k}-{x['slug']}.json","etage":x['et'],"lot":x['lot'],"nn":n,"statut":"planifiee","note":x['note']})
allq=set()
for y in nb:
    for a,b in re.findall(r'^\| القسم (\d)(?: — ([^|]+?))? \|',open(B+f'{y}-unique.md').read(),re.M):
        allq.add((y,(a+('-'+b.replace(' ','') if b else '')) ))
un=sorted(allq-used); bad=sorted(used-allq)
print('non placées',un);print('inconnues',bad);print(len(out),len(docs),sum(nb.values()))
g=dict(couple="6eme-base/arabic",etude=36,fixeLe="2026-12-24",regle="examens seulement : toutes les sessions retrouvées de l'épreuve d'arabe du concours d'entrée aux collèges pilotes (2008 à 2026) ; aucune vague de devoirs (sur demande seulement)",statuts="planifiee → en-ecriture → en-audit → mergee → publiee (étude 36, D-3)",documents=docs,missions=out)
os.makedirs('sources-externes/web-6eme-base-arabic',exist_ok=True)
json.dump(g,open('sources-externes/web-6eme-base-arabic/gisement.json','w'),ensure_ascii=False,indent=1);open('sources-externes/web-6eme-base-arabic/gisement.json','a').write('\n')
