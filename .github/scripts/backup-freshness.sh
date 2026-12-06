#!/usr/bin/env bash
# Âge de la dernière sauvegarde PROD réussie (chantier de stabilisation, R1b, 2026-12-06).
#
# Une sauvegarde « réussie » = un artefact `db-prod-*` non expiré publié par `db-backup.yml`.
# L'artefact n'est publié qu'APRÈS le drill de restauration : son existence prouve un dump
# restauré, pas un fichier écrit. On lit les artefacts et non la conclusion des runs, parce
# qu'un run planifié qui SAUTE (sauvegarde récente) conclut lui aussi « success ».
#
# Sortie (stdout) : l'âge en minutes, ou « none » s'il n'existe aucune sauvegarde lisible.
# Usage : GH_TOKEN=… GH_REPO=owner/repo [CURRENT_RUN_ID=…] backup-freshness.sh
# Un appel d'API qui échoue fait échouer le script : une garde ne conclut pas « frais » faute
# de pouvoir lire.
set -euo pipefail
: "${GH_REPO:?GH_REPO manquant}"

ids="${CURRENT_RUN_ID:-}"
ids="$ids $(gh api "repos/$GH_REPO/actions/workflows/db-backup.yml/runs?status=success&per_page=30" \
  --jq '.workflow_runs[].id')"

latest=""
for id in $ids; do
  ts="$(gh api "repos/$GH_REPO/actions/runs/$id/artifacts" \
    --jq '[.artifacts[] | select((.name | startswith("db-prod-")) and (.expired | not))] | .[0].created_at // empty')"
  if [ -n "$ts" ]; then
    latest="$ts"
    break
  fi
done

if [ -z "$latest" ]; then
  echo none
  exit 0
fi
echo $(( ($(date -u +%s) - $(date -u -d "$latest" +%s)) / 60 ))
