import json,re,os,sys
R='/home/user/yahia-quest-content/'; P=R+'content/programmes-officiels/'; L=R+'FableEtudes/campagnes/math-3eme-sec-sciences-exp/lots/'
CH=[(1,'generalites-fonctions','Généralités sur les fonctions',1,5,20,"variations, parité, restriction, extremums et bornes, fonctions affines par intervalles et partie entière, √f, opérations"),
(2,'continuite','Continuité',1,21,39,"continuité en un réel (définition), à droite et à gauche, sur un intervalle ; image d'un intervalle ; existence d'une solution de f(x) = k"),
(3,'limites-continuite','Limites et continuité',1,40,55,"limite finie en un réel, prolongement par continuité, opérations, limites à droite et à gauche"),
(4,'limites-comportements-asymptotiques','Limites et comportements asymptotiques',1,56,79,"limites finies et infinies (à l'infini, en un réel), opérations, asymptotes horizontale, verticale et oblique"),
(5,'nombre-derive','Nombre dérivé',1,80,99,"nombre dérivé en a, tangente, approximation affine, opérations, demi-tangentes"),
(6,'fonction-derivee','Fonction dérivée',1,100,117,"fonction dérivée, opérations, sens de variation, extremums locaux, optimisation"),
(7,'etude-de-fonctions',"Exemples d'étude de fonctions",1,118,135,"symétries d'une courbe, plan d'étude, fonctions polynômes, rationnelles et racines, asymptotes et branches paraboliques"),
(8,'fonctions-trigonometriques','Fonctions trigonométriques',1,136,155,"périodicité, sinus, cosinus et tangente (limites, dérivées), sin(ωx + φ) et cos(ωx + φ)"),
(9,'suites-reelles','Suites réelles',1,156,173,"raisonnement par récurrence, variations, suites majorées, minorées, bornées, suites géométriques et récurrentes"),
(10,'limites-de-suites','Limites de suites réelles',1,174,192,"convergence, limite infinie, opérations, limite de qⁿ, suites uₙ₊₁ = auₙ + b"),
(11,'produit-scalaire-plan','Produit scalaire dans le plan',2,5,24,None),(12,'angles-orientes','Angles orientés',2,25,48,None),(13,'trigonometrie','Trigonométrie',2,49,69,None),
(14,'nombres-complexes','Nombres complexes',2,70,87,None),(15,'vecteurs-espace',"Vecteurs de l'espace",2,88,107,None),(16,'produit-scalaire-espace',"Produit scalaire dans l'espace",2,108,123,None),
(17,'equations-droites-plans','Équations de droites et de plans',2,124,139,None),(18,'denombrement','Dénombrement',2,140,156,None),(19,'statistiques','Statistiques',2,157,185,None),(20,'probabilites','Probabilités',2,186,203,None)]
code=lambda t:'222333' if t==1 else '222334'
def notions(n):
    t=open(L+f'ch-{n:02d}.md').read(); s=re.search(r'### Notions[^\n]*\n(.*?)\n### ',t,re.S).group(1)
    return [re.sub(r'\s+',' ',x).strip(' .') for x in re.findall(r'^\d+\. (.*?)(?=^\d+\. |\Z)',s,re.S|re.M)]
have=[c for c in CH if os.path.exists(L+f'ch-{c[0]:02d}.md')]
if len(have)<20 and '--partiel' not in sys.argv: sys.exit('lots manquants: '+str([c[0] for c in CH if c not in have]))
rows='\n'.join(f"| {n} | {ti} | {code(t)} | {a}–{b} | `{n:02d}-{s}` |" for n,s,ti,t,a,b,_ in CH)
head=f"""<!-- Fiche de transcription — profil ecole-secondaire (procédure `campagne`, étape 3).
     Sources : manuels élève officiels CNP 222333P00 (tome 1, 192 p.) et 222334P00 (tome 2, 203 p.),
     mathématiques, 3ème année Sciences expérimentales, section vérifiée sur la page de titre. Aucun
     guide enseignant au corpus pour ce couple ⇒ le manuel élève fait référence. Lu le 2026-12-25
     depuis le Drive `cnp-officiel`. La couche texte perd toutes les formules et les figures : chaque
     page a été lue à l'image ; page PDF = page imprimée. -->

# Mathématiques — 3ème année Sciences expérimentales (`3eme-sec-sciences-exp`) · manuels officiels CNP

> **Sources (Drive `cnp-officiel`, `manuels/`)** :
>
> - **Manuel élève, tome 1** : code **222333P00** (192 p.) — analyse, chapitres 1 à 10.
> - **Manuel élève, tome 2** : code **222334P00** (203 p.) — géométrie, trigonométrie, complexes,
>   dénombrement, statistiques, probabilités : chapitres 1 à 10 du tome, numérotés ici 11 à 20.
> - **Guide enseignant** : _aucun au corpus pour ce couple_ ⇒ le **manuel élève fait référence**.
> - **Langue d'enseignement** : **fr**. **subject id** : `math-3eme-sec-sciences-exp` · **gradeSlug** :
>   `3eme-sec-sciences-exp`.

## 1. Cadre & compétences

Classe de 3ème année, section Sciences expérimentales, entre la 2ème Sciences et le baccalauréat
Sciences expérimentales. Chaque chapitre du manuel suit six rubriques (préface, p.3) : « Pour
commencer », « Cours » (activités et résultats à retenir), « QCM – Vrai ou faux », « Mobiliser ses
compétences », « Exercices et problèmes » (dont « Avec l'ordinateur ») et « Math-culture ». La préface
du tome 1 annonce « douze chapitres » et celle du tome 2 « onze » ; les sommaires et les pages en
comptent dix chacun [sic]. Il n'y a pas d'examen national à ce niveau.

Les mentions « (complément du lecteur) » ou « CL » marquent ce que le manuel n'imprime pas : réponses,
résultats recalculés, corrections. `[sic]` marque une erreur imprimée, suivie de la version juste :
**elle ne se reprend jamais**.

## 2. Plan annuel (sommaires des deux tomes)

Toutes les sections sont à profondeur de `generation`.

| # | Chapitre | manuel | pages | slug |
| --- | --- | --- | --- | --- |
{rows}

"""
F=P+'programme/3eme-sec-sciences-exp/mathematiques.md'
old={}
if os.path.exists(F):
    for x in re.split(r'(?m)^(?=## 2\.\d+ )',open(F).read())[1:]: old[int(re.match(r'## 2\.(\d+) ',x).group(1))]=x
for a in sys.argv:
    if a.startswith('--rafraichir='):
        for k in a.split('=')[1].split(','): old.pop(int(k),None)
print('sections gardées de la fiche:',sorted(old))
body='\n\n'.join(old.get(c[0],open(L+f'ch-{c[0]:02d}.md').read()).strip() for c in have)
open(F,'w').write(head+body+'\n')
f=P+'manifest/3eme-sec-sciences-exp.json'; m=json.load(open(f)); ID='math-3eme-sec-sciences-exp'
m['subjects']=[s for s in m['subjects'] if s['id']!=ID]+[{'id':ID,'name':'Mathématiques','contentLanguage':'fr','chapters':[{'slug':f'{n:02d}-{s}','notion':ti+' — '+(d or '; '.join(notions(n)) if os.path.exists(L+f'ch-{n:02d}.md') else ti),'manuel':{'code':code(t),'pages':f'{a}-{b}'}} for n,s,ti,t,a,b,d in CH]}]
json.dump(m,open(f,'w'),ensure_ascii=False,indent=2); open(f,'a').write('\n')
f=P+'suivi/3eme-sec-sciences-exp.json'; s=json.load(open(f))
s['fiches']=[x for x in s['fiches'] if x['matiere']!='maths' and x['matiere']!='mathematiques']+[{'matiere':'mathematiques','statut':'partielle','profondeur':'generation','sources':[{'code':code(t),'tomes':['P00'],'role':'eleve','pagesTotal':p,'pagesLues':'integral'} for t,p in((1,192),(2,203))],'sujets':[ID],'sourcesLibres':[],'r7':None,'maj':'2026-12-25','par':'claude/campagne','notes':"Manuels élève 222333 (tome 1) et 222334 (tome 2) LUS EN ENTIER le 2026-12-25 par six lots de lecteurs opus : chaque page à l'image (la couche texte perd toutes les formules). 20 chapitres codifiés au manifeste. Erreurs imprimées marquées [sic] dans chaque section. Statut partielle jusqu'à la relecture R-7."}]
json.dump(s,open(f,'w'),ensure_ascii=False,indent=2); open(f,'a').write('\n')
print(len(have),'chapitres', {c[0]:len(notions(c[0])) for c in have})
