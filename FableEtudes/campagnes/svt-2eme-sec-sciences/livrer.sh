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
python3 $camp/communs.py "$src"
cd /home/user/engine-liv; git fetch -q origin main; git checkout -q --detach origin/main
npm run -s content:catalogue | tail -1
cd $dst; git add -A; git commit -qm "$msg

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DSbHgctLJHCdmXawhvE52D"
# PUSH=1 : pousse avant les gates locaux, que la CI refait avant tout merge (main avance vite)
[ "${PUSH:-}" = 1 ] && git push -q -u origin claude/svt-2eme-sec-sciences && echo "poussé $(git rev-parse --short HEAD)"
cd /home/user/engine-liv; npm run -s content:gates -- --tranche --quiet
