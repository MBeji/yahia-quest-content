#!/usr/bin/env bash
# Contrôle d'un chapitre pendant l'écriture : les quatre étages en parallèle, la QA limitée à la
# matière. Les gates complets (content:gates) restent lancés avant chaque PR.
# Usage : verifier-chapitre.sh <NN>
set -u
cd /home/user/engine || exit 2
sujet=svt-2eme-sec-sciences; o=$(mktemp -d)
npm run -s content:check >"$o/check" 2>&1 & a=$!
npm run -s content:qa:strict -- --subject $sujet >"$o/qa" 2>&1 & b=$!
npm run -s content:figures:check >"$o/figures" 2>&1 & c=$!
npm run -s content:tranche -- --changed --fresh --strict-lessons >"$o/patron" 2>&1 & d=$!
wait $a; ra=$?; wait $b; rb=$?; wait $c; rc=$?; wait $d; rd=$?
npm run -s content:tranche -- --subject $sujet --chapters "$1" >"$o/tranche" 2>&1
echo "check=$ra qa=$rb figures=$rc patron=$rd"
[ $ra = 0 ] || tail -25 "$o/check"
grep -E "$sujet/$1|Content QA" "$o/qa"
[ $rc = 0 ] || tail -25 "$o/figures"
[ $rd = 0 ] || tail -40 "$o/patron"
cat "$o/tranche"
