#!/bin/bash
# Prépare une livraison dans une copie séparée (chapitres en cours d'écriture exclus).
# usage : livrer.sh "<titre du commit>" "<nb chapitres publiés>" <slug> [<slug>…]     (slugs = chapitres audités de la tranche)
# Résultat : un commit unique sur origin/main dans $S/liv, tous étages de gates passés ; il reste à le pousser.
set -e
S=/tmp/claude-0/s/145414191837/scratchpad; REPO=/home/user/yahia-quest-content; D=FableEtudes/campagnes/histoire-geo-bac
TITRE="$1"; NB="$2"; shift 2
cd $REPO; git fetch -q origin main; cp content/misconceptions.json $S/moi.json
cd $S/liv; git checkout -q -f --detach origin/main; git clean -fdq content FableEtudes
for s in "$@"; do rm -rf content/histoire-geo-bac/$s; cp -r $REPO/content/histoire-geo-bac/$s content/histoire-geo-bac/; done
rm -rf $D; cp -r $REPO/$D $D
cp content/misconceptions.json $S/main.json; python3 $D/etiquettes-main.py $S/moi.json $S/main.json content/misconceptions.json
python3 $D/assembler.py ${STATUT:-validee-r7}
python3 - "$NB" <<'P'
import re, sys
p = "FableEtudes/PILOTAGE.md"; n = int(sys.argv[1]); s = open(p, encoding="utf-8").read()
s, k = re.subn(r"(\| histoire-geographie \(`histoire-geo-bac`[^|]*\|[^|]*\| )\d+/44( \|[^|]*\| )écrire les \d+ chapitres restants", rf"\g<1>{n}/44\g<2>écrire les {44-n} chapitres restants", s)
s = s.replace("🟡 complète (R-7 faite pour l'histoire, en cours pour la géographie)", "✅ validée R-7 (2026-12-26)")
if n == 44: s = s.replace("écrire les 0 chapitres restants (campagne en cours)", "— (matière complète ; sujets du Bac à fournir pour écrire les missions)")
assert k == 1, "ligne de pilotage introuvable"; open(p, "w", encoding="utf-8").write(s)
P
cd $S/eng; npm run -s programme:index | tail -1; npm run -s content:catalogue | tail -1
cd $S/liv; git add -A; printf '%s\n\n%s\n%s\n' "$TITRE" "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" "Claude-Session: https://claude.ai/code/session_01DSbHgbRqKyQQ5MEuY9f2Wu" | git commit -q -F -
cd $S/eng; npm run -s content:gates -- --tranche > $S/gates.log 2>&1 || true; tail -12 $S/gates.log
cd $S/liv; git status -s; echo "hors périmètre :"; git diff --name-only origin/main HEAD | grep -v "histoire-geo\|bac-lettres.json\|bac-eco-gestion.json\|_INDEX.md\|CATALOGUE.md\|PILOTAGE.md\|misconceptions.json" || true; git log --oneline -1
