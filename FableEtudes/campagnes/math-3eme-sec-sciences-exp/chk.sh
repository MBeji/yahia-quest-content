#!/bin/bash
# Contrôle rapide d'un chapitre (quelques secondes) : chk.sh NN. Les commandes tournent ensemble, sur une
# racine d'ombre (liens) où les chapitres du sujet encore incomplets sont laissés de côté.
E=/home/user/engine; X=math-3eme-sec-sciences-exp; C=/home/user/yahia-quest-content/content; T=$(mktemp -d); R=$(mktemp -d)
mkdir -p $R/content/$X
for x in $C/*; do [ ${x##*/} = $X ] || ln -s $x $R/content/; done
ln -s $C/$X/subject.json $R/content/$X/
for c in $C/$X/*/; do c=${c%/}; if [ -f $c/chapter.json ] && [ -f $c/cours.md ] && [ -f $c/resume.md ] && [ -f $c/quiz.json ] && [ -f $c/exercices/04-defi.json ]; then ln -s $c $R/content/$X/; else echo "incomplet, laissé de côté : ${c##*/}"; fi; done
N="node --experimental-strip-types $E/scripts/content"; cd $R
$N/build.ts --check >$T/1-check 2>&1 & $N/qa.ts --strict --subject $X >$T/2-qa 2>&1 &
(cd $E; node scripts/content/svg/check-figures.mjs content) >$T/3-figures 2>&1 &
$N/tranche.ts --subject $X --chapters $1 >$T/4-tranche 2>&1 &
(cd $E; node --experimental-strip-types scripts/content/tranche.ts --changed --fresh --strict-longest --strict-lessons) >$T/5-fresh 2>&1 &
wait
for f in $T/*; do echo "── ${f##*/}"; case $f in *1-check) grep -vE "^✓" $f | tail -30;; *2-qa|*3-fig*) grep -E "/$1-|error|QA:|✗|✓" $f | tail -40;; *) tail -45 $f;; esac; done
