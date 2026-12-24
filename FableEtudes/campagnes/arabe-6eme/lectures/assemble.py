import re
N='/tmp/claude-0/s/307669777979/scratchpad/notes/'
p='/home/user/yahia-quest-content/content/programmes-officiels/programme/6eme-base/arabe.md'
t=open(p).read()
def body(f):
    s=open(N+f+'.md').read()
    i=s.index('\n## ')+1
    return s[:i],s[i:]
def cut(s,start,end=None):
    i=s.index(start); j=s.index(end,i+5) if end else len(s); return s[:i]+s[j:]
_,ga=body('101612-gram')
_,ec=body('101612-ecrit'); ec=cut(ec,'## الفهرس (p.246–248)')
_,ta=body('101611-a')
_,tb=body('101611-b'); tb=cut(tb,'#### 35 —','#### 36 —')
ia,ka=body('501604-a'); ia='#### p.1–2'+ia.split('#### p.1–2',1)[1]; ka=cut(ka,'## Écarts avec la fiche')
ka=ka.replace(' : lot de l\'autre agent','')
_,kb=body('501604-b'); kb=re.sub(r'(suite et fin \(p\.151–155 ; ex\. 1-2 p\.150), autre lot\)',r'\1, décrits plus haut)',kb)
# la مذكّرة à cheval est décrite dans les deux fichiers : garder celle de -a
kb=cut(kb,'#### ل5-ع1','#### ل5-ع2')
def dem(s): return re.sub(r'^###(?= )','####',re.sub(r'^## ','### ',s,flags=re.M).replace('\n### الوحدة','\n### الوحدة') if False else s,flags=re.M)
def dem2(s):
    out=[]
    for l in s.split('\n'):
        if l.startswith('#### '): l='##### '+l[5:]
        elif l.startswith('### '): l='#### '+l[4:]
        elif l.startswith('## '): l='### '+l[3:]
        out.append(l)
    s='\n'.join(out).replace('\n---\n','\n')
    return re.sub(r'\n{3,}','\n\n',s).strip()+'\n\n'
conv="""> Lecture **à l'image de toutes les pages** (2026-12-24, lecteurs opus). Numéro imprimé = numéro PDF.
> Consignes et règles citées ; **textes d'auteur résumés, jamais recopiés** ; `(déduit)` = réponse du
> lecteur : le volume n'imprime aucun corrigé, donc une réponse `(déduit)` se re-résout avant usage.
"""
new=f"""## 2 undecies. `101612` القسم الأوّل — les 31 leçons de قواعد, activité par activité (p.3–124)

{conv}
Rubriques fixes : **أَسْتَكْشِفُ** → **أَسْتَنْتِجُ** (encadré, souvent à trous) → **أَتَدَرَّبُ** → **أُدْمِجُ** ; parfois
**أَسْتَفِيدُ** (tableau-ressource).

{dem2(ga)}## 2 duodecies. `101612` القسمان الثّاني والثّالث — 24 leçons d'إنتاج et 6 إدماج, activité par activité (p.125–243)

{conv}
{dem2(ec)}## 2 terdecies. `101611` — les 64 textes, question par question (p.3–216)

{conv}
**Gabarit d'une leçon** : bandeau d'unité → titre et illustration → texte → source « (بتصرّف) » →
[**الشرح**, facultatif] → **1 أكتشف النصّ** → **2 أحلّل النصّ** → **3 أبدي رأيي** → **4 أتوسّع**.

{dem2(ta+chr(10)+tb)}## 2 quaterdecies. `501604` — les 72 مذكّرات de la مدوّنة, une par une (p.3–296)

{conv}
Codes des مذكّرات (le volume ne les numérote pas) : **ق** قراءة, **ل** قواعد اللّغة, **ك** الإنتاج الكتابيّ ;
puis l'unité ; puis **أ** الأساسيّة, **ع1** et **ع2** العلاجيّة (le niveau 1 vise les difficultés les plus fortes,
p.3), **ت** التميّز. « Libre » = production ou avis, sans clé unique.

{dem2(ia+chr(10)+ka+chr(10)+kb)}"""
i=t.index('## 3. Notes pédagogiques / méthode')
# § 3 retranscrit
s3=open(N+'section3.md').read()
k=s3.index('### 3.1'); s3=s3[k:].rstrip()+'\n\n'
j=t.index('### 3.5 Notation standard')
t=t[:i]+new+"## 3. Notes pédagogiques / méthode\n\n> **Retranscrit le 2026-12-24** (p.13–32 rouvertes à l'image) : le sondage avait trouvé des écarts de\n> fond dans l'ancienne version, dont le barème de la production écrite.\n\n"+s3+t[j:]
a=t.index('## 7 bis.'); b=t.index("## Ancres d'audit")
t=t[:a]+"""## 7 bis. Ce que cette fiche ne porte pas (état du 2026-12-24)

- **Les textes d'auteur ne sont pas recopiés** (droits) : `101611` et les textes d'appui de `101612`
  et `501604` sont résumés, avec les seuls mots que visent les questions.
- **Aucun corrigé n'est imprimé** dans les manuels ni dans la مدوّنة. Les réponses `(déduit)` sont
  celles des lecteurs.
- **La date d'édition des quatre documents reste inconnue** : les métadonnées PDF disent 2002 à 2015,
  et une date de fichier n'est pas une date de programme.
- Le bandeau de `501604` p.235 est surimprimé, donc illisible.
- Tout le reste, annoncé comme manquant le 2026-09-22, est désormais décrit : 31 leçons de قواعد
  (§ 2 undecies), 24 leçons d'إنتاج et 6 إدماج (§ 2 duodecies), 64 textes (§ 2 terdecies), 72 مذكّرات
  (§ 2 quaterdecies).

"""+t[b:]
open(p,'w').write(t); print(len(t))
