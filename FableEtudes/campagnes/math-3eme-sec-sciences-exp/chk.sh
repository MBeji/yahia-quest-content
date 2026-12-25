#!/bin/bash
# Contrôle rapide d'un chapitre (quelques secondes) : chk.sh NN — les commandes tournent ensemble.
cd /home/user/engine; X=math-3eme-sec-sciences-exp; T=$(mktemp -d); N="node --experimental-strip-types scripts/content"
$N/build.ts --check >$T/1-check 2>&1 & $N/qa.ts --strict --subject $X >$T/2-qa 2>&1 &
node scripts/content/svg/check-figures.mjs content >$T/3-figures 2>&1 &
$N/tranche.ts --subject $X --chapters $1 >$T/4-tranche 2>&1 &
$N/tranche.ts --changed --fresh --strict-longest --strict-lessons >$T/5-fresh 2>&1 &
wait
for f in $T/*; do echo "── ${f##*/}"; case $f in *1-check) grep -vE "^✓" $f | tail -30;; *2-qa|*3-fig*) grep -E "/$1-|error|QA:|✗|✓" $f | tail -40;; *) tail -45 $f;; esac; done
