#!/bin/bash
# usage : lire.sh <slug>  — découpe cours (sans SVG), résumé et questions en morceaux relisibles : $S/lu/<nn>-<k>
S=/tmp/claude-0/s/145414191837/scratchpad/lu; mkdir -p $S; n=${1:0:2}; C=content/histoire-geo-bac/$1; rm -f $S/$n-*
{ grep -v "^ *<" $C/cours.md | grep -v "^$"; cat $C/resume.md; python3 FableEtudes/campagnes/histoire-geo-bac/relire.py $1; } | split -C 23000 -d -a 1 - $S/$n-; ls -la $S/$n-*
