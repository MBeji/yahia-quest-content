#!/usr/bin/env bash
# main a avancé : fusionne origin/main dans la branche de livraison. Conflits admis sur les seuls
# fichiers communs : on prend la version de main, puis on y réapplique les lignes du couple. Pousse aussitôt (main avance vite,
# et la CI refait les gates avant tout merge), puis passe les gates en local.
set -euo pipefail
src=/home/user/yahia-quest-content; camp=FableEtudes/campagnes/svt-2eme-sec-sciences
cd /home/user/livraison; git fetch -q origin main
[ -f "$(git rev-parse --git-path MERGE_HEAD)" ] || git merge --no-edit origin/main >/dev/null || true
communs="FableEtudes/PILOTAGE.md content/CATALOGUE.md content/misconceptions.json"
for f in $(git diff --name-only --diff-filter=U); do case " $communs " in *" $f "*) ;; *) echo "conflit inattendu : $f"; exit 1;; esac; done
git checkout -q origin/main -- $communs
cp $src/$camp/{communs.py,livrer.sh,resoudre.sh} $camp/
python3 $camp/communs.py $src
cd /home/user/engine-liv; git fetch -q origin main; git checkout -q --detach origin/main; npm run -s content:catalogue | tail -1
cd /home/user/livraison; git add -A; git commit -q --no-edit -m "Merge origin/main dans la livraison SVT 2ᵉ sciences

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DSbHgctLJHCdmXawhvE52D"
git push -q origin claude/svt-2eme-sec-sciences; echo "poussé $(git rev-parse --short HEAD)"
cd /home/user/engine-liv; npm run -s content:gates -- --tranche --quiet
