#!/usr/bin/env bash
# Garde de fraîcheur de la sauvegarde PROD : rouge + issue si la dernière a plus de
# MAX_AGE_HOURS (26 par défaut). Appelée par `db-backup.yml` (chaque run) et `guard-watch.yml`
# (toutes les 6 h) : deux crons indépendants, puisque le planificateur en perd.
# MAX_AGE_HOURS ≠ 26 = exercice : l'issue est titrée [EXERCICE] et la garde ne referme rien.
set -euo pipefail
: "${GH_REPO:?}" "${LABEL:=sauvegarde-perimee}" "${MAX_AGE_HOURS:=26}"
here="$(cd "$(dirname "$0")" && pwd)"

age="$("$here/backup-freshness.sh")"
max_min="$(awk -v h="$MAX_AGE_HOURS" 'BEGIN { printf "%d", h * 60 }')"
exercice=""
[ "$MAX_AGE_HOURS" = "26" ] || exercice="[EXERCICE] "

if [ "$age" != "none" ] && [ "$age" -le "$max_min" ]; then
  echo "✅ Dernière sauvegarde PROD : il y a $((age / 60)) h $((age % 60)) min (seuil ${MAX_AGE_HOURS} h)." \
    | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
  if [ -z "$exercice" ]; then
    open="$(gh issue list --label "$LABEL" --state open --json number,title \
      --jq '[.[] | select(.title | startswith("[EXERCICE]") | not)][0].number // empty')"
    [ -z "$open" ] || gh issue close "$open" \
      --comment "✅ Sauvegarde fraîche (il y a $((age / 60)) h) — fermeture automatique." >/dev/null
  fi
  exit 0
fi

quand="aucune sauvegarde PROD lisible (artefact expiré ou absent)"
[ "$age" = "none" ] || quand="la dernière date de $((age / 60)) h $((age % 60)) min"
titre="${exercice}🚨 Sauvegarde PROD périmée : $quand"
corps="$RUNNER_TEMP/sauvegarde-perimee.md"
cat > "$corps" <<MD
@MBeji — ${quand} (seuil : ${MAX_AGE_HOURS} h, engagement RPO de \`docs/mode-run.md\`).

Constaté par le run ${GITHUB_SERVER_URL:-https://github.com}/${GH_REPO}/actions/runs/${GITHUB_RUN_ID:-?}.

Geste : \`gh workflow run db-backup.yml -R ${GH_REPO} -f target=prod\` (dump + restauration), puis
vérifier que ce run est vert. Cause probable : créneaux planifiés perdus par GitHub, ou un dump
qui échoue (lire les runs rouges de \`db-backup\`).
MD
echo "::error::$titre"
gh label create "$LABEL" --color b60205 --description "La dernière sauvegarde PROD est trop vieille" 2>/dev/null || true
export EXERCICE="$exercice"
existing="$(gh issue list --label "$LABEL" --state open --json number,title \
  --jq '[.[] | select((.title | startswith("[EXERCICE]")) == ($ENV.EXERCICE != ""))][0].number // empty')"
if [ -n "$existing" ]; then
  gh issue comment "$existing" --body-file "$corps" >/dev/null
  gh issue edit "$existing" --title "$titre" >/dev/null
else
  gh issue create --title "$titre" --label "$LABEL" --body-file "$corps" >/dev/null
fi
exit 1
