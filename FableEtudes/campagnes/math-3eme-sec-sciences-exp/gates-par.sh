#!/bin/bash
# Les étages de content:gates --tranche, trois à la fois. Mêmes commandes que scripts/content/gates.mjs.
cd /home/user/engine; O=$(mktemp -d); C=/home/user/yahia-quest-content
git fetch -q origin main; echo "retard moteur: $(git rev-list --count HEAD..origin/main)"
T="node --experimental-strip-types scripts/content/tranche.ts --changed"
export O C T
st(){ n=$1; shift; s=$(date +%s); "$@" >$O/$n.log 2>&1; echo "$? $n $(( $(date +%s)-s ))s" >>$O/bilan; }
export -f st
st qa-strict-4-lots /tmp/claude-0/s/206536570508/scratchpad/qa-par.sh
printf '%s\n' "st check npm run -s content:check" "st audit npm run -s content:audit:strict" "st tranche $T --strict" "st fresh $T --fresh --strict-longest --strict-lessons" "st figures npm run -s content:figures:check" "st catalogue npm run -s content:catalogue" "st programme npm run -s programme:check" "st harness node scripts/harness/check.mjs --corpus $C" | xargs -P 3 -d '\n' -I{} bash -c '{}'
git -C $C diff --quiet -- content/CATALOGUE.md || echo "CATALOGUE.md régénéré : à committer"
sort $O/bilan; for n in $(awk '$1!=0{print $2}' $O/bilan); do echo "── $n"; tail -${L:-40} $O/$n.log; done; echo logs: $O
