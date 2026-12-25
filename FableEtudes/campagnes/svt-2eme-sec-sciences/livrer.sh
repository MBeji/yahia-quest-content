#!/usr/bin/env bash
# Prépare une tranche auditée dans l'arbre de livraison, à partir d'origin/main, et passe les gates.
# Ne pousse rien. Usage : livrer.sh "<message de commit>" <NN> [<NN>…]
set -euo pipefail
msg=$1; shift
src=/home/user/yahia-quest-content; dst=/home/user/livraison; suj=content/svt-2eme-sec-sciences
camp=FableEtudes/campagnes/svt-2eme-sec-sciences
cd $dst; [ -z "$(git status --porcelain)" ] || { echo "arbre de livraison non propre"; exit 1; }
git fetch -q origin main; git checkout -q -B claude/svt-2eme-sec-sciences origin/main
mkdir -p $suj; cp $src/$suj/subject.json $suj/
for n in "$@"; do d=$(basename $src/$suj/$n-*); rm -rf "$suj/$d"; cp -r "$src/$suj/$d" $suj/; done
rm -rf $camp; cp -r $src/$camp $camp
python3 - "$src" <<'P'
import json,re,sys,glob
src=sys.argv[1]; p='content/misconceptions.json'
new=json.load(open(f'{src}/{p}',encoding='utf-8')); cur=json.load(open(p,encoding='utf-8'))
used=set()
for f in glob.glob('content/svt-2eme-sec-sciences/*/**/*.json',recursive=True): used|=set(re.findall(r'"(bio\.[a-z0-9.\-]+)"',open(f,encoding='utf-8').read()))
add=[t for t in new if t in used and t not in cur]
for t in add: cur[t]=new[t]
open(p,'w',encoding='utf-8').write(json.dumps(cur,ensure_ascii=False,indent=2)+'\n')
print('étiquettes ajoutées',len(add),'| absentes du registre :',sorted(used-set(cur)))
q='FableEtudes/PILOTAGE.md'; t=open(q,encoding='utf-8').read(); n=len(glob.glob('content/svt-2eme-sec-sciences/[0-9]*'))
reste='—' if n==15 else 'écrire les chapitres restants (en cours)'
t,k=re.subn(r'(\| svt \(`svt-2eme-sec-sciences`\) \|[^|]*\|)[^|]*(\|[^|]*\|)[^|\n]*\|',rf'\1 {n}/15 \2 {reste} |',t); assert k==1
open(q,'w',encoding='utf-8').write(t)
P
cd /home/user/engine-liv; git fetch -q origin main; git checkout -q --detach origin/main
npm run -s content:catalogue | tail -1
cd $dst; git add -A; git commit -qm "$msg

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DSbHgctLJHCdmXawhvE52D"
cd /home/user/engine-liv; npm run -s content:gates -- --tranche --quiet
