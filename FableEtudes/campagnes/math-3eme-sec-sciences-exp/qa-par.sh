#!/bin/bash
# content:qa:strict en 4 lots de matières (racines d'ombre faites de liens), même script, mêmes données.
E=/home/user/engine; C=/home/user/yahia-quest-content/content; R=$(mktemp -d)
python3 -I - "$C" "$R" <<'P'
import os,sys
C,R=sys.argv[1:]; subs=[];rest=[]
for n in os.listdir(C): (subs if os.path.isfile(f"{C}/{n}/subject.json") else rest).append(n)
sz=lambda n: sum(os.path.getsize(os.path.join(d,f)) for d,_,fs in os.walk(f"{C}/{n}") for f in fs)
load=[0]*4; bins=[[] for _ in load]
for s,n in sorted(((sz(n),n) for n in subs),reverse=True):
    i=load.index(min(load)); load[i]+=s; bins[i].append(n)
for i,b in enumerate(bins):
    os.makedirs(f"{R}/{i}/content")
    for n in b+rest: os.symlink(f"{C}/{n}",f"{R}/{i}/content/{n}")
print(len(subs),"matières en",[len(b) for b in bins])
P
for i in 0 1 2 3; do (cd $R/$i && node --experimental-strip-types $E/scripts/content/qa.ts --strict >$R/$i.log 2>&1; echo $? >$R/$i.rc) & done; wait
cat $R/?.log | grep -E '^(•|✗) *\[' | sort > $R/all; grep -hE '^(•|✗) *\[' $R/?.log | grep -c . ; grep -h "\[error\]" $R/?.log; grep -hiE "Error:|Content QA:" $R/?.log; echo "$R/all"; grep -qv '^0$' $R/?.rc && exit 1; exit 0
